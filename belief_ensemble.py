"""Ensemble estimate of the CAE belief state.

An ensemble of ``K`` members replaces the particle filter. Each member has its
own parameters for the four working models (step count ``SC``, anticipated
affect ``AA``, CAE transition ``Y``, short CAE ``tY``). Given a member's
parameters the working models are a linear Gaussian state-space model for the
weekly CAE, so the member's belief is Gaussian and is computed by a Kalman
filter. The belief state is the equally weighted mixture of the members.

At the Monday-night update of week ``k`` the new data are the mediator
responses of week ``k-1`` and the weekly survey labelled ``k``. Each member

1. updates its parameters, by one of

   ``"em"``        online EM on its own perturbed copy of the data, with its
                   own prior centre. The E-step runs the filter forward over
                   the whole perturbed history with the member's current
                   parameters and doubled noise variances, and uses the
                   one-step pair distribution of every week (no backward
                   smoothing). The M-step is a penalized regression.
   ``"sampling"``  the same filter on the recorded data; a CAE trajectory is
                   drawn by forward filtering backward sampling, and the
                   parameters are drawn from their Gaussian conditional
                   distribution;

   both restricted to the stable region (bounded lag coefficients of the two
   mediator models, bounded coefficient of last week's CAE, and bounded CAE
   loop gain over all within-week action sequences, with the mediator
   derivatives propagated within the week from zero on Monday);

2. refilters the recorded data of all weeks with the new parameters. This
   gives the belief about every week ``w' <= k`` given the data up to its own
   survey, computed with the week-``k`` parameters. RLSVI uses these
   recomputed summaries for the states and rewards of earlier weeks.

Notation follows ``docs/adapt_doc_edits_20261224/adapt_doc_edits.tex``
(Section 3.5). Index ``j`` of the belief arrays is the CAE labelled ``j``
(``j = 0`` is the baseline ``Y_1``); the pair of week record ``j`` is
``(Y_j, Y_{j+1})``.
"""
from __future__ import annotations

import numpy as np
from scipy.special import log_ndtr, ndtr, ndtri

from scipy.optimize import minimize_scalar, nnls

from algorithm_helpers import (
    EB_SIGMA2_MIN,
    PF_THETA_ANTIC_NAMES,
    pf_cae_slot_weights,
    PF_THETA_FOURSC_NAMES,
    _CAE_AR1_COL,
    _eb_neg_marginal_loglik,
    outcome_from_packet,
)

BELIEF_METHODS = ("em", "sampling")
G_BAR = 0.95                 # bound of the stable region
_PRIOR_REJECTION_TRIES = 400
_REJECTION_ROUNDS = 30       # exact truncated draws by rejection, then the grid draw
_GIBBS_SWEEPS = 50
_GRID_POINTS = 120           # grid cells per axis for the exact truncated draw
FALLBACK_COUNT = [0]         # diagnostic: draws that needed the fallback
# Noise variances: the initial value counts as this many observed responses.
# Without it the estimate is degenerate while a model has few responses.
EB_PRIOR_WEIGHT = 1.0

# Coefficients that define the stable region.
_SC_LAG = PF_THETA_FOURSC_NAMES.index("stepCountNext4HourLag1")
_SC_Y = PF_THETA_FOURSC_NAMES.index("caeAverageLastWeek")
_SC_AY = PF_THETA_FOURSC_NAMES.index("Ah*caeAverageLastWeek")
_AA_LAG = PF_THETA_ANTIC_NAMES.index("anticipated_affect_yesterday")
_AA_Y = PF_THETA_ANTIC_NAMES.index("CAE_avg_lastweek")
_AA_A0Y = PF_THETA_ANTIC_NAMES.index("A0_morning_by_CAE_avg_lastweek")
_AA_A1Y = PF_THETA_ANTIC_NAMES.index("A1_afternoon_by_CAE_avg_lastweek")
# CAE transition regressors: [intercept, Y lag, SC EWMA, AA EWMA].
_Y_SC = 2
_Y_AA = 3


# ---------------------------------------------------------------------------
# Noise variance
# ---------------------------------------------------------------------------
def noise_variance(X, y, mu_0, Sigma_0, s2_init, weight=EB_PRIOR_WEIGHT, fallback=None):
    """Noise variance of ``y = X theta + eps``, ``theta ~ N(mu_0, Sigma_0)``.

    Maximizes the marginal likelihood of Algorithm 5 (``theta`` integrated
    out) times the likelihood of ``weight`` pseudo-responses with residual
    variance ``s2_init``. With no response the result is ``s2_init``; with
    many responses it is the empirical-Bayes estimate. If the search fails,
    ``fallback`` (the previous estimate) is returned, or ``s2_init`` if none.
    """
    fb = float(s2_init if fallback is None else fallback)
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float).ravel()
    n = y.size
    if n == 0:
        return float(s2_init)
    S0i = np.linalg.inv(np.asarray(Sigma_0, dtype=float))
    XtX, Xty, yty = X.T @ X, X.T @ y, float(y @ y)
    S0i_mu = S0i @ np.asarray(mu_0, dtype=float).ravel()

    def objective(log_s2):
        pen = 0.5 * weight * (log_s2 + s2_init * np.exp(-log_s2))
        return _eb_neg_marginal_loglik(log_s2, XtX, Xty, yty, n, S0i, S0i_mu) + pen

    hi = np.log(max(s2_init, yty / n, EB_SIGMA2_MIN)) + 5.0
    res = minimize_scalar(objective, bounds=(np.log(EB_SIGMA2_MIN), hi), method="bounded")
    s2 = float(np.exp(res.x))
    return s2 if (np.isfinite(res.fun) and np.isfinite(s2) and s2 > 0) else fb


# ---------------------------------------------------------------------------
# Stable region
# ---------------------------------------------------------------------------
def _ewma_weights():
    """Normalized EWMA weights of the 12 step counts and 6 affect responses of a week."""
    w_f, w_a = pf_cae_slot_weights()
    w_f = np.asarray(w_f, dtype=float).ravel()          # slots in (d, t) order
    w_a = np.asarray(w_a, dtype=float).ravel()
    return w_f / w_f.sum(), w_a / w_a.sum()


_W_SC, _W_AA = _ewma_weights()
_N_SC, _N_AA = _W_SC.size, _W_AA.size                  # 12, 6
_ROT = 1e-7                                             # direction offset for vertices


def _propagation_weights(r, w):
    """``c_i = sum_{k>=i} w_k r^{k-i}``: effect of a unit CAE coefficient at response ``i``.

    The derivative of response ``k`` with respect to CAE is
    ``h_k = r h_{k-1} + beta_k`` with ``h_0 = 0``, so the EWMA derivative is
    ``D = sum_k w_k h_k = sum_i c_i beta_i``. ``r`` (K,), ``w`` (n,). Returns (K, n).
    """
    n = w.size
    k = np.arange(n)
    expo = k[:, None] - k[None, :]                      # k - i
    mask = expo >= 0
    pw = np.where(mask[None], np.asarray(r, dtype=float)[:, None, None] ** np.maximum(expo, 0)[None], 0.0)
    return np.einsum("k,bki->bi", w, pw)


def ewma_derivative_parts(th_sc, th_aa):
    """``D(a) = D_0 + sum_s a_s g_s`` for the two mediator EWMAs (document, Eq. ewma-derivative).

    Returns ``D0`` (K, 2) and the generators ``G`` (K, 12, 2) of the 12 decision
    times, in (d, t) order. Column 0 is the step-count EWMA, column 1 the
    anticipated-affect EWMA. Assumes no missing mediators.
    """
    th_sc, th_aa = np.atleast_2d(th_sc), np.atleast_2d(th_aa)
    c_sc = _propagation_weights(th_sc[:, _SC_LAG], _W_SC)          # (K, 12)
    c_aa = _propagation_weights(th_aa[:, _AA_LAG], _W_AA)          # (K, 6)
    D0 = np.column_stack([th_sc[:, _SC_Y] * c_sc.sum(1), th_aa[:, _AA_Y] * c_aa.sum(1)])
    G = np.zeros((th_sc.shape[0], _N_SC, 2))
    G[:, :, 0] = th_sc[:, [_SC_AY]] * c_sc
    G[:, 0::2, 1] = th_aa[:, [_AA_A0Y]] * c_aa                     # morning slots
    G[:, 1::2, 1] = th_aa[:, [_AA_A1Y]] * c_aa                     # afternoon slots
    return D0, G


def loop_gain_range(th_sc, th_aa, th_y):
    """Minimum and maximum of ``g^Y(a)`` over all action sequences ``a`` in {0,1}^12."""
    th_y = np.atleast_2d(th_y)
    D0, G = ewma_derivative_parts(th_sc, th_aa)
    coef = th_y[:, [_Y_SC, _Y_AA]]                                   # (K, 2)
    g0 = th_y[:, _CAE_AR1_COL] + np.einsum("kj,kj->k", D0, coef)
    c = np.einsum("ksj,kj->ks", G, coef)
    return g0 + np.minimum(c, 0).sum(1), g0 + np.maximum(c, 0).sum(1)


def stability_rows(th_sc, th_aa):
    """Rows ``l`` of the linear constraints ``|l^T theta^Y| <= g_bar``. Returns (K, R, 4).

    Row 0 is ``l_* = (0, 1, 0, 0)`` (coefficient of last week's CAE). The other
    rows are ``(0, 1, D^SC, D^AA)`` at the vertices of the polygon
    ``{(D^SC(a), D^AA(a)) : a in {0,1}^12}``; a linear function attains its
    extremes over all action sequences at these vertices. The polygon is a
    zonotope; its vertices are found from directions next to the normals of
    the generators (duplicates are kept; they do not change the region).
    """
    D0, G = ewma_derivative_parts(th_sc, th_aa)
    K = G.shape[0]
    normals = np.stack([-G[:, :, 1], G[:, :, 0]], axis=-1)          # (K, 12, 2)
    cos, sin = np.cos(_ROT), np.sin(_ROT)
    rot_p = np.stack([normals[..., 0] * cos - normals[..., 1] * sin,
                      normals[..., 0] * sin + normals[..., 1] * cos], axis=-1)
    rot_m = np.stack([normals[..., 0] * cos + normals[..., 1] * sin,
                      -normals[..., 0] * sin + normals[..., 1] * cos], axis=-1)
    U = np.concatenate([rot_p, rot_m, -rot_p, -rot_m], axis=1)       # (K, 48, 2)
    take = (np.einsum("kuj,ksj->kus", U, G) > 0).astype(float)       # (K, 48, 12)
    V = D0[:, None, :] + np.einsum("kus,ksj->kuj", take, G)          # (K, 48, 2)
    L = np.zeros((K, 1 + V.shape[1], 4))
    L[:, :, _CAE_AR1_COL] = 1.0
    L[:, 1:, _Y_SC] = V[:, :, 0]
    L[:, 1:, _Y_AA] = V[:, :, 1]
    return L


def in_stable_region(th_sc, th_aa, th_y, g_bar=G_BAR, tol=1e-9):
    """Boolean (K,): the region of Eq. (stable-region) in the document."""
    th_sc, th_aa, th_y = map(np.atleast_2d, (th_sc, th_aa, th_y))
    ok = (np.abs(th_sc[:, _SC_LAG]) <= g_bar + tol) & (np.abs(th_aa[:, _AA_LAG]) <= g_bar + tol)
    ok &= np.abs(th_y[:, _CAE_AR1_COL]) <= g_bar + tol
    gmin, gmax = loop_gain_range(th_sc, th_aa, th_y)
    return ok & (gmax <= g_bar + tol) & (gmin >= -g_bar - tol)


def _constrain_coordinate(theta_u, A_inv, j, g_bar):
    """Maximizer of the quadratic with coordinate ``j`` held in ``[-g, g]``."""
    if abs(theta_u[j]) <= g_bar:
        return theta_u, False
    c = np.sign(theta_u[j]) * g_bar
    return theta_u - A_inv[:, j] * (theta_u[j] - c) / A_inv[j, j], True


def _unique_rows(L, decimals=12):
    _, idx = np.unique(np.round(L, decimals), axis=0, return_index=True)
    return L[np.sort(idx)]


def _constrain_linear(theta_u, A, A_inv, L, g_bar, tol=1e-9, max_iter=200):
    """Minimizer of ``(theta - theta_u)^T A (theta - theta_u)`` s.t. ``|L theta| <= g``.

    Exact solution by least-distance programming (Lawson and Hanson, 1974,
    Ch. 23). With ``A = C C^T`` and ``z = C^T (theta - theta_u)`` the problem
    is ``min ||z||`` s.t. ``G' z >= h'``, which is solved by one non-negative
    least-squares problem. Unlike an active-set method, this is not affected
    by degenerate (linearly dependent) active constraints, which are common
    here because the vertex rows lie in a 3-dimensional affine subspace.
    The problem is always feasible (``theta = 0`` satisfies every bound).
    ``A_inv``, ``max_iter`` are not used (kept for the call signature).
    Returns ``(theta, constrained)``.
    """
    if np.all(np.abs(L @ theta_u) <= g_bar + tol):
        return theta_u, False
    L = _unique_rows(L)
    Gm = np.vstack([L, -L])                       # one-sided: Gm theta <= g_bar
    h = np.full(Gm.shape[0], g_bar)
    C = np.linalg.cholesky(A)
    W = np.linalg.solve(C, Gm.T).T                # Gm C^{-T}
    Gp = -W                                       # G' z >= h'
    hp = Gm @ theta_u - h
    scale = max(1.0, float(np.max(np.abs(hp))))   # conditioning of the NNLS
    E = np.vstack([Gp.T, hp[None, :] / scale])
    f = np.zeros(E.shape[0])
    f[-1] = 1.0
    u, _ = nnls(E, f, maxiter=50 * E.shape[1])
    r = E @ u - f
    if abs(r[-1]) < 1e-14:                        # numerically infeasible: keep 0
        return np.zeros_like(theta_u), True
    z = -scale * r[:-1] / r[-1]                   # undo the scaling of h'
    theta = theta_u + np.linalg.solve(C.T, z)
    # Remove round-off violations by a short shrink toward the feasible 0.
    viol = np.max(np.abs(L @ theta))
    if viol > g_bar:
        theta = theta * (g_bar / viol)
    return theta, True


def _truncated_std_normal(rng, lo, hi):
    """Vectorized draw from N(0, 1) truncated to [lo, hi] (inverse CDF)."""
    lo, hi = np.asarray(lo, dtype=float), np.asarray(hi, dtype=float)
    flip = lo > 0                         # work in the lower tail for accuracy
    a = np.where(flip, -hi, lo)
    b = np.where(flip, -lo, hi)
    pa, pb = ndtr(a), ndtr(b)
    u = pa + rng.uniform(size=a.shape) * (pb - pa)
    with np.errstate(divide="ignore"):
        x = ndtri(u)
    x = np.where(pb - pa > 0, x, b)       # no mass in double precision: nearest bound
    x = np.clip(x, a, b)
    return np.where(flip, -x, x)


def _draw_coordinate_truncated(rng, mean, cov, j, g_bar):
    """Draws from N(mean_k, cov_k) with coordinate ``j`` restricted to [-g, g].

    ``mean`` (K, p), ``cov`` (K, p, p). Coordinate ``j`` is drawn from its
    truncated marginal and the rest from the Gaussian conditional.
    """
    mean, cov = np.atleast_2d(mean), np.asarray(cov, dtype=float)
    if cov.ndim == 2:
        cov = np.broadcast_to(cov, (mean.shape[0],) + cov.shape)
    C = np.linalg.cholesky(cov)
    theta0 = mean + np.einsum("kij,kj->ki", C, rng.standard_normal(mean.shape))
    sd = np.sqrt(cov[:, j, j])
    r = mean[:, j] + sd * _truncated_std_normal(
        rng, (-g_bar - mean[:, j]) / sd, (g_bar - mean[:, j]) / sd)
    return theta0 + cov[:, :, j] * ((r - theta0[:, j]) / cov[:, j, j])[:, None]


def _log_normal_mass(a, b):
    """``log(Phi(b) - Phi(a))`` for ``a <= b`` elementwise, stable in both tails."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    flip = a > 0                                   # use the lower tail
    lo = np.where(flip, -b, a)
    hi = np.where(flip, -a, b)
    lhi, llo = log_ndtr(hi), log_ndtr(lo)
    with np.errstate(divide="ignore", invalid="ignore"):
        out = lhi + np.log1p(-np.exp(np.minimum(llo - lhi, 0.0)))
    return np.where(b > a, out, -np.inf)


def _u3_interval(L, u1, u2, g_bar):
    """Interval of ``u3`` allowed by ``|L theta| <= g`` given ``(u1, u2)`` (broadcast)."""
    a, b, c = L[:, 1], L[:, 2], L[:, 3]
    rest = u1[..., None] * a + u2[..., None] * b           # (..., R)
    with np.errstate(divide="ignore", invalid="ignore"):
        lo_r = np.where(c > 0, (-g_bar - rest) / c, (g_bar - rest) / c)
        hi_r = np.where(c > 0, (g_bar - rest) / c, (-g_bar - rest) / c)
    flat = np.abs(c) < 1e-12
    ok_flat = np.abs(rest) <= g_bar
    lo_r = np.where(flat, np.where(ok_flat, -np.inf, np.inf), lo_r)
    hi_r = np.where(flat, np.where(ok_flat, np.inf, -np.inf), hi_r)
    return lo_r.max(axis=-1), hi_r.min(axis=-1)


def _draw_grid_truncated(rng, mean, cov, L, g_bar, n_grid=_GRID_POINTS):
    """One draw from N(mean, cov) restricted to ``|L theta| <= g`` (``theta^Y``).

    The constraints involve ``u = theta[1:4]`` only (``L[:, 0] = 0``). Given
    ``(u1, u2)``, every constraint is linear in ``u3``, so the allowed values of
    ``u3`` form an interval ``[l, r]``. (1) ``(u1, u2)`` is drawn from its
    restricted marginal -- the Gaussian density of ``(u1, u2)`` times
    ``P(l <= u3 <= r | u1, u2)`` -- on a grid of ``n_grid x n_grid`` cells
    centred at the restricted mode, spanning six marginal standard deviations
    each way, with a uniform position within the chosen cell; (2) ``u3`` is
    drawn from its Gaussian conditional truncated to ``[l, r]``; (3) the
    intercept is drawn from its Gaussian conditional given ``u``. Exact up to
    the grid.
    """
    m, V = mean[1:4], cov[1:4, 1:4]
    sd = np.sqrt(np.diag(V))
    mode, _ = _constrain_linear(mean, np.linalg.inv(cov), cov, L, g_bar)
    half = 6.0 * sd[:2]
    lo1, hi1 = mode[1] - half[0], mode[1] + half[0]
    lo1, hi1 = max(lo1, -g_bar), min(hi1, g_bar)            # |u1| <= g (row l_*)
    lo2, hi2 = mode[2] - half[1], mode[2] + half[1]
    e1 = np.linspace(lo1, hi1, n_grid + 1)
    e2 = np.linspace(lo2, hi2, n_grid + 1)
    c1, c2 = 0.5 * (e1[1:] + e1[:-1]), 0.5 * (e2[1:] + e2[:-1])
    U1, U2 = np.meshgrid(c1, c2, indexing="ij")
    V12 = V[:2, :2]
    V12i = np.linalg.inv(V12)
    reg = V[2, :2] @ V12i                                     # u3 | u1, u2
    tau = np.sqrt(max(V[2, 2] - reg @ V[:2, 2], 1e-300))
    d = np.stack([U1 - m[0], U2 - m[1]], axis=-1)
    log_dens = -0.5 * np.einsum("...i,ij,...j->...", d, V12i, d)
    cond = m[2] + d @ reg
    l3, r3 = _u3_interval(L, U1, U2, g_bar)
    logw = log_dens + _log_normal_mass((l3 - cond) / tau, (r3 - cond) / tau)
    if not np.isfinite(logw).any():                          # numerically empty grid
        return mode
    w = np.exp(logw - logw[np.isfinite(logw)].max())
    w = np.where(np.isfinite(w), w, 0.0).ravel()
    cell = rng.choice(w.size, p=w / w.sum())
    i, j = divmod(cell, n_grid)
    u1 = rng.uniform(e1[i], e1[i + 1])
    u2 = rng.uniform(e2[j], e2[j + 1])
    l, r = _u3_interval(L, np.array(u1), np.array(u2), g_bar)
    if not l <= r:                                           # jitter left the region
        u1, u2 = c1[i], c2[j]
        l, r = _u3_interval(L, np.array(u1), np.array(u2), g_bar)
    cm = m[2] + reg @ np.array([u1 - m[0], u2 - m[1]])
    u3 = cm + tau * float(_truncated_std_normal(rng, np.array((l - cm) / tau), np.array((r - cm) / tau)))
    u = np.array([u1, u2, u3])
    # intercept | u
    Vi = np.linalg.inv(V)
    k0 = cov[0, 1:4] @ Vi
    mu0 = mean[0] + k0 @ (u - m)
    var0 = max(cov[0, 0] - k0 @ cov[1:4, 0], 0.0)
    return np.array([mu0 + np.sqrt(var0) * rng.standard_normal(), *u])


def _draw_gibbs_truncated(rng, mean, cov, L, g_bar, sweeps=_GIBBS_SWEEPS):
    """Gibbs fallback for a general restricted Gaussian (one member)."""
    C = np.linalg.cholesky(cov)
    M, c = L @ C, L @ mean
    th0, _ = _constrain_linear(mean, np.linalg.inv(cov), cov, L, g_bar)
    z = np.linalg.solve(C, mean + (th0 - mean) * (1.0 - 1e-9) - mean)
    for _ in range(sweeps):
        for i in range(z.size):
            rest = c + M @ z - M[:, i] * z[i]
            Mi = M[:, i]
            free = np.abs(Mi) < 1e-12
            Ms = np.where(free, 1.0, Mi)
            b1, b2 = (-g_bar - rest) / Ms, (g_bar - rest) / Ms
            lo = np.where(free, -np.inf, np.minimum(b1, b2)).max()
            hi = np.where(free, np.inf, np.maximum(b1, b2)).min()
            if lo <= hi:
                z[i] = float(_truncated_std_normal(rng, np.array(lo), np.array(hi)))
    return mean + C @ z


def _draw_linear_truncated(rng, mean, cov, L, g_bar, start=None):
    """Draws from N(mean_k, cov_k) restricted to ``|L_k theta| <= g``.

    ``mean`` (K, p), ``cov`` (K, p, p), ``L`` (K, r, p). Exact draws by
    rejection; a member still without an accepted draw after
    ``_REJECTION_ROUNDS`` rounds is drawn by ``_draw_grid_truncated`` (exact
    up to a grid) when the constraints involve coordinates 1--3 only, as for
    ``theta^Y``, and otherwise by a Gibbs sampler. ``start`` is ignored (kept
    for the call signature).
    """
    mean, cov, L = np.atleast_2d(mean), np.asarray(cov, dtype=float), np.asarray(L, dtype=float)
    if cov.ndim == 2:
        cov = np.broadcast_to(cov, (mean.shape[0],) + cov.shape)
    if L.ndim == 2:
        L = np.broadcast_to(L, (mean.shape[0],) + L.shape)
    K, p = mean.shape
    C = np.linalg.cholesky(cov)
    out = np.empty_like(mean)
    todo = np.arange(K)
    for _ in range(_REJECTION_ROUNDS):
        if todo.size == 0:
            return out
        theta = mean[todo] + np.einsum("kij,kj->ki", C[todo], rng.standard_normal((todo.size, p)))
        ok = np.all(np.abs(np.einsum("krj,kj->kr", L[todo], theta)) <= g_bar, axis=1)
        out[todo[ok]] = theta[ok]
        todo = todo[~ok]
    FALLBACK_COUNT[0] += int(todo.size)
    for k in todo:
        if p == 4 and np.allclose(L[k][:, 0], 0.0):
            out[k] = _draw_grid_truncated(rng, mean[k], cov[k], L[k], g_bar)
        else:
            out[k] = _draw_gibbs_truncated(rng, mean[k], cov[k], L[k], g_bar)
    return out


# ---------------------------------------------------------------------------
# One week of data
# ---------------------------------------------------------------------------
class WeekRecord:
    """Recorded data of the pair ``(Y_j, Y_{j+1})``: week-``j`` mediators, survey ``j+1``."""

    def __init__(self, pf_data, J, I, Y_next, tY_next):
        X_sc, X_aa = (np.asarray(x, dtype=float) for x in pf_data["X_MY_base"])
        D_sc, D_aa = (np.asarray(x, dtype=float) for x in pf_data["cae_delta_MY"])
        z_sc, z_aa = (np.asarray(x, dtype=float).ravel() for x in pf_data["M_Y_obs"])
        o_sc, o_aa = np.isfinite(z_sc), np.isfinite(z_aa)
        # Observed rows only: x(y) = B + y D, response z.
        self.B = {"SC": X_sc[o_sc], "AA": X_aa[o_aa]}
        self.D = {"SC": D_sc[o_sc], "AA": D_aa[o_aa]}
        self.z = {"SC": z_sc[o_sc], "AA": z_aa[o_aa]}
        self.bY = np.asarray(pf_data["X_Y_base"], dtype=float).ravel()
        self.dY = np.asarray(pf_data["cae_delta_Y"], dtype=float).ravel()
        self.J = int(J)
        self.I = int(I)
        self.revealed = bool(self.J == 1 and self.I == 1 and Y_next is not None)
        self.Y_next = float(Y_next) if self.revealed else np.nan
        self.has_tY = bool(self.J == 1 and tY_next is not None and np.isfinite(float(tY_next)))
        self.tY = float(tY_next) if self.has_tY else np.nan
        # Cross-products used by the expected statistics (member-independent).
        self.S = {}
        for m in ("SC", "AA"):
            B, D = self.B[m], self.D[m]
            self.S[m] = (B.T @ B, B.T @ D + D.T @ B, D.T @ D)
        b, d = self.bY, self.dY
        self.SY = (np.outer(b, b), np.outer(b, d) + np.outer(d, b), np.outer(d, d))
        # Perturbed responses of the online-EM members (set by the runtime).
        self.z_pert = None
        self.tY_pert = None
        self.Y_star = None


def filter_step(m, P, rec, th, s2, z=None, tY=None):
    """One filter step for all members.

    ``m, P`` (K,) are the moments of ``Y_j``; ``th`` holds (K, p) parameter
    arrays for "SC", "AA", "Y", "tY"; ``s2`` the four noise variances. ``z``
    optionally replaces the recorded mediator responses by (K, n) perturbed
    ones, and ``tY`` the recorded short score by a (K,) perturbed one. An
    observed full CAE is always used as recorded.

    Returns a dict with the filtered moments of ``Y_j`` after the mediators
    (``m1, P1``), the prediction (``a, v``), the smoothing gain ``G``, the
    moments of ``Y_{j+1}`` (``mp, Pp``) and the pair moments
    (``ms, Ps, cross``) of Eq. (kf-pair).
    """
    lam = np.zeros_like(m)
    eta = np.zeros_like(m)
    for name in ("SC", "AA"):
        B, D = rec.B[name], rec.D[name]
        if B.shape[0] == 0:
            continue
        c = th[name] @ B.T                      # (K, n)
        h = th[name] @ D.T
        resp = rec.z[name][None, :] if z is None else z[name]
        lam += np.sum(h * h, axis=1) / s2[name]
        eta += np.sum(h * (resp - c), axis=1) / s2[name]
    den = 1.0 + P * lam
    P1 = P / den
    m1 = m + P * (eta - lam * m) / den

    ar = th["Y"] @ rec.dY                       # coefficient of Y_j
    a = th["Y"] @ rec.bY + ar * m1
    v = ar * ar * P1 + s2["Y"]
    G = ar * P1 / v

    if rec.revealed:
        mp = np.full_like(m, rec.Y_next)
        Pp = np.zeros_like(m)
    elif rec.has_tY:
        c_t, d_t = th["tY"][:, 0], th["tY"][:, 1]
        S = d_t * d_t * v + s2["tY"]
        Gt = v * d_t / S
        obs = rec.tY if tY is None else tY
        mp = a + Gt * (obs - c_t - d_t * a)
        Pp = np.maximum(v - Gt * Gt * S, 0.0)
    else:
        mp, Pp = a, v

    ms = m1 + G * (mp - a)
    Ps = np.maximum(P1 + G * G * (Pp - v), 0.0)
    cross = ms * mp + G * Pp
    return {"m1": m1, "P1": P1, "a": a, "v": v, "G": G,
            "mp": mp, "Pp": Pp, "ms": ms, "Ps": Ps, "cross": cross}


def week_statistics(rec, y_prev, q_prev, y_next, q_next, cross, z=None, tY=None, Y_resp=None):
    """Regression statistics of one week for all members.

    ``y_prev, q_prev`` are the first and second moments of ``Y_j`` (or a drawn
    value and its square), ``y_next, q_next`` those of ``Y_{j+1}``, and
    ``cross`` the moment of the product. ``Y_resp`` (K,) replaces the
    transition response when the full CAE is observed (the perturbed
    ``Y + delta`` of online EM). Returns ``(C, h)`` dicts of (K, p, p) and
    (K, p) arrays.
    """
    K = y_prev.shape[0]
    C, h = {}, {}
    for name in ("SC", "AA"):
        S0, S1, S2 = rec.S[name]
        C[name] = (S0[None] + y_prev[:, None, None] * S1[None]
                   + q_prev[:, None, None] * S2[None])
        B, D = rec.B[name], rec.D[name]
        resp = (np.broadcast_to(rec.z[name][None, :], (K, rec.z[name].size))
                if z is None else z[name])
        h[name] = resp @ B + y_prev[:, None] * (resp @ D)
    S0, S1, S2 = rec.SY
    C["Y"] = S0[None] + y_prev[:, None, None] * S1[None] + q_prev[:, None, None] * S2[None]
    b, d = rec.bY, rec.dY
    if rec.revealed:
        resp = np.full(K, rec.Y_next) if Y_resp is None else Y_resp
        h["Y"] = (b[None, :] + y_prev[:, None] * d[None, :]) * resp[:, None]
    else:
        h["Y"] = y_next[:, None] * b[None, :] + cross[:, None] * d[None, :]
    C["tY"] = np.zeros((K, 2, 2))
    h["tY"] = np.zeros((K, 2))
    if rec.has_tY:
        C["tY"][:, 0, 0] = 1.0
        C["tY"][:, 0, 1] = C["tY"][:, 1, 0] = y_next
        C["tY"][:, 1, 1] = q_next
        obs = np.full(K, rec.tY) if tY is None else tY
        h["tY"][:, 0] = obs
        h["tY"][:, 1] = obs * y_next
    return C, h


# ---------------------------------------------------------------------------
# Runtime
# ---------------------------------------------------------------------------
class EnsembleBeliefRuntime:
    """Episode-level belief ensemble; drop-in for ``ParticleFilterRuntime``.

    After ``update_standard(k, ...)`` the shared arrays ``b_hat_hist[:k+1]`` and
    ``b_tilde_hist[:k+1]`` hold the recomputed summaries of weeks ``0..k`` (the
    values RLSVI trains on); ``b_hat_online[k]`` keeps the value available when
    week ``k`` was current. ``members_mean`` / ``members_sd`` (K, W) hold each
    member's belief for the member-wise coupling with RLSVI.
    """

    MODELS = ("SC", "AA", "Y", "tY")

    def __init__(self, agent, dataset, rng, method="em", K=100, g_bar=G_BAR):
        if method not in BELIEF_METHODS:
            raise ValueError(f"method must be one of {BELIEF_METHODS}, got {method!r}")
        self.agent = agent
        self.dataset = dataset
        self.rng = rng
        self.method = method
        self.K = int(K)
        self.W = int(agent.W)
        self.g_bar = float(g_bar)
        self.Y_1 = float(agent.Y_1)

        self.nu0 = {
            "SC": np.asarray(agent.nu_0_MY[0], dtype=float).ravel(),
            "AA": np.asarray(agent.nu_0_MY[1], dtype=float).ravel(),
            "Y": np.asarray(agent.nu_0_Y, dtype=float).ravel(),
            "tY": np.asarray(agent.nu_0_tilde_Y, dtype=float).ravel(),
        }
        self.Gamma0 = {
            "SC": np.asarray(agent.Gamma_0_MY[0], dtype=float),
            "AA": np.asarray(agent.Gamma_0_MY[1], dtype=float),
            "Y": np.asarray(agent.Gamma_0_Y, dtype=float),
            "tY": np.asarray(agent.Gamma_0_tilde_Y, dtype=float),
        }
        self.Gamma0_inv = {m: np.linalg.inv(G) for m, G in self.Gamma0.items()}
        s2_my = np.asarray(agent.sigma2_MY, dtype=float).ravel()
        self.s2 = {"SC": float(s2_my[0]), "AA": float(s2_my[1]),
                   "Y": float(agent.sigma2_Y), "tY": float(agent.sigma2_tilde_Y)}
        self.s2_init = dict(self.s2)

        # Prior draws in the stable region: prior centres (online EM) and the
        # initial parameters (both methods).
        self.xi = self._prior_draws()
        self.theta = {m: self.xi[m].copy() for m in self.MODELS}
        self.delta = np.zeros(self.K)            # CAE perturbation (online EM)
        self.records: list[WeekRecord] = []

        self.b_hat_hist = dataset.b_hat_hist
        self.b_tilde_hist = dataset.b_tilde_hist
        self.b_hat_hist[0] = self.Y_1
        self.b_tilde_hist[0] = 0.0
        self.b_hat_online = np.full(self.W, np.nan)
        self.b_tilde_online = np.full(self.W, np.nan)
        self.b_hat_online[0], self.b_tilde_online[0] = self.Y_1, 0.0
        self.members_mean = np.full((self.K, self.W), np.nan)
        self.members_sd = np.full((self.K, self.W), np.nan)
        self.members_mean[:, 0], self.members_sd[:, 0] = self.Y_1, 0.0
        self.sigma2_hist = np.full((self.W, 4), np.nan)
        self.theta_mean_hist = {
            m: np.full((self.W, self.nu0[m].size), np.nan) for m in self.MODELS
        }
        self.theta_sd_hist = {
            m: np.full((self.W, self.nu0[m].size), np.nan) for m in self.MODELS
        }
        self.n_constrained = np.zeros((self.W, 3), dtype=int)   # SC, AA, Y per week
        self._record_parameters(0)
        dataset.pf_result = self.export()
        dataset.belief_members = {"mean": self.members_mean, "sd": self.members_sd}

    # -- initialization ------------------------------------------------------
    def _prior_draws(self):
        K = self.K
        out = {m: np.empty((K, self.nu0[m].size)) for m in self.MODELS}
        out["tY"] = self.rng.multivariate_normal(self.nu0["tY"], self.Gamma0["tY"], size=K)
        todo = np.arange(K)
        for _ in range(_PRIOR_REJECTION_TRIES):
            if todo.size == 0:
                break
            for m in ("SC", "AA", "Y"):
                out[m][todo] = self.rng.multivariate_normal(
                    self.nu0[m], self.Gamma0[m], size=todo.size)
            ok = in_stable_region(out["SC"][todo], out["AA"][todo], out["Y"][todo], self.g_bar)
            todo = todo[~ok]
        if todo.size:                            # rare: sequential truncated draws
            n = todo.size
            for m, lag in (("SC", _SC_LAG), ("AA", _AA_LAG)):
                out[m][todo] = _draw_coordinate_truncated(
                    self.rng, np.tile(self.nu0[m], (n, 1)), self.Gamma0[m], lag, self.g_bar)
            out["Y"][todo] = _draw_linear_truncated(
                self.rng, np.tile(self.nu0["Y"], (n, 1)), self.Gamma0["Y"],
                stability_rows(out["SC"][todo], out["AA"][todo]), self.g_bar)
        return out

    # -- noise variances -----------------------------------------------------
    def _update_noise_variances(self):
        """Empirical-Bayes variances from the recorded data (Algorithm 5).

        Only observed responses are used. In the regressors, an unobserved CAE
        is replaced by its most recent belief mean. The initial value counts
        as ``EB_PRIOR_WEIGHT`` responses (see ``noise_variance``).
        """
        n = len(self.records)
        if n == 0:
            return
        ybar = np.asarray(self.b_hat_hist[:n + 1], dtype=float).copy()
        newest = self.records[-1]
        ybar[n] = newest.Y_next if newest.revealed else np.nan
        X = {m: [] for m in self.MODELS}
        y = {m: [] for m in self.MODELS}
        for j, rec in enumerate(self.records):
            for m in ("SC", "AA"):
                if rec.z[m].size:
                    X[m].append(rec.B[m] + ybar[j] * rec.D[m])
                    y[m].append(rec.z[m])
            if rec.revealed:                    # transition: observed full CAE
                X["Y"].append((rec.bY + ybar[j] * rec.dY)[None, :])
                y["Y"].append(np.array([rec.Y_next]))
            if rec.has_tY and np.isfinite(ybar[j + 1]):
                X["tY"].append(np.array([[1.0, ybar[j + 1]]]))
                y["tY"].append(np.array([rec.tY]))
        for m in self.MODELS:
            if X[m]:
                self.s2[m] = noise_variance(
                    np.vstack(X[m]), np.concatenate(y[m]),
                    self.nu0[m], self.Gamma0[m], self.s2_init[m],
                    fallback=self.s2[m])
        # Keep the agent's copies in step (read by reward-design code).
        self.agent.sigma2_MY = np.array([self.s2["SC"], self.s2["AA"]])
        self.agent.sigma2_Y = self.s2["Y"]
        self.agent.sigma2_tilde_Y = self.s2["tY"]

    # -- online EM: perturbed data ------------------------------------------
    def _perturb_newest(self, rec):
        K, rng = self.K, self.rng
        bar = {m: self.theta[m].mean(axis=0) for m in self.MODELS}
        rec.z_pert = {}
        for m in ("SC", "AA"):
            n = rec.z[m].size
            h = rec.D[m] @ bar[m]                 # sensitivity of each response to CAE
            eps = rng.normal(0.0, np.sqrt(self.s2[m]), size=(K, n))
            rec.z_pert[m] = rec.z[m][None, :] + self.delta[:, None] * h[None, :] + eps
        ar_bar = float(bar["Y"] @ rec.dY)
        delta_new = ar_bar * self.delta + rng.normal(0.0, np.sqrt(self.s2["Y"]), size=K)
        if rec.has_tY:
            shift = 0.0 if rec.revealed else bar["tY"][1] * delta_new
            rec.tY_pert = rec.tY + shift + rng.normal(0.0, np.sqrt(self.s2["tY"]), size=K)
        if rec.revealed:
            rec.Y_star = rec.Y_next + delta_new
            self.delta = np.zeros(K)              # restart at an observed full CAE
        else:
            self.delta = delta_new

    # -- statistics over the whole history ------------------------------------
    def _accumulate(self):
        """Regression statistics over the whole history (Eq. stats).

        Online EM: expectations under the one-step pair distributions of the
        filter run on the perturbed data with doubled variances. Sampling: one
        CAE trajectory per member drawn by forward filtering backward sampling
        (FFBS) on the recorded data.
        """
        K = self.K
        C = {m: np.zeros((K, self.nu0[m].size, self.nu0[m].size)) for m in self.MODELS}
        h = {m: np.zeros((K, self.nu0[m].size)) for m in self.MODELS}
        m = np.full(K, self.Y_1)
        P = np.zeros(K)
        em = self.method == "em"
        s2 = {k: 2.0 * v for k, v in self.s2.items()} if em else self.s2
        outs = []
        for rec in self.records:
            out = filter_step(
                m, P, rec, self.theta, s2,
                z=rec.z_pert if em else None,
                tY=rec.tY_pert if (em and rec.has_tY) else None,
            )
            if em:
                Cw, hw = week_statistics(
                    rec, out["ms"], out["ms"] ** 2 + out["Ps"],
                    out["mp"], out["mp"] ** 2 + out["Pp"], out["cross"],
                    z=rec.z_pert, tY=rec.tY_pert if rec.has_tY else None,
                    Y_resp=rec.Y_star if rec.revealed else None,
                )
                for name in self.MODELS:
                    C[name] += Cw[name]
                    h[name] += hw[name]
            else:
                outs.append(out)
            m, P = out["mp"], out["Pp"]
        if em:
            return C, h
        # FFBS: Y_n ~ N(m_n, P_n); then Y_j | Y_{j+1} ~ N(m_j^+ + G_j (Y_{j+1} - a_{j+1}),
        # P_j^+ - G_j^2 v_{j+1}) for j = n-1, ..., 0. Observed full CAEs have P = 0.
        n = len(outs)
        Y = np.empty((n + 1, K))
        Y[n] = outs[-1]["mp"] + np.sqrt(outs[-1]["Pp"]) * self.rng.standard_normal(K)
        for j in range(n - 1, -1, -1):
            o = outs[j]
            var = np.maximum(o["P1"] - o["G"] ** 2 * o["v"], 0.0)
            Y[j] = o["m1"] + o["G"] * (Y[j + 1] - o["a"]) + np.sqrt(var) * self.rng.standard_normal(K)
        for j, rec in enumerate(self.records):
            Cw, hw = week_statistics(rec, Y[j], Y[j] ** 2, Y[j + 1], Y[j + 1] ** 2, Y[j] * Y[j + 1])
            for name in self.MODELS:
                C[name] += Cw[name]
                h[name] += hw[name]
        return C, h

    # -- parameter update ------------------------------------------------------
    def _update_parameters(self, k):
        C, h = self._accumulate()
        em = self.method == "em"
        new = {}
        for name in ("SC", "AA", "tY", "Y"):      # Y last: it needs SC and AA
            s2 = self.s2[name]
            G0i = self.Gamma0_inv[name]
            A = G0i[None] + C[name] / s2
            centre = self.xi[name] if em else np.broadcast_to(self.nu0[name], self.xi[name].shape)
            rhs = centre @ G0i.T + h[name] / s2
            theta_u = np.linalg.solve(A, rhs[..., None])[..., 0]
            if name == "tY" and em:
                new[name] = theta_u
                continue
            A_inv = np.linalg.inv(A)
            A_inv = 0.5 * (A_inv + np.swapaxes(A_inv, 1, 2))
            L = stability_rows(new["SC"], new["AA"]) if name == "Y" else None
            lag = {"SC": _SC_LAG, "AA": _AA_LAG}.get(name)
            if em:
                out = theta_u.copy()
                if name == "Y":
                    bad = np.flatnonzero(np.any(
                        np.abs(np.einsum("kaj,kj->ka", L, theta_u)) > self.g_bar, axis=1))
                    for i in bad:
                        out[i], _ = _constrain_linear(theta_u[i], A[i], A_inv[i], L[i], self.g_bar)
                else:
                    bad = np.flatnonzero(np.abs(theta_u[:, lag]) > self.g_bar)
                    for i in bad:
                        out[i], _ = _constrain_coordinate(theta_u[i], A_inv[i], lag, self.g_bar)
                self.n_constrained[k, ("SC", "AA", "Y").index(name)] = bad.size
            elif name == "tY":
                Ch = np.linalg.cholesky(A_inv)
                out = theta_u + np.einsum("kij,kj->ki", Ch, self.rng.standard_normal(theta_u.shape))
            elif name == "Y":
                out = _draw_linear_truncated(self.rng, theta_u, A_inv, L, self.g_bar)
            else:
                out = _draw_coordinate_truncated(self.rng, theta_u, A_inv, lag, self.g_bar)
            new[name] = out
        self.theta = new

    # -- belief by refiltering -------------------------------------------------
    def _refilter(self, k):
        K = self.K
        m = np.full(K, self.Y_1)
        P = np.zeros(K)
        self.members_mean[:, 0], self.members_sd[:, 0] = self.Y_1, 0.0
        for j, rec in enumerate(self.records):
            out = filter_step(m, P, rec, self.theta, self.s2)
            m, P = out["mp"], out["Pp"]
            self.members_mean[:, j + 1] = m
            self.members_sd[:, j + 1] = np.sqrt(P)
        n = len(self.records)
        mean = self.members_mean[:, :n + 1].mean(axis=0)
        var = (self.members_sd[:, :n + 1] ** 2
               + (self.members_mean[:, :n + 1] - mean[None, :]) ** 2).mean(axis=0)
        self.b_hat_hist[:n + 1] = mean
        self.b_tilde_hist[:n + 1] = np.sqrt(np.maximum(var, 0.0))
        self.b_hat_hist[0], self.b_tilde_hist[0] = self.Y_1, 0.0
        for j, rec in enumerate(self.records):   # observed full CAE: exact
            if rec.revealed:
                self.b_hat_hist[j + 1], self.b_tilde_hist[j + 1] = rec.Y_next, 0.0
        self.b_hat_online[k] = self.b_hat_hist[k]
        self.b_tilde_online[k] = self.b_tilde_hist[k]

    def _record_parameters(self, k):
        self.sigma2_hist[k] = [self.s2[m] for m in self.MODELS]
        for m in self.MODELS:
            self.theta_mean_hist[m][k] = self.theta[m].mean(axis=0)
            self.theta_sd_hist[m][k] = self.theta[m].std(axis=0)

    # -- public ---------------------------------------------------------------
    def update_standard(self, k, packet, I_w):
        """Monday-night update of week ``k`` (week-``k-1`` mediators, survey ``k``)."""
        k = int(k)
        if k == 0:
            self.dataset.pf_result = self.export()
            return
        if len(self.records) != k - 1:
            raise RuntimeError(
                f"belief update for week {k} out of order: {len(self.records)} weeks recorded")
        J_w, Y_w, tY_w = outcome_from_packet(packet, I_w)
        rec = WeekRecord(packet.pf_data, J_w, I_w, Y_w, tY_w)
        self.records.append(rec)
        if getattr(self.agent, "update_sigma2_online", True):
            self._update_noise_variances()
        if self.method == "em":
            self._perturb_newest(rec)
        self._update_parameters(k)
        self._refilter(k)
        self._record_parameters(k)
        self.dataset.pf_result = self.export()

    def export(self):
        return {
            "method": f"ensemble_{self.method}",
            "K": self.K,
            "b_hat": self.b_hat_hist,
            "b_tilde": self.b_tilde_hist,
            "b_hat_online": self.b_hat_online,
            "b_tilde_online": self.b_tilde_online,
            "members_mean": self.members_mean,
            "members_sd": self.members_sd,
            "sigma2": self.sigma2_hist,
            "theta_mean": self.theta_mean_hist,
            "theta_sd": self.theta_sd_hist,
            "n_constrained": self.n_constrained,
            "y_hat": None,
            "v_hat": None,
        }
