# Compte rendu — TP 11

Projet : `tp-cours/tp1/tp-mlops/tp11-projet`
Parcours mobile : React Native / Expo (Flutter n'etait pas installe)
Outils : FastAPI, Flask, Django, Expo, uvicorn. Docker Desktop n'a pas repondu pendant la construction de `fraude-api:tp11`.

## Ce qui a ete execute

1. API du TP 10 reprise avec CORS lu dans `ORIGINES_WEB`. 8081 et 8082 autorisees, 9999 refusee. Mme Benali : 0.8899.
2. Site Flask v1 : le modele local predit -5 comme une transaction normale (0.0011).
3. Site Flask v2 : memes bornes que l'API, -5 refuse.
4. Site Django : appel API, CSRF, historique SQLite, admin. -5 refuse par le formulaire.
5. Application Expo a quatre etats, couche service testee dans les cinq situations.
6. Plan de tests 1 a 7 joue dans le navigateur. Test 8 (mode avion) non joue, pas de telephone.
7. Trace : application `ae3b9392`, Django `fdde5c15`, memes identifiants dans le journal de l'API.

## Questions

1. **Montant -5 avec Flask v1.** Le modele n'a pas de regle metier : il recoit un vecteur numerique et calcule une probabilite, meme si le montant est absurde. On verifie maintenant les bornes dans Flask v2 (`BORNES`), dans le formulaire Django (`min_value` / `max_value`) et dans le schema Pydantic de l'API (`Field`).

2. **Nouvelle version du modele.** Flask embarque `model.pkl` : il faut recopier le fichier et redemarrer le site. Django appelle l'API : on remplace le modele derriere l'API, les sites et l'application mobile restent inchanges tant que le contrat ne bouge pas.

3. **Fichiers Django.** `models.py` decrit la table `Verification`. `forms.py` valide la saisie. `views.py` appelle l'API et enregistre le resultat. `urls.py` relie `/` et `/admin/`. `admin.py` affiche l'historique. La base garde le dossier saisi (montant, anciennete, frequence, nuit) avec la probabilite : c'est l'historique metier du site. Le journal de l'API ne garde que `id_requete`, la version, la probabilite et la duree, sans donnee personnelle.

4. **CORS.** Le navigateur applique la politique d'origine : la page 8081 appelle un autre port, 8000. Django et le telephone n'executent pas cette politique, l'appel part du serveur ou de l'application native. Une page sur 8090 : ajouter `http://localhost:8090` dans `ORIGINES_WEB`, puis redemarrer l'API.

5. **localhost dans l'emulateur Android.** C'est l'emulateur lui-meme, pas le PC. `10.0.2.2` designe le PC depuis l'emulateur, mais dans Chrome du poste cette adresse n'existe pas. En Flutter, `kIsWeb` choisit `localhost` dans le navigateur et `10.0.2.2` sur Android. Pour un vrai telephone : `http://192.168.1.13:8000`.

6. **Couche service avant l'ecran.** On verifie les cinq messages sans dependre de l'interface. Sans delai d'attente, le cas 5 (API muette) laisserait le bouton bloque indefiniment.

7. **Quatre etats.** Saisie, chargement, resultat, erreur. Le bouton est desactive pendant l'appel pour eviter les doubles envois et montrer que la demande est en cours.

8. **uvicorn vers conteneur.** Le contrat HTTP (URL, en-tete `X-API-Key`, JSON, codes) reste identique. Les applications ne connaissent que l'adresse et la cle, pas la facon dont l'API est lancee.

9. **Cle mobile.** Elle reste secrete seulement cote serveur Django, lue dans `.env`. Dans l'application mobile elle est lisible par quiconque installe l'app : ce n'est pas un secret. Pour le grand public : authentification utilisateur, jeton a duree courte, HTTPS, et la cle d'API gardee uniquement sur un serveur intermediaire.

10. **HTTP en clair sur Android.** Avant publication : HTTPS sur l'API (certificat valide), et l'application n'autorise plus le trafic en clair. En TP, le manifeste Android devrait autoriser le HTTP local, ce qui n'est pas acceptable en production.
