import json
import sqlite3
from pathlib import Path

clean_path = Path("data/clean/jobs_clean.json")
with open(clean_path, "r", encoding="utf-8") as f:
    jobs = json.load(f)

db_path = Path("data/database/jobs.db")
db_path.parent.mkdir(parents=True, exist_ok=True)
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

sql_path = Path("sql/create_tables.sql")
with open(sql_path, "r", encoding="utf-8") as f:
    create_sql = f.read()
cursor.executescript(create_sql)

insert_query = """
INSERT OR REPLACE INTO jobs (
    job_id, title, company, location, contract,
    experience, salary, description, url, date_posted
) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
"""

for job in jobs:
    cursor.execute(insert_query, (
        job.get("job_id"),
        job.get("title"),
        job.get("company"),
        job.get("location"),
        job.get("contract"),
        job.get("experience"),
        job.get("salary"),
        job.get("description"),
        job.get("url"),
        job.get("date_posted")
    ))

conn.commit()
conn.close()
print(f"✔️ {len(jobs)} offres insérées dans jobs.db")