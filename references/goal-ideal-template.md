# Goal Granularizer — Modèle GOAL IDÉAL

Ce document fournit le modèle détaillé pour le GOAL IDÉAL produit par le skill goal-granularizer.

## Structure du GOAL IDÉAL

```
GOAL IDÉAL — [titre]

Résultat final attendu
[Description précise du résultat observable et vérifiable.]

Contexte vérifié et références utiles
- [Document ou état existant pertinent]
- [Historique ou décision antérieure ]
- [Contrainte technique ou environnementale vérifiée]

Périmètre et exclusions
Ce goal couvre :
- [Ce qui est inclus]

Ce goal ne couvre pas :
- [Ce qui est explicitement exclu]

Critères d'acceptation globaux
- [Critère observable 1]
- [Critère observable 2]
- [Critère observable 3]

Contraintes et invariants d'architecture
- [Contrainte technique]
- [Invariant à préserver]

Jalons et dépendances
1. [Jalon 1] — dépend de : [prérequis]
2. [Jalon 2] — dépend de : [Jalon 1]
3. [Jalon 3] — dépend de : [Jalon 2]

Premières passes exécutables

Passe 1 — [identifiant] : [objectif]
- Prérequis : [état requis]
- Périmètre : [ce que la passe modifie]
- Preuve attendue : [comment vérifier]
- Condition de fin : [état atteint]

Passe 2 — [identifiant] : [objectif]
- Prérequis : [Passe 1 terminée]
- ...

Boucle de travail et vérification
À chaque passe :
1. Relire l'état actuel et vérifier les prérequis.
2. Choisir la prochaine action.
3. Réaliser l'action dans le périmètre.
4. Vérifier avec des contrôles proportionnés.
5. Consigner le résultat, les limites et la prochaine action.
6. Continuer dans le périmètre autorisé.

Mémoire de progression et reprise
État à maintenir :
- objectif accepté
- jalon et passe en cours
- résultats validés et preuves
- décisions structurantes
- blocages et tentatives
- prochaine action précise

Conditions de fin, stagnation et intervention humaine
- Condition de fin : [quand le goal est terminé]
- Signaux de stagnation : [quand changer de méthode]
- Intervention humaine requise si : [blocage externe, décision substantielle]

Limites d'effort explicitement demandées
- [Plafond de passes ou de tokens si demandé par l'utilisateur]
- [Ce qui reste hors périmètre même en cas d'échec]
```

## Usage

Ce modèle est rempli par le skill goal-granularizer lors de la production du GOAL IDÉAL. Les champs entre crochets sont adaptés au projet spécifique. Aucun champ essentiel ne doit rester vide au moment de l'activation.
