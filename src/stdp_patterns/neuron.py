"""Neuron model equations and Brian2 EPSP / afterpotential probes."""
from __future__ import annotations

import numpy as np
from brian2 import (
    Clock,
    Network,
    NeuronGroup,
    SpikeGeneratorGroup,
    StateMonitor,
    Synapses,
    ms,
    second,
)

from .config import NeuronConfig

REFRACTORY_MS = 1.0
SPIKE_TIME_MS = 10.0
THRESHOLD_CONDITION = "u > T"
RESET_RULE = "x = 0; u = 2*T; a = 1"


def neuron_equations(cfg: NeuronConfig) -> str:
    """Return the Brian2 model string for the EPSP + afterpotential neuron ODEs.

    X normalizes the two-state EPSP kernel to peak 1; A = afterpotential_A scales
    the hyperpolarizing afterpotential. T is exposed for threshold/reset rules.
    """
    x_norm = (cfg.tau_s_ms / cfg.tau_m_ms) ** (cfg.tau_m_ms / (cfg.tau_s_ms - cfg.tau_m_ms))
    # Constant-valued subexpressions keep the model string self-contained (Brian2
    # parameters cannot have default values) so threshold/reset can reference T.
    return (
        f"taum = {cfg.tau_m_ms!r}*ms : second\n"
        f"taus = {cfg.tau_s_ms!r}*ms : second\n"
        f"tausyn = {cfg.tau_syn_ms!r}*ms : second\n"
        f"A = {cfg.afterpotential_A!r} : 1\n"
        f"X = {x_norm!r} : 1\n"
        f"T = {cfg.threshold!r} : 1\n"
        "du/dt = (A*a)/taus + (X*x-u)/taum : 1\n"
        "dx/dt = -x/tausyn : 1\n"
        "da/dt = -a/taus : 1\n"
    )


def analytic_epsp_shape(t_ms: np.ndarray, tau_m_ms: float, tau_syn_ms: float) -> np.ndarray:
    """Normalized (peak 1) difference-of-exponentials EPSP shape; zero at t=0."""
    t = np.asarray(t_ms, dtype=np.float64)
    shape = np.exp(-t / tau_m_ms) - np.exp(-t / tau_syn_ms)
    return shape / np.max(shape)


def _record_u(mon: StateMonitor) -> tuple[np.ndarray, np.ndarray]:
    return (
        np.asarray(mon.t / ms, dtype=np.float64),
        np.asarray(mon.u[0], dtype=np.float64),
    )


def probe_epsp(
    cfg: NeuronConfig, dt_s: float = 1e-4, duration_ms: float = 100.0
) -> tuple[np.ndarray, np.ndarray]:
    """Run one presynaptic spike at t=10 ms onto one neuron; return (t_ms, u)."""
    clock = Clock(dt=dt_s * second)
    inp = SpikeGeneratorGroup(1, np.array([0]), np.array([SPIKE_TIME_MS]) * ms, clock=clock)
    out = NeuronGroup(
        1,
        model=neuron_equations(cfg),
        threshold=THRESHOLD_CONDITION,
        reset=RESET_RULE,
        refractory=REFRACTORY_MS * ms,
        method=cfg.integrator,
        clock=clock,
    )
    on_pre = (
        "x_post += w"
        if cfg.epsp_mode == "kernel"
        else "u_post += jump_delta_u * w"
    )
    syn = Synapses(
        inp,
        out,
        model="w : 1\njump_delta_u : 1",
        on_pre=on_pre,
        clock=clock,
    )
    syn.connect(i=0, j=0)
    syn.w = 1.0
    syn.jump_delta_u = cfg.jump_delta_u
    mon = StateMonitor(out, "u", record=True, clock=clock)
    Network(inp, out, syn, mon).run(duration_ms * ms)
    return _record_u(mon)


def probe_afterpotential(
    cfg: NeuronConfig, dt_s: float = 1e-4, duration_ms: float = 100.0
) -> tuple[np.ndarray, np.ndarray]:
    """Run one neuron initialized at the post-spike reset state with no input; return (t_ms, u)."""
    clock = Clock(dt=dt_s * second)
    # No threshold/reset here: starting at u=2*T>threshold must not re-trigger a spike.
    out = NeuronGroup(
        1,
        model=neuron_equations(cfg),
        method=cfg.integrator,
        clock=clock,
    )
    out.u = 2.0 * cfg.threshold
    out.a = 1.0
    out.x = 0.0
    mon = StateMonitor(out, "u", record=True, clock=clock)
    Network(out, mon).run(duration_ms * ms)
    return _record_u(mon)
