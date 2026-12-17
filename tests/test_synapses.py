import math

import numpy as np
import pytest

from stdp_patterns.config import SynapseConfig
from stdp_patterns.synapses import (
    probe_brian_weight,
    reference_rnn_weights,
    synapse_code,
)


def expected_ltp(cfg, dt_ms):
    return cfg.a_plus * math.exp(-dt_ms / cfg.tau_plus_ms)


def expected_ltd(cfg, dt_ms):
    return cfg.a_minus * math.exp(-dt_ms / cfg.tau_minus_ms)


def test_single_ltp_and_ltd():
    cfg = SynapseConfig(w_initial=0.5)
    _, w = reference_rnn_weights([10.0], [15.0], cfg)
    assert w[-1] == pytest.approx(0.5 + expected_ltp(cfg, 5.0))
    _, w = reference_rnn_weights([15.0], [10.0], cfg)
    assert w[-1] == pytest.approx(0.5 - expected_ltd(cfg, 5.0))


def test_alternation_and_nearest():
    cfg = SynapseConfig(w_initial=0.5)
    # pre10 -> post15 (LTP 5) -> pre25 (LTD 10)
    _, w = reference_rnn_weights([10.0, 25.0], [15.0], cfg)
    assert w[-1] == pytest.approx(0.5 + expected_ltp(cfg, 5.0) - expected_ltd(cfg, 10.0))
    # pre10, pre12 -> post15 uses nearest pre12 (dt=3)
    _, w = reference_rnn_weights([10.0, 12.0], [15.0], cfg)
    assert w[-1] == pytest.approx(0.5 + expected_ltp(cfg, 3.0))
    # pre10 -> post15 -> post17 -> pre25 uses nearest post17 (dt=8)
    _, w = reference_rnn_weights([10.0, 25.0], [15.0, 17.0], cfg)
    assert w[-1] == pytest.approx(0.5 + expected_ltp(cfg, 5.0) - expected_ltd(cfg, 8.0))


MEAN_TIE_DELTA = 0.5 * (2.0**-5 + 0.85 * 2.0**-5)


def test_tie_policies():
    assert MEAN_TIE_DELTA == pytest.approx(0.02890625)
    base = dict(w_initial=0.5)
    _, w = reference_rnn_weights([10.0], [10.0], SynapseConfig(**base, tie_policy="pre_post"))
    assert w[-1] == pytest.approx(0.5 + 2.0**-5)
    _, w = reference_rnn_weights([10.0], [10.0], SynapseConfig(**base, tie_policy="mean_ltp_ltd"))
    assert w[-1] == pytest.approx(0.5 + MEAN_TIE_DELTA)
    _, w = reference_rnn_weights([10.0], [10.0], SynapseConfig(**base, tie_policy="no_op"))
    assert w[-1] == pytest.approx(0.5)


def test_bounds_clip():
    hi = SynapseConfig(w_initial=0.999, w_max=1.0)
    _, w = reference_rnn_weights([10.0], [15.0], hi)
    assert w[-1] == 1.0
    lo = SynapseConfig(w_initial=0.001, w_min=0.0)
    _, w = reference_rnn_weights([15.0], [10.0], lo)
    assert w[-1] == 0.0


def test_brian_matches_reference_for_separated_spikes():
    cfg = SynapseConfig(w_initial=0.5)
    pre, post = [10.0, 25.0], [15.0]
    _, w = reference_rnn_weights(pre, post, cfg)
    assert probe_brian_weight(cfg, pre, post) == pytest.approx(w[-1], abs=2e-3)


def test_non_rnn_rule_raises():
    cfg = SynapseConfig(rule="nn")
    with pytest.raises(ValueError):
        reference_rnn_weights([10.0], [15.0], cfg)
    with pytest.raises(ValueError):
        synapse_code(cfg)
    with pytest.raises(ValueError):
        probe_brian_weight(cfg, [10.0], [15.0])


def test_empty_and_one_sided_spikes_return_initial_weight():
    cfg = SynapseConfig(w_initial=0.5)
    event_times, w = reference_rnn_weights([], [], cfg)
    assert event_times.size == 0
    assert w[-1] == pytest.approx(0.5)

    event_times, w = reference_rnn_weights([10.0, 12.0], [], cfg)
    assert np.array_equal(event_times, np.array([10.0, 12.0]))
    assert np.allclose(w, 0.5)

    event_times, w = reference_rnn_weights([], [7.0], cfg)
    assert np.array_equal(event_times, np.array([7.0]))
    assert np.allclose(w, 0.5)


def test_tie_tolerance_detects_simultaneous_spikes():
    eps = 5e-10  # within 1e-9 ms tolerance
    for policy, delta in (
        ("pre_post", 2.0**-5),
        ("mean_ltp_ltd", MEAN_TIE_DELTA),
        ("no_op", 0.0),
    ):
        cfg = SynapseConfig(w_initial=0.5, tie_policy=policy)
        _, w = reference_rnn_weights([10.0 + eps], [10.0], cfg)
        assert w[-1] == pytest.approx(0.5 + delta)
        _, w = reference_rnn_weights([10.0], [10.0 + eps], cfg)
        assert w[-1] == pytest.approx(0.5 + delta)
    # Beyond tolerance: ordinary LTP toward the later post spike.
    cfg = SynapseConfig(w_initial=0.5)
    _, w = reference_rnn_weights([10.0], [10.0 + 1e-6], cfg)
    assert w[-1] == pytest.approx(0.5 + expected_ltp(cfg, 1e-6))


def test_tie_consumes_pending_state_and_later_pair_still_updates():
    cfg = SynapseConfig(w_initial=0.5, tie_policy="pre_post")
    # post5 -> pre10/post10 tie: LTD(5) from post5, then +a_plus at the tie.
    _, w = reference_rnn_weights([10.0], [5.0, 10.0], cfg)
    expected = 0.5 - expected_ltd(cfg, 5.0) + cfg.a_plus
    assert w[-1] == pytest.approx(expected)
    assert probe_brian_weight(cfg, [10.0], [5.0, 10.0]) == pytest.approx(expected, abs=2e-3)


@pytest.mark.parametrize(
    ("policy", "delta"),
    [
        ("pre_post", 2.0**-5),
        ("mean_ltp_ltd", 0.5 * (2.0**-5 + 0.85 * 2.0**-5)),
        ("no_op", 0.0),
    ],
)
def test_brian_tie_policy_matches_reference(policy, delta):
    cfg = SynapseConfig(w_initial=0.5, tie_policy=policy)
    _, w = reference_rnn_weights([10.0], [10.0], cfg)
    assert w[-1] == pytest.approx(0.5 + delta)
    assert probe_brian_weight(cfg, [10.0], [10.0]) == pytest.approx(0.5 + delta, abs=2e-3)


def test_synapse_code_contract():
    cfg = SynapseConfig(w_initial=0.5, w_min=0.1, w_max=0.9)
    model, on_pre, on_post = synapse_code(cfg)
    assert on_pre.splitlines()[0] == "x_post += w"
    assert "event-driven" in model
    assert "0.1" in on_pre and "0.9" in on_pre
    assert "0.1" in on_post and "0.9" in on_post
