import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "result.csv"

DTYPES = {
    "Id": "int32",
    "gaming_interest_score": "float32",
    "insta_design_interest_score": "float32",
    "football_interest_score": "float32",
    "age": "float32",
    "recommended_product": "category",
    "campaign_success": "string",
    "canal_recommande": "category",
}

def charger_donnees() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH, sep=";", dtype=DTYPES)
    return df


def inspection_initiale(df: pd.DataFrame) -> None:
    print("\n===== INSPECTION INITIALE =====")

    print("\nShape (lignes, colonnes) :")
    print(df.shape)

    print("\nAperçu des 5 premières lignes :")
    print(df.head())

    print("\nInfos des colonnes :")
    print(df.info())

    print("\nStatistiques descriptives :")
    print(df.describe(include="all"))

    print("\nValeurs manquantes par colonne :")
    print(df.isna().sum())

    print("\nMémoire utilisée (Ko) :")
    print(df.memory_usage(deep=True).sum() / 1024)

    print("\nValeurs uniques des colonnes catégorielles :")
    for col in ["recommended_product", "campaign_success", "canal_recommande"]:
        if col in df.columns:
            print(f"\n{col} :")
            print(df[col].value_counts(dropna=False))
