"""Member-wise coupling of the belief ensemble with RLSVI.

RLSVI member ``b`` is paired with belief member ``b`` (``B = K``). It uses that
member's belief in place of the mixture summaries: its state has the belief
features ``(m_b, sqrt(P_b))`` and, in the base algorithm, its weekly reward is
``m_b`` of the next week. Each member therefore has its own design matrix, its
own TD targets and its own posterior. All members share the actions actually
taken. At a decision time each member evaluates its own state, and the
randomization probability is the fraction of members that prefer sending.

The noise variance of the Q-model is the plug-in estimate (computed from the
mixture summaries) and is shared across members. In the redistribution
variants the slot rewards are computed once from the mixture summaries and are
shared across members.

The feature map is affine in the two belief features, so a member's feature
vector is ``f0 + m_b * fh + s_b * ft`` with parts that do not depend on the
member. The parts of a completed week never change and are cached.
"""
from __future__ import annotations

import numpy as np

from algorithm_helpers import (
    N_RL_DAYS,
    N_RL_SLOTS,
    _first_slot,
    _iter_slots,
    _next_slot,
    _noise_cholesky,
    _persistent_noise,
    build_phi_action,
    clip_prob,
    empirical_bayes_sigma2,
)

COUPLINGS = ("plugin", "memberwise")


def affine_parts(state, d, t, action, phi_fn=build_phi_action):
    """``(f0, fh, ft)`` with ``phi(b_hat, b_tilde, ...) = f0 + b_hat fh + b_tilde ft``."""
    f0 = phi_fn(0.0, 0.0, state, d, t, action)
    fh = phi_fn(1.0, 0.0, state, d, t, action) - f0
    ft = phi_fn(0.0, 1.0, state, d, t, action) - f0
    return f0, fh, ft


class MemberwiseMixin:
    """Member-wise RLSVI update and action probability for the walking agents.

    The host class provides ``B``, ``dataset``, ``get_state``, ``gamma_dt``,
    ``mu_0_rl``, ``Sigma_0_rl``, ``sigma2_rl``, ``rng``, ``epsilon_0`` and
    ``update_sigma2_q_online``.
    """

    coupling = "plugin"

    # -- belief members -------------------------------------------------------
    def _member_beliefs(self):
        mem = getattr(self.dataset, "belief_members", None)
        if mem is None:
            raise RuntimeError(
                "member-wise coupling needs the belief ensemble "
                "(ADAPR_BELIEF=ensemble_em or ensemble_sampling)")
        mean, sd = np.asarray(mem["mean"]), np.asarray(mem["sd"])
        if mean.shape[0] != int(self.B):
            raise RuntimeError(
                f"member-wise coupling needs B = K; got B={self.B}, K={mean.shape[0]}")
        return mean, sd

    # -- design parts ---------------------------------------------------------
    def _memberwise_week_parts(self, kp):
        """Affine parts of the 12 rows of week ``kp`` and of their successors."""
        cache = self.__dict__.setdefault("_mw_cache", {})
        if cache.get("dataset") is not self.dataset:     # new episode
            cache.clear()
            cache["dataset"] = self.dataset
        if kp in cache:
            return cache[kp]
        own, nxt1, nxt0, wk_next = [], [], [], []
        for d, t in _iter_slots():
            a = self.dataset.A_hist[kp, d, t]
            own.append(affine_parts(self.get_state(kp, d, t), d, t, a))
            nxt = _next_slot(d, t)
            if nxt is None:                               # next week's first decision
                kn = kp + 1
                dn, tn = _first_slot()
            else:
                kn = kp
                dn, tn = nxt
            sn = self.get_state(kn, dn, tn)
            nxt1.append(affine_parts(sn, dn, tn, 1))
            nxt0.append(affine_parts(sn, dn, tn, 0))
            wk_next.append(kn)
        parts = {
            "own": [np.array([r[i] for r in own]) for i in range(3)],
            "nxt1": [np.array([r[i] for r in nxt1]) for i in range(3)],
            "nxt0": [np.array([r[i] for r in nxt0]) for i in range(3)],
            "wk": np.full(len(own), kp, dtype=int),
            "wk_next": np.array(wk_next, dtype=int),
        }
        cache[kp] = parts
        return parts

    def _memberwise_parts(self, k_cur):
        weeks = [self._memberwise_week_parts(kp) for kp in range(k_cur)]
        cat = lambda key, i: np.concatenate([w[key][i] for w in weeks], axis=0)
        return {
            "own": [cat("own", i) for i in range(3)],
            "nxt1": [cat("nxt1", i) for i in range(3)],
            "nxt0": [cat("nxt0", i) for i in range(3)],
            "wk": np.concatenate([w["wk"] for w in weeks]),
            "wk_next": np.concatenate([w["wk_next"] for w in weeks]),
        }

    @staticmethod
    def _features(parts, mean, sd, weeks):
        """(B, n, p) features from affine parts and member beliefs (B, W)."""
        f0, fh, ft = parts
        return (f0[None] + mean[:, weeks][:, :, None] * fh[None]
                + sd[:, weeks][:, :, None] * ft[None])

    # -- update ---------------------------------------------------------------
    def _memberwise_update(self, k, eval_betas, select_betas, z_prev, rho,
                           slot_rewards=None):
        """Member-wise RLSVI fit at week ``k``; returns ``(betas, xi, sigma2)``.

        ``slot_rewards`` (k, 6, 2): shared slot rewards of the redistribution
        variants. ``None``: the base reward, member ``b``'s belief mean of the
        next week at the last decision of the week.
        """
        mean, sd = self._member_beliefs()
        B = int(self.B)
        parts = self._memberwise_parts(k)
        wk, wkn = parts["wk"], parts["wk_next"]
        n = wk.size
        gam = np.tile(np.asarray(self.gamma_dt, dtype=float).reshape(-1), k)
        terminal = np.zeros(n, dtype=bool)
        terminal[N_RL_DAYS * N_RL_SLOTS - 1::N_RL_DAYS * N_RL_SLOTS] = True
        E = np.stack([np.asarray(b, dtype=float) for b in eval_betas])
        S = np.stack([np.asarray(b, dtype=float) for b in select_betas])

        def targets(m, s, reward):
            N1 = self._features(parts["nxt1"], m, s, wkn)
            N0 = self._features(parts["nxt0"], m, s, wkn)
            adv = np.einsum("bnp,bp->bn", N1 - N0, S)
            q = np.where(adv > 0, np.einsum("bnp,bp->bn", N1, E),
                         np.einsum("bnp,bp->bn", N0, E))
            return reward + gam[None, :] * q

        if slot_rewards is None:
            r_member = np.where(terminal[None, :], mean[:, np.minimum(wk + 1, mean.shape[1] - 1)], 0.0)
        else:
            r_member = np.asarray(slot_rewards, dtype=float).reshape(-1)[None, :]
        if not np.isfinite(r_member).all():
            raise ValueError("member-wise rewards are not finite")

        X = self._features(parts["own"], mean, sd, wk)                 # (B, n, p)
        y = targets(mean, sd, r_member)                                # (B, n)

        # Shared noise variance: plug-in estimate from the mixture summaries.
        sigma2 = float(self.sigma2_rl)
        if self.update_sigma2_q_online:
            bh = np.asarray(self.dataset.b_hat_hist, dtype=float)[None, :]
            bt = np.asarray(self.dataset.b_tilde_hist, dtype=float)[None, :]
            bhB, btB = np.repeat(bh, B, axis=0), np.repeat(bt, B, axis=0)
            if slot_rewards is None:
                r_plug = np.where(terminal[None, :], bhB[:, np.minimum(wk + 1, bh.shape[1] - 1)], 0.0)
            else:
                r_plug = r_member
            X_plug = self._features(parts["own"], bh, bt, wk)[0]
            y_plug = targets(bhB, btB, r_plug).mean(axis=0)
            sigma2 = empirical_bayes_sigma2(
                X_plug, y_plug, self.mu_0_rl, self.Sigma_0_rl, sigma2)

        S0_inv = np.linalg.inv(self.Sigma_0_rl)
        prec = S0_inv[None] + np.einsum("bnp,bnq->bpq", X, X) / sigma2
        Sigma = np.linalg.inv(prec)
        Sigma = 0.5 * (Sigma + np.swapaxes(Sigma, 1, 2))
        rhs = (S0_inv @ self.mu_0_rl)[None, :] + np.einsum("bnp,bn->bp", X, y) / sigma2
        mu = np.einsum("bpq,bq->bp", Sigma, rhs)

        betas, xi_new = [], []
        for b in range(B):
            z_b, xi_b = _persistent_noise(z_prev[b], _noise_cholesky(Sigma[b]), rho, self.rng)
            betas.append(mu[b] + z_b)
            xi_new.append(xi_b)
        return betas, xi_new, sigma2

    # -- action ---------------------------------------------------------------
    def _memberwise_pi(self, kb, state, d, t, betas):
        """Fraction of members preferring to send, each in its own state."""
        mean, sd = self._member_beliefs()
        p1, p0 = affine_parts(state, d, t, 1), affine_parts(state, d, t, 0)
        d0, dh, dt = (p1[i] - p0[i] for i in range(3))
        Bm = np.stack([np.asarray(b, dtype=float) for b in betas])
        m, s = mean[:, kb], sd[:, kb]
        if not (np.isfinite(m).all() and np.isfinite(s).all()):
            raise ValueError(f"member beliefs of week {kb} are not finite")
        adv = Bm @ d0 + m * (Bm @ dh) + s * (Bm @ dt)
        return clip_prob(float(np.mean(adv > 0.0)), self.epsilon_0)
