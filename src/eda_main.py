from eda_import import charger_donnees, inspection_initiale
from eda_cleaning import nettoyer_donnees
import pandas as pd


def memoire_ko(df: pd.DataFrame) -> float:
    """Retourne la mémoire utilisée par le DataFrame en Ko."""
    return df.memory_usage(deep=True).sum() / 1024


def main() -> None:
    # =========================
    # 1. IMPORT BRUT + INSPECT
    # =========================
    print("\n=== IMPORT INITIAL ===")
    df_brut = charger_donnees()
    inspection_initiale(df_brut)

    # mémoire avant nettoyage
    mem_avant = memoire_ko(df_brut)
    print(f"\nMémoire avant nettoyage : {mem_avant:.2f} Ko")

    # =========================
    # 2. NETTOYAGE
    # =========================
    df_clean = nettoyer_donnees(df_brut)

    # =========================
    # 3. INSPECTION APRÈS NETTOYAGE
    # =========================
    print("\n=== INSPECTION APRÈS NETTOYAGE ===")
    print("\nAperçu des 5 premières lignes nettoyées :")
    print(df_clean.head())

    print("\nInfo sur les colonnes nettoyées :")
    print(df_clean.info())

    print("\nValeurs manquantes après nettoyage :")
    print(df_clean.isna().sum())

    # mémoire après nettoyage
    mem_apres = memoire_ko(df_clean)
    print(f"\nMémoire après nettoyage : {mem_apres:.2f} Ko")

    # =========================
    # 4. COMPARAISON MÉMOIRE
    # =========================
    print("\n=== COMPARAISON MÉMOIRE ===")
    print(f"Avant nettoyage : {mem_avant:.2f} Ko")
    print(f"Après nettoyage : {mem_apres:.2f} Ko")
    print(f"Gain : {mem_avant - mem_apres:.2f} Ko")


if __name__ == "__main__":
    main()
