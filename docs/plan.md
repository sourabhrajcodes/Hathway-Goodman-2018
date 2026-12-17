# STDP Pattern Replication — Full Research Contribution Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Deliver a verified cross-field literature synthesis and a clean-room, test-driven Python/Brian2 replication package for Hathway & Goodman's 2018 STDP pattern-finding replication, with every candidate contribution route validated go/no-go and the chosen extension experiments completed to documented outcomes.

**Architecture:** Two sequential phases. Phase A produces evidence artifacts in the vault (reading notes, claim ledger, reviewer-lens assessments, verified 8-lane literature matrix, novelty audit, multi-route decision matrix, contribution thesis). Phase B builds `stdp-pattern-replication` in a sibling folder mirrored to the user's public repo: a clean-room `stdp_patterns` package driven by paper claims and tests, with the frozen 2018 repo fetched only as a parity oracle; extension experiments are gated by Phase A's thesis.

**Tech Stack:** Markdown/Obsidian notes; GitHub API + Crossref/OpenAlex/doi.org verification; Python 3.12, pytest, NumPy, Brian2, Matplotlib, joblib, optional Numba; TOML configs via stdlib `tomllib`; Git/GitHub Actions.

**Spec:** `docs/superpowers/specs/2026-12-17-stdp-replication-contribution-design.md`

## Global Constraints

- No manuscript drafting; `academic-paper full` and `academic-pipeline` stay off until experiments finish and user explicitly approves.
- Never modify upstream/reference paper or code files; all critique lives in separate notes.
- Every cited source carries a verified identifier checked via Crossref/OpenAlex/doi.org with check date; unverifiable sources are excluded (gray zone = fail).
- No claim of result/runtime/figure reproduction without an executed command and saved manifest/output.
- No full 100-rep or 8–24 h sweeps locally by default; reduced presets locally, cluster scripts only when justified.
- At most 2–3 extension experiments, chosen via the multi-route gate after the novelty audit; every route started is completed to a documented outcome (including negative).
- Public remote: `https://github.com/sourabhrajcodes/Hathway-Goodman-2018.git` (fresh repo, initial README commit `fcd80be5fd34e32835a8e6967bc2cba9d6a3357d`, not a fork). Local folder: `C:\Users\Asus\OneDrive\Documents\new life\ai note taking\stdp-pattern-replication` (sibling of vault).
- Code license GPL-3.0 (compatible with upstream); docs/notes CC-BY-4.0.
- Upstream reference pinned: `ReScience-Archives/Hathway-Goodman-2018` commit `b97268d7880b05a1ef67900b60e537f356f5194e`.
- Vault git: stage/commit only named new files explicitly; never bulk-add unrelated user changes.
- Vault root for Phase A relative paths: `C:\Users\Asus\OneDrive\Documents\new life\ai note taking\ai note taking`.

## Review Focus

- Duplicate input spikes inside one `dt` bin: must be dropped after first (never double-increment `x`) and the dropped fraction recorded; test in Task B3.
- Δt=0 pre/post ties: each tie policy (`pre_post`, `mean_ltp_ltd`, `no_op`) produces the exact expected weight change; test in Task B5.
- Weight bounds: repeated LTP/LTD at `wmin=0`/`wmax=1` clips without NaN/overflow; test in Task B5.
- Degenerate inputs: non-finite/out-of-range fractions (`pattern_fraction`, `deletion_fraction`, `jitter_sd < 0`, `pattern_frequency <= 0`) raise clear `ValueError`; test in Task B2/B3.
- State/seed leaks between runs: same seed in the same process twice gives identical summaries; different seeds differ; NumPy, Brian2 and Numba RNGs are all seeded; test in Task B2/B11.

---

## Phase A — Academic analysis (no manuscript drafting)

### Task A1: Reading notes — Masquelier, Guyonneau & Thorpe (2008)

**Files:**
- Create: `Research/STDP Replication/README.md`
- Create: `Research/STDP Replication/00 - Reading Notes - Masquelier 2008.md`

**Interfaces:**
- Produces: bibliographic record + DOI verification for the original paper; equation/parameter values (`T`, `w_initial`, `tau_m`, `tau_s`, `tau_syn`, `tau_plus`, `tau_minus`, `a_plus`, `a_minus`, `X`, `A=-3T`, `dt`, input rates, pattern statistics, success thresholds) consumed by A2, A3 and Tasks B2–B6.

- [ ] **Step 1: Create folder index and note skeleton.** `README.md` lists the 6 planned notes with one-line purpose each.
- [ ] **Step 2: Retrieve the paper and record provenance.** Download from PLoS ONE (DOI `10.1371/journal.pone.0001377`); record canonical URL, download date, and section/figure/page references used.
- [ ] **Step 3: Verify DOI via Crossref/doi.org** (`api.crossref.org/works/10.1371/journal.pone.0001377` and doi.org redirect); record `VERIFIED DOI (2026-12-17)` and title/author/year match.
- [ ] **Step 4: Write the note** with sections: Bibliographic record; Model (SRM kernels, parameter table with every value); Input generation (rates, pattern length/frequency/fraction, jitter, noise, spike deletion, rate matching); Results and claims by figure; Assumptions and limitations; Open questions; Verified sources.
- [ ] **Step 5: Cross-check every claim is anchored** to a paper section/figure/page, not memory; mark any unresolved equation detail as an explicit open question rather than guessing.
- [ ] **Step 6: Commit only the two named files** (`git add -- <paths>`, `git commit -m "docs: add Masquelier 2008 reading notes"`).

### Task A2: Reading notes — Hathway & Goodman (2018) + code map & claim ledger

**Files:**
- Create: `Research/STDP Replication/01 - Reading Notes - Hathway Goodman 2018.md`
- Create: `Research/STDP Replication/02 - Code Map and Claim Ledger.md`

**Interfaces:**
- Consumes: Task A1 notes.
- Produces: verified replication evidence; per-claim ledger IDs (`CL-*`) mapped to paper location, upstream code lines, planned test/experiment; open questions list carried into A3/A4 and Task B12.

- [ ] **Step 1: Read the full sources.** Hathway-Goodman article (`article/Hathway-Goodman-2018.md`), `README.md`, `code/README.md`, full PR #51 thread (reviews + responses + final decision), and the upstream code files: `create_input.py`, `run_simulation.py`, `write_param_inputfile.py`, all `figure_*.py`, `main.py`, `cluster/*`, `environment.yml`. Consult Brian2 docs for exact/"linear" integration, event scheduling, standalone mode, seeding.
- [ ] **Step 2: Verify article DOI** `10.5281/zenodo.1327348` via doi.org/Crossref and record `VERIFIED DOI (2026-12-17)`.
- [ ] **Step 3: Write note `01`** with sections: Bibliographic record; Replication question; Implementation (ODE equations, reset rule, RNN/NN/ATA rule semantics with exact trace update logic, tie handling at Δt=0, integrators); Results claimed per figure; Implementation-detail findings (dt threshold, rule necessity, EPSP kernel, latency gap); Reviewer questions and responses; Limitations and open questions; Verified sources.
- [ ] **Step 4: Write `02 - Code Map and Claim Ledger.md`** with: (a) code map table (`file → responsibility → key functions/lines → runtime`); (b) claim ledger table (`Claim ID | Paper location | Code lines / evidence | Verification artifact (test/figure/config) | Status`), at minimum one row for each of Fig 1–10, the three learning rules, dt effect, Δt=0 variant, EPSP shape, determinism, runtime; (c) algorithm summary for `create_input.py` precise enough to reimplement clean-room (rate envelope, additive noise, pattern paste, jitter, deletion, close-spike removal, tripling, pattern timing array); (d) exact metric definitions from `run_simulation.py` (evaluation tail `min(duration/3,150) s`, hit rate, false-alarm count, mean latency, success condition); (e) equation typo candidates (e.g., `da/dt` in article vs `da/dt=-a/taus` in code) with authoritative choice; (f) determinism gaps (`brian2.seed` vs `numpy.random.seed`, Numba RNG).
- [ ] **Step 5: Verify all rows have evidence**; no empty Status cells (use `planned` + target task ID where not yet executed).
- [ ] **Step 6: Commit only the two named files.**

### Task A3: Reviewer-lens assessments (academic-paper-reviewer structure)

**Files:**
- Modify: `Research/STDP Replication/00 - Reading Notes - Masquelier 2008.md` (append `## Reviewer-lens assessment`)
- Modify: `Research/STDP Replication/01 - Reading Notes - Hathway Goodman 2018.md` (append `## Reviewer-lens assessment`)

**Interfaces:**
- Consumes: A1/A2 notes and claim ledger.
- Produces: evidence-anchored weaknesses/alternatives that feed the experiment candidates and devil's-advocate check in A7.

- [ ] **Step 1: Write the five lenses for each paper** — Journal-Fit, Methodology, Domain, Cross-Disciplinary Perspective, Devil's Advocate — every finding anchored to a section/figure/code line; each paper includes a 150–250-word strongest counter-argument, "so what?" verdict, and ignored alternative explanations. Read-only: do not edit papers or upstream code.
- [ ] **Step 2: Extract an explicit candidate-experiment list** into `02 - Code Map and Claim Ledger.md` (add section `## Candidate experiments from review`) seeded by: hyperpolarization necessity; EPSP kernel vs jump; integration method sensitivity; pattern frequency 0.5 at dt=1e-4; exact/event-driven latency gap; ANNarchy/NEST cross-simulator; determinism; docs/Windows tooling.
- [ ] **Step 3: Commit only the three modified files.**

### Task A4: Cross-field literature swarm — 8 parallel lanes (dispatch all at once)

**Files:**
- Create: `Research/STDP Replication/03 - Cross-Field Literature Matrix.md`

**Interfaces:**
- Consumes: A1–A3 notes for query terms and relevance.
- Produces: candidate source records from 8 lanes; unverified entries flagged `[ ] unverified` pending Task A5.

- [ ] **Step 1: Dispatch 8 subagents in parallel in one message** (`dispatching-parallel-agents`), one per lane: (1) STDP rules & stability; (2) spiking pattern recognition & temporal coding; (3) neuromorphic/event-driven implementation; (4) learning theory & statistics; (5) cognitive science of sequence/statistical learning; (6) numerical methods & simulator reproducibility; (7) replication science & open publishing; (8) novelty audit (citations of Masquelier 2008 and Hathway & Goodman 2018, modern ports, ANNarchy attempts, 2020–2026 SNN-STDP work). Each prompt states: use web search/scholarly APIs; return 6–10 sources with title, authors, year, venue, identifier (DOI/arXiv/URL), WHY/HOW/WHAT (3–5 lines), relevance to our target, limitation, one concrete idea for our contribution, and at least one failure/contradiction/negative result where the field has one. Instruct agents not to guess identifiers; mark uncertain metadata `[ ] unverified`.
- [ ] **Step 2: Collect all 8 responses** and write `03` with one section per lane, header line recording lane query set and retrieval date `2026-12-17`. Do not synthesize conclusions yet.
- [ ] **Step 3: Commit `03`** as draft matrix (unverified entries explicitly marked).

### Task A5: Citation verification gate and matrix synthesis

**Files:**
- Modify: `Research/STDP Replication/03 - Cross-Field Literature Matrix.md`

**Interfaces:**
- Consumes: A4 candidate records.
- Produces: only verified sources remain; each row carries `VERIFIED (date) identifier`, tier, WHY/HOW/WHAT, relevance, limitation, idea, and retraction check.

- [ ] **Step 1: Verify every identifier** via Crossref (`api.crossref.org/works/<doi>`), OpenAlex (`api.openalex.org/works/https://doi.org/<doi>`), doi.org resolution, arXiv API, or direct publisher page for non-DOI items. Confirm title/authors/year match; record `VERIFIED (2026-12-17)`. Check retraction via OpenAlex `is_retracted` or Retraction Watch/publisher notice. Delete or replace any source that fails; no `[ ] unverified` may remain.
- [ ] **Step 2: Deduplicate** by DOI/normalized title across lanes; merge duplicates keeping the richer extraction.
- [ ] **Step 3: Add synthesis header** to `03`: lane counts (retrieved/verified/excluded), cross-lane themes, explicit contradictions/negative results, and gap candidates relevant to our target. Record exclusion reasons for failed sources in one line each.
- [ ] **Step 4: Self-check** with search for `unverified` in the file (must return zero) and presence of `VERIFIED` on every source heading.
- [ ] **Step 5: Commit `03`.**

### Task A6: Novelty audit

**Files:**
- Create: `Research/STDP Replication/04 - Novelty Audit.md`

**Interfaces:**
- Consumes: A4 lane 8 results + A5 verification rules.
- Produces: nearest prior work table + explicit statement of what remains new, gating Task A7 routes and Task B12.

- [ ] **Step 1: Run citation searches** — OpenAlex/Semantic Scholar cited-by for Masquelier 2008 (`10.1371/journal.pone.0001377`) and Hathway & Goodman 2018 (`10.5281/zenodo.1327348`); record queries, dates, result counts, and the nearest works.
- [ ] **Step 2: Run code/community searches** — GitHub (`Hathway Goodman STDP`, `Masquelier 2008 Brian2`, `STDP repeating pattern ANNarchy`, `reduced nearest neighbour STDP Brian2`), Neurostars, Google Scholar/web; record exact queries and top results (including "no prior work found" evidence).
- [ ] **Step 3: Verify every cited prior work** via DOI/URL resolution; table columns: `Prior work | Identifier (VERIFIED date) | What it did | Overlap with us | Remaining gap`.
- [ ] **Step 4: Write the novelty verdict** — list of routes still genuinely new vs routes that would duplicate prior work, with evidence.
- [ ] **Step 5: Commit `04`.**

### Task A7: Multi-route decision matrix + contribution thesis + pre-registered experiment plan

**Files:**
- Create: `Research/STDP Replication/05 - Contribution Thesis and Experiment Plan.md`
- Modify: `Research/Replication Target - STDP Repeating Patterns.md` (append links to the new notes)

**Interfaces:**
- Consumes: A3 candidate experiments, A5 matrix, A6 novelty audit.
- Produces: go/no-go decision per contribution route; thesis; pre-registered experiment table (`E1..E3`) consumed by Task B12 and README/M5.

- [ ] **Step 1: Score every route** in a decision matrix (`Route | Novelty evidence | Feasibility on local Windows/Python 3.12 | Evidence strength | Positive or negative result expected | Effort | Decision GO/STOP | Reason`). Cover at minimum: modern clean-room port; determinism/seeding study; exact/event-driven vs dt latency gap; hyperpolarization necessity; EPSP kernel vs jump; integration-method sensitivity; pattern frequency 0.5 failure; ANNarchy/NEST cross-simulator; Windows/article tooling; any new route from A4/A6. No route left without GO or STOP.
- [ ] **Step 2: Select at most 3 extension routes (GO)** for Task B12; each gets a pre-registration block: `E<k>`, hypothesis, exact config knobs, conditions/seed/reps, reduced-vs-full budget, success criterion, falsification criterion, expected outputs, what result would count as contribution even if negative.
- [ ] **Step 3: Write thesis and devil's-advocate check** — contribution statement, nearest prior work, simpler explanations, cherry-picking risks, "so what?"; list unresolved risks.
- [ ] **Step 4: Record STOP routes** with the evidence gap or redundancy reason so nothing started is silently dropped.
- [ ] **Step 5: Commit `05` + modified target note.**
- [ ] **Step 6: Report to user** the decision matrix, chosen routes, and estimate of analysis time before starting Phase B code.

---

## Phase B — Code (clean-room + frozen reference)

**Workspace root for all commands in Phase B:** `C:\Users\Asus\OneDrive\Documents\new life\ai note taking\stdp-pattern-replication` (public remote `origin` = user repo URL). Use `.venv` with Python 3.12; run `python -m pytest`.

### Task B1: Bootstrap repo and CI (M0)

**Files:**
- Create: `.gitignore`, `pyproject.toml`, `src/stdp_patterns/__init__.py`, `tests/test_package.py`, `.github/workflows/ci.yml`
- Modify: `README.md`

**Interfaces:**
- Produces: installable package `stdp_patterns` with `__version__ = "0.1.0"`, dev extra `.[dev]` (pytest), package deps `numpy`, `brian2`, `matplotlib`, `joblib`, optional `numba`.

- [ ] **Step 1: Clone/fetch existing user repo** to the sibling local folder (`git clone https://github.com/sourabhrajcodes/Hathway-Goodman-2018.git "<sibling>/stdp-pattern-replication"`), verify `git log -1` equals `fcd80be5fd34e32835a8e6967bc2cba9d6a3357d`.
- [ ] **Step 2: Update `README.md`** to project title, one-paragraph description naming Hathway & Goodman (2018) and Masquelier et al. (2008), explicit "clean-room replication & research extension — not affiliated with the original authors", links to archived upstream (`https://github.com/ReScience-Archives/Hathway-Goodman-2018`) and original paper DOI, GPL-3.0 code / CC-BY-4.0 docs.
- [ ] **Step 3: Create package/test scaffolding.** `pyproject.toml` uses setuptools, `src` layout, `name = "stdp-pattern-replication"`, `requires-python = ">=3.12"`. `.gitignore` excludes `.venv/`, `reference/`, `results/**/*.npz` (large runs), `__pycache__/`, `.pytest_cache/`, `.joblib_cache/`. `ci.yml` runs on `ubuntu-latest`, Python 3.12, `pip install -e ".[dev]"`, `python -m pytest -q`.
- [ ] **Step 4: Write failing test** `tests/test_package.py`:
```python
import stdp_patterns

def test_version():
    assert stdp_patterns.__version__ == "0.1.0"
```
- [ ] **Step 5: Create venv, install, run failing test** — `python -m venv .venv`, `.venv\Scripts\python -m pip install -e ".[dev]"`, `.venv\Scripts\python -m pytest -q` → FAIL (module/version missing).
- [ ] **Step 6: Implement `src/stdp_patterns/__init__.py`** with `__version__ = "0.1.0"`; rerun pytest → PASS.
- [ ] **Step 7: Commit and push** (`git add` explicit files, `git commit -m "chore: bootstrap clean-room stdp_patterns package"`, `git push -u origin main`).

### Task B2: Config and seeding (TDD)

**Files:**
- Create: `src/stdp_patterns/config.py`, `src/stdp_patterns/seeds.py`, `tests/test_config.py`, `tests/test_seeds.py`

**Interfaces:**
- Produces:
  - Frozen dataclasses `InputConfig`, `NeuronConfig`, `SynapseConfig`, `RunConfig` with paper-standard defaults: `InputConfig(n_neurons=2000, pattern_fraction=0.5, pattern_duration_ms=50.0, pattern_frequency=0.25, jitter_sd_ms=1.0, deletion_fraction=0.0, min_rate_hz=30.0, max_rate_hz=90.0, mean_rate_hz=64.0)`; `NeuronConfig(tau_m_ms=10.0, tau_s_ms=2.5, tau_syn_ms=2.5, threshold=500.0, afterpotential_A=-1500.0, epsp_mode="kernel", jump_delta_u=1.2, integrator="linear")`; `SynapseConfig(w_initial=0.475, w_min=0.0, w_max=1.0, tau_plus_ms=16.8, tau_minus_ms=33.7, a_plus=2.0**-5, a_minus=0.85*2.0**-5, rule="rnn", tie_policy="pre_post")`; `RunConfig(seed=0, dt_s=1e-4, duration_s=450.0, input=..., neuron=..., synapse=...)`.
  - `validate_config(cfg: RunConfig) -> None` raising `ValueError` for invalid enum values (`epsp_mode`, `integrator`, `rule`, `tie_policy`), fractions outside `[0, 1]`, negative jitter, non-positive rates/duration/dt, `afterpotential_A >= 0`? (keep sign check: must be `<= 0`).
  - `config_hash(cfg: RunConfig) -> str` (64-hex SHA-256 of canonical JSON with sorted keys); `load_config(path: str | Path) -> RunConfig` reading TOML tables matching config section names and validating.
  - `SeedRecord(seed:int, numpy_version:str, brian2_version:str, numba_version:str | None)`; `seed_all(seed:int) -> SeedRecord` seeding `np.random.default_rng(seed)`-independent global NumPy (`np.random.seed(seed % 2**32)`), `brian2.seed(seed)`, and Numba via jitted `np.random.seed(seed % 2**32)` when installed.

- [ ] **Step 1: Write failing tests** `tests/test_config.py`:
```python
import pytest
from stdp_patterns.config import (
    InputConfig, NeuronConfig, RunConfig, SynapseConfig,
    load_config, validate_config, config_hash,
)

def test_paper_defaults():
    cfg = RunConfig()
    assert cfg.input.n_neurons == 2000
    assert cfg.input.pattern_fraction == 0.5
    assert cfg.input.jitter_sd_ms == 1.0
    assert cfg.neuron.threshold == 500.0
    assert cfg.neuron.afterpotential_A == -1500.0
    assert cfg.synapse.w_initial == 0.475
    assert cfg.synapse.a_plus == 2.0**-5
    assert cfg.synapse.a_minus == 0.85 * 2.0**-5

@pytest.mark.parametrize("cfg", [
    RunConfig(dt_s=0.0),
    RunConfig(duration_s=-1.0),
    RunConfig(input=InputConfig(pattern_fraction=1.5)),
    RunConfig(neuron=NeuronConfig(epsp_mode="bogus")),
    RunConfig(neuron=NeuronConfig(integrator="bogus")),
    RunConfig(synapse=SynapseConfig(rule="bogus")),
    RunConfig(synapse=SynapseConfig(tie_policy="bogus")),
])
def test_invalid_rejected(cfg):
    with pytest.raises(ValueError):
        validate_config(cfg)

def test_hash_stable_and_sensitive(tmp_path):
    a, b = RunConfig(), RunConfig()
    assert config_hash(a) == config_hash(b)
    assert config_hash(a) != config_hash(RunConfig(seed=1))
```
(plus a `load_config` TOML override round-trip test with `seed = 7`, `[synapse] rule = "nn"`.)
`tests/test_seeds.py`:
```python
import numpy as np
from stdp_patterns.seeds import seed_all

def test_seed_repeatable():
    r1 = seed_all(42); x1 = np.random.random(3)
    r2 = seed_all(42); x2 = np.random.random(3)
    assert r1.seed == r2.seed == 42
    assert np.array_equal(x1, x2)

def test_different_seed_differs():
    seed_all(1); a = np.random.random(3)
    seed_all(2); b = np.random.random(3)
    assert not np.array_equal(a, b)
```
- [ ] **Step 2: Run tests → FAIL** (modules missing).
- [ ] **Step 3: Implement `config.py` and `seeds.py`** (dataclasses, validation, hashing, TOML loader, seed helper); keep enum/string sets exact.
- [ ] **Step 4: Run `python -m pytest tests/test_config.py tests/test_seeds.py -q` → PASS.**
- [ ] **Step 5: Commit** `feat: add typed run config and deterministic seeding`.

### Task B3: Input spike-train generation (TDD)

**Files:**
- Create: `src/stdp_patterns/inputs.py`, `tests/test_inputs.py`

**Interfaces:**
- Consumes: `InputConfig`, `RunConfig` from B2.
- Produces:
  - `@dataclass(frozen=True) class InputSpikes: times_s: np.ndarray (float64 sorted); neuron_ids: np.ndarray (int32 aligned); pattern_starts_s: np.ndarray (float64 sorted); pattern_neuron_ids: np.ndarray (int32 sorted); duplicate_fraction: float`.
  - `generate_inputs(input_cfg: InputConfig, duration_s: float, dt_s: float, seed: int) -> InputSpikes` — clean-room implementation of the algorithm recorded in `02 - Code Map and Claim Ledger.md` §(c): variable-rate base Poisson process + additive constant noise, pattern windows at `pattern_frequency`, pattern spikes pasted with Gaussian jitter, optional deletion, close-spike removal/drop duplicate per `(neuron, floor(t/dt))` bin, return sorted arrays and `duplicate_fraction = dropped / total_generated`.
  - `save_inputs(spikes: InputSpikes, path: str | Path) -> None` and `load_inputs(path) -> InputSpikes` using `np.savez`/`npz` lossless round-trip.

- [ ] **Step 1: Write failing tests** `tests/test_inputs.py` with a reduced config `InputConfig(n_neurons=200, pattern_fraction=0.5, jitter_sd_ms=1.0)` and `duration_s=20.0, dt_s=1e-4, seed=3`:
```python
def test_deterministic_and_seed_sensitive():
    a = generate_inputs(cfg, 20.0, 1e-4, seed=3)
    b = generate_inputs(cfg, 20.0, 1e-4, seed=3)
    c = generate_inputs(cfg, 20.0, 1e-4, seed=4)
    assert np.array_equal(a.times_s, b.times_s) and np.array_equal(a.neuron_ids, b.neuron_ids)
    assert not (len(a.times_s) == len(c.times_s) and np.array_equal(a.times_s, c.times_s))

def test_no_duplicate_spikes_per_bin_and_rate():
    s = generate_inputs(cfg, 20.0, 1e-4, seed=3)
    bins = np.floor(s.times_s / 1e-4).astype(np.int64)
    keys = bins * cfg.n_neurons + s.neuron_ids
    assert len(np.unique(keys)) == len(keys)
    assert 0.0 <= s.duplicate_fraction < 0.05
    mean_rate = len(s.times_s) / (cfg.n_neurons * 20.0)
    assert 45.0 <= mean_rate <= 85.0

def test_pattern_neurons_and_starts():
    s = generate_inputs(cfg, 20.0, 1e-4, seed=3)
    assert len(s.pattern_neuron_ids) == round(cfg.n_neurons * cfg.pattern_fraction)
    assert len(s.pattern_starts_s) > 0
    assert np.all(np.diff(s.pattern_starts_s) > 0)
    assert np.all((s.pattern_starts_s >= 0) & (s.pattern_starts_s < 20.0))

def test_validation_and_roundtrip(tmp_path):
    with pytest.raises(ValueError):
        generate_inputs(InputConfig(pattern_fraction=-0.1), 1.0, 1e-4, seed=0)
    with pytest.raises(ValueError):
        generate_inputs(InputConfig(jitter_sd_ms=float("nan")), 1.0, 1e-4, seed=0)
    s = generate_inputs(cfg, 2.0, 1e-4, seed=0)
    save_inputs(s, tmp_path / "in.npz")
    r = load_inputs(tmp_path / "in.npz")
    assert np.array_equal(s.times_s, r.times_s) and np.array_equal(s.neuron_ids, r.neuron_ids)
    assert np.array_equal(s.pattern_starts_s, r.pattern_starts_s)
```
(Add one assertion that `np.all(np.diff(s.times_s) >= 0)` for sorted order.)
- [ ] **Step 2: Run new tests → FAIL** (module missing).
- [ ] **Step 3: Implement `inputs.py`** with vectorized NumPy (`np.random.default_rng(seed)`); validate config ranges (`0<=fraction<=1`, `jitter>=0`, `0<pattern_frequency`, positive rates/duration/dt, `min_rate <= max_rate`, every numeric field finite via `math.isfinite`); handle `pattern_fraction == 0` (empty pattern neuron array, no pattern spikes) and `deletion_fraction == 1` cleanly; drop duplicates keeping earliest time per `(neuron, binned time)`.
- [ ] **Step 4: Run `python -m pytest tests/test_inputs.py -q` → PASS.** If statistical test is flaky across seeds, keep seed fixed (3) and widen only to paper-justified bounds; record tolerance in test comment.
- [ ] **Step 5: Commit** `feat: add deterministic input spike-train generator`.

### Task B4: Neuron equations and EPSP / afterpotential probes (TDD)

**Files:**
- Create: `src/stdp_patterns/neuron.py`, `tests/test_neuron.py`

**Interfaces:**
- Consumes: `NeuronConfig` (B2).
- Produces:
  - `neuron_equations(cfg: NeuronConfig) -> str` — Brian2 equation definitions `du/dt = (A*a)/taus + (X*x-u)/taum : 1`, `dx/dt = -x/tausyn : 1`, `da/dt = -a/taus : 1` with `taum`, `taus`, `tausyn` in ms, `X = (taus/taum)**(taum/(taus-taum))`, `A = cfg.afterpotential_A`, threshold `u > T` and reset `x = 0; u = 2*T; a = 1` with `T = cfg.threshold`, `refractory = 1*ms`, method = `cfg.integrator`; constants use `cfg.tau_m_ms`, `cfg.tau_s_ms`, `cfg.tau_syn_ms`.
  - `analytic_epsp_shape(t_ms: np.ndarray, tau_m_ms: float, tau_syn_ms: float) -> np.ndarray` — normalized difference-of-exponentials `(exp(-t/tau_m)-exp(-t/tau_syn)) / max`, zero at `t=0`.
  - `probe_epsp(cfg: NeuronConfig, dt_s: float = 1e-4, duration_ms: float = 100.0) -> tuple[np.ndarray, np.ndarray]` — tiny Brian2 net: single presynaptic spike at t≈10 ms from `SpikeGeneratorGroup` onto one output neuron via `x_post += w` (`w=1`) for `epsp_mode="kernel"`, or `u_post += jump_delta_u * w` for `"jump"`; returns `(t_ms, u)` samples.
  - `probe_afterpotential(cfg: NeuronConfig, dt_s: float = 1e-4, duration_ms: float = 100.0) -> tuple[np.ndarray, np.ndarray]` — output neuron initialized at `u=2*T`, `a=1`, `x=0` with no input; returns `(t_ms, u)`.

- [ ] **Step 1: Write failing tests** `tests/test_neuron.py`:
```python
def test_kernel_epsp_shape_and_peak_time():
    t, u = probe_epsp(NeuronConfig(), dt_s=1e-4, duration_ms=100.0)
    sel = t >= 10.0  # after spike at 10 ms
    t_after, u_after = t[sel] - t[sel][0], u[sel]
    peak_idx = int(np.argmax(u_after))
    assert 4.0 <= t_after[peak_idx] <= 5.2  # analytic difference-of-exponential peak tau_m*tau_syn/(tau_m-tau_syn)*ln(tau_m/tau_syn) ~= 4.62 ms
    expected = analytic_epsp_shape(t_after, 10.0, 2.5)
    assert np.corrcoef(u_after / u_after.max(), expected)[0, 1] > 0.999

def test_afterpotential_goes_negative_and_decays():
    t, u = probe_afterpotential(NeuronConfig(), dt_s=1e-4, duration_ms=100.0)
    assert u.min() < 0.0
    assert abs(u[-1]) < 1.0  # threshold units T=500; returns near baseline within 100 ms

def test_jump_mode_has_immediate_jump():
    cfg = NeuronConfig(epsp_mode="jump", jump_delta_u=1.2)
    t, u = probe_epsp(cfg, dt_s=1e-4, duration_ms=30.0)
    sel = t >= 10.0
    assert np.max(u[sel]) >= 1.0  # jump of ~1.2 weight units visible
```
- [ ] **Step 2: Run new tests → FAIL.**
- [ ] **Step 3: Implement `neuron.py`**; use `brian2` units correctly (`ms`, `second`), Brian2 `auto` codegen (resolves to `cython` on the recorded Windows/Python 3.12 environment; `numpy` fallback when no compiler is available) and fresh device/network state inside probes; reset globals via local Network only (no leaking monitors).
- [ ] **Step 4: Run `python -m pytest tests/test_neuron.py -q` → PASS.**
- [ ] **Step 5: Commit** `feat: add neuron equations, analytic EPSP reference, and probes`.

### Task B5: STDP rules — RNN core and Δt=0 tie policies (TDD)

**Files:**
- Create: `src/stdp_patterns/synapses.py`, `tests/test_synapses.py`

**Interfaces:**
- Consumes: `SynapseConfig` (B2); `neuron.py` code strings (B4) for probe network.
- Produces:
  - `synapse_code(cfg: SynapseConfig) -> tuple[str, str, str]` returning `(model_eqs, on_pre, on_post)` for Brian2 `Synapses`: event-driven exponential traces or equivalent pending-pair logic implementing the paper's rule; `on_pre` must apply EPSP `x_post += w` before the weight update (`deltax=1`), then LTD pairing; `on_post` applies LTP pairing; weights clipped `[w_min, w_max]`. Rule `"rnn"` strictly alternates depression/potentiation per pre/post pair (first post after pre uses nearest pre; first pre after post uses nearest post; consecutive same-type spikes update the pending nearest spike only). Tie policies: `"pre_post"` (pre processed before post in same bin → potentiation by `a_plus`), `"mean_ltp_ltd"` (simultaneous pair applies `0.5*(a_plus - a_minus)`), `"no_op"` (simultaneous pair changes no weight).
  - `reference_rnn_weights(pre_times_ms: Sequence[float], post_times_ms: Sequence[float], cfg: SynapseConfig) -> tuple[np.ndarray, np.ndarray]` pure-NumPy mathematical oracle (event times sorted; weight after each event; explicit tie handling using a tolerance `1e-9 ms` to detect simultaneous events); raises `ValueError` if `rule != "rnn"`.
  - `probe_brian_weight(cfg: SynapseConfig, pre_times_ms, post_times_ms, dt_ms: float = 0.05) -> float` tiny Brian2 network (`SpikeGeneratorGroup` pre/post -> `Synapses` -> `SpikeGeneratorGroup` target accepted; if target typing blocks, drive a passive `NeuronGroup` with an exact-threshold drive) final weight.

- [ ] **Step 1: Write failing tests** `tests/test_synapses.py`:
```python
import math
from stdp_patterns.config import SynapseConfig

def expected_ltp(cfg, dt_ms): return cfg.a_plus * math.exp(-dt_ms / cfg.tau_plus_ms)
def expected_ltd(cfg, dt_ms): return cfg.a_minus * math.exp(-dt_ms / cfg.tau_minus_ms)

def test_single_ltp_and_ltd():
    cfg = SynapseConfig(w_initial=0.5)
    _, w = reference_rnn_weights([10.0], [15.0], cfg); assert w[-1] == pytest.approx(0.5 + expected_ltp(cfg, 5.0))
    _, w = reference_rnn_weights([15.0], [10.0], cfg); assert w[-1] == pytest.approx(0.5 - expected_ltd(cfg, 5.0))

def test_alternation_and_nearest():
    cfg = SynapseConfig(w_initial=0.5)
    # pre10 -> post15 (LTP 5) -> pre25 (LTD 10)
    _, w = reference_rnn_weights([10.0, 25.0], [15.0], cfg)
    assert w[-1] == pytest.approx(0.5 + expected_ltp(cfg, 5.0) - expected_ltd(cfg, 10.0))
    # pre10, pre12 -> post15 uses nearest pre12 (dt=3)
    _, w = reference_rnn_weights([10.0, 12.0], [15.0], cfg)
    assert w[-1] == pytest.approx(0.5 + expected_ltp(cfg, 3.0))
    # pre10 -> post15 -> post17 -> pre25 uses nearest post17 (dt=8)
    _, w = reference_rnn_weights([10.0, 25.0], [15.0, 17.0], cfg)
    assert w[-1] == pytest.approx(0.5 + expected_ltp(cfg, 5.0) - expected_ltd(cfg, 8.0))

def test_tie_policies():
    base = dict(w_initial=0.5)
    _, w = reference_rnn_weights([10.0], [10.0], SynapseConfig(**base, tie_policy="pre_post"))
    assert w[-1] == pytest.approx(0.5 + 2.0**-5)
    _, w = reference_rnn_weights([10.0], [10.0], SynapseConfig(**base, tie_policy="mean_ltp_ltd"))
    assert w[-1] == pytest.approx(0.5 + 0.5 * (2.0**-5 - 0.85 * 2.0**-5))
    _, w = reference_rnn_weights([10.0], [10.0], SynapseConfig(**base, tie_policy="no_op"))
    assert w[-1] == pytest.approx(0.5)

def test_bounds_clip():
    hi = SynapseConfig(w_initial=0.999, w_max=1.0)
    _, w = reference_rnn_weights([10.0], [15.0], hi); assert w[-1] == 1.0
    lo = SynapseConfig(w_initial=0.001, w_min=0.0)
    _, w = reference_rnn_weights([15.0], [10.0], lo); assert w[-1] == 0.0

def test_brian_matches_reference_for_separated_spikes():
    cfg = SynapseConfig(w_initial=0.5)
    pre, post = [10.0, 25.0], [15.0]
    _, w = reference_rnn_weights(pre, post, cfg)
    assert probe_brian_weight(cfg, pre, post) == pytest.approx(w[-1], abs=2e-3)
```
Also test non-rnn rule raises in `reference_rnn_weights`, and empty pre/post returns initial weight. `test_brian_matches_reference_for_separated_spikes` is slow-marked if needed.
- [ ] **Step 2: Run tests → FAIL.**
- [ ] **Step 3: Implement `synapses.py`** pure oracle first (sort events by `(time, kind)`; maintain pending pre time and pending post time; on pre: if pending post exists apply `-a_minus*exp(-(t-pre? post)/tau_minus)` and clear pending post, then set pending pre=t; on post: if pending pre exists apply `+a_plus*exp(-(t-post? pre)/tau_plus)` and clear pending pre, then set pending post=t — verify tie semantics against tests), then Brian2 `synapse_code` and `probe_brian_weight`. Document in module docstring the tie handling and that event order is realized with explicit scheduling if needed.
- [ ] **Step 4: Run `python -m pytest tests/test_synapses.py -q` → PASS.**
- [ ] **Step 5: Commit** `feat: add RNN STDP oracle, Brian2 synapse code, and tie policies`.

### Task B6: Metrics (TDD)

**Files:**
- Create: `src/stdp_patterns/metrics.py`, `tests/test_metrics.py`

**Interfaces:**
- Consumes: `02 - Code Map and Claim Ledger.md` §(d) metric definitions.
- Produces:
  - `@dataclass(frozen=True) class BehaviorSummary: hit_rate: float; false_alarm_count: int; mean_latency_ms: float; n_output_spikes: int; n_pattern_windows: int; success: bool`.
  - `evaluate_behavior(output_spike_times_s, pattern_starts_s, pattern_duration_s, eval_start_s, eval_end_s) -> BehaviorSummary`: use only output spikes and pattern windows in `[eval_start_s, eval_end_s)`; a hit window is a pattern start with ≥1 output spike in `[start, start+pattern_duration_s)`; `hit_rate = hit_windows / n_pattern_windows`; `false_alarm_count =` output spikes outside every pattern window; latency for each hit = first spike time minus window start in ms, `mean_latency_ms` mean over hit windows (`float("nan")` if zero hits); `success = hit_rate > 0.98 and false_alarm_count == 0 and 0 < mean_latency_ms < 10.0`; raise `ValueError` if no pattern windows in evaluation range.
  - `success_criterion` constants `HIT_RATE_MIN = 0.98`, `MAX_MEAN_LATENCY_MS = 10.0`.

- [ ] **Step 1: Write failing tests** `tests/test_metrics.py`:
```python
def test_perfect_behavior():
    starts = np.array([0.0, 10.0, 20.0])
    out = np.array([0.005, 10.002, 20.009])
    s = evaluate_behavior(out, starts, 0.05, 0.0, 30.0)
    assert s.hit_rate == 1.0 and s.false_alarm_count == 0
    assert s.mean_latency_ms == pytest.approx((5.0 + 2.0 + 9.0) / 3.0)
    assert s.success is True

def test_miss_and_false_alarm():
    starts = np.array([0.0, 10.0])
    out = np.array([0.005, 10.100])  # second is outside 50 ms pattern window
    s = evaluate_behavior(out, starts, 0.05, 0.0, 20.0)
    assert s.hit_rate == pytest.approx(0.5)
    assert s.false_alarm_count == 1 and s.success is False

def test_eval_window_excludes_early_spikes():
    starts = np.array([0.0, 10.0])
    out = np.array([0.001, 10.004])
    s = evaluate_behavior(out, starts, 0.05, 5.0, 20.0)
    assert s.n_pattern_windows == 1 and s.hit_rate == 1.0 and s.false_alarm_count == 0

def test_no_hits_and_no_windows():
    s = evaluate_behavior(np.array([]), np.array([0.0]), 0.05, 0.0, 10.0)
    assert s.hit_rate == 0.0 and np.isnan(s.mean_latency_ms) and s.success is False
    with pytest.raises(ValueError):
        evaluate_behavior(np.array([]), np.array([50.0]), 0.05, 0.0, 10.0)
```
- [ ] **Step 2: Run tests → FAIL.**
- [ ] **Step 3: Implement `metrics.py`**; note in docstring that definitions mirror upstream `run_simulation.py` lines (claim ledger row `CL-METRICS-1`), including `eval_end = min(duration/3, 150)` default at call sites.
- [ ] **Step 4: Run `python -m pytest tests/test_metrics.py -q` → PASS.**
- [ ] **Step 5: Commit** `feat: add behavior metrics and success criterion`.

### Task B7: Network build + runner manifest (TDD)

**Files:**
- Create: `src/stdp_patterns/network.py`, `src/stdp_patterns/runner.py`, `tests/test_network.py`
- Create: `src/stdp_patterns/figures.py` (minimal plot helpers; extended in B10)

**Interfaces:**
- Consumes: B2 config/seeds, B3 `InputSpikes`, B4 neuron equations, B5 `synapse_code`, B6 metrics.
- Produces:
  - `@dataclass(frozen=True) class SimulationResult: output_spike_times_s: np.ndarray; final_weights: np.ndarray; input_spike_count: int; input_neuron_ids: np.ndarray; input_spike_times_s: np.ndarray`.
  - `run_simulation(cfg: RunConfig, spikes: InputSpikes) -> SimulationResult` — builds `SpikeGeneratorGroup(cfg.input.n_neurons, spikes.neuron_ids, spikes.times_s * second)`; output `NeuronGroup(1, model=neuron_equations(cfg.neuron), threshold='u > T', reset='x = 0; u = 2*T; a = 1', refractory=1*ms, method=cfg.neuron.integrator)`; `Synapses(inputs, output, model=..., on_pre=..., on_post=..., method=cfg.neuron.integrator)` with one-to-one connections, `w = cfg.synapse.w_initial`; `SpikeMonitor` on output; `StateMonitor` not required for all runs (optional flag); run `duration_s * second`; return sorted output spike times and `np.asarray(synapses.w)` final weights.
  - `run_config_and_save(config_path: str | Path, out_dir: str | Path, preset: str = "reduced") -> Path` — loads config, seeds via `seed_all`, validates, generates inputs, runs simulation, saves `output_spikes.npy`, `final_weights.npy`, `inputs.npz`, `summary.json` (metrics from `evaluate_behavior` for the default evaluation window), and `manifest.json` with keys `git_sha`, `config_hash`, `seed`, `preset`, `packages` (numpy, brian2, matplotlib, python), `created_at`, `wall_time_s`, `command`. Cache: if `manifest.json` exists with same `config_hash`, skip run and return existing path. CLI: `python -m stdp_patterns.runner --config PATH --out DIR [--preset reduced|paper]`.
  - `figures.py`: `save_epsp_figure(cfg, out_path)` side-by-side kernel probe vs analytic shape PNG; more added in B10.

- [ ] **Step 1: Write failing tests** `tests/test_network.py`:
```python
def test_tiny_smoke_run_and_determinism(tmp_path):
    small = RunConfig(
        seed=11, dt_s=1e-4, duration_s=0.2,
        input=InputConfig(n_neurons=4, pattern_fraction=0.5, pattern_frequency=0.25,
                          pattern_duration_ms=20.0, jitter_sd_ms=0.0),
        synapse=SynapseConfig(w_initial=0.475))
    spikes = InputSpikes(times_s=np.array([0.01, 0.02], dtype=np.float64),
                         neuron_ids=np.array([0, 1], dtype=np.int32),
                         pattern_starts_s=np.array([0.01]), pattern_neuron_ids=np.array([0, 2], dtype=np.int32),
                         duplicate_fraction=0.0)
    r1 = run_simulation(small, spikes); r2 = run_simulation(small, spikes)
    assert np.array_equal(r1.output_spike_times_s, r2.output_spike_times_s)
    assert np.allclose(r1.final_weights, r2.final_weights)
    assert np.all((r1.final_weights >= small.synapse.w_min) & (r1.final_weights <= small.synapse.w_max))

def test_runner_writes_manifest_and_results(tmp_path):
    # write a tiny TOML config (duration_s=0.1, n_neurons=4) and run run_config_and_save
    out = run_config_and_save(cfg_path, tmp_path, preset="reduced")
    manifest = json.loads((out / "manifest.json").read_text())
    for key in ["git_sha", "config_hash", "seed", "preset", "packages", "created_at", "wall_time_s", "command"]:
        assert key in manifest
    assert (out / "summary.json").exists() and (out / "output_spikes.npy").exists()
```
- [ ] **Step 2: Run tests → FAIL.**
- [ ] **Step 3: Implement `network.py`, `runner.py`, minimal `figures.py`.** Set Brian2 clock per run (`defaultclock.dt = cfg.dt_s * second` via local `Clock` passed to objects to avoid global leakage); use `set_device` only if needed; leave Brian2 `auto` codegen target (`cython` on the recorded Windows/Python 3.12 environment; `numpy` fallback when no compiler is available); no plotting inside simulation.
- [ ] **Step 4: Run `python -m pytest tests/test_network.py -q` → PASS.**
- [ ] **Step 5: Commit** `feat: add network builder, experiment runner, and manifests`.

### Task B8: Reference fetch + parity probe + configs (M2)

**Files:**
- Create: `scripts/fetch_reference.py`, `experiments/configs/reduced_baseline.toml`, `experiments/configs/paper_baseline.toml`, `scripts/reproduce/run_reduced.py`, `docs/deviation_log.md`, `docs/method_notes.md`, `docs/claim_ledger.md`
- Modify: `.gitignore` (ensure `reference/`, big `results/` ignored)

**Interfaces:**
- Consumes: upstream pinned commit; B7 runner.
- Produces: fetched read-only reference at `reference/Hathway-Goodman-2018`; two run configs; first parity notes and deviation log.

- [ ] **Step 1: Create `scripts/fetch_reference.py`** — git clone `https://github.com/ReScience-Archives/Hathway-Goodman-2018.git` into `reference/Hathway-Goodman-2018` if absent, `git checkout b97268d7880b05a1ef67900b60e537f356f5194e`, assert `HEAD == pinned`, refuse to modify files (error if existing checkout has dirty changes).
- [ ] **Step 2: Run fetch script** → verify directory exists and HEAD SHA matches pinned.
- [ ] **Step 3: Write `experiments/configs/paper_baseline.toml`** with paper-standard values (n_neurons=2000, pattern_fraction=0.5, pattern_duration_ms=50, pattern_frequency=0.25, jitter_sd_ms=1, deletion_fraction=0, mean_rate_hz=64, neuron defaults, synapse defaults w_initial=0.475, dt_s=1e-4, duration_s=450.0, seed=0). Write `reduced_baseline.toml` with n_neurons=200, duration_s=20.0, same dt/rates else (runtime benchmarked in Step 5; if a reduced local run exceeds 10 min, lower `n_neurons` to 100 and record the reduction in `docs/deviation_log.md`, never change dt below requirement).
- [ ] **Step 4: Write `scripts/reproduce/run_reduced.py`** — calls `run_config_and_save("experiments/configs/reduced_baseline.toml", "results/reduced_baseline", preset="reduced")`, generates EPSP figure via `save_epsp_figure`, prints summary JSON to stdout.
- [ ] **Step 5: Run reduced reproduction** with venv; record wall time in `docs/method_notes.md` and `docs/deviation_log.md`; if runtime >10 min apply Step 3 downscale rule and rerun. Acceptance: `results/reduced_baseline/manifest.json` and `summary.json` exist; run completes without error.
- [ ] **Step 6: Attempt reference baseline run (separate env if possible)** — follow `reference/Hathway-Goodman-2018/code/README.md`: try `figure_1.py` / `figure_2.py` in an isolated env (conda/py3.6 pins) saving log; if blocked on Windows/Python version, record exact failure + fallback code-level parity table comparing equations, constants, reset rule, STDP trace update, metric definitions between upstream and our modules. Write findings in `docs/deviation_log.md` and `docs/method_notes.md`.
- [ ] **Step 7: Seed `docs/claim_ledger.md`** with claim IDs mapped to implemented modules/tests/configs (copy IDs from vault `02 - Code Map and Claim Ledger.md`, mark `status=implemented/tested/planned`). Commit all named files: `feat: add reference fetch, configs, and reduced reproduction scaffold`.
- [ ] **Step 8: Push to origin.**

### Task B9: NN and ATA learning rules (ablation support)

**Files:**
- Modify: `src/stdp_patterns/synapses.py`, `tests/test_synapses.py`

**Interfaces:**
- Produces: `rule="nn"` (standard nearest-neighbor: every pre spike contributes LTD using decayed last post trace, every post spike contributes LTP using decayed last pre trace; no alternation reset) and `rule="ata"` (all-to-all trace accumulation) supported by `reference_weight_trajectory(pre_times_ms, post_times_ms, cfg)` (new name covering all rules; keep `reference_rnn_weights` as alias for `rule="rnn"`) and by `synapse_code(cfg)` / `probe_brian_weight`.

- [ ] **Step 1: Write failing tests** in `tests/test_synapses.py`:
```python
def test_rules_differ_on_alternating_sequence():
    pre, post = [10.0, 25.0], [15.0]
    base = dict(w_initial=0.5)
    w_rnn = reference_weight_trajectory(pre, post, SynapseConfig(**base, rule="rnn"))[1][-1]
    w_nn = reference_weight_trajectory(pre, post, SynapseConfig(**base, rule="nn"))[1][-1]
    w_ata = reference_weight_trajectory(pre, post, SynapseConfig(**base, rule="ata"))[1][-1]
    assert w_rnn == pytest.approx(0.5 + 2.0**-5 * math.exp(-5 / 16.8) - 0.85 * 2.0**-5 * math.exp(-10 / 33.7))
    assert w_nn != pytest.approx(w_rnn)
    assert w_ata != pytest.approx(w_nn)

def test_brian_matches_reference_for_nn_and_ata():
    for rule in ("nn", "ata"):
        cfg = SynapseConfig(w_initial=0.5, rule=rule)
        _, w = reference_weight_trajectory([10.0, 25.0], [15.0], cfg)
        assert probe_brian_weight(cfg, [10.0, 25.0], [15.0]) == pytest.approx(w[-1], abs=2e-3)
```
- [ ] **Step 2: Run tests → FAIL** (missing `reference_weight_trajectory`/rules).
- [ ] **Step 3: Implement** NN/ATA in pure oracle + Brian2 code variants; keep RNN tests green.
- [ ] **Step 4: Run full test suite** `python -m pytest -q` → PASS.
- [ ] **Step 5: Commit** `feat: add NN and ATA STDP ablations`.

### Task B10: Reduced reproduction figures + paper-vs-ours comparison (M2)

**Files:**
- Modify: `src/stdp_patterns/figures.py`, `scripts/reproduce/run_reduced.py`
- Create: `docs/figure_map.md`
- Tests: `tests/test_figures.py`

**Interfaces:**
- Consumes: `SimulationResult`, `InputSpikes`, `BehaviorSummary`, probe outputs from B4/B5/B7/B8.
- Produces: `save_comparison_figures(results_dir, out_dir) -> list[Path]` generating: (1) EPSP kernel vs analytic; (2) learning-rule comparison (synthetic pre/post sequence, ATA/NN/RNN via pure oracle); (3) latency/last-window raster summary + weight snapshot from a simulation result; (4) manifest summary panel. Each figure saved PNG at 150 dpi; figure-to-claim mapping table in `docs/figure_map.md`.

- [ ] **Step 1: Write failing tests** `tests/test_figures.py`: call `save_comparison_figures` on the tiny `results/reduced_baseline` (or `tmp_path` fixture results generated from tiny run), assert returned paths exist, are non-empty PNGs, and figure filenames match expected set.
- [ ] **Step 2: Run tests → FAIL.**
- [ ] **Step 3: Implement plotting helpers** with Matplotlib Agg backend (no display), no global style leaks; label panels with claim IDs from `docs/claim_ledger.md`.
- [ ] **Step 4: Run `python -m pytest tests/test_figures.py -q` → PASS; then run `run_reduced.py` to regenerate figures.** Record figure files + claim mapping in `docs/figure_map.md`.
- [ ] **Step 5: Commit** `feat: add reduced-reproduction comparison figures`.

### Task B11: Determinism hardening and portability (M3)

**Files:**
- Modify: `src/stdp_patterns/seeds.py`, `src/stdp_patterns/network.py`, `src/stdp_patterns/runner.py`
- Create: `tests/test_determinism.py`, `docs/environment.md`
- Modify: `README.md` (Quickstart + environment), `constraints.txt` (generated `pip freeze`)

**Interfaces:**
- Produces: determinism contract documented in `docs/method_notes.md` (deterministic within recorded environment/platform; cross-platform bitwise equality not claimed); `seed_all` covers NumPy legacy + Generator path, Brian2, and Numba; runner uses it for every run; environment doc records Python version, OS, package versions, codegen target.

- [ ] **Step 1: Write failing test** `tests/test_determinism.py`:
```python
def test_same_seed_same_summary_twice_in_process():
    cfg = RunConfig(seed=5, dt_s=1e-4, duration_s=0.2, input=InputConfig(n_neurons=4, jitter_sd_ms=0.0),
                    synapse=SynapseConfig(w_initial=0.475))
    spikes = generate_inputs(cfg.input, cfg.duration_s, cfg.dt_s, cfg.seed)
    r1 = run_simulation(cfg, spikes); r2 = run_simulation(cfg, spikes)
    assert np.array_equal(r1.output_spike_times_s, r2.output_spike_times_s)
    assert np.allclose(r1.final_weights, r2.final_weights, atol=0.0)
```
plus a test that `seed_all(0)` called twice yields the same `SeedRecord` and identical `np.random.random()` and that two different seeds differ.
- [ ] **Step 2: Run → FAIL if any leak exists (e.g., Brian2 global state / generator not reseeded).**
- [ ] **Step 3: Fix root causes** — use explicit local `Clock` per simulation or reset `defaultclock.dt`, create explicit `np.random.Generator` from seed in inputs, call `seed_all` in runner; record fixes in `docs/deviation_log.md`.
- [ ] **Step 4: Run full suite** `python -m pytest -q` → PASS; verify twice.
- [ ] **Step 5: Write `docs/environment.md` and update README Quickstart**, regenerate `constraints.txt` via `.venv\Scripts\python -m pip freeze > constraints.txt`. Commit `fix: harden determinism and document environment`. Push.

### Task B12: Execute pre-registered extension experiments (M4)

**Files:**
- Create: `experiments/configs/E*_*.toml`, `scripts/reproduce/run_experiment.py`, `results/E*/...`, `docs/experiments_report.md`
- Tests: `tests/test_experiment_configs.py`

**Interfaces:**
- Consumes: Task A7 `05 - Contribution Thesis and Experiment Plan.md` GO routes (at most 3: `E1`, `E2`, `E3`) with exact configs/hypotheses/success criteria; B7 runner, B9 rules, B10 figures.
- Produces: for each GO experiment — config file(s), executed manifests/results, summary table, a `### E<k>` section in `docs/experiments_report.md` stating hypothesis, pre-registered criterion, observed result, verdict (supported / not supported / inconclusive), limitations. If a GO route later proves infeasible (blocks compile, runtime out of budget), record exact blocker and mark `STOPPED — infeasible` with evidence; do not silently drop.

- [ ] **Step 1: Translate each GO route from vault `05` into one or more TOML configs** named `E1_<slug>.toml`, `E2_<slug>.toml`, `E3_<slug>.toml` covering its conditions/seeds/reps; add `tests/test_experiment_configs.py` that loads each with `load_config`, runs `validate_config`, and asserts the pre-registered seed list/count matches `ExperimentSpec`.
- [ ] **Step 2: Run tests → PASS.**
- [ ] **Step 3: Implement `scripts/reproduce/run_experiment.py`** — loops seeds/reps from config, calls runner (skips cache hits), aggregates into `results/E<k>/summary.csv` + `summary.json`, prints pre-registered comparison vs criterion; no manipulation of results.
- [ ] **Step 4: Run reduced-preset conditions locally for every GO experiment**; record wall times; any condition projected >2 h local is marked for cluster script instead and documented (do not launch unapproved long runs).
- [ ] **Step 5: Write `docs/experiments_report.md` sections** with numbers linked to manifests; update vault `05` note with observed outcomes if the user wants (or link from note to report). For each experiment, complete the verdict even if negative/infeasible.
- [ ] **Step 6: Commit** `feat: add pre-registered extension experiment configs and reports` and results summary files; push.

### Task B13: Packaging, publication artifacts, fresh-clone verification (M5)

**Files:**
- Modify: `README.md`, `docs/claim_ledger.md`, `docs/deviation_log.md`, `docs/method_notes.md`
- Create: `LICENSE` (GPL-3.0), `CITATION.cff`, `docs/results_summary.md`, `docs/contribution.md`, `scripts/reproduce/README.md`

**Interfaces:**
- Produces: public-ready repo with Quickstart, results-vs-paper tables, contribution statement, AI-use disclosure, license/citation metadata; verified fresh-clone reproduction instructions.

- [ ] **Step 1: Finalize README** sections: What this is (clean-room replication + extension of Hathway & Goodman 2018 / Masquelier 2008); Attribution & relation to archived upstream; Quickstart (venv, pip install, fetch reference, run reduced, pytest); Results vs original (table generated from manifests only); Contribution (link to experiment report; list STOP routes + reasons in one line each); Repository map; Limitations; AI-use disclosure; License & citation.
- [ ] **Step 2: Add `LICENSE` (GPL-3.0 full text), `CITATION.cff`, and `docs/contribution.md`** (thesis, novelty audit summary, multi-route GO/STOP table with reasons, link to `experiments_report.md`); note docs license CC-BY-4.0 in README. Ensure README clearly says repo is not a fork and not affiliated with original authors.
- [ ] **Step 3: Fill `docs/results_summary.md`** automatically or by hand from `results/**/manifest.json` + `summary.json` (no hand-typed numbers; cite manifest paths).
- [ ] **Step 4: Fresh-clone verification** — clone repo (or copy) into a temp directory outside vault, create new venv, `pip install -e ".[dev]"`, `python -m pytest -q`, run `scripts/reproduce/run_reduced.py` with `--out` temp directory; confirm figures/manifests generated. Record command log in `docs/results_summary.md`. If fresh clone fails, fix and repeat.
- [ ] **Step 5: Commit** `docs: finalize public README, license, citation, and results summary`; **push**; report to user. Do not create GitHub release/Zenodo/paper draft without user confirmation; list them as next actions.

---

## Execution notes

- Totals: 7 Phase A tasks (research artifacts) + 13 Phase B tasks (code milestones M0–M5).
- Interface names are canonical across tasks: `RunConfig`, `InputConfig`, `NeuronConfig`, `SynapseConfig`, `InputSpikes`, `BehaviorSummary`, `SimulationResult`, `config_hash`, `validate_config`, `load_config`, `seed_all`, `generate_inputs`, `save_inputs`/`load_inputs`, `neuron_equations`, `analytic_epsp_shape`, `probe_epsp`, `probe_afterpotential`, `synapse_code`, `reference_rnn_weights`, `reference_weight_trajectory`, `probe_brian_weight`, `evaluate_behavior`, `run_simulation`, `run_config_and_save`, `save_comparison_figures`.
- Any deviation discovered during implementation goes in `docs/deviation_log.md` (code) and the relevant vault note (analysis) before changing tests.
