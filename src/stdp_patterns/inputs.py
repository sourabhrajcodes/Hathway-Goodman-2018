"""Deterministic input spike-train generation (clean-room reconstruction)."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np

from .config import InputConfig, RunConfig, validate_config

NOISE_RATE_HZ = 10.0
ENVELOPE_PERIOD_S = 1.0
MAX_SILENCE_S = 0.05
SLOT_S = 0.05


@dataclass(frozen=True)
class InputSpikes:
    times_s: np.ndarray
    neuron_ids: np.ndarray
    pattern_starts_s: np.ndarray
    pattern_neuron_ids: np.ndarray
    duplicate_fraction: float


def _bridge_silences(times: np.ndarray, duration_s: float, max_gap_s: float) -> np.ndarray:
    """Insert minimal extra spikes so no gap (including leading/trailing) exceeds max_gap_s."""
    if times.size == 0:
        n = int(np.ceil(duration_s / max_gap_s)) - 1
        return max_gap_s * np.arange(1, n + 1, dtype=np.float64)
    edges = np.concatenate(([0.0], times, [duration_s]))
    diffs = np.diff(edges)
    gaps = np.flatnonzero(diffs > max_gap_s)
    if gaps.size == 0:
        return times
    extra = [
        edges[i] + max_gap_s * np.arange(1, int(np.ceil(diffs[i] / max_gap_s)), dtype=np.float64)
        for i in gaps
    ]
    return np.concatenate((times, *extra))


def _poisson_uniform(rng: np.random.Generator, rate_hz: float, n: int, duration_s: float):
    counts = rng.poisson(rate_hz * duration_s, size=n)
    ids = np.repeat(np.arange(n, dtype=np.int32), counts)
    times = rng.uniform(0.0, duration_s, size=int(counts.sum()))
    return times, ids


def _pattern_slot_mask(n_slots: int, frequency: float, rng: np.random.Generator) -> np.ndarray:
    """Return the bool mask of pattern-present 50 ms slots (aligned to t=0).

    Semantics follow upstream ``make_pattern_presentation_array`` intent at the
    pre-registered fractions: ``0.5`` is the special strictly alternating
    ``[0, 1, 0, 1, ...]`` schedule (first pattern at 0.05 s); any other valid
    fraction targets ``floor(n_slots * frequency)`` non-adjacent slots by
    rejection sampling. Counts are capped at the maximum non-adjacent density
    ``ceil(n_slots / 2)``.
    """
    mask = np.zeros(n_slots, dtype=bool)
    if n_slots == 0:
        return mask
    if frequency == 0.5:
        mask[1::2] = True
        return mask
    target = min(int(np.floor(n_slots * frequency)), (n_slots + 1) // 2)
    # A maximal non-adjacent set on a path has size >= ceil(n/3), so the
    # rejection loop cannot dead-end while target <= ceil(n/3).
    if target <= (n_slots + 2) // 3:
        placed = 0
        while placed < target:
            idx = int(rng.integers(0, n_slots))
            if (
                mask[idx]
                or (idx > 0 and mask[idx - 1])
                or (idx + 1 < n_slots and mask[idx + 1])
            ):
                continue
            mask[idx] = True
            placed += 1
        return mask
    # Dense non-0.5 fractions: same non-adjacent slot set sampled directly.
    y = np.sort(rng.choice(n_slots - target + 1, size=target, replace=False))
    mask[y + np.arange(target)] = True
    return mask


def generate_inputs(input_cfg: InputConfig, duration_s: float, dt_s: float, seed: int) -> InputSpikes:
    """Generate base variable-rate trains, 10 Hz noise, and jittered pattern copies."""
    validate_config(RunConfig(seed=seed, dt_s=dt_s, duration_s=duration_s, input=input_cfg))
    rng = np.random.default_rng(seed)
    n = input_cfg.n_neurons
    duration_s = float(duration_s)
    dt_s = float(dt_s)

    # Base trains: per-neuron sinusoidal rate envelope within [min_rate, max_rate],
    # centered so base + constant noise averages to mean_rate_hz, sampled by thinning.
    base_mean = min(max(input_cfg.mean_rate_hz - NOISE_RATE_HZ, input_cfg.min_rate_hz), input_cfg.max_rate_hz)
    amplitude = min(base_mean - input_cfg.min_rate_hz, input_cfg.max_rate_hz - base_mean)
    peak_hz = base_mean + amplitude
    phases = rng.uniform(0.0, 2.0 * np.pi, size=n)
    base_times, base_ids = _poisson_uniform(rng, peak_hz, n, duration_s)
    env_hz = base_mean + amplitude * np.sin(2.0 * np.pi * base_times / ENVELOPE_PERIOD_S + phases[base_ids])
    accept = rng.random(base_times.size) < (env_hz / peak_hz)
    base_times = base_times[accept]
    base_ids = base_ids[accept]

    bridged_times, bridged_ids = [], []
    for i in range(n):
        t_i = _bridge_silences(np.sort(base_times[base_ids == i]), duration_s, MAX_SILENCE_S)
        bridged_times.append(t_i)
        bridged_ids.append(np.full(t_i.size, i, dtype=np.int32))
    base_times = np.concatenate(bridged_times) if bridged_times else np.empty(0, dtype=np.float64)
    base_ids = np.concatenate(bridged_ids) if bridged_ids else np.empty(0, dtype=np.int32)

    # Additive constant 10 Hz Poisson noise.
    noise_times, noise_ids = _poisson_uniform(rng, NOISE_RATE_HZ, n, duration_s)

    # Pattern timing: 50 ms slot grid aligned to t=0; floor/int slot count as upstream.
    n_slots = int(duration_s / SLOT_S)
    slot_mask = _pattern_slot_mask(n_slots, input_cfg.pattern_frequency, rng)
    pattern_starts = np.flatnonzero(slot_mask).astype(np.float64) * SLOT_S
    n_pattern = int(round(n * input_cfg.pattern_fraction))
    if n_pattern > 0:
        pattern_ids = np.sort(rng.choice(n, size=n_pattern, replace=False)).astype(np.int32)
    else:
        pattern_ids = np.empty(0, dtype=np.int32)

    bg_times = np.concatenate((base_times, noise_times))
    bg_ids = np.concatenate((base_ids, noise_ids))

    # Template = background spikes of pattern neurons in the first pattern window.
    pattern_duration_s = input_cfg.pattern_duration_ms / 1000.0
    if n_pattern > 0 and pattern_starts.size > 0:
        is_pattern = np.zeros(n, dtype=bool)
        is_pattern[pattern_ids] = True
        mask = is_pattern[bg_ids] & (bg_times < pattern_duration_s)
        template_times = bg_times[mask]
        template_ids = bg_ids[mask]
    else:
        template_times = np.empty(0, dtype=np.float64)
        template_ids = np.empty(0, dtype=np.int32)

    n_tmpl = template_times.size
    if n_tmpl > 0 and pattern_starts.size > 0:
        n_copies = pattern_starts.size * n_tmpl
        copy_ids = np.tile(template_ids, pattern_starts.size)
        copy_times = (
            np.repeat(pattern_starts, n_tmpl)
            + np.tile(template_times, pattern_starts.size)
            + rng.normal(0.0, input_cfg.jitter_sd_ms / 1000.0, size=n_copies)
        )
        keep = (rng.random(n_copies) >= input_cfg.deletion_fraction) & (copy_times >= 0.0) & (copy_times < duration_s)
        copy_times = copy_times[keep]
        copy_ids = copy_ids[keep]
    else:
        copy_times = np.empty(0, dtype=np.float64)
        copy_ids = np.empty(0, dtype=np.int32)

    all_times = np.concatenate((bg_times, copy_times))
    all_ids = np.concatenate((bg_ids, copy_ids))
    total_generated = all_times.size
    if total_generated:
        bins = np.floor(all_times / dt_s).astype(np.int64)
        keys = bins * n + all_ids.astype(np.int64)
        order = np.lexsort((all_times, keys))
        sorted_keys = keys[order]
        first = np.empty(total_generated, dtype=bool)
        first[0] = True
        first[1:] = sorted_keys[1:] != sorted_keys[:-1]
        kept = order[first]
        # Brian2's SpikeGeneratorGroup bins spikes with a +1e-3*dt shift before
        # checking for duplicate neuron/time-step pairs; drop those too so every
        # saved input train is accepted by the runner unchanged.
        kept_times = all_times[kept]
        kept_ids = all_ids[kept]
        brian_bins = np.floor((kept_times + 1.0e-3 * dt_s) / dt_s).astype(np.int64)
        brian_keys = brian_bins * n + kept_ids.astype(np.int64)
        order2 = np.lexsort((kept_times, brian_keys))
        sorted_keys2 = brian_keys[order2]
        first2 = np.empty(kept.size, dtype=bool)
        first2[0] = True
        first2[1:] = sorted_keys2[1:] != sorted_keys2[:-1]
        kept = kept[order2[first2]]
        duplicate_fraction = (total_generated - kept.size) / total_generated
        times = all_times[kept]
        ids = all_ids[kept]
        time_order = np.argsort(times, kind="stable")
        times = times[time_order].astype(np.float64, copy=False)
        ids = ids[time_order].astype(np.int32, copy=False)
    else:
        times = np.empty(0, dtype=np.float64)
        ids = np.empty(0, dtype=np.int32)
        duplicate_fraction = 0.0

    return InputSpikes(
        times_s=times,
        neuron_ids=ids,
        pattern_starts_s=np.asarray(pattern_starts, dtype=np.float64),
        pattern_neuron_ids=pattern_ids,
        duplicate_fraction=float(duplicate_fraction),
    )


def save_inputs(spikes: InputSpikes, path: str | Path) -> None:
    np.savez(
        path,
        times_s=spikes.times_s,
        neuron_ids=spikes.neuron_ids,
        pattern_starts_s=spikes.pattern_starts_s,
        pattern_neuron_ids=spikes.pattern_neuron_ids,
        duplicate_fraction=np.float64(spikes.duplicate_fraction),
    )


def load_inputs(path: str | Path) -> InputSpikes:
    with np.load(path, allow_pickle=False) as data:
        return InputSpikes(
            times_s=np.asarray(data["times_s"], dtype=np.float64),
            neuron_ids=np.asarray(data["neuron_ids"], dtype=np.int32),
            pattern_starts_s=np.asarray(data["pattern_starts_s"], dtype=np.float64),
            pattern_neuron_ids=np.asarray(data["pattern_neuron_ids"], dtype=np.int32),
            duplicate_fraction=float(data["duplicate_fraction"]),
        )
