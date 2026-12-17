import numpy as np

from stdp_patterns.config import NeuronConfig
from stdp_patterns.neuron import (
    analytic_epsp_shape,
    neuron_equations,
    probe_afterpotential,
    probe_epsp,
)


def test_kernel_epsp_shape_and_peak_time():
    t, u = probe_epsp(NeuronConfig(), dt_s=1e-4, duration_ms=100.0)
    sel = t >= 10.0  # after spike at 10 ms
    t_after, u_after = t[sel] - t[sel][0], u[sel]
    peak_idx = int(np.argmax(u_after))
    assert 4.0 <= t_after[peak_idx] <= 5.2  # analytic difference-of-exponential peak tau_m*tau_syn/(tau_m-tau_syn)*ln(tau_m/tau_syn) ~= 4.62 ms
    expected = analytic_epsp_shape(t_after, 10.0, 2.5)
    assert np.corrcoef(u_after / u_after.max(), expected)[0, 1] > 0.999


def test_afterpotential_goes_negative_and_decays():
    t, u = probe_afterpotential(NeuronConfig(), dt_s=1e-4, duration_ms=100.0)
    assert u.min() < 0.0
    assert abs(u[-1]) < 1.0  # threshold units T=500; returns near baseline within 100 ms


def test_jump_mode_has_immediate_jump():
    cfg = NeuronConfig(epsp_mode="jump", jump_delta_u=1.2)
    t, u = probe_epsp(cfg, dt_s=1e-4, duration_ms=30.0)
    sel = t >= 10.0
    assert np.max(u[sel]) >= 1.0  # jump of ~1.2 weight units visible


def test_neuron_equations_uses_config_values():
    eqs = neuron_equations(NeuronConfig(tau_m_ms=12.0, tau_s_ms=3.0, tau_syn_ms=2.0, threshold=400.0, afterpotential_A=-1200.0))
    assert "du/dt = (A*a)/taus + (X*x-u)/taum : 1" in eqs
    assert "dx/dt = -x/tausyn : 1" in eqs
    assert "da/dt = -a/taus : 1" in eqs
    assert "12.0*ms" in eqs and "3.0*ms" in eqs and "2.0*ms" in eqs
    assert "-1200.0" in eqs and "400.0" in eqs


def test_analytic_epsp_shape_zero_at_origin_and_normalized():
    t = np.linspace(0.0, 100.0, 10001)
    shape = analytic_epsp_shape(t, 10.0, 2.5)
    assert shape[0] == 0.0
    assert np.isclose(shape.max(), 1.0)
