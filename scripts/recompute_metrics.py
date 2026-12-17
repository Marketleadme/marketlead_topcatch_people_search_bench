#!/usr/bin/env python3
"""Recompute official PeopleSearchBench-Recruiting metrics from anonymized judge outputs.

Zero external dependencies (Python 3.9+ standard library only).
Implements the exact scoring formulas from LessieAI/people-search-bench (commit f1afbb9):
  - Relevance Precision: padded nDCG@10 mean across 30 queries * 100
  - Effective Coverage:  mean(min(qualified/15, 1.0)) * Task Completion Rate * 100 (qualified >= 0.5)
  - Information Utility: mean per-candidate utility_score across 30 queries * 100
  - Overall:             arithmetic mean of the three dimensions
"""
from __future__ import annotations

import json
import math
import pathlib
import random
import statistics

ROOT = pathlib.Path(__file__).resolve().parent.parent
VERIF_DIR = ROOT / "verification"
DEDUP_DROP = {"rec_0020", "rec_0022"}


def score_run(path: pathlib.Path) -> tuple[dict[str, float], dict[str, dict[str, float]]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    per_query: dict[str, dict[str, float]] = {}
    errors = 0
    total_qual = 0
    total_full1 = 0
    total_cands = 0

    idcg10 = sum(1.0 / math.log2(i + 2) for i in range(10))

    for qr in data["results"]:
        qid = qr["query_id"]
        cands = qr["candidates"]
        total_cands += len(cands)
        errors += sum(1 for c in cands if c.get("error"))

        dcg10 = sum(float(c["relevance_grade"]) / math.log2(i + 2) for i, c in enumerate(cands[:10]))
        ndcg10 = (dcg10 / idcg10) * 100.0
        n_qual = sum(1 for c in cands if float(c["relevance_grade"]) >= 0.5)
        n_full1 = sum(1 for c in cands if float(c["relevance_grade"]) >= 0.9999)
        total_qual += n_qual
        total_full1 += n_full1

        cov = min(n_qual / 15.0, 1.0) * 100.0
        util = (sum(float(c["utility_score"]) for c in cands) / len(cands)) * 100.0 if cands else 0.0
        overall = (ndcg10 + cov + util) / 3.0

        per_query[qid] = {
            "ndcg_10": ndcg10,
            "coverage": cov,
            "utility": util,
            "overall": overall,
            "num_qualified": n_qual,
        }

    n_q = len(per_query)
    tcr = sum(1 for q in per_query.values() if q["num_qualified"] >= 1) / n_q
    rel = sum(q["ndcg_10"] for q in per_query.values()) / n_q
    cov = (sum(q["coverage"] for q in per_query.values()) / n_q) * tcr
    util = sum(q["utility"] for q in per_query.values()) / n_q
    overall = (rel + cov + util) / 3.0

    summary = {
        "relevance": rel,
        "coverage": cov,
        "utility": util,
        "overall": overall,
        "qualified": total_qual,
        "full_1_0": total_full1,
        "total": total_cands,
        "errors": errors,
    }
    return summary, per_query


def bootstrap_ci(values: list[float], n_resamples: int = 10000, seed: int = 42) -> tuple[float, float]:
    rng = random.Random(seed)
    n = len(values)
    means = sorted(sum(rng.choices(values, k=n)) / n for _ in range(n_resamples))
    return means[int(0.025 * n_resamples)], means[int(0.975 * n_resamples)]


def main() -> None:
    run_files = [
        VERIF_DIR / "run1_scores_anonymized.json",
        VERIF_DIR / "run2_scores_anonymized.json",
        VERIF_DIR / "run3_scores_anonymized.json",
    ]

    summaries = []
    per_run_queries = []

    print("Marketlead (TopCatch Agent) — PeopleSearchBench-Recruiting Verification")
    print("=" * 74)
    for idx, rf in enumerate(run_files, 1):
        s, pq = score_run(rf)
        summaries.append(s)
        per_run_queries.append(pq)
        print(
            f"Run {idx}: Rel={s['relevance']:.2f} | Cov={s['coverage']:.2f} "
            f"({s['qualified']}/{s['total']}) | Util={s['utility']:.2f} | "
            f"Overall={s['overall']:.2f} | Full 1.0={s['full_1_0']}/{s['total']} | Errors={s['errors']}"
        )

    print("-" * 74)
    for key, label in [
        ("relevance", "Relevance Precision"),
        ("coverage", "Effective Coverage "),
        ("utility", "Information Utility"),
        ("overall", "Overall Score      "),
    ]:
        vals = [s[key] for s in summaries]
        print(f"3-Run Mean +/- SD | {label}: {statistics.mean(vals):.2f} +/- {statistics.stdev(vals):.2f}")

    # Query-level bootstrap CIs
    qids = sorted(per_run_queries[0].keys())
    r1_ovs = [per_run_queries[0][q]["overall"] for q in qids]
    pooled_ovs = [statistics.mean([pq[q]["overall"] for pq in per_run_queries]) for q in qids]

    ci_r1 = bootstrap_ci(r1_ovs)
    ci_3r = bootstrap_ci(pooled_ovs)
    print("-" * 74)
    print(f"Run 1 95% bootstrap CI (n=30):         [{ci_r1[0]:.2f}, {ci_r1[1]:.2f}]")
    print(f"3-Run pooled 95% bootstrap CI (n=30):  [{ci_3r[0]:.2f}, {ci_3r[1]:.2f}]")

    dedup_r1 = statistics.mean([per_run_queries[0][q]["overall"] for q in qids if q not in DEDUP_DROP])
    dedup_3r = statistics.mean([
        statistics.mean([pq[q]["overall"] for pq in per_run_queries])
        for q in qids
        if q not in DEDUP_DROP
    ])
    print(f"Deduplicated 28 queries Overall:       Run 1={dedup_r1:.2f} | 3-Run Mean={dedup_3r:.2f}")
    print("=" * 74)


if __name__ == "__main__":
    main()
