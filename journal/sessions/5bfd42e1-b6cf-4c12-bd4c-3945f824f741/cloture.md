# Session `5bfd42e1` — fermée le 2026-12-18 à 09 h 15 HAE

> **Id DSH** : `5bfd42e1-b6cf-4c12-bd4c-3945f824f741`.
> **Rôle** : **N6.6f + natif non-FPGA** — blocs RSN par le moteur, N1 neural (gabarits puis naturel),
> N2/N4/N6/N7, miroir/fuite N1, D et budgets documentaires.
> **Clôture** : demande humaine « est-on prêt à clore cette session ? » du 2026-12-18 ; arbre propre,
> branche `s/v7` synchronisée avec `origin/s/v7` avant le commit de clôture (dernier commit public
> `8aa382a3e`).

## Ce qui a été fait

- **N1 neural — gabarits** : q28 SFT surface → `RSN1`, 100 % aléatoire (1000/1000), 99,28 % lexical
  (1382/1392), 5ᵉ gabarit 99,4 %, bout en bout 400/400, QA neural ~15 % vs N3 100 % (N2/N3
  symboliques conservés).
- **N1 neural — naturel 10× (17/12)** : corpus 45 000 paires multi-sources, 1 000 val/test, 500
  externes ; base 16k réel 12/61 (19,67 %) F1 0,474 ; **24k** réel 13/61 (21,31 %) F1 0,474 ;
  **32k** réel 11/61 (18,03 %) **F1 0,5046** (seuil F1 franchi seul), littérature 32/300 (10,67 %)
  F1 0,380, externe 33/500 (6,6 %) F1 0,354, gabarits 96–99 % ; littérature 1 000 : 62/1000
  (6,2 %) F1 0,307. **Critère 50 % exact / F1 0,5 non atteint ; N1 classique reste défaut.**
- **N1 — surface neutre, adaptateur, décodage** : fuite langue/span/surface 2 438 → 0, 171/171
  prédications, miroir sémantique 28/64 inchangé ; `N1Neural` + repli 8/8, meilleur checkpoint
  13/61 exact F1 0,4742, naturel 30/30 F1 0,347, défaut inchangé 22/22 + 20/20 + 3/3 ; décodage
  contraint/beam négatif (8/61 vs 9/61, F1 0,373/0,378 vs 0,431).
- **N4.9 / N4.10** : analogues inédites 10/20 préfixe, 9/20 exact (0 crochets + 9 trois_fois),
  tenues 15/20 ; N4.10 analogie casse 0/20 (négatif).
- **N2 — porte / palier 1** : porte re-pinnée 142m_rope_8k val 2,6835 / test 2,7368 (manque 0,1835),
  archive 2,7856 ; critère v4 A refusé pour tous, B échoue → palier 1 non validé ; reproductibilité
  25/25.
- **N6.6f preuve + Rust** : preuve Python et Rust (noyau CIC) parité 42/42 verdict+code+preuve+trace,
  36/36 altérées, 6/6 refus typés, 3/3 DUDH identiques, RSN lié par sha256, 22/22 contrôles,
  porte-rsn 12 cas, cargo test 174 ; v14 : audit seulement (non intégré).
- **N6.7 OCR français** : 186 docs / 76 uniques / 3 798 pages, 11 690 observables, 0,4770 vs 0,1529
  (p 0,0001) ; bruts 374 obs 0,5481 vs 0,1649 ; anglais 0,511 ; texte brut de campagne non conservé.
- **N2 plongement** : cosinus natif faible mais réel ; sonde ridge texte→RSN 0,738/0,825 (TF-IDF
  0,984/0,992), question→fait 0,571/0,724 gold / 0,500/0,632 holdout, contrôles au hasard, pas
  d'intégration.
- **D / décisions / docs** : 3/3 traductions DE intégrées dans Panini (sauvegardes Qtrinet,
  métadonnées+sha256 ; Panini non committé ; Dracula FR bloquée) ; dossier décisions
  J4/B13/Panini/R4.4/D/Windows, CSV J4 41/46, inventaire Panini 26 signatures/21 langues, paquet
  R4.4 30 pages/10 prêtes ; budgets T0 4 000 verts, revue/liens/tableaux/document verts.
- **Synthèse** : [`reports/rapport-journee-17-12-autonomie.md`](../../../reports/rapport-journee-17-12-autonomie.md)
  et JSON ; passe complète 17/12 : 112 portes, 109 vertes, 2 rouges tolérées (`indice`, `melange`),
  `porte-sessions` corrigée/rejouée verte ; sous-ensemble final `rsn n2 n3` 24/24 vertes.

## Ce qui reste ouvert (hors session)

N1 seuil 50 %/F1 0,5 ; N2 < 2,5 (manque 0,1835) ; palier 1 v4 ; N6.6f v14 ; N4.10 0/20 ; N6.7
texte brut OCR ; Dracula FR ; décisions humaines J4/B13/Panini/R4.4/Windows ; diff Panini à
valider/commiter par son propriétaire.

## Commits

`aed66be91` (résultats/fiches 17/12), `19fd1278c` (passe complète + état), `6e5eb9c90` (norm16,
synthèse, adaptateur), `5c76a7fe0` (sous-ensemble final 24/24 + références) ; variante 32k et
documents associés embarqués dans `20f7a66e3` (commit partagé avec Programme I).
