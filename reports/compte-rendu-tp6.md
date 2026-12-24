# Compte rendu — TP 6

Projet : `tp-cours/tp1/tp-mlops`. Java utilise : 11.0.29 (le `java` par defaut du poste est en version 21, refusee par H2O).

## Ce qui a ete execute

- H2O-3 3.46.0.12 demarre sur le port 54321 avec Java 11.
- AutoML : `max_models=10`, `seed=42`, Deep Learning exclu, tri par AUC.
- Projet : `AutoML_1_20261030_104530`.
- Modele retenu : `StackedEnsemble_AllModels_1_AutoML_1_20261030_104530`, F1 test = 0.8623, AUC = 0.9870.
- Enregistre dans MLflow sous `fraude-h2o`, alias `production`, servi sur le port 8100.
- FLAML, 25 essais, graine 42 : LightGBM, F1 test = 0.8359. Alias `production` sur `fraude-flaml`, port 8101.
- Validation lue dans H2O Flow : 5-fold cross-validation, build control seed 42.

XGBoost n'a pas ete entraine. Au demarrage, H2O ecrit : `Cannot initialize XGBoost backend`. Le jar ne contient que `lib/linux_64` et `lib/osx_64`, pas de DLL Windows. Le meilleur modele simple est donc `GBM_1`, pas `XGBoost_2`.

## Lecture de GBM_1

Ordre des variables : `montant`, `freq_24h`, `anciennete`, `nuit`.

Matrice d'apprentissage : 410 fraudes reconnues sur 434, 50 fausses alertes sur 3 316.
Matrice de validation croisee : 357 fraudes sur 434, 78 fausses alertes sur 3 316.

La matrice d'apprentissage est la plus optimiste : le modele a deja vu ces lignes. La validation croisee mesure des lignes qu'il n'a pas utilisees pour construire l'arbre.

## Clients

Port 8100 (H2O), transaction 8500 / anciennete 3 / freq_24h 9 / nuit 1 :

```
reponse : 200 {'predictions': [{'predict': 1, 'p0': 1.21e-05, 'p1': 0.999988}]}
mediane 162.5 ms
p95     211.2 ms
```

Port 8101 (FLAML) :

```
reponse : 200 {'predictions': [1]}
mediane 21.0 ms
p95     22.7 ms
```

Meme decision. H2O renvoie la classe et les deux probabilites. FLAML ne renvoie que la classe.

## Panne controlee

Apres arret puis relance d'H2O, le port 8100 repond 400 :

```
H2OKeyNotFoundArgumentException:
Error: Object 'StackedEnsemble_AllModels_1_AutoML_1_20261030_104530' not found
in function: predict for argument: model
```

Le port 8101, appele pendant qu'H2O est eteint, repond toujours `200 {"predictions": [1]}`.

## Questions

1. Un Stacked Ensemble empile les predictions de tous les modeles de base dans un meta-modele. Il gagne ici quelques milliemes d'AUC (0.9870 contre 0.9856 pour GBM_1), mais une decision de blocage de carte ne se raconte plus avec une seule regle. Il faut remonter dans chaque modele de la pile. Pour un client, on montrerait plutot les importances du meilleur modele simple, ici GBM_1 : le montant, puis la frequence sur 24 h.

2. `max_models=10` et `seed=42` fixent le budget et le hasard, donc deux executions donnent le meme classement. Deep Learning est exclu parce qu'il n'est pas reproductible par defaut. Avec `max_runtime_secs=60`, le nombre de modeles depend de la charge du poste : une machine plus lente en entraine moins, et les scores ne sont plus comparables d'une execution a l'autre.

3. Chaque appel H2O quitte Python, envoie la ligne au serveur Java, et attend la reponse. FLAML calcule la prediction dans le processus Python. Sur ce poste l'ecart est d'environ 8 fois (162 ms contre 21 ms), pas 50 : l'ensemble H2O n'inclut pas XGBoost et la machine a 8 coeurs. Pour autoriser un paiement en temps reel, je deploie FLAML. Vingt millisecondes tiennent dans un parcours de caisse, et le service survit a l'arret de Java.

4. `Object ... not found` montre que le modele ne vit pas dans le processus MLflow. Il vit dans la memoire du serveur H2O. Au redemarrage, cette memoire est vide, alors que le point de terminaison croit encore que l'objet existe. Au TP 7, une sonde appellerait `/invocations` avec une transaction fixe et alerterait des qu'elle recoit un code 400 ou le texte `not found`, au lieu d'attendre une plainte client.

5. Le F1 manuel (0.8669) est le meilleur, mais de peu. En production je deployerais FLAML : latence proche de 20 ms, modele de 43 Ko, une seule dependance Python, et une explication possible par les importances de LightGBM. H2O demande Java, un serveur a garder allume, et un format binaire lie a la version exacte. Le F1 ne suffit pas si le service tombe des qu'on redemarre la plateforme.

6. Pour reconstruire le modele H2O dans deux ans, il faut le script `src/h2o_automl.py`, les donnees versionnees (`data/transactions.csv` et DVC), la graine 42, `max_models=10`, l'exclusion de Deep Learning, et les versions exactes : H2O 3.46.0.12 et Java 11. L'export MOJO autonome a ete refuse par l'edition open source. Le binaire du registre ne se relit qu'avec la meme version d'H2O.
