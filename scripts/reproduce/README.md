# Reproduction Scripts

Run all commands from the repository root after installing the package (`pip install -e ".[dev]"`; see the top-level [README Quickstart](../../README.md)). On Linux/macOS replace `.venv\Scripts\python.exe` with `.venv/bin/python`. Recorded environment and pins: [`docs/environment.md`](../../docs/environment.md), [`constraints.txt`](../../constraints.txt).

## What each script does

| Script | Command | Purpose / outputs |
|---|---|---|
| [`fetch_reference.py`](../fetch_reference.py) | `python scripts/fetch_reference.py` | Clones `ReScience-Archives/Hathway-Goodman-2018` at pinned commit `b97268d7880b05a1ef67900b60e537f356f5194e` into gitignored `reference/Hathway-Goodman-2018/` as a read-only parity oracle (refuses local changes). Not needed for the test suite or reduced baseline; no upstream behavioural run is executed locally (blocked; `docs/deviation_log.md` §5). Requires network access on first fetch. |
| [`run_reduced.py`](run_reduced.py) | `python scripts/reproduce/run_reduced.py [--out DIR]` | Runs [`experiments/configs/reduced_baseline.toml`](../../experiments/configs/reduced_baseline.toml) (`seed=0`, `dt_s=1e-4`, `duration_s=20`, `n_neurons=200`, `threshold=50`, `afterpotential_A=-150`, `w_initial=0.475`, `pattern_frequency=0.25`), prints the summary JSON, and writes `manifest.json`, `summary.json`, `epsp.png`, `output_spikes.npy`, `final_weights.npy`, `inputs.npz`, and `figures/{fig1_epsp_kernel,fig2_learning_rules,fig3_raster_weights,fig4_manifest_summary}.png`. Default `--out` is `results/reduced_baseline`; pass `--out <temp dir>` to leave tracked files untouched. |
| [`run_experiment.py`](run_experiment.py) | `python scripts/reproduce/run_experiment.py --experiment E1\|E2\|E3\|all [--results-dir DIR]` | Runs the pre-registered reduced-preset grids (E1: 5 K2 levels × seeds 0–9 = 50 runs; E2: 3 tie policies × 2 frequencies × seeds 0–4 = 30 runs; E3: 5 integrators × seeds 0–4 = 25 runs; 105 total, reps = 1) and writes per-run `config.toml`, `manifest.json`, `summary.json`, `run_status.json` plus binaries, and aggregate `summary.json` + `summary.csv` under `results/E<k>/<condition>/seed_<seed>/`. Default `--results-dir` is `results/`; there is no seed/condition-subset flag (the pre-registered grid is run whole). `--config-dir` overrides `experiments/configs/`. Per-run failures are caught and marked `STOPPED — infeasible` rather than aborting the sweep. |

## Where results land and how caching works

- **Reduced baseline (tracked, small):** `results/reduced_baseline/{manifest.json,summary.json,epsp.png,figures/*.png}`. Large binaries (`output_spikes.npy`, `final_weights.npy`, `inputs.npz`) are gitignored (`results/**/*.npy`, `results/**/*.npz` in `.gitignore`) and exist only after a run (or figure fallback).
- **E1–E3 (tracked, small):** `results/E<k>/<condition>/seed_<seed>/{config.toml,manifest.json,summary.json,run_status.json}` and `results/E<k>/summary.{json,csv}`. Per-run `.npy`/`.npz` binaries are gitignored. Aggregate CSV/JSON weight metrics (pattern/non-pattern means, separation, E3 L2/cosine) are computed from those binaries at run time and are already recorded in the tracked summaries; regenerating them by re-running the experiment rebuilds the binaries first.
- **Cache rule:** `run_config_and_save` treats `manifest.json` as a cache hit only when its `config_hash` matches the config and all of `summary.json`, `output_spikes.npy`, `final_weights.npy`, `inputs.npz` exist in the output directory. `run_experiment.py` applies the same artifact check per run. A fresh clone has tracked manifests/summaries but lacks the gitignored binaries, so a run re-executes the simulation instead of silently returning without artifacts; delete `manifest.json` (and for experiments `run_status.json`) in an output directory to force a rerun after artifacts already exist.
- **Fresh-clone note:** running `scripts/reproduce/run_reduced.py` with no `--out` in a fresh clone re-executes the reduced baseline under `results/reduced_baseline` (updating the tracked manifest/summary with this machine's `created_at`/`wall_time_s` and writing binaries, now gitignored). Use `--out <dir>` (or a clean worktree) if you want to preserve the tracked results files; the fresh-clone verification log is in [`docs/results_summary.md`](../../docs/results_summary.md).
- **Figures:** `save_comparison_figures` regenerates missing `.npy`/`.npz` arrays in memory from the config whose hash matches `manifest.json` (never from mismatched constants); `save_epsp_figure` probes the config directly. None of the scripts run in a display; Matplotlib uses `Agg`.
- **E1–E3 verifier:** all 105 runs are reduced-preset evidence with verdicts capped at `inconclusive` when a baseline sits at the 0-success floor; full per-seed tables and limitations are in [`docs/experiments_report.md`](../../docs/experiments_report.md), traced aggregates in [`docs/results_summary.md`](../../docs/results_summary.md).

## Runtime expectations and scope

Recorded on the Windows 11 ARM64 / Python 3.12.10 / Brian2 2.10.1 machine in [`docs/environment.md`](../../docs/environment.md); wall times vary by machine, and Brian2 Cython compilation can add ~12–28 s to a cold run.

| Run | Runs | Recorded wall time | Notes |
|---|---:|---|---|
| `run_reduced.py` (full, uncached) | 1 | 93.90 s total script; manifest `wall_time_s = 51.1684 s` | Includes imports, metrics, saving, EPSP figure, four comparison figures. With all artifacts already present it is a cache hit (~seconds) except figure generation. |
| `run_experiment.py --experiment E1` | 50 | 789.6 s sweep wall (sum of per-run manifest wall times 773.2 s) | Recorded with E1/E2/E3 running as three concurrent processes, so per-run times include shared-CPU/compile overhead. |
| `run_experiment.py --experiment E2` | 30 | 414.6 s sweep wall (sum 402.5 s) | Same parallel recording conditions. |
| `run_experiment.py --experiment E3` | 25 | 432.1 s sweep wall (sum 423.8 s) | Same parallel recording conditions; `rk4`/`exponential_euler` cold compiles are slower. |
| `--experiment all` sequential | 105 | Expect roughly the sum (~27 min manifest wall + compile/overhead; ~30–45 min on this machine) | Runs E1, E2, E3 in order in one process. In a fresh clone, binaries are absent so all 105 runs re-execute. |
| Paper-scale baseline (`paper_baseline.toml`, `N=2000`, `450 s`, 100 reps/condition) | — | **Not run** | Cluster-scale only; upstream README quotes ~5 min for saved-data `main.py`, 8–24 h for `--new True`, and >1 day serial for full sweeps (`CL-RUNTIME-1`). No local paper-scale manifest exists; no paper parity is claimed. |
| Reference baseline (upstream pinned code) | — | **Blocked** | No conda/Python 3.6; pinned `brian2==2.1.2`/`numpy==1.13.3` fail to build on Python 3.12; no C/C++ compiler for `cpp_standalone`. `figure_1.py` ran only with `MPLBACKEND=Agg` (9.27 s); `figure_2.py` failed with NumPy 2.x `TypeError`. See `docs/deviation_log.md` §5. |

Determinism is claimed only within the recorded environment/platform (same config and seed → identical results; see `docs/method_notes.md` §1.4); cross-platform/cross-version bitwise equality is not claimed.
