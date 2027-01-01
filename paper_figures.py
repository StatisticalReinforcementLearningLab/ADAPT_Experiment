"""Paper figures (PDF) and LaTeX tables (booktabs) for ``compare_arms.py``.

Called by ``compare_arms.py`` with per-testbed summaries only, so it never
holds the trial-level arrays of more than one testbed. Writes into
``<out>/paper/``:

    fig_cum_vs_never.pdf     cumulative CAE difference from never-send
    fig_cum_vs_random.pdf    cumulative CAE difference from random (RL only)
    fig_pi_by_week.pdf       mean randomization probability by week (RL)
    fig_pi_spread.pdf        participant mean probability, last 12 weeks (RL)
    fig_pi_hist.pdf          decision-level probabilities, weeks >= 2 (RL)
    fig_direction.pdf        type-level probability against true benefit
    tab_diff_random.tex      difference from random, STE units (tabular only)
    tab_policy_diag.tex      policy diagnostics (tabular only)
    tab_variance.tex         variance shares of the probability (tabular only)

Tables contain only the ``tabular`` environment so the caption and label
can be written in the paper. They need ``\\usepackage{booktabs}``.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

RL = [
    "rl_v1_base_g09", "rl_v7_base_g05", "rl_v9_redist_cae_g09",
    "rl_v10_redist_cae_g0", "rl_v6_invariant_redistributed",
    "rl_v1_base_g09__sampling", "rl_v1_base_g09__memberwise",
]
BENCH = ["never_send", "always_send", "random_send"]

SHORT = {
    "rl_v1_base_g09": "Base RLSVI",
    "rl_v7_base_g05": r"Shorter horizon ($\gamma=0.5$)",
    "rl_v9_redist_cae_g09": "Redistributed CAE",
    "rl_v10_redist_cae_g0": r"Redistributed CAE ($\gamma=0$)",
    "rl_v6_invariant_redistributed": "Redistributed shaped CAE",
    "rl_v1_base_g09__sampling": "Base + sampling belief",
    "rl_v1_base_g09__memberwise": "Base + member-wise",
    "never_send": "Never send",
    "always_send": "Always send",
    "random_send": r"Random ($p=0.5$)",
}
COLOR = {
    "rl_v1_base_g09": "#1f77b4",
    "rl_v7_base_g05": "#ff7f0e",
    "rl_v9_redist_cae_g09": "#2ca02c",
    "rl_v10_redist_cae_g0": "#d62728",
    "rl_v6_invariant_redistributed": "#9467bd",
    "rl_v1_base_g09__sampling": "#8c564b",
    "rl_v1_base_g09__memberwise": "#e377c2",
    "never_send": "#7f7f7f",
    "always_send": "#bcbd22",
    "random_send": "#000000",
}
STYLE = {"random_send": "--", "always_send": ":", "never_send": "-."}

plt.rcParams.update({
    "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8,
    "legend.fontsize": 7, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False,
})
WIDTH = 6.5   # inches, full text width


def _save(fig, path):
    """PDF for the paper plus a PNG preview."""
    fig.savefig(path, bbox_inches="tight")
    fig.savefig(Path(path).with_suffix(".png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


def testbed_title(spec) -> str:
    effect = Path(str(spec.params_dir)).name.replace("env_para_ste", "")
    psi = f"{spec.stayer_fraction:g}"
    return rf"STE {effect}, $\psi={psi}$"


def cum_series(arms, seeds, refs=("never_send", "random_send")):
    """Cumulative weekly-mean CAE difference from each reference (raw points).

    For every seed, CAE is averaged over participants within each week; the
    paired difference from the reference is summed over weeks 1..w. Returns
    rows ``(algorithm, ref, week, mean, se)`` with SE across seeds.
    """
    weekly = {a: np.stack([np.nanmean(arms[a][s]["cae"], axis=0) for s in seeds])
              for a in arms}
    rows = []
    for ref in refs:
        if ref not in weekly:
            continue
        for a, w in weekly.items():
            if a == ref:
                continue
            c = np.cumsum(w - weekly[ref], axis=1)          # (n_seeds, n_week)
            m = c.mean(axis=0)
            se = c.std(axis=0, ddof=1) / np.sqrt(c.shape[0]) if c.shape[0] > 1 \
                else np.full_like(m, np.nan)
            for k in range(c.shape[1]):
                rows.append({"algorithm": a, "ref": ref, "week": k + 1,
                             "mean": float(m[k]), "se": float(se[k])})
    return rows


def _grid(n):
    ncol = 3 if n >= 3 else n
    nrow = int(np.ceil(n / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(WIDTH, 2.0 * nrow + 0.9),
                             squeeze=False, sharex=True)
    return fig, axes.ravel()


def _legend(fig, handles_labels):
    h, lab = zip(*handles_labels) if handles_labels else ((), ())
    fig.legend(h, lab, loc="lower center", ncol=4, frameon=False,
               bbox_to_anchor=(0.5, -0.01))


def _collect_legend(axes):
    seen = {}
    for ax in axes:
        for h, lab in zip(*ax.get_legend_handles_labels()):
            seen.setdefault(lab, h)
    return [(h, lab) for lab, h in seen.items()]


def fig_cum(path, testbeds, cum, ref, algos, ylabel):
    fig, axes = _grid(len(testbeds))
    for ax, (i, title) in zip(axes, testbeds):
        for a in algos:
            r = [x for x in cum.get(i, []) if x["algorithm"] == a and x["ref"] == ref]
            if not r:
                continue
            wk = np.array([x["week"] for x in r])
            m = np.array([x["mean"] for x in r])
            se = np.array([x["se"] for x in r])
            ax.plot(wk, m, STYLE.get(a, "-"), color=COLOR[a], lw=1.0, label=SHORT[a])
            ax.fill_between(wk, m - 1.96 * se, m + 1.96 * se, color=COLOR[a],
                            alpha=0.10, lw=0)
        ax.axhline(0, color="0.6", lw=0.6)
        ax.set_title(title)
    for ax in axes[len(testbeds):]:
        ax.set_visible(False)
    for k in range(0, len(axes), 3):
        axes[k].set_ylabel(ylabel)
    for ax in axes[max(0, len(testbeds) - 3):len(testbeds)]:
        ax.set_xlabel("Week")
    _legend(fig, _collect_legend(axes))
    fig.tight_layout(rect=(0, 0.09, 1, 1))
    _save(fig, path)


def fig_pi_by_week(path, testbeds, weekly):
    fig, axes = _grid(len(testbeds))
    for ax, (i, title) in zip(axes, testbeds):
        for a in RL:
            r = [x for x in weekly.get(i, []) if x["algorithm"] == a]
            if not r:
                continue
            ax.plot([x["week"] for x in r], [x["mean_pi"] for x in r], color=COLOR[a],
                    lw=1.0, label=SHORT[a])
        ax.axhline(0.5, color="0.6", lw=0.6)
        ax.set_ylim(0.45, 0.55)
        ax.set_title(title)
    for ax in axes[len(testbeds):]:
        ax.set_visible(False)
    for k in range(0, len(axes), 3):
        axes[k].set_ylabel("Mean randomization probability")
    for ax in axes[max(0, len(testbeds) - 3):len(testbeds)]:
        ax.set_xlabel("Week")
    _legend(fig, _collect_legend(axes))
    fig.tight_layout(rect=(0, 0.09, 1, 1))
    _save(fig, path)


def fig_pi_spread(path, testbeds, part_means, nweek):
    fig, axes = _grid(len(testbeds))
    for ax, (i, title) in zip(axes, testbeds):
        data = [(a, part_means.get(i, {}).get(a)) for a in RL]
        data = [(a, v) for a, v in data if v is not None and len(v)]
        if not data:
            continue
        bp = ax.boxplot([v for _, v in data], whis=(10, 90), showfliers=False,
                        widths=0.6, patch_artist=True)
        for patch, (a, _) in zip(bp["boxes"], data):
            patch.set_facecolor(COLOR[a])
            patch.set_alpha(0.5)
        for med in bp["medians"]:
            med.set_color("k")
        ax.axhline(0.5, color="0.6", lw=0.6)
        ax.set_xticks(range(1, len(data) + 1))
        ax.set_xticklabels([str(k + 1) for k in range(len(data))])
        ax.set_title(title)
        ax.set_ylim(0.1, 0.9)
    for ax in axes[len(testbeds):]:
        ax.set_visible(False)
    for k in range(0, len(axes), 3):
        axes[k].set_ylabel(f"Participant mean probability\n(weeks {max(1, nweek - 11)}–{nweek})")
    key = "   ".join(f"{k + 1}: {SHORT[a]}" for k, a in enumerate(RL))
    fig.text(0.5, 0.0, key, ha="center", va="bottom", fontsize=6.5, wrap=True)
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    _save(fig, path)


def fig_pi_hist(path, testbeds, spread, bins):
    """Distribution of decision-level probabilities (weeks >= 2, before dropout)."""
    fig, axes = _grid(len(testbeds))
    centers = 0.5 * (np.asarray(bins[:-1]) + np.asarray(bins[1:]))
    for ax, (i, title) in zip(axes, testbeds):
        for d in spread.get(i, []):
            a = d["algorithm"]
            h = np.asarray(d.get("hist", []), dtype=float)
            if a not in COLOR or h.sum() == 0:
                continue
            ax.plot(centers, h / h.sum(), color=COLOR[a], lw=1.0,
                    drawstyle="steps-mid", label=SHORT[a])
        ax.axvline(0.5, color="0.6", lw=0.6)
        ax.set_xlim(0, 1)
        ax.set_title(title)
    for ax in axes[len(testbeds):]:
        ax.set_visible(False)
    for k in range(0, len(axes), 3):
        axes[k].set_ylabel("Share of decisions")
    for ax in axes[max(0, len(testbeds) - 3):len(testbeds)]:
        ax.set_xlabel("Randomization probability")
    _legend(fig, _collect_legend(axes))
    fig.tight_layout(rect=(0, 0.09, 1, 1))
    _save(fig, path)


def fig_direction(path, panels, types, direction):
    """``panels``: list of (testbed index, title, algorithm)."""
    ncol = min(2, len(panels))
    nrow = int(np.ceil(len(panels) / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(WIDTH, 2.3 * nrow), squeeze=False)
    for ax in axes.ravel()[len(panels):]:
        ax.set_visible(False)
    for ax, (i, title, a) in zip(axes.ravel(), panels):
        t = [x for x in types.get(i, []) if a in x and np.isfinite(x[a])]
        if not t:
            ax.set_visible(False)
            continue
        b = np.array([x["benefit_always_vs_never"] for x in t])
        p = np.array([x[a] for x in t])
        ax.scatter(b, p, s=10, color=COLOR[a], alpha=0.8)
        if len(b) > 2:
            k, c = np.polyfit(b, p, 1)
            xs = np.linspace(b.min(), b.max(), 50)
            ax.plot(xs, k * xs + c, color="k", lw=0.8)
        d = next((x for x in direction.get(i, []) if x["algorithm"] == a), None)
        if d is not None:
            ax.text(0.03, 0.95, f"r = {d['corr_pearson']:.2f}", transform=ax.transAxes,
                    va="top", fontsize=7)
        ax.axhline(0.5, color="0.6", lw=0.6)
        ax.axvline(0.0, color="0.6", lw=0.6)
        half = max(0.02, 1.15 * float(np.max(np.abs(p - 0.5))))
        ax.set_ylim(0.5 - half, 0.5 + half)
        ax.set_title(f"{SHORT[a]}, {title}")
        ax.set_xlabel("Benefit of sending (36-week CAE)")
    for row in axes:
        row[0].set_ylabel("Type mean probability")
    fig.tight_layout()
    _save(fig, path)


def _cell(m, se):
    if m is None or not np.isfinite(m):
        return "--"
    s = f"{m:.3f}".replace("-", "$-$")
    return f"{s} ({se:.4f})" if np.isfinite(se) else s


def tab_diff_random(path, testbeds, long_rows, specs):
    """Algorithms x testbeds, difference from random in STE units (SE)."""
    by = {(r["testbed_index"], r["algorithm"]): r for r in long_rows}
    groups = {}
    for i, _ in testbeds:
        eff = Path(str(specs[i].params_dir)).name.replace("env_para_ste", "")
        groups.setdefault(eff, []).append(i)
    cols = [i for g in groups.values() for i in g]
    lines = [r"\begin{tabular}{l" + "r" * len(cols) + "}", r"\toprule"]
    head = " & ".join(rf"\multicolumn{{{len(g)}}}{{c}}{{STE {e}}}" for e, g in groups.items())
    lines.append(f" & {head} \\\\")
    pos, rules = 2, []
    for g in groups.values():
        rules.append(rf"\cmidrule(lr){{{pos}-{pos + len(g) - 1}}}")
        pos += len(g)
    lines.append(" ".join(rules))
    lines.append("Algorithm & " + " & ".join(
        rf"$\psi={specs[i].stayer_fraction:g}$" for i in cols) + r" \\")
    lines.append(r"\midrule")
    for a in RL + ["never_send", "always_send"]:
        if a == "never_send":
            lines.append(r"\midrule")
        cells = []
        for i in cols:
            r = by.get((i, a))
            cells.append(_cell(r["std_diff_vs_random"], r["se_std_diff_vs_random"])
                         if r else "--")
        lines.append(f"{SHORT[a]} & " + " & ".join(cells) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def tab_policy_diag(path, cols, spread, direction, specs):
    """Policy diagnostics for selected testbeds (columns grouped by testbed)."""
    sp = {(i, d["algorithm"]): d for i in cols for d in spread.get(i, [])}
    di = {(i, d["algorithm"]): d for i in cols for d in direction.get(i, [])}
    lines = [r"\begin{tabular}{l" + "rrrr" * len(cols) + "}", r"\toprule"]
    lines.append(" & " + " & ".join(
        rf"\multicolumn{{4}}{{c}}{{STE {Path(str(specs[i].params_dir)).name.replace('env_para_ste', '')}, "
        rf"$\psi={specs[i].stayer_fraction:g}$}}" for i in cols) + r" \\")
    lines.append(" ".join(rf"\cmidrule(lr){{{2 + 4 * k}-{5 + 4 * k}}}" for k in range(len(cols))))
    lines.append("Algorithm & " + " & ".join(
        [r"$|\pi-0.5|\ge0.2$ & SD & Between & $r$"] * len(cols)) + r" \\")
    lines.append(r"\midrule")
    for a in RL:
        cells = []
        for i in cols:
            s, d = sp.get((i, a)), di.get((i, a))
            if s is None or d is None:
                cells += ["--"] * 4
                continue
            cells += [f"{100 * s['share_far_from_half']:.0f}\\%",
                      f"{s['sd_participant_mean']:.3f}",
                      f"{d['share_between_types']:.2f}",
                      f"{d['corr_pearson']:.2f}".replace("-", "$-$")]
        lines.append(f"{SHORT[a]} & " + " & ".join(cells) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def _ratio(a, b):
    """``a / b`` to two decimals, ``--`` when undefined (e.g. a constant policy)."""
    return f"{a / b:.2f}" if np.isfinite(a) and np.isfinite(b) and b > 0 else "--"


def _num(x):
    return f"{x:.2f}" if np.isfinite(x) else "--"


def tab_variance(path, cols, variance, specs):
    """Variance shares of pi and the two state contrasts, selected testbeds."""
    va = {(i, d["algorithm"]): d for i in cols for d in variance.get(i, [])}
    lines = [r"\begin{tabular}{l" + "rrrrrrr" * len(cols) + "}", r"\toprule"]
    lines.append(" & " + " & ".join(
        rf"\multicolumn{{7}}{{c}}{{STE {Path(str(specs[i].params_dir)).name.replace('env_para_ste', '')}, "
        rf"$\psi={specs[i].stayer_fraction:g}$}}" for i in cols) + r" \\")
    lines.append(" ".join(rf"\cmidrule(lr){{{2 + 7 * k}-{8 + 7 * k}}}" for k in range(len(cols))))
    lines.append("Algorithm & " + " & ".join(
        ["Part. & Weeks & Within & PM/AM & PM/AM type & Sat & Sat type"] * len(cols)) + r" \\")
    lines.append(r"\midrule")
    for a in RL:
        cells = []
        for i in cols:
            d = va.get((i, a))
            if d is None:
                cells += ["--"] * 7
                continue
            cells += [f"{100 * d['share_between_participants']:.0f}\\%",
                      f"{100 * d['share_between_weeks']:.0f}\\%",
                      f"{100 * d['share_within_week']:.0f}\\%",
                      _ratio(d["pm_minus_am_rms"], d["pm_minus_am_rms_null"]),
                      _num(d["pm_minus_am_between_type"]),
                      _ratio(d["sat_minus_weekday_rms"], d["sat_minus_weekday_rms_null"]),
                      _num(d["sat_minus_weekday_between_type"])]
        lines.append(f"{SHORT[a]} & " + " & ".join(cells) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def make_all(out, testbeds, specs, *, long_rows, cum, weekly, part_means, types,
             direction, spread, nweek, variance=None):
    """``testbeds``: list of (index, title) in display order."""
    out = Path(out) / "paper"
    out.mkdir(parents=True, exist_ok=True)
    fig_cum(out / "fig_cum_vs_never.pdf", testbeds, cum, "never_send",
            RL + ["always_send", "random_send"],
            "Cumulative CAE difference\nfrom never send")
    fig_cum(out / "fig_cum_vs_random.pdf", testbeds, cum, "random_send", RL,
            "Cumulative CAE difference\nfrom random")
    fig_pi_by_week(out / "fig_pi_by_week.pdf", testbeds, weekly)
    fig_pi_spread(out / "fig_pi_spread.pdf", testbeds, part_means, nweek)
    if any(d.get("hist") for v in spread.values() for d in v):
        from compare_arms import PI_BINS
        fig_pi_hist(out / "fig_pi_hist.pdf", testbeds, spread, PI_BINS)
    # Direction: the psi = 0.5 testbed of each effect size, base and redistributed CAE.
    sel = [i for i, _ in testbeds if specs[i].stayer_fraction == 0.5] or [testbeds[-1][0]]
    titles = dict(testbeds)
    panels = [(i, titles[i], a) for i in sel for a in ("rl_v1_base_g09", "rl_v9_redist_cae_g09")]
    fig_direction(out / "fig_direction.pdf", panels[:4], types, direction)
    tab_diff_random(out / "tab_diff_random.tex", testbeds, long_rows, specs)
    tab_policy_diag(out / "tab_policy_diag.tex", sel[:2], spread, direction, specs)
    if variance:
        tab_variance(out / "tab_variance.tex", sel[:2], variance, specs)
    return out
