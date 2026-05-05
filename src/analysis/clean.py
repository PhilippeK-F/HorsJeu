import pandas as pd


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = [c.lower().strip().replace(" ", "_") for c in df.columns]
    df = df.drop_duplicates()
    df = df.dropna(how="all")

    df["annee"] = pd.to_numeric(df["annee"], errors="coerce").astype("Int64")

    for col in ["pct_bacheliers_general", "pct_bacheliers_techno", "pct_bacheliers_pro",
                "pct_bacheliers_total", "taux_sorties_precoces_ensemble",
                "taux_sorties_precoces_hommes", "taux_sorties_precoces_femmes",
                "taux_decrochage_pct", "taux_sortie_bac_pct", "taux_reussite_bac_global"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Ecart décrochage hommes/femmes
    if "taux_sorties_precoces_hommes" in df.columns and "taux_sorties_precoces_femmes" in df.columns:
        df["ecart_genre_pct"] = df["taux_sorties_precoces_hommes"] - df["taux_sorties_precoces_femmes"]

    # Evolution décrochage année sur année
    df["variation_decrochage"] = df["taux_sorties_precoces_ensemble"].diff()

    # Tendance globale
    def tendance(row):
        if pd.isna(row["taux_sorties_precoces_ensemble"]):
            return None
        if row["taux_sorties_precoces_ensemble"] > 10:
            return "Critique"
        elif row["taux_sorties_precoces_ensemble"] > 8:
            return "Préoccupant"
        else:
            return "En amélioration"

    df["niveau_alerte"] = df.apply(tendance, axis=1)

    return df


if __name__ == "__main__":
    df_raw = pd.read_csv("data/processed/horsjeu_clean.csv", encoding="utf-8-sig")
    df = clean(df_raw)
    print(f"Dataset nettoyé : {len(df)} lignes, {len(df.columns)} colonnes")
    print(df[["annee", "taux_sorties_precoces_ensemble", "ecart_genre_pct",
              "niveau_alerte"]].dropna(subset=["taux_sorties_precoces_ensemble"]).to_string())