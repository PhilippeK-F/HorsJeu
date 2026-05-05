import sys
sys.path.insert(0, '..')

import pandas as pd
import streamlit as st

from src.loaders.load_csv import load_csv
from src.analysis.clean import clean
from src.analysis.analyze import (
    compute_kpis,
    evolution_decrochage,
    evolution_reussite,
    evolution_bacheliers,
    decrochage_par_periode,
    ecart_genre,
)
from src.analysis.visualize import (
    plot_evolution_decrochage,
    plot_reussite_vs_decrochage,
    plot_bacheliers_par_voie,
    plot_ecart_genre,
    plot_decrochage_par_periode,
)

st.set_page_config(
    page_title="HorsJeu",
    page_icon="📚",
    layout="wide",
)

st.title("HorsJeu")
st.markdown("Analyse du décrochage scolaire avant le bac en France (2000–2025)")

@st.cache_data
def load_data() -> pd.DataFrame:
    return load_csv("/app/data/processed/horsjeu_clean.csv")

df_raw = load_data()
df = clean(df_raw)

# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
st.sidebar.header("Filtres")

annees = sorted(df["annee"].dropna().unique().tolist())
selected_annees = st.sidebar.slider(
    "Période",
    min_value=int(min(annees)),
    max_value=int(max(annees)),
    value=(int(min(annees)), int(max(annees)))
)
df = df[(df["annee"] >= selected_annees[0]) & (df["annee"] <= selected_annees[1])]

periodes = sorted(df["periode"].dropna().unique().tolist())
selected_periodes = st.sidebar.multiselect("Période", options=periodes, default=periodes)
df = df[df["periode"].isin(selected_periodes)]

# ---------------------------------------------------------------------------
# KPIs
# ---------------------------------------------------------------------------
st.subheader("Indicateurs clés")
try:
    kpis = compute_kpis(df)
    cols = st.columns(len(kpis))
    for col, (label, value) in zip(cols, kpis.items()):
        col.metric(label=label, value=value)
except Exception:
    st.info("Sélectionnez une période avec des données complètes pour afficher les KPIs.")

st.divider()

# ---------------------------------------------------------------------------
# Onglets
# ---------------------------------------------------------------------------
tab1, tab2, tab3 = st.tabs(["Décrochage", "Bac & Réussite", "Données brutes"])

with tab1:
    st.subheader("Évolution du décrochage scolaire")
    df_dec = evolution_decrochage(df)
    if not df_dec.empty:
        st.pyplot(plot_evolution_decrochage(df_dec))
    else:
        st.info("Pas de données pour cette période.")

    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Décrochage moyen par période")
        df_per = decrochage_par_periode(df)
        if not df_per.empty:
            st.pyplot(plot_decrochage_par_periode(df_per))
    with col2:
        st.subheader("Écart Hommes – Femmes")
        df_genre = ecart_genre(df)
        if not df_genre.empty:
            st.pyplot(plot_ecart_genre(df_genre))

with tab2:
    st.subheader("Réussite au bac vs Décrochage")
    df_reu = evolution_reussite(df)
    if not df_reu.empty:
        st.pyplot(plot_reussite_vs_decrochage(df_reu))

    st.divider()

    st.subheader("Proportion de bacheliers par voie")
    df_bac = evolution_bacheliers(df)
    if not df_bac.empty:
        st.pyplot(plot_bacheliers_par_voie(df_bac))

with tab3:
    cols_display = ["annee", "pct_bacheliers_total", "taux_sorties_precoces_ensemble",
                    "taux_sorties_precoces_hommes", "taux_sorties_precoces_femmes",
                    "taux_decrochage_pct", "taux_reussite_bac_global", "periode"]
    st.dataframe(df[cols_display].sort_values("annee"), use_container_width=True)

    with st.expander("Voir toutes les colonnes"):
        st.dataframe(df, use_container_width=True)

    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Télécharger CSV", csv, "horsjeu_export.csv", "text/csv")