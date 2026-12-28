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

Output: ``comparisons/<name>_<timestamp>/`` with ``summary.md`` (one table
per testbed plus a cross-testbed table of differences from random) and
``results_long.csv``.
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
from algorithm_helpers import EXPERIMENT_ALGORITHMS, EXPERIMENT_ALGORITHM_LABELS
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
    """``{arm: {seed: dict}}`` from the newest folder of each seed under ``root``.

    Each dict holds ``cae`` (n_users, nweek) raw-scale realized CAE without
    the baseline, ``pi`` (n_users, nweek, 6, 2) and ``dropout_day``.
    """
    if not root.is_dir():
        return {}, None, f"missing folder {root}"
    run_dirs, reason = _latest_seed_batch_run_dirs(
        discover_run_dirs(root), n_seeds=n_seeds)
    if not run_dirs:
        return {}, None, f"no run folders in {root}"
    cfg = _load_config(run_dirs[0])
    pdir = resolve_denorm_params_dir(cfg.get("params_dir"), cli_params_dir=params_dir)
    out = {}
    for d in run_dirs:
        seed = _run_seed(d)
        for arm in arms:
            f = d / f"{arm}.npz"
            if not f.exists():
                continue
            with np.load(f) as z:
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


def summarize_testbed(arms, nweek):
    """Rows of the comparison table for one testbed (paired by seed)."""
    present = [a for a in ORDER if a in arms]
    seeds = sorted(set.intersection(*(set(arms[a]) for a in present))) if present else []
    if not seeds:
        return [], seeds
    cae_mean = {a: _per_seed(arms[a], seeds, lambda r: np.nanmean(r["cae"]))
                for a in present}
    rows = []
    for a in present:
        m, se = _mean_se(cae_mean[a])
        row = {"algorithm": a, "label": LABELS.get(a, a), "n_seeds": len(seeds),
               "mean_cae": m, "se_cae": se}
        for ref, key in ((NEVER, "never"), (RANDOM, "random"), (BASE, "base")):
            if ref in cae_mean and a != ref:
                d, dse = _mean_se(cae_mean[a] - cae_mean[ref])
            else:
                d, dse = np.nan, np.nan
            row[f"diff_vs_{key}"], row[f"se_diff_vs_{key}"] = d, dse
        # Send probability over the RL weeks (week 1 is randomized at 0.5).
        row["send_prob_rl_weeks"] = _mean_se(_per_seed(
            arms[a], seeds, lambda r: np.nanmean(r["pi"][:, 1:]) if r["pi"].shape[1] > 1
            else np.nan))[0]
        day = np.concatenate([arms[a][s]["dropout_day"] for s in seeds])
        row["dropout_by_end"] = float(np.mean((day > 0) & (day <= 7 * nweek)))
        rows.append(row)
    return rows, seeds


def _fmt(m, se, digits=3):
    if not np.isfinite(m):
        return "–"
    return f"{m:.{digits}f} ({se:.{digits}f})" if np.isfinite(se) else f"{m:.{digits}f}"


def testbed_markdown(name, rows, notes, checks, nweek=36):
    lines = [f"## {name}", ""]
    lines += [f"- {n}" for n in notes]
    if checks:
        worst = max(c["max_abs_diff"] for c in checks)
        status = "identical" if worst == 0 else f"max |difference| = {worst:.3g}"
        lines.append(f"- Benchmarks across settings: {status}")
    lines += ["",
              "| Algorithm | Mean CAE | Δ vs never | Δ vs random | Δ vs base RLSVI "
              f"| Send prob. (wk ≥ 2) | Dropout by wk {nweek} |",
              "|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(
            f"| {r['label']} | {_fmt(r['mean_cae'], r['se_cae'])} "
            f"| {_fmt(r['diff_vs_never'], r['se_diff_vs_never'])} "
            f"| {_fmt(r['diff_vs_random'], r['se_diff_vs_random'])} "
            f"| {_fmt(r['diff_vs_base'], r['se_diff_vs_base'])} "
            f"| {r['send_prob_rl_weeks']:.3f} | {100 * r['dropout_by_end']:.1f}% |")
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
    args = ap.parse_args(argv)

    cat = catalog()
    if args.layer is not None:
        idx = [i for i, s in enumerate(cat) if s.layer == args.layer]
    else:
        idx = list(args.testbed_index)
    tag = f"layer{args.layer}" if args.layer is not None else "testbeds_" + "-".join(map(str, idx))
    out = args.out / f"{tag}_{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    out.mkdir(parents=True, exist_ok=True)

    md = ["# Algorithm comparison", "",
          "Realized weekly CAE, raw 1–7 scale, all simulated weeks (baseline excluded). "
          "Entries are means across seeds with standard errors in parentheses; "
          "each seed is one simulated trial of 75 participants, and differences "
          "are paired by seed.", ""]
    long_rows, cross = [], {}
    for i in idx:
        spec = cat[i]
        name = _testbed_name(spec)
        loaded, notes, nweek = {}, [], None
        for setting, suffix in SETTINGS.items():
            root = args.project_root / f"{spec.results_root}{suffix}"
            arms = EXPERIMENT_ALGORITHMS if setting == "default" else (BASE, *BENCHMARKS)
            data, nw, note = load_setting(root, arms, args.n_seeds, args.params_dir)
            notes.append(note)
            if data:
                loaded[setting] = data
                nweek = nweek or nw
        merged, checks = merge_settings(loaded)
        rows, seeds = summarize_testbed(merged, nweek or 36)
        notes.append(f"seeds used (present for every algorithm): {len(seeds)}")
        print(f"[{i}] {name}: {len(rows)} algorithms, {len(seeds)} paired seeds")
        for c in checks:
            if c["max_abs_diff"] != 0:
                print(f"    WARNING: {c['benchmark']} differs between default and "
                      f"{c['setting']} (max |diff| {c['max_abs_diff']:.3g})")
        if not rows:
            notes.append("no results yet")
        md += testbed_markdown(f"Testbed {i}: {name}", rows, notes, checks, nweek or 36)
        for r in rows:
            long_rows.append({"testbed_index": i, "testbed": name, **r})
            cross.setdefault(r["label"], {})[i] = _fmt(r["diff_vs_random"],
                                                       r["se_diff_vs_random"])

    if len(idx) > 1 and cross:
        md += ["## Difference from random (p = 0.5), all testbeds", "",
               "| Algorithm | " + " | ".join(f"{i}: {_testbed_name(cat[i])}" for i in idx) + " |",
               "|---|" + "---|" * len(idx)]
        for a in ORDER:
            lab = LABELS[a]
            if lab in cross:
                md.append(f"| {lab} | " + " | ".join(cross[lab].get(i, "–") for i in idx) + " |")
        md.append("")

    (out / "summary.md").write_text("\n".join(md), encoding="utf-8")
    pd.DataFrame(long_rows).to_csv(out / "results_long.csv", index=False)
    print(f"Saved {out / 'summary.md'} and {out / 'results_long.csv'}")
    return out


if __name__ == "__main__":
    main()
