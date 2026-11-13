# Synthese comparative — TP 7

Projet : `tp-cours/tp1/tp-mlops` (pipeline DVC du TP 4 repris ici, modele FLAML du TP 6).

| Critere | Prefect | Node-RED | Chaine CI (GitHub Actions / GitLab CI) |
|---|---|---|---|
| Ce qui declenche l'execution | Cron (`0 6 * * 1`), run manuel UI, ou API (`create_flow_run`) | Bouton inject, minuterie (10 s), erreur catch | Push / merge request / tag sur le depot |
| Qui peut la modifier | Developpeur Python (taches `@task` / `@flow`) | Profil metier ou ops via l'editeur graphique | Developpeur (YAML CI versionne) |
| En cas d'echec | Run rouge, tache fautive identifiee, logs dans l'UI ; pas de promotion du modele | Message Debug + journal `reports/alertes.log` pour une panne service | Job rouge, pipeline bloquee, notification plateforme |
| Comment on versionne | Fichier `flow_mlops.py` dans Git | Export JSON `nodered/flows.json` dans Git | Fichiers `.github/workflows/*.yml` ou `.gitlab-ci.yml` |
| Type de tache adapte | Traitements recurrents ecrits en Python (reentrainement, validation F1) | Brancher ces traitements sur des evenements (clic, horloge, erreur) sans code | Valider le *code* a chaque modification (tests, lint, build) |

## Conclusion

Prefect execute et surveille des **traitements** recurrents ecrits en Python. Node-RED branche ces traitements sur des **evenements** (un bouton, une minuterie, une erreur) sans code. Une chaine CI valide le **code** a chaque modification. Les trois sont complementaires.
