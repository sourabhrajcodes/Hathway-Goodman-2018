"""Behavior metrics and success criterion (claim ledger row CL-METRICS-1).

Brief-specified clean-room variant of upstream ``run_simulation.py`` 228-282
(claim ledger ``CL-METRICS-1``, §(d)). Differences from upstream: per-window
first-spike latency instead of mean over all positive-latency tail spikes; no
80% tail-spike-count guard / -1 sentinel; window selection by start in
``[eval_start_s, eval_end_s)`` instead of tripled 50 ms histogram bins. Carry all
differences to ``docs/deviation_log.md`` (B8).

Evaluated over an evaluation tail whose upstream default is
``eval_end = min(duration_s / 3, 150)`` at call sites (e.g. 300-450 s for the
450 s run). Local boundary conventions: pattern windows are those with start in
``[eval_start_s, eval_end_s)`` (a window may extend past ``eval_end_s``; spikes
outside the evaluation range are ignored), windows are half-open
``[start, start + pattern_duration_s)``, latency is the first spike in the hit
window, and false alarms are in-range output spikes outside every in-range
pattern window.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

HIT_RATE_MIN = 0.98
MAX_MEAN_LATENCY_MS = 10.0


@dataclass(frozen=True)
class BehaviorSummary:
    hit_rate: float
    false_alarm_count: int
    mean_latency_ms: float
    n_output_spikes: int
    n_pattern_windows: int
    success: bool


def evaluate_behavior(
    output_spike_times_s,
    pattern_starts_s,
    pattern_duration_s: float,
    eval_start_s: float,
    eval_end_s: float,
) -> BehaviorSummary:
    """Summarize output spikes against pattern windows in ``[eval_start_s, eval_end_s)``."""
    starts = np.asarray(pattern_starts_s, dtype=float)
    starts = starts[(starts >= eval_start_s) & (starts < eval_end_s)]
    if starts.size == 0:
        raise ValueError("no pattern windows in evaluation range")

    out = np.asarray(output_spike_times_s, dtype=float)
    out = out[(out >= eval_start_s) & (out < eval_end_s)]

    hit_latencies_ms: list[float] = []
    in_window = np.zeros(out.size, dtype=bool)
    for start in starts:
        mask = (out >= start) & (out < start + pattern_duration_s)
        in_window |= mask
        if mask.any():
            hit_latencies_ms.append(float(out[mask].min() - start) * 1000.0)

    n_pattern_windows = int(starts.size)
    hit_rate = len(hit_latencies_ms) / n_pattern_windows
    false_alarm_count = int(np.count_nonzero(~in_window))
    mean_latency_ms = (
        float(np.mean(hit_latencies_ms)) if hit_latencies_ms else float("nan")
    )
    success = bool(
        hit_rate > HIT_RATE_MIN
        and false_alarm_count == 0
        and 0.0 < mean_latency_ms < MAX_MEAN_LATENCY_MS
    )
    return BehaviorSummary(
        hit_rate=hit_rate,
        false_alarm_count=false_alarm_count,
        mean_latency_ms=mean_latency_ms,
        n_output_spikes=int(out.size),
        n_pattern_windows=n_pattern_windows,
        success=success,
    )
