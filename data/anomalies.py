import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_PATH = Path("result.csv")

NUMERIC_COLS = [
    "gaming_interest_score",
    "insta_design_interest_score",
    "football_interest_score",
    "age",
]

def charger_donnees(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, sep=";")
    return df

def detecter_anomalies_zscore(df: pd.DataFrame, col: str, seuil: float = 3.0):
    serie = df[col].astype(float)

    mean = serie.mean()
    std = serie.std()

    if std == 0:
        zscore = (serie - mean)
    else:
        zscore = (serie - mean) / std

    mask_anomalies = zscore.abs() > seuil
    return mask_anomalies, mean, std

def tracer_anomalies(df: pd.DataFrame, col: str, seuil: float = 3.0):
    mask_anomalies, mean, std = detecter_anomalies_zscore(df, col, seuil)

    x = df.index
    y = df[col].astype(float)

    x_normaux = x[~mask_anomalies]
    y_normaux = y[~mask_anomalies]

    x_anom = x[mask_anomalies]
    y_anom = y[mask_anomalies]

    plt.figure(figsize=(10, 5))

    plt.scatter(x_normaux, y_normaux, label="Valeurs normales", alpha=0.7)

    plt.scatter(x_anom, y_anom, label="Anomalies", alpha=0.9, marker="x")

    plt.axhline(mean, linestyle="--", label="Moyenne")
    plt.axhline(mean + seuil * std, linestyle="--", label=f"+{seuil}σ")
    plt.axhline(mean - seuil * std, linestyle="--", label=f"-{seuil}σ")

    plt.title(f"Détection d'anomalies sur '{col}' (méthode Z-score)")
    plt.xlabel("Index (ligne)")
    plt.ylabel(col)
    plt.legend()
    plt.tight_layout()

    plt.show()

def main():
    df = charger_donnees(DATA_PATH)

    for col in NUMERIC_COLS:
        if col in df.columns:
            print(f"\n=== Analyse des anomalies pour: {col} ===")
            tracer_anomalies(df, col, seuil=3.0)
        else:
            print(f"Colonne absente dans le CSV : {col}")

if __name__ == "__main__":
    main()