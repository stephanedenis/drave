# Roadmap — programme R, le lecteur (document, politique, mémoire, restitution)

> **Résumé.** Le lecteur v0 est solide (R0.1–R0.3, R0.6, R0.7, R4.1–R4.3) ; la fenêtre native reste un point isolé (R1.2-1024) ; R2/R3 ne sont mesurés que sur bancs synthétiques (R21/R22/R31) et R3 reste sous le seuil ; R4.4 attend des scans réels avec vérité humaine ; R5 attend R3/B10.3 ; **nouvelle priorité T/R53** : traduction RSN du Gutenberg multilingue au paragraphe (audit : format RSN mature, décodeur sous plancher, pas de banc) → [`roadmap-t-traduction.md`](roadmap-t-traduction.md). Détail : [`archive/etat-detail-2026-12-19.md`](../archive/etat-detail-2026-12-19.md) ; acquis : [`capacites.md`](capacites.md) ; manques : [`manques.md`](manques.md).

| # | chantier | état | prochaine action |
|---|---|---|---|
| **R0.1–R0.3** | graphe de document, contrôleur, banc de lecture | ✅ | aucune (R0.4/R0.5 sont des négatifs clos) ; R0.1 graphe de document **51 pages**, R0.2 contrôleur, R0.3 banc de lecture |
| **R0.6–R0.7** | pipeline de lecture, couche linguistique 9 niveaux / 398 langues | ✅ | R0.7 livré ; prochaine mesure : signature V14 multilingue |
| **R1.1–R1.2** | fenêtre native, curriculum de contexte, tokenisation | 🔬 | R1.2-1024 = 2,6256 (point isolé) ; viser 1 000 octets stable ; R13 octets décidé |
| **R2.1** | mémoire de travail/gist : table d'entités, concurrents, gist appris | 🔬 | 2 graines table 30/30, gist 93,3 %, gist160 46,7 %, 32 sections OOM ; à éprouver sur corpus réel |
| **R2.2** | mémoire épisodique/relecture : store, éviction, relecture | 🔬 | 2 graines relecture 29–30/30 (122 j) sur synthétique ; retrieval non scopé/bruité à tester |
| **R3.1–R3.2** | SFT de lecture ; citations/provenance | 🔬 / ⏳ | **R3.1** : baseline 6/24 ; **ablation neg seule 2 graines : 8/24+8/24, 72/72, 0 code** (positifs seuls 1/72) ; **112 o : resumer format 6/6 contenu 0/6** ; **early400 : contenu 0/6** ; **+57 docs : 9/24+9/24, 72/72, 0 code** ; **+127 docs : seed1 10/24 mais 71/72 + 1 code, seed2 9/24 72/72 0 code** ; **lr 1e-4 : 9/24+9/24, seed2 69/72 + 1 code → négatif, garder 5e-5** ; **supervision lecture + refus conditionné : seed1 10/24 72/72 0 code, seed2 8/24 71/72 (typo), resumer 0/6 → mitigé** ; **curriculum 200 négatifs + checkpoints : seed1 11/24, seed2 9/24, 72/72 sur les deux, 0 code, resumer 0/6 → primaire réussi** ; **copie/lecture ciblée (508 exemples directs, train 1389) : seed1 11/24, seed2 10/24, 72/72 sur les deux, 0 code, resumer 0/6 → léger +1 test, pas de gain contenu** ; reste **10–11/24 loin de ≥80 %** → prochaine : **lecture ciblée distracteurs/contrastif** + checkpoints, pas volume ni lr ([ablation](../../reports/rapport-r31-ablation.md) · [112](../../reports/rapport-r31-ablation-112.md) · [extra57](../../reports/rapport-r31-extra-docs.md) · [extra120](../../reports/rapport-r31-extra120.md) · [lr1e-4](../../reports/rapport-r31-extra57-lr1e4.md)) |
| **R4.1–R4.4** | tableaux, code, maths, vision/OCR | ✅ / 🔬 | R4.1–R4.3 mesurés ; **R4.4** : 10 pages scannées réelles avec vérité humaine manquent |
| **R5.1–R5.2** | lecture croisée multi-documents, lecture en traduction | ⏳ | après R3 et B10.3 ; chrF > 39,6 |
| **T / R53** | traduction RSN du Gutenberg multilingue au paragraphe | ⏳ | **nouvelle priorité 21/12** : T0 inventaire/alignement/banc ; T1 baseline RSN ; T2 modules langue ; T3 décodeur ; [roadmap T](roadmap-t-traduction.md) · [audit](../../reports/rapport-rsn-traduction-gutenberg.md) |

## Voir aussi

- [Roadmap maître](roadmap.md) · [Capacités](capacites.md) · [Manques](manques.md) · [Charte R](programme-r.md) · [Backlog R](backlog/index.md)
- [R21](../../reports/rapport-r21-table-entites-seed2.md) · [R22](../../reports/rapport-r22-memoire-episodique.md) · [R31](../../reports/rapport-r31-sft-court-seed2.md)
- [Archive R détaillée](../archive/roadmap-r-lecteur-2026-12-19.md)
