# Reading Notes — Masquelier, Guyonneau & Thorpe (2008)

**Status:** Phase A reading note · source retrieved and DOI verified 2026-12-17.
**Anchor convention:** all page numbers refer to the 9-page PLOS ONE printable PDF (download URL in [[#Verified sources]]); section names follow the article.

## Bibliographic record

**Full citation:** Masquelier T, Guyonneau R, Thorpe SJ (2008). *Spike Timing Dependent Plasticity Finds the Start of Repeating Patterns in Continuous Spike Trains*. **PLoS ONE** 3(1): e1377. Published 2 January 2008. DOI: [10.1371/journal.pone.0001377](https://doi.org/10.1371/journal.pone.0001377). PMCID: [PMC2147052](https://pmc.ncbi.nlm.nih.gov/articles/PMC2147052/); PMID: 18167538. (p. 1)

**Authors and affiliations:** Timothée Masquelier (1,2), Rudy Guyonneau (1,2), Simon J. Thorpe (1,2). (1) Centre de Recherche Cerveau et Cognition, Université Toulouse 3, CNRS, Faculté de Médecine de Rangueil, Toulouse, France; (2) SpikeNet Technology SARL, Prologue 1 La Pyrénéenne, Labège, France. (p. 1)

**Article metadata:** Research Article, Public Library of Science; 9 pages in the printable PDF; Crossref records the licence as [CC BY 4.0](http://creativecommons.org/licenses/by/4.0/). (Crossref record; p. 1)

**DOI verification — `VERIFIED DOI (2026-12-17)`**

- **Crossref** (`api.crossref.org/works/10.1371/journal.pone.0001377`, retrieved 2026-12-17): title matches verbatim; authors match Timothée Masquelier, Rudy Guyonneau, Simon J. Thorpe; container *PLoS ONE*; volume 3, issue 1, page e1377; published online 2008-01-02; publisher Public Library of Science.
- **doi.org redirect** (`https://doi.org/10.1371/journal.pone.0001377`, retrieved 2026-12-17): resolved after 3 redirects to `https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0001377` with HTTP 200.

**Download provenance (2026-12-17):** PLOS ONE printable PDF (`type=printable`, 9 pages), PLOS HTML article page, and Europe PMC full-text XML (`PMC2147052`); equation images `e001`–`e005` and figure 7 image were read from the PLOS ONE article endpoints. The paper states simulations used MATLAB R14 (Mathworks 2005) and that source code was available from the authors upon request. (p. 7)

## Model

Sources: Materials and Methods → Leaky Integrate and Fire (LIF) neuron and Spike Timing Dependent Plasticity (pp. 8–9); simulation overview (p. 2); STDP/weight dynamics described in Results (p. 3). The network has **2,000 excitatory afferents** and **one postsynaptic neuron**, simulated for **450 s**. (p. 2)

### Neuron: Gerstner's Spike Response Model (SRM) for the LIF neuron

The paper models the LIF neuron with event-driven SRM kernels rather than integrating a membrane-potential ODE. (p. 8)

**Presynaptic EPSP kernel** (p. 8, equation image `e001`):

$$\varepsilon(t-t_j)=K\left[\exp\left(-\frac{t-t_j}{\tau_m}\right)-\exp\left(-\frac{t-t_j}{\tau_s}\right)\right]\cdot\Theta(t-t_j)$$

**Heaviside function** (p. 8, equation image `e002`):

$$\Theta(s)=\begin{cases}1 & \text{if } s\ge 0\\ 0 & \text{if } s<0\end{cases}$$

**Postsynaptic afterpotential kernel** (p. 8, equation image `e003`):

$$\eta(t-t_i)=T\left(K_1\exp\left(-\frac{t-t_i}{\tau_m}\right)-K_2\left[\exp\left(-\frac{t-t_i}{\tau_m}\right)-\exp\left(-\frac{t-t_i}{\tau_s}\right)\right]\right)\cdot\Theta(t-t_i)$$

**Membrane potential** (p. 8, equation image `e004`):

$$p(t)=\eta(t-t_i)+\sum_{j:\,t_j>t_i} w_j\,\varepsilon(t-t_j)$$

where $i$ is the last emitted postsynaptic spike, $j$ indexes presynaptic spikes after $t_i$, and $w_j$ are excitatory synaptic weights in $[0,1]$ (arbitrary units). The resting potential is taken as zero. The first term of $\eta$ is a positive pulse and the second a negative spike-afterpotential. (p. 8)

**Kernel and event dynamics**

- $\tau_m = 10$ ms, $\tau_s = 2.5$ ms; $T = 500$ arbitrary units; $K_1 = 2$, $K_2 = 4$; $K$ is chosen so that the maximum of $\varepsilon$ is 1 (voltage scale arbitrary). (p. 8)
- Immediately after a postsynaptic spike, at $t-t_i=0^+$, $\eta = K_1 T = 2T = 1000$ because the bracket in the $K_2$ term vanishes and $\Theta(0)=1$ (derived from the printed equation, p. 8).
- Both $\varepsilon$ and $\eta$ are rounded to zero when respectively $t-t_j > 7\tau_m$ and $t-t_i > 7\tau_m$, i.e. beyond 70 ms. (p. 8)
- Event-driven simulation: potential is recomputed when a new presynaptic spike is integrated; the simulator numerically estimates whether that EPSP will cause the threshold to be reached in the future and, if so, at what date; a scheduled postsynaptic spike flushes all EPSPs and starts a new $\eta$ with $t_i$; refractory period is 1 ms, during which the neuron cannot fire. (p. 8)
- Synaptic weights are initialized to 0.475 (all 2,000 synapses), giving a non-selective neuron that initially discharges periodically about every 16 ms (≈63 Hz). (p. 3; p. 6)

### STDP rule

**Exponential additive STDP update** (p. 8, equation image `e005`; Fig. 2, p. 2):

$$\Delta w_j=\begin{cases}a^+\exp\left(\dfrac{t_j-t_i}{\tau^+}\right) & \text{if } t_j\le t_i \quad\text{(LTP)}\\[6pt] -a^-\exp\left(-\dfrac{t_j-t_i}{\tau^-}\right) & \text{if } t_j>t_i \quad\text{(LTD)}\end{cases}$$

- $\tau^+ = 16.8$ ms, $\tau^- = 33.7$ ms. The learning window is restricted to $[t_i-7\tau^+, t_i]$ for LTP and $[t_i, t_i+7\tau^-]$ for LTD; the inequality in the rule puts $t_j=t_i$ in LTP. (pp. 8–9)
- For each afferent, LTP is limited to the last presynaptic spike before the postsynaptic spike and LTD to the first presynaptic spike after it ("nearest spike" approximation). Triplet effects are not included. (pp. 8–9)
- $a^+ = 0.03125 = 2^{-5}$ and $a^- = 0.85\,a^+ = 0.0265625$; weights are clipped to $[0,1]$ after learning and all synapses remain excitatory. (p. 9)
- Under uncorrelated pre/post firing, the paper notes $a^-\tau^- > a^+\tau^+$ (numerically $0.89515625 > 0.525$), so STDP produces net weakening; without a repeating pattern, weights would gradually fall until the threshold is no longer reached. (p. 3; arithmetic from p. 9 parameters)
- At a discharge the paper says: "Each time a discharge occurs we update the synaptic weights using the STDP rule of Fig. 2, and clip them in the range [0,1]." (p. 3)

### Parameter table — values stated or defined in the 2008 paper

| Parameter | Symbol in paper | Baseline value | Anchor |
|---|---:|---:|---|
| Afferents | — | 2,000 | p. 2; p. 8 |
| Postsynaptic neurons | — | 1 | p. 2 |
| Simulation duration | — | 450 s (same 150 s block pasted 3 times for memory) | p. 2; p. 8 |
| Threshold | $T$ | 500 (arbitrary units) | p. 8 |
| Initial weight (all synapses) | $w_{\text{initial}}$ | 0.475 (arbitrary units) | p. 3; p. 6 |
| Weight bounds | — | $[0,1]$ (clipped after each learning update) | p. 3; p. 9 |
| Membrane time constant | $\tau_m$ | 10 ms | p. 2; p. 8 |
| Synapse time constant | $\tau_s$ | 2.5 ms | p. 8 |
| EPSP normalization | $K$ | chosen so $\max\varepsilon=1$; numeric value not printed | p. 8 |
| Afterpotential pulse/decay constants | $K_1$, $K_2$ | 2, 4 | p. 8 |
| Postsynaptic refractory period | — | 1 ms | p. 8; Fig. 3 caption p. 3 |
| Kernel cutoff | — | $7\tau_m = 70$ ms for both $\varepsilon$ and $\eta$ | p. 8 |
| LTP time constant | $\tau^+$ | 16.8 ms | p. 8 |
| LTD time constant | $\tau^-$ | 33.7 ms | p. 8 |
| LTP window | — | $[t_i-7\tau^+, t_i]$ (width $7\tau^+=117.6$ ms, computed) | pp. 8–9 |
| LTD window | — | $[t_i, t_i+7\tau^-]$ (width $7\tau^-=235.9$ ms, computed) | pp. 8–9 |
| LTP learning rate | $a^+$ | 0.03125 ($=2^{-5}$) | p. 9 |
| LTD learning rate | $a^-$ | $0.85\,a^+ = 0.0265625$ | p. 9 |
| Input-generation time step | $dt$ | 1 ms (input discretization; event-driven neuron, no global ODE step stated) | p. 8 |
| Instantaneous Poisson rate | $r$ | random in $[0,90]$ Hz, clipped to $[0,90]$ Hz | p. 8 |
| Rate-change speed | $s$ | chosen so rate can go 0→90 Hz in 50 ms; clipped to $[-1800,+1800]$ Hz/s (printed `[−1800+1800]`) | p. 8 |
| Rate-speed increment | $ds$ | uniform over $[-360,+360]$ Hz/s (printed `[−360+360]`); see Open questions | p. 8 |
| Anti-silence trigger | — | spike if silent $>50$ ms (effective minimum rate 20 Hz) | p. 8 |
| Mean base afferent rate after trigger | — | 54 Hz (versus 45 Hz without trigger) | p. 8 |
| Added spontaneous activity | — | 10 Hz Poisson, all neurons, all times | p. 8 |
| Mean total afferent rate | — | 64 Hz; spontaneous activity ≈16% | p. 8; p. 2 |
| Baseline pattern duration | — | 50 ms | p. 2; p. 4; p. 8 |
| Baseline pattern fraction of afferents | — | 1/2 (first 1,000 of 2,000; last 1,000 never in pattern) | p. 2; p. 8 |
| Baseline pattern relative frequency | — | 1/4 of 50 ms sections (25%), non-consecutive | p. 4; p. 8 |
| Baseline jitter | — | Gaussian, mean 0, SD 1 ms | p. 8 |
| Baseline spike deletion | — | 0 | p. 6 |
| Initial-weight noise variant | — | Gaussian noise with SD increased up to 0.475, then clipped to $[0,1]$ | p. 6 |
| Software | — | MATLAB R14 (Mathworks 2005); source available from authors upon request | p. 7 |

### Derived ODE-mapping constants consumed downstream (not printed in the 2008 paper)

The 2008 paper states the SRM kernels and an event-driven implementation, not these differential-equation names. The following are exact algebraic equivalents of the printed kernels for $\tau_m=10$ ms and $\tau_s=\tau_{syn}=2.5$ ms, and match the Brian2 reformulation recorded downstream (Hathway & Goodman 2018; details owned by Task A2). They are listed here because the A1 interface supplies them to Tasks B2–B6.

| Constant | Value | Derivation / role |
|---|---:|---|
| $\tau_{syn}$ | 2.5 ms | Separate EPSP state time constant in the ODE form; set equal to the paper's single $\tau_s=2.5$ ms. |
| $X$ | $\left(\dfrac{\tau_s}{\tau_m}\right)^{\tau_m/(\tau_s-\tau_m)}=\left(\dfrac{2.5}{10}\right)^{-4/3}=4^{4/3}\approx 6.3496$ | Normalizes the two-state EPSP to peak 1 when $x$ jumps by $w$ and $du/dt=(Xx-u)/\tau_m$, $dx/dt=-x/\tau_{syn}$. |
| $A$ | $-K_2 T\,\dfrac{\tau_m-\tau_s}{\tau_m}=-3T=-1500$ (arbitrary units) | Afterpotential coefficient in $du/dt=\dots+(Aa)/\tau_s$, $da/dt=-a/\tau_s$ with $a\leftarrow1$ at a postsynaptic spike, chosen to reproduce $K_1=2$, $K_2=4$. |
| Postsynaptic reset | $u\leftarrow 2T=1000$, $x\leftarrow0$, $a\leftarrow1$ | Equivalent to $\eta(0^+)=K_1T$ and flushing all EPSPs at a postsynaptic spike (p. 8). |
| EPSP peak constant $K$ | $K=1/\max\varepsilon\approx2.1165$ | Arg-max at $t^*=\frac{\tau_m\tau_s}{\tau_m-\tau_s}\ln\frac{\tau_m}{\tau_s}\approx4.621$ ms; raw peak $\approx0.47247$, so $K\approx2.1165$. Paper does not print the number. |

### Downstream interface values (exact identifiers)

Quick lookup for A2, A3 and Tasks B2–B6; every row is sourced in the tables above.

| Identifier | Value | Note |
|---|---:|---|
| `T` | 500 | Threshold, arbitrary units (p. 8) |
| `w_initial` | 0.475 | All 2,000 synapses (p. 3; p. 6) |
| `w_min`, `w_max` | 0, 1 | Clipped weights (p. 3; p. 9) |
| `tau_m` | 10 ms | Membrane time constant (p. 8) |
| `tau_s` | 2.5 ms | Paper's single synapse time constant (p. 8) |
| `tau_syn` | 2.5 ms | Downstream ODE alias, set equal to `tau_s` (derived) |
| `tau_plus` | 16.8 ms | LTP time constant (p. 8) |
| `tau_minus` | 33.7 ms | LTD time constant (p. 8) |
| `a_plus` | 0.03125 | $=2^{-5}$ (p. 9) |
| `a_minus` | 0.0265625 | $=0.85\,a^+$ (p. 9) |
| `X` | ≈6.3496 | Derived EPSP normalization in ODE form; not printed in 2008 |
| `A=-3T` | −1500 | Derived afterpotential coefficient in ODE form; not printed in 2008 |
| `K1`, `K2` | 2, 4 | Afterpotential kernel constants (p. 8) |
| `dt` | 1 ms | Input generation bin; neuron simulated event-driven (p. 8) |
| `refractory_ms` | 1 ms | Postsynaptic refractory period (p. 8) |
| `kernel_cutoff_ms` | 70 ms | $7\tau_m$ for both kernels (p. 8) |
| `r_min`, `r_max` | 0, 90 Hz | Instantaneous Poisson rate clip (p. 8) |
| `s_clip` | ±1800 Hz/s | Printed `[−1800+1800]` (p. 8) |
| `ds_range` | ±360 Hz/s | Printed `[−360+360]`; see Open questions (p. 8) |
| `mean_base_rate_hz` | 54 Hz | After 20 Hz anti-silence trigger (p. 8) |
| `spontaneous_rate_hz` | 10 Hz | Poisson to all neurons at all times (p. 8) |
| `mean_total_rate_hz` | 64 Hz | Base + spontaneous (p. 8) |
| `pattern_duration_ms` | 50 ms | Baseline (p. 2; p. 8) |
| `pattern_fraction_afferents` | 0.5 | 1,000 of 2,000 (p. 2; p. 8) |
| `pattern_frequency` | 0.25 | Relative frequency, non-consecutive 50 ms sections (p. 4; p. 8) |
| `jitter_sd_ms` | 1 ms | Gaussian, mean 0 (p. 8) |
| `deletion_fraction` | 0.0 | Baseline (p. 6) |
| Success criterion | latency <10 ms, hit rate >98%, zero false alarms | Evaluated over last 150 s; baseline success 96% (p. 4) |

## Input generation

Source: Materials and Methods → Poisson spike trains (p. 8), with baseline overview in the Introduction (p. 2) and Fig. 1 (p. 2).

### Base Poisson spike trains with variable rate

- Each afferent fires independently as a Poisson process with variable instantaneous rate $r$ randomly between 0 and 90 Hz. Time is discretized with $dt=1$ ms. (p. 8)
- At each 1 ms step (p. 8):
  1. The afferent emits a spike with probability $r\cdot dt$; the spike's exact date is then picked randomly inside the 1 ms bin (the within-bin distribution is not specified).
  2. Its rate is updated by $dr=s\cdot dt$, where $s$ is the rate-change speed (Hz/s), and clipped to $[0,90]$ Hz.
  3. Its rate-change speed is modified by $ds$, drawn uniformly from the printed range `[−360+360]` Hz/s, and clipped to the printed range `[−1800+1800]` Hz/s.
- Maximum rate-change speed $s$ was chosen so a rate can move from 0 to 90 Hz in 50 ms (90 Hz / 0.05 s = 1800 Hz/s, matching the printed bound). Randomizing $s$ rather than $r$ makes $s$ continuous and $r$ smoother. (p. 8)
- **Anti-silence artifice:** to guarantee that a randomly selected 50 ms segment contains at least one spike from every afferent, a spike is triggered whenever an afferent has been silent for more than 50 ms (effective minimum rate 20 Hz). The authors explicitly state this mechanism is **not** implemented in the brain; it raises mean base rate from 45 Hz to 54 Hz. (p. 8)

### Pattern copy-paste, jitter, and spontaneous noise

- The pattern is copied from the generated spike trains so that it has the same statistics as the Poisson distractor: randomly pick one 50 ms section from the first 1,000 afferents and copy its spikes. (p. 8)
- Discretize the first 1,000 afferents' spike trains into 50 ms sections; randomly pick sections (1/4 of them in the baseline), avoiding consecutive sections, and replace their original spikes with the copied pattern spikes. The last 1,000 afferents do not take part in the pattern and keep their original spike trains. (p. 8)
- **Jitter:** before pasting, spikes are jittered with a Gaussian of mean 0 and SD 1 ms (baseline). (p. 8)
- **Spontaneous activity:** after copy-paste, add 10 Hz Poissonian spontaneous activity to all neurons at all times. Total mean activity becomes 64 Hz; spontaneous activity is about 16% of it. (p. 8)
- **Rate matching:** the copied pattern has the same spike density as the stochastic distractor and is not visible in firing rates. In the baseline, the population-averaged firing rate estimated in 10 ms bins has mean 64 Hz and SD <2 Hz; Fig. 1's 100-afferent illustration shows the same absence of a rate signature in the population average and per-neuron averages. (pp. 1–2; Fig. 1 p. 2)
- For memory efficiency, the paper says "we pasted the same 150s long pattern three times" to make the 450 s simulation; it says this repetition had no impact on results (see Open question 10 for the wording ambiguity). (p. 8)
- **Spike deletion sweep:** baseline deletion is 0; the proportion of missing spikes is varied and the threshold is scaled proportionally. (p. 6)

### Baseline input summary

| Quantity | Baseline | Anchor |
|---|---:|---|
| Afferents | 2,000 | p. 2; p. 8 |
| Base Poisson rate envelope | 0–90 Hz, clipped; mean 54 Hz after anti-silence trigger (64 Hz including noise) | p. 8 |
| Rate discretization | $dt=1$ ms; spike time picked randomly within bin | p. 8 |
| Pattern duration | 50 ms | p. 2; p. 8 |
| Pattern afferents | 1,000 of 2,000 (first half) | p. 2; p. 8 |
| Pattern relative frequency | 1/4 = 25% of sections, non-consecutive | p. 4; p. 8 |
| Pattern jitter | Gaussian SD 1 ms, mean 0 | p. 8 |
| Spontaneous activity | 10 Hz Poisson to every neuron at all times | p. 8 |
| Pattern spike deletion | 0% | p. 6 |
| Population rate in 10 ms bins | mean 64 Hz, SD <2 Hz | p. 2 |
| Repetition structure | "same 150s long pattern" pasted 3 times = 450 s (see Open question 10) | p. 8 |

## Results and claims by figure

### Figure 1 (p. 2) — the detection problem

Illustrative example with **100 afferents**, **50** of which participate in a repeating **50 ms** pattern (red) embedded in background firing (blue). Bottom panel: population-averaged rate over **10 ms** bins (chosen because it matches the neuron's membrane time constant); right panel: per-neuron rates over the whole period. Neither plot distinguishes pattern windows or participating neurons, so detection requires spike timing. (Fig. 1 and caption, p. 2)

### Figure 2 (p. 2) — STDP modification function

Plots additive weight updates against presynaptic-minus-postsynaptic spike-time difference: exponential law, **left = LTP**, **right = LTD**. Values and windows are in Materials and Methods (pp. 8–9). (Fig. 2 and caption, p. 2)

### Figure 3 (p. 3) — LIF/SRM coincidence detection

Illustrative example with **6 input spikes**: membrane potential rises as summed EPSPs arrive; leak requires near-synchronous spikes to reach threshold, so the LIF neuron acts as a coincidence detector. Threshold crossing fires a postsynaptic spike, followed by a **1 ms refractory period** and a negative spike-afterpotential. (Fig. 3 and caption, p. 3)

### Figure 4 (p. 4) — baseline 450 s learning trajectory

Three snapshots of membrane potential with grey rectangles marking pattern presentations. (Fig. 4 and caption, p. 4; related numbers pp. 3–4)

- **(a) Beginning (0–1 s):** all weights equal, neuron non-selective; fires periodically both inside and outside patterns; initial period ≈16 ms, initial firing rate ≈63 Hz. (p. 3; Fig. 4a)
- **(b) Selectivity emerging (axis around 13.3–14.2 s):** by $t\approx13.5$ s, after roughly **70 pattern presentations** and **700 discharges**, false alarms decline and hit rate rises; the example can fire **twice per pattern** at latencies ≈5 ms and ≈40 ms, then usually only once near 40 ms. Chance determines which pattern coincidence is learned first. (p. 3; Fig. 4b)
- **(c) Converged state (axis around 449–450 s):** convergence by saturation occurs after about **2,000 discharges**, with latency ≈**4 ms** relative to pattern start; final hit rate **99.1%** with **no false alarms**, evaluated over the last **150 s**; **383 of 2,000** synapses are fully potentiated ($w\approx1$), the rest nearly fully depressed ($w\approx0$); all potentiated synapses belong to afferents involved in the pattern, giving a bimodal weight distribution. (pp. 3–4; Fig. 4c and caption)

### Figure 5 (p. 5) — latency reduction vs discharge number

Plots postsynaptic latency (ms) against number of discharges (axis 0–2500). By convention latency is **0** when the neuron fires outside the pattern (a false alarm). Three phases are reported: initial non-selectivity; middle phase after selectivity emerges while STDP "tracks back" through the pattern; final convergence to a fast, reliable detector. Latency stabilizes at a minimum of about **4 ms**. Apart from the initial phase, the curve resembles earlier discrete-volley results. There are **no false alarms after the 676th discharge**, i.e. for the last **436 s** of simulation. (Fig. 5 and caption, p. 5; p. 4)

### Figure 6 (p. 5) — converged weights and membrane potential

- **(a)** Raster of 2,000 afferents at convergence, reordered so **1–1000** participate in the pattern and **1001–2000** do not; colour runs from **black = weight 0** to **white = weight 1**. White (potentiated) synapses cluster at the **earliest spikes of the pattern**; virtually all synapses from non-pattern afferents are completely depressed. (Fig. 6a and caption, p. 5; p. 4)
- **(b)** Membrane potential over the same period: a sudden increase at pattern onset as the potentiated early-spike cluster is integrated, reaching threshold quickly. (Fig. 6b and caption, p. 5)

### Figure 7 (p. 6) — resistance to degradations (100 trials per condition)

Each panel reports percentage of successful trials. The success criterion (p. 4) is convergence to a state with **postsynaptic latency <10 ms**, **hit rate >98%**, and **no false alarms**. (Fig. 7 caption, p. 6; p. 4)

| Panel | Parameter varied (baseline) | Reported claim | Anchor |
|---|---|---|---|
| a | Pattern relative frequency (1/4 baseline) | Performance very high while ratio **above 15%**; probability of success drops below that. Pattern must be consistently present at the beginning. | p. 4; Fig. 7a |
| b | Jitter SD (1 ms baseline) | Performance very good for jitter **<3 ms**; above 3 ms spike coincidences are lost and STDP updates become inaccurate. | p. 6; Fig. 7b |
| c | Proportion of afferents in pattern (1/2 baseline) | Threshold scaled proportionally. Performance good above **1/3**; still detected **more than half** the time at 1/3 involved; remaining afferents are depressed by STDP. | p. 6; Fig. 7c |
| d | Initial weight (0.475 baseline) | Higher initial weight improves resistance to distractor discharges. Initial non-selective firing: **63 Hz** at $w_0=0.475$, **38 Hz** at $w_0=0.325$. After only ≈13 s selectivity emerges, then the neuron fires **5–10 Hz**. Gaussian noise added to initial weights (SD up to 0.475, clipped to $[0,1]$) had no significant impact when initial weights were relatively high. | p. 6; Fig. 7d |
| e | Proportion of spikes deleted (0 baseline) | Threshold scaled proportionally; success declines with deletion, but **10% deletion** still learns correctly in **82%** of cases. | p. 6; Fig. 7e |

### Additional quantitative results not confined to one figure

- **Baseline success rate:** 100 simulations with different pseudo-random spike trains/patterns; **96%** met the success criterion above. The remaining **4%** stopped firing after too many consecutive discharges outside the pattern weakened synapses until threshold could no longer be reached. (p. 4)
- **Pattern-duration sweep at fixed relative frequency 1/4:** success **97%** (40 ms), **96%** (50 ms), **93%** (60 ms), **59%** (100 ms), **46%** (150 ms). Authors attribute the drop to the longer delay between presentations as duration grows, rather than duration itself. (p. 6)
- **Membrane time-constant sweep (threshold scaled proportionally):** baseline $\tau_m=10$ ms gives 96% success; **79%** with $\tau_m=5$ ms and **88%** with $\tau_m=20$ ms. Smaller $\tau_m$ (and proportionally smaller threshold) yields a shorter final latency because the neuron integrates a narrower coincidence window. (p. 6)

## Assumptions and limitations

- **Pattern definition is narrow:** a pattern is treated as a succession of coincidences, not arbitrary spike orders or relative delays. Since $\tau_m=10$ ms is shorter than the **50 ms** pattern, the LIF neuron cannot be selective to the whole pattern; it learns one coincidence and STDP tracks back to the earliest coincidence, becoming an "earliest predictor" that risks false alarms if later events fail to occur. (p. 7)
- **Excitatory only:** there is no inhibition, so a feature like "afferent A must not spike" cannot be learned; only "positive" patterns can. (pp. 7, 9)
- **Simplified plasticity:** pair-based nearest-spike exponential STDP, no triplet effects, additive updates with hard clipping to $[0,1]$; source code was not published with the article and was available only on request. (pp. 7–9)
- **Artificial input guarantee:** the 50 ms silence trigger (minimum 20 Hz) is explicitly non-biological and exists only to ensure every pattern afferent spikes in the copied segment, making detection harder by equalizing statistics. (p. 8)
- **Input assumptions:** afferents fire stochastically and independently with Poisson-like variable rates; the authors state Poisson statistics specifically are not crucial, but stochastic independent firing is what matters. (p. 2)
- **Single neuron, single pattern:** one neuron learns one repeating pattern; with multiple patterns it picks one (chance determines which) and other neurons would be required for the others. Competitive inhibitory networks are proposed as future work. (p. 7)
- **High input/output firing rates:** baseline population firing is held at a high mean of **64 Hz** to make the task hard; initial output firing is ≈63 Hz (5–10 Hz after selectivity). Authors argue such initial high rates may be brief and rarely sampled experimentally. (p. 6)
- **Robustness limits:** success degrades below ~15% pattern frequency, above ~3 ms jitter, below ~1/3 participating afferents, at lower initial weights, with spike deletion, and at altered $\tau_m$; 4% of baseline runs fail by postsynaptic silence. (pp. 4, 6)
- **Memory shortcut:** the full 450 s spike train is built by repeating a 150 s block three times; the claim of no impact is asserted without a reported ablation. (p. 8)
- **No explicit membrane or synaptic noise term:** the described SRM equations contain no membrane-current or synaptic noise source; stochasticity enters through input rate motion, jitter, spontaneous Poisson spikes, and initial-weight noise. (pp. 6–8)

## Open questions

1. **Rate-speed range punctuation (p. 8):** the paper prints `[−360+360]` Hz/s for $ds$ and `[−1800+1800]` Hz/s for clipping $s$. These are almost certainly `[-360,+360]` and `[-1800,+1800]` (the upper bound 1800 matches 0→90 Hz in 50 ms), but the printed separators are missing; confirm against the authors' code if obtainable.
2. **Input initialisation and RNG (p. 8):** the paper does not state initial $r$ and $s$ for each afferent, whether $ds$ is drawn once per afferent per 1 ms step, or the RNG/seeding scheme. Reproducing exact spike trains is therefore impossible from the text alone.
3. **Exact $K$ (p. 8):** only "chosen so that the maximum value of the kernel is 1" is printed. The derived value $K\approx2.1165$ (with peak at ≈4.621 ms) should be checked against the original event-driven code if available.
4. **ODE translation constants (pp. 8–9; downstream):** $\tau_{syn}$, $X$, and $A=-3T$ are not in the 2008 text; they are derived equivalents recorded above and used by the Brian2 reformulation. Task A2 must confirm the exact H&G implementation conventions (state updates, reset, and integrator) before B2–B6 rely on them.
5. **"Nearest spike" update semantics (pp. 8–9):** the wording limits each afferent's LTP/LTD to the last/first presynaptic spike around the postsynaptic spike, but does not formalise multiple postsynaptic spikes, ordering within one afferent, or whether the update is reduced-nearest-neighbour or full-nearest-neighbour. The 2018 replication treats this as a specific reduced nearest-neighbour rule; A2/claim ledger must pin the exact trace/update logic.
6. **Proportional threshold scaling (pp. 6):** threshold is said to be "scaled proportionally" when varying afferent fraction, deletion, and $\tau_m$, but the reference formula (e.g. relative to baseline 0.5 or baseline $\tau_m=10$ ms, and whether rounded) is not given. Do not guess in implementation.
7. **Operational metric definitions (pp. 3–6):** latency is measured from pattern start and set to 0 for spikes outside the pattern; final metrics are evaluated over the last 150 s; success is latency <10 ms, hit rate >98%, no false alarms. The precise hit/false-alarm windows (how close to pattern onset a spike must be, how multiple spikes per pattern are counted) are not stated.
8. **Event scheduling and ties (pp. 8–9):** the STDP equation assigns $t_j\le t_i$ to LTP, but the event-driven method does not state how future threshold-crossing times are found numerically, how simultaneous pre/post events are ordered, or what happens at exact $\Delta t=0$ in a discrete implementation.
9. **Spike collisions and boundaries after jitter/pasting (p. 8):** the text does not specify handling of jittered spikes that leave the 50 ms section or simulation bounds, collisions of two spikes from the same afferent in one 1 ms bin, or duplicated spikes created when replacing sections and adding 10 Hz noise.
10. **Three-times repetition (p. 8):** "we pasted the same 150s long pattern three times" is ambiguous between repeating the whole 150 s generated input block and repeating only the pattern template; the exact sampling rule for the 1/4 non-consecutive sections (section grid, count rounding, first/last boundary) is also unstated.

## Verified sources

| Source | URL | Retrieved / use |
|---|---|---|
| PLOS ONE canonical article (HTML) | https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0001377 | 2026-12-17; canonical URL, figures, equations, captions |
| PLOS ONE printable PDF | https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0001377&type=printable | 2026-12-17; downloaded (9 pages); page anchors and full text |
| PLOS ONE equation images | https://journals.plos.org/plosone/article/file?type=thumbnail&id=10.1371/journal.pone.0001377.e001 … `.e005` | 2026-12-17; equation transcription (`e001` EPSP, `e002` Heaviside, `e003` afterpotential, `e004` potential, `e005` STDP) |
| Crossref metadata | https://api.crossref.org/works/10.1371/journal.pone.0001377 | 2026-12-17; title/authors/year/volume/issue/page match for `VERIFIED DOI (2026-12-17)` |
| DOI resolver | https://doi.org/10.1371/journal.pone.0001377 | 2026-12-17; 3 redirects to PLOS ONE URL, HTTP 200 |
| Europe PMC record / full-text XML | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1371/journal.pone.0001377%22&format=json ; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2147052/fullTextXML | 2026-12-17; PMCID PMC2147052, PMID 18167538, full text and figure captions |
| PubMed Central | https://pmc.ncbi.nlm.nih.gov/articles/PMC2147052/ | 2026-12-17; open-access full-text record |
| Hathway & Goodman (2018), downstream mapping only | DOI: https://doi.org/10.5281/zenodo.1327348 ; https://raw.githubusercontent.com/ReScience-Archives/Hathway-Goodman-2018/master/article/Hathway-Goodman-2018.md | VERIFIED DOI (2026-12-17): DataCite metadata title "[Re] Spike Timing Dependent Plasticity Finds The Start Of Repeating Patterns In Continuous Spike Trains", creators Pamela Hathway and Dan F. M. Goodman, publisher Zenodo, year 2018; doi.org resolves HTTP 200 (2 redirects) to https://zenodo.org/records/1327348. Read 2026-12-17 only to confirm the ODE names $\tau_{syn}$, $X$, $A=-3T$ that are absent from the 2008 text; full analysis belongs to Task A2 |

## Reviewer-lens assessment

**Date:** 2026-12-17 · **Mode:** read-only desk review of the 2008 paper; every finding is anchored to the pages/figures/equations recorded above, and no new experiments or sources were introduced. Candidate experiments live in [[02 - Code Map and Claim Ledger#Candidate experiments from review]] (`CE-*`).

### Journal-Fit — PLoS ONE

- **Scope fit is good.** PLoS ONE is broad-scope and soundness-gated; an explicit single-neuron model with printed equations, a parameter table, a stated success criterion and five one-factor robustness sweeps belongs (pp. 2–4, 8; Fig. 7 p. 6).
- **Soundness/reproducibility gaps an era-appropriate reviewer still flags.** The event-driven numerical step is described only in prose — how future threshold crossings are estimated and ties ordered is not specified (p. 8; Open question 8); input RNG state, initial $r$/$s$, the within-bin spike-time distribution and the numeric $K$ are omitted (pp. 8–9; Open questions 2–3); source code was "available from the authors upon request" (p. 7), so the 96% baseline (p. 4) cannot be independently recomputed.
- **Reporting format.** Sweep results are point percentages from 100 trials without dispersion or tests (Fig. 7 p. 6; p. 6); the proportional threshold-scaling rule used in sweeps is not written out (p. 6; Open question 6); Fig. 7 captions carry the interpretation ("very high above 15%", "good above 1/3") as visual read-offs (pp. 4, 6).

### Methodology

- **Strengths.** Pre-stated conjunctive success criterion (latency < 10 ms, hit rate > 98%, zero false alarms over the last 150 s; p. 4), 100 simulations for the baseline and 100 trials per condition in the sweeps (pp. 4, 6), and a pattern copied from a real Poisson segment so it matches background spike statistics rather than appearing in population rates (p. 8; Fig. 1 p. 2). Failure of 4% of baseline runs by postsynaptic silence is disclosed (p. 4).
- **Reproducibility weaknesses.** No archived code or exact input trains (p. 7; Open questions 2, 8); jitter edge/collision handling, section-sampling grid and boundary rules are unspecified (p. 8; Open question 9); the 450 s run pastes the same 150 s generated block three times with no reported ablation (p. 8; Open question 10); tie ordering at equal pre/post times is unstated even though the STDP rule puts $t_j \le t_i$ in LTP (pp. 8–9; Open question 8).
- **Confounds and missing controls.** The 50 ms anti-silence trigger is explicitly non-biological and raises mean base rate from 45 to 54 Hz (p. 8) with no trigger-off ablation; 10 Hz spontaneous Poisson input to all neurons at all times (p. 8) has no noise-off control; the pattern-duration sweep holds relative frequency fixed, so the inter-presentation gap co-varies (p. 6; authors attribute the drop to the gap); "threshold scaled proportionally" over afferent-fraction, deletion and $\tau_m$ sweeps is formula-free (p. 6; Open question 6). Beyond the population-rate illustration (Fig. 1 p. 2), no shuffled-template or rate-envelope-matched surrogate is reported.
- **Statistical inference.** Binary success proportions only; no confidence intervals, paired seeds or common random numbers across conditions (pp. 4, 6; Fig. 7). The robustness envelope (frequency > 15%, jitter < 3 ms, pattern fraction > 1/3, 10% deletion → 82% success) is measured one axis at a time (Fig. 7 pp. 4, 6; p. 6).
- **Model scope.** SRM/LIF kernels with 7τ cutoffs (p. 8), pair-based nearest-spike additive STDP with hard clipping and no triplets (pp. 8–9), no explicit membrane or synaptic noise term (pp. 6–8), all synapses excitatory (pp. 7, 9).

### Domain

- **Positive claim for computational neuroscience.** A single excitatory LIF neuron with pair-based additive STDP and no inhibition becomes selective to one repeated 50 ms pattern embedded in continuous mean-64 Hz Poisson-like input, converging to ~4 ms latency, 99.1% hit rate and zero false alarms, with 383 of 2,000 weights saturated at the earliest pattern spikes (pp. 2–4; Fig. 4 p. 4, Fig. 5 p. 5, Fig. 6 p. 5).
- **What the neuron actually learns.** Because $\tau_m = 10$ ms is far shorter than the 50 ms pattern, the neuron is selective to a coincidence and STDP "tracks back" to the earliest one; it becomes an "earliest predictor" that would false-alarm if later pattern events failed (p. 7). This is an onset/coincidence detector, not whole-sequence recognition.
- **Biological plausibility limits.** Anti-silence trigger not in the brain (p. 8); excitatory-only, so only positive patterns are learnable — no "afferent A must stay silent" features (pp. 7, 9); high mean 64 Hz drive and ≈63 Hz initial output defended as plausibly brief/rarely sampled experimentally (p. 6) but not tested in vivo; single neuron, single pattern, with multiple patterns requiring other neurons or chance selection and competitive inhibition deferred to future work (p. 7).
- **Novelty context.** The latency trajectory "resembles earlier discrete-volley results" (p. 5); the advance is continuous spike trains with online STDP plus a mapped robustness envelope. No alternative plasticity rule, triplet term, homeostatic mechanism or inhibitory motif is compared (pp. 7–9).

### Cross-Disciplinary Perspective

- **Neuromorphic / ML.** An event-driven SRM neuron with a purely local, unsupervised, bounded-weight rule (p. 8; pp. 8–9) anticipates event-driven temporal feature detectors; but the demonstration is one neuron on 2,000 synapses simulated 450 s in MATLAB R14 (pp. 2, 7), with no hardware, complexity or scaling analysis, so transfer claims stay aspirational.
- **Experimental neurophysiology.** The model predicts that repeated 50 ms sequences presented at 1/4 of 50 ms slots (≈5 pattern presentations/s; pp. 4, 8) with ~1 ms jitter (p. 8) can drive a neuron to ~4 ms-latency selective firing and a bimodal weight distribution concentrated at earliest spikes (Fig. 6 p. 5; pp. 3–4); it compares to no experimental data and requires extreme rates and exclusively excitatory drive.
- **Cognitive / statistical learning.** Offers a local "earliest predictor" chunking mechanism relevant to statistical sequence learning, but no behavioural prediction and no network-level representation; the cell cannot encode the full 50 ms sequence (p. 7).
- **Replication / software.** Event-driven description without published code, RNG or exact input trains (p. 7; Open questions 2, 8) blocks bitwise re-derivation; the derived ODE mapping in this note (§Derived ODE-mapping constants) is the bridge used by the later ODE-based replication.

### Devil's Advocate

- **Selectivity could be manufactured by the input apparatus.** The anti-silence trigger caps every afferent's silent interval at 50 ms and equalises pattern vs distractor statistics (p. 8); no trigger-off, noise-off or 3×-repeat ablation is reported (p. 8; Open question 10). With output initially firing at ≈63 Hz (p. 3; Fig. 4a), chance pre–post coincidences are abundant.
- **"STDP finds patterns" vs "a tuned coincidence detector".** Initial weight 0.475 and threshold 500 are chosen to put the neuron near a ~16 ms period (p. 3; p. 6; Fig. 7d); the converged solution is a ~4 ms onset coincidence (Fig. 5 p. 5; Fig. 6 p. 5), and 4% of runs fail by silence (p. 4) — fragility is disclosed but unexplained.
- **Evidence audit.** Point percentages without variance or tests (Fig. 7 p. 6; p. 6), no code for checking tie or RNG semantics (p. 7; Open questions 2, 8), no preregistration.

**Strongest counter-argument (against the paper's central claim).** The result may be a property of the input-generating apparatus and one tuned parameter regime rather than evidence that STDP finds temporal patterns in continuous spike trains. The non-biological 50 ms anti-silence trigger guarantees that every afferent spikes regularly and raises the mean base rate from 45 to 54 Hz (p. 8), so even outside the pattern there is dense, partly regular driving; the neuron starts by firing at ≈63 Hz (p. 3; Fig. 4a), creating abundant chance pre–post pairings. The pattern is copied from a real generated segment so its density matches the distractor and, in the illustrated case, no population-rate signature is visible (p. 8; Fig. 1 p. 2); however, no shuffled-template or rate-envelope-matched surrogate control is reported, so a residual per-afferent rate or slot-aligned regularity could contribute to learning. Because $\tau_m = 10$ ms, what is learned is an earliest coincidence rather than the 50 ms pattern (p. 7), and the 3× 150 s repetition was never ablated (p. 8; Open question 10). Success is 96% with 4% silence failures (p. 4), and the model has no inhibition and no competing-rule comparison (pp. 7–9). Until the trigger and template controls are removed, the selectivity is at best conditional.

**"So what?" verdict.** As an existence proof the paper is solid and clearly written: a local, unsupervised pair-based STDP rule plus a bounded-weight LIF neuron can self-organize into a ~4 ms earliest-predictor detector for one repeated 50 ms positive pattern in high-rate Poisson-like traffic, with a mapped robustness envelope. It matters as a concrete, testable baseline for spike-timing sequence learning and as the direct target of the 2018 replication. It does not show general sequence recognition, biological plausibility, multi-pattern capacity or scalability; those remain outside its claims and evidence.

**Ignored alternative explanations.**

1. **Anti-silence regularity, not the pattern:** deterministic >50 ms silence triggering (p. 8) imposes periodic structure and lifts mean rate 45→54 Hz; unreported trigger-off control.
2. **Residual rate/template signature:** the template is extracted from one 50 ms section and pasted into 1,000 afferents (p. 8), which could alter per-afferent spike counts/rates even though the population-averaged plot does not reveal it (Fig. 1 p. 2); no shuffled-template or rate-matched surrogate.
3. **Grid/slot alignment and input dt:** 50 ms sections aligned to a fixed slot grid with 1 ms discretisation and uniform within-bin times (p. 8; Open question 2) could create temporal microstructure the neuron exploits.
4. **Shared spontaneous noise:** 10 Hz Poisson added to all neurons at all times (p. 8) creates common-input synchrony across afferents, never removed in a control.
5. **Chosen parameter/seed regime:** initial weight 0.475, threshold 500 and ≈63 Hz initial output (pp. 3, 6) put the neuron in a high-coincidence regime; success criterion and sweep thresholds are point read-offs without error bars (Fig. 7 p. 6; p. 4).
6. **Chance / example selection:** which coincidence is learned first depends on chance (p. 3), and latency curves resemble earlier discrete-volley results (p. 5), so part of the phenomenon may predate the STDP framing.

**Unresolved items → candidate experiments** (register in [[02 - Code Map and Claim Ledger#Candidate experiments from review]]): anti-silence and noise ablations (CE-11, CE-12), template/rate confound (CE-13), 3× repeat ablation (CE-14), event-driven vs fixed-step latency gap (CE-05), hyperpolarisation and EPSP-kernel necessity (CE-01, CE-02), tie and rule dependence (CE-08, CE-10).
