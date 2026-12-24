# TP 11 - Bilan
Parcours mobile : React Native     Appareil : navigateur (npm run web, port 8081)

Adresse du poste : 192.168.1.13
Health LAN : GET http://192.168.1.13:8000/health -> 200 {"statut":"ok","modele_charge":true}

## Contrat (etape 3)
| Champ envoye | Type | Bornes |   | Champ renvoye | Type |
|--------------|------|--------|---|---------------|------|
| montant      | float | > 0 et <= 1 000 000 |   | fraude | bool |
| anciennete   | int   | >= 0 et <= 600 |   | probabilite | float |
| freq_24h     | int   | >= 0 et <= 500 |   | version_modele | str |
| nuit         | int   | 0 ou 1 |   | id_requete | str |

Codes : 200 prediction OK, 401 cle absente ou invalide, 422 donnees hors schema, 429 trop de requetes.

Adresses :
- navigateur du poste : http://localhost:8000
- emulateur Android : http://10.0.2.2:8000
- telephone reel : http://192.168.1.13:8000

## Flask et Django (etapes 4 a 9)
| Test                      | Flask v1 | Flask v2 | Django |
|---------------------------|----------|----------|--------|
| Mme Benali                | Fraude probable, 0.8899 | Fraude probable, 0.8899 | Fraude probable, 0,8899, modele 1.0.0, reference da66a6ec puis fdde5c15 |
| montant = -5              | Transaction normale, 0.0011 | Valeur hors bornes : montant | Assurez-vous que cette valeur est superieure ou egale a 0.01. Aucune ligne ajoutee dans l'admin |
| API arretee               | (sans objet) | (sans objet) | Service de prediction indisponible, reessayez plus tard. |

## Plan de tests (etape 17)
| # | Test                  | Message attendu                         | Obtenu | Capture |
|---|-----------------------|-----------------------------------------|--------|---------|
| 1 | Mme Benali            | verdict, 0.8899, version, reference     | Fraude probable, 0.8899, modele 1.0.0, ref. ae3b9392 | captures/mobile-benali-apres-cors.png |
| 2 | montant = -5          | Donnees saisies invalides.              | Donnees saisies invalides. | captures/mobile-montant-negatif.png |
| 3 | mauvaise cle          | Application non autorisee.              | Application non autorisee. | captures/mobile-mauvaise-cle.png |
| 4 | API / conteneur arrete | Pas de connexion / Service indisponible | Application : Pas de connexion au service. Django : Service de prediction indisponible, reessayez plus tard. | captures/mobile-api-arretee.png, captures/django-api-arretee.png |
| 5 | API muette            | Le service ne repond pas, reessayez.    | Le service ne repond pas, reessayez. | captures/mobile-api-muette.png |
| 6 | sans CORS (web)       | Pas de connexion au service.            | Pas de connexion au service. Journal : origines CORS AUCUNE, OPTIONS 400 | captures/mobile-sans-cors.png |
| 7 | Django, montant -5    | refuse, aucune ligne dans le journal    | Formulaire refuse, 7 lignes en admin, pas de -5 | captures/django-montant-negatif.png, captures/django-admin-7-verifications.png |
| 8 | mode avion (tel.)     | Pas de connexion au service.            | Non joue : parcours navigateur, pas de telephone | - |

Couche service (`node essai.mjs`) :
1. Benali -> 0.8899
2. montant -5 -> Donnees saisies invalides.
3. mauvaise cle -> Application non autorisee.
4. API arretee -> Pas de connexion au service.
5. API muette -> Le service ne repond pas, reessayez.

## Trace (etape 16)
Reference application : ae3b9392
Reference Django : fdde5c15
Lignes du journal (API uvicorn, meme contrat que le conteneur) :
```
2026-12-24 21:32:59,471 INFO prediction id=ae3b9392 version=1.0.0 proba=0.8899 duree_ms=210.5
INFO:     127.0.0.1:55684 - "OPTIONS /v1/predict HTTP/1.1" 200 OK
INFO:     127.0.0.1:56461 - "POST /v1/predict HTTP/1.1" 200 OK
2026-12-24 21:37:24,446 INFO prediction id=fdde5c15 version=1.0.0 proba=0.8899 duree_ms=55.8
INFO:     127.0.0.1:50945 - "POST /v1/predict HTTP/1.1" 200 OK
```
La reference application est precedee d'OPTIONS 200 (pre-verification CORS). La reference Django n'a pas d'OPTIONS : appel serveur a serveur. Les deux ids sont dans l'admin Django pour fdde5c15. Le journal ne contient aucune donnee personnelle.

## Conteneur (etape 15)
Dockerfile, .dockerignore et requirements sont prets dans `api/`. L'image `fraude-api:tp11` n'a pas pu etre construite pendant la seance : le moteur Docker Desktop repondait 500 / npipe indisponible, et le disque C: etait presque plein (`docker_data.vhdx` 95 Go). Les tests 4 et 6 ont donc ete joues en arretant uvicorn, puis en relancant l'API sans ORIGINES_WEB. Le contrat et les applications n'ont pas change.

Commandes a rejouer quand Docker repond :
```
docker build -t fraude-api:tp11 api
docker run -d --name fraude-tp11 -p 8000:8000 --env-file api/.env fraude-api:tp11
```

## Autres captures
- Flask v1 Benali : captures/flask-v1-benali.png
- Flask v1 -5 : captures/flask-v1-montant-negatif.png
- Flask v2 Benali : captures/flask-v2-benali.png
- Flask v2 -5 : captures/flask-v2-montant-negatif.png
- Django Benali : captures/django-benali.png
- Ecran mobile saisie / chargement / resultat / erreur : captures/mobile-saisie.png, captures/mobile-chargement.png, captures/mobile-benali.png, captures/mobile-montant-negatif.png
