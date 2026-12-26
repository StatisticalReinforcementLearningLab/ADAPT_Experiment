"""Member-wise coupling of the belief ensemble with RLSVI."""
from pathlib import Path

import numpy as np
import pytest

import algorithm_helpers as ah
import experiment as ex
import memberwise as mw
from agents.micro_query import MicroQueryAgent
from agents.micro_query_reward_design import MicroQueryRewardDesignAgent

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
    monkeypatch.setattr(ex, "BELIEF_METHOD", "ensemble_em")


def _run_and_capture(monkeypatch, name, cls, seed=11):
    """Run one episode and return (results, env, agent)."""
    seen = {}
    orig = cls.act

    def act(self, k, d, t, state):
        seen["agent"] = self
        return orig(self, k, d, t, state)

    monkeypatch.setattr(cls, "act", act)
    res, oenv = ex.ALGORITHMS[name][0](13, seed=seed, params_dir=PARAMS)
    return res, oenv, seen["agent"]


def test_feature_map_is_affine_in_the_belief(short_episode, monkeypatch):
    _, _, agent = _run_and_capture(monkeypatch, "rl_v1_base_g09", MicroQueryAgent)
    state = agent.get_state(2, 3, 1)
    for a in (0, 1):
        f0, fh, ft = mw.affine_parts(state, 3, 1, a)
        for bh, bt in ((0.7, 0.2), (-1.3, 2.5)):
            assert np.allclose(f0 + bh * fh + bt * ft,
                               ah.build_phi_action(bh, bt, state, 3, 1, a))


def _tile_mixture(agent):
    """Belief members all equal to the mixture summaries."""
    ds = agent.dataset
    B = int(agent.B)
    return {"mean": np.tile(np.asarray(ds.b_hat_hist, float), (B, 1)),
            "sd": np.tile(np.asarray(ds.b_tilde_hist, float), (B, 1))}


def test_identical_members_reproduce_the_plugin_update(short_episode, monkeypatch):
    _, oenv, agent = _run_and_capture(monkeypatch, "rl_v1_base_g09", MicroQueryAgent)
    if oenv.dropped_out:
        pytest.skip("participant dropped out in the short episode")
    k = 3
    eval_b, sel_b, z_prev = agent.betas_store[2], agent.betas_store[1], agent.z_store[2]
    Phi, targets = ah.build_rl_training_data(
        k, agent.dataset.A_hist, agent.b_hat_hist, agent.b_tilde_hist,
        eval_b, sel_b, agent.gamma_dt, agent.get_state)
    s2 = ah.empirical_bayes_sigma2_ensemble(Phi, targets, agent.mu_0_rl, agent.Sigma_0_rl, 1.0)
    plug, _ = ah.compute_rlsvi_betas(
        Phi, targets, agent.mu_0_rl, agent.Sigma_0_rl, s2, agent.gamma_bar,
        z_prev, np.random.default_rng(5))

    agent.dataset.belief_members = _tile_mixture(agent)
    # Noise variance: the same estimate (a 1-D numerical optimum).
    agent.rng, agent.sigma2_rl = np.random.default_rng(5), 1.0
    _, _, s2_m = agent._memberwise_update(k, eval_b, sel_b, z_prev, agent.gamma_bar)
    assert s2_m == pytest.approx(s2, rel=1e-4)
    # Posterior and perturbation: identical given the noise variance.
    agent.rng, agent.sigma2_rl = np.random.default_rng(5), s2
    monkeypatch.setattr(agent, "update_sigma2_q_online", False)
    member, _, _ = agent._memberwise_update(k, eval_b, sel_b, z_prev, agent.gamma_bar)
    assert np.allclose(np.stack(member), np.stack(plug), atol=1e-7)

    # Same for the action probability.
    state = agent.get_state(k, 2, 0)
    p1 = ah.build_phi_action(agent.b_hat_hist[k], agent.b_tilde_hist[k], state, 2, 0, 1)
    p0 = ah.build_phi_action(agent.b_hat_hist[k], agent.b_tilde_hist[k], state, 2, 0, 0)
    assert agent._memberwise_pi(k, state, 2, 0, plug) == pytest.approx(
        ah.clip_prob(ah.ensemble_action_prob(p1, p0, plug), agent.epsilon_0))


def test_identical_members_reproduce_the_plugin_update_with_redistribution(
        short_episode, monkeypatch):
    _, oenv, agent = _run_and_capture(
        monkeypatch, "rl_v9_redist_cae_g09", MicroQueryRewardDesignAgent)
    if oenv.dropped_out:
        pytest.skip("participant dropped out in the short episode")
    k = 3
    eval_b, sel_b, z_prev = agent.betas_store[2], agent.betas_store[1], agent.z_store[2]
    daily, eta = agent.daily_eta_store[k], agent.eta_store[k]
    Phi, targets = agent._redistributed_training_data(k, eval_b, sel_b, daily, eta)
    s2 = ah.empirical_bayes_sigma2_ensemble(Phi, targets, agent.mu_0_rl, agent.Sigma_0_rl, 1.0)
    plug, _ = ah.compute_rlsvi_betas(
        Phi, targets, agent.mu_0_rl, agent.Sigma_0_rl, s2, agent.gamma_bar,
        z_prev, np.random.default_rng(5))

    agent.dataset.belief_members = _tile_mixture(agent)
    rewards = np.array([agent._week_slot_rewards(kp, daily, eta) for kp in range(k)])
    agent.rng, agent.sigma2_rl = np.random.default_rng(5), 1.0
    _, _, s2_m = agent._memberwise_update(
        k, eval_b, sel_b, z_prev, agent.gamma_bar, slot_rewards=rewards)
    assert s2_m == pytest.approx(s2, rel=1e-4)
    agent.rng, agent.sigma2_rl = np.random.default_rng(5), s2
    monkeypatch.setattr(agent, "update_sigma2_q_online", False)
    member, _, _ = agent._memberwise_update(
        k, eval_b, sel_b, z_prev, agent.gamma_bar, slot_rewards=rewards)
    assert np.allclose(np.stack(member), np.stack(plug), atol=1e-7)


@pytest.mark.parametrize("name", RL_ARMS)
def test_every_rl_arm_runs_memberwise(short_episode, monkeypatch, name):
    monkeypatch.setattr(ex, "COUPLING", "memberwise")
    res, oenv = ex.ALGORITHMS[name][0](13, seed=7, params_dir=PARAMS)
    last = NWEEK if not oenv.dropped_out else int(oenv._dropout_week) + 1
    pi = np.asarray(res["pi_A"], float)[1:last]
    assert np.isfinite(pi).any()
    assert np.all((pi[np.isfinite(pi)] >= 0.1 - 1e-12) & (pi[np.isfinite(pi)] <= 0.9 + 1e-12))
    betas = np.asarray(res["betas"], float)
    assert np.isfinite(betas[1:last]).all()
    assert res["pf"]["members_mean"].shape[0] == ex.B_ENSEMBLES


def test_memberwise_differs_from_plugin(short_episode, monkeypatch):
    res_p, _ = ex.ALGORITHMS["rl_v1_base_g09"][0](13, seed=7, params_dir=PARAMS)
    monkeypatch.setattr(ex, "COUPLING", "memberwise")
    res_m, _ = ex.ALGORITHMS["rl_v1_base_g09"][0](13, seed=7, params_dir=PARAMS)
    assert not np.allclose(np.asarray(res_p["pi_A"], float)[2:],
                           np.asarray(res_m["pi_A"], float)[2:], equal_nan=True)


def test_memberwise_needs_the_ensemble(short_episode, monkeypatch):
    monkeypatch.setattr(ex, "COUPLING", "memberwise")
    monkeypatch.setattr(ex, "BELIEF_METHOD", "pf")
    with pytest.raises(RuntimeError):
        ex.ALGORITHMS["rl_v1_base_g09"][0](13, seed=7, params_dir=PARAMS)
