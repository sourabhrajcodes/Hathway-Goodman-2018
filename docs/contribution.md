# Contribution Statement

**Date:** 2026-12-17 (Task B13). **Sources:** [research/05 - Contribution Thesis and Experiment Plan.md](../research/05%20-%20Contribution%20Thesis%20and%20Experiment%20Plan.md) (thesis, multi-route decision matrix, pre-registered E1–E3 plan), [research/04 - Novelty Audit.md](../research/04%20-%20Novelty%20Audit.md) (novelty audit), [docs/experiments_report.md](experiments_report.md) (executed results), [docs/results_summary.md](results_summary.md) (artifact-traced numbers).

## 1. Thesis

> **Clean-room deterministic reproduction + mechanism attribution.** Build and release a test-driven, clean-room Brian 2 reimplementation of Hathway & Goodman (2018) / Masquelier et al. (2008), with explicit seeds, config hashing, manifests, Windows/Python 3.12 tooling, and deviation logging. Use pre-registered reduced-preset experiments to quantify three implementation questions that the 2018 record left unarchived or unresolved: **(E1)** whether the after-spike hyperpolarization (`afterpotential_A`, K2) is load-bearing and how pattern finding changes across K2 = 0–4; **(E2)** how the Δt = 0 tie policy interacts with presentation frequency, especially the frequency-0.5 anomaly at `dt = 1e-4` under the upstream special schedule; **(E3)** how sensitive pattern learning is to the ODE integration method, including whether exponential Euler still fails as an unarchived PR comment claimed.

The deliverable is reproducible mechanism attribution and provenance repair, not discovery of the baseline phenomenon, a new neuron model, or new theory. All quantitative claims below are reduced-preset (`n_neurons=200`, `duration_s=20`, `dt_s=1e-4`) local evidence from saved manifests/summaries; no paper-scale parity is claimed.

## 2. Novelty audit summary (search-bounded, 2026-12-17)

The audit in [research/04 - Novelty Audit.md](../research/04%20-%20Novelty%20Audit.md) is **not a systematic review** and its negative findings are **search-bounded** to the logged 2026-12-17 queries (GitHub unauthenticated code search unavailable; no code was run in the audit). The accompanying verified literature matrix ([research/03 - Cross-Field Literature Matrix.md](../research/03%20-%20Cross-Field%20Literature%20Matrix.md)) contains 85 verified works; the audit records 16 prior-work entries (P1–P16): P1–P3 and P5–P16 carry checked identifiers, while P4 is an audit-only negative search with no bibliographic identifier.

**Nearest prior work and overlap:**

- **P1 — Masquelier, Guyonneau & Thorpe (2008)**, PLoS ONE 3(1): e1377, DOI `10.1371/journal.pone.0001377`: the original target model; code never publicly archived.
- **P2 — Hathway & Goodman (2018)**, ReScience C 4(1) #6, DOI `10.5281/zenodo.1327348`, archived at `ReScience-Archives/Hathway-Goodman-2018` (pinned `b97268d`): peer-reviewed Brian 2 replication; owns the baseline figures/claims and the qualitative/PR-only remarks E1–E3 target. Its PR-only remarks (afterpotential reply, 10-repetition integrator comparison with ~50% exponential-Euler failures, modified-Δt = 0 ~17 s claim whose script is missing from the final archive) are the gaps addressed here.
- **P3 — ReScience review thread PR #51**: seeding bug and fix (`e87b5b6`), Δt = 0 discussion, and Vitay's failed ~2017 ANNarchy attempt.
- **P5 — ORNL/SuperNeuroABM `examples/masquelier_2008/` (2026)**: modern GPU example of the H&G LIF model, contesting "first modern/GPU port" framings.
- **P9 — Gautam & Kohno (2021)**; **P10 — Kotajima et al. (2026)** (dopamine extension, occupied); **P11 — Danesh & Valizadeh (2026, arXiv:2612.04176/2612.07920)** (closed-form operating-point/window theory and reduced-setting reproduction, occupying theory); **P12 — Masquelier-lab follow-ups** (optimality/multi-pattern/phase-of-firing extensions, occupied).
- **P15 — CODECHECK Certificate 2020-007** (DOI `10.53962/nsys-9a40`): independent re-execution of the original archive on a newer environment, narrowing broad "first independent re-run" claims.
- **P16 — OIST/UTokyo NEST 2.x tutorial exercise**: public failed NEST attempt ("Couldn't recognize the patterns"); changes "no NEST port exists" to "no validated NEST replication found" and forbids "first NEST attempt" phrasing.

**What is not claimed as new:** replicating Masquelier 2008 in Brian 2 (P2); the RNN-vs-NN/ATA, `dt <= 1e-4`, kernel-EPSP and Δt = 0 observations (P2); "first modern/GPU port" (P5 contests); "first independent re-run" (P15); "first ANNarchy/NEST attempt" (P3/P16 exist); integration comparison as a novel discovery (P2 PR-only comparison exists); closed-form STDP-window theory (P11); dopamine modulation (P10); robustness-surface replication (P2/P15).

**Defensible space (search-bounded; re-check before any "first" wording):** clean-room deterministic open tooling with hashed manifests, paired seeds and explicit tie/integrator/RNG semantics, plus pre-registered reduced-preset quantitative evidence for (E1) afterpotential A/K2 necessity/selectivity, (E2) tie-policy × frequency-0.5 decomposition under the archived schedule, and (E3) an archived paired five-integrator comparison. The strongest genuinely open routes (event-driven reference, validated ANNarchy/NEST ports) remain documented STOP routes below.

## 3. Multi-route GO/STOP decision matrix

Reproduced from `research/05` §2 and §5. Every candidate route received a GO or STOP decision with a reason; **6 GO rows = 3 core-infrastructure GO rows (no E slot, no scientific-novelty claim) + 3 extension-experiment GO rows (E1, E2, E3); 24 STOP rows.** `CE-xx` = candidate experiment in `research/02`; `A6 #n` = novelty route in `research/04` §4; `03b Ck` = candidate extension in the literature swarm Part IV.

### 3.1 GO routes and outcomes

| Route (IDs) | Decision | Reason (from `research/05` §2) | Outcome in this repo |
|---|---|---|---|
| Modern clean-room deterministic Brian 2 port (`A6 #1`; foundation for `CE-01..CE-19`) | **GO — core infrastructure (no E slot)** | Required foundation for E1–E3 and reusable open tooling; a standalone "modern port" novelty is duplicated (P2/P5/P15); present as tested tooling | `stdp_patterns` package, tests, clean-room deviations logged in `docs/deviation_log.md`; not framed as novelty |
| Determinism/seeding audit + hashed manifests + common random numbers (`CE-07`; `A6 #2`; `03b C9`) | **GO — core infrastructure (no E slot)** | Needed to make E1–E3 paired and auditable; seeding bug discovery is not new (P3), systematic audit not found (search-bounded) | `seeds.py`, runner manifests/config hashes, paired-input hash checks in `results/E*/summary.json`, determinism contract in `docs/method_notes.md` §1.4 |
| Windows + Python 3.12 tooling, docs, fresh-clone reproducibility (`CE-16`; `A6 #11`; `03b C9`) | **GO — core infrastructure (no E slot)** | Supporting engineering artifact only; enables local execution and the provenance card; no dedicated modern Windows/Py 3.12 workflow found (search-bounded) | Quickstart, `docs/environment.md`, `constraints.txt`, `scripts/reproduce/README.md`, fresh-clone log in `docs/results_summary.md` |
| Hyperpolarization / afterpotential amplitude necessity (`CE-01`; `A6 #4`) | **GO → E1** | Clearest untested implementation-detail question; existing knobs; 50 reduced runs | Executed 50/50 reduced runs; verdict **`inconclusive`** (baseline K2=3 at 0-success floor); continuous outcomes in `docs/experiments_report.md` §E1 |
| Δt = 0 tie policy × presentation frequency 0.5 anomaly at `dt=1e-4` (`CE-04`, `CE-08`; `A6 #7`; subset of `A6 #10`) | **GO → E2** | Targets open decomposition/provenance repair; 30 reduced runs; test only under the upstream frequency-0.5 special schedule | Executed 30/30 reduced runs; verdict **`inconclusive`** (baseline floor); continuous outcomes in `docs/experiments_report.md` §E2 |
| Integration-method sensitivity (`CE-03`; `A6 #6`) | **GO → E3** | Converts an unarchived 2018 PR anecdote into paired archived evidence; verification contribution only, not novel discovery | Executed 25/25 reduced runs; verdict **`inconclusive`** (baseline floor); no compile failures; continuous outcomes in `docs/experiments_report.md` §E3 |

### 3.2 STOP routes and reasons

No STOP route was silently dropped; none was executed as a pre-registered experiment.

| Route (IDs) | Decision | Reason (from `research/05` §2/§5) |
|---|---|---|
| EPSP kernel vs instantaneous jump / alternative kernels (`CE-02`; `A6 #5`; `03b C1` subset) | **STOP for B12** | Core binary claim duplicated by P2 Fig. 8/Table; probe kept as B4/B10 artifact; systematic Δu sweep under-specified and below E-slot value → future work |
| Exact/event-driven non-grid reference vs clock-driven latency gap (`CE-05`; `A6 #3`; `03b C1`) | **STOP for this contribution** | P2 already uses exact/`linear` LIF and ruled out close-spike deletion/bin-aligned inputs as cause; independent continuous-time/event-driven SRM engine is a new high-effort module beyond Phase B scope → defer |
| dt sweep 1e-3…1e-7 reproduction (`CE-09`) | **STOP as standalone route** | Phenomenon duplicated by P2/P15; small-dt levels take hours–days locally and full sweep is cluster-scale → future |
| Deterministic modern-stack `dt × frequency × seed` full factorial + modified-Δt = 0 provenance replication (`A6 #10`; `03b C1/C2` subset) | **STOP as full grid (components delivered)** | Full grid exceeds local budget/3-slot cap; core B2/B7/B11 delivers hashed seeds/CRN/manifests and E2 delivers tie×frequency at `dt=1e-4` with paired seeds |
| ANNarchy cross-simulator port (`CE-06` part; `A6 #8`; `03b C9`) | **STOP for this contribution** | Too heavy/infeasible locally on Windows (new simulator/compile/GPU stack); Vitay's ~2017 failed attempt is documented (never "first attempt") → future work |
| NEST cross-simulator port (`CE-06` part; `A6 #9`; `03b C9`) | **STOP for this contribution** | Linux/WSL/container-oriented and a custom RNN synapse with explicit tie semantics likely needed; OIST/UTokyo failed tutorial exists (never "first NEST attempt") → future work |
| RNN vs NN vs ATA equal-tuning ablation (`CE-10`) | **STOP as extension experiment** | Already in P2 pp. 7–9 Figs. 2/7; "no NN parameters" claim already made and equal-tuning proof under-defined; B9 implements NN/ATA only as engineering capability for tests/figures |
| 50 ms anti-silence trigger contribution (`CE-11`) | **STOP for B12** | Known input-generator detail of 2008 p. 8 / H&G code; not among open routes; below 3-slot ceiling → optional future diagnostic |
| Shared 10 Hz spontaneous background (`CE-12`) | **STOP for B12** | Known 2008 design; P11 already gives a reduced no-background reproduction; not selected among top gaps → future optional |
| Selectivity timing vs rate/shuffled-template surrogate (`CE-13`) | **STOP for B12** | Confirmatory analysis already argued in 2008 Fig. 1/p. 8 and H&G; outside 3 E slots → future appendix |
| Tripled 150 s block vs fresh 450 s (`CE-14`) | **STOP for B12** | Known 2008 implementation detail; provenance check not selected among top gaps; reduced preset first → future |
| Kernel truncation at 7τ (`CE-15`) | **STOP** | Already argued by H&G PR 27 Jun 2018 (ODEs make truncation unnecessary); trivial/confirmatory, no open question |
| Statistical parity vs saved Fig. 5A–E and Fig. 6 means (`CE-17`; `A6 #13`) | **STOP as separate route** | Duplicated robustness surface (P2/P15); full 100-rep sweeps too heavy locally; reduced-baseline parity is B8 engineering calibration, not an E experiment |
| Metric-variant reanalysis of saved pickles (`CE-18`) | **STOP (absorbed into B6/02 ledger)** | Pure reanalysis; exact definitions already documented in 02 §(d) and encoded in B6 tests/`evaluate_behavior`; no new simulation needed |
| Parameter scaling / rounding sensitivity (`CE-19`) | **STOP (absorbed into B2/B3/B8)** | Already documented in 02 §(e) row 8; validation/test concern applied in the shared reduced preset and B8 calibration, not a research route |
| Analytical mean-drift / closed-form oracle checks (`A6 #12`; `03b C10`) | **STOP for this contribution** | Theory space occupied by P11 Danesh & Valizadeh (2026) and P12; at most explanatory add-on → future direction |
| Full frequency–dt phase diagram + 20-seed drift–diffusion (`03b C2`) | **STOP for B12** | dt 1e-5/1e-6 × frequency × 20+ seeds exceeds local budget/3-slot ceiling; E2 tests tie-policy component at fixed dt = 1e-4 → defer |
| Overlapping/multi-pattern capacity, order & causality (`03b C3`) | **STOP for this contribution** | New-model frontier already touched by P12/Krunglevicius 2015; requires new generator/models beyond plan → future extension |
| Stability rescue suite (weight-dependent/homeostatic/GABA/third-factor/replay) (`03b C5`) | **STOP for this contribution** | New synapse mechanisms beyond B9 RNN/NN/ATA; P10 dopamine occupied; fails scope/budget gate → future work |
| Predictive-plasticity comparator / onset–offset readout (`03b C4`) | **STOP for this contribution** | Conceptual new model/readout with no prior implementation; speculative and high effort → future direction |
| Theta-gamma PAC stress test (`03b C6`) | **STOP for this contribution** | Supportive-field new angle, speculative, out of target scope/budget → future direction |
| Hardware precision/constraint perturbation ladder (`03b C7`) | **STOP for this contribution** | Not a core replication question; new quantization/stochastic-rounding/delay code → future hardware-oriented extension |
| Cognitive segmentation readout suite (`03b C8`) | **STOP for this contribution** | New analysis/model scope outside replication budget → future direction |
| Standalone "independent replication confirms H&G" / robustness surface (`A6 #13`, `A6 #14`) | **STOP as novelty framing** | Insufficient alone/largely duplicated (P2 peer-reviewed replication; P15 CODECHECK; P5–P8 ports; P11 reduced-setting reproduction); only reported as clean-room reduced baseline engineering verification paired with E1–E3 |

## 4. Executed extension experiments (reduced regime only)

All 105 pre-registered reduced runs completed with `status=ok` (no `STOPPED — infeasible` conditions), 0 binary successes in every condition, and all three verdicts capped at **`inconclusive`** because each baseline calibration is at floor (0 successful seeds) under the strict `hit_rate > 0.98 AND false_alarm_count == 0 AND 0 < mean_latency_ms < 10 ms` criterion. Full per-seed tables, criteria, paired contrasts and limitations are in [docs/experiments_report.md](experiments_report.md); artifact-traced aggregates are in [docs/results_summary.md](results_summary.md).

| Experiment | Grid (reduced preset `n=200`, `20 s`, `dt=1e-4`) | Runs ok | Verdict | Continuous outcome (summary) |
|---|---|---:|---|---|
| E1 — afterpotential K2 necessity (`CE-01`) | 5 K2 levels (`A` ∈ {0, −50, −100, −150, −200}) × seeds 0–9 | 50/50 | `inconclusive` (baseline K2=3 floor) | K2=0/1/2 saturate at the 1 ms refractory ceiling (mean 6666.5 output spikes, 5009.7 false alarms) vs K2=3 (949.6 spikes, 635.1 FA, 2.927 ms latency); K2=4 lower output (594.1) and largest weight separation (0.1221) but 0/10 successes at all levels |
| E2 — Δt=0 tie policy × pattern frequency (`CE-04`, `CE-08`) | 3 tie policies × 2 frequencies (0.25, 0.50) × seeds 0–4 | 30/30 | `inconclusive` (baseline floor) | All cells 0/5 successes, `hit_rate=1.0`; at 0.50 `pre_post` ≈ `mean_ltp_ltd` (latency 2.775 vs 2.777 ms, FA 419.4 both); at 0.25 `no_op` distinct (weight separation 0.0344 vs ~0.0017); `find_t` unavailable so the ~17 s claim remains unverified |
| E3 — ODE integration method (`CE-03`) | 5 integrators (`linear`, `euler`, `rk2`, `rk4`, `exponential_euler`) × seeds 0–4 | 25/25 | `inconclusive` (baseline linear floor) | All five 0/5 successes, `hit_rate=1.0`, all compiled/ran (no STOPPED); `rk4` identical to `linear` (L2 0); `exponential_euler` modestly higher mean latency (3.216 vs 2.754 ms) and largest mean weight L2 (0.1277), with no ~50% failure pattern in the reduced binary outcome |

**Scope and limitations (honest):** these are reduced-preset local results only (`n=200`, `20 s`, `dt=1e-4`, 5–10 seeds, ~33 tail pattern windows); they bound what the reduced preset can attribute and do **not** establish or refute full 2000-neuron / 450 s / 100-rep paper-scale behaviour. The clean-room input generator and metric definition differ from upstream (deviation log §1, §4), and the 2018 reference baseline could not be executed locally (blocked pinned environment/compiler; deviation log §5). No p-values are reported from 5–10 paired seeds. The ~17 s/~850-spike modified-Δt = 0 claim remains unverified because `find_t` is not implemented.

## 5. Reusable outputs and future directions

- **Code and tests:** `src/stdp_patterns/` (config, seeds, inputs, neuron, synapses RNN/NN/ATA, network, metrics, figures, runner) with pytest coverage; `experiments/configs/` pre-registered reduced/paper/E1–E3 configs; `scripts/reproduce/` and `docs/environment.md`.
- **Provenance:** tracked `results/reduced_baseline/` summaries/figures, `results/E1–E3/` manifests and summaries, `docs/deviation_log.md`, `docs/claim_ledger.md`, `docs/method_notes.md`, `docs/figure_map.md`, `docs/results_summary.md`.
- **Deferred routes with explicit reasons:** event-driven reference (CE-05), validated ANNarchy/NEST ports (CE-06), full dt×frequency×seed factorial (A6 #10/03b C2), EPSP jump sweep (CE-02), new-model extensions (03b C3–C8), and paper-scale 100-rep sweeps (cluster-scale) remain future work — see §3.2 and `research/05` §5.
