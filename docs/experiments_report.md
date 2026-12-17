# Pre-registered Extension Experiments (E1–E3) — Execution Report

**Date:** 2026-12-17 (Task B12, M4).
**Authoritative pre-registration:** vault `Research/STDP Replication/05 - Contribution Thesis and Experiment Plan.md` §3.1–3.5 (E1, E2, E3).
**Scope:** reduced-preset local execution only (`n_neurons=200`, `duration_s=20.0`, `dt_s=1e-4`); full paper-scale grids (`n_neurons=2000`, `duration_s=450.0`, 100 reps/condition) are cluster-scale and were **not** run. Conclusions are search-bounded to this reduced regime and do not claim paper-scale parity.

## Shared contract and execution

- All 16 condition configs live in `experiments/configs/E*.toml` and load through `stdp_patterns.config.load_config` / `validate_config`.
- Shared reduced preset (vault `05` §3.1), varied only at the manipulated field of each condition: `n_neurons=200`, `pattern_fraction=0.5`, `pattern_duration_ms=50.0`, `pattern_frequency=0.25` (E2 varies 0.25/0.50), `jitter_sd_ms=1.0`, `deletion_fraction=0.0`, `min_rate_hz=30.0`, `max_rate_hz=90.0`, `mean_rate_hz=64.0`, `dt_s=1e-4`, `duration_s=20.0`, `threshold=50.0`, `afterpotential_A=-150.0` (E1 varies `{0.0, -50.0, -100.0, -150.0, -200.0}`), `tau_m_ms=10.0`, `tau_s_ms=2.5`, `tau_syn_ms=2.5`, `epsp_mode="kernel"`, `jump_delta_u=1.2`, `integrator="linear"` (E3 varies five values), `w_initial=0.475`, `w_min=0.0`, `w_max=1.0`, `tau_plus_ms=16.8`, `tau_minus_ms=33.7`, `a_plus=0.03125`, `a_minus=0.0265625`, `rule="rnn"`, `tie_policy="pre_post"` (E2 varies three values).
- Evaluation window: final tail `min(duration_s/3, 150.0) = 6.667 s`; success iff `hit_rate > 0.98` AND `false_alarm_count == 0` AND `0 < mean_latency_ms < 10.0` (`stdp_patterns.metrics.evaluate_behavior`; `CL-METRICS-1`).
- Runner: `scripts/reproduce/run_experiment.py` (`ExperimentSpec` condition grids) writes a per-run config with the seed override, calls `stdp_patterns.runner.run_config_and_save` into `results/E<k>/<condition>/seed_<seed>/`, catches per-run errors/warnings with traceback + wall time, and aggregates `results/E<k>/summary.csv` + `results/E<k>/summary.json`. Each `summary.json` records per-seed rows (hit rate, false-alarm count, mean latency, output spikes, pattern/non-pattern weight means and separation, wall time, config hash, content hashes for inputs/outputs/weights, status/errors), per-condition aggregates, paired-input-hash checks, and the pre-registered verdict. `find_t` is not implemented in `metrics.py` and is not reported.
- Seeds: all pre-registered grids were run with **no fallback and no seed reduction** (recorded before execution in `docs/deviation_log.md` §9): E1 = 5 K2 levels × seeds `[0..9]` = 50 runs; E2 = 3 tie policies × 2 frequencies × seeds `[0..4]` = 30 runs; E3 = 5 integrators × seeds `[0..4]` = 25 runs; 105 runs total, reps = 1. `docs/deviation_log.md` §10 records a pre-rerun input-dedup fix (Brian2 shifted timebin compatibility) and that the aborted first launch's outputs were deleted and all 105 runs were rerun from scratch.
- Execution was parallelized only at the experiment level (three separate background processes writing separate `results/E1`, `results/E2`, `results/E3` directories, distinct per-process temp dirs), so per-run wall times below are under shared-CPU conditions.

### Verdict summary

| Experiment | Grid (reduced preset) | Runs completed | Verdict | Key continuous observation |
|---|---|---:|---|---|
| E1 | 5 K2 levels × 10 seeds | 50/50 ok | `inconclusive` (baseline floor) | K2=0/1/2 saturate at refractory ceiling (~6667 tail spikes, ~5010 false alarms) vs K2=3 (~950 spikes, 635 FA); K2=4 lowest output (594) and largest weight separation (0.122); 0 binary successes at all levels |
| E2 | 3 tie policies × 2 frequencies × 5 seeds | 30/30 ok | `inconclusive` (baseline floor) | At freq 0.50 `pre_post` ≈ `mean_ltp_ltd` (0/5 success each; latency 2.775 vs 2.777 ms; FA 419.4 both); at 0.25 `no_op` is distinct (sep 0.0344); all cells 0 success, hit_rate 1.0 |
| E3 | 5 integrators × 5 seeds | 25/25 ok | `inconclusive` (baseline floor) | All 5 integrators 0/5 successes, hit_rate 1.0; `rk4` bit-identical to `linear`; `exponential_euler` modest latency (+16.8% mean) and weight L2 0.128, no compile failures; no 50% failure pattern observed in reduced binary outcome |

See each section below for pre-registered criteria, per-condition aggregates, per-seed rows, paired differences, observed outcomes, verdict, and limitations. Every number is copied from `results/E<k>/summary.json` / `summary.csv` (generated from per-run `summary.json`/`manifest.json`/`final_weights.npy`/`inputs.npz`).

### E1

**Title:** Hyperpolarization (afterpotential) necessity — five K2 → `afterpotential_A` levels (vault `05` §3.3; `CL-AFTERPOT`).

**Hypothesis (H1):** H1: reducing/removing the afterpotential (K2 -> 0, A -> 0) degrades pattern-finding success/latency/false alarms/output rate vs baseline K2=3 (A=-3T), while K2=4 preserves or improves success/selectivity at lower output spike count (vault 05 §3.3).

**Pre-registered criterion:** H1 supported iff success count at K2=0 is lower than K2=3 by >=3/10 successful seeds (fallback 25-run preset: >=2/5) with paired-seed direction, AND >=1 secondary outcome degrades consistently across paired seeds with a traceable trend across K2; falsified if all K2 success counts differ from K2=3 by <=1 with no consistent paired secondary difference; capped at inconclusive on baseline floor/ceiling.

**Conditions, seeds, reps:** 5 K2 levels × 10 seeds `[0..9]` × 1 rep = **50 runs**, no fallback and no seed reduction (`docs/deviation_log.md` §9). Configs: `experiments/configs/E1_afterpotential_k20.toml` (`K2=0`, `A=0.0`), `E1_afterpotential_k21.toml` (`K2=1`, `A=-50.0`), `E1_afterpotential_k22.toml` (`K2=2`, `A=-100.0`), `E1_afterpotential_k23.toml` (`K2=3`, baseline `A=-150.0`), `E1_afterpotential_k24.toml` (`K2=4`, `A=-200.0`); all other fields are the shared reduced preset. Paired seeds share identical input spike trains across all five K2 levels (`paired_inputs.all_match=true`, 10 seed groups checked, 0 mismatches). All 50 runs completed `status=ok` (no `STOPPED — infeasible` conditions); total sweep wall time **789.6 s** (three experiment processes running concurrently).

**Per-condition aggregates** (`results/E1/summary.json`; wall time is the sum of per-run manifest `wall_time_s`):

| Condition | Config file | ok/n | Successes | Mean latency (ms) | Median latency (ms) | Mean hit rate | Mean false alarms | Mean output spikes | Mean w_pattern | Mean w_nonpattern | Weight separation | Wall time (s) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `k2_0` | `E1_afterpotential_k20.toml` | 10/10 | 0 | 0.436 | 0.350 | 1.0000 | 5009.70 | 6666.5 | 0.9993 | 0.9988 | 0.0005 | 131.0 |
| `k2_1` | `E1_afterpotential_k21.toml` | 10/10 | 0 | 0.436 | 0.350 | 1.0000 | 5009.70 | 6666.5 | 0.9993 | 0.9988 | 0.0005 | 162.7 |
| `k2_2` | `E1_afterpotential_k22.toml` | 10/10 | 0 | 0.436 | 0.350 | 1.0000 | 5009.70 | 6666.5 | 0.9993 | 0.9988 | 0.0005 | 168.7 |
| `k2_3` | `E1_afterpotential_k23.toml` | 10/10 | 0 | 2.927 | 3.014 | 1.0000 | 635.10 | 949.6 | 0.9908 | 0.9899 | 0.0014 | 147.7 |
| `k2_4` | `E1_afterpotential_k24.toml` | 10/10 | 0 | 4.517 | 4.449 | 1.0000 | 408.10 | 594.1 | 0.8926 | 0.7705 | 0.1221 | 163.1 |

**Per-seed rows** (`results/E1/summary.csv`; `w_pattern`/`w_nonpattern` are final-weight means over the 100 pattern vs 100 non-pattern afferents; weight separation = `|mean_w_pattern − mean_w_nonpattern|`):

| Condition | Seed | Status | Success | Hit rate | False alarms | Mean latency (ms) | Output spikes | w_pattern | w_nonpattern | Weight sep. | Wall time (s) |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `k2_0` | 0 | ok | F | 1.0000 | 5017 | 0.400 | 6667 | 0.9992 | 0.9992 | 0.0000 | 14.10 |
| `k2_0` | 1 | ok | F | 1.0000 | 4956 | 0.029 | 6666 | 0.9995 | 0.9984 | 0.0011 | 12.96 |
| `k2_0` | 2 | ok | F | 1.0000 | 4967 | 0.700 | 6667 | 1.0000 | 0.9997 | 0.0003 | 13.84 |
| `k2_0` | 3 | ok | F | 1.0000 | 5116 | 0.200 | 6666 | 0.9990 | 0.9982 | 0.0008 | 13.25 |
| `k2_0` | 4 | ok | F | 1.0000 | 5067 | 0.900 | 6667 | 1.0000 | 1.0000 | 0.0000 | 13.46 |
| `k2_0` | 5 | ok | F | 1.0000 | 4766 | 0.100 | 6666 | 0.9987 | 0.9974 | 0.0013 | 12.86 |
| `k2_0` | 6 | ok | F | 1.0000 | 5067 | 0.800 | 6667 | 1.0000 | 0.9995 | 0.0005 | 12.76 |
| `k2_0` | 7 | ok | F | 1.0000 | 5116 | 0.300 | 6666 | 0.9984 | 0.9984 | 0.0000 | 12.51 |
| `k2_0` | 8 | ok | F | 1.0000 | 4908 | 0.029 | 6666 | 0.9982 | 0.9969 | 0.0013 | 12.60 |
| `k2_0` | 9 | ok | F | 1.0000 | 5117 | 0.900 | 6667 | 1.0000 | 1.0000 | 0.0000 | 12.68 |
| `k2_1` | 0 | ok | F | 1.0000 | 5017 | 0.400 | 6667 | 0.9992 | 0.9992 | 0.0000 | 27.18 |
| `k2_1` | 1 | ok | F | 1.0000 | 4956 | 0.029 | 6666 | 0.9995 | 0.9984 | 0.0011 | 24.31 |
| `k2_1` | 2 | ok | F | 1.0000 | 4967 | 0.700 | 6667 | 1.0000 | 0.9997 | 0.0003 | 13.69 |
| `k2_1` | 3 | ok | F | 1.0000 | 5116 | 0.200 | 6666 | 0.9990 | 0.9982 | 0.0008 | 12.61 |
| `k2_1` | 4 | ok | F | 1.0000 | 5067 | 0.900 | 6667 | 1.0000 | 1.0000 | 0.0000 | 12.68 |
| `k2_1` | 5 | ok | F | 1.0000 | 4766 | 0.100 | 6666 | 0.9987 | 0.9974 | 0.0013 | 12.94 |
| `k2_1` | 6 | ok | F | 1.0000 | 5067 | 0.800 | 6667 | 1.0000 | 0.9995 | 0.0005 | 14.66 |
| `k2_1` | 7 | ok | F | 1.0000 | 5116 | 0.300 | 6666 | 0.9984 | 0.9984 | 0.0000 | 12.80 |
| `k2_1` | 8 | ok | F | 1.0000 | 4908 | 0.029 | 6666 | 0.9982 | 0.9969 | 0.0013 | 13.98 |
| `k2_1` | 9 | ok | F | 1.0000 | 5117 | 0.900 | 6667 | 1.0000 | 1.0000 | 0.0000 | 17.81 |
| `k2_2` | 0 | ok | F | 1.0000 | 5017 | 0.400 | 6667 | 0.9992 | 0.9992 | 0.0000 | 28.49 |
| `k2_2` | 1 | ok | F | 1.0000 | 4956 | 0.029 | 6666 | 0.9995 | 0.9984 | 0.0011 | 26.77 |
| `k2_2` | 2 | ok | F | 1.0000 | 4967 | 0.700 | 6667 | 1.0000 | 0.9997 | 0.0003 | 13.98 |
| `k2_2` | 3 | ok | F | 1.0000 | 5116 | 0.200 | 6666 | 0.9990 | 0.9982 | 0.0008 | 14.23 |
| `k2_2` | 4 | ok | F | 1.0000 | 5067 | 0.900 | 6667 | 1.0000 | 1.0000 | 0.0000 | 13.72 |
| `k2_2` | 5 | ok | F | 1.0000 | 4766 | 0.100 | 6666 | 0.9987 | 0.9974 | 0.0013 | 13.72 |
| `k2_2` | 6 | ok | F | 1.0000 | 5067 | 0.800 | 6667 | 1.0000 | 0.9995 | 0.0005 | 13.44 |
| `k2_2` | 7 | ok | F | 1.0000 | 5116 | 0.300 | 6666 | 0.9984 | 0.9984 | 0.0000 | 14.14 |
| `k2_2` | 8 | ok | F | 1.0000 | 4908 | 0.029 | 6666 | 0.9982 | 0.9969 | 0.0013 | 15.19 |
| `k2_2` | 9 | ok | F | 1.0000 | 5117 | 0.900 | 6667 | 1.0000 | 1.0000 | 0.0000 | 15.02 |
| `k2_3` | 0 | ok | F | 1.0000 | 632 | 3.012 | 961 | 0.9914 | 0.9922 | 0.0008 | 15.85 |
| `k2_3` | 1 | ok | F | 1.0000 | 630 | 2.571 | 939 | 0.9972 | 0.9971 | 0.0001 | 15.31 |
| `k2_3` | 2 | ok | F | 1.0000 | 629 | 3.112 | 948 | 0.9891 | 0.9858 | 0.0033 | 15.14 |
| `k2_3` | 3 | ok | F | 1.0000 | 650 | 2.603 | 941 | 0.9915 | 0.9890 | 0.0025 | 14.92 |
| `k2_3` | 4 | ok | F | 1.0000 | 641 | 2.472 | 950 | 0.9871 | 0.9855 | 0.0016 | 15.06 |
| `k2_3` | 5 | ok | F | 1.0000 | 610 | 3.271 | 968 | 0.9899 | 0.9906 | 0.0007 | 14.98 |
| `k2_3` | 6 | ok | F | 1.0000 | 636 | 2.719 | 962 | 0.9876 | 0.9867 | 0.0008 | 14.81 |
| `k2_3` | 7 | ok | F | 1.0000 | 651 | 3.016 | 938 | 0.9881 | 0.9851 | 0.0030 | 13.76 |
| `k2_3` | 8 | ok | F | 1.0000 | 625 | 3.066 | 954 | 0.9911 | 0.9912 | 0.0002 | 13.24 |
| `k2_3` | 9 | ok | F | 1.0000 | 647 | 3.429 | 935 | 0.9948 | 0.9953 | 0.0005 | 14.62 |
| `k2_4` | 0 | ok | F | 1.0000 | 427 | 4.027 | 624 | 0.9353 | 0.8490 | 0.0863 | 26.23 |
| `k2_4` | 1 | ok | F | 1.0000 | 417 | 3.606 | 613 | 0.9389 | 0.8312 | 0.1076 | 26.10 |
| `k2_4` | 2 | ok | F | 1.0000 | 440 | 4.429 | 640 | 0.9629 | 0.8898 | 0.0731 | 14.31 |
| `k2_4` | 3 | ok | F | 1.0000 | 369 | 5.000 | 528 | 0.8326 | 0.6261 | 0.2065 | 14.13 |
| `k2_4` | 4 | ok | F | 1.0000 | 350 | 5.300 | 506 | 0.7589 | 0.6021 | 0.1569 | 13.98 |
| `k2_4` | 5 | ok | F | 1.0000 | 306 | 5.824 | 477 | 0.7076 | 0.4715 | 0.2361 | 14.06 |
| `k2_4` | 6 | ok | F | 1.0000 | 481 | 3.319 | 701 | 0.9817 | 0.9554 | 0.0263 | 14.42 |
| `k2_4` | 7 | ok | F | 1.0000 | 411 | 4.765 | 581 | 0.8830 | 0.7391 | 0.1439 | 14.21 |
| `k2_4` | 8 | ok | F | 1.0000 | 416 | 4.437 | 618 | 0.9530 | 0.8287 | 0.1243 | 15.25 |
| `k2_4` | 9 | ok | F | 1.0000 | 464 | 4.461 | 653 | 0.9725 | 0.9125 | 0.0600 | 10.37 |

**Paired differences and trend across K2:**

- Success counts (`k2_0..k2_4`): `[0, 0, 0, 0, 0]`; baseline K2=3 = 0/10; K2=0 vs K2=3 paired success: 0 degraded / 0 improved / 10 tied; difference 0 (pre-registered supported threshold ≥3).
- Aggregate continuous outcomes by K2 (`k2_0 -> k2_4`): mean latency `0.436, 0.436, 0.436, 2.927, 4.517` ms; mean false alarms `5009.7, 5009.7, 5009.7, 635.1, 408.1`; mean output spikes `6666.5, 6666.5, 6666.5, 949.6, 594.1`; mean weight separation `0.0005, 0.0005, 0.0005, 0.0014, 0.1221`.
- Paired K2=0 vs K2=3 per-seed directions (n=10 pairs, from `summary.json` `verdict.details.secondary_k2_0_vs_k2_3`): false alarms **higher in 10/10** (mean 5009.7 vs 635.1); output spikes **higher in 10/10** (mean 6666.5 vs 949.6); weight separation lower in 7/10 and higher in 3/10 (mean 0.00053 vs 0.00135); latency **lower in 10/10** (mean 0.436 vs 2.927 ms — opposite to the "increased latency" degradation direction); success tied 10/10.
- K2=0, 1 and 2 produce identical per-seed summaries: tail output spikes are at the 1 ms-refractory ceiling (6666–6667 spikes in the 6.667 s evaluation tail), `hit_rate=1.0`, ~5000 false alarms, and near-zero weight separation. K2=3 is intermediate (949.6 output spikes, 635.1 false alarms, latency 2.927 ms); K2=4 has fewer output spikes (594.1), fewer false alarms (408.1), and the largest weight separation (0.1221), with higher latency (4.517 ms).
- Trend flags recorded in `summary.json`: mean false alarms non-increasing across K2 = `true`; mean weight separation non-decreasing = `true`; mean latency non-increasing across K2 = `false`; success counts are all 0 (trivially non-decreasing).

**Observed result:** All 50 runs `ok`, `hit_rate=1.0` in every run, but **0 binary successes at every K2 level** because every run has false alarms (306–5117 per tail) under the strict `false_alarm_count == 0` success rule. Continuous outcomes show the hypothesized degradation at K2=0 relative to baseline K2=3 in false alarms (10/10 paired seeds higher) and output spikes (10/10 higher), with a traceable aggregate ordering in false alarms and output spikes across K2, while mean latency moves in the opposite direction because K2≤2 output firing saturates at the refractory ceiling; weight separation at K2=0 vs K2=3 is mixed (lower in 7/10 seeds, higher in 3/10) and all K2≤3 weights remain near saturation (mean ~0.99; separation ≤0.0033). K2=4 shows the opposite output-rate/selectivity trade-off (lower output rate, higher weight separation). Binary success cannot discriminate levels because the baseline calibration is at floor.

**Verdict:** **`inconclusive`** — baseline K2=3 calibration at floor (0 successful seeds); shared §3.1 calibration caveat caps verdict at inconclusive with continuous outcomes reported. Continuous outcomes are reported above; no support claim is made.

**Deviations and limitations:** No fallback (`n=100`/10 s) and no seed reduction were used (50/50 pre-registered runs executed). Pre-rerun input-dedup fix (`docs/deviation_log.md` §10) and parallel experiment-level execution are the only deviations/process notes; no config or criterion changed after seeing results. Limitations: reduced preset (`n=200`, `20 s`, `dt=1e-4`, only ~33 tail pattern windows), strict zero-false-alarm criterion, K2=0/1/2 at firing ceiling, near-saturated weights at K2≤3, no paper-scale (`n=2000`, `450 s`, 100 reps) runs.

**Traces:** `results/E1/summary.json`, `results/E1/summary.csv`, and per-run artifacts `results/E1/<condition>/seed_<seed>/{config.toml,manifest.json,summary.json,run_status.json,output_spikes.npy,final_weights.npy,inputs.npz}` (e.g. `results/E1/k2_0/seed_0/manifest.json`); all 50 manifests record `git_sha=f04f449ff6ae0e53e7943060e44044b76ab18fed` and per-run `config_hash` (also in `summary.csv`).

### E2

**Title:** Δt = 0 tie policy × pattern presentation frequency at `dt_s = 1e-4` (vault `05` §3.4; `CL-TIE-0`, `CL-FIG5A`).

**Hypothesis (H2):** H2: at dt=1e-4 the Delta-t=0 tie policy affects learning and the degraded pattern_frequency=0.5 regime: mean_ltp_ltd (0.5*(a_plus+a_minus)) improves success and/or latency vs pre_post at frequency 0.5; pre_post at 0.5 is worse than at 0.25; no_op is distinct/intermediate (vault 05 §3.4).

**Pre-registered criterion:** H2 supported iff at frequency 0.5 mean_ltp_ltd beats pre_post by >=2 successful seeds (of 5) OR >=20% lower mean_latency_ms with equal/higher success and no false-alarm increase, AND pre_post at 0.5 is worse than at 0.25 (>=2 fewer successes or >=20% higher latency with no fewer successes); falsified if policies are indistinguishable at both frequencies or pre_post equals/beats mean_ltp_ltd at 0.5; capped at inconclusive on baseline floor/ceiling.

**Conditions, seeds, reps:** 3 tie policies × 2 frequencies × 5 seeds `[0..4]` × 1 rep = **30 runs**, no fallback and no seed reduction (`docs/deviation_log.md` §9). Configs: `experiments/configs/E2_tie_{pre_post,mean_ltp_ltd,no_op}_freq_{0.25,0.50}.toml` (all other fields shared reduced preset; `mean_ltp_ltd` uses `0.5*(a_plus+a_minus)=0.02890625`). Paired seeds share identical input spike trains across the three tie policies within each frequency (`paired_inputs.all_match=true`; 10 frequency+seed groups checked, 0 mismatches); frequency 0.25 (rejection-sampled non-adjacent slots) and 0.50 (strictly alternating `[0,1]` slots) use different generated schedules and are not CRN-paired across frequencies, as pre-registered. All 30 runs completed `status=ok`; total sweep wall time **414.6 s**.

**Per-condition aggregates** (`results/E2/summary.json`; wall time is the sum of per-run manifest `wall_time_s`):

| Condition | Config file | ok/n | Successes | Mean latency (ms) | Median latency (ms) | Mean hit rate | Mean false alarms | Mean output spikes | Mean w_pattern | Mean w_nonpattern | Weight separation | Wall time (s) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `tie_pre_post_freq_0.25` | `E2_tie_pre_post_freq_0.25.toml` | 5/5 | 0 | 2.754 | 2.603 | 1.0000 | 636.40 | 947.8 | 0.9912 | 0.9899 | 0.0017 | 66.7 |
| `tie_mean_ltp_ltd_freq_0.25` | `E2_tie_mean_ltp_ltd_freq_0.25.toml` | 5/5 | 0 | 2.806 | 2.603 | 1.0000 | 637.40 | 948.0 | 0.9912 | 0.9899 | 0.0017 | 63.1 |
| `tie_no_op_freq_0.25` | `E2_tie_no_op_freq_0.25.toml` | 5/5 | 0 | 3.414 | 3.429 | 1.0000 | 568.80 | 836.4 | 0.9698 | 0.9354 | 0.0344 | 64.5 |
| `tie_pre_post_freq_0.50` | `E2_tie_pre_post_freq_0.50.toml` | 5/5 | 0 | 2.775 | 2.843 | 1.0000 | 419.40 | 1056.8 | 0.9935 | 0.9943 | 0.0009 | 65.3 |
| `tie_mean_ltp_ltd_freq_0.50` | `E2_tie_mean_ltp_ltd_freq_0.50.toml` | 5/5 | 0 | 2.777 | 2.843 | 1.0000 | 419.40 | 1056.8 | 0.9935 | 0.9943 | 0.0009 | 73.0 |
| `tie_no_op_freq_0.50` | `E2_tie_no_op_freq_0.50.toml` | 5/5 | 0 | 3.062 | 3.049 | 1.0000 | 420.20 | 1048.4 | 0.9857 | 0.9884 | 0.0032 | 69.9 |

**Per-seed rows** (`results/E2/summary.csv`; weight separation = `|mean_w_pattern − mean_w_nonpattern|` over 100 pattern vs 100 non-pattern afferents):

| Condition | Seed | Status | Success | Hit rate | False alarms | Mean latency (ms) | Output spikes | w_pattern | w_nonpattern | Weight sep. | Wall time (s) |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `tie_pre_post_freq_0.25` | 0 | ok | F | 1.0000 | 632 | 3.012 | 961 | 0.9914 | 0.9922 | 0.0008 | 14.03 |
| `tie_pre_post_freq_0.25` | 1 | ok | F | 1.0000 | 630 | 2.571 | 939 | 0.9972 | 0.9971 | 0.0001 | 12.86 |
| `tie_pre_post_freq_0.25` | 2 | ok | F | 1.0000 | 629 | 3.112 | 948 | 0.9891 | 0.9858 | 0.0033 | 13.77 |
| `tie_pre_post_freq_0.25` | 3 | ok | F | 1.0000 | 650 | 2.603 | 941 | 0.9915 | 0.9890 | 0.0025 | 13.15 |
| `tie_pre_post_freq_0.25` | 4 | ok | F | 1.0000 | 641 | 2.472 | 950 | 0.9871 | 0.9855 | 0.0016 | 12.91 |
| `tie_mean_ltp_ltd_freq_0.25` | 0 | ok | F | 1.0000 | 633 | 3.094 | 960 | 0.9913 | 0.9922 | 0.0009 | 12.95 |
| `tie_mean_ltp_ltd_freq_0.25` | 1 | ok | F | 1.0000 | 630 | 2.565 | 939 | 0.9972 | 0.9971 | 0.0001 | 12.40 |
| `tie_mean_ltp_ltd_freq_0.25` | 2 | ok | F | 1.0000 | 633 | 3.297 | 950 | 0.9890 | 0.9857 | 0.0033 | 12.60 |
| `tie_mean_ltp_ltd_freq_0.25` | 3 | ok | F | 1.0000 | 650 | 2.603 | 941 | 0.9915 | 0.9890 | 0.0024 | 12.63 |
| `tie_mean_ltp_ltd_freq_0.25` | 4 | ok | F | 1.0000 | 641 | 2.472 | 950 | 0.9870 | 0.9854 | 0.0016 | 12.48 |
| `tie_no_op_freq_0.25` | 0 | ok | F | 1.0000 | 599 | 3.594 | 888 | 0.9810 | 0.9672 | 0.0138 | 12.15 |
| `tie_no_op_freq_0.25` | 1 | ok | F | 1.0000 | 565 | 3.429 | 840 | 0.9769 | 0.9393 | 0.0376 | 13.49 |
| `tie_no_op_freq_0.25` | 2 | ok | F | 1.0000 | 566 | 3.353 | 844 | 0.9690 | 0.9435 | 0.0255 | 12.04 |
| `tie_no_op_freq_0.25` | 3 | ok | F | 1.0000 | 572 | 3.148 | 827 | 0.9733 | 0.9353 | 0.0380 | 13.25 |
| `tie_no_op_freq_0.25` | 4 | ok | F | 1.0000 | 542 | 3.544 | 783 | 0.9489 | 0.8918 | 0.0571 | 13.59 |
| `tie_pre_post_freq_0.50` | 0 | ok | F | 1.0000 | 414 | 2.672 | 1094 | 0.9945 | 0.9963 | 0.0018 | 12.63 |
| `tie_pre_post_freq_0.50` | 1 | ok | F | 1.0000 | 424 | 2.843 | 1025 | 0.9936 | 0.9946 | 0.0010 | 12.55 |
| `tie_pre_post_freq_0.50` | 2 | ok | F | 1.0000 | 424 | 3.034 | 1038 | 0.9942 | 0.9940 | 0.0002 | 12.93 |
| `tie_pre_post_freq_0.50` | 3 | ok | F | 1.0000 | 415 | 2.436 | 1066 | 0.9882 | 0.9897 | 0.0015 | 14.41 |
| `tie_pre_post_freq_0.50` | 4 | ok | F | 1.0000 | 420 | 2.890 | 1061 | 0.9971 | 0.9972 | 0.0000 | 12.78 |
| `tie_mean_ltp_ltd_freq_0.50` | 0 | ok | F | 1.0000 | 414 | 2.673 | 1094 | 0.9945 | 0.9963 | 0.0018 | 13.80 |
| `tie_mean_ltp_ltd_freq_0.50` | 1 | ok | F | 1.0000 | 424 | 2.843 | 1025 | 0.9936 | 0.9945 | 0.0009 | 17.51 |
| `tie_mean_ltp_ltd_freq_0.50` | 2 | ok | F | 1.0000 | 424 | 3.040 | 1038 | 0.9942 | 0.9940 | 0.0002 | 16.22 |
| `tie_mean_ltp_ltd_freq_0.50` | 3 | ok | F | 1.0000 | 415 | 2.437 | 1066 | 0.9882 | 0.9897 | 0.0015 | 12.75 |
| `tie_mean_ltp_ltd_freq_0.50` | 4 | ok | F | 1.0000 | 420 | 2.890 | 1061 | 0.9971 | 0.9972 | 0.0001 | 12.72 |
| `tie_no_op_freq_0.50` | 0 | ok | F | 1.0000 | 422 | 3.260 | 1092 | 0.9864 | 0.9912 | 0.0047 | 15.69 |
| `tie_no_op_freq_0.50` | 1 | ok | F | 1.0000 | 420 | 3.164 | 1018 | 0.9855 | 0.9883 | 0.0028 | 13.13 |
| `tie_no_op_freq_0.50` | 2 | ok | F | 1.0000 | 422 | 3.039 | 1020 | 0.9775 | 0.9835 | 0.0059 | 14.17 |
| `tie_no_op_freq_0.50` | 3 | ok | F | 1.0000 | 420 | 3.049 | 1064 | 0.9865 | 0.9878 | 0.0012 | 13.49 |
| `tie_no_op_freq_0.50` | 4 | ok | F | 1.0000 | 417 | 2.799 | 1048 | 0.9927 | 0.9914 | 0.0013 | 13.45 |

**Paired differences and contrasts:**

- **Primary contrast at frequency 0.50** (`mean_ltp_ltd` vs `pre_post`): success count 0 vs 0 (gain 0, threshold +2); mean latency 2.7767 vs 2.7749 ms (mean paired difference +0.0018 ms, not ≥20% lower); mean false alarms 419.4 vs 419.4; mean output spikes 1056.8 vs 1056.8; mean weight separation 0.00090 vs 0.00090. Per-seed paired directions `pre_post` vs `mean_ltp_ltd` at 0.50 (`verdict.details.indistinguishable.0.50`): latency `pre_post` higher in 0/5, lower in 3/5, tied in 2/5 (not consistent); weight separation higher in 3/5, lower in 2/5, tied 0/5 (not consistent). **Primary contrast not met** (`primary_contrast_met=False`).
- **Secondary degradation check** (`pre_post` at 0.50 vs 0.25): success 0 vs 0 (not ≥2 fewer at 0.50); mean latency 2.7749 vs 2.7539 ms (+0.76%, not ≥20% higher); mean false alarms 419.4 vs 636.4; mean output spikes 1056.8 vs 947.8; mean weight separation 0.00090 vs 0.00166. **Secondary check not met** (`False`).
- **Policy distinguishability:** at frequency 0.50 success counts `[0, 0, 0]` (spread 0, within ±1 = `True`) and no consistent paired latency/weight-separation difference (`no_consistent_paired_difference=True`) → **indistinguishable** (`True`). At frequency 0.25 success counts `[0, 0, 0]` (spread 0) and `no_op` differs consistently from both `pre_post` and `mean_ltp_ltd` (latency higher in 5/5 paired seeds; weight separation higher in 5/5 paired seeds; means: `no_op` latency 3.414 ms, FA 568.8, output spikes 836.4, weight separation 0.0344), whereas `pre_post` vs `mean_ltp_ltd` at 0.25 are close (latency 2.754 vs 2.806 ms; FA 636.4 vs 637.4; output spikes 947.8 vs 948.0; weight separation 0.00166 vs 0.00168) with mixed paired directions -> not indistinguishable at 0.25.
- `pre_post_equal_or_better_than_mean_ltp_ltd_at_0.5 = True`: at 0.50 `pre_post` equals/beats `mean_ltp_ltd` on success (both 0) and latency (difference +0.06% in the opposite direction), with identical false alarms and nearly identical weights.

**Observed result:** All 30 runs `ok` with `hit_rate=1.0`, but **0 binary successes in every cell** (all runs have 414–650 false alarms in the evaluation tail). At frequency 0.50, `pre_post` and `mean_ltp_ltd` are practically identical on every outcome (success 0/5 each; mean latency 2.775 vs 2.777 ms; FA 419.4 vs 419.4; output spikes 1056.8 vs 1056.8; weight separation 0.00090 vs 0.00090); `no_op` at 0.50 is slightly slower (3.062 ms) with similar FA (420.2) and slightly higher separation (0.00319). At frequency 0.25, `pre_post` and `mean_ltp_ltd` are similarly close, while `no_op` shows lower output rate/false alarms and a larger weight separation (0.0344 vs 0.0017). `pre_post` at 0.50 is not degraded relative to 0.25 on the pre-registered binary/latency contrast (latency only +0.76%; fewer false alarms at 0.50 but more output spikes and lower weight separation). `find_t` is not available in the current metrics module, so the unarchived ~17 s / ~850-spike claim remains unverified.

**Verdict:** **`inconclusive`** — baseline calibration at floor: 0 successful seeds in all frequency-0.25 cells; shared §3.1 calibration caveat caps verdict at inconclusive with continuous outcomes reported. The pre-registered falsification indicators (at 0.50 the three policies are indistinguishable and `pre_post` equals/beats `mean_ltp_ltd`) are present in the continuous data, but the explicit floor caveat caps the verdict at `inconclusive`; no redefinition of success or support claim is made.

**Deviations and limitations:** No fallback/seed reduction (30/30 pre-registered runs executed); pre-rerun input-dedup fix (`docs/deviation_log.md` §10) and parallel experiment-level execution only. Limitations: frequency 0.50 uses the upstream strictly alternating `[0,1]` 50 ms slot schedule while 0.25 uses rejection-sampled non-adjacent slots, so E2 identifies tie-policy sensitivity under those schedules rather than a pure schedule-controlled frequency effect (no random-schedule-at-0.5 control is in scope); frequencies are not CRN-paired; reduced preset (`n=200`, `20 s`, `dt=1e-4`); strict zero-false-alarm success rule; near-saturated weights except `no_op` at 0.25; `find_t` unavailable; paper-scale frequency sweep and 100 reps not run.

**Traces:** `results/E2/summary.json`, `results/E2/summary.csv`, and per-run artifacts `results/E2/<condition>/seed_<seed>/{config.toml,manifest.json,summary.json,run_status.json,output_spikes.npy,final_weights.npy,inputs.npz}`; all 30 manifests record `git_sha=f04f449ff6ae0e53e7943060e44044b76ab18fed` and per-run `config_hash` (also in `summary.csv`).

### E3

**Title:** Integration-method sensitivity — five ODE integrators at `dt_s = 1e-4` (vault `05` §3.5; `CL-INTEGRATOR-1`).

**Hypothesis (H3):** H3: linear, euler, rk2 and rk4 agree on pattern-learning outcomes (success within +/-1 seed of linear, similar latency/hit/false-alarm/weights), while exponential_euler shows markedly lower success (>=2 fewer successful seeds of 5 than linear) (vault 05 §3.5).

**Pre-registered criterion:** H3 supported iff exponential_euler has >=2 fewer successful seeds than linear (of 5) while euler, rk2 and rk4 are each within +/-1 successful seed of linear with overlapping latency/false-alarm ranges; not supported if all five are within +/-1 of linear with no consistent latency/weight difference; any integrator that fails compile/run is STOPPED — infeasible; capped at inconclusive on baseline floor/ceiling.

**Conditions, seeds, reps:** 5 integrators (`linear`, `euler`, `rk2`, `rk4`, `exponential_euler`) × 5 seeds `[0..4]` × 1 rep = **25 runs**, no fallback and no seed reduction (`docs/deviation_log.md` §9). Configs: `experiments/configs/E3_integrator_{linear,euler,rk2,rk4,exponential_euler}.toml` (all other fields shared reduced preset). Paired seeds share identical input spike trains across all five integrators (`paired_inputs.all_match=true`, 5 seed groups checked, 0 mismatches). All 25 runs completed `status=ok`; all five integrators compiled and ran, **no `STOPPED — infeasible` conditions**; total sweep wall time **432.1 s**.

**Per-condition aggregates** (`results/E3/summary.json`; wall time is the sum of per-run manifest `wall_time_s`; L2/cosine compare final 200-weight vectors to `linear` for the same seed):

| Condition | Config file | ok/n | Successes | Mean latency (ms) | Median latency (ms) | Mean hit rate | Mean false alarms | Mean output spikes | Mean w_pattern | Mean w_nonpattern | Weight separation | Wall time (s) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `integrator_linear` | `E3_integrator_linear.toml` | 5/5 | 0 | 2.754 | 2.603 | 1.0000 | 636.40 | 947.8 | 0.9912 | 0.9899 | 0.0017 | 66.9 |
| `integrator_euler` | `E3_integrator_euler.toml` | 5/5 | 0 | 2.919 | 2.955 | 1.0000 | 638.20 | 931.6 | 0.9907 | 0.9908 | 0.0013 | 75.9 |
| `integrator_rk2` | `E3_integrator_rk2.toml` | 5/5 | 0 | 2.846 | 2.900 | 1.0000 | 637.60 | 948.4 | 0.9896 | 0.9880 | 0.0020 | 87.9 |
| `integrator_rk4` | `E3_integrator_rk4.toml` | 5/5 | 0 | 2.754 | 2.603 | 1.0000 | 636.40 | 947.8 | 0.9912 | 0.9899 | 0.0017 | 98.7 |
| `integrator_exponential_euler` | `E3_integrator_exponential_euler.toml` | 5/5 | 0 | 3.216 | 2.965 | 1.0000 | 637.80 | 929.6 | 0.9913 | 0.9914 | 0.0013 | 94.3 |

**Per-seed rows** (`results/E3/summary.csv`; includes per-seed final-weight L2 distance and cosine similarity to `linear` for the same seed):

| Condition | Seed | Status | Success | Hit rate | False alarms | Mean latency (ms) | Output spikes | w_pattern | w_nonpattern | Weight sep. | L2 to linear | Cosine to linear | Wall time (s) |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `integrator_linear` | 0 | ok | F | 1.0000 | 632 | 3.012 | 961 | 0.9914 | 0.9922 | 0.0008 | 0.0000 | 1.0000 | 14.27 |
| `integrator_linear` | 1 | ok | F | 1.0000 | 630 | 2.571 | 939 | 0.9972 | 0.9971 | 0.0001 | 0.0000 | 1.0000 | 12.89 |
| `integrator_linear` | 2 | ok | F | 1.0000 | 629 | 3.112 | 948 | 0.9891 | 0.9858 | 0.0033 | 0.0000 | 1.0000 | 13.72 |
| `integrator_linear` | 3 | ok | F | 1.0000 | 650 | 2.603 | 941 | 0.9915 | 0.9890 | 0.0025 | 0.0000 | 1.0000 | 13.14 |
| `integrator_linear` | 4 | ok | F | 1.0000 | 641 | 2.472 | 950 | 0.9871 | 0.9855 | 0.0016 | 0.0000 | 1.0000 | 12.90 |
| `integrator_euler` | 0 | ok | F | 1.0000 | 634 | 3.055 | 937 | 0.9884 | 0.9919 | 0.0035 | 0.1081 | 1.0000 | 13.01 |
| `integrator_euler` | 1 | ok | F | 1.0000 | 628 | 2.562 | 927 | 0.9968 | 0.9962 | 0.0005 | 0.0774 | 1.0000 | 25.75 |
| `integrator_euler` | 2 | ok | F | 1.0000 | 635 | 3.294 | 932 | 0.9910 | 0.9908 | 0.0002 | 0.1873 | 0.9999 | 12.52 |
| `integrator_euler` | 3 | ok | F | 1.0000 | 651 | 2.955 | 931 | 0.9899 | 0.9893 | 0.0006 | 0.1081 | 1.0000 | 12.49 |
| `integrator_euler` | 4 | ok | F | 1.0000 | 643 | 2.731 | 931 | 0.9872 | 0.9858 | 0.0014 | 0.0479 | 1.0000 | 12.10 |
| `integrator_rk2` | 0 | ok | F | 1.0000 | 633 | 3.045 | 961 | 0.9914 | 0.9922 | 0.0008 | 0.0000 | 1.0000 | 24.31 |
| `integrator_rk2` | 1 | ok | F | 1.0000 | 629 | 2.565 | 938 | 0.9891 | 0.9874 | 0.0017 | 0.2066 | 0.9999 | 25.42 |
| `integrator_rk2` | 2 | ok | F | 1.0000 | 632 | 2.968 | 949 | 0.9891 | 0.9857 | 0.0033 | 0.0004 | 1.0000 | 12.73 |
| `integrator_rk2` | 3 | ok | F | 1.0000 | 653 | 2.900 | 942 | 0.9915 | 0.9890 | 0.0025 | 0.0000 | 1.0000 | 12.58 |
| `integrator_rk2` | 4 | ok | F | 1.0000 | 641 | 2.753 | 952 | 0.9871 | 0.9855 | 0.0016 | 0.0000 | 1.0000 | 12.91 |
| `integrator_rk4` | 0 | ok | F | 1.0000 | 632 | 3.012 | 961 | 0.9914 | 0.9922 | 0.0008 | 0.0000 | 1.0000 | 26.69 |
| `integrator_rk4` | 1 | ok | F | 1.0000 | 630 | 2.571 | 939 | 0.9972 | 0.9971 | 0.0001 | 0.0000 | 1.0000 | 28.43 |
| `integrator_rk4` | 2 | ok | F | 1.0000 | 629 | 3.112 | 948 | 0.9891 | 0.9858 | 0.0033 | 0.0000 | 1.0000 | 17.39 |
| `integrator_rk4` | 3 | ok | F | 1.0000 | 650 | 2.603 | 941 | 0.9915 | 0.9890 | 0.0025 | 0.0000 | 1.0000 | 13.71 |
| `integrator_rk4` | 4 | ok | F | 1.0000 | 641 | 2.472 | 950 | 0.9871 | 0.9855 | 0.0016 | 0.0000 | 1.0000 | 12.53 |
| `integrator_exponential_euler` | 0 | ok | F | 1.0000 | 632 | 2.794 | 937 | 0.9882 | 0.9916 | 0.0035 | 0.1123 | 1.0000 | 28.60 |
| `integrator_exponential_euler` | 1 | ok | F | 1.0000 | 629 | 2.950 | 924 | 0.9968 | 0.9968 | 0.0000 | 0.0432 | 1.0000 | 25.37 |
| `integrator_exponential_euler` | 2 | ok | F | 1.0000 | 635 | 3.641 | 933 | 0.9895 | 0.9891 | 0.0003 | 0.1511 | 0.9999 | 13.60 |
| `integrator_exponential_euler` | 3 | ok | F | 1.0000 | 650 | 2.965 | 925 | 0.9895 | 0.9889 | 0.0006 | 0.1063 | 1.0000 | 13.41 |
| `integrator_exponential_euler` | 4 | ok | F | 1.0000 | 643 | 3.728 | 929 | 0.9927 | 0.9905 | 0.0022 | 0.2254 | 0.9999 | 13.35 |

**Paired differences vs `linear`:**

- Success counts all 0/5 (`linear` 0, `euler` 0, `rk2` 0, `rk4` 0, `exponential_euler` 0); `exponential_euler` drop = 0 (supported criterion requires ≥2); `all_within_1_of_linear=True`; `others_ok=True` (for `euler`, `rk2`, `rk4`: success within ±1, latency ranges overlap `linear`, false-alarm ranges overlap `linear`).
- Mean outcomes (`linear` → `euler` / `rk2` / `rk4` / `exponential_euler`): latency 2.754 → 2.919 / 2.846 / 2.754 / 3.216 ms; false alarms 636.4 → 638.2 / 637.6 / 636.4 / 637.8; output spikes 947.8 → 931.6 / 948.4 / 947.8 / 929.6; weight separation 0.00166 → 0.00126 / 0.00197 / 0.00166 / 0.00132.
- Weight-vector divergence from `linear` (mean L2 / cosine; per-seed L2 range): `linear` 0 / 1.0 (identical, L2 range 0.0000–0.0000); `rk4` 0.0000 / 1.000000 (all seeds identical to `linear`, L2 range 0.0000–0.0000); `rk2` 0.0414 / 0.999986 (L2 range 0.0000–0.2066); `euler` 0.1058 / 0.999968 (L2 range 0.0479–0.1873); `exponential_euler` 0.1277 / 0.999953 (L2 range 0.0432–0.2254).
- Paired per-seed latency directions vs `linear` (higher/lower/tied pairs of 5): `euler` 4/1/0; `rk2` 3/2/0; `rk4` 0/0/5; `exponential_euler` 4/1/0. Paired weight-separation directions vs `linear` for `exponential_euler`: 2/3/0. `any_consistent_paired_difference_vs_linear=False` under the recorded 80%-same-direction/no-opposite rule; the raw `exponential_euler` latency direction is 4/5 higher (mean +0.462 ms, +16.8%) but not unanimous, so it does not meet that operational consistency rule.

**Observed result:** All 25 runs `ok`, `hit_rate=1.0`, mean latency 2.47–3.73 ms, false alarms 628–653 per tail; **0 binary successes under every integrator** because false alarms are non-zero everywhere. Binary success therefore cannot separate integrators. `rk4` is numerically identical to `linear` on every summary and final weight (L2=0.0, cosine=1.0); `rk2`, `euler`, and `exponential_euler` show small final-weight divergence (mean L2 0.0414, 0.1058, 0.1277 respectively; mean cosine ≥0.99995, minimum per-seed cosine 0.99988) with overlapping false-alarm/latency ranges. `exponential_euler` did **not** show the claimed ~50% failure: it produced 0/5 successes like every other integrator, with modestly higher mean latency (3.216 vs 2.754 ms) and the largest mean weight L2 (0.1277). There were no compile/runtime errors for any integrator.

**Verdict:** **`inconclusive`** — baseline linear calibration at floor (0 successful seeds); shared §3.1 calibration caveat caps verdict at inconclusive with continuous outcomes reported. The binary counts (all 0/5, within ±1 of `linear`) and absence of a consistent paired continuous difference match the pre-registered falsification pattern if evaluated without the floor caveat, but the shared §3.1 calibration caveat caps the verdict at `inconclusive`; the continuous differences above are reported without claiming support.

**Deviations and limitations:** No fallback/seed reduction (25/25 pre-registered runs executed); pre-rerun input-dedup fix (`docs/deviation_log.md` §10) and parallel experiment-level execution only. All integrators were feasible in Brian2 2.10.1; per-condition wall time sums include per-condition cold compilation (e.g. `rk4`/`exponential_euler` first seeds ~25–28 s vs ~13 s warm runs). Limitations: reduced preset (`n=200`, `20 s`, `dt=1e-4`), strict zero-false-alarm criterion yields a binary floor (0/5 everywhere), weights near saturation except small differences, no paper-scale 100-rep runs.

**Traces:** `results/E3/summary.json`, `results/E3/summary.csv`, and per-run artifacts `results/E3/<condition>/seed_<seed>/{config.toml,manifest.json,summary.json,run_status.json,output_spikes.npy,final_weights.npy,inputs.npz}`; all 25 manifests record `git_sha=f04f449ff6ae0e53e7943060e44044b76ab18fed` and per-run `config_hash` (also in `summary.csv`).

## Cross-experiment limitations

- **Reduced preset only.** `n=200`/`20 s`/`dt=1e-4` has only ~33 in-range pattern windows in the evaluation tail; strict success requires `hit_rate > 0.98`, zero false alarms, and latency 0–10 ms. The pre-registered calibration caveat applies whenever the baseline calibration sits at a floor or ceiling: continuous outcomes are reported alongside binary success and the verdict is capped at `inconclusive` rather than redefining success post hoc.
- **Clean-room input generator.** `inputs.py` is not a bit-exact port of upstream `create_input.py` (deviation log §4); it is deterministic within the recorded environment, not cross-platform bitwise identical. The Brian2 shifted-timebin dedup fix (§10) changes 1–3 near-boundary spikes per 20 s train for seeds 1–9 and leaves seed 0 identical.
- **No p-values** from 5–10 paired seeds; only per-seed tables, success counts, and paired direction counts/differences are reported.
- **Parallel wall times** reflect three concurrent processes; wall times are recorded per run in each manifest and aggregated per condition in `summary.json`.
- **No paper-scale claim.** E1–E3 results bound what the reduced preset can attribute; they do not establish or refute the full 2000-neuron / 450 s / 100-rep paper-scale behaviour.
