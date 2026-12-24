"""Mesures hors serveur, pour verifier les points de controle."""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "projet-medicaments"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

import pandas as pd
from sklearn.metrics import f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split

from modeles import charger_params, construire
from variables import COLONNES, tableau_numerique

params = charger_params(str(ROOT / "params.yaml"))
brut = pd.read_excel(ROOT / params["donnees"]["chemin_brut"])
variables, cible = tableau_numerique(brut)
x_train, x_test, y_train, y_test = train_test_split(
    variables,
    cible,
    test_size=params["donnees"]["test_size"],
    random_state=params["donnees"]["random_state"],
)
print("split", len(x_train), len(x_test), "variables", len(COLONNES))
for nom, reglages in params["algorithmes"].items():
    modele = construire(nom, reglages)
    debut = time.perf_counter()
    modele.fit(x_train, y_train)
    duree = time.perf_counter() - debut
    pred = modele.predict(x_test)
    print(
        nom,
        f"F1={f1_score(y_test, pred, pos_label=1):.4f}",
        f"P={precision_score(y_test, pred, pos_label=1):.4f}",
        f"R={recall_score(y_test, pred, pos_label=1):.4f}",
        f"t={duree:.2f}",
    )
