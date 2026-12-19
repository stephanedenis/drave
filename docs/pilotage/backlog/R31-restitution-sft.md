# R31 — Restitution : SFT de lecture (réponse, résumé, extraction)

> **Statut** : partiel · **Priorité** : P1 · **Programme** : R · **Dépend de** : R01, R03, R21 · **Plafonné par** : N4
> **Ligne de roadmap** : R3.1 · **Fiches** : [`rapport-r31-jeux.md`](../../../reports/rapport-r31-jeux.md) (étape 1) · [`rapport-r31-jeux-bornes.md`](../../../reports/rapport-r31-jeux-bornes.md) (variante bornée ≤900 jetons) · [`rapport-r31-baseline.md`](../../../reports/rapport-r31-baseline.md) (baseline classique 24/24, plafond de surface) · [`rapport-r31-jeux-difficiles.md`](../../../reports/rapport-r31-jeux-difficiles.md) (variante difficile, baseline 6/24) · [`rapport-r31-jeux-courts.md`](../../../reports/rapport-r31-jeux-courts.md) (jeux courts ≤1 024 o, baseline 6/24, 18/12) · [`rapport-r31-sft.md`](../../../reports/rapport-r31-sft.md) (SFT difficile 1/24, contrôles 5/72) · [`rapport-r31-sft-court.md`](../../../reports/rapport-r31-sft-court.md) (SFT court s1 8/24, 62/72 ; s2 8/24, 70/72, négatif partiel) · [`rapport-r31-sft-court-seed2.md`](../../../reports/rapport-r31-sft-court-seed2.md) ; résultat modèle attendu : rapport-r31-restitution-sft.md
> **Résumé** : Apprendre au modèle à répondre, résumer et extraire depuis ce qu'il a lu, sur des jeux tenus à l'écart.
> **Glossaire** : [SFT](../../theorie/glossaire/entrees/sft.md) · [tenu à l’écart](../../theorie/glossaire/entrees/tenu-a-l-ecart.md) · [span](../../theorie/glossaire/entrees/span.md).

## Le besoin

La PPL ne prouve pas la lecture. Le SFT actuel mémorise (24/24 vus, 0/4 tenus). Il faut une tâche de restitution avec un partage par document, pas par exemple.

**Périmètre arrêté le 2026-10-29** : la **lecture multi-sections** (gist et régions, citations, refus). La consigne courte sans document reste à **N4** ; les deux partagent le protocole de partage par document, écrit une fois.

## Le contrat

| élément | contenu |
|---|---|
| **entrée** | un document lu (gist et régions) et une instruction (répondre, résumer, extraire, refuser) |
| **sortie** | une réponse courte, avec citation et refus explicite si l'information manque |
| **coût** | coût de génération borné ; pas de document entier en entrée |
| **trace** | la réponse, la citation et le refus sont tracés |

## Ce qui est mesuré

- exactitude tenue à l'écart (documents non vus)
- format et refus (pas d'invention)
- exactitude de citation

## Portes

1. ≥ 80 % des instructions tenues à l'écart
2. le contrôle 24/24 vus ne compte pas
3. le refus est explicite quand l'information manque

## Contrôles négatifs

- vus/non vus ; closed-book ; réponses mélangées
- instruction impossible (le modèle doit refuser)

## Ce qui pourrait le rendre faux

- les documents de test sont dans l'entraînement
- le modèle apprend le format, pas la lecture
- petit N de documents tenus à l'écart

## Étapes

1. construire les jeux (réponse, résumé, extraction, refus) avec partage par document
2. entraîner le SFT sur le natif ou un adaptateur
3. évaluer tenu à l'écart ; écrire la fiche

## Documents à écrire

- `restitution-sft.md` (jeux, partage, métriques, porte, dans `docs/implantation/`)
- mettre à jour R3.1

## Voir aussi

- [Programme R](../roadmap-r-lecteur.md#r3--la-restitution)
- [Analyse, § 5.5](../../theorie/lecture-rapide.md#55-la-restitution-et-le-banc-l5l6)
