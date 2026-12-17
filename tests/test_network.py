import json
import math
import subprocess
import sys
from dataclasses import FrozenInstanceError
from pathlib import Path

import numpy as np
import pytest
from brian2 import (
    Clock,
    Network,
    NeuronGroup,
    SpikeGeneratorGroup,
    SpikeMonitor,
    StateMonitor,
    Synapses,
    defaultclock,
    ms,
    second,
)

from stdp_patterns.config import (
    InputConfig,
    NeuronConfig,
    RunConfig,
    SynapseConfig,
    config_hash,
    load_config,
)
from stdp_patterns.figures import save_epsp_figure
from stdp_patterns.inputs import InputSpikes, load_inputs
from stdp_patterns.neuron import (
    REFRACTORY_MS,
    RESET_RULE,
    THRESHOLD_CONDITION,
    neuron_equations,
    probe_afterpotential,
)
from stdp_patterns.network import SimulationResult, run_simulation
from stdp_patterns.runner import run_config_and_save
from stdp_patterns.synapses import synapse_code

TINY_TOML = """
seed = 7
dt_s = 1e-4
duration_s = 0.2

[input]
n_neurons = 4
pattern_fraction = 0.5
pattern_duration_ms = 20.0
pattern_frequency = 0.5
jitter_sd_ms = 0.0

[synapse]
w_initial = 0.475
"""

MANIFEST_KEYS = [
    "git_sha",
    "config_hash",
    "seed",
    "preset",
    "packages",
    "created_at",
    "wall_time_s",
    "command",
]


def _small_config() -> RunConfig:
    return RunConfig(
        seed=11,
        dt_s=1e-4,
        duration_s=0.2,
        input=InputConfig(
            n_neurons=4,
            pattern_fraction=0.5,
            pattern_frequency=0.25,
            pattern_duration_ms=20.0,
            jitter_sd_ms=0.0,
        ),
        synapse=SynapseConfig(w_initial=0.475),
    )


def test_tiny_smoke_run_and_determinism():
    small = _small_config()
    spikes = InputSpikes(
        times_s=np.array([0.01, 0.02], dtype=np.float64),
        neuron_ids=np.array([0, 1], dtype=np.int32),
        pattern_starts_s=np.array([0.01]),
        pattern_neuron_ids=np.array([0, 2], dtype=np.int32),
        duplicate_fraction=0.0,
    )
    dt_before = defaultclock.dt
    r1 = run_simulation(small, spikes)
    r2 = run_simulation(small, spikes)
    assert defaultclock.dt == dt_before  # local Clock did not leak into global defaultclock
    assert isinstance(r1, SimulationResult)
    assert np.array_equal(r1.output_spike_times_s, r2.output_spike_times_s)
    assert np.allclose(r1.final_weights, r2.final_weights)
    assert np.all(
        (r1.final_weights >= small.synapse.w_min)
        & (r1.final_weights <= small.synapse.w_max)
    )
    assert r1.final_weights.shape == (small.input.n_neurons,)
    assert r1.input_spike_count == 2
    assert np.array_equal(r1.input_neuron_ids, spikes.neuron_ids)
    assert np.array_equal(r1.input_spike_times_s, spikes.times_s)
    assert r1.output_spike_times_s.ndim == 1
    assert np.all(np.diff(r1.output_spike_times_s) >= 0)
    with pytest.raises(FrozenInstanceError):
        r1.input_spike_count = 3


def test_run_simulation_empty_inputs_leave_weights_untouched():
    cfg = RunConfig(
        seed=0,
        dt_s=1e-4,
        duration_s=0.05,
        input=InputConfig(
            n_neurons=3,
            pattern_fraction=0.5,
            pattern_frequency=0.5,
            pattern_duration_ms=10.0,
        ),
    )
    empty = InputSpikes(
        times_s=np.empty(0, dtype=np.float64),
        neuron_ids=np.empty(0, dtype=np.int32),
        pattern_starts_s=np.empty(0, dtype=np.float64),
        pattern_neuron_ids=np.empty(0, dtype=np.int32),
        duplicate_fraction=0.0,
    )
    r = run_simulation(cfg, empty)
    assert r.input_spike_count == 0
    assert r.output_spike_times_s.size == 0
    assert np.array_equal(r.final_weights, np.full(3, cfg.synapse.w_initial))


def test_run_simulation_spikes_drive_epsps_and_stdp():
    cfg = RunConfig(
        seed=3,
        dt_s=1e-4,
        duration_s=0.03,
        input=InputConfig(
            n_neurons=20,
            pattern_fraction=0.5,
            pattern_frequency=0.5,
            pattern_duration_ms=20.0,
            jitter_sd_ms=0.0,
        ),
        neuron=NeuronConfig(threshold=2.0, afterpotential_A=-6.0),
        synapse=SynapseConfig(w_initial=0.5),
    )
    n = cfg.input.n_neurons
    spikes = InputSpikes(
        times_s=np.full(n, 0.01, dtype=np.float64),
        neuron_ids=np.arange(n, dtype=np.int32),
        pattern_starts_s=np.array([0.01]),
        pattern_neuron_ids=np.arange(n // 2, dtype=np.int32),
        duplicate_fraction=0.0,
    )
    r = run_simulation(cfg, spikes)
    # 20 simultaneous EPSPs sum to x=10, peaking u~10 > threshold 2 -> one output spike.
    assert r.output_spike_times_s.size == 1
    t_post = float(r.output_spike_times_s[0])
    assert 0.010 < t_post < 0.02
    scfg = cfg.synapse
    expected_w = scfg.w_initial + scfg.a_plus * math.exp(
        -(t_post - 0.01) * 1000.0 / scfg.tau_plus_ms
    )
    assert np.allclose(r.final_weights, expected_w, atol=1e-3)
    assert np.all(r.final_weights > scfg.w_initial)


def _run_driven_neuron(neuron_cfg, refractory_ms, drive_x=700.0, duration_ms=30.0):
    clock = Clock(dt=1e-4 * second)
    kwargs = {}
    if refractory_ms is not None:
        kwargs["refractory"] = refractory_ms * ms
    out = NeuronGroup(
        1,
        model=neuron_equations(neuron_cfg),
        threshold=THRESHOLD_CONDITION,
        reset=RESET_RULE,
        method=neuron_cfg.integrator,
        clock=clock,
        **kwargs,
    )
    out.x = drive_x
    mon = StateMonitor(out, ["u", "x", "a"], record=True, clock=clock)
    spk = SpikeMonitor(out)
    Network(out, mon, spk).run(duration_ms * ms)
    return (
        np.asarray(mon.t / ms),
        np.asarray(mon.u[0]),
        np.asarray(mon.x[0]),
        np.asarray(mon.a[0]),
        np.asarray(spk.t / ms),
    )


def test_threshold_reset_and_refractory_execute():
    cfg = NeuronConfig()  # T=500, A=-3T, tau_s=2.5 ms, refractory 1 ms
    t_ms, u, x, a, spike_times = _run_driven_neuron(cfg, REFRACTORY_MS, drive_x=700.0)
    assert spike_times.size == 1
    assert 1.0 < spike_times[0] < 3.0
    # First sample at the reset value u=2T is the state right after the spike.
    reset_idx = int(np.flatnonzero(np.isclose(u, 2.0 * cfg.threshold, rtol=0.0, atol=1e-9))[0])
    assert t_ms[reset_idx] >= spike_times[0]
    assert u[reset_idx] == pytest.approx(2.0 * cfg.threshold, abs=1e-9)
    assert x[reset_idx] == 0.0
    assert a[reset_idx] == pytest.approx(1.0, abs=1e-12)
    # Afterpotentials drive u back below threshold, so the refractory neuron stays silent.
    assert u[reset_idx + 10] < u[reset_idx]
    assert u[-1] < cfg.threshold
    # Without refractoriness, the reset state u=2T>T re-triggers immediately on the next steps.
    _, _, _, _, no_refractory = _run_driven_neuron(cfg, None, drive_x=700.0, duration_ms=10.0)
    assert no_refractory.size > 10


def test_afterpotential_matches_analytic_eta():
    # With x=0 and reset state u(0)=2T, a(0)=1, the ODEs
    #   du/dt = A*a/taus - u/taum,  da/dt = -a/taus
    # integrate to u(t) = 2T*exp(-t/taum) + eta(t) with
    #   eta(t) = A * taum/(taus - taum) * (exp(-t/taus) - exp(-t/taum)).
    # For A = -3T = -1500, taum=10 ms, taus=2.5 ms, eta has its negative
    # excursion minimum at t* = taum*taus/(taum-taus)*ln(taum/taus) ~= 4.62 ms
    # with eta(t*) ~= -944.5 (u dips below zero around 6.9 ms).
    cfg = NeuronConfig()
    assert cfg.afterpotential_A == -3.0 * cfg.threshold
    t_ms, u = probe_afterpotential(cfg, dt_s=1e-4, duration_ms=100.0)
    taum, taus = cfg.tau_m_ms, cfg.tau_s_ms
    eta_analytic = (
        cfg.afterpotential_A
        * taum
        / (taus - taum)
        * (np.exp(-t_ms / taus) - np.exp(-t_ms / taum))
    )
    analytic = 2.0 * cfg.threshold * np.exp(-t_ms / taum) + eta_analytic
    assert np.allclose(u, analytic, rtol=0.0, atol=1e-6)

    t_star = taum * taus / (taum - taus) * math.log(taum / taus)
    assert t_star == pytest.approx(4.62, abs=0.01)
    eta_star = (
        cfg.afterpotential_A
        * taum
        / (taus - taum)
        * (math.exp(-t_star / taus) - math.exp(-t_star / taum))
    )
    assert eta_star < 0.0
    eta_measured = u - 2.0 * cfg.threshold * np.exp(-t_ms / taum)
    sel = (t_ms > 1.0) & (t_ms < 15.0)
    t_sel, eta_sel = t_ms[sel], eta_measured[sel]
    assert t_sel[int(np.argmin(eta_sel))] == pytest.approx(t_star, abs=0.06)
    assert eta_sel.min() == pytest.approx(eta_star, rel=1e-3)

    # The full waveform's negative excursion minimum matches the analytic prediction.
    dense = np.linspace(0.0, 100.0, 100001)
    dense_u = (
        2.0 * cfg.threshold * np.exp(-dense / taum)
        + cfg.afterpotential_A
        * taum
        / (taus - taum)
        * (np.exp(-dense / taus) - np.exp(-dense / taum))
    )
    assert u.min() < 0.0
    assert t_ms[int(np.argmin(u))] == pytest.approx(dense[int(np.argmin(dense_u))], abs=0.06)
    assert u.min() == pytest.approx(dense_u.min(), rel=1e-3)
    assert abs(u[-1]) < 1.0


def test_synapse_code_with_neuron_post_target_updates_x_and_weight():
    # Production integration of B5 code: NeuronGroup (has x) as post target, so the
    # on_pre `x_post += w` line and on_post STDP weight update both execute.
    ncfg = NeuronConfig(threshold=0.3, afterpotential_A=-0.9)
    scfg = SynapseConfig(w_initial=0.5)
    clock = Clock(dt=1e-4 * second)
    pre = SpikeGeneratorGroup(1, np.array([0]), np.array([10.0]) * ms, clock=clock)
    post = NeuronGroup(
        1,
        model=neuron_equations(ncfg),
        threshold=THRESHOLD_CONDITION,
        reset=RESET_RULE,
        refractory=REFRACTORY_MS * ms,
        method=ncfg.integrator,
        clock=clock,
    )
    model, on_pre, on_post = synapse_code(scfg)
    syn = Synapses(
        pre,
        post,
        model=model,
        on_pre=on_pre,
        on_post=on_post,
        method=ncfg.integrator,
        clock=clock,
    )
    syn.connect()
    syn.w = scfg.w_initial
    x_mon = StateMonitor(post, "x", record=True, clock=clock)
    spk = SpikeMonitor(post)
    Network(pre, post, syn, x_mon, spk).run(30.0 * ms)

    x = np.asarray(x_mon.x[0])
    assert np.max(x) == pytest.approx(scfg.w_initial, abs=1e-3)  # x_post += w at 10 ms
    assert x[-1] < 0.05 * scfg.w_initial  # tau_syn decay afterwards
    assert spk.num_spikes == 1
    t_post_ms = float(np.asarray(spk.t / ms)[0])
    assert 10.0 < t_post_ms < 15.0
    expected_w = scfg.w_initial + scfg.a_plus * math.exp(
        -(t_post_ms - 10.0) / scfg.tau_plus_ms
    )
    assert float(np.asarray(syn.w)[0]) == pytest.approx(expected_w, abs=1e-4)


def test_runner_writes_manifest_and_results(tmp_path):
    cfg_path = tmp_path / "tiny.toml"
    cfg_path.write_text(TINY_TOML, encoding="utf-8")
    out_dir = tmp_path / "run"
    out = run_config_and_save(cfg_path, out_dir, preset="reduced")
    assert out == out_dir
    manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    for key in MANIFEST_KEYS:
        assert key in manifest
    assert set(manifest["packages"]) >= {"numpy", "brian2", "matplotlib", "python"}
    cfg = load_config(cfg_path)
    assert manifest["config_hash"] == config_hash(cfg)
    assert manifest["seed"] == 7
    assert manifest["preset"] == "reduced"
    assert isinstance(manifest["wall_time_s"], float) and manifest["wall_time_s"] >= 0.0
    assert isinstance(manifest["command"], str) and "--preset reduced" in manifest["command"]
    assert (out / "summary.json").exists() and (out / "output_spikes.npy").exists()
    assert (out / "final_weights.npy").exists() and (out / "inputs.npz").exists()

    summary = json.loads((out / "summary.json").read_text(encoding="utf-8"))
    for key in [
        "hit_rate",
        "false_alarm_count",
        "mean_latency_ms",
        "n_output_spikes",
        "n_pattern_windows",
        "success",
        "eval_start_s",
        "eval_end_s",
    ]:
        assert key in summary
    # Default evaluation tail: last min(duration/3, 150) s.
    assert summary["eval_end_s"] == pytest.approx(0.2)
    assert summary["eval_start_s"] == pytest.approx(0.2 - 0.2 / 3.0)
    assert summary["n_pattern_windows"] == 1  # alternating 0.5 starts 0.05/0.15; only 0.15 in tail

    spikes = load_inputs(out / "inputs.npz")
    assert spikes.times_s.ndim == 1 and spikes.times_s.size > 0
    output_spikes = np.load(out / "output_spikes.npy")
    weights = np.load(out / "final_weights.npy")
    assert output_spikes.ndim == 1
    assert weights.shape == (cfg.input.n_neurons,)
    assert np.all((weights >= cfg.synapse.w_min) & (weights <= cfg.synapse.w_max))
    assert summary["n_output_spikes"] == output_spikes.size


def test_runner_summary_is_strict_json_with_zero_hits(tmp_path):
    cfg_path = tmp_path / "tiny.toml"
    cfg_path.write_text(TINY_TOML, encoding="utf-8")
    out_dir = tmp_path / "run"
    run_config_and_save(cfg_path, out_dir, preset="reduced")
    text = (out_dir / "summary.json").read_text(encoding="utf-8")

    def reject_constant(value):
        raise ValueError(f"non-strict JSON constant: {value}")

    summary = json.loads(text, parse_constant=reject_constant)
    assert summary["n_pattern_windows"] == 1
    assert summary["hit_rate"] == 0.0
    assert summary["mean_latency_ms"] is None
    assert summary["success"] is False


def test_runner_cache_and_rerun_on_config_change(tmp_path):
    cfg_path = tmp_path / "tiny.toml"
    cfg_path.write_text(TINY_TOML, encoding="utf-8")
    out_dir = tmp_path / "run"
    out = run_config_and_save(cfg_path, out_dir, preset="reduced")
    manifest1 = (out / "manifest.json").read_text(encoding="utf-8")
    inputs1 = load_inputs(out / "inputs.npz")

    # Same config hash -> cached: manifest is untouched (same created_at/wall_time).
    out2 = run_config_and_save(cfg_path, out_dir, preset="reduced")
    assert out2 == out
    assert (out2 / "manifest.json").read_text(encoding="utf-8") == manifest1

    # Manifest without its gitignored binary artifacts (fresh-clone layout) is not cached.
    (out / "final_weights.npy").unlink()
    out_regen = run_config_and_save(cfg_path, out_dir, preset="reduced")
    assert out_regen == out
    assert (out / "final_weights.npy").exists()
    assert (out / "summary.json").exists()

    # Changed config -> new hash -> full rerun and fresh manifest.
    cfg_path.write_text(TINY_TOML.replace("seed = 7", "seed = 8"), encoding="utf-8")
    out3 = run_config_and_save(cfg_path, out_dir, preset="reduced")
    manifest3 = json.loads((out3 / "manifest.json").read_text(encoding="utf-8"))
    assert manifest3["seed"] == 8
    assert manifest3["config_hash"] == config_hash(load_config(cfg_path))
    assert manifest3["config_hash"] != json.loads(manifest1)["config_hash"]
    inputs3 = load_inputs(out3 / "inputs.npz")
    assert inputs3.times_s.size > 0
    assert not np.array_equal(inputs1.times_s, inputs3.times_s)


def test_runner_cli(tmp_path):
    cfg_path = tmp_path / "tiny.toml"
    cfg_path.write_text(TINY_TOML, encoding="utf-8")
    out_dir = tmp_path / "cli_run"
    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "stdp_patterns.runner",
            "--config",
            str(cfg_path),
            "--out",
            str(out_dir),
            "--preset",
            "paper",
        ],
        capture_output=True,
        text=True,
        timeout=300,
    )
    assert proc.returncode == 0, proc.stderr
    manifest = json.loads((out_dir / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["preset"] == "paper"
    assert manifest["seed"] == 7
    assert (out_dir / "summary.json").exists()
    assert (out_dir / "final_weights.npy").exists()


def test_save_epsp_figure(tmp_path):
    cfg = RunConfig(seed=0, dt_s=1e-4, duration_s=0.2)
    out_path = tmp_path / "figs" / "epsp.png"
    result = save_epsp_figure(cfg, out_path)
    assert Path(result) == out_path
    assert out_path.exists()
    assert out_path.stat().st_size > 1000
    assert out_path.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
