# Compte rendu — TP 7

Projet : `tp-cours/tp1/tp-mlops` (pas le dossier collegue du TP 4).
Outils : Prefect 3.9.2, Node-RED 5.0.9, MLflow local, DVC.

## Ce qui a ete execute

1. `params.yaml` remis a `n_estimators: 300`, `max_depth: 12` (seuils de reference).
2. Serveur Prefect sur `http://127.0.0.1:4200`, `PREFECT_API_URL` pointe vers `/api`.
3. Workflow `flow_mlops.py` (`reentrainement-fraude`) : `dvc repro` -> lecture metriques -> validation F1 >= 0.82 -> notification.
4. Execution reussie : **F1 0.8636 >= 0.82 : modele accepte**.
5. Echec volontaire (`max_depth: 2`) : **F1 0.2013 < seuil 0.82 : modele refuse** ; aucun modele promu.
6. Relance : stage `entrainer` retrouve dans le cache DVC, run vert a nouveau.
7. Work pool `pool-tp`, deploiement `reentrainement-fraude/hebdomadaire` (cron `0 6 * * 1`), id `60590052-6faa-4571-b517-32f004ff4783`.
8. Worker demarre ; run declenche via API Node-RED / inject : Completed (ex. `benign-mussel`).
9. Node-RED : flux 1 (bouton -> Prefect) et flux 2 (sonde FLAML `/invocations` toutes les 10 s).
10. Panne simulee (arret port 8101) : lignes dans `reports/alertes.log` avec `ECONNREFUSED`.

## Captures

Voir `reports/captures/` :

- `tp7-prefect-runs.png` — runs Prefect
- `tp7-prefect-deployments.png` — planification `hebdomadaire`
- `tp7-nodered-flux1.png` — flux 1 apres clic
- `tp7-nodered-flux2-ok.png` / `tp7-nodered-flux2-panne.png` — surveillance avant / pendant panne

## Questions

1. **Roles.** Prefect orchestre des traitements Python (taches, retries, planning, UI). Node-RED automatise sans code en reliant evenements (clic, horloge, erreur) a des actions (HTTP, fichier). Une CI valide le code a chaque commit/MR ; elle ne remplace ni le reentrainement metier ni la surveillance live du service.

2. **Echec a 6 h lundi.** L'equipe le voit dans Prefect (run Failed, tache `valider` en rouge, logs F1 < seuil). Elle doit trouver : la metrique, le seuil, la cause (params, donnees). Node-RED peut relayer l'echec (webhook / email / fichier) des qu'une API Prefect signale Failed, ou proposer un bouton de relance controlee.

3. **Retries.** `rejouer_pipeline` a 2 retries : un echec transitoire (DVC, disque, processus) peut disparaitre. `valider` n'en a pas : un F1 sous le seuil est une decision metier, pas un glitch ; reessayer sans changer les donnees/params reproduirait le meme refus.

4. **Risques du bouton.** N'importe qui peut saturer le worker, ecraser un modele, lancer un run hors fenetre. Protections : authentification Node-RED, role metier, confirmation, plage horaire, quota, et validation F1 (deja en place) avant toute promotion.

5. **Regle otherwise.** Avec `otherwise`, le message d'erreur HTTP partait en « Transaction normale ». Lecon : une surveillance doit distinguer explicitement succes / fraude / panne ; tester toujours le cas d'indisponibilite.

6. **UI vs fichier.** L'UI accelere le prototypage et ouvre le flux aux non-dev ; risque : configuration non revue, derive, perte si non exportee. L'export JSON versionne le flux mais ne remplace pas la revue (IDs, secrets, chemins absolus Windows).

7. **Autre declencheur.** Derive de performance (F1 / latence), derive de donnees (distribution montant), ou pic d'alertes fraude. Detection : sonde Node-RED ou metriques MLflow comparees a un seuil, puis `create_flow_run` sur le deploiement Prefect.

## Livrables

- `flow_mlops.py`
- `nodered/flows.json`
- `reports/alertes.log`
- `reports/tp7_synthese.md`
- captures dans `reports/captures/`
