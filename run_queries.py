"""run_queries.py — executes queries.sql against clinical_trials.db and writes results.md"""
import sqlite3
import re

conn = sqlite3.connect("clinical_trials.db")
cur = conn.cursor()

with open("queries.sql") as f:
    content = f.read()

# Split into (comment, query) blocks
blocks = re.split(r"\n-- (Q\d+\..*)\n", content)
# blocks[0] is header comment, then alternating title/query
pairs = []
for i in range(1, len(blocks), 2):
    title = blocks[i].strip()
    query = blocks[i + 1].strip().rstrip(";")
    pairs.append((title, query))

lines = ["# Query Results — Clinical Trial Analytics SQL Mini-Project\n"]

for title, query in pairs:
    lines.append(f"### {title}\n")
    lines.append("```sql")
    lines.append(query + ";")
    lines.append("```\n")
    cur.execute(query)
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()
    lines.append("| " + " | ".join(cols) + " |")
    lines.append("|" + "---|" * len(cols))
    for row in rows[:12]:
        lines.append("| " + " | ".join(str(v) for v in row) + " |")
    if len(rows) > 12:
        lines.append(f"\n_({len(rows) - 12} more rows not shown)_")
    lines.append("")

with open("results.md", "w") as f:
    f.write("\n".join(lines))

print("Wrote results.md")
conn.close()
