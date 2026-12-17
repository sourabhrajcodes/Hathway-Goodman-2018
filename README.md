# Hathway & Goodman (2018) — Clean-Room Replication and Research Extension

## What this is

A **clean-room, test-driven Python 3.12 + Brian 2 replication and research extension** of:

- **Original paper:** Masquelier, T., Guyonneau, R. & Thorpe, S. J. (2008). *Spike Timing Dependent Plasticity Finds the Start of Repeating Patterns in Continuous Spike Trains.* PLoS ONE 3(1): e1377. DOI: [10.1371/journal.pone.0001377](https://doi.org/10.1371/journal.pone.0001377)
- **Replication being replicated/extended:** Hathway, P. & Goodman, D. F. M. (2018). *[Re] Spike Timing Dependent Plasticity Finds the Start of Repeating Patterns in Continuous Spike Trains.* ReScience C 4(1) #6. DOI: [10.5281/zenodo.1327348](https://doi.org/10.5281/zenodo.1327348). Archived upstream code: <https://github.com/ReScience-Archives/Hathway-Goodman-2018>

The package (`stdp_patterns`) implements the Masquelier/Hathway–Goodman LIF output neuron, RNN/NN/ATA STDP rules, deterministic input generation, behaviour metrics, the reduced-baseline reproduction (with comparison figures and manifests), and three pre-registered extension experiments (E1 afterpotential K2 ablation, E2 Δt = 0 tie policy × presentation frequency, E3 ODE integration-method sensitivity). Phase A research notes (reading notes, claim ledger, literature matrix, novelty audit, contribution thesis and pre-registered plan) are in [`research/`](research/README.md).

## Attribution and relation to archived upstream

This repository is **not a fork** of the archived upstream repository and is **not affiliated with or endorsed by the original authors**. The archived 2018 code (`ReScience-Archives/Hathway-Goodman-2018`, pinned commit `b97268d7880b05a1ef67900b60e537f356f5194e`) is used only as a read-only reference/parity oracle, fetched on demand under the gitignored `reference/` directory by [`scripts/fetch_reference.py`](scripts/fetch_reference.py); the package here is a clean-room implementation written from the papers, their documented claims, and tests. This code is licensed **GPL-3.0** for compatibility with the upstream reference; documentation/research notes are **CC BY 4.0**.

## Status

**Clean-room package, reduced baseline, E1–E3 reduced-preset experiments, and fresh-clone verification are complete. Paper-scale sweeps and the upstream reference baseline were not executed; no paper parity is claimed.** All results are reduced-preset (`n_neurons=200`, `duration_s=20`, `dt_s=1e-4`) local evidence recorded with manifests. The reduced baseline runs end-to-end but fails the strict success criterion (`success=false`, `hit_rate=1.0`, 632 false alarms, mean latency 3.01 ms, 961 tail spikes); all 105 pre-registered E1–E3 runs completed (`status=ok`) with verdict **`inconclusive`** because every condition has 0 binary successes under the strict zero-false-alarm criterion (baseline floor). The full paper-scale baseline (`N=2000`, `450 s`) was not run, and the pinned 2018 upstream reference baseline is **blocked** locally (no Python 3.6/conda, pinned Brian2 2.1.2/NumPy 1.13.3 cannot build on Python 3.12, no C/C++ compiler for `cpp_standalone`). See [`docs/results_summary.md`](docs/results_summary.md), [`docs/experiments_report.md`](docs/experiments_report.md), [`docs/method_notes.md`](docs/method_notes.md), and [`docs/deviation_log.md`](docs/deviation_log.md).

## Quickstart

Requires Python >= 3.12 and git. Recorded local versions, setup notes, and install constraints are in [`docs/environment.md`](docs/environment.md) and [`constraints.txt`](constraints.txt). Commands below are PowerShell from the repository root; on Linux/macOS use `.venv/bin/python` instead of `.venv\Scripts\python.exe`.

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -U pip
.venv\Scripts\python.exe -m pip install -e ".[dev]"   # add "-c constraints.txt" to reproduce the recorded pins

# Test suite
.venv\Scripts\python.exe -m pytest -q

# Fetch the pinned upstream reference read-only into reference/ (gitignored; optional oracle)
.venv\Scripts\python.exe scripts\fetch_reference.py

# Reduced baseline + manifest/summary + EPSP + four comparison figures under results/reduced_baseline
.venv\Scripts\python.exe scripts\reproduce\run_reduced.py

# Pre-registered extension experiments (reduced preset only): E1, E2, E3, or all
.venv\Scripts\python.exe scripts\reproduce\run_experiment.py --experiment all
```

`run_reduced.py` takes about 1.5 minutes on the recorded machine (93.90 s total script time; manifest `wall_time_s = 51.1684 s`) and accepts `--out <dir>` to write elsewhere. `run_experiment.py` runs all 105 pre-registered reduced runs for `--experiment all` (recorded under three concurrent processes: E1 789.6 s for 50 runs, E2 414.6 s for 30 runs, E3 432.1 s for 25 runs; expect roughly 30–45 minutes sequentially). Full paper-scale sweeps are cluster-scale only and are **not** executed. See [`scripts/reproduce/README.md`](scripts/reproduce/README.md) for commands, cache behavior, output locations and runtime expectations. Optional Numba extra: `pip install -e ".[dev,numba]"`.

## Results vs original

All values below come from tracked manifests/summaries (paths cited); formatted tables and the fresh-clone log are in [`docs/results_summary.md`](docs/results_summary.md). Figures are mapped to claims in [`docs/figure_map.md`](docs/figure_map.md). **Nothing here is paper-scale parity.**

| Aspect | Paper / upstream target | Our reduced-regime result | Gap / status |
|---|---|---|---|
| Reduced baseline (`results/reduced_baseline/summary.json`, `manifest.json`) | Success = `hit_rate > 0.98` AND zero false alarms AND `0 < mean_latency_ms < 10 ms` over the last 150 s tail, pattern finding converging at paper scale (`N=2000`, 450 s) | `success=false`, `hit_rate=1.0` (33/33 windows), `false_alarm_count=632`, `mean_latency_ms=3.012121` (~3.01 ms), `n_output_spikes=961` in the eval tail, `n_pattern_windows=33`, `input_spike_count=306105` (`duplicate_fraction=0.004028`); config hash `cd3b5e07…`, seed 0, manifest `wall_time_s=51.1684 s` | Fails on false alarms; reduced preset (`N=200`, 20 s, `dt=1e-4`, `T=50`, `A=-150`) is a working scaffold, not a successful learning reproduction; paper-scale baseline **not run** |
| Final weights (`results/E1/summary.json` row `k2_3` seed 0 — identical config hash; binary `final_weights.npy` gitignored; `docs/figure_map.md`) | Converged weights selective to pattern afferents; early-pattern neurons depolarized (Fig. 4) | All weights near saturation: pattern mean `0.9914`, non-pattern mean `0.9922` (all-weight mean `0.9918`), no pattern selectivity | Weight-selectivity claim **not reproduced** at 20 s reduced preset |
| EPSP kernel probe (`results/reduced_baseline/figures/fig1_epsp_kernel.png`, `epsp.png`) | Kernel EPSP reproduces 2008 shape/amplitude; multi-spike Fig. 1 | Single-spike Brian2 probe overlaps analytic difference-of-exponentials shape (normalized, peak 1) | Probe/analytic agreement only; upstream multi-spike Fig. 1 not reproduced |
| Learning rules (`results/reduced_baseline/figures/fig2_learning_rules.png`) | RNN stable; NN/ATA depress rapidly and silence output in dense network (Figs. 2, 7AB) | RNN/NN/ATA implemented and tested (oracle + Brian2 probe); synthetic 5-event oracle trajectories differ (final ATA 0.436, NN 0.473, RNN 0.475) | Rule capability tested; no dense-network silencing run; upstream network figures not reproduced |
| E1–E3 extension experiments (`results/E{1,2,3}/summary.json`, `docs/experiments_report.md`) | Pre-registered reduced tests of afterpotential K2 (E1), tie-policy × frequency (E2), integrator sensitivity (E3) | **105/105 runs `status=ok`** (E1 50, E2 30, E3 25); **0 binary successes in every condition**; E1/E2/E3 verdicts all **`inconclusive`** (baseline floor); continuous outcomes reported (e.g. E1 false alarms 5009.7 at K2=0 vs 635.1 at K2=3, weight separation 0.1221 at K2=4; E2 `pre_post` ≈ `mean_ltp_ltd` at freq 0.50, `no_op` distinct at 0.25; E3 `rk4` = `linear`, `exponential_euler` +0.462 ms mean latency, weight L2 0.1277, no ~50% failure) | Reduced-regime evidence only; verdicts capped at `inconclusive` by pre-registered floor caveat; not paper-scale; the ~17 s/~850-spike modified-Δt = 0 claim remains unverified (`find_t` unavailable) |
| Reference baseline (upstream pinned `b97268d` code) | Reproduce upstream figures/behaviour on 2018 pinned environment | **Blocked** — no conda/Python 3.6; `brian2==2.1.2`/`numpy==1.13.3` fail to build on Python 3.12; no C/C++ compiler for `cpp_standalone`; fallback `figure_1.py` ran only with `MPLBACKEND=Agg` (9.27 s) and `figure_2.py` failed with a NumPy 2.x `TypeError` | No upstream behavioural result reproduced; code-level parity only (`docs/deviation_log.md` §5–6); no manifest/summary exists |

## Contribution

The thesis and full multi-route GO/STOP decision matrix are in [`docs/contribution.md`](docs/contribution.md); executed hypotheses, criteria, per-seed tables, paired contrasts, verdicts and limitations are in [`docs/experiments_report.md`](docs/experiments_report.md). In brief: **clean-room deterministic tooling with explicit seeds, config hashes, manifests, deviation logging and paired reduced-preset evidence** for three implementation questions left unarchived/unresolved in the 2018 record. The headline is reproducible mechanism attribution and provenance repair — not discovery of the baseline phenomenon, a new neuron model, or new theory. Novelty claims are search-bounded to the 2026-12-17 audit in [`research/04 - Novelty Audit.md`](research/04%20-%20Novelty%20Audit.md).

**GO routes (6):** three core-infrastructure routes (clean-room deterministic Brian 2 port; determinism/seeding audit + hashed manifests + common random numbers; Windows + Python 3.12 tooling/docs/fresh-clone reproducibility — engineering support only, no scientific-novelty claim) plus E1 (afterpotential K2 necessity), E2 (Δt = 0 tie policy × frequency-0.5 anomaly at `dt=1e-4`), and E3 (integration-method sensitivity), all executed on the reduced preset.

**STOP routes (24; one line each, reasons from [`research/05 - Contribution Thesis and Experiment Plan.md`](research/05%20-%20Contribution%20Thesis%20and%20Experiment%20Plan.md) §2/§5):**

| STOP route (IDs) | Reason |
|---|---|
| EPSP kernel vs instantaneous jump / alternative kernels (`CE-02`; `A6 #5`; `03b C1` subset) | Core binary claim duplicated by P2 Fig. 8/Table; probe kept as artifact; systematic Δu sweep under-specified and below E-slot value → future work |
| Exact/event-driven non-grid reference vs clock-driven latency gap (`CE-05`; `A6 #3`; `03b C1`) | P2 already exact/linear and ruled out input deletion/bin alignment; independent event-driven SRM engine is new high-effort module beyond Phase B scope → defer |
| dt sweep 1e-3…1e-7 reproduction (`CE-09`) | Duplicated by P2/P15; small-dt levels hours–days locally; full sweep cluster-scale |
| Deterministic `dt × frequency × seed` full factorial + modified-Δt = 0 provenance replication (`A6 #10`) | Full grid exceeds local budget/3-slot cap; core hashed seeds/CRN/manifests and E2 tie×frequency subset delivered |
| ANNarchy cross-simulator port (`CE-06` part; `A6 #8`; `03b C9`) | Windows support uncertain/new simulator stack beyond budget; Vitay ~2017 failed attempt documented (never "first attempt") |
| NEST cross-simulator port (`CE-06` part; `A6 #9`; `03b C9`) | Linux/WSL/container orientation + custom RNN synapse likely needed; OIST/UTokyo failed tutorial exists (never "first NEST attempt") |
| RNN vs NN vs ATA equal-tuning ablation (`CE-10`) | Already in P2; NN/ATA kept only as B9 engineering capability for tests/figures |
| 50 ms anti-silence trigger contribution (`CE-11`) | Known 2008 input-generator detail; not among open routes; below 3-slot ceiling |
| Shared 10 Hz spontaneous background (`CE-12`) | Known 2008 design; P11 reduced no-background reproduction exists; not selected among top gaps |
| Selectivity timing vs rate/shuffled-template surrogate (`CE-13`) | Confirmatory analysis outside 3 E slots; already argued in 2008/H&G |
| Tripled 150 s block vs fresh 450 s (`CE-14`) | Known implementation detail; provenance check not selected among top gaps |
| Kernel truncation at 7τ (`CE-15`) | Already argued by H&G PR (ODEs make truncation unnecessary); trivial/confirmatory |
| Statistical parity vs saved Fig. 5A–E and Fig. 6 means (`CE-17`; `A6 #13`) | Duplicated robustness surface; full 100-rep sweeps cluster-scale; reduced baseline is engineering calibration |
| Metric-variant reanalysis of saved pickles (`CE-18`) | Pure reanalysis; definitions already in 02 §(d) and B6 tests/`evaluate_behavior`; absorbed |
| Parameter scaling / rounding sensitivity (`CE-19`) | Already documented in 02 §(e) row 8; validation/test concern absorbed into B2/B3/B8 |
| Analytical mean-drift / closed-form oracle checks (`A6 #12`; `03b C10`) | Theory space occupied by P11 Danesh & Valizadeh (2026); explanatory add-on only → future direction |
| Full frequency–dt phase diagram + 20-seed drift–diffusion (`03b C2`) | dt 1e-5/1e-6 × frequency × 20+ seeds exceeds local budget/3-slot ceiling; E2 subset only |
| Overlapping/multi-pattern capacity, order & causality (`03b C3`) | New-model frontier beyond plan (P12/Krunglevicius occupy overlap); needs new generator/models → future |
| Stability rescue suite (`03b C5`) | New synapse mechanisms beyond B9; P10 dopamine occupied; fails scope/budget gate → future work |
| Predictive-plasticity comparator / onset–offset readout (`03b C4`) | Conceptual new model/readout, speculative/new-model scope → future direction |
| Theta-gamma PAC stress test (`03b C6`) | Supportive-field new angle, speculative, out of target scope/budget → future direction |
| Hardware precision/constraint perturbation ladder (`03b C7`) | Not core replication question; new quantization/rounding/delay code → future hardware work |
| Cognitive segmentation readout suite (`03b C8`) | New analysis/model scope outside replication budget → future direction |
| Standalone "independent replication confirms H&G" / robustness surface (`A6 #13`, `A6 #14`) | Insufficient alone/largely duplicated (P2/P15/P5–P8/P11); only reduced baseline engineering verification reported |

## Repository map

```text
src/stdp_patterns/          clean-room package: config, seeds, inputs, neuron, synapses, network, metrics, figures, runner
tests/                      pytest suite (unit, determinism, experiment-config, figures, runner/cache)
experiments/configs/        paper_baseline.toml, reduced_baseline.toml, pre-registered E1–E3 condition TOMLs
scripts/
  fetch_reference.py        fetch pinned upstream snapshot read-only into gitignored reference/
  reproduce/
    run_reduced.py          reduced baseline run + manifest/summary + EPSP + comparison figures (--out supported)
    run_experiment.py       pre-registered E1–E3 runner (--experiment E1|E2|E3|all, --results-dir)
    README.md               reproduction instructions, outputs, cache behavior, runtime expectations
results/
  reduced_baseline/         tracked manifest.json, summary.json, epsp.png, figures/*.png (binaries gitignored)
  E1/, E2/, E3/             per-run config/manifest/summary/run_status + aggregate summary.json/summary.csv
docs/
  contribution.md           thesis, novelty audit summary, full GO/STOP table, honest reduced-regime scope
  experiments_report.md     E1–E3 hypotheses, criteria, per-seed tables, paired contrasts, verdicts, limitations
  results_summary.md        artifact-traced results tables, reference/paper-scale status, fresh-clone verification log
  claim_ledger.md           claim-by-claim clean-room status (tested / implemented / planned / reduced evidence)
  deviation_log.md          differences from paper/upstream, reference-baseline blocker, incidents, fixes
  method_notes.md           equations, units, seeding/determinism contract, metrics, benchmarks
  figure_map.md             figure-to-claim mapping and paper-vs-ours panel summary
  environment.md            recorded machine, package versions, Brian2 device/codegen target
  design.md, plan.md        initial project design and implementation plan (historical)
research/                   Phase A notes (reading notes, code map/claim ledger, literature matrix, novelty audit, thesis/plan)
reference/                  pinned upstream snapshot fetched by script (gitignored, read-only)
LICENSE                     GNU GPL v3.0 full text (code); docs/research notes are CC BY 4.0
CITATION.cff                CFF 1.2.0 metadata (author handle placeholder: sourabhrajcodes)
constraints.txt             recorded third-party version pins
.github/workflows/ci.yml    GitHub Actions test workflow (Python 3.12, pip install -e ".[dev]", pytest)
```

## Limitations

- **Reduced preset only.** `n=200`, `20 s`, `dt=1e-4` gives ~33 pattern windows in the evaluation tail and 5–10 seeds; this does not establish or refute paper-scale (`N=2000`, `450 s`, 100 reps) behaviour. The full paper-scale baseline and sweeps were not run.
- **Reduced baseline fails strict success.** 632 false alarms and non-selective, saturated final weights (`success=false`); it is a working reduced-baseline scaffold, not a demonstrated pattern-learning reproduction.
- **E1–E3 verdicts are `inconclusive`.** Every baseline calibration sits at a 0-success floor under the strict zero-false-alarm rule; continuous outcomes are reported without post-hoc criterion changes and without p-values from small seed counts. `find_t` is not implemented, so the ~17 s/~850-spike claim remains unverified.
- **Reference baseline blocked.** No upstream behavioural output was reproduced (pinned Python 3.6/Brian2 2.1.2 environment unavailable; no C/C++ compiler for `cpp_standalone`); parity evidence is code-level/documented deviations, not numerical parity.
- **Clean-room differences.** The input generator (RNG, rate envelope, template/paste details, no 150 s tripling), metric definition (per-window first-spike latency, no spike-count guard/sentinel), relay-layer omission, and tie/ordering assumptions documented in `docs/deviation_log.md` mean outputs are not numerically comparable to upstream without recomputation/qualification; `summary.json` is strict JSON (non-finite metrics such as `mean_latency_ms` with zero hits serialize as `null`).
- **Determinism scope.** Reproducible within the recorded environment/platform (`docs/environment.md`); cross-platform/cross-version bitwise equality is not claimed. Large `.npy/.npz` binaries are gitignored; tracked manifests/summaries are small JSON plus PNG figures.
- **Novelty is search-bounded** (2026-12-17 queries; unauthenticated GitHub code search unavailable); re-check before any "first" wording. No results should be cited as paper-scale parity or as a new discovery of the baseline phenomenon.

## AI-use disclosure

This project is prepared with AI assistance (research synthesis, code, tests, documentation, and experiment execution support). Human review and verification are part of the workflow; mistakes remain possible and should be checked against the linked sources, code, and saved manifests. No AI system is listed as an author.

## License and citation

- **Code:** GNU General Public License v3.0 — full text in [`LICENSE`](LICENSE) (SPDX `GPL-3.0-only`; compatible with the GPL-licensed upstream reference).
- **Documentation and research notes** (`docs/`, `research/`): **CC BY 4.0** unless otherwise noted.
- **Citation metadata:** [`CITATION.cff`](CITATION.cff) (CFF 1.2.0), including references to the original 2008 paper and the 2018 replication. The author entry currently uses the repository handle `sourabhrajcodes` as a placeholder — the repository owner should replace it with their preferred author name/affiliation before citing. For the underlying works, cite Masquelier et al. (2008), DOI [10.1371/journal.pone.0001377](https://doi.org/10.1371/journal.pone.0001377), and Hathway & Goodman (2018), DOI [10.5281/zenodo.1327348](https://doi.org/10.5281/zenodo.1327348), directly.
