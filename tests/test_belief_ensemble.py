"""Belief ensemble: filter step, stable region, parameter updates, refiltering."""
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest
from scipy.optimize import minimize

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import belief_ensemble as be
from algorithm_helpers import (
    PF_THETA_ANTIC_NAMES,
    PF_THETA_FOURSC_NAMES,
    antic_cae_delta,
    fourSC_cae_delta,
)

P_SC, P_AA = len(PF_THETA_FOURSC_NAMES), len(PF_THETA_ANTIC_NAMES)
N_SC, N_AA = 12, 6
_AH = PF_THETA_FOURSC_NAMES.index("Ah")
_A0 = PF_THETA_ANTIC_NAMES.index("A0_morning")
_A1 = PF_THETA_ANTIC_NAMES.index("A1_afternoon")


# ---------------------------------------------------------------------------
# Synthetic data from the working models
# ---------------------------------------------------------------------------
def true_parameters():
    th_sc = np.zeros(P_SC)
    th_sc[0], th_sc[be._SC_LAG], th_sc[be._SC_Y], th_sc[_AH], th_sc[be._SC_AY] = 0.2, 0.3, 0.5, 0.3, 0.2
    th_aa = np.zeros(P_AA)
    th_aa[0], th_aa[be._AA_LAG], th_aa[be._AA_Y], th_aa[_A0], th_aa[be._AA_A0Y] = 0.1, 0.4, 0.6, 0.2, 0.1
    th_y = np.array([0.1, 0.5, 0.2, 0.2])
    th_ty = np.array([0.0, 1.0])
    return {"SC": th_sc, "AA": th_aa, "Y": th_y, "tY": th_ty}


def simulate_week(rng, y_prev, th, s2, miss=0.0):
    """One week of mediators and the next CAE; base rows have CAE columns at 0."""
    X_sc = np.zeros((N_SC, P_SC))
    z_sc = np.zeros(N_SC)
    lag = 0.0
    for i in range(N_SC):
        a = float(rng.integers(0, 2))
        X_sc[i, 0] = 1.0
        X_sc[i, be._SC_LAG] = lag
        X_sc[i, _AH] = a
        row = X_sc[i] + y_prev * fourSC_cae_delta(X_sc[i])
        z_sc[i] = row @ th["SC"] + np.sqrt(s2["SC"]) * rng.standard_normal()
        lag = z_sc[i]
    X_aa = np.zeros((N_AA, P_AA))
    z_aa = np.zeros(N_AA)
    lag = 0.0
    for i in range(N_AA):
        X_aa[i, 0] = 1.0
        X_aa[i, be._AA_LAG] = lag
        X_aa[i, _A0], X_aa[i, _A1] = float(rng.integers(0, 2)), float(rng.integers(0, 2))
        row = X_aa[i] + y_prev * antic_cae_delta(X_aa[i])
        z_aa[i] = row @ th["AA"] + np.sqrt(s2["AA"]) * rng.standard_normal()
        lag = z_aa[i]
    bY = np.array([1.0, 0.0, z_sc.mean(), z_aa.mean()])
    dY = np.array([0.0, 1.0, 0.0, 0.0])
    y_next = (bY + y_prev * dY) @ th["Y"] + np.sqrt(s2["Y"]) * rng.standard_normal()
    ty = th["tY"][0] + th["tY"][1] * y_next + np.sqrt(s2["tY"]) * rng.standard_normal()
    if miss > 0:
        z_sc[rng.uniform(size=N_SC) < miss] = np.nan
        z_aa[rng.uniform(size=N_AA) < miss] = np.nan
    pf_data = {
        "X_MY_base": [X_sc, X_aa],
        "cae_delta_MY": [np.array([fourSC_cae_delta(r) for r in X_sc]),
                         np.array([antic_cae_delta(r) for r in X_aa])],
        "M_Y_obs": [z_sc, z_aa],
        "X_Y_base": bY,
        "cae_delta_Y": dY,
    }
    return pf_data, y_next, ty


def make_agent(rng, W, prior_sd=1.0, centre=None):
    nu = centre or {"SC": np.zeros(P_SC), "AA": np.zeros(P_AA), "Y": np.zeros(4), "tY": np.zeros(2)}
    return SimpleNamespace(
        W=W, Y_1=0.5, rng=rng,
        nu_0_MY=[nu["SC"], nu["AA"]],
        Gamma_0_MY=[prior_sd ** 2 * np.eye(P_SC), prior_sd ** 2 * np.eye(P_AA)],
        sigma2_MY=[0.25, 0.25],
        nu_0_Y=nu["Y"], Gamma_0_Y=prior_sd ** 2 * np.eye(4), sigma2_Y=0.25,
        nu_0_tilde_Y=nu["tY"], Gamma_0_tilde_Y=prior_sd ** 2 * np.eye(2), sigma2_tilde_Y=0.25,
    )


def make_dataset(W):
    return SimpleNamespace(b_hat_hist=np.full(W, np.nan), b_tilde_hist=np.full(W, np.nan),
                           pf_result={})


def run_runtime(method, seed=0, W=12, K=40, I_pattern=None, J_pattern=None, prior_sd=1.0,
                centre=None, miss=0.1):
    rng = np.random.default_rng(seed)
    th, s2 = true_parameters(), {"SC": 0.25, "AA": 0.25, "Y": 0.25, "tY": 0.25}
    agent, ds = make_agent(rng, W, prior_sd, centre), make_dataset(W)
    rt = be.EnsembleBeliefRuntime(agent, ds, np.random.default_rng(seed + 1), method=method, K=K)
    y = np.full(W, np.nan)
    y[0] = agent.Y_1
    for k in range(1, W):
        pf_data, y[k], ty = simulate_week(rng, y[k - 1], th, s2, miss=miss)
        I = 1 if I_pattern is None else int(I_pattern[k])
        J = 1 if J_pattern is None else int(J_pattern[k])
        packet = SimpleNamespace(k=k, pf_data=pf_data, Y_prev=y[k], tY_prev=ty, J_w=J)
        rt.update_standard(k, packet, I)
    return rt, ds, y


# ---------------------------------------------------------------------------
# Filter step against a direct Gaussian computation
# ---------------------------------------------------------------------------
def _direct(rec, th, s2, m0, P0, case):
    """Condition the joint Gaussian of (Y_j, mediators, Y_{j+1}, tY) directly."""
    blocks, means = [], []
    for name in ("SC", "AA"):
        h = rec.D[name] @ th[name]
        c = rec.B[name] @ th[name]
        blocks.append((h, c, s2[name], rec.z[name]))
    H = np.concatenate([b[0] for b in blocks])
    c = np.concatenate([b[1] for b in blocks])
    R = np.diag(np.concatenate([np.full(b[0].size, b[2]) for b in blocks]))
    z = np.concatenate([b[3] for b in blocks])
    ar, c_y = th["Y"] @ rec.dY, th["Y"] @ rec.bY
    # State vector x = (Y_j, Y_{j+1}); observations: mediators (+ survey).
    mu = np.array([m0, c_y + ar * m0])
    S = np.array([[P0, ar * P0], [ar * P0, ar * ar * P0 + s2["Y"]]])
    Hm = np.column_stack([H, np.zeros_like(H)])
    obs_H, obs_c, obs_R, obs_z = [Hm], [c], [R], [z]
    if case == "tY":
        obs_H.append(np.array([[0.0, th["tY"][1]]]))
        obs_c.append(np.array([th["tY"][0]]))
        obs_R.append(np.array([[s2["tY"]]]))
        obs_z.append(np.array([rec.tY]))
    elif case == "Y":
        obs_H.append(np.array([[0.0, 1.0]]))
        obs_c.append(np.array([0.0]))
        obs_R.append(np.array([[1e-12]]))
        obs_z.append(np.array([rec.Y_next]))
    Ho, co, zo = np.vstack(obs_H), np.concatenate(obs_c), np.concatenate(obs_z)
    Ro = np.zeros((zo.size, zo.size))
    i = 0
    for r in obs_R:
        Ro[i:i + r.shape[0], i:i + r.shape[0]] = r
        i += r.shape[0]
    G = S @ Ho.T @ np.linalg.inv(Ho @ S @ Ho.T + Ro)
    mu_post = mu + G @ (zo - co - Ho @ mu)
    S_post = S - G @ Ho @ S
    return mu_post, S_post


@pytest.mark.parametrize("case,J,I", [("none", 0, 0), ("tY", 1, 0), ("Y", 1, 1)])
def test_filter_step_matches_direct_gaussian(case, J, I):
    rng = np.random.default_rng(3)
    th, s2 = true_parameters(), {"SC": 0.3, "AA": 0.2, "Y": 0.4, "tY": 0.1}
    pf_data, y_next, ty = simulate_week(rng, 0.7, th, s2, miss=0.2)
    rec = be.WeekRecord(pf_data, J, I, y_next if (J and I) else None, ty if J else None)
    thK = {m: th[m][None, :] for m in th}
    m0, P0 = 0.3, 0.6
    out = be.filter_step(np.array([m0]), np.array([P0]), rec, thK, s2)
    mu, S = _direct(rec, th, s2, m0, P0, case)
    assert out["ms"][0] == pytest.approx(mu[0], abs=1e-6)
    assert out["mp"][0] == pytest.approx(mu[1], abs=1e-6)
    assert out["Ps"][0] == pytest.approx(S[0, 0], abs=1e-6)
    assert out["Pp"][0] == pytest.approx(S[1, 1], abs=1e-6)
    assert out["cross"][0] == pytest.approx(S[0, 1] + mu[0] * mu[1], abs=1e-6)
    if case == "Y":
        assert out["mp"][0] == y_next and out["Pp"][0] == 0.0


def test_backward_conditional_of_sampling_variant():
    """Var(Y_j | Y_{j+1}, mediators) = P1 - G^2 v, mean m1 + G (y - a)."""
    rng = np.random.default_rng(5)
    th, s2 = true_parameters(), {"SC": 0.3, "AA": 0.2, "Y": 0.4, "tY": 0.1}
    pf_data, y_next, ty = simulate_week(rng, 0.7, th, s2)
    rec = be.WeekRecord(pf_data, 0, 0, None, None)
    out = be.filter_step(np.array([0.3]), np.array([0.6]), rec, {m: th[m][None] for m in th}, s2)
    _, S = _direct(rec, th, s2, 0.3, 0.6, "none")
    assert out["P1"][0] - out["G"][0] ** 2 * out["v"][0] == pytest.approx(
        S[0, 0] - S[0, 1] ** 2 / S[1, 1], abs=1e-9)
    assert out["G"][0] == pytest.approx(S[0, 1] / S[1, 1], abs=1e-9)


# ---------------------------------------------------------------------------
# Stable region
# ---------------------------------------------------------------------------
def _brute_force_gains(th_sc, th_aa, th_y):
    """g^Y(a) for all 4096 action sequences by the within-week recursion."""
    import itertools
    w_sc, w_aa = be._W_SC, be._W_AA
    out = []
    for a in itertools.product((0, 1), repeat=12):
        a = np.array(a, dtype=float)
        h, hs = 0.0, []
        for k in range(12):
            h = th_sc[be._SC_LAG] * h + th_sc[be._SC_Y] + a[k] * th_sc[be._SC_AY]
            hs.append(h)
        d_sc = float(np.dot(w_sc, hs))
        h, ha = 0.0, []
        for j in range(6):
            h = (th_aa[be._AA_LAG] * h + th_aa[be._AA_Y]
                 + a[2 * j] * th_aa[be._AA_A0Y] + a[2 * j + 1] * th_aa[be._AA_A1Y])
            ha.append(h)
        d_aa = float(np.dot(w_aa, ha))
        out.append(th_y[1] + th_y[2] * d_sc + th_y[3] * d_aa)
    return np.array(out)


def _random_params(rng):
    th = true_parameters()
    th_sc = th["SC"] + 0.4 * rng.standard_normal(P_SC)
    th_aa = th["AA"] + 0.4 * rng.standard_normal(P_AA)
    th_sc[be._SC_LAG] = rng.uniform(-0.9, 0.9)
    th_aa[be._AA_LAG] = rng.uniform(-0.9, 0.9)
    th_y = rng.standard_normal(4)
    return th_sc, th_aa, th_y


def test_loop_gain_range_matches_all_action_sequences():
    rng = np.random.default_rng(31)
    for _ in range(8):
        th_sc, th_aa, th_y = _random_params(rng)
        g = _brute_force_gains(th_sc, th_aa, th_y)
        gmin, gmax = be.loop_gain_range(th_sc, th_aa, th_y)
        assert gmin[0] == pytest.approx(g.min(), abs=1e-10)
        assert gmax[0] == pytest.approx(g.max(), abs=1e-10)
        # The vertex rows give the same extremes for any theta^Y.
        L = be.stability_rows(th_sc, th_aa)[0]
        vals = L[1:] @ th_y
        assert vals.max() == pytest.approx(g.max(), abs=1e-8)
        assert vals.min() == pytest.approx(g.min(), abs=1e-8)
        assert L[0] @ th_y == pytest.approx(th_y[1])


def test_steady_state_limit():
    """Without action effects and with r = 0, D^m equals the CAE coefficient."""
    th_sc, th_aa = np.zeros(P_SC), np.zeros(P_AA)
    th_sc[be._SC_Y], th_aa[be._AA_Y] = 0.5, 0.6
    D0, G = be.ewma_derivative_parts(th_sc, th_aa)
    assert np.allclose(D0, [[0.5, 0.6]]) and np.allclose(G, 0.0)


@pytest.mark.parametrize("seed", [1, 2, 3])
def test_constrained_minimizer_matches_numerical_qp(seed):
    rng = np.random.default_rng(seed)
    for _ in range(10):
        th_sc, th_aa, _ = _random_params(rng)
        L = be.stability_rows(th_sc, th_aa)[0]
        M = rng.standard_normal((4, 4))
        A = M @ M.T + 0.5 * np.eye(4)
        theta_u = rng.standard_normal(4) * 2.0
        theta, hit = be._constrain_linear(theta_u, A, np.linalg.inv(A), L, 0.95)
        assert np.all(np.abs(L @ theta) <= 0.95 + 1e-7)
        Lu = be._unique_rows(L)
        cons = [{"type": "ineq", "fun": lambda t, s=s, a=a: 0.95 - s * (Lu[a] @ t)}
                for a in range(Lu.shape[0]) for s in (-1.0, 1.0)]
        res = minimize(lambda t: (t - theta_u) @ A @ (t - theta_u), np.zeros(4),
                       constraints=cons, method="SLSQP", options={"ftol": 1e-12, "maxiter": 500})
        cost = (theta - theta_u) @ A @ (theta - theta_u)
        assert cost <= res.fun + 1e-5
        if not hit:
            assert np.allclose(theta, theta_u)


@pytest.mark.parametrize("rounds", [30, 0])       # 0 forces the Gibbs sampler
def test_truncated_draws_stay_in_region_and_match_rejection(rounds, monkeypatch):
    monkeypatch.setattr(be, "_REJECTION_ROUNDS", rounds)
    rng = np.random.default_rng(13)
    mean = np.array([0.1, 0.8, 0.3, -0.2])
    M = rng.standard_normal((4, 4))
    cov = 0.15 * (M @ M.T / 4 + 0.3 * np.eye(4))
    L = np.array([[0.0, 1.0, 0.0, 0.0], [0.0, 1.0, 0.6, 0.4], [0.0, 1.0, 0.9, 0.7]])
    n = 4000
    draws = be._draw_linear_truncated(rng, np.tile(mean, (n, 1)), cov, L, 0.95)
    assert np.all(np.abs(draws @ L.T) <= 0.95 + 1e-9)
    raw = rng.multivariate_normal(mean, cov, size=300000)
    keep = raw[np.all(np.abs(raw @ L.T) <= 0.95, axis=1)]
    assert keep.shape[0] > 2000
    se = keep.std(axis=0) / np.sqrt(n)
    assert np.all(np.abs(draws.mean(axis=0) - keep.mean(axis=0)) < 5 * se + 0.01)
    assert np.allclose(draws.std(axis=0), keep.std(axis=0), rtol=0.1)


def test_coordinate_truncated_draws_match_rejection():
    rng = np.random.default_rng(17)
    mean = np.array([0.2, 1.1, -0.4])
    M = rng.standard_normal((3, 3))
    cov = 0.2 * (M @ M.T / 3 + 0.3 * np.eye(3))
    n = 4000
    draws = be._draw_coordinate_truncated(rng, np.tile(mean, (n, 1)), cov, 1, 0.95)
    assert np.all(np.abs(draws[:, 1]) <= 0.95 + 1e-12)
    raw = rng.multivariate_normal(mean, cov, size=300000)
    keep = raw[np.abs(raw[:, 1]) <= 0.95]
    se = keep.std(axis=0) / np.sqrt(n)
    assert np.all(np.abs(draws.mean(axis=0) - keep.mean(axis=0)) < 5 * se)
    assert np.allclose(draws.std(axis=0), keep.std(axis=0), rtol=0.1)


def test_truncated_draws_when_the_mean_is_far_outside():
    rng = np.random.default_rng(19)
    mean = np.tile(np.array([0.0, 6.0, 1.0, 1.0]), (50, 1))
    cov = 0.05 * np.eye(4)
    L = np.array([[0.0, 1.0, 0.0, 0.0], [0.0, 1.0, 0.5, 0.5], [0.0, 1.0, 0.8, 0.1]])
    draws = be._draw_linear_truncated(rng, mean, cov, L, 0.95)
    assert np.isfinite(draws).all()
    assert np.all(np.abs(draws @ L.T) <= 0.95 + 1e-7)


def test_prior_draws_are_stable():
    rng = np.random.default_rng(1)
    rt = be.EnsembleBeliefRuntime(make_agent(rng, 5), make_dataset(5), rng, K=200)
    assert be.in_stable_region(rt.xi["SC"], rt.xi["AA"], rt.xi["Y"]).all()


# ---------------------------------------------------------------------------
# Runtime
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("method", be.BELIEF_METHODS)
def test_members_stay_in_stable_region(method):
    rt, _, _ = run_runtime(method, seed=2, W=10, I_pattern=np.zeros(10, dtype=int))
    assert be.in_stable_region(rt.theta["SC"], rt.theta["AA"], rt.theta["Y"], tol=1e-6).all()
    assert np.all(np.abs(rt.theta["Y"][:, 1]) <= be.G_BAR + 1e-6)   # CAE coefficient
    for k in range(3):                                                # all action sequences
        g = _brute_force_gains(rt.theta["SC"][k], rt.theta["AA"][k], rt.theta["Y"][k])
        assert np.abs(g).max() <= be.G_BAR + 1e-6
    for m in rt.MODELS:
        assert np.isfinite(rt.theta[m]).all()


@pytest.mark.parametrize("method", be.BELIEF_METHODS)
def test_observed_full_cae_is_the_belief(method):
    rt, ds, y = run_runtime(method, seed=4, W=8)
    assert np.allclose(ds.b_hat_hist, y)
    assert np.allclose(ds.b_tilde_hist, 0.0)
    assert np.allclose(rt.members_sd, 0.0)


@pytest.mark.parametrize("method", be.BELIEF_METHODS)
def test_belief_is_finite_and_refiltered_from_last_observed_cae(method):
    W = 12
    I = np.zeros(W, dtype=int)
    I[[4, 8]] = 1
    J = np.ones(W, dtype=int)
    J[[3, 6]] = 0
    rt, ds, y = run_runtime(method, seed=6, W=W, I_pattern=I, J_pattern=J)
    assert np.isfinite(ds.b_hat_hist).all() and np.isfinite(ds.b_tilde_hist).all()
    for k in (4, 8):
        assert ds.b_hat_hist[k] == pytest.approx(y[k]) and ds.b_tilde_hist[k] == 0.0
    assert np.all(ds.b_tilde_hist[[1, 2, 3, 5, 6, 7, 9, 10, 11]] > 0)
    # Mixture summaries equal the member moments.
    mean = rt.members_mean.mean(axis=0)
    var = (rt.members_sd ** 2 + (rt.members_mean - mean) ** 2).mean(axis=0)
    assert np.allclose(ds.b_hat_hist, mean) and np.allclose(ds.b_tilde_hist, np.sqrt(var))
    # The value available when each week was current is kept separately.
    assert np.isfinite(rt.b_hat_online).all()


@pytest.mark.parametrize("method", be.BELIEF_METHODS)
def test_earlier_weeks_are_recomputed_with_current_parameters(method):
    W = 10
    rt, ds, _ = run_runtime(method, seed=8, W=W, I_pattern=np.zeros(W, dtype=int))
    m, P = np.full(rt.K, rt.Y_1), np.zeros(rt.K)
    for j, rec in enumerate(rt.records):
        out = be.filter_step(m, P, rec, rt.theta, rt.s2)
        m, P = out["mp"], out["Pp"]
        assert np.allclose(rt.members_mean[:, j + 1], m)
    # Earlier weeks changed after they were first computed.
    assert not np.allclose(rt.b_hat_online[1:W - 1], ds.b_hat_hist[1:W - 1])


@pytest.mark.parametrize("method", be.BELIEF_METHODS)
def test_parameters_concentrate_near_truth(method):
    """Full survey in about half of the weeks, as in the trial.

    (With the short score only and a zero-mean prior the scale of the latent
    CAE is not identified, so that case is not a test of accuracy.)
    """
    W = 36
    I = (np.random.default_rng(99).uniform(size=W) < 0.5).astype(int)
    I[:2] = 1
    rt, ds, y = run_runtime(method, seed=10, W=W, K=60, I_pattern=I, miss=0.0)
    th = true_parameters()
    est_sc, est_aa = rt.theta["SC"].mean(axis=0), rt.theta["AA"].mean(axis=0)
    assert abs(est_sc[be._SC_LAG] - th["SC"][be._SC_LAG]) < 0.1
    assert abs(est_aa[be._AA_LAG] - th["AA"][be._AA_LAG]) < 0.15
    hidden = I[1:] == 0
    err = (ds.b_hat_hist[1:] - y[1:])[hidden]
    assert np.sqrt(np.mean(err ** 2)) < 0.75 * np.std(y)
    z = err / ds.b_tilde_hist[1:][hidden]
    assert np.mean(np.abs(z) < 1.96) > 0.75


def test_out_of_order_update_raises():
    rng = np.random.default_rng(0)
    rt = be.EnsembleBeliefRuntime(make_agent(rng, 6), make_dataset(6), rng, K=5)
    pf_data, y, ty = simulate_week(rng, 0.5, true_parameters(),
                                   {"SC": 0.25, "AA": 0.25, "Y": 0.25, "tY": 0.25})
    packet = SimpleNamespace(k=2, pf_data=pf_data, Y_prev=y, tY_prev=ty, J_w=1)
    with pytest.raises(RuntimeError):
        rt.update_standard(2, packet, 0)


@pytest.mark.parametrize("method", be.BELIEF_METHODS)
def test_belief_stays_bounded_without_surveys_or_mediators(method):
    """Disengaged participant: no survey and no mediator data for many weeks."""
    W = 30
    rng = np.random.default_rng(21)
    th, s2 = true_parameters(), {"SC": 0.25, "AA": 0.25, "Y": 0.25, "tY": 0.25}
    agent, ds = make_agent(rng, W), make_dataset(W)
    rt = be.EnsembleBeliefRuntime(agent, ds, np.random.default_rng(22), method=method, K=100)
    y = agent.Y_1
    for k in range(1, W):
        pf_data, y, ty = simulate_week(rng, y, th, s2)
        engaged = k <= 2
        if not engaged:
            pf_data["M_Y_obs"] = [np.full(N_SC, np.nan), np.full(N_AA, np.nan)]
        packet = SimpleNamespace(k=k, pf_data=pf_data, Y_prev=y, tY_prev=ty, J_w=int(engaged))
        rt.update_standard(k, packet, int(engaged))
    assert np.isfinite(ds.b_hat_hist).all()
    assert np.abs(rt.members_mean).max() < 100.0
    assert np.all(ds.b_tilde_hist[3:] > 0.3) and ds.b_tilde_hist.max() < 10.0
    for m in rt.MODELS:
        assert 1e-3 < rt.s2[m] < 1e3


def test_noise_variance_rule():
    rng = np.random.default_rng(5)
    X = rng.standard_normal((400, 3))
    y = X @ np.array([0.5, -0.3, 0.2]) + 0.3 * rng.standard_normal(400)
    mu, S = np.zeros(3), np.eye(3)
    assert be.noise_variance(X[:0], y[:0], mu, S, 0.7) == 0.7           # no response
    # A failed search keeps the previous estimate.
    assert be.noise_variance(X, y * np.nan, mu, S, 1.0, fallback=0.3) == 0.3
    assert be.noise_variance(X, y, mu, S, 1.0) == pytest.approx(0.09, rel=0.2)
    one = be.noise_variance(X[:1], y[:1] * 0.0, mu, S, 1.0)             # no collapse
    assert 0.3 < one < 1.0
    # No observed full or short score: those variances stay at the initial value.
    rt, _, _ = run_runtime("em", seed=3, W=4, I_pattern=np.zeros(4, dtype=int),
                           J_pattern=np.zeros(4, dtype=int))
    assert rt.s2["Y"] == 0.25 and rt.s2["tY"] == 0.25
    assert rt.s2["SC"] != 0.25


def test_ffbs_draws_have_the_smoothing_distribution():
    """Two-week case: the FFBS draw of Y_1 matches the exact smoothed moments."""
    rng = np.random.default_rng(41)
    th, s2 = true_parameters(), {"SC": 0.3, "AA": 0.2, "Y": 0.4, "tY": 0.1}
    agent, ds = make_agent(rng, 3), make_dataset(3)
    rt = be.EnsembleBeliefRuntime(agent, ds, np.random.default_rng(1), method="sampling", K=20000)
    rt.theta = {m: np.tile(th[m], (rt.K, 1)) for m in th}
    rt.s2 = dict(s2)
    y = 0.4
    for k in (1, 2):
        pf_data, y, ty = simulate_week(rng, y, th, s2)
        rt.records.append(be.WeekRecord(pf_data, 1, 0, None, ty))
    # Exact smoothed moments of Y_1 given everything (RTS smoother, scalar).
    o0 = be.filter_step(np.array([rt.Y_1]), np.array([0.0]), rt.records[0], {m: th[m][None] for m in th}, s2)
    o1 = be.filter_step(o0["mp"], o0["Pp"], rt.records[1], {m: th[m][None] for m in th}, s2)
    ms1 = o1["ms"][0]
    Ps1 = o1["Ps"][0]
    captured = {}
    orig = be.week_statistics

    def spy(rec, y_prev, q_prev, y_next, q_next, cross, **kw):
        captured.setdefault("prev", []).append(np.array(y_prev))
        return orig(rec, y_prev, q_prev, y_next, q_next, cross, **kw)

    be.week_statistics = spy
    try:
        rt._accumulate()
    finally:
        be.week_statistics = orig
    y1 = captured["prev"][1]           # draws of Y_1 (record 1 starts at Y_1)
    assert y1.mean() == pytest.approx(ms1, abs=4 * np.sqrt(Ps1 / rt.K) + 1e-3)
    assert y1.var() == pytest.approx(Ps1, rel=0.05)


def test_grid_draw_matches_rejection_when_most_mass_is_outside(monkeypatch):
    """Acceptance about 2%: the grid draw reproduces the restricted moments."""
    monkeypatch.setattr(be, "_REJECTION_ROUNDS", 0)
    rng = np.random.default_rng(51)
    th_sc, th_aa = true_parameters()["SC"].copy(), true_parameters()["AA"].copy()
    L = be.stability_rows(th_sc, th_aa)[0]
    mean = np.array([0.2, 0.9, 0.5, 0.4])
    M = rng.standard_normal((4, 4))
    cov = 0.06 * (M @ M.T / 4 + 0.5 * np.eye(4))
    n = 3000
    draws = be._draw_linear_truncated(rng, np.tile(mean, (n, 1)), cov, L, 0.95)
    assert np.all(np.abs(draws @ L.T) <= 0.95 + 1e-9)
    raw = rng.multivariate_normal(mean, cov, size=2_000_000)
    keep = raw[np.all(np.abs(raw @ L.T) <= 0.95, axis=1)]
    assert 0.005 < keep.shape[0] / raw.shape[0] < 0.2
    se = keep.std(axis=0) / np.sqrt(n)
    assert np.all(np.abs(draws.mean(axis=0) - keep.mean(axis=0)) < 5 * se + 0.005)
    assert np.allclose(draws.std(axis=0), keep.std(axis=0), rtol=0.08)
    corr_d = np.corrcoef(draws.T)[np.triu_indices(4, 1)]
    corr_k = np.corrcoef(keep.T)[np.triu_indices(4, 1)]
    assert np.allclose(corr_d, corr_k, atol=0.06)
