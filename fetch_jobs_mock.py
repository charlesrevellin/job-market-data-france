# Script : fetch_jobs_mock.py 
# Rôle : générer quelques offres d'emploi mock simples pour tester le pipeline end-to-end

import json
from datetime import datetime
from pathlib import Path

def fetch_jobs_mock():
    jobs = [
        {
            "job_id": "1",
            "title": "Data Analyst",
            "company": "Company A",
            "location": "Paris",
            "contract": "CDI",
            "experience": "Junior",
            "date_collected": datetime.now().isoformat()
        },
        {
            "job_id": "2",
            "title": "Data Scientist",
            "company": "Company B",
            "location": "Lyon",
            "contract": "CDI",
            "experience": "Confirmé",
            "date_collected": datetime.now().isoformat()
        }
    ]
    return jobs

def save_raw_jobs(jobs):
    output_path = Path("data/raw/jobs.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(jobs, f, ensure_ascii=False, indent=2) 

# --- Ici on appelle les fonctions ---
if __name__ == "__main__":
    jobs = fetch_jobs_mock()
    save_raw_jobs(jobs)
    print("OK : jobs.json créé")

