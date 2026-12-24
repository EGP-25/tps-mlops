"""Transformation unique du tableau brut en variables numeriques."""
import numpy as np
import pandas as pd

COLONNES = [
    "dosage",
    "ppv",
    "ph",
    "prix_br",
    "taux_remboursement",
    "log_ppv",
    "ratio_ph_ppv",
    "ecart_ppv_br",
    "nb_presentations_molecule",
    "nb_noms_molecule",
    "prix_relatif_molecule",
]


def tableau_numerique(brut: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Retourne les variables et la cible (1 = generique, 0 = princeps).

    Le meme traitement sert a l'exploration, a la comparaison et au pipeline.
    La cible n'entre dans aucune variable.
    """
    donnees = brut.copy()

    dosage = pd.to_numeric(donnees["DOSAGE1"], errors="coerce")
    dosage = dosage.fillna(dosage.median())

    ppv = pd.to_numeric(donnees["PPV"], errors="coerce").fillna(0.0)
    ph = pd.to_numeric(donnees["PH"], errors="coerce").fillna(0.0)
    prix_br = pd.to_numeric(donnees["PRIX_BR"], errors="coerce").fillna(0.0)

    taux_texte = (
        donnees["TAUX_REMBOURSEMENT"].astype(str).str.replace("%", "", regex=False).str.strip()
    )
    taux = pd.to_numeric(taux_texte, errors="coerce").fillna(0.0)

    # Un prix nul ne doit pas servir de diviseur.
    ratio = np.where(ppv > 0, ph / ppv, 0.0)
    log_ppv = np.log1p(ppv.clip(lower=0))
    ecart = ppv - prix_br

    molecule = donnees["DCI1"].fillna("INCONNUE").astype(str)
    nb_presentations = molecule.map(molecule.value_counts()).astype(float)
    nb_noms = molecule.map(donnees["NOM"].astype(str).groupby(molecule).nunique()).astype(float)
    mediane_groupe = ppv.groupby(molecule).transform("median")
    prix_relatif = np.where(mediane_groupe > 0, ppv / mediane_groupe, 1.0)

    variables = pd.DataFrame(
        {
            "dosage": dosage,
            "ppv": ppv,
            "ph": ph,
            "prix_br": prix_br,
            "taux_remboursement": taux,
            "log_ppv": log_ppv,
            "ratio_ph_ppv": ratio,
            "ecart_ppv_br": ecart,
            "nb_presentations_molecule": nb_presentations,
            "nb_noms_molecule": nb_noms,
            "prix_relatif_molecule": prix_relatif,
        }
    ).astype("float64")

    cible = (
        donnees["PRINCEPS_GENERIQUE"].astype(str).str.upper().str.startswith("G").astype("int64")
    )
    cible.name = "generique"
    return variables, cible
