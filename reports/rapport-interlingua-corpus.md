# Rapport — C3b : corpus/gold interlingua

**Ligne** : C3b · **Module** : `tools/interactions/corpus_interlingua.py` · **Mesure** :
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
3. **Traces** — 30 traces déterministes via `interaction.Session` sur 5 familles
   (exécution, confirmation, clarification, refus, annulation), 48 événements, rejeu par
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
| Traces | 30 traces (6 par famille), 48 événements ; rejeu identique 30/30 ; altéré différent 30/30 |
| Temps mesure (3 seeds) | ≈ 0.7 s |

## Contrôles négatifs

- Sémantique : étiquettes tournées → 0.0 ; corpus permuté (mélange seedé) → 0.19 ;
  unigramme neutre « document » → 0.33 ; chutes ≥ 0.40 exigées et mesurées.
- Actions : action inconnue, paramètres invalides via `actions.valide_parametres`, surfaces
  corrompues refusées par `actions.interpreter` → 9/9.
- Traces : rejeu strictement identique ; altération d'un événement (surface, `confirme`,
  `choix`) → résultats différents.

## Limites (ce qui pourrait être faux)

- Corpus **synthétique/jouet** : vocabulaire fermé, 3 classes nettement séparables
  (séparabilité parfaite 1.0 → ne dit rien de la difficulté réelle).
- **Pas de T15/B13**, pas de gold humain, pas de corpus externe : le gold actions est
  dérivé mécaniquement de `actions.interpreter`, donc circulaire.
- Les contrôles négatifs mesurent la sensibilité du dispositif à des corruptions
  contrôlées, pas une robustesse linguistique réelle ; le bruit seedé est synthétique.
- Tolérance d'échantillonnage : un fold peut dépasser 0.33 par hasard (max observé 0.5278
  sur corpus permuté, seed 0), seuil `NEG_MAX = 0.60` ; les moyennes restent basses.
- Traces issues uniquement d'actions canoniques du registre (pas de langage libre, pas de
  transport, pas de budget épuisé dans les familles).
