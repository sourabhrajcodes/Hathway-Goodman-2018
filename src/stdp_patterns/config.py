"""Typed run configuration, validation, canonical hashing, and TOML loading."""
from __future__ import annotations

import dataclasses
import hashlib
import json
import math
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

EPSP_MODES = frozenset({"kernel", "jump"})
INTEGRATORS = frozenset({"linear", "exact", "euler", "rk2", "rk4", "exponential_euler"})
RULES = frozenset({"rnn", "nn", "ata"})
TIE_POLICIES = frozenset({"pre_post", "mean_ltp_ltd", "no_op"})


@dataclass(frozen=True)
class InputConfig:
    n_neurons: int = 2000
    pattern_fraction: float = 0.5
    pattern_duration_ms: float = 50.0
    pattern_frequency: float = 0.25
    jitter_sd_ms: float = 1.0
    deletion_fraction: float = 0.0
    min_rate_hz: float = 30.0
    max_rate_hz: float = 90.0
    mean_rate_hz: float = 64.0


@dataclass(frozen=True)
class NeuronConfig:
    tau_m_ms: float = 10.0
    tau_s_ms: float = 2.5
    tau_syn_ms: float = 2.5
    threshold: float = 500.0
    afterpotential_A: float = -1500.0
    epsp_mode: str = "kernel"
    jump_delta_u: float = 1.2
    integrator: str = "linear"


@dataclass(frozen=True)
class SynapseConfig:
    w_initial: float = 0.475
    w_min: float = 0.0
    w_max: float = 1.0
    tau_plus_ms: float = 16.8
    tau_minus_ms: float = 33.7
    a_plus: float = 2.0**-5
    a_minus: float = 0.85 * 2.0**-5
    rule: str = "rnn"
    tie_policy: str = "pre_post"


@dataclass(frozen=True)
class RunConfig:
    seed: int = 0
    dt_s: float = 1e-4
    duration_s: float = 450.0
    input: InputConfig = field(default_factory=InputConfig)
    neuron: NeuronConfig = field(default_factory=NeuronConfig)
    synapse: SynapseConfig = field(default_factory=SynapseConfig)


def _finite(name: str, value: Any) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number, got {value!r}")
    return float(value)


def _positive(name: str, value: Any) -> None:
    if _finite(name, value) <= 0.0:
        raise ValueError(f"{name} must be > 0, got {value!r}")


def _non_negative(name: str, value: Any) -> None:
    if _finite(name, value) < 0.0:
        raise ValueError(f"{name} must be >= 0, got {value!r}")


def _fraction(name: str, value: Any) -> None:
    if not 0.0 <= _finite(name, value) <= 1.0:
        raise ValueError(f"{name} must be in [0, 1], got {value!r}")


def _int_at_least(name: str, value: Any, minimum: int) -> None:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}, got {value!r}")


def _choice(name: str, value: Any, allowed: frozenset[str]) -> None:
    if value not in allowed:
        raise ValueError(f"{name} must be one of {sorted(allowed)}, got {value!r}")


def validate_config(cfg: RunConfig) -> None:
    """Validate a RunConfig, raising ValueError on the first invalid field."""
    _int_at_least("seed", cfg.seed, 0)
    _positive("dt_s", cfg.dt_s)
    _positive("duration_s", cfg.duration_s)

    inp = cfg.input
    _int_at_least("input.n_neurons", inp.n_neurons, 1)
    _fraction("input.pattern_fraction", inp.pattern_fraction)
    _positive("input.pattern_duration_ms", inp.pattern_duration_ms)
    if not 0.0 < _finite("input.pattern_frequency", inp.pattern_frequency) <= 1.0:
        raise ValueError(
            f"input.pattern_frequency must be in (0, 1], got {inp.pattern_frequency!r}"
        )
    _non_negative("input.jitter_sd_ms", inp.jitter_sd_ms)
    _fraction("input.deletion_fraction", inp.deletion_fraction)
    _positive("input.min_rate_hz", inp.min_rate_hz)
    _positive("input.max_rate_hz", inp.max_rate_hz)
    _positive("input.mean_rate_hz", inp.mean_rate_hz)
    if _finite("input.min_rate_hz", inp.min_rate_hz) > _finite("input.max_rate_hz", inp.max_rate_hz):
        raise ValueError("input.min_rate_hz must be <= input.max_rate_hz")

    neu = cfg.neuron
    _positive("neuron.tau_m_ms", neu.tau_m_ms)
    _positive("neuron.tau_s_ms", neu.tau_s_ms)
    _positive("neuron.tau_syn_ms", neu.tau_syn_ms)
    _positive("neuron.threshold", neu.threshold)
    if _finite("neuron.afterpotential_A", neu.afterpotential_A) > 0.0:
        raise ValueError(f"neuron.afterpotential_A must be <= 0, got {neu.afterpotential_A!r}")
    _positive("neuron.jump_delta_u", neu.jump_delta_u)
    _choice("neuron.epsp_mode", neu.epsp_mode, EPSP_MODES)
    _choice("neuron.integrator", neu.integrator, INTEGRATORS)

    syn = cfg.synapse
    w_min = _finite("synapse.w_min", syn.w_min)
    w_max = _finite("synapse.w_max", syn.w_max)
    w_init = _finite("synapse.w_initial", syn.w_initial)
    if w_min > w_max:
        raise ValueError("synapse.w_min must be <= synapse.w_max")
    if not w_min <= w_init <= w_max:
        raise ValueError("synapse.w_initial must lie within [synapse.w_min, synapse.w_max]")
    _positive("synapse.tau_plus_ms", syn.tau_plus_ms)
    _positive("synapse.tau_minus_ms", syn.tau_minus_ms)
    _non_negative("synapse.a_plus", syn.a_plus)
    _non_negative("synapse.a_minus", syn.a_minus)
    _choice("synapse.rule", syn.rule, RULES)
    _choice("synapse.tie_policy", syn.tie_policy, TIE_POLICIES)


def config_hash(cfg: RunConfig) -> str:
    """64-hex SHA-256 of the canonical (sorted-key, compact) JSON form."""
    payload = json.dumps(dataclasses.asdict(cfg), sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


_TOP_LEVEL = {"seed", "dt_s", "duration_s"}
_SECTIONS = {"input": InputConfig, "neuron": NeuronConfig, "synapse": SynapseConfig}


def load_config(path: str | Path) -> RunConfig:
    """Load a TOML file with `[input]`, `[neuron]`, `[synapse]` tables over defaults."""
    with open(path, "rb") as fh:
        raw = tomllib.load(fh)
    unknown = set(raw) - _TOP_LEVEL - set(_SECTIONS)
    if unknown:
        raise ValueError(f"unknown top-level config keys: {sorted(unknown)}")
    kwargs: dict[str, Any] = {key: raw[key] for key in _TOP_LEVEL if key in raw}
    for name, cls in _SECTIONS.items():
        section = raw.get(name, {})
        if not isinstance(section, dict):
            raise ValueError(f"[{name}] must be a TOML table")
        valid = {f.name for f in dataclasses.fields(cls)}
        extra = set(section) - valid
        if extra:
            raise ValueError(f"unknown keys in [{name}]: {sorted(extra)}")
        kwargs[name] = cls(**section)
    cfg = RunConfig(**kwargs)
    validate_config(cfg)
    return cfg
