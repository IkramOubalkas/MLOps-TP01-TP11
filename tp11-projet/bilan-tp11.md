# TP11 - Bilan du projet

## 1. Objectif
Construire plusieurs applications capables d'exploiter un modele de detection de fraude, comparer les architectures Flask et Django, utiliser React Native et conteneuriser l'API avec Docker.

## 2. Contrat API

| Champ | Type | Validation |
|---|---|---|
| montant | float | > 0 et <= 1000000 |
| anciennete | int | 0 a 600 |
| freq_24h | int | 0 a 500 |
| nuit | int | 0 ou 1 |

Reponse : fraude, probabilite, version_modele, id_requete.

Codes HTTP : 200, 401, 422, 429.

## 3. Tests CORS

| Origine | Resultat |
|---|---|
| localhost:8081 | 200 autorisee |
| localhost:8082 | 200 autorisee |
| localhost:9999 | 400 refusee |

## 4. Comparaison Flask et Django

| Critere | Flask | Django |
|---|---|---|
| Architecture | Modele directement dans le site | Appel a FastAPI |
| Verification des champs | Validation manuelle | Formulaire Django |
| Historique | Non implemente | SQLite |
| Administration | Non implemente | Interface admin |
| Gestion du modele | Modele duplique | Modele centralise |

Flask version 1 : un montant negatif donne une prediction.
Flask version 2 : le montant -5 est refuse avec "Valeur invalide : montant".
Django : migrations appliquees et verification du modele en base.

## 5. Prediction Mme Benali

Montant : 1800 MAD
Anciennete : 30 mois
Operations sur 24 heures : 4
Operation de nuit : oui

Prediction du modele utilise : fraude probable.
Probabilite : 0.6738.
Version : 1.0.0.

La valeur 0.8899 du document pedagogique correspond a un autre modele.

## 6. Plan de tests

| Test | Resultat attendu | Statut |
|---|---|---|
| Prediction Benali | 0.6738 et reference | A verifier en version Docker |
| Montant -5 | Donnees saisies invalides | Effectue |
| Mauvaise cle | Application non autorisee | A confirmer |
| Conteneur arrete | Pas de connexion au service | A confirmer |
| API muette | Message de delai depasse | A confirmer |
| Sans CORS | Appel navigateur bloque | A confirmer |
| Django montant -5 | Formulaire refuse | A confirmer |
| Telephone en mode avion | Pas de connexion | Non realise - navigateur utilise |

## 7. Trace de bout en bout

Reference application : A RENSEIGNER
Reference Django : A RENSEIGNER
Ligne Docker correspondante : A RENSEIGNER

## 8. Conclusion

Ce TP montre l'interet de centraliser les predictions dans une API REST. Les applications Django et React Native utilisent le meme contrat, tandis que Flask permet d'etudier le chargement direct du modele. Docker permet de changer le mode d'execution de l'API sans modifier les interfaces clientes.
