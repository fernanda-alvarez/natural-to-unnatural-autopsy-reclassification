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
db = data["databases"]
oth = data["other_methods"]
assert db["pubmed"] + db["google_scholar"] + db["sciencedirect"] == db["identified"]
assert db["identified"] - db["duplicates_removed"] == db["screened"]
assert db["screened"] - db["excluded_title_abstract"] == db["sought"]
assert db["sought"] - db["not_retrieved"] == db["assessed"]
assert db["assessed"] - db["excluded_full_text"] == db["included"]
assert oth["sought"] - oth["not_retrieved"] == oth["assessed"]
assert oth["assessed"] - oth["excluded_full_text"] == oth["included"]
assert db["included"] + oth["included"] == data["total_included_reports"]

print("Unified v02.03 PRISMA totals verified:", data["total_included_reports"], "included full-text reports.")
print("Database flow:", f"{db['identified']} identified -> {db['screened']} screened -> {db['sought']} sought -> {db['assessed']} assessed -> {db['included']} included")
print("Other methods:", f"{oth['sought']} sought -> {oth['assessed']} assessed -> {oth['included']} included")
print("Exact two-sided 95% Clopper-Pearson intervals (no pooled estimate):")
for cohort, stratum, events, n in data["cohorts"]:
    lower = solve_increasing_tail(n, events, 0.025) if events else 0.0
    upper = solve_increasing_tail(n, events + 1, 0.975) if events < n else 1.0
    print(f"  {stratum} | {cohort} | {events}/{n} | {events/n:.2%} [{lower:.2%}, {upper:.2%}]")
