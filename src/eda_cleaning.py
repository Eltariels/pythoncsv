import numpy as np
import pandas as pd


def nettoyer_donnees(df: pd.DataFrame) -> pd.DataFrame:
    """
    Nettoyage complet des données :
    - gestion des valeurs manquantes
    - correction des fautes / connerie
    - traitement des doublons
    - transformation des types
    - optimisation mémoire
    """
    print("\n NETTOYAGE ET MISE EN FORME")

    df = df.copy()

    # renam pour avoir le même nom que le sujet
    df = df.rename(columns={"Id": "id", "canal_recommande": "support"})

    # convers type numeric
    numeric_cols = ["id", "gaming_interest_score", "insta_design_interest_score",
                    "football_interest_score", "age"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # clean campaign succes
    df["campaign_success"] = (
        df["campaign_success"]
        .astype(str)
        .str.strip()
        .map({"True": True, "False": False})
    )

    # clean txt
    df["support"] = df["support"].astype(str).str.strip().str.lower()
    df["recommended_product"] = df["recommended_product"].astype(str).str.strip()

    # corrige les fautes
    df["recommended_product"].replace({"Fornite": "Fortnite", "Test": np.nan, "": np.nan}, inplace=True)

    # val manquante
    df["age"] = df["age"].fillna(df["age"].median())
    df["gaming_interest_score"] = df["gaming_interest_score"].fillna(df["gaming_interest_score"].median())
    df = df.dropna(subset=["recommended_product"])

    # corrige les conneries
    for col in ["gaming_interest_score", "insta_design_interest_score", "football_interest_score"]:
        df[col] = df[col].clip(lower=0, upper=100)

    # doublon
    df = df.drop_duplicates()

    # opti
    df["id"] = df["id"].astype("int32")
    df["age"] = df["age"].astype("float32")
    df["support"] = df["support"].astype("category")
    df["recommended_product"] = df["recommended_product"].astype("category")
    df["campaign_success"] = df["campaign_success"].astype("boolean")

    return df