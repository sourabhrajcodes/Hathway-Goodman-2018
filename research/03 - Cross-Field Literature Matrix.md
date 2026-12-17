# Cross-Field Literature Matrix — Verified

- **Retrieval date:** 2026-12-17 (all 8 lanes).
- **Verification gate:** Task A5, 2026-12-17 — every source identifier was independently resolved and matched against authoritative metadata (Crossref, OpenAlex, DataCite, doi.org Handle API, arXiv API, GitHub REST API, direct page fetches); lane-reported verification flags were not trusted and have been replaced by A5 evidence lines on every source entry.
- **Total candidate records:** 88 — Lanes 1–7 contribute 74 source records (10 + 14 + 10 + 10 + 10 + 10 + 10) and Lane 8 contributes 14 prior-work items (P1–P14).
- **Verified outcome:** 84 records carry sources → **85 unique verified works/artifacts** (77 DOI-bearing works + 8 URL/repository sources); **0 excluded** for verification failure; 1 audit-only item with no bibliographic source (L8-P4); deduplicated: 5 records (3 fully: L2-E02, L8-P1, L8-P2; 2 partially: L8-P12, L8-P13), 6 duplicate source instances merged.
- **Compilation note:** Lane extractions (WHY/HOW/WHAT, relevance, limitation, idea, search logs) are preserved with headings demoted one level; A5 added the verification lines, dedup stubs, synthesis header and `Excluded sources` section. Raw evidence is in `.superpowers/sdd/2026-12-17-stdp-replication-contribution/a5-verification.json` (untracked scratch).

## Table of Contents

1. [Verification and synthesis](#verification-and-synthesis)
2. Lane 1 — STDP learning rules and stability (10)
3. Lane 2 — Spiking pattern recognition and temporal coding (14; 13 unique + 1 merged duplicate)
4. Lane 3 — Neuromorphic and Event-Driven STDP Implementation (10)
5. Lane 4 — Learning Theory and Statistics for STDP Pattern Detection (10)
6. Lane 5 — Cognitive Science of Sequence and Statistical Learning (10)
7. Lane 6 — Numerical methods and simulator reproducibility (10)
8. Lane 7 — Replication science and open publishing (10)
9. Lane 8 — Novelty audit: STDP repeating-pattern replication (Masquelier et al. 2008 / Hathway & Goodman 2018) (P1–P14)
10. [Excluded sources](#excluded-sources)

---

## Verification and synthesis

**Gate:** Task A5 (2026-12-17). Every source identifier in this matrix was independently resolved and matched against authoritative metadata; lane-reported verification flags were not trusted.

### 1. Lane counts (A5, 2026-12-17)

| Lane | Topic | Retrieved | Verified unique sources | Deduplicated | Excluded |
|---|---|---:|---:|---|---|
| 1 | STDP learning rules and stability | 10 | 10 | 0 | 0 |
| 2 | Spiking pattern recognition and temporal coding | 14 (10 delivered + 4 extras) | 13 (10 delivered + E-01, E-03, E-04) | 1 (E-02 → merged into Lane 3 §8) | 0 |
| 3 | Neuromorphic and event-driven STDP implementation | 10 | 10 | 0 (canonical home of Gautam & Kohno 2023) | 0 |
| 4 | Learning theory and statistics for STDP pattern detection | 10 | 10 | 0 | 0 |
| 5 | Cognitive science of sequence and statistical learning | 10 | 10 | 0 | 0 |
| 6 | Numerical methods and simulator reproducibility | 10 | 10 | 0 (canonical home of Stimberg et al. 2019) | 0 |
| 7 | Replication science and open publishing | 10 (8 DOI + 2 URL pages) | 10 | 0 | 0 |
| 8 | Novelty audit (prior-work items P1–P14) | 14 | 11 records → 12 unique works (P3, P5–P10, P11a, P11b, P12-unique, P13-unique, P14) | 2 fully duplicate records (P1, P2) + 2 partially duplicate compound records (P12, P13) | 0 (P4 is audit-only, no source) |
| **Total** | | **88** | **84 records → 85 unique works** | **5 records / 6 duplicate source instances** | **0** |

Notes: (i) Lane-8 citation-landscape summaries §1.1 and §1.2 duplicate L2-01 and L1-09 respectively and lie outside the 88-record count. (ii) P11 is one record covering two arXiv papers (2612.04176, 2612.07920). (iii) "Verified unique sources" counts works whose canonical entry is in that lane; Gautam & Kohno (2023) is counted in Lane 3 and Stimberg et al. (2019) in Lane 6.

### 2. Verification evidence summary

- **DOI checks — 81 identifiers, all resolved and matched:** 77 primary DOIs + 4 supplementary DOIs (Manz & Memmesheimer bioRxiv preprint `10.1101/2022.06.20.496825`; Dexheimer et al. arXiv DOI `10.48550/arXiv.2505.10272`; Tikidji-Hamburyan et al. 2018 corrigendum `10.3389/fninf.2018.00022`; Boettiger arXiv DOI `10.48550/arXiv.1410.0846`). All 81 resolved via the doi.org Handle API (`responseCode=1`) and were found in OpenAlex with `is_retracted=false`. 75/81 matched in Crossref (title/author/year); the 6 non-Crossref DOIs (1 Zenodo + 5 arXiv DOIs) matched via DataCite + OpenAlex + handle.
- **arXiv API — 8 identifiers matched:** 2107.04092, 1209.5549, 1908.01867, 1610.07355, 2505.10272, 1410.0846, 2612.04176, 2612.07920 (titles, authors, dates).
- **URL / repository targets — 18 verified HTTP 200 on 2026-12-17:** ReScience C Write and FAQ pages; Hathway & Goodman article page and `ReScience-Archives/Hathway-Goodman-2018` repo; `axionmonodromy/purely-STDP-assemblies`; ReScience review thread PR #51; `ORNL/superneuroabm` repo and `examples/masquelier_2008/run_experiment_hg.py`; `mehranfaraji/STDP-Finds-Start-of-Patterns`; `dacorvo/tensorsandbox` notebook and kaizou.org blog; `PoppinElo/SpikingNeuronProject` and `PoppinElo/Neuro-SRM-STDP-TF`; `asgautamag/Adaptive_STDP_Learning_Rule`; ModelDB 230138, 244684, 123928; `neuro4ml.github.io/stdp/`.
- **Prose-only citing items (outside the 88 records):** DOIs `10.1088/2634-4386/aea01b` and `10.3390/electronics15235549` (Lane 8 §1.1) verified metadata-only (title/year/venue matched in Crossref + OpenAlex; content not read).
- **Retraction check:** OpenAlex `is_retracted=false` for all 81 DOI checks; Crossref relations show no retraction notices (only the Tikidji-Hamburyan 2018 corrigendum and preprint/version/review relations). URL/repository sources are not DOI-indexed: retraction check recorded as n/a on each entry.
- **Metadata corrections from API records:** CODECHECK (`10.12688/f1000research.51738.2`) is authored by Daniel Nüst & Stephen J. Eglen — corrected to Nüst & Eglen (2021) in P13/§1.2 (was "Eglen (2021)"); `kaizouman/tensorsandbox` redirects to `dacorvo/tensorsandbox` (rename confirmed via GitHub API); Clopath et al. (2010) OpenAlex DOI lookup returns the linked Nature Precedings preprint record (`10.1038/npre.2009.3362.1`, 2009, `is_retracted=false`) while Crossref and doi.org resolve the published Nature Neuroscience 2010 article (title/authors/year matched). PMID/PMCID locators kept in the rewritten Identifier lines were confirmed via NCBI ID converter / PubMed esummary (PMC4550299; PMC5856500/PMID 29531091; PMC5938413/PMID 29765315; PMID 32519227; PMC13473435/PMID 42602287).

### 3. Cross-lane themes

- **Pairing scheme and exact rule definition change the learning outcome.** Morrison et al. (2008) give the trace-level taxonomy of ATA, NN and RNN rules (L1-01); Izhikevich & Desai (2003) show NN but not ATA pairing reproduces BCM (L1-04); Hathway & Goodman (2018) report RNN succeeds while NN and ATA silence the neuron under Masquelier's parameters, and that Δt=0 handling, dt and EPSP shape matter (L1-09); Humble et al. (2012) show NN versus ATA STDP build different sequence chains (L2-04); Vigneron & Martinet (2020) flag variant fragmentation as a comparison obstacle (L2-09). Masquelier et al. (2009, *J Neurosci*, P12) adds phase-of-firing STDP.
- **Stability is conditional on weight dependence, homeostasis or bounded depression dominance.** Weight-dependent rules stabilise Hebbian STDP (van Rossum et al. 2000, L1-02; Gütig et al. 2003, L1-03); fast rate-detector homeostasis is required in recurrent triplet-STDP networks (Zenke et al. 2013, L1-07); multi-spike rules are unstable at their fitted parameters and pair rules only partially stable under hard bounds (Babadi & Abbott 2016, L1-08); pure pair STDP self-stabilises with a negative-integral window and bounds (Manz & Memmesheimer 2023, L1-10); voltage-based STDP plus homeostasis reshapes connectivity (Clopath et al. 2010, L1-06). Normative accounts give local, not global, guarantees: gradient ascent (Balduzzi & Besserve 2012, L4-01), approximate EM (Nessler et al. 2013, L4-04), noisy gradient descent selecting the highest-rate afferent (Dexheimer et al. 2025, L4-09), Bayesian plasticity (Aitchison et al. 2021, L4-03), STDP-compatible backprop approximation (Bengio et al. 2017, L4-02), and local Hebbian optimisation (Pehlevan & Chklovskii 2019, L4-05). Only the odd (asymmetric) part of the learning window encodes temporal order (Reifenstein et al. 2021, L4-07).
- **Extra mechanisms carry performance at scale, and single-neuron "optimality" is bounded.** Single-neuron STDP is near-optimal for one embedded pattern under tuned conditions (Masquelier 2018, L4-06; L2-01) and reaches theoretical optimality for multiple patterns only in 58% of P=40 simulations (Masquelier & Kheradpisheh 2018, L2-08), yet STDP alone is inefficient/poor at dataset scale (Dong et al. 2023, L2-10; Diehl & Cook 2015, L2-06; Demin et al. 2021, L2-E04); adaptive threshold/filter/lateral inhibition mechanisms (L2-06, L2-08, L2-10; Vieth & Triesch 2025, L2-E03; Krunglevicius 2015, L2-05; Safa et al. 2022, L2-E01; Kheradpisheh et al. 2018, L2-07) or structured coding (Gilson et al. 2011, L2-03) make learned patterns stable and separable. Shouval et al. (2010, L4-10) is the biological critique of linear pair-summation assumptions.
- **Temporal precision, discretisation and reproducibility are first-order effects.** Exact integration removes ODE error but not grid/event-order error (Rotter & Diesmann 1999, L6-01; Morrison et al. 2007, L6-03; Stimberg et al. 2019, L6-08); clock-driven 0.1 ms STDP diverges from event-driven (Brette et al. 2007, L6-02; Linssen et al. 2025, L6-10); discretisation error is non-monotonic in Δt (Cojocaru et al. 2026, L3-05); hidden implementation dependencies, machine-precision divergence and seed bimodality break naïve reproduction (Pauli et al. 2018, L6-07; Tikidji-Hamburyan et al. 2017 + 2018 corrigendum, L6-06); precision/backend changes shift spike steps (Stimberg et al. 2020, L6-09; McDougal et al. 2016, L6-05; Blanco et al. 2020, L7-10); hardware constraints (4–6-bit weights, 1 ms steps, analog jitter, no on-chip learning on TrueNorth) impose concrete limits (Gautam & Kohno 2023, L3-08; Kim et al. 2020, L3-06; van Albada et al. 2018, L3-04; Jouni et al. 2023, L3-10; Akopyan et al. 2015, L3-02; Davies et al. 2018, L3-01; Pehle et al. 2022, L3-03; Lindsey & Aimone 2022, L3-09; Bautembach et al. 2021, L3-07).
- **Open-science norms determine how this contribution can be published.** ReScience C accepts replications/reproduction reports/letters but has no standalone extension track, requires public code/Zenodo DOI and reviewer execution, and accepts negative results with extra scrutiny (L7-01, L7-02); transparency, preregistration, containerisation, software citation and replication-failure reporting frameworks are available (L7-03–L7-08); tool-version incompatibility and floating-point circumstances are documented replication obstacles (L7-09, L7-10).
- **Cognitive-science links are framing, not evidence for a single-neuron mechanism.** Statistical/sequence learning involves attention (Duncan et al. 2025, L5-09), declarative/nondeclarative interactions (Batterink et al. 2019, L5-01), community structure (Schapiro et al. 2013, L5-02), sequence statistics in auditory cortex (Yaron et al. 2012, L5-03), theta–gamma ordering (Lisman & Jensen 2013, L5-04; Buzsáki & Tingley 2018, L5-05), replay (Liu et al. 2019, L5-06), sleep-dependent consolidation (Durrant et al. 2011, L5-07; qualified by Simor et al. 2019, L5-08) and chunking (Isbilen et al. 2020, L5-10). A single STDP neuron is at best a reduced model of passive associative extraction.

### 4. Explicit contradictions and negative results

| Cluster | Contradiction / negative result (verified sources) |
|---|---|
| Pairing scheme | Izhikevich & Desai (2003, L1-04): ATA STDP fails to reproduce BCM, only NN does. Hathway & Goodman (2018, L1-09): with Masquelier parameters, standard NN and ATA depress all weights and silence the output neuron in <1 s; retuned ATA gives only transient specificity; no working standard-NN parameter set found; dt > 1e-4 s fails; Δt=0 handling and EPSP kernel matter. |
| Stability / homeostasis | van Rossum et al. (2000, L1-02) and Gütig et al. (2003, L1-03): additive pair STDP without weight dependence is unstable or insensitive; weight dependence sets the stability–sensitivity trade-off. Zenke et al. (2013, L1-07): slow (hours–days) homeostasis cannot stabilise recurrent triplet-STDP networks; rate detection on seconds–minutes is required. Babadi & Abbott (2016, L1-08): triplet/suppression/NMDAR multi-spike models are unstable at originally fitted parameters and yield no competition; pair-based STDP only partially stable (U-shaped under hard bounds). Manz & Memmesheimer (2023, L1-10): self-stabilisation is conditional — `f0 > 0` windows produce runaway growth. |
| Biological validity of linear STDP | Shouval, Wang & Wittenberg (2010, L4-10): causal pairing can yield LTD-only kernels; linear spike-pair superposition fails across protocols; STDP is a consequence of more fundamental calcium rules, not a "first law". |
| Single-neuron optimality vs dataset scale | L2-01/L2-08 vs L2-06/L2-10: tuned STDP is near-optimal for few embedded patterns in Poisson noise, yet STDP alone is inefficient and poor at dataset scale; gains rely on adaptive threshold/filter/lateral inhibition and batched updates. Masquelier & Kheradpisheh (2018, L2-08): only 58% of P=40 simulations optimal; multi-pattern stability open. |
| Sequence order and overlap | Humble et al. (2012, L2-04): single STDP neurons are order-blind; temporal order needs a multi-neuron chain. Krunglevicius (2015, L2-05): overlapping patterns are forgotten unless extra vertical inhibition + distance-dependent weights are added. Reifenstein et al. (2021, L4-07): symmetric (even) window part cannot encode temporal order. |
| Learning-theory caveats | Balduzzi & Besserve (2012, L4-01): convergence is not global and depends on initialisation. Nessler et al. (2013, L4-04): convergence only to local likelihood maxima. Pehlevan & Chklovskii (2019, L4-05): most local Hebbian networks lack global convergence proofs. Dexheimer et al. (2025, L4-09): proven selection is for the highest-rate afferent, not a spatiotemporal pattern. |
| Numerical method / reproducibility | Brette et al. (2007, L6-02): 0.1 ms clock-driven STDP gives ~10% higher firing rate and different weight distribution than event-driven; convergence only near 0.001 ms. Pauli et al. (2018, L6-07): polychronization reproduction failed initially; 1 ms Euler + grid-locked spikes create artificial synchrony; 100 seeds split 87% high-gamma vs 13% low-gamma. Tikidji-Hamburyan et al. (2017 + 2018 corrigendum, L6-06): benchmarks confound default solvers/modules; corrigendum corrected the NEST HH module. Stimberg et al. (2020, L6-09): float32 order differences shift spike steps (mostly ±1 dt). Linssen et al. (2025, L6-10): time-driven rounding can emit spikes that event-driven processing does not. |
| Hardware limits | TrueNorth (Akopyan et al. 2015, L3-02) has no on-chip STDP. Jouni et al. (2023, L3-10): analog timing jitter is three orders of magnitude above STDP precision (σ/μ > 76% vs ≈0.2% for rate). Gautam & Kohno (2023, L3-08): on-chip success drops to 26%/14% with sparse noisy pattern afferents vs 96%/90% baseline. van Albada et al. (2018, L3-04): matching 0.1 ms accuracy on 1 ms SpiNNaker needs ~20× slowdown. |
| Replication science | Manninen et al. (2018, L7-09): tool-version incompatibility was the main obstacle; Masquelier & Deco (2013) τ_a = 1.2 s and Mäki-Marttunen (2013) bursting failed under newer tool versions. Blanco et al. (2020, L7-10): authors could not replicate their own prior ODE network results due to floating-point circumstances. |
| Cognitive-science qualifications | Simor et al. (2019, L5-08): statistical knowledge preserved offline irrespective of wake/rest/sleep and not improved by extended practice (qualifies Durrant et al. 2011, L5-07). Duncan et al. (2025, L5-09): visual statistical learning abolished when attention is blocked (contradicts a strong passive account). |
| Novelty audit negative results | Lane 8: no public ANNarchy/NEST/NEURON/SpiNNaker/Loihi replication of the 2,000-afferent benchmark found (search-bounded; P4/§3); no hyperpolarization (A/K2) ablation found (§4); ANNarchy attempt (2017, Vitay, P3) failed with dt=0.5 ms + NN + no Δt=0 handling; "first modern/GPU port" contested by ORNL/superneuroabm (P5); "new STDP window/operating-point analysis" occupied by Danesh & Valizadeh (2026, P11). |

### 5. Gap candidates relevant to the target

Derived from verified entries only; negative gaps are search-bounded (queries in Lane 8 §6).

1. **Hyperpolarization / afterhyperpolarization (A, K2) necessity ablation.** No prior ablation found; Hathway & Goodman fix A = −3T / K2 = 3 and ablate dt, learning rule, EPSP shape but not A/K2 (Lane 8 §4; P2). Clearest untested implementation-detail question in the original model.
2. **Cross-simulator or independent-engine clean-room replication of the 2,000-afferent continuous benchmark.** No public replication found in ANNarchy, NEST, NEURON, SpiNNaker or Loihi (Lane 8 §3; P3's review thread documents only a failed ANNarchy attempt); ORNL/superneuroabm (P5) provides a GPU multi-agent example of the Hathway–Goodman LIF model with no validation report, test or paper. ANNarchy is the route with an explicit documented failure to answer.
3. **Event-driven / continuous-time (non-grid) spike-time implementation.** No artefact found; Brian 2's exact/`linear` integration (used by P2 and L6-08) makes subthreshold ODE integration exact but leaves spike times on the clock grid, so Δt=0 and frequency-0.5 @ dt=1e-4 artefacts remain (L1-09, L6-02, L6-03, L6-10).
4. **Pre-registered dt × presentation-frequency × seed grid on a modern stack with deterministic seeding.** Qualitative claims already exist in P2 (Lane 8 §5 lists them as duplicated); the contribution would be verification + decomposition of (i) input spike deletion in 1 ms pattern construction, (ii) output spike grid alignment, (iii) Δt=0 rule, (iv) integration stability, with effect sizes and hashed seeds — engineering verification, not first discovery (L6-05, L6-07, L6-09, L7-10).
5. **Systematic robustness-surface replication of Masquelier's Fig. 7 and multi-pattern / order / overlap extensions.** Single-neuron duration/jitter/afferent-fraction/deletion curves and multi-pattern optima have not been independently replication-tested at the single-neuron level to the lanes' retrieval (L2 lane; L2-08; L4-06); sequence order requires chained neurons (L2-04; L4-07); overlap fragility has a candidate mitigation (L2-05); rate-modulated PSTH patterns have analytic learnability bounds (L2-03).
6. **Mechanism-ladder ablations of extra stabilisers.** Adaptive threshold/hyperpolarization, short-term filter and lateral inhibition are confounded in dataset-scale STDP SNNs (L2-06, L2-10, L2-E03, L2-E04; L3-08; L4-03); decomposing which mechanism is necessary for the single-neuron baseline links the replication to the modern STDP-SNN literature.
7. **Novelty framing constraints (do not claim as new):** replicating Masquelier 2008 in Brian 2 (P2); RNN-required / dt ≤ 1e-4 / EPSP-kernel / Δt=0 findings (P2); frequency-0.5 underperformance at dt=1e-4 (P2); ANNarchy failure anecdote (P3); "first modern/GPU port" (P5); closed-form STDP-window/operating-point analysis (P11); dopamine modulation of the Masquelier detector (P10); author-side optimality/multi-pattern extensions (P12; L4-06). See Lane 8 §5.

### 6. Exclusion reasons and deduplication

**Excluded for verification failure: none (0).** All 81 DOI checks, 8 arXiv IDs and 18 URL/repository targets resolved and matched; no entry needed replacement or deletion. The only non-source item is audit-only `L8-P4` (see `## Excluded sources`).

**Deduplication — 6 duplicate source instances merged across 5 records (plus 2 Lane-8 narrative summaries outside the 88-record count):**

| Duplicate record | Work | Merged into (canonical, richer extraction) |
|---|---|---|
| L2-E02 | Gautam & Kohno (2023), `10.3389/fnins.2023.1203956` | Lane 3 §8 |
| L8-1.1, L8-P1 | Masquelier, Guyonneau & Thorpe (2008), `10.1371/journal.pone.0001377` | Lane 2 L2-01 |
| L8-1.2, L8-P2 | Hathway & Goodman (2018), `10.5281/zenodo.1327348` | Lane 1 §9 |
| L8-P12 (component) | Masquelier (2018), `10.1016/j.neuroscience.2017.06.032` | Lane 4 §6 |
| L8-P12 (component) | Masquelier & Kheradpisheh (2018), `10.3389/fncom.2018.00074` | Lane 2 L2-08 |
| L8-P13 (component) | Stimberg, Brette & Goodman (2019), `10.7554/eLife.47314` | Lane 6 §8 |

Count: 5 records affected — 3 fully duplicate records (L2-E02, L8-P1, L8-P2) and 2 partially duplicate compound records (L8-P12, L8-P13, whose unique components — Masquelier et al. 2009 *J Neurosci* + ModelDB repos, and Nüst & Eglen 2021 — are retained and verified in Lane 8). Plus 2 narrative citation-landscape summaries (§1.1 → L2-01; §1.2 → L1-09).

### 7. Methodology (A5, 2026-12-17)

- **APIs and endpoints:** Crossref `https://api.crossref.org/works/<doi>?mailto=…`; OpenAlex `https://api.openalex.org/works/https://doi.org/<doi>`; DataCite `https://api.datacite.org/dois/<doi>` (all `10.5281/` and `10.48550/` DOIs and Crossref misses); doi.org Handle API `https://doi.org/api/handles/<doi>`; arXiv API `https://export.arxiv.org/api/query?id_list=<id>`; GitHub REST API `https://api.github.com/repos/...` and `raw.githubusercontent.com` for repos/files/PR; NCBI ID converter + PubMed esummary for retained PMID/PMCID locators; direct HTTP GET for pages.
- **Matching rules:** normalised title token overlap (Jaccard; acceptance threshold 0.6; every primary DOI matched ≥0.75 except the OpenAlex linked-preprint record for Clopath 2010 at 0.667, whose Crossref record matched 1.0; the only other sub-1.0 score is Isbilen 2020 at 0.75 from a Unicode hyphen), expected author surnames present in API author lists (API-side omissions noted on the entries), publication year equal or one year earlier for online-first/preprint records.
- **Retraction check:** OpenAlex `is_retracted` for every DOI check; Crossref `update-to`/`updated-by`/`relation` fields inspected for retraction notices (none); URL/repository targets recorded as n/a.
- **Rate limits / fallbacks:** requests sent a descriptive `User-Agent` and `mailto`; HTTP 429/5xx were retried with backoff. An initial Crossref request without `mailto` returned HTTP 429; with `mailto` and retries all 75 Crossref-deposited DOIs were verified. 6 DataCite-registered DOIs (1 Zenodo + 5 arXiv) returned HTTP 404 at Crossref and were verified through DataCite + OpenAlex + doi.org handle. No source failed to verify due to rate limits.
- **Traceability:** scripts and raw evidence are kept in `.superpowers/sdd/2026-12-17-stdp-replication-contribution/` (`a5_data.py`, `a5_verify.py`, `a5-cache.json`, `a5-verification.json`, `a5_apply.py`, `a5_summary.py`; untracked scratch). Only this matrix file is committed.

---

## Lane 1 — STDP learning rules and stability

- **Lane:** 1 of 8 (literature swarm)
- **Retrieval date:** 2026-12-17
- **Target contribution:** replication / extension of Hathway & Goodman (2018) and Masquelier, Guyonneau & Thorpe (2008) — STDP finding repeating spatiotemporal spike patterns in continuous spike trains, with ablation across reduced nearest-neighbour (RNN), standard nearest-neighbour (NN), and all-to-all (ATA) pairing rules.
- **Scope:** STDP rule variants (RNN / NN / ATA), trace formulations, weight dependence, triplet rules, voltage-based STDP, homeostatic plasticity, stability / runaway potentiation / depression, and successors of Morrison, Diesmann & Gerstner (2008).
- **Counts (A5-verified 2026-12-17):** 10 sources retrieved; 10 independently verified by A5 (all 10 DOIs resolved via doi.org handle and matched in OpenAlex with is_retracted=false; 9 matched in Crossref, the Zenodo DOI matched in DataCite because it is not deposited with Crossref); 0 excluded; 0 deduplicated.
- **Negative / contradiction results included:** Izhikevich & Desai (2003); Zenke, Hennequin & Gerstner (2013); Babadi & Abbott (2016); Hathway & Goodman (2018); plus the `f0 > 0` runaway branch in Manz & Memmesheimer (2023). See the dedicated summary section before the search log.

---

### 1. Morrison, Diesmann & Gerstner (2008) — the taxonomy of pairing schemes, traces and weight dependence

- **Title:** Phenomenological models of synaptic plasticity based on spike timing
- **Authors:** Abigail Morrison, Markus Diesmann, Wulfram Gerstner
- **Year:** 2008
- **Venue:** *Biological Cybernetics* 98(6):459–478
- **Identifier:** DOI `10.1007/s00422-008-0233-1` — https://doi.org/10.1007/s00422-008-0233-1
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1007/s00422-008-0233-1` — Crossref matched (title 1.0, authors 3/3, year 2008); OpenAlex matched (title 1.0, authors 3/3, year 2008, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** No unified framework existed for classifying phenomenological short- and long-term plasticity models usable in integrate-and-fire simulations; in particular, pairing conventions (all-to-all vs several inequivalent nearest-neighbour schemes) and weight dependence were often treated as interchangeable even though they produce different fixed points and weight dynamics.
- **HOW:** Review and model taxonomy. Expresses STDP rules as local trace dynamics: accumulating pre/post traces implement all-to-all (ATA) pairing; reset-to-1 traces implement symmetric NN; presynaptic-centered NN requires a pre-trace reset to 1 at pre-spikes and to 0 at post-spikes; the reduced symmetric NN (RNN, Fig. 7c; called "restricted symmetric" in NEST) requires doubly resetting pre- and post-traces so that a spike participates in neither two depression pairs nor two potentiation pairs. Also covers additive, multiplicative, and soft-bound weight dependence, and relates rules to BCM, teacher-based and reward-based learning.
- **WHAT:** Reference taxonomy plus fixed-point analysis. Explicitly states that the pairing scheme is *not* generally irrelevant when the postsynaptic ISI is an order of magnitude larger than the STDP time constant (contrary to a common assumption), citing Kempter et al. 2001, Izhikevich & Desai 2003 and Morrison et al. 2007. Provides the exact local-variable algorithms used later by NEST/Brian implementations and by Hathway & Goodman to define RNN.
- **Relevance:** Primary source of the RNN/NN/ATA definitions used in our target replication; explains at trace level why RNN behaves differently (reset/doubly-resetting traces, strict alternation of potentiations and depressions) and how weight bounds/weight dependence govern stability.
- **Limitation:** Review/theory paper, not a pattern-learning benchmark; does not itself compare RNN/NN/ATA on continuous embedded patterns with distractor spike trains.
- **Idea for our contribution:** Implement RNN, NN and ATA directly from Fig. 7's trace equations (accumulating, resetting, doubly-resetting) and add a hand-computed unit test on a short pre/post spike sequence so our rule implementations are pinned to Morrison's definitions, not just to a simulator's default STDP.

---

### 2. van Rossum, Bi & Turrigiano (2000) — weight dependence stabilizes Hebbian STDP

- **Title:** Stable Hebbian Learning from Spike Timing-Dependent Plasticity
- **Authors:** M. C. W. van Rossum, G. Q. Bi, G. G. Turrigiano
- **Year:** 2000
- **Venue:** *Journal of Neuroscience* 20(23):8812–8821
- **Identifier:** DOI `10.1523/JNEUROSCI.20-23-08812.2000` — https://doi.org/10.1523/JNEUROSCI.20-23-08812.2000
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1523/JNEUROSCI.20-23-08812.2000` — Crossref matched (title 1.0, authors 3/3, year 2000); OpenAlex matched (title 1.0, authors 3/3, year 2000, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Pure additive pair-based STDP has positive-feedback instability: without a stabilizing mechanism, weights either run away or get pushed to their bounds (the "runaway potentiation / strong competition / bimodal weights" problem).
- **HOW:** Model in which strong synapses undergo relatively less potentiation than weak synapses (size-dependent/saturating potentiation), whereas depression is independent of synaptic strength. Tested with random stimulation; contrasts size-dependent vs size-independent models; adds a separate multiplicative synaptic scaling mechanism as an optional route to competition.
- **WHAT:** With size-dependent potentiation, weights converge to a stable, unimodal, positively skewed equilibrium distribution, with little competition between synapses. Models without it show strong competition and unstable/bimodal weights. Competition can be re-introduced by a separate multiplicative scaling mechanism, decoupling stability from competition; weights then change in proportion to how correlated they are with other inputs.
- **Relevance:** Explains why the clipped additive RNN baseline in Masquelier/Hathway can end in a bimodal 0/1 weight distribution (clipping at bounds substitutes for weight dependence) and motivates testing whether weight-dependent STDP removes reliance on hard bounds.
- **Limitation:** Pair-based rule with random stimulation at a single neuron; no continuous repeating-pattern-in-distractors learning task and no RNN/NN/ATA comparison.
- **Idea for our contribution:** Add a soft weight-dependent potentiation variant of the RNN rule (e.g., multiplicative `(1 - w)` or soft-bound factor) to the ablation and test whether it preserves pattern learning while removing the hard `[0,1]` clipping that the baseline relies on.

---

### 3. Gütig, Aharonov, Rotter & Sompolinsky (2003) — nonlinear weight dependence balances stability and correlation learning

- **Title:** Learning Input Correlations through Nonlinear Temporally Asymmetric Hebbian Plasticity
- **Authors:** R. Gütig, R. Aharonov, S. Rotter, H. Sompolinsky
- **Year:** 2003
- **Venue:** *Journal of Neuroscience* 23(9):3697–3714
- **Identifier:** DOI `10.1523/JNEUROSCI.23-09-03697.2003` — https://doi.org/10.1523/JNEUROSCI.23-09-03697.2003
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1523/JNEUROSCI.23-09-03697.2003` — Crossref matched (title 1.0, authors 4/4, year 2003); OpenAlex matched (title 1.0, authors 4/4, year 2003, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Temporally asymmetric Hebbian (TAH) plasticity is a leading model of competitive synaptic learning, but its positive-feedback instability is the central problem: existing rules either show runaway synaptic efficacies or are barely sensitive to input correlations, limiting learning performance.
- **HOW:** Introduces a generalized nonlinear TAH learning rule with adjustable weight dependence (a tunable nonlinearity/soft-bounded weight factor) that balances stability and sensitivity. Uses mean-field drift/fixed-point analysis and simulations of afferents with structured spike-train correlations; introduces a novel sensitivity measure quantifying how much information about input correlation structure is stored in the synaptic weights; studies spontaneous symmetry breaking into inhomogeneous weight distributions.
- **WHAT:** Adjusting the weight dependence of TAH plasticity enhances the synaptic representation of temporal input correlations while keeping learning in a stable regime; gives conditions under which symmetry breaking yields inhomogeneous weight distributions that capture input correlation structure; shows learning efficiency is optimized at an intermediate weight dependence for a given input distribution.
- **Relevance:** Demonstrates that weight dependence is not a cosmetic detail — it sets the trade-off between stability and correlation/pattern selectivity, which is exactly what is varied implicitly when RNN, NN and ATA are compared under fixed bounds and fixed `a+`/`a-`.
- **Limitation:** Feedforward afferents with correlation structure under analytic assumptions; not a continuous repeating-pattern-in-dense-distractors setup, and the rule family is a specific parameterization of weight dependence.
- **Idea for our contribution:** Sweep weight-dependence exponents / soft-bound shapes for RNN, NN and ATA and plot pattern-detection success against mean background depression drift, locating the stability–sensitivity optimum for each pairing scheme.

---

### 4. Izhikevich & Desai (2003) — nearest-neighbour vs all-to-all determines BCM compatibility (**negative/contradiction result for ATA**)

- **Title:** Relating STDP to BCM
- **Authors:** Eugene M. Izhikevich, Niraj S. Desai
- **Year:** 2003
- **Venue:** *Neural Computation* 15(7):1511–1523
- **Identifier:** DOI `10.1162/089976603321891783` — https://doi.org/10.1162/089976603321891783
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1162/089976603321891783` — Crossref matched (title 1.0, authors 2/2, year 2003); OpenAlex matched (title 1.0, authors 2/2, year 2003, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** It was contested whether STDP is compatible with the BCM (Bienenstock–Cooper–Munro) sliding-threshold rate rule; the answer could depend on how multiple spikes are paired.
- **HOW:** Analytical averaging of pair-based STDP weight change over Poisson pre- and postsynaptic spike trains, assuming uncorrelated or weakly correlated firing, comparing all-to-all pairing with nearest-neighbour spike interactions.
- **WHAT:** The BCM learning rule follows directly from STDP when only nearest-neighbour spike interactions are counted: weight change depends linearly on presynaptic rate and nonlinearly on postsynaptic rate via a sliding LTP/LTD threshold. All-to-all pairing fails to reproduce the BCM frequency dependence. (**Negative/contradiction result for ATA.**)
- **Relevance:** Theoretical grounding for why ATA and NN/RNN rules show different weight drift as the pre/post rate ratio changes — exactly the regime of Masquelier's setup (≈64 Hz input background vs ≈63 Hz initial and ≈5 Hz converged output rate), where Hathway & Goodman saw ATA and NN depress to silence.
- **Limitation:** Poisson/weak-correlation approximation, pair-based rule, no recurrent network or embedded-pattern task; their "nearest-neighbour" is the presynaptic-centered variant, not the reduced symmetric RNN.
- **Idea for our contribution:** Compute the mean weight drift vs output firing rate for RNN, NN and ATA under the actual 64 Hz Poisson background plus jittered-pattern regime, and test whether the predicted sign/zero-crossing of drift explains the simulated collapse times of NN/ATA.

---

### 5. Pfister & Gerstner (2006) — triplet STDP and activity traces

- **Title:** Triplets of Spikes in a Model of Spike Timing-Dependent Plasticity
- **Authors:** Jean-Pascal Pfister, Wulfram Gerstner
- **Year:** 2006
- **Venue:** *Journal of Neuroscience* 26(38):9673–9682
- **Identifier:** DOI `10.1523/JNEUROSCI.1425-06.2006` — https://doi.org/10.1523/JNEUROSCI.1425-06.2006
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1523/JNEUROSCI.1425-06.2006` — Crossref matched (title 1.0, authors 2/2, year 2006); OpenAlex matched (title 1.0, authors 2/2, year 2006, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Classical pair-based STDP models cannot explain the repetition-frequency dependence of pairing protocols, nor triplet/quadruplet experiments (e.g., asymmetry of pre-post-pre vs post-pre-post).
- **HOW:** Introduces a minimal triplet STDP rule: pair terms plus extra potentiation/depression driven by low-pass filtered pre- and postsynaptic activity traces (pre-post-post and post-pre-post triplets). Fits parameters to visual cortical slice and hippocampal culture data; analytically averages the rule over Poisson spike trains; presents both all-to-all and nearest-neighbour versions.
- **WHAT:** The triplet rule accounts for frequency dependence and triplet/quadruplet data, and under stochastic spike trains maps to a BCM-like rule (postsynaptic-rate-dependent LTP/LTD threshold). Establishes the pre/post activity trace variables later reused in network-level triplet and homeostatic STDP models.
- **Relevance:** Supplies the trace formulation behind the main successors (Zenke et al. 2013; Babadi & Abbott 2016) and explains why pair-based drift intuitions (RNN/ATA) can break down at high postsynaptic rates where triplet terms grow nonlinearly.
- **Limitation:** Phenomenological single-synapse fit; network-level stability is not addressed (and Babadi & Abbott 2016 later showed the originally fitted triplets are unstable at the population level).
- **Idea for our contribution:** Add a triplet-trace arm to the rule ablation and compare its equilibrium weight distribution, time-to-silence and pattern selectivity against RNN, NN and ATA on the same continuous spike-train task.

---

### 6. Clopath, Büsing, Vasilaki & Gerstner (2010) — voltage-based STDP with homeostasis

- **Title:** Connectivity reflects coding: a model of voltage-based STDP with homeostasis
- **Authors:** Claudia Clopath, Lars Büsing, Eleni Vasilaki, Wulfram Gerstner
- **Year:** 2010
- **Venue:** *Nature Neuroscience* 13(3):344–352
- **Identifier:** DOI `10.1038/nn.2479` — https://doi.org/10.1038/nn.2479
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1038/nn.2479` — Crossref matched (title 1.0, authors 4/4, year 2010; *Nature Neuroscience* 13:344–352); doi.org handle responseCode=1 (resolves to https://www.nature.com/articles/nn.2479); OpenAlex DOI lookup returns the linked Nature Precedings preprint record (`10.1038/npre.2009.3362.1`, 2009, is_retracted=false); retraction check: no Crossref retraction notice; OpenAlex linked record is_retracted=false.
- **WHY:** Pair-wise spike-timing rules ignore the postsynaptic membrane-potential dependence of plasticity (voltage dependence, burst-timing effects, nonlinear STDP) and recurrent networks with Hebbian plasticity need a stabilization mechanism to avoid runaway.
- **HOW:** Voltage-based STDP in which weight change depends on presynaptic spike arrival and on the postsynaptic membrane potential low-pass filtered with two different time constants (subthreshold voltage trace and spike-triggered depolarization trace), combined with homeostatic terms. Tests the rule in recurrent networks of spiking neurons with rate-coded (spatially correlated) and temporally coded (spatio-temporally correlated) inputs, and with natural-like input.
- **WHAT:** The rule fits several nonlinear STDP and voltage-dependence experiments. In a simulated recurrent network it produces localized receptive fields and connectivity patterns that reflect the neural code: strong connections are predominantly unidirectional under temporal coding with spatio-temporal correlations, but bidirectional under rate coding with spatial correlations. Homeostasis keeps the recurrent system stable while allowing plastic reorganization.
- **Relevance:** Canonical alternative to pairwise trace rules; shows that replacing spike-pair traces by voltage traces plus homeostasis changes the stable connectivity/coding regime — a useful contrast to the clipping-only stability of the Masquelier/Hathway RNN baseline.
- **Limitation:** More state variables and parameters than pair rules; not benchmarked on continuous distractors with an embedded repeating pattern; the specific homeostasis determines which connectivity regime emerges.
- **Idea for our contribution:** Run a small voltage-based STDP + homeostasis arm without hard weight bounds to test whether pattern selectivity still emerges and stays stable (no silence/runaway), as a contrast to the hard-clipped RNN baseline.

---

### 7. Zenke, Hennequin & Gerstner (2013) — fast rate-detector homeostasis is required for stability (**negative/tension result for slow homeostasis**)

- **Title:** Synaptic Plasticity in Neural Networks Needs Homeostasis with a Fast Rate Detector
- **Authors:** Friedemann Zenke, Guillaume Hennequin, Wulfram Gerstner
- **Year:** 2013
- **Venue:** *PLoS Computational Biology* 9(11):e1003330
- **Identifier:** DOI `10.1371/journal.pcbi.1003330` — https://doi.org/10.1371/journal.pcbi.1003330
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1371/journal.pcbi.1003330` — Crossref matched (title 1.0, authors 3/3, year 2013); OpenAlex matched (title 1.0, authors 3/3, year 2013, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Hebbian STDP is a positive-feedback loop that destabilizes the asynchronous-irregular background state of balanced recurrent networks; experimentally known homeostasis acts on hours-to-days timescales, so it is unclear whether such slow mechanisms can prevent runaway potentiation.
- **HOW:** Simulates large balanced networks (25,000 integrate-and-fire neurons) with recurrent excitatory synapses using an additive metaplastic triplet STDP rule plus homeostatic control of LTD driven by a low-pass-filtered firing-rate estimate; systematically varies the homeostatic time constant. Derives a generic two-dimensional mean-field model of population rate plus rate detector, and extends the analysis to slow weight decay and to synaptic scaling with triplet STDP.
- **WHAT:** Background activity is stable only if homeostasis detects rate changes on a timescale of seconds to minutes (a critical time constant, e.g. roughly minutes for 3 Hz background and biological learning rates); slower detectors lead to runaway potentiation, too-fast/other regimes can fall silent. In stable runs, additive triplet STDP still produces bimodal weights at the bounds; slow weight decay makes the weight distribution unimodal but barely increases the critical homeostatic time constant. Slow homeostatic plasticity alone is therefore insufficient. (**Negative/tension result for slow homeostasis.**)
- **Relevance:** Quantifies stability constraints when moving from Masquelier's single neuron to recurrent STDP networks and supplies the mean-field drift/rate-detector formalism; supports the claim that fast feedback, weight dependence or special pairing (RNN) is needed to avoid runaway/silence.
- **Limitation:** Triplet STDP in balanced recurrent nets, not a feedforward RNN pattern-detection task; the critical timescale is model-specific; no RNN/NN/ATA comparison.
- **Idea for our contribution:** Apply the mean-field drift + rate-detector criterion to the Masquelier neuron to estimate a critical homeostatic timescale, and test a fast rate-detector rescue on NN/ATA to separate a firing-rate stability failure from a spike-pairing failure.

---

### 8. Babadi & Abbott (2016) — multi-spike STDP is unstable at its fitted parameters; pair-based STDP is only partially stable (**negative/contradiction result**)

- **Title:** Stability and Competition in Multi-spike Models of Spike-Timing Dependent Plasticity
- **Authors:** Baktash Babadi, L. F. Abbott
- **Year:** 2016
- **Venue:** *PLoS Computational Biology* 12(3):e1004750
- **Identifier:** DOI `10.1371/journal.pcbi.1004750` — https://doi.org/10.1371/journal.pcbi.1004750
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1371/journal.pcbi.1004750` — Crossref matched (title 1.0, authors 2/2, year 2016); OpenAlex matched (title 1.0, authors 2/2, year 2016, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** The balance between synaptic stability and Hebbian competition was well analyzed for pair-based STDP, but not for newer "multi-spike" STDP models (triplet, suppression, NMDAR-based) that were fitted to single-synapse experiments; it was unknown whether those fits behave stably or competitively at the population level.
- **HOW:** Single integrate-and-fire neuron receiving many Poisson excitatory inputs with plastic synapses (plus static inhibition). Analytical mean drift and fluctuation equations decomposed into a baseline drift (common to all synapses) and a `w`-dependent drift; simulations of steady-state weight distributions and competition between correlated vs uncorrelated input groups. Distinguishes unstable, partially stable (U-shaped/bimodal under hard bounds), and fully stable (unimodal) regimes, and Hebbian vs anti-Hebbian competition, for pair-based STDP and three multi-spike models across parameter ranges.
- **WHAT:** (**Negative/contradiction result.**) For pair-based STDP with `A- τ- > A+ τ+`, the mean weight is stable, but the `w`-dependent drift is positive, so individual weights spread to the bounds: the distribution is only *partially* stable and U-shaped, which nevertheless permits Hebbian competition. For the three multi-spike models, none produces synaptic competition with its originally fitted parameters: the triplet and suppression models are unstable and cluster at the upper bound, with the triplet model showing extra sensitivity to the initial weight distribution (stable/unstable fixed-point pair and bifurcation) and a severely restricted competition regime; the suppression model can even show anti-Hebbian competition while stable. Collective population-level behavior should constrain phenomenological fits.
- **Relevance:** Gives the exact stability/competition lens for our replication: whether Hathway & Goodman's RNN success is genuine full stability or "partial stability + clipping", and whether NN/ATA collapse is predicted by the positive `w`-dependent drift / unstable mean expected for pair rules with those parameters.
- **Limitation:** Poisson uncorrelated inputs and mostly hard bounds; no embedded repeating pattern or continuous distractors; pair-based analysis is for a simple all-to-all-like pair rule, not the RNN doubly-resetting trace specifically.
- **Idea for our contribution:** Port Babadi & Abbott's mean-drift and `w`-dependent-drift decomposition to the 2000-synapse Masquelier setup (64 Hz background, 50 ms pattern) and classify RNN, NN and ATA as unstable / partially stable / stable, testing whether clipping masks a positive `w`-dependent drift under RNN.

---

### 9. Hathway & Goodman (2018) — replication target: RNN works, NN and ATA fail (**negative result for NN/ATA; direct target**)

- **Title:** [Re] Spike Timing Dependent Plasticity Finds the Start of Repeating Patterns in Continuous Spike Trains
- **Authors:** Pamela Hathway, Dan F. M. Goodman
- **Year:** 2018
- **Venue:** *ReScience* 4(1):#6 (published 3 Aug 2018; Zenodo)
- **Identifier:** DOI `10.5281/zenodo.1327348` — https://doi.org/10.5281/zenodo.1327348 ; article page http://neural-reckoning.org/pub_re_stdp_repeating_patterns.html ; code https://github.com/ReScience-Archives/Hathway-Goodman-2018
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.5281/zenodo.1327348` — Crossref HTTP 404 (DataCite-registered DOI, not deposited with Crossref); OpenAlex matched (title 1.0, authors 2/2, year 2018, is_retracted=false); DataCite matched (title 1.0, authors 2/2, year 2018, publisher Zenodo); doi.org handle responseCode=1; URL `http://neural-reckoning.org/pub_re_stdp_repeating_patterns.html` verified HTTP 200 on 2026-12-17 (page title "[Re] Spike Timing Dependent Plasticity Finds the Start of Repeating Patterns in Continuous Spike Trains"; content includes: stdp, repeating, pattern); GitHub repo `ReScience-Archives/Hathway-Goodman-2018` verified HTTP 200 via GitHub REST API on 2026-12-17 (created 2018-08-03, pushed 2018-08-03; README fetched, starts: "### ReScience submission repository This is the submission repository for the [R…"). Publication date 2018-08-03, journal ReScience 4(1) #6 (Zenodo record 1327348). Retraction check: OpenAlex is_retracted=false; DataCite record has no retraction flag.
- **WHY:** Direct replication of Masquelier et al. (2008) in the spiking simulator Brian2, plus an investigation of which implementation details are essential. The original paper did not clearly state which nearest-neighbour STDP pairing scheme it used.
- **HOW:** Reimplemented the 2000-afferent → 1 output-neuron feedforward network in Brian2 (discrete time step 1e-4 s standard, also 1e-6 s; alpha-kernel EPSP modeled by ODEs; LIF neuron; STDP with w in [0,1] and parameters from the original). Ran 100 runs per condition for robustness sweeps (jitter, pattern frequency/proportion, spike deletion, initial weight, dt). Compared three pairing rules — reduced nearest-neighbour (RNN, Morrison et al. 2008), standard nearest-neighbour (NN), and all-to-all (ATA) — and examined dt, Δt = 0 tie handling, and EPSP shape.
- **WHAT:** Main pattern-finding result reproduced under RNN: weights become bimodal near 0/1, latency falls to a few ms, hit rate 99.1% with no false alarms, and robustness qualitatively matches the original. Latency convergence is slower at dt = 1e-4 s (≈1400 discharges / 20 s vs ≈700 / 13.5 s) and matches the original at dt = 1e-6 s. **Rule choice is crucial:** with ATA or standard NN and the Masquelier parameters, background input spikes (≈64 Hz) are far more frequent than output spikes, so depression dominates every input spike; all weights rapidly depress and the output neuron stops firing in <1 s, after which no learning occurs. Retuning ATA (5× lower learning rate, `a+` raised to 2× `a-`) gives transient pattern specificity that is then lost ("too much learning"; further reducing learning rate gives no specificity). The authors could not find any parameter set for standard NN that enabled pattern finding. They argue RNN is "automatically balanced" because potentiations and depressions strictly alternate, and is less sensitive to the `a+`/`a-` balance than NN/ATA, where an imbalance causes runaway potentiation or depression. Also reports dt > 1e-4 s fails (systematic potentiation → high output rate), Δt = 0 handles input spikes as pre-before-post potentiations and slows learning, and an instantaneous EPSP jump rather than a kernel yields no stable pattern finding. (**Negative/contradiction result for NN and ATA.**)
- **Relevance:** Exact target of our replication and the source of the RNN/NN/ATA comparison, failure modes (silence vs runaway/transient specificity), and implementation sensitivities (dt, Δt = 0, EPSP shape) that our contribution should confirm, quantify, or challenge.
- **Limitation:** ATA/NN exploration is limited to a few retunings rather than a systematic parameter sweep; the RNN-vs-NN difference may depend on their specific NN/ATA implementation and on exact parameter values; no weight-dependence or homeostatic-rescue analysis; simulation horizon is modest; no theoretical drift derivation.
- **Idea for our contribution:** Run a pre-registered, seeded multi-run replication of the RNN/NN/ATA ablation across dt and event-order/Δt = 0 handling, logging time-to-silence, mean weight trajectories and success rates, to test whether RNN's advantage is robustness to `a+`/`a-` balance or an artifact of parameterization and simulator spike-ordering.

---

### 10. Manz & Memmesheimer (2023) — pure pair STDP can be self-stabilizing without fast homeostasis

- **Title:** Purely STDP-based assembly dynamics: Stability, learning, overlaps, drift and aging
- **Authors:** Paul Manz, Raoul-Martin Memmesheimer
- **Year:** 2023
- **Venue:** *PLoS Computational Biology* 19(4):e1011006
- **Identifier:** DOI `10.1371/journal.pcbi.1011006` — https://doi.org/10.1371/journal.pcbi.1011006 ; preprint DOI `10.1101/2022.06.20.496825` ; code https://github.com/axionmonodromy/purely-STDP-assemblies
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1371/journal.pcbi.1011006` — Crossref matched (title 1.0, authors 2/2, year 2023); OpenAlex matched (title 1.0, authors 2/2, year 2023, is_retracted=false); doi.org handle responseCode=1; alt DOI `10.1101/2022.06.20.496825` resolved (Crossref+OpenAlex: title "Purely STDP-based assembly dynamics: stability, learning, overlaps, drift and aging", 2022, doi.org handle responseCode=1, is_retracted=false); GitHub repo `axionmonodromy/purely-STDP-assemblies` verified HTTP 200 via GitHub REST API on 2026-12-17 (created 2023-02-06, pushed 2023-03-13; README fetched, starts: "# purely-STDP-assemblies This is the code for the article "Purely STDP-based ass…"). Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Earlier models of Hebbian cell assemblies needed additional fast homeostatic normalization (often on biologically implausible timescales) to prevent runaway growth and exploding activity; it was unclear whether pure STDP can generate and maintain stable assemblies without such control.
- **HOW:** Networks of stochastic linear Poisson ("Hawkes") neurons (implicitly balanced by inhibition) with additive pair-based STDP using a symmetric excitatory temporal window with negative integral (`A_p > 0`, `A_d < 0`, `|A_p| > |A_d|`, `τ_p < τ_d`) and hard clipping in `[0, w_max]`. Derives a quasistationary weight-drift approximation from spike-train cross-correlations using Plancherel's theorem and a motif expansion in powers of the connectivity matrix; analyzes homogeneous assemblies of size `N`; simulates spontaneous formation, learned assemblies, overlaps, representational drift and aging.
- **WHAT:** Pure STDP can form and stably maintain assemblies without fast homeostasis. Assembly growth saturates because temporally imprecise correlated spikes from higher-order motifs make the drift negative for large `N` when the STDP window integral is negative (`f0 < 0`), while small assemblies potentiate and grow. In contrast, if `f0 > 0`, sufficiently large assemblies keep growing and the network produces pathological runaway activity. The model supports learning from correlated external input, prominent stable overlaps between assemblies, transient overlap-based drift, and predicts larger assemblies when connectivity decreases (aging).
- **Relevance:** Recent constructive counterpoint to "fast homeostasis is necessary" (Zenke et al. 2013): shows stability can emerge from depression dominance + correlation timescales + hard bounds in pure pair STDP — the same ingredients present in Masquelier/Hathway's RNN baseline (`a- τ- > a+ τ+`, bounded weights), giving a theoretical language for why RNN self-limits on the learning timescale.
- **Limitation:** Symmetric pair-based STDP with Poisson/Hawkes neurons and additive hard-bounded weights; no RNN/NN/ATA pairing comparison and no continuous embedded-pattern/distractor benchmark; relies on timescale separation and specific parameter regimes.
- **Idea for our contribution:** Use its negative-integral + correlation-timescale drift criterion to predict the stability boundary of the RNN baseline across `a+`/`a-` and background rate, and verify in simulation where increasing `a+` triggers runaway potentiation versus silence.

---

### Negative / contradiction results at a glance

| Source | Negative / contradictory finding |
|---|---|
| Izhikevich & Desai (2003) | All-to-all STDP pairing fails to reproduce the BCM learning rule; only nearest-neighbour pairing does. |
| Zenke, Hennequin & Gerstner (2013) | Homeostasis on experimentally observed slow (hours–days) timescales cannot stabilize recurrent triplet-STDP networks; runaway potentiation occurs unless rate detection acts on seconds–minutes. Slow weight decay makes weights unimodal but does not remove this requirement. |
| Babadi & Abbott (2016) | With their originally fitted parameters, none of the triplet/suppression/NMDAR multi-spike STDP models yields synaptic competition; triplet and suppression models are unstable (weights cluster at upper bound). Even pair-based STDP is only partially stable (U-shaped/bimodal under hard bounds), with competition restricted to a narrow parameter regime. |
| Hathway & Goodman (2018) | With Masquelier et al.'s parameters, standard NN and ATA rules both rapidly depress all weights and silence the output neuron (<1 s); retuned ATA gives only transient specificity, and no working standard-NN parameters were found. Pattern finding depends on the RNN rule, dt ≤ 1e-4 s, kernel EPSP shape, and Δt = 0 handling. |
| Manz & Memmesheimer (2023) | The stabilizing mechanism is conditional: if the STDP window integral is positive (`f0 > 0`), large assemblies grow without bound and network activity diverges; only depression-dominant windows (`f0 < 0`) with the right correlation timescales self-stabilize. |

---

### Exact search queries run (retrieval date: 2026-12-17)

#### Web search (`websearch`)
1. `Hathway Goodman 2018 STDP repeating spike patterns continuous spike trains`
2. `STDP nearest-neighbour vs all-to-all reduced symmetric rule Morrison Diesmann Gerstner 2008`

#### OpenAlex API (`https://api.openalex.org/works?search=...`)
3. `Hathway Goodman spike-timing-dependent plasticity` (per-page=10)
4. `spike timing dependent plasticity stability homeostasis`, filter `from_publication_date:2015-01-01` (cited_by_count desc)
5. `spike-timing-dependent plasticity stability homeostasis`, filter `from_publication_date:2015-01-01,to_publication_date:2026-12-31`, sort `cited_by_count:desc`
6. `spike timing dependent plasticity nearest neighbour all-to-all pairing scheme`, sort `cited_by_count:desc`
7. `STDP repeating spike patterns continuous spike trains`, sort `cited_by_count:desc`
8. `triplet STDP voltage-based STDP weight dependence`, filter `from_publication_date:2010-01-01`, sort `cited_by_count:desc`
9. `spike-timing dependent plasticity runaway instability synaptic weight`, sort `cited_by_count:desc`
10. `Hathway Goodman replication spike timing dependent plasticity`, sort `cited_by_count:desc`
11. Exact-title lookups via OpenAlex `search=`: `Phenomenological models of synaptic plasticity based on spike timing`; `Spike-timing-dependent plasticity in balanced random networks`; `Stable Hebbian learning from spike timing-dependent plasticity`; `Learning input correlations through nonlinear temporally asymmetric Hebbian plasticity`; `Triplets of spikes in a model of spike timing-dependent plasticity`; `Connectivity reflects coding: a model of voltage-based STDP with homeostasis`; `Synaptic plasticity in neural networks needs homeostasis with a fast rate detector`; `Diverse synaptic plasticity mechanisms orchestrated to form and retrieve memories in spiking neural networks`; `Relating STDP to BCM`; `Spike-timing dependent plasticity finds the start of repeating patterns in continuous spike trains` (later title lookups hit HTTP 429 and were completed via Crossref/PubMed).

#### Crossref API (`https://api.crossref.org/works?query.bibliographic=...`)
12. `Synaptic plasticity in neural networks needs homeostasis with a fast rate detector Zenke Hennequin Gerstner`
13. `Relating STDP to BCM Izhikevich Desai`
14. `Synaptic plasticity taming the beast Abbott Nelson`
15. `spike-timing-dependent plasticity stability homeostasis weight dependence`, filter `from-pub-date:2015-01-01`
16. `spike-timing-dependent plasticity spike pairing scheme nearest-neighbour all-to-all`, filter `from-pub-date:2012-01-01`
17. `triplet spike-timing-dependent plasticity model`, filter `from-pub-date:2010-01-01`
18. `voltage-based STDP model homeostasis`, filter `from-pub-date:2012-01-01`
19. `STDP repeating spatiotemporal spike pattern learning limitations noise`
20. Direct DOI verification (`https://api.crossref.org/works/<doi>`) for every DOI candidate listed in this file (plus several rejected candidates whose returned titles/authors showed a guessed DOI was wrong, e.g. `10.1371/journal.pcbi.1004195` and `10.1162/089976603321780272` — not used).

#### Semantic Scholar Graph API (`https://api.semanticscholar.org/graph/v1/paper/search`)
21. `spike-timing-dependent plasticity nearest-neighbour all-to-all pairing scheme`
22. `spike-timing-dependent plasticity stability homeostasis runaway` (year `2015-2026`)
23. `failure of spike-timing-dependent plasticity learning repeating patterns`
24. `voltage-based STDP homeostasis`
- Note: all four Semantic Scholar bulk searches returned **HTTP 429** (rate limited) and were not used for discovery. Single-DOI Graph lookups later worked for `10.1523/JNEUROSCI.23-09-03697.2003` (no abstract returned) and `10.1007/s00422-008-0233-1` (abstract returned).

#### Europe PMC / NCBI PubMed (abstract and metadata checks)
- Europe PMC REST `search?query=DOI:"<doi>"&resultType=core`: attempted for `10.1371/journal.pcbi.1011006`, `10.1371/journal.pcbi.1007835`, `10.1038/nn.2479`, `10.1523/JNEUROSCI.23-09-03697.2003`, `10.1007/s00422-008-0233-1` (some requests timed out or returned HTTP 500; the Manz & Memmesheimer abstract was retrieved successfully).
- NCBI E-utilities `esearch` + `efetch` for `10.1523/JNEUROSCI.23-09-03697.2003[doi]` → PMID `12736341` (abstract retrieved).

#### Direct pages fetched for abstracts / full text
- `https://neural-reckoning.org/pub_re_stdp_repeating_patterns.html` (Hathway & Goodman landing page)
- `https://raw.githubusercontent.com/ReScience-Archives/Hathway-Goodman-2018/master/article/Hathway-Goodman-2018.md` (full replication article text)
- `https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1004750` (Babadi & Abbott 2016)
- `https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003330` (Zenke et al. 2013)
- `https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1011006` (Manz & Memmesheimer 2023)
- `https://www.nature.com/articles/nn.2479` (Clopath et al. 2010)
- `https://journals.aps.org/prresearch/abstract/10.1103/3p1v-k79k` (Socolovsky & Shamir 2026; checked but not included among the final 10)
- `https://zenodo.org/api/records/1327348` and `https://api.datacite.org/dois/10.5281/zenodo.1327348` (Hathway & Goodman DOI verification)

---

## Lane 2 — Spiking pattern recognition and temporal coding

- **Task:** A4 literature swarm, lane 2 of 8 (read-only lane; output is this file only)
- **Target contribution:** clean-room replication of Hathway & Goodman (2018), *[Re] Spike Timing Dependent Plasticity Finds the Start of Repeating Patterns in Continuous Spike Trains* (ReScience 4(1):#6; DOI `10.5281/zenodo.1327348`, verified via DataCite + doi.org Handle API), which replicates Masquelier, Guyonneau & Thorpe (2008), *PLoS ONE* 3(1):e1377 (DOI `10.1371/journal.pone.0001377`)
- **Retrieval date:** 2026-12-17
- **Counts:** 14 unique works retrieved and DOI-verified (10 delivered below + 4 verified extras at end); **10/10 delivered sources verified** (Crossref DOI lookup, OpenAlex DOI lookup and/or doi.org Handle API; no invented identifiers). 2 of the 10 (Humble 2012, Dong 2023) were verified via OpenAlex + doi.org Handle because direct Crossref DOI lookups hit HTTP 429 on the verification pass (Dong 2023 also returned in a successful Crossref bibliographic query).
- **Lane coverage:** baseline model, competitive/multi-pattern learning, rate-modulated/robust coding, sequence learning, overlapping patterns, unsupervised STDP SNN advances (2015–2023), and critical/failure results; event-based vision and audio are only partially covered (see "Coverage gaps").

---

### Delivered sources (10)

#### L2-01 — Masquelier, Guyonneau & Thorpe (2008): STDP finds the start of repeating patterns in continuous spike trains

- **Title:** Spike Timing Dependent Plasticity Finds the Start of Repeating Patterns in Continuous Spike Trains
- **Authors:** Timothée Masquelier; Rudy Guyonneau; Simon J. Thorpe
- **Year:** 2008
- **Venue:** PLoS ONE 3(1): e1377
- **Identifier:** DOI `10.1371/journal.pone.0001377` — https://doi.org/10.1371/journal.pone.0001377
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1371/journal.pone.0001377` — Crossref matched (title 1.0, authors 3/3, year 2008); OpenAlex matched (title 1.0, authors 3/3, year 2008, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Tests whether STDP's "early spike" preference (shown for discrete spike volleys) still lets one neuron localise a repeating spatiotemporal pattern hidden in continuous, equal-rate spike trains with no stimulus-onset cue.
- **HOW:** One LIF neuron (τm = 10 ms) receives 2,000 continuously firing afferents; a 50 ms pattern repeats at irregular intervals on half the afferents (relative frequency 1/4, 1 ms jitter, 10 Hz spontaneous activity, matched mean rates); additive pair-based STDP with weights clipped to [0, 1]; batches of 100 simulations sweep five parameters.
- **WHAT:** Baseline success is 96% of trials: selectivity emerges by ~13.5 s (~70 pattern presentations), converges to ~4 ms latency after pattern onset, with 99.1% hit rate and zero false alarms over the last 150 s and bimodal weights (potentiated early-pattern synapses, depressed rest). Reported failure boundaries (Fig. 7): success stays high only for pattern relative frequency >15% and drops at fixed frequency as duration grows (97% at 40 ms, 96% at 50 ms, 93% at 60 ms, 59% at 100 ms, 46% at 150 ms); jitter >3 ms impairs learning; success falls below 1/3 of afferents in the pattern; 10% spike deletion gives 82%.
- **Relevance to our target:** This is the model, protocol and headline metric set our clean-room replication re-runs; its Fig. 7 degradation curves are ready-made, falsifiable extension targets for our project.
- **Limitation:** Single neuron, single pattern, 96% (not 100%) baseline requiring five tuned parameters; only learns the earliest part of a ≤~60 ms pattern; weight-clipping and discretisation details drive results.
- **Concrete idea for our contribution:** Pre-register the 2008 Fig. 7 boundaries (duration 100/150 ms, jitter 3 ms, afferent fraction 1/3, 10% deletion; extend relative frequency to 0.5) as replication-extension arms and test whether our clean-room code reproduces the reported drop-offs (59%/46%).

#### L2-02 — Masquelier, Guyonneau & Thorpe (2009): Competitive STDP-based spike pattern learning

- **Title:** Competitive STDP-Based Spike Pattern Learning
- **Authors:** Timothée Masquelier; Rudy Guyonneau; Simon J. Thorpe
- **Year:** 2009
- **Venue:** Neural Computation 21(5): 1259–1276
- **Identifier:** DOI `10.1162/neco.2008.06-08-804` — https://doi.org/10.1162/neco.2008.06-08-804
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1162/neco.2008.06-08-804` — Crossref matched (title 1.0, authors 3/3, year 2009); OpenAlex matched (title 1.0, authors 3/3, year 2009, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Extends the single-neuron/single-pattern 2008 setup to the realistic case of multiple repeating patterns and multiple STDP neurons competing for them.
- **HOW:** Several LIF "listening" neurons with STDP receive the same afferents and are coupled by strong lateral inhibition implementing one-winner-take-all (first neuron to fire suppresses the others); simulated on inputs with multiple embedded patterns in Poisson-like distractors.
- **WHAT:** The population self-organises without supervision: neurons specialise on different patterns (preventing duplicates) or code one pattern by successive firings of several segment-selective neurons, yielding a distributed population code.
- **Relevance to our target:** Supplies the multi-neuron competition/readout logic and the "segment" observation later used by chains (Humble 2012); relevant if our contribution adds WTA or multiple patterns.
- **Limitation:** Hard winner-take-all is a strong idealisation; qualitative small-scale demonstration; each neuron solves only a fragment, not temporal order.
- **Concrete idea for our contribution:** Add a 2–4 neuron WTA readout to an extension arm with two embedded patterns and measure how often neurons partition onto distinct patterns versus duplicate or split one pattern into segments.

#### L2-03 — Gilson, Masquelier & Hugues (2011): STDP allows fast rate-modulated coding with Poisson-like spike trains

- **Title:** STDP Allows Fast Rate-Modulated Coding with Poisson-Like Spike Trains
- **Authors:** Matthieu Gilson; Timothée Masquelier; Etienne Hugues
- **Year:** 2011
- **Venue:** PLoS Computational Biology 7(10): e1002231
- **Identifier:** DOI `10.1371/journal.pcbi.1002231` — https://doi.org/10.1371/journal.pcbi.1002231
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1371/journal.pcbi.1002231` — Crossref matched (title 1.0, authors 3/3, year 2011); OpenAlex matched (title 1.0, authors 3/3, year 2011, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Experimental evidence for repeating patterns is mostly rate-modulated PSTHs with trial variability, not fixed spike times; asks whether and when STDP can learn such patterns.
- **HOW:** Analytical cross-correlogram treatment of pattern-induced spike-time correlations plus simulations of a single STDP neuron driven by inhomogeneous Poisson inputs (fixed timing S, jittered SJ, rate-modulated R models).
- **WHAT:** STDP learns repeating rate-modulated patterns if covarying rate modulations occur within the STDP timescale (~10–20 ms) on enough inputs (~100 of 1,000); trained neurons detect the pattern a few ms after presentation despite imprecise spike times and variable spike counts.
- **Relevance to our target:** Gives the learnability condition for continuous spike-train pattern detection and shows robustness to temporal imprecision—frames our jitter/noise and rate-vs-time-coding analyses.
- **Limitation:** Single neuron, single pattern, feed-forward; needs fast co-modulation across many afferents; no multi-pattern, overlap, or stability analysis.
- **Concrete idea for our contribution:** Add a rate-modulated (PSTH-style) version of the 50 ms pattern with jittered trials and variable spike counts, and measure the PSTH-width/jitter boundary at which the replicated learner ceases to converge.

#### L2-04 — Humble, Denham & Wennekers (2012): Spatio-temporal pattern recognizers using spiking neurons and STDP

- **Title:** Spatio-temporal pattern recognizers using spiking neurons and spike-timing-dependent plasticity
- **Authors:** James Humble; Susan L. Denham; Thomas Wennekers
- **Year:** 2012
- **Venue:** Frontiers in Computational Neuroscience 6: 84
- **Identifier:** DOI `10.3389/fncom.2012.00084` — https://doi.org/10.3389/fncom.2012.00084
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.3389/fncom.2012.00084` — Crossref matched (title 1.0, authors 3/3, year 2012); OpenAlex matched (title 1.0, authors 3/3, year 2012, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** A single STDP neuron only adapts to the start/one segment of a repeating pattern; can STDP be extended to longer spatio-temporal sequences that encode order?
- **HOW:** Multiple LIF neurons with STDP and mutual plastic connections under global WTA form segment-selective units and feed-forward chains requiring both the correct input segment and the previous neuron's firing; compares nearest-neighbour vs all-to-all STDP, stitches learned chains, and tests speed variation, EPSP rise time and membrane noise.
- **WHAT:** Chains like finite-state automata/synfire chains form: nearest-neighbour STDP yields nearest-neighbour links, all-to-all STDP yields multi-stage order-respecting links; chain robustness to speed variation depends on EPSP rise time and membrane noise. Authors note per-neuron segment responses are order-blind (segments can be swapped) and keep patterns at 50 ms because Masquelier et al. (2008) performance drops to 59% at 100 ms and 46% at 150 ms.
- **Relevance to our target:** Documents the sequence-order gap of the 2008 design and links EPSP kinetics/noise to robustness—directly relevant to our sequence extension and EPSP-kernel route.
- **Limitation:** Simulation-only proof of concept; chain formation relies on WTA and noise-driven symmetry breaking; no parameter-sensitivity maps or benchmarks.
- **Concrete idea for our contribution:** Add a cheap order test (patterns A,B shown as AB vs BA, plus a 100 ms concatenated pattern): a single replicated neuron should be order-blind while a two-neuron chain discriminates; also measures the 59% duration drop directly.

#### L2-05 — Krunglevicius (2015): Competitive STDP learning of overlapping spatial patterns

- **Title:** Competitive STDP Learning of Overlapping Spatial Patterns
- **Authors:** Dalius Krunglevicius
- **Year:** 2015
- **Venue:** Neural Computation 27(8): 1673–1685
- **Identifier:** DOI `10.1162/neco_a_00753` — https://doi.org/10.1162/neco_a_00753
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1162/neco_a_00753` — Crossref matched (title 1.0, authors 1/1, year 2015); OpenAlex matched (title 1.0, authors 1/1, year 2015, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** In competitive STDP networks learning multiple patterns, heavily overlapping ("mutually inclusive") patterns interfere: a neuron trained on pattern F also responds to a new pattern E that contains F and adapts its weights, forgetting F; parameter optimality also depends on pattern size.
- **HOW:** Competitive spiking WTA network augmented with vertical inhibition and a Euclidean distance-dependent synaptic strength factor; trained with STDP on the first ten letters of the Braille alphabet (spatial patterns).
- **WHAT:** The added mechanisms fix pattern-size-dependent parameter optimality and significantly reduce the probability of forgetting already-learned patterns under overlap; the network learns overlapping patterns without new patterns overwriting old selectivity.
- **Relevance to our target:** Clearest follow-up on overlapping patterns; supplies the failure mechanism (forgetting under overlap) and candidate mitigations for our overlap/interference extension.
- **Limitation:** Static spatial patterns only (not temporal spike trains); Braille toy benchmark; heuristic additions without convergence proof; short letter.
- **Concrete idea for our contribution:** Run an overlap stress arm: after training on pattern A, expose the neuron to A∪B (or a partly overlapping pattern) and measure weight drift and hit-rate loss on A, with and without distance-dependent weight scaling—quantifies overlap fragility of the replicated baseline.

#### L2-06 — Diehl & Cook (2015): Unsupervised learning of digit recognition using STDP

- **Title:** Unsupervised learning of digit recognition using spike-timing-dependent plasticity
- **Authors:** Peter U. Diehl; Matthew Cook
- **Year:** 2015
- **Venue:** Frontiers in Computational Neuroscience 9: 99
- **Identifier:** DOI `10.3389/fncom.2015.00099` — https://doi.org/10.3389/fncom.2015.00099
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.3389/fncom.2015.00099` — Crossref matched (title 1.0, authors 2/2, year 2015); OpenAlex matched (title 1.0, authors 2/2, year 2015, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Shows that STDP combined with other biologically plausible mechanisms can learn useful representations without labels or rate-to-spike network conversion.
- **HOW:** Conductance-based LIF SNN with Poisson rate-coded MNIST input, an excitatory STDP layer with time-dependent weight changes, adaptive spiking threshold, lateral inhibition and weight normalisation; labels assigned post hoc to the most responsive neuron.
- **WHAT:** Reaches 95% accuracy on MNIST without supervision (above prior unsupervised SNNs), with performance scaling in neuron count and remaining similar across four different learning rules—robustness attributed to the full combination of mechanisms.
- **Relevance to our target:** Canonical 2015+ demonstration that unsupervised STDP pattern recognition works beyond toy patterns; anchors the "adaptive threshold + lateral inhibition make STDP robust" claim that our hyperpolarisation/adaptive-threshold necessity test probes.
- **Limitation:** Static images as Poisson rates; single trainable layer; 95% far below supervised (~99.5%); success depends on several non-STDP mechanisms; no continuous pattern-embedding or order analysis.
- **Concrete idea for our contribution:** Treat the adaptive threshold/hyperpolarisation term as an ablation factor (present/absent) crossed with learning rule in our replication to quantify whether STDP alone suffices, since Diehl & Cook report rule-insensitivity only with the full mechanism set.

#### L2-07 — Kheradpisheh, Ganjtabesh, Thorpe & Masquelier (2018): STDP-based spiking deep CNN for object recognition

- **Title:** STDP-based spiking deep convolutional neural networks for object recognition
- **Authors:** Saeed Reza Kheradpisheh; Mohammad Ganjtabesh; Simon J. Thorpe; Timothée Masquelier
- **Year:** 2018 (Neural Networks 99, March 2018; online late 2017)
- **Venue:** Neural Networks 99: 56–67
- **Identifier:** DOI `10.1016/j.neunet.2017.12.005` — https://doi.org/10.1016/j.neunet.2017.12.005
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1016/j.neunet.2017.12.005` — Crossref matched (title 1.0, authors 4/4, year 2018); OpenAlex matched (title 1.0, authors 4/4, year 2017, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Prior STDP SNNs were shallow with only one trainable layer; tests whether STDP can train a deep convolutional hierarchy when combined with temporal (latency) coding.
- **HOW:** Multi-layer SNN of STDP-trained convolutional layers interspersed with pooling layers; rank-order/latency temporal coding (strongest activations fire first); trained layer-wise and unsupervised on natural images, then read out by a classifier.
- **WHAT:** Hierarchy emerges (edge detectors → object prototypes) from a few tens of examples per category with very sparse activity (a few thousand spikes/image); robust category information in a few hundred higher-order neurons on Caltech 101, ETH-80 and MNIST, outperforming random-crop HMAX and autoencoders.
- **Relevance to our target:** Shows the STDP + temporal-coding principle from Masquelier (2008) scaling into deep feature learning; key modern citation anchor for temporal coding in our discussion.
- **Limitation:** Still requires a supervised classifier on top; greedy layer-wise STDP; static images converted to spike latencies rather than continuous embedded spike trains; computationally heavy.
- **Concrete idea for our contribution:** Mirror the latency-code mechanism at the single-neuron level: encode the embedded pattern via rank-order first-spike latencies and verify the replicated neuron shifts its response to the earliest spikes ("start of pattern"), linking our result to the layer-1 behaviour exploited here.

#### L2-08 — Masquelier & Kheradpisheh (2018): Optimal localist and distributed coding of spatiotemporal spike patterns through STDP

- **Title:** Optimal Localist and Distributed Coding of Spatiotemporal Spike Patterns Through STDP and Coincidence Detection
- **Authors:** Timothée Masquelier; Saeed Reza Kheradpisheh
- **Year:** 2018
- **Venue:** Frontiers in Computational Neuroscience 12: 74
- **Identifier:** DOI `10.3389/fncom.2018.00074` — https://doi.org/10.3389/fncom.2018.00074
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.3389/fncom.2018.00074` — Crossref matched (title 1.0, authors 2/2, year 2018); OpenAlex matched (title 1.0, authors 2/2, year 2018, is_retracted=false); doi.org handle responseCode=1; GitHub repo `ModelDBRepository/244684` verified HTTP 200 via GitHub REST API on 2026-12-17 (created 2018-09-13, pushed 2018-09-13; description "Optimal Localist and Distributed Coding Through STDP (Masquelier & Kheradpisheh 2018)"). Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Earlier STDP studies mostly produced localist coding (one pattern per neuron); asks whether one STDP neuron can optimally detect several patterns (distributed coding) and under which parameters.
- **HOW:** Analytic SNR for a threshold-free LIF coincidence detector with non-plastic unitary synapses under homogeneous Poisson noise; simulations of a LIF neuron with additive STDP exposed to P = 5, 10, 20, 40 embedded patterns while sweeping STDP parameters and adaptive threshold θ0.
- **WHAT:** SNR decreases slowly with P (31 at P=5 → 6.7 at P=40); with tuned parameters and a low adaptive threshold, STDP learns nearly all patterns (39.5/40 on average at P=40; 96.5% hit rate; zero false alarms) and can reach theoretical optimality, but only 58% of P=40 simulations are optimal; higher thresholds yield localist coding only, and stability with multiple patterns is flagged as an open issue.
- **Relevance to our target:** Quantitative multi-pattern extension of the 2008 paradigm; provides explicit targets (SNR, hit rate, threshold regime) for an extension arm and a stability caveat for claims.
- **Limitation:** Theory applies to single neurons/feed-forward networks (authors acknowledge not recurrent); assumes homogeneous Poisson noise and non-plastic unitary synapses; multi-pattern stability unsolved.
- **Concrete idea for our contribution:** Add a P = 2–10 pattern arm in the replicated Poisson background and test whether lowering the adaptive threshold increases learned-pattern count while measuring seed-to-seed weight stability.

#### L2-09 — Vigneron & Martinet (2020): A critical survey of STDP in spiking neural networks for pattern recognition

- **Title:** A critical survey of STDP in Spiking Neural Networks for Pattern Recognition
- **Authors:** Alex Vigneron; Jean Martinet
- **Year:** 2020
- **Venue:** 2020 International Joint Conference on Neural Networks (IJCNN), pp. 1–9
- **Identifier:** DOI `10.1109/ijcnn48605.2020.9207239` — https://doi.org/10.1109/ijcnn48605.2020.9207239
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1109/ijcnn48605.2020.9207239` — Crossref matched (title 1.0, authors 2/2, year 2020); OpenAlex matched (title 1.0, authors 2/2, year 2020, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** STDP is widely used across unsupervised, supervised and reinforcement SNN settings, but variants and definitions are scattered; the paper offers a critical consolidation for pattern recognition.
- **HOW:** Survey and categorisation of STDP variants, discussion of their specificities and applications from a pattern-recognition perspective, and compilation of pattern-recognition definitions used in machine learning.
- **WHAT:** Provides a taxonomy of STDP variants and their uses and shows how varied formulations/definitions complicate comparison of STDP-based pattern-recognition results (abstract-level: the HAL full text was blocked by a bot challenge during this pass, so claims are limited to the verified abstract).
- **Relevance to our target:** Supports our framing that rule definition and parameter reporting matter (pairing scheme, hard bounds, hyperpolarisation term) and supplies related-work language.
- **Limitation:** Conference-length survey with no new experiments; full text not verified in this lane pass (abstract/metadata verified only).
- **Concrete idea for our contribution:** Use its variant taxonomy to name the exact STDP rule family and pairing scheme our replication implements, and organise a compact rule-comparison table (e.g., pair-based additive vs nearest-neighbour vs triplet) in the contribution.

#### L2-10 — Dong, Zhao, Li & Zeng (2023): An unsupervised STDP-based spiking neural network inspired by biologically plausible learning rules and connections

- **Title:** An unsupervised STDP-based spiking neural network inspired by biologically plausible learning rules and connections
- **Authors:** Yiting Dong; Dongcheng Zhao; Yang Li; Yi Zeng
- **Year:** 2023
- **Venue:** Neural Networks 165: 799–808
- **Identifier:** DOI `10.1016/j.neunet.2023.06.019` — https://doi.org/10.1016/j.neunet.2023.06.019
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1016/j.neunet.2023.06.019` — Crossref matched (title 1.0, authors 4/4, year 2023); OpenAlex matched (title 1.0, authors 4/4, year 2023, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Unsupervised STDP-only SNNs train inefficiently and perform poorly; asks how to improve them without labels or backpropagation.
- **HOW:** Adds an adaptive synaptic filter (short-term synaptic plasticity), an adaptive spiking threshold, an adaptive lateral inhibitory connection, and a samples-temporal-batch STDP (STB-STDP) update; evaluated on MNIST, Fashion-MNIST, CIFAR-10 and small-sample regimes.
- **WHAT:** States explicitly that "spiking neural networks trained with STDP alone is inefficient and perform poorly"; the combined model accelerates training, achieves state-of-the-art among unsupervised STDP-based SNNs on MNIST and Fashion-MNIST, is the first unsupervised STDP-based SNN applied to CIFAR-10, and exceeds a same-structure supervised ANN in the small-sample setting.
- **Relevance to our target:** Recent 2023 advance plus a citable negative premise about vanilla STDP at scale; motivates ablating added mechanisms (adaptive threshold/filter/lateral inhibition) in our extension experiments.
- **Limitation:** Gains are confounded by several added mechanisms; still below supervised deep accuracy on complex datasets; no continuous spike-train pattern-detection or latency analysis.
- **Concrete idea for our contribution:** Run a "mechanism ladder" ablation: pair-based STDP baseline → + adaptive threshold/hyperpolarisation → + short-term filter → + lateral inhibition, measuring convergence speed and hit rate at each rung so the contribution quantifies what bare STDP can and cannot do.

---

### Negative / contradiction / failure results (field-level summary)

1. **L2-01 (same paper as baseline):** the headline "STDP finds repeating patterns" claim is bounded. Baseline success is 96%, and success drops sharply with longer patterns at constant relative frequency (59% at 100 ms, 46% at 150 ms), lower pattern relative frequency (<~15%), jitter >3 ms, <1/3 afferents carrying the pattern, and 10% spike deletion (82%).
2. **L2-04 (order blindness):** single STDP neurons learn a segment regardless of when it occurs; swapping pattern segments leaves per-neuron responses unchanged. Temporal order requires a chain of neurons, not the 2008 single-neuron mechanism.
3. **L2-05 (overlap forgetting):** in competitive STDP, heavily overlapping ("mutually inclusive") patterns let a newly learned pattern overwrite a previously learned one; fixes require extra mechanisms (vertical inhibition + Euclidean distance-dependent weight factor).
4. **L2-08 (optimality is conditional):** STDP reaches the theoretical optimal multi-pattern detector in only 58% of P=40 simulations; higher adaptive thresholds give localist coding only; stability with multiple patterns is an open issue.
5. **L2-10 (blunt negative premise):** "SNNs trained with STDP alone is inefficient and perform poorly" — performance gains come from added adaptive filter/threshold/inhibition mechanisms and batched updates.
6. **L2-09 (critical survey):** fragmentation of STDP variants/definitions makes comparisons hard (abstract-level claim only).
7. **Apparent contradiction to carry into synthesis:** L2-01/L2-08 show STDP can be optimal/selective for one or several embedded patterns in Poisson noise with tuned parameters, whereas L2-06/L2-10 report that STDP alone is inefficient/poor at dataset scale and needs adaptive mechanisms. The regimes differ (single neuron, few patterns, equal-rate Poisson distractor streams vs many-class datasets with many neurons and long training); our replication plus ablations can map the boundary explicitly.

### Key themes for our contribution

- **Earliest-spike ("start of pattern") bias** is the robust, replicated phenomenon (L2-01, L2-02, L2-08; also the latency-coding premise of L2-07). It is also what makes single neurons order-blind (L2-04).
- **Robustness is parameter- and precision-bounded:** jitter <3 ms, relative frequency >15%, pattern duration ≤~60 ms, ≥1/3 afferents (L2-01); low-resolution/quantised weights and hardware constraints degrade STDP (see extra E-02); rate-modulated inputs work only with fast co-modulation across many afferents (L2-03).
- **Extra mechanisms carry the performance:** adaptive threshold/hyperpolarisation, lateral inhibition, synaptic filtering (L2-06, L2-08, L2-10)—directly relevant to our hyperpolarisation/adaptive-threshold and EPSP-kernel extension routes.
- **Multi-pattern, overlap, and order are the recognized frontier** (L2-02, L2-04, L2-05, L2-08), matching candidate extension directions in the plan.
- **Gap candidate:** the 2008 Fig. 7 robustness surfaces (duration/frequency/jitter/afferent-fraction/deletion) and the 2018 multi-pattern optimum have not, to what this lane retrieved, been independently replication-tested at the single-neuron level; our clean-room replication can pre-register them as extension arms (not asserted as an exhaustive novelty claim—A5/A6 must check).

### Coverage gaps and caveats for this lane

- **Audio/speech STDP pattern learning:** not covered by a delivered source. The Crossref query for unsupervised STDP speech/audio recognition returned mostly image/video/action-recognition papers plus a review (Rahman & Yusoff 2025, DOI `10.1016/j.neucom.2024.129170`, verified via Crossref; not included); no strong primary audio-pattern-learning source was retrieved in the 6–10 slot.
- **Perrinet follow-ups:** the query `Perrinet spike coding STDP pattern` surfaced only Perrinet (2004), *Emergence of filters from natural scenes in a sparse spike coding scheme* (Neurocomputing; DOI `10.1016/j.neucom.2004.01.133`), which is sparse spike coding, not an STDP repeating-pattern follow-up; excluded.
- **L2-09 full text** was not accessible (HAL/archives-ouvertes bot challenge); only abstract/metadata claims are recorded.

---

### Verified extras (cap reached at 10; screened, not counted in the delivered 10)

- **E-01 — Safa, Ocket, Bourdoux, Sahli, Catthoor & Gielen (2022).** *Event Camera Data Classification Using Spiking Networks with Spike-Timing-Dependent Plasticity.* IJCNN 2022, pp. 1–8. DOI `10.1109/IJCNN55064.2022.9892362` — **VERIFIED (2026-12-17)** (A5: Crossref + OpenAlex title/authors/year matched; doi.org handle responseCode=1; OpenAlex is_retracted=false). One line: optimization-based STDP feature-learning framework for event-camera data (N-MNIST, CIFAR10-DVS, IBM DVS128 Gesture), reporting +9.3% N-MNIST and +7.74% DVS128 Gesture over prior STDP systems; covers event-based vision and STDP parameter tuning.
- **E-02 — Gautam & Kohno (2023).** *Adaptive STDP-based on-chip spike pattern detection.* Frontiers in Neuroscience 17: 1203956. DOI `10.3389/fnins.2023.1203956` — **DEDUPLICATED (2026-12-17)** → merged into **Lane 3 §8** (canonical, richer extraction; DOI **VERIFIED (2026-12-17)** there: Crossref + OpenAlex matched, doi.org handle responseCode=1, is_retracted=false). One line: documents a concrete hardware-precision failure mode—STDP performance deteriorates on neuromorphic chips because synaptic efficacy is limited to ≤6 bits versus 64-bit simulation, while adaptive STDP with 4-bit weights preserves noisy spatiotemporal pattern detection on a 250 nm CMOS chip.
- **E-03 — Vieth & Triesch (2025).** *Stabilizing sequence learning in stochastic spiking networks with GABA-Modulated STDP.* Neural Networks 183: 106985. DOI `10.1016/j.neunet.2024.106985` — **VERIFIED (2026-12-17)** (A5: Crossref + OpenAlex title/authors matched; Crossref year 2025, OpenAlex online year 2024; doi.org handle responseCode=1; OpenAlex is_retracted=false). One line: GABA-modulated STDP stabilises unsupervised learning and spontaneous replay of complex temporal sequences (text/visual) in recurrent spiking networks; recent sequence-learning stability result.
- **E-04 — Demin, Nekhaev, Surazhevsky, Nikiruy, Emelyanov, Nikolaev, Rylkov & Kovalchuk (2021).** *Necessary conditions for STDP-based pattern recognition learning in a memristive spiking neural network.* Neural Networks 134: 64–75. DOI `10.1016/j.neunet.2020.11.005` — **VERIFIED (2026-12-17)** (A5: Crossref + OpenAlex title/authors matched; Crossref year 2021, OpenAlex online year 2020; doi.org handle responseCode=1; OpenAlex is_retracted=false). One line: shows STDP-based unsupervised learning converges only in a restricted parameter region and derives a "correlation growth–anticorrelation decay" necessary-condition principle for tuning local rules.

---

### Exact search queries and retrieval log (2026-12-17)

**Web search (websearch tool):**
1. `Hathway Goodman 2018 STDP repeating spike patterns`
2. `Masquelier Guyonneau Thorpe 2008 STDP finds the start of repeating patterns continuous spike trains follow-up overlapping patterns`
3. `Krunglevicius 2015 "Competitive STDP Learning of Overlapping Spatial Patterns" abstract`
4. `"Spatio-temporal pattern recognizers using spiking neurons and spike-timing-dependent plasticity" PMC3467690 authors`
5. `Vigneron Martinet 2020 "A critical survey of STDP in Spiking Neural Networks for Pattern Recognition" limitations pdf`
6. `"A critical survey of STDP" Vigneron Martinet findings limitations "STDP" pattern recognition SNN problems`
7. `unsupervised STDP spiking neural network event camera event-based vision recognition 2021 2022 2023 paper`

**Crossref bibliographic queries (`api.crossref.org/works?query.bibliographic=...`):**
1. `Competitive STDP-Based Spike Pattern Learning`
2. `STDP overlapping spike patterns learning`
3. `unsupervised STDP spiking neural network pattern recognition 2021`
4. `STDP spiking neural network temporal sequence learning`
5. `temporal coding spiking neural networks review`
6. `STDP learning rule limitations failure spiking`
7. `event-based camera STDP unsupervised spiking neural network` (HTTP 429)
8. `Perrinet spike coding STDP pattern`
9. `STDP unsupervised learning event-based vision spiking neural network`
10. `STDP unsupervised learning spiking neural network image classification`
11. `spike pattern detection STDP jitter robustness`
12. `limits spike-timing-dependent plasticity learning`
13. `STDP temporal sequence learning spiking neural network`
14. `STDP speech audio recognition spiking neural network unsupervised`
(Queries 9–14 were run with `filter=from-pub-date:2019-01-01`.)

**Crossref DOI lookups (`api.crossref.org/works/<doi>`):**
- Succeeded: `10.1371/journal.pone.0001377`, `10.1371/journal.pcbi.1002231`, `10.3389/fncom.2018.00074`, `10.3389/fncom.2015.00099`, `10.1016/j.neunet.2017.12.005`, `10.1162/neco.2008.06-08-804`, `10.1162/neco_a_00753`, `10.1109/ijcnn48605.2020.9207239`, `10.3389/fnins.2023.1203956`, `10.1016/j.neunet.2024.106985`, `10.1016/j.neunet.2020.11.005`, `10.1109/tnnls.2017.2726060`, `10.1016/j.neuroscience.2017.06.032`.
- `10.5281/zenodo.1327348` → HTTP 404 at Crossref (Zenodo is a DataCite DOI; verified via `api.datacite.org/dois/10.5281/zenodo.1327348`).
- Direct lookups for `10.3389/fncom.2012.00084` and `10.1016/j.neunet.2023.06.019` returned HTTP 429 on the verification pass; both verified via OpenAlex DOI lookup + doi.org Handle API (Dong 2023 also surfaced by Crossref bibliographic query).

**OpenAlex:**
- `https://api.openalex.org/works?search=STDP repeating spike patterns&per-page=5` (HTTP 200)
- Search queries attempted but rate-limited/parse-blocked (`HTTP 429` or duplicate-key JSON): `Masquelier 2008 STDP repeating patterns`, `STDP finds the start of repeating patterns continuous spike trains`, `unsupervised learning spiking neural network STDP pattern recognition`, `overlapping spike patterns STDP learning`, `STDP failure negative result pattern recognition spiking neural network`, `temporal coding spiking neural networks review`, `STDP overlapping spike patterns learning`, `STDP pattern recognition failure limitations`, `unsupervised STDP spiking neural network 2022`, `STDP spiking neural network sequence learning temporal`, `event-based vision STDP unsupervised learning`, `Perrinet spike coding STDP`, `STDP catastrophic forgetting spiking`
- DOI lookups `https://api.openalex.org/works/https://doi.org/<doi>` succeeded for all 13 candidate DOIs (10 delivered + 3 extras; Demin 2021 verified via Crossref DOI lookup).

**Semantic Scholar Graph API:**
- `paper/DOI:10.1371/journal.pone.0001377/citations?fields=title,year,venue,authors,externalIds,citationCount&limit=100` (HTTP 200)
- `paper/search?query=...` attempted for `STDP unsupervised learning spiking neural network event-based vision`, `STDP unsupervised learning spiking neural network image classification`, `STDP spike pattern detection jitter robustness`, `limits of spike-timing-dependent plasticity learning`, `STDP temporal sequence learning spiking neural network` (all HTTP 429 on this pass)
- `paper/batch` POST DOI metadata lookup (two calls succeeded; later call HTTP 429)

**Full-text / metadata checks:**
- NCBI E-utilities `efetch.fcgi?db=pmc&id=2147052&retmode=xml` (Masquelier 2008 full text; verified 2,000 afferents, 96% baseline, Fig. 7 degradation numbers) and `id=3467690` (Humble 2012 full text; verified duration-drop quote and order-swap limitation)
- `doi.org/api/handles/<doi>` for every delivered/extras DOI plus `10.5281/zenodo.1327348` (all `responseCode=1`)
- `api.datacite.org/dois/10.5281/zenodo.1327348` (Hathway & Goodman 2018 metadata)

---

## Lane 3 — Neuromorphic and Event-Driven STDP Implementation

- **Retrieval date:** 2026-12-17
- **Scope:** neuromorphic hardware (Intel Loihi, SpiNNaker, TrueNorth, BrainScaleS-2); event-driven vs clock/time-stepped STDP; temporal resolution and timestep/discretization effects; spike-timing precision; on-chip STDP rules; event-based simulation efficiency; deployment of STDP pattern learners; 2015–2026 developments and limitations.
- **Count (A5-verified 2026-12-17):** 10 sources retrieved; 10 independently verified by A5; 0 excluded; 0 deduplicated (canonical entry for Gautam & Kohno 2023, absorbing Lane 2 E-02).
- **Negative/contradiction result included:** Yes — Jouni et al. (2023) on analog jitter making spike timing unreliable for STDP. Additional hardware limitations/contrasts appear in TrueNorth (no on-chip STDP), van Albada et al. (1 ms SpiNNaker step requires ~20× slowdown for 0.1 ms accuracy), Kim et al. (<2% accuracy loss from timestep/weight compression), and Gautam & Kohno (Setup 4 collapses to 26%/14% success).
- **Verification method:** Lane pass checked every DOI through OpenAlex + doi.org and Crossref confirmed 5 of 10 (the other 5 hit HTTP 429 at the lane attempt). **A5 re-verification (2026-12-17):** all 10 DOIs matched in Crossref + OpenAlex (is_retracted=false) + doi.org handle responseCode=1; arXiv:2107.04092 matched via arXiv API (see per-entry lines). No identifier was inferred or invented.

---

### Sources

#### 1. Loihi: A Neuromorphic Manycore Processor with On-Chip Learning

- **Authors:** Mike Davies; Narayan Srinivasa; Tsung-Han Lin; et al. (23 authors)
- **Year:** 2018
- **Venue:** IEEE Micro 38(1):82–99
- **Identifier:** DOI `10.1109/MM.2018.112130359` — https://doi.org/10.1109/MM.2018.112130359
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1109/MM.2018.112130359` — Crossref matched (title 1.0, authors 3/3, year 2018); OpenAlex matched (title 1.0, authors 3/3, year 2018, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** On-chip learning avoids off-chip training and lets neuromorphic hardware adapt while retaining sparse, event-driven spike computation.
- **HOW:** 60-mm² 14-nm manycore processor with hierarchical connectivity, dendritic compartments, synaptic delays, and programmable synaptic learning rules (STDP-style and reward-modulated rules) over event-driven spike routing.
- **WHAT:** Demonstrated programmable on-chip plasticity and >3 orders of magnitude better energy-delay-product than a CPU on LASSO sparse coding, establishing Loihi as a practical substrate for on-chip STDP research.
- **Relevance to target:** Primary hardware reference for event-driven on-chip STDP and the constraints that arise when deploying a spike-pattern learner.
- **Limitation:** Evaluated on sparse coding/LASSO rather than continuous-train repeating-pattern detection; learning-engine and weight-quantization details are hardware-specific.
- **Idea for our contribution:** Implement a Loihi-style trace-based on-chip STDP rule in our replication and compare its pattern-detection behavior with pair-based STDP.

#### 2. TrueNorth: Design and Tool Flow of a 65 mW 1 Million Neuron Programmable Neurosynaptic Chip

- **Authors:** Filipp Akopyan; Jun Sawada; Andrew S. Cassidy; et al.
- **Year:** 2015
- **Venue:** IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems 34(10):1537–1557
- **Identifier:** DOI `10.1109/TCAD.2015.2474396` — https://doi.org/10.1109/TCAD.2015.2474396
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1109/TCAD.2015.2474396` — Crossref matched (title 1.0, authors 3/3, year 2015); OpenAlex matched (title 1.0, authors 3/3, year 2015, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Real-time sensory processing needs scalable, low-power, event-driven hardware rather than clocked von Neumann execution.
- **HOW:** 65 mW digital chip with 4096 neurosynaptic cores, 1M neurons, 256M synapses, event-driven routing, and configurable connectivity/neural parameters; includes mixed asynchronous-synchronous circuits and a complete CAD/tool flow.
- **WHAT:** Demonstrated event-driven visual object recognition at low power; synapses use configurable but fixed weights and the chip does not include on-chip STDP learning—training is performed offline.
- **Relevance to target:** Contrast case showing that event-driven routing alone does not provide online STDP; helps frame our contribution around online plasticity rather than inference-only event routing.
- **Limitation:** No on-chip learning in the 2015 chip; offline weight loading prevents online adaptation and continuous spike-train pattern learning.
- **Idea for our contribution:** Add a fixed-weight/no-plasticity “TrueNorth-like” control to quantify how much online STDP improves repeating-pattern detection.

#### 3. The BrainScaleS-2 Accelerated Neuromorphic System With Hybrid Plasticity

- **Authors:** Christian Pehle; Sebastian Billaudelle; Benjamin Cramer; Jakob Kaiser; Korbinian Schreiber; Yannik Stradmann; Johannes Weis; Aron Leibfried; Eric Müller; Johannes Schemmel
- **Year:** 2022
- **Venue:** Frontiers in Neuroscience 16:795876
- **Identifier:** DOI `10.3389/fnins.2022.795876` — https://doi.org/10.3389/fnins.2022.795876
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.3389/fnins.2022.795876` — Crossref matched (title 1.0, authors 10/10, year 2022); OpenAlex matched (title 1.0, authors 10/10, year 2022, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Physical analog emulation can be much faster than software, but it needs flexible on-chip plasticity and calibration.
- **HOW:** Hybrid system combining an accelerated analog core (512 AdEx/neuron circuits, 6-bit SRAM weights, 1000× acceleration) with analog pre/post correlation sensors, two digital plasticity/control processors (PPUs), and a digital event-routing network.
- **WHAT:** Demonstrates hybrid plasticity in which analog circuits continuously measure correlations while digital PPUs compute programmable weight updates; supports STDP-based and other learning rules, on-chip calibration, and in-the-loop operation.
- **Relevance to target:** Shows an event-routed accelerated analog substrate with programmable STDP; relevant to timing precision, weight resolution, and hardware mapping of spike-pattern learning.
- **Limitation:** Analog hardware suffers fixed-pattern noise, drift, and calibration overhead; the paper emphasizes system capabilities/applications rather than continuous-train pattern-detection limits.
- **Idea for our contribution:** Simulate our STDP learner with a 1000× time acceleration, 6-bit weights, and event-routing delays to test whether pattern detection survives BrainScaleS-2-like constraints.

#### 4. Performance Comparison of the Digital Neuromorphic Hardware SpiNNaker and the Neural Network Simulation Software NEST for a Full-Scale Cortical Microcircuit Model

- **Authors:** Sacha J. van Albada; Andrew G. Rowley; Johanna Senk; Michael Hopkins; Maximilian Schmidt; Alan B. Stokes; David R. Lester; Markus Diesmann; Steve B. Furber
- **Year:** 2018
- **Venue:** Frontiers in Neuroscience 12:291
- **Identifier:** DOI `10.3389/fnins.2018.00291` — https://doi.org/10.3389/fnins.2018.00291
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.3389/fnins.2018.00291` — Crossref matched (title 1.0, authors 9/9, year 2018); OpenAlex matched (title 1.0, authors 9/9, year 2018, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** SpiNNaker targets real-time, low-power cortical simulation, but its 1 ms integration step may miss faster biologically relevant dynamics.
- **HOW:** Run a full-scale cortical microcircuit (~80,000 neurons, ~0.3 billion synapses) on SpiNNaker and NEST; compare accuracy, runtime, power, and energy at 1 ms versus finer 0.1 ms time steps.
- **WHAT:** SpiNNaker achieves real-time operation with 1 ms steps; matching NEST at 0.1 ms requires ~20× slowdown, while fixed-point SpiNNaker can still reach comparable accuracy, with runtime/energy tradeoffs quantified.
- **Relevance to target:** Concrete hardware evidence that temporal resolution changes accuracy/runtime and directly supports timestep-sweep experiments with slowdown reporting.
- **Limitation:** Cortical microcircuit without STDP or pattern learning; does not measure how timestep affects weight updates or repeating-pattern detection.
- **Idea for our contribution:** Sweep our integration timestep (e.g., 0.1–1.0 ms) and report hit/false-alarm rates versus runtime slowdown, mirroring SpiNNaker’s resolution tradeoff.

#### 5. Precise Spike Timing Meets Discrete Time: Discretization Effects in Spiking Neural Networks

- **Authors:** Alexandru Cojocaru; Aurora Micheli; Olaf Booij; Nergis Tömen
- **Year:** 2026 (ECML PKDD 2025; published online 1 April 2026)
- **Venue:** Machine Learning and Principles and Practice of Knowledge Discovery in Databases (ECML PKDD 2025), Communications in Computer and Information Science, Springer, pp. 380–394
- **Identifier:** DOI `10.1007/978-3-032-19099-4_27` — https://doi.org/10.1007/978-3-032-19099-4_27
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1007/978-3-032-19099-4_27` — Crossref matched (title 1.0, authors 4/4, year 2026); OpenAlex matched (title 1.0, authors 4/4, year 2026, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Discrete-time deployment of temporally precise SNNs introduces quantization errors whose effects on learning and performance are poorly understood.
- **HOW:** Analyze causal spike-time discretization theoretically and empirically for a representative multi-spike model; vary Δt, input temporal structure, and aligned vs mismatched training/evaluation time regimes on MNIST, Fashion-MNIST, and EMNIST.
- **WHAT:** Discretization error depends on both Δt and the temporal structure of inputs; structured inputs can produce local minima in error versus Δt; discretization changes classification accuracy and sparsity, and train/eval timestep mismatch affects performance.
- **Relevance to target:** Directly motivates careful Δt selection and non-monotonic sensitivity analysis when replicating timing-based STDP pattern learning.
- **Limitation:** Uses gradient-based multi-spike classifiers rather than STDP or repeating-pattern detection, and does not test neuromorphic hardware directly.
- **Idea for our contribution:** Run our STDP replication across Δt values and pattern temporal structures, testing for non-monotonic minima and train/test Δt mismatch effects.

#### 6. Area- and Energy-Efficient STDP Learning Algorithm for Spiking Neural Network SoC

- **Authors:** Giseok Kim; Kiryong Kim; Sara Choi; Hyo Jung Jang; Seong-Ook Jung
- **Year:** 2020
- **Venue:** IEEE Access
- **Identifier:** DOI `10.1109/ACCESS.2020.3041946` — https://doi.org/10.1109/ACCESS.2020.3041946
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1109/ACCESS.2020.3041946` — Crossref matched (title 1.0, authors 4/4, year 2020); OpenAlex matched (title 1.0, authors 4/4, year 2020, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** All-to-all STDP hardware is expensive because it must store spike history and perform frequent memory accesses.
- **HOW:** Propose time-step scaled STDP (TS-STDP), which quantizes several timesteps into compressed spike-history bins, and post-neuron spike-referred STDP (PR-STDP) to reduce memory accesses; evaluate MNIST classification.
- **WHAT:** TS-STDP reduces learning-circuit area by 60%; PR-STDP reduces energy consumption by 99.1%; applying both degrades MNIST accuracy by less than 2%.
- **Relevance to target:** Concrete hardware precedent for trading temporal resolution against area/energy in STDP, directly relevant to coarse-timestep simulations.
- **Limitation:** Evaluated on MNIST classification, not low-SNR continuous-train pattern detection; a <2% average accuracy drop may mask larger hit/false-alarm losses.
- **Idea for our contribution:** Implement TS-STDP-style quantized spike-history bins in our simulator and measure repeating-pattern hit/false-alarm sensitivity to bin width.

#### 7. Even Faster SNN Simulation with Lazy+Event-driven Plasticity and Shared Atomics

- **Authors:** Dennis Bautembach; Iason Oikonomidis; Antonis Argyros
- **Year:** 2021
- **Venue:** IEEE High Performance Extreme Computing Conference (HPEC 2021); arXiv:2107.04092
- **Identifier:** DOI `10.1109/HPEC49654.2021.9622805` — https://doi.org/10.1109/HPEC49654.2021.9622805
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1109/HPEC49654.2021.9622805` — Crossref matched (title 1.0, authors 3/3, year 2021); OpenAlex matched (title 1.0, authors 3/3, year 2021, is_retracted=false); doi.org handle responseCode=1; arXiv:2107.04092 matched via arXiv API (title "Even Faster SNN Simulation with Lazy+Event-driven Plasticity and Shared Atomics", submitted 2021-07-08, authors 3/3). Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Clock-based SNN simulators spend much time on STDP updates and spike delivery, and pure event-driven plasticity can be bandwidth-limited.
- **HOW:** Combine lazy and event-driven plasticity using bitfields/integer intrinsics for pre/post spike histories, and partition the graph so spike delivery updates fit in shared memory; benchmark “Spice” against three simulators on three established models.
- **WHAT:** Lazy+event-driven STDP gives a 1.5–2× speedup over the closest competitor; shared-memory spike delivery is 2–2.5× faster; the optimizations apply to multiple simulator designs.
- **Relevance to target:** Supports efficient event-driven/lazy STDP implementation in software simulators, relevant to long continuous spike-train simulations at fine temporal resolution.
- **Limitation:** Software simulator optimization, not neuromorphic hardware; no accuracy/pattern-detection analysis, and speedups depend on specific baselines/models.
- **Idea for our contribution:** Implement lazy event-driven STDP updates in our simulator and benchmark speedup plus numerical equivalence against dense per-timestep updates.

#### 8. Adaptive STDP-based on-chip spike pattern detection

- **Authors:** Ashish Gautam; Takashi Kohno
- **Year:** 2023
- **Venue:** Frontiers in Neuroscience 17:1203956
- **Identifier:** DOI `10.3389/fnins.2023.1203956` — https://doi.org/10.3389/fnins.2023.1203956
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.3389/fnins.2023.1203956` — Crossref matched (title 1.0, authors 2/2, year 2023); OpenAlex matched (title 1.0, authors 2/2, year 2023, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.  Canonical entry for this work; absorbs duplicate Lane 2 E-02.
- **WHY:** Ideal 64-bit STDP spike-pattern detection degrades on neuromorphic chips whose synaptic efficacy is typically limited to 6 bits or less.
- **HOW:** Mixed-signal TSMC 250 nm CMOS chip with one soma circuit and 256 synapse/learning circuits (4-bit efficacy) implementing adaptive STDP with a rectangular window and a growing LTD window; tested on 50 ms noisy spatiotemporal patterns embedded in 225 s Poisson trains (1 ms jitter, 10 Hz added noise, 25%/10% pattern occurrence).
- **WHAT:** On-chip success rates were 96%/90% (Setup 1) and 88%/80% with noise+jitter (Setup 3), using asynchronous event-driven address decoding (10 μs FPGA time steps; worst-case 50 μs overlap error); performance dropped to 26%/14% when only 128/256 afferents encoded the pattern under noise+jitter (Setup 4).
- **Relevance to target:** Closest hardware deployment of the exact Masquelier-style continuous-train, noisy repeating-pattern task; provides concrete success rates, timing constraints, and failure modes.
- **Limitation:** Single neuron/single pattern, only 256 afferents (vs 2000 in Masquelier), 250 nm process, and external LTD adaptation; fails when pattern-encoding afferents are sparse plus noisy.
- **Idea for our contribution:** Replicate their 256-afferent, 4-bit adaptive-STDP benchmark in our simulator and use the Setup 4 sparse/noisy failure as a stress test for our robustness claims.

#### 9. Sequence Learning and Consolidation on Loihi using On-chip Plasticity

- **Authors:** Jack Lindsey; James B. Aimone
- **Year:** 2022
- **Venue:** Neuro Inspired Computational Elements Conference (NICE 2022)
- **Identifier:** DOI `10.1145/3517343.3517367` — https://doi.org/10.1145/3517343.3517367
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1145/3517343.3517367` — Crossref matched (title 1.0, authors 2/2, year 2022); OpenAlex matched (title 1.0, authors 2/2, year 2022, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** On-chip plasticity rules are local, so learning new sequences can interfere with generating predictions from previously learned sequences.
- **HOW:** Use Loihi on-chip STDP to store observed event sequences in a memory module, then consolidate memories offline into a separate prediction module inspired by hippocampal replay; compare predictions and ground-truth observations online.
- **WHAT:** Proof-of-concept that online predictive sequence learning can run on neuromorphic hardware with on-chip STDP, and that a separate consolidation phase avoids interference between learning and prediction.
- **Relevance to target:** Demonstrates deployment of on-chip STDP for temporal sequence/pattern memory and highlights interference and consolidation issues in continuous online learning.
- **Limitation:** Proof-of-concept with a separate replay/consolidation phase; does not test noisy repeating-pattern detection or temporal-resolution sensitivity.
- **Idea for our contribution:** Add a sequential-learning interference test to our replication (learn pattern A, then B, with/without offline consolidation) and measure retention of A.

#### 10. Jitter Noise Impact on Analog Spiking Neural Networks: STDP Limitations

- **Authors:** Zalfa Jouni; Theo P. Rioufol; Siqi Wang; Aziz Benlarbi-Delai; Pietro M. Ferreira
- **Year:** 2023
- **Venue:** 2023 36th SBC/SBMicro/IEEE/ACM Symposium on Integrated Circuits and Systems Design (SBCCI)
- **Identifier:** DOI `10.1109/SBCCI60457.2023.10261661` — https://doi.org/10.1109/SBCCI60457.2023.10261661
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1109/SBCCI60457.2023.10261661` — Crossref matched (title 1.0, authors 5/5, year 2023); OpenAlex matched (title 1.0, authors 4/5, year 2023, is_retracted=false); doi.org handle responseCode=1. OpenAlex lists 4 of 5 authors; Crossref lists 5/5. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **Negative/contradiction result:** Yes — analog timing jitter is three orders of magnitude above STDP’s required precision under these models.
- **WHY:** STDP depends on precise spike timing, but analog neurons have noise-induced timing jitter; whether analog spike timing is reliable enough is unclear.
- **HOW:** Post-layout simulations of several analog neuron models; quantify spike-time jitter statistics and compare them with the timing precision required for accurate STDP weight updates.
- **WHAT:** Noise-induced period jitter is three orders of magnitude larger than the precision needed for accurate STDP updates; spike timing becomes a random variable with σ/μ > 76%, whereas firing frequency is far more reliable (σ/μ ≈ 0.2%).
- **Relevance to target:** Negative/contradiction result: analog on-chip STDP may be dominated by timing noise, supporting digital/event-driven or rate-robust designs and explicit jitter-sensitivity testing.
- **Limitation:** Post-layout simulation of neuron models, not full-chip STDP measurements; does not evaluate digital event-driven hardware or learning compensation.
- **Idea for our contribution:** Add Gaussian spike-timing jitter sweeps to our replication to locate the failure threshold, with a firing-rate/frequency baseline as a negative control.

---

### Search and verification log

#### Retrieval date
2026-12-17

#### Exact OpenAlex search queries (`https://api.openalex.org/works?search=<query>`)
- `STDP Loihi`
- `SpiNNaker STDP`
- `TrueNorth STDP synaptic plasticity`
- `BrainScaleS STDP plasticity`
- `event-driven simulation STDP`
- `event-driven STDP simulation efficiency`
- `STDP temporal resolution timestep`
- `spike timing precision STDP neuromorphic hardware`
- `time step dependence spike-timing-dependent plasticity`
- `temporal resolution spike-timing-dependent plasticity`
- `STDP limitations neuromorphic hardware`
- `STDP pattern recognition spiking neural network hardware`
- `A critical survey of STDP in Spiking Neural Networks for Pattern Recognition`
- `Adaptive STDP-based on-chip spike pattern detection`
- `Advancing Neuromorphic Computing with Loihi A Survey of Results and Outlook`
- `TrueNorth Design and Tool Flow of a 65 mW 1 Million Neuron Programmable Neurosynaptic Chip`
- `time discretization spike-timing-dependent plasticity accuracy`
- `clock-driven event-driven simulation spiking neural networks STDP comparison`
- `spike timing jitter STDP hardware limitation`
- `temporal precision spike-timing-dependent plasticity neuromorphic`
- `Area- and Energy-Efficient STDP Learning Algorithm for Spiking Neural Network SoC`
- `Even Faster SNN Simulation with Lazy+Event-driven Plasticity and Shared Atomics`
- `Performance Comparison of the Digital Neuromorphic Hardware Systems SpiNNaker and BrainScaleS`
- `Unsupervised Classification of Spike Patterns with the Loihi Neuromorphic Processor`
- `quantization effects spike-timing-dependent plasticity digital hardware` (HTTP 429 on final attempt; repeated later with adjusted query)
- `impact of time resolution on spiking neural network STDP learning` (HTTP 429; not used)

#### Exact web search queries
- `STDP temporal resolution timestep neuromorphic hardware spike timing precision paper`
- `event-driven simulation STDP spiking neural network efficiency paper`
- `Loihi STDP spike pattern detection on-chip plasticity paper 2023`
- `TrueNorth on-chip learning STDP limitation synaptic plasticity`
- `"STDP" "time step" OR "timestep" OR "temporal resolution" spike pattern learning accuracy paper`
- `"spike-timing-dependent plasticity" "temporal resolution" OR "timing precision" simulation discretization`
- `neuromorphic hardware STDP time resolution discrete timestep Loihi SpiNNaker BrainScaleS`
- `"Even Faster SNN Simulation" Lazy Event-driven Plasticity Shared Atomics published venue`
- `"time-step scaled" STDP OR "timestep" STDP neuromorphic accuracy`
- `"discrete-time" STDP OR "time-discretized" STDP spike timing precision paper`
- `TrueNorth no on-chip learning synaptic weights configurable offline STDP not supported`

#### Other lookups
- Semantic Scholar search `query=STDP Loihi&limit=3&fields=title,year,venue,externalIds,citationCount` — HTTP 429; not used for source selection.
- arXiv abstract pages checked for `2107.04092` (Bautembach et al.) and `2407.10028` (Gebhardt & Ororbia, TI-STDP; relevant background but not included in the 10-source cap).
- DOI verification calls: `https://api.crossref.org/works/<DOI>`, `https://api.openalex.org/works/https://doi.org/<DOI>`, and `HEAD https://doi.org/<DOI>`.

---

## Lane 4 — Learning Theory and Statistics for STDP Pattern Detection

- **Retrieval date:** 2026-12-17
- **Scope:** theoretical accounts of STDP (gradient ascent, temporal credit assignment, TD/successor representation, Bayesian inference); Hebbian learning theory (Oja/PCA, sparse coding, online objectives); temporal correlation and sequence-learning theory; convergence/sample-complexity guarantees; critical analyses of STDP functional claims; 2010–2026.
- **Count (A5-verified 2026-12-17):** 10 sources retrieved; 10 independently verified by A5; 0 excluded; 0 deduplicated (canonical entry for Masquelier 2018 *Neuroscience*, absorbing a component of Lane 8 P12).
- **Negative/contradiction result included:** Yes — Shouval, Wang & Wittenberg (2010): causal pre-before-post pairing can yield LTD-only kernels, linear spike-pair superposition fails to predict LTP across protocols, and STDP can be a consequence of calcium-dependent rules rather than a "first law." Suboptimality/local-optima caveats also appear in Masquelier (2018), Balduzzi & Besserve (2012), Nessler et al. (2013), and Pehlevan & Chklovskii (2019).
- **Verification method:** Lane pass verified 9/10 sources via Crossref and all 11 DOI identifiers via doi.org; Balduzzi & Besserve (2012) is a DataCite arXiv DOI. **A5 re-verification (2026-12-17):** all 10 works matched in Crossref or DataCite + OpenAlex (is_retracted=false) + doi.org handle responseCode=1; arXiv:1209.5549, arXiv:1908.01867, arXiv:1610.07355 and arXiv:2505.10272 matched via arXiv API; Shouval et al.'s full author list confirmed in OpenAlex (Crossref lists only the first author). No identifier was inferred or invented.

---

### Sources

#### 1. Towards a Learning-Theoretic Analysis of Spike-Timing Dependent Plasticity

- **Authors:** David Balduzzi; Michel Besserve
- **Year:** 2012
- **Venue:** Advances in Neural Information Processing Systems 25 (NIPS 2012), pp. 2456–2464
- **Identifier:** DOI `10.48550/arXiv.1209.5549` — https://doi.org/10.48550/arXiv.1209.5549
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.48550/arXiv.1209.5549` — Crossref HTTP 404 (DataCite-registered DOI, not deposited with Crossref); OpenAlex matched (title 1.0, authors 2/2, year 2012, is_retracted=false); DataCite matched (title 1.0, authors 2/2, year 2012, publisher arXiv); doi.org handle responseCode=1; arXiv:1209.5549 matched via arXiv API (title "Towards a learning-theoretic analysis of spike-timing dependent plasticity", submitted 2012-09-25, authors 2/2). Retraction check: OpenAlex is_retracted=false; DataCite record has no retraction flag.
- **WHY:** STDP lacked a learning-theoretic analysis showing what objective it optimizes, how large its spiking error can be, and how robust it is when several stimuli compete.
- **HOW:** Takes the fast-time-constant limit of leaky integrate-and-fire neurons with STDP to define an analyzable model ("selectron"); derives an error bound and interprets the rule as gradient ascent; adds a regularized STDP variant.
- **WHAT:** STDP performs gradient ascent on a time-discounted reward objective, the spike error bound is controlled by the spiking margin and total synaptic weight, and regularization improves robustness across multiple stimuli; convergence is not global and remains initialization-dependent.
- **Relevance to our target:** Explains why a single-neuron STDP pattern detector can lock onto an initialization-dependent pattern segment, and suggests margin/weight-norm diagnostics plus regularization for multi-pattern robustness.
- **Limitation:** Uses an idealized fast-time-constant/reward setting rather than a fixed STDP kernel detecting a pattern in continuous Poisson noise.
- **Idea for our contribution:** Add an L2/weight-norm-regularized STDP arm and report spiking margin, total weight, and multi-pattern success rate across random seeds.

#### 2. STDP-Compatible Approximation of Backpropagation in an Energy-Based Model

- **Authors:** Yoshua Bengio; Thomas Mesnard; Asja Fischer; Saizheng Zhang; Yuhuai Wu
- **Year:** 2017
- **Venue:** Neural Computation 29(3):555–577
- **Identifier:** DOI `10.1162/neco_a_00934` — https://doi.org/10.1162/neco_a_00934
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1162/neco_a_00934` — Crossref matched (title 1.0, authors 5/5, year 2017); OpenAlex matched (title 1.0, authors 5/5, year 2017, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** A theory is needed for how local STDP-like plasticity could perform temporal credit assignment and approximate backpropagation without a global backward pass.
- **HOW:** Analyzes Langevin MCMC inference in a latent-variable energy-based model; shows early inference steps propagate error gradients to hidden units, yielding an update proportional to presynaptic firing rate times the temporal derivative of postsynaptic firing rate, and compares this with STDP.
- **WHAT:** The derived rate-based update is STDP-compatible and can approximate backpropagation in an energy-based model, making STDP a candidate element of gradient-based temporal credit assignment in deep hierarchies.
- **Relevance to our target:** Provides the conceptual bridge between STDP and gradient-based temporal credit assignment; frames our unsupervised single-layer pattern detector as a local, error-free special case rather than a backpropagation model.
- **Limitation:** Relies on a continuous rate/energy-based model and offers no spiking convergence guarantee or sample-complexity result for repeating-pattern detection.
- **Idea for our contribution:** Explicitly contrast unsupervised STDP pattern detection with error-driven STDP-backprop accounts, and test a teacher-forced variant with an added output error signal as a boundary condition.

#### 3. Synaptic Plasticity as Bayesian Inference

- **Authors:** Laurence Aitchison; Jannes Jegminat; Jorge Aurelio Menendez; Jean-Pascal Pfister; Alexandre Pouget; Peter E. Latham
- **Year:** 2021
- **Venue:** Nature Neuroscience 24(4):565–571
- **Identifier:** DOI `10.1038/s41593-021-00809-5` — https://doi.org/10.1038/s41593-021-00809-5
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1038/s41593-021-00809-5` — Crossref matched (title 1.0, authors 6/6, year 2021); OpenAlex matched (title 1.0, authors 6/6, year 2021, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Synapses learn from noisy, ambiguous inputs, so fixed learning rates may be far from normative and cannot explain the large variability of postsynaptic potential sizes.
- **HOW:** Casts weight learning as Bayesian inference over synapses; derives an online update where a synapse's learning rate scales with its posterior uncertainty, and links uncertainty to trial-to-trial variability in postsynaptic potential amplitude.
- **WHAT:** More uncertain synapses learn faster, the normative rule generalizes known plasticity rules, and it predicts systematic variability in postsynaptic potentials along with falsifiable experimental predictions.
- **Relevance to our target:** Motivates adaptive or decaying learning rates in noisy continuous spike trains, which could speed early pattern acquisition while stabilizing weights late in learning.
- **Limitation:** A normative Bayesian framework without simulations of spatiotemporal spike-pattern detection or a specific STDP kernel.
- **Idea for our contribution:** Implement an uncertainty-gated STDP learning rate (per-synapse update size decays with accumulated evidence) and compare sample efficiency and false alarms against constant-rate additive STDP.

#### 4. Bayesian Computation Emerges in Generic Cortical Microcircuits through Spike-Timing-Dependent Plasticity

- **Authors:** Bernhard Nessler; Michael Pfeiffer; Lars Buesing; Wolfgang Maass
- **Year:** 2013
- **Venue:** PLoS Computational Biology 9(4):e1003037
- **Identifier:** DOI `10.1371/journal.pcbi.1003037` — https://doi.org/10.1371/journal.pcbi.1003037
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1371/journal.pcbi.1003037` — Crossref matched (title 1.0, authors 4/4, year 2013); OpenAlex matched (title 1.0, authors 4/4, year 2013, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** It was unclear how local STDP at synapses could generate Bayesian computation and learn internal models from high-dimensional spike inputs.
- **HOW:** Models a soft winner-take-all circuit (pyramidal cells plus inhibitory interneurons) with STDP and intrinsic excitability adaptation, and derives the plasticity dynamics as a stochastic online Expectation-Maximization (EM) algorithm for an implicit generative model.
- **WHAT:** STDP approximates stochastic online EM, synaptic weights converge with probability 1 to local likelihood maxima (subject to normalization constraints) and take on log-probability-like values, letting the circuit learn hidden causes of spike patterns.
- **Relevance to our target:** Supplies a normative likelihood objective and a convergence caveat (local maxima) for STDP pattern learning; supports likelihood-based evaluation and initialization sweeps in our replication.
- **Limitation:** Requires WTA inhibition, intrinsic plasticity, and a generative model; not a single neuron detecting one pattern in continuous Poisson noise.
- **Idea for our contribution:** Track a pattern-versus-background log-likelihood/objective across learning and run multiple initializations to quantify local-optimum variability.

#### 5. Neuroscience-Inspired Online Unsupervised Learning Algorithms: Artificial Neural Networks

- **Authors:** Cengiz Pehlevan; Dmitri B. Chklovskii
- **Year:** 2019
- **Venue:** IEEE Signal Processing Magazine 36(6):88–96
- **Identifier:** DOI `10.1109/MSP.2019.2933846` — https://doi.org/10.1109/MSP.2019.2933846
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1109/MSP.2019.2933846` — Crossref matched (title 1.0, authors 2/2, year 2019); OpenAlex matched (title 1.0, authors 2/2, year 2019, is_retracted=false); doi.org handle responseCode=1; arXiv:1908.01867 matched via arXiv API (title "Neuroscience-inspired online unsupervised learning algorithms", submitted 2019-08-05, authors 2/2). Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Biologically plausible local Hebbian rules need a normative derivation, and it is important to be explicit about what convergence they actually guarantee.
- **HOW:** Reviews the similarity-matching objective framework and derives online Hebbian/anti-Hebbian networks for Oja-style PCA, sparse/nonnegative feature extraction, blind nonnegative source separation, clustering, and manifold learning.
- **WHAT:** Local learning rules emerge from online optimization of principled objectives, but most of these networks lack global convergence proofs; even for PCA networks the authors can only prove linear stability of the desired solution in the stochastic-approximation setting.
- **Relevance to our target:** Places STDP pattern detection within a broader family of online local learning objectives and supports modest claims about local stability and convergence rather than global optimality.
- **Limitation:** Rate-based rules with no spike-timing or temporal-sequence analysis; the authors explicitly acknowledge weak global convergence guarantees.
- **Idea for our contribution:** Report local stability and multi-seed weight convergence and describe the STDP detector as approximate online optimization rather than a provably optimal algorithm.

#### 6. STDP Allows Close-to-Optimal Spatiotemporal Spike Pattern Detection by Single Coincidence Detector Neurons

- **Authors:** Timothée Masquelier
- **Year:** 2018 (first published online 2017)
- **Venue:** Neuroscience 389:133–140
- **Identifier:** DOI `10.1016/j.neuroscience.2017.06.032` — https://doi.org/10.1016/j.neuroscience.2017.06.032
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1016/j.neuroscience.2017.06.032` — Crossref matched (title 1.0, authors 1/1, year 2018); OpenAlex matched (title 1.0, authors 1/1, year 2017, is_retracted=false); doi.org handle responseCode=1; arXiv:1610.07355 matched via arXiv API (title "STDP allows close-to-optimal spatiotemporal spike pattern detection by single coincidence detector neurons", submitted 2016-10-24, authors 1/1); GitHub repo `ModelDBRepository/230138` verified HTTP 200 via GitHub REST API on 2026-12-17 (created 2019-05-29, pushed 2019-05-31; description "Optimal spatiotemporal spike pattern detection by STDP (Masquelier 2017)"). Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.  Canonical entry for this work; absorbs duplicate component of Lane 8 P12.
- **WHY:** It was unknown how close a single downstream neuron with STDP can come to optimal detection of a repeating spike pattern embedded in Poisson activity.
- **HOW:** Derives the analytical signal-to-noise ratio (SNR) for a threshold-free LIF coincidence detector under homogeneous frozen-noise Poisson input with jitter, then simulates a LIF neuron with additive LTP and non-timing homeostatic depression (weights clipped to [0,1]) on a 100-ms pattern across 10^4 afferents.
- **WHAT:** The optimal membrane time constant is short (18 ms in the main example; at most tens of ms), so a ~23-ms pattern subwindow is optimal rather than the whole pattern; after ~500 pattern presentations, STDP is optimal in 51% (one-spike mode) or 87% (two-spike mode) of simulations. Raising the learning rate from 0.01 to 0.02 halves convergence to ~250 presentations but drops optimality to 44%/80%; presenting every 800 ms instead of 400 ms drops it to 33%/43%; selectivity already emerges after ~12 presentations.
- **Relevance to our target:** Direct quantitative baseline for our replication: analytic SNR-optimal window, sample requirements, and sensitivity to learning rate and pattern presentation rate.
- **Limitation:** Single neuron, frozen-noise periodic patterns, fixed membrane time constant, and "STDP" uses only LTP spike timing plus non-timing homeostatic depression rather than full asymmetric spike-timing LTD.
- **Idea for our contribution:** Compare the learned potentiated window against the analytical SNR optimum and run a learning-rate × presentation-rate grid, including a full spike-timing LTD arm.

#### 7. Synaptic Learning Rules for Sequence Learning

- **Authors:** Eric Torsten Reifenstein; Ikhwan Bin Khalid; Richard Kempter
- **Year:** 2021
- **Venue:** eLife 10:e67171
- **Identifier:** DOI `10.7554/eLife.67171` — https://doi.org/10.7554/eLife.67171
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.7554/eLife.67171` — Crossref matched (title 1.0, authors 3/3, year 2021); OpenAlex matched (title 1.0, authors 3/3, year 2021, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Behavioral sequences unfold over seconds while STDP windows last milliseconds; it was unclear how temporal compression (phase precession) helps and which part of the learning window encodes order.
- **HOW:** Uses analytical pairwise cross-correlation calculations and simulations of phase-precessing cells, decomposing the synaptic learning window `W` into even and odd parts.
- **WHAT:** For sufficiently narrow learning windows, phase precession can increase synaptic weight change and SNR of temporal-order learning by up to an order of magnitude; only the odd (asymmetric) part of `W` contributes to temporal-order learning, while the even part produces symmetric weight changes, and the benefit vanishes for wide windows.
- **Relevance to our target:** Predicts that symmetric (even-only) STDP windows cannot encode sequence order, whereas asymmetric windows can; gives a direct ablation and a mechanism for temporal compression.
- **Limitation:** Pairwise rate/cross-correlation analysis assumes weak recurrent weights and feedforward-dominated encoding, not continuous Poisson distractor streams.
- **Idea for our contribution:** Add a symmetric-window (even-only) control and order-reversed/permuted pattern tests to isolate the odd component's role in start-locking.

#### 8. Rapid Learning of Predictive Maps with STDP and Theta Phase Precession

- **Authors:** Tom M. George; William de Cothi; Kimberly L. Stachenfeld; Caswell Barry
- **Year:** 2023
- **Venue:** eLife 12:e80663
- **Identifier:** DOI `10.7554/eLife.80663` — https://doi.org/10.7554/eLife.80663
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.7554/eLife.80663` — Crossref matched (title 1.0, authors 4/4, year 2023); OpenAlex matched (title 1.0, authors 4/4, year 2023, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** The successor representation is usually learned by error-driven temporal-difference (TD) learning, which has no known direct hippocampal implementation; it was unclear whether STDP can learn predictive maps.
- **HOW:** Models spiking place cells with STDP acting on temporally compressed theta sweeps and compares the learned weight matrix with the TD successor matrix.
- **WHAT:** STDP on theta sweeps rapidly learns a close approximation to the successor representation, explains substantial variance in the TD successor matrix, and reproduces place-cell phenomena such as backward expansion on a 1D track and elongation near walls in 2D.
- **Relevance to our target:** Provides a TD-learning alternative account in which STDP learns predictive temporal statistics; suggests evaluating learned weights against future occupancy/prediction, not only hit and false-alarm rates.
- **Limitation:** A structured place-cell navigation model that depends on theta sweeps, not a statistical pattern detector operating on arbitrary continuous Poisson spike trains.
- **Idea for our contribution:** Compute an empirical successor/predictive-map matrix for the repeating pattern and compare STDP weights against future-spike occupancy, testing predictive learning beyond coincident detection.

#### 9. Spike-Timing-Dependent Hebbian Learning as Noisy Gradient Descent

- **Authors:** Niklas Dexheimer; Sascha Gaudlitz; Johannes Schmidt-Hieber
- **Year:** 2025
- **Venue:** Advances in Neural Information Processing Systems 38 (NeurIPS 2025), pp. 117999–118039
- **Identifier:** DOI `10.52202/085713-3555` — https://doi.org/10.52202/085713-3555
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.52202/085713-3555` — Crossref matched (title 1.0, authors 3/3, year 2025); OpenAlex matched (title 1.0, authors 3/3, year 2025, is_retracted=false); doi.org handle responseCode=1; alt DOI `10.48550/arXiv.2505.10272` resolved (DataCite+OpenAlex: title "Spike-timing-dependent Hebbian learning as noisy gradient descent", 2025, doi.org handle responseCode=1, is_retracted=false); arXiv:2505.10272 matched via arXiv API (title "Spike-timing-dependent Hebbian learning as noisy gradient descent", submitted 2025-05-15, authors 3/3). Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Rigorous finite-time convergence guarantees for STDP are scarce because spiking noise makes the weight dynamics difficult to analyze beyond mean-field or equilibrium arguments.
- **HOW:** Defines a local multiplicative pair-based STDP rule for d Poisson inputs onto one LIF output neuron, recasts the spike-triggering probabilities as noisy gradient descent (and as noisy entropic mirror descent) on a non-convex loss over the probability simplex, and applies stochastic-process/martingale arguments.
- **WHAT:** If the highest-rate presynaptic input has a strict initial probability lead and the learning rate is small, the output aligns with that neuron in a winner-take-all manner, with linear (exponential-in-iterations) convergence on a high-probability event; a constant learning rate suffices.
- **Relevance to our target:** Supplies a rare finite-time, high-probability convergence bound for an STDP-style rule and formally explains the learning-rate/reliability trade-off seen in Masquelier (2018).
- **Limitation:** Proves selection of the highest-firing presynaptic neuron, not a repeating spatiotemporal pattern; relies on Poisson rates, a specified multiplicative rule, and an approximation of postsynaptic spike times, so it is not a convergence proof for standard additive STDP pattern detection.
- **Idea for our contribution:** Use the bound's structure as an empirical template: plot log suboptimality/weight error against postsynaptic spike count across learning rates and test whether slower rates increase convergence probability as predicted.

#### 10. Spike Timing Dependent Plasticity: A Consequence of More Fundamental Learning Rules

- **Authors:** Harel Z. Shouval; Samuel S.-H. Wang; Gayle M. Wittenberg
- **Year:** 2010
- **Venue:** Frontiers in Computational Neuroscience 4:19
- **Identifier:** DOI `10.3389/fncom.2010.00019` — https://doi.org/10.3389/fncom.2010.00019
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.3389/fncom.2010.00019` — Crossref matched (title 1.0, authors 1/3, year 2010); OpenAlex matched (title 1.0, authors 3/3, year 2010, is_retracted=false); doi.org handle responseCode=1. Crossref lists only the first author (1/3); OpenAlex lists all 3 authors. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Challenges the "STDP as first law" assumption that a pairwise timing kernel can predict plasticity for arbitrary spike patterns, which is exactly the assumption behind linear additive STDP pattern-learning models.
- **HOW:** Reviews experimental counterexamples to linear spike-pair superposition and develops a mechanistic calcium-dependent plasticity (CaDP) model in which NMDA-receptor calcium entry, back-propagating action-potential depolarization, and calcium thresholds determine sign and magnitude.
- **WHAT:** At CA3–CA1 synapses, low-frequency stimulation can produce causal LTD and single-pair protocols can yield an LTD-only kernel that cannot generate LTP by linear superposition; high-frequency or burst protocols can flip the sign, so STDP is better understood as a consequence of more fundamental biochemical/calcium learning rules.
- **Relevance to our target:** Direct negative/critical result for the additive linear STDP kernel used in pattern-detection simulations; our replication should claim sufficiency of an idealized kernel, not biological validation of STDP as a universal rule.
- **Limitation:** A review/mechanistic argument, not a statistical analysis of continuous Poisson pattern detection, and CaDP parameters are synapse-specific.
- **Idea for our contribution:** Add a nonlinear/calcium-threshold plasticity variant or, at minimum, a limitations discussion showing that replication success under linear STDP does not establish biological STDP as a general "first law."

---

### Key Takeaways for Our Contribution

- **STDP has a respectable optimization/statistics pedigree, but only local guarantees.** It appears as gradient ascent on a reward-like objective (Balduzzi & Besserve), approximate EM (Nessler et al.), approximate backprop in an energy-based model (Bengio et al.), and noisy gradient descent (Dexheimer et al.); none of these guarantees global optimality for repeating-pattern detection.
- **The strongest direct quantitative anchor is Masquelier (2018).** It gives an analytical SNR-optimal subwindow, a ~500-presentation convergence baseline, and explicit degradation when learning rate or pattern presentation rate is pushed too hard.
- **Learning rates should probably not be fixed forever.** Bayesian plasticity (Aitchison et al.) and the Dexheimer et al. convergence condition both point to smaller/adaptive updates for reliability, while Masquelier shows faster rates hurt optimality.
- **Guard against biological overclaim.** Shouval et al. (2010) show linear spike-pair superposition fails across experimental protocols; replicate the algorithm-level phenomenon, not a biological "first law."

---

### Search and Verification Log

**Retrieval date:** 2026-12-17 (all queries and API calls below were executed on this date).

#### Exact web search queries

- `STDP temporal credit assignment gradient ascent theory 2010 2026`
- `spike-timing-dependent plasticity Bayesian inference theoretical account`
- `STDP repeating spike patterns statistical learning sample complexity convergence`
- `critical analysis STDP functional claims not learning rule negative result`
- `"spike-timing-dependent plasticity" "sample complexity" OR "convergence guarantee" OR "generalization bound" theory`
- `STDP sequence learning theory temporal correlation detection 2020 2021 2022 2023 2024`
- `Hebbian learning PCA sparse coding convergence guarantees Oja theory review 2010..2026`
- `statistical learning of sequences continuous stream segmentation theory review 2020 2021 2022 2023`
- `Pehlevan Chklovskii 2019 Nature Neuroscience unsupervised learning Hebbian PCA sparse coding unifying framework`
- `"Spike-timing-dependent Hebbian learning as noisy gradient descent" Dexheimer Gaudlitz Schmidt-Hieber published journal 2026`
- `Nessler Pfeiffer Buesing Maass 2013 STDP approximates Expectation Maximization convergence local minimum log probability`
- `Pehlevan Chklovskii 2019 "lack global convergence proofs" Oja sparse coding similarity matching`
- `Reifenstein Bin Khalid Kempter 2021 synaptic learning rules sequence learning odd part learning window phase precession`

#### Exact OpenAlex search queries (`https://api.openalex.org/works?search=<query>&per-page=3`)

- `Towards a learning-theoretic analysis of spike-timing dependent plasticity`
- `STDP allows close-to-optimal spatiotemporal spike pattern detection`
- `Neuroscience-inspired online unsupervised learning algorithms unifying framework` (returned unrelated "A deep learning framework for neuroscience"; Pehlevan & Chklovskii was located via Crossref instead)
- `Bayesian Computation Emerges in Generic Cortical Microcircuits through Spike-Timing-Dependent Plasticity`
- Follow-up OpenAlex lookups returned HTTP 429 because the shared free daily budget was exhausted; they were not used as verification evidence.

#### Exact Crossref queries

- Bibliographic query: `https://api.crossref.org/works?query.bibliographic=Neuroscience-Inspired+Online+Unsupervised+Learning+Algorithms+Pehlevan+Chklovskii&rows=5`
- DOI lookups (`https://api.crossref.org/works/<DOI>`) for: `10.1109/MSP.2019.2933846`, `10.1162/neco_a_00934`, `10.1038/s41593-021-00809-5`, `10.1371/journal.pcbi.1003037`, `10.3389/fncom.2010.00019`, `10.1016/j.neuroscience.2017.06.032`, `10.7554/eLife.67171`, `10.7554/eLife.80663`, `10.52202/085713-3555`.

#### Other exact API/URL lookups

- DataCite DOI records: `https://api.datacite.org/dois/10.48550/arXiv.1209.5549` and `https://api.datacite.org/dois/10.48550/arXiv.2505.10272`
- arXiv abstract pages: `https://arxiv.org/abs/1209.5549` and `https://arxiv.org/abs/2505.10272`
- Europe PMC DOI queries (`https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:"<DOI>"&format=json&resultType=core&pageSize=1`) for `10.7554/eLife.67171`, `10.7554/eLife.80663`, `10.1162/neco_a_00934`; other DOI queries returned HTTP 500/503 and were replaced by Crossref/publisher/PMC pages.
- DOI resolution (`https://doi.org/<DOI>`, expecting HTTP 302) checked for all 11 DOI identifiers in the source entries (10 sources; Dexheimer et al. has both a proceedings DOI and an arXiv DOI).
- Publisher/full-text pages consulted: Frontiers article pages for Shouval et al. (2010); PMC6372004 for Masquelier (2018); official NeurIPS 2012 proceedings page for Balduzzi & Besserve (2012); NeurIPS 2025 proceedings page for Dexheimer et al. (2025); eLife/PubMed metadata for Reifenstein et al. (2021) and George et al. (2023).

---

## Lane 5 — Cognitive Science of Sequence and Statistical Learning

- **Retrieval date:** 2026-12-17
- **Scope:** cognitive science of sequence and statistical learning (human and animal), implicit learning, chunking, statistical learning in vision and audition, consolidation and replay, hippocampal theta–gamma coordination, and links between spike-timing/sequence patterns and cognitive learning; 2008–2026 search window, with included sources spanning 2011–2025. Emphasis on experimental/modeling extensions relevant to a single STDP neuron detecting repeating patterns in continuous spike trains, plus limits of extrapolating from single-neuron models.
- **Count (A5-verified 2026-12-17):** 10 sources retrieved; 10 independently verified by A5 (Crossref + OpenAlex + doi.org handle; is_retracted=false for all); 0 excluded; 0 deduplicated.
- **Negative/contradiction results included:** Yes — Simor et al. (2019) found that statistical learning was preserved offline irrespective of wakefulness, quiet rest, or daytime sleep, and did not improve with extended practice, contradicting/qualifying a simple sleep-specific consolidation account (cf. Durrant et al., 2011). Duncan et al. (2025) found that visual statistical learning was abolished when attentional strategies prevented attention from being directed to the critical regularity, contradicting a strong passive/automatic account.
- **Verification method:** Lane pass checked every DOI through Crossref + OpenAlex + doi.org Handle API and matched PubMed records. **A5 re-verification (2026-12-17):** all 10 DOIs matched in Crossref + OpenAlex (title/authors/year, is_retracted=false) + doi.org handle responseCode=1. No identifier was inferred or invented.
- **Caveat on single-neuron extrapolation:** A single STDP neuron is at best a reduced model of passive, associative extraction of repeated temporal patterns. Cognitive statistical learning also involves attention (Duncan et al., 2025), declarative/nondeclarative memory-system interactions and awareness (Batterink et al., 2019), circuit-level sequence generation and theta–gamma coordination (Lisman & Jensen, 2013; Buzsáki & Tingley, 2018), and offline consolidation/replay (Durrant et al., 2011; Liu et al., 2019; Simor et al., 2019). Our results should therefore be framed as necessary-condition/timing-regime tests, not as a full model of human statistical learning.

---

### Sources

#### 1. Understanding the Neural Bases of Implicit and Statistical Learning

- **Authors:** Laura J. Batterink; Ken A. Paller; Paul J. Reber
- **Year:** 2019
- **Venue:** Topics in Cognitive Science 11(3):482–503
- **Identifier:** DOI `10.1111/tops.12420` — https://doi.org/10.1111/tops.12420
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1111/tops.12420` — Crossref matched (title 1.0, authors 3/3, year 2019); OpenAlex matched (title 1.0, authors 3/3, year 2019, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Implicit learning and statistical learning both concern picking up environmental patterns, but whether they are one construct ("implicit statistical learning") is unresolved; comparing their neural bases can test that claim.
- **HOW:** Review of neural findings across implicit-learning and statistical-learning paradigms, comparing the processes and memory systems that support learning in each.
- **WHAT:** Converging evidence indicates learning in both paradigms depends on interactions between declarative and nondeclarative memory systems; the authors suggest defining learning by experimental paradigm and reserving "implicit learning" for learning without awareness, which may occur across paradigms.
- **Relevance to target:** Frames a single STDP pattern detector as one nondeclarative associative component, not as the whole of implicit/statistical learning; motivates separating direct (report/recognition-like) from indirect (response-latency-like) measures.
- **Limitation:** Human cognitive-neuroscience review; it does not specify a spike-level plasticity rule or test whether one neuron is sufficient for either learning type.
- **Idea for our contribution:** On the same trained STDP neuron, compare an indirect RT-like measure (first-spike latency to familiar vs foil patterns) with a direct recognition-like measure (thresholded weight/response difference) to test whether direct/indirect dissociations mirror the implicit/explicit distinction.

#### 2. Neural representations of events arise from temporal community structure

- **Authors:** Anna C. Schapiro; Timothy T. Rogers; Natalia I. Córdova; Nicholas B. Turk-Browne; Matthew M. Botvinick
- **Year:** 2013
- **Venue:** Nature Neuroscience 16(4):486–492
- **Identifier:** DOI `10.1038/nn.3331` — https://doi.org/10.1038/nn.3331
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1038/nn.3331` — Crossref matched (title 1.0, authors 5/5, year 2013); OpenAlex matched (title 1.0, authors 4/5, year 2013, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Event-perception accounts emphasize surprise/uncertainty at transitions as the main segmentation signal; the authors test whether event representations instead coalesce around clusters ("communities") of mutually predicting stimuli.
- **HOW:** Human behavioral parsing plus fMRI adaptation and multivoxel pattern analysis with temporal sequences containing community structure but uniform transition probabilities, supported by a computational account.
- **WHAT:** Event representations emerged around community clusters even though transition probabilities (the basis of surprise/uncertainty) were uniform; the computational account connects event learning to semantic category learning.
- **Relevance to target:** Shows statistical learning of temporal structure can reflect higher-order community/cluster statistics rather than only local transition probabilities or repeated exact chunks, giving a strong out-of-distribution test for an STDP pattern detector.
- **Limitation:** Behavioral and fMRI group-level evidence with a network-level computational model; no single-neuron spike-timing mechanism is identified.
- **Idea for our contribution:** Generate continuous spike-train sequences with temporal community structure but no repeated exact pattern and uniform adjacent transition probabilities, and test whether an STDP neuron clusters communities or only memorizes recurring chunks versus shuffled/transition-matched controls.

#### 3. Sensitivity to Complex Statistical Regularities in Rat Auditory Cortex

- **Authors:** Amit Yaron; Itai Hershenhoren; Israel Nelken
- **Year:** 2012
- **Venue:** Neuron 76(3):603–615
- **Identifier:** DOI `10.1016/j.neuron.2012.08.025` — https://doi.org/10.1016/j.neuron.2012.08.025
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1016/j.neuron.2012.08.025` — Crossref matched (title 1.0, authors 3/3, year 2012); OpenAlex matched (title 1.0, authors 3/3, year 2012, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Auditory cortex neurons are sensitive to stimulus probability (rare vs common), but whether they track finer structure of sound sequences over longer timescales was unclear.
- **HOW:** Intra- and extracellular recordings in halothane-anesthetized rat auditory cortex during periodic and random oddball sound sequences, including sequences in which common tones made up 95% of stimuli.
- **WHAT:** Common tones in periodic sequences evoked smaller responses than the same tones in random sequences, even at 95% common tones; the reduction paralleled sequence complexity and was not explained by short-term effects of deviant clusters, indicating sensitivity to detailed sequence structure over minutes.
- **Relevance to target:** Closest animal single-neuron evidence that cortical responses encode higher-order sequence statistics in continuous sound streams, supporting biological plausibility of sequence-statistics learning while remaining a circuit/cortical phenomenon.
- **Limitation:** Anesthetized rat cortex with extra-/intracellular population responses; periodic-vs-random contrasts cannot isolate STDP or rule out adaptation/network effects, and this is not a single neuron learning repeating patterns.
- **Idea for our contribution:** Include periodic vs random and 95%-background control sequences in our STDP spike-train benchmark to test whether response suppression to repeating patterns scales with sequence complexity rather than merely reflecting firing-rate adaptation.

#### 4. The Theta-Gamma Neural Code

- **Authors:** John E. Lisman; Ole B. Jensen
- **Year:** 2013
- **Venue:** Neuron 77(6):1002–1016
- **Identifier:** DOI `10.1016/j.neuron.2013.03.007` — https://doi.org/10.1016/j.neuron.2013.03.007
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1016/j.neuron.2013.03.007` — Crossref matched (title 1.0, authors 2/2, year 2013); OpenAlex matched (title 1.0, authors 2/2, year 2013, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Theta and gamma oscillations coexist and cross-frequency couple, raising the question of what ordered-item code this dual oscillation could implement.
- **HOW:** Review of cross-frequency coupling evidence—especially hippocampal recordings where different spatial information is represented in different gamma subcycles of a theta cycle—plus correlations with memory states/performance and oscillation-disruption studies.
- **WHAT:** Proposes that dual oscillations form a code for representing multiple items in an ordered way, with gamma subcycles nesting items within theta cycles to coordinate communication between brain regions in sensory and memory processes.
- **Relevance to target:** Supplies a biological timing scaffold for STDP: item order maps to gamma-scale intervals (~tens of ms) nested in theta cycles, suggesting concrete inter-item interval sweeps for pattern learning.
- **Limitation:** Review of oscillatory coding (largely hippocampal spatial/working-memory data); it does not directly test STDP pattern detection in continuous spike trains, and oscillatory phase coding is not equivalent to fixed millisecond spike templates.
- **Idea for our contribution:** Sweep inter-item/pattern intervals across gamma (~20–50 ms) and theta-nested-gamma (~125–250 ms theta cycles) regimes in our continuous spike-train benchmark to test whether STDP detection is selectively tuned to theta-nested gamma spacing.

#### 5. Space and Time: The Hippocampus as a Sequence Generator

- **Authors:** György Buzsáki; David Tingley
- **Year:** 2018
- **Venue:** Trends in Cognitive Sciences 22(10):853–869
- **Identifier:** DOI `10.1016/j.tics.2018.07.006` — https://doi.org/10.1016/j.tics.2018.07.006
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1016/j.tics.2018.07.006` — Crossref matched (title 1.0, authors 2/2, year 2018); OpenAlex matched (title 1.0, authors 2/2, year 2018, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Neural computations are often described using external distance or duration, yet circuits perform computations relative to an internally defined rate of change; what matters is how spike-pattern activity is used by downstream neural observers.
- **HOW:** Theoretical review synthesizing hippocampal sequential activity and neuronal-assembly dynamics, proposing a sequence-generator description that avoids treating space or time as external instrument-measured quantities.
- **WHAT:** Argues hippocampal operations can be described as sequential activity of neuronal assemblies with an internally defined rate of change, making sequence generation a core hippocampal computation.
- **Relevance to target:** Motivates treating replay/sequence speed as internally variable rather than fixed to one real-time timescale, suggesting compression and order manipulations for an STDP pattern learner.
- **Limitation:** Circuit-level conceptual review of hippocampal population sequences; it does not specify an STDP learning rule or test single-neuron pattern detection, and reducing it to one STDP unit ignores network dynamics.
- **Idea for our contribution:** After learning a repeating pattern, test the STDP neuron on compressed and reversed versions and quantify whether learned weights support forward completion/anticipation across multiple internally defined speeds.

#### 6. Human Replay Spontaneously Reorganizes Experience

- **Authors:** Yunzhe Liu; Raymond J. Dolan; Zeb L. Kurth-Nelson; Timothy E. J. Behrens
- **Year:** 2019
- **Venue:** Cell 178(3):640–652.e14
- **Identifier:** DOI `10.1016/j.cell.2019.06.012` — https://doi.org/10.1016/j.cell.2019.06.012
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1016/j.cell.2019.06.012` — Crossref matched (title 1.0, authors 4/4, year 2019); OpenAlex matched (title 1.0, authors 4/4, year 2019, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Abstract knowledge from prior experience can transfer to aid new learning, but whether such knowledge immediately guides replay of new experiences was unknown.
- **HOW:** Across two human fMRI/representation studies, participants learned a rule defining an ordering of objects, then viewed novel objects in scrambled order; subsequent rest-period reactivation ("replay") was analyzed for sequence speed, direction, and representational content.
- **WHAT:** Novel-object representations were reactivated during rest in sequences accelerated relative to actual experience and reversed direction after reward; replay followed sequences implied by learned abstract knowledge rather than simply recapitulating visual experience, and a factorized sequence-position/identity code preceded the sensory code by 50 ms.
- **Relevance to target:** Shows human replay is compressed, can reverse, and is shaped by prior knowledge—concrete targets for testing sequence order, reversal, reward, and sub-50 ms sequence codes in an STDP neuron.
- **Limitation:** Human fMRI decoding of population representations; does not resolve spike-level mechanisms or causal necessity of replay, and "replay" is inferred from multivoxel patterns rather than measured spikes.
- **Idea for our contribution:** Add reward/reversal and abstract-rule-transfer conditions to our simulation: compare STDP weights when trained on an exact repeating pattern vs a rule-consistent sequence, and test whether reverse-order replay updates weights differently under asymmetric versus symmetric STDP windows.

#### 7. Sleep-dependent consolidation of statistical learning

- **Authors:** Simon J. Durrant; Charlotte Taylor; Scott Cairney; Penelope A. Lewis
- **Year:** 2011
- **Venue:** Neuropsychologia 49(5):1322–1331
- **Identifier:** DOI `10.1016/j.neuropsychologia.2011.02.015` — https://doi.org/10.1016/j.neuropsychologia.2011.02.015
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1016/j.neuropsychologia.2011.02.015` — Crossref matched (title 1.0, authors 4/4, year 2011); OpenAlex matched (title 1.0, authors 4/4, year 2011, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Sleep supports memory consolidation and may be important for integrating fragments and abstracting rules, but which sleep features matter and whether implicit probabilistic sequence structure benefits were unresolved.
- **HOW:** Participants heard tone sequences with probabilistic sequential structure and were tested for recognition of novel sequences conforming to the same statistical pattern after immediate and delayed sessions; night sleep vs daytime wake and afternoon nap vs no-nap were compared, with polysomnography.
- **WHAT:** Participants who slept improved significantly more than wake or no-nap controls, improvement correlated with the amount of slow-wave sleep, and results also indicated a time-based consolidation process operating alongside sleep-specific consolidation.
- **Relevance to target:** Provides biological motivation for an offline consolidation phase after learning temporal statistics, suggesting tests of whether rest/replay-like reactivation stabilizes STDP-learned weights.
- **Limitation:** Human behavioral tone-sequence recognition study; it does not show that a single neuron's STDP weights undergo sleep-like consolidation or that replay causes the improvement.
- **Idea for our contribution:** Insert an "offline replay" phase (interleaved reactivations of the learned pattern, with optional jitter/noise) after initial STDP training and test whether it improves/stabilizes pattern discrimination relative to continuous training matched for total spikes.

#### 8. Deconstructing Procedural Memory: Different Learning Trajectories and Consolidation of Sequence and Statistical Learning

- **Authors:** Péter Simor; Zsófia Zavecz; Kata Horváth; Noémi Éltető; Csenge Török; Orsolya Pesthy; Ferenc Gombos; Karolina Janacsek; Dezső Németh
- **Year:** 2019
- **Venue:** Frontiers in Psychology 9:2708
- **Identifier:** DOI `10.3389/fpsyg.2018.02708` — https://doi.org/10.3389/fpsyg.2018.02708
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.3389/fpsyg.2018.02708` — Crossref matched (title 1.0, authors 9/9, year 2019); OpenAlex matched (title 1.0, authors 9/9, year 2019, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **Result type:** **Negative / contradiction** — offline preservation of statistical knowledge regardless of vigilance state; no further improvement of statistical learning after extended practice. Qualifies sleep-consolidation claims such as Durrant et al. (2011).
- **WHY:** Sequence learning (order-based relationships) and statistical learning (probabilistic associations) are separable procedural subprocesses, but their training trajectories and offline consolidation across wake, rest, and sleep had not been examined together.
- **HOW:** Seventy-eight healthy young adults completed a modified Alternating Serial Reaction Time task measuring sequence and statistical learning simultaneously, were randomized to active wakefulness, quiet rest, or daytime sleep, and were retested after the offline period and after extended practice; sleep oscillations/spindles were analyzed.
- **WHAT:** Sequence learning increased during training while statistical learning plateaued rapidly; both sequence and statistical knowledge were preserved after the offline period irrespective of vigilance state (awake, quiet rest, or sleep); extended practice further improved sequence learning but not statistical learning, and sleep spindle/oscillation parameters showed differential associations with the two.
- **Relevance to target:** Directly cautions against assuming that a single STDP pattern learner captures "procedural/statistical learning" as one consolidated process: order-based and probabilistic learning show distinct trajectories and different sensitivity to offline consolidation.
- **Limitation:** One ASRT/daytime-nap design in healthy young adults with behavioral readouts; sleep-specific effects may depend on task, material, retention interval, or whether structure is chunk-like versus probabilistic.
- **Idea for our contribution:** In our simulation, separate fixed-order repeating patterns from probabilistic/jittered patterns, and include a no-plasticity rest/replay interval versus continued practice to test whether offline gains occur for either learning regime.

#### 9. Visual statistical learning requires attention

- **Authors:** Dock H. Duncan; Dirk van Moorselaar; Jan Theeuwes
- **Year:** 2025 (Epub 2024 Nov 4; Crossref/OpenAlex list online year 2024)
- **Venue:** Psychonomic Bulletin & Review 32(3):1240–1253
- **Identifier:** DOI `10.3758/s13423-024-02605-1` — https://doi.org/10.3758/s13423-024-02605-1
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.3758/s13423-024-02605-1` — Crossref matched (title 1.0, authors 3/3, year 2025); OpenAlex matched (title 1.0, authors 3/3, year 2024, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **Result type:** **Negative / contradiction** — when attentional strategies prevented attention from being directed to the critical regularity, incidental visual statistical learning was no longer observed. Contradicts a strong passive/automatic "purely unsupervised Hebbian" reading.
- **WHY:** Statistical learning is often characterized as automatic learning through passive exposure, but how "passive" it really is—especially whether attention is necessary—has been debated since the earliest infant studies.
- **HOW:** In Experiment 1 participants performed a serial feature search in which a nonsalient nontarget shape appeared more often in one location; follow-up experiments used color-subset search or exogenous cueing to prevent attention from being directed to that critical regularity.
- **WHAT:** Participants learned the high-probability location when the regularity involved an unattended nonsalient nontarget, but when the attentional strategy effectively prevented attention to the regularity, incidental learning was eliminated; the authors conclude some degree of attention to a regularity is needed for visual statistical learning.
- **Relevance to target:** Identifies a missing gating/attention variable in purely unsupervised single-neuron STDP models and rejects the assumption that passive exposure alone guarantees statistical learning.
- **Limitation:** Spatial visual statistical learning (one high-probability location) rather than temporal sequence learning; human attention manipulation with no neural/plasticity measurement, so generality to temporal regularities and STDP is untested.
- **Idea for our contribution:** Add an attentional-gating analog to STDP—compare all-input unweighted plasticity with a gated condition that suppresses plasticity for "unattended"/low-salience channels—and test whether pattern detection collapses when attention-like weighting is blocked.

#### 10. Statistically Induced Chunking Recall: A Memory-Based Approach to Statistical Learning

- **Authors:** Erin S. Isbilen; Stewart M. McCauley; Evan Kidd; Morten H. Christiansen
- **Year:** 2020
- **Venue:** Cognitive Science 44(7):e12848
- **Identifier:** DOI `10.1111/cogs.12848` — https://doi.org/10.1111/cogs.12848
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1111/cogs.12848` — Crossref matched (title 0.75, authors 4/4, year 2020); OpenAlex matched (title 0.75, authors 4/4, year 2020, is_retracted=false); doi.org handle responseCode=1. Title score 0.75 reflects the Unicode hyphen in the publisher form “Memory‐Based” (matches after normalisation). Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** The computations behind statistical learning are debated: learners might extract transitional probabilities/statistical regularities or may simply chunk recurring subsequences through basic memory processes.
- **HOW:** Introduces the statistically induced chunking recall (SICR) task: after standard statistical-learning exposure to a syllable artificial language, participants serially recall strings that either follow the language statistics or contain the same syllables in random order; tested in auditory and visual modalities and compared with standard two-alternative forced choice.
- **WHAT:** Statistically structured strings were recalled more accurately than random controls in both modalities, and participants recalled specific trigram chunks from the input; SICR showed higher auditory test–retest reliability and sensitivity to individual differences in both modalities than the standard 2AFC task, supporting a chunking account.
- **Relevance to target:** Provides a memory/chunking formulation directly analogous to an STDP neuron's learned repeated-pattern chunks and suggests chunk-level recall tests rather than only transition-probability tests.
- **Limitation:** Human behavioral recall data; chunking is inferred from recall rather than observed in neural populations, and the paper does not locate chunks in single neurons or specify a plasticity rule.
- **Idea for our contribution:** Build a SICR-like readout for our STDP neuron: after exposure to a continuous spike-train stream, present structured versus shuffled test sequences and quantify chunk-recall/weight-similarity, testing whether structured sequences are recognized better than random controls.

---

### Search queries (exact)

**OpenAlex Works discovery** (`https://api.openalex.org/works?search=<query>&filter=from_publication_date:2008-01-01`; all run 2026-12-17):
- `neural bases of implicit and statistical learning Batterink Paller Reber`
- `neural evidence of statistical learning efficient detection of visual regularities without awareness`
- `neural representations of temporal community structure Schapiro`
- `Neural representations of temporal community structure`
- `theta-gamma neural code Lisman Jensen`
- `hippocampus as a sequence generator Buzsaki Tingley`
- `Space and time hippocampus as a sequence generator`
- `role of hippocampal replay in memory and planning Olafsdottir`
- `sleep promotes consolidation of statistical learning Tamminen`
- `Sleep promotes the consolidation of statistical learning`
- `consolidation of statistical learning sleep wake Durrant`
- `statistical learning attention automaticity negative evidence`
- `rule learning by rats Murphy Mondragon`
- `statistical learning review Frost Siegelman`
- `statistical learning chunking sequence segmentation`
- `visual statistical learning requires attention`
- `no sleep effect statistical learning consolidation`
- `spontaneous replay human hippocampus sequence`
- `statistical learning animals sequence auditory rats`
- `theta gamma coupling human hippocampus memory formation Lega`
- `Tamminen sleep statistical learning consolidation`
- `statistical learning sleep retention consolidation`
- `statistical learning awareness consciousness explicit implicit`
- `statistical learning sequence implicit fMRI striatum hippocampus`
- `statistical learning temporal regularities audition vision review`
- `chunking statistical learning serial recall`
- `statistical learning memory consolidation time passage`
- `neural basis statistical learning medial temporal lobe striatum`
- `infant statistical learning review`
- `statistical learning individual differences cross-domain`

**OpenAlex title filter discovery** (`filter=title.search:<query>`):
- `Sleep promotes the consolidation of statistical learning`
- `Sleep-dependent consolidation of statistical learning`

**Crossref query.bibliographic discovery** (`https://api.crossref.org/works?query.bibliographic=<query>`):
- `Sleep promotes the consolidation of statistical learning`
- `Sleep-dependent consolidation of statistical learning`
- `Sleep promotes the consolidation of statistical learning Tamminen Payne Stickgold Wamsley Gaskell`
- `Sleep-dependent consolidation statistical learning Durrant Cairney McDermott`
- `Statistical learning research critical review possible new directions`
- `Sensitivity to complex statistical regularities rat auditory cortex`
- `Statistically induced chunking recall memory-based approach statistical learning`
- `Visual statistical learning requires attention`

**Semantic Scholar Graph API discovery** (`/graph/v1/paper/search?query=<query>`; several calls returned HTTP 429 and were replaced by DOI/PubMed lookups):
- `Sleep promotes the consolidation of statistical learning`
- `Sleep-dependent consolidation of statistical learning Durrant`
- `Visual statistical learning requires attention`
- `Deconstructing Procedural Memory sequence statistical learning consolidation`
- `Statistically Induced Chunking Recall memory-based approach`
- `Sensitivity to Complex Statistical Regularities in Rat Auditory Cortex`
- `Statistical learning research critical review possible new directions`
- `Human Replay Spontaneously Reorganizes Experience`
- `Space and Time The Hippocampus as a Sequence Generator`
- `Understanding the Neural Bases of Implicit and Statistical Learning`

**Verification / metadata lookups (2026-12-17):**
- Crossref DOI lookup for all 10 final DOIs: `https://api.crossref.org/works/<DOI>?mailto=...`
- OpenAlex DOI lookup for all 10 final DOIs: `https://api.openalex.org/works/https://doi.org/<DOI>?mailto=...`
- doi.org Handle API for all 10 final DOIs: `https://doi.org/api/handles/<DOI>`
- NCBI PubMed efetch text abstracts for PMIDs `30942536, 23416451, 23141071, 23522038, 30266146, 31280961, 21335017, 30687169, 39497006, 32608077`

---

## Lane 6 — Numerical methods and simulator reproducibility

- **Retrieval date:** 2026-12-17
- **Lane:** 6 of 8 — discrete-time vs continuous/event-driven simulation, exact/linear vs Euler integration, time-step sensitivity of STDP, simulator comparisons, reproducibility/RNG seeding
- **Target:** replication of Hathway & Goodman (2018), *ReScience* 4(1):#6, DOI [10.5281/zenodo.1327348](https://doi.org/10.5281/zenodo.1327348) (verified via doi.org handle API 2026-12-17) / Masquelier, Guyonneau & Thorpe (2008), *PLoS ONE* 3(1):e1377, DOI [10.1371/journal.pone.0001377](https://doi.org/10.1371/journal.pone.0001377) (verified via doi.org handle API 2026-12-17)
- **Counts:** 10 sources delivered; 10/10 identifiers verified (doi.org handle API + PubMed/Crossref/OpenAlex/PMC metadata). Direct quotes/details below come from open full texts or abstracts; Henker et al. full text is paywalled (abstract only for its STDP example).
- **Verification caveat:** OpenAlex's shared free daily budget was exhausted mid-session and Crossref's query endpoint returned 429 on batch title lookups; neither affected final verification, which used doi.org handles + PubMed/PMC/Crossref single-record/OpenAlex results already returned.

### 0. Target context that motivates this lane

From the Hathway & Goodman (2018) ReScience PDF (retrieved 2026-12-17):

- Masquelier et al. (2008) simulated the output neuron with a Spike Response Model (SRM) in an **event-based** Matlab/C++/mex implementation: variables are evaluated at every input or output spike, and input spike trains have no refractory period, so inter-spike intervals can be as short as `1e-9 s`.
- Hathway & Goodman replicated in **Brian 2.0** (clock-driven, default `dt = 1e-4 s = 0.1 ms`), converting SRM kernels to alpha-function ODEs and using Brian's exact method (`linear`). Duplicate same-neuron spikes inside one time step were deleted: **0.25% of spikes at 0.1 ms**, 0.0025% at 0.001 ms.
- Reported time-step effects: `dt = 1e-3 s` (1 ms) **fails** (no specificity emerges; systematic potentiation of all weights and very high output firing); success >95% for `dt <= 1e-4 s`. Even when success holds, **pattern-finding time grows with dt**: ~1400 discharges at 0.1 ms vs ~700 in the original and at 0.001 ms (~17 s vs ~14 s). At high pattern frequency (0.5), the 0.1 ms replication underperforms while 0.001 ms recovers good performance.
- Same-step `dt = 0` bias: Brian detects output spikes and schedules input spikes within the same time bin such that all same-bin pre-spikes are treated as `dt < 0` (before the post spike), producing extra potentiation; adding the mean of LTP and LTD traces at `dt = 0` restores ~17 s (~850 spikes) at 0.1 ms.

These observations are exactly what the numerical-methods and reproducibility literature below explains and generalizes.

---

### 1. Summary table

| # | Short citation | Year | Primary lane contribution | Evidence type | Identifier status |
|---|---|---|---|---|---|
| 1 | Rotter & Diesmann, *Biol Cybern* | 1999 | Exact matrix-exponential integration for linear systems; lowest spike-timing error at moderate dt | Method (positive) | VERIFIED |
| 2 | Brette et al., *J Comput Neurosci* | 2007 | Tool/strategy review + benchmarks; clock-driven 0.1 ms vs event-driven STDP divergence | Negative / contradiction | VERIFIED |
| 3 | Morrison et al., *Neural Comput* | 2007 | Exact subthreshold integration + off-grid spike times; hybrid discrete/event-driven scheme | Method (positive) | VERIFIED |
| 4 | Henker et al., *J Comput Neurosci* | 2012 (online 2011) | Deterministic analytic accuracy test; separates integration error from spike timing/propagation error; STDP artefacts | Method + negative | VERIFIED |
| 5 | McDougal et al., *IEEE TBME* | 2016 | Reproducibility practices/tools; 32- vs 64-bit, solver and parallel-order effects; seeds as model description | Review / recommendations | VERIFIED |
| 6 | Tikidji-Hamburyan et al., *Front Neuroinform* (+ 2018 corrigendum) | 2017 / 2018 | Independent NEURON/GENESIS/BRIAN/NEST comparison; default-solver confounding; corrected NEST benchmark module | Negative / contradiction | VERIFIED |
| 7 | Pauli et al., *Front Neuroinform* | 2018 | Polychronization reproduction: hidden implementation dependencies, 1 ms Euler artefacts, machine-precision divergence, RNG-seed bimodality | Negative / contradiction | VERIFIED |
| 8 | Stimberg, Brette & Goodman, *eLife* | 2019 | Brian 2 runtime code generation, integration-method selection, clock/scheduling slots, exact integration still on 0.1 ms grid | Simulator paper | VERIFIED |
| 9 | Stimberg, Goodman & Nowotny, *Sci Rep* | 2020 | Brian2GeNN cross-backend reproducibility: double precision bitwise spike-step identity; single precision small timing shifts | Negative / qualification | VERIFIED |
| 10 | Linssen et al., *Front Neuroinform* | 2025 | NESTML code generation for STDP/plasticity; time-driven vs event-driven spike-emission counterexample; reporting of platform details | Position + illustrative negative | VERIFIED |

---

### 2. Detailed source entries

#### 1. Exact digital simulation of time-invariant linear systems with applications to neuronal modeling

- **Title:** Exact digital simulation of time-invariant linear systems with applications to neuronal modeling
- **Authors:** Stefan Rotter; Markus Diesmann
- **Year:** 1999
- **Venue:** *Biological Cybernetics* 81(5–6):381–402
- **Identifier:** DOI [10.1007/s004220050570](https://doi.org/10.1007/s004220050570)
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1007/s004220050570` — Crossref matched (title 1.0, authors 2/2, year 1999); OpenAlex matched (title 1.0, authors 2/2, year 1999, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Fixed-grid simulation of neuronal ODEs needs an integration scheme whose subthreshold and spike-timing errors stay small even at moderate step sizes, especially for linear subthreshold dynamics.
- **HOW:** Uses the matrix exponential to construct a matrix iteration that propagates state exactly from grid point to grid point, incorporates delta-pulse input trains, compares against multi-purpose solvers, and extends the scheme to integrate-and-fire neurons with linear subthreshold integration and nonlinear spike generation.
- **WHAT:** Exact Integration systematically produced the smallest error in both subthreshold dynamics and spike timing for LIF simulations and gave a practical advantage at moderate integration step sizes.
- **Relevance to target:** It is the methodological ancestor of Brian 2's `linear` integrator, the exact method Hathway & Goodman used for their converted SRM/alpha-function ODEs; this lets us separate ODE integration error (small with `linear`) from grid/event-time error (still present).
- **Limitation:** Applies to time-invariant linear systems (and LIF-type extensions); says nothing about nonlinear ODEs, arbitrary plasticity, or how discrete event ordering changes STDP.
- **Idea for our contribution:** Run an integration-method ablation at fixed `dt` (`linear` vs `exponential_euler` vs `rk4`/`heun`) on the target neuron model to show that exact linear integration does not remove the observed time-step trend, isolating spike/event-time discretization as the cause.
- **Evidence type:** Method (positive).

---

#### 2. Simulation of networks of spiking neurons: A review of tools and strategies

- **Title:** Simulation of networks of spiking neurons: A review of tools and strategies
- **Authors:** Romain Brette; Michelle Rudolph; Ted Carnevale; Michael Hines; David Beeman; James M. Bower; Markus Diesmann; Abigail Morrison; Philip H. Goodman; Frederick C. Harris Jr; Milen Zirpe; Thomas Natschläger; Dejan Pecevski; Bard Ermentrout; Mikael Djurfeldt; Anders Lansner; Olivier Rochel; Thierry Vieville; Eilif Muller; Andrew P. Davison; Sami El Boustani; Alain Destexhe
- **Year:** 2007
- **Venue:** *Journal of Computational Neuroscience* 23(3):349–398
- **Identifier:** DOI [10.1007/s10827-007-0038-6](https://doi.org/10.1007/s10827-007-0038-6)
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1007/s10827-007-0038-6` — Crossref matched (title 1.0, authors 22/22, year 2007); OpenAlex matched (title 1.0, authors 21/22, year 2007, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Users need to know how clock-driven vs event-driven strategies and temporal resolution affect accuracy, particularly when plasticity depends on exact spike timing, rather than choosing a tool by speed alone.
- **HOW:** Reviews simulation algorithms and precision, surveys open-source simulators, then implements and benchmarks the same spiking network models (LIF, HH, current/conductance synapses, STDP) across clock-driven and event-driven strategies, including a single LIF neuron with 1,000 plastic synapses simulated for 1,000 s under Poisson input.
- **WHAT:** Clock-driven simulations at different resolutions (0.1, 0.01, 0.001 ms) and event-driven simulations diverge quickly; in the STDP example, 0.1 ms clock-driven simulation gave ~10% higher average firing rate than event-driven and a different synaptic-weight distribution, approaching event-driven results only when resolution was refined by two orders of magnitude (to 0.001 ms); whether individual synapses depressed or facilitated could depend on strategy/precision, so accuracy must complement speed.
- **Relevance to target:** Direct external evidence for the target's observations that 0.1 ms changes learning latency/high-frequency performance, that 0.001 ms matches the event-based original, and that same-bin event ordering biases STDP direction.
- **Limitation:** 2007-era simulators and a single-neuron LIF/Song–Abbott pair-STDP example; not the 2,000-input feedforward SRM network or the reduced nearest-neighbor (RNN) rule used by Masquelier/Hathway.
- **Idea for our contribution:** Mirror their metrics in our dt sweep (1 ms down to 0.001 ms, plus event-driven/interpolated reference): mean firing rate, weight distribution, LTP/LTD sign flips at same-step `dt=0`, and pattern-finding latency/discharges, directly linking our replication to a classic numerical-precision result.
- **Evidence type:** Negative / contradiction (clock-driven vs event-driven STDP divergence).

---

#### 3. Exact subthreshold integration with continuous spike times in discrete-time neural network simulations

- **Title:** Exact subthreshold integration with continuous spike times in discrete-time neural network simulations
- **Authors:** Abigail Morrison; Sirko Straube; Hans Ekkehard Plesser; Markus Diesmann
- **Year:** 2007
- **Venue:** *Neural Computation* 19(1):47–79
- **Identifier:** DOI [10.1162/neco.2007.19.1.47](https://doi.org/10.1162/neco.2007.19.1.47)
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1162/neco.2007.19.1.47` — Crossref matched (title 1.0, authors 4/4, year 2007); OpenAlex matched (title 1.0, authors 3/4, year 2006, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Locking spike times to an equidistant grid loses accuracy, but full event-driven simulation with a central event queue is costly; a practical hybrid is needed that retains time-driven efficiency with event-level spike precision.
- **HOW:** Combines exact integration of subthreshold dynamics from grid point to grid point with off-grid spike events located by interpolation, exploits a minimal synaptic propagation delay to eliminate the central event queue, presents an integration-error-based efficiency measure, and demonstrates two implementations of a widely used neuron model.
- **WHAT:** The hybrid scheme is both more accurate and faster than standard techniques over a wide range of input spike rates, combining event-driven single-neuron spike-time precision with time-driven global scheduling.
- **Relevance to target:** Gives a concrete mechanism for reducing grid-induced spike-time error at fixed `dt` without switching to a pure event-driven simulator; useful as a reference/oracle to test whether the target's `dt=0.1 ms` penalty comes from binning spike times.
- **Limitation:** Targets integrate-and-fire-type models with exact/linear subthreshold dynamics and minimal delays; does not cover arbitrary nonlinear ODEs or provide a ready-made plugin for Brian 2 STDP networks.
- **Idea for our contribution:** Add an off-grid threshold-interpolation variant (at least for the output neuron's threshold crossing, or a post-hoc continuous spike-time reconstruction) and compare its pattern-learning metrics at `dt=0.1 ms` against plain clock-driven Brian 2 and the `dt=0.001 ms` reference.
- **Evidence type:** Method (positive).

---

#### 4. Accuracy evaluation of numerical methods used in state-of-the-art simulators for spiking neural networks

- **Title:** Accuracy evaluation of numerical methods used in state-of-the-art simulators for spiking neural networks
- **Authors:** Stephan Henker; Johannes Partzsch; René Schüffny
- **Year:** 2012 (published online 12 August 2011)
- **Venue:** *Journal of Computational Neuroscience* 32(2):309–326
- **Identifier:** DOI [10.1007/s10827-011-0353-9](https://doi.org/10.1007/s10827-011-0353-9)
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1007/s10827-011-0353-9` — Crossref matched (title 1.0, authors 3/3, year 2012); OpenAlex matched (title 1.0, authors 3/3, year 2011, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Simulators offer a variety of numerical solvers for the same differential equations, and prior comparisons lacked a deterministic analytic reference that can attribute errors to integration versus spike detection/propagation.
- **HOW:** Introduces a deterministic testing approach using an analytically solved model as ground truth, separates numerical-integration error from fixed-timestep spike-detection and spike-propagation timing error, relates measured deviations to theoretical predictions of the numerical methods, and gives an example of simulation artefacts affecting network behaviour and STDP.
- **WHAT:** The testing procedure successfully isolates typical numerical inaccuracy sources and demonstrates that simulation artefacts influence network behaviour and STDP, underlining the importance of spike-time accuracy for STDP simulation. (Full text is subscription-only; specific STDP network parameters/protocol were not extractable from the abstract/landing page.)
- **Relevance to target:** Provides the conceptual decomposition our contribution needs — solver/Ode integration error vs spike-time quantization/propagation error — and an explicit precedent that simulation artefacts change STDP outcomes.
- **Limitation:** 2011/2012 methods and tools; no open code found; abstract-level detail only for its STDP example.
- **Idea for our contribution:** Include a deterministic, analytically solvable single-neuron benchmark plus a small STDP pair test in our repo as a "numerical sanity check" (e.g., exact alpha-PSP/voltage solution, spike-time shift vs `dt`, and LTP/LTD change vs analytic Δt) before running the full pattern-learning sweep.
- **Evidence type:** Method + negative (artefacts affect STDP).

---

#### 5. Reproducibility in Computational Neuroscience Models and Simulations

- **Title:** Reproducibility in Computational Neuroscience Models and Simulations
- **Authors:** Robert A. McDougal; Anna S. Bulanova; William W. Lytton
- **Year:** 2016
- **Venue:** *IEEE Transactions on Biomedical Engineering* 63(10):2021–2035
- **Identifier:** DOI [10.1109/TBME.2016.2539602](https://doi.org/10.1109/TBME.2016.2539602)
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1109/TBME.2016.2539602` — Crossref matched (title 1.0, authors 3/3, year 2016); OpenAlex matched (title 1.0, authors 3/3, year 2016, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Simulation research cannot rely on articles alone; reproducibility requires explicit software practices and provenance, and nonlinear threshold networks can amplify tiny numerical or scheduling differences.
- **HOW:** Reviews standard practices (version control, commenting/documentation, modularity), surveys categories of sharing tools (standardized simulators, computational resources, declarative model descriptors/ontologies/annotations, repositories/standards), and discusses sources of numerical non-reproducibility and seed handling.
- **WHAT:** Notes that differences can arise from 32- vs 64-bit calculations or different numerical methods; minor variation in one time step can produce large quantitative differences in nonlinear threshold networks; deterministic results can also differ in parallel runs if communication latencies reorder tasks; random seeds are part of the model description and must be recorded and shared; recommends provenance/version control and model sharing.
- **Relevance to target:** Supplies citations for our reproducibility protocol — recording seeds, package/simulator versions, precision/backend, and hardware — in a replication where STDP success is probabilistic across seeds and sensitive to dt.
- **Limitation:** Generic review and recommendations, not STDP/Brian-specific; no quantitative experiment on pattern-learning STDP.
- **Idea for our contribution:** Ship a provenance manifest and reproducibility protocol with the repo: pinned Python/Brian2/C++ compiler/OS/hardware, one recorded integer seed per run, fixed generated-code/backend settings, and a same-machine bitwise rerun test vs a cross-precision/cross-backend check.
- **Evidence type:** Review / recommendations.

---

#### 6. Software for Brain Network Simulations: A Comparative Study (with 2018 Corrigendum)

- **Title:** Software for Brain Network Simulations: A Comparative Study
- **Authors:** Ruben A. Tikidji-Hamburyan; Vikram K. Narayana; Zeki Bozkus; Tarek A. El-Ghazawi
- **Year:** 2017 (Corrigendum: 2018)
- **Venue:** *Frontiers in Neuroinformatics* 11:46; Corrigendum: *Frontiers in Neuroinformatics* 12:22
- **Identifier:** DOI [10.3389/fninf.2017.00046](https://doi.org/10.3389/fninf.2017.00046); corrigendum DOI [10.3389/fninf.2018.00022](https://doi.org/10.3389/fninf.2018.00022)
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.3389/fninf.2017.00046` — Crossref matched (title 1.0, authors 4/4, year 2017); OpenAlex matched (title 1.0, authors 4/4, year 2017, is_retracted=false); doi.org handle responseCode=1; alt DOI `10.3389/fninf.2018.00022` resolved (Crossref+OpenAlex: title "Corrigendum: Software for Brain Network Simulations: A Comparative Study", 2018, doi.org handle responseCode=1, is_retracted=false). Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Users need an independent comparison of leading simulators (NEURON, GENESIS, BRIAN, NEST) across supported models, efficiency, parallel/HPC fit, and usability, rather than relying on developer claims.
- **HOW:** Compares model coverage, architecture/efficiency, HPC amenability, support/usage, and runs two case studies at fixed `dt`: a large simplified network (`dt=0.1 ms`, solvers left off-the-shelf — exponential Euler for NEST/NEURON, Brian `linear`) and a small detailed Hodgkin–Huxley network (`dt=0.05 ms`; NEST RK4/5, NEURON exponential Euler + modified Crank–Nicolson, Brian `rk4` chosen to stay near NEST/NEURON accuracy while exponential Euler was faster).
- **WHAT:** Finds simulators are biased toward model classes (NEST favors large networks, NEURON detailed models, BRIAN most concise; parallelization weakest for BRIAN in 2017); explicitly notes scripts did not control numerical methods except for BRIAN and fixed only the time step; the 2018 corrigendum reports an inaccuracy in the NEST benchmark of Case Study 2 (wrong HH module, replaced by `hh_psc_alpha`) and states it does not qualitatively change conclusions.
- **Relevance to target:** A cautionary precedent for any cross-simulator/cross-backend comparison we add: solver defaults, precision, and even the chosen module can confound "simulator" differences; the corrigendum shows benchmark implementations themselves need verification.
- **Limitation:** 2017 versions (BRIAN 2.0.1, NEST 2.12.0, NEURON 7.4); no STDP, pattern learning, or numerics-accuracy experiment; corrigendum only corrects one module.
- **Idea for our contribution:** If we compare Brian 2 CPU against another simulator/backend (e.g., Brian2GeNN/Brian2CUDA/NEST), explicitly hold solver, `dt`, precision, seed, and event ordering fixed, document each, and include a solver-driver ablation rather than attributing differences to the simulator alone.
- **Evidence type:** Negative / contradiction (benchmark confounding; corrected benchmark module).

---

#### 7. Reproducing Polychronization: A Guide to Maximizing the Reproducibility of Spiking Network Models

- **Title:** Reproducing Polychronization: A Guide to Maximizing the Reproducibility of Spiking Network Models
- **Authors:** Robin Pauli; Philipp Weidel; Susanne Kunkel; Abigail Morrison
- **Year:** 2018
- **Venue:** *Frontiers in Neuroinformatics* 12:46
- **Identifier:** DOI [10.3389/fninf.2018.00046](https://doi.org/10.3389/fninf.2018.00046)
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.3389/fninf.2018.00046` — Crossref matched (title 1.0, authors 4/4, year 2018); OpenAlex matched (title 1.0, authors 4/4, year 2018, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Even when source code and most parameters are available, reproducing a spiking network often fails due to hidden implementation dependencies, and those dependencies undermine confidence in the model's claims.
- **HOW:** Performs a worked reproduction of Izhikevich's polychronization study using the original C++ simulator and NEST 2.14, iteratively tracks down discrepancies, analyzes sensitivity to background-noise realization, integration timestep and analysis threshold, runs 100 seeds of the bitwise-identical NEST implementation, and distills a best-practice guideline.
- **WHAT:** Initial reproduction did not match; results were highly sensitive to background noise, integration timestep, and thresholding; 1 ms forward Euler plus grid-locked spikes created artificial synchrony, and matching the original required replicating non-standard numerics (`0.95^dt` in place of `exp(-dt/20)`) because machine-precision deviations grew to complete divergence in the unstable integration; 100 seeds produced 87% high-gamma (~60 Hz) vs 13% low-gamma (~40 Hz) network states; the original study's main results generalized poorly.
- **Relevance to target:** Strongest empirical case that a single-seed success rate is insufficient: our replication should report across-seed distributions and exact numerical/order conventions, since the target's rNN STDP success is probabilistic and dt-dependent.
- **Limitation:** Different model and simulator (Izhikevich polychronization, Izhikevich homebrew C++/NEST 2.14), not Masquelier's SRM/rNN STDP pattern task; some conclusions are model-specific.
- **Idea for our contribution:** For each `dt`/solver condition, run a seed ensemble (e.g., 100 seeds as in Hathway & Goodman) and report not only success % but distributions of pattern-finding time/discharges and final weights; add a float32-vs-float64 (or operation-order/compiler-flag) perturbation check to test for unstable divergence.
- **Evidence type:** Negative / contradiction.

---

#### 8. Brian 2, an intuitive and efficient neural simulator

- **Title:** Brian 2, an intuitive and efficient neural simulator
- **Authors:** Marcel Stimberg; Romain Brette; Dan F. M. Goodman
- **Year:** 2019
- **Venue:** *eLife* 8:e47314
- **Identifier:** DOI [10.7554/eLife.47314](https://doi.org/10.7554/eLife.47314)
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.7554/eLife.47314` — Crossref matched (title 1.0, authors 3/3, year 2019); OpenAlex matched (title 1.0, authors 3/3, year 2019, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.  Canonical entry for this work; absorbs duplicate component of Lane 8 P13.
- **WHY:** Simulators traditionally trade off low-level performance code (error-prone, problematic for reproducibility) against description languages that cannot express arbitrary experimental logic; Brian 2 aims to give readable high-level model definitions with runtime code generation.
- **HOW:** Generates low-level simulation code at runtime from Python equations, uses SymPy to analyze equations and either honor a user-specified integration method (e.g., second-order Runge–Kutta) or auto-select and report one, schedules each operation via a clock with granularity `dt`, a scheduling slot and priority, supports exact integration, and benchmarks against NEST 2.16, NEURON 7.6, Brian 1.4.4 and Brian 2.2.2.1 (CUBA network; spikes aligned to a 0.1 ms grid).
- **WHAT:** Demonstrates Brian 2 on plastic, closed-loop, neuron-model-exploration, and real-time auditory examples; emphasizes readable scripts and code generation as aids to robust, reproducible results; describes how the order of integration, threshold checks, synaptic propagation and reset within/across time steps is determined by clocks/slots/priorities; its exact-integration CUBA benchmark still aligns spike times to the 0.1 ms grid.
- **Relevance to target:** Our target simulator. Explains why using the exact `linear` method does not eliminate time-step effects: spike detection is on the `dt` grid and event ordering (e.g., same-step pre/post spikes, reset vs synapse update) is fixed by scheduling; also provides the code-generation/reproducibility rationale for high-level scripts.
- **Limitation:** Simulator description/benchmark paper, not a controlled numerical-error study; does not quantify STDP dt sensitivity or RNG-seed reproducibility across versions/targets.
- **Idea for our contribution:** Log and report Brian 2's selected integration method and scheduling order in every run config, then test a targeted scheduling/threshold variant (e.g., explicit same-step `dt=0` rule or off-grid spike handling) to see how much of the `dt=0.1 ms` penalty is event ordering vs spike-time quantization.
- **Evidence type:** Simulator paper.

---

#### 9. Brian2GeNN: accelerating spiking neural network simulations with graphics hardware

- **Title:** Brian2GeNN: accelerating spiking neural network simulations with graphics hardware
- **Authors:** Marcel Stimberg; Dan F. M. Goodman; Thomas Nowotny
- **Year:** 2020
- **Venue:** *Scientific Reports* 10:410
- **Identifier:** DOI [10.1038/s41598-019-54957-7](https://doi.org/10.1038/s41598-019-54957-7)
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1038/s41598-019-54957-7` — Crossref matched (title 1.0, authors 3/3, year 2020); OpenAlex matched (title 1.0, authors 3/3, year 2020, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Brian models need GPU acceleration without users writing C++/CUDA, and users need to know whether a different code-generation backend changes numerical results relative to Brian on CPU.
- **HOW:** Links Brian scripts to GeNN's C++/CUDA code generation and benchmarks CPU (Brian C++ standalone, single/multi-thread) vs GPU (Brian2GeNN/GeNN) in single (32-bit) and double (64-bit) precision on COBAHH (16,000 neurons, 10 s) and Mbody/STDP (160,200 neurons, 1 s); fixes random connections and initializations to test spike-time-step agreement across backends.
- **WHAT:** With fixed connectivity/initialization and double precision, CPU and GPU produced exactly the same spike time steps for all neurons; with single precision, small discrepancies (e.g., summation order) accumulated into minor timing shifts (almost all ±1 dt; 9 of 16,000 neurons had any spike shifted by more than one step) while total spike counts matched; the Mbody STDP benchmark matched across CPU/GPU in both precisions; authors conclude cross-platform spike-by-spike identity cannot generally be expected and validation should use more global measures.
- **Relevance to target:** Defines the practical reproducibility boundary for our contribution: seeds + double precision + fixed setup can give bitwise spike-step identity across backends, but float32/parallel reduction order can shift spike times—precisely the quantity STDP integrates—so spike-level determinism must be tested, not assumed.
- **Limitation:** Benchmark networks differ from the 2,000-input feedforward STDP pattern task; "identical" means identical time-step bins (0.1 ms here), not continuous spike times; no multi-version/multi-CPU or seed-ensemble analysis.
- **Idea for our contribution:** Add a compact determinism check with fixed seeds: compare spike counts/whether all spike steps match across (a) repeated same-machine runs, (b) float32 vs float64, and optionally (c) CPU vs GPU backend; then show whether global pattern-learning metrics remain stable when individual spike steps shift.
- **Evidence type:** Negative / qualification (bitwise reproducibility is precision/order-dependent).

---

#### 10. NESTML: a generic modeling language and code generation tool for the simulation of spiking neural networks with advanced plasticity rules

- **Title:** NESTML: a generic modeling language and code generation tool for the simulation of spiking neural networks with advanced plasticity rules
- **Authors:** Charl Linssen; Pooja N. Babu; Jochen M. Eppler; Luca Koll; Bernhard Rumpe; Abigail Morrison
- **Year:** 2025
- **Venue:** *Frontiers in Neuroinformatics* 19:1544143
- **Identifier:** DOI [10.3389/fninf.2025.1544143](https://doi.org/10.3389/fninf.2025.1544143)
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.3389/fninf.2025.1544143` — Crossref matched (title 1.0, authors 6/6, year 2025); OpenAlex matched (title 1.0, authors 6/6, year 2025, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Models must be reusable across backends/hardware, STDP and advanced plasticity rules are notoriously tricky to implement correctly (spike-time and latency bookkeeping, especially distributed), and simulation workflows need reproducibility/standardization.
- **HOW:** Presents NESTML, a domain-specific language plus PyNESTML code generation for neuron/synapse models (including STDP and third-factor variants) targeting NEST C++ and SpiNNaker; separates model equations from how they are integrated (timestep, solver, RNG algorithm, threshold-crossing interpolation and integration sequence are treated as platform/code-generation properties) and includes a time-driven vs event-driven integration comparison (Fig. 4, `dt=1 ms`).
- **WHAT:** Shows a concrete counterexample where fixed-step rounding merges incoming spikes so the threshold is crossed and a postsynaptic spike is emitted in time-driven simulation, whereas event-driven processing lets intermediate decay prevent the spike; states the same NESTML model can yield different outcomes depending on platform/timestep; argues repeated runs in one simulator should be bitwise identical regardless of thread/node count, but different numerical solvers or platforms may alter results, especially in chaotic/unstable network dynamics; recommends recording implementation details (dt, solver, RNG algorithm, interpolation, integration sequence).
- **Relevance to target:** Recent (2025) confirmation that time-driven spike-rounding artefacts persist in modern code-generation simulators and that STDP correctness depends on event scheduling; also gives a crisp reporting standard and a "replicability within simulator vs across solvers/platforms" distinction for framing our contribution.
- **Limitation:** Tooling/methods paper for NESTML, not an experiment on the pattern-learning STDP task or Brian 2; bitwise-reproducibility claim is a stated requirement/position rather than a measured cross-platform benchmark.
- **Idea for our contribution:** Adopt their separation in our methods and config schema: explicitly record solver, `dt`, RNG seeding algorithm, threshold-crossing rule, event order, and integration sequence; include a tiny "time-driven vs event-driven spike-emission" micro-test (analogous to Fig. 4 and to the target's high-frequency failure) to expose the mechanism before the full learning sweep.
- **Evidence type:** Position + illustrative negative (Fig. 4).

---

### 3. Negative / contradiction evidence (consolidated)

- **Clock-driven 0.1 ms STDP is not equivalent to event-driven STDP** (Brette et al. 2007): with 1,000 plastic synapses over 1,000 s, 0.1 ms clock-driven simulation gave ~10% higher average firing rate and a different weight distribution than event-driven, converging only near 0.001 ms; the simulation strategy/precision could even change whether an individual synapse depressed or facilitated. This contradicts any assumption that "dt=0.1 ms is fine because success rate is >95%".
- **Even exact integration on a grid does not fix time-step effects** (Brette et al. 2007; Stimberg et al. 2019): Brian 2's `linear` method is exact for linear ODEs, yet its CUBA benchmark still aligns spikes to a 0.1 ms grid; and the target's `dt=0.1 ms` penalty persists with `linear`.
- **Hidden implementation dependencies and unstable divergence** (Pauli et al. 2018): a good-faith NEST reproduction of polychronization failed initially; results depended on background-noise realization, timestep, and analysis threshold; machine-precision deviations from different operation order grew to complete divergence; 100 seeds of the same bitwise-identical model split 87% high-gamma vs 13% low-gamma states; the original main results "generalize very poorly."
- **Simulator benchmarks conflate solver/default/dt/module choices** (Tikidji-Hamburyan et al. 2017 + 2018 corrigendum): scripts fixed `dt` but left different default solvers (exponential Euler, `linear`, RK4/5, Crank–Nicolson) unless explicitly set; the 2018 corrigendum corrected an inaccurate NEST HH benchmark module — a reminder to verify the benchmark implementation itself.
- **Bitwise reproducibility across backends holds only under conditions** (Stimberg et al. 2020): with fixed connections/initializations and double precision, CPU and GPU produced identical spike time steps; in single precision, order-of-summation discrepancies shifted a small number of spikes (mostly ±1 dt) despite identical spike counts; authors warn spike-by-spike identity across platforms cannot generally be expected.
- **Time-driven rounding can create spikes that event-driven processing does not** (Linssen et al. 2025, Fig. 4): at `dt=1 ms`, spikes rounded to the next step are processed simultaneously, cross threshold and emit a spike; event-driven processing with decay between spikes does not emit. The same NESTML model can therefore yield different outcomes across timestep/platform/solver choices.

---

### 4. Exact search queries (retrieval date 2026-12-17)

#### 4.1 Web search queries (executed)
1. `STDP time step sensitivity discrete time simulation spiking neural network numerical error`
2. `spiking neural network simulator reproducibility random number seed Brian2 NEST comparison numerical accuracy`
3. `"spike-timing-dependent plasticity" "time step" simulation error artefacts numerical`
4. `event-driven simulation spiking neurons STDP synapses exact algorithm paper`
5. `Hathway Goodman 2018 repeating spike patterns STDP Brian simulator`
6. `Brian2CUDA GPU simulation spiking neural networks paper 2024`
7. `comparison spiking neural network simulators reproducibility benchmark NEST Brian2 ANNarchy NEURON 2022 2023 2024`
8. `"Accuracy evaluation of numerical methods used in state-of-the-art simulators" Henker pdf findings Euler exact STDP`
9. `reproducibility random seed spiking neural network simulations simulator version 2023 2024 2025 paper`

#### 4.2 OpenAlex `works?search=` queries (api.openalex.org)
Successful before shared daily budget was exhausted:
1. `Accuracy evaluation of numerical methods used in state-of-the-art simulators for spiking neural networks`
2. `Brian 2, an intuitive and efficient neural simulator`
3. `Simulation of networks of spiking neurons: A review of tools and strategies`
4. `Exact subthreshold integration with continuous spike times in discrete-time neural network simulations`
5. `Exact digital simulation of time-invariant linear systems with applications to neuronal modeling`
6. `ANNarchy: a code generation approach to neural simulations on parallel hardware`
7. `GeNN: a code generation framework for accelerated brain simulations`
8. `Software for brain network simulations: a comparative study`
9. `Reproducibility in Computational Neuroscience Models and Simulations`
10. `Exact simulation of integrate-and-fire models with synaptic conductances`

Attempted after budget exhaustion (returned `daily_budget` error; discovery covered by other APIs/web search):
11. `Reproducing Polychronization: A Guide to Maximizing the Reproducibility of Spiking Network Models`
12. `Reproducible Neural Network Simulations: Statistical Methods for Model Validation on the Level of Network Activity Data`
13. `time step STDP simulation numerical error`
14. `spike-timing-dependent plasticity numerical accuracy simulator`
15. `event-driven simulation spiking neural network STDP`
16. `reproducibility random number generator neural network simulator`
17. `spiking neural network simulator benchmark comparison`
18. `Brian2CUDA GPU simulator`

#### 4.3 Crossref (api.crossref.org)
- `query.bibliographic=Reproducing Polychronization Guide Maximizing Reproducibility Spiking Network Models` (succeeded; returned Pauli et al. 2018 DOI 10.3389/fninf.2018.00046 and a second hit).
- Single-record verification `GET /works/10.7554/eLife.47314` (HTTP 200, status ok).
- Batch `query.bibliographic` title lookups for the 12 canonical titles (Accuracy evaluation…, Brian 2…, Simulation of networks…, Exact subthreshold integration…, Exact digital simulation…, ANNarchy…, GeNN…, Software for brain network simulations…, Reproducibility in Computational Neuroscience…, NEST (NEURAL Simulation Tool), Exact simulation of integrate-and-fire models with synaptic conductances, Reproducible Neural Network Simulations…) hit HTTP 429 rate limits; replaced by PubMed E-utilities + doi.org handle checks + OpenAlex/PMC.

#### 4.4 PubMed E-utilities (eutils.ncbi.nlm.nih.gov)
- Topical query: `("spike-timing-dependent plasticity"[Title/Abstract] OR STDP[Title/Abstract]) AND ("time step"[Title/Abstract] OR timestep[Title/Abstract] OR discretization[Title/Abstract] OR numerical[Title/Abstract] OR integration[Title/Abstract]) AND (simulat*[Title/Abstract] OR model*[Title/Abstract])` (102 hits; top relevant hits included Henker 2012 and Pauli 2018).
- DOI lookups (`<DOI>[DOI]`) and PMID abstract fetches for: 10.1007/s10827-011-0353-9 (PMID 21837455); 10.1162/neco.2007.19.1.47 (17134317); 10.1007/s10827-007-0038-6 (17629781); 10.1007/s004220050570 (10592015); 10.7554/eLife.47314 (31429824); 10.3389/fninf.2018.00046 (30123121); 10.3389/fninf.2017.00046 (28775687); 10.3389/fninf.2018.00022 (29743871); 10.1109/TBME.2016.2539602 (27046845); 10.1371/journal.pcbi.1000456 (19662159); 10.1038/srep18854 (26740369); 10.3389/fninf.2015.00019 (26283957); 10.1038/s41598-019-54957-7 (31941893); 10.3389/neuro.11.005.2008 (19115011); 10.1007/s10827-008-0131-5 (19151930); 10.1162/neco.2006.18.8.2004 (16771661); 10.1162/089976600300014953 (11032036); 10.3389/fninf.2018.00090 (30618696); 10.3389/fninf.2017.00076 (29403370); 10.3389/fninf.2025.1544143 (40535463).

#### 4.5 arXiv API
- `all:"STDP" AND (all:"time step" OR all:"event-driven" OR all:"reproducibility")` on `export.arxiv.org/api/query` — returned 0 entries (parsed feed had no entries); no arXiv source was selected for the final 10.

#### 4.6 Semantic Scholar Graph API
- `spike-timing-dependent plasticity simulation time step numerical error` — HTTP 429; not used.

#### 4.7 doi.org handle API verification
- All delivered DOIs checked via `https://doi.org/api/handles/<DOI>` (all `responseCode=1`, i.e., handle exists and resolves): 10.1007/s004220050570, 10.1007/s10827-007-0038-6, 10.1162/neco.2007.19.1.47, 10.1007/s10827-011-0353-9, 10.1109/TBME.2016.2539602, 10.3389/fninf.2017.00046, 10.3389/fninf.2018.00022, 10.3389/fninf.2018.00046, 10.7554/eLife.47314, 10.1038/s41598-019-54957-7, 10.3389/fninf.2025.1544143.
- Target DOIs also checked: 10.5281/zenodo.1327348 (resolves to Zenodo record 1327348) and 10.1371/journal.pone.0001377 (resolves to PLOS).
- Additional candidates checked via handles/PubMed/OpenAlex and not included in the final 10 (screened out for scope/space): 10.3389/fninf.2018.00090 (Gutzen et al. 2018, statistical validation of network activity), 10.3389/fninf.2017.00076 (Plesser 2018, reproducibility vs replicability terminology), 10.3389/fninf.2022.883700 (Alevi et al. 2022, Brian2CUDA), 10.1162/089976600300014953 (Mattia & Del Giudice 2000, event-driven simulation with plastic synapses), 10.1371/journal.pcbi.1000456 (Nordlie et al. 2009, reproducible model descriptions), 10.1007/s10827-008-0131-5 (Stewart & Bair 2009, Parker–Sochacki integration), 10.1162/neco.2006.18.8.2004 (Brette 2006, exact simulation of IF with conductances), 10.3389/neuro.11.005.2008 (Goodman & Brette 2008, Brian 1), 10.3389/fninf.2015.00019 (Vitay et al. 2015, ANNarchy), 10.1038/srep18854 (Yavuz et al. 2016, GeNN).

---

### 5. Verification status roll-up

| Source | Identifier | doi.org handle | PubMed / PMC | Other metadata check | Status |
|---|---|---|---|---|---|
| Rotter & Diesmann 1999 | 10.1007/s004220050570 | exists → Springer | PMID 10592015 | OpenAlex hit | **VERIFIED (2026-12-17)** (A5) |
| Brette et al. 2007 | 10.1007/s10827-007-0038-6 | exists → Springer | PMID 17629781; PMC2638500 | OpenAlex hit; full text read | **VERIFIED (2026-12-17)** (A5) |
| Morrison et al. 2007 | 10.1162/neco.2007.19.1.47 | exists → MIT Press | PMID 17134317 | OpenAlex hit | **VERIFIED (2026-12-17)** (A5) |
| Henker et al. 2012 | 10.1007/s10827-011-0353-9 | exists → Springer | PMID 21837455 | OpenAlex hit; Springer landing page (vol 32:309–326, online 2011-08-12) | **VERIFIED (2026-12-17)** (A5) |
| McDougal et al. 2016 | 10.1109/TBME.2016.2539602 | exists → IEEE Xplore | PMID 27046845; PMC5016202 | OpenAlex hit; full text read | **VERIFIED (2026-12-17)** (A5) |
| Tikidji-Hamburyan et al. 2017 | 10.3389/fninf.2017.00046 | exists → Frontiers | PMID 28775687; PMC5517781 | OpenAlex hit; full text read | **VERIFIED (2026-12-17)** (A5) |
| Tikidji-Hamburyan et al. 2018 corrigendum | 10.3389/fninf.2018.00022 | exists → Frontiers | PMID 29743871; PMC5938367 | full text read | **VERIFIED (2026-12-17)** (A5) |
| Pauli et al. 2018 | 10.3389/fninf.2018.00046 | exists → Frontiers | PMID 30123121; PMC6085985 | Crossref query hit; full text read | **VERIFIED (2026-12-17)** (A5) |
| Stimberg et al. 2019 | 10.7554/eLife.47314 | exists → eLife | PMID 31429824; PMC6786860 | Crossref single-record 200 OK; OpenAlex hit; full text read | **VERIFIED (2026-12-17)** (A5) |
| Stimberg et al. 2020 | 10.1038/s41598-019-54957-7 | exists → Nature | PMID 31941893; PMC6962409 | OpenAlex hit; full text read | **VERIFIED (2026-12-17)** (A5) |
| Linssen et al. 2025 | 10.3389/fninf.2025.1544143 | exists → Frontiers | PMID 40535463; PMC12174165 | full text read | **VERIFIED (2026-12-17)** (A5) |

Every delivered source is **VERIFIED (2026-12-17)** by the A5 gate; no identifier was invented or inferred (the Mattia & Del Giudice DOI initially mis-remembered was corrected to the Springer-reference/doi.org-verified `10.1162/089976600300014953` and then screened out of the final 10).

---

### 6. Synthesis: what this lane means for our contribution

1. **Separate two error sources at fixed `dt`:** ODE integration error (controlled by exact `linear` integration for the target's linear alpha-function SRM ODEs; Rotter & Diesmann 1999; Stimberg et al. 2019) vs spike/event-time quantization and event ordering (still present at `dt=0.1 ms`; Brette et al. 2007; Morrison et al. 2007; Henker et al. 2012; Linssen et al. 2025). A solver ablation at fixed `dt` plus a `dt` sweep is the minimal design that makes this distinction visible.
2. **Quantify the target's reported time-step effects systematically:** replicate and extend Hathway & Goodman's single-axis dt check (`1e-3` to `1e-6 s`) across success rate, pattern-finding time/discharges, output firing rate, and final weight distributions; include the high pattern-frequency (0.5) condition and the same-step `dt=0` LTP/LTD-bias diagnostic (Brette et al. 2007's Fig. 5 metrics map almost one-to-one onto the target).
3. **Add an off-grid/interpolated reference at `dt=0.1 ms`:** Morrison et al. (2007) and Linssen et al. (2025, Fig. 4) suggest that threshold-crossing interpolation or continuous-time spike handling can recover much of the event-driven behavior without `dt=0.001 ms` cost; even a simple diagnostic version would strengthen the contribution beyond a pure replication.
4. **Treat seeds as experimental replicates:** per Pauli et al. (2018) and McDougal et al. (2016), report seed-ensemble distributions (not one run) for each condition, with recorded integer seeds, pinned Brian 2/Python/compiler versions, hardware, and exact solver/scheduling/RNG details.
5. **Test the reproducibility boundary explicitly:** same-machine rerun bitwise check; float32 vs float64 (and optionally CPU vs GPU backend) spike-step comparison inspired by Stimberg et al. (2020); report global pattern metrics alongside any individual spike-step mismatches.
6. **If adding a second simulator or backend, control the confounds:** Tikidji-Hamburyan et al. (2017 + 2018 corrigendum) show that fixed `dt` alone is insufficient when default solvers or implementation modules differ; pin solver/precision/event order for each tool and verify a small deterministic benchmark before comparing learning outcomes.

---

## Lane 7 — Replication science and open publishing

**Retrieved:** 2026-12-17
**Scope:** ReScience C guidelines and editorial norms; replication/reproducibility reporting standards; computational reproducibility in neuroscience; provenance, containerisation and Zenodo archival; open-source contribution norms for replications.
**Delivered:** 10 sources, all verified; 2 negative/contradictory empirical results included.

### Synthesis: How ReScience C handles replications vs "new extensions"

- **No standalone extension/new-research article type.** The official Write page requires replication/reproduction of someone else's published work and rejects replications of one's own or close collaborators' research. The newer ReadTheDocs author guidelines list three submission types — **Replication**, **Reproduction report**, **Letter** — plus **Editorial** for board members only. There is no "extension" or "new method" track. Extensions can only enter as (a) deliberate variations within a replication (the FAQ defines replication as repeating a protocol while varying technical details believed not to matter), (b) "obstacles encountered" documented alongside replicated results, or (c) partial replications labelled `[~Re]` in practice — the archive uses `[~Re]`/`[$\sim$Re]` for 3 entries, though the FAQ does not define this prefix. Genuinely new analyses (e.g. new experiments beyond the original claims) would be outside scope or need to be clearly separated and sent elsewhere. *(High confidence: Write, FAQ, ReadTheDocs guidelines all fetched directly; archive parsed directly.)*
- **Replication ≠ reproduction in ReScience C.** Reproduction = same computation on same data, checked for numerical closeness (software-test level); replication = same protocol with varied technical details (e.g. different software, initial conditions). Replication is most informative after reproducibility is established. *(High confidence: FAQ.)*
- **Review and acceptance.** Official Write page: editor screening (can reject if already replicated) → two reviewers test code in continuous public GitHub interaction → accepted only if both reviewers run code and obtain advertised results; if either cannot reproduce before deadline, rejected with invitation to resubmit improved version. Negative/failed replications are accepted, but require scrutiny, attempted contact with original authors, and a community challenge for errors in the reimplementer's code; if none found, the original is declared non-replicable. Code must be original, on a public repo, open-source licensed (Debian Free Software Guidelines), with no proprietary dependencies (MATLAB rejected; Octave/free alternatives accepted); after acceptance code is archived on Zenodo for a DOI; articles are CC-BY, platinum open access; no fees. *(High confidence: Write + FAQ; older workflow text still live.)*
- **Current-process discrepancy (practical blocker to check).** The live `rescience.github.io/write` page still says submit via GitHub issue and two reviewers; the live ReadTheDocs docs describe Markdown+YAML article, a submission form at `resciencec.theoj.org/papers/new`, a pre-review issue in `ReScience/ReScienceC-reviews`, and one reviewer for reproduction reports (two otherwise). On 2026-12-17 `resciencec.theoj.org` did not resolve from this environment and the docs still contain draft comments (e.g. "BG: Do I understand correctly..."), while 2026 archive entries link to OpenReview/GitHub issue reviews. **Confirm the current submission route with the editors before formatting work.** *(High confidence on observed discrepancy; resolution not confirmed in this pass.)*
- **Archive snapshot (parsed from https://rescience.github.io/read/ on 2026-12-17).** Volumes 1–11 (2015–2026). Rendered BibTeX blocks: 197 `Replication`, 18 `Reproduction`, 7 `Editorial`, 1 `Letter`; prefixes: 191 `[Re]`, 13 `[Rp]`, 6 `[¬Re]`, 2 `[¬Rp]`, 3 partial (`[~Re]`/`[$\sim$Re]`). Computational-neuroscience replications are an active, recurring category (e.g. Reynes & Aussel 2025 in Vol 10 on thalamocortical slow-wave oscillations; Vol 11 2026 has machine-learning and computer-graphics replications). *(High confidence for counts; one HTML listing was not captured by the type regex, so treat counts as ±1.)*

### Sources

#### 1. ReScience C — "Overview of the submission process" (Write page)

- **Title / Authors / Year / Venue-URL:** *Overview of the submission process*; ReScience C Editorial Board; 2026 (live page, accessed 2026-12-17); ReScience C journal website, https://rescience.github.io/write/
- **Identifier:** URL https://rescience.github.io/write/ (no DOI on page; journal ISSN 2430-3658)
- **Verification:** **VERIFIED (2026-12-17)** — URL `https://rescience.github.io/write/` verified HTTP 200 on 2026-12-17 (page title "ReScience C"; content includes: rescience, submission). Retraction check: n/a (non-DOI web source; not indexed by the OpenAlex retraction flag).
- **WHY:** Primary author-facing statement of ReScience C scope, acceptance criteria and submission workflow — the most plausible venue for our Hathway & Goodman / Masquelier replication.
- **HOW:** Public code + public data (Zenodo) + article using LaTeX template and mandatory metadata; editor screens then assigns two reviewers who run the code and test results in continuous GitHub discussion; acceptance requires both reviewers to reproduce advertised results; after acceptance authors complete metadata and upload code to Zenodo for a DOI; CC-BY.
- **WHAT:** Criteria are rigorous methodology, original source code, and substantial evidence for replication **or** explanation why original results cannot be replicated; self/close-collaborator replication barred; negative results accepted with documentation and attempted author contact; article should focus on replicated results and obstacles and be self-contained (readable without the paywalled original).
- **Relevance:** Gives the exact editorial bar our Python port, reproducibility report and negative/partial results must meet; also explains why a reviewer-runnable build and clear obstacle log matter more than novelty.
- **Limitation:** Page retains older GitHub-issue workflow; newer ReadTheDocs guidelines differ (article types, form-based submission, one reviewer for reproduction reports) and the new submission host did not resolve on 2026-12-17 — verify route with editors.
- **Concrete idea:** Format the submission around two sections — "replicated results" (original pattern-frequency/STDP figures) and "obstacles encountered" (fixed-dt vs event-driven gap, Windows/Python 3.12 port, hyperpolarisation necessity) — with a one-command `reproduce_all` script and pinned environment for reviewers.

#### 2. ReScience C — "Frequently Asked Questions" (FAQ)

- **Title / Authors / Year / Venue-URL:** *Frequently Asked Questions*; ReScience C Editorial Board; 2026 (live page, accessed 2026-12-17); https://rescience.github.io/faq/
- **Identifier:** URL https://rescience.github.io/faq/ (no DOI; journal ISSN 2430-3658)
- **Verification:** **VERIFIED (2026-12-17)** — URL `https://rescience.github.io/faq/` verified HTTP 200 on 2026-12-17 (page title "ReScience C"; content includes: rescience, faq). Retraction check: n/a (non-DOI web source; not indexed by the OpenAlex retraction flag).
- **WHY:** Defines ReScience C's replication/reproduction terminology, title prefixes, negative-result procedure and open-source contribution norms — needed to position our paper correctly.
- **HOW:** Distinguishes reproduction (same data/computation, numerical closeness) from replication (same protocol, varied technical details such as software/initial conditions); defines `Re`, `Rp`, `¬Re`, `¬Rp`; details failure handling: extra scrutiny, contact original authors, community challenge via issue tracker, then declaration of non-replicability if no implementation errors found; no self-replication; students encouraged.
- **WHAT:** Open-source licence mandatory (Debian Free Software Guidelines); proprietary tools such as MATLAB prohibited; code/data archived at Zenodo under open licences; platinum OA with no fees; Python preferred but mainstream languages acceptable; already-replicated work unlikely to be considered again.
- **Relevance:** Our clean-room port, partial/failed cases (e.g. pattern-frequency 0.5 failure) and variable-detail experiments map directly onto its reproduction-vs-replication and `¬Re`/`~Re` framing; it also forbids self-replication and closed dependencies.
- **Limitation:** Static page; does not define the `[~Re]` partial prefix used in the archive, does not specify extension policy explicitly, and does not give practical reporting templates.
- **Concrete idea:** Pre-classify every experiment as **reproduction** (same equations/data/dt, test exact numerical match), **replication** (vary dt, EPSP kernel, precision, seed, integration method, simulator) or **extension** (new question; keep out of replication claims), and contact original authors before any `[¬Re]` claim.

#### 3. National Academies of Sciences, Engineering, and Medicine — *Reproducibility and Replicability in Science*

- **Title / Authors / Year / Venue-URL:** *Reproducibility and Replicability in Science*; National Academies of Sciences, Engineering, and Medicine (Committee on Reproducibility and Replicability in Science); 2019; National Academies Press, Washington, DC; https://doi.org/10.17226/25303 (catalog: https://nap.nationalacademies.org/catalog/25303/reproducibility-and-replicability-in-science)
- **Identifier:** DOI `10.17226/25303` — https://doi.org/10.17226/25303
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.17226/25303` — Crossref matched (title 1.0, authors 1/1, year 2019); OpenAlex matched (title 1.0, authors 1/1, year 2019, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Authoritative cross-disciplinary consensus definitions separating computational reproducibility, replicability and generalizability, and the evidence/needs behind them.
- **HOW:** Defines reproducibility as obtaining consistent results with the same input data, computational steps, methods, code and analysis conditions (= computational reproducibility); replicability as consistent results across studies each collecting its own data; generalizability as extending to other contexts/populations; reviews challenges and recommends actions for researchers, institutions, journals and funders.
- **WHAT:** Reproducibility should generally be expected when digital artifacts are transparently reported and shared, whereas even rigorous studies may fail to replicate; computational reproducibility requires capturing data, code, parameters, computational environment and workflow; standards for "success" are not universal and the evidence base on non-reproducibility is incomplete; failure to replicate can aid discovery.
- **Relevance:** Gives our contribution defensible vocabulary: exact numerical reproduction of original code/equations on the same inputs versus replication across changed conditions (dt, kernel, seed, simulator), avoiding conflating either with scientific validity.
- **Limitation:** Broad science-policy report; not neuroscience-specific and gives no concrete code/checklist mechanics.
- **Concrete idea:** Add a five-artifact table to the repo/README — input data/seeds, code, parameters, computational environment (OS/Python/NumPy/SciPy/BLAS), and workflow — and classify E1–E3 as reproducibility, replication or generalisation tests using NASEM definitions.

#### 4. Nosek et al. — "Promoting an open research culture" (TOP Guidelines)

- **Title / Authors / Year / Venue-URL:** *Promoting an open research culture*; Nosek, B. A., Alter, G., Banks, G. C., et al. (TOP Guidelines Committee); 2015; *Science* 348(6242):1422–1425; https://doi.org/10.1126/science.aab2374
- **Identifier:** DOI `10.1126/science.aab2374` — https://doi.org/10.1126/science.aab2374 (PMC4550299; PMID 26113702)
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1126/science.aab2374` — Crossref matched (title 1.0, authors 3/3, year 2015); OpenAlex matched (title 1.0, authors 3/3, year 2015, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Introduces the Transparency and Openness Promotion (TOP) guidelines, the most widely used modular reporting/transparency standards for journals and a practical self-audit checklist.
- **HOW:** Eight standards — citation; data transparency; analytic methods (code) transparency; research materials transparency; design and analysis transparency; preregistration of studies; preregistration of analysis plans; replication — each with levels 0–3, from disclosure through trusted-repository deposit to independent verification; explicitly values replication and Level-3 independent reproduction.
- **WHAT:** Argues journal author guidelines can align incentives with openness; TOP 2025 (COS page, checked separately) reorganises into 7 research practices, 2 verification practices (results transparency; computational reproducibility) and 4 verification study types (replication, Registered Report, multiverse, many analysts).
- **Relevance:** Provides concrete reporting items we can claim: cited/code/data availability, design and analysis transparency, pre-registration of E1–E3, and a verification-level statement about who can rerun our code.
- **Limitation:** Written for journal policy in social/behavioural science; levels are recommendations not enforcement, and the 2025 TOP version differs from the 2015 paper (cite version explicitly).
- **Concrete idea:** Include a TOP-aligned transparency matrix in the README mapping each artifact (original equations, Python port, seeds, dt/integration configs, figures) to its disclosure level, repository URL and DOI.

#### 5. Chambers & Tzavella — "The past, present and future of Registered Reports"

- **Title / Authors / Year / Venue-URL:** *The past, present and future of Registered Reports*; Christopher D. Chambers & Loukia Tzavella; 2022 (online 15 Nov 2021); *Nature Human Behaviour* 6(1):29–42; https://doi.org/10.1038/s41562-021-01193-7
- **Identifier:** DOI `10.1038/s41562-021-01193-7` — https://doi.org/10.1038/s41562-021-01193-7
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1038/s41562-021-01193-7` — Crossref matched (title 1.0, authors 2/2, year 2021); OpenAlex matched (title 1.0, authors 2/2, year 2021, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Most authoritative review of Registered Reports (RRs), their two-stage pre-acceptance model, cross-disciplinary spread and limits — the reference behind the "RR: it's not only for psychology" point.
- **HOW:** Reviews RR history, logic (methods peer reviewed and pre-accepted before research; publication decision based on question/theory/method rather than results), early evidence that RRs work as intended, practical guidance for authors/reviewers/editors, and policy adaptations needed.
- **WHAT:** RRs promote reproducibility, transparency and self-correction across disciplines but are explicitly **not a universal solution** for irreproducibility; exact phrase "RR: it's not only for psychology" was not found verbatim — use this review (plus the observed expansion of RRs into neuroscience/other fields) rather than a quoted title.
- **Relevance:** Informs whether to pre-register E1–E3 and possibly submit a Stage-1 RR; crucial for separating confirmatory hypotheses from exploratory porting discoveries.
- **Limitation:** Full text paywalled (abstract/references verified); RR format fits hypothesis-driven confirmatory studies better than exploratory software porting/benchmarking; not a computational-replication venue.
- **Concrete idea:** Write a Stage-1-style protocol for E1–E3 (hypotheses, exact knobs, conditions, seeds/reps, success and falsification criteria) before running experiments; if an RR venue is unsuitable for porting work, deposit the same protocol as an OSF preregistration.

#### 6. Nosek et al. — "The preregistration revolution"

- **Title / Authors / Year / Venue-URL:** *The preregistration revolution*; Brian A. Nosek, Charles R. Ebersole, Alexander C. DeHaven & David T. Mellor; 2018; *Proceedings of the National Academy of Sciences* 115(11):2600–2606; https://doi.org/10.1073/pnas.1708274114
- **Identifier:** DOI `10.1073/pnas.1708274114` — https://doi.org/10.1073/pnas.1708274114 (PMC5856500; PMID 29531091)
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1073/pnas.1708274114` — Crossref matched (title 1.0, authors 4/4, year 2018); OpenAlex matched (title 1.0, authors 4/4, year 2018, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Defines the confirmatory/exploratory (prediction/postdiction) distinction and the rationale for preregistration services across disciplines; underlies the pre-registered experiment table in Task A7.
- **HOW:** Argues human hindsight/confirmation biases blur hypothesis generation with hypothesis testing; preregistration commits research questions and analysis plans before outcomes are observed; practical strategies exist even for pre-existing data; notes replication as a confirmatory route when data acquisition is cheap (directly analogous to simulation re-runs).
- **WHAT:** Preregistration makes predictions falsifiable and separates predicted results from postdictions; it is a process, not a guarantee of quality — a published comment (Ledgerwood 2018, DOI 10.1073/pnas.1812592115) stresses distinguishing predictions from analysis plans.
- **Relevance:** Justifies pre-registering E1–E3 with exact configs/seeds and treating all discoveries made while porting/debugging the original model as exploratory rather than confirmatory.
- **Limitation:** Oriented to psychology/social science analytic plans; says little about computational environment pinning or code provenance; preregistration can be gamed if analysis plans are vague.
- **Concrete idea:** Deposit an OSF preregistration for E1–E3 containing exact parameter values, seed lists, stopping rules, success/falsification thresholds and planned figures; label any post-port analyses as exploratory in the paper and repo.

#### 7. Boettiger — "An introduction to Docker for reproducible research"

- **Title / Authors / Year / Venue-URL:** *An introduction to Docker for reproducible research*; Carl Boettiger; 2015; *ACM SIGOPS Operating Systems Review* 49(1):71–79 (special issue on Repeatability and Sharing of Experimental Artifacts); preprint arXiv:1410.0846, https://arxiv.org/abs/1410.0846
- **Identifier:** DOI `10.1145/2723872.2723882` — https://doi.org/10.1145/2723872.2723882; arXiv DOI `10.48550/arXiv.1410.0846`, arXiv:1410.0846
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1145/2723872.2723882` — Crossref matched (title 1.0, authors 1/1, year 2015); OpenAlex matched (title 1.0, authors 1/1, year 2015, is_retracted=false); doi.org handle responseCode=1; alt DOI `10.48550/arXiv.1410.0846` resolved (DataCite+OpenAlex: title "An introduction to Docker for reproducible research", 2015, doi.org handle responseCode=1, is_retracted=false); arXiv:1410.0846 matched via arXiv API (title "An introduction to Docker for reproducible research, with examples from the R environment", submitted 2014-10-02, authors 1/1). Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Foundational account of why computational environments break reproducibility and how OS-level containerisation captures dependencies, versions and reusable provenance.
- **HOW:** Reviews common failure reasons (dependency hell, changing software/hardware environments), limitations of VMs/workflow systems, and Docker's combination of LXC OS virtualisation, portable deployment, component reuse, sharing, archiving, versioning and DevOps-style scripted environments; illustrates with R examples.
- **WHAT:** Containers package code + environment so others can execute and extend work; Dockerfiles and image hashes make environments inspectable/reusable; notes the primary barrier is cultural reluctance to publish code, and images alone do not solve data/archival/DOI needs.
- **Relevance:** Our contribution is sensitive to Python/NumPy/SciPy versions, OS/Windows vs Linux, float precision and simulation loop order; container/lockfile provenance is how we make the port and E1–E3 rerunnable.
- **Limitation:** 2015 pre-modern reproducibility stack; container images can be large and mutable unless pinned by digest/archived; does not address Zenodo DOIs or data versioning.
- **Concrete idea:** Ship a reproducible environment bundle: pinned `requirements.txt`/lockfile + `environment.yml` + optional `Dockerfile`, recording OS, CPU, Python/NumPy/SciPy/Brian/NEST versions, BLAS/thread settings and float precision, and use it to run a container-vs-host sensitivity check.

#### 8. Smith, Katz, Niemeyer & FORCE11 Software Citation Working Group — "Software citation principles"

- **Title / Authors / Year / Venue-URL:** *Software citation principles*; Arfon M. Smith, Daniel S. Katz, Kyle E. Niemeyer & FORCE11 Software Citation Working Group; 2016; *PeerJ Computer Science* 2:e86; https://doi.org/10.7717/peerj-cs.86
- **Identifier:** DOI `10.7717/peerj-cs.86` — https://doi.org/10.7717/peerj-cs.86
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.7717/peerj-cs.86` — Crossref matched (title 1.0, authors 3/3, year 2016); OpenAlex matched (title 1.0, authors 3/3, year 2016, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Establishes community norms for citing, versioning and archiving software as a first-class research output with persistent identifiers.
- **HOW:** Six principles — Importance, Credit and attribution, Unique identification, Persistence, Accessibility, Specificity; recommends DOIs for specific software versions (e.g. Zenodo/figshare release archive), with repository URL + commit hash as fallback; encourages `CITATION` metadata and provenance links.
- **WHAT:** Software deserves the same citation/credit basis as papers/data; unique persistent identifiers must outlive repositories; version-specific citations are needed for reproducibility; repo URLs/commit hashes alone are not permanent; notes containers/VMs should be cited via source code where possible.
- **Relevance:** Tells us how to archive and cite our clean-room implementation and original author code/simulator versions so reviewers and readers can resolve exact artifacts; aligns with ReScience metadata `code.doi`/`data.doi`/`swh`.
- **Limitation:** Principles, not an implementation spec; predates current Zenodo–GitHub automation and Software Heritage practices; does not ensure semantic/numerical reproducibility.
- **Concrete idea:** Mint Zenodo DOIs for tagged releases (port v1.0, E1–E3 outputs), add `CITATION.cff`/CITATION metadata and cite both original papers and exact original software versions; record DOIs and Software Heritage identifiers in ReScience metadata and README.

#### 9. Manninen et al. — "Challenges in Reproducibility, Replicability, and Comparability of Computational Models and Tools for Neuronal and Glial Networks, Cells, and Subcellular Structures"

- **Title / Authors / Year / Venue-URL:** *Challenges in Reproducibility, Replicability, and Comparability of Computational Models and Tools for Neuronal and Glial Networks, Cells, and Subcellular Structures*; Tiina Manninen, Jugoslava Aćimović, Riikka Havela, Heidi Teppola & Marja-Leena Linne; 2018; *Frontiers in Neuroinformatics* 12:20; https://doi.org/10.3389/fninf.2018.00020
- **Identifier:** DOI `10.3389/fninf.2018.00020` — https://doi.org/10.3389/fninf.2018.00020 (PMCID PMC5938413; PMID 29765315)
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.3389/fninf.2018.00020` — Crossref matched (title 1.0, authors 5/5, year 2018); OpenAlex matched (title 1.0, authors 5/5, year 2018, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Rare empirical audit of reproducibility, replicability and cross-tool comparability in computational neuroscience, including spiking-network studies related to the Masquelier line.
- **HOW:** Classified models by how parameters were reported (all text, tabular, or public code); attempted reproduction by reimplementing from publications and replication by rerunning public implementations in tools such as Brian, NEST, NEURON and PyNN.
- **WHAT (negative/nuanced findings):** Over 60% of replicated results were recovered, but the **main obstacle was incompatibility of simulation-tool versions**; among three public-code replications, Masquelier & Deco (2013) replicated Figure 4 and Figure 5 for τ_a = 1.6 s but **failed** for τ_a = 1.2 s under newer Python/Brian, and Mäki-Marttunen et al. (2013) ran in NEST 2.2.1 but produced **no bursting dynamics** in NEST 2.8.0; surprisingly, models described only in text reproduced on average better than others (likely simpler), and some original equations/parameters contained errors.
- **Relevance:** Directly supports our tool-version matrix, cross-simulator route and caution about qualitative changes; it also flags small-sample limits and shows that "code available" does not guarantee replicability.
- **Limitation:** Small, heterogeneous sample (only 3 replication tests and 4 text-only models; glial/astrocyte-heavy), subjective difficulty scores, not STDP pattern learning, and conclusions limited by category size (authors' own caveat).
- **Concrete idea:** Run and report a tool-version/precision matrix for our STDP replication (e.g. NumPy/SciPy versions, float32 vs float64, fixed-dt vs event-driven, optionally NEST/Brian if available) and treat any version-dependent failure as a first-class result, mirroring Manninen's failed replications.

#### 10. Blanco et al. — "Non-replicability circumstances in a neural network model with Hodgkin-Huxley-type neurons"

- **Title / Authors / Year / Venue-URL:** *Non-replicability circumstances in a neural network model with Hodgkin-Huxley-type neurons*; Wilfredo Blanco, Paulo H. Lopes, Anderson Abner de S. Souza & Michael Mascagni; 2020; *Journal of Computational Neuroscience* 48(3):357–363; https://doi.org/10.1007/s10827-020-00748-3
- **Identifier:** DOI `10.1007/s10827-020-00748-3` — https://doi.org/10.1007/s10827-020-00748-3 (PMID 32519227)
- **Verification:** **VERIFIED (2026-12-17)** — DOI `10.1007/s10827-020-00748-3` — Crossref matched (title 1.0, authors 4/4, year 2020); OpenAlex matched (title 1.0, authors 4/4, year 2020, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **WHY:** Explicit **negative result**: authors could not replicate their own previously published neural-network results and traced failure to floating-point arithmetic in standard ODE simulation code.
- **HOW:** Re-used previously published code to investigate network activity, attempted to replicate original results, then debugged the computation and identified several floating-point arithmetic mechanisms causing divergence, with additional manifestations elsewhere in the model.
- **WHAT (negative/contradictory evidence):** A standard Hodgkin-Huxley-type ODE network — the kind common in computational neuroscience — can produce qualitatively different outcomes under different floating-point circumstances; authors warn against drawing conclusions when qualitative results can be substantially modified by non-reproducible numerical conditions.
- **Relevance:** Strongest warrant for our determinism/seeding/precision and fixed-dt-vs-event-driven experiments: STDP pattern learning sits on ODE/update numerics where summation order, precision and dt can flip qualitative outcomes, so these knobs must be pre-specified and stress-tested.
- **Limitation:** Short paper, no STDP or repeating-pattern task; specific model/implementation not generalised experimentally; no formal reporting standard proposed.
- **Concrete idea:** Pre-register a numerical-sensitivity stress test (float32 vs float64, update/summation order, fixed-dt vs event-driven solver, repeated seeded runs) on the STDP repeating-pattern task and report whether qualitative findings survive; a failure to replicate is publishable as a ReScience `[¬Re]`/negative result.

### Negative / contradictory evidence (explicit)

1. **Blanco et al. 2020 (Source 10):** failure to replicate own prior ODE neural-network results due to floating-point arithmetic; qualitative outcomes can change under non-reproducible numerical circumstances.
2. **Manninen et al. 2018 (Source 9):** tool-version incompatibility was the main replication obstacle; Masquelier & Deco (2013) τ_a = 1.2 s result and Mäki-Marttunen et al. (2013) bursting in NEST failed under version changes; text-only models reproduced better than code-available ones (contradicting the assumption that shared code guarantees reproducibility).
3. **Normative implication:** ReScience C explicitly accepts negative results (`[¬Re]`, `[¬Rp]` present in archive) but adds a higher evidentiary bar (author contact + community challenge before declaring non-replicability); TOP and NASEM both stress that replication failure can be informative and must be reported transparently.

### Search log (2026-12-17)

**Web search queries executed:**
- `"it's not only for psychology" registered reports`
- `computational neuroscience reproducibility replication study code models failure rate`
- `provenance containerization Zenodo archival reproducible computational neuroscience`
- `"Registered Reports" "not only for psychology" OR "not just for psychology"`
- `"Replication Recipe" Brandt 2014 convincing replication DOI`
- `Registered Reports "not only" psychology replication neuroscience 2016 2017 2018 article`
- `NASEM 2019 "Reproducibility and Replicability in Science" key findings definitions computational reproducibility`
- `Boettiger "An introduction to Docker for reproducible research" abstract ACM SIGOPS Operating Systems Review 2015`
- `"An introduction to Docker for reproducible research" arXiv`
- `Nosek Ebersole DeHaven Mellor 2018 "The preregistration revolution" PNAS abstract confirmatory exploratory`
- `ReScience C journal article types replication reproduction extension new research submission criteria`

**Key URLs directly fetched / checked:**
- ReScience C: `https://rescience.github.io/write/`, `/read/`, `/faq/`, `/news/`
- ReScience C template/metadata: `https://github.com/rescience/template`, `https://raw.githubusercontent.com/rescience/template/master/README.md`, `https://raw.githubusercontent.com/rescience/template/master/metadata.yaml`
- ReScience C docs: `https://resciencec.readthedocs.io/en/latest/submitting.html`, `https://resciencec.readthedocs.io/en/latest/index.html`
- ReScience C migration: `https://resciencec.theoj.org/` (DNS failure), `https://api.github.com/repos/ReScience/ReScienceC-reviews/issues/1`, `https://api.github.com/repos/rescience-c/submissions/issues?state=all&per_page=5`
- Metadata APIs: `https://api.crossref.org/works/<DOI>` for all 8 DOI-bearing sources; `https://api.openalex.org/works/https://doi.org/<DOI>` for selected DOIs; `https://www.ncbi.nlm.nih.gov/pmc/utils/idconv/v1.0/?ids=10.1073/pnas.1708274114&format=json`
- Full text/abstracts: `https://pmc.ncbi.nlm.nih.gov/articles/PMC4550299/`; `https://pmc.ncbi.nlm.nih.gov/articles/PMC5938413/`; `https://peerj.com/articles/cs-86/`; `https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003285`; `https://www.frontiersin.org/journals/neuroinformatics/articles/10.3389/fninf.2018.00020/full`; `https://www.nature.com/articles/s41562-021-01193-7`; `https://arxiv.org/abs/1410.0846`; `https://www.cos.io/initiatives/top-guidelines`; `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=32519227&retmode=text&rettype=abstract`
- Blocked/unavailable but supplemented: `https://nap.nationalacademies.org/catalog/25303/...` and `https://www.nationalacademies.org/read/25303/chapter/1` (Akamai); `https://dl.acm.org/doi/10.1145/2723872.2723882` (fetch blocked; abstract obtained via indexed ACM search excerpt + arXiv); `https://help.zenodo.org/docs/github/describe-software/` (fetch failed; Zenodo requirements verified instead via ReScience Write/FAQ and Smith et al. 2016)
- Retrieved via indexed search excerpts (direct page blocked): NASEM chapter text, PNAS/PMC5856500 preregistration text, PubMed 32519227 abstract also confirmed by E-utilities.

**Screened but not included (cap of 10):**
- Brandt et al. 2014, "The Replication Recipe: What makes for a convincing replication?", *JESP* 50:217–224, DOI 10.1016/j.jesp.2013.10.005 (verified Crossref) — useful 36-question replication reporting checklist, but psychology-experiment oriented and pre-2015 window start.
- Sandve et al. 2013, "Ten Simple Rules for Reproducible Computational Research", *PLoS Comput Biol* 9(10):e1003285, DOI 10.1371/journal.pcbi.1003285 (verified Crossref + full text) — strong rules on seeds/provenance/public scripts, but 2013 (outside 2015–2026 window); its seed/provenance points are reflected in Sources 3, 6 and 7.
- Chambers 2017, "Registered reports at the European Journal of Neuroscience: consolidating and extending peer-reviewed study pre-registration", *EJN* 45(5):627–628, DOI 10.1111/ejn.13519 (found via search, Crossref call rate-limited) — direct evidence of RR expansion into systems/molecular/clinical neuroscience; excluded for length/cap.
- Lopes et al. 2022, "Mitigating Computer Limitations in Replicating Numerical Simulations of a Neural Network Model With Hodgkin-Huxley-Type Neurons", *Front Neuroinform* 16, DOI 10.3389/fninf.2022.874234 (found via Crossref search) — follow-up to Blanco 2020 on precision mitigations; excluded for cap.
- Chambers & Tzavella exact phrase search: no paper titled "RR: it's not only for psychology" was found; the phrase appears to be a paraphrase of the cross-disciplinary RR literature, so Source 5 is used instead.

---

## Lane 8 — Novelty audit: STDP repeating-pattern replication (Masquelier et al. 2008 / Hathway & Goodman 2018)

- **Audit date:** 2026-12-17
- **Lane:** literature-swarm lane 8 (novelty audit)
- **Question:** What already exists around replicating Masquelier, Guyonneau & Thorpe (2008) PLoS ONE `10.1371/journal.pone.0001377` and its Brian 2 replication Hathway & Goodman (2018) ReScience C `10.5281/zenodo.1327348`? Which candidate contribution routes are new vs. already occupied?
- **Method:** OpenAlex API, Semantic Scholar Graph API, GitHub REST API (repo search, contents, commit history, issue/PR comments), arXiv API, raw README/paper sources, grep.app code search, web search, Neurostars and Brian Discourse search endpoints. No paywalled full texts were read except open PDFs/HTML/Markdown.
- **Verification legend (A5 gate, 2026-12-17):** **VERIFIED (2026-12-17)** = identifier(s) independently resolved and title/authors/year matched by the A5 verification pass (Crossref / OpenAlex / DataCite / doi.org handle / arXiv API / GitHub API / direct page fetch); **Deduplicated** = same work as an earlier canonical entry, merged there; **audit-only (no source)** = negative search result with no bibliographic identifier. No pending source entry remains.

---

### 1. Citation landscape (Tasks 1–2)

#### 1.1 Masquelier, Guyonneau & Thorpe (2008) — `10.1371/journal.pone.0001377` [VERIFIED (2026-12-17) — duplicate of Lane 2 L2-01]
- **A5 verification:** **VERIFIED (2026-12-17)** — Crossref matched (title 1.0, authors 3/3, year 2008); OpenAlex matched (title 1.0, authors 3/3, year 2008, is_retracted=false); doi.org handle responseCode=1. **Deduplicated:** canonical extraction is Lane 2 L2-01; this citation-landscape summary is retained for the OpenAlex/Semantic Scholar counts only. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- OpenAlex: `W2014059210`, **`cited_by_count = 381`**; the `filter=cites:W2014059210` query returns `meta.count = 370` works (50 top-cited retrieved). URL: `https://api.openalex.org/works/https://doi.org/10.1371/journal.pone.0001377`.
- Semantic Scholar: paperId `3724cdcd0b506384c5e8841acabad1b6ef9ec107`, **`citationCount = 331`**, `influentialCitationCount = 24`, `referenceCount = 53`.
- Top-cited citing works (OpenAlex, by citation count) are reviews / adjacent fields, not replications: "Coding and use of tactile signals from the fingertips..." (Nat Rev Neurosci 2009, 2479), "Deep learning in spiking neural networks" (Neural Networks 2018, 1890), "Neuromorphic computing using non-volatile memory" (2016, 1437), "Brian 2, an intuitive and efficient neural simulator" (eLife 2019, 927), "2022 roadmap on neuromorphic computing and engineering" (2022, 866), "Competitive STDP-Based Spike Pattern Learning" (Neural Comput 2009, 392).
- **Nearest citing works found by targeted search** (i.e. works that actually reuse or extend the pattern-detection model, not just cite it):
  - Hathway & Goodman (2018) — direct Brian 2 replication (cites Masq2008 in its reference list; item P2).
  - Gautam & Kohno (2021), Front Neurosci `10.3389/fnins.2021.741116` — reuses the Masquelier 2008 pattern benchmark (P9).
  - Masquelier-lab follow-ups: Masquelier 2009, 2017; Masquelier & Kheradpisheh 2018 (P12–P13).
  - Kotajima, Furuichi & Kohno (2026), Front Comput Neurosci `10.3389/fncom.2026.1777273` — dopamine-modulated STDP on the Masquelier 2008 single-neuron model (P10).
  - Danesh & Valizadeh (2026), arXiv:2612.04176 and arXiv:2612.07920 — analytical account + reproduction "in their own setting, without background" (P11).
  - Metadata-only recent citing items from OpenAlex (content not read; DOI/title/year/venue metadata **VERIFIED (2026-12-17)** via Crossref + OpenAlex + doi.org handle): "A closer-to-brain heterosynaptic learning rule for spatiotemporal spike pattern detection with low-resolution synapse", *Neuromorphic Computing and Engineering* 2026, DOI `10.1088/2634-4386/aea01b`; "Implementation of Supervised Spatio-Temporal Pattern Learning in Memristive Spiking Neural Circuits", *Electronics* 2026, DOI `10.3390/electronics15235549`.
- **Overlap:** the paper is the object being replicated, not a competing contribution.
- **Remaining gap:** citation counts are dominated by motivation-level citations; only ~3–5 works actually re-simulate the benchmark, and none of those found is a multi-simulator replication.

#### 1.2 Hathway & Goodman (2018) — `10.5281/zenodo.1327348` [VERIFIED (2026-12-17) — duplicate of Lane 1 §9]
- **A5 verification:** **VERIFIED (2026-12-17)** — Crossref HTTP 404 (DataCite-registered DOI, not deposited with Crossref); OpenAlex matched (title 1.0, authors 2/2, year 2018, is_retracted=false); DataCite matched (title 1.0, authors 2/2, year 2018, publisher Zenodo); doi.org handle responseCode=1. **Deduplicated:** canonical extraction is Lane 1 §9; this citation-landscape summary is retained for citation counts only. Retraction check: OpenAlex is_retracted=false; DataCite record has no retraction flag.
- OpenAlex: `W3033755496`, **`cited_by_count = 2`**. A second OpenAlex record for the same article (`10.5281/zenodo.1327347`) also has 2 citations.
- Semantic Scholar: paperId `d22aaa662691a809fa41de9be9ed5d4b90c7e5eb`, `citationCount = 2`, `influentialCitationCount = 0`, `referenceCount = 9`.
- The **two citing works** (identical in OpenAlex and S2):
  1. Stimberg, Brette & Goodman (2019), "Brian 2, an intuitive and efficient neural simulator", *eLife*, DOI `10.7554/eLife.47314` — cites Hathway & Goodman in the reference list (reproducibility discussion); not a replication of the STDP model. [metadata **VERIFIED (2026-12-17)** under Lane 6 §8; context from eLife PDF search snippet]
  2. Nüst & Eglen (2021), "CODECHECK: an Open Science initiative for the independent execution of computations underlying research articles during peer review...", *F1000Research*, DOI `10.12688/f1000research.51738.2` — reference-list citation (example of independent execution / replication). [metadata **VERIFIED (2026-12-17)** under P13; context from search snippet, full text not read]
- **Archived repo** `https://github.com/ReScience-Archives/Hathway-Goodman-2018`: archived snapshot in `ReScience-Archives`; 1 star, 1 fork, last push `2018-08-03`, default branch `master`, 54 commits; top-level `article/`, `code/`, `data/`, `notebook/` (no notebook). Code is Python 3.6.5 + Brian 2.1.2 + NumPy 1.13.3 + Numba 0.38.0 + Matplotlib 2.2.2, using `cpp_standalone`; reviewers ran it successfully (one run took ~8–18 h for figure 5/all figures; `main.py` loads saved data in ~5 min).
- **Overlap:** maximal for a plain "replicate Masquelier 2008 in Brian 2" route — it already exists, was peer-reviewed, and includes robustness sweeps (100 runs per parameter set; Fig. 5) plus implementation-detail ablations.
- **Remaining gap:** only clock-driven Brian 2 at `dt = 1e-4 s` (and a smaller check at `1e-6`); pinned 2018 stack; no alternative simulator; no hyperpolarization ablation; high-frequency `dt=1e-4` discrepancy documented but explained only qualitatively via the Δt=0 rule.

---

### 2. Prior-work items (8–15)

#### P1. Original target: Masquelier, Guyonneau & Thorpe (2008), *PLoS ONE* 3(1): e1377 [VERIFIED (2026-12-17) — duplicate of Lane 2 L2-01]
- **A5 verification:** **VERIFIED (2026-12-17)** — DOI `10.1371/journal.pone.0001377` (Crossref + OpenAlex title 1.0, authors 3/3, year 2008; doi.org handle responseCode=1; OpenAlex is_retracted=false). **Deduplicated:** merged into Lane 2 L2-01 (richer extraction); P1 contributes no new metadata beyond its lane-supplied PMID/PMCID/OpenAlex IDs.
- **Identifier:** DOI `10.1371/journal.pone.0001377`; PMID 18167538; PMCID PMC2147052; OpenAlex `W2014059210`.
- **What it did:** Single LIF output neuron (2,000 afferents, 50 ms pattern involving 1,000 afferents, pattern frequency 0.25, inhomogeneous Poisson background 30–90 Hz + 10 Hz noise, 1 ms jitter, RNN exponential STDP with τ+=16.8 ms, τ−=33.7 ms, a+=2^-5, a−=0.85·a+). MATLAB R14 with C/C++ mex; source available on request; simulation was event-based/continuous-time (not grid-restricted).
- **Overlap:** target of replication.
- **Remaining gap:** original binary/code is not public; only Hathway & Goodman's Brian 2 port and the informal ports below give runnable code.

#### P2. Hathway & Goodman (2018), ReScience C 4(1) #6 — direct Brian 2 replication + archived code [VERIFIED (2026-12-17) — duplicate of Lane 1 §9]
- **A5 verification:** **VERIFIED (2026-12-17)** — DOI `10.5281/zenodo.1327348` (DataCite + OpenAlex title 1.0, authors 2/2, year 2018; doi.org handle responseCode=1; OpenAlex is_retracted=false; Crossref 404). **Deduplicated:** merged into Lane 1 §9 (richer extraction); the code repo `ReScience-Archives/Hathway-Goodman-2018` and article page are verified HTTP 200 there.
- **Identifiers:** DOI `10.5281/zenodo.1327348`; repo `https://github.com/ReScience-Archives/Hathway-Goodman-2018`; paper PDF `.../raw/master/article/Hathway-Goodman-2018.pdf`; author page `https://neural-reckoning.org/pub_re_stdp_repeating_patterns.html`; Zenodo record `https://zenodo.org/records/1327348` (458 views / 65 downloads as shown on the crawl date).
- **What it did:** Reimplemented Masquelier 2008 in Brian 2 (`cpp_standalone`, `dt = 1e-4 s`, exact/`linear` integration of the 3-variable LIF ODEs, event-driven STDP traces), 100 runs per parameter combination. Reproduced latency development, weight convergence, and robustness (jitter, fraction of afferents, initial weight, spike deletion, presentation frequency). Added ablations: dt ∈ {1e-4, 1e-5, 1e-6, 1e-7, 1e-3}; RNN vs. NN vs. all-to-all STDP; Δt=0 handling; EPSP kernel vs. instantaneous voltage jump. Reported that the original uses RNN (a restricted NN rule), that `dt > 1e-4` fails (systematic potentiation/no specificity), that at pattern frequency 0.5 with `dt=1e-4` Brian performs worse than original MATLAB but good at `1e-6`, that a symmetrized Δt=0 rule shortens finding to ~17 s / ~850 spikes (close to original ~14 s / 700), and that an immediate EPSP jump never gave stable pattern finding for any tested Δu.
- **Overlap:** **Highest.** This is the reference replication; any "we replicate Masquelier 2008 in Brian 2 and test dt/RNN/EPSP" framing duplicates it. Its article explicitly states the key implementation-detail conclusions (Table: works = continuous/discrete, dt ≤ 1e-4 s, RNN, kernel EPSP; does not work = dt > 1e-4 s, ATA, NN, immediate voltage increase).
- **Remaining gap:** Single simulator; clock-driven only; no hyperpolarization (A / K2) ablation; Δt=0 discrepancy only tested via a modified rule and reported for Fig. 6/5A, not a full factorial dt × presentation-frequency × seed study with modern tooling; not re-run on current Brian 2/Python in this audit; whether a modern re-run or hyperpolarization ablation was published elsewhere was not found in this audit (search-bounded negative result).

#### P3. ReScience review thread PR #51 — independent reviewer execution and the only known ANNarchy attempt [VERIFIED (2026-12-17)]
- **A5 verification:** **VERIFIED (2026-12-17)** — GitHub PR `ReScience/ReScience-submission#51` verified HTTP 200 via GitHub REST API on 2026-12-17 (title "Review Request: Hathway and  Goodman"; state closed; opened by `pamelahathway`). Retraction check: n/a (review-thread page, not a publication).
- **Identifier:** `https://github.com/ReScience/ReScience-submission/pull/51` (32 issue comments retrieved via API; reviewers Damien Drix `@damiendr` and Julien Vitay `@vitay`; editor Nicolas Rougier; accepted 2018-07-06).
- **What it did:** Two reviewers independently installed and ran the replication. Drix ran it on a cluster, reproduced Fig. 5 after the Δt=0 fix, and flagged non-determinism from RNG seeding. Vitay ran the full simulation locally and wrote (2018-06-21): *"I tried last year to reproduce that same model using another neurosimulator (ANNarchy) and failed miserably (it detected patterns, but there were a lot of false positive, i.e. spikes between two patterns. There was not enough depression). Now I understand why: I took dt=0.5 ms, wrongly understood what they meant with nearest spike approximation (I implemented what you call NN, not RNN ...) and did not care about simultaneous pre and post spikes."* He added "Thanks to your work I will try again."
- **Overlap:** **High for the ANNarchy route and implementation-detail questions.** It is public documentation that an ANNarchy attempt failed for now-understood reasons (too-large dt, NN instead of RNN, no simultaneous pre/post handling), and that a seeding bug (`brian2.seed(x)` without `numpy.random.seed(x)`) made figures vary run-to-run (author reply/acknowledgement in thread; whether the final archived code is fully deterministic was not re-run here — not tested in this audit).
- **Remaining gap:** Vitay's ANNarchy attempt has no published code or results; no follow-up repo/paper found (see P4 and Section 3). No systematic explanation of *which* of the three causes drove the false positives. No hyperpolarization test.

#### P4. ANNarchy follow-up by J. Vitay / ANNarchy org — no public reproduction found [negative result — audit-only, no bibliographic source]
- **A5 status:** audit-only (no source to verify) — negative search result retained as a novelty-audit finding; not counted as a verified source and not an exclusion for verification failure.
- **Checked:** GitHub repo searches `org:ANNarchy Masquelier`, `org:ANNarchy pattern STDP`, `user:vitay masquelier`, `Masquelier pattern STDP in:name,description,readme`; ANNarchy issues search `repo:ANNarchy Masquelier` (0); all public repos of `vitay` (47 listed; no Masquelier/STDP-pattern repo); web search for ANNarchy STDP + Masquelier (only generic STDP docs/notebooks, no pattern-detection replication).
- **What exists:** ANNarchy ships a generic online STDP `Synapse` example (`https://annarchy.github.io/reference/STDP.html`, notebooks STDP1/STDP2) and event-driven synaptic traces, but no Masquelier-2008 example found in docs/notebooks/repos.
- **Overlap:** only the 2018 review anecdote (P3).
- **Remaining gap:** A runnable ANNarchy replication with documented parameters/results would be the first public one found. Because the earlier failed attempt predates the RNN/Δt clarification, an ANNarchy port must explicitly use RNN + small dt (or event-driven) and report the failed-attempt contrast; otherwise it is at risk of repeating Vitay's known failure.

#### P5. ORNL/superneuroabm — `examples/masquelier_2008/` (2026) [VERIFIED (2026-12-17)]
- **A5 verification:** **VERIFIED (2026-12-17)** — GitHub repo `ORNL/superneuroabm` verified HTTP 200 via GitHub REST API on 2026-12-17 (created 2023-02-27, pushed 2026-12-09; description "A GPU-based multi-agent simulation framework for neuromorphic computing"); URL `https://raw.githubusercontent.com/ORNL/superneuroabm/main/examples/masquelier_2008/run_experiment_hg.py` verified HTTP 200 on 2026-12-17 (10551 bytes; content starts: """" Replication of Masquelier et al. (2008) using the Hathway-Goodman LIF model. Uses…"). Retraction check: n/a (code repository).
- **Identifier:** `https://github.com/ORNL/superneuroabm` (BSD-3-Clause, created 2023-02-27, pushed 2026-12-09, Python, 8 stars). Files: `examples/masquelier_2008/run_experiment_hg.py`, `masquelier_config.yaml`, `experiment_utils.py`, `generate_figures.py`, `exp_pair_wise_stdp_bounded_nn.py`, `plot_potential.py`; directory added 2026-03-18 (`xizhang-cc`), subsequent edits through 2026-07-28.
- **What it did:** `run_experiment_hg.py` docstring: *"Replication of Masquelier et al. (2008) using the Hathway-Goodman LIF model"*. Uses the exact 3-variable LIF (`du/dt = A*a/taus + (X*x-u)/taum`, `T=500`, `K2=3`, `X=6.35`, `taus=tausyn=2.5 ms`, `taum=10 ms`, `dt=0.1 ms`, `w_init=0.475`, τ+=16.8 ms, τ−=33.7 ms, a+=0.03125, a−=0.0265625, `stdp_type` configurable). Runs on GPU via multi-agent framework (CuPy/SAGESim, NVIDIA or AMD). README advertises "Runnable scripts live in examples/, including a Brunel network generator and a Masquelier 2008 STDP replication."
- **Overlap:** **High as a recent direct code overlap**: another reproduction of Hathway–Goodman's LIF/RNN model in a different engine (GPU multi-agent). It is not a simulator comparison, and the example has no dedicated test in the visible `tests/` tree (tests only cover memristive/reset/quantized STDP). Run status/accuracy not reproduced here — convergence not tested in this audit; no associated paper found in OpenAlex search for "SuperNeuroABM" (0 results).
- **Remaining gap:** Framework-specific (requires GPU + SAGESim/MPI); no validation report, no ablations, no ANNarchy/NEST/NEURON/SpiNNaker/Loihi, and possibly no regression test for this example. A "first modern port of the Hathway-Goodman model" claim is now **contested** by this repo.

#### P6. `mehranfaraji/STDP-Finds-Start-of-Patterns` (2024) — informal Python/SRM reimplementation [VERIFIED (2026-12-17) — repo metadata; run status not tested]
- **A5 verification:** **VERIFIED (2026-12-17)** — GitHub repo `mehranfaraji/STDP-Finds-Start-of-Patterns` verified HTTP 200 via GitHub REST API on 2026-12-17 (created 2024-04-16, pushed 2024-05-26; description "This is a reimplementation of the paper 'Spike Timing Dependent Plasticity Finds the Start of Repeating Patterns in Continuous Spike Trains'."). Retraction check: n/a (code repository).
- **Identifier:** `https://github.com/mehranfaraji/STDP-Finds-Start-of-Patterns` (created 2024-04-16, pushed 2024-05-26, Jupyter Notebook + Python, 2 stars, 1 fork, no license detected by GitHub API). Files: `InputGenerator.py`, `InputSimulator.py`, `SRM.py`, `experiment.ipynb`, `hyperparameters.yml`, `plotting.py`. README is one line: *"This is a reimplementation of the paper 'Spike Timing Dependent Plasticity Finds the Start of Repeating Patterns in Continuous Spike Trains'."*
- **What it did:** Self-described reimplementation of the 2008 paper using an SRM neuron (custom Python, no external simulator). Same author has `mehranfaraji/MicroSpike` (2024–2025, Python, no description), not verified as related.
- **Overlap:** **Medium.** Another public SRM reimplementation of the original algorithm.
- **Remaining gap:** No replication report/paper, no comparison to original figures or Hathway-Goodman success criteria, no modern simulator, no implementation-detail ablations. Code exists; whether notebooks run end-to-end was not tested in this audit (citation verification only).

#### P7. `dacorvo/tensorsandbox` snn notebook + kaizou.org blog (2018) — TensorFlow SRM/STDP reproduction [VERIFIED (2026-12-17)]
- **A5 verification:** **VERIFIED (2026-12-17)** — URL `https://raw.githubusercontent.com/dacorvo/tensorsandbox/master/snn/STDP_masquelier_2008.ipynb` verified HTTP 200 on 2026-12-17 (51111 bytes; content starts: "{ "cells": [ { "cell_type": "markdown", "metadata": {}, "source": [ "# Identify Repea…"); URL `http://www.kaizou.org/2018/07/stdp-tensorflow.html` verified HTTP 200 on 2026-12-17 (page title "Identify Repeating Patterns using Spiking Neural Networks in Tensorflow"; content includes: stdp, tensorflow). Retraction check: n/a (notebook/blog).
- **Identifier:** `https://github.com/dacorvo/tensorsandbox/blob/master/snn/STDP_masquelier_2008.ipynb` (repo created 2017-05-05, pushed 2019-06-13, Jupyter Notebook; 57 stars overall); blog `http://www.kaizou.org/2018/07/stdp-tensorflow.html` (David Corvoysier, 2018-07-26). Note: the search engine’s GitHub link resolved to `kaizouman/tensorsandbox`, while GitHub API contents resolved under `dacorvo/tensorsandbox`; GitHub API confirms `kaizouman/tensorsandbox` resolves/redirects to `dacorvo/tensorsandbox` (same repository after rename; verified 2026-12-17).
- **What it did:** TensorFlow implementation of Masquelier 2008 with a Gerstner SRM LIF neuron, 2,000 spike trains, first 1,000 repeating a 50 ms pattern. Blog claims experiments were reproduced but reports deviations: STDP parameters had to be tuned to the input mean rate; different spike-train draws gave different behavior; the neuron sometimes identified the pattern end rather than its start. These implementation differences are left as open questions.
- **Overlap:** **Medium.** Early independent reimplementation and an early report of reproduction discrepancies.
- **Remaining gap:** Informal, no success-rate benchmark, no follow-up found resolving the end-vs-start/parameter-tuned discrepancy (Hathway-Goodman do not cite it; no follow-up found in this audit — search-bounded).

#### P8. `PoppinElo/SpikingNeuronProject` + predecessor `Neuro-SRM-STDP-TF` (2024–2026) — SRM/STDP "inspired by", explicitly not exact reproduction [VERIFIED (2026-12-17) — repo metadata/README; content only partially read]
- **A5 verification:** **VERIFIED (2026-12-17)** — GitHub repo `PoppinElo/SpikingNeuronProject` verified HTTP 200 via GitHub REST API on 2026-12-17 (created 2026-12-01, pushed 2026-12-01; description "A biologically inspired spiking neuron model exploring temporal pattern learning through SRM/LIF dynamics and STDP. Introduces a mathematical reformulation separating membrane and synaptic potential components to derive computationally efficient algebraic updates."); GitHub repo `PoppinElo/Neuro-SRM-STDP-TF` verified HTTP 200 via GitHub REST API on 2026-12-17 (created 2024-07-23, pushed 2024-07-27; description "This repository contains the implementation of a bio-realistic Spike Response Model (SRM) with Spike-Timing-Dependent Plasticity (STDP) using TensorFlow."). Retraction check: n/a (code repositories).
- **Identifier:** `https://github.com/PoppinElo/SpikingNeuronProject` (created 2026-12-01, pushed 2026-12-01, Python/PyTorch, 1 star, README says "continuation and computational extension of" `https://github.com/PoppinElo/Neuro-SRM-STDP-TF`, created 2024-07-23, Jupyter Notebook, TensorFlow).
- **What it did:** README frames the project as inspired by Masquelier et al. (2008) but states: *"It is an independent implementation and extension, rather than an exact reproduction of the original paper's model or experimental setup."* Implements SRM + STDP + stochastic spike-train generation + diagnostics.
- **Overlap:** **Low–Medium.** Another recent SRM/STDP pattern implementation, but explicitly non-replication.
- **Remaining gap:** Does not claim to reproduce the benchmark; no utility for benchmark parity claims. Included to document that "new SRM/STDP implementation" is not a novelty claim.

#### P9. Gautam & Kohno (2021), Front Neurosci `10.3389/fnins.2021.741116` + repo `asgautamag/Adaptive_STDP_Learning_Rule` [VERIFIED (2026-12-17)]
- **A5 verification:** **VERIFIED (2026-12-17)** — DOI `10.3389/fnins.2021.741116` — Crossref matched (title "An Adaptive STDP Learning Rule for Neuromorphic Systems", authors 2/2, year 2021); OpenAlex matched (title "An Adaptive STDP Learning Rule for Neuromorphic Systems", authors 2/2, year 2021, is_retracted=false); doi.org handle responseCode=1; GitHub repo `asgautamag/Adaptive_STDP_Learning_Rule` verified HTTP 200 via GitHub REST API on 2026-12-17 (created 2021-08-12, pushed 2021-08-12; README fetched, starts: "Scripts corresponding to the simulation results presented in: An Adaptive STDP L…"). Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice.
- **Identifier:** DOI `10.3389/fnins.2021.741116` (OpenAlex: 26 citations; authors Ashish Gautam, Takashi Kohno); repo `https://github.com/asgautamag/Adaptive_STDP_Learning_Rule` (created/pushed 2021-08-12, Python, 314 KB, README: scripts for the paper, includes MATLAB spike-train-generation scripts adapted from Masquelier's scripts).
- **What it did:** Hardware-friendly adaptive STDP with 4-bit synapses, benchmarked on the Masquelier 2008 pattern-recognition setup; reports success rates (pattern frequency 25%: 96/100 for high-resolution STDP reference and 94/100 for adaptive; 10%: 40–50% → 38%). Uses the Masquelier success criterion (hit rate >98%, zero false alarms in last 150 s).
- **Overlap:** **Medium.** Independent re-simulation of the 2000-afferent benchmark with reported success numbers, but aimed at a neuromorphic learning rule, not replication.
- **Remaining gap:** Different synapse/learning model; does not test the Hathway-Goodman implementation details; code run status not tested in this audit (citation verification only). Its reported baseline numbers (96% at 25%, ~45% at 10%) are useful external reference points if our replication reports success rates.

#### P10. Kotajima, Furuichi & Kohno (2026), Front Comput Neurosci `10.3389/fncom.2026.1777273` [VERIFIED (2026-12-17)]
- **A5 verification:** **VERIFIED (2026-12-17)** — DOI `10.3389/fncom.2026.1777273` — Crossref matched (title "Dopamine modulation of spike-timing-dependent plasticity for spatio-temporal spike pattern detection in single neurons", authors 3/3, year 2026); OpenAlex matched (title "Dopamine modulation of spike-timing-dependent plasticity for spatio-temporal spike pattern detection in single neurons", authors 3/3, year 2026, is_retracted=false); doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false; Crossref relations show no retraction notice. PMID 42602287 and PMCID PMC13473435 confirmed via NCBI ID converter.
- **Identifier:** DOI `10.3389/fncom.2026.1777273`; PMID 42602287; PMCID PMC13473435; published 2026-07-31; OpenAlex 2026.
- **What it did:** Extends the Masquelier 2008 single-neuron STDP spatio-temporal pattern detection model with a dopamine input and DA-type STDP curve; studies success-rate/false-detection effects (up to 44% success, 2.44× control, under limited DA conditions).
- **Overlap:** **Low–Medium.** Uses the Masquelier 2008 model as the base simulator and reports performance, but is an extension study, not a replication.
- **Remaining gap:** No replication, no simulator comparison. New extensions on this exact model are therefore already being published in 2026 — avoid pitching "dopamine modulation of Masquelier detector" as new.

#### P11. Danesh & Valizadeh (2026), arXiv:2612.04176 and arXiv:2612.07920 — theory + reproduction in their own reduced setting [VERIFIED (2026-12-17)]
- **A5 verification:** **VERIFIED (2026-12-17)** — arXiv:2612.04176 matched via arXiv API (title "How the shape of the STDP window lets one neuron learn repeating spike patterns", submitted 2026-12-02, authors 2/2); arXiv:2612.07920 matched via arXiv API (title "Decorrelated inputs let uncoupled STDP neurons divide a hidden spike pattern", submitted 2026-12-04, authors 2/2); DOIs `10.48550/arxiv.2612.04176` and `10.48550/arxiv.2612.07920` matched via DataCite + OpenAlex (is_retracted=false) + doi.org handle responseCode=1. Retraction check: OpenAlex is_retracted=false (preprints).
- **Identifier:** `https://arxiv.org/abs/2612.04176` (submitted 2026-12-02, updated 2026-12-17) "How the shape of the STDP window lets one neuron learn repeating spike patterns"; `https://arxiv.org/abs/2612.07920` (submitted 2026-12-04) "Decorrelated inputs let uncoupled STDP neurons divide a hidden spike pattern"; authors Mohammad Danesh, Alireza Valizadeh. OpenAlex lists both (DOIs `10.48550/arxiv.2612.04176`, `10.48550/arxiv.2612.07920`).
- **What it did (from abstracts/HTML snippets):** First paper derives the operating point of the Masquelier-style LIF+STDP detector and shows the STDP window shape controls latency drift/learning; HTML text states *"We first reproduced Masquelier et al. (2008) in their own setting, without background. With 100 afferents at 10 Hz and w_max=0.3, a single neuron becomes selective in 15 of 20 seeds within 600 s"* and an "Experiment" paragraph lists 100 afferents, 10 Hz, w_max 0.3, plain window τ+=16.8/τ−=33.7 ms, 50 ms pattern, 600 s, 20 seeds, no background. Second paper extends to 200 uncoupled neurons with decorrelated inputs and fixed random delays; the three-phase window is needed. No code repo found via GitHub repo search (`Danesh Valizadeh STDP`, `Valizadeh STDP pattern`, `Danesh STDP repeating` → 0 results) — code release not found in this audit (search-bounded).
- **Overlap:** **Medium.** An independent reproduction of Masquelier 2008 exists here, but in a reduced setting (100 afferents, 10 Hz, no background, w_max=0.3) rather than the full 2,000-afferent continuous benchmark. It appeared the same week as this audit and should be cited.
- **Remaining gap:** Full benchmark replication with background/distractor noise, success-rate criteria, cross-simulator implementation or implementation-detail ablations are not the subject of these preprints. Their analytical route ("closed-form account of what the neuron learns") is now occupied.

#### P12. Masquelier-lab follow-ups: Masquelier (2017) Neuroscience + ModelDB 230138; Masquelier & Kheradpisheh (2018) + ModelDB 244684; Masquelier et al. (2009) + ModelDB 123928 [VERIFIED (2026-12-17) — duplicate components merged; unique components verified]
- **Identifiers:**
  - `10.1016/j.neuroscience.2017.06.032` (arXiv:1610.07355; open minimum 39 citations; ModelDB 230138 `https://github.com/ModelDBRepository/230138`, MATLAB, README says code for the 2017 paper).
  - `10.3389/fncom.2018.00074` (open minimum 22 citations; ModelDB 244684 `https://github.com/ModelDBRepository/244684`, MATLAB R2016b).
  - Masquelier et al. (2009) J Neurosci `10.1523/JNEUROSCI.2207-09.2009` (citation count not checked); ModelDB 123928 (`https://github.com/ModelDBRepository/123928`, Brian 1.1.2, all-to-all and nearest-spike STDP coded manually, "embedded C code").
- **A5 verification (2026-12-17):** **VERIFIED (2026-12-17)** — `10.1016/j.neuroscience.2017.06.032` and `10.3389/fncom.2018.00074` are **Deduplicated** into Lane 4 §6 and Lane 2 L2-08 respectively (both VERIFIED (2026-12-17) there). Unique component VERIFIED: DOI `10.1523/JNEUROSCI.2207-09.2009` matched in Crossref + OpenAlex (title "Oscillations, Phase-of-Firing Coding, and Spike Timing-Dependent Plasticity: An Efficient Learning Scheme", J Neurosci 2009, authors Masquelier, Hugues, Deco & Thorpe 4/4; is_retracted=false; doi.org handle responseCode=1). URL targets verified HTTP 200 via GitHub REST API: GitHub repo `ModelDBRepository/230138` verified HTTP 200 via GitHub REST API on 2026-12-17 (created 2019-05-29, pushed 2019-05-31; description "Optimal spatiotemporal spike pattern detection by STDP (Masquelier 2017)"); GitHub repo `ModelDBRepository/244684` verified HTTP 200 via GitHub REST API on 2026-12-17 (created 2018-09-13, pushed 2018-09-13; description "Optimal Localist and Distributed Coding Through STDP (Masquelier & Kheradpisheh 2018)"); GitHub repo `ModelDBRepository/123928` verified HTTP 200 via GitHub REST API on 2026-12-17 (created 2019-05-29, pushed 2025-06-02; description "Oscillations, phase-of-firing coding and STDP: an efficient learning scheme (Masquelier et al. 2009)"). Retraction check: OpenAlex is_retracted=false; no Crossref retraction notice.
- **What they did:** Author-side theoretical/extension work: 2017 analyzes optimality of single-neuron STDP pattern detectors with LIF and instantaneous synapses plus homeostatic rate-based depression; 2018 extends localist to distributed coding (up to ~40 patterns); 2009 introduces oscillatory phase-of-firing regime and provides the earliest author-side Brian 1 code.
- **Overlap:** **Low for replication; Medium for "existing code solves the model".** Masquelier's own 2009 Brian-1 code and later MATLAB code are the author-maintained reference implementations, but none is a replication of the 2008 continuous-spike-train benchmark in a modern simulator.
- **Remaining gap:** These are extensions, not independent replications. They define the theoretical baseline against which any "new analysis" would be compared (optimality, multi-pattern capacity, oscillation benefit already claimed).

#### P13. Brian 2 paper (Stimberg, Brette & Goodman 2019) and CODECHECK (Nüst & Eglen 2021) — the entire citation footprint of Hathway & Goodman [VERIFIED (2026-12-17) — duplicate component merged; unique component verified]
- **Identifiers:** `10.7554/eLife.47314` (OpenAlex `W2969331319`, 927 citations); `10.12688/f1000research.51738.2` (OpenAlex `W3151240889`, 53 citations).
- **A5 verification (2026-12-17):** **VERIFIED (2026-12-17)** — `10.7554/eLife.47314` is **Deduplicated** into Lane 6 §8 (VERIFIED (2026-12-17) there). Unique component VERIFIED: DOI `10.12688/f1000research.51738.2` matched in Crossref + OpenAlex (title "CODECHECK: an Open Science initiative for the independent execution of computations underlying research articles during peer review to improve reproducibility", F1000Research 2021, authors Daniel Nüst & Stephen J. Eglen 2/2; is_retracted=false; doi.org handle responseCode=1). Author correction from API metadata: cite as Nüst & Eglen (2021), not "Eglen (2021)" alone. Retraction check: OpenAlex is_retracted=false; no Crossref retraction notice.
- **What they did:** Brian 2 paper cites Hathway & Goodman as a replication example in its reproducibility discussion; CODECHECK cites it in a list of independent executions/replications (reference 43 in the F1000 version snippet). Neither re-runs or extends the STDP benchmark.
- **Overlap:** **None scientifically**; relevant to the novelty audit because it shows Hathway & Goodman has only 2 citations in both OpenAlex and S2, so downstream reuse is thin.
- **Remaining gap:** A well-identified replication contribution can still cite this thin uptake, but should not overstate "nobody replicated" — Hathway & Goodman itself, plus informal ports P6–P8, exist.

#### P14. `neuro4ml` ("Neuroscience for machine learners") course material uses Masquelier 2008 as a teaching model [VERIFIED (2026-12-17) — site]
- **A5 verification:** **VERIFIED (2026-12-17)** — URL `https://neuro4ml.github.io/stdp/` verified HTTP 200 on 2026-12-17 (page title "STDP - Neuroscience for machine learners"; content includes: stdp, masquelier). Retraction check: n/a (course page).
- **Identifier:** `https://neuro4ml.github.io/stdp/` ("STDP finds the start of spike sequences", cites Masquelier et al. 2008 and walks through the model). GitHub org `neuro4ml`: repos `neuro4ml/neuro4ml.github.io`, `neuro4ml/exercises`, `neuro4ml/myst-dev`; GitHub repo search `org:neuro4ml Masquelier` → 0.
- **What it did:** Educational explanation and exercises, not a reported replication or quantitative benchmark.
- **Overlap:** **Low.** But it is the most accessible public explanation of the model, and anyone doing outreach may find the material already exists.
- **Remaining gap:** No peer-reviewed replication results; classroom exercise solutions may exist elsewhere (GitHub code search is unauthenticated-limited; search-bounded).

---

### 3. Simulator / port matrix (Task 4)

| Engine / route | Public replication found? | Evidence / status | Gap |
|---|---|---|---|
| **Brian 2 (clock-driven)** | **Yes, peer-reviewed** | Hathway & Goodman 2018 (P2), Brian 2.1.2 `cpp_standalone`, exact/`linear` LIF integration, event-driven STDP traces, `dt=1e-4 s` | Modern re-run; hyperpolarization ablation; systematic dt×frequency grid |
| **ANNarchy** | **No** | Only Vitay's 2018 review comment: failed attempt ~2017 (dt=0.5 ms, NN instead of RNN, no simultaneous pre/post handling → false positives) (P3); no repo/paper found in `org:ANNarchy`, `user:vitay`, issues, web (`[no public port found — search-bounded negative result]`) | Runnable ANNarchy RNN replication with documented outcome is open |
| **NEST** | **No** found | Web search on "Masquelier" NEST, "STDP repeating pattern" NEST returned only generic NEST STDP docs/benchmarks; no repo in GitHub searches (`[no public port found — search-bounded negative result]`) | First NEST RNN replication would be new |
| **NEURON** | **No** found | Same searches; ModelDB hits are Masquelier's own MATLAB/Brian code (P12), no NEURON port found (`[no public port found — search-bounded negative result]`) | Open |
| **SpiNNaker** | **No** specific port found | Search hits are generic STDP-on-SpiNNaker papers (Jin et al. 2010) that predate/are unrelated to replicating Masquelier 2008; no pattern-benchmark replication found (`[no public port found — search-bounded negative result]`) | Open (hardware constraints make this nontrivial) |
| **Loihi** | **No** found | No hits in web/GitHub queries (`[no public port found — search-bounded negative result]`) | Open |
| **Event-driven / exact-spike Brian 2 or other** | **No** | Brian 2's "exact" method only solves subthreshold ODEs exactly; spike times remain clock-grid (Brian Discourse answer by `mstimberg`, 2021: Brian is clock-driven and does not compute exact spike time within a timestep: `https://brian.discourse.group/t/lif-spiking-times/310`). Hathway & Goodman already used exact/`linear` integration for LIF ODEs, so the novelty would be *event-driven continuous-time spike times*, not "exact integration" per se. No event-driven spike-time implementation found (`[no public port found — search-bounded negative result]`). | Open, but must state novelty precisely against P2 |
| **GPU multi-agent (SuperNeuroABM)** | **Yes (2026)** | ORNL/superneuroabm `examples/masquelier_2008/run_experiment_hg.py` (P5); added 2026-03-18; example has no dedicated test seen; convergence not verified here | "First modern/GPU port" is now contested; validation/benchmark paper still absent |
| **TensorFlow / custom Python** | Informal only | `dacorvo/tensorsandbox` notebook (P7, 2018); `mehranfaraji/STDP-Finds-Start-of-Patterns` (P6, 2024); `PoppinElo` projects (P8, 2024/2026) | No formal benchmark or peer review |

---

### 4. Implementation-detail questions (Task 5)

| Question | Already covered in prior work? | Exact evidence | Remaining gap |
|---|---|---|---|
| **Hyperpolarization necessity** (afterhyperpolarization A = −3T / K2=3, τs=2.5 ms) | **No ablation found** `[no prior ablation found — search-bounded negative result]` | Hathway & Goodman Table 2 lists A = −3T as fixed; their implementation-detail Table and text ablate dt, learning rule, EPSP shape, not A/K2. No paper/repo found ablating A or hyperpolarization. | A systematic A/K2 sweep (including A=0, equivalent spike-triggered adaptation, hyperpolarization vs. reset/threshold-only) with success rates would be **new** as far as this audit found. Must be framed carefully: P2/P12 treat LIF+afterpotential as given, so the novelty is the ablation, not the model. |
| **EPSP kernel vs. instantaneous voltage jump** | **Yes** | Hathway & Goodman 2018 "EPSP shape" section + Table: kernel works, immediate voltage increase does not give stable pattern finding for tested Δu (Δu=1.2 shown; no Δu found). P3 reviewers accepted this. | Basic binary claim is **duplicated**. Only potentially new work: systematic Δu/equivalent-PSP normalization, alternative synaptic kernels (alpha vs. single-exponential; τsyn/synapse model), or mechanism-level explanation (spike-time shift). Must cite P2 and not present as first test. |
| **Pattern frequency 0.5 at dt=1e-4 (lower success vs. original)** | **Yes, observed and discussed** | Hathway & Goodman Fig. 5A/robustness: at frequency 0.5, Brian at 1e-4 "does not perform as well as the original" but works at 1e-6; text links this to Δt=0 handling (simultaneous pre/post spikes potentiated due to event ordering). Symmetrized Δt=0 rule finds pattern earlier (~17 s / 850 spikes). | The qualitative phenomenon is **duplicated**. Potential new contribution: full factorial dt × presentation-frequency × seed grid, separating effects of (i) input spike deletion in 1 ms pattern construction, (ii) output spike grid alignment, (iii) Δt=0 rule, (iv) TI stability, with modern Brian 2 and reproducible seeds. |
| **Determinism / seeding** | **Partly** | ReScience review thread: reviewer Drix flagged non-deterministic figures because code set `brian2.seed(x)` but not `numpy.random.seed(x)`; author replied and issues were fixed for the review (specific final-code fix not re-run here — whether archived code is fully deterministic not tested in this audit). `run_simulation.py` sets `random_seed = run_idx` but RNG plumbing across `create_input.py` uses `np.random` vs. Brian's RNG; cluster jobs had compile failures due to shared `STDP_standalone` directory. | A clean determinism audit on current stack (seed all RNGs, hash outputs, document cross-platform variance) is useful engineering evidence but **not a first-time discovery**; it should be reported as verification, not as a novel scientific finding. |

---

### 5. Verdict: candidate contribution routes

#### Likely duplicated (do not claim as new)
1. **"Replicate Masquelier 2008 in Brian 2"** — Hathway & Goodman (2018) did this, peer-reviewed, with code, robustness sweeps, and reviewer-run results. Any Brian 2 reproduction must be positioned as a replication *of the replication* or as adding new axes (modern stack, determinism, new ablations), not as first replication.
2. **"RNN STDP is required; dt ≤ 1e-4 s; EPSP kernel is required; Δt=0 handling matters"** — all four are explicit results of Hathway & Goodman 2018 (Table + Sections "Version of STDP learning rule", "Effect of learning rule at Δt=0", "EPSP shape", "Simulation time step"). Also already repeated in the 2018 review.
3. **"Pattern frequency 0.5 at dt=1e-4 underperforms"** — reported in Hathway & Goodman (Fig. 5A) and attributed to Δt=0; a bare re-observation duplicates it.
4. **"Exact/linear LIF integration in Brian 2"** — Hathway & Goodman already chose Brian's exact/`linear` method for the LIF ODEs; only *event-driven spike times* would be new.
5. **"ANNarchy attempt fails (false positives / not enough depression)"** — already publicly reported in the 2018 review thread; a new ANNarchy report must explain what differs (RNN rule, dt, simultaneous spikes) rather than presenting the failure as new.
6. **"First modern port of the Hathway-Goodman LIF model in a new engine"** — weakened by ORNL/superneuroabm `examples/masquelier_2008` (2026), though that example is untested/unpublished and framework-specific.
7. **"New analysis of the STDP window / operating point / latency drift"** — occupied by Danesh & Valizadeh (2026, arXiv:2612.04176 and 2612.07920) and earlier Masquelier follow-ups.

#### Possibly new, subject to negative-search caveat (searches 2026-12-17)
1. **Cross-simulator clean-room replication with public code and documented parity:** no public replication of the 2,000-afferent continuous benchmark found in ANNarchy, NEST, NEURON, SpiNNaker, or Loihi. Strongest route: ANNarchy (has prior documented failure, so a working RNN+Δt-aware port answers an explicit open question) or a two-simulator comparison (e.g. ANNarchy vs. Brian 2) using the Hathway-Goodman model/inputs. Keep ANNarchy's `dt`/RNN/Δt=0 handling explicit.
2. **Hyperpolarization (A / K2) necessity ablation:** no ablation found. This is the clearest untested implementation-detail question from the original model; could be combined with the kernel-vs-jump question rather than repeating the latter alone.
3. **Event-driven / continuous-time exact-spike implementation:** no artefact found; would directly target the Δt=0 and high-frequency `0.5 @ dt=1e-4` artifacts identified by Hathway & Goodman. Novelty language must distinguish "exact ODE integration" (already used in P2) from "exact, non-grid spike times."
4. **Systematic dt × presentation-frequency × seed replication grid with deterministic seeding on a modern stack:** the qualitative claims are old, but a full factorial, pre-registered-seed, bitwise-hashable replication on current Brian 2/Python (P2 pinned Brian 2.1.2/Python 3.6, 2018 stack) with effect sizes and a modern re-run of the Δt=0 rule is not found. Position as verification + decomposition, not discovery.
5. **"Independent replication confirms Hathway & Goodman's implementation-detail claims"** is only a contribution if paired with a new engine/ablation; standing alone it largely duplicates P2.

#### Do not say
- Do not say "no one has replicated Masquelier 2008" — Hathway & Goodman (2018) is a peer-reviewed replication, plus informal TensorFlow/Python/SuperNeuroABM ports.
- Do not say "we are first to show dt=1e-4 or RNN matters" — P2 already did.
- Do not claim "first ANNarchy/NEST/NEURON/SpiNNaker/Loihi port" without checking the specific simulator's codebase/release notes immediately before writing; negative results here are search-bounded.

---

### 6. Exact queries and URLs checked (date 2026-12-17)

#### Scholarly APIs
- `https://api.openalex.org/works/https://doi.org/10.1371/journal.pone.0001377` (cited_by_count 381; W2014059210)
- `https://api.openalex.org/works/https://doi.org/10.5281/zenodo.1327348` (cited_by_count 2; W3033755496)
- `https://api.openalex.org/works?filter=cites:W2014059210&per-page=100&sort=cited_by_count:desc&select=id,doi,title,publication_year,cited_by_count,primary_location` (meta.count 370; 50 top items inspected)
- `https://api.openalex.org/works?filter=cites:W3033755496&per-page=50&select=...` (2 works: eLife 47314, F1000Research 51738.2)
- `https://api.openalex.org/works?filter=cites:W2014059210,from_publication_date:2024-01-01&search=STDP%20pattern&per_page=25&sort=publication_year:desc&select=doi,title,publication_year,cited_by_count`
- `https://api.openalex.org/works/https://doi.org/10.3389/fnins.2021.741116`; `.../10.3389/fncom.2026.1777273`; `https://api.openalex.org/works?search=SuperNeuroABM&per_page=5` (0)
- `https://api.openalex.org/works?filter=doi:10.1371/journal.pone.0001377|10.5281/zenodo.1327348|10.3389/fnins.2021.741116|10.1162/neco.2008.06-08-804|10.1016/j.neuroscience.2017.06.032|10.3389/fncom.2018.00074&select=doi,title,publication_year,cited_by_count`
- `https://api.semanticscholar.org/graph/v1/paper/DOI:10.1371/journal.pone.0001377?fields=title,citationCount,influentialCitationCount,referenceCount,externalIds` (331 / 24 / 53)
- `https://api.semanticscholar.org/graph/v1/paper/DOI:10.5281/zenodo.1327348?fields=title,citationCount,influentialCitationCount,referenceCount,externalIds` (2 / 0 / 9)
- `https://api.semanticscholar.org/graph/v1/paper/DOI:10.3389/fnins.2021.741116?fields=title,authors,year,abstract,citationCount`
- `http://export.arxiv.org/api/query?id_list=2612.04176` and `?id_list=2612.07920`

#### GitHub (REST API, `User-Agent: audit`)
- Repo searches: `Masquelier STDP` (5); `Hathway Goodman STDP` (0); `Masquelier 2008` (0); `"repeating patterns" STDP` (1 — mehranfaraji); `org:ANNarchy Masquelier` (0); `org:ANNarchy pattern STDP` (0); `user:vitay masquelier` (0); `Masquelier pattern STDP in:name,description,readme` (23); `Hathway STDP in:name,description,readme` (0); `STDP repeating patterns in:name,description,readme` (28); `spike pattern detection STDP in:name,description,readme` (365); `Masquelier in:name,description` (18); `org:neuro4ml Masquelier` (0); `Danesh Valizadeh STDP` (0); `Valizadeh STDP pattern` (0); `Danesh STDP repeating` (0).
- Repo contents/trees/commits: `ReScience-Archives/Hathway-Goodman-2018` (contents root, `code`, `article`; raw `article/Hathway-Goodman-2018.md`, `code/README.md`, `code/run_simulation.py`); `ReScience/ReScience-submission/issues/51/comments?per_page=100` (32 comments); `ORNL/superneuroabm` (git tree main recursive, commits path `examples/masquelier_2008`, raw `examples/masquelier_2008/run_experiment_hg.py` and `masquelier_config.yaml`, root README); `mehranfaraji/STDP-Finds-Start-of-Patterns` (contents, repo meta, raw README); `mehranfaraji/MicroSpike`; `dacorvo/tensorsandbox` (contents `snn`, repo meta); `kaizouman/tensorsandbox` (redirected/resolved to same notebook via contents call); `asgautamag/Adaptive_STDP_Learning_Rule` (repo meta); `PoppinElo/SpikingNeuronProject` (raw README); `PoppinElo/Neuro-SRM-STDP-TF`; `pinkypeachez/spiking-fpga` (repo meta only, unrelated); `ANNarchy/ANNarchy`; `brian-team/brian2` (tree search for masquelier/hathway: 0 paths); `vitay` public repos list (47, no Masquelier/STDP-pattern repo); `neuro4ml` org repos search.
- GitHub issue search: `https://api.github.com/search/issues?q=Masquelier+org:ANNarchy&per_page=10` (0).
- Unauthenticated GitHub code search was not available; grep.app used instead.

#### Code search (grep.app API)
- `https://grep.app/api/search?q=Hathway-Goodman` → 1 hit: `ReScience/rescience.github.io` `_bibliography/published.bib`.
- `?q=Masquelier 2008` → 0; `?q=STDP_masquelier_2008` → 0; `?q=masquelier_2008` → 0; `?q=run_experiment_hg` → 0.

#### Web search queries (exact strings)
- `"Hathway" "Goodman" 2018 ReScience STDP replication Masquelier`
- `Masquelier 2008 "Spike Timing Dependent Plasticity Finds the Start" replication reimplementation Brian2 NEST ANNarchy`
- `"reduced nearest neighbor" STDP Masquelier implementation pair-based simulation`
- `Masquelier 2008 STDP GitHub implementation example "repeating pattern" spiking simulator 2023 2024 2025`
- `ANNarchy Masquelier 2008 STDP repeating pattern "nearest neighbor" example pattern detection`
- `Julien Vitay ANNarchy STDP "Masquelier" pattern detection implementation`
- `Brian2 "event-driven" exact integration LIF STDP Masquelier replication`
- `"Hathway" "Goodman" STDP replication cited Brian 2 paper OR "ReScience" OR pattern detection 2022 2023 2024 2025`
- `"Masquelier et al. (2008)" OR "Masquelier et al., 2008" STDP benchmark spiking simulator replication NEST SpiNNaker Loihi NEURON`
- `site:brian.discourse.group OR site:neurostars.org Masquelier STDP repeating pattern Hathway`
- `"Masquelier" 2008 STDP replication "pattern" 2025 OR 2026 paper "Hathway" OR "reimplemented" OR "reproduced"`

#### Other pages / endpoints
- `https://zenodo.org/records/1327348`; `https://neural-reckoning.org/pub_re_stdp_repeating_patterns.html`; `https://github.com/ReScience-Archives/Hathway-Goodman-2018`; `https://github.com/ReScience/ReScience-submission/pull/51`; `https://rescience.github.io/read/` (Volume 4 issue 1 listing); `https://elifesciences.org/articles/47314` (metadata + reference check); `https://f1000research.com/articles/10-253/v2` (via search snippet).
- `https://www.kaizou.org/2018/07/stdp-tensorflow.html`; `https://annarchy.github.io/reference/STDP.html`; `https://annarchy.github.io/notebooks/STDP1.html`; `https://neuro4ml.github.io/stdp/`; `https://arxiv.org/abs/1610.07355`; `https://pmc.ncbi.nlm.nih.gov/articles/PMC13473435`; `https://pmc.ncbi.nlm.nih.gov/articles/PMC3467690` (Humble et al. 2012, extension context); `https://brian.discourse.group/t/lif-spiking-times/310`.
- Search endpoints: `https://neurostars.org/search.json?q=Masquelier+Hathway` (0 topics); `https://brian.discourse.group/search.json?q=Masquelier` (1 unrelated Brian2GeNN topic).

---

### 7. Caveats and open points (audit limits)
- Negative results (no ANNarchy/NEST/NEURON/SpiNNaker/Loihi/event-driven port; no hyperpolarization ablation; no code for Danesh & Valizadeh) are bounded by the queries above and by unauthenticated GitHub search. GitHub code search was unavailable; grep.app covers only indexed public repos.
- Run status of `mehranfaraji/STDP-Finds-Start-of-Patterns` and ORNL `examples/masquelier_2008` was not executed in this audit; their existence/contents are verified, convergence/accuracy is not.
- The exact final deterministic state of `ReScience-Archives/Hathway-Goodman-2018` after the review seeding fix was not re-run; the thread confirms the issue was raised and addressed for review, but the archived code is from 2018 and tracks the corrected version.
- Danesh & Valizadeh (2026) was verified via arXiv API metadata and HTML search snippets; its full text and any code release were not read.
- Citation counts are snapshots from OpenAlex/Semantic Scholar on 2026-12-17 and will drift (OpenAlex `cited_by_count=381` vs. `cites` filter count 370 for Masquelier 2008; Hathway & Goodman has 2 citations in both services, plus a duplicate OpenAlex record for `zenodo.1327347`).

---

## Excluded sources

**Excluded for verification failure: none (0).** Every identifier in the 88 candidate records that has a bibliographic target resolved and matched title/authors/year (81 DOI checks, 8 arXiv IDs, 18 URL/repository targets; see the per-entry `VERIFIED (2026-12-17)` lines and `## Verification and synthesis`).

**Audit-only item (no bibliographic source; not a citation):**
- **L8-P4 — ANNarchy follow-up by J. Vitay / ANNarchy org:** negative search result ("no public reproduction found", search-bounded, 2026-12-17). Retained as a novelty-audit finding in Lane 8; there is no identifier to verify, so it is not counted as a verified source and not an exclusion for verification failure.

**Items screened out by the lanes before the 88-record set (not A5 exclusions; remain prose only):** Perrinet (2004), DOI `10.1016/j.neucom.2004.01.133` (sparse spike coding, not an STDP pattern replication — OpenAlex title "Emergence of filters from natural scenes in a sparse spike coding scheme"); Rahman & Yusoff (2025), DOI `10.1016/j.neucom.2024.129170` (review, not a primary pattern-learning source — OpenAlex/Crossref title "Modulated spike-time dependent plasticity (STDP)-based learning for spiking neural network (SNN): A review"). Both were checked by A5 and match their prose descriptions; they were never counted among the 88 candidates.
