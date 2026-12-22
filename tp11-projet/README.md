# TP11 - Applications web et mobile pour la detection de fraude

## Objectif
Developper plusieurs interfaces pour exploiter un modele de machine learning de detection de fraude bancaire.

## Technologies
- FastAPI : API REST securisee et validation Pydantic
- Flask : site web chargeant directement le modele
- Django : site web connecte a l'API avec historique SQLite
- React Native / Expo : interface mobile et web
- Docker : execution de l'API dans un conteneur

## Structure
api/ : API FastAPI, modele et Dockerfile
web_flask/ : application Flask
web_django/ : application Django
app_mobile/ : application React Native
app_fraude/ : projet Flutter prepare (parcours non choisi)

## Demarrage

Activer l'environnement Python depuis tp-mlops :
  .venv\Scripts\Activate.ps1

API avec Docker, depuis tp11-projet :
  docker build -t fraude-api:tp11 api
  docker run -d --name fraude-tp11 -p 127.0.0.1:8000:8000 --env-file api/.env fraude-api:tp11

Flask, depuis tp11-projet :
  python -m flask --app web_flask/app run --port 5000

Django, depuis tp11-projet/web_django :
  python manage.py migrate
  python manage.py runserver 8080

React Native, depuis tp11-projet/app_mobile :
  npx expo start --web --port 8081

## API
POST http://127.0.0.1:8000/v1/predict

Entete :
  X-API-Key

Entree :
  montant, anciennete, freq_24h, nuit

Sortie :
  fraude, probabilite, version_modele, id_requete

Exemple Mme Benali :
  montant=1800, anciennete=30, freq_24h=4, nuit=1
  probabilite=0.6738 avec notre modele

## Securite
- Cle API lue depuis .env
- Controle des origines CORS
- Validation des valeurs
- Limitation des requetes
- Gestion des erreurs
- Conteneur Docker execute sans utilisateur root

Le fichier api/.env ne doit jamais etre commite.
La cle integree dans React Native est uniquement une cle de demonstration.

## Ports
8000 : API
5000 : Flask
8080 : Django
8081 : React Native Expo web
8998 : serveur muet pour les tests
