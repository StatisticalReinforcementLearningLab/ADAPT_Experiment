"""One comparison table of all algorithms across the three belief settings.

``run_array.sh`` writes one results folder per testbed and per setting:

    results_<testbed>_ensemble_em             default: 5 RL arms + 3 benchmarks
    results_<testbed>_ensemble_sampling       base RLSVI + benchmarks
    results_<testbed>_ensemble_em_memberwise  base RLSVI + benchmarks

``aggregate.py`` summarizes one folder at a time. This script merges the
three: it takes the eight arms of the default folder and adds base RLSVI
from the other two folders as "Base RLSVI + sampling belief" and "Base
RLSVI + member-wise", giving the ten algorithms of the document.

Seed ``s`` uses the same 75 simulated participants and the same environment
seeds in every folder, so all comparisons are paired by seed. The benchmark
arms are run in all three folders; their results must agree exactly, which
is checked and reported.

Outcome: realized weekly CAE on the raw 1-7 scale, weeks 1-36 (the pre-RL
baseline is excluded), as in ``aggregate.py``. For each seed, CAE is
averaged over participants and weeks; means and standard errors are then
taken across seeds (SE = sd / sqrt(n_seeds)), treating the seeds as
independent replicates of a 75-participant trial.

Usage (repository root)::

    python compare_arms.py --layer 1          # testbeds 0-5
    python compare_arms.py --testbed-index 2
    python compare_arms.py --layer 1 --n-seeds 1000
    python compare_arms.py --layer 1 --prior-mode loo   # PRIOR_MODE=loo runs
    python compare_arms.py --layer 1 --action-block no_c   # ACTION_BLOCK_C=0 runs
    python compare_arms.py --layer 1 --action-block main   # ACTION_BLOCK_MAIN=1 runs

Output: ``comparisons/<name>_<timestamp>/`` with ``summary.md`` (one table
per testbed with a diagnostic of the RL randomization probabilities, plus a
cross-testbed table of differences from random in STE units),
``results_long.csv``, ``policy_by_week.csv``, ``policy_spread.csv``,
``policy_direction.csv`` (does the policy of a participant type follow its
true benefit of sending), ``policy_by_type.csv``, ``cumulative_differences.csv``
and ``paper/`` (PDF figures and LaTeX tables, see ``paper_figures.py``).
"""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

from aggregate import (
    DEFAULT_N_SEEDS,
    _latest_seed_batch_run_dirs,
    _load_config,
    _run_seed,
    discover_run_dirs,
    resolve_denorm_params_dir,
)
import paper_figures
from algorithm_helpers import EXPERIMENT_ALGORITHMS
from testbed import catalog
from vani_env import denormalize_CAE

BASE = "rl_v1_base_g09"
NEVER = "never_send"
RANDOM = "random_send"
BENCHMARKS = ("never_send", "always_send", "random_send")
SAMPLING = "rl_v1_base_g09__sampling"
MEMBERWISE = "rl_v1_base_g09__memberwise"

# Results-folder suffix of each setting (run_array.sh, PRIOR_MODE=saved).
SETTINGS = {
    "default": "_ensemble_em",
    "sampling": "_ensemble_sampling",
    "memberwise": "_ensemble_em_memberwise",
}

ORDER = [
    "rl_v1_base_g09", "rl_v7_base_g05", "rl_v9_redist_cae_g09",
    "rl_v10_redist_cae_g0", "rl_v6_invariant_redistributed",
    SAMPLING, MEMBERWISE, "never_send", "always_send", "random_send",
]
LABELS = {
    "rl_v1_base_g09": "Base RLSVI (γ=0.9)",
    "rl_v7_base_g05": "Shorter-horizon RLSVI (γ=0.5)",
    "rl_v9_redist_cae_g09": "Redistributed CAE (γ=0.9)",
    "rl_v10_redist_cae_g0": "Redistributed CAE, one-week horizon (γ=0)",
    "rl_v6_invariant_redistributed": "Redistributed shaped CAE (γ=0.9)",
    SAMPLING: "Base RLSVI + sampling belief",
    MEMBERWISE: "Base RLSVI + member-wise",
    "never_send": "Never send",
    "always_send": "Always send",
    "random_send": "Random (p=0.5)",
}


def _testbed_name(spec) -> str:
    return spec.results_root[len("results_"):]


def load_setting(root: Path, arms, n_seeds: int, params_dir=None):
    """``{arm: {seed: dict}}`` from the run folders under ``root``.

    For each seed and each arm, the newest folder of that seed that contains
    the arm is used, so arms run in separate jobs (e.g. benchmarks added
    later) are combined. This is valid because an arm's trajectories depend
    only on the seed, not on the other arms run in the same job.

    Each dict holds ``cae`` (n_users, nweek) raw-scale realized CAE without
    the baseline, ``pi`` (n_users, nweek, 6, 2) and ``dropout_day``.
    """
    if not root.is_dir():
        return {}, None, f"missing folder {root}"
    all_dirs = [d for d in discover_run_dirs(root)
                if _run_seed(d) is not None and 0 <= _run_seed(d) < n_seeds]
    if not all_dirs:
        return {}, None, f"no run folders in {root}"
    _, reason = _latest_seed_batch_run_dirs(all_dirs, n_seeds=n_seeds)
    newest_first = sorted(all_dirs, key=lambda d: d.name, reverse=True)
    pick = {}                                    # (arm, seed) -> folder
    for d in newest_first:
        seed = _run_seed(d)
        for arm in arms:
            if (arm, seed) not in pick and (d / f"{arm}.npz").exists():
                pick[(arm, seed)] = d
    cfg = _load_config(newest_first[0])
    pdir = resolve_denorm_params_dir(cfg.get("params_dir"), cli_params_dir=params_dir)
    nweeks = {int(_load_config(d).get("nweek", cfg["nweek"])) for d in set(pick.values())}
    if len(nweeks) > 1:
        raise ValueError(f"{root}: run folders with different horizons {sorted(nweeks)}")
    out = {}
    for (arm, seed), d in sorted(pick.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        with np.load(d / f"{arm}.npz") as z:
            cae = denormalize_CAE(z["cae_runs"], params_dir=pdir)[0, :, 1:]
            out.setdefault(arm, {})[seed] = {
                "cae": np.asarray(cae, dtype=float),
                "pi": np.asarray(z["piA_runs"][0], dtype=float),
                "dropout_day": np.asarray(z["dropout_day"][0], dtype=int),
                "uids": np.asarray(z["run_uids"][0]) if "run_uids" in z.files else None,
            }
    return out, int(cfg["nweek"]), f"{root.name}: {reason}"


def merge_settings(loaded):
    """Ten arms keyed by name; benchmark agreement across settings."""
    arms = dict(loaded.get("default", {}))
    if BASE in loaded.get("sampling", {}):
        arms[SAMPLING] = loaded["sampling"][BASE]
    if BASE in loaded.get("memberwise", {}):
        arms[MEMBERWISE] = loaded["memberwise"][BASE]
    checks = []
    for setting in ("sampling", "memberwise"):
        for b in BENCHMARKS:
            ref, other = loaded.get("default", {}).get(b), loaded.get(setting, {}).get(b)
            if not ref or not other:
                continue
            common = sorted(set(ref) & set(other))
            if not common:
                continue
            diff = max(float(np.nanmax(np.abs(ref[s]["cae"] - other[s]["cae"])))
                       for s in common)
            checks.append({"setting": setting, "benchmark": b,
                           "n_seeds": len(common), "max_abs_diff": diff})
    return arms, checks


def _per_seed(arm_data, seeds, fn):
    return np.array([fn(arm_data[s]) for s in seeds], dtype=float)


def _mean_se(x):
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    if x.size == 0:
        return np.nan, np.nan
    se = float(np.std(x, ddof=1) / np.sqrt(x.size)) if x.size > 1 else np.nan
    return float(np.mean(x)), se


DAYS_PER_WEEK = 7          # calendar days per week in the simulator (incl. Sunday)
CLIP = 0.1                 # clipping level of the RL randomization probability
DIAG_WEEKS = (2, 4, 8, 12, 18, 24, 30, 36)
# Histogram of decision-level probabilities. The probability is a vote
# fraction k/B (B = 100), so bins of width 0.05 centred on multiples of 0.05
# each hold five possible values and the histogram has no binning artefacts.
PI_BINS = np.linspace(-0.025, 1.025, 22)
RL_ARMS = [a for a in ORDER if a not in BENCHMARKS]


def pre_dropout_mask(pi_shape, dropout_day):
    """True at decision times before permanent dropout.

    ``dropout_day`` is the 1-based calendar day on which dropout starts
    (``<= 0``: never), so decision ``(k, d)`` with 0-based calendar day
    ``7k + d`` is kept when ``7k + d < dropout_day - 1``.
    """
    n_u, n_w, n_d, n_t = pi_shape
    day = (np.arange(n_w)[:, None] * DAYS_PER_WEEK + np.arange(n_d)[None, :])
    day = np.broadcast_to(day[None, :, :, None], pi_shape)
    dd = np.asarray(dropout_day)[:, None, None, None]
    return (dd <= 0) | (day < dd - 1)


def _never_sd_by_uid(arms, seeds):
    """SD of the CAE total over all weeks under never-send, per participant type."""
    totals = {}
    for s in seeds:
        r = arms[NEVER][s]
        if r["uids"] is None:
            return None
        for u, g in zip(r["uids"], np.nansum(r["cae"], axis=1)):
            totals.setdefault(int(u), []).append(float(g))
    return {u: float(np.std(v, ddof=1)) for u, v in totals.items() if len(v) > 1}


def _std_diff_per_seed(arms, a, ref, seeds, sd):
    """Per seed: mean over participants of (G_a - G_ref) / sd_uid (STE units)."""
    out = []
    for s in seeds:
        ga = np.nansum(arms[a][s]["cae"], axis=1)
        gr = np.nansum(arms[ref][s]["cae"], axis=1)
        den = np.array([sd.get(int(u), np.nan) for u in arms[a][s]["uids"]])
        out.append(np.nanmean((ga - gr) / den))
    return np.asarray(out, dtype=float)


def _send_prob(r):
    """Mean recorded probability over pre-dropout decisions of weeks >= 2."""
    pi = r["pi"]
    if pi.shape[1] < 2:
        return np.nan
    m = pre_dropout_mask(pi.shape, r["dropout_day"])
    return float(np.nanmean(pi[:, 1:][m[:, 1:]]))


def summarize_testbed(arms, nweek):
    """Rows of the comparison table for one testbed (paired by seed)."""
    present = [a for a in ORDER if a in arms]
    seeds = sorted(set.intersection(*(set(arms[a]) for a in present))) if present else []
    if not seeds:
        return [], seeds
    cae_mean = {a: _per_seed(arms[a], seeds, lambda r: np.nanmean(r["cae"]))
                for a in present}
    sd = _never_sd_by_uid(arms, seeds) if NEVER in arms else None
    rows = []
    for a in present:
        m, se = _mean_se(cae_mean[a])
        row = {"algorithm": a, "label": LABELS.get(a, a), "n_seeds": len(seeds),
               "mean_cae": m, "se_cae": se}
        for ref, key in ((NEVER, "never"), (RANDOM, "random"), (BASE, "base")):
            ok = ref in cae_mean and a != ref
            d, dse = _mean_se(cae_mean[a] - cae_mean[ref]) if ok else (np.nan, np.nan)
            row[f"diff_vs_{key}"], row[f"se_diff_vs_{key}"] = d, dse
            if sd is not None and ok:
                z, zse = _mean_se(_std_diff_per_seed(arms, a, ref, seeds, sd))
            else:
                z, zse = np.nan, np.nan
            row[f"std_diff_vs_{key}"], row[f"se_std_diff_vs_{key}"] = z, zse
        row["send_prob_rl_weeks"] = _mean_se(_per_seed(arms[a], seeds, _send_prob))[0]
        day = np.concatenate([arms[a][s]["dropout_day"] for s in seeds])
        row["dropout_by_end"] = float(np.mean((day > 0) & (day <= 7 * nweek)))
        rows.append(row)
    return rows, seeds


def policy_diagnostics(arms, seeds, nweek):
    """Does the RL randomization probability move away from 0.5?

    Pre-dropout decisions only. Returns ``(weekly, spread, part_means)``: the weekly
    mean probability by algorithm, and for each algorithm the spread of
    participant-level mean probabilities over the last 12 weeks plus the
    share of decisions at the clipping bounds or at least 0.2 from 0.5.
    """
    weekly, spread, part_by_arm = [], [], {}
    last = max(1, nweek - 11)          # first week (1-based) of the last 12
    for a in RL_ARMS:
        if a not in arms:
            continue
        num = np.zeros(nweek)
        den = np.zeros(nweek)
        part_means, n_dec, n_clip, n_far = [], 0, 0, 0
        hist = np.zeros(len(PI_BINS) - 1)
        for s in seeds:
            r = arms[a][s]
            pi = r["pi"]
            m = pre_dropout_mask(pi.shape, r["dropout_day"])
            num += np.nansum(np.where(m, pi, 0.0), axis=(0, 2, 3))
            den += m.sum(axis=(0, 2, 3))
            rl = pi[:, 1:][m[:, 1:]]
            n_dec += rl.size
            n_clip += int(np.sum((rl <= CLIP + 1e-9) | (rl >= 1 - CLIP - 1e-9)))
            n_far += int(np.sum(np.abs(rl - 0.5) >= 0.2))
            hist += np.histogram(np.clip(rl, 0.0, 1.0), bins=PI_BINS)[0]
            tail_pi, tail_m = pi[:, last - 1:], m[:, last - 1:]
            cnt = tail_m.sum(axis=(1, 2, 3))
            tot = np.where(tail_m, tail_pi, 0.0).sum(axis=(1, 2, 3))
            part_means.extend((tot[cnt > 0] / cnt[cnt > 0]).tolist())
        wk = np.where(den > 0, num / np.maximum(den, 1), np.nan)
        for w in range(nweek):
            weekly.append({"algorithm": a, "week": w + 1, "mean_pi": float(wk[w]),
                           "n_decisions": int(den[w])})
        pm = np.asarray(part_means, dtype=float)
        part_by_arm[a] = pm
        spread.append({
            "algorithm": a, "label": LABELS[a],
            "n_participants": int(pm.size),
            "sd_participant_mean": float(np.std(pm, ddof=1)) if pm.size > 1 else np.nan,
            "q10": float(np.quantile(pm, 0.10)) if pm.size else np.nan,
            "q50": float(np.quantile(pm, 0.50)) if pm.size else np.nan,
            "q90": float(np.quantile(pm, 0.90)) if pm.size else np.nan,
            "share_at_clip": n_clip / n_dec if n_dec else np.nan,
            "share_far_from_half": n_far / n_dec if n_dec else np.nan,
            "hist": hist.tolist(),
        })
    return weekly, spread, part_by_arm


def _rank(x):
    return pd.Series(x).rank().to_numpy()


def direction_diagnostics(arms, seeds, nweek):
    """Is the RL policy of a participant type aligned with its true benefit?

    For each participant type ``u``, the benefit of sending is
    ``mean(G_always - G_never)`` over all draws of ``u``: the difference in
    the CAE total over all weeks on the raw 1-7 scale (positive means
    sending more is better). The standardized benefit (divided by the SD of
    the total under never-send) is kept in ``policy_by_type.csv``. For each RL arm, ``pi_u`` is the
    mean, over the draws of ``u``, of the participant's mean randomization
    probability in the last 12 weeks before dropout. A policy that learns the
    individual effect gives a positive correlation between ``pi_u`` and the
    benefit. ``share_between_types`` is the share of the variance of the
    draw-level mean probability explained by the participant type: near 0
    means the same type gets unrelated policies in different trials, i.e.
    the individual policy is mostly noise.
    """
    if NEVER not in arms or "always_send" not in arms:
        return [], []
    sd = _never_sd_by_uid(arms, seeds) or {}
    benefit = {}
    for s in seeds:
        ga = np.nansum(arms["always_send"][s]["cae"], axis=1)
        gn = np.nansum(arms[NEVER][s]["cae"], axis=1)
        for u, d in zip(arms[NEVER][s]["uids"], ga - gn):
            benefit.setdefault(int(u), []).append(float(d))
    benefit_std = {u: np.mean(v) / sd[u] for u, v in benefit.items() if sd.get(u, 0) > 0}
    benefit = {u: float(np.mean(v)) for u, v in benefit.items()}
    last = max(1, nweek - 11)
    rows, per_type = [], {}
    for a in RL_ARMS:
        if a not in arms:
            continue
        draw_pi = {}
        for s in seeds:
            r = arms[a][s]
            pi = r["pi"][:, last - 1:]
            m = pre_dropout_mask(r["pi"].shape, r["dropout_day"])[:, last - 1:]
            cnt = m.sum(axis=(1, 2, 3))
            tot = np.where(m, pi, 0.0).sum(axis=(1, 2, 3))
            for u, c, t in zip(r["uids"], cnt, tot):
                if c > 0:
                    draw_pi.setdefault(int(u), []).append(t / c)
        types = sorted(u for u in draw_pi if u in benefit and len(draw_pi[u]) > 1)
        if len(types) < 3:
            continue
        pi_u = np.array([np.mean(draw_pi[u]) for u in types])
        b_u = np.array([benefit[u] for u in types])
        allv = np.concatenate([draw_pi[u] for u in types])
        within = np.mean([np.var(draw_pi[u], ddof=1) for u in types])
        n_bar = np.mean([len(draw_pi[u]) for u in types])
        between = max(np.var(pi_u, ddof=1) - within / n_bar, 0.0)
        rows.append({
            "algorithm": a, "label": LABELS[a], "n_types": len(types),
            "corr_pearson": float(np.corrcoef(pi_u, b_u)[0, 1]),
            "corr_spearman": float(np.corrcoef(_rank(pi_u), _rank(b_u))[0, 1]),
            "slope": float(np.polyfit(b_u, pi_u, 1)[0]),
            "sd_type_mean_pi": float(np.std(pi_u, ddof=1)),
            "share_between_types": float(between / (between + within)),
            "n_draws": int(allv.size),
        })
        for u, p_, b in zip(types, pi_u, b_u):
            per_type.setdefault(u, {"uid": u, "benefit_always_vs_never": b,
                                    "benefit_std": benefit_std.get(u, np.nan)})[a] = p_
    return rows, list(per_type.values())


def between_type_share(values, uids):
    """Share of the variance of ``values`` explained by the participant type.

    One-way random-effects decomposition with unequal group sizes: the
    between-type variance is the variance of the type means minus the
    average within-type variance divided by the average group size.
    """
    groups = {}
    for v, u in zip(values, uids):
        if np.isfinite(v):
            groups.setdefault(int(u), []).append(float(v))
    groups = {u: g for u, g in groups.items() if len(g) > 1}
    if len(groups) < 3:
        return np.nan
    means = np.array([np.mean(g) for g in groups.values()])
    within = float(np.mean([np.var(g, ddof=1) for g in groups.values()]))
    n_bar = float(np.mean([len(g) for g in groups.values()]))
    between = max(float(np.var(means, ddof=1)) - within / n_bar, 0.0)
    return between / (between + within) if between + within > 0 else np.nan


def variance_decomposition(arms, seeds, rng_seed=0):
    """Where does the variation of the RL probability come from?

    Uses decisions of weeks >= 2 before dropout, Tuesday to Saturday only:
    RLSVI updates its parameters on Monday night, so within these days the
    parameters are fixed and the probability changes only with the state.
    Each simulated participant (one participant in one trial) is analysed on
    its own; the trials are pooled only when the sums of squares are added.

    Returns rows with the shares of the total variance that lie between
    simulated participants, between weeks of the same participant, and
    between decision times of the same week, plus two state contrasts that
    the action block can express directly: afternoon minus morning, and
    Saturday minus Tuesday-Friday. Each contrast is computed within a
    participant and summarized by its root mean square across participants
    (it counts a shift common to everyone and shifts that differ between
    participants), next to its value under a null that randomly relabels the
    morning/afternoon decisions of each day (sign flip) or the Saturday of
    each week. A ratio near 1 means the contrast is no larger than the
    day-to-day variation of the probability. ``*_between_type`` is the share
    of the variance of a participant's contrast explained by the participant
    type: a true state-dependent effect of a type gives the same contrast in
    every trial, so this share is large; a contrast learned from noise gives
    a share near 0.
    """
    rng = np.random.default_rng(rng_seed)
    rows = []
    for a in RL_ARMS:
        if a not in arms:
            continue
        sx = sxx = n = a_uw = a_u = 0.0
        slot, slot0, sat, sat0 = [], [], [], []
        slot_u, sat_u = [], []
        for s in seeds:
            r = arms[a][s]
            pi_all = r["pi"]
            m_all = pre_dropout_mask(pi_all.shape, r["dropout_day"])
            pi, m = pi_all[:, 1:, 1:6, :], m_all[:, 1:, 1:6, :]      # wk >= 2, Tue-Sat
            x = np.where(m, pi, 0.0)
            n_uw = m.sum(axis=(2, 3)).astype(float)
            s_uw = x.sum(axis=(2, 3))
            n_u, s_u = n_uw.sum(axis=1), s_uw.sum(axis=1)
            sx += x.sum()
            sxx += (x * x).sum()
            n += m.sum()
            a_uw += np.sum(np.where(n_uw > 0, s_uw ** 2 / np.maximum(n_uw, 1), 0.0))
            a_u += np.sum(np.where(n_u > 0, s_u ** 2 / np.maximum(n_u, 1), 0.0))
            # Afternoon minus morning, days with both decisions observed.
            both = m[..., 0] & m[..., 1]
            d = np.where(both, pi[..., 1] - pi[..., 0], 0.0)
            nd = both.sum(axis=(1, 2))
            flip = rng.choice((-1.0, 1.0), size=d.shape)
            ok = nd >= 10
            slot.extend((d.sum(axis=(1, 2))[ok] / nd[ok]).tolist())
            slot_u.extend(np.asarray(r["uids"])[ok].tolist())
            slot0.extend(((d * flip).sum(axis=(1, 2))[ok] / nd[ok]).tolist())
            # Saturday minus Tuesday-Friday, weeks with Saturday and >= 1 other day.
            day_n = m.sum(axis=3)
            day_pi = np.where(day_n > 0, x.sum(axis=3) / np.maximum(day_n, 1), np.nan)
            obs = day_n > 0                                          # (U, W, 5)

            def week_diff(k):
                tgt = np.take_along_axis(day_pi, k[..., None], axis=2)[..., 0]
                tgt_obs = np.take_along_axis(obs, k[..., None], axis=2)[..., 0]
                others = obs.copy()
                np.put_along_axis(others, k[..., None], False, axis=2)
                o_mean = np.where(others, np.nan_to_num(day_pi), 0.0).sum(axis=2) / \
                    np.maximum(others.sum(axis=2), 1)
                valid = tgt_obs & (others.sum(axis=2) > 0)
                return np.where(valid, tgt - o_mean, np.nan), valid

            k_sat = np.full(obs.shape[:2], 4)
            k_rand = rng.integers(0, 5, size=obs.shape[:2])
            for k, store in ((k_sat, sat), (k_rand, sat0)):
                wd, valid = week_diff(k)
                nv = valid.sum(axis=1)
                okw = nv >= 5
                store.extend((np.nansum(wd, axis=1)[okw] / nv[okw]).tolist())
                if store is sat:
                    sat_u.extend(np.asarray(r["uids"])[okw].tolist())
        if n == 0:
            continue
        grand2 = sx * sx / n
        ss_tot = sxx - grand2
        ss_between = a_u - grand2
        ss_week = a_uw - a_u
        ss_within = sxx - a_uw

        def rms(v):
            v = np.asarray(v, dtype=float)
            return float(np.sqrt(np.mean(v * v))) if v.size else np.nan

        rows.append({
            "algorithm": a, "label": LABELS[a], "n_decisions": int(n),
            "sd_pi": float(np.sqrt(ss_tot / n)),
            "share_between_participants": float(ss_between / ss_tot),
            "share_between_weeks": float(ss_week / ss_tot),
            "share_within_week": float(ss_within / ss_tot),
            "pm_minus_am_mean": float(np.mean(slot)) if slot else np.nan,
            "pm_minus_am_rms": rms(slot), "pm_minus_am_rms_null": rms(slot0),
            "sat_minus_weekday_mean": float(np.mean(sat)) if sat else np.nan,
            "sat_minus_weekday_rms": rms(sat), "sat_minus_weekday_rms_null": rms(sat0),
            "pm_minus_am_between_type": between_type_share(slot, slot_u),
            "sat_minus_weekday_between_type": between_type_share(sat, sat_u),
        })
    return rows


def _fmt(m, se, digits=4):
    if not np.isfinite(m):
        return "–"
    return f"{m:.{digits}f} ({se:.{digits}f})" if np.isfinite(se) else f"{m:.{digits}f}"


def testbed_markdown(name, rows, notes, checks, nweek=36, weekly=(), spread=(),
                     direction=(), variance=()):
    lines = [f"## {name}", ""]
    lines += [f"- {n}" for n in notes]
    if checks:
        worst = max(c["max_abs_diff"] for c in checks)
        status = "identical" if worst == 0 else f"max |difference| = {worst:.3g}"
        lines.append(f"- Benchmarks across settings: {status}")
    lines += ["",
              "| Algorithm | Mean CAE | Δ vs never | Δ vs random | Δ vs base RLSVI "
              "| Δ vs never (STE units) | Δ vs random (STE units) "
              f"| Send prob. (wk ≥ 2, before dropout) | Dropout by wk {nweek} |",
              "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(
            f"| {r['label']} | {_fmt(r['mean_cae'], r['se_cae'], 3)} "
            f"| {_fmt(r['diff_vs_never'], r['se_diff_vs_never'])} "
            f"| {_fmt(r['diff_vs_random'], r['se_diff_vs_random'])} "
            f"| {_fmt(r['diff_vs_base'], r['se_diff_vs_base'])} "
            f"| {_fmt(r['std_diff_vs_never'], r['se_std_diff_vs_never'], 3)} "
            f"| {_fmt(r['std_diff_vs_random'], r['se_std_diff_vs_random'], 3)} "
            f"| {r['send_prob_rl_weeks']:.3f} | {100 * r['dropout_by_end']:.1f}% |")
    if spread:
        wks = [w for w in DIAG_WEEKS if w <= nweek]
        wk = {(d["algorithm"], d["week"]): d["mean_pi"] for d in weekly}
        lines += ["", "**RL randomization probability (before dropout)**", "",
                  "| Algorithm | " + " | ".join(f"wk {w}" for w in wks)
                  + f" | SD of participant means (wk {max(1, nweek - 11)}–{nweek}) "
                  "| 10% / 50% / 90% | At clip bounds | ≥ 0.2 from 0.5 |",
                  "|---|" + "---|" * (len(wks) + 4)]
        for d in spread:
            a = d["algorithm"]
            lines.append(
                f"| {d['label']} | " + " | ".join(f"{wk.get((a, w), np.nan):.3f}" for w in wks)
                + f" | {d['sd_participant_mean']:.3f} "
                f"| {d['q10']:.2f} / {d['q50']:.2f} / {d['q90']:.2f} "
                f"| {100 * d['share_at_clip']:.1f}% | {100 * d['share_far_from_half']:.1f}% |")
    if direction:
        n_t = direction[0]["n_types"]
        lines += ["", f"**Does the policy follow the true benefit? ({n_t} participant types, "
                  f"weeks {max(1, nweek - 11)}–{nweek})**", "",
                  "Benefit of a type: always − never, difference in the CAE total over all "
                  "weeks (raw 1–7 scale). Mean π of a type: "
                  "averaged over its draws. Between-type share: share of the variance of a "
                  "participant's mean π explained by the type (near 0 = the same type gets "
                  "unrelated policies in different trials).", "",
                  "| Algorithm | Corr. (Pearson) | Corr. (Spearman) | Slope of π on benefit "
                  "| SD of type means | Between-type share |",
                  "|---|---|---|---|---|---|"]
        for d in direction:
            lines.append(
                f"| {d['label']} | {d['corr_pearson']:.2f} | {d['corr_spearman']:.2f} "
                f"| {d['slope']:.3f} | {d['sd_type_mean_pi']:.3f} "
                f"| {d['share_between_types']:.2f} |")
    if variance:
        lines += ["", "**Where does the variation of π come from? (weeks ≥ 2, Tuesday–Saturday, "
                  "before dropout; parameters are fixed within these days)**", "",
                  "Shares of the variance of π. Contrasts are computed within each simulated "
                  "participant; RMS is their root mean square across participants, and null "
                  "RMS is the same after randomly relabelling morning/afternoon or Saturday "
                  "(ratio near 1: no systematic contrast). Between-type: share of the variance "
                  "of a participant's contrast explained by the participant type (near 0: the "
                  "same type gets unrelated contrasts in different trials).", "",
                  "| Algorithm | SD of π | Between participants | Between weeks | Within week "
                  "| PM − AM: mean / RMS / null RMS / between-type "
                  "| Sat − Tue–Fri: mean / RMS / null RMS / between-type |",
                  "|---|---|---|---|---|---|---|"]
        for d in variance:
            lines.append(
                f"| {d['label']} | {d['sd_pi']:.3f} "
                f"| {100 * d['share_between_participants']:.0f}% "
                f"| {100 * d['share_between_weeks']:.0f}% "
                f"| {100 * d['share_within_week']:.0f}% "
                f"| {d['pm_minus_am_mean']:.3f} / {d['pm_minus_am_rms']:.3f} / "
                f"{d['pm_minus_am_rms_null']:.3f} / {d['pm_minus_am_between_type']:.2f} "
                f"| {d['sat_minus_weekday_mean']:.3f} / {d['sat_minus_weekday_rms']:.3f} / "
                f"{d['sat_minus_weekday_rms_null']:.3f} / "
                f"{d['sat_minus_weekday_between_type']:.2f} |")
    lines.append("")
    return lines


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--layer", type=int, choices=(1, 2))
    g.add_argument("--testbed-index", type=int, nargs="+")
    ap.add_argument("--project-root", type=Path, default=Path("."),
                    help="folder that contains the results_* folders")
    ap.add_argument("--n-seeds", type=int, default=DEFAULT_N_SEEDS,
                    help="use the newest folder of each seed 0..N-1 (default 300)")
    ap.add_argument("--params-dir", type=Path, default=None,
                    help="folder with std_params.json, if config paths are stale")
    ap.add_argument("--out", type=Path, default=Path("comparisons"))
    ap.add_argument("--no-figures", action="store_true",
                    help="skip the paper figures and LaTeX tables")
    ap.add_argument("--activity", choices=("on", "off"), default="on",
                    help="off: runs with the engagement process turned off")
    ap.add_argument("--nweek", type=int, default=36,
                    help="horizon of the runs; folders of other horizons end in _w<N>")
    ap.add_argument("--action-block", choices=("full", "no_c", "main"), default="full",
                    help="no_c: ACTION_BLOCK_C=0 runs; main: ACTION_BLOCK_MAIN=1 runs")
    ap.add_argument("--prior-mode", choices=("saved", "loo"), default="saved",
                    help="loo: read the PRIOR_MODE=loo folders (suffix _loo_...)")
    args = ap.parse_args(argv)

    cat = catalog()
    if args.layer is not None:
        idx = [i for i, s in enumerate(cat) if s.layer == args.layer]
    else:
        idx = list(args.testbed_index)
    tag = f"layer{args.layer}" if args.layer is not None else "testbeds_" + "-".join(map(str, idx))
    if args.activity == "off":
        tag += "_gapoff"
    if args.nweek != 36:
        tag += f"_w{args.nweek}"
    if args.action_block != "full":
        tag += f"_{args.action_block}"
    if args.prior_mode == "loo":
        tag += "_loo"
    out = args.out / f"{tag}_{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    out.mkdir(parents=True, exist_ok=True)

    md = ["# Algorithm comparison", "",
          "Realized weekly CAE, raw 1–7 scale, all simulated weeks (baseline excluded). "
          "Entries are means across seeds with standard errors in parentheses; "
          "each seed is one simulated trial of 75 participants, and differences "
          "are paired by seed. STE units: each participant's difference in the "
          "CAE total over all weeks is divided by the SD of that total under "
          "never-send for the same participant type, then averaged (the scale "
          "of the STE). Send probabilities use decisions before permanent "
          "dropout only.", ""]
    long_rows, cross, weekly_rows, spread_rows = [], {}, [], []
    direction_rows, type_rows, variance_rows = [], [], []
    P = {"cum": {}, "weekly": {}, "part": {}, "spread": {}, "direction": {},
         "types": {}, "variance": {}, "testbeds": []}
    nweek_all = 36
    for i in idx:
        spec = cat[i] if args.activity == "on" else cat[i].with_activity("off")
        name = _testbed_name(spec)
        loaded, notes, nweek = {}, [], None
        for setting, suffix in SETTINGS.items():
            pm = "_loo" if args.prior_mode == "loo" else ""
            ab = {"full": "", "no_c": "_no_action_c", "main": "_action_main"}[args.action_block]
            wk = f"_w{args.nweek}" if args.nweek != 36 else ""
            root = args.project_root / f"{spec.results_root}{wk}{ab}{pm}{suffix}"
            arms = EXPERIMENT_ALGORITHMS if setting == "default" else (BASE, *BENCHMARKS)
            data, nw, note = load_setting(root, arms, args.n_seeds, args.params_dir)
            notes.append(note)
            if data:
                loaded[setting] = data
                nweek = nweek or nw
        merged, checks = merge_settings(loaded)
        rows, seeds = summarize_testbed(merged, nweek or 36)
        weekly, spread, part = (policy_diagnostics(merged, seeds, nweek or 36)
                                if seeds else ([], [], {}))
        if seeds:
            P["cum"][i] = paper_figures.cum_series(merged, seeds)
            P["weekly"][i], P["part"][i], P["spread"][i] = weekly, part, spread
        nweek_all = nweek or nweek_all
        direction, per_type = (direction_diagnostics(merged, seeds, nweek or 36)
                               if seeds else ([], []))
        if seeds:
            P["direction"][i], P["types"][i] = direction, per_type
            P["testbeds"].append((i, paper_figures.testbed_title(spec)))
        variance = variance_decomposition(merged, seeds) if seeds else []
        P["variance"][i] = variance
        for d in variance:
            variance_rows.append({"testbed_index": i, "testbed": name, **d})
        notes.append(f"seeds used (present for every algorithm): {len(seeds)}")
        print(f"[{i}] {name}: {len(rows)} algorithms, {len(seeds)} paired seeds")
        for c in checks:
            if c["max_abs_diff"] != 0:
                print(f"    WARNING: {c['benchmark']} differs between default and "
                      f"{c['setting']} (max |diff| {c['max_abs_diff']:.3g})")
        if not rows:
            notes.append("no results yet")
        md += testbed_markdown(f"Testbed {i}: {name}", rows, notes, checks,
                               nweek or 36, weekly, spread, direction, variance)
        for d in direction:
            direction_rows.append({"testbed_index": i, "testbed": name, **d})
        for d in per_type:
            type_rows.append({"testbed_index": i, "testbed": name, **d})
        for d in weekly:
            weekly_rows.append({"testbed_index": i, "testbed": name, **d})
        for d in spread:
            spread_rows.append({"testbed_index": i, "testbed": name, **d})
        for r in rows:
            long_rows.append({"testbed_index": i, "testbed": name, **r})
            cross.setdefault(r["label"], {})[i] = _fmt(r["std_diff_vs_random"],
                                                       r["se_std_diff_vs_random"], 3)

    if len(idx) > 1 and cross:
        md += ["## Difference from random (p = 0.5) in STE units, all testbeds", "",
               "| Algorithm | " + " | ".join(f"{i}: {_testbed_name(cat[i])}" for i in idx) + " |",
               "|---|" + "---|" * len(idx)]
        for a in ORDER:
            lab = LABELS[a]
            if lab in cross:
                md.append(f"| {lab} | " + " | ".join(cross[lab].get(i, "–") for i in idx) + " |")
        md.append("")

    (out / "summary.md").write_text("\n".join(md), encoding="utf-8")
    pd.DataFrame(long_rows).to_csv(out / "results_long.csv", index=False)
    pd.DataFrame(weekly_rows).to_csv(out / "policy_by_week.csv", index=False)
    pd.DataFrame([{k: v for k, v in d.items() if k != "hist"} for d in spread_rows]
                 ).to_csv(out / "policy_spread.csv", index=False)
    pd.DataFrame([{"testbed_index": d["testbed_index"], "algorithm": d["algorithm"],
                   "bin_left": float(PI_BINS[k]), "bin_right": float(PI_BINS[k + 1]),
                   "count": int(c)}
                  for d in spread_rows for k, c in enumerate(d.get("hist", []))]
                 ).to_csv(out / "policy_histogram.csv", index=False)
    pd.DataFrame(direction_rows).to_csv(out / "policy_direction.csv", index=False)
    pd.DataFrame(type_rows).to_csv(out / "policy_by_type.csv", index=False)
    pd.DataFrame(variance_rows).to_csv(out / "policy_variance.csv", index=False)
    pd.DataFrame([{"testbed_index": i, **r} for i, rows_ in P["cum"].items()
                  for r in rows_]).to_csv(out / "cumulative_differences.csv", index=False)
    if P["testbeds"] and not args.no_figures:
        paper = paper_figures.make_all(
            out, P["testbeds"], cat, long_rows=long_rows, cum=P["cum"],
            weekly=P["weekly"], part_means=P["part"], types=P["types"],
            direction=P["direction"], spread=P["spread"], nweek=nweek_all,
            variance=P["variance"])
        print(f"Saved paper figures and tables in {paper}")
    print(f"Saved {out / 'summary.md'} and {out / 'results_long.csv'}")
    return out


if __name__ == "__main__":
    main()
