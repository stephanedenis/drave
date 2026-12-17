# Rapport — C3c : corpus/gold interlingua enrichi

**Ligne** : C3c · **Module** : `tools/interactions/corpus_interlingua.py` · **Mesure** :
`reports/interlingua-corpus.json` · **Tests** : `tools/tests/interactions/test_corpus_interlingua.py`

## Dispositif

Corpus **synthétiques construits par le code**, sans réseau ni dépendance :

1. **Sémantique** — 60 documents neutres à 3 classes lexicales (20 chacune), rendus dans
   les **6 formats** (`formats.rendre` : console-texte, html, json-rsn, markdown, xml, csv),
   variantes **bruitées** de façon contrôlée (casse, espaces doubles, ponctuation, seed),
   labels `{type: document, classe}`, **5 folds disjoints par document** (attribution seedée,
   équilibrée par classe), **3 seeds** (0, 1, 2) → 1080 surfaces.
   Sonde : Naïve Bayes déterministe (`sondes.sonde`) sur features du texte de surface, découpage
   par document (train/test jamais le même doc).
2. **Actions** — 12 actions canoniques (`actions._actions_mesure`) × 3 surfaces
   (`actions._surfaces` : commande-console, requete-http, evenement-ui) = 36 exemples
   `{capacite, action, surface, format, params, neutre}`, **split déterministe par action
   8/2/2** (24/6/6 exemples), gold minimal `{capacite, params}`.
3. **Actions stratifiées** — `exemples_actions_stratifies()` : depuis les 36 exemples,
   **train/dev/test disjoints stratifiés par action** (rotation des 3 formats par action),
   **les 12 actions dans chaque split** (28/28/28 = 84 exemples), variantes
   `base` (36) / `surface` (36 : casse, espaces, ordre JSON) / `params` (12 : texte/mode des
   traductions), labels `{action, capacite, params}`, fuite et doublons contrôlés.
4. **Ambiguïté/bruit contrôlé** — `corpus_semantique_bruite()` : 60 documents × 6 formats ×
   3 seeds = **1080 variantes** supplémentaires avec synonymes de libellé **dans la même
   classe** (rotation du vocabulaire, « Document » → fiche/note/page) + casse/espaces/
   ponctuation, **gold conservé**. `corpus_actions_bruitees()` : **72 variantes**
   (36 synonymes de verbe du registre + 36 variantes de surface), gold `action/capacite/params`
   conservé.
5. **Traces** — `traces_interaction(n=60)` : 60 traces déterministes via
   `interaction.Session` sur 5 familles équilibrées (12 chacune : exécution, confirmation,
   clarification, refus, annulation), **96 événements**, couvrant les **6 actes**
   (demande, clarification, confirmation, exécution, refus, annulation), rejeu par
   `interaction.rejouer` (identique) et rejeu altéré (différent).

## Chiffres

| Mesure | Valeur |
|---|---|
| Documents sémantiques | 60 × 6 formats × 3 seeds = 1080 surfaces |
| Classe (exactitude) | moyenne 1.0, min 1.0 |
| Fuite train/test | **0** (tous folds, tous seeds) |
| Étiquettes permutées | moyenne 0.0 — chute 1.0 |
| Corpus permuté | moyenne 0.1926 — chute 0.8074 |
| Unigramme neutre (`document`) | moyenne 0.3333 — chute 0.6667 |
| Actions / surfaces | 12 actions, 36 exemples, splits 8/2/2 actions (24/6/6) |
| Contrôles négatifs actions | 9/9 (action inconnue, params manquant/inconnu/enum/type, format inconnu, JSON illisible, cible invalide, surface altérée) |
| Actions stratifiées | 84 exemples (28/28/28), 12 actions dans chaque split, 3 formats × 28, variantes base 36 / surface 36 / params 12 |
| Fuite stratifiée | **0** (clés surface+format, ids, doublons) |
| Sonde capacité (stratifié) | exactitude 1.0 ; étiquettes permutées 0.0 — chute 1.0 |
| Négatifs stratifiés | 11/11 (9 actions + action inconnue variante + paramètres invalides variante) |
| Bruit sémantique | 1080 variantes, gold conservé 100 %, distinctes 100 %, exactitude 1.0 (min 1.0) |
| Contrôles bruit sémantique | permutées 0.0 (chute 1.0), neutre 0.3333 (chute 0.6667) |
| Bruit actions | 72 variantes (36 synonymes + 36 surface), gold conservé 72/72, négatifs 11/11 |
| Traces | 60 traces (12/famille), 96 événements, 6 actes couverts (demande 60, clarification 12, confirmation 12, exécution 48, refus 12, annulation 12) |
| Rejeu traces | identique 60/60 ; altéré différent 60/60 ; formats 20/20/20 |
| Temps mesure (3 seeds) | ≈ 1.16 s |

## Contrôles négatifs

- Sémantique : étiquettes tournées → 0.0 ; corpus permuté (mélange seedé) → 0.19 ;
  unigramme neutre « document » → 0.33 ; chutes ≥ 0.40 exigées et mesurées.
- Actions : action inconnue, paramètres invalides via `actions.valide_parametres`, surfaces
  corrompues refusées par `actions.interpreter` → 9/9.
- Stratifiées : fuite=0 (intersection clés/ids vide), doublons=0, toutes les actions en
  train/dev/test, labels présents, négatifs 11/11, sonde capacité 1.0 vs étiquettes
  permutées 0.0 (chute 1.0 ≥ 0.40).
- Ambiguïté : gold conservé (100 % sémantique, 72/72 actions), variantes distinctes des bases,
  probe bruitée 1.0 vs permutées 0.0 / neutre 0.3333 ; synonyme inconnu et surface cassée
  refusés (`ACTION_INCONNUE`).
- Traces : rejeu strictement identique ; altération d'un événement (surface, `confirme`,
  `choix`) → résultats différents ; les 6 actes et 5 familles couverts et équilibrés.

## Limites (ce qui pourrait être faux)

- Corpus **synthétique/jouet** : vocabulaire fermé, 3 classes nettement séparables
  (séparabilité parfaite 1.0 → ne dit rien de la difficulté réelle).
- **Pas de T15/B13**, pas de gold humain, pas de corpus externe : le gold actions est
  dérivé mécaniquement de `actions.interpreter`, donc circulaire ; les exemples stratifiés
  et variantes bruitées sont aussi dérivés du registre fermé (synonymes déclarés
  manuellement), ils valident le dispositif, pas une robustesse linguistique réelle.
- Les contrôles négatifs mesurent la sensibilité à des corruptions contrôlées ; le bruit
  seedé est synthétique et les synonymes sémantiques restent dans la même classe.
- Tolérance d'échantillonnage : un fold peut dépasser 0.33 par hasard (max observé 0.5278
  sur corpus permuté, seed 0), seuil `NEG_MAX = 0.60` ; les moyennes restent basses.
- Traces issues uniquement d'actions canoniques du registre (pas de langage libre, pas de
  transport, pas de budget épuisé dans les familles) ; l'acte « demande » est présent dans
  toutes les traces (60/60), l'équilibre porte sur les 5 familles de sortie (12 chacune).
