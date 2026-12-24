"""Pipeline en trois etapes, runs imbriques et regle de validation."""
import json
import os
import subprocess
import sys

import joblib
import mlflow
import pandas as pd
from mlflow.models import infer_signature

from src.modeles import charger_params

SUIVI = "http://127.0.0.1:5000"
TYPES_SKOPS = [
    "sklearn.ensemble._hist_gradient_boosting.predictor.TreePredictor",
    "sklearn.tree._tree.Tree",
    "sklearn.preprocessing._data.StandardScaler",
    "sklearn.pipeline.Pipeline",
    "sklearn.linear_model._logistic.LogisticRegression",
    "sklearn.neighbors._classification.KNeighborsClassifier",
    "sklearn.tree._classes.DecisionTreeClassifier",
    "sklearn.ensemble._hist_gradient_boosting.binning._BinMapper",
    "sklearn.ensemble._hist_gradient_boosting.grower.HistogramBuilder",
]


def main() -> None:
    params = charger_params()
    # mlflow run pose un run deja ouvert dans une autre experience.
    os.environ.pop("MLFLOW_RUN_ID", None)
    os.environ.pop("MLFLOW_EXPERIMENT_ID", None)
    os.environ["MLFLOW_TRACKING_URI"] = SUIVI
    mlflow.set_tracking_uri(SUIVI)
    mlflow.set_experiment("medicaments-pipeline")
    with mlflow.start_run(run_name="pipeline"):
        for etape in ("preparer", "entrainer", "evaluer"):
            with mlflow.start_run(run_name=etape, nested=True):
                subprocess.run([sys.executable, f"src/{etape}.py"], check=True)
        metriques = json.loads(open("reports/metrics.json", encoding="utf-8").read())
        mlflow.log_params(
            {
                "algorithme": params["modele"]["algorithme"],
                "test_size": params["donnees"]["test_size"],
                "random_state": params["donnees"]["random_state"],
                "seuil_f1": params["validation"]["seuil_f1"],
            }
        )
        mlflow.log_metrics(metriques)
        mlflow.log_artifact("reports/confusion.png")
        seuil = float(params["validation"]["seuil_f1"])
        if metriques["f1"] >= seuil:
            modele = joblib.load("models/model.pkl")
            exemple = (
                pd.read_csv("data/prepare/train.csv")
                .drop(columns=["generique"])
                .head(2)
                .astype("float64")
            )
            signature = infer_signature(exemple, modele.predict(exemple).astype("int64"))
            mlflow.sklearn.log_model(
                modele,
                name="model",
                registered_model_name="medicament-generique",
                signature=signature,
                input_example=exemple,
                skops_trusted_types=TYPES_SKOPS,
            )
            print(f"modele accepte (F1 {metriques['f1']:.4f} >= {seuil}) et enregistre")
        else:
            mlflow.set_tag("statut", "refuse")
            raise SystemExit(f"modele refuse : F1 {metriques['f1']:.4f} < seuil {seuil}")


if __name__ == "__main__":
    main()
