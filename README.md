# HorsJeu — Décrochage scolaire en France (2000–2025)

## Description

Projet data analyst personnel analysant le décrochage scolaire avant le baccalauréat en France sur la période 2000–2025.

L'objectif est de croiser plusieurs sources officielles du Ministère de l'Éducation Nationale pour comprendre l'évolution du décrochage, les écarts entre genres, et la progression du taux de réussite au bac selon les voies (général, technologique, professionnel).

---

## Stack technique

| Outil | Usage |
|---|---|
| Python | Pipeline de données |
| Pandas / OpenPyXL | Extraction et nettoyage des données Excel |
| Matplotlib / Seaborn | Visualisations |
| Streamlit | Dashboard interactif |
| Power BI | Dashboard analytics |
| Docker | Conteneurisation |
| GitHub | Versioning |

---

## Structure du projet

```
HorsJeu/
│
├── data/
│   ├── raw/                              # Fichiers sources Ministère Éducation
│   │   ├── fr-en-baccalaureat-par-academie.csv
│   │   ├── fr-en-structures-retour-ecole.csv
│   │   ├── La_reussite_au_baccalaureat-480083.xlsx
│   │   ├── Proportion_de_bacheliers_dans_une_generation-480092.xlsx
│   │   ├── les-sorties-de-l-enseignement-secondaire-par-classe-291030.xlsx
│   │   └── les-sorties-pr-coces-parmi-les-jeunes-g-s-de-18-24-ans-366858.xlsx
│   └── processed/
│       └── horsjeu_clean.csv             # Dataset consolidé (26 lignes, 12 colonnes)
│
├── src/
│   ├── loaders/
│   │   ├── load_csv.py
│   │   └── build_dataset.py              # Extraction et consolidation des 4 sources
│   └── analysis/
│       ├── clean.py
│       ├── analyze.py
│       └── visualize.py
│
├── dashboard/
│   ├── streamlit_app.py                  # Dashboard Streamlit (3 onglets)
│   └── HorsJeu.pbix                      # Dashboard Power BI
│
├── notebooks/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## Dataset consolidé

**26 années analysées** (2000–2025) issues de 4 sources officielles.

| Colonne | Source | Description |
|---|---|---|
| `annee` | Toutes | Année scolaire |
| `pct_bacheliers_general` | Ministère | % bacheliers voie générale dans une génération |
| `pct_bacheliers_techno` | Ministère | % bacheliers voie technologique |
| `pct_bacheliers_pro` | Ministère | % bacheliers voie professionnelle |
| `pct_bacheliers_total` | Ministère | % total de bacheliers dans une génération |
| `taux_sorties_precoces_ensemble` | Ministère | % de jeunes 18-24 ans sans diplôme (décrochage) |
| `taux_sorties_precoces_hommes` | Ministère | Décrochage — hommes |
| `taux_sorties_precoces_femmes` | Ministère | Décrochage — femmes |
| `taux_decrochage_pct` | Ministère | % sorties avant fin du second degré |
| `taux_sortie_bac_pct` | Ministère | % sorties au niveau bac |
| `taux_reussite_bac_global` | Ministère | Taux de réussite au bac toutes voies |
| `periode` | Calculé | Tranche de 5 ans |

---

## Sources officielles

| Source | Lien |
|---|---|
| Sorties précoces | data.education.gouv.fr |
| Proportion bacheliers | education.gouv.fr/series-chronologiques |
| Sorties secondaire | data.education.gouv.fr |
| Réussite bac | education.gouv.fr/series-chronologiques |

---

## Dashboards

### Streamlit (3 onglets)
- **Décrochage** — évolution du taux, décrochage par période, écart Hommes/Femmes
- **Bac & Réussite** — réussite au bac vs décrochage, proportion de bacheliers par voie
- **Données brutes** — table complète + export CSV

### Power BI
- 4 KPI Cards : Décrochage moyen, Décrochage actuel, Réussite bac, Bacheliers/génération
- 2 Slicers : Période, Année
- Line chart : Évolution du décrochage scolaire
- Line chart : Évolution de la réussite au bac
- Line chart : Proportion de bacheliers par voie
- Column chart : Décrochage moyen par période
- Table : Écart de décrochage Hommes vs Femmes

---

## Lancement

### Avec Docker

```bash
docker-compose up --build
```

Accès : **http://localhost:8503**

### Sans Docker

```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows

pip install -r requirements.txt
python src/loaders/build_dataset.py
streamlit run dashboard/streamlit_app.py
```

---

## Principaux enseignements

1. **Le décrochage a baissé de 30% en 20 ans** — de 11.3% en 2003 à 7.6% en 2022
2. **Les hommes décrochent systématiquement plus** — écart moyen de 3 points sur toute la période
3. **2010-2011 est le pic de décrochage** — probablement lié à la crise économique de 2008
4. **La réforme du bac pro en 2009** a boosté le taux de bacheliers dans une génération
5. **2020 anomalie COVID** — taux de réussite au bac à 95% suite aux aménagements exceptionnels
6. **La tendance est encourageante** mais 7.6% reste encore trop élevé — soit environ 100 000 jeunes par an

---

## Conclusion

HorsJeu met en chiffres une réalité sociale souvent invisible : chaque année, des dizaines de milliers de jeunes quittent le système scolaire sans diplôme, avec des conséquences durables sur leur insertion professionnelle.

Les données montrent une amélioration réelle sur 20 ans, mais aussi des inégalités persistantes entre genres et des périodes de recul liées aux crises économiques. La progression du bac professionnel depuis 2009 constitue l'un des leviers les plus efficaces de réduction du décrochage.

Ce projet pourrait être enrichi avec des données par académie, par type d'établissement (public/privé), et en intégrant les données d'insertion professionnelle post-décrochage.

---

## Auteur

**Philippe Kirstetter-Fender**
Projet personnel — Data Analyst / Data Engineer
En recherche active d'un poste de Data Engineer en France et à l'étranger.