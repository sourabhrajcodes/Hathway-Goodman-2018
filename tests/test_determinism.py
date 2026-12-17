"""Determinism contract tests (M3/B11): same seed gives same result in-process."""
from __future__ import annotations

import numpy as np

from stdp_patterns.config import InputConfig, NeuronConfig, RunConfig, SynapseConfig
from stdp_patterns.inputs import generate_inputs, load_inputs
from stdp_patterns.network import run_simulation
from stdp_patterns.runner import run_config_and_save
from stdp_patterns.seeds import SeedRecord, seed_all

RUNNER_TOML = """
seed = 5
dt_s = 1e-4
duration_s = 0.2

[input]
n_neurons = 4
pattern_fraction = 0.5
pattern_duration_ms = 20.0
pattern_frequency = 0.5
jitter_sd_ms = 0.0

[neuron]
threshold = 2.0
afterpotential_A = -6.0

[synapse]
w_initial = 0.475
"""


def test_same_seed_same_summary_twice_in_process():
    cfg = RunConfig(
        seed=5,
        dt_s=1e-4,
        duration_s=0.2,
        input=InputConfig(n_neurons=4, jitter_sd_ms=0.0),
        synapse=SynapseConfig(w_initial=0.475),
    )
    spikes = generate_inputs(cfg.input, cfg.duration_s, cfg.dt_s, cfg.seed)
    r1 = run_simulation(cfg, spikes)
    r2 = run_simulation(cfg, spikes)
    assert np.array_equal(r1.output_spike_times_s, r2.output_spike_times_s)
    assert np.allclose(r1.final_weights, r2.final_weights, atol=0.0)


def test_same_seed_active_network_twice_despite_interleaved_rng_and_run():
    cfg = RunConfig(
        seed=5,
        dt_s=1e-4,
        duration_s=0.2,
        input=InputConfig(n_neurons=4, jitter_sd_ms=0.0),
        neuron=NeuronConfig(threshold=2.0, afterpotential_A=-6.0),
        synapse=SynapseConfig(w_initial=0.475),
    )
    spikes = generate_inputs(cfg.input, cfg.duration_s, cfg.dt_s, cfg.seed)
    r1 = run_simulation(cfg, spikes)
    assert r1.output_spike_times_s.size > 0
    assert not np.array_equal(r1.final_weights, np.full(4, cfg.synapse.w_initial))

    # Perturb global RNG state and interleave an unrelated run before repeating.
    seed_all(999)
    np.random.random(17)
    other = RunConfig(
        seed=6,
        dt_s=1e-4,
        duration_s=0.2,
        input=cfg.input,
        neuron=NeuronConfig(threshold=1.5, afterpotential_A=-4.5),
        synapse=SynapseConfig(w_initial=0.5),
    )
    other_spikes = generate_inputs(other.input, other.duration_s, other.dt_s, other.seed)
    run_simulation(other, other_spikes)

    r2 = run_simulation(cfg, spikes)
    assert np.array_equal(r1.output_spike_times_s, r2.output_spike_times_s)
    assert np.array_equal(r1.final_weights, r2.final_weights)


def test_seed_all_zero_repeatable_record_and_stream_and_different_seed_differs():
    rec1 = seed_all(0)
    stream1 = np.random.random(8)
    rec2 = seed_all(0)
    stream2 = np.random.random(8)
    assert isinstance(rec1, SeedRecord)
    assert rec1 == rec2
    assert np.array_equal(stream1, stream2)

    seed_all(1)
    other = np.random.random(8)
    assert not np.array_equal(stream1, other)


def test_generate_inputs_independent_of_global_rng_state():
    inp = InputConfig(n_neurons=8, jitter_sd_ms=0.0)
    s1 = generate_inputs(inp, 0.2, 1e-4, seed=5)
    seed_all(123)
    np.random.random(50)
    s2 = generate_inputs(inp, 0.2, 1e-4, seed=5)
    assert np.array_equal(s1.times_s, s2.times_s)
    assert np.array_equal(s1.neuron_ids, s2.neuron_ids)
    assert np.array_equal(s1.pattern_starts_s, s2.pattern_starts_s)
    s3 = generate_inputs(inp, 0.2, 1e-4, seed=6)
    assert not np.array_equal(s1.times_s, s3.times_s)


def test_seed_all_supports_large_non_negative_seeds():
    rec1 = seed_all(2**32 + 5)
    stream1 = np.random.random(8)
    rec2 = seed_all(2**32 + 5)
    stream2 = np.random.random(8)
    assert rec1.seed == 2**32 + 5
    assert rec1 == rec2
    assert np.array_equal(stream1, stream2)


def test_runner_same_config_twice_in_process_matches(tmp_path):
    cfg_path = tmp_path / "det.toml"
    cfg_path.write_text(RUNNER_TOML, encoding="utf-8")
    out1 = run_config_and_save(cfg_path, tmp_path / "run1", preset="reduced")
    seed_all(4242)
    np.random.random(99)
    out2 = run_config_and_save(cfg_path, tmp_path / "run2", preset="reduced")

    assert (out1 / "summary.json").read_text(encoding="utf-8") == (
        out2 / "summary.json"
    ).read_text(encoding="utf-8")
    assert np.array_equal(
        np.load(out1 / "output_spikes.npy"), np.load(out2 / "output_spikes.npy")
    )
    assert np.array_equal(
        np.load(out1 / "final_weights.npy"), np.load(out2 / "final_weights.npy")
    )
    inputs1 = load_inputs(out1 / "inputs.npz")
    inputs2 = load_inputs(out2 / "inputs.npz")
    assert np.array_equal(inputs1.times_s, inputs2.times_s)
    assert np.array_equal(inputs1.neuron_ids, inputs2.neuron_ids)
