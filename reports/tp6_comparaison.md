# TP6 - Comparaison des modeles AutoML

| Critere | Manuel TP3 | H2O AutoML | FLAML |
|---|---|---|---|
| F1 test | 0.8669 | 0.8623 | 0.8359 |
| Modele | Foret aleatoire 300 arbres | Stacked Ensemble | LightGBM |
| Latence mediane | Non mesuree | 406.9 ms | 13.9 ms |
| Latence p95 | Non mesuree | 704.7 ms | 27.2 ms |
| Taille | 7.8 Mo (reference TP) | 5.109 Mo | 0.044 Mo |
| Dependances | Python | Python + Java + H2O | Python |
| Explicabilite | Moyenne | Faible | Moyenne |
| Independant de H2O | Oui | Non | Oui |

## Analyse

H2O AutoML obtient un F1 de 0.8623, superieur a celui de FLAML (0.8359).

Le modele H2O est un Stacked Ensemble qui combine plusieurs modeles.
Il est plus complexe et necessite un serveur H2O en production.

FLAML utilise LightGBM. Sa latence mediane est environ 29 fois plus faible que celle de H2O.

Pendant le test de panne, H2O a retourne une erreur HTTP 400 apres redemarrage du serveur Java.
Le modele etait absent de la memoire H2O.
Le service a fonctionne de nouveau apres redemarrage du point de terminaison MLflow.

FLAML a continue a fonctionner normalement.

## Conclusion

Pour un paiement en temps reel, FLAML est un bon choix grace a sa faible latence
et a son independance vis-a-vis du serveur H2O.

Le choix definitif depend aussi de la precision, du rappel, du cout des erreurs,
de la maintenance et de la fiabilite du service.

