# STDP Pattern Replication — Full Research Contribution Design

**Date:** 2026-12-17
**Status:** Design approved in chat; awaiting user review of this written spec
**Target project:** `stdp-pattern-replication` (new public repo) + vault research notes
**Related note:** `Research/Replication Target - STDP Repeating Patterns.md`

---

## 1. Intent and success criteria

Produce a serious, publishable open research contribution around the ReScience C replication **Hathway & Goodman (2018)** of **Masquelier, Guyonneau & Thorpe (2008)** — STDP finding the start of repeating spike patterns in continuous spike trains.

The accepted outcome (user-selected) is **Full research contribution**: deep primary reading, cross-field literature swarm, novelty audit, a modern clean-room implementation + reproduction, at least one pre-registered extension experiment, a public repo, and a replication report / ReScience C-style draft (drafting only after experiments and explicit approval).

Success means:
- Every core claim in both papers is traced to an equation, code path, figure, or experiment, with verified citations.
- A novelty audit states what is genuinely new in our contribution before we build it.
- The new package reproduces the paper's core behaviour on reduced presets and passes deterministic tests; deviations from the 2018 implementation are logged, not hidden.
- Extension experiment(s) answer open questions from the original review thread with pre-registered hypotheses and recorded runs.
- Public repo + vault notes are clean enough that a researcher or admissions committee can inspect them as proof of work.
- No paper/manuscript prose is drafted during analysis or implementation.

---

## 2. Context established so far

- Upstream repo `ReScience-Archives/Hathway-Goodman-2018` is an **archived snapshot** (published *ReScience C* 4(1) #6, 2018-08-03; DOI `10.5281/zenodo.1327348`). Last commit `b97268d7880b05a1ef67900b60e537f356f5194e` (editor, 2018-08-03). No open issues/PRs. Original development was `ReScience/ReScience-submission` PR #51 (accepted).
- Code is GPL-licensed; layout: `code/` (simulation scripts + `figure_*.py` + `main.py` + `environment.yml` + `cluster/`), `article/` (markdown/tex/PDF/figures/Dockerfile), `data/` (saved Fig 5–6 data), `notebook/` (empty).
- Pinned 2018 stack: Python 3.6.5, Brian2 2.1.2, NumPy 1.13.3, Numba 0.38.0, Matplotlib 2.2.2. Reviewers confirmed newer versions probably work; the author is a Windows user and the article build was not tried on Windows.
- Runtimes: `python main.py` ≈ 5 min using saved data; `python main.py --new True` ≈ 8–24 h (10 reps/condition); full 100-rep sweeps need a cluster.
- Open questions / review findings to carry forward:
  - Determinism: `brian2.seed` set but not NumPy's; Numba has its own RNG; figures 3B, 7C/D vary run to run.
  - Role of after-spike hyperpolarization (`A`, `tau_s`) — asked by Reviewer 1, not answered.
  - Kernel EPSP vs instantaneous voltage jump — no stable Δu found.
  - Integration-method sensitivity — authors report exponential Euler fails ~50%; exact/"linear" used.
  - Pattern frequency 0.5 fails at `dt=1e-4`; Fig 7CD unreliable; Δt=0 tie-handling variant (mean LTP/LTD) improves latency.
  - Discrete time step delays pattern finding (~1400 vs 700 discharges at `dt=1e-4`; matches original at `dt=1e-6`).
  - Reviewer 2 (Julien Vitay) failed to reproduce the model in ANNarchy and planned to retry using this paper's insights.
- Local machine: Windows; Python 3.12.10 + Python 3.14 available; pip 26.1.2; Git 2.55. Vault is a git repo at the working directory; unrelated user changes exist and must not be committed.

---

## 3. Hard constraints and non-goals

- **No manuscript drafting** now. `academic-paper` `full` mode and `academic-pipeline` are deferred until experiments finish and the user explicitly approves writing.
- **Read-only source handling**: never edit upstream/reference code or paper files; all critique lives in separate notes.
- **Verified citations only**: every source in notes must have a resolvable identifier (DOI/arXiv/handle) checked via Crossref/OpenAlex/doi.org; unverifiable items are excluded (gray zone = fail). No fabricated references or claims.
- **No claim without execution**: never report a simulation result, runtime, or figure reproduction that was not actually run; manifests record environment + seed + git SHA.
- **Compute caution**: no 8–24 h or 100-rep sweeps on the local machine by default; use reduced presets locally, cluster scripts only when justified.
- **Archived upstream is not our target branch**: we fork/clean-room, we do not try to PR into the archived repo.
- **Scope ceiling**: at most 2–3 extension experiments in this contribution, chosen by the contribution thesis after the novelty audit.
- **License compatibility**: our code under GPL-3.0 (compatible with upstream reference code); docs/notes CC-BY-4.0 unless a dependency requires otherwise.

---

## 4. Phase A — Academic analysis plan (no paper writing)

Skills used: **academic-paper-reviewer** (structure + modes), **deep-research** (lit-review/verification + review rules), **academic-paper** (`plan`/`outline-only` discipline and quality gates only). All outputs are notes in `Research/STDP Replication/`, not manuscripts.

### A1. Ground-truth reading (done by me, not delegated)
- Read Masquelier, Guyonneau & Thorpe (2008) full text: SRM kernels, parameters, input statistics, figures, assumptions, limitations.
- Read Hathway & Goodman (2018) article completely.
- Read every relevant upstream file: `code/create_input.py`, `run_simulation.py`, `write_param_inputfile.py`, all `figure_*.py`, `main.py`, `cluster/*`, `environment.yml`, `article/Hathway-Goodman-2018.md`, `code/README.md`.
- Read full PR #51 review thread (first review, response, second review, response, acceptance, later changes).
- Read Brian2 material relevant to replication: exact/"linear" integration, alpha-kernel ODE conversion, Δt=0 event/scheduling semantics, standalone mode, seeding docs.
- Output: `00 - Reading Notes - Masquelier 2008.md`, `01 - Reading Notes - Hathway Goodman 2018.md`, `02 - Code Map and Claim Ledger.md`.

### A2. Structured paper review (academic-paper-reviewer conventions)
- Run the 5-seat lens — Journal-Fit, Methodology, Domain, Cross-disciplinary Perspective, Devil's Advocate — over both papers in read-only mode.
- For each: claim-by-claim evidence judgment, methodology/reproducibility weaknesses, missing controls, alternative explanations, "so what?" test, and the specific unresolved items worth turning into experiments.
- Output lives inside the per-paper notes plus the claim ledger; no modification of source papers.

### A3. Cross-field literature swarm (parallel subagents; deep-research verification rules)
Eight isolated lanes, dispatched in parallel through `subagent` with focused prompts:
1. STDP learning rules and stability (RNN/NN/ATA, weight dependence, triples, homeostatic plasticity; e.g., Morrison et al. 2008 and successors).
2. Spiking pattern recognition and temporal coding (Masquelier follow-ups, Thorpe/Perrinet, SNN sequence learning).
3. Neuromorphic and event-driven implementation (Loihi, SpiNNaker, event-driven STDP, time-step/resolution effects).
4. Learning theory and statistics (STDP as gradient/credit assignment, Hebbian/Oja, temporal correlation).
5. Cognitive science of sequence/statistical learning (chunking, consolidation; ties to the user's theta-gamma BCI interest).
6. Numerical methods and simulator reproducibility (discrete vs continuous/event-driven; Brian2 vs NEST vs ANNarchy vs NEURON; RNG seeding).
7. Replication science and open publishing (current ReScience C author guidelines, replication reporting standards, provenance/containerization).
8. Novelty audit: citations of Masquelier 2008 and Hathway & Goodman 2018; existing modern ports; ANNarchy replication attempts; 2020–2026 SNN-STDP work.

Each agent returns for each source: verified identifier (DOI/arXiv/URL), WHY/HOW/WHAT (3–5 lines), relevance to this target, limitation, and one concrete idea for our contribution. I independently verify every identifier before it enters the vault. Browser tools are reserved for JS/login-gated pages that block plain fetch; bulk discovery uses web search and scholarly APIs.

### A4. Synthesis, contribution thesis, experiment plan
- Build `03 - Cross-Field Literature Matrix.md` mapping sources to (a) replication validity, (b) modernization angle, (c) candidate experiment, (d) user learning/memory goal.
- Build `04 - Novelty Audit.md`: nearest prior work and exactly what remains new.
- Build `05 - Contribution Thesis and Experiment Plan.md`: thesis, 2–3 extension hypotheses, exact configs/parameters, success/failure criteria, reduced-vs-full compute budget, expected artifacts, devil's-advocate check (prior art, simpler explanation, cherry-picking, "so what?").
- Experiment candidates from the review: event-driven/exact Brian2 vs `dt=1e-4` latency gap; hyperpolarization necessity; EPSP kernel vs jump; pattern frequency 0.5 failure; ANNarchy/NEST cross-simulator test; determinism across seeds/platforms. Final selection only after the novelty audit.
- **Multi-route validation:** every candidate contribution route is assessed through the same gate (novelty, feasibility on local hardware, evidence strength, expected positive-or-negative result, effort). Routes that go forward are completed to a documented outcome (including negative results); routes that stop get a recorded reason. No started route is left half-done.

---

## 5. Phase B — Code design (hybrid clean-room + frozen reference)

### 5.1 Approach decision
Chosen: **Hybrid — clean-room package + frozen upstream reference**.
- `src/` is written from the papers and tests, not copy-pasted from the 2018 scripts.
- Untouched upstream snapshot lives under `reference/Hathway-Goodman-2018` (pinned commit `b97268d7880b05a1ef67900b60e537f356f5194e`) as a parity oracle only; `scripts/fetch_reference.py` fetches it reproducibly.
- Rejected: fork-and-patch (inherits duplicated models, scripts, determinism bugs, weak as contribution); pure clean-room (no direct numerical parity check).

### 5.2 Repo location and layout
Local project folder: `C:\Users\Asus\OneDrive\Documents\new life\ai note taking\stdp-pattern-replication` (sibling of the vault, outside Obsidian). Public remote (user-provided on 2026-12-17): `https://github.com/sourabhrajcodes/Hathway-Goodman-2018` — a fresh repo containing only an initial `README.md` commit `fcd80be5fd34e32835a8e6967bc2cba9d6a3357d`; it is not a fork. Its README must state it is a clean-room replication/extension of Hathway & Goodman (2018), with links to the archived upstream (`ReScience-Archives/Hathway-Goodman-2018`) and the 2008 original paper.

```
stdp-pattern-replication/
  README.md  LICENSE  CITATION.cff
  pyproject.toml  environment.yml  constraints.txt
  .github/workflows/ci.yml
  src/stdp_patterns/
    config.py     # typed config dataclasses + config hashing
    seeds.py      # seed NumPy PCG64, Brian2, Numba; record versions
    inputs.py     # Poisson 30-90 Hz trains, 50 ms pattern, jitter, deletion, rate matching
    neuron.py     # EPSP alpha kernel as ODEs, after-spike potential, threshold/reset
    synapses.py   # RNN / NN / ATA rules; delta-t=0 tie policies; weight bounds
    network.py    # build Brian2 Network from config; isolated runtime dirs
    metrics.py    # hit rate, false alarms, latency, convergence in discharges
    figures.py    # paper-style plots + side-by-side comparison panels
    runner.py     # reduced/full presets, cache, parallel jobs, run manifests
  experiments/configs/*.toml   # baseline, dt sweep, rule ablation, epsp ablation, hyperpolarization, robustness
  scripts/
    fetch_reference.py
    reproduce/*.py
  tests/
  reference/      # fetched upstream snapshot (gitignored, read-only)
  results/        # small tracked summaries; large outputs gitignored
  docs/
    claim_ledger.md  deviation_log.md  method_notes.md  contribution.md
```

### 5.3 Module contracts
- **config.py**: immutable dataclasses for RunConfig (N, rates, pattern length/frequency/fraction, jitter, dt, duration, seed, integrator, rule, tie policy, EPSP mode, hyperpolarization params) with canonical JSON + SHA-256 hash used for caching and manifests.
- **seeds.py**: one entry point seeding NumPy generator, Brian2, and Numba RNG; returns a seed record; deterministic within recorded environment/platform (cross-platform bitwise identity not claimed).
- **inputs.py**: reproduce the paper's input construction — variable-rate Poisson (30–90 Hz, ~64 Hz mean, no refractory period), 50 ms pattern carried by 50% of 2,000 neurons at 25% presentation frequency with jitter; pattern vs non-pattern neurons rate-matched; optional spike deletion. Binned at `dt`; duplicate spikes within a time bin are dropped and the affected fraction audited (~0.25% at `dt=1e-4`). Inputs saved once as deterministic arrays so upstream and clean-room can consume identical spike trains.
- **neuron.py**: ODEs extracted from the article and cross-checked with upstream code, noting any typo candidates explicitly in `docs/method_notes.md` (`du/dt`, `dx/dt`, `da/dt` with tau_m=10 ms, tau_s=2.5 ms, tau_syn=2.5 ms, T=500, X=alpha-kernel normalization, A=-3T; presynaptic spike increments x by w; postsynaptic spike sets u=2T, x=0, a=1). Integrator configurable (`linear`/exact default; `euler`, `rk2`, `rk4`, `exponential_euler` for sensitivity); EPSP kernel vs instantaneous-jump mode. Test: ODE EPSP matches analytic alpha function within tolerance.
- **synapses.py**: STDP rules as explicit event logic — RNN default; NN and ATA implemented for ablation; Δt=0 tie policies `pre_post` (Brian default), `mean_ltp_ltd` (Δt=0 fix), `no_op`; weights clipped `[wmin, wmax]`; trace time constants from the paper (tau+ = 16.8 ms, tau- = 33.7 ms, a+ = 2^-5, a- = 0.85 a+). Unit tests on synthetic spike sequences verify which pre/post pairs change weights and signs.
- **network.py**: constructs `brian2.Network` from config; leaves Brian2 `auto` codegen target (resolves to `cython` on the recorded Windows/Python 3.12 environment; `numpy` is the documented fallback via `prefs.codegen.target = "numpy"` when no compiler is available); isolated per-run temp/runtime dir; records device/preferences; supports parallel jobs without shared build directories.
- **metrics.py**: exact paper criterion — success if hit rate > 98%, zero false alarms, mean latency < 10 ms over the last 150 s; latency 0 when output spike falls outside pattern; convergence reported in output discharges and seconds. Unit-tested with synthetic spike cases.
- **figures.py**: paper-style plots + side-by-side original-vs-ours comparison panels; regenerates figures only from saved results.
- **runner.py**: `reduced` and `paper` presets; config-hash cache; per-run `manifest.json` (git SHA, package versions, platform, seed, config hash, wall time, command); joblib parallelism with isolated runtime dirs; no plotting inside simulation.

### 5.4 Engineering workflow
- Follow superpowers **test-driven-development** for non-trivial logic: tests before implementation; small vertical commits; branches per milestone; conventional commit messages.
- Use **verification-before-completion** before reporting any milestone done: run tests and reduced reproduction, show output, record evidence.
- Use **writing-plans** to turn this spec into an ordered implementation plan immediately after spec approval; every task has an acceptance check linked to a test or a paper claim.
- Deviation log: any difference from paper equations/parameters or upstream implementation is entered in `docs/deviation_log.md` with reason and evidence.
- CI: GitHub Actions runs unit + smoke tests on Linux; slow parity tests (`@pytest.mark.slow`) run locally/manually.

### 5.5 Milestones and acceptance checks
- **M0 — Bootstrap**: repo skeleton, clean Python 3.12 venv, `pyproject.toml`, dependencies installed, `reference/` fetched at pinned commit, CI green on a bootstrap smoke test. Acceptance: `pytest -q` passes; reference README present; no vault git changes staged accidentally.
- **M1 — Core primitives**: config, seeds, inputs, neuron kernels, synapses rules/ties, metrics implemented TDD-style. Acceptance: kernel-vs-analytic test, RNN/NN/ATA pairing tests, Δt=0 policy tests, input statistics tests, determinism test, metric known-answer tests all pass.
- **M2 — Reduced reproduction and parity**: standard/reduced network config run end-to-end; reproduce EPSP/learning-rule figures and pattern-learning behaviour (latency development, weight convergence) on reduced presets; parity check against `reference/` using identical input spikes where feasible, quantifying differences. Acceptance: reduced runs complete locally, comparison figures and manifests generated, results tied to claim ledger; deviations logged.
- **M3 — Determinism and portability**: same seed reproduces identical summary metrics within environment; document Python 3.12/Windows fixes; update README requirements. Acceptance: determinism test passes repeatedly; all tests pass on local Windows Python 3.12.
- **M4 — Extension experiment(s)**: implement pre-registered configs from `05 - Contribution Thesis and Experiment Plan.md` (reduced reps first; scale only when effect is clear or use cluster scripts). Acceptance: results saved with manifests, analyzed against pre-registered criteria, limitations stated; if an experiment fails, documented as a result.
- **M5 — Packaging and publication artifacts**: README (question, quickstart, paper-vs-ours results, contribution, AI disclosure), citation file, archived release, vault note links, and (only if approved) start manuscript/replication-report drafting. Acceptance: fresh-clone quickstart verified; repo links and claim ledger complete.

### 5.6 Compute policy
- Local: reduced N/T presets and single-trial standard configs for reproduction; Brian2 `auto` codegen (resolves to `cython` on the recorded Windows/Python 3.12 environment; `numpy` fallback when no compiler is available); parallel runs isolated per process.
- Full 100-replication robustness sweeps: cluster/PBS/Slurm-style scripts, never default locally; any long run must be explicitly requested and justified.
- Every reported number comes from a saved `manifest.json` and result artifact.

---

## 6. Risks and mitigations

| Risk | Mitigation |
|---|---|
| A modern port or extension already exists | Novelty audit first; adjust thesis and experiments before building; cite prior art honestly |
| Original input-generation details are only partially in the article | Reverse-engineer from `create_input.py`, encode assumptions in tests, audit rates/duplicate fraction; log deviations |
| Old 2018 pins fail on Python 3.12/Windows | Clean-room skips old scripts; `reference/` only for parity, run via its own env if needed; Brian2 `auto` codegen (`cython` on recorded environment; `numpy` fallback if no compiler) |
| Determinism hard across platforms/Numba | Define determinism contract within environment; fix all three RNG seeds; record manifest; test repeatability |
| Full sweeps too expensive | Reduced presets, clear separation between "reduced reproduction" and "full paper replication" in all claims |
| Citation hallucination / shallow lit scan | DOI resolution before entry; excluded when unverifiable; tiered sources; cross-field lanes reviewed by me before synthesis |
| Scope creep | Contribution thesis + max 2–3 extension experiments; paper writing deferred |
| Accidentally committing user's vault changes | Stage only new spec/notes files explicitly; never bulk-add the vault |

---

## 7. Roles of skills during execution

- **brainstorming**: completed design dialogue and spec gate.
- **writing-plans**: next, after written-spec approval, to produce ordered implementation plan.
- **dispatching-parallel-agents**: for the Phase A3 8-lane literature swarm and later independent tasks.
- **deep-research** conventions: lit search, verification rules, synthesis, contradiction disclosure.
- **academic-paper-reviewer** structure: 5-seat structural review of the two papers (read-only).
- **academic-paper** (`plan`/quality standards only): claim–evidence discipline now; manuscript drafting later only with explicit approval.
- **test-driven-development** and **verification-before-completion**: code milestones and claims.
- **academic-pipeline**: deferred until research → experiments → writing stage is explicitly requested.

---

## 8. Deliverables

**Vault (this repo):**
- `docs/superpowers/specs/2026-12-17-stdp-replication-contribution-design.md` (this spec)
- `Research/STDP Replication/00 - Reading Notes - Masquelier 2008.md`
- `Research/STDP Replication/01 - Reading Notes - Hathway Goodman 2018.md`
- `Research/STDP Replication/02 - Code Map and Claim Ledger.md`
- `Research/STDP Replication/03 - Cross-Field Literature Matrix.md`
- `Research/STDP Replication/04 - Novelty Audit.md`
- `Research/STDP Replication/05 - Contribution Thesis and Experiment Plan.md`
- updates to `Research/Replication Target - STDP Repeating Patterns.md` with links

**Public code repo (`stdp-pattern-replication`):**
- package source, configs, tests, CI, reference-fetch script, parity harness, reduced reproduction results and figures, deviation log, method notes, README, license, citation metadata; release/Zenodo archive when stable.

**Later (only after experiments + explicit approval):**
- replication report / ReScience C-style manuscript prepared via academic-paper + reviewer loop; AI-use disclosure; data/code availability statement.

---

## 9. Next step after approval of this spec

Invoke **writing-plans** to create `docs/superpowers/plans/2026-12-17-stdp-replication-contribution.md` — an ordered task plan covering Phase A (reading notes, claim ledger, review-lens analysis, 8-lane literature swarm, verification, synthesis, novelty audit, experiment plan) and Phase B (M0–M5 code milestones with acceptance checks). No code, installs, clones, or agent swarms start before that plan is approved.
