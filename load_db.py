"""load_db.py — loads clinical_trials.csv into a SQLite database."""
import csv
import sqlite3

conn = sqlite3.connect("clinical_trials.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS clinical_trials")
cur.execute("""
CREATE TABLE clinical_trials (
    nct_id          TEXT PRIMARY KEY,
    title           TEXT,
    condition       TEXT,
    phase           TEXT,
    status          TEXT,
    sponsor_type    TEXT,
    sponsor_name    TEXT,
    country         TEXT,
    enrollment      INTEGER,
    start_date      TEXT,
    completion_date TEXT,
    duration_days   INTEGER
)
""")

with open("clinical_trials.csv", newline="") as f:
    reader = csv.DictReader(f)
    rows = [tuple(r.values()) for r in reader]

cur.executemany(
    "INSERT INTO clinical_trials VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", rows
)
conn.commit()

cur.execute("SELECT COUNT(*) FROM clinical_trials")
print(f"Loaded {cur.fetchone()[0]} rows into clinical_trials.db")
conn.close()
