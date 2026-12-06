from pathlib import Path
import json
from math import comb, fsum

SOURCE = Path(__file__).with_name("v0203_inputs.json")

def binomial_upper_tail(n, k, probability):
    return fsum(comb(n, j) * probability**j * (1 - probability)**(n - j)
                for j in range(k, n + 1))

def solve_increasing_tail(n, k, target):
    lower, upper = 0.0, 1.0
    for _ in range(56):
        mid = (lower + upper) / 2
        if binomial_upper_tail(n, k, mid) < target:
            lower = mid
        else:
            upper = mid
    return (lower + upper) / 2

data = json.loads(SOURCE.read_text(encoding="utf-8"))
pubmed = data["pubmed"]
other = data["supplementary"]
assert pubmed["identified"] - pubmed["previous"] == pubmed["screened"]
assert pubmed["screened"] - pubmed["excluded_title_abstract"] == pubmed["sought"]
assert pubmed["sought"] - pubmed["not_retrieved"] == pubmed["assessed"]
assert pubmed["assessed"] - pubmed["excluded_full_text"] == pubmed["included"]
assert other["sought"] - other["not_retrieved"] == other["assessed"] == other["included"]
assert data["baseline_included_reports"] + pubmed["included"] + other["included"] == data["total_included_reports"]

print("v02.03 (AMD-09) selection totals verified:", data["total_included_reports"], "included full-text reports.")
print("Incremental PubMed unretrieved reports:", f"{pubmed['not_retrieved']}/{pubmed['sought']} ({pubmed['not_retrieved']/pubmed['sought']:.1%})")
print("Exact two-sided 95% Clopper-Pearson intervals (no pooled estimate):")
for cohort, stratum, events, n in data["cohorts"]:
    lower = solve_increasing_tail(n, events, 0.025) if events else 0.0
    upper = solve_increasing_tail(n, events + 1, 0.975) if events < n else 1.0
    print(f"  {stratum} | {cohort} | {events}/{n} | {events/n:.2%} [{lower:.2%}, {upper:.2%}]")
