import numpy as np
import pytest

from stdp_patterns.config import InputConfig
from stdp_patterns.inputs import generate_inputs, load_inputs, save_inputs

cfg = InputConfig(n_neurons=200, pattern_fraction=0.5, jitter_sd_ms=1.0)
SLOT_S = 0.05


def _slot_indices(starts):
    scaled = np.asarray(starts) / SLOT_S
    assert np.allclose(scaled, np.round(scaled), atol=1e-9)
    return np.round(scaled).astype(int)


def test_deterministic_and_seed_sensitive():
    a = generate_inputs(cfg, 20.0, 1e-4, seed=3)
    b = generate_inputs(cfg, 20.0, 1e-4, seed=3)
    c = generate_inputs(cfg, 20.0, 1e-4, seed=4)
    assert np.array_equal(a.times_s, b.times_s) and np.array_equal(a.neuron_ids, b.neuron_ids)
    assert not (len(a.times_s) == len(c.times_s) and np.array_equal(a.times_s, c.times_s))


def test_no_duplicate_spikes_per_bin_and_rate():
    s = generate_inputs(cfg, 20.0, 1e-4, seed=3)
    assert s.times_s.dtype == np.float64 and s.neuron_ids.dtype == np.int32
    assert np.all(np.diff(s.times_s) >= 0)
    bins = np.floor(s.times_s / 1e-4).astype(np.int64)
    keys = bins * cfg.n_neurons + s.neuron_ids
    assert len(np.unique(keys)) == len(keys)
    # Paper audit reports ~0.25% duplicate spikes at dt=1e-4; keep a generous cap.
    assert 0.0 <= s.duplicate_fraction < 0.05
    mean_rate = len(s.times_s) / (cfg.n_neurons * 20.0)
    # Paper input rate is ~64 Hz (30-90 Hz envelope + 10 Hz noise).
    assert 45.0 <= mean_rate <= 85.0


def test_pattern_neurons_and_starts():
    s = generate_inputs(cfg, 20.0, 1e-4, seed=3)
    assert len(s.pattern_neuron_ids) == round(cfg.n_neurons * cfg.pattern_fraction)
    assert s.pattern_neuron_ids.dtype == np.int32 and s.pattern_starts_s.dtype == np.float64
    assert np.all(np.diff(s.pattern_neuron_ids) > 0)
    assert len(s.pattern_starts_s) > 0
    assert np.all(np.diff(s.pattern_starts_s) > 0)
    assert np.all((s.pattern_starts_s >= 0) & (s.pattern_starts_s < 20.0))
    slots = _slot_indices(s.pattern_starts_s)
    assert slots.size == int(np.floor((20.0 / SLOT_S) * cfg.pattern_frequency))
    assert np.all(np.diff(slots) >= 2)  # non-adjacent 50 ms slots


def test_pattern_slot_schedule_frequency_half_alternates():
    half = InputConfig(
        n_neurons=200,
        pattern_fraction=0.5,
        jitter_sd_ms=1.0,
        pattern_frequency=0.5,
    )
    s = generate_inputs(half, 20.0, 1e-4, seed=3)
    slots = _slot_indices(s.pattern_starts_s)
    assert np.array_equal(slots, np.arange(1, 400, 2))
    assert s.pattern_starts_s[0] == pytest.approx(0.05)


def test_validation_and_roundtrip(tmp_path):
    with pytest.raises(ValueError):
        generate_inputs(InputConfig(pattern_fraction=-0.1), 1.0, 1e-4, seed=0)
    with pytest.raises(ValueError):
        generate_inputs(InputConfig(jitter_sd_ms=float("nan")), 1.0, 1e-4, seed=0)
    with pytest.raises(ValueError):
        generate_inputs(InputConfig(min_rate_hz=100.0, max_rate_hz=50.0), 1.0, 1e-4, seed=0)
    with pytest.raises(ValueError):
        generate_inputs(cfg, float("inf"), 1e-4, seed=0)
    with pytest.raises(ValueError):
        generate_inputs(cfg, 1.0, 1e-4, seed=-1)
    s = generate_inputs(cfg, 2.0, 1e-4, seed=0)
    save_inputs(s, tmp_path / "in.npz")
    r = load_inputs(tmp_path / "in.npz")
    assert np.array_equal(s.times_s, r.times_s) and np.array_equal(s.neuron_ids, r.neuron_ids)
    assert np.array_equal(s.pattern_starts_s, r.pattern_starts_s)
    assert np.array_equal(s.pattern_neuron_ids, r.pattern_neuron_ids)
    assert r.duplicate_fraction == s.duplicate_fraction
    assert r.times_s.dtype == np.float64 and r.neuron_ids.dtype == np.int32
    assert np.array_equal(load_inputs(str(tmp_path / "in.npz")).times_s, s.times_s)


def test_edge_fractions():
    small = InputConfig(n_neurons=50, pattern_fraction=0.0)
    no_pat = generate_inputs(small, 2.0, 1e-4, seed=1)
    assert no_pat.pattern_neuron_ids.shape == (0,)
    assert no_pat.pattern_neuron_ids.dtype == np.int32
    assert len(no_pat.pattern_starts_s) > 0

    kept = generate_inputs(InputConfig(n_neurons=50, pattern_fraction=0.5, deletion_fraction=0.0), 2.0, 1e-4, seed=1)
    deleted = generate_inputs(InputConfig(n_neurons=50, pattern_fraction=0.5, deletion_fraction=1.0), 2.0, 1e-4, seed=1)
    assert len(deleted.pattern_neuron_ids) == 25
    assert len(deleted.times_s) > 0
    assert 0.0 <= deleted.duplicate_fraction < 0.05
    assert len(deleted.times_s) < len(kept.times_s)
