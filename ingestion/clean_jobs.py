import json
from pathlib import Path

# Fichier brut venant de l'API France Travail
raw_path = Path("data/raw/offres_api.json")

# Fichier nettoyé
clean_path = Path("data/clean/jobs_clean.json")
clean_path.parent.mkdir(parents=True, exist_ok=True)

with open(raw_path, "r", encoding="utf-8") as f:
    raw_data = json.load(f)

# Les offres sont dans la clé "resultats"
raw_jobs = raw_data.get("resultats", [])

clean_jobs = []
for job in raw_jobs:
    # Salaire
    salaire = job.get("salaire", {})
    
    # Lieu de travail
    lieu = job.get("lieuTravail", {})
    
    clean_jobs.append({
        "job_id":       job.get("id"),
        "title":        job.get("intitule"),
        "company":      job.get("entreprise", {}).get("nom"),
        "location":     lieu.get("libelle"),
        "contract":     job.get("typeContratLibelle"),
        "experience":   job.get("experienceLibelle"),
        "salary":       salaire.get("libelle"),
        "description":  job.get("description"),
        "url":          job.get("origineOffre", {}).get("urlOrigine"),
        "date_posted":  job.get("dateCreation")
    })

with open(clean_path, "w", encoding="utf-8") as f:
    json.dump(clean_jobs, f, ensure_ascii=False, indent=4)

print(f"✔️ {len(clean_jobs)} offres nettoyées et sauvegardées dans jobs_clean.json")