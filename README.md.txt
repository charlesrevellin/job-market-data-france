Projet en cours (end-to-end).


Ce projet est un pipeline complet d’ingestion, de transformation, de stockage et de visualisation d’offres d’emploi dans les métiers de la Data (Data Analyst, Data Engineer, Data Scientist).
Il combine une API publique, des données réalistes, une base SQLite, un pipeline Python structuré et un dashboard Streamlit interactif.

L’objectif est de reproduire un vrai workflow Data Engineering, de la collecte à la visualisation.
🧱 Architecture du projet
Code

Projet-END-to-END/
│
├── ingestion/
│   ├── fetch_jobs_api.py        # Récupération des données depuis l’API
│   ├── clean_jobs.py            # Nettoyage, normalisation, enrichissement
│   └── load_to_sql.py           # Chargement dans la base SQLite
│
├── data/
│   └── database/
│       └── jobs.db              # Base SQLite contenant les offres
│
├── analysis/
│   ├── explore_jobs.py          # Analyse exploratoire (EDA)
│   └── dashboard.py             # Dashboard Streamlit interactif
│
├── config/
│   └── settings.json            # Configuration API
│
└── README.md

🚀 Fonctionnalités principales
🔄 Pipeline d’ingestion

    Connexion à une API d’offres d’emploi (Remotive)

    Récupération des données brutes

    Nettoyage : normalisation des colonnes, formats, suppression des doublons

    Fusion avec un jeu de données réaliste (offres françaises)

    Stockage dans une base SQLite (jobs.db)

    Pipeline exécutable étape par étape ou automatiquement

📊 Dashboard Streamlit

    Aperçu des données

    KPI : nombre total d’offres

    Filtre dynamique par entreprise

    Bouton Rafraîchir les données (exécute tout le pipeline)

    Bouton Réinitialiser les filtres

    Graphiques interactifs (Altair) :

        Top entreprises qui recrutent

        Top localisations

    Interface claire, moderne et responsive

🔧 Installation
1. Cloner le projet
Code

git clone https://github.com/ton-projet.git
cd Projet-END-to-END

2. Installer les dépendances
Code

pip install -r requirements.txt

⚙️ Exécution du pipeline
1. Récupérer les données depuis l’API
Code

python ingestion/fetch_jobs_api.py

2. Nettoyer et normaliser les données
Code

python ingestion/clean_jobs.py

3. Charger les données dans SQLite
Code

python ingestion/load_to_sql.py

📈 Lancer le dashboard Streamlit
Code

streamlit run analysis/dashboard.py

Le dashboard s’ouvre automatiquement dans votre navigateur.
🛠️ Technologies utilisées

    Python 3

    Streamlit

    SQLite

    Pandas

    Altair

    Requests

    VS Code

🔮 Améliorations prévues

    Filtres avancés : contrat, localisation, expérience

    Recherche par mot-clé

    Wordcloud des compétences

    Analyse NLP des descriptions

    Déploiement du dashboard en ligne (Streamlit Cloud / Render)

    Automatisation quotidienne du pipeline (cron / Task Scheduler)

👤 Auteur

Projet réalisé par Charles, dans une démarche d’apprentissage et de construction d’un pipeline Data Engineering complet, de l’API au dashboard.