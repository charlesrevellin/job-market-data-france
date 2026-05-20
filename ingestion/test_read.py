# Script : test_read.py
# Rôle : lire le fichier data/raw/jobs.json et afficher les offres pour vérifier que l’ingestion fonctionne


import json
from pathlib import Path

# Chemin vers le fichier qu’on a créé tout à l’heure
file_path = Path("data/raw/jobs.json")

# On lit le fichier
with open(file_path, "r", encoding="utf-8") as f:
    jobs = json.load(f)

# On affiche proprement les offres
for job in jobs:
    print(f"{job['title']} chez {job['company']} - {job['location']}")