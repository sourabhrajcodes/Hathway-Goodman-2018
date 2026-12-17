# Deviation Log — Clean-Room Implementation vs Hathway & Goodman (2018)

**Upstream pin:** `ReScience-Archives/Hathway-Goodman-2018` @ `b97268d7880b05a1ef67900b60e537f356f5194e` (fetched read-only under `reference/Hathway-Goodman-2018`, gitignored).
**Last updated:** 2026-12-17 (Task B8).
**Rule:** any difference from the paper or pinned upstream implementation is recorded here with reason and evidence. Line references without a path are to `reference/Hathway-Goodman-2018/code/`.

## 1. B6 metrics — clean-room variant of upstream `run_simulation.py` 228–282 (`CL-METRICS-1`)

Implemented in `src/stdp_patterns/metrics.py::evaluate_behavior` (see its module docstring); upstream definitions are in `run_simulation.py` 228–282 (summarised in vault `02 - Code Map and Claim Ledger.md` §(d)).

| Aspect | Upstream (`run_simulation.py`) | Our `metrics.py` (brief-specified variant) |
|---|---|---|
| Evaluation tail | `eval_last_sec = min(runduration / 3, 150)` (line 228); tail spikes selected with strict `t > runduration - eval_last_sec` (line 244) | Call site `runner.default_eval_window` keeps `tail = min(duration_s / 3, 150)`; in-range spikes/windows use half-open `[eval_start_s, eval_end_s)` (lines 48–53) |
| Pattern-window selection | Tripled `position_copypaste` slots indexed by 50 ms histogram bins over `arange(0, runduration + patternlength, patternlength)`; tail bins from `int(eval_last_sec / patternlength)` (lines 256–259) | Pattern windows are those whose start falls in `[eval_start_s, eval_end_s)` (line 48); no 50 ms slot/histogram array |
| Latency | Per output spike: time since the start of its enclosing pattern slot; relabelled 0 if `latency > patternlength` at any point (lines 229–240); **mean over all positive-latency tail spikes** (`1000 * mean(lat_end[lat_end > 0])`, line 246) | **Mean over per-window first-spike latencies**: for each in-range window `[start, start + pattern_duration_s)`, latency is `min(spike) - start` in ms (lines 55–68); only hit windows contribute |
| Overlapping windows | Not applicable in upstream 50 ms slot grid | Overlapping windows are evaluated independently; a spike can lie in more than one window |
| Tail-spike guard / sentinel | Requires `len(lat_end) > 0.8 * eval_last_sec * pattern_freq / patternlength` (baseline > 600 spikes in the tail) else `avg_lat = -1` (lines 245–252) | **No spike-count guard and no `-1` sentinel.** With zero hits `mean_latency_ms` is `float("nan")` (line 67), so `success` is `False` via the `0 < mean < 10` test |
| False alarms | `fa = sum(lat_end == 0)` — tail spikes with latency 0, i.e. outside a pattern window (or > 50 ms after slot start) (line 255) | `false_alarm_count` = number of in-range output spikes outside every in-range pattern window `[start, start + pattern_duration_s)` (lines 56–65) |
| Hit rate | Fraction of pattern-present tail 50 ms bins containing ≥ 1 spike (lines 256–259) | Fraction of in-range pattern windows containing ≥ 1 in-range spike (lines 57–64) |
| Success | `hits > 0.98 and fa == 0 and avg_lat < 10 and avg_lat > 0` (line 260) | `hit_rate > 0.98 and false_alarm_count == 0 and 0 < mean_latency_ms < 10` (`metrics.py` 69–73) |
| `find_t` | Separate rule (`hits > 0.9 and fa < 50`, first 50 s latency array, lines 271–282) | Not implemented |

Reason for the variant: the B6 brief required per-window first-spike latency with no hidden sentinel and a testable, boundary-explicit window convention. Consequence: numbers from `summary.json` are **not** numerically comparable to upstream's printed `Avg latency`/`Hit rate` without re-computing the upstream formulas from saved spikes.

## 2. B5 tie handling, trace implementation, and discretization

- **Tie policy depends on Brian2 event order.** Our default `tie_policy = "pre_post"` relies on Brian2 **2.10.1** executing the `on_pre` pathway before the `on_post` pathway for spikes landing in the same clock step. In `synapses.py` `on_pre` sets `apre = 1` and applies LTD, then `on_post` adds `a_plus * apre`; a same-step pre/post pair therefore gives `+a_plus` (full LTP), matching upstream's `stdp_on_pre` / `stdp_on_post` order in `run_simulation.py` 117–125. This was verified empirically in `tests/test_synapses.py::test_brian_tie_policy_matches_reference`; a future Brian2 ordering change would break the `pre_post`/`mean_ltp_ltd`/`no_op` Brian2 realization (the pure-NumPy oracle is independent of simulator ordering).
- **Tie policies extra to upstream.** `pre_post` (default) matches unmodified upstream. `no_op` is our addition. `mean_ltp_ltd` uses the **signed mean magnitude** `0.5 * (a_plus - a_minus) = 0.00234375` (per B5 brief), whereas the commented variant in `cluster/main_cluster.py` 324–326 (`wi + LTPtrace + 0.5*(aminus-aplus)*tie`, added on top of the same-step `LTPtrace = a_plus`) yields `0.5 * (a_plus + a_minus) = 0.02890625`. They are different tie deltas; record the ambiguity from ledger §(e) item 5.
- **Trace code.** Upstream stores `LTPtrace = aplus` / `LTDtrace = -aminus` as event-driven decayed traces (`run_simulation.py` 112–125). Ours stores normalized traces `apre`/`apost` decaying with `tau_plus_ms`/`tau_minus_ms` and multiplies by `a_plus`/`a_minus` at the update (`synapses.py` 134–151). For `pre_post` the weight updates are algebraically identical; we also clip in both `on_pre` and `on_post` (upstream clips in both).
- **Discretization.** All spikes are snapped to the local Brian2 `Clock(dt = cfg.dt_s * second)` (default `1e-4 s`); `method="linear"` is Brian2's exact linear ODE integration, matching upstream `method='linear'` (`run_simulation.py` 171–202). Our pure-NumPy oracle (`reference_rnn_weights`) clusters events within `TIE_TOL_MS = 1e-9 ms` and processes pre-before-post; it is a unit-test oracle, not the simulation engine.
- **Not copied from upstream:** `probe_brian_weight` drops the `x_post += w` line because its post target is a `SpikeGeneratorGroup` (no `x` variable); production `synapse_code` keeps it first in `on_pre`. Upstream's private-attribute speed hacks `N0._previous_dt = N0.dt_[:]`, `N0._spikes_changed = False` (`run_simulation.py` 209–210) are **not** copied (version-sensitive Brian2 2.1.x internals).
- **NN / ATA rules** are not implemented yet: `synapse_code` and `reference_rnn_weights` raise `ValueError` for `rule != "rnn"` (B9 planned). Upstream has them at `run_simulation.py` 128–141.

## 3. B7 runner — JSON NaN and cache key

- **Strict-JSON caveat:** `summary.json` is written with `json.dumps(..., indent=2)` using Python's default `allow_nan=True`. When there are zero hit windows, `mean_latency_ms` is `float("nan")` and is serialized as the bare token `NaN` (observed in `results/reduced_baseline/summary.json`). Python `json.loads` accepts it; strict JSON parsers (JavaScript `JSON.parse`, some schema validators) reject it.
- **Cache key:** `runner.run_config_and_save` treats `out_dir/manifest.json` as a cache hit when its `config_hash` matches, where `config_hash` is the SHA-256 of the canonical `RunConfig` JSON (`config.py::config_hash`). The `preset` argument and the config file path are **not** part of the key, so re-running the same config under a different `--preset` returns the cached run unchanged (and leaves the original `preset` in the manifest). Manifest `git_sha` is the repo HEAD at run time; `results/reduced_baseline/manifest.json` records `44ae885...` because the run was executed before the B8 commit.
- **Wall-time scope:** `manifest.json:wall_time_s` measures `seed_all` + input generation + simulation only (not imports, metrics, saving, or the EPSP figure). Total script wall time is measured externally and recorded in `docs/method_notes.md`.
- **Reduced baseline output:** see §4 below — the brief's reduced values (`n_neurons=200`, `duration_s=20`, all other fields at paper defaults including `threshold=500`, `w_initial=0.475`) complete without error but produce **0 output spikes** (`hit_rate=0.0`, `false_alarm_count=0`, `mean_latency_ms=NaN`, `success=false`). This is a scale/config mismatch, not a runner failure: with 100 pattern afferents the total drive is ~10× below the paper's N=2000 baseline while T stays at the N=1000 value 500.

## 4. Input generation and config choices (B3 assumptions + B8 reduced config)

Implemented in `src/stdp_patterns/inputs.py::generate_inputs`. These are clean-room reconstructions, **not** a bit-exact port of upstream `create_input.py` 20–197.

| Aspect | Upstream (`create_input.py`, `run_simulation.py`) | Ours (`inputs.py`) |
|---|---|---|
| RNG | Global legacy `numpy.random.seed(seed)` (driver line 146) + Numba per-neuron `numpy.random.seed(randint(2**30))` stream (lines 31, 48); exact draw order matters | Single `np.random.default_rng(seed)` (PCG64); draws in vectorized batches (lines 52–113). Different RNG library/stream; bitwise input match impossible |
| Base rate process | Per-neuron random-walk rate starting `Uniform[0, 90]` Hz, rate_change `Uniform[-1800, 1800]` Hz/s, 1 ms steps; spike probability `dt * rate`; anti-silence 50 ms trigger with virtual pre-spike (`make_single_train` 43–74); base 0–90 Hz (~54 Hz mean) + independent 10 Hz noise | Per-neuron sinusoidal envelope `r(t) = base_mean + amplitude * sin(2π t / 1 s + phase)`, `base_mean = clamp(mean_rate_hz - 10, min_rate, max_rate) = 54 Hz`, `amplitude = min(base_mean - min_rate, max_rate - base_mean) = 24 Hz` (30–78 Hz envelope, 78 Hz peak); homogeneous Poisson candidates thinned by `r(t)/peak`; 10 Hz constant Poisson noise added (lines 57–78). Mean ≈ 64 Hz, same paper average, different temporal structure |
| Anti-silence | Trigger when gap `> 0.05 s` (strict `>`); spike time uniform in `(t-1ms, t]` clipped to `[0, roundduration1]` | Gaps > 50 ms (including leading/trailing) bridged with minimal extra spikes at exact 50 ms spacing (lines 25–39, 69–75) |
| Rate matching | None (pattern neurons are simply afferents `ind < number_pat`); pattern-carrying afferents are the first `number_pat` neuron IDs | None implemented (design mentioned it; B3 brief did not require it). Patterns are carried by a random subset of `round(n * pattern_fraction)` neuron IDs (`rng.choice`, lines 82–86) — also differs from upstream's first-`number_pat` IDs |
| Pattern schedule | 50 ms slots over `min(duration, 150)` s (`N = int(runduration1/0.05)`), `pattern_freq` = **fraction of slots** (0.25 → 25% of 50 ms slots ≈ 5 starts/s); non-consecutive rejection sampling; special case 0.5 = `[0,1]` alternating; 150 s block tripled for 450 s runs (`make_pattern_presentation_array` 77–98; `run_simulation.py` 156–158) | `pattern_starts_s = arange(0, duration_s, 1 / pattern_frequency)` (line 81): `pattern_frequency` is interpreted as **presentations per second (Hz)**. Default 0.25 gives starts at 0, 4, 8, ... s (5 windows in 20 s; 113 in 450 s) versus upstream's ~100 windows in 20 s / 2250 in 450 s. No tripling; `duration_s` generated directly |
| Template | Spikes of pattern afferents (`ind < number_pat`) in the first pattern slot (`startCPindex`, wherever the first 1 occurs); every pattern slot replaces those afferents' spikes with jittered template copies while retaining non-pattern afferents (`copy_and_paste_jittered_pattern` 101–163) | Background (base + 10 Hz noise) spikes of pattern neuron IDs in `[0, pattern_duration_s)`; pasted at every pattern start including `t = 0`; background spikes of pattern neurons remain in the input alongside pasted copies (no replacement/discard) (lines 91–119) |
| Jitter / deletion | Gaussian jitter `N(0, jitter_sd ms)` applied per template spike; negative times clamped only for slot 0; deletion keeps spike density by adding a replacement spike on the same neuron at a uniform random time in `[0, patternlength)` before jitter (lines 122–141) | Independent Gaussian jitter; each pasted copy spike deleted with probability `deletion_fraction`, no same-neuron replacement; copies with `t < 0` or `t >= duration_s` dropped (lines 104–114) |
| Duplicate removal | `remove_close_spikes`: iterate time-sorted spikes, drop spike if `st - last_spike[ind] < dt` (strict), else accept (lines 183–197); applied after tripling | Bin key `(neuron, floor(t / dt))`, keep earliest time per key; `duplicate_fraction = dropped / total_generated` (lines 121–136). Reduced baseline observed 0.35% duplicates (paper reports ~0.25% at dt=1e-4) |
| Rate-range config | Upstream code uses base 0–90 Hz + 10 Hz noise despite article text saying 30–90 Hz (ledger §(e) item 7) | `InputConfig` defaults `min_rate_hz=30`, `max_rate_hz=90`, `mean_rate_hz=64` (paper text / B2 defaults) |

**Reduced config and run (B8 Step 3–5):**
- `experiments/configs/reduced_baseline.toml`: `seed=0`, `dt_s=1e-4`, `duration_s=20.0`, `n_neurons=200`, all other fields identical to `paper_baseline.toml` (`pattern_fraction=0.5`, `pattern_duration_ms=50`, `pattern_frequency=0.25`, `jitter_sd_ms=1`, `deletion_fraction=0`, rates 30/90/64, neuron and synapse defaults `threshold=500`, `afterpotential_A=-1500`, `w_initial=0.475`, RNN `pre_post`). No threshold/weight rescaling for N=200 (per brief).
- Tail evaluation: `default_eval_window(20.0) = (13.3333, 20.0)`; pattern starts `[0, 4, 8, 12, 16]` give 1 in-range window (start 16.0), so `evaluate_behavior` does not raise `"no pattern windows in evaluation range"`. Duration stayed 20 s; no increase needed.
- Runtime: manifest `wall_time_s = 13.9606 s`; total script wall time **21.38 s** (`exit=0`) including imports and EPSP figure. Far below the 10-minute limit, so `n_neurons` was **not** lowered to 100. `dt_s` unchanged at `1e-4 s`.
- Result (`results/reduced_baseline/summary.json`): `input_spike_count=275402`, `input_duplicate_fraction=0.003553`, `n_output_spikes=0`, `hit_rate=0.0`, `false_alarm_count=0`, `mean_latency_ms=NaN`, `n_pattern_windows=1`, `success=false`; `final_weights.npy` is all `0.475`. The reduced scaffold completes end-to-end but does **not** demonstrate pattern learning because the paper threshold/weight were not scaled for N=200 (mean depolarization roughly an order of magnitude below `threshold=500`). Any behavioral reduced preset for later experiments must scale `T`/`w` consistently (e.g. `T = 0.5 * (1 - deletion) * n_pattern = 50`, `w = 1.9 * T / n_neurons = 0.475`) and is recorded as a new deviation/config when introduced.

## 5. Reference baseline attempt (B8 Step 6) — blocked; no upstream baseline executed

Attempted to follow `reference/Hathway-Goodman-2018/code/README.md` (pinned Python 3.6.5, Brian2 2.1.2, NumPy 1.13.3, Numba 0.38.0, Matplotlib 2.2.2). The reference checkout itself was never modified; fallback script runs used a copy under `%TEMP%\opencode\ref-run`.

**Pinned-environment attempts and exact failures:**

1. `conda --version`:
   ```
   conda : The term 'conda' is not recognized as the name of a cmdlet, function, script file, or operable program.
   ```
2. `uv python find 3.6` and `uv venv --python 3.6 <tmp>\ref-env-py36`:
   ```
   error: No interpreter found for Python 3.6 in virtual environments, managed installations, search path, or registry
   ```
   (plus hint to update uv). Installed interpreters on this machine: Python 3.12.10 (project `.venv`/3.12-arm64) and 3.14; uv-managed CPython 3.13.14. No Python 3.6.
3. Isolated Python 3.12.13 venv via uv, `uv pip install --python <tmp>\ref-env-py312\Scripts\python.exe "brian2==2.1.2" "numpy==1.13.3"`:
   ```
   Resolved 9 packages in 1.09s
      Building brian2==2.1.2
      Building numpy==1.13.3
     × Failed to build `brian2==2.1.2`
     ├─▶ The build backend returned an error
     ╰─▶ Call to `setuptools.build_meta:__legacy__.build_wheel` failed (exit code: 1)
         ...
         ModuleNotFoundError: No module named 'pkg_resources'
   ```
   The pinned stack (Python 3.6.5, NumPy 1.13.3, Numba 0.38.0, Matplotlib 2.2.2, Brian2 2.1.2) has no wheels/build compatibility with Python 3.12.
4. Compilers: `gcc`, `g++`, `cl`, `clang` are all **not found** on this Windows machine. Upstream `run_simulation.py` line 21 uses `set_device('cpp_standalone', build_on_run=True, directory='STDP_standalone')` and `code/README.md` line 153 requires `gcc >= 5.4.0`; the full 450 s baseline therefore cannot be compiled/run here. It was not executed and no upstream success/latency numbers were reproduced.

**Fallback attempt under available stack (README lists figure_1.py and figure_2.py as independently runnable):**
Environment: Python 3.12.10, Brian2 2.10.1, NumPy 2.5.5, Matplotlib 3.11.2, Windows. Working copy in `%TEMP%\opencode\ref-run\code`.

- `figure_1.py` (default backend): printed `18:00 Preparing Figure 1: Potentials`, saved `figure_1_created_261217.pdf` (12,873 bytes), then blocked in `show()` with the Tk window "Figure 1" open; killed (`exit=-1`). Re-run with `MPLBACKEND=Agg`: `exit=0`, elapsed **9.27 s**, PDF saved, warning at `figure_1.py:95`: `UserWarning: FigureCanvasAgg is non-interactive, and thus cannot be shown`. So the illustrative Fig. 1 panel runs on the modern stack only with a non-interactive backend.
- `figure_2.py`: printed `18:05 Preparing Figure 2: STDP rules`, then Brian2 "unexpected error" and traceback ending:
  ```
  File "...\ref-run\code\figure_2.py", line 89, in fig_2
    run((times_pre[-1] + 1 * ms) * factor)
  ...
  File "...\brian2\core\clocks.py", line 416, in set_interval
    end = float(end)
  TypeError: only 0-dimensional arrays can be converted to Python scalars
  ```
  `exit=1`. Cause: `factor = array([3])` (`figure_2.py:34`, used at lines 71–72, 89) is a 1-element array, which NumPy 2.x no longer converts implicitly in `float(end)`.
- Conclusion: **reference baseline run failed/blocked**; no upstream behavioral result (Fig. 2/3/4/5/6/7) was regenerated. Parity evidence below is code-level only.

## 6. Code-level parity table (upstream pinned source vs our modules)

| Component | Upstream (`code/...`:lines, pinned `b97268d`) | Ours | Parity / difference |
|---|---|---|---|
| Output neuron ODEs | `run_simulation.py` 102–104: `du/dt = (A*a)/taus + (X*x-u)/taum : 1`; `dx/dt = -x/tausyn : 1`; `da/dt = -a/taus : 1` | `neuron.py::neuron_equations` lines 40–42: identical strings | **Exact** |
| Neuron constants | `run_simulation.py` 77–87: `taum=10*ms`, `taus=2.5*ms`, `tausyn=2.5*ms`, `X=(taus/taum)**(taum/(taus-taum))` (~6.3496), `deltax=1`, `deltaa=1`, `deltau=1.0`, `K2=3`, `A=-K2*T` (=-1500 at T=500), `refract=1` | `config.py` defaults: `tau_m_ms=10`, `tau_s_ms=2.5`, `tau_syn_ms=2.5`, `threshold=500`, `afterpotential_A=-1500`, `epsp_mode="kernel"`; `neuron.py` computes `X` identically (line 30); `jump_delta_u=1.2` for jump-mode experiment (upstream file `figure_8.py` uses 1.2) | **Exact for baseline**; note our `afterpotential_A` is stored absolute (`-1500`), not derived from `threshold` if user changes `T` in a custom config |
| Threshold / reset / refractory | `run_simulation.py` 107–109: reset `x=0; u=2*T; a=deltaa`; threshold `'u > T'` (line 176); `refractory=refract*ms` = 1 ms (line 176) | `neuron.py` 18–21: `REFRACTORY_MS=1.0`, `THRESHOLD_CONDITION="u > T"`, `RESET_RULE="x = 0; u = 2*T; a = 1"`; `network.py` 46 passes `REFRACTORY_MS * ms` | **Exact** |
| Presynaptic EPSP | `run_simulation.py` 117: `x_post += deltax*wi` (old weight before weight update; `deltax=1`) | `synapses.py::synapse_code` line 174 prepends `x_post += w` before update (old weight) | **Exact** (non-jump kernel mode) |
| STDP constants | `run_simulation.py` 90–95: `tauplus=16.8*ms`, `tauminus=33.7*ms`, `aplus=2.0**-5=0.03125`, `aminus=0.85*aplus=0.0265625`, `wmin=0`, `wmax=1`; `win=1.9*T/2000=0.475` (lines 36–37, set line 193) | `config.py` 45–54 defaults: `w_initial=0.475`, `w_min=0.0`, `w_max=1.0`, `tau_plus_ms=16.8`, `tau_minus_ms=33.7`, `a_plus=0.03125`, `a_minus=0.0265625`, `rule="rnn"`, `tie_policy="pre_post"`; `paper_baseline.toml` repeats them | **Exact** |
| RNN trace update | `run_simulation.py` 112–125: event-driven `dLTPtrace/dt=-LTPtrace/tauplus`, `dLTDtrace/dt=-LTDtrace/tauminus`; on_pre: `x_post += wi; LTPtrace = aplus; wi = clip(wi + LTDtrace, wmin, wmax); LTDtrace = 0`; on_post: `LTDtrace = -aminus; wi = clip(wi + LTPtrace, wmin, wmax); LTPtrace = 0` | `synapses.py` 134–151: event-driven `dapre/dt=-apre/(tau_plus_ms*ms)`, `dapost/dt=-apost/(tau_minus_ms*ms)`; on_pre: `x_post += w; w=clip(w - a_minus*apost, w_min, w_max); apost=0; apre=1; last_pre_t=t`; on_post: `w=clip(w + a_plus*apre, w_min, w_max); apre=0; apost=1` | **Equivalent for `pre_post`** (normalized traces × a_plus/a_minus; clip in both pathways; event-driven). Extra `last_pre_t` supports tie policies |
| Δt = 0 tie | Upstream same-step pre runs before post (verified behaviour; `run_simulation.py` 117–125) → `+aplus`; commented variant `main_cluster.py` 324–326 gives `+0.5*(aplus+aminus)` on a same-step pair | Default `pre_post` → `+a_plus`; `mean_ltp_ltd` → `0.5*(a_plus - a_minus)`; `no_op` → 0 (`synapses.py` 47–52, 146–167) | **Default matches**; `mean_ltp_ltd` **differs** from upstream commented variant (see §2); Brian2 2.10.1 ordering dependency logged |
| Input relay layer | `run_simulation.py` 171–173, 188–189: 2000 LIF relay neurons `N1` driven by `N0` via `syn01` with `on_pre='u_post += T + 100'` (forces N1 spike on every input spike), then `N1→N2` synapses `syn12` | `network.py` 33–64: `SpikeGeneratorGroup` inputs connect directly to output `Synapses` with `x_post += w`; no N1 relay layer | **Deviation (clean-room simplification):** removes 2000 relay neurons and `syn01`; potential one-step timing shift relative to upstream relay spikes not measured. Output-only model |
| Output neuron count and parallel rules | `run_simulation.py` 176–206: diagnostic mode builds parallel `N2nn`/`N2ata` output neurons and their synapses; `only_success=True` builds only RNN (`N2`) | One output neuron, RNN only; NN/ATA raise `ValueError` (B9 planned) | **Expected partial** for current milestone |
| Device / runtime | `run_simulation.py` 19–21 `set_device('cpp_standalone', build_on_run=True, directory='STDP_standalone')`; private-attribute speed hacks lines 209–210 | Default Brian2 runtime device, local `Clock` per run, isolated per-run objects; no `set_device`, no private attribute mutation (`network.py` 33–64) | **Deviation by design** (portability on Windows; avoids fixed build dir); numerical parity not benchmarked |
| Input generator | `create_input.py` 20–197, `run_simulation.py` 143–161 (see §4 table) | `inputs.py::generate_inputs` | **Substantial clean-room deviations** (RNG, sinusoidal envelope, pattern schedule as Hz vs slot fraction, random pattern neuron subset, template/paste/deletion details, no tripling). Not expected to produce identical spike trains |
| Weight/threshold scaling | `run_simulation.py` 36–45 / `write_param_inputfile.py` 48–85: `T = 0.5*(1-spike_del)*number_pat`, `win = 1.9*T/2000`; sweeps from `data/para.npy` | `paper_baseline.toml` fixes T=500, w=0.475 for N=2000; `reduced_baseline.toml` keeps them for N=200 (no sweep configs yet) | **Baseline exact; reduced not scaled** (see §3–4) |
| Metrics | `run_simulation.py` 228–282 | `metrics.py::evaluate_behavior` | **Variant** (see §1) |
| Seed handling | `numpy.random.seed(int(random_seed))` (line 146) + Numba per-neuron streams; no `brian2.seed` | `seeds.py::seed_all` seeds global NumPy, Brian2, Numba; `inputs.py` uses independent `default_rng(seed)` | **Different mechanism**, deterministic within environment; cross-platform bitwise identity not claimed |

## 7. Deferred / not yet implemented (tracked for later tasks)

- NN and ATA rules, their Brian2 realization and learning-rule comparison figure (B9/B10); tuned-ATA configuration (B12).
- Paper-style figures beyond the EPSP kernel/analytic PNG (`save_epsp_figure`): latency, weights, weight trajectories, voltage snapshots, input raster (B10).
- Sweep configs and experiments: dt sweep, pattern-frequency/jitter/pattern-fraction/initial-weight/deletion sweeps, EPSP jump-vs-kernel, hyperpolarization, tie variant, latency-gap (B12); determinism and environment/constraints docs (B11); full baseline runtime (not executed; reference run blocked, §5).
- `tests/test_figures.py` and `docs/environment.md`, `constraints.txt` (B10/B11); README quickstart/final results (B13).
