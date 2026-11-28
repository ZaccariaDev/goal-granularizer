---
name: goal-granularizer
description: Décompose en passes et prépare un GOAL IDÉAL à valider.
version: 0.1.0
author: TheGameBoy95, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [goals, planning, decomposition, autonomy, français]
    related_skills: [codex]
---

# Goal Granularizer

Transforme une idée, un projet existant ou une demande d'amélioration en travail progressif structuré, produit un prompt « GOAL IDÉAL » prêt à exécuter, et n'active le goal que après confirmation explicite de l'utilisateur.

## When to Use

- « Granularise ce projet. »
- « Prépare un goal pour améliorer ce système par petites passes. »
- « Organise ce gros projet pour avancer en autonomie. »
- Toute demande de décomposition d'un travail en passes vérifiables.

**Ne pas utiliser pour** : exécuter directement un goal existant (utiliser l'exécuteur directement), ou quand l'utilisateur a déjà activé un goal et attend que le travail continue.

## Prerequisites

Aucun outil externe requis. Le skill s'appuie sur les outils Hermes standards (`read_file`, `search_files`, `web_search`, `terminal`).

## Procedure

### Étape 1 — Comprendre le résultat attendu

Examiner les instructions applicables, les documents existants, l'état du projet et les historiques pertinents accessibles (`read_file`, `search_files`, session history).

Distinguer les faits vérifiés, les déclarations historiques et les hypothèses. Réutiliser le pilotage existant ; éviter de créer une seconde source de vérité.

Définir :
- le résultat utile attendu ;
- le périmètre et les exclusions ;
- les contraintes et dépendances ;
- les critères observables de réussite ;
- les incertitudes qui peuvent changer l'approche.

**Ne poser des questions que si la réponse change matériellement le résultat ou son exécution.** Pour le reste, présenter des hypothèses raisonnables et les identifier comme telles.

### Étape 2 — Décomposer progressivement

Organiser le travail en trois niveaux :

1. **Objectif global** — le résultat final, une phrase.
2. **Jalons utilisables** — jalons intermédiaires observables, chacun débloquant des passes.
3. **Passes précises** — chaque passe poursuit un seul résultat cohérent et vérifiable.

Pour chaque passe détaillée, indiquer :
- son identifiant et son objectif ;
- ses prérequis ;
- son périmètre ;
- la preuve attendue et la méthode de vérification ;
- sa condition de fin.

**Règle de granularité** : la bonne unité est une petite capacité vérifiable, dont la taille dépend du problème. « Le joueur peut prendre et reposer un carton » est une bonne passe ; « modifier trois fichiers » décrit seulement une activité.

**Détail limiter** : ne détailler que les prochaines passes utiles. Garder les étapes lointaines au niveau des jalons et les affiner à mesure que les résultats arrivent. Détailler 500 passes dès le départ est fragile.

**Si l'utilisateur évoque 500 passes** : ne pas fabriquer 500 tâches artificielles. Clarifier leur rôle de plafond d'effort éventuel. Ne jamais confondre nombre de passes, budget de tokens et critère de réussite.

**Premier parcours fonctionnel** : prévoir un premier chemin de bout en bout tôt. Traiter les incertitudes structurantes avant d'accumuler du code qui en dépend.

### Étape 3 — Produire le GOAL IDÉAL

Rédiger un prompt autonome, concret et prêt à transmettre à l'exécuteur. Structure :

```
GOAL IDÉAL — [titre]

Résultat final attendu
Contexte vérifié et références utiles
Périmètre et exclusions
Critères d'acceptation globaux
Contraintes et invariants d'architecture
Jalons et dépendances
Premières passes exécutables
Boucle de travail et vérification
Mémoire de progression et reprise
Conditions de fin, stagnation et intervention humaine
Limites d'effort explicitement demandées
```

**Règle** : aucun champ indispensable ne doit rester implicitement indéfini au moment de l'activation. Conserver l'objectif et ses critères essentiels dans le texte du goal. Les détails peuvent être référencés dans des fichiers identifiés.

### Étape 4 — Définir une boucle qui produit des progrès prouvés

À chaque passe, l'exécuteur suit :

1. Relire l'état actuel et vérifier les prérequis pertinents.
2. Choisir la prochaine action qui rapproche du résultat.
3. Réaliser cette action dans son périmètre.
4. Vérifier le comportement obtenu avec des contrôles proportionnés.
5. Consigner le résultat observé, les limites et la prochaine action.
6. Continuer automatiquement dans le périmètre autorisé.

**Adaptation des contrôles** : ajuster la rigueur à la nature du changement. Ne pas ajouter de tests artificiels pour une retouche triviale. Pour une fonctionnalité, vérifier son comportement réel ; pour une intégration, vérifier le parcours intégré.

**Contrôle à chaque jalon** : après un jalon et après un changement transversal, vérifier la cohérence de l'ensemble et les régressions pertinentes.

**Règle de preuve** : ne jamais déclarer une capacité opérationnelle sur la seule base de :
- sa présence dans le code ;
- un test simulé ou isolé ;
- un compte rendu antérieur.

Indiquer toujours ce qui est : implémenté, testé localement, testé en intégration, ou encore non vérifié.

**Intégrité des critères** : ne pas affaiblir les critères d'acceptation pour obtenir un succès. Toute modification substantielle de l'objectif doit être présentée à l'utilisateur.

### Étape 5 — Assurer la reprise sans bureaucratie

Maintenir un état durable et compact dans les documents de pilotage déjà présents :
- objectif accepté ;
- jalon et passe en cours ;
- résultats validés et preuves ;
- décisions structurantes ;
- blocages et tentatives effectuées ;
- prochaine action précise.

**Après interruption ou compactage** : confronter le journal à l'état réel avant de poursuivre. Ne pas recommencer les travaux déjà vérifiés sans raison.

**Face à des échecs répétés sans nouvelle information** : changer d'hypothèse ou de méthode. Si une dépendance extérieure empêche la suite, conserver un relais concret et appliquer les règles de blocage de l'exécuteur. Ne pas répéter indéfiniment la même tentative.

### Étape 6 — Activer seulement après confirmation

Présenter le GOAL IDÉAL produit et demander :

> « Veux-tu que j'active ce goal et que je commence son exécution ? »

**La confirmation doit porter sur la version présentée.** Si elle a déjà été donnée clairement, ne pas la redemander.

**Pour Codex** :
- consulter le goal existant avec `get_goal` ;
- s'il correspond déjà au goal accepté, poursuivre sans doublon ;
- sinon, utiliser `create_goal` après confirmation et seulement si l'état existant le permet ;
- ne jamais marquer artificiellement un ancien goal terminé pour le remplacer ;
- ne fournir `token_budget` que si l'utilisateur a explicitement demandé un budget de tokens ;
- respecter le contrat des outils pour les statuts de fin et de blocage.

**Pour Hermes ou un autre exécuteur** : vérifier l'interface réellement disponible avant toute activation. Ne pas inventer de commande, de connexion ou de mécanisme de relance.

**Sans interface utilisable** : remettre le prompt GOAL IDÉAL prêt à transmettre et signaler honnêtement que le goal n'a pas été activé.

**Interface CLI Hermes (dans ce dépôt)** : le goal se crée et s'active en une seule commande — `hermes goal <texte>` — avec un budget de 500 tours par défaut (clé `goals.max_turns` dans `config.yaml` pour modifier). La commande lance toute la boucle dès la création : l'exécuteur veille la boucle, juge après chaque tour et continue jusqu'à ce que le goal soit terminé, mis en pause ou épuisé le budget.

Pour ne **que définir le goal** sans lancer la boucle (par exemple pour le préparer puis activer après confirmation) : `hermes goal <texte> --no-kickoff`.
Pour **inspecter** un goal existant : `hermes goal status` et `hermes goal show`.

**Depuis une gateway** : cibler explicitement la session réelle avec `--session "$HERMES_SESSION_ID"` ; sans cela la CLI peut sélectionner une autre session et afficher un goal sans rapport avec le fil courant. Relire le statut de cette session après modification. Ne pas lancer `hermes goal resume` en sous-processus tout en travaillant soi-même sur les mêmes fichiers : deux exécuteurs peuvent écraser leurs corrections. Choisir un seul propriétaire des écritures ; si le sous-processus a été lancé par erreur, arrêter uniquement ce processus identifié et confronter les fichiers aux tests avant reprise.

**Le kickoff initial est aussi un exécuteur concurrent** : `hermes goal <texte>` peut créer une session CLI indépendante dont `parent_session_id` est vide. Ne pas reprendre soi-même l'exécution ni déléguer des écritures depuis la gateway pendant que cette boucle tourne. Pour rester propriétaire du travail depuis la gateway, définir avec `--no-kickoff` puis exécuter les passes ici ; pour déléguer à la CLI, laisser cette CLI seule écrire jusqu'à son arrêt vérifié. Un simple goal partagé ne synchronise pas deux agents.

**Un budget de tokens exige un suivi de tous les exécuteurs** : repérer les nouvelles sessions CLI du kickoff et leurs descendants, pas seulement les enfants de la gateway. Le budget de tours n'impose aucun plafond de tokens. Si aucun garde-fou total fiable n'est disponible, ne pas lancer une boucle longue non supervisée en présentant le plafond demandé comme maîtrisé ; utiliser des passes courtes avec vérification et marge d'arrêt. Distinguer les champs de télémétrie, cache, consommation fournisseur et coût facturé. Après un dépassement observé, arrêter l'exécution et le signaler sans prétendre qu'il reste du budget.
Pour **contrôler** un goal actif : `hermes goal pause`, `hermes goal resume`, `hermes goal clear`.
Pour **attendre** qu'un process se termine : `hermes goal wait <pid>`.

**L'activation n'autorise pas implicitement** : les publications, messages externes, dépenses ou autres actions hors du périmètre accepté.

## Vérification du skill

Valider sur trois situations :

1. **Petite amélioration** — seulement quelques passes, pas de jalons complexes.
2. **Gros projet** — étapes lointaines incertaines, décomposition en jalons avec passes détaillées seulement pour le prochain jalon.
3. **Projet avec tests locaux réussis mais intégration non vérifiée** — la décomposition doit identifier explicitement ce qui manque (intégration, documentation, déploiement).

Vérifier également :
- une simple demande de préparation ne active aucun goal ;
- un goal existant n'est jamais écrasé sans confirmation explicite ;
- les incertitudes sont clairement identifiées, pas masquées par des détails fictifs.

## Exemple d'invocation

```
Utilisateur : Granularise ce projet.
Agent : [examine le projet, décompose, produit GOAL IDÉAL]
Agent : Voici le GOAL IDÉAL pour [projet]. [présente le goal]
Agent : Veux-tu que j'active ce goal et que je commence son exécution ?
Utilisateur : Oui, active ce goal.
Agent : [active le goal via l'exécuteur]
```

```
Utilisateur : Prépare un goal pour améliorer ce système par petites passes, sans l'activer.
Agent : [produit GOAL IDÉAL]
Agent : Voici le GOAL IDÉAL prêt. Je ne l'ai pas activé — dis-moi quand tu veux que je commence.
```

## Limites

- Ce skill définit le workflow de décomposition et d'activation ; la continuité d'exécution dépend de l'exécuteur (Codex, Hermes, autre).
- Sans exécuteur disponible, livrer uniquement le GOAL IDÉAL prêt à transmettre.
- Le skill ne publie pas, n'envoie pas de messages externes et ne dépasse pas le périmètre accepté.

## Exécution d'un goal suivi : le contrôleur direct (live agent)

Lorsqu'un goal produit par ce skill est activé, son exécuteur boucle seul jusqu'à ce qu'un de ses
critères de fin soit atteint, qu'il soit mis en pause ou qu'il épuise son budget. Si le run se bloque
sur un prédicat que le dispatcher ne peut évaluer (dépendance non satisfaite, méthode inconnue, état
incohérent), il s'arrête. À ce moment-là, le **contrôleur direct** — l'agent qui dialogue avec
l'utilisateur — reprend le fil et continue le travail dans le périmètre du goal. Le workflow est :

1. **Lire l'état réel** : lire le fichier de pilotage du projet (ex. `/root/projet-b/ETAT.md`),
   les fichiers modifiés et les journaux de vérification. Ne pas reprendre des résultats antérieurs
   sans les relire.
2. **Déterminer l'action suivante** : parmi les passes du goal (Premières passes exécutables / Jalons),
   choisir la plus proche du résultat qui reste dans le périmètre accepté et dont les prérequis sont
   vérifiés sur le disque (pas dans l'historique).
3. **Réaliser l'action** dans le périmètre du goal ; ne pas élargir le périmètre sans confirmation.
4. **Vérifier par la preuve réelle** : exécuter la commande qui doit prouver le critère (QEMU TCG,
   log, mesure, output), lire ce que la machine renvoie, et ne consigner que ce qui a été observé.
5. **Consigner** dans ETAT.md : résultat observé, limites, ce qui a changé, prochaine action précise.
   Marquer chaque critère comme implémenté / testé localement / testé en intégration / non vérifié.
6. **Continuer** l'exécution — relancer l'exécuteur du goal si la structure le permet, sinon revenir
   à l'utilisateur avec la prochaine action proposée. Ne pas laisser le goal en pause indéfiniment
   tout en refusant de faire à la place un travail qu'il n'a pas autorisé.

### Règles toujours activées (impliqueront chaque passe du goal)

- **Bon sens racine, pas symptôme** : corriger la cause, jamais le symptôme ; un cache, un retry ou
  un délai qui cache un bug doit être signalé et la cause corrigée, pas la manifestation masquée.
- **Aucune capacité opérationnelle sur la présence du code** : un test isolé, un compte rendu
  antérieur ou une présence de fichiers ne suffisent pas ; il faut une preuve réelle du comportement.
- **Aucun affaiblissement des critères** : ne jamais affaiblir les critères d'acceptation pour
  obtenir un succès ; toute modification substantielle de l'objectif est présentée à l'utilisateur.
- **Bilan après compactage** : si la session est interrompue ou compressée, confronter le journal à
  l'état réel du dépôt, puis continuer sans refaire le travail déjà vérifié.
- **Changement methodologique après deux échecs** : après deux échecs sans nouvelle information sur
  la cause, changer d'hypothèse ou de méthode ; ne pas répéter indéfiniment la même tentative.
- **Ne jamais conclure** à un état de blocage sans avoir tenté une méthode différente (ou demandé à
  l'utilisateur). Si un message indique un état bloqué (réseau, dépôt, décision), arrêter et
  demander ; ne pas inventer de relais.

### Liens de pilotage

- Fichier de pilotage : `/root/projet-b/ETAT.md` (objectif accepté, jalon et passe en cours,
  résultats validés et preuves, décisions structurantes, blocages et tentatives, prochaine action).
- Modèle de structure : `references/goal-ideal-template.md` (décompose le GOAL IDÉAL en champs
  observables et vérifiables).

## Règles de style et de contenu pour ce projet

- **Répondre en français uniquement** (langue du projet et de l'utilisateur).
- **Vulgarisation « homme des cavernes » quand demandé** : image concrète, zéro jargon inutile.
- **Vérifier ex situ**, ne pas simplement croire un fait : clique sur les liens, teste, mesure.
- **Toujours expliciter les intégrations manquantes** dans les rapports (qu'est-ce qui est fait,
  testé localement, testé en intégration, et ce qui manque).
- **État du pilotage** : chaque critère marqué `implémenté / testé localement / testé en intégration
  / non vérifié`; les limites et la prochaine action précise sont consignées à chaque tour.
