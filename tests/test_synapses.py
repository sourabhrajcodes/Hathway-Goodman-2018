import math

import numpy as np
import pytest

from stdp_patterns.config import SynapseConfig
from stdp_patterns.synapses import (
    probe_brian_weight,
    reference_rnn_weights,
    reference_weight_trajectory,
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


def test_unsupported_rule_raises_and_rnn_alias_rejects_other_rules():
    bad = SynapseConfig(rule="bogus")
    with pytest.raises(ValueError):
        reference_weight_trajectory([10.0], [15.0], bad)
    with pytest.raises(ValueError):
        reference_rnn_weights([10.0], [15.0], bad)
    with pytest.raises(ValueError):
        synapse_code(bad)
    with pytest.raises(ValueError):
        probe_brian_weight(bad, [10.0], [15.0])
    bad_tie = SynapseConfig(rule="nn", tie_policy="bogus")
    with pytest.raises(ValueError):
        reference_weight_trajectory([10.0], [15.0], bad_tie)
    with pytest.raises(ValueError):
        synapse_code(bad_tie)
    for rule in ("nn", "ata"):
        cfg = SynapseConfig(w_initial=0.5, rule=rule)
        with pytest.raises(ValueError):
            reference_rnn_weights([10.0], [15.0], cfg)
        _, w = reference_weight_trajectory([10.0], [15.0], cfg)
        assert w[-1] == pytest.approx(0.5 + expected_ltp(cfg, 5.0))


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


@pytest.mark.parametrize("rule", ["rnn", "nn", "ata"])
def test_synapse_code_contract(rule):
    cfg = SynapseConfig(w_initial=0.5, w_min=0.1, w_max=0.9, rule=rule)
    model, on_pre, on_post = synapse_code(cfg)
    assert on_pre.splitlines()[0] == "x_post += w"
    assert "event-driven" in model
    assert "0.1" in on_pre and "0.9" in on_pre
    assert "0.1" in on_post and "0.9" in on_post


def test_rules_differ_on_alternating_sequence():
    base = dict(w_initial=0.5)
    pre, post = [10.0, 25.0], [15.0]
    w_rnn = reference_weight_trajectory(pre, post, SynapseConfig(**base, rule="rnn"))[1][-1]
    assert w_rnn == pytest.approx(
        0.5 + 2.0**-5 * math.exp(-5 / 16.8) - 0.85 * 2.0**-5 * math.exp(-10 / 33.7)
    )
    # pre10/post15/pre25 is strictly alternating: all three rules agree there
    # because no trace is reused after a pair.  A repeated post and pre then
    # separate NN (reuses last trace) and ATA (accumulates traces) from RNN.
    pre_alt, post_alt = [10.0, 25.0, 30.0], [15.0, 20.0]
    cfg_rnn = SynapseConfig(**base, rule="rnn")
    cfg_nn = SynapseConfig(**base, rule="nn")
    cfg_ata = SynapseConfig(**base, rule="ata")
    w_rnn = reference_weight_trajectory(pre_alt, post_alt, cfg_rnn)[1][-1]
    w_nn = reference_weight_trajectory(pre_alt, post_alt, cfg_nn)[1][-1]
    w_ata = reference_weight_trajectory(pre_alt, post_alt, cfg_ata)[1][-1]
    assert w_rnn == pytest.approx(0.5 + expected_ltp(cfg_rnn, 5.0) - expected_ltd(cfg_rnn, 5.0))
    assert w_nn == pytest.approx(
        0.5
        + expected_ltp(cfg_nn, 5.0)
        + expected_ltp(cfg_nn, 10.0)
        - expected_ltd(cfg_nn, 5.0)
        - expected_ltd(cfg_nn, 10.0)
    )
    assert w_ata == pytest.approx(
        0.5
        + expected_ltp(cfg_ata, 5.0)
        + expected_ltp(cfg_ata, 10.0)
        - expected_ltd(cfg_ata, 5.0)
        - 2 * expected_ltd(cfg_ata, 10.0)
        - expected_ltd(cfg_ata, 15.0)
    )
    assert w_nn != pytest.approx(w_rnn)
    assert w_ata != pytest.approx(w_nn)
    assert w_ata != pytest.approx(w_rnn)


def test_nn_reuses_decayed_last_trace_without_alternation_reset():
    cfg = SynapseConfig(w_initial=0.5, rule="nn")
    # post5 -> pre10 -> pre15: every pre spike depresses using last post at 5.
    _, w = reference_weight_trajectory([10.0, 15.0], [5.0], cfg)
    assert w[-1] == pytest.approx(
        0.5 - expected_ltd(cfg, 5.0) - expected_ltd(cfg, 10.0)
    )
    # pre10 -> pre12 -> post15 -> post20: each post potentiates using last pre at 12.
    _, w = reference_weight_trajectory([10.0, 12.0], [15.0, 20.0], cfg)
    assert w[-1] == pytest.approx(0.5 + expected_ltp(cfg, 3.0) + expected_ltp(cfg, 8.0))


def test_ata_accumulates_traces_across_same_kind_spikes():
    cfg = SynapseConfig(w_initial=0.5, rule="ata")
    # pre10 -> pre12 -> post15 -> post20: all four pre/post pairs contribute LTP.
    _, w = reference_weight_trajectory([10.0, 12.0], [15.0, 20.0], cfg)
    assert w[-1] == pytest.approx(
        0.5
        + expected_ltp(cfg, 3.0)
        + expected_ltp(cfg, 5.0)
        + expected_ltp(cfg, 8.0)
        + expected_ltp(cfg, 10.0)
    )
    # post5 -> post7 -> pre10: both post traces contribute LTD at pre10.
    _, w = reference_weight_trajectory([10.0], [5.0, 7.0], cfg)
    assert w[-1] == pytest.approx(
        0.5 - expected_ltd(cfg, 3.0) - expected_ltd(cfg, 5.0)
    )
    # Contrast: NN and RNN keep only the nearest previous spike.
    for rule in ("rnn", "nn"):
        other = SynapseConfig(w_initial=0.5, rule=rule)
        _, w = reference_weight_trajectory([10.0], [5.0, 7.0], other)
        assert w[-1] == pytest.approx(0.5 - expected_ltd(other, 3.0))


@pytest.mark.parametrize("rule", ["rnn", "nn", "ata"])
def test_empty_and_one_sided_spikes_return_initial_weight_all_rules(rule):
    cfg = SynapseConfig(w_initial=0.5, rule=rule)
    event_times, w = reference_weight_trajectory([], [], cfg)
    assert event_times.size == 0
    assert w[-1] == pytest.approx(0.5)
    event_times, w = reference_weight_trajectory([10.0, 12.0], [], cfg)
    assert np.array_equal(event_times, np.array([10.0, 12.0]))
    assert np.allclose(w, 0.5)
    event_times, w = reference_weight_trajectory([], [7.0], cfg)
    assert np.array_equal(event_times, np.array([7.0]))
    assert np.allclose(w, 0.5)


@pytest.mark.parametrize("rule", ["nn", "ata"])
def test_nn_and_ata_bounds_clip(rule):
    hi = SynapseConfig(w_initial=0.999, w_max=1.0, rule=rule)
    _, w = reference_weight_trajectory([10.0], [15.0], hi)
    assert w[-1] == 1.0
    lo = SynapseConfig(w_initial=0.001, w_min=0.0, rule=rule)
    _, w = reference_weight_trajectory([15.0], [10.0], lo)
    assert w[-1] == 0.0


@pytest.mark.parametrize("rule", ["nn", "ata"])
def test_nn_and_ata_ties_use_natural_pre_before_post_order(rule):
    for policy in ("pre_post", "mean_ltp_ltd", "no_op"):
        cfg = SynapseConfig(w_initial=0.5, rule=rule, tie_policy=policy)
        _, w = reference_weight_trajectory([10.0], [10.0], cfg)
        assert w[-1] == pytest.approx(0.5 + 2.0**-5)


def test_brian_matches_reference_for_nn_and_ata():
    for rule in ("nn", "ata"):
        cfg = SynapseConfig(w_initial=0.5, rule=rule)
        _, w = reference_weight_trajectory([10.0, 25.0], [15.0], cfg)
        assert probe_brian_weight(cfg, [10.0, 25.0], [15.0]) == pytest.approx(w[-1], abs=2e-3)


@pytest.mark.parametrize("rule", ["nn", "ata"])
def test_brian_matches_reference_for_nn_and_ata_distinguishing_sequences(rule):
    cfg = SynapseConfig(w_initial=0.5, rule=rule)
    for pre, post in (
        ([10.0, 25.0, 30.0], [15.0, 20.0]),
        ([10.0, 12.0], [15.0, 20.0]),
        ([10.0], [10.0]),
    ):
        _, w = reference_weight_trajectory(pre, post, cfg)
        assert probe_brian_weight(cfg, pre, post) == pytest.approx(w[-1], abs=2e-3)
