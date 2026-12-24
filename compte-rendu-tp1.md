# TP 1 — Découvrir la boîte à outils MLOps
## Compte rendu

### 1. Paramètre et métrique dans MLflow

Un paramètre est une valeur choisie avant l'entraînement. Une métrique est une mesure calculée après, sur les données de test.

Exemple observé : `n_estimators = 500` et `max_depth = 16` sont des paramètres. `f1_test = 0.8669` est une métrique. MLflow les affiche dans des colonnes séparées, ce qui permet de comparer les exécutions sur `f1_test` sans les confondre avec les réglages.

### 2. F1 proche, durées différentes

Les exécutions `rf-300-12` (F1 = 0,8636) et `rf-500-16` (F1 = 0,8669) sont très proches. La seconde entraîne presque deux fois plus d'arbres, donc elle dure plus longtemps. Le gain s'écrase après 300 arbres : passer à 600 arbres (`rf-600-24`) ne fait pas mieux (F1 = 0,8636).

On promeut `rf-300-12`. À qualité quasi identique, le modèle le plus rapide à entraîner et à recharger est le bon choix pour un service.

### 3. Alias `production`

Le service d'inférence charge `models:/fraude-tp1@production`. Il ne connaît ni le chemin du fichier, ni le numéro de version. Quand un meilleur modèle est prêt, on déplace l'alias `production` vers la nouvelle version. Le code du service ne change pas.

### 4. Contenu du fichier `.dvc`

`data/transactions.csv.dvc` ne contient pas les transactions. Il contient le pointeur :

- l'empreinte `md5: cf9f6f86c141e7df32c61715c493483f`
- la taille `85902` octets
- l'algorithme `hash: md5`
- le chemin `path: transactions.csv`

Le pointeur fait 102 octets, le CSV environ 86 Ko. Git suit le pointeur. Il ne suit pas le CSV : le fichier de données est volumineux, et son empreinte suffit à vérifier qu'on réentraîne sur exactement le même jeu.

### 5. Deux informations de plus pour la reproductibilité

Il faudrait aussi journaliser :

- les versions de Python et des bibliothèques (`scikit-learn`, `pandas`, `mlflow`), parce qu'un même code peut donner un F1 légèrement différent selon la version ;
- l'empreinte du jeu de données (le MD5 du fichier `.dvc`) ou le hash du commit Git (`41be1af`), pour savoir quel code et quelles données ont produit l'exécution.
