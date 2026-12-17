"""Brian2 network builder and simulation runner."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from brian2 import (
    Clock,
    Network,
    NeuronGroup,
    SpikeGeneratorGroup,
    SpikeMonitor,
    Synapses,
    ms,
    second,
)

from .config import RunConfig
from .inputs import InputSpikes
from .neuron import REFRACTORY_MS, RESET_RULE, THRESHOLD_CONDITION, neuron_equations
from .synapses import synapse_code


@dataclass(frozen=True)
class SimulationResult:
    output_spike_times_s: np.ndarray
    final_weights: np.ndarray
    input_spike_count: int
    input_neuron_ids: np.ndarray
    input_spike_times_s: np.ndarray


def run_simulation(cfg: RunConfig, spikes: InputSpikes) -> SimulationResult:
    """Simulate the input->output STDP network on a local clock for cfg.duration_s."""
    clock = Clock(dt=cfg.dt_s * second)
    times_s = np.asarray(spikes.times_s, dtype=np.float64)
    neuron_ids = np.asarray(spikes.neuron_ids, dtype=np.int64)
    inputs = SpikeGeneratorGroup(
        cfg.input.n_neurons, neuron_ids, times_s * second, clock=clock
    )
    output = NeuronGroup(
        1,
        model=neuron_equations(cfg.neuron),
        threshold=THRESHOLD_CONDITION,
        reset=RESET_RULE,
        refractory=REFRACTORY_MS * ms,
        method=cfg.neuron.integrator,
        clock=clock,
    )
    model, on_pre, on_post = synapse_code(cfg.synapse)
    synapses = Synapses(
        inputs,
        output,
        model=model,
        on_pre=on_pre,
        on_post=on_post,
        method=cfg.neuron.integrator,
        clock=clock,
    )
    n = cfg.input.n_neurons
    synapses.connect(i=np.arange(n), j=np.zeros(n, dtype=np.int64))
    synapses.w = cfg.synapse.w_initial
    monitor = SpikeMonitor(output)
    Network(inputs, output, synapses, monitor).run(cfg.duration_s * second)

    output_times = np.sort(np.asarray(monitor.t / second, dtype=np.float64))
    return SimulationResult(
        output_spike_times_s=output_times,
        final_weights=np.asarray(synapses.w, dtype=np.float64).reshape(-1),
        input_spike_count=int(times_s.size),
        input_neuron_ids=np.array(spikes.neuron_ids, dtype=np.int32, copy=True),
        input_spike_times_s=np.array(times_s, dtype=np.float64, copy=True),
    )
