# I09 — Ports natifs multi-surfaces et A/B classique contre neuronal

> **Statut** : mesurée · **Priorité** : P2 · **Programme** : I · **Dépend de** : I07, I08, N1
> **Ligne de roadmap** : I3.1 · **Résultats** : [`rapport-i09-natifs-multisurfaces.md`](../../../reports/rapport-i09-natifs-multisurfaces.md) — ports N1/N2/N3 et A/B négatif (classique 1,0 vs 1,0/1,0/0,4), φ 12/12, refus 4/4 ; **A2** [`rapport-i09b-drvm.md`](../../../reports/rapport-i09b-drvm.md) — DRVM réel (19 blocs, 126 tenseurs) en extraction top-5 logits : classique 1,0 vs DRVM 0,3333/0,5/0,5, négatif écrit, φ 2/2 ; tête hors DRVM, `torch` absent ; **A18** trois modèles DRVM comparés (n2h/n2k/n2j) : aucun ne bat le classique (N1 0,3333/0,1667/0,3333 ; N2 0,5/1,0/0,5 ; N3 0,5/0,5/1,0) ; **A301b** [`rapport-i09-drave-n0.md`](../../../reports/rapport-i09-drave-n0.md) : `drave-n0` MLP numpy entraîné (split disjoint 8/2/2), A/B N1 1,0=1,0, N2 1,0=1,0, N3 1,0 vs 0,1667 → négatif écrit, classique conservé ; déterminisme, φ 12/12, contrôles négatifs
> **Résumé** : Étendre le modèle natif à plusieurs surfaces et actions par des ports typés (N1 par format, N2 plongement RSN, N3 politique d'action) et ne le garder que s'il bat le classique sur son domaine.
> **Glossaire** : [RSN](../../theorie/glossaire/entrees/representation-semantique-neutre.md) · [rejeu](../../theorie/glossaire/entrees/rejeu.md)

## Le besoin

Le modèle natif sait aujourd'hui lire des octets et produire une RSN de prédications sur des
gabarits (N1 neural q28 : 100 % aléatoire, 99,28 % lexical, 1–3/61 hors gabarits ; miroir réel
28/64) ; N2/N3 restent symboliques (N3 neural direct ~15 % contre 100 % symbolique). Pour opérer
**nativement** des formats et des actions, il faut des ports par surface et par action, un corpus
et un A/B honnête : le natif ne remplace un bloc classique que s'il **bat** sur le même domaine
`D`, à RSN égale.

## Le contrat

| élément | contenu |
|---|---|
| **ports N1** | un encodeur et un décodeur par format (surface ↔ RSN), évalués sur le corpus I07 |
| **port N2** | plongement `φ(RSN)` **fitté sur le corps seul** (pas la surface), mémoire/prototypes |
| **ports N3** | politique d'action `state → action` (proposition, jamais exécution directe) |
| **A/B** | même RSN, même corpus tenu à l'écart, même budget ; classique et neuronal comparés sur la même porte |
| **refus** | un port non entraîné ou hors de son domaine `D` refuse (`PORT_NON_ENTRAINE`, `HORS_DOMAINE`) ; aucune sortie neuronale n'est une certitude |


## L'état

**Clos le 2026-12-17 — négatif écrit, le classique reste.** `drave-n0` est un **MLP numpy
entraîné** (une couche cachée tanh 16 + softmax, init seedée, Adam plein lot déterministe, L2,
arrêt anticipé sur dev ; sans `torch`, 103 lignes) : split documents **disjoint et stratifié**
8 train / 2 dev / 2 test, fuite train/test = 0 sur surfaces, corps et états ; N1 48/12/12,
N2 8/2/2, N3 22/6/6. A/B tenu à l'écart : **N1 classique 1,000 vs MLP 1,000** (égalité),
**N2 1,000 vs 1,000** (égalité), **N3 minimax 1,000 vs MLP 0,1667** (≈ hasard 1/9) →
`classique_gagne_partout=true` ; le natif ne remplace pas le classique. Déterminisme 2 fits,
**φ invariant format 12/12** (6 formats × 12 docs = 72 comparaisons), refus
`PORT_NON_ENTRAINE`/`HORS_DOMAINE` **5/5** ; contrôles négatifs N1 1,0→0,25 (étiquettes
permutées, chute 0,75), 0,1667 (corpus permuté), unigramme 0,1667 ; N2 1,0→0,0 (permuté),
0,5 (corpus permuté/unigramme) ; N3 déjà au hasard, bruit assumé. **A2** DRVM réel reste négatif
(0,3333/0,5/0,5 vs classique 1,0). Porte `porte-natif-multisurface.sh` verte ; JSON
[`i09-natifs-multisurfaces.json`](../../../reports/i09-natifs-multisurfaces.json),
[`i09-drvm.json`](../../../reports/i09-drvm.json),
[`i09-drave-n0.json`](../../../reports/i09-drave-n0.json). **Limites nommées** : `torch` absent
(tête hors DRVM, pas de modèle Rust entraîné), B13/T15 absents, corpus jouet et tests très
petits (N2 2 docs, N3 6 positions), un seul seed, φ invariant par construction.

## Ce qui est mesuré

- exactitude/recall par format et par action sur un jeu **tenu à l'écart** ;
- sonde d'ordre (le sens ne se confond pas avec l'ordre) et sonde de format (neutralité) ;
- écart au classique sur le même domaine ; coût (octets, temps, événements) ;
- déterminisme/rejeu (mêmes logits à ε près ou même corps).

## Portes

1. Sur un domaine `D` et une tâche donnés, le natif **bat** le classique sur la même RSN et le même
   corpus tenu à l'écart — ou le négatif est écrit et le classique reste.
2. La sonde d'ordre sépare le contenu de l'ordre ; la sonde de format échoue sur le corps.
3. Le rejeu redonne les mêmes sorties à la tolérance déclarée ; aucun port ne s'exécute hors de
   son domaine `D` ou sans son corpus.

## Contrôles négatifs

- poids aléatoires / unigramme / corpus mélangé → score au hasard ;
- sortie neuronale **sans** passage par la qualification/vérification d'action → refusée ;
- entraîner et tester sur le même contenu (fuite) → la porte échoue (tenu à l'écart obligatoire).

## Ce qui pourrait le rendre faux

- le corpus est trop petit ou le test fuit dans l'entraînement ;
- N5 est réveillé sans mesure (l'échelle ne paie pas le schéma) ;
- on compare le natif à un classique volontairement affaibli ;
- un port N2 est fitté sur la surface et non sur le corps (fuite de format).

## Étapes

1. écrire le contrat des ports et le protocole A/B (même RSN, même corpus, même budget) ;
2. réutiliser N1 neural q28 et le corpus I07 sur un format pilote ;
3. entraîner N2/N3 seulement si le corpus et le gold de pensée (T15) existent ;
4. mesurer, écrire la fiche et le JSON ; brancher `porte-natif-multisurface.sh`.

## Documents à écrire

- `tools/interactions/natif_multisurface.*`, `tools/schemas/drave-port-*.json` ;
- la fiche de résultat dans `reports/` ; mise à jour de `docs/pilotage/natif-plan.md` si un palier change.

## Voir aussi

- [Programme I](../programme-i.md) · [Plan détaillé](../plan-interactions.md) · [Backlog](index.md)
- [Les trois mondes](../../theorie/trois-mondes.md) · [Modèle natif](../../theorie/modele-natif.md)
- [N1 neural : fiche](../../../reports/rapport-n1-neural.md)
