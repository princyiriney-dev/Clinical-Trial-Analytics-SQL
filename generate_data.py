"""
generate_data.py
Generates a realistic SAMPLE clinical-trials dataset for a portfolio project.

This is synthetic data modeled on the real structure of ClinicalTrials.gov
records (fields, phase names, sponsor types, status categories) — it is
NOT scraped or downloaded from ClinicalTrials.gov. It exists so the project
can be built and shared quickly, with realistic patterns and distributions
that make the SQL analysis meaningful.
"""

import csv
import random
from datetime import date, timedelta

random.seed(42)

CONDITIONS = [
    "Type 2 Diabetes", "Breast Cancer", "Rheumatoid Arthritis", "Alzheimer's Disease",
    "Parkinson's Disease", "Chronic Kidney Disease", "Asthma", "Major Depressive Disorder",
    "Hypertension", "Non-Small Cell Lung Cancer", "Psoriasis", "Multiple Sclerosis",
    "Ulcerative Colitis", "Obesity", "COVID-19", "Osteoarthritis", "Epilepsy",
    "Chronic Obstructive Pulmonary Disease", "HIV Infection", "Migraine",
]

PHASES = ["Phase 1", "Phase 1/Phase 2", "Phase 2", "Phase 2/Phase 3", "Phase 3", "Phase 4"]
PHASE_WEIGHTS = [0.18, 0.08, 0.28, 0.08, 0.28, 0.10]

STATUSES = ["Completed", "Recruiting", "Active, not recruiting", "Terminated", "Withdrawn", "Suspended"]
STATUS_WEIGHTS = [0.45, 0.20, 0.15, 0.10, 0.06, 0.04]

SPONSOR_TYPES = ["Industry", "Academic", "Government", "Other"]
SPONSOR_TYPE_WEIGHTS = [0.55, 0.30, 0.10, 0.05]

INDUSTRY_SPONSORS = [
    "Novartis", "Pfizer", "Roche", "AstraZeneca", "Merck", "Sanofi", "GSK",
    "Bristol Myers Squibb", "Eli Lilly", "AbbVie", "Biogen", "Gilead Sciences",
    "Amgen", "Takeda", "Regeneron",
]
ACADEMIC_SPONSORS = [
    "Stanford University", "Johns Hopkins University", "Mayo Clinic",
    "University of Oxford", "Harvard Medical School", "UCSF",
    "All India Institute of Medical Sciences", "National University of Singapore",
]
GOV_SPONSORS = ["National Institutes of Health", "NHS England", "Indian Council of Medical Research"]
OTHER_SPONSORS = ["Bill & Melinda Gates Foundation", "Wellcome Trust", "PATH"]

COUNTRIES = ["United States", "India", "United Kingdom", "Germany", "France",
             "Canada", "Australia", "Japan", "Brazil", "South Africa"]

N = 260


def pick(items, weights):
    return random.choices(items, weights=weights, k=1)[0]


def sponsor_for_type(sponsor_type):
    if sponsor_type == "Industry":
        return random.choice(INDUSTRY_SPONSORS)
    if sponsor_type == "Academic":
        return random.choice(ACADEMIC_SPONSORS)
    if sponsor_type == "Government":
        return random.choice(GOV_SPONSORS)
    return random.choice(OTHER_SPONSORS)


def random_date(start_year, end_year):
    start = date(start_year, 1, 1)
    end = date(end_year, 12, 31)
    delta = (end - start).days
    return start + timedelta(days=random.randint(0, delta))


rows = []
for i in range(1, N + 1):
    nct_id = f"NCT{60000000 + i * 37 % 900000:07d}"
    condition = random.choice(CONDITIONS)
    phase = pick(PHASES, PHASE_WEIGHTS)
    status = pick(STATUSES, STATUS_WEIGHTS)
    sponsor_type = pick(SPONSOR_TYPES, SPONSOR_TYPE_WEIGHTS)
    sponsor_name = sponsor_for_type(sponsor_type)
    country = random.choice(COUNTRIES)

    start_dt = random_date(2019, 2024)
    # Phase influences typical duration
    base_days = {"Phase 1": 240, "Phase 1/Phase 2": 420, "Phase 2": 540,
                 "Phase 2/Phase 3": 660, "Phase 3": 900, "Phase 4": 480}[phase]
    duration = max(60, int(random.gauss(base_days, base_days * 0.35)))
    completion_dt = start_dt + timedelta(days=duration)

    enrollment = max(10, int(random.gauss(
        {"Phase 1": 60, "Phase 1/Phase 2": 120, "Phase 2": 220,
         "Phase 2/Phase 3": 350, "Phase 3": 600, "Phase 4": 900}[phase],
        150)))

    rows.append({
        "nct_id": nct_id,
        "title": f"A Study of an Investigational Treatment for {condition}",
        "condition": condition,
        "phase": phase,
        "status": status,
        "sponsor_type": sponsor_type,
        "sponsor_name": sponsor_name,
        "country": country,
        "enrollment": enrollment,
        "start_date": start_dt.isoformat(),
        "completion_date": completion_dt.isoformat(),
        "duration_days": duration,
    })

with open("clinical_trials.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)

print(f"Generated {len(rows)} rows -> clinical_trials.csv")
