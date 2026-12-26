"""Weekly update timing, the RL roster, and belief-state rows after a gap.

The weekly update (belief state, then RLSVI) runs on Monday night: the two
Monday decisions of week k use the week-(k-1) belief, perceived-utility value
and policy; Tuesday-Saturday use the week-k values. The stored training state
of a Monday decision keeps the week-k perceived-utility value.
"""
from pathlib import Path

import numpy as np
import pytest

import algorithm_helpers as ah
import experiment as ex
from agents.micro_query import MicroQueryAgent

ROOT = Path(__file__).resolve().parents[1]
PARAMS = ROOT / "env_para_ste0.5"
NWEEK = 5

RL_ARMS = [name for name in ah.EXPERIMENT_ALGORITHMS if name.startswith("rl_")]


@pytest.fixture()
def short_episode(monkeypatch):
    if not (PARAMS / "params_env_13.json").is_file():
        pytest.skip("env_para_ste0.5 not available")
    monkeypatch.setenv("USE_ESTIMATED_PRIORS", "0")
    monkeypatch.setenv("ADAPR_PRIOR_MODE", "saved")
    monkeypatch.setattr(ex, "NWEEK", NWEEK)
    monkeypatch.setattr(ex, "_PRIORS_CONFIGURED_FOR", None, raising=False)


def test_roster():
    assert ah.EXPERIMENT_ALGORITHMS == (
        "rl_v1_base_g09",
        "rl_v7_base_g05",
        "rl_v9_redist_cae_g09",
        "rl_v10_redist_cae_g0",
        "rl_v6_invariant_redistributed",
        "never_send",
        "always_send",
        "random_send",
    )
    assert set(ex.ALGORITHMS) == set(ah.EXPERIMENT_ALGORITHMS)
    kw = ex._ALGORITHM_RUNNERS["rl_v9_redist_cae_g09"].keywords
    assert kw["use_potential"] is False and kw["gamma_bar"] == 0.9
    kw0 = ex._ALGORITHM_RUNNERS["rl_v10_redist_cae_g0"].keywords
    assert kw0["use_potential"] is False and kw0["gamma_bar"] == 0.0
    assert kw0["noise_rho"] == 0.9
    assert "use_potential" not in ex._ALGORITHM_RUNNERS["rl_v6_invariant_redistributed"].keywords


def test_monday_uses_last_weeks_belief_and_policy(short_episode, monkeypatch):
    events = []
    seen = {}

    # Spy on the belief runtime in use (ensemble by default, PF with ADAPR_BELIEF=pf).
    runtime_cls = (ah.ParticleFilterRuntime if ex.BELIEF_METHOD == "pf"
                   else ex.EnsembleBeliefRuntime)
    orig_pf = runtime_cls.update_standard
    orig_rlsvi = MicroQueryAgent.update_rlsvi
    orig_act = MicroQueryAgent.act

    def pf(self, k, packet, I_w):
        events.append(("belief", int(k)))
        return orig_pf(self, k, packet, I_w)

    def rlsvi(self, k):
        events.append(("rlsvi", int(k)))
        return orig_rlsvi(self, k)

    def act(self, k, d, t, state):
        events.append(("act", int(k), int(d), int(t)))
        seen[(int(k), int(d), int(t))] = {
            "E_w": float(state["E_w"]),
            "b_hat_k": float(self.b_hat_hist[k]),
            "b_hat_prev": float(self.b_hat_hist[k - 1]) if k >= 1 else np.nan,
        }
        seen["agent"] = self
        return orig_act(self, k, d, t, state)

    monkeypatch.setattr(runtime_cls, "update_standard", pf)
    monkeypatch.setattr(MicroQueryAgent, "update_rlsvi", rlsvi)
    monkeypatch.setattr(MicroQueryAgent, "act", act)

    res, oenv = ex.ALGORITHMS["rl_v1_base_g09"][0](13, seed=7, params_dir=PARAMS)
    agent = seen["agent"]

    for k in range(1, NWEEK):
        if ("act", k, 1, 0) not in events:      # dropped out before Tuesday
            continue
        i_mon = events.index(("act", k, 0, 1))
        i_bel = events.index(("belief", k))
        i_rl = events.index(("rlsvi", k))
        i_tue = events.index(("act", k, 1, 0))
        assert i_mon < i_bel < i_rl < i_tue, (k, events)

        # Monday: the week-k belief does not exist yet; e-hat is last week's.
        for t in (0, 1):
            mon = seen[(k, 0, t)]
            assert np.isnan(mon["b_hat_k"])
            assert np.isfinite(mon["b_hat_prev"])
            assert mon["E_w"] == pytest.approx(oenv._agent_E_w(k - 1))
        # Tuesday on: week-k values.
        tue = seen[(k, 1, 0)]
        assert np.isfinite(tue["b_hat_k"])
        assert tue["E_w"] == pytest.approx(oenv._agent_E_w(k))
        # The training state of the Monday decision keeps the week-k value.
        assert agent.get_state(k, 0, 0)["E_w"] == pytest.approx(oenv._agent_E_w(k))

    # Monday probabilities are reproduced from last week's belief and policy.
    k = 2
    state = dict(agent.get_state(k, 0, 0))
    state["E_w"] = oenv._agent_E_w(k - 1)
    betas = agent.betas_store[k - 1]
    phi1 = ah.build_phi_action(agent.b_hat_hist[k - 1], agent.b_tilde_hist[k - 1], state, 0, 0, 1)
    phi0 = ah.build_phi_action(agent.b_hat_hist[k - 1], agent.b_tilde_hist[k - 1], state, 0, 0, 0)
    pi = ah.clip_prob(ah.ensemble_action_prob(phi1, phi0, betas), agent.epsilon_0)
    assert float(np.asarray(res["pi_A"])[k, 0, 0]) == pytest.approx(float(pi))


@pytest.mark.parametrize("name", RL_ARMS)
def test_every_rl_arm_runs_with_finite_belief(short_episode, name):
    # Seed 7 has disengaged days: before the belief-state rows used the
    # imputed context, the regressors after a gap were NaN and so was b_hat.
    res, oenv = ex.ALGORITHMS[name][0](13, seed=7, params_dir=PARAMS)
    last = NWEEK if not oenv.dropped_out else int(oenv._dropout_week) + 1
    assert np.all(np.isfinite(np.asarray(res["b_hat"], float)[:last]))
    pi = np.asarray(res["pi_A"], float)[1:last]
    assert np.all((pi[np.isfinite(pi)] >= 0.1 - 1e-12) & (pi[np.isfinite(pi)] <= 0.9 + 1e-12))
    assert np.asarray(res["A"]).shape == (NWEEK, ex.N_RL_DAYS, ex.N_RL_SLOTS)


def test_belief_rows_are_finite_after_a_gap(short_episode):
    _cfg, _env, oenv = ex._make_online_env(13, seed=3, params_dir=PARAMS, dropout_hazard_day=0.0)
    oenv._activity_status[:] = 0
    oenv._activity_status[2:5] = 1            # Wed-Fri of week 0 disengaged
    oenv._dropout_day_planned = -1
    oenv._reset_episode_state()
    for k in range(2):
        oenv.start_week(k, 1)
        for d in range(ex.N_RL_DAYS):
            oenv._ensure_day_started(k, d, oenv._day_idx(k, d))
            for t in range(oenv.K):
                oenv._generate_prior2hour_for_slot(k, d, t, oenv._day_idx(k, d), oenv._step_idx(k, d, t))
                oenv.get_context(k, d, t)
                oenv.step_action(k, d, t, 1, 1)
        oenv._finalize_week(k)
    # Saturday of week 0 follows the gap: yesterday's steps were not observed.
    sat_am = oenv._step_idx(0, 5, 0)
    assert np.all(np.isfinite(oenv._pf_foursc_row(sat_am)))
    assert np.all(np.isfinite(oenv._pf_antic_row(oenv._day_idx(0, 5))))
    pf = oenv.get_pf_data(1)
    for X in pf["X_MY_base"]:
        assert np.all(np.isfinite(np.asarray(X, float)))
