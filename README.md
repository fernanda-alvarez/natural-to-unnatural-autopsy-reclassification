# Natural-to-Unnatural Manner-of-Death Reclassification After Forensic Autopsy: Verification Pathways and Study Denominators

[![Reproducibility Check](https://github.com/fitrandakt/natural-to-unnatural-autopsy-reclassification/actions/workflows/reproduce.yml/badge.svg)](https://github.com/fitrandakt/natural-to-unnatural-autopsy-reclassification/actions/workflows/reproduce.yml)
[![License: MIT / CC-BY-4.0](https://img.shields.io/badge/License-MIT%20%2F%20CC--BY--4.0-blue.svg)](LICENSE)

**Reproducibility Data, Code, and Reporting Archive (Manuscript `v02.03`)**

- **Authors:** Fitranda Kusiyanto Taslim\*, Azizah Rayya Kartiko Putri, Fatimah Syahar Banu, Aisyi, Muhammad Afiful Jauhani  
- **Affiliation:** Department of Forensic Medicine and Medicolegal Studies, Faculty of Medicine, University of Jember / Dr. Soebandi Regional General Hospital, Jember, Indonesia  
- **Corresponding author:** Fitranda Kusiyanto Taslim (`fitrandataslim@outlook.com`)  
- **OSF Registration:** https://osf.io/g2ydf/overview (Accepted 25 September 2026; Amendments `AMD-01`–`AMD-09`)  
- **OSF Project:** https://osf.io/z4fae/overview  
- **Aligned Manuscript:** Submission Manuscript `v02.03` (6 December 2026)  

---

## Summary of Unified Evidence Base (`v02.03`)

- **Unified Study Selection:** `1,456` database records (`587` PubMed [English, German, and pre-cremation queries], `818` Google Scholar, `51` ScienceDirect) → `25` duplicates removed → `1,431` screened → `84` sought (`29` not retrieved, `55` assessed, `40` excluded, `15` included) + `7` sought via targeted citation and publisher follow-up (`2` not retrieved, `5` assessed and included) = **`20` included full-text reports**.
- **Six Independent Primary Cohorts Across Three Pathways (No Statistical Pooling):**
  - **Stratum A (Systematic autopsy):** Copenhagen (`Asnaes & Paaske, 1980`) = `23/568` (**4.05%**, exact 95% CI `2.58–6.01%`; *Low* certainty).
  - **Stratum B (Selective autopsy):** Copenhagen police subset (`Asnaes, 1979`) = `20/173` (**11.56%**, `7.21–17.29%`); Helsinki (`Virkkunen et al., 1975`) = `20/373` (**5.36%**, `3.31–8.16%`); Busan (`Huh et al., 2013`) = `12/127` (**9.45%**, `4.98–15.92%`) (*Very Low* certainty).
  - **Stratum C (Second external examination / pre-cremation):** Hannover (`Todt, 2011`) = `55/379` (**14.51%**, `11.12–18.47%`); Greifswald (`Stobbe et al., 2024`) = `44/294` (**14.97%**, `11.09–19.57%`) (*Very Low* certainty; both removed in high-risk sensitivity restriction).

---

## Repository Contents

- `REPRODUCE.R` — Self-contained **base R** reproduction script verifying all **6 primary cohorts across Strata A–C**, denominator closure, complete 5×5 transition matrices, exploratory composite endpoint sensitivity, and exact two-sided 95% Clopper–Pearson confidence intervals (`stats::binom.test`).
- `verify_v0203_review.py` & `v0203_inputs.json` — Self-contained **Python 3** verification script checking unified PRISMA 2020 accounting (`20` included reports) and exact Clopper–Pearson 95% CIs across all 6 cohorts.
- `data/` — Aggregate study-level CSV datasets (`primary_estimates.csv`, `initial_natural_transitions.csv`, `endpoint_sensitivity.csv`, `grade_evidence_profile.csv`, `amd07_stratum_c_evidence.csv`, `amd09_recovered_22_dual_pass_reconciliation.csv`, `prisma_selection_flow.csv`, `protocol_amendments_log.csv`, `secondary_outcomes.csv`, `full_transition_matrices.csv`, `quadas2_approved_long.csv`, `report_characteristics_roles_quadas2.csv`, `main_cohort_cautions.csv`, `full_text_unavailable.csv`, `prismas_search_register.csv`, `reporting_checklist_v0106.csv`, `package_gates.csv`, `data_dictionary.csv`).
- `docs/` — PRISMA-S documentation, Protocol Amendments Log (`AMD-01`–`AMD-09`), PubMed search query & documentation, and audit records.
- `figures/` — Publication-grade figures including `PRISMA_2020_Combined_v02.03_2026-12-06.png`, `Figure2_Forest_v02.03_2026-12-06.png`, `quadas2_traffic_light_and_summary.png`, and `Figure4_Endpoint_Sensitivity_v02.03_2026-12-06.png`.
- `SourceManifest.csv` & `SHA256SUMS.txt` — Provenance and SHA-256 integrity checksums.

---

## Quick Reproduction

```bash
sha256sum -c SHA256SUMS.txt
Rscript REPRODUCE.R
python3 verify_v0203_review.py
```

Outputs from `REPRODUCE.R` are written to `analysis_output/`. No external R or Python packages are required.
