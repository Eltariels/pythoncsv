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
