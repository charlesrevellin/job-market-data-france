import streamlit as st
import sqlite3
import pandas as pd
import altair as alt
import subprocess
from datetime import datetime

# ---------------------------------------------------------
# CONFIGURATION GÉNÉRALE
# ---------------------------------------------------------
st.set_page_config(
    page_title="Job Market Data France",
    page_icon="📊",
    layout="wide"
)

# ---------------------------------------------------------
# BANNIÈRE
# ---------------------------------------------------------
st.markdown("""
    <div style="
        background: linear-gradient(90deg, #1F77B4 0%, #0d47a1 100%);
        padding: 1.5rem 2rem;
        border-radius: 12px;
        margin-bottom: 1.5rem;
    ">
        <h1 style="color: white; margin: 0; font-size: 2rem;">📊 Job Market Data France</h1>
        <p style="color: #cce4ff; margin: 0.3rem 0 0 0; font-size: 1rem;">
            Analyse du marché de l'emploi Data en France — Source : API France Travail
        </p>
    </div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# SIDEBAR : ACTIONS
# ---------------------------------------------------------
st.sidebar.header("⚙️ Options")

if st.sidebar.button("🔄 Rafraîchir les données"):
    with st.spinner("Mise à jour des données..."):
        subprocess.run(["python", "ingestion/fetch_jobs_api.py"])
        subprocess.run(["python", "ingestion/clean_jobs.py"])
        subprocess.run(["python", "ingestion/load_to_sql.py"])
    st.cache_data.clear()
    st.sidebar.success("Données mises à jour !")
    st.rerun()

if st.sidebar.button("❌ Réinitialiser les filtres"):
    for key in ["company_filter", "contract_filter", "location_filter"]:
        st.session_state[key] = "Toutes" if key != "contract_filter" else "Tous"
    st.rerun()

# ---------------------------------------------------------
# CHARGEMENT DES DONNÉES
# ---------------------------------------------------------
@st.cache_data
def load_data():
    conn = sqlite3.connect("data/database/jobs.db")
    df = pd.read_sql_query("SELECT * FROM jobs", conn)
    conn.close()
    return df

df = load_data()

# ---------------------------------------------------------
# FILTRES SIDEBAR
# ---------------------------------------------------------
st.sidebar.subheader("🔍 Filtres")

companies = ["Toutes"] + sorted(df["company"].dropna().unique().tolist())
if "company_filter" not in st.session_state:
    st.session_state["company_filter"] = "Toutes"
selected_company = st.sidebar.selectbox(
    "Entreprise", companies,
    index=companies.index(st.session_state["company_filter"])
)
st.session_state["company_filter"] = selected_company

contracts = ["Tous"] + sorted(df["contract"].dropna().unique().tolist())
if "contract_filter" not in st.session_state:
    st.session_state["contract_filter"] = "Tous"
selected_contract = st.sidebar.selectbox(
    "Type de contrat", contracts,
    index=contracts.index(st.session_state["contract_filter"])
)
st.session_state["contract_filter"] = selected_contract

locations = ["Toutes"] + sorted(df["location"].dropna().unique().tolist())
if "location_filter" not in st.session_state:
    st.session_state["location_filter"] = "Toutes"
selected_location = st.sidebar.selectbox(
    "Localisation", locations,
    index=locations.index(st.session_state["location_filter"])
)
st.session_state["location_filter"] = selected_location

df_filtered = df.copy()
if selected_company != "Toutes":
    df_filtered = df_filtered[df_filtered["company"] == selected_company]
if selected_contract != "Tous":
    df_filtered = df_filtered[df_filtered["contract"] == selected_contract]
if selected_location != "Toutes":
    df_filtered = df_filtered[df_filtered["location"] == selected_location]

st.sidebar.markdown(f"**{len(df_filtered)} offres affichées**")
st.sidebar.caption(f"Mise à jour : {datetime.now().strftime('%d/%m/%Y à %Hh%M')}")

# ---------------------------------------------------------
# KPI
# ---------------------------------------------------------
col1, col2, col3, col4 = st.columns(4)

col1.markdown(f"""
    <div style="background:#f0f7ff;border-left:4px solid #1F77B4;padding:1rem;border-radius:8px;">
        <div style="font-size:0.85rem;color:#555;">📁 Offres affichées</div>
        <div style="font-size:2rem;font-weight:bold;color:#1F77B4;">{len(df_filtered)}</div>
        <div style="font-size:0.75rem;color:#999;">sur {len(df)} au total</div>
    </div>
""", unsafe_allow_html=True)

col2.markdown(f"""
    <div style="background:#f0f7ff;border-left:4px solid #1F77B4;padding:1rem;border-radius:8px;">
        <div style="font-size:0.85rem;color:#555;">🏢 Entreprises</div>
        <div style="font-size:2rem;font-weight:bold;color:#1F77B4;">{df_filtered["company"].nunique()}</div>
        <div style="font-size:0.75rem;color:#999;">entreprises uniques</div>
    </div>
""", unsafe_allow_html=True)

col3.markdown(f"""
    <div style="background:#f0f7ff;border-left:4px solid #1F77B4;padding:1rem;border-radius:8px;">
        <div style="font-size:0.85rem;color:#555;">📍 Localisations</div>
        <div style="font-size:2rem;font-weight:bold;color:#1F77B4;">{df_filtered["location"].nunique()}</div>
        <div style="font-size:0.75rem;color:#999;">villes / régions</div>
    </div>
""", unsafe_allow_html=True)

col4.markdown(f"""
    <div style="background:#f0f7ff;border-left:4px solid #1F77B4;padding:1rem;border-radius:8px;">
        <div style="font-size:0.85rem;color:#555;">📄 Types de contrats</div>
        <div style="font-size:2rem;font-weight:bold;color:#1F77B4;">{df_filtered["contract"].nunique()}</div>
        <div style="font-size:0.75rem;color:#999;">types différents</div>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------------------------------------------------------
# ONGLETS
# ---------------------------------------------------------
tab1, tab2, tab3 = st.tabs(["📌 Vue générale", "🧠 Compétences", "📈 Tendances"])

COULEUR = "#1F77B4"

# ---------------------------------------------------------
# ONGLET 1 : VUE GÉNÉRALE
# ---------------------------------------------------------
with tab1:
    st.markdown("### 🏢 Entreprises qui recrutent le plus")
    top_companies = df_filtered["company"].value_counts().head(10).reset_index()
    top_companies.columns = ["company", "count"]
    st.altair_chart(
        alt.Chart(top_companies).mark_bar(color=COULEUR).encode(
            x=alt.X("count:Q", title="Nombre d'offres"),
            y=alt.Y("company:N", sort="-x", title="Entreprise"),
            tooltip=["company", "count"]
        ).properties(height=350),
        use_container_width=True
    )

    st.markdown("### 📍 Où se trouvent les opportunités ?")
    top_locations = df_filtered["location"].value_counts().head(10).reset_index()
    top_locations.columns = ["location", "count"]
    st.altair_chart(
        alt.Chart(top_locations).mark_bar(color=COULEUR).encode(
            x=alt.X("count:Q", title="Nombre d'offres"),
            y=alt.Y("location:N", sort="-x", title="Localisation"),
            tooltip=["location", "count"]
        ).properties(height=350),
        use_container_width=True
    )

    st.markdown("### 📄 Types de contrats proposés")
    contract_counts = df_filtered["contract"].value_counts().reset_index()
    contract_counts.columns = ["type", "count"]
    st.altair_chart(
        alt.Chart(contract_counts).mark_arc().encode(
            theta=alt.Theta("count:Q"),
            color=alt.Color("type:N", title="Type de contrat", legend=alt.Legend(orient="left")),
            tooltip=["type", "count"]
        ).properties(height=350),
        use_container_width=True
    )

    st.markdown("### 📋 Liste des offres")
    st.dataframe(
        df_filtered[["title", "company", "location", "contract", "experience", "salary", "date_posted"]],
        use_container_width=True
    )

# ---------------------------------------------------------
# ONGLET 2 : COMPÉTENCES
# ---------------------------------------------------------
with tab2:
    st.markdown("### 🧠 Compétences les plus demandées")

    keywords = ["Python", "SQL", "Power BI", "Tableau", "Spark", "AWS", "GCP", "Azure",
                "dbt", "Snowflake", "Excel", "Machine Learning", "NLP", "Databricks",
                "Kafka", "Airflow", "Docker", "Git", "R", "Scala"]

    skill_counts = {}
    for skill in keywords:
        count = df_filtered["description"].dropna().str.contains(skill, case=False).sum()
        if count > 0:
            skill_counts[skill] = int(count)

    if skill_counts:
        skills_df = pd.DataFrame(
            sorted(skill_counts.items(), key=lambda x: x[1], reverse=True),
            columns=["skill", "count"]
        )
        st.altair_chart(
            alt.Chart(skills_df).mark_bar(color=COULEUR).encode(
                x=alt.X("count:Q", title="Nombre d'offres mentionnant la compétence"),
                y=alt.Y("skill:N", sort="-x", title="Compétence"),
                tooltip=["skill", "count"]
            ).properties(height=450),
            use_container_width=True
        )
    else:
        st.info("Aucune compétence détectée dans les descriptions filtrées.")

# ---------------------------------------------------------
# ONGLET 3 : TENDANCES
# ---------------------------------------------------------
with tab3:
    st.markdown("### 📈 Évolution temporelle des offres")

    df_dates = df_filtered.copy()
    df_dates["date_posted"] = pd.to_datetime(df_dates["date_posted"], errors="coerce")
    df_dates = df_dates.dropna(subset=["date_posted"])
    df_dates["semaine"] = df_dates["date_posted"].dt.to_period("W").astype(str)

    if not df_dates.empty:
        trend = df_dates.groupby("semaine").size().reset_index(name="count")
        st.altair_chart(
            alt.Chart(trend).mark_line(point=True, color=COULEUR).encode(
                x=alt.X("semaine:O", title="Semaine"),
                y=alt.Y("count:Q", title="Nombre d'offres"),
                tooltip=["semaine", "count"]
            ).properties(height=350),
            use_container_width=True
        )
    else:
        st.info("Pas assez de données temporelles.")