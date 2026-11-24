# 2026-11-23 — Modèles, entraînement, parcimonie, biologie

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (11)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 14:56 | `e58032e9` | LISTES — SUR LES VRAIS NATIFS, LE COÛT NE DÉPEND QUE DE LA DENSITÉ (0,571 B/POIDS À 10 %, ZÉRO HUB) ; ET LE FORMAT NE GAGNE QUE LES OCTETS (CSR ×0,5 LE DENSE) | `en-cours.md`, `natif-plan.md`, `roadmap.md` (+19) |
| 14:59 | `fef6742b` | JOURNAL — LE 23/11 : LE TOURNAMENT « TARIF ÉCONOMIQUE » CONSIGNE LE COÛT DES LISTES SUR LES VRAIS NATIFS (0,571 B/POIDS, ZÉRO HUB) ET LE NÉGATIF DE VITESSE (CSR ×0,5 LE DENSE), AVEC LA FILE DU NATIF EN NEUF LIGNES | `README.md`, `distribue.md`, `docs.md` (+12) |
| 15:05 | `d07d5d39` | RODAGE — LE 11,8 M REPRODUIT LE −39,4 % DU BANC (656 CONTRE 1 082 BITS/LISTE, 17 S LES 100 PAS) : LA CAMPAGNE DE NUIT TIENT EN 51 MINUTES, LE DISPOSITIF EST VALIDÉ À L'ÉCHELLE | `en-cours.md`, `natif-plan.md`, `README.md` (+15) |
| 16:24 | `9f79913c` | MOTEUR — LE FFN NATIF ENTRE DANS DRVM EN LISTES : FICHIER ÷4,05, PARITÉ 1,4·10⁻⁴, LE RUST REFUSE (CODE 3) ; LA COMPRESSION APRÈS COUP COÛTE +18,6 % DE BPB LÀ OÙ LA CONTRAINTE ENTRAÎNÉE COÛTE +0,30 % | `en-cours.md`, `natif-plan.md`, `roadmap.md` (+25) |
| 16:34 | `0011cf1b` | MOTEUR — LA STRUCTURE ENTRAÎNÉE REND LE FORMAT QUASI SANS PERTE (+0,0054 BPB POUR ÷3,72) LÀ OÙ LA COMPRESSION APRÈS COUP COÛTE +0,6735 ; LE HUB SE DÉTECTE À 100 %, PAS À 95 % (102 ADRESSES RECONSTRUITES CONTRE 100) | `en-cours.md`, `README.md`, `distribue.md` (+17) |
| 17:52 | `5c625b73` | JOURNAL — LE 23/11 : LE FORMAT ENTRE DANS DRVM (÷3,72 QUASI SANS PERTE QUAND LA STRUCTURE EST ENTRAÎNÉE, +18,6 % QUAND ELLE EST COMPRESSÉE APRÈS COUP) ET LE NATIF 11,3 M TRANCHE : LE PRÉFIXE GAGNE, 10 % COÛTENT +10,8 %, LA NICHE EST SOUS ~11 Mo | `README.md`, `moteur.md`, `README.md` (+3) |
| 18:29 | `c93baa9f` | NATIF — LE PARETO EST MESURÉ, PLUS ESTIMÉ : LE DENSE INT4 FORMATÉ DONNE 2,1049 À 12,90 MO, LE LISTÉ ENTRAÎNÉ 2,3186 À 9,40 MO ; INT8 EST LE BON CHOIX POUR LE FORMAT (INT4 GAGNE 5 % DE TAILLE ET PERD 0,023 BPB) | `en-cours.md`, `README.md`, `distribue.md` (+16) |
| 19:29 | `d67d0810` | NATIF — LA COURBE DE DENSITÉ : LE PRÉFIXE GAGNE AUX TROIS POINTS (5 % −0,093, 10 % −0,055, 25 % −0,071 BPB) ET LE COÛT DE LA PARCIMONIE DÉCROÎT (+14,7 %, +10,8 %, +5,0 %) ; LE DENSE INT4 RESTE DEVANT AU-DESSUS DE ~11 Mo | `en-cours.md`, `README.md`, `distribue.md` (+14) |
| 21:11 | `91ba4526` | DOCS — LA SPÉCIFICATION DU PAYLOAD LISTE-H ENTRE DANS docs/implantation : OCTET-À-OCTET, DÉCODAGE EN CINQ ÉTAPES, RÈGLES DE L'ENCODEUR (HUBS À 100 %, KRAFT, NON-NUL, ÉCHELLES) ET CE QUE LE FORMAT N'EST PAS | `format-liste-h.md`, `en-cours.md`, `README.md` (+14) |
| 22:25 | `647b4aa8` | CAMPAGNE W = 2 048 — LE CODE D'ADRESSES TIENT (PRÉFIXE −41/−39/−35 %, HUFFMAN ×1,7 À 3,3) MAIS LA QUALITÉ S'INVERSE : À 1,85 M LA PARCIMONIE BAT LE DENSE DE 0,37 À 0,54 BPB ET LE PRÉFIXE PERD 0,2 À 0,3 — L'ÉCHELLE D'INIT EST UN CONFONDANT NON LEVÉ | `en-cours.md`, `README.md`, `distribue.md` (+15) |
| 22:41 | `6b4f44ea` | CAMPAGNE W = 2 048 — LE CONFONDANT D'INIT EST LEVÉ : LE DENSE À L'ÉCHELLE DES MASQUES FAIT 3,6327 (PIRE DE 0,057), DONC L'AVANTAGE DE LA PARCIMONIE (−0,454 BPB À 1,85 M) EST RÉEL ET LA CONTRADICTION AVEC LE 11,3 M (+0,227) TIENT AU RAPPORT CAPACITÉ/DONNÉES | `en-cours.md`, `README.md`, `distribue.md` (+15) |

## Chiffres du jour

`3,6327` · `0,057` · `0,454` · `0,227` · `−35 %` · `×1,7` · `100 %` · `5 %` · `10 %` · `25 %` · `+14,7 %` · `+10,8 %`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `12a9cd5a-0c8f-40ac-bf03-7ff35ab38cf6` — Combien font 17 × 23 (début 2026-11-23 11:35, 0.0 h) → [rapport](../sessions/12a9cd5a-0c8f-40ac-bf03-7ff35ab38cf6/rapport.md) · [digest](../sessions/12a9cd5a-0c8f-40ac-bf03-7ff35ab38cf6/digest.md)
- `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Optimisation Drave natif par adressage Huffman (début 2026-11-23 13:17, 10.1 h) → [rapport](../sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/rapport.md) · [digest](../sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/digest.md)
- `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Clôturer les sessions du workspace (début 2026-11-22 09:31, 33.5 h) → [rapport](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/rapport.md) · [digest](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/digest.md)
- `be8f61ed-3c24-4e20-9373-1cb30f8605f6` — Ternary-Bonsai-2-27B comme candidat pour Drave (début 2026-11-22 09:43, 27.6 h) → [rapport](../sessions/be8f61ed-3c24-4e20-9373-1cb30f8605f6/rapport.md) · [digest](../sessions/be8f61ed-3c24-4e20-9373-1cb30f8605f6/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/rapport-campagne-w2048.md](../../reports/rapport-campagne-w2048.md)
- [reports/rapport-drvm-listes.md](../../reports/rapport-drvm-listes.md)
- [reports/rapport-listes-modele-natif.md](../../reports/rapport-listes-modele-natif.md)
- [reports/rapport-natif-listes-12m.md](../../reports/rapport-natif-listes-12m.md)

<!-- notes -->

<!-- /notes -->
