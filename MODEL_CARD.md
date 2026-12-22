# Fiche modele - detection-fraude (foret du TP 3)

## Usage prevu
Signaler une transaction pour verification humaine. Le client recoit une raison et un contrefactuel.

## Usages exclus
Blocage definitif sans revue humaine. Octroi de credit.

## Donnees
transactions.csv, 5 000 lignes, 11,4 % de fraudes, version DVC du TP 4.

## Performances (test, 1 250 transactions)
F1 0.8636 - precision 0.8769 - rappel 0.8507.

## Explicabilite
SHAP (TreeExplainer) par decision ; graphiques globaux journalises dans MLflow.
Variables les plus influentes : montant, puis anciennete, nuit, freq_24h.

## Equite (groupe A/B fictif du TP)
Fausses alertes : A 1,08 % ; B 2,13 %. Variable proxy identifiee : anciennete.

## Alternatives interpretables mesurees
Logistique + log(montant) : F1 0.8593. EBM : F1 0.8538.

## Limites connues
- Donnees synthetiques : performances non directement generalisables a des transactions reelles.
- Risque de faux positifs : un paiement legitime peut etre signale.
- Difference des taux de fausses alertes entre les groupes fictifs A et B.
- Les explications locales peuvent varier selon la methode et le voisinage utilise.
- Les performances et les explications doivent etre controlees apres chaque reentrainement.
- Toute decision ayant un impact important sur le client doit faire l'objet d'une revue humaine.

## Revue
Auteurs : equipe TP8 - revue prevue dans 6 mois.
