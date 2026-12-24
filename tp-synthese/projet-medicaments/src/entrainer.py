"""Entraine l'algorithme choisi dans params.yaml."""
from pathlib import Path

import joblib
import pandas as pd

from modeles import charger_params, construire

PARAMS = charger_params()


def main() -> None:
    train = pd.read_csv("data/prepare/train.csv")
    cible = train.pop("generique").astype("int64")
    nom = PARAMS["modele"]["algorithme"]
    modele = construire(nom, PARAMS["algorithmes"][nom])
    modele.fit(train, cible)
    Path("models").mkdir(exist_ok=True)
    joblib.dump(modele, "models/model.pkl")
    print(f"entrainement termine: {nom}")


if __name__ == "__main__":
    main()
