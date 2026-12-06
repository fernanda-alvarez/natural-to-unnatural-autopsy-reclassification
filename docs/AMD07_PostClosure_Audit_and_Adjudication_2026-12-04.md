# AMD-07 Post-Closure Dual-Pass Audit and Adjudication Report

**Date:** 4 December 2026  
**Reviewer / Agent:** Antigravity (Independent Pass, Comparison & Adjudication)  
**Baseline Reviewed:** Frozen Manuscript `v02.02` (19 included full-text reports; 6 independent cohorts with exact primary estimates)  
**Primary Reconciliation Ledger:** [AMD07_DualPass_Reconciliation_Antigravity_2026-12-04.csv](file:///home/antigravity/AMD07_DualPass_Reconciliation_Antigravity_2026-12-04.csv)

---

## 1. Audit Metadata & Blinding Provenance

This post-closure audit independently cross-checked all 22 recovered AMD-07 full-text PDFs in `08_AMD07_Review_Update/Recovered_22_Pending_Assessment` (Drive folder `1VAa9dCb2mw4VgZYd9ud9_5BYqH4jwNsE`) before deciding whether to reopen the frozen `v02.02` review.

- **Blinded Independent First-Pass Inputs Only:**
  - Blank independent reviewer worksheet (`AMD07_Independent_Reviewer_Worksheet_...`, Drive ID `1I2yeqOkG1KZAHqx2aRzkOC-zIsKYXJxD`, 22 PMIDs)
  - Protocol amendments log (`1izpIPnhp0egXgDnY5iO1YXLuzsnxP6Vf`, AMD-01 through AMD-08)
  - Original full-text PDFs for all 22 PMIDs (all 22 read and evaluated in full)
- **Blinding Verification:** The independent assessment ([AMD07_Independent_FullText_Assessment_Antigravity_2026-12-04.csv](file:///home/antigravity/AMD07_Independent_FullText_Assessment_Antigravity_2026-12-04.csv) and [AMD07_Independent_FullText_Summary_Antigravity_2026-12-04.md](file:///home/antigravity/AMD07_Independent_FullText_Summary_Antigravity_2026-12-04.md)) was completed and locked before opening or downloading the existing first-pass ledger (`AMD07_Eligibility_Ledger_2026-12-04.csv`, Drive ID `1TRCWU4YMMRva33F8YSO0hlYElT1BZ9LU`) or first-pass summary (`AMD07_Eligibility_Summary_2026-12-04.md`, Drive ID `1pkm2bhZgjFBguEMvdybIZEyG6J1zLQUK`).
- **Full-Text Accessibility:** `22 / 22` PDFs (`100%`) were assessable; `0` reports were marked unassessable. For Weeramanthri (`9392977`), defective embedded font encoding corrupted raw text extraction, so the article was read visually from rendered PDF page images.
- **Immutability Compliance:** No source PDFs, existing Drive files, manuscript `v02.02`, PRISMA counts, Rayyan records, or GitHub repositories were modified.

---

## 2. Inter-Rater Agreement & Reconciliation Summary

### Agreement Metrics
- **4-category decision agreement:** `20 / 22` (`90.9%`), expected chance agreement `p_e = 0.8285`, Cohen's `kappa = 0.4699` (`0.47`, attenuated by high exclusion prevalence: `19/22` in first pass vs `21/22` in independent pass).
- **Binary primary-synthesis eligibility (`Eligible for paired analysis` vs not):** `22 / 22` (`100.0%`; `0` eligible in both passes).
- **Binary any-retention/hold vs exclude:** `20 / 22` (`90.9%`), Cohen's `kappa = 0.4634` (`0.46`).

### Cross-Tabulation: First Pass vs Independent Pass (n = 22)

| First Pass \ Independent Pass | Eligible for paired analysis | Eligible for contextual Stratum C evidence | Exclude | Hold for clarification | Total (First Pass) |
|---|---:|---:|---:|---:|---:|
| **Eligible for paired analysis** | **0** | 0 | 0 | 0 | **0** |
| **Eligible for contextual Stratum C evidence** | 0 | **1** (`30969176`) | 1 (`30665245`) | 0 | **2** |
| **Exclude** | 0 | 0 | **19** | 0 | **19** |
| **Hold for clarification** | 0 | 0 | 1 (`18423358`) | **0** | **1** |
| **Total (Independent Pass)** | **0** | **1** | **21** | **0** | **22** |

---

## 3. Detailed Source-Verified Adjudication of Non-Exclusion Candidates

### 3.1 Gill et al., 2019 (PMID `30969176`) — **Agreed: Eligible for contextual Stratum C evidence**
- **Source Locators:** Printed pp. 238–240 (PDF pp. 1–3), Materials and Methods, Results, Tables 1–3.
- **Cohort & Design:** Statewide Connecticut OCME pre-cremation clearance comparison across two distinct calendar years: **2012** (physical inspection by OCME investigator at funeral home + paper DC review; `n = 10,367` funeral-home cremation requests) and **2016** (paperless fax/electronic DC review without physical inspection; `n = 11,906` requests). The 2016 arm serves as a non-inspection comparator rather than a qualifying physical-examination index.
- **Stage-by-Stage Empirical Accounting:**
  - **2012 (physical inspection):** `10,367` requests → `10,280` cleared with inspection (+`1` without inspection) → `86` OCME replacement-DC cases (`82` without autopsy + `4` with autopsy; `83/10,364` non-natural after excluding `3` amended to natural). Autopsy-confirmed manners (`n = 4`): `3` Accident, `1` Natural. Replacement-DC manners (`n = 86`, Table 2): `82` Accident, `3` Natural, `0` Suicide, `0` Homicide, `0` Therapeutic complication, `1` Undetermined (kept separate from unnatural).
  - **2016 (paperless DC review, comparator):** `11,906` requests → `11,747` cleared without inspection (+`6` with inspection) → `153` OCME replacement-DC cases (`141` without autopsy + `12` with autopsy; `119/11,872` non-natural after excluding `34` amended to natural). Autopsy-confirmed manners (`n = 12`): `5` Natural, `5` Accident, `2` Homicide. Replacement-DC manners (`n = 153`, Table 2): `107` Accident, `34` Natural, `2` Suicide, `2` Homicide, `8` Therapeutic complication, `0` Undetermined.
  - **Holds:** Not separately enumerated in either year.
- **Why Excluded from Primary Paired Synthesis:** Initial private-sector DCs were not restricted to external-exam natural classifications (some DCs already recorded injuries), initial manners are not cross-tabulated for the `4` (2012) and `12` (2016) autopsied decedents, `83/10,364` is a DC-replacement rate rather than an autopsied reclassification rate, and complete conventional forensic autopsy scope is not specified.

### 3.2 Illing et al., 2020 (PMID `30665245`) — **Disagreement (`Contextual Stratum C` vs `Exclude`)**
- **Source-Scope Boundary:**
  - **Journal PDF alone (Independent Pass = `Exclude`):** The 7-page *Gesundheitswesen* PDF (PDF pp. 2–6, Ergebnisse, Tables 1–4) analyzes `15,612` death certificates and `353` linked autopsy certificates (`52%` forensic, `48%` clinical; `2.3%` overall autopsy rate) in Chemnitz (2010–2013). While Methods (PDF pp. 2–3) state that cremation-examination complications and holds were recorded in the database, Results and Tables 1–4 report only ICD-10 coding completeness, "Garbage Codes" (`24.2%` of documented Feld Ic entries), and 3-digit ICD-10 cause-of-death agreement (`26.3%` for Feld Ic). No cremation-hold counts, second-examination counts, or manner-of-death transitions appear in the PDF.
  - **With Companion Dissertation (First Pass = `Eligible for contextual Stratum C evidence`):** The first-pass ledger cited Illing's same-cohort dissertation (`https://d-nb.info/1210730073/34`, printed pp. 25–26, Tables 4–5, and pp. 38–40, Table 13), which reports `248 / 11,614` holds among initially natural cremation cases, `108 / 932` holds among combined non-natural/unresolved cremation cases (`356 / 12,546` total holds), and `59 / 14,456` citywide initially natural deaths undergoing forensic autopsy (distinct denominators that cannot be combined).
- **Adjudication Resolution:**
  - **PDF-only scope:** `Exclude` (source PDF reports no Stratum C counts or manner transitions).
  - **Companion-source scope:** `Eligible for contextual Stratum C evidence` if formally linked with the companion dissertation as **one single Chemnitz cohort** (do not double-count).
  - **Primary synthesis impact:** **None under either scope** — neither source links cremation holds to complete conventional forensic autopsies and final manner-of-death transitions.

### 3.3 Stevenson, 2008 (PMID `18423358`) — **Disagreement (`Hold for clarification` vs `Exclude`)**
- **Source Locators:** Printed pp. 246–248 (PDF pp. 2–4), Methods, Results, Table 2, Discussion.
- **Design & Data Verification:**
  - Prospective 2-week observational series (`19 Dec 2005 – 2 Jan 2006`) of `45` sudden community deaths attended by Strathclyde Police forensic physicians in Scotland.
  - The `21` deaths certified by forensic physicians (`46.6%`, or `55%` after removing `7` obligatory reportable deaths) received **no autopsy** (p. 248, PDF p. 4).
  - Results report inconsistent referral totals (`n = 24, 53.4%` vs `Twenty-five deaths were referred`, p. 247, PDF p. 3), `7` of which were obligatory reportable deaths (e.g., hanging, overdoses, smoke inhalation; Table 1).
  - Crucially, Methods (p. 247) state: *"If a cause of death was not able to be given, then a presumptive cause of death was asked for and this was compared to the autopsy result."* Thus, the referred/autopsied cases had **no initial natural manner certification**; `14/23` agreement and Table 2 concern cause-of-death strings only (`Head Injury` → `Myocardial Infarction`, `Unknown` → `Acute Peritonitis`, `Chronic Alcoholism` → `Drowning`), and complete conventional forensic autopsy scope/ancillary testing is unspecified.
- **Adjudication Resolution:** **Exclude.** Because the referred/autopsied cases were explicitly uncertified at external exam (and certified cases were unautopsied), the study design cannot supply an initially natural external-exam certified autopsied denominator. The first-pass hold is preserved in the reconciliation ledger for transparency alongside the optional author-query items (confirming conventional autopsy scope, reconciling 24 vs 25 referrals, and checking whether any case had an initial natural manner classification prior to referral).

---

## 4. Summary of the 19 Agreed Exclusions

Both passes independently excluded the remaining 19 reports on full-text inspection:

| Exclusion Category | Count | PMIDs (First Author, Year) | Primary Source Locators |
|---|---:|---|---|
| **Hospital clinical autopsies / medical-record or dummy-DC cause audits** (no physical external-exam natural manner index or no forensic autopsy) | 8 | `709220` (MSSG, 1978); `2251969` (Burns, 1990); `2921339` (Karwinski, 1989); `6418127` (Pounder, 1983); `7241267` (Cameron, 1981); `7352463` (Engel, 1980); `10628165` (Cina, 1999); `31986077` (Krywanczyk, 2020) | `709220` p. 1063 Table I; `2251969` pp. 341–342; `2921339` p. 13; `6418127` pp. 478–479; `7241267` p. 274; `7352463` pp. 100–101; `10628165` pp. 897–898; `31986077` PDF pp. 2–3 |
| **Registry / statistical / judicial ICD cause validation studies** (no pre-autopsy physical external-exam index) | 5 | `3231938` (Sundman, 1988); `7708975` (Model, 1995); `9392977` (Weeramanthri, 1997); `20684844` (Tursz, 2010); `22774219` (Fernando, 2012) | `3231938` pp. 206–207; `7708975` pp. 21–24; `9392977` p. 430 (rendered PDF verified); `20684844` pp. 537–540; `22774219` pp. 949–950 |
| **Forensic / pediatric death series lacking an initial external-exam natural manner classification** | 4 | `9343287` (Byard, 1997); `10812348` (Hodgson, 2000); `12899425` (Lunetta, 2003); `16328664` (Landi, 2005) | `9343287` pp. 1011–1012; `10812348` pp. 131–132; `12899425` pp. 207–211 Table VII; `16328664` pp. 631–635 Table 2 |
| **Non-empirical medicolegal/legal commentaries** | 2 | `7004826` (Spann, 1980); `10541651` (Erlinger, 1999) | `7004826` pp. 1376–1377; `10541651` p. M315 |

---

## 5. Computational Verification of Frozen v02.02 Baseline

Executed `verify_closed_review.py` from `AMD07_Cloud_Analysis_Kit_v02.02.zip` (Drive ID `1B5eYpMB6naBGOIRnxU7RAfdZaqOjZCQp`). Standard output matched `EXPECTED_OUTPUT.txt` line-for-line after CRLF/LF normalization (full log: [AMD07_Closed_Review_Verification_Antigravity_2026-12-04.txt](file:///home/antigravity/AMD07_Closed_Review_Verification_Antigravity_2026-12-04.txt)).

- **Verified Closed Selection Totals:** `19` included full-text reports (`13` September baseline + `1` PubMed increment + `5` supplementary other-source reports); `22` recovered PDFs evaluated outside the closed selection.
- **Verified Exact Two-Sided 95% Clopper–Pearson Intervals (Unpooled):**

| Stratum | Cohort | Events / N | Reclassification Proportion | Exact 95% Clopper–Pearson CI |
|---|---|---:|---:|---:|
| A | Copenhagen systematic | 23 / 568 | 4.05% | [2.58%, 6.01%] |
| B | Copenhagen police subset | 20 / 173 | 11.56% | [7.21%, 17.29%] |
| B | Helsinki | 20 / 373 | 5.36% | [3.31%, 8.16%] |
| B | Busan | 12 / 127 | 9.45% | [4.98%, 15.92%] |
| C | Hannover | 55 / 379 | 14.51% | [11.12%, 18.47%] |
| C | Greifswald | 44 / 294 | 14.97% | [11.09%, 19.57%] |

---

## 6. Formal Reopen Decision & Optional Transparency Note

**Decision:** **Keep manuscript `v02.02`, PRISMA 2020 counts, and Rayyan decisions frozen.**

1. **Zero Primary Synthesis Change:** Both independent reviewers confirmed `0 / 22` reports provide an extractable paired complete-autopsy estimate for initially external-exam-classified natural deaths. All six primary cohort estimates and Clopper–Pearson intervals in `v02.02` are unchanged.
2. **Non-Decisive Discrepancies:** Neither disagreement (`18423358` Hold vs Exclude; `30665245` Contextual Stratum C with companion dissertation vs Exclude on PDF alone) affects the primary synthesis.
3. **Contextual Additions Do Not Require Reopening:** Gill et al. (2019, PMID `30969176`) adds contextual US cremation-clearance data (`2012` physical inspection vs `2016` paperless DC review) without stratified initially natural autopsied denominators or confirmed complete autopsy scope, and Chemnitz (Illing et al., 2020 + companion dissertation) likewise lacks linked hold-to-complete-autopsy manner transitions.

### Optional Post-Closure Transparency Note (Ready for Future Revision / Supplement if Desired)

> *Post-closure sensitivity audit of 22 previously unretrieved AMD-07 PubMed full texts (dual-reviewer independent assessment, 4 December 2026) confirmed that none supplied an extractable paired complete-autopsy natural-to-unnatural reclassification estimate (0/22). One report (Gill et al., 2019; PMID 30969176) provided contextual pre-cremation clearance pathway data without stratified initially natural autopsied denominators, and one journal report (Illing et al., 2020; PMID 30665245) offered contextual Stratum C hold counts only via its previously noted companion dissertation without linked manner transitions. Accordingly, all primary cohort estimates and frozen v02.02 synthesis conclusions remained unchanged.*
