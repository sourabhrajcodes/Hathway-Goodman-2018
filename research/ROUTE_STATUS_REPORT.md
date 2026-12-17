# Route Status and Contingency Report

**Project:** STDP Pattern Replication — Full Research Contribution
**Status:** FINAL — updated 2026-12-17 after Task B13, fresh-clone verification, and the final review fix wave.
**Current evidence:** [docs/results_summary.md](../docs/results_summary.md), [docs/experiments_report.md](../docs/experiments_report.md), [docs/contribution.md](../docs/contribution.md), [docs/claim_ledger.md](../docs/claim_ledger.md), [docs/deviation_log.md](../docs/deviation_log.md), [docs/method_notes.md](../docs/method_notes.md), and the code/tests under `src/stdp_patterns/` and `tests/`.

---

## 1. Why this report exists

The user requires **both-way reporting** for every route:
- **Right way:** what worked, the evidence, and how the route continued;
- **Wrong way:** what failed or was limited, why, what fallback was used, and where the route went next (or why it stopped).

No route was left half-done or silently dropped. Every started route ends as one of:
`DONE — positive`, `DONE — negative/limited`, `STOPPED — evidenced reason`.
This report is the final public snapshot; the working SDD ledger and task reports remain in the vault.

---

## 2. Final status board

### Phase A — research analysis (A1–A7 all DONE)

| Task | Route | Status | Final evidence / decision |
|---|---|---|---|
| A1 | Reading notes — Masquelier et al. 2008 | **DONE** | Vault commit `7a9b9b0` (initial `e62ee5e`; DOI-verification fix round); DOI `10.1371/journal.pone.0001377` verified via Crossref + doi.org; parameter rows page-anchored; derived `X=4^(4/3)` and `A=-3T` caveats recorded. Original MATLAB code was unavailable, so original spike trains were not independently reproduced. |
| A2 | Reading notes — Hathway & Goodman 2018 + code map/claim ledger | **DONE** | Vault commits `bf2e51b` + fix `36ed938`; DOI `10.5281/zenodo.1327348` and pinned archive `b97268d` read; claim ledger `CL-*` rows and Fig. 6 saved-data filter labels corrected. |
| A3 | Reviewer-lens assessments + candidate experiments | **DONE** | Vault commit `77db49a`; five reviewer lenses and candidate experiment list appended. |
| A4 | 8-lane literature swarm | **DONE** | Vault commit `c962496`; all eight lanes complete (lanes 1–5, 7, 8 returned 10/10 verified sources each; lane 6 numerical-methods lane completed 10/10 verified). 88 retrieved candidate records compiled into `research/03`. |
| A5 | Citation verification gate + matrix synthesis | **DONE** | Vault commit `f2da2a6`; 88 candidates → 85 unique verified works, 0 excluded, 0 unverified markers, 5 dedup records (6 instances); synthesis and excluded-sources notes added. |
| A6 | Novelty audit | **DONE** | Vault commit `4842058`; live citation/code searches recorded, 16 prior-work entries (`P1`–`P16`), overlap risks and search-bounded limits explicit. |
| A7 | Multi-route decision matrix + thesis + pre-registration | **DONE** | Vault commits `646ffe4` + fix `cab08a7`; complete 30-route matrix (6 GO / 24 STOP), contribution thesis, and pre-registered reduced-preset `E1`–`E3`; E2 code-needs reconciliation recorded. |

All eight literature lanes are **DONE**. API rate limits/paywalls and blocked sources were handled with fallback verification routes (Crossref/OpenAlex/doi.org/DataCite/PubMed/PMC, direct pages/arXiv/excerpts) and carried as limits in `research/03`; no lane was silently dropped.

### Phase B — code, verification, and experiments (B1–B13 all DONE)

**B1–B13 are DONE.** The public package `stdp_patterns` is implemented and tested; local `pytest -q` after the final review fix wave: **128 passed** (external Brian2 `PyparsingDeprecationWarning` warnings only). Key commits:

- B1 `39f21f6` package scaffold; B2 `72de467` typed config + deterministic seeding; B3 `a5caf7e` input generator (+ fixes `dccff42`/`92e147c` for slot-fraction schedules); B4 `e0b899e` neuron ODEs/probes; B5 `b16273b` RNN STDP oracle/Brian2 (+ fix `000ebd4` for pre-registered `mean_ltp_ltd` midpoint); B6 `6349634` + `540d597` behavior metrics; B7 `44ae885` network/runner/manifests; B8 `94fa55d`/`141ca53` reference fetch/configs/reduced scaffold (+ fixes `83b6bcb`: pre-registered reduced preset `T=50`, `A=-150`, `w_initial=0.475` for `N=200`); B9 `9683ff1` NN/ATA rules; B10 `083c5b7` + `76cfd2b` comparison figures/figure map; B11 `8d7115b` + `2312d8e` determinism/environment/codegen ruling; B12 `0855c2b`/`f04f449`/`da0a32e` pre-registered E1–E3 configs, runner, results and report; B13 `0809671`/`0d68574`/`e84516a`/`704021e` packaging, README/LICENSE/CITATION, results summary and fresh-clone verification.
- Final review fix wave: runner summary is strict JSON (non-finite values sanitized to `null`, `allow_nan=False`; regression test added), `docs/method_notes.md` afterpotential sign corrected, public `research/` snapshot synced (added `03b`, refreshed `README.md`, historical-snapshot banner on `02`), `pyproject.toml` license metadata added. All existing tracked results were already strict JSON; no simulation reruns were needed.

### Results and baselines (reduced preset only — no paper parity claimed)

| Item | Status | Recorded outcome |
|---|---|---|
| Reduced baseline (`results/reduced_baseline/`) | **Executed — honest negative on strict success** | `success=false`; `hit_rate=1.0` (33/33 windows), `false_alarm_count=632`, `mean_latency_ms=3.0121 ms`, 961 tail output spikes, 306,105 input spikes (`duplicate_fraction=0.004028`). Weights saturated near 1.0 (mean 0.9918; pattern 0.9914 vs non-pattern 0.9922): non-selective. Working reduced scaffold, not a successful pattern-learning reproduction. |
| `E1` — afterpotential K2 necessity (`A ∈ {0,-50,-100,-150,-200}`, seeds 0–9) | **Executed — verdict `inconclusive`** | 50/50 runs `status=ok`; 0 binary successes at every K2 level (baseline floor). Continuous outcomes: K2=0/1/2 at refractory ceiling (mean 6666.5 tail spikes, 5009.7 FA) vs K2=3 (949.6 spikes, 635.1 FA, 2.927 ms); K2=4 lower output (594.1) and largest weight separation (0.1221) with 0/10 successes. |
| `E2` — Δt=0 tie policy × pattern frequency (`pre_post`/`mean_ltp_ltd`/`no_op` × 0.25/0.50, seeds 0–4) | **Executed — verdict `inconclusive`** | 30/30 runs `status=ok`; all cells 0/5 successes, `hit_rate=1.0`. At 0.50 `pre_post` ≈ `mean_ltp_ltd` (latency 2.775 vs 2.777 ms; FA 419.4 both); at 0.25 `no_op` distinct (weight separation 0.0344 vs ~0.0017). `find_t` unimplemented, so the archived ~17 s/~850-spike modified-Δt=0 claim remains unverified. |
| `E3` — ODE integration method (5 integrators, seeds 0–4) | **Executed — verdict `inconclusive`** | 25/25 runs `status=ok`, no `STOPPED — infeasible` conditions; all five 0/5 successes, `hit_rate=1.0`. `rk4` identical to `linear` (weight L2 0); `exponential_euler` higher mean latency (3.216 vs 2.754 ms) and largest mean weight L2 (0.1277) with no ~50% binary failure pattern. |
| Paper-scale baseline (`N=2000`, `450 s`) | **NOT RUN** | No manifest/summary exists; cluster-scale compute out of local scope (`docs/results_summary.md` §3, `docs/deviation_log.md` §7). No paper parity claimed. |
| Upstream reference baseline (pinned `b97268d`) | **BLOCKED** | No Python 3.6/conda; `brian2==2.1.2`/`numpy==1.13.3` fail to build on Python 3.12; no C/C++ compiler for `cpp_standalone`. Fallback `figure_1.py` ran only with `MPLBACKEND=Agg` (9.27 s); `figure_2.py` failed with NumPy 2.x `TypeError`. Code-level parity only (`docs/deviation_log.md` §5–6). |
| Fresh-clone verification | **Verified** | Real clone outside the vault: new Python 3.12.10 venv, `pip install -e ".[dev]"` exit 0 (same package versions); cold `pytest -q` → `127 passed, 62 warnings in 1816.35s` (after final tree pulled: `127 passed, 62 warnings in 43.73s`); `run_reduced.py --out <temp>` exit 0, summary JSON equal to tracked summary; default `run_reduced.py` exit 0 after artifact-aware cache fix. Full log: `docs/results_summary.md` §5. |

**GO/STOP outcomes:** 30 routes scored = **6 GO / 24 STOP** (recorded in `research/05` §2/§5 and `docs/contribution.md` §3). GO routes: 3 core-infrastructure routes (clean-room deterministic Brian 2 port; determinism/seeding audit + hashed manifests + common random numbers; Windows + Python 3.12 tooling/docs/fresh-clone reproducibility — engineering support only, no scientific-novelty claim) plus the three extension experiments **E1** (afterpotential K2 necessity), **E2** (Δt=0 tie policy × frequency-0.5 anomaly at `dt=1e-4`), and **E3** (integration-method sensitivity), all executed on the reduced preset. The 24 STOP routes each have a recorded reason in `docs/contribution.md` §3.2 (e.g. EPSP jump sweep `CE-02`, exact/event-driven reference `CE-05`, dt sweep `CE-09`, full `dt×frequency×seed` factorial `A6 #10`, ANNarchy/NEST ports `CE-06`, RNN/NN/ATA ablation `CE-10`, and remaining provenance/new-model routes).

### Wrong-way handling and fallbacks (what actually happened)

| Area | What failed / was limited | Diagnosis | Fallback / fix | Effect on route |
|---|---|---|---|---|
| Literature lanes 1–8 | HTTP 429/rate limits (Crossref, Semantic Scholar), OpenAlex budget exhaustion, paywalls/bot blocks/HAL blocks, unauthenticated GitHub code search unavailable; some sources abstract/metadata-level only | API throttling, access limits, search bounds | Crossref/OpenAlex/doi.org/DataCite/PubMed/PMC, direct pages/arXiv/excerpts; abstract-level flags recorded | 85 unique verified works, 0 unverified; all claims search-bounded and re-check noted |
| A1 original model | Original MATLAB source unavailable (on request only); RNG/tie/threshold details absent from 2008 paper | Source availability | Explicit open questions; derived constants labeled as Brian2 mapping, confirmed in A2/A7 | No independent original spike-train reproduction claimed |
| Reference baseline | Pinned Python 3.6/Brian2 2.1.2 environment unavailable; build failures on Python 3.12; no C/C++ compiler for `cpp_standalone`; `figure_2.py` NumPy 2.x failure | Environment/compiler blocker | `figure_1.py` fallback ran with `MPLBACKEND=Agg`; code-level parity table and exact failures logged | Reference baseline remains blocked; no upstream behavioural parity claimed |
| B12 pre-rerun | Seeds 1–9 hit Brian2 shifted-timebin duplicate spike exception | Input dedup bin mismatch vs Brian2 `+1e-3*dt` shift | Root-cause fix in `inputs.py` (shifted-timebin first-spike dedup; seed 0 unchanged), regression test added, all 105 runs rerun | All 105 runs `status=ok`; seed-0 baseline unchanged |
| Fresh-clone run | Tracked manifests in a fresh clone lacked gitignored binaries, so cache checks could skip needed simulation | Cache validity bug | Artifact-aware cache checks in `runner.py`/`run_experiment.py`, `--out` override for `run_reduced.py`, regression tests | Fresh clone verified end-to-end; summary equal to tracked summary |
| Final review | Runner summary could emit bare `NaN`; method-note afterpotential formula had wrong sign; public `research/` lacked `03b` and route report was stale | Documentation/strict-JSON defects | Sanitized non-finite summary values to `null` with `allow_nan=False` + test; corrected formula sign and stale line refs; copied `03b`/README and rewrote this report | 128 tests pass; tracked results untouched; no parity claims changed |

---

## 3. Reporting contract and linked artifacts

Every route was reported with status, attempted evidence, right-way outcome, wrong-way limitation/fallback, and verification path. Current artifacts and documentation:

- **Research notes:** [`research/README.md`](README.md), `research/00`–`05` and `research/03b`.
- **Code:** `src/stdp_patterns/` (config, seeds, inputs, neuron, synapses, network, metrics, figures, runner); `tests/` (128 passing locally).
- **Experiments/configs/scripts:** `experiments/configs/`, `scripts/reproduce/README.md`, `scripts/reproduce/run_reduced.py`, `scripts/reproduce/run_experiment.py`, `scripts/fetch_reference.py`.
- **Tracked results:** `results/reduced_baseline/` (manifest, summary, EPSP and figures), `results/E1/`, `results/E2/`, `results/E3/` (per-run config/manifest/summary/status and aggregate summaries/CSVs); large `.npy`/`.npz` binaries gitignored.
- **Documentation:** [`README.md`](../README.md), [`docs/results_summary.md`](../docs/results_summary.md), [`docs/experiments_report.md`](../docs/experiments_report.md), [`docs/contribution.md`](../docs/contribution.md), [`docs/claim_ledger.md`](../docs/claim_ledger.md), [`docs/deviation_log.md`](../docs/deviation_log.md), [`docs/method_notes.md`](../docs/method_notes.md), [`docs/figure_map.md`](../docs/figure_map.md), [`docs/environment.md`](../docs/environment.md), [`CITATION.cff`](../CITATION.cff), [`LICENSE`](../LICENSE).

**Honest scope:** all quantitative claims are reduced-preset local evidence (`n_neurons=200`, `duration_s=20`, `dt_s=1e-4`); E1–E3 verdicts are `inconclusive` because every baseline calibration sits at a 0-success floor under the strict zero-false-alarm criterion; paper-scale and upstream reference baselines were not run (reference blocked). No paper-scale parity, discovery, or "first port" claim is made.
