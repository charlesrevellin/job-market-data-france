import sqlite3
import pandas as pd

# Connexion à la base SQLite
conn = sqlite3.connect("data/database/jobs.db")

# Charger la table jobs dans un DataFrame
df = pd.read_sql_query("SELECT * FROM jobs", conn)

print("\n=== Aperçu des données ===")
print(df.head())

print("\n=== Nombre total d'offres ===")
print(len(df))

print("\n=== Top 10 des entreprises qui recrutent le plus ===")
print(df["company"].value_counts().head(10))

print("\n=== Top 10 des localisations ===")
print(df["location"].value_counts().head(10))

print("\n=== Types de contrats ===")
print(df["contract"].value_counts())

conn.close()
