import pandas as pd


def compute_kpis(df: pd.DataFrame) -> dict:
    derniere_annee = df.dropna(subset=["taux_sorties_precoces_ensemble"])["annee"].max()
    taux_actuel = df[df["annee"] == derniere_annee]["taux_sorties_precoces_ensemble"].values[0]
    taux_2003 = df[df["annee"] == 2003]["taux_sorties_precoces_ensemble"].values[0]
    reussite = df.dropna(subset=["taux_reussite_bac_global"])["taux_reussite_bac_global"].iloc[-1]
    pct_bac = df.dropna(subset=["pct_bacheliers_total"])["pct_bacheliers_total"].iloc[-1]

    return {
        "Taux décrochage actuel (%)": f"{taux_actuel:.1f}%",
        "Taux décrochage 2003 (%)": f"{taux_2003:.1f}%",
        "Réussite au bac (%)": f"{reussite:.1f}%",
        "Bacheliers dans une génération": f"{pct_bac:.1f}%",
    }


def evolution_decrochage(df: pd.DataFrame) -> pd.DataFrame:
    return df.dropna(subset=["taux_sorties_precoces_ensemble"])[
        ["annee", "taux_sorties_precoces_ensemble",
         "taux_sorties_precoces_hommes", "taux_sorties_precoces_femmes"]
    ].sort_values("annee")


def evolution_reussite(df: pd.DataFrame) -> pd.DataFrame:
    return df.dropna(subset=["taux_reussite_bac_global"])[
        ["annee", "taux_reussite_bac_global", "taux_decrochage_pct"]
    ].sort_values("annee")


def evolution_bacheliers(df: pd.DataFrame) -> pd.DataFrame:
    return df.dropna(subset=["pct_bacheliers_total"])[
        ["annee", "pct_bacheliers_general", "pct_bacheliers_techno",
         "pct_bacheliers_pro", "pct_bacheliers_total"]
    ].sort_values("annee")


def decrochage_par_periode(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("periode")
        .agg(
            decrochage_moyen=("taux_sorties_precoces_ensemble", "mean"),
            reussite_moyenne=("taux_reussite_bac_global", "mean"),
        )
        .reset_index()
        .sort_values("periode")
    )


def ecart_genre(df: pd.DataFrame) -> pd.DataFrame:
    return df.dropna(subset=["ecart_genre_pct"])[
        ["annee", "taux_sorties_precoces_hommes",
         "taux_sorties_precoces_femmes", "ecart_genre_pct"]
    ].sort_values("annee")