from eda_import import charger_donnees, inspection_initiale
from eda_cleaning import nettoyer_donnees
from pathlib import Path
import pandas as pd


def memoire_ko(df: pd.DataFrame) -> float:
    return df.memory_usage(deep=True).sum() / 1024


def main():

    # import brut
    df_brut = charger_donnees()
    inspection_initiale(df_brut)

    # save memoire brut
    mem_avant = memoire_ko(df_brut)

    # clean
    df_clean = nettoyer_donnees(df_brut)

    print("\n INSPECTION APRÈS NETTOYAGE")
    print(df_clean.head())
    print(df_clean.info())
    print("\n Mémoire après nettoyage (Ko):", memoire_ko(df_clean))

    # compa mem
    mem_apres = memoire_ko(df_clean)
    print("\n COMPARAISON MÉMOIRE :")
    print(f"Avant nettoyage : {mem_avant:.2f} Ko")
    print(f"Après nettoyage : {mem_apres:.2f} Ko")
    print(f"Gain : {mem_avant - mem_apres:.2f} Ko")


if __name__ == "__main__":
    main()
