# Route Status and Contingency Report

**Project:** STDP Pattern Replication — Full Research Contribution
**Plan:** `docs/superpowers/plans/2026-12-17-stdp-replication-contribution.md`
**Spec:** `docs/superpowers/specs/2026-12-17-stdp-replication-contribution-design.md`
**Report owner:** controller (updated after every task/lane; this is a living document)
**Last update:** 2026-12-17 (mid Phase A execution)

---

## 1. Why this report exists

The user requires **both-way reporting**: for every route we must be able to state
- **Right way:** what worked, the evidence, and how the route continues;
- **Wrong way:** what failed or is limited, why, what fallback was used, and where the route goes next (or why it stops).

No route may be left half-done or silently dropped. Every started route ends as one of:
`DONE — positive`, `DONE — negative/limited`, `IN PROGRESS`, `STOPPED — evidenced reason`.
Rows below are updated as agents return results.

---

## 2. Status board (as of last update)

### Phase A — research analysis

| Task | Route | Status | Right-way evidence | Wrong-way / limits | Next |
|---|---|---|---|---|---|
| A1 | Reading notes — Masquelier 2008 | DONE + review ✅; fix round 1 IN PROGRESS | Commit `e62ee5e` adds `README.md` + `00 - Reading Notes - Masquelier 2008.md`; DOI `10.1371/journal.pone.0001377` verified via Crossref + doi.org; all parameter rows anchored; reviewer re-derived `X=4^(4/3)`, `A=-3T`, weight-drift check and confirmed; spec compliant | Original MATLAB source unavailable (only on request) → exact original spike trains not independently reproduced; H&G row in Verified sources lacked DOI (reviewer Important #1) → fixer verifying/deferring to A2; PLOS page-anchor spot-check not done | Await fix commit → scoped re-review; carry derived-constant caveat to A2 |
| A2 | Reading notes — Hathway & Goodman 2018 + code map/claim ledger | PENDING | — | — | Dispatch after A1 fix clears |
| A3 | Reviewer-lens assessments | PENDING | — | — | After A2 |
| A4 | 8-lane literature swarm | lanes 1–5, 7, 8 DONE; lane 6 IN PROGRESS | Seven lanes returned verified sources (10/10 each for lanes 1–5,7; 14 prior-work items lane 8); lane 2 adds 14 DOI-verified works (10 delivered + 4 extras) | See lane failures table §3 | Await lane 6, then A4 implementer compiles `03`; A5 verifies every identifier again before entry |
| A5 | Citation verification gate | PENDING | — | — | After A4 |
| A6 | Novelty audit note | DRAFT INPUT from lane 8 | OpenAlex/S2 cited-by counts: Masquelier 2008 ~381/331; H&G 2018 only 2 citations | Unauthenticated GitHub code search unavailable → "no port exists" claims are search-bounded; ORNL 2026 GPU example + Danesh & Valizadeh Dec 2026 reduced reproduction are overlap risks; full text of Devan/Danesh preprints not read | A6 implementer expands lane-8 file, records bounded claims; A7 prefers routes still new |
| A7 | Multi-route decision matrix + thesis + pre-registration | PENDING | — | — | After A5/A6 |

### Phase B — code

Not started. Tasks B1–B13 pending, gated behind Phase A plan order.

### Literature lane detail

| Lane | Topic | Status | Verified | Best evidence | Limits |
|---|---|---|---|---|---|
| 1 | STDP rules & stability | DONE | 10/10 (5 negative/contradiction findings) | Hathway & Goodman 2018 (direct RNN/NN/ATA evidence); Morrison, Diesmann & Gerstner 2008 (rule taxonomy) | Semantic Scholar HTTP 429; OpenAlex noisy; Clopath 2010 abstract/metadata only; no simulations re-run |
| 2 | Spiking pattern recognition & temporal coding | DONE | 10/10 delivered + 4 extras DOI-verified | Masquelier et al. 2008 baseline + Fig. 7 failure boundaries; Masquelier & Kheradpisheh 2018 (multi-pattern optimality/stability limits); extras: Safa 2022, Gautam & Kohno 2023, Vieth & Triesch 2025, Demin 2021 | Vigneron & Martinet 2020 HAL-blocked → abstract-level claims only; no primary audio STDP source; Humble 2012 & Dong 2023 relied on OpenAlex + doi.org after Crossref 429 |
| 3 | Neuromorphic / event-driven | DONE | 10/10 (1 negative) | Gautam & Kohno 2023 (on-chip Masquelier-style detection); Cojocaru et al. 2026 (timestep discretization) | Most hardware sources abstract-level only; Crossref rate-limited 5 checks → covered via OpenAlex + doi.org |
| 4 | Learning theory & statistics | DONE | 10/10 | Masquelier 2018 (SNR/sample-efficiency baseline); Dexheimer et al. 2025 (finite-time convergence) | Paywalled full methods not read; OpenAlex free budget exhausted; numeric/theorem details from abstracts/PMC/proceedings — verify constants before use |
| 5 | Cognitive sequence learning | DONE | 10/10 | Liu et al. 2019 Cell (50 ms factorized sequence code); Yaron et al. 2012 Neuron (single-neuron sequence sensitivity); negatives: Simor 2019, Duncan 2025 | Circuit-level modeling skipped; over-extrapolation risk from single-neuron STDP to cognitive learning |
| 6 | Numerical methods & simulator reproducibility | IN PROGRESS | — | — | — |
| 7 | Replication science & open publishing | DONE | 10/10 (2 negative/contrast) | ReScience C write page; Manninen et al. 2018; negative: Blanco et al. 2020 | ReScience C submission route conflict between live write page and ReadTheDocs → confirm with editors; 4 candidates screened out; NAP/ACM pages bot-blocked → Crossref+arXiv/excerpts |
| 8 | Novelty audit | DONE | 14 prior-work items | 381/331 citations for Masquelier 2008; H&G 2018 only 2 citations; no cross-simulator/ANNarchy/event-driven exact/hyperpolarization ablation found (search-bounded) | ORNL 2026 `examples/masquelier_2008` GPU port + Danesh & Valizadeh Dec 2026 reduced-setting reproduction are overlap risks; no code run; full preprint text not read |

---

## 3. Wrong-way handling and fallbacks (what actually happened)

| Lane/task | What failed / limited | Diagnosis | Fallback used | Effect on route |
|---|---|---|---|---|
| Lane 1 | Semantic Scholar bulk search HTTP 429; OpenAlex noisy | Rate limits / metadata quality | Crossref + exact-title lookups | Sources verified; no change to route |
| Lane 2 | Vigneron & Martinet 2020 blocked by HAL; Humble 2012 and Dong 2023 Crossref 429 | Source access / API throttling | Abstract-level flag for HAL paper; OpenAlex + doi.org handle verification + Crossref bibliographic hit | 10/10 delivered sources verified; weak items marked for full-text check before citing |
| Lane 3 | Crossref rate-limited 5 DOI checks | API throttling | OpenAlex + doi.org checks | 10/10 verified; hardware details still need full-text check before citing in thesis |
| Lane 4 | OpenAlex free budget exhausted; paywalls | API quota; paywalls | Crossref/doi.org/PMC/proceedings | 10/10 verified; constants flagged "verify before using as replication target" |
| Lane 5 | Full-text/circuit modeling not done | Time/scope | Abstract + metadata + summaries | 10/10 verified; extrapolation risk logged in A7 devil's-advocate check |
| Lane 7 | ReScience C submission guidance conflict (live write page vs ReadTheDocs `resciencec.theoj.org` unresolved on 2026-12-17); NAP/ACM bot-blocked | Site inconsistency / bot protection | Direct write-page fetch; Crossref + indexed excerpts/arXiv | Route decision: publish repo + technical report first; ReScience C submission only if scope fits their replication-only track; confirm route with editors |
| Lane 8 | Unauthenticated GitHub code search unavailable; could not run ORNL/mehranfaraji examples; Devan/Danesh preprints not fully read | Access limits | Web/GitHub public searches; OpenAlex/S2 citation pulls | Novelty claims will be phrased search-bounded with dates/queries; A7 down-weights generic "first port" routes, favors cross-simulator, hyperpolarization ablation, event-driven exact-spike, deterministic dt×frequency×seed factorial routes |
| A1 | Original MATLAB source not obtained; RNG/tie/threshold details absent from 2008 paper | Paper only points to code on request | Explicitly listed as Open questions; derived constants labeled as Brian2 mapping to confirm in A2 | A2 must confirm `tau_syn`, `X`, `A=-3T` against H&G code; no silent assumptions |
| A1 review | Important: H&G cited under Verified sources without DOI verification | Constraint compliance | Fixer verifying `10.5281/zenodo.1327348` or deferring label to A2 | If DOI verification fails/blocked → relabel "deferred to A2"; route continues either way |

---

## 4. Reporting contract for every route (used from here on)

When any task/lane reports, the controller logs in this report and in the SDD ledger:
1. **Route + date + owner/session**
2. **Status:** DONE positive / DONE negative-limited / IN PROGRESS / STOPPED evidenced reason
3. **Attempted:** commands/queries/sources used
4. **Right-way line:** evidence it worked + next step
5. **Wrong-way line:** what failed or limited + diagnosis + fallback or STOP reason
6. **Verification:** DOI/command/test output (or why unverifiable), with file paths

If a route goes wrong: apply fallback if one exists; otherwise mark STOPPED with the
evidence, record the remaining gap, and route around it. No silent drops.
If a route goes right: state the evidence and the next dependent task; don't claim
success beyond what was executed.

---

## 5. Reports and artifacts already produced

- `Research/STDP Replication/README.md` (A1 index)
- `Research/STDP Replication/00 - Reading Notes - Masquelier 2008.md` (A1, commit `e62ee5e`)
- Scratch lane files: `.superpowers/sdd/2026-12-17-stdp-replication-contribution/lane-1..8.md`
- A1 report + review: `.superpowers/sdd/.../task-A1-report.md`, `review-fbdad3a..e62ee5e.diff`
- Execution ledger: `.superpowers/sdd/2026-12-17-stdp-replication-contribution/progress.md`

## 6. Next update triggers

- A1 fix round commit + scoped re-review result;
- lanes 2 and 6 completion;
- A2–A7 completion;
- any STOP route or failed verification.
