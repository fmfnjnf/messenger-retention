"""Reproduce the analysis using the included synthetic event data."""
import csv
import sqlite3
from pathlib import Path

base = Path(__file__).resolve().parent
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE retention (uid INTEGER, day INTEGER, event TEXT)")
with (base / "data.csv").open(newline="", encoding="utf-8") as source:
    reader = csv.reader(source)
    assert next(reader) == ['uid', 'day', 'event']
    db.executemany("INSERT INTO retention VALUES (?, ?, ?)", reader)

query = (base / "analysis.sql").read_text(encoding="utf-8")
cursor = db.execute(query)
rows = cursor.fetchall()
with (base / "result.csv").open("w", newline="", encoding="utf-8") as dest:
    writer = csv.writer(dest)
    writer.writerow([col[0] for col in cursor.description])
    writer.writerows(rows)
for row in rows:
    print(*row)
db.close()
