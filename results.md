# Query Results — Clinical Trial Analytics SQL Mini-Project

### Q1. Which conditions have the most trials on record?

```sql
SELECT condition, COUNT(*) AS trial_count
FROM clinical_trials
GROUP BY condition
ORDER BY trial_count DESC
LIMIT 10;
```

| condition | trial_count |
|---|---|
| COVID-19 | 19 |
| Alzheimer's Disease | 18 |
| Ulcerative Colitis | 16 |
| Non-Small Cell Lung Cancer | 16 |
| Osteoarthritis | 15 |
| Chronic Obstructive Pulmonary Disease | 15 |
| Type 2 Diabetes | 14 |
| Parkinson's Disease | 14 |
| Major Depressive Disorder | 14 |
| Hypertension | 14 |

### Q2. What is the average trial duration (days) by phase?

```sql
SELECT phase, ROUND(AVG(duration_days), 1) AS avg_duration_days, COUNT(*) AS n_trials
FROM clinical_trials
GROUP BY phase
ORDER BY avg_duration_days DESC;
```

| phase | avg_duration_days | n_trials |
|---|---|---|
| Phase 3 | 888.8 | 68 |
| Phase 2/Phase 3 | 699.4 | 15 |
| Phase 2 | 534.0 | 80 |
| Phase 4 | 514.0 | 23 |
| Phase 1/Phase 2 | 508.0 | 22 |
| Phase 1 | 234.3 | 52 |

### Q3. Which sponsors run the most trials overall?

```sql
SELECT sponsor_name, sponsor_type, COUNT(*) AS trial_count
FROM clinical_trials
GROUP BY sponsor_name, sponsor_type
ORDER BY trial_count DESC
LIMIT 10;
```

| sponsor_name | sponsor_type | trial_count |
|---|---|---|
| Regeneron | Industry | 15 |
| Harvard Medical School | Academic | 14 |
| Sanofi | Industry | 13 |
| UCSF | Academic | 13 |
| NHS England | Government | 12 |
| National University of Singapore | Academic | 12 |
| Amgen | Industry | 11 |
| Eli Lilly | Industry | 11 |
| Pfizer | Industry | 11 |
| AbbVie | Industry | 10 |

### Q4. What share of trials falls into each status category?

```sql
SELECT status,
       COUNT(*) AS trial_count,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM clinical_trials), 1) AS pct_of_total
FROM clinical_trials
GROUP BY status
ORDER BY trial_count DESC;
```

| status | trial_count | pct_of_total |
|---|---|---|
| Completed | 109 | 41.9 |
| Recruiting | 55 | 21.2 |
| Active, not recruiting | 45 | 17.3 |
| Terminated | 22 | 8.5 |
| Withdrawn | 19 | 7.3 |
| Suspended | 10 | 3.8 |

### Q5. What is the "non-completion" rate (Terminated + Withdrawn + Suspended) by sponsor type?

```sql
SELECT sponsor_type,
       COUNT(*) AS total_trials,
       SUM(CASE WHEN status IN ('Terminated','Withdrawn','Suspended') THEN 1 ELSE 0 END) AS non_completed,
       ROUND(100.0 * SUM(CASE WHEN status IN ('Terminated','Withdrawn','Suspended') THEN 1 ELSE 0 END)
             / COUNT(*), 1) AS non_completion_rate_pct
FROM clinical_trials
GROUP BY sponsor_type
ORDER BY non_completion_rate_pct DESC;
```

| sponsor_type | total_trials | non_completed | non_completion_rate_pct |
|---|---|---|---|
| Government | 28 | 9 | 32.1 |
| Other | 13 | 3 | 23.1 |
| Academic | 79 | 17 | 21.5 |
| Industry | 140 | 22 | 15.7 |

### Q6. Average enrollment size by phase.

```sql
SELECT phase, ROUND(AVG(enrollment), 0) AS avg_enrollment, COUNT(*) AS n_trials
FROM clinical_trials
GROUP BY phase
ORDER BY avg_enrollment DESC;
```

| phase | avg_enrollment | n_trials |
|---|---|---|
| Phase 4 | 939.0 | 23 |
| Phase 3 | 633.0 | 68 |
| Phase 2/Phase 3 | 373.0 | 15 |
| Phase 2 | 228.0 | 80 |
| Phase 1/Phase 2 | 159.0 | 22 |
| Phase 1 | 98.0 | 52 |

### Q7. Top 5 conditions by total enrollment (patient volume), not just trial count.

```sql
SELECT condition, SUM(enrollment) AS total_patients_enrolled, COUNT(*) AS n_trials
FROM clinical_trials
GROUP BY condition
ORDER BY total_patients_enrolled DESC
LIMIT 5;
```

| condition | total_patients_enrolled | n_trials |
|---|---|---|
| Ulcerative Colitis | 8174 | 16 |
| COVID-19 | 7279 | 19 |
| Major Depressive Disorder | 6495 | 14 |
| Non-Small Cell Lung Cancer | 5944 | 16 |
| Alzheimer's Disease | 5604 | 18 |

### Q8. Which country hosts the most trials, and what's the average enrollment there?

```sql
SELECT country, COUNT(*) AS trial_count, ROUND(AVG(enrollment), 0) AS avg_enrollment
FROM clinical_trials
GROUP BY country
ORDER BY trial_count DESC;
```

| country | trial_count | avg_enrollment |
|---|---|---|
| South Africa | 35 | 307.0 |
| Canada | 31 | 325.0 |
| Brazil | 31 | 350.0 |
| Japan | 28 | 394.0 |
| India | 27 | 414.0 |
| United Kingdom | 23 | 357.0 |
| United States | 22 | 530.0 |
| Australia | 22 | 369.0 |
| Germany | 21 | 322.0 |
| France | 20 | 420.0 |

### Q9. Trend: how many trials started each year?

```sql
SELECT SUBSTR(start_date, 1, 4) AS start_year, COUNT(*) AS trials_started
FROM clinical_trials
GROUP BY start_year
ORDER BY start_year;
```

| start_year | trials_started |
|---|---|
| 2019 | 40 |
| 2020 | 36 |
| 2021 | 48 |
| 2022 | 51 |
| 2023 | 48 |
| 2024 | 37 |

### Q10. Industry vs. Academic: average trial size and duration comparison.

```sql
SELECT sponsor_type,
       ROUND(AVG(enrollment), 0) AS avg_enrollment,
       ROUND(AVG(duration_days), 0) AS avg_duration_days,
       COUNT(*) AS n_trials
FROM clinical_trials
WHERE sponsor_type IN ('Industry', 'Academic')
GROUP BY sponsor_type;
```

| sponsor_type | avg_enrollment | avg_duration_days | n_trials |
|---|---|---|---|
| Academic | 375.0 | 549.0 | 79 |
| Industry | 376.0 | 576.0 | 140 |

### Q11. Longest-running active trials still recruiting or active (candidates for status review).

```sql
SELECT nct_id, condition, sponsor_name, start_date, duration_days
FROM clinical_trials
WHERE status IN ('Recruiting', 'Active, not recruiting')
ORDER BY duration_days DESC
LIMIT 10;
```

| nct_id | condition | sponsor_name | start_date | duration_days |
|---|---|---|---|---|
| NCT60004884 | Parkinson's Disease | Pfizer | 2023-11-04 | 1324 |
| NCT60000555 | Non-Small Cell Lung Cancer | Sanofi | 2024-12-12 | 1271 |
| NCT60008325 | Ulcerative Colitis | Biogen | 2021-01-26 | 1256 |
| NCT60004958 | Obesity | PATH | 2022-12-11 | 1198 |
| NCT60008288 | COVID-19 | Sanofi | 2021-03-02 | 1179 |
| NCT60008399 | Hypertension | Pfizer | 2022-06-10 | 1157 |
| NCT60002479 | HIV Infection | Amgen | 2020-05-10 | 1016 |
| NCT60006438 | Alzheimer's Disease | Novartis | 2022-10-18 | 975 |
| NCT60000888 | Obesity | National Institutes of Health | 2020-02-06 | 951 |
| NCT60008436 | Non-Small Cell Lung Cancer | NHS England | 2021-06-23 | 932 |

### Q12. Which condition has the highest non-completion (terminated/withdrawn) rate? (min 5 trials)

```sql
SELECT condition,
       COUNT(*) AS total_trials,
       SUM(CASE WHEN status IN ('Terminated','Withdrawn','Suspended') THEN 1 ELSE 0 END) AS non_completed,
       ROUND(100.0 * SUM(CASE WHEN status IN ('Terminated','Withdrawn','Suspended') THEN 1 ELSE 0 END)
             / COUNT(*), 1) AS non_completion_rate_pct
FROM clinical_trials
GROUP BY condition
HAVING COUNT(*) >= 5
ORDER BY non_completion_rate_pct DESC
LIMIT 5;
```

| condition | total_trials | non_completed | non_completion_rate_pct |
|---|---|---|---|
| HIV Infection | 11 | 5 | 45.5 |
| Type 2 Diabetes | 14 | 5 | 35.7 |
| Breast Cancer | 12 | 4 | 33.3 |
| Epilepsy | 10 | 3 | 30.0 |
| Psoriasis | 7 | 2 | 28.6 |

### Q13. Phase distribution within a single condition (example: Breast Cancer).

```sql
SELECT phase, COUNT(*) AS trial_count
FROM clinical_trials
WHERE condition = 'Breast Cancer'
GROUP BY phase
ORDER BY trial_count DESC;
```

| phase | trial_count |
|---|---|
| Phase 2 | 5 |
| Phase 1 | 3 |
| Phase 4 | 2 |
| Phase 3 | 2 |

### Q14. Sponsors active in 3 or more distinct conditions (breadth of pipeline).

```sql
SELECT sponsor_name, COUNT(DISTINCT condition) AS distinct_conditions, COUNT(*) AS total_trials
FROM clinical_trials
GROUP BY sponsor_name
HAVING distinct_conditions >= 3
ORDER BY distinct_conditions DESC, total_trials DESC;
```

| sponsor_name | distinct_conditions | total_trials |
|---|---|---|
| Harvard Medical School | 13 | 14 |
| UCSF | 11 | 13 |
| NHS England | 11 | 12 |
| National University of Singapore | 11 | 12 |
| Sanofi | 10 | 13 |
| Pfizer | 10 | 11 |
| Regeneron | 9 | 15 |
| Eli Lilly | 9 | 11 |
| Merck | 9 | 10 |
| Bristol Myers Squibb | 9 | 9 |
| National Institutes of Health | 9 | 9 |
| Amgen | 8 | 11 |

_(17 more rows not shown)_

### Q15. Year-over-year change in average enrollment size (are trials getting bigger or smaller?).

```sql
SELECT SUBSTR(start_date, 1, 4) AS start_year,
       ROUND(AVG(enrollment), 0) AS avg_enrollment,
       COUNT(*) AS n_trials
FROM clinical_trials
GROUP BY start_year
ORDER BY start_year;
```

| start_year | avg_enrollment | n_trials |
|---|---|---|
| 2019 | 322.0 | 40 |
| 2020 | 410.0 | 36 |
| 2021 | 345.0 | 48 |
| 2022 | 406.0 | 51 |
| 2023 | 363.0 | 48 |
| 2024 | 397.0 | 37 |
