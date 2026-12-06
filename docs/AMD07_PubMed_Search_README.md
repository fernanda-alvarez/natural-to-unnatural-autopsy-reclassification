# AMD-07 incremental PubMed search

Search ID `PUBMED-20261130-AMD07`. Executed on 30 November 2026 at 17:24–17:25 WIB using NCBI E-utilities. PubMed was searched across the available index without date, language, publication-type, or study-design limits. The run is an identification and deduplication record for the v02.00 amendment. Screening and eligibility decisions remain pending.

| Step | Records |
|---|---:|
| Unique PMIDs returned by ESearch | 587 |
| Exact matches to the locked September PubMed export | 320 |
| Records remaining after PMID subtraction | 267 |
| Additional duplicates identified against the September Google Scholar and ScienceDirect exports | 0 |
| Records exported for Rayyan | 267 |
| Exported records with a PubMed abstract | 223 |

Both benchmarks appeared in the full query response without any PMID clause. Behrens et al. (PMID 31981950) and Eckstein, Schyma, and Madea (PMID 20642253) were already in the 320-record September PubMed export and were removed by exact PMID match. This confirms their retrieval and provenance. Their prior individual screening decisions and eligibility for the revised Stratum C synthesis are separate questions.

The search retains the September three-concept structure, broadens the free-text terms, and adds a branch for second external examination before cremation. The German terms are searched in PubMed's transliterated-title field where applicable. PubMed did not recognize the quoted phrases for presumed and apparent natural death in its phrase index during pilot testing, so the final query uses zero-distance proximity for both. The final ESearch translation returned no term errors or phrase warnings.

The three September input files were verified against their recorded SHA-256 hashes and record counts. For cross-source deduplication the script checked PubMed links for exact PMIDs, normalized DOIs, and normalized full titles paired with first-author surnames and publication years. A separate near-title check found no further cross-source candidate above the review threshold (normalized title similarity of 0.86 after shared-token and length checks). Different or translated titles and sparse metadata can limit automated matching. One near-title pair within the increment (PMIDs 35146680 and 31712832) was retained because the records represent separately published articles with different DOIs, journals, and years.

- `search_term.txt` contains the exact Boolean strategy. `results/esearch.json` preserves the platform response and complete PMID set.
- `results/pubmed_after_pmid_dedup.nbib` preserves the EFetch metadata for the 267 records remaining after PubMed subtraction. `results/deduplication.csv` records the disposition of every retrieved PMID.
- `results/search_run.json` records the query translation, execution times, input provenance, benchmark outcomes, counts, and output checksums.
- `results/AMD07_PubMed_incremental_Rayyan_20261130.ris` is the screening import. It has 267 unique citation records with no September PubMed PMIDs and no screening decisions. File structure and record identities were verified locally. Rayyan import has yet to be performed.

To rerun from the repository root, use the same locked exports in `records source/` and a fresh output directory. PubMed results can change after the archived run.

```powershell
python evidence/search_runs/20261130_pubmed_amd07_CANDIDATE/run_pubmed_amd07.py --output-dir evidence/search_runs/amd07_rerun
```
