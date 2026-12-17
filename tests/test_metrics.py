import numpy as np
import pytest

from stdp_patterns.metrics import evaluate_behavior


def test_perfect_behavior():
    starts = np.array([0.0, 10.0, 20.0])
    out = np.array([0.005, 10.002, 20.009])
    s = evaluate_behavior(out, starts, 0.05, 0.0, 30.0)
    assert s.hit_rate == 1.0 and s.false_alarm_count == 0
    assert s.mean_latency_ms == pytest.approx((5.0 + 2.0 + 9.0) / 3.0)
    assert s.success is True

def test_miss_and_false_alarm():
    starts = np.array([0.0, 10.0])
    out = np.array([0.005, 10.100])  # second is outside 50 ms pattern window
    s = evaluate_behavior(out, starts, 0.05, 0.0, 20.0)
    assert s.hit_rate == pytest.approx(0.5)
    assert s.false_alarm_count == 1 and s.success is False

def test_eval_window_excludes_early_spikes():
    starts = np.array([0.0, 10.0])
    out = np.array([0.001, 10.004])
    s = evaluate_behavior(out, starts, 0.05, 5.0, 20.0)
    assert s.n_pattern_windows == 1 and s.hit_rate == 1.0 and s.false_alarm_count == 0

def test_no_hits_and_no_windows():
    s = evaluate_behavior(np.array([]), np.array([0.0]), 0.05, 0.0, 10.0)
    assert s.hit_rate == 0.0 and np.isnan(s.mean_latency_ms) and s.success is False
    with pytest.raises(ValueError):
        evaluate_behavior(np.array([]), np.array([50.0]), 0.05, 0.0, 10.0)
