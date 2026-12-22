# MLOps — Travaux Pratiques TP01 à TP11

### Machine Learning Operations | Année universitaire 2026–2027

Ce dépôt regroupe les travaux pratiques réalisés dans le cadre de ma formation en intelligence artificielle.

L'objectif est de découvrir et de mettre en œuvre les différentes étapes du cycle de vie d'un modèle de Machine Learning : préparation des données, entraînement, suivi des expériences, automatisation, explicabilité, sécurisation et intégration dans des applications web et mobiles.

---

## Technologies et outils

| Domaine | Technologies |
|---|---|
| Langage principal | Python |
| Machine Learning | Scikit-learn, Pandas |
| Suivi des expériences | MLflow |
| Versionnement des données | DVC |
| Automatisation des pipelines | Prefect |
| AutoML | FLAML, H2O AutoML |
| Explicabilité | SHAP, LIME, PDP, EBM |
| Workflows visuels | Orange Data Mining |
| API REST | FastAPI |
| Applications web | Flask, Django |
| Application mobile | React Native, Expo |
| Conteneurisation | Docker |
| Versionnement du code | Git, GitHub |

---

## Travaux pratiques

Les TP utilisent un projet Machine Learning commun dont les composants évoluent progressivement.

| TP | Thématique principale |
|---|---|
| TP01 | Introduction au projet ML et premières expérimentations |
| TP02–TP04 | Préparation, entraînement, suivi et automatisation du pipeline ML |
| TP05 | Expérimentation et workflows visuels avec Orange |
| TP06 | Comparaison et évaluation des modèles |
| TP07 | AutoML avec FLAML et H2O |
| TP08–TP09 | Explicabilité des prédictions et orchestration |
| TP10 | API de prédiction sécurisée avec FastAPI |
| TP11 | Applications web et mobile connectées au modèle |

Les premiers TP partagent plusieurs fichiers dans `src/` et à la racine du dépôt.

---

## Structure du projet

```text
MLOps-TP01-TP11/
|
|-- src/                 # Préparation, entraînement, AutoML et XAI
|-- workflows/           # Workflows Orange (.ows)
|-- reports/             # Rapports d'évaluation et métriques
|
|-- tp10-api/            # API FastAPI et sécurité
|   |-- api/
|   |-- attaques/
|   |-- tests/
|   |-- Dockerfile
|
|-- tp11-projet/         # Applications utilisant le modèle ML
|   |-- api/             # API de prédiction
|   |-- web_flask/       # Application web Flask
|   |-- web_django/      # Application web Django
|   |-- app_mobile/      # React Native / Expo
|
|-- dvc.yaml             # Définition du pipeline DVC
|-- params.yaml          # Paramètres du projet
|-- MLproject            # Configuration MLflow Projects
|-- flow_mlops.py        # Orchestration
|-- pipeline.py          # Pipeline principal
|-- requirements.txt     # Dépendances Python
|-- MODEL_CARD.md        # Documentation du modèle
|-- README.md
```

---

## Auteur

**Ikram Oubalkas**

Élève ingénieure en Intelligence Artificielle et Structures de Données.

Année universitaire : 2026–2027.

GitHub : https://github.com/IkramOubalkas

---

## Remarque

Ce dépôt contient les codes sources des TP01 à TP11.

Les datasets volumineux, modèles entraînés, environnements virtuels et fichiers sensibles sont exclus.
