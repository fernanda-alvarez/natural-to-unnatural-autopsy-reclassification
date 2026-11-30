# Protocol Amendments Log

**Project:** Changes in the Determination of Manner of Death from Natural to Unnatural Following Complete Forensic Autopsy: A Systematic Review of External Postmortem Examination  
**Registry:** OSF Registries (Template: Generalized Systematic Review Registration)  
**OSF Record URL:** https://osf.io/g2ydf/overview  
**Registration Date:** 25 September 2026, 1:13:36 PM UTC  
**Registration Status:** Accepted  
**Log Version:** v01.00 CANDIDATE (Dated 2026-10-18)  

---

## 1. Overview of Protocol Evolution

The systematic review protocol was developed from an initial internal draft (`Protocol_Natural_to_Nonnatural_Autopsy_v01.00_BASELINE_20260909.docx`), finalized for registration as candidate v01.01 (`Protocol_Natural_to_Nonnatural_Autopsy_v01.01_CANDIDATE_20260925.docx`), and successfully submitted to OSF Registries on 25 September 2026. The registration record `g2ydf` was formally **Accepted** by OSF Registries.

In accordance with PRISMA 2020 Item 24c and Cochrane reporting standards, this document transparently logs all methodological specifications, operational interpretations, and prespecified/post hoc amendments established during conduct of the review.

---

## 2. Chronological Record of Amendments and Methodological Refinements

| Amendment No. | Date | Protocol Area | Nature of Change / Specification | Methodological Rationale | Impact on Review / Evidence Set |
|---|---|---|---|---|---|
| **AMD-01** | 2026-09-25 | Registration Venue | Shifted registration route from historical PROSPERO preparation to OSF Registries (Generalized Systematic Review template). | PROSPERO prioritizes reviews with direct patient-health intervention outcomes; diagnostic accuracy and medicolegal postmortem examinations are comprehensively accommodated within OSF Registries. | Protocol v01.01 produced; unsubmitted PROSPERO worksheets archived for provenance (`archive/superseded/prospero/`). |
| **AMD-02** | 2026-09-29 | Disposition of Inaccessible Reports | Formally recorded six historical reports as *reports not retrieved* (n=6) rather than substantively ineligible. | Exhaustive interlibrary loan and institutional repository retrieval failed to obtain full text. Under PRISMA 2020, reports not retrieved at full-text stage must be partitioned from studies assessed at full text and excluded for design reasons. | Defined in `evidence/eligibility_adjudication/FullTextUnavailable_Disposition_v01.00_CANDIDATE_20260929.md`. Excluded from synthesis; explicitly reported in PRISMA flow. |
| **AMD-03** | 2026-09-29 | Risk-of-Bias Audit Architecture | Established dual-layer QUADAS-2 records preserving human reviewer entries alongside delegated AI-assisted adjudication. | To ensure absolute auditability and transparency, automated checks were treated as an independent candidate audit layer, not conflated with human consensus. | QUADAS-2 workbook v01.04 documents initial reviewer layers, differences, and delegated adjudication transparently. |
| **AMD-04** | 2026-10-04 | Synthesis Framework (SWiM Adaptation) | Formally adopted Synthesis Without Meta-analysis (SWiM) principles for observational diagnostic classification outcomes, and confirmed that meta-analytic pooling is prohibited across heterogeneous referral strata. | The four primary cohorts reflect fundamentally distinct autopsy selection pathways (systematic hospital/coronial vs police-directed vs selective medicolegal referral). Clinical and referral heterogeneity violated assumptions required for a meaningful common pooled effect. | Synthesis structured strictly by independent cohort and verification stratum (Stratum A vs Stratum B); exact Clopper–Pearson 95% CIs reported without statistical pooling. |
| **AMD-05** | 2026-10-07 | Search Phase Closure & Endpoint Sensitivity | Formally closed database search phase. Added an exploratory *post hoc* composite endpoint sensitivity analysis evaluating the impact of natural-to-undetermined transitions. | Search coverage was confirmed sufficient; later out-of-scope automated searches were isolated. Undetermined manner of death represents an ambiguous outcome that may conceal unnatural causes; quantifying this component tests the sensitivity of the primary endpoint. | Documented in `ExploratoryEndpoint_v01.01_DERIVED_20261007/`. The primary natural-to-unnatural definition is strictly preserved; composite endpoint is reported separately as exploratory. |
| **AMD-06** | 2026-10-18 | Study Selection & Screening Closure | Closed deferred Rayyan decision placeholder following complete audit of live Rayyan review ID 2293367 (Fitranda Taslim, Owner; Azizah Rayya, Reviewer; Blind Mode ON). | Completes PRISMA 2020 flow reconciliation with exact counts (1,189 imported $\rightarrow$ 25 deleted duplicates $\rightarrow$ 1,164 screened $\rightarrow$ 28 retrieved $\rightarrow$ 6 unretrieved $\rightarrow$ 22 full-text assessed $\rightarrow$ 9 excluded $\rightarrow$ 13 included reports). | PRISMA 2020 flow diagram finalized as Figure 1. Caveats regarding deferred screening removed from manuscript v01.06/v01.07. |
