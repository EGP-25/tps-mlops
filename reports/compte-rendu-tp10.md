# Compte rendu — TP 10

Projet : `tp-cours/tp1/tp-mlops/tp10-api`
Outils : FastAPI, Flask, uvicorn, pytest, trustme, Docker Desktop

## Ce qui a ete execute

1. Dossier `tp10-api` : API Flask/FastAPI, API versionnee (`api/main.py`), tests, charge, brouillon et version securisee, Dockerfiles.
2. Comparaison Flask / FastAPI sur Mme Benali (`probabilite` 0.8899) et `montant=abc` : Flask 500 HTML, FastAPI 422 JSON.
3. Routes versionnees : `/health` 200, `/v1/model-info` 200, `/v1/predict` 200, montant negatif / champ inconnu 422, GET `/v1/predict` 405, POST `/predict` 404.
4. Tests : `python -m pytest -q` -> **5 passed**.
5. Mesures charge (127.0.0.1) :
   - modele charge une fois : 7 req/s, mediane 144.1 ms
   - modele recharge a chaque appel : 2 req/s, mediane 347.1 ms
   - 1 worker / 20 clients : 7 req/s, mediane 2651.9 ms
   - 2 workers / 20 clients : 8 req/s, mediane 2101.3 ms
6. Cle forte dans `.env` (43 caracteres) + certificats `trustme` dans `certs/` (exclus de Git).
7. Brouillon HTTP : dictionnaire trouve `admin` ; erreur `montant=abc` expose chemin et bibliotheques (`debug=True`).
8. Images Docker reconstruites : `fraude-api:mauvais` et `fraude-api:securisee` (pip avec trusted-host a cause du SSL du conteneur).
9. HTTPS local bloque par Avast (certificat reecrit : `CN=Avast Web/Mail Shield Untrusted Root`) : etapes 9/13/14 cote securise a rejouer apres desactivation temporaire du scan HTTPS.

## Questions

1. **Flask 500 vs FastAPI 422.** FastAPI aide le developpeur client : reponse JSON avec le champ fautif (`loc: body, montant`) et le type d'erreur. Flask renvoie une page HTML 500 qui ne dit pas quoi corriger cote client.

2. **404 / 405 / 422.** 404 = adresse inconnue (`/predict` n'existe plus). 405 = bonne adresse, mauvaise methode (GET sur `/v1/predict`). 422 = donnees refusees par le schema (borne, type, champ interdit).

3. **Medianes etape 6.** 144.1 ms (charge unique) vs 347.1 ms (recharge) ; rapport ≈ 2.4. Les 5 tests passent avec `main_lent.py` car ils verifient le resultat fonctionnel (proba, codes HTTP), pas la performance. Un test de latence / de non-rechargement (mock `joblib.load` appele une seule fois) aurait detecte le probleme.

4. **Debits etape 7.** ~7 req/s (1 processus) vs ~8 req/s (2 processus) ; la mediane baisse de 2651.9 a 2101.3 ms. Avec `--workers 2`, la limite 60/min n'est plus exacte : chaque processus a son propre compteur en memoire, donc jusqu'a ~120 requetes/min possibles.

5. **Cle longue en HTTP.** Non : l'espion lit quand meme `X-API-Key` en clair. Il faut toujours combiner HTTPS et cle forte.

6. **401 hors limite de debit.** Proteger le dictionnaire : limite aussi sur les echecs d'auth (par IP), delai progressif, ban temporaire, ou authentification plus riche (JWT/OAuth2) derriere une passerelle.

7. **`.env` dans gitignore et dockerignore.** Gitignore : ne pas publier la cle dans le depot. Dockerignore : ne pas copier `.env` dans l'image. En production : coffre a secrets (Vault, secret manager cloud) injecte au lancement.

8. **`nuit = 7` accepte.** Plus dangereux qu'un 500 : l'API renvoie une prediction qui a l'air valide alors que l'entree est absurde ; le client peut prendre une mauvaise decision metier sans alerte.

9. **Code vs deploiement.** Code API : cle d'API, validation, limite de debit, erreurs discretes, journal. Deploiement : HTTPS (uvicorn/nginx), secrets hors image, conteneur sans privileges (`USER app`).

## Livrables

- Dossier `tp10-api` (sans `.env`, `certs`, `.venv`)
- `tp10-api/bilan-tp10.md` complete
- Ce compte rendu

## A rejouer manuellement (Avast)

1. Desactiver temporairement le HTTPS scanning Avast.
2. Relancer brouillon (8001) + securisee (8443).
3. Espion HTTP vs HTTPS, `inonder.py`, conteneurs `whoami` / `touch`.
4. Ajouter les captures demandees au barème.
