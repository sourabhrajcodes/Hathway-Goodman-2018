# Verified Literature Swarm — Core and Supportive Fields

**Date:** 2026-12-17
**Companion to:** `03 - Cross-Field Literature Matrix.md` (existing 88-record draft from the 8-lane plan). This note is a separate **10-lane scan** that adds two supportive-field lanes and independently re-verified identifiers; it does not replace the draft.
**Verification:** every DOI/arXiv identifier below was resolved on 2026-12-17 via Crossref (`api.crossref.org/works/<doi>`), DataCite (Zenodo), arXiv API, or a live URL fetch. Unverifiable items were excluded.
**Reading depth caveat:** agents verified metadata/abstracts and open pages; most full texts were not read line-by-line. Treat specific numbers and implementation claims as "reported by source" until checked against the PDF/code before citing in a thesis or pre-registration.

---

## Coverage

| Lane | Topic | Sources | Field |
|---|---|---:|---|
| 1 | STDP learning rules and stability | 7 | core |
| 2 | Spiking pattern recognition and temporal coding | 7 | core |
| 3 | Neuromorphic and event-driven implementation | 7 | core |
| 4 | Learning theory and statistics | 7 | core |
| 5 | Cognitive science of sequence/statistical learning | 7 | core |
| 6 | Numerical methods and simulator reproducibility | 7 | core |
| 7 | Replication science and open publishing | 7 | core |
| 8 | Novelty audit / prior ports | 7 | core |
| 9 | Dynamical systems and statistical physics of plasticity | 7 | supportive |
| 10 | Neighbouring brain theories and frameworks | 7 | supportive |

Tags like `[L1, L6]` show a source was returned by more than one lane; it appears once in its primary lane.

---

# Part I — Core field

## Lane 1 — STDP learning rules and stability

**1.1 Morrison, Diesmann & Gerstner (2008)** — *Phenomenological models of synaptic plasticity based on spike timing.* Biological Cybernetics 98(6):459–478. DOI `10.1007/s00422-008-0233-1` [L1, L6]
- **Gives us:** the taxonomy of all-to-all (ATA), nearest-neighbor (NN) and reduced nearest-neighbor (RNN) pairing, trace update rules, weight dependence, and exact event-based STDP formulations.
- **Limit:** review/framework, not a pattern-learning benchmark.
- **Idea:** implement RNN/NN/ATA from the trace equations and pin each with hand-computed pre/post pairing tests, independent of simulator defaults.

**1.2 Song, Miller & Abbott (2000)** — *Competitive Hebbian learning through spike-timing-dependent synaptic plasticity.* Nature Neuroscience 3(9):919–926. DOI `10.1038/78829` [L1, L4]
- **Gives us:** STDP as competitive Hebbian learning; short-latency / correlated inputs win control of postsynaptic timing without an explicit normalizer.
- **Limit:** simplified feedforward setting; no continuous repeating-pattern task.
- **Idea:** "latency competition" test — vary input latencies and see which afferents win under each pairing scheme and tie policy.

**1.3 van Rossum, Bi & Turrigiano (2000)** — *Stable Hebbian learning from spike timing-dependent plasticity.* Journal of Neuroscience 20(23):8812–8821. DOI `10.1523/JNEUROSCI.20-23-08812.2000`
- **Gives us:** weight-dependent potentiation avoids runaway/bimodal weights; separate multiplicative scaling can re-introduce competition.
- **Limit:** single-neuron random stimulation; no pattern task.
- **Idea:** additive vs weight-dependent RNN × pairing scheme × optional homeostatic scaling; compare weight skew, saturation, selectivity.

**1.4 Zenke, Agnes & Gerstner (2015)** — *Diverse synaptic plasticity mechanisms orchestrated to form and retrieve memories in spiking neural networks.* Nature Communications 6:6922. DOI `10.1038/ncomms7922`
- **Gives us:** triplet STDP + heterosynaptic + homeostatic plasticity together stabilize assembly memories; blocking any component fails.
- **Limit:** recurrent assembly paradigm, not continuous pattern-start learning.
- **Idea:** pure-pair vs +triplet vs +homeostasis vs +both across seeds; test whether added mechanisms reduce drift/saturation at low pattern frequency.

**1.5 Vignoud & Robert (2022)** — *Spontaneous dynamics of synaptic weights in stochastic models with pair-based spike-timing-dependent plasticity.* Physical Review E 105:054405. DOI `10.1103/PhysRevE.105.054405`; preprint arXiv:2111.07919 [L1, L9]
- **Gives us:** Markov analysis showing pairing scheme (PA/PNS/PNR) controls long-time weight dynamics; reduced nearest-neighbor can have multiple fixed points and require near-exact parameter balance.
- **Limit:** single synapse, simplified spike model, preprint/analytic idealization.
- **Idea:** compare empirical stationary weight distributions at several pattern frequencies with predicted fixed-point regimes; test whether the 0.5-frequency failure sits near a bifurcation.

**1.6 Akil, Rosenbaum & Josić (2021)** — *Balanced networks under spike-time dependent plasticity.* PLOS Computational Biology 17(5):e1008958. DOI `10.1371/journal.pcbi.1008958`
- **Gives us:** mean-field theory of balanced E/I networks with pairwise STDP; some rules produce a stable manifold of fixed points so final weights depend on initial conditions.
- **Limit:** large recurrent balanced networks, pairwise interactions, timescale separation.
- **Idea:** measure final-weight dispersion across seeds and classify convergence as fixed point vs manifold per pairing scheme.

**1.7 Yang & Doiron (2026)** — *Causal spike timing-dependent plasticity prevents assembly fusion in recurrent networks.* PRX Life 4(1):013011. DOI `10.1103/9nv2-y63v`; arXiv:2501.09296 [L1, L9]
- **Gives us:** causal STDP (pre→post LTP, post→pre LTD) cancels shared-input correlations and keeps overlapping assemblies distinct; acausal STDP fuses above a critical overlap.
- **Limit:** recurrent overlapping-assembly paradigm, not single-neuron repeating-pattern detection.
- **Idea:** overlapping-pattern test (two patterns sharing early/late segments) crossing pairing scheme × Δt=0 tie rule; measure fusion/confusion.

## Lane 2 — Spiking pattern recognition and temporal coding

**2.1 Thorpe, Fize & Marlot (1996)** — *Speed of processing in the human visual system.* Nature 381:520–522. DOI `10.1038/381520a0`
- **Gives us:** foundational evidence for rapid latency / rank-order processing (~150 ms visual categorization).
- **Limit:** ERP timing, not direct spike-order coding.
- **Idea:** add first-spike latency / rank-order readout metrics and test survival across dt and seeds.

**2.2 Masquelier & Thorpe (2007)** — *Unsupervised learning of visual features through spike timing dependent plasticity.* PLOS Computational Biology 3(2):e31. DOI `10.1371/journal.pcbi.0030031`
- **Gives us:** direct precursor; STDP concentrates weights on earliest-spiking afferents and reduces postsynaptic latency, yielding prototypical features.
- **Limit:** simplified feedforward architecture; no numerical sensitivity analysis.
- **Idea:** track latency and earliest-afferent weight-rank diagnostics while sweeping AHP strength and EPSP kernel vs jump.

**2.3 Kheradpisheh, Ganjtabesh, Thorpe & Masquelier (2018)** — *STDP-based spiking deep convolutional neural networks for object recognition.* Neural Networks 99:56–67. DOI `10.1016/j.neunet.2017.12.005`
- **Gives us:** multi-layer STDP + latency coding scales to hierarchical features; ties matter when activations propagate across layers.
- **Limit:** static images, fixed temporal-coding assumptions, heavy compute.
- **Idea:** small two-layer latency-coded STDP test to propagate Δt=0 ties and measure dt latency gap across layers.

**2.4 Saponati & Vinck (2023)** — *Sequence anticipation and spike-timing-dependent plasticity emerge from a predictive learning rule.* Nature Communications 14:4985. DOI `10.1038/s41467-023-40651-w` [L2, L4, L10]
- **Gives us:** local predictive-plasticity rule learns sequences, shifts spikes toward first inputs, shows compressed recall/replay, and reproduces several STDP timing effects.
- **Limit:** not canonical pairwise STDP; not tested on the Masquelier continuous repeating-pattern task.
- **Idea:** seed-matched predictive-plasticity comparator on identical spike trains; compare anticipation latency, onset vs offset spikes, and 0.5-frequency case.

**2.5 Gautam & Kohno (2023)** — *Adaptive STDP-based on-chip spike pattern detection.* Frontiers in Neuroscience 17:1203956. DOI `10.3389/fnins.2023.1203956` [L2, L3, L8]
- **Gives us:** hardware cousin using 4-bit weights, adaptive STDP and asynchronous timing quantized to 10 µs; pattern detection comparable to ideal floating-point simulation on-chip.
- **Limit:** 256 afferents, one pattern, modified STDP, analog soma; not a software replication.
- **Idea:** add 4/8-bit quantized-weight and 10 µs timing arms to the precision/test matrix; separately track false alarms.

**2.6 Vieth & Triesch (2025)** — *Stabilizing sequence learning in stochastic spiking networks with GABA-modulated STDP.* Neural Networks 183:106985. DOI `10.1016/j.neunet.2024.106985`
- **Gives us:** momentary inhibition sets STDP sign/magnitude and stabilizes unsupervised sequence learning and spontaneous replay.
- **Limit:** recurrent sequence setting; not single-neuron pattern detection; abstract-level details not fully checked.
- **Idea:** inhibitory-gain / weight-normalization rescue arm for the pattern-frequency-0.5 failure; report long-run stability (saturation, false alarms).

**2.7 Pokala et al. (2025)** — *A frugal spiking neural network for unsupervised multivariate temporal pattern classification and multichannel spike sorting.* Nature Communications 16:9218. DOI `10.1038/s41467-025-64231-2`
- **Gives us:** tiny low-threshold spiking network with STDP, intrinsic and short-term plasticity classifies continuous overlapping temporal patterns with one spike per pattern; rebound dynamics spike at pattern offset/end.
- **Limit:** special LTS dynamics; no canonical LIF STDP; no systematic dt/event-driven comparison.
- **Idea:** onset vs offset readout comparison; test an LTS-style rebound variant under dt=1e-4 and tie rules.

## Lane 3 — Neuromorphic and event-driven implementation

**3.1 Rudolph & Destexhe (2007)** — *How much can we trust neural simulation strategies?* Neurocomputing 70(10–12):1966–1969. DOI `10.1016/j.neucom.2006.10.138`
- **Gives us:** direct precedent that clock-driven vs event-driven strategy can strongly alter STDP dynamics.
- **Limit:** small 2007-era networks, no modern simulator/pre-registered protocol.
- **Idea:** pre-register simulation-strategy ablation: event-driven reference vs dt sweep; report spike-time error, tie fraction, pattern success.

**3.2 Diehl & Cook (2014)** — *Efficient implementation of STDP rules on SpiNNaker neuromorphic hardware.* IJCNN 2014, 4288–4295. DOI `10.1109/IJCNN.2014.6889876`
- **Gives us:** distributed event-driven STDP with weight error <3% vs double precision; asynchronous hardware is non-deterministic.
- **Limit:** SpiNNaker-specific conference paper; not Masquelier task.
- **Idea:** adopt relative weight-error tolerance as cross-simulator criterion; compare weight trajectories, not only spike counts.

**3.3 Davies et al. (2018)** — *Loihi: a neuromorphic manycore processor with on-chip learning.* IEEE Micro 38(1):82–99. DOI `10.1109/MM.2018.112130359`
- **Gives us:** programmable on-chip plasticity via local traces, finite-precision weights, synaptic delays; hardware plausibility constraints.
- **Limit:** engineering/hardware paper; no pattern-detection task or precision-vs-dt analysis.
- **Idea:** "Loihi-like" mode: quantized integer weights, trace decay, one-step synaptic delay; compare against float STDP.

**3.4 Michaelis, Lehr, Oed & Tetzlaff (2022)** — *Brian2Loihi: an emulator for the neuromorphic chip Loihi using the spiking neural network simulator Brian.* Frontiers in Neuroinformatics 16:1015624. DOI `10.3389/fninf.2022.1015624`
- **Gives us:** update order, integer rounding and stochastic rounding matter: non-plastic neuron/network spikes matched hardware exactly over 100,000 steps; STDP weight error stayed ~0.027 without divergence.
- **Limit:** core Loihi features only; hardware RNG not reproduced; no pattern task.
- **Idea:** optional integer/stochastic-rounding STDP with fixed update schedule; test seeded reproducibility and weight-error trajectories across backends.

**3.5 Lindsey & Aimone (2022)** — *Sequence learning and consolidation on Loihi using on-chip plasticity.* NICE 2022, 70–72. DOI `10.1145/3517343.3517367`; arXiv:2205.00643
- **Gives us:** two-module on-chip sequence learning + replay-like consolidation; STDP time constant controls prediction horizon; handles one-timestep minimum latency explicitly.
- **Limit:** 3-page extended abstract; synthetic sparse patterns; qualitative.
- **Idea:** 2–3-pattern sequence + consolidation arm; compare pair-based vs trace-based STDP and tie/dt effects on prediction horizon.

**3.6 Mo & Tao (2022)** — *EvtSNN: event-driven SNN simulator optimized by population and pre-filtering.* Frontiers in Neuroscience 16:944262. DOI `10.3389/fnins.2022.944262`
- **Gives us:** direct evidence Brian2 spike counts vary with dt (587 at 1.0 ms, 519 at 0.1 ms, 511 at 0.01 ms), while event-driven simulation matches fine-dt count; same-timestep ordering can break winner-take-all.
- **Limit:** conductance LIF/adaptive threshold, custom simulator, not Masquelier neuron.
- **Idea:** count same-step multi-spike events and test whether the pattern-frequency-0.5 failure disappears under event-driven ordering or alternative tie-breaks.

**3.7 Gautam & Kohno (2023)** — see **2.5** (hardware-constraint details apply to this lane too).

## Lane 4 — Learning theory and statistics

**4.1 Kempter, Gerstner & van Hemmen (1999)** — *Hebbian learning and spiking neurons.* Physical Review E 59(4):4498–4514. DOI `10.1103/PhysRevE.59.4498` [L4, L9]
- **Gives us:** slow-time learning ODE from spike correlations with intrinsic normalization of mean weight/output rate and diffusion-like noise spreading.
- **Limit:** Poisson neuron, pair-based, timescale separation; ignores AHP/refractoriness/discrete time.
- **Idea:** log pre-post pairs, compare empirical correlation drift per afferent with predicted drift; test whether 0.5-frequency failure matches correlation signal dropping to diffusion level.

**4.2 Rao & Sejnowski (2001)** — *Spike-timing-dependent Hebbian plasticity as temporal difference learning.* Neural Computation 13(10):2221–2237. DOI `10.1162/089976601750541787`
- **Gives us:** STDP as TD learning for sequence prediction; window shape/latency relates to eligibility trace; anticipation framing for latency shift.
- **Limit:** model-dependent mapping; no repeating-Poisson benchmark or dt analysis.
- **Idea:** offline TD(λ) predictor on same spike trains; compare anticipatory latency and effective eligibility time constant with Brian2 STDP across dt.

**4.3 Toyoizumi, Pfister, Aihara & Gerstner (2005)** — *Generalized Bienenstock–Cooper–Munro rule for spiking neurons that maximizes information transmission.* PNAS 102(14):5239–5244. DOI `10.1073/pnas.0500495102`
- **Gives us:** normative information-maximization rule with voltage-dependent timing and sliding threshold; supports voltage/EPSP-dependent learning.
- **Limit:** Poisson/weak-correlation approximations; single-neuron objective.
- **Idea:** information/discriminability metric (mutual information or pattern-vs-noise response discriminability) to compare dt and EPSP kernel vs jump variants.

**4.4 Aitchison et al. (2021)** — *Synaptic plasticity as Bayesian inference.* Nature Neuroscience 24(4):565–571. DOI `10.1038/s41593-021-00809-5`
- **Gives us:** weights as posterior representations; uncertainty-dependent learning rates; variability in PSP sizes; falsifiable predictions.
- **Limit:** not spike-timing sequence model; heavier than pair-based STDP.
- **Idea:** tractable two-state (pattern present/absent) Bayesian posterior baseline; compare log-odds trajectories with STDP weights across pattern frequencies.

**4.5 Saponati & Vinck (2023)** — see **2.4**.
**4.6 Song, Miller & Abbott (2000)** — see **1.2**.

**4.7 Bell, Duffy & Fairhall (2024)** — *Discovering plasticity rules that organize and maintain neural circuits.* Advances in Neural Information Processing Systems 37:40732–40751. DOI `10.52202/079017-1288`
- **Gives us:** meta-learned local rules; without perturbation finds a temporally asymmetric Oja generalization; with synaptic turnover incorporates homeostasis and maintains sequences better.
- **Limit:** task-specific fitness, high meta-learning cost, not pair-based STDP.
- **Idea:** perturbation suite (weight noise/turnover/silencing) with deterministic seeds and a sequence-fidelity metric; compare additive STDP, weight-dependent STDP, and asymmetric Oja baseline.

## Lane 5 — Cognitive science of sequence and statistical learning

**5.1 Saffran, Aslin & Newport (1996)** — *Statistical learning by 8-month-old infants.* Science 274(5294):1926–1928. DOI `10.1126/science.274.5294.1926`
- **Gives us:** rapid segmentation of continuous input from transitional probabilities alone — single-neuron analogue of Masquelier's pattern start.
- **Limit:** behavioural preference only, no neural mechanism.
- **Idea:** "segmentation readout": probe latency/response to pattern onset vs interior transitions and test tracking of transitional probability across stream statistics.

**5.2 Durrant, Taylor, Cairney & Lewis (2011)** — *Sleep-dependent consolidation of statistical learning.* Neuropsychologia 49(5):1322–1331. DOI `10.1016/j.neuropsychologia.2011.02.015`
- **Gives us:** sleep/nap improves recognition of probabilistic tone structure, correlating with slow-wave sleep.
- **Limit:** correlational PSG–behaviour; replay not measured.
- **Idea:** post-training "consolidation" block: decay/no-input/replay epochs; test weight retention and generalization to novel conforming sequences.

**5.3 Lisman & Jensen (2013)** — *The theta-gamma neural code.* Neuron 77(6):1002–1016. DOI `10.1016/j.neuron.2013.03.007`
- **Gives us:** theta-nested gamma subcycles code ordered items; temporal-coding framework for sequence order.
- **Limit:** theoretical synthesis; mostly hippocampal/rodent evidence; coding scheme debated.
- **Idea:** optional theta-gamma input generator (gamma bursts nested at theta phases); sweep phase jitter/dt to test whether pattern detection exploits subcycle timing.

**5.4 Liu, Dolan, Kurth-Nelson & Behrens (2019)** — *Human replay spontaneously reorganizes experience.* Cell 178(3):640–652.e14. DOI `10.1016/j.cell.2019.06.012`
- **Gives us:** replay is time-compressed, structured by learned rules rather than raw experience, can reverse after reward, and shows position/identity code ~50 ms before sensory code.
- **Limit:** fMRI decoding proxy; small lab task.
- **Idea:** reverse-order and rule-consistent order probes as negative/positive controls for learned STDP weights.

**5.5 Kalm & Norris (2021)** — *Sequence learning recodes cortical representations instead of strengthening initial ones.* PLOS Computational Biology 17(5):e1008969. DOI `10.1371/journal.pcbi.1008969`
- **Gives us:** associative learning has limited capacity for overlapping sequences; recoding/chunking explains neural data better.
- **Limit:** fMRI pattern similarity; recoding inferred via model comparison.
- **Idea:** overlapping-pattern capacity experiment with one STDP neuron trained on patterns sharing subsequences; measure interference and whether weights recode around pattern onsets.

**5.6 Daume et al. (2024)** — *Control of working memory by phase–amplitude coupling of human hippocampal neurons.* Nature 629(8011):393–401. DOI `10.1038/s41586-024-07309-z`
- **Gives us:** human single-neuron evidence for theta-gamma PAC and "PAC neurons"; concrete BCI-relevant phase-amplitude target.
- **Limit:** clinical intracranial sample; working memory not sequence learning; correlational.
- **Idea:** add PAC modulation-index test (output spike timing vs theta phase × gamma amplitude) under theta-gamma modulated pattern inputs.

**5.7 Tacikowski, Kalender, Ciliberti & Fried (2024)** — *Human hippocampal and entorhinal neurons encode the temporal structure of experience.* Nature 635(8037):160–167. DOI `10.1038/s41586-024-07973-1`
- **Gives us:** human single neurons incidentally encode transition-probability graph structure; population structure relates to upcoming-stimulus probability and replay-like trajectories.
- **Limit:** few clinical patients; passive task; replay inferred from population activity.
- **Idea:** graph-reconstruction readout: map learned STDP weights onto stimulus transition probabilities and correlate with transition structure/frequency in single-pass streams.

## Lane 6 — Numerical methods and simulator reproducibility

**6.1 Brette et al. (2007)** — *Simulation of networks of spiking neurons: a review of tools and strategies.* Journal of Computational Neuroscience 23(3):349–398. DOI `10.1007/s10827-007-0038-6`
- **Gives us:** clock-driven 0.1 ms simulation of STDP changed mean firing rate ~10% vs event-driven and converged only near 0.001 ms; weight distributions and individual synapse signs can flip with temporal precision.
- **Limit:** 2007-era tools; specific setup not a systematic modern benchmark.
- **Idea:** use identical frozen spike trains and RNG stream across simulators; count STDP sign/weight flips within |Δt| ≲ dt as dt shrinks toward event-driven reference.

**6.2 Morrison, Straube, Plesser & Diesmann (2007)** — *Exact subthreshold integration with continuous spike times in discrete-time neural network simulations.* Neural Computation 19(1):47–79. DOI `10.1162/neco.2007.19.1.47`
- **Gives us:** exact integration of linear subthreshold dynamics between grid points + interpolated off-grid spike times; combines event-driven single-neuron precision with time-driven scheduling.
- **Limit:** requires linear subthreshold dynamics and minimum delay; nontrivial to retrofit into Brian2.
- **Idea:** diagnostic comparing grid-locked spikes with linearly interpolated threshold-crossing times; test whether gap to event-driven shrinks with alpha-kernel EPSP ODE.

**6.3 Morrison, Diesmann & Gerstner (2008)** — see **1.1**.

**6.4 Henker, Partzsch & Schüffny (2012)** — *Accuracy evaluation of numerical methods used in state-of-the-art simulators for spiking neural networks.* Journal of Computational Neuroscience 32(2):309–326. DOI `10.1007/s10827-011-0353-9`
- **Gives us:** separates subthreshold integration error from spike detection/propagation timing error; simulation artefacts can alter STDP.
- **Limit:** older simulators/fixed-step focus; analytic reference limited to simple models.
- **Idea:** deterministic analytic-reference test reporting (a) subthreshold integration error vs dt and (b) spike-time quantization error separately for kernel vs instantaneous EPSP.

**6.5 Stimberg, Brette & Goodman (2019)** — *Brian 2, an intuitive and efficient neural simulator.* eLife 8:e47314. DOI `10.7554/eLife.47314`
- **Gives us:** Brian2 semantics for clocks/scheduling, event-driven equations, integration methods, generated code; supports deterministic-seed and standalone checks.
- **Limit:** simulator paper, not STDP numerical sensitivity or cross-simulator equivalence.
- **Idea:** make generated code and scheduling inspectable artifacts; test bitwise run-to-run equality with fixed seeds and same-step pre/post tie handling.

**6.6 Stapmanns et al. (2021)** — *Event-based update of synapses in voltage-based learning rules.* Frontiers in Neuroinformatics 15:609147. DOI `10.3389/fninf.2021.609147`
- **Gives us:** event-based algorithms for voltage-history learning rules (Clopath, Urbanczik–Senn) in NEST; shows where event-driven exactness breaks down for voltage-dependent rules (relevant to AHP/voltage-dependent extensions).
- **Limit:** NEST-specific, hybrid time-driven neurons/event-driven synapses; performance not accuracy study.
- **Idea:** for AHP/voltage extensions, implement trace-only event-driven vs time-driven voltage-history variant; test agreement as dt→0 and cost–accuracy trade-off.

**6.7 Plesser (2024)** — *Commentary: accelerating spiking neural network simulations with PymoNNto and PymoNNtorch.* Frontiers in Neuroinformatics 18:1446620. DOI `10.3389/fninf.2024.1446620`
- **Gives us:** forward Euler on LIF effectively changes τ and C (10.5 ms/1.05 pF vs 10 ms/1 pF); audit reports STDP event-count discrepancies in NESTML and up to seven STDP events where at most three expected in some Brian2 synapses.
- **Limit:** commentary on one benchmark plus brief code audit; no ANNarchy/GeNN/NEURON.
- **Idea:** deterministic STDP event-count regression test per synapse/pair; "define precision before comparing"; test whether dt=1e-4 merely shifts effective parameters.

## Lane 7 — Replication science and open publishing

**7.1 ReScience C author guidelines** — ReScience C editorial board (living document, accessed 2026-12-17). https://resciencec.readthedocs.io/en/latest/submitting.html and https://rescience.github.io/edit
- **Gives us:** article types (Replication / Reproduction report / Letter), public git + Markdown article, open GitHub review, reviewers run code; failed replications accepted with extra scrutiny; novelty not judged.
- **Limit:** living editorial guidance, not empirical evidence.
- **Idea:** structure submission as ReScience C Replication + separately labelled extension; include paper-vs-code ambiguity table and fast reviewer smoke test.

**7.2 Rougier, Hinsen, Alexandre et al. (2017)** — *Sustainable computational science: the ReScience initiative.* PeerJ Computer Science 3:e142. DOI `10.7717/peerj-cs.142`
- **Gives us:** rationale for open review + code-as-scholarship; 17 mostly computational-neuroscience replications; value is original+replication pair.
- **Limit:** early self-report; acknowledged successful-replication bias.
- **Idea:** add explicit "what the replication adds beyond the original" box and archive tagged release with Zenodo DOI.

**7.3 Miłkowski, Hensel & Hohol (2018)** — *Replicability or reproducibility? On the replication crisis in computational neuroscience and sharing only relevant detail.* Journal of Computational Neuroscience 45(3):163–172. DOI `10.1007/s10827-018-0702-z`
- **Gives us:** distinguishes model replicability (rerun original code/data) from model reproducibility (rebuild without original code); code referenced in only ~37–40% of audited articles.
- **Limit:** conceptual/opinion plus small non-random audit.
- **Idea:** pre-declare a "relevant detail" list (dt, EPSP kernel, Δt=0 tie rule, AHP, seed, pattern frequency) and run two-tier comparison: paper-only clean-room vs code-informed.

**7.4 Monks et al. (2019)** — *Strengthening the reporting of empirical simulation studies: introducing the STRESS guidelines.* Journal of Simulation 13(1):55–67. DOI `10.1080/17477778.2018.1442155`
- **Gives us:** reporting checklists (20 items) for simulation studies across fields.
- **Limit:** OR/management-science focus; reporting quality ≠ correctness; not validated for neural simulations.
- **Idea:** build a "STRESS-STDP" supplementary table/pre-registration form auto-filled from Brian2 config.

**7.5 Appukuttan & Davison (2022)** — *Reproducing and quantitatively validating a biologically-constrained point-neuron model of CA1 pyramidal cells.* Frontiers in Integrative Neuroscience 16:1041423. DOI `10.3389/fnint.2022.1041423`
- **Gives us:** blueprint for independent reimplementation + quantitative cross-simulator validation (Brian2/NEURON) with SciUnit/EBRAINS; missing article parameters forced borrowing from code.
- **Limit:** single-cell model, two simulators, discrepancies unresolved.
- **Idea:** port SciUnit-style validation to STDP with pre-registered equivalence tolerances for latency/selection metrics across Brian2, ANNarchy, NEST.

**7.6 Zajzon, Duarte & Morrison (2023)** — *Toward reproducible models of sequence learning: replication and analysis of a modular spiking network with reward-based learning.* Frontiers in Integrative Neuroscience 17:935177. DOI `10.3389/fnint.2023.935177`
- **Gives us:** model for framing replication+extension: clean-room reimplementation in NEST, sensitivity/scaling analyses, connectivity ablations; paper-code mismatches required author corrections.
- **Limit:** one model/simulator pair; largely qualitative; extensions model-specific.
- **Idea:** mirror three-part structure: clean-room Brian2 replication; numerical/parameter sensitivity audit; pre-registered AHP/cross-simulator extensions, clearly separated.

**7.7 Guilloteau et al. (2024)** — *Longevity of artifacts in leading parallel and distributed systems conferences: a review of the state of the practice in 2023.* ACM REP '24, 121–133. DOI `10.1145/3641525.3663631`
- **Gives us:** artifact badges certify now, not later; proposes badge based on source code, experimental setup, software environment.
- **Limit:** systems conferences, review not execution study, badge untested.
- **Idea:** ship "longevity bundle": pinned environment/container, OS/hardware notes, seeds, one-command smoke test, expected-output hashes/tolerances, CI on pinned + current Brian2.

## Lane 8 — Novelty audit and prior ports

**8.1 Masquelier, Guyonneau & Thorpe (2008)** — *Spike timing dependent plasticity finds the start of repeating patterns in continuous spike trains.* PLoS ONE 3(1):e1377. DOI `10.1371/journal.pone.0001377`
- **Gives us:** originating model; specification baseline.
- **Limit:** implementation ambiguities (EPSP convention, ties, integration).
- **Idea:** turn every ambiguous modelling choice into a pre-registered variant.

**8.2 Hathway & Goodman (2018)** — *[Re] Spike timing dependent plasticity finds the start of repeating patterns in continuous spike trains.* ReScience C 4(1):#6. DOI `10.5281/zenodo.1327348` (DataCite-verified); https://github.com/ReScience-Archives/Hathway-Goodman-2018
- **Gives us:** direct methodological ancestor; Brian 2.1.2/Numba replication; review notes Δt=0 mean-LTP/LTD variant finds pattern earlier.
- **Limit:** pinned old stack; no deterministic seeds/cross-simulator/pre-registered numerical suite.
- **Idea:** clean-room rebuild + fixed seeds + golden tests + pre-registered Δt=0 factor.

**8.3 Masquelier & Kheradpisheh (2018)** — *Optimal localist and distributed coding of spatiotemporal spike patterns through STDP and coincidence detection.* Frontiers in Computational Neuroscience 12:74. DOI `10.3389/fncom.2018.00074`; arXiv:1803.00447
- **Gives us:** analytical SNR and multi-pattern capacity (one neuron learned ~40 patterns); optimality benchmarks.
- **Limit:** threshold-free LIF theory, homogeneous Poisson, single neuron.
- **Idea:** compare simulated latency/selectivity with SNR predictions; test optimality regions across simulators.

**8.4 Date et al. (2023)** — *SuperNeuro: a fast and scalable simulator for neuromorphic computing.* ICONS '23. DOI `10.1145/3589737.3606000`; software https://github.com/ORNL/superneuroabm (live; includes `examples/masquelier_2008/run_experiment_hg.py`)
- **Gives us:** modern GPU/agent-based simulator with explicit Masquelier 2008 / Hathway–Goodman LIF example at dt=0.1 ms.
- **Limit:** example script, not peer-reviewed replication; GPU stack; no cross-simulator equivalence.
- **Idea:** optional third/fourth backend in cross-simulator harness; compare LIF/SRM paths against Brian2/event-driven code.

**8.5 Gautam & Kohno (2023)** — see **2.5**.

**8.6 Feiler, Neftci & Bouhadjar (2024)** — *Unsupervised learning of spatio-temporal patterns in spiking neuronal networks.* ICONS 2024. DOI `10.1109/ICONS62911.2024.00062`; arXiv:2410.08637 [from citation trail]
- **Gives us:** adjacent recent work on unsupervised STDP-like spatio-temporal pattern learning in spiking networks.
- **Limit:** adjacency flagged by novelty lane; full details not reviewed here.
- **Idea:** check overlap with our extension design before claiming novelty.

**8.7 Danesh & Valizadeh (2026)** — *How the shape of the STDP window lets one neuron learn repeating spike patterns.* arXiv:2612.04176 (submitted 2 Dec 2026)
- **Gives us:** closed-form theory + event-driven exact simulator reproducing 2008 setting (15/20 seeds selective in 600 s); predicts integrated stretch t* = τm ln[ρ/(ρ−1)] (median 8% error), latency drift via growth zone G, margin, three-phase STDP window, frequency floor/capacity.
- **Limit:** preprint; own exact event-driven code and modified STDP windows; does not cite Brian/NEST/ANNarchy, clock-driven discretization, Hathway–Goodman, or determinism.
- **Idea:** use t*/drift formulas as pre-registered analytic oracles and test whether they survive clock-driven dt=1e-4 and cross-simulator implementations.

**8.8 mehranfaraji (2024)** — *STDP-Finds-Start-of-Patterns* (GitHub repo, live; created Apr 2024). https://github.com/mehranfaraji/STDP-Finds-Start-of-Patterns
- **Gives us:** lightweight Numba SRM reimplementation with YAML parameters (dt, pattern length/frequency, tripling, continuous mode).
- **Limit:** no license, no archived release, minimal docs, defaults dt=0.001 not continuous dt=1e-4; no peer review.
- **Idea:** benchmark SRM/Numba path against our clean-room Brian2 variants and document discrepancies.

**Novelty snapshot (search-bounded, from lane 8):**
- Masquelier et al. (2008) has ~381 citing works (OpenAlex, Dec 2026; 191 from 2019–2026); Hathway & Goodman (2018) has only ~2 recorded citations.
- Still open: a peer-reviewed, deterministic, cross-simulator equivalence audit across Brian2 (dt=1e-4 + event-driven), ANNarchy and NEST; separating biological/model effects vs numerical artifacts for the review phenomena; pre-registered protocol with fixed seeds and archived fixtures; external tests of Danesh & Valizadeh predictions.
- Modern ports are fragmented: SuperNeuro example script (GPU), unlicensed Numba SRM notebooks — no comparative validation.

---

# Part II — Supportive fields

## Lane 9 — Dynamical systems and statistical physics of plasticity

**9.1 Kempter, Gerstner & van Hemmen (1999)** — see **4.1** (drift–diffusion framing).

**9.2 Rubin, Lee & Sompolinsky (2001)** — *Equilibrium properties of temporally asymmetric Hebbian plasticity.* Physical Review Letters 86:364–367. DOI `10.1103/PhysRevLett.86.364`
- **Gives us:** Fokker–Planck analysis: equilibrium weight distributions are highly sensitive to how weight bounds are imposed; multiplicative rule yields rate-invariant distributions; synchrony modulates weights smoothly.
- **Limit:** single-synapse idealization; no network pattern task.
- **Idea:** convention-sensitivity grid: hard vs soft bounds × Δt=0 tie rule × dt=1e-4 vs event-driven; compare weight histograms and rate invariance.

**9.3 Fusi, Drew & Abbott (2005)** — *Cascade models of synaptically stored memories.* Neuron 45:599–611. DOI `10.1016/j.neuron.2005.02.001`
- **Gives us:** multistate cascade synapses combine high storage with long retention; argues for multiple synaptic states over wide timescales.
- **Limit:** abstract synapse model; no spiking STDP network.
- **Idea:** weight-histogram multimodality/retention analysis across seeds; optionally test discrete multi-state synapse variant vs continuous weights.

**9.4 Vignoud & Robert (2022)** — see **1.5** (long-time pair-based STDP dynamics; mean-field can miss pairing effects).

**9.5 Yang & La Camera (2024)** — *Co-existence of synaptic plasticity and metastable dynamics in a spiking model of cortical circuits.* PLOS Computational Biology 20:e1012220. DOI `10.1371/journal.pcbi.1012220`
- **Gives us:** local plasticity self-tunes weights near an instability where memories reactivate spontaneously yet remain stable; remapping possible.
- **Limit:** specific clustered recurrent architecture/rule; not feedforward STDP pattern detection.
- **Idea:** measure stability margin around learned weights (perturb weights/activity; recovery vs remapping); test whether frequency-0.5, dt=1e-4 failure corresponds to crossing boundary.

**9.6 Stubenrauch, Auer, Kempter & Lindner (2026)** — *Stochastic synaptic dynamics under learning.* PRX Life 4:023006. DOI `10.1103/r21z-29nv`; arXiv:2508.13846
- **Gives us:** analytic drift/diffusion per episode from one STDP synapse including spike-time cross-correlations; rate-only theories overestimate capacity in sparse coding.
- **Limit:** supervised episode setup; additive potentiation + multiplicative depression; not unsupervised pattern detection.
- **Idea:** seed-ensemble analysis (20–50 seeds) with drift/diffusion curves and memory decay; test whether firing-rate-only predictions fail near pattern frequency 0.5.

**9.7 Yang & Doiron (2026)** — see **1.7** (causal vs acausal STDP and assembly fusion).

## Lane 10 — Neighbouring brain theories and frameworks

**10.1 Saponati & Vinck (2023)** — see **2.4** (predictive learning rule alternative).

**10.2 Frémaux & Gerstner (2016)** — *Neuromodulated spike-timing-dependent plasticity, and theory of three-factor learning rules.* Frontiers in Neural Circuits 9:85. DOI `10.3389/fncir.2015.00085`
- **Gives us:** eligibility traces bridge millisecond spike pairing to delayed neuromodulation (reward/novelty gates plasticity).
- **Limit:** review/theory, no benchmark implementation.
- **Idea:** third-factor gate (surprise or reward) multiplying STDP updates; test whether it rescues 0.5-frequency learning.

**10.3 Bellec et al. (2020)** — *A solution to the learning dilemma for recurrent networks of spiking neurons.* Nature Communications 11:3625. DOI `10.1038/s41467-020-17236-y`
- **Gives us:** e-prop links local eligibility traces to top-down learning signals; reward-based e-prop supports online RL; adaptive thresholds interact with learning traces.
- **Limit:** requires surrogate gradients/top-down feedback; not strictly local; slower than BPTT.
- **Idea:** log eligibility traces alongside AHP variables in Brian2; run delayed-reward gate test on detected patterns.

**10.4 Haga & Fukai (2018)** — *Dendritic processing of spontaneous neuronal sequences for single-trial learning.* Scientific Reports 8:15166. DOI `10.1038/s41598-018-33513-9`
- **Gives us:** two-compartment CA3 model: proximal dendrite-soma preplay + distal nonlinear compartment matching yields single-trial sequence learning and stability.
- **Limit:** specialized CA3 architecture relying on pre-existing preplay; not single-neuron STDP.
- **Idea:** two-compartment Brian2 variant; test filtered dendritic EPSPs vs instantaneous jump and AHP on jitter tolerance.

**10.5 Wei et al. (2020)** — *Stimulation augments spike sequence replay and memory consolidation during slow-wave sleep.* Journal of Neuroscience 40(4):811–824. DOI `10.1523/JNEUROSCI.1427-19.2019`
- **Gives us:** thalamocortical wake/SWS network with STDP; cueing before Down→Up transitions maximizes replay and forward strengthening, but strong memory can interfere with weak ones.
- **Limit:** large tuned network, short simulated SWS, hand-designed sequences.
- **Idea:** post-training replay block (pattern/onset cue, low noise, reduced STDP) to test whether weak 0.5-frequency runs consolidate.

**10.6 N'dri et al. (2026)** — *Predictive Coding Light+: learning to predict visual sequences with spike timing-dependent plasticity and synaptic delays.* arXiv:2605.12732 (preprint, May 2026)
- **Gives us:** delayed recurrent STDP retains recent information, predicts future inputs, fills in missing input, reproduces visual-cortex sequence findings.
- **Limit:** unreviewed preprint; visual/gesture tasks, not continuous Poisson patterns.
- **Idea:** heterogeneous delays + recurrent links + missing-spike completion test; check whether delays shrink dt=1e-4 latency gap.

---

# Part III — New ways to think about it (synthesis)

1. **Pairing scheme as a causal-graph prior.** RNN learns sparse consecutive edges; ATA learns transitive shortcuts across pattern positions; causal vs acausal pairing decides whether overlapping patterns stay separable or fuse [1.1, 1.7]. Test both onset detection and overlapping-pattern separation rather than only accuracy.
2. **The simulator is the experimental variable.** Clock-driven vs event-driven strategy can change STDP outcomes ("severe/drastic" differences; 10% rate shift; spike-count drift with dt) [3.1, 3.6, 6.1]. Use an event-driven reference and a dt sweep; count same-step multi-spike events and ties.
3. **dt as parameter perturbation, not just error.** Forward Euler effectively shifts τ and C of a LIF neuron (Plesser 2024: 10.5 ms/1.05 pF instead of 10 ms/1 pF) [6.7]. Ask whether the dt=1e-4 latency gap / 0.5-frequency failure is the *same* model with shifted parameters or a genuinely different dynamical regime.
4. **Tie handling (Δt=0) is a model choice, not a numerical footnote.** On a grid Δt=0 is common, not measure-zero; pre-register `pre_post` / `mean_ltp_ltd` / `no_op` and a sub-dt jitter invariance test; count pair events per synapse [6.3, 6.7]. Report tie rate alongside latency.
5. **Drift–diffusion and phase diagrams instead of one failing point.** Treat each seed as a stochastic path: estimate drift/variance of Δw per pattern (Kempter 1999; Stubenrauch 2026), map pattern frequency × dt with an order parameter (pattern-template overlap), seed-to-seed variance ("susceptibility"), and convergence time [9.1–9.7]. The 0.5-frequency failure becomes a phase boundary; look for critical slowing down.
6. **Equilibrium class and stability margin.** Judge learning outcomes as fixed point vs stable manifold vs near-instability metastability (Akil et al. 2021; Yang & La Camera 2024); measure perturbation recovery/remapping and final-weight dispersion across seeds [1.6, 9.5].
7. **Predictive / anticipatory framing.** Reframe latency shift as sequence prediction rather than a kernel artifact (Rao & Sejnowski 2001; Saponati & Vinck 2023). Add predictive-learning and TD baselines on identical input; score anticipation latency, first-spike latency/rank-order readout, onset vs offset spikes [2.1, 2.4, 2.7, 4.2, 10.1, 10.6].
8. **From pattern detection to segmentation, capacity and consolidation.** Treat the neuron as a statistical segmenter (transitional-probability readout), test overlapping-pattern capacity/chunking (Kalm & Norris 2021), and add replay/decay blocks (Durrant 2011; Liu 2019; Wei 2020) to distinguish learning failure from consolidation failure [5.1–5.7, 10.5].
9. **Theta-gamma / phase-amplitude coupling as a concrete bridge.** Gamma bursts nested at theta phases; measure PAC modulation index of output spikes vs theta phase × gamma amplitude (Lisman & Jensen 2013; Daume 2024; Tacikowski 2024). This links the STDP model to human single-neuron findings and to the user's BCI/theta-gamma interest [5.3, 5.6, 5.7].
10. **Hardware-aware perturbation ladder.** Move from float/dt=1e-4 → 4–8-bit weights + stochastic rounding + 10 µs or one-step timing → analog-like noise; adopt relative weight-error tolerance (~3% from SpiNNaker; ~0.027 in Brian2Loihi) and one-spike-per-pattern readouts [2.5, 3.2–3.5, 2.7]. Locate the resolution cliff rather than one pass/fail.
11. **Bayesian / information-theoretic and Oja alternatives.** Compare STDP weights against a Bayesian posterior log-odds (Aitchison 2021), an information-maximization BCM rule (Toyoizumi 2005), and a temporally asymmetric Oja baseline (Bell 2024). If an alternative learns at 0.5 frequency where pair-based STDP fails, the failure is an objective mismatch, not a simulator bug [4.3–4.7].
12. **Reproducibility as a scientific result.** Two-tier replication (paper-only clean-room vs code-informed), equivalence bounds instead of binary same/different, frozen input spike trains shared across simulators, provenance card + longevity bundle (pinned env, seeds, smoke test, expected hashes), and a failure/obstacle atlas with minimal reproducers [7.1–7.7]. Also use Danesh & Valizadeh (2026) closed forms as external analytic oracles [8.7].

---

# Part IV — Candidate extension experiments / open-source ideas

Select 2–3 per scope ceiling; all are written as reduced-preset-first (not full 100-rep sweeps). Map to existing plan experiments E1–E3 before adding.

| ID | Candidate idea | Lanes | What it tests | Reduced-preset readout | Possible outcome |
|---|---|---|---|---|
| C1 | **Numerical phenotype factorial**: dt (1e-4, 1e-5, 1e-6, event-driven exact reference) × EPSP kernel/jump × tie rule (pre_post / mean_ltp_ltd / no_op) × AHP on/off | 3, 6, 8 | Which review findings (latency gap, frequency-0.5 failure) are numerical artifacts vs model effects; tie-rate and STDP event counts | Success, latency, weight histogram, tie/multi-spike counts, analytic alpha-kernel error | Positive or negative mechanism attribution |
| C2 | **Phase diagram + drift–diffusion across seeds**: pattern frequency 0.05–0.5 × dt; 20+ deterministic seeds | 1, 9, 4 | Locate failure boundary; measure order parameter, seed susceptibility, convergence time, critical slowing down; compare with Markov/drift theory | Per-run summary + order parameter vs frequency/dt | Phase boundary; whether 0.5 failure is bifurcation/aliasing |
| C3 | **Overlapping-pattern capacity & causality audit**: 2–3 patterns sharing early/late subsequences; pairing × tie rule | 1, 2, 5, 9 | Whether ATA/repeated ties fuse patterns (Yang & Doiron) and whether learned weights recode around onsets (Kalm & Norris) | Cosine similarity/overlap matrix, interference index, selective latency | Capacity limit; tie-rule effect on separability |
| C4 | **Predictive vs STDP comparator + onset/offset readout**: canonical STDP vs predictive-plasticity rule vs TD(λ)/Oja baseline on identical spikes | 2, 4, 10 | Whether latency shift is prediction; onset vs offset spike preference; missing-spike fill-in with delays | First-spike latency/rank-order, anticipation error, missing-spike completion | Alternative mechanism or STDP advantage |
| C5 | **Rescue-the-0.5-failure stability suite**: weight-dependent soft bounds, triplet/homeostatic, GABA-modulated inhibition, third-factor gate, post-training replay block | 1, 2, 4, 10 | Which stability/consolidation mechanism (if any) rescues low-frequency learning | Success/latency/false-alarm/weight-saturation across seeds | Positive rescue or informative negative |
| C6 | **Theta-gamma PAC stress test**: gamma bursts nested at theta phases; swept phase jitter and dt; output modulation index | 5 | Whether pattern detection exploits subcycle timing; BCI-relevant phase-amplitude metric | PAC modulation index, hit/false-alarm by theta phase | Positive/negative coupling effect |
| C7 | **Hardware-constraint perturbation ladder**: float → 4/8-bit weights → stochastic rounding → 10 µs timing quantization / one-step delay | 2, 3 | Locate resolution cliff; compare with reported ~3% weight tolerance and Brian2Loihi update-order effects | Success rate, weight error vs float, false alarms | Precision threshold / hardware plausibility claim |
| C8 | **Cognitive readout suite**: transitional-probability segmentation readout; reverse-order/rule-consistent probes; weight-graph reconstruction | 5 | Whether model captures statistical segmentation and sequence graph structure seen in human single-neuron studies | Response/latency vs transition probability; graph similarity | Interpretable cognitive alignment |
| C9 | **Cross-simulator conformance + provenance card**: identical frozen spikes across Brian2/ANNarchy/NEST/SuperNeuro; equivalence bounds; config-hash manifests; container/smoke test | 6, 7, 8 | Whether model is simulator-independent; reproducibility package longevity; two-tier clean-room vs code-informed gap | Equivalence intervals, diff sheet, one-command rerun | Core methodological contribution |
| C10 | **Analytic oracle checks**: Danesh & Valizadeh t* formula/growth zone/margin; Kempter drift–diffusion predictions | 8, 9, 4 | Whether external closed forms predict Brian2 clock-driven behavior and where they break | Predicted vs observed t*, drift zero-crossing | Validation or boundary condition |

---

# Part V — Open issues / caveats

- **Verification scope:** identifiers were verified; most full texts were not read in detail. Numbers quoted (e.g., Plesser's τ/C shift, EvtSNN spike counts, Gautam & Kohno success rates, Danesh & Valizadeh t*) are as reported by the papers/agent summaries — confirm methods/context before citing as our results.
- **Recent preprints:** Danesh & Valizadeh (2026) and N'dri et al. (2026) are unreviewed preprints; Feiler et al. (2024) was only flagged by the novelty lane without full review.
- **Novelty claims are search-bounded:** OpenAlex/GitHub snippets checked 2026-12-17; unauthenticated GitHub code search was unavailable (grep.app used partially). SuperNeuro's example script and mehranfaraji's SRM notebooks exist but were not executed here.
- **Hardware findings** (Loihi/SpiNNaker/CMOS chip) are task- and architecture-specific; transfer to the Masquelier LIF/RNN setting needs re-validation.
- **Causal ordering note:** sources tagged `[Lx]` across lanes are the same paper; deduplicated matrix entries are intentional (e.g., Vignoud & Robert 2022 = arXiv:2111.07919; Yang & Doiron 2026 = arXiv:2501.09296; Saponati & Vinck 2023 in lanes 2/4/10).
- **What this note is not:** not a manuscript draft, not a final experiment selection, not independent verification of full text/code; see `03` draft and `02` claim ledger for the full 88-record corpus and plan-controlled Phase A workflow.
