# TP10 - Bilan

## 1. Objectif
Construire, tester, deployer et securiser une API REST de detection
de fraude bancaire avec FastAPI, HTTPS, Docker et une cle API.

## 2. Performance

| Mesure | Debit | Mediane | P95 |
|---|---|---|---|
| Modele charge une seule fois | 12 req/s | 83.3 ms | 119.2 ms |
| Modele recharge a chaque appel | 8 req/s | 105.6 ms | 241.4 ms |
| Deux workers, 20 clients | 29 req/s | 669.4 ms | 1200.8 ms |

Les mesures utilisent 127.0.0.1 pour eviter les lenteurs de localhost.

## 3. Securite

| Pratique | Version vulnerable | Version securisee |
|---|---|---|
| HTTPS | HTTP non chiffre | HTTPS avec certificat |
| Cle API | Cle faible admin | Cle aleatoire dans .env |
| Secrets Docker | Cle visible dans l'image | Cle fournie a l'execution |
| Validation | Donnees invalides acceptees ou erreur 500 | Six entrees refusees avec HTTP 422 |
| Limite de debit | 100 requetes acceptees | 60 HTTP 200, 40 HTTP 429 |
| Erreurs | Erreurs 500 sur donnees invalides | Validation HTTP 422 |
| Privileges Docker | Utilisateur root | Utilisateur app, ecriture refusee |
| Journalisation | Cle et transaction affichees | Identifiant et duree journalises |

## 4. Resultat de la prediction

Transaction de Mme Benali :
- Montant : 1800 MAD
- Anciennete : 30 mois
- Frequence sur 24h : 4
- Nuit : 1

Probabilite obtenue avec notre modele : 0.6738
Verdict : fraude probable.

## 5. Conclusion

L'API securisee applique l'authentification, la validation des
donnees, une limitation du debit et le principe du moindre privilege.
Le modele est charge une seule fois au demarrage pour ameliorer
les performances. Les tests de securite montrent que la version
vulnerable accepte des entrees incorrectes et expose des informations.
