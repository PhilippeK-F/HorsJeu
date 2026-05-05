import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set_theme(style="darkgrid")
ROUGE = "#e74c3c"
BLEU  = "#3498db"
VERT  = "#2ecc71"
ORANGE = "#f39c12"


def _style(fig, ax, title):
    fig.patch.set_facecolor("#1a1a2e")
    ax.set_facecolor("#16213e")
    ax.set_title(title, color="white", fontsize=13)
    ax.tick_params(colors="white")
    ax.xaxis.label.set_color("white")
    ax.yaxis.label.set_color("white")
    for spine in ax.spines.values():
        spine.set_color("#444")


def plot_evolution_decrochage(df: pd.DataFrame) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(df["annee"], df["taux_sorties_precoces_ensemble"],
            marker="o", linewidth=2.5, color=ROUGE, label="Ensemble")
    ax.plot(df["annee"], df["taux_sorties_precoces_hommes"],
            marker="s", linewidth=1.5, color=BLEU, linestyle="--", label="Hommes")
    ax.plot(df["annee"], df["taux_sorties_precoces_femmes"],
            marker="^", linewidth=1.5, color=VERT, linestyle="--", label="Femmes")
    ax.set_xlabel("Année")
    ax.set_ylabel("Taux (%)")
    ax.legend(facecolor="#222", labelcolor="white")
    _style(fig, ax, "Évolution du taux de décrochage scolaire (2003–2022)")
    plt.tight_layout()
    return fig


def plot_reussite_vs_decrochage(df: pd.DataFrame) -> plt.Figure:
    fig, ax1 = plt.subplots(figsize=(12, 5))
    ax2 = ax1.twinx()
    df_r = df.dropna(subset=["taux_reussite_bac_global"])
    df_d = df.dropna(subset=["taux_decrochage_pct"])
    ax1.plot(df_r["annee"], df_r["taux_reussite_bac_global"],
             marker="o", linewidth=2.5, color=VERT, label="Réussite bac (%)")
    ax2.plot(df_d["annee"], df_d["taux_decrochage_pct"],
             marker="s", linewidth=2, color=ROUGE, linestyle="--", label="Décrochage (%)")
    ax1.set_ylabel("Réussite bac (%)", color=VERT)
    ax2.set_ylabel("Décrochage (%)", color=ROUGE)
    ax1.tick_params(axis="y", colors=VERT)
    ax2.tick_params(axis="y", colors=ROUGE)
    ax1.legend(loc="upper left", facecolor="#222", labelcolor="white")
    ax2.legend(loc="upper right", facecolor="#222", labelcolor="white")
    _style(fig, ax1, "Réussite au bac vs Décrochage scolaire")
    fig.patch.set_facecolor("#1a1a2e")
    ax1.set_facecolor("#16213e")
    plt.tight_layout()
    return fig


def plot_bacheliers_par_voie(df: pd.DataFrame) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.stackplot(df["annee"],
                 df["pct_bacheliers_general"].fillna(0),
                 df["pct_bacheliers_techno"].fillna(0),
                 df["pct_bacheliers_pro"].fillna(0),
                 labels=["Général", "Technologique", "Professionnel"],
                 colors=[BLEU, ORANGE, ROUGE], alpha=0.8)
    ax.set_xlabel("Année")
    ax.set_ylabel("% dans une génération")
    ax.legend(loc="upper left", facecolor="#222", labelcolor="white")
    _style(fig, ax, "Proportion de bacheliers par voie dans une génération")
    plt.tight_layout()
    return fig


def plot_ecart_genre(df: pd.DataFrame) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.bar(df["annee"], df["ecart_genre_pct"], color=ORANGE, alpha=0.8)
    ax.axhline(0, color="white", linewidth=0.8, linestyle="--")
    moyenne = df["ecart_genre_pct"].mean()
    ax.axhline(moyenne, color=ROUGE, linewidth=1.5, linestyle="--", label=f"Moyenne : {moyenne:.1f} pts")
    ax.legend(facecolor="#222", labelcolor="white")
    ax.set_xlabel("Année")
    ax.set_ylabel("Écart (points)")
    _style(fig, ax, "Écart de décrochage Hommes – Femmes (en points)")
    plt.tight_layout()
    return fig


def plot_decrochage_par_periode(df: pd.DataFrame) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10, 5))
    couleurs = [ROUGE if v > 10 else ORANGE if v > 8 else VERT
                for v in df["decrochage_moyen"]]
    ax.bar(df["periode"], df["decrochage_moyen"], color=couleurs, edgecolor="#222")
    ax.set_xlabel("Période")
    ax.set_ylabel("Taux moyen (%)")
    _style(fig, ax, "Taux de décrochage moyen par période")
    plt.tight_layout()
    return fig