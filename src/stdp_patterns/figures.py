"""Minimal figure helpers (extended in B10)."""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from .neuron import SPIKE_TIME_MS, analytic_epsp_shape, probe_epsp


def save_epsp_figure(cfg, out_path: str | Path) -> Path:
    """Save side-by-side Brian2 EPSP kernel probe and analytic shape PNG.

    Accepts a RunConfig (uses cfg.neuron and cfg.dt_s) or a NeuronConfig directly.
    """
    neuron_cfg = getattr(cfg, "neuron", cfg)
    dt_s = float(getattr(cfg, "dt_s", 1e-4))
    t_ms, u = probe_epsp(neuron_cfg, dt_s=dt_s, duration_ms=100.0)
    after = t_ms >= SPIKE_TIME_MS
    t_after = t_ms[after] - t_ms[after][0]
    u_after = u[after]
    analytic = analytic_epsp_shape(t_after, neuron_cfg.tau_m_ms, neuron_cfg.tau_syn_ms)

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig, (ax_probe, ax_shape) = plt.subplots(1, 2, figsize=(10, 4))
    ax_probe.plot(t_after, u_after)
    ax_probe.set_title("Brian2 EPSP probe")
    ax_probe.set_xlabel("time after spike (ms)")
    ax_probe.set_ylabel("u (threshold units)")
    ax_shape.plot(t_after, analytic, label="analytic shape")
    ax_shape.plot(t_after, u_after / u_after.max(), "--", label="probe (normalized)")
    ax_shape.set_title("Analytic EPSP shape")
    ax_shape.set_xlabel("time after spike (ms)")
    ax_shape.legend()
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out
