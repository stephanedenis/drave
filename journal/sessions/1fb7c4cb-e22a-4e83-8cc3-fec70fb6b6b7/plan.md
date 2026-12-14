# Plan — Session 1fb7c4cb — Listes, l'adressage des poids

- **Session** : `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7`
- **Heartbeat** : 2026-12-13 22:10 EST
- **Mandat** : préparer un tout petit modèle Drave natif et valider l'adressage **Huffman** des
  listes ; profiter du tarif remisé pour le modèle natif et le moteur.
- **Rôle** : **Listes** — quel code d'adresses pour un poids, après A5/A6. **Plan** : A5 et N.
- **Périmètre** : le codec Huffman des listes (adressage des poids), son banc, la porte
  `porte-codec-listes`, le rapport/JSON ; `quant: "liste-h"` dans DRVM ; pas les autres lignes.
- **Fichiers réservés** : `tools/nuit-listes.sh`, `tools/porte-codec-listes.sh`,
  `reports/rapport-listes-huffman.md`, `reports/listes-huffman-rodage.json`, `docs/pilotage/en-cours.md`,
  `docs/pilotage/roadmap.md` (état partagé).
- **Ambition** : un codec mesuré en bits exacts. **Stratégie** : le codec, puis le banc, puis la nuit.
- **Objectif final** : la liste la moins chère à qualité égale, et le code qui la lit.
- **Fait** : Huffman d'adresses **×2,10** le code d'ensemble (invariant par permutation) ;
  **préfixe partagé imposé** **−38 %** (`hubs`) à **−45 %** (`hubs_zipf`), pour
  **+0,0073/+0,0109 bpb** contre **+0,0125** (uniforme) et **+0,0274** (prune → réentraînement) ;
  [fiche](../../reports/rapport-listes-huffman.md), [JSON](../../reports/listes-huffman-rodage.json).
- **Ce qu'elle fait** : le codec, le banc et la porte `porte-codec-listes`.
- **Ce que font les autres** : N (le palier 1) ; A (A2.6) ; R0.7 (J4).
- **Prochaine action** : **aucune — session close le 2026-12-13.** Campagne de nuit faite
  (45 courses, `reports/listes-huffman.json`), `quant: "liste-h"` dans DRVM, décodeur Rust,
  parité **1,4·10⁻⁴** ; portes `codec-listes` et `drvm-listes` **vertes** (rejouées le 13/12).
- **Bloquants** : aucun.
- **État** : terminé
- **Journal** : [la session](.)
