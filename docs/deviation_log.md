# Deviation Log — Clean-Room Implementation vs Hathway & Goodman (2018)

**Upstream pin:** `ReScience-Archives/Hathway-Goodman-2018` @ `b97268d7880b05a1ef67900b60e537f356f5194e` (fetched read-only under `reference/Hathway-Goodman-2018`, gitignored).
**Last updated:** 2026-12-17 (Task B8 + fix round 1).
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
- **Tie policies extra to upstream (fix round 1 reconciliation).** `pre_post` (default) matches unmodified upstream. `no_op` is our addition. `mean_ltp_ltd` now uses the pre-registered literal-upstream midpoint `0.5 * (a_plus + a_minus) = 0.02890625` (`synapses.py::_tie_delta` and the Brian2 `on_post` tie term; asserted in `tests/test_synapses.py::test_tie_policies`): equivalent to the commented variant in `cluster/main_cluster.py` 324–326 (`wi + LTPtrace + 0.5*(aminus-aplus)*tie`, added on top of the same-step `LTPtrace = a_plus`). This resolves the ledger §(e) item 5 ambiguity; the earlier clean-room `0.5 * (a_plus - a_minus) = 0.00234375` was corrected rather than silently kept.
- **Trace code.** Upstream stores `LTPtrace = aplus` / `LTDtrace = -aminus` as event-driven decayed traces (`run_simulation.py` 112–125). Ours stores normalized traces `apre`/`apost` decaying with `tau_plus_ms`/`tau_minus_ms` and multiplies by `a_plus`/`a_minus` at the update (`synapses.py` 134–151). For `pre_post` the weight updates are algebraically identical; we also clip in both `on_pre` and `on_post` (upstream clips in both).
- **Discretization.** All spikes are snapped to the local Brian2 `Clock(dt = cfg.dt_s * second)` (default `1e-4 s`); `method="linear"` is Brian2's exact linear ODE integration, matching upstream `method='linear'` (`run_simulation.py` 171–202). Our pure-NumPy oracle (`reference_rnn_weights`) clusters events within `TIE_TOL_MS = 1e-9 ms` and processes pre-before-post; it is a unit-test oracle, not the simulation engine.
- **Not copied from upstream:** `probe_brian_weight` drops the `x_post += w` line because its post target is a `SpikeGeneratorGroup` (no `x` variable); production `synapse_code` keeps it first in `on_pre`. Upstream's private-attribute speed hacks `N0._previous_dt = N0.dt_[:]`, `N0._spikes_changed = False` (`run_simulation.py` 209–210) are **not** copied (version-sensitive Brian2 2.1.x internals).
- **NN / ATA rules** are not implemented yet: `synapse_code` and `reference_rnn_weights` raise `ValueError` for `rule != "rnn"` (B9 planned). Upstream has them at `run_simulation.py` 128–141.

## 3. B7 runner — JSON NaN and cache key

- **Strict-JSON caveat:** `summary.json` is written with `json.dumps(..., indent=2)` using Python's default `allow_nan=True`. When there are zero hit windows, `mean_latency_ms` is `float("nan")` and is serialized as the bare token `NaN` (observed in the initial pre-fix reduced run; the current run has hit windows so no `NaN` is present). Python `json.loads` accepts it; strict JSON parsers (JavaScript `JSON.parse`, some schema validators) reject it.
- **Cache key:** `runner.run_config_and_save` treats `out_dir/manifest.json` as a cache hit when its `config_hash` matches, where `config_hash` is the SHA-256 of the canonical `RunConfig` JSON (`config.py::config_hash`). The `preset` argument and the config file path are **not** part of the key, so re-running the same config under a different `--preset` returns the cached run unchanged (and leaves the original `preset` in the manifest). Manifest `git_sha` is the repo HEAD at run time; the current `results/reduced_baseline/manifest.json` records `000ebd4...` (HEAD after the B3/B5 fixes, before the B8 fix commit).
- **Wall-time scope:** `manifest.json:wall_time_s` measures `seed_all` + input generation + simulation only (not imports, metrics, saving, or the EPSP figure). Total script wall time is measured externally and recorded in `docs/method_notes.md`.
- **Reduced baseline output:** see §4 below — `reduced_baseline.toml` uses the A7 pre-registered shared reduced preset (`n_neurons=200`, `duration_s=20`, `threshold=50`, `afterpotential_A=-150`, `w_initial=0.475`, `pattern_frequency=0.25` slot fraction). The run now has active output spiking and plasticity: 2,480 total output spikes (961 in the evaluation tail), `hit_rate=1.0`, `mean_latency_ms=3.0121 ms`, `false_alarm_count=632`, so `success=false` under the strict zero-false-alarm criterion; all 200 weights changed and mostly saturated near 1.0 (min `0.9576`, max `1.0`, mean `0.9918`). The earlier unscaled B8 run (`threshold=500`, `afterpotential_A=-1500`, `w_initial=0.475` at N=200) produced **0 output spikes** and is superseded. The reviewer-flagged wording about "T staying at the N=1000 value 500" referred to that superseded unscaled config: it kept the N=2000 paper `T=500` (derived for 1000 pattern afferents) while halving the neuron count; the current pre-registered preset sets `T=50`, `A=-150` explicitly.

## 4. Input generation and config choices (B3 assumptions + B8 reduced config)

Implemented in `src/stdp_patterns/inputs.py::generate_inputs`. These are clean-room reconstructions, **not** a bit-exact port of upstream `create_input.py` 20–197.

| Aspect | Upstream (`create_input.py`, `run_simulation.py`) | Ours (`inputs.py`) |
|---|---|---|
| RNG | Global legacy `numpy.random.seed(seed)` (driver line 146) + Numba per-neuron `numpy.random.seed(randint(2**30))` stream (lines 31, 48); exact draw order matters | Single `np.random.default_rng(seed)` (PCG64); draws in vectorized batches (lines 52–113). Different RNG library/stream; bitwise input match impossible |
| Base rate process | Per-neuron random-walk rate starting `Uniform[0, 90]` Hz, rate_change `Uniform[-1800, 1800]` Hz/s, 1 ms steps; spike probability `dt * rate`; anti-silence 50 ms trigger with virtual pre-spike (`make_single_train` 43–74); base 0–90 Hz (~54 Hz mean) + independent 10 Hz noise | Per-neuron sinusoidal envelope `r(t) = base_mean + amplitude * sin(2π t / 1 s + phase)`, `base_mean = clamp(mean_rate_hz - 10, min_rate, max_rate) = 54 Hz`, `amplitude = min(base_mean - min_rate, max_rate - base_mean) = 24 Hz` (30–78 Hz envelope, 78 Hz peak); homogeneous Poisson candidates thinned by `r(t)/peak`; 10 Hz constant Poisson noise added (lines 57–78). Mean ≈ 64 Hz, same paper average, different temporal structure |
| Anti-silence | Trigger when gap `> 0.05 s` (strict `>`); spike time uniform in `(t-1ms, t]` clipped to `[0, roundduration1]` | Gaps > 50 ms (including leading/trailing) bridged with minimal extra spikes at exact 50 ms spacing (lines 25–39, 69–75) |
| Rate matching | None (pattern neurons are simply afferents `ind < number_pat`); pattern-carrying afferents are the first `number_pat` neuron IDs | None implemented (design mentioned it; B3 brief did not require it). Patterns are carried by a random subset of `round(n * pattern_fraction)` neuron IDs (`rng.choice`, lines 82–86) — also differs from upstream's first-`number_pat` IDs |
| Pattern schedule | 50 ms slots over `min(duration, 150)` s (`N = int(runduration1/0.05)`), `pattern_freq` = **fraction of slots** (0.25 → 25% of 50 ms slots ≈ 5 starts/s); non-consecutive rejection sampling; special case 0.5 = `[0,1]` alternating; 150 s block tripled for 450 s runs (`make_pattern_presentation_array` 77–98; `run_simulation.py` 156–158) | 50 ms slot grid aligned to t=0 with `n_slots = int(duration_s / 0.05)` (floor/int as upstream) and starts at slot start times `k * 0.05 s` (`inputs.py::_pattern_slot_mask`). `pattern_frequency=0.25` rejection-samples `floor(n_slots*0.25)` non-adjacent slots (100 of 400 slots in 20 s, 2250 of 9000 in 450 s); `0.5` uses strictly alternating `[0,1,0,1,...]` slots (first pattern at 0.05 s). Other valid fractions in `(0,1]` target `floor(n_slots*f)` non-adjacent slots capped at `ceil(n_slots/2)` (dense non-0.5 targets sampled directly as a uniform non-adjacent subset). No 150 s tripling; `duration_s` generated directly; no replacement of background spikes. **Fix round 1** replaced the earlier clean-room Hz interpretation (`arange(0, duration_s, 1/pattern_frequency)`, 5 windows in 20 s / 113 in 450 s) with pre-registered slot semantics |
| Template | Spikes of pattern afferents (`ind < number_pat`) in the first pattern slot (`startCPindex`, wherever the first 1 occurs); every pattern slot replaces those afferents' spikes with jittered template copies while retaining non-pattern afferents (`copy_and_paste_jittered_pattern` 101–163) | Background (base + 10 Hz noise) spikes of pattern neuron IDs in `[0, pattern_duration_s)`; pasted at every pattern start including `t = 0`; background spikes of pattern neurons remain in the input alongside pasted copies (no replacement/discard) (lines 91–119) |
| Jitter / deletion | Gaussian jitter `N(0, jitter_sd ms)` applied per template spike; negative times clamped only for slot 0; deletion keeps spike density by adding a replacement spike on the same neuron at a uniform random time in `[0, patternlength)` before jitter (lines 122–141) | Independent Gaussian jitter; each pasted copy spike deleted with probability `deletion_fraction`, no same-neuron replacement; copies with `t < 0` or `t >= duration_s` dropped (lines 104–114) |
| Duplicate removal | `remove_close_spikes`: iterate time-sorted spikes, drop spike if `st - last_spike[ind] < dt` (strict), else accept (lines 183–197); applied after tripling | Bin key `(neuron, floor(t / dt))`, keep earliest time per key; `duplicate_fraction = dropped / total_generated` (lines 121–136). Reduced baseline observed 0.40% duplicates (0.004028; paper reports ~0.25% at dt=1e-4) |
| Rate-range config | Upstream code uses base 0–90 Hz + 10 Hz noise despite article text saying 30–90 Hz (ledger §(e) item 7) | `InputConfig` defaults `min_rate_hz=30`, `max_rate_hz=90`, `mean_rate_hz=64` (paper text / B2 defaults) |

**Reduced config and run (B8 Step 3–5; updated after fix round 1):**
- `experiments/configs/reduced_baseline.toml`: A7 pre-registered shared reduced preset: `seed=0`, `dt_s=1e-4`, `duration_s=20.0`, `n_neurons=200`, `threshold=50.0` (`T = 0.5 * (1 - deletion) * n_pattern = 50`), `afterpotential_A=-150.0` (`A = -3T`), `w_initial=0.475` unchanged; remaining fields at paper defaults (`pattern_fraction=0.5`, `pattern_duration_ms=50`, `pattern_frequency=0.25` as a slot fraction, `jitter_sd_ms=1`, `deletion_fraction=0`, rates 30/90/64, kernel/linear, RNN `pre_post`). Config hash `cd3b5e07530c2470b254b903fa09d49c02a441c3f97392a3403f9d19d4cee771`.
- Tail evaluation: `default_eval_window(20.0) = (13.3333, 20.0)`; the 400-slot 50 ms grid has 100 non-adjacent pattern slots (frequency 0.25), giving 33 in-range windows for seed 0, so `evaluate_behavior` does not raise `"no pattern windows in evaluation range"`. Duration stayed 20 s; no increase needed.
- Runtime: manifest `wall_time_s = 51.1684 s` (seed + input gen + simulation); total script wall time **93.90 s** (`exit=0`) including imports, metrics, saving, and EPSP figure. Far below the 10-minute limit, so `n_neurons` was **not** lowered to 100. `dt_s` unchanged at `1e-4 s`. (The superseded pre-fix run measured 21.38 s total / manifest 13.9606 s.)
- Result (`results/reduced_baseline/summary.json`; manifest `git_sha = 000ebd4ec444a1960608ae49157d4fe251b4f6e9`, config hash `cd3b5e07...`): `input_spike_count=306105`, `input_duplicate_fraction=0.004028`, `n_output_spikes=961` in the evaluation tail (2,480 total output spikes), `hit_rate=1.0` (33/33 windows), `false_alarm_count=632`, `mean_latency_ms=3.0121`, `n_pattern_windows=33`, `success=false`. All 200 final weights updated and mostly saturated: min `0.9576`, max `1.0`, mean `0.9918` (pattern-afferent mean `0.9914`, non-pattern mean `0.9922`). The strict success criterion fails on the 632 false alarms and weights are not pattern-selective at 20 s, but the reduced baseline now exercises spiking, plasticity, metrics, and figures end-to-end. The earlier unscaled brief values (`threshold=500`, `afterpotential_A=-1500`) produced 0 output spikes and no weight updates and are no longer used.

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
| Δt = 0 tie | Upstream same-step pre runs before post (verified behaviour; `run_simulation.py` 117–125) → `+aplus`; commented variant `main_cluster.py` 324–326 gives `+0.5*(aplus+aminus)` on a same-step pair | Default `pre_post` → `+a_plus`; `mean_ltp_ltd` → `0.5*(a_plus + a_minus) = 0.02890625`; `no_op` → 0 (`synapses.py::_tie_delta`, `on_post`) | **Default matches**; `mean_ltp_ltd` matches the commented upstream variant after fix round 1 (see §2); Brian2 2.10.1 ordering dependency logged |
| Input relay layer | `run_simulation.py` 171–173, 188–189: 2000 LIF relay neurons `N1` driven by `N0` via `syn01` with `on_pre='u_post += T + 100'` (forces N1 spike on every input spike), then `N1→N2` synapses `syn12` | `network.py` 33–64: `SpikeGeneratorGroup` inputs connect directly to output `Synapses` with `x_post += w`; no N1 relay layer | **Deviation (clean-room simplification):** removes 2000 relay neurons and `syn01`; potential one-step timing shift relative to upstream relay spikes not measured. Output-only model |
| Output neuron count and parallel rules | `run_simulation.py` 176–206: diagnostic mode builds parallel `N2nn`/`N2ata` output neurons and their synapses; `only_success=True` builds only RNN (`N2`) | One output neuron, RNN only; NN/ATA raise `ValueError` (B9 planned) | **Expected partial** for current milestone |
| Device / runtime | `run_simulation.py` 19–21 `set_device('cpp_standalone', build_on_run=True, directory='STDP_standalone')`; private-attribute speed hacks lines 209–210 | Default Brian2 runtime device, local `Clock` per run, isolated per-run objects; no `set_device`, no private attribute mutation (`network.py` 33–64) | **Deviation by design** (portability on Windows; avoids fixed build dir); numerical parity not benchmarked |
| Input generator | `create_input.py` 20–197, `run_simulation.py` 143–161 (see §4 table) | `inputs.py::generate_inputs` | **Substantial clean-room deviations** (RNG, sinusoidal envelope, random pattern neuron subset, template/paste/deletion details, no 150 s tripling); slot-fraction pattern schedule (0.25 rejection-sampled non-adjacent, 0.5 alternating) reconciled in fix round 1. Not expected to produce identical spike trains |
| Weight/threshold scaling | `run_simulation.py` 36–45 / `write_param_inputfile.py` 48–85: `T = 0.5*(1-spike_del)*number_pat`, `win = 1.9*T/2000`; sweeps from `data/para.npy` | `paper_baseline.toml` fixes T=500, w=0.475 for N=2000; `reduced_baseline.toml` uses the pre-registered scaled preset T=50, A=-150, w=0.475 for N=200 (no sweep configs yet) | **Baseline exact; reduced uses pre-registered scaled preset** (see §3–4) |
| Metrics | `run_simulation.py` 228–282 | `metrics.py::evaluate_behavior` | **Variant** (see §1) |
| Seed handling | `numpy.random.seed(int(random_seed))` (line 146) + Numba per-neuron streams; no `brian2.seed` | `seeds.py::seed_all` seeds global NumPy, Brian2, Numba; `inputs.py` uses independent `default_rng(seed)` | **Different mechanism**, deterministic within environment; cross-platform bitwise identity not claimed |

## 7. Deferred / not yet implemented (tracked for later tasks)

- NN and ATA rules, their Brian2 realization and learning-rule comparison figure (B9/B10); tuned-ATA configuration (B12).
- Paper-style figures beyond the EPSP kernel/analytic PNG (`save_epsp_figure`): latency, weights, weight trajectories, voltage snapshots, input raster (B10).
- Sweep configs and experiments: dt sweep, pattern-frequency/jitter/pattern-fraction/initial-weight/deletion sweeps, EPSP jump-vs-kernel, hyperpolarization, tie variant, latency-gap (B12); determinism and environment/constraints docs (B11); full baseline runtime (not executed; reference run blocked, §5).
- `tests/test_figures.py` and `docs/environment.md`, `constraints.txt` (B10/B11); README quickstart/final results (B13).
