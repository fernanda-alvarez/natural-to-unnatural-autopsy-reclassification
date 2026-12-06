# Natural-to-Unnatural Manner-of-Death Reclassification After Forensic Autopsy: Verification Pathways and Study Denominators

[![Reproducibility Check](https://github.com/fitrandakt/natural-to-unnatural-autopsy-reclassification/actions/workflows/reproduce.yml/badge.svg)](https://github.com/fitrandakt/natural-to-unnatural-autopsy-reclassification/actions/workflows/reproduce.yml)
[![License: MIT / CC-BY-4.0](https://img.shields.io/badge/License-MIT%20%2F%20CC--BY--4.0-blue.svg)](LICENSE)

**Reproducibility Data, Code, and Reporting Archive (Manuscript `v02.03`)**

- **Authors:** Fitranda Kusiyanto Taslim\*, Azizah Rayya Kartiko Putri, Fatimah Syahar Banu, Aisyi, Muhammad Afiful Jauhani  
- **Affiliation:** Department of Forensic Medicine and Medicolegal Studies, Faculty of Medicine, University of Jember / Dr. Soebandi Regional General Hospital, Jember, Indonesia  
- **Corresponding author:** Fitranda Kusiyanto Taslim (`fitrandataslim@outlook.com`)  
- **OSF Registration:** https://osf.io/g2ydf/overview (Accepted 25 September 2026; Amendments `AMD-01`–`AMD-09`)  
- **OSF Project:** https://osf.io/z4fae/overview  
- **Aligned Manuscript:** Manuscript `v02.03` (Updated 6 December 2026)  

---

## What Changed in `v02.03` (`AMD-07`–`AMD-09`)

1. **Pathway & Denominator Framing:** Expanded focus from primary proportions alone to how **autopsy verification pathways** (systematic Stratum A, selective Stratum B, and second-examination pre-cremation Stratum C) and **stage-specific denominator selection** shape observed natural-to-unnatural reclassification rates.
2. **Incremental Search & Stratum C Synthesis (`AMD-07`–`AMD-08`):** Expanded PubMed search with English/German terms and a pre-cremation branch (`587` identified − `320` September overlap = `267` net-new screened; `56` sought) plus targeted publisher/citation follow-up (`7` sought, `5` included), adding **Hannover (`55/379`, 14.51%)** and **Greifswald (`44/294`, 14.97%)** to primary Stratum C synthesis alongside contextual Stratum C cohorts.
3. **Post-Closure Dual Full-Text Audit (`AMD-09`):** Recovered `22` of `45` previously unretrieved PubMed PDFs and evaluated them via blinded independent dual full-text assessment (`20/22` 4-category agreement, κ = 0.47; `22/22` agreement on primary synthesis exclusion), lowering unretrieved incremental reports from `80.4%` (`45/56`) to `41.1%` (`23/56`), adding **Gill et al. (2019)** as contextual Stratum C evidence, and confirming **all 6 primary cohort estimates remain unchanged** across **20 total included reports**.

---

## Repository Contents

- `REPRODUCE.R` — Self-contained **base R** reproduction script verifying all **6 primary cohorts across Strata A–C**, denominator closure, complete 5×5 transition matrices, exploratory composite endpoint sensitivity, and exact two-sided 95% Clopper–Pearson confidence intervals (`stats::binom.test`).
- `verify_v0203_review.py` & `v0203_inputs.json` — Self-contained **Python 3** verification script checking `v02.03` PRISMA 2020 accounting (`20` included reports) and exact Clopper–Pearson 95% CIs across all 6 cohorts.
- `data/` — Aggregate study-level CSV datasets:
  - `primary_estimates.csv` — 6 independent primary cohort estimates: Stratum A Copenhagen systematic `23/568` (`4.05%`); Stratum B Copenhagen police `20/173` (`11.56%`), Helsinki `20/373` (`5.36%`), Busan `12/127` (`9.45%`); Stratum C Hannover `55/379` (`14.51%`), Greifswald `44/294` (`14.97%`).
  - `initial_natural_transitions.csv` & `full_transition_matrices.csv` — Aggregate transitions for all 6 primary cohorts and complete 5×5 matrices.
  - `endpoint_sensitivity.csv` — Exploratory *post hoc* composite sensitivity (unnatural or undetermined) across all 6 cohorts.
  - `grade_evidence_profile.csv` — Adapted GRADE Summary of Findings across Strata A–C, secondary, and composite outcomes.
  - `amd07_stratum_c_evidence.csv` — Stratum C pathway counts, denominators, and analytical roles (`v02.03`).
  - `amd09_recovered_22_dual_pass_reconciliation.csv` — Blinded dual-pass reconciliation ledger for the 22 recovered AMD-07 PubMed PDFs.
  - `prisma_selection_flow.csv`, `protocol_amendments_log.csv` (`AMD-01`–`AMD-09`), `secondary_outcomes.csv`, `quadas2_approved_long.csv`, `report_characteristics_roles_quadas2.csv`, `main_cohort_cautions.csv`, `full_text_unavailable.csv`, `prismas_search_register.csv`, `reporting_checklist_v0106.csv`, `package_gates.csv`, `data_dictionary.csv`.
- `docs/` — PRISMA-S documentation, Protocol Amendments Log (`AMD-01`–`AMD-09`), AMD-07 PubMed query & search README, AMD-09 post-closure audit report, and September Reporting Audit.
- `figures/` — Publication-grade figures including `AMD07_PRISMA_Incremental_v02.03_2026-12-04.png`, `AMD07_Figure2_Forest_v02.01_20261202.png`, and September baseline figures.
- `SourceManifest.csv` & `SHA256SUMS.txt` — Provenance and SHA-256 integrity checksums.

---

## Quick Reproduction

```bash
sha256sum -c SHA256SUMS.txt
Rscript REPRODUCE.R
python3 verify_v0203_review.py
```

Outputs from `REPRODUCE.R` are written to `analysis_output/` (`primary_exact_ci.csv`, `secondary_exact_ci.csv`, `endpoint_sensitivity_recomputed.csv`, and `validation.txt`). No external R or Python packages are required.

---

## Data Governance Note

This repository contains **aggregate, non-identifiable study-level data only**. No copyrighted full-text PDFs, private screening exports, or internal platform identifiers are included. Blank subtype fields denote unreported/unavailable values in the source publication and are not zeros.
