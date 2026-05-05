import pandas as pd


def load_csv(filepath: str, **kwargs) -> pd.DataFrame:
    """
    Charge un fichier CSV local en DataFrame.

    TODO: adapter le chemin et les options de lecture
    - sep        : séparateur (défaut ",", mettre ";" si fichier Excel export FR)
    - encoding   : "utf-8" ou "latin-1" selon la source
    - parse_dates: liste des colonnes à parser en datetime, ex: ["date"]
    - dtype      : forcer les types, ex: {"code": str}

    Exemple :
        df = load_csv("data/raw/ventes.csv", sep=";", parse_dates=["date"])
    """
    # TODO: remplacer le chemin par ta vraie source
    return pd.read_csv(filepath, **kwargs)
