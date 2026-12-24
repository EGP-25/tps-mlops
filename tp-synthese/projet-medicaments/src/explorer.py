"""Exploration du referentiel, sans MLflow."""
import hashlib
from pathlib import Path

import pandas as pd

FICHIER = Path("data/brut/ref-des-medicaments-cnops-2014.xlsx")
MD5_ATTENDU = "68a57c72d5eeb4c5256fba3322393d32"
TAILLE_ATTENDUE = 530243


def main() -> None:
    contenu = FICHIER.read_bytes()
    empreinte = hashlib.md5(contenu).hexdigest()
    print(f"fichier: {FICHIER}")
    print(f"taille: {len(contenu)} octets (attendue {TAILLE_ATTENDUE})")
    print(f"md5: {empreinte}")
    print(f"empreinte conforme: {empreinte == MD5_ATTENDU and len(contenu) == TAILLE_ATTENDUE}")

    tableau = pd.read_excel(FICHIER)
    print(f"dimensions: {tableau.shape[0]} lignes, {tableau.shape[1]} colonnes")
    print("colonnes:", ", ".join(tableau.columns))
    print("valeurs manquantes:")
    print(tableau.isna().sum().to_string())
    print("cible PRINCEPS_GENERIQUE:")
    print(tableau["PRINCEPS_GENERIQUE"].value_counts().to_string())
    print("taux de remboursement:")
    print(tableau["TAUX_REMBOURSEMENT"].value_counts().to_string())
    print(
        "prix public PPV: mediane "
        f"{tableau['PPV'].median():.2f} DH, maximum {tableau['PPV'].max():.0f} DH"
    )
    print(f"molecules DCI1 differentes: {tableau['DCI1'].nunique()}")


if __name__ == "__main__":
    main()
