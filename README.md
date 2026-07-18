# Clinical Trial Analytics — SQL Mini-Project

A self-contained SQL project analyzing clinical trial data to answer real
pharma/biotech operations questions: which conditions draw the most trial
activity, how trial duration and enrollment vary by phase, which sponsors
run the most trials, and where non-completion risk concentrates.

Built as a fast, focused portfolio piece to demonstrate applied SQL skills
on a life-sciences dataset — relevant to Program Manager, Business Analyst,
and Trainee Engineer (AI/Life Sciences) roles in biopharma.

**Skills demonstrated:** SQL (JOINs, GROUP BY, HAVING, CASE/conditional
logic, subqueries), relational database design, SQLite, Python (data
generation and scripting), data analysis and reporting.

## ⚠️ About the data

The dataset (`clinical_trials.csv`, 260 records) is **synthetic sample data**
generated to mirror the real structure of ClinicalTrials.gov records —
same fields (condition, phase, sponsor, enrollment, status, dates), same
realistic phase/status/sponsor distributions. It is **not** scraped or
downloaded from ClinicalTrials.gov. This was a deliberate choice to get a
working, shareable project built quickly; the SQL skills and the query
logic transfer directly to the real dataset if you want to extend this
later (ClinicalTrials.gov publishes a full downloadable dataset).

## Project structure

```
clinical_trials_project/
├── generate_data.py   # generates the sample dataset (documented, reproducible)
├── clinical_trials.csv
├── load_db.py         # loads the CSV into a SQLite database
├── clinical_trials.db
├── queries.sql        # 15 SQL queries answering real analytical questions
├── run_queries.py     # runs all queries, outputs results.md
├── results.md          # full query output (tables)
└── README.md           # this file
```

## How to run it yourself

```bash
python3 generate_data.py   # creates clinical_trials.csv
python3 load_db.py         # creates clinical_trials.db
python3 run_queries.py     # runs queries.sql, writes results.md
```

Or open `clinical_trials.db` in any SQLite browser (e.g., DB Browser for
SQLite) and run the queries in `queries.sql` directly.

## Key findings

- **COVID-19, Alzheimer's Disease, and Ulcerative Colitis** are the three
  most-studied conditions in the dataset, each with 16–19 trials.
- **Phase 3 trials run longest** (889 days on average) and enroll the most
  patients (633 on average) — consistent with real-world expectations,
  since Phase 3 is the large-scale efficacy stage before approval.
- The overall **non-completion rate** (terminated + withdrawn + suspended)
  is about **19–20%** across all trials, but it's uneven: **Government-
  sponsored trials show the highest non-completion rate (32%)**, while
  **Industry-sponsored trials are the most likely to finish (84% completion
  proxy)** — a pattern worth digging into further with real data.
- **HIV Infection and Type 2 Diabetes** show the highest per-condition
  non-completion rates (45.5% and 35.7%), flagging them as areas where
  trial design or recruitment may need attention.
- Trial **enrollment size hasn't trended sharply up or down 2019–2024** in
  this sample — it fluctuates year to year rather than showing a clean trend.

*(Full output for all 15 queries is in `results.md`.)*
