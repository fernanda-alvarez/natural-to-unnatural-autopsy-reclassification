# Changes from Natural to Unnatural Manner of Death After Complete Forensic Autopsy

[![Reproducibility Check](https://github.com/fitrandakt/natural-to-unnatural-autopsy-reclassification/actions/workflows/reproduce.yml/badge.svg)](https://github.com/fitrandakt/natural-to-unnatural-autopsy-reclassification/actions/workflows/reproduce.yml)
[![License: MIT / CC-BY-4.0](https://img.shields.io/badge/License-MIT%20%2F%20CC--BY--4.0-blue.svg)](LICENSE)

**Reproducibility Data, Code, and Reporting Archive**

- **Authors:** Fitranda Kusiyanto Taslim\*, Azizah Rayya Kartiko Putri, Fatimah Syahar Banu, Aisyi, Muhammad Afiful Jauhani  
- **Affiliation:** Department of Forensic Medicine and Medicolegal Studies, Faculty of Medicine, University of Jember / Dr. Soebandi Regional General Hospital, Jember, Indonesia  
- **Corresponding author:** Fitranda Kusiyanto Taslim (`fitrandataslim@outlook.com`)  
- **OSF Registration:** https://osf.io/g2ydf/overview (Accepted 25 September 2026)  
- **OSF Project:** https://osf.io/z4fae/overview  
- **Aligned Manuscript:** Submission Manuscript `v01.11` (30 November 2026)  
- **Reporting Compliance:** 80/80 items documented across PRISMA 2020 (42/42), PRISMA 2020 for Abstracts (12/12), adapted SWiM (10/10), and PRISMA-S (16/16).

---

## Repository Contents

- `REPRODUCE.R` — Self-contained **base R** reproduction script verifying primary cohort denominator closure, complete 5×5 transition matrices (25 nonmissing cells each), and exact two-sided 95% Clopper–Pearson confidence intervals (`stats::binom.test`).
- `data/` — 16 clean aggregate CSV datasets:
  - `primary_estimates.csv` — 4 independent primary cohort estimates (Stratum A: Copenhagen systematic 23/568 [4.05%]; Stratum B: Copenhagen police 20/173 [11.56%], Helsinki 20/373 [5.36%], Busan 12/127 [9.45%]).
  - `secondary_outcomes.csv` — 12 study-specific secondary outcomes.
  - `initial_natural_transitions.csv` & `full_transition_matrices.csv` — Aggregate transitions and complete 5×5 matrices.
  - `endpoint_sensitivity.csv` — Exploratory *post hoc* composite sensitivity (unnatural or undetermined; 81 total events across 4 cohorts).
  - `grade_evidence_profile.csv` — Adapted GRADE Summary of Findings / Evidence Profile.
  - `quadas2_approved_long.csv` — Review-lead–approved QUADAS-2 ratings (52 RoB + 39 applicability judgments across 13 included reports).
  - `report_characteristics_roles_quadas2.csv`, `main_cohort_cautions.csv`, `full_text_unavailable.csv`, `prisma_selection_flow.csv`, `prismas_search_register.csv`, `protocol_amendments_log.csv`, `reporting_checklist_v0106.csv`, `package_gates.csv`, `data_dictionary.csv`.
- `docs/` — Complete PRISMA-S 16-item search documentation, Protocol Amendments Log (`AMD-01`–`AMD-06`), and Reporting Audit `v01.06`.
- `figures/` — Publication-grade 600 DPI PNG and vector SVG figures (Official PRISMA 2020 Flow Diagram, Primary Cohort Forest Plot, QUADAS-2 Traffic-Light & Domain Summary Plot, Paired Endpoint Sensitivity Plot).
- `SourceManifest.csv` & `SHA256SUMS.txt` — Provenance and SHA-256 integrity checksums.

---

## Quick Reproduction (Base R Only)

```bash
Rscript REPRODUCE.R
```

Outputs are written to `analysis_output/` (`primary_exact_ci.csv`, `secondary_exact_ci.csv`, `endpoint_sensitivity_recomputed.csv`, and `validation.txt`). No external R packages are required.

---

## Data Governance Note

This repository contains **aggregate, non-identifiable study-level data only**. No copyrighted full-text PDFs, private screening exports, or internal platform identifiers are included. Blank subtype fields denote unreported/unavailable values in the source publication and are not zeros.
