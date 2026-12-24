# TP 9 - Bilan rapide

## Partie A (Docker)
- sklearn entrainement: 1.9.1
- Image: fraude-api:1.0
- Predicition Docker Mme Benali: probabilite 0.8899
- Etape 9 durees reconstruction apres modif code:
  - Bon ordre (cache pip): ~6.2 s (CACHED requirements + pip)
  - Mauvais ordre (COPY . puis pip): reinstallation complete (tres longue ici a cause du reseau/SSL)
- Etape 10: save/load, meme IMAGE ID conserve

## Partie B (Kubernetes / kind)
- Cluster: kind tp-mlops
- Deployment 2 pods + Service fraude-api
- Prediction K8s Mme Benali: probabilite 0.8899
- Repartition client: requetes sur 2 pods, erreurs: 0
- Scale 4 puis auto-reparation apres delete pod: nouveau pod recree
- Rollout 2.0: coexistence v1.0/v2.0 puis bascule, erreurs: 0
- Rollout 2.1 cassee (modele.pkl): CrashLoopBackOff, pods 2.0 continuent; rollout undo OK

## Contournements machine locale
- pip SSL dans Docker: --trusted-host pypi.org / files.pythonhosted.org
- kubectl TLS kind: insecure-skip-tls-verify sur cluster kind-tp-mlops
- kind.exe place dans %USERPROFILE%\bin
- Port 8000: openshorts-backend stoppe temporairement

## A garder pour TP 10 / TP 12
- Image docker fraude-api:1.0
- Dossier fraude-api/ (api, Dockerfile, requirements, k8s, .dockerignore)
