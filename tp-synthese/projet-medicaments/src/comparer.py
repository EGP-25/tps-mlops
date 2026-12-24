"""Compare quatre algorithmes et journalise chaque essai."""
import time

import mlflow
import pandas as pd
from sklearn.metrics import f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split

from modeles import BESOIN_ECHELLE, charger_params, construire
from variables import COLONNES, tableau_numerique

PARAMS = charger_params()
SUIVI = "http://127.0.0.1:5000"


def main() -> None:
    brut = pd.read_excel(PARAMS["donnees"]["chemin_brut"])
    variables, cible = tableau_numerique(brut)
    x_train, x_test, y_train, y_test = train_test_split(
        variables,
        cible,
        test_size=PARAMS["donnees"]["test_size"],
        random_state=PARAMS["donnees"]["random_state"],
    )
    print(f"entrainement {len(x_train)} lignes, test {len(x_test)} lignes")
    print(f"variables ({len(COLONNES)}): {', '.join(COLONNES)}")

    mlflow.set_tracking_uri(SUIVI)
    mlflow.set_experiment("medicaments-exploration")

    for nom, reglages in PARAMS["algorithmes"].items():
        modele = construire(nom, reglages)
        debut = time.perf_counter()
        modele.fit(x_train, y_train)
        duree = time.perf_counter() - debut
        predictions = modele.predict(x_test)
        f1 = f1_score(y_test, predictions, pos_label=1)
        precision = precision_score(y_test, predictions, pos_label=1)
        rappel = recall_score(y_test, predictions, pos_label=1)
        with mlflow.start_run(run_name=nom):
            mlflow.log_param("algorithme", nom)
            mlflow.log_param("nb_variables", len(COLONNES))
            mlflow.log_param("mise_a_echelle", nom in BESOIN_ECHELLE)
            mlflow.log_metric("f1_generique", float(f1))
            mlflow.log_metric("precision_generique", float(precision))
            mlflow.log_metric("rappel_generique", float(rappel))
            mlflow.log_metric("duree_entrainement_s", float(duree))
            mlflow.set_tag("jeu_de_donnees", "ref-des-medicaments-cnops-2014")
            mlflow.set_tag("source", "data.gov.ma / CNOPS")
        print(
            f"{nom}: F1={f1:.4f} precision={precision:.4f} "
            f"rappel={rappel:.4f} duree={duree:.2f}s"
        )


if __name__ == "__main__":
    main()
