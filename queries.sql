-- ============================================================
-- Clinical Trial Analytics — SQL Mini-Project
-- Database: clinical_trials.db | Table: clinical_trials
-- ============================================================

-- Q1. Which conditions have the most trials on record?
SELECT condition, COUNT(*) AS trial_count
FROM clinical_trials
GROUP BY condition
ORDER BY trial_count DESC
LIMIT 10;

-- Q2. What is the average trial duration (days) by phase?
SELECT phase, ROUND(AVG(duration_days), 1) AS avg_duration_days, COUNT(*) AS n_trials
FROM clinical_trials
GROUP BY phase
ORDER BY avg_duration_days DESC;

-- Q3. Which sponsors run the most trials overall?
SELECT sponsor_name, sponsor_type, COUNT(*) AS trial_count
FROM clinical_trials
GROUP BY sponsor_name, sponsor_type
ORDER BY trial_count DESC
LIMIT 10;

-- Q4. What share of trials falls into each status category?
SELECT status,
       COUNT(*) AS trial_count,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM clinical_trials), 1) AS pct_of_total
FROM clinical_trials
GROUP BY status
ORDER BY trial_count DESC;

-- Q5. What is the "non-completion" rate (Terminated + Withdrawn + Suspended) by sponsor type?
SELECT sponsor_type,
       COUNT(*) AS total_trials,
       SUM(CASE WHEN status IN ('Terminated','Withdrawn','Suspended') THEN 1 ELSE 0 END) AS non_completed,
       ROUND(100.0 * SUM(CASE WHEN status IN ('Terminated','Withdrawn','Suspended') THEN 1 ELSE 0 END)
             / COUNT(*), 1) AS non_completion_rate_pct
FROM clinical_trials
GROUP BY sponsor_type
ORDER BY non_completion_rate_pct DESC;

-- Q6. Average enrollment size by phase.
SELECT phase, ROUND(AVG(enrollment), 0) AS avg_enrollment, COUNT(*) AS n_trials
FROM clinical_trials
GROUP BY phase
ORDER BY avg_enrollment DESC;

-- Q7. Top 5 conditions by total enrollment (patient volume), not just trial count.
SELECT condition, SUM(enrollment) AS total_patients_enrolled, COUNT(*) AS n_trials
FROM clinical_trials
GROUP BY condition
ORDER BY total_patients_enrolled DESC
LIMIT 5;

-- Q8. Which country hosts the most trials, and what's the average enrollment there?
SELECT country, COUNT(*) AS trial_count, ROUND(AVG(enrollment), 0) AS avg_enrollment
FROM clinical_trials
GROUP BY country
ORDER BY trial_count DESC;

-- Q9. Trend: how many trials started each year?
SELECT SUBSTR(start_date, 1, 4) AS start_year, COUNT(*) AS trials_started
FROM clinical_trials
GROUP BY start_year
ORDER BY start_year;

-- Q10. Industry vs. Academic: average trial size and duration comparison.
SELECT sponsor_type,
       ROUND(AVG(enrollment), 0) AS avg_enrollment,
       ROUND(AVG(duration_days), 0) AS avg_duration_days,
       COUNT(*) AS n_trials
FROM clinical_trials
WHERE sponsor_type IN ('Industry', 'Academic')
GROUP BY sponsor_type;

-- Q11. Longest-running active trials still recruiting or active (candidates for status review).
SELECT nct_id, condition, sponsor_name, start_date, duration_days
FROM clinical_trials
WHERE status IN ('Recruiting', 'Active, not recruiting')
ORDER BY duration_days DESC
LIMIT 10;

-- Q12. Which condition has the highest non-completion (terminated/withdrawn) rate? (min 5 trials)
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

-- Q13. Phase distribution within a single condition (example: Breast Cancer).
SELECT phase, COUNT(*) AS trial_count
FROM clinical_trials
WHERE condition = 'Breast Cancer'
GROUP BY phase
ORDER BY trial_count DESC;

-- Q14. Sponsors active in 3 or more distinct conditions (breadth of pipeline).
SELECT sponsor_name, COUNT(DISTINCT condition) AS distinct_conditions, COUNT(*) AS total_trials
FROM clinical_trials
GROUP BY sponsor_name
HAVING distinct_conditions >= 3
ORDER BY distinct_conditions DESC, total_trials DESC;

-- Q15. Year-over-year change in average enrollment size (are trials getting bigger or smaller?).
SELECT SUBSTR(start_date, 1, 4) AS start_year,
       ROUND(AVG(enrollment), 0) AS avg_enrollment,
       COUNT(*) AS n_trials
FROM clinical_trials
GROUP BY start_year
ORDER BY start_year;
