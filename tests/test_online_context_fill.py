"""Context imputation: earlier observations only, no external fallback.

Rules (experiment.CONTEXT_IMPUTATION): previous-day step count -> mean over the
previous 7 days; prior-2h step count -> mean at the same slot over the previous
7 days; 7-day summaries -> last observed value. If the previous 7 days have no
observation, the last observed value is used.
"""

from __future__ import annotations

import numpy as np
import pytest

from experiment import CONTEXT_IMPUTATION, OnlineContextFill

K = 2   # decision times per day


def _fill():
    return OnlineContextFill(("yesterday_steps", "prior2h", "interact"), slots_per_day=K)


def t(day, slot=0):
    return day * K + slot


def test_rules_match_the_protocol():
    assert CONTEXT_IMPUTATION["yesterday_steps"] == "day_mean_7"
    assert CONTEXT_IMPUTATION["prior2h"] == "slot_mean_7"
    assert CONTEXT_IMPUTATION["interact"] == "last"


def test_previous_day_steps_mean_over_previous_7_days():
    fill = _fill()
    # Days 0..9 observed with value = day (read at both slots of each day).
    for day in range(10):
        for slot in range(K):
            assert fill.apply("yesterday_steps", float(day), t(day, slot)) == day
    # Day 10 missing: mean of days 3..9.
    assert fill.apply("yesterday_steps", np.nan, t(10)) == pytest.approx(np.mean(range(3, 10)))
    # Same day, other slot: same imputed value; days are counted once.
    assert fill.apply("yesterday_steps", np.nan, t(10, 1)) == pytest.approx(6.0)
    # Day 11 missing: the imputed day 10 is not an observation -> days 4..9.
    assert fill.apply("yesterday_steps", np.nan, t(11)) == pytest.approx(np.mean(range(4, 10)))


def test_prior2h_mean_at_the_same_slot():
    fill = _fill()
    for day in range(8):
        fill.apply("prior2h", 10.0 + day, t(day, 0))     # mornings
        fill.apply("prior2h", -1.0, t(day, 1))           # afternoons
    assert fill.apply("prior2h", np.nan, t(8, 0)) == pytest.approx(np.mean([10.0 + d for d in range(1, 8)]))
    assert fill.apply("prior2h", np.nan, t(8, 1)) == pytest.approx(-1.0)


def test_seven_day_summary_uses_the_last_observed_value():
    fill = _fill()
    fill.apply("interact", 0.2, t(0, 0))
    fill.apply("interact", 0.5, t(0, 1))
    assert fill.apply("interact", np.nan, t(1, 0)) == 0.5
    assert fill.apply("interact", np.nan, t(5, 1)) == 0.5


def test_no_observation_in_the_window_falls_back_to_the_last_observed_value():
    fill = _fill()
    fill.apply("yesterday_steps", 3.0, t(0))
    fill.apply("prior2h", 4.0, t(0, 0))
    assert fill.apply("yesterday_steps", np.nan, t(20)) == 3.0
    # No morning observation at all yet: the last observed value of any slot.
    fill.apply("prior2h", 7.0, t(1, 1))
    assert fill.apply("prior2h", np.nan, t(30, 0)) == 7.0


def test_missing_before_any_observation_raises():
    fill = _fill()
    with pytest.raises(RuntimeError, match="before any finite value"):
        fill.apply("prior2h", np.nan, 0)
    fill = _fill()
    fill.apply("prior2h", 1.0, 0)
    fill.reset()
    with pytest.raises(RuntimeError):
        fill.apply("prior2h", np.nan, 0)


def test_value_at_t_does_not_depend_on_the_present_or_future():
    def run(future):
        fill = _fill()
        seq = [1.0, 2.0, 4.0, np.nan] + list(future)
        return [fill.apply("yesterday_steps", v, t(d)) for d, v in enumerate(seq)]

    early = run([8.0, np.nan, np.nan])
    perturbed = run([100.0, -50.0, 7.0])
    np.testing.assert_allclose(early[:4], perturbed[:4])
    np.testing.assert_allclose(early[:4], [1.0, 2.0, 4.0, 7.0 / 3.0])
    # A second read of an observed time does not count it twice.
    fill = _fill()
    assert fill.apply("yesterday_steps", 2.0, t(0)) == 2.0
    assert fill.apply("yesterday_steps", 99.0, t(0)) == 2.0
    assert fill._count["yesterday_steps"] == 1


def test_frozen_ste_context_keeps_the_earlier_rule_and_five_entries():
    """The STE policy keeps its five-entry context and the mean of all earlier values."""
    from algorithm_helpers import N_RL_CONTEXT, RL_CONTEXT_NAMES
    from experiment import STE_CONTEXT_COLUMNS

    assert N_RL_CONTEXT == 3
    assert RL_CONTEXT_NAMES == (
        "yesterdayStepCount", "prior2HourStepCount", "activitySuggestionInteractLast7Days")
    assert len(STE_CONTEXT_COLUMNS) == 5
    fill = OnlineContextFill(("x",), rules={"x": "mean_all"}, slots_per_day=K)
    for i, v in enumerate([1.0, 2.0, 4.0, np.nan, 8.0, np.nan]):
        got = fill.apply("x", v, i)
    assert got == pytest.approx(15.0 / 4.0)
