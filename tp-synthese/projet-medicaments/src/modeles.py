"""Fabrique les estimateurs. Le nom vient de params.yaml, jamais du code appelant."""
import yaml
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

BESOIN_ECHELLE = {"regression_logistique", "plus_proches_voisins"}


def charger_params(chemin: str = "params.yaml") -> dict:
    with open(chemin, encoding="utf-8") as fichier:
        return yaml.safe_load(fichier)


def construire(nom: str, reglages: dict):
    if nom == "regression_logistique":
        modele = LogisticRegression(**reglages)
    elif nom == "plus_proches_voisins":
        modele = KNeighborsClassifier(**reglages)
    elif nom == "arbre_decision":
        modele = DecisionTreeClassifier(**reglages)
    elif nom in ("hist_gradient_boosting", "boosting_simple"):
        modele = HistGradientBoostingClassifier(**reglages)
    else:
        raise ValueError(f"algorithme inconnu: {nom}")
    if nom in BESOIN_ECHELLE:
        return Pipeline([("echelle", StandardScaler()), ("modele", modele)])
    return modele
