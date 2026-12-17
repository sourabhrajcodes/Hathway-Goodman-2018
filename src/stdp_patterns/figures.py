"""Figure helpers: EPSP probe and reduced-reproduction comparison figures (B10)."""
from __future__ import annotations

import dataclasses
import json
import math
import shlex
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .config import RunConfig, config_hash, load_config
from .metrics import HIT_RATE_MIN, MAX_MEAN_LATENCY_MS
from .neuron import SPIKE_TIME_MS, analytic_epsp_shape, probe_epsp
from .synapses import reference_weight_trajectory

REPO_ROOT = Path(__file__).resolve().parents[2]
COMPARISON_FIGURE_NAMES = (
    "fig1_epsp_kernel.png",
    "fig2_learning_rules.png",
    "fig3_raster_weights.png",
    "fig4_manifest_summary.png",
)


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


def _save_figure(fig, out_path: str | Path) -> Path:
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _resolve_config(results_dir: Path) -> RunConfig:
    """Resolve the run config whose hash matches manifest['config_hash'].

    Candidates in order: local config.toml, manifest command --config path,
    repo reduced_baseline.toml, RunConfig defaults. A candidate is accepted only
    when config_hash(candidate) equals the manifest hash; otherwise ValueError is
    raised so figures/regenerated arrays never silently use the wrong config.
    """
    manifest_path = results_dir / "manifest.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"missing manifest.json in {results_dir}")
    manifest = _read_json(manifest_path)
    expected = manifest.get("config_hash") if isinstance(manifest, dict) else None
    if not isinstance(expected, str) or not expected:
        raise ValueError(
            f"cannot resolve config for {results_dir}: manifest.json has no config_hash"
        )

    candidates: list[tuple[str, Path]] = [
        ("local config.toml", results_dir / "config.toml")
    ]
    try:
        tokens = shlex.split(str(manifest.get("command", "")))
    except (ValueError, TypeError):
        tokens = []
    if "--config" in tokens:
        idx = tokens.index("--config")
        if idx + 1 < len(tokens):
            candidates.append(("manifest --config", Path(tokens[idx + 1])))
    candidates.append(
        (
            "repo reduced_baseline.toml",
            REPO_ROOT / "experiments" / "configs" / "reduced_baseline.toml",
        )
    )

    tried: list[str] = []
    for label, path in candidates:
        if not path.exists():
            tried.append(f"{label}={path} (missing)")
            continue
        try:
            cfg = load_config(path)
        except (OSError, ValueError) as exc:
            tried.append(f"{label}={path} (unreadable: {exc})")
            continue
        actual = config_hash(cfg)
        if actual == expected:
            return cfg
        tried.append(f"{label}={path} (hash {actual})")

    default_cfg = RunConfig()
    default_hash = config_hash(default_cfg)
    if default_hash == expected:
        return default_cfg
    tried.append(f"RunConfig() defaults (hash {default_hash})")
    raise ValueError(
        f"cannot resolve config for {results_dir}: no candidate matches manifest "
        f"config_hash {expected}; tried: " + "; ".join(tried)
    )


def _load_simulation_arrays(results_dir: Path, cfg: RunConfig):
    """Load (output_spikes, final_weights, InputSpikes), regenerating from config if absent."""
    from .inputs import generate_inputs, load_inputs

    out_path = results_dir / "output_spikes.npy"
    weights_path = results_dir / "final_weights.npy"
    inputs_path = results_dir / "inputs.npz"
    if out_path.exists() and weights_path.exists() and inputs_path.exists():
        return (
            np.asarray(np.load(out_path), dtype=np.float64),
            np.asarray(np.load(weights_path), dtype=np.float64),
            load_inputs(inputs_path),
            False,
        )
    from .network import run_simulation
    from .seeds import seed_all

    seed_all(cfg.seed)
    spikes = generate_inputs(cfg.input, cfg.duration_s, cfg.dt_s, cfg.seed)
    result = run_simulation(cfg, spikes)
    return result.output_spike_times_s, result.final_weights, spikes, True


def _figure_epsp(cfg: RunConfig, out_path: Path) -> Path:
    t_ms, u = probe_epsp(cfg.neuron, dt_s=cfg.dt_s, duration_ms=100.0)
    after = t_ms >= SPIKE_TIME_MS
    t_after = t_ms[after] - t_ms[after][0]
    u_after = np.asarray(u[after], dtype=np.float64)
    analytic = analytic_epsp_shape(
        t_after, cfg.neuron.tau_m_ms, cfg.neuron.tau_syn_ms
    )
    peak = float(np.max(np.abs(u_after)))
    scale = peak if peak > 0.0 else 1.0

    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.plot(t_after, u_after / scale, label="Brian2 kernel EPSP probe (normalized)")
    ax.plot(t_after, analytic, "--", label="analytic shape (peak 1)")
    ax.set_title("EPSP kernel probe vs analytic shape [CL-EPSP-1, CL-FIG1]")
    ax.set_xlabel("time after spike (ms)")
    ax.set_ylabel("normalized u (peak 1)")
    ax.text(
        0.98,
        0.05,
        f"dt={cfg.dt_s:g} s, T={cfg.neuron.threshold:g}, "
        f"A={cfg.neuron.afterpotential_A:g}, probe peak u={peak:.4g}",
        transform=ax.transAxes,
        ha="right",
        fontsize=8,
    )
    ax.legend(loc="upper right")
    fig.tight_layout()
    return _save_figure(fig, out_path)


def _figure_learning_rules(cfg: RunConfig, out_path: Path) -> Path:
    pre_ms = [10.0, 25.0, 30.0]
    post_ms = [15.0, 20.0]
    base = cfg.synapse
    fig, ax = plt.subplots(figsize=(8, 4.5))
    labels = (
        ("rnn", "RNN (alternating nearest pair)"),
        ("nn", "NN (nearest-neighbour traces)"),
        ("ata", "ATA (all-to-all traces)"),
    )
    for rule, label in labels:
        rule_cfg = dataclasses.replace(base, rule=rule)
        times, weights = reference_weight_trajectory(pre_ms, post_ms, rule_cfg)
        ax.plot(
            times,
            weights,
            marker="o",
            drawstyle="steps-post",
            label=f"{label}: final {weights[-1]:.3f}",
        )
    ax.axhline(base.w_initial, color="0.5", ls=":", lw=1.0, label=f"w_initial={base.w_initial:g}")
    ax.axhline(base.w_min, color="0.8", lw=0.8)
    ax.axhline(base.w_max, color="0.8", lw=0.8)
    ax.set_title(
        "STDP rules on synthetic pre [10,25,30] ms, post [15,20] ms\n"
        "CL-FIG2 / CL-FIG7AB / CL-RULE-RNN / CL-RULE-NN / CL-RULE-ATA",
        fontsize=10,
    )
    ax.set_xlabel("event time (ms)")
    ax.set_ylabel("weight after event")
    ax.text(
        0.98,
        0.05,
        "pure NumPy oracle; synthetic illustration, not a network run",
        transform=ax.transAxes,
        ha="right",
        fontsize=8,
        color="0.35",
    )
    ax.legend(loc="lower left", fontsize=8)
    fig.tight_layout()
    return _save_figure(fig, out_path)


def _format_optional_ms(value) -> str:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return "n/a"
    return f"{float(value):.3f}" if math.isfinite(float(value)) else "n/a"


def _figure_raster_weights(
    results_dir: Path, cfg: RunConfig, summary: dict, out_path: Path
) -> Path:
    output_spikes, weights, spikes, regenerated = _load_simulation_arrays(results_dir, cfg)
    output_spikes = np.asarray(output_spikes, dtype=np.float64).ravel()
    weights = np.asarray(weights, dtype=np.float64).ravel()
    n_neurons = weights.size

    eval_start_s = float(summary.get("eval_start_s", 0.0))
    eval_end_s = float(summary.get("eval_end_s", cfg.duration_s))
    pattern_duration_s = float(
        summary.get("pattern_duration_s", cfg.input.pattern_duration_ms / 1000.0)
    )
    # Match metrics.evaluate_behavior: only spikes in [eval_start_s, eval_end_s) count.
    output_spikes = output_spikes[
        (output_spikes >= eval_start_s) & (output_spikes < eval_end_s)
    ]
    starts = np.asarray(spikes.pattern_starts_s, dtype=np.float64)
    tail_starts = starts[(starts >= eval_start_s) & (starts < eval_end_s)]
    if tail_starts.size == 0:
        raise ValueError("no pattern windows in evaluation range for raster figure")

    latencies_ms = np.full(tail_starts.size, np.nan)
    for i, start in enumerate(tail_starts):
        in_window = (output_spikes >= start) & (output_spikes < start + pattern_duration_s)
        if in_window.any():
            latencies_ms[i] = (output_spikes[in_window].min() - start) * 1000.0
    last_start = float(tail_starts.max())
    last_in_window = (output_spikes >= last_start) & (
        output_spikes < last_start + pattern_duration_s
    )
    if last_in_window.any():
        last_latency_text = f"{(output_spikes[last_in_window].min() - last_start) * 1000.0:.2f} ms"
    else:
        last_latency_text = "miss"

    is_pattern_neuron = np.zeros(n_neurons, dtype=bool)
    pat_ids = np.asarray(spikes.pattern_neuron_ids, dtype=np.int64)
    pat_ids = pat_ids[(pat_ids >= 0) & (pat_ids < n_neurons)]
    is_pattern_neuron[pat_ids] = True

    pad_s = 0.1
    win_start = last_start - pad_s
    win_end = last_start + pattern_duration_s + pad_s
    in_zoom = (spikes.times_s >= win_start) & (spikes.times_s < win_end)
    rel_ms = (np.asarray(spikes.times_s, dtype=np.float64)[in_zoom] - last_start) * 1000.0
    ids = np.asarray(spikes.neuron_ids, dtype=np.int64)[in_zoom]
    spike_is_pattern = is_pattern_neuron[ids] if ids.size else np.zeros(0, dtype=bool)
    out_zoom = (output_spikes >= win_start) & (output_spikes < win_end)
    out_rel_ms = (output_spikes[out_zoom] - last_start) * 1000.0

    fig = plt.figure(figsize=(11, 7.5))
    gs = fig.add_gridspec(2, 2, height_ratios=(1.25, 1.0), hspace=0.45, wspace=0.25)
    ax_raster = fig.add_subplot(gs[0, :])
    ax_weights = fig.add_subplot(gs[1, 0])
    ax_latency = fig.add_subplot(gs[1, 1])

    ax_raster.axvspan(0.0, pattern_duration_s * 1000.0, color="0.92", zorder=0, label="pattern window")
    if np.any(~spike_is_pattern):
        ax_raster.scatter(
            rel_ms[~spike_is_pattern], ids[~spike_is_pattern], s=3, alpha=0.5,
            color="tab:blue", label="input: non-pattern neuron",
        )
    if np.any(spike_is_pattern):
        ax_raster.scatter(
            rel_ms[spike_is_pattern], ids[spike_is_pattern], s=4, alpha=0.8,
            color="tab:orange", label="input: pattern neuron",
        )
    if out_rel_ms.size:
        ax_raster.scatter(
            out_rel_ms, np.full(out_rel_ms.size, n_neurons + 2.0), marker="|", s=120,
            color="tab:red", label="output spike",
        )
    zoom_end_s = min(win_end, max(cfg.duration_s, last_start + pattern_duration_s))
    ax_raster.set_ylim(-1.0, n_neurons + 5.0)
    ax_raster.set_xlim(-pad_s * 1000.0, (zoom_end_s - last_start) * 1000.0)
    suffix = " (regenerated from config)" if regenerated else ""
    ax_raster.set_title(
        f"Last eval pattern window t0={last_start:.2f} s, latency={last_latency_text} "
        f"[CL-FIG3]{suffix}",
        fontsize=10,
    )
    ax_raster.set_xlabel("time relative to pattern start (ms)")
    ax_raster.set_ylabel("input neuron id")
    ax_raster.legend(loc="upper right", ncol=3, fontsize=8)

    order = np.argsort(is_pattern_neuron, kind="stable")
    x = np.arange(n_neurons)
    ax_weights.vlines(
        x[order][~is_pattern_neuron[order]], 0.0, weights[order][~is_pattern_neuron[order]],
        color="tab:blue", lw=0.8, alpha=0.6, label="non-pattern",
    )
    ax_weights.vlines(
        x[order][is_pattern_neuron[order]], 0.0, weights[order][is_pattern_neuron[order]],
        color="tab:orange", lw=0.8, alpha=0.8, label="pattern",
    )
    ax_weights.axhline(cfg.synapse.w_initial, color="0.4", ls=":", lw=1.0, label="w_initial")
    mean_all = float(weights.mean())
    mean_pat = float(weights[is_pattern_neuron].mean()) if is_pattern_neuron.any() else float("nan")
    mean_non = float(weights[~is_pattern_neuron].mean()) if np.any(~is_pattern_neuron) else float("nan")
    ax_weights.set_title("Final weights [CL-FIG4]", fontsize=10)
    ax_weights.set_xlabel("input neuron index (pattern neurons last)")
    ax_weights.set_ylabel("weight")
    ax_weights.text(
        0.98,
        0.96,
        f"mean all={mean_all:.4f}\npattern={mean_pat:.4f}, other={mean_non:.4f}\n"
        f"range=[{weights.min():.4f}, {weights.max():.4f}]",
        transform=ax_weights.transAxes,
        ha="right",
        va="top",
        fontsize=8,
        bbox={"facecolor": "white", "alpha": 0.85, "edgecolor": "none", "pad": 2.0},
    )
    ax_weights.legend(loc="lower right", fontsize=8)

    valid_latency = np.isfinite(latencies_ms)
    if valid_latency.any():
        ax_latency.plot(
            tail_starts[valid_latency], latencies_ms[valid_latency], marker="o",
            ms=3, lw=0.8, color="tab:green", label="first-spike latency",
        )
    else:
        ax_latency.text(
            0.5, 0.5, "no output spikes in pattern windows", transform=ax_latency.transAxes,
            ha="center", va="center", fontsize=9,
        )
    ax_latency.axhline(10.0, color="tab:red", ls="--", lw=1.0, label="10 ms criterion")
    top = float(np.nanmax(latencies_ms)) * 1.2 if valid_latency.any() else 1.0
    ax_latency.set_ylim(0.0, max(11.0, top))
    ax_latency.set_title(
        f"Tail latency: mean={_format_optional_ms(summary.get('mean_latency_ms'))} ms, "
        f"hit_rate={float(summary.get('hit_rate', float('nan'))):.3f}, "
        f"FA={summary.get('false_alarm_count', 'n/a')}\n[CL-FIG3, CL-METRICS-1]",
        fontsize=10,
    )
    ax_latency.set_xlabel("pattern window start (s)")
    ax_latency.set_ylabel("latency (ms)")
    ax_latency.legend(loc="upper right", fontsize=8)

    fig.subplots_adjust(left=0.07, right=0.98, top=0.93, bottom=0.08, hspace=0.48, wspace=0.28)
    return _save_figure(fig, out_path)


def _verdict_text(summary: dict) -> str:
    """Render the success verdict from summary fields, naming the failed criteria."""
    if bool(summary.get("success", False)):
        return "SUCCESS: true"
    reasons: list[str] = []
    hit_rate = summary.get("hit_rate")
    try:
        hr = float(hit_rate)
    except (TypeError, ValueError):
        hr = None
    if hr is None or not math.isfinite(hr) or hr <= HIT_RATE_MIN:
        reasons.append(f"hit_rate={hit_rate} <= {HIT_RATE_MIN:g}")

    false_alarms = summary.get("false_alarm_count")
    valid_fa = (
        isinstance(false_alarms, (int, float))
        and not isinstance(false_alarms, bool)
        and math.isfinite(float(false_alarms))
    )
    if not valid_fa or false_alarms != 0:
        reasons.append(f"false_alarm_count={false_alarms} != 0")

    latency = summary.get("mean_latency_ms")
    try:
        lat = float(latency)
    except (TypeError, ValueError):
        lat = None
    if lat is None or not math.isfinite(lat) or not (0.0 < lat < MAX_MEAN_LATENCY_MS):
        reasons.append(f"mean_latency_ms={latency} not in (0, {MAX_MEAN_LATENCY_MS:g})")
    if not reasons:
        return "SUCCESS: false"
    return "SUCCESS: false (" + "; ".join(reasons) + ")"


def _figure_manifest_summary(
    manifest: dict, summary: dict, cfg: RunConfig, out_path: Path
) -> Path:
    packages = manifest.get("packages", {}) or {}
    cfg_hash = str(manifest.get("config_hash", "n/a"))
    preset = str(manifest.get("preset", "unknown"))
    manifest_lines = [
        "Manifest",
        "--------",
        f"git_sha:      {manifest.get('git_sha', 'n/a')}",
        f"config_hash:  {cfg_hash[:32]}",
        f"              {cfg_hash[32:]}",
        f"seed:         {manifest.get('seed', 'n/a')}",
        f"preset:       {manifest.get('preset', 'n/a')}",
        f"created_at:   {manifest.get('created_at', 'n/a')}",
        f"wall_time_s:  {float(manifest.get('wall_time_s', float('nan'))):.2f} s",
        "packages:",
    ]
    for key in ("numpy", "brian2", "matplotlib", "python"):
        manifest_lines.append(f"  {key}: {packages.get(key, 'n/a')}")
    summary_lines = [
        "Summary (behavior metrics)",
        "--------------------------",
        f"success:               {summary.get('success', 'n/a')}",
        f"hit_rate:              {summary.get('hit_rate', 'n/a')}",
        f"false_alarm_count:     {summary.get('false_alarm_count', 'n/a')}",
        f"mean_latency_ms:       {summary.get('mean_latency_ms', 'n/a')}",
        f"n_output_spikes:       {summary.get('n_output_spikes', 'n/a')} (eval tail)",
        f"n_pattern_windows:     {summary.get('n_pattern_windows', 'n/a')}",
        f"eval_start_s:          {summary.get('eval_start_s', 'n/a')}",
        f"eval_end_s:            {summary.get('eval_end_s', 'n/a')}",
        f"pattern_duration_s:    {summary.get('pattern_duration_s', 'n/a')}",
        f"input_spike_count:     {summary.get('input_spike_count', 'n/a')}",
        f"input_duplicate_frac:  {summary.get('input_duplicate_fraction', 'n/a')}",
    ]
    success = bool(summary.get("success", False))
    verdict = _verdict_text(summary)

    fig, ax = plt.subplots(figsize=(10.5, 4.6))
    ax.axis("off")
    ax.set_title(
        f"{preset.capitalize()} reproduction manifest & summary\n"
        "[CL-METRICS-1, CL-RUNTIME-1, CL-SOFTWARE-1, CL-DETERMINISM-1]",
        fontsize=11,
    )
    ax.text(
        0.02, 0.90, "\n".join(manifest_lines), transform=ax.transAxes, va="top", ha="left",
        family="monospace", fontsize=8.5,
    )
    ax.text(
        0.54, 0.90, "\n".join(summary_lines), transform=ax.transAxes, va="top", ha="left",
        family="monospace", fontsize=8.5,
    )
    ax.text(
        0.5, 0.11,
        "criterion: hit_rate > 0.98 AND false_alarm_count == 0 AND 0 < mean_latency_ms < 10",
        transform=ax.transAxes, ha="center", va="bottom", fontsize=8.5, color="0.3",
    )
    ax.text(
        0.5, 0.055, verdict, transform=ax.transAxes, ha="center", va="bottom",
        fontsize=10, fontweight="bold", color="tab:green" if success else "tab:red",
    )
    scope_label = "reduced, not paper scale" if preset == "reduced" else f"{preset} preset"
    ax.text(
        0.5, 0.015,
        f"scope: N={cfg.input.n_neurons}, duration={cfg.duration_s:g} s, "
        f"T={cfg.neuron.threshold:g}, A={cfg.neuron.afterpotential_A:g} "
        f"({scope_label}) | see docs/figure_map.md and docs/deviation_log.md",
        transform=ax.transAxes, ha="center", va="bottom", fontsize=8, color="0.3",
    )
    fig.subplots_adjust(left=0.01, right=0.99, top=0.86, bottom=0.02)
    return _save_figure(fig, out_path)


def save_comparison_figures(results_dir: str | Path, out_dir: str | Path) -> list[Path]:
    """Generate the four reduced-reproduction comparison PNGs (150 dpi, Agg backend).

    Figures: (1) EPSP kernel probe vs analytic shape, (2) ATA/NN/RNN weight
    trajectories on a synthetic pre/post sequence via the pure oracle, (3)
    last-eval-window raster + tail latency + final weights snapshot, (4)
    manifest/summary panel. Missing binary arrays for (3) are regenerated from
    the resolved config; missing manifest.json/summary.json raise FileNotFoundError.
    Returns the written paths in the order of COMPARISON_FIGURE_NAMES.
    """
    results_path = Path(results_dir)
    out_path = Path(out_dir)
    manifest_path = results_path / "manifest.json"
    summary_path = results_path / "summary.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"missing manifest.json in {results_path}")
    if not summary_path.exists():
        raise FileNotFoundError(f"missing summary.json in {results_path}")
    manifest = _read_json(manifest_path)
    summary = _read_json(summary_path)
    cfg = _resolve_config(results_path)
    out_path.mkdir(parents=True, exist_ok=True)
    names = COMPARISON_FIGURE_NAMES
    return [
        _figure_epsp(cfg, out_path / names[0]),
        _figure_learning_rules(cfg, out_path / names[1]),
        _figure_raster_weights(results_path, cfg, summary, out_path / names[2]),
        _figure_manifest_summary(manifest, summary, cfg, out_path / names[3]),
    ]
