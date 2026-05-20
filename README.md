# 📊 Job Market Data France

> Pipeline end-to-end d'analyse du marché de l'emploi Data en France  
> **API France Travail → Python → SQLite → Streamlit**

🔗 **[Voir le dashboard en ligne](https://job-market-data-france.streamlit.app/)**

---

## 🎯 Objectif

Reproduire un vrai workflow Data Engineering, de la collecte à la visualisation :  
récupérer des offres d'emploi réelles via l'API officielle France Travail, les nettoyer, les stocker et les explorer via un dashboard interactif.

---

## 🧱 Architecture du projet

job-market-data-france/
│
├── ingestion/
│   ├── fetch_jobs_api.py     # Connexion OAuth2 + fetch multi-keywords
│   ├── clean_jobs.py         # Nettoyage et normalisation des données
│   └── load_to_sql.py        # Chargement dans SQLite
│
├── data/
│   └── database/
│       └── jobs.db           # Base SQLite (~400 offres)
│
├── analysis/
│   └── dashboard.py          # Dashboard Streamlit interactif
│
├── sql/
│   └── create_tables.sql     # Schéma de la base de données
│
├── .env                      # Clés API (non versionné)
├── requirements.txt
└── README.md

---

## 🚀 Fonctionnalités

### 🔄 Pipeline d'ingestion
- Authentification **OAuth2** sur l'API France Travail
- Fetch multi-keywords : `data analyst`, `data scientist`, `data engineer`, `business analyst`, `machine learning`...
- Dédoublonnage automatique des offres
- Filtrage sur les **31 derniers jours**
- Nettoyage et normalisation des champs
- Stockage et accumulation dans **SQLite**

### 📊 Dashboard Streamlit
- **Bannière** moderne et identité visuelle cohérente
- **KPI dynamiques** : offres affichées, entreprises, localisations, types de contrats
- **Filtres sidebar** : entreprise, type de contrat, localisation
- **Reset des filtres** en un clic
- **Refresh des données** directement depuis le dashboard
- **Graphiques Altair interactifs** :
  - Top entreprises qui recrutent
  - Top localisations
  - Répartition des types de contrats
  - Compétences les plus demandées
  - Tendances temporelles des offres
- **Tableau interactif** des offres

---

## 🔧 Installation

```bash
git clone https://github.com/charlesrevellin/job-market-data-france.git
cd job-market-data-france
pip install -r requirements.txt
```

Créer un fichier `.env` à la racine :

CLIENT_ID=votre_client_id
CLIENT_SECRET=votre_client_secret

---

## ⚙️ Exécution du pipeline

```bash
python ingestion/fetch_jobs_api.py   # Fetch les offres
python ingestion/clean_jobs.py       # Nettoyage
python ingestion/load_to_sql.py      # Chargement SQLite
streamlit run analysis/dashboard.py  # Lancement dashboard
```

---

## 🛠️ Stack technique

| Outil | Rôle |
|---|---|
| Python 3 | Langage principal |
| Requests | Appels API REST + OAuth2 |
| Pandas | Manipulation des données |
| SQLite | Base de données locale |
| Streamlit | Dashboard interactif |
| Altair | Visualisations |
| Git / GitHub | Versioning |
| Streamlit Cloud | Déploiement |

---

## 🔮 Améliorations prévues

- Automatisation quotidienne du pipeline (Task Scheduler / cron)
- Wordcloud des compétences
- Analyse NLP des descriptions
- Carte géographique des offres par région
- Alertes par email sur nouvelles offres

---

## 👤 Auteur

**Charles Revellin**  
Projet personnel — Data Engineering end-to-end  
[GitHub](https://github.com/charlesrevellin)

