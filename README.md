# Hathway & Goodman (2018) — Clean-Room Replication and Research Extension

**Status: Phase A research analysis in progress — no simulation code has been published here yet.**

This repository is a clean-room replication and research extension of:

- **Hathway, P. & Goodman, D. F. M. (2018).** *[Re] Spike Timing Dependent Plasticity Finds the Start of Repeating Patterns in Continuous Spike Trains.* ReScience C 4(1) #6. DOI: [10.5281/zenodo.1327348](https://doi.org/10.5281/zenodo.1327348). Archived upstream code: <https://github.com/ReScience-Archives/Hathway-Goodman-2018>
- **Original paper:** Masquelier, T., Guyonneau, R. & Thorpe, S. J. (2008). *Spike Timing Dependent Plasticity Finds the Start of Repeating Patterns in Continuous Spike Trains.* PLoS ONE 3(1): e1377. DOI: [10.1371/journal.pone.0001377](https://doi.org/10.1371/journal.pone.0001377)

This repo is **not a fork** of the archived upstream repository and is **not affiliated with or endorsed by the original authors**. The archived 2018 code is used only as a read-only reference/parity oracle; the package being built here will be a clean-room, test-driven implementation from the papers and their documented claims.

## What is planned

1. **Phase A — research analysis:** verified reading notes, claim↔evidence ledger, cross-field literature synthesis (8 lanes), novelty audit, multi-route GO/STOP decision matrix, and a pre-registered experiment plan.
2. **Phase B — code:** a clean-room Python 3.12 + Brian2 package (`stdp_patterns`) with deterministic seeds, a pure-NumPy STDP oracle, Brian2 network runner, metrics matching the paper's success criterion, reduced-reproduction configs/figures, pre-registered extension experiments, and documented deviations.

Every route is reported both ways: right-way evidence and wrong-way limits/fallbacks. See the living [route status report](research/ROUTE_STATUS_REPORT.md).

## Project documents

- [Design spec](docs/design.md)
- [Implementation plan](docs/plan.md)
- [Route status and contingency report](research/ROUTE_STATUS_REPORT.md)
- [Reading notes — Masquelier et al. (2008)](research/00%20-%20Reading%20Notes%20-%20Masquelier%202008.md)
- Additional notes (Hathway & Goodman 2018 notes + claim ledger, literature matrix, novelty audit, contribution thesis) will be added as each verification gate passes.

## Project rules

- No result, runtime, or figure reproduction is claimed without an executed command and saved manifest.
- Every cited source must carry a verified identifier (DOI/arXiv/URL checked via Crossref/OpenAlex/doi.org/DataCite) with check date.
- Full 100-replication sweeps are not run locally by default; reduced presets run first.
- Code license (when published): **GPL-3.0** (compatible with upstream); documentation/notes: **CC BY 4.0**.

## AI-use disclosure

This project is prepared with AI assistance. Human review and verification are part of the workflow; mistakes remain possible and should be checked against the linked sources and code. No AI system is listed as an author.
