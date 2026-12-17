# Method Notes — Clean-Room Model, Numerics, and Benchmarks

**Scope:** equations, units, discretization/scheduler, evaluation-window convention, and measured runtime notes for the current implementation (`HEAD` through Task B13, 2026-12-17). Claims and deviations are tracked in `docs/claim_ledger.md` and `docs/deviation_log.md`; artifact-traced result tables and the fresh-clone log are in `docs/results_summary.md`.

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

with peak `u_max = w` at `t* = tau_m * tau_s / (tau_m - tau_s) * ln(tau_m / tau_s) ≈ 4.621 ms`; `analytic_epsp_shape` (`neuron.py` 46–50) returns the normalized difference-of-exponentials shape (zero at `t=0`, peak 1). The afterpotential from reset `u=2T, a=1` follows `u(t) = 2T*exp(-t/tau_m) + eta(t)` with `eta(t) = A * tau_m / (tau_s - tau_m) * (exp(-t/tau_s) - exp(-t/tau_m))` (negative excursion minimum ≈ -944.5 at `t* ≈ 4.621 ms` for `A=-1500`; verified in `tests/test_network.py::test_afterpotential_matches_analytic_eta`).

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

Brian2 realization (`synapse_code` / `_rnn_code_parts`, `synapses.py`): event-driven normalized traces `dapre/dt = -apre/(tau_plus_ms*ms)`, `dapost/dt = -apost/(tau_minus_ms*ms)`; `on_pre` (after `x_post += w`): `w = clip(w - a_minus*apost, w_min, w_max); apost = 0; apre = 1; last_pre_t = t`; `on_post`: `w = clip(w + a_plus*apre, w_min, w_max); apre = 0; apost = 1`. A pre spike pairs with the pending post (LTD), a post spike pairs with the pending pre (LTP); each spike overwrites the pending spike of its own kind (nearest-spike RNN) and a pairing clears the opposite pending state, so LTP/LTD alternate. Algebraically equivalent to upstream's `LTPtrace = aplus` / `LTDtrace = -aminus` event-driven traces for `pre_post` (deviation log §2, §6).

Tie policies at Δt = 0 (same clock step): `pre_post` (default) gives `+a_plus` (relies on Brian2 2.10.1 executing pre before post in the same step); `mean_ltp_ltd` gives `0.5*(a_plus + a_minus) = 0.02890625` (pre-registered literal-upstream midpoint, corrected in fix round 1; both oracle and Brian2 tie term match); `no_op` gives 0. The pure-NumPy oracle `reference_rnn_weights` processes events within `TIE_TOL_MS = 1e-9 ms` as a tie bin, pre before post, and clips to `[w_min, w_max]` after every event.

### 1.3 Inputs (`src/stdp_patterns/inputs.py`)

Clean-room generator (`generate_inputs(input_cfg, duration_s, dt_s, seed)`): sinusoidal per-neuron rate envelope `r(t) = base_mean + amplitude * sin(2π t / 1 s + phase)` with `base_mean = clamp(mean_rate_hz - 10, min_rate_hz, max_rate_hz)` and `amplitude = min(base_mean - min_rate_hz, max_rate_hz - base_mean)` (defaults: 54 ± 24 Hz, peak 78 Hz), Poisson candidates thinned to `r(t)/peak`, gaps > 50 ms bridged with minimal spikes at 50 ms spacing, additive 10 Hz constant Poisson noise (overall mean ≈ 64 Hz). Pattern-carrying neurons are a random subset of `round(n_neurons * pattern_fraction)` IDs; the template is the background spikes of those neurons in `[0, pattern_duration_s)`; pattern starts come from a 50 ms slot grid aligned to t=0 (`n_slots = int(duration_s / 0.05)`, floor/int as upstream): `pattern_frequency = 0.5` uses strictly alternating `[0,1,0,1,...]` slots (first pattern at 0.05 s), and any other valid fraction in `(0,1]` targets `floor(n_slots * pattern_frequency)` non-adjacent slots by rejection sampling (dense non-0.5 targets capped at `ceil(n_slots/2)` and sampled directly as a uniform non-adjacent subset); default 0.25 gives 100 non-adjacent slots in 20 s. The template is pasted at every pattern start with independent `N(0, jitter_sd_ms)` jitter and `deletion_fraction` dropout; out-of-range copies are discarded; duplicates are removed per `(neuron, floor(t/dt))` keeping the earliest time and then additionally per Brian2's shifted timebin `(neuron, floor((t + 1e-3*dt)/dt))` keeping the earliest time (`deviation_log.md` §10), and `duplicate_fraction = dropped / total_generated`. This still differs from upstream `create_input.py` (RNG, rate dynamics, template handling, no 150 s tripling); see deviation log §4.

### 1.4 Seeding and determinism contract (`src/stdp_patterns/seeds.py`, `inputs.py`, `network.py`, `runner.py`)

**Contract.** Within the recorded environment and platform (`docs/environment.md`: Python, OS/architecture, NumPy/Brian2/Matplotlib versions, Brian2 device and codegen target), a fixed config and seed reproduces identical results: same input spikes, output spike times, weights, and `summary.json`; repeated in-process runs match bitwise (covered by `tests/test_determinism.py`). Cross-platform, cross-architecture, or cross-version bitwise equality is **not** claimed (floating-point/Brian2 codegen differences may occur); manifests record `git_sha`, `config_hash`, `seed`, and package/Python versions so runs can be compared within the same environment.

**Mechanisms:**
- `runner.run_config_and_save` calls `seed_all(cfg.seed)` once per non-cached run before generating inputs and simulating; the figure fallback `_load_simulation_arrays` does the same. Cached manifests (`config_hash` match and all `ARTIFACT_NAMES` present) skip simulation by design.
- `generate_inputs` uses an independent explicit `np.random.default_rng(seed)` (PCG64) and accepts the full non-negative integer seed; it is unaffected by global NumPy RNG state.
- Each simulation creates its own `Clock(dt=cfg.dt_s * second)` and fresh Brian2 objects (`network.py` 33–64), so no global `defaultclock` or cross-run device state is shared; the package never calls `set_device`.
- `seed_all(seed)` validates a non-negative `int` (bools rejected), seeds global legacy NumPy (`np.random.seed(seed32)`), `brian2.seed(seed32)` (which also resets global NumPy and Brian2's rand buffers), and Numba's RNG if installed, reducing `seed32 = seed % 2**32` for those legacy 32-bit RNGs; it returns a `SeedRecord(seed=raw seed, numpy_version, brian2_version, numba_version or None)`. Seeds `>= 2**32` therefore work but share legacy RNG streams with their low 32 bits (while `default_rng` keeps the full seed). Optional Numba seeding is not exercised locally because the `numba` extra is not installed.
- `synapse_code`/`probe_*` objects are deterministic (no random noise in the neuron or synapse model); the only stochastic component is input generation via `default_rng`.

## 2. Discretization and scheduler

- **Clock:** each simulation creates a local `Clock(dt=cfg.dt_s * second)` (default `1e-4 s`, i.e. 10,000 steps/s) shared by the input `SpikeGeneratorGroup`, output `NeuronGroup`, `Synapses`, and `SpikeMonitor` (`network.py` 33–64). No `set_device` call; default Brian2 runtime device/codegen. Global `defaultclock` is not mutated.
- **Spike times:** input spike times are real-valued seconds converted to Brian2 units; Brian2 places events on the clock grid at `dt_s`. Upstream discretization effects (all spikes bin-aligned; same-step pre-before-post) apply similarly in kind, though our input spike trains are different.
- **Events:** `Synapses` uses event-driven traces and exact event updates at spike times; neuron ODEs use `method="linear"` (exact) between threshold/reset events. Threshold crossing is checked on the clock grid; reset sets `u=2T`, `x=0`, `a=1` and refractory blocks spiking for 1 ms.
- **Ordering within a step:** in Brian2 2.10.1, the pre pathway runs before the post pathway when pre and post spikes share a time step (verified empirically in `tests/test_synapses.py`). This is the basis of `tie_policy="pre_post"` and is version-sensitive (deviation log §2).
- **Network topology:** input `SpikeGeneratorGroup` (N neurons) connects one-to-one to the single output neuron via `Synapses.connect(i=arange(N), j=zeros(N))`; there is no N1 relay population (upstream `run_simulation.py` 171–189 has a 2000-neuron relay layer), so each input spike directly adds `x += w` at the input spike time. Speed hacks touching private Brian2 attributes upstream (`run_simulation.py` 209–210) are not used.
- **Input duplicates:** spikes within the same `(neuron, floor(t/dt))` bin are reduced to the earliest before simulation, and the same first-spike rule is applied on Brian2's shifted timebins `floor((t + 1e-3*dt)/dt)` (`deviation_log.md` §10), so `SpikeGeneratorGroup` never sees two spikes of one neuron in one clock step (Brian2 would reject that).

## 3. Evaluation-window convention (`runner.py`, `metrics.py`)

- **Window:** `default_eval_window(duration_s) = (duration_s - tail_s, duration_s)` with `tail_s = min(duration_s / 3, 150)`. For the 450 s paper config the evaluation tail is `[300, 450) s`; for the 20 s reduced baseline it is `[13.333333..., 20.0) s`.
- **Pattern windows in range:** windows whose `start` satisfies `eval_start_s <= start < eval_end_s` (start-based, half-open in start). Each window is `[start, start + pattern_duration_s)` with `pattern_duration_s = pattern_duration_ms / 1000` (0.05 s). Windows may extend past `eval_end_s`; they are evaluated independently even if they overlap.
- **Output spikes in range:** spikes with `eval_start_s <= t < eval_end_s` (left-closed, right-open); others are ignored.
- **Metrics (`BehaviorSummary`):** `n_pattern_windows` = number of in-range windows; a window is a hit if ≥ 1 in-range output spike lies in `[start, start + pattern_duration_s)`; `hit_rate = hits / n_pattern_windows`; per-window latency = first spike time in the window minus `start`, in ms; `mean_latency_ms` = mean of those per-window first-spike latencies (`NaN` when no hits); `false_alarm_count` = number of in-range output spikes outside every in-range window; `n_output_spikes` = number of in-range output spikes; `success = hit_rate > 0.98 and false_alarm_count == 0 and 0 < mean_latency_ms < 10`. `evaluate_behavior` raises `ValueError("no pattern windows in evaluation range")` if no window start lies in range.
- **Differences from upstream `run_simulation.py` 228–282** (per-window first-spike latency vs mean over all positive-latency tail spikes; no 80% tail-spike guard/`-1` sentinel; start-based windows vs tripled 50 ms histogram bins; half-open filter; overlapping windows independent) are listed in full in `docs/deviation_log.md` §1. `summary.json` is strict JSON: non-finite values (e.g. `mean_latency_ms` with zero hits) are serialized as `null`; the Python API `evaluate_behavior` still returns `NaN` when there are zero hits.
- **Pattern schedule:** `pattern_frequency` is the fraction of 50 ms slots carrying a pattern (matching upstream intent / A7 pre-registration), not Hz: 0.25 gives 25% of the 400 slots in 20 s = 100 non-adjacent slots (33 in the 13.33–20 s evaluation tail for seed 0), and 0.5 is strictly alternating `[0,1]` with first pattern at 0.05 s. Remaining schedule differences: ours generates `duration_s` directly without upstream's 150 s block tripling, and template/paste details are clean-room (deviation log §4).

## 4. Benchmarks and runtime notes

**Environment (measured 2026-12-17; full details and install commands in `docs/environment.md`):** Windows 11 ARM64, Python 3.12.10, NumPy 2.5.5, Brian2 2.10.1, Matplotlib 3.11.2, joblib 1.6.0, pytest 9.2.0, Cython 3.1.3; default Brian2 runtime device with `prefs.codegen.target="auto"` resolving to the `cython` target on this machine.

| Run | Config | Command | Wall time | Result |
|---|---|---|---|---|
| Reduced baseline | `experiments/configs/reduced_baseline.toml` (A7 pre-registered preset: `seed=0`, `dt_s=1e-4`, `duration_s=20`, `n_neurons=200`, `threshold=50`, `afterpotential_A=-150`, `w_initial=0.475`, `pattern_frequency=0.25` slot fraction; config hash `cd3b5e07...`) | `.venv\Scripts\python.exe scripts\reproduce\run_reduced.py` | **93.90 s** total script (`exit=0`); manifest `wall_time_s = 51.1684 s` (seed + input gen + simulation) | 306,105 input spikes (dup fraction 0.004028); 2,480 total output spikes (961 in eval tail); `hit_rate=1.0`, `false_alarm_count=632`, `mean_latency_ms=3.0121`, `n_pattern_windows=33`, `success=false`; final weights min `0.9576`, max `1.0`, mean `0.9918` (pattern mean `0.9914`, non-pattern mean `0.9922`); `epsp.png` generated |
| Paper baseline | `experiments/configs/paper_baseline.toml` (`N=2000`, `duration_s=450`, `dt_s=1e-4`) | not run | not measured | Requires far more compute than the reduced scaffold (450 s × 2000 input neurons; upstream README quotes ~5 min for saved-data `main.py` and 8–24 h for `--new True`); no local paper run in B8 |
| Reference baseline | upstream pinned `code/figure_1.py`, `figure_2.py` / `run_simulation.py` | see deviation log §5 | `figure_1.py` 9.27 s with `MPLBACKEND=Agg` (exit 0) on modern stack; `figure_2.py` fails; pinned env unavailable | Blocked: no conda/Python 3.6; `brian2==2.1.2`/`numpy==1.13.3` fail to build on Python 3.12; no C/C++ compiler for `cpp_standalone`. No full reference baseline was run |

**Interpretation of reduced result:** the A7 pre-registered shared reduced preset (`N=200`, `T=50`, `A=-150`, `w_initial=0.475`, 20 s) completes end-to-end with active spiking and STDP: 2,480 total output spikes (961 in the 13.33–20 s evaluation tail), `hit_rate=1.0` across 33 pattern windows, `mean_latency_ms=3.01 ms`, but `false_alarm_count=632` so `success=false` under the strict zero-false-alarm criterion. All 200 weights changed and mostly saturated near 1.0 (min `0.9576`, max `1.0`, mean `0.9918`), with no pattern-vs-non-pattern selectivity yet at 20 s (pattern mean `0.9914`, non-pattern `0.9922`). The run is a working reduced baseline/scaffold, not a successful pattern-learning reproduction; total runtime 93.90 s (manifest 51.17 s) remains far below the 10-minute downscale threshold, so `n_neurons` stayed 200.

**Result artifacts (reduced run):** `results/reduced_baseline/{manifest.json,summary.json,epsp.png,figures/*.png}` (small, tracked in git) and `{output_spikes.npy,final_weights.npy,inputs.npz}` (large binaries, gitignored; `results/**/*.npy` and `results/**/*.npz` ignored). The manifest's `git_sha` is `000ebd4...` (HEAD after the B3/B5 fixes, before the B8 fix commit), `config_hash` `cd3b5e07...`. Artifact-traced result tables and fresh-clone verification commands/outcomes are in `docs/results_summary.md`.

## 5. Reference-code parity summary (code-level)

Full table is in `docs/deviation_log.md` §6. In brief: neuron ODEs, constants (`taum=10`, `taus=tausyn=2.5` ms, `X` formula, `T=500`, `A=-3T=-1500`), threshold/reset/refractory (`u>T`, `x=0; u=2T; a=1`, 1 ms), EPSP weight increment (`x_post += w` with old weight), STDP constants (`tau+=16.8`, `tau-=33.7` ms, `a+=2^-5`, `a-=0.85 a+`, bounds `[0,1]`), RNN `pre_post` trace-update algebra, and `mean_ltp_ltd` tie midpoint (`0.5*(a_plus + a_minus)`) **match** upstream `run_simulation.py` 77–125, 176 / commented `main_cluster.py` 324–326. Known differences: omitted N1 relay population; clean-room input generator (major RNG/rate/template/tripling differences; slot-fraction pattern schedule aligned); metric definition variant; no `cpp_standalone`/speed hacks; paper baseline values fixed rather than parameter-derived; reduced baseline uses the pre-registered scaled `T=50`/`A=-150` preset. Upstream behavioural parity remains unmeasured because the pinned environment/reference run is blocked (§5 deviation log).
