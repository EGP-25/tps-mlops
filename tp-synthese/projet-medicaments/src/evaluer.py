"""Evalue le modele sur le jeu de test."""
import json
from pathlib import Path

import joblib
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    f1_score,
    precision_score,
    recall_score,
)

def main() -> None:
    test = pd.read_csv("data/prepare/test.csv")
    cible = test.pop("generique").astype("int64")
    modele = joblib.load("models/model.pkl")
    predictions = modele.predict(test)
    metriques = {
        "f1": float(f1_score(cible, predictions, pos_label=1)),
        "precision": float(precision_score(cible, predictions, pos_label=1)),
        "rappel": float(recall_score(cible, predictions, pos_label=1)),
    }
    Path("reports").mkdir(exist_ok=True)
    Path("reports/metrics.json").write_text(json.dumps(metriques, indent=2), encoding="utf-8")
    affichage = ConfusionMatrixDisplay.from_predictions(
        cible, predictions, display_labels=["princeps", "generique"]
    )
    affichage.ax_.set_title("Matrice de confusion - jeu de test")
    affichage.figure_.tight_layout()
    affichage.figure_.savefig("reports/confusion.png", dpi=120)
    plt.close(affichage.figure_)
    print(
        f"evaluation: F1={metriques['f1']:.4f} "
        f"precision={metriques['precision']:.4f} rappel={metriques['rappel']:.4f}"
    )


if __name__ == "__main__":
    main()
