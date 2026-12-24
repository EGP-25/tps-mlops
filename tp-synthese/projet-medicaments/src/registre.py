"""Alias production et staging, promotion puis retour arriere."""
import mlflow
import pandas as pd
from mlflow.tracking import MlflowClient

SUIVI = "http://127.0.0.1:5000"
NOM = "medicament-generique"
CHARGEMENT = f"models:/{NOM}@production"


def charger_et_predire(client: MlflowClient, ligne: pd.DataFrame) -> None:
    version = client.get_model_version_by_alias(NOM, "production").version
    modele = mlflow.sklearn.load_model(CHARGEMENT)
    prediction = int(modele.predict(ligne.astype("float64"))[0])
    print(f"alias production -> version {version}, prediction = {prediction}")


def main() -> None:
    mlflow.set_tracking_uri(SUIVI)
    client = MlflowClient(SUIVI)
    versions = client.search_model_versions(f"name='{NOM}'")
    tries = []
    for version in versions:
        run = client.get_run(version.run_id)
        f1 = float(run.data.metrics.get("f1", 0))
        tries.append((f1, int(version.version)))
        print(f"version {version.version}: F1 = {f1:.4f}")
    tries.sort(reverse=True)
    meilleure, autre = tries[0][1], tries[1][1]

    client.set_registered_model_alias(NOM, "production", str(meilleure))
    client.set_registered_model_alias(NOM, "staging", str(autre))
    client.update_model_version(
        NOM,
        str(meilleure),
        description="Version retenue pour la production : meilleur F1 au-dessus du seuil 0,75.",
    )
    print(f"production = version {meilleure}, staging = version {autre}")

    exemple = pd.read_csv("data/prepare/test.csv").drop(columns=["generique"]).head(1)
    print("chargement par alias, sans numero de version dans le code")
    charger_et_predire(client, exemple)

    print("promotion: staging devient production")
    client.set_registered_model_alias(NOM, "production", str(autre))
    client.set_registered_model_alias(NOM, "staging", str(meilleure))
    charger_et_predire(client, exemple)

    print("retour arriere: production revient sur la meilleure version")
    client.set_registered_model_alias(NOM, "production", str(meilleure))
    client.set_registered_model_alias(NOM, "staging", str(autre))
    charger_et_predire(client, exemple)


if __name__ == "__main__":
    main()
