from dataclasses import FrozenInstanceError
from pathlib import Path

import pytest
from stdp_patterns.config import (
    InputConfig, NeuronConfig, RunConfig, SynapseConfig,
    load_config, validate_config, config_hash,
)

def test_paper_defaults():
    cfg = RunConfig()
    assert cfg.input.n_neurons == 2000
    assert cfg.input.pattern_fraction == 0.5
    assert cfg.input.jitter_sd_ms == 1.0
    assert cfg.neuron.threshold == 500.0
    assert cfg.neuron.afterpotential_A == -1500.0
    assert cfg.synapse.w_initial == 0.475
    assert cfg.synapse.a_plus == 2.0**-5
    assert cfg.synapse.a_minus == 0.85 * 2.0**-5

@pytest.mark.parametrize("cfg", [
    RunConfig(dt_s=0.0),
    RunConfig(duration_s=-1.0),
    RunConfig(input=InputConfig(pattern_fraction=1.5)),
    RunConfig(neuron=NeuronConfig(epsp_mode="bogus")),
    RunConfig(neuron=NeuronConfig(integrator="bogus")),
    RunConfig(synapse=SynapseConfig(rule="bogus")),
    RunConfig(synapse=SynapseConfig(tie_policy="bogus")),
])
def test_invalid_rejected(cfg):
    with pytest.raises(ValueError):
        validate_config(cfg)

def test_hash_stable_and_sensitive(tmp_path):
    a, b = RunConfig(), RunConfig()
    assert config_hash(a) == config_hash(b)
    assert config_hash(a) != config_hash(RunConfig(seed=1))

def test_hash_is_sha256_hex():
    h = config_hash(RunConfig())
    assert len(h) == 64
    assert all(c in "0123456789abcdef" for c in h)

def test_load_config_toml_override_round_trip(tmp_path):
    path = tmp_path / "cfg.toml"
    path.write_text(
        'seed = 7\n'
        'duration_s = 12.5\n'
        '\n'
        '[input]\n'
        'n_neurons = 200\n'
        '\n'
        '[synapse]\n'
        'rule = "nn"\n',
        encoding="utf-8",
    )
    cfg = load_config(path)
    assert cfg.seed == 7
    assert cfg.duration_s == 12.5
    assert cfg.input.n_neurons == 200
    assert cfg.synapse.rule == "nn"
    # Unspecified fields keep paper defaults.
    assert cfg.input.pattern_fraction == 0.5
    assert cfg.neuron.threshold == 500.0
    assert cfg.synapse.w_initial == 0.475
    assert config_hash(cfg) != config_hash(RunConfig())
    # str path also accepted.
    assert load_config(str(path)) == cfg

def test_load_config_rejects_invalid(tmp_path):
    path = tmp_path / "bad.toml"
    path.write_text('dt_s = -0.1\n', encoding="utf-8")
    with pytest.raises(ValueError):
        load_config(path)

def test_load_config_rejects_unknown_key(tmp_path):
    path = tmp_path / "bad_key.toml"
    path.write_text('[neuron]\nnope = 1\n', encoding="utf-8")
    with pytest.raises(ValueError):
        load_config(path)

def test_configs_are_frozen():
    cfg = RunConfig()
    with pytest.raises(FrozenInstanceError):
        cfg.seed = 1
    with pytest.raises(FrozenInstanceError):
        cfg.input.n_neurons = 3
    with pytest.raises(FrozenInstanceError):
        cfg.neuron.threshold = 1.0
    with pytest.raises(FrozenInstanceError):
        cfg.synapse.rule = "nn"

@pytest.mark.parametrize("cfg", [
    RunConfig(input=InputConfig(pattern_fraction=-0.1)),
    RunConfig(input=InputConfig(deletion_fraction=1.1)),
    RunConfig(input=InputConfig(jitter_sd_ms=-0.5)),
    RunConfig(input=InputConfig(min_rate_hz=0.0)),
    RunConfig(input=InputConfig(max_rate_hz=-1.0)),
    RunConfig(input=InputConfig(mean_rate_hz=0.0)),
    RunConfig(input=InputConfig(pattern_duration_ms=0.0)),
    RunConfig(input=InputConfig(pattern_frequency=0.0)),
    RunConfig(input=InputConfig(pattern_frequency=1.5)),
    RunConfig(input=InputConfig(n_neurons=0)),
    RunConfig(input=InputConfig(jitter_sd_ms=float("nan"))),
    RunConfig(dt_s=float("inf")),
    RunConfig(duration_s=float("nan")),
    RunConfig(neuron=NeuronConfig(tau_m_ms=0.0)),
    RunConfig(neuron=NeuronConfig(tau_s_ms=-1.0)),
    RunConfig(neuron=NeuronConfig(tau_syn_ms=0.0)),
    RunConfig(neuron=NeuronConfig(afterpotential_A=1.0)),
    RunConfig(neuron=NeuronConfig(threshold=float("nan"))),
    RunConfig(synapse=SynapseConfig(w_initial=1.5)),
    RunConfig(synapse=SynapseConfig(w_min=1.0, w_max=0.0, w_initial=0.5)),
    RunConfig(synapse=SynapseConfig(tau_plus_ms=0.0)),
    RunConfig(synapse=SynapseConfig(tau_minus_ms=-1.0)),
    RunConfig(synapse=SynapseConfig(a_plus=float("nan"))),
    RunConfig(synapse=SynapseConfig(a_minus=-1.0)),
    RunConfig(seed=-1),
])
def test_more_invalid_rejected(cfg):
    with pytest.raises(ValueError):
        validate_config(cfg)

def test_valid_variants_accepted():
    validate_config(RunConfig(
        input=InputConfig(pattern_fraction=0.0, deletion_fraction=1.0, jitter_sd_ms=0.0),
        neuron=NeuronConfig(epsp_mode="jump", integrator="exact", afterpotential_A=0.0),
        synapse=SynapseConfig(rule="ata", tie_policy="no_op"),
    ))
    validate_config(RunConfig(
        neuron=NeuronConfig(epsp_mode="kernel", integrator="linear"),
        synapse=SynapseConfig(rule="rnn", tie_policy="pre_post"),
    ))
    validate_config(RunConfig(
        neuron=NeuronConfig(epsp_mode="kernel", integrator="linear"),
        synapse=SynapseConfig(rule="nn", tie_policy="mean_ltp_ltd"),
    ))
