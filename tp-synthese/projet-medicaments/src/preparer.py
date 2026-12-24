"""Lit le XLSX et ecrit train.csv et test.csv."""
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

from modeles import charger_params
from variables import tableau_numerique

PARAMS = charger_params()


def main() -> None:
    brut = pd.read_excel(PARAMS["donnees"]["chemin_brut"])
    variables, cible = tableau_numerique(brut)
    x_train, x_test, y_train, y_test = train_test_split(
        variables,
        cible,
        test_size=PARAMS["donnees"]["test_size"],
        random_state=PARAMS["donnees"]["random_state"],
    )
    dossier = Path(PARAMS["donnees"]["dossier_prepare"])
    dossier.mkdir(parents=True, exist_ok=True)
    train = x_train.copy()
    train["generique"] = y_train.to_numpy()
    test = x_test.copy()
    test["generique"] = y_test.to_numpy()
    train.to_csv(dossier / "train.csv", index=False)
    test.to_csv(dossier / "test.csv", index=False)
    print(f"preparation: {len(train)} lignes d'entrainement et {len(test)} lignes de test")


if __name__ == "__main__":
    main()
