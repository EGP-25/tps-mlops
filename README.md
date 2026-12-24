# TPs MLOps — EMSI 5e annee

Depot des travaux pratiques du module **Deploiement d'applications intelligentes**.

Les fiches PDF du cours ne sont pas publiees ici. Les cles (`.env`), certificats, bases SQLite, `node_modules` et environnements `.venv` sont exclus.

## Contenu

| TP | Dossier / livrable |
|----|--------------------|
| TP1 | `compte-rendu-tp1.md`, `src/`, `run_tp1.ps1` |
| TP2-TP4 | pipeline DVC : `dvc.yaml`, `dvc.lock`, `params.yaml` |
| TP5 | `workflows/fraude-tp5.ows`, `reports/captures/` |
| TP6 | `src/flaml_automl.py`, `src/h2o_automl.py`, `reports/compte-rendu-tp6.md` |
| TP7 | `flow_mlops.py`, `nodered/flows.json`, `reports/compte-rendu-tp7.md` |
| TP8 | scripts XAI dans `src/xai_*.py` |
| TP9 | `fraude-api/` |
| TP10 | `tp10-api/` |
| TP11 | `tp11-projet/` |
| Synthese | `tp-synthese/` |

## Relancer le TP11

Voir `tp11-projet/README.md`. Creer `tp11-projet/api/.env` :

```
API_KEY=cle-app-mobile-tp11
ORIGINES_WEB=http://localhost:8081,http://localhost:8082
```

Fil rouge : Mme Benali (1800, 30, 4, nuit) -> probabilite 0.8899.
