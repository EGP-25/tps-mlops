# TP 10 - Bilan

## Mesures (etapes 6 et 7)

| Mesure | req/s | mediane | p95 |
|---------------------------------|-------|---------|-----|
| Modele charge une seule fois | 7 | 144.1 ms | 230.7 ms |
| Modele recharge a chaque appel | 2 | 347.1 ms | 961.5 ms |
| 1 processus, 20 clients | 7 | 2651.9 ms | 3212.0 ms |
| 2 processus, 20 clients | 8 | 2101.3 ms | 3968.0 ms |

Rapport medianes etape 6 : 347.1 / 144.1 ≈ 2.4 (recharger le modele a chaque requete multiplie la latence).

## Securite (etapes 9 a 16)

| Pratique | Attaque | Brouillon | Version securisee |
|----------------------|--------------------|-----------|-------------------|
| 1 HTTPS | espion | HTTP : cle et corps lisibles en clair | HTTPS actif (8443) ; Avast reecrit le certificat local, verification trustme impossible ici |
| 2 Cle d'API | dictionnaire | CLE TROUVEE en 11 essais : 'admin' | echec attendu (cle 43 caracteres dans .env) |
| 3 Secrets | docker history / code | CLE_API = "admin" dans le code ; ENV API_KEY dans Dockerfile.mauvais | CLE_API = os.environ["API_KEY"] ; image securisee sans cle |
| 4 Validation | entrees piegees | accepte ou plante (500) | schema Transaction -> 422 |
| 5 Limite de debit | 100 requetes | 100 x 200 | limite 60/min -> 429 (a rejouer apres redemarrage HTTPS) |
| 6 Erreurs discretes | montant = abc | HTTP 500, ~7279 caracteres, chemin + libs | 422 court (validation) ; debug=False -> "Internal Server Error" |
| 7 Sans privileges | touch dans models/ | image mauvais en root | USER app ; Permission denied attendu |
| 8 Journal | lecture des logs | cle=... donnees={...} | prediction id=... proba=... duree_ms=... |

## Contournements machine locale

- Utiliser `http://127.0.0.1` plutot que `localhost` (IPv6 lent).
- Docker pip SSL : `--trusted-host pypi.org --trusted-host files.pythonhosted.org`.
- Avast Web/Mail Shield remplace le certificat HTTPS local : desactiver temporairement le HTTPS scanning pour rejouer etapes 9 a 14 avec `certs/client.pem`.

## Images Docker

- `fraude-api:mauvais` (cle dans ENV, root)
- `fraude-api:securisee` (sans secret, USER app)
