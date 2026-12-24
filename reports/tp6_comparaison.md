# TP 6 — Comparaison des modeles de fraude

Mesures relevees sur ce poste (Java 11, H2O 3.46.0.12, FLAML 2.7.0, MLflow 3.16.1).
Le paquet H2O installe ne contient pas la bibliotheque native XGBoost pour Windows
(seulement Linux et macOS). L'AutoML a donc ignore XGBoost. Le leader reste un
Stacked Ensemble, mais compose des modeles GBM, GLM, DRF et XRT.

| Critere              | Manuel (TP 3) | H2O AutoML        | FLAML          |
|----------------------|---------------|-------------------|----------------|
| F1 sur le jeu test   | 0.8669        | 0.8623            | 0.8359         |
| Modele retenu        | foret 300     | Stacked Ensemble  | LightGBM       |
| Latence mediane      |               | 162.5 ms          | 21.0 ms        |
| Latence p95          |               | 211.2 ms          | 22.7 ms        |
| Taille du modele     | 16.1 Mo       | 5.1 Mo            | 43 Ko          |
| Dependances en prod  | Python        | Python + Java + serveur H2O | Python |
| Explicabilite        | importances d'une seule foret | ensemble de plusieurs modeles, decision difficile a justifier | un LightGBM, importances lisibles |

Tailles mesurees :
- foret locale `models/model.pkl` : 16.1 Mo (le sujet de preparation indiquait 7.8 Mo)
- dossier MLflow du modele H2O : 5.1 Mo
- `models/model_flaml.pkl` : 43 Ko (dossier MLflow : 45 Ko)

Commentaire. Le F1 du reglage manuel reste le plus haut, de peu devant H2O.
FLAML est un peu moins precis, mais environ 8 fois plus rapide et 100 fois plus
leger. H2O ne repond pas tout seul : chaque prediction passe par le serveur Java.
Au redemarrage de ce serveur, l'objet du modele disparait de la memoire et le
point de terminaison 8100 renvoie `Object 'StackedEnsemble_...' not found`.
Le service FLAML (port 8101) continue de repondre. Pour autoriser un paiement
en temps reel, FLAML est le choix le plus sur : la latence reste autour de 20 ms
et le service ne depend pas d'un processus Java.
