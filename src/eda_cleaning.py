import pandas as pd

def nettoyer_donnees(df: pd.DataFrame) -> pd.DataFrame:
    print("\n=== NETTOYAGE DES DONNÉES ===")

    avant = df.shape[0]
    df = df.drop_duplicates()
    apres = df.shape[0]
    print(f"Doublons supprimés : {avant - apres}")

    print("\nValeurs manquantes avant traitement :")
    print(df.isna().sum())

    df["age"] = df["age"].fillna(df["age"].median())

    for col in ["gaming_interest_score", "insta_design_interest_score",
                "football_interest_score"]:
        df[col] = df[col].fillna(df[col].mean())

    df = df.dropna(subset=["recommended_product"])

    df["recommended_product"] = (
        df["recommended_product"]
        .str.strip()
        .str.title()
    )

    df["recommended_product"] = df["recommended_product"].replace({
        "Fornite": "Fortnite",
        "Test": None
    })

    df = df.dropna(subset=["recommended_product"])

    df["canal_recommande"] = (
        df["canal_recommande"]
        .str.lower()
        .str.strip()
    )

    df["campaign_success"] = df["campaign_success"].map({"True": True, "False": False})

    df["recommended_product"] = df["recommended_product"].astype("category")
    df["canal_recommande"] = df["canal_recommande"].astype("category")
    df["campaign_success"] = df["campaign_success"].astype("bool")

    mem_after = df.memory_usage(deep=True).sum() / 1024
    print(f"\nMémoire utilisée après nettoyage : {mem_after:.2f} Ko")

    return df