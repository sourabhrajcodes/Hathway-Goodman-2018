"""RNN-style STDP rule oracle, Brian2 synapse code, and Δt=0 tie policies.

The RNN rule strictly alternates depression and potentiation using nearest
spikes: every pre spike applies EPSP ``x_post += w`` with the old weight and
pairs with the pending post spike (LTD); every post spike pairs with the
pending pre spike (LTP).  Each spike overwrites the pending spike of its own
kind, so consecutive pre or post spikes keep only the nearest one, and a
successful pairing clears the opposite pending spike.

Simultaneous pre/post spikes (times within ``TIE_TOL_MS = 1e-9 ms``) are
processed in one bin with pre before post.  Tie policies:
  - ``pre_post``: pre processed before post -> ``+a_plus``.
  - ``mean_ltp_ltd``: ``0.5 * (a_plus + a_minus)`` (pre-registered midpoint
    magnitude; the same-step LTP trace is ``a_plus`` and adds
    ``0.5 * (a_minus - a_plus)``).
  - ``no_op``: no weight change.
Weights are clipped to ``[w_min, w_max]`` after every event/update.

Brian2 realization: event-driven traces ``apre``/``apost`` decay exactly
between events; a spike resets its own trace to 1 and zeroes the opposite
trace after using it, reproducing alternating nearest-pair updates.  In
Brian2 2.10.1 the pre pathway runs before the post pathway within one time
step, so ``pre_post`` is the default ordering; the other tie policies detect
a same-step pre via ``last_pre_t`` when the post pathway runs.
"""
from __future__ import annotations

import math
from collections.abc import Sequence

import numpy as np
from brian2 import Clock, Network, SpikeGeneratorGroup, Synapses, ms

from .config import SynapseConfig

TIE_TOL_MS = 1e-9
_TIE_POLICIES = ("pre_post", "mean_ltp_ltd", "no_op")


def _check_rnn(cfg: SynapseConfig) -> None:
    if cfg.rule != "rnn":
        raise ValueError(f"STDP rule {cfg.rule!r} is not supported; expected 'rnn'")
    if cfg.tie_policy not in _TIE_POLICIES:
        raise ValueError(
            f"unknown tie_policy {cfg.tie_policy!r}; expected one of {_TIE_POLICIES}"
        )


def _tie_delta(cfg: SynapseConfig) -> float:
    if cfg.tie_policy == "pre_post":
        return float(cfg.a_plus)
    if cfg.tie_policy == "mean_ltp_ltd":
        return 0.5 * (float(cfg.a_plus) + float(cfg.a_minus))
    return 0.0


def reference_rnn_weights(
    pre_times_ms: Sequence[float],
    post_times_ms: Sequence[float],
    cfg: SynapseConfig,
) -> tuple[np.ndarray, np.ndarray]:
    """Pure-NumPy RNN STDP oracle: return (sorted event times, weight after each event).

    Events within ``TIE_TOL_MS`` form one tie bin processed pre-before-post;
    output event times are sorted, while the weight sequence follows processing
    order (identical to time order except for sub-tolerance near-ties).
    With no spikes, returns empty event times and the initial weight.
    """
    _check_rnn(cfg)
    pre = np.sort(np.asarray(pre_times_ms, dtype=np.float64).ravel())
    post = np.sort(np.asarray(post_times_ms, dtype=np.float64).ravel())
    w_min, w_max = float(cfg.w_min), float(cfg.w_max)
    w_initial = float(np.clip(cfg.w_initial, w_min, w_max))
    if pre.size == 0 and post.size == 0:
        return np.empty(0, dtype=np.float64), np.array([w_initial], dtype=np.float64)

    events = [(float(t), 0) for t in pre] + [(float(t), 1) for t in post]
    events.sort(key=lambda e: (e[0], e[1]))
    clusters: list[list[tuple[float, int]]] = []
    for event in events:
        if clusters and event[0] - clusters[-1][0][0] <= TIE_TOL_MS:
            clusters[-1].append(event)
        else:
            clusters.append([event])

    w = w_initial
    pending_pre: float | None = None
    pending_post: float | None = None
    weights = np.empty(len(events), dtype=np.float64)
    idx = 0
    for cluster in clusters:
        ordered = sorted(cluster, key=lambda e: (e[1], e[0]))
        for t, kind in ordered:
            if kind == 0:  # pre spike: EPSP happens in Brian2 before this update
                if pending_post is None:
                    pending_pre = t
                elif abs(t - pending_post) <= TIE_TOL_MS:
                    w += _tie_delta(cfg)
                    pending_post = t
                    pending_pre = None
                else:
                    dt = t - pending_post
                    w -= cfg.a_minus * math.exp(-dt / cfg.tau_minus_ms)
                    pending_post = None
                    pending_pre = t
            else:  # post spike
                if pending_pre is None:
                    pending_post = t
                elif abs(t - pending_pre) <= TIE_TOL_MS:
                    w += _tie_delta(cfg)
                    pending_pre = None
                    pending_post = t
                else:
                    dt = t - pending_pre
                    w += cfg.a_plus * math.exp(-dt / cfg.tau_plus_ms)
                    pending_pre = None
                    pending_post = t
            w = min(max(w, w_min), w_max)
            weights[idx] = w
            idx += 1

    event_times = np.sort(np.concatenate((pre, post)))
    return event_times, weights


def _rnn_code_parts(cfg: SynapseConfig) -> tuple[str, str, str]:
    """Shared Brian2 traces and event code, without the EPSP line."""
    _check_rnn(cfg)
    a_plus = float(cfg.a_plus)
    a_minus = float(cfg.a_minus)
    tau_plus = float(cfg.tau_plus_ms)
    tau_minus = float(cfg.tau_minus_ms)
    w_min = float(cfg.w_min)
    w_max = float(cfg.w_max)

    model = (
        "w : 1\n"
        "last_pre_t : second\n"
        f"dapre/dt = -apre/({tau_plus!r}*ms) : 1 (event-driven)\n"
        f"dapost/dt = -apost/({tau_minus!r}*ms) : 1 (event-driven)\n"
    )
    on_pre = (
        f"w = clip(w - {a_minus!r}*apost, {w_min!r}, {w_max!r})\n"
        "apost = 0\n"
        "apre = 1\n"
        "last_pre_t = t\n"
    )
    if cfg.tie_policy == "pre_post":
        on_post = (
            f"w = clip(w + {a_plus!r}*apre, {w_min!r}, {w_max!r})\n"
            "apre = 0\n"
            "apost = 1\n"
        )
    elif cfg.tie_policy == "mean_ltp_ltd":
        mean_delta = 0.5 * (a_plus + a_minus)
        on_post = (
            "tie = int(t == last_pre_t) * int(apre > 0)\n"
            f"w = clip(w + {a_plus!r}*apre + tie*({mean_delta!r} - {a_plus!r}), "
            f"{w_min!r}, {w_max!r})\n"
            "apre = 0\n"
            "apost = 1\n"
        )
    else:  # no_op
        on_post = (
            "tie = int(t == last_pre_t) * int(apre > 0)\n"
            f"w = clip(w + {a_plus!r}*apre*(1 - tie), {w_min!r}, {w_max!r})\n"
            "apre = 0\n"
            "apost = 1\n"
        )
    return model, on_pre, on_post


def synapse_code(cfg: SynapseConfig) -> tuple[str, str, str]:
    """Return (model_equations, on_pre, on_post) for a Brian2 Synapses RNN rule."""
    model, on_pre, on_post = _rnn_code_parts(cfg)
    return model, "x_post += w\n" + on_pre, on_post


def probe_brian_weight(
    cfg: SynapseConfig,
    pre_times_ms: Sequence[float],
    post_times_ms: Sequence[float],
    dt_ms: float = 0.05,
) -> float:
    """Run a 1-to-1 pre/post SpikeGeneratorGroup network and return final weight.

    The probe target is a SpikeGeneratorGroup (no ``x`` variable), so it uses
    the same STDP code without the EPSP ``x_post += w`` line.
    """
    model, on_pre, on_post = _rnn_code_parts(cfg)
    clock = Clock(dt=dt_ms * ms)
    pre_ms = np.sort(np.asarray(pre_times_ms, dtype=np.float64).ravel())
    post_ms = np.sort(np.asarray(post_times_ms, dtype=np.float64).ravel())
    pre_group = SpikeGeneratorGroup(
        1, np.zeros(pre_ms.size, dtype=int), pre_ms * ms, clock=clock
    )
    post_group = SpikeGeneratorGroup(
        1, np.zeros(post_ms.size, dtype=int), post_ms * ms, clock=clock
    )
    syn = Synapses(
        pre_group,
        post_group,
        model=model,
        on_pre=on_pre,
        on_post=on_post,
        clock=clock,
    )
    syn.connect(i=0, j=0)
    syn.w = float(cfg.w_initial)
    max_t = max(
        float(pre_ms[-1]) if pre_ms.size else 0.0,
        float(post_ms[-1]) if post_ms.size else 0.0,
    )
    Network(pre_group, post_group, syn).run((max_t + 5.0 * dt_ms) * ms)
    return float(np.asarray(syn.w).reshape(-1)[0])
