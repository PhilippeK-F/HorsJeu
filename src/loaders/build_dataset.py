import pandas as pd
from openpyxl import load_workbook
import warnings
warnings.filterwarnings('ignore')


def load_sorties_precoces():
    wb = load_workbook('data/raw/les-sorties-pr-coces-parmi-les-jeunes-g-s-de-18-24-ans-366858.xlsx', read_only=True)
    ws = wb['France']
    rows = [row for row in ws.iter_rows(values_only=True) if any(v is not None for v in row)]

    annees_row = None
    data = {}
    for row in rows:
        if annees_row is None and row[1] is not None:
            try:
                a = int(str(row[1]).replace('(p)', '').strip())
                if 2000 <= a <= 2030:
                    annees_row = row
            except:
                pass
        if row[0] in ['Femmes', 'Hommes', 'Ensemble']:
            data[row[0]] = list(row[1:])

    annees = []
    for v in annees_row:
        if v is not None:
            try:
                a = int(str(v).replace('(p)', '').strip())
                if 2000 <= a <= 2030:
                    annees.append(a)
            except:
                pass

    n = min(len(annees), len(data.get('Ensemble', [])))
    return pd.DataFrame({
        'annee': annees[:n],
        'taux_sorties_precoces_ensemble': [float(v) if v is not None else None for v in data.get('Ensemble', [])[:n]],
        'taux_sorties_precoces_hommes':   [float(v) if v is not None else None for v in data.get('Hommes', [])[:n]],
        'taux_sorties_precoces_femmes':   [float(v) if v is not None else None for v in data.get('Femmes', [])[:n]],
    })


def load_proportion_bacheliers():
    wb = load_workbook('data/raw/Proportion_de_bacheliers_dans_une_generation-480092.xlsx', read_only=True)
    ws = wb['Ensemble']
    rows = [row for row in ws.iter_rows(values_only=True) if any(v is not None for v in row)]

    annees_row = None
    data = {}
    for row in rows:
        if row[0] in ['Général', 'Technologique', 'Professionnel', 'Ensemble']:
            data[row[0]] = list(row[1:])
        if annees_row is None and row[1] is not None:
            try:
                ints = []
                for v in row:
                    try:
                        a = int(str(v).replace('*','').replace('p','').strip())
                        if 1990 <= a <= 2030:
                            ints.append(a)
                    except:
                        pass
                if len(ints) > 10:
                    annees_row = row
            except:
                pass

    all_annees = []
    for v in annees_row:
        if v is not None:
            try:
                a = int(str(v).replace('*','').replace('p','').strip())
                if 1940 <= a <= 2030:
                    all_annees.append(a)
            except:
                pass

    idx_2000 = next((i for i, a in enumerate(all_annees) if a >= 2000), 0)
    annees_from_2000 = all_annees[idx_2000:]
    gen   = data.get('Général', [])[idx_2000:]
    techno = data.get('Technologique', [])[idx_2000:]
    pro   = data.get('Professionnel', [])[idx_2000:]
    ens   = data.get('Ensemble', [])[idx_2000:]

    n = min(len(annees_from_2000), len(gen), len(techno), len(pro), len(ens))
    df = pd.DataFrame({
        'annee':                  annees_from_2000[:n],
        'pct_bacheliers_general': gen[:n],
        'pct_bacheliers_techno':  techno[:n],
        'pct_bacheliers_pro':     pro[:n],
        'pct_bacheliers_total':   ens[:n],
    })
    df = df.sort_values('annee').drop_duplicates(subset='annee', keep='first').reset_index(drop=True)
    return df


def load_sorties_secondaire():
    wb = load_workbook('data/raw/les-sorties-de-l-enseignement-secondaire-par-classe-291030.xlsx', read_only=True)
    ws = wb['FM-Ensemble']
    rows = [row for row in ws.iter_rows(values_only=True) if any(v is not None for v in row)]

    annees = None
    data = {}
    for row in rows:
        if row[1] == 'Classe atteinte':
            annees = [v for v in row[2:] if v is not None]
        elif isinstance(row[1], str) and 'avant la fin' in row[1]:
            data['taux_decrochage'] = [v for v in row[2:] if v is not None]
        elif isinstance(row[1], str) and 'niveau du baccalauréat' in row[1]:
            data['taux_sortie_bac'] = [v for v in row[2:] if v is not None]

    if not annees:
        return pd.DataFrame()

    n = min(len(annees), len(data.get('taux_decrochage', [])))
    return pd.DataFrame({
        'annee':               [int(a) for a in annees[:n]],
        'taux_decrochage_pct': data.get('taux_decrochage', [])[:n],
        'taux_sortie_bac_pct': data.get('taux_sortie_bac', [])[:n],
    })


def load_reussite_bac():
    wb = load_workbook('data/raw/La_reussite_au_baccalaureat-480083.xlsx', read_only=True)
    ws = wb['Tous baccalauréats']
    rows = [row for row in ws.iter_rows(values_only=True) if any(v is not None for v in row)]

    annees = None
    taux_row = None
    found_taux_section = False
    for row in rows:
        if '[2] Taux de réussite' in str(row):
            found_taux_section = True
        if row[2] == 'Origine sociale' and '1997' in [str(v) for v in row if v is not None]:
            annees = [str(v) for v in row[3:] if v is not None]
        if found_taux_section and row[2] == 'Toutes origines sociales':
            taux_row = row
            break

    if annees is None or taux_row is None:
        return pd.DataFrame()

    annees_int = []
    for v in annees:
        try:
            annees_int.append(int(v))
        except:
            pass

    vals = [v for v in taux_row[3:] if v is not None]
    n = min(len(annees_int), len(vals))

    df = pd.DataFrame({
        'annee':                     annees_int[:n],
        'taux_reussite_bac_global':  [round(float(v), 1) if v else None for v in vals[:n]],
    })
    return df[df['annee'] >= 2000]


def build_dataset():
    print("Chargement sorties précoces...")
    df_sp = load_sorties_precoces()
    print(f"  {len(df_sp)} lignes" + (f" ({int(df_sp['annee'].min())}-{int(df_sp['annee'].max())})" if len(df_sp) > 0 else ""))

    print("Chargement proportion bacheliers...")
    df_pb = load_proportion_bacheliers()
    print(f"  {len(df_pb)} lignes ({int(df_pb['annee'].min())}-{int(df_pb['annee'].max())})")

    print("Chargement sorties secondaire...")
    df_ss = load_sorties_secondaire()
    print(f"  {len(df_ss)} lignes" + (f" ({int(df_ss['annee'].min())}-{int(df_ss['annee'].max())})" if len(df_ss) > 0 else ""))

    print("Chargement réussite bac...")
    df_rb = load_reussite_bac()
    print(f"  {len(df_rb)} lignes" + (f" ({int(df_rb['annee'].min())}-{int(df_rb['annee'].max())})" if len(df_rb) > 0 else ""))

    df = df_pb.copy()
    if len(df_sp) > 0:
        df = df.merge(df_sp, on='annee', how='left')
    if len(df_ss) > 0:
        df = df.merge(df_ss, on='annee', how='left')
    if len(df_rb) > 0:
        df = df.merge(df_rb, on='annee', how='left')

    df = df.sort_values('annee').reset_index(drop=True)

    # Correction anomalie 2011 (double session dans le fichier source)
    if 'taux_reussite_bac_global' in df.columns:
        df.loc[df['taux_reussite_bac_global'] > 100, 'taux_reussite_bac_global'] = df['taux_reussite_bac_global'] / 2

    df['periode'] = df['annee'].apply(
        lambda x: '2000-2004' if x < 2005
        else ('2005-2009' if x < 2010
        else ('2010-2014' if x < 2015
        else ('2015-2019' if x < 2020
        else '2020-2025')))
    )

    df.to_csv('data/processed/horsjeu_clean.csv', index=False, encoding='utf-8-sig')
    print(f"\nDataset consolidé : {len(df)} lignes, {len(df.columns)} colonnes")
    print("Colonnes:", list(df.columns))
    print()
    print(df[['annee', 'pct_bacheliers_total', 'taux_sorties_precoces_ensemble',
              'taux_decrochage_pct', 'taux_reussite_bac_global']].to_string())
    return df


if __name__ == "__main__":
    df = build_dataset()