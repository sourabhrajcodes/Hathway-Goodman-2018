# Method Notes — Clean-Room Model, Numerics, and Benchmarks

**Scope:** equations, units, discretization/scheduler, evaluation-window convention, and measured runtime notes for the current implementation (`HEAD` through Task B8, 2026-12-17). Claims and deviations are tracked in `docs/claim_ledger.md` and `docs/deviation_log.md`.

## 1. Model equations and units

### 1.1 Output neuron (`src/stdp_patterns/neuron.py`, `network.py`)

The single output neuron is an integrate-and-fire neuron with a two-variable alpha-kernel EPSP and a negative afterpotential (Hathway & Goodman 2018, Eqs. 1–3; `run_simulation.py` 102–104):

```
du/dt = (A * a) / tau_s + (X * x - u) / tau_m
dx/dt = -x / tau_syn
da/dt = -a / tau_s
```

Defaults (`NeuronConfig`, mirrored in `experiments/configs/paper_baseline.toml`):

| Symbol | Meaning | Default | Unit |
|---|---|---|---|
| `tau_m_ms` (`taum`) | membrane time constant | 10.0 | ms |
| `tau_s_ms` (`taus`) | afterpotential decay constant | 2.5 | ms |
| `tau_syn_ms` (`tausyn`) | synaptic current decay constant | 2.5 | ms |
| `threshold` (`T`) | firing threshold | 500.0 | threshold units |
| `afterpotential_A` (`A`) | afterpotential amplitude `-3*T` | -1500.0 | threshold units |
| `X` | EPSP normalization `(tau_s / tau_m) ** (tau_m / (tau_s - tau_m))` | ≈ 6.3496 | 1 |
| `epsp_mode` | `"kernel"` (event adds `w` to `x`) or `"jump"` (event adds `jump_delta_u * w` to `u`) | `"kernel"` | — |
| `jump_delta_u` | jump size for `epsp_mode="jump"` | 1.2 | 1 |
| `integrator` | Brian2 state-update method | `"linear"` | — |

Threshold condition: `u > T` (strict). Reset at a postsynaptic spike (`RESET_RULE`): `x = 0; u = 2*T; a = 1`. Absolute refractory period: `REFRACTORY_MS = 1.0 ms`. A presynaptic input spike executes `x_post += w` with the weight *before* the STDP update.

Units: `tau_*` are entered in ms in config and converted to Brian2 `ms`/`second` units in `neuron_equations`; `A`, `T`, `u`, `x`, `a`, `X` are dimensionless (Brian2 `: 1`); `dt_s` and `duration_s` are seconds; rates are Hz; `pattern_duration_ms`, `jitter_sd_ms`, `tau_plus_ms`, `tau_minus_ms` are ms. Brian2's `linear` method is exact integration for these linear ODEs between events.

**EPSP shape.** For an impulse `x(0) = w` (no afterpotential), the solution is

```
u(t) = X * w * tau_s / (tau_m - tau_s) * (exp(-t/tau_m) - exp(-t/tau_s))
```

with peak `u_max = w` at `t* = tau_m * tau_s / (tau_m - tau_s) * ln(tau_m / tau_s) ≈ 4.621 ms`; `analytic_epsp_shape` (`neuron.py` 46–50) returns the normalized difference-of-exponentials shape (zero at `t=0`, peak 1). The afterpotential from reset `u=2T, a=1` follows `u(t) = 2T*exp(-t/tau_m) + eta(t)` with `eta(t) = A * tau_m / (tau_m - tau_s) * (exp(-t/tau_s) - exp(-t/tau_m))` (negative excursion minimum ≈ -944.5 at `t* ≈ 4.621 ms` for `A=-1500`; verified in `tests/test_network.py::test_afterpotential_matches_analytic_eta`).

### 1.2 STDP synapse (`src/stdp_patterns/synapses.py`, `config.py`)

RNN ("reduced nearest-neighbour") rule, default `tie_policy="pre_post"`:

| Symbol | Meaning | Default | Unit |
|---|---|---|---|
| `w_initial` | initial weight `1.9*T/2000` at baseline | 0.475 | 1 |
| `w_min`, `w_max` | weight bounds (clip after every update) | 0.0, 1.0 | 1 |
| `tau_plus_ms` | LTP trace constant | 16.8 | ms |
| `tau_minus_ms` | LTD trace constant | 33.7 | ms |
| `a_plus` | LTP step magnitude `2^-5` | 0.03125 | 1 |
| `a_minus` | LTD step magnitude `0.85 * a_plus` | 0.0265625 | 1 |

Brian2 realization (`synapse_code`, `synapses.py` 124–174): event-driven normalized traces `dapre/dt = -apre/(tau_plus_ms*ms)`, `dapost/dt = -apost/(tau_minus_ms*ms)`; `on_pre` (after `x_post += w`): `w = clip(w - a_minus*apost, w_min, w_max); apost = 0; apre = 1; last_pre_t = t`; `on_post`: `w = clip(w + a_plus*apre, w_min, w_max); apre = 0; apost = 1`. A pre spike pairs with the pending post (LTD), a post spike pairs with the pending pre (LTP); each spike overwrites the pending spike of its own kind (nearest-spike RNN) and a pairing clears the opposite pending state, so LTP/LTD alternate. Algebraically equivalent to upstream's `LTPtrace = aplus` / `LTDtrace = -aminus` event-driven traces for `pre_post` (deviation log §2, §6).

Tie policies at Δt = 0 (same clock step): `pre_post` (default) gives `+a_plus` (relies on Brian2 2.10.1 executing pre before post in the same step); `mean_ltp_ltd` gives `0.5*(a_plus - a_minus) = 0.00234375`; `no_op` gives 0. The pure-NumPy oracle `reference_rnn_weights` processes events within `TIE_TOL_MS = 1e-9 ms` as a tie bin, pre before post, and clips to `[w_min, w_max]` after every event.

### 1.3 Inputs (`src/stdp_patterns/inputs.py`)

Clean-room generator (`generate_inputs(input_cfg, duration_s, dt_s, seed)`): sinusoidal per-neuron rate envelope `r(t) = base_mean + amplitude * sin(2π t / 1 s + phase)` with `base_mean = clamp(mean_rate_hz - 10, min_rate_hz, max_rate_hz)` and `amplitude = min(base_mean - min_rate_hz, max_rate_hz - base_mean)` (defaults: 54 ± 24 Hz, peak 78 Hz), Poisson candidates thinned to `r(t)/peak`, gaps > 50 ms bridged with minimal spikes at 50 ms spacing, additive 10 Hz constant Poisson noise (overall mean ≈ 64 Hz). Pattern-carrying neurons are a random subset of `round(n_neurons * pattern_fraction)` IDs; the template is the background spikes of those neurons in `[0, pattern_duration_s)`; it is pasted at every start of `pattern_starts_s = arange(0, duration_s, 1 / pattern_frequency)` with independent `N(0, jitter_sd_ms)` jitter and `deletion_fraction` dropout; out-of-range copies are discarded; duplicates are removed per `(neuron, floor(t/dt))` keeping the earliest time, and `duplicate_fraction = dropped / total_generated`. This differs substantially from upstream `create_input.py` (RNG, rate dynamics, pattern schedule units, template handling, tripling); see deviation log §4.

### 1.4 Seeding (`src/stdp_patterns/seeds.py`, `inputs.py`)

`seed_all(seed)` seeds global NumPy `np.random.seed(seed % 2**32)`, `brian2.seed(seed)`, and Numba's RNG if installed, returning a `SeedRecord` with package versions. `generate_inputs` uses an independent `np.random.default_rng(seed)` (PCG64). Determinism is claimed only within a recorded environment/platform (manifest records Python/NumPy/Brian2/Matplotlib versions); bitwise cross-platform identity is not claimed.

## 2. Discretization and scheduler

- **Clock:** each simulation creates a local `Clock(dt=cfg.dt_s * second)` (default `1e-4 s`, i.e. 10,000 steps/s) shared by the input `SpikeGeneratorGroup`, output `NeuronGroup`, `Synapses`, and `SpikeMonitor` (`network.py` 33–64). No `set_device` call; default Brian2 runtime device/codegen. Global `defaultclock` is not mutated.
- **Spike times:** input spike times are real-valued seconds converted to Brian2 units; Brian2 places events on the clock grid at `dt_s`. Upstream discretization effects (all spikes bin-aligned; same-step pre-before-post) apply similarly in kind, though our input spike trains are different.
- **Events:** `Synapses` uses event-driven traces and exact event updates at spike times; neuron ODEs use `method="linear"` (exact) between threshold/reset events. Threshold crossing is checked on the clock grid; reset sets `u=2T`, `x=0`, `a=1` and refractory blocks spiking for 1 ms.
- **Ordering within a step:** in Brian2 2.10.1, the pre pathway runs before the post pathway when pre and post spikes share a time step (verified empirically in `tests/test_synapses.py`). This is the basis of `tie_policy="pre_post"` and is version-sensitive (deviation log §2).
- **Network topology:** input `SpikeGeneratorGroup` (N neurons) connects one-to-one to the single output neuron via `Synapses.connect(i=arange(N), j=zeros(N))`; there is no N1 relay population (upstream `run_simulation.py` 171–189 has a 2000-neuron relay layer), so each input spike directly adds `x += w` at the input spike time. Speed hacks touching private Brian2 attributes upstream (`run_simulation.py` 209–210) are not used.
- **Input duplicates:** spikes within the same `(neuron, floor(t/dt))` bin are reduced to the earliest before simulation, so `SpikeGeneratorGroup` never sees two spikes of one neuron in one clock step (Brian2 would reject that).

## 3. Evaluation-window convention (`runner.py`, `metrics.py`)

- **Window:** `default_eval_window(duration_s) = (duration_s - tail_s, duration_s)` with `tail_s = min(duration_s / 3, 150)`. For the 450 s paper config the evaluation tail is `[300, 450) s`; for the 20 s reduced baseline it is `[13.333333..., 20.0) s`.
- **Pattern windows in range:** windows whose `start` satisfies `eval_start_s <= start < eval_end_s` (start-based, half-open in start). Each window is `[start, start + pattern_duration_s)` with `pattern_duration_s = pattern_duration_ms / 1000` (0.05 s). Windows may extend past `eval_end_s`; they are evaluated independently even if they overlap.
- **Output spikes in range:** spikes with `eval_start_s <= t < eval_end_s` (left-closed, right-open); others are ignored.
- **Metrics (`BehaviorSummary`):** `n_pattern_windows` = number of in-range windows; a window is a hit if ≥ 1 in-range output spike lies in `[start, start + pattern_duration_s)`; `hit_rate = hits / n_pattern_windows`; per-window latency = first spike time in the window minus `start`, in ms; `mean_latency_ms` = mean of those per-window first-spike latencies (`NaN` when no hits); `false_alarm_count` = number of in-range output spikes outside every in-range window; `n_output_spikes` = number of in-range output spikes; `success = hit_rate > 0.98 and false_alarm_count == 0 and 0 < mean_latency_ms < 10`. `evaluate_behavior` raises `ValueError("no pattern windows in evaluation range")` if no window start lies in range.
- **Differences from upstream `run_simulation.py` 228–282** (per-window first-spike latency vs mean over all positive-latency tail spikes; no 80% tail-spike guard/`-1` sentinel; start-based windows vs tripled 50 ms histogram bins; half-open filter; overlapping windows independent) are listed in full in `docs/deviation_log.md` §1. `summary.json` may contain bare `NaN` (non-strict JSON) when there are zero hits.
- **Pattern schedule caveat:** our `pattern_frequency` is interpreted as Hz (`arange(0, duration_s, 1/frequency)`), not as the upstream fraction of 50 ms slots. Thus the reduced baseline has 1 in-range window in the 20 s tail (start 16 s), and the 450 s paper config would have 113 windows rather than upstream's 2250; this affects any numeric comparison of hit rate/latency against upstream.

## 4. Benchmarks and runtime notes

**Environment (measured 2026-12-17):** Windows, Python 3.12.10, NumPy 2.5.5, Brian2 2.10.1, Matplotlib 3.11.2, joblib 1.6.0; default Brian2 runtime device.

| Run | Config | Command | Wall time | Result |
|---|---|---|---|---|
| Reduced baseline | `experiments/configs/reduced_baseline.toml` (`seed=0`, `dt_s=1e-4`, `duration_s=20`, `n_neurons=200`, otherwise paper defaults; config hash `da165bb9...`) | `.venv\Scripts\python.exe scripts\reproduce\run_reduced.py` | **21.38 s** total script (`exit=0`); manifest `wall_time_s = 13.9606 s` (seed + input gen + simulation) | 275,402 input spikes (dup fraction 0.003553); **0 output spikes**; final weights all 0.475; `hit_rate=0.0`, `false_alarm_count=0`, `mean_latency_ms=NaN`, `n_pattern_windows=1`, `success=false`; `epsp.png` generated |
| Paper baseline | `experiments/configs/paper_baseline.toml` (`N=2000`, `duration_s=450`, `dt_s=1e-4`) | not run | not measured | Requires far more compute than the reduced scaffold (450 s × 2000 input neurons; upstream README quotes ~5 min for saved-data `main.py` and 8–24 h for `--new True`); no local paper run in B8 |
| Reference baseline | upstream pinned `code/figure_1.py`, `figure_2.py` / `run_simulation.py` | see deviation log §5 | `figure_1.py` 9.27 s with `MPLBACKEND=Agg` (exit 0) on modern stack; `figure_2.py` fails; pinned env unavailable | Blocked: no conda/Python 3.6; `brian2==2.1.2`/`numpy==1.13.3` fail to build on Python 3.12; no C/C++ compiler for `cpp_standalone`. No full reference baseline was run |

**Interpretation of reduced result:** the reduced config completes end-to-end and exercises runner, inputs, network, metrics, EPSP figure, and manifest, but it is **not** a positive behavioral reproduction: with `n_neurons=200` (100 pattern afferents) the total synaptic drive is ~10× smaller than the N=2000 baseline while `threshold=500` and `w_initial=0.475` were kept at paper defaults per the B8 brief. Mean depolarization is roughly 60 threshold units, far below threshold, so no output spikes occur (`final_weights.npy` stays at 0.475). A behaviorally meaningful reduced preset must rescale `T`/`w` with N (e.g. `T = 0.5*(1-deletion)*n_pattern = 50`, `w = 1.9*T/N = 0.475`) and/or shorten/lengthen duration; this is recorded for later experiment configs (B12). Runtime was far below the 10-minute downscale threshold, so `n_neurons` was not reduced to 100.

**Result artifacts (reduced run):** `results/reduced_baseline/{manifest.json,summary.json,epsp.png}` (small, tracked in git) and `{output_spikes.npy,final_weights.npy,inputs.npz}` (large binaries, gitignored; `results/**/*.npy` and `results/**/*.npz` ignored). The manifest's `git_sha` is `44ae885...` (HEAD when the run executed, before the B8 commit).

## 5. Reference-code parity summary (code-level)

Full table is in `docs/deviation_log.md` §6. In brief: neuron ODEs, constants (`taum=10`, `taus=tausyn=2.5` ms, `X` formula, `T=500`, `A=-3T=-1500`), threshold/reset/refractory (`u>T`, `x=0; u=2T; a=1`, 1 ms), EPSP weight increment (`x_post += w` with old weight), STDP constants (`tau+=16.8`, `tau-=33.7` ms, `a+=2^-5`, `a-=0.85 a+`, bounds `[0,1]`), and RNN `pre_post` trace-update algebra **match** upstream `run_simulation.py` 77–125, 176. Known differences: omitted N1 relay population; clean-room input generator (major algorithm differences); metric definition variant; no `cpp_standalone`/speed hacks; `mean_ltp_ltd` tie delta differs from the commented upstream variant; paper baseline values fixed rather than parameter-derived; reduced baseline not rescaled. Upstream behavioural parity remains unmeasured because the pinned environment/reference run is blocked (§5 deviation log).
