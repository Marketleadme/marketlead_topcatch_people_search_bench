# Marketlead (TopCatch Agent) on PeopleSearchBench-Recruiting

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25334482.svg)](https://doi.org/10.5281/zenodo.25334482)

Hi, I’m Veronika Klimova. My team and I help companies find specific talent through the Marketlead platform. As of December 16, 2026, we scored 98.14 / 100 (98.14 ± 0.06 across three independent runs)—the highest published score on the recruiting track.

We built our own precision search module for multi-criteria candidate matching and named it **TopCatch Agent**. I wanted to see how well our search performs on [PeopleSearchBench](https://github.com/LessieAI/people-search-bench), so I took on all 30 recruiting queries.

If you spot a mistake, have a question, or would have approached something differently, feel free to [message me on LinkedIn](https://www.linkedin.com/in/veronika-klimova/). I’d love to hear from you.

---

Vendor self-evaluation artifacts and technical report for **Marketlead (TopCatch Agent)** on the 30-query Recruiting track of [PeopleSearchBench](https://github.com/LessieAI/people-search-bench) (`arXiv:2603.27476`, commit `f1afbb9`).

- **Technical Report (PDF):** [report/marketlead-psb-recruiting-technical-report.pdf](report/marketlead-psb-recruiting-technical-report.pdf)
- **Zenodo Archive (DOI):** [10.5281/zenodo.25334482](https://doi.org/10.5281/zenodo.25334482)
- **Author:** Veronika Klimova ([LinkedIn](https://www.linkedin.com/in/veronika-klimova/) · [veronika@topcatch.io](mailto:veronika@topcatch.io))
- **Evaluation Date:** December 16, 2026
- **Evaluator:** Unmodified `LessieAI/people-search-bench` `CriteriaEvaluator` (`google/gemini-3-flash-preview` + live Tavily `advanced` web search)

---

## Headline Results

![PeopleSearchBench-Recruiting Leaderboard](report/figures/fig1_leaderboard.png)

Across three independent judge passes on the exact same frozen 450-profile shortlist (30 queries × 15 candidates, **1,350 candidate evaluations total**, zero edits between passes), **Marketlead (TopCatch Agent)** scored **98.14 / 100** in Run 1—matching its three-run mean of **98.14 ± 0.06**—with **100.00% Effective Coverage (450/450 qualified)** in every pass.

### Comparison Across Published PSB-Recruiting Participants (`n = 30`)

| Platform | Relevance | Coverage | Utility | **Overall** | Source |
|---|---:|---:|---:|---:|---|
| **Marketlead (TopCatch Agent)** | **98.53** | **100.00** | **95.89** | **98.14** | **This report, Run 1** *(3-run mean: 98.14 ± 0.06)* |
| Laidback | 96.10 | 98.70 | 98.70 | 97.80 | [Laidback](https://laidback.so/docs/benchmark) (7-run avg) |
| Kello | 96.90 | 98.00 | 95.00 | 96.60 | [Kello Report](https://kello.ai/papers/kello-alpha-psb-recruiting.pdf) (Dec 2, 2026) |
| Pearch.AI (Pro) | 96.46 | 100.00 | 90.00 | 95.49 | [PSB PR #1](https://github.com/LessieAI/people-search-bench/pull/1) |
| Wrangle (Turbo) | — | — | — | 93.42 | [Wrangle](https://wrangle.ai) |
| Prism | 89.72 | 95.24 | 83.97 | 89.64 | [Prism Report](https://tryprism.com/papers/people-search-benchmark.pdf) (7-run avg) |
| Kretsia | 84.34 | 87.25 | 80.75 | 84.12 | [Kretsia](https://kretsia.com) |
| Lessie | 74.80 | 75.60 | 54.30 | 68.23 | PSB baseline (`arXiv:2603.27476`) |
| Juicebox (PeopleGPT) | 66.10 | 75.30 | 55.80 | 65.73 | PSB baseline (`arXiv:2603.27476`) |
| Exa | 66.20 | 73.80 | 54.00 | 64.67 | PSB baseline (`arXiv:2603.27476`) |
| Claude Code | 59.00 | 46.70 | 45.80 | 50.50 | PSB baseline (`arXiv:2603.27476`) |

### Three-Run Judge Repeatability

| Pass | Relevance | Coverage | Utility | **Overall** | Notes |
|---|---:|---:|---:|---:|---|
| **Run 1 (Primary)** | 98.53 | 100.00 | 95.89 | **98.14** | 0/450 errors; 450/450 qualified (352 full 1.0 matches) |
| **Run 2** | 98.32 | 100.00 | 95.91 | **98.08** | 0/450 errors; 450/450 qualified |
| **Run 3\*** | 98.27 | 100.00 | 96.29 | **98.19** | 0/450 errors\*; 450/450 qualified |
| **3-Run Mean ± SD** | **98.37 ± 0.14** | **100.00 ± 0.00** | **96.03 ± 0.23** | **98.14 ± 0.06** | 95% pooled bootstrap CI `[97.49, 98.67]` |

*\*In Run 3, two queries (`rec_0004` and `rec_0023`) initially hit single-candidate upstream JSON string-termination errors inside the judge (yielding `97.87` Overall unretried) and were re-evaluated on the identical unmodified candidate lists with zero errors.*

### Aggregate Criterion Verdicts Across Three Runs

Following LessieAI’s and Kello’s privacy conventions, individual per-candidate criterion verdicts are withheld; aggregate criterion-check totals across all 450 candidates per pass are shown below:

| Judge Verdict | Run 1 | Run 2 | Run 3 |
|---|---:|---:|---:|
| **Met** | 1,781 *(93.5%)* | 1,788 *(93.9%)* | 1,772 *(93.8%)* |
| **Partially met** | 89 *(4.7%)* | 71 *(3.7%)* | 84 *(4.4%)* |
| **Not met** | 35 *(1.8%)* | 46 *(2.4%)* | 34 *(1.8%)* |
| **Total checks** | **1,905** | **1,905** | **1,890**\* |

*\*Total criterion checks vary slightly across passes (`1,905` vs. `1,890`) because PSB’s LLM criteria extractor decomposes each query fresh per run (one fewer extracted criterion on one query × 15 candidates = −15 checks in Run 3).*

---

## Repository Structure

```text
.
├── report/
│   ├── marketlead-psb-recruiting-technical-report.pdf   # Full 8-page technical report
│   └── figures/
│       ├── fig1_leaderboard.png                         # Main leaderboard chart
│       └── fig2_run1_breakdown.png                      # Run 1 candidate-level breakdown
├── results/
│   ├── summary.json                                     # LessieAI-compatible summary schema
│   ├── leaderboard_comparison.json                      # 11-platform comparison table & sources
│   ├── run1_per_query.csv                               # Per-query metrics (Run 1)
│   ├── run2_per_query.csv                               # Per-query metrics (Run 2)
│   ├── run3_per_query.csv                               # Per-query metrics (Run 3)
│   └── three_run_pooled_per_query.csv                   # Per-query 3-run mean
├── verification/
│   ├── run1_scores_anonymized.json                      # Anonymized numeric scores (Run 1; no PII or criterion statuses)
│   ├── run2_scores_anonymized.json                      # Anonymized numeric scores (Run 2)
│   └── run3_scores_anonymized.json                      # Anonymized numeric scores (Run 3)
└── scripts/
    └── recompute_metrics.py                             # Standalone zero-dependency metric verifier
```

---

## Verify Metric Calculations Locally

```bash
python3 scripts/recompute_metrics.py
```

**Scope & limitations of this script:** `recompute_metrics.py` uses only the Python 3 standard library and verifies all metric aggregations directly from the saved numeric judge grades in `verification/run{1,2,3}_scores_anonymized.json` (padded `nDCG@10`, Effective Coverage, Information Utility, Overall, 3-run mean ± SD, 95% bootstrap CIs, and 28-query deduplicated scores). It does **not** re-run the live LLM judge or Tavily web search against raw candidate profiles, because personal candidate records are withheld for privacy.

---

## Privacy & Verification Policy

- **Real, verifiable professionals:** Every returned candidate corresponds to a real specialist verified against live public web records by the LessieAI evaluator.
- **Aligned with benchmark privacy norms:** Consistent with `LessieAI/people-search-bench`, Kello, Laidback, and Happenstance, candidate names, profile URLs, personal contact details, and individual criterion-level verdicts are excluded from public release.
- **Maintainer verification:** Maintainers of `LessieAI/people-search-bench` or academic reviewers may request full-set verification access via [veronika@topcatch.io](mailto:veronika@topcatch.io).

---

## Citation

```bibtex
@techreport{klimova2026marketlead_psb,
  title  = {Marketlead on PeopleSearchBench-Recruiting: A Technical Report},
  author = {Veronika Klimova},
  institution = {Marketlead (TopCatch Agent)},
  year   = {2026},
  month  = {December},
  doi    = {10.5281/zenodo.25334482},
  url    = {https://doi.org/10.5281/zenodo.25334482}
}
```
