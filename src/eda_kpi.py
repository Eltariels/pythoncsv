# eda_kpi.py

import pandas as pd
import matplotlib.pyplot as plt

from eda_import import charger_donnees
from eda_cleaning import nettoyer_donnees


def ajouter_tranches_age(df: pd.DataFrame) -> pd.DataFrame:
    bins = [0, 12, 18, 25, 35, 50, 100]
    labels = ["0-12", "13-18", "19-25", "26-35", "36-50", "51+"]

    df["age_group"] = pd.cut(
        df["age"],
        bins=bins,
        labels=labels,
        include_lowest=True,
        right=True,
    )
    return df


def kpi_1_taux_succes_global(df: pd.DataFrame) -> None:
    """KPI 1 : Taux de succès global."""
    taux_global = df["campaign_success"].mean()
    print(f"KPI 1 - Taux de succès global : {taux_global:.3f}")

    plt.figure()
    plt.bar(["Succès global"], [taux_global])
    plt.ylim(0, 1)
    plt.title("KPI 1 - Taux de succès global")
    plt.ylabel("Taux de succès")
    plt.tight_layout()
    plt.show()


def kpi_2_taux_succes_par_produit(df: pd.DataFrame) -> None:
    """KPI 2 : Taux de succès par produit."""
    kpi = df.groupby("recommended_product")["campaign_success"].mean().sort_values()
    print("\nKPI 2 - Taux de succès par produit :")
    print(kpi)

    plt.figure(figsize=(8, 4))
    plt.bar(kpi.index.astype(str), kpi.values)
    plt.ylim(0, 1)
    plt.title("KPI 2 - Taux de succès par produit")
    plt.ylabel("Taux de succès")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()


def kpi_3_taux_succes_par_canal(df: pd.DataFrame) -> None:
    """KPI 3 : Taux de succès par canal."""
    kpi = df.groupby("canal_recommande")["campaign_success"].mean().sort_values()
    print("\nKPI 3 - Taux de succès par canal :")
    print(kpi)

    plt.figure(figsize=(6, 4))
    plt.bar(kpi.index.astype(str), kpi.values)
    plt.ylim(0, 1)
    plt.title("KPI 3 - Taux de succès par canal")
    plt.ylabel("Taux de succès")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()


def kpi_4_repartition_interets(df: pd.DataFrame) -> None:
    """KPI 4 : Répartition des intérêts."""

    colonnes_scores = [
        "gaming_interest_score",
        "insta_design_interest_score",
        "football_interest_score",
    ]

    for col in colonnes_scores:
        if col not in df.columns:
            continue

        plt.figure(figsize=(6, 4))
        df[col].hist(bins=20)
        plt.title(f"KPI 4 - Répartition de '{col}'")
        plt.xlabel(col)
        plt.ylabel("Fréquence")
        plt.tight_layout()
        plt.show()


def kpi_5_taux_succes_par_tranche_age(df: pd.DataFrame) -> None:
    """KPI 5 : Taux de succès par tranche d'âge."""
    if "age_group" not in df.columns:
        df = ajouter_tranches_age(df)

    kpi = (
        df.groupby("age_group")["campaign_success"]
        .mean()
        .reindex(df["age_group"].cat.categories)
    )

    print("\nKPI 5 - Taux de succès par tranche d'âge :")
    print(kpi)

    plt.figure(figsize=(6, 4))
    plt.bar(kpi.index.astype(str), kpi.values)
    plt.ylim(0, 1)
    plt.title("KPI 5 - Taux de succès par tranche d'âge")
    plt.ylabel("Taux de succès")
    plt.xlabel("Tranche d'âge")
    plt.tight_layout()
    plt.show()


def main() -> None:
    # 1. Import + nettoyage
    df = charger_donnees()
    df = nettoyer_donnees(df)

    # 2. KPI
    kpi_1_taux_succes_global(df)
    kpi_2_taux_succes_par_produit(df)
    kpi_3_taux_succes_par_canal(df)
    kpi_4_repartition_interets(df)
    kpi_5_taux_succes_par_tranche_age(df)


if __name__ == "__main__":
    main()
