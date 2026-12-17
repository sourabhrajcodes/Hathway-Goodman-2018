"""Pre-registered E1-E3 config grid, shared reduced preset, and B12 helper tests."""
from __future__ import annotations

import dataclasses
import sys
from pathlib import Path

import numpy as np
import pytest

from stdp_patterns.config import (
    InputConfig,
    NeuronConfig,
    RunConfig,
    config_hash,
    load_config,
    validate_config,
)
from stdp_patterns.inputs import generate_inputs
from stdp_patterns.neuron import neuron_equations, probe_afterpotential

ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = ROOT / "experiments" / "configs"
sys.path.insert(0, str(ROOT / "scripts" / "reproduce"))

import run_experiment  # noqa: E402

E1_A = {0: 0.0, 1: -50.0, 2: -100.0, 3: -150.0, 4: -200.0}
E1_FILES = {k: f"E1_afterpotential_k2{k}.toml" for k in E1_A}
E2_POLICIES = ("pre_post", "mean_ltp_ltd", "no_op")
E2_FREQS = {0.25: "0.25", 0.5: "0.50"}
E3_INTEGRATORS = ("linear", "euler", "rk2", "rk4", "exponential_euler")


def _expected_config(
    *,
    seed: int = 0,
    afterpotential_A: float = -150.0,
    pattern_frequency: float = 0.25,
    tie_policy: str = "pre_post",
    integrator: str = "linear",
) -> dict:
    """Exact vault 05 §3.1 shared reduced preset, varied only at the named field."""
    return {
        "seed": seed,
        "dt_s": 1e-4,
        "duration_s": 20.0,
        "input": {
            "n_neurons": 200,
            "pattern_fraction": 0.5,
            "pattern_duration_ms": 50.0,
            "pattern_frequency": pattern_frequency,
            "jitter_sd_ms": 1.0,
            "deletion_fraction": 0.0,
            "min_rate_hz": 30.0,
            "max_rate_hz": 90.0,
            "mean_rate_hz": 64.0,
        },
        "neuron": {
            "tau_m_ms": 10.0,
            "tau_s_ms": 2.5,
            "tau_syn_ms": 2.5,
            "threshold": 50.0,
            "afterpotential_A": afterpotential_A,
            "epsp_mode": "kernel",
            "jump_delta_u": 1.2,
            "integrator": integrator,
        },
        "synapse": {
            "w_initial": 0.475,
            "w_min": 0.0,
            "w_max": 1.0,
            "tau_plus_ms": 16.8,
            "tau_minus_ms": 33.7,
            "a_plus": 2.0**-5,
            "a_minus": 0.85 * 2.0**-5,
            "rule": "rnn",
            "tie_policy": tie_policy,
        },
    }


def test_all_experiment_configs_are_registered_and_load():
    expected_files = set(E1_FILES.values())
    for policy in E2_POLICIES:
        for token in E2_FREQS.values():
            expected_files.add(f"E2_tie_{policy}_freq_{token}.toml")
    for integrator in E3_INTEGRATORS:
        expected_files.add(f"E3_integrator_{integrator}.toml")
    actual_files = {p.name for p in CONFIG_DIR.glob("E*_*.toml")}
    assert actual_files == expected_files
    assert set(run_experiment.EXPERIMENTS) == {"E1", "E2", "E3"}
    for spec in run_experiment.EXPERIMENTS.values():
        registered = {cond.config_file for cond in spec.conditions}
        assert {p.name for p in CONFIG_DIR.glob(f"{spec.experiment_id}_*.toml")} == registered
        assert spec.reps == 1
        assert spec.seeds == tuple(sorted(spec.seeds))
        for cond in spec.conditions:
            cfg = load_config(CONFIG_DIR / cond.config_file)
            validate_config(cfg)
            assert cfg.seed == spec.seeds[0]


def test_e1_condition_grid_and_seeds():
    spec = run_experiment.EXPERIMENTS["E1"]
    assert spec.seeds == (0, 1, 2, 3, 4, 5, 6, 7, 8, 9)
    assert len(spec.conditions) == 5
    assert len(spec.seeds) * len(spec.conditions) * spec.reps == 50
    seen = {}
    for cond in spec.conditions:
        cfg = load_config(CONFIG_DIR / cond.config_file)
        k2 = cond.meta["k2"]
        assert cond.config_file == E1_FILES[k2]
        assert cond.meta["afterpotential_A"] == E1_A[k2]
        assert cfg.neuron.afterpotential_A == E1_A[k2] == -50.0 * k2
        assert dataclasses.asdict(cfg) == _expected_config(
            seed=cfg.seed, afterpotential_A=E1_A[k2]
        )
        seen[k2] = cond.config_file
    assert seen == E1_FILES


def test_e2_condition_grid_and_seeds():
    spec = run_experiment.EXPERIMENTS["E2"]
    assert spec.seeds == (0, 1, 2, 3, 4)
    assert len(spec.conditions) == 6
    assert len(spec.seeds) * len(spec.conditions) * spec.reps == 30
    seen = set()
    for cond in spec.conditions:
        cfg = load_config(CONFIG_DIR / cond.config_file)
        policy = cond.meta["tie_policy"]
        freq = cond.meta["pattern_frequency"]
        assert policy in E2_POLICIES and freq in E2_FREQS
        assert cond.config_file == f"E2_tie_{policy}_freq_{E2_FREQS[freq]}.toml"
        assert cfg.synapse.tie_policy == policy
        assert cfg.input.pattern_frequency == freq
        assert dataclasses.asdict(cfg) == _expected_config(
            seed=cfg.seed, pattern_frequency=freq, tie_policy=policy
        )
        seen.add((policy, freq))
    assert seen == {(p, f) for p in E2_POLICIES for f in E2_FREQS}


def test_e3_condition_grid_and_seeds():
    spec = run_experiment.EXPERIMENTS["E3"]
    assert spec.seeds == (0, 1, 2, 3, 4)
    assert len(spec.conditions) == 5
    assert len(spec.seeds) * len(spec.conditions) * spec.reps == 25
    seen = {}
    for cond in spec.conditions:
        cfg = load_config(CONFIG_DIR / cond.config_file)
        integrator = cond.meta["integrator"]
        assert integrator in E3_INTEGRATORS
        assert cond.config_file == f"E3_integrator_{integrator}.toml"
        assert cfg.neuron.integrator == integrator
        assert dataclasses.asdict(cfg) == _expected_config(
            seed=cfg.seed, integrator=integrator
        )
        seen[integrator] = cond.config_file
    assert seen == {i: f"E3_integrator_{i}.toml" for i in E3_INTEGRATORS}


def test_write_config_toml_roundtrip(tmp_path):
    base = load_config(CONFIG_DIR / "E1_afterpotential_k20.toml")
    changed = dataclasses.replace(base, seed=7)
    path = tmp_path / "E1_run.toml"
    run_experiment.write_config_toml(changed, path)
    loaded = load_config(path)
    validate_config(loaded)
    assert loaded == changed
    assert config_hash(loaded) == config_hash(changed)


@pytest.mark.parametrize("integrator", list(E3_INTEGRATORS))
def test_pre_registered_integrators_validate(integrator):
    cfg = RunConfig(neuron=NeuronConfig(integrator=integrator))
    validate_config(cfg)
    assert cfg.neuron.integrator == integrator


def test_unknown_integrator_rejected():
    with pytest.raises(ValueError):
        validate_config(RunConfig(neuron=NeuronConfig(integrator="not_a_solver")))


def test_zero_afterpotential_validates_and_no_hyperpolarization():
    cfg = NeuronConfig(afterpotential_A=0.0, threshold=50.0, tau_s_ms=2.5)
    validate_config(RunConfig(neuron=cfg))

    t_zero, u_zero = probe_afterpotential(cfg, dt_s=1e-4, duration_ms=100.0)
    assert np.all(np.isfinite(u_zero))
    assert u_zero[0] == pytest.approx(100.0, abs=1e-6)
    # With A=0 the reset potential only decays toward baseline; no A-driven dip.
    assert float(u_zero.min()) >= 0.0
    assert float(u_zero.min()) > float(u_zero[-1]) - 1e-9 or float(u_zero[-1]) < 1.0

    t_neg, u_neg = probe_afterpotential(
        NeuronConfig(afterpotential_A=-150.0, threshold=50.0, tau_s_ms=2.5),
        dt_s=1e-4,
        duration_ms=100.0,
    )
    assert t_zero.shape == t_neg.shape
    assert float(u_neg.min()) < 0.0


def test_generated_inputs_unique_in_brian2_timebins():
    cfg = InputConfig(
        n_neurons=200,
        pattern_fraction=0.5,
        pattern_duration_ms=50.0,
        pattern_frequency=0.25,
        jitter_sd_ms=1.0,
    )
    for seed in (1, 3, 5):
        spikes = generate_inputs(cfg, 20.0, 1e-4, seed)
        # SpikeGeneratorGroup shifts by 1e-3*dt before checking duplicate neuron/time-step pairs.
        brian_bins = np.floor((spikes.times_s + 1e-3 * 1e-4) / 1e-4).astype(np.int64)
        keys = brian_bins * cfg.n_neurons + spikes.neuron_ids.astype(np.int64)
        assert len(np.unique(keys)) == keys.size


def test_neuron_equations_uses_configured_A_and_T():
    zero = neuron_equations(NeuronConfig(threshold=50.0, afterpotential_A=0.0))
    assert "A = 0.0 : 1" in zero
    assert "T = 50.0 : 1" in zero
    fallback = neuron_equations(NeuronConfig(threshold=25.0, afterpotential_A=-75.0))
    assert "A = -75.0 : 1" in fallback
    assert "T = 25.0 : 1" in fallback


def _cond(
    n: int,
    successes: int,
    latency: float,
    *,
    fa: float = 0.0,
    sep: float = 0.0,
    meta: dict | None = None,
    status: str = "ok",
) -> dict:
    ok = status == "ok"
    return {
        "n_planned": n,
        "n_runs": n,
        "n_ok": n if ok else 0,
        "n_error": 0 if ok else n,
        "success_count": successes if ok else 0,
        "mean_latency_ms": latency if ok else None,
        "mean_false_alarm_count": fa if ok else None,
        "mean_hit_rate": 1.0 if ok else None,
        "mean_output_spikes": 1.0 if ok else None,
        "mean_weight_separation": sep if ok else None,
        "status": "ok" if ok else status,
        "meta": meta or {},
        "errors": [] if ok else [{"seed": 0, "error": "boom", "traceback": "Traceback ..."}],
    }


def test_verdicts_cap_at_inconclusive_when_baseline_at_floor():
    e1_conditions = {
        f"k2_{k}": _cond(10, 0, 3.0 + 0.1 * k, meta={"k2": k})
        for k in range(5)
    }
    v1 = run_experiment.evaluate_verdict(
        run_experiment.EXPERIMENTS["E1"], e1_conditions, []
    )
    assert v1["verdict"] == "inconclusive"

    e2_conditions = {}
    for policy in E2_POLICIES:
        for freq in E2_FREQS:
            e2_conditions[f"{policy}_{freq}"] = _cond(
                5,
                0,
                3.0,
                meta={"tie_policy": policy, "pattern_frequency": freq},
            )
    v2 = run_experiment.evaluate_verdict(
        run_experiment.EXPERIMENTS["E2"], e2_conditions, []
    )
    assert v2["verdict"] == "inconclusive"

    e3_conditions = {
        integrator: _cond(5, 0, 3.0, meta={"integrator": integrator})
        for integrator in E3_INTEGRATORS
    }
    v3 = run_experiment.evaluate_verdict(
        run_experiment.EXPERIMENTS["E3"], e3_conditions, []
    )
    assert v3["verdict"] == "inconclusive"


def test_verdict_marks_infeasible_condition_stopped():
    conditions = {
        integrator: _cond(5, 5, 3.0, meta={"integrator": integrator})
        for integrator in E3_INTEGRATORS
    }
    conditions["exponential_euler"] = _cond(
        5,
        0,
        3.0,
        meta={"integrator": "exponential_euler"},
        status="STOPPED — infeasible",
    )
    verdict = run_experiment.evaluate_verdict(
        run_experiment.EXPERIMENTS["E3"], conditions, []
    )
    assert verdict["verdict"] == "STOPPED — infeasible"
