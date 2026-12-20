# Roadmap — programme R, le lecteur (document, politique, mémoire, restitution)

> **Résumé.** Le lecteur v0 est solide (R0.1–R0.3, R0.6, R0.7, R4.1–R4.3) ; la fenêtre native reste un point isolé (R1.2-1024) ; R2/R3 ne sont mesurés que sur bancs synthétiques (R21/R22/R31) et R3 reste sous le seuil ; R4.4 attend des scans réels avec vérité humaine ; R5 attend R3/B10.3. Détail : [`archive/etat-detail-2026-12-19.md`](../archive/etat-detail-2026-12-19.md) ; acquis : [`capacites.md`](capacites.md) ; manques : [`manques.md`](manques.md).

| # | chantier | état | prochaine action |
|---|---|---|---|
| **R0.1–R0.3** | graphe de document, contrôleur, banc de lecture | ✅ | aucune (R0.4/R0.5 sont des négatifs clos) |
| **R0.6–R0.7** | pipeline de lecture, couche linguistique 9 niveaux / 398 langues | ✅ | R0.7 livré ; prochaine mesure : signature V14 multilingue |
| **R1.1–R1.2** | fenêtre native, curriculum de contexte, tokenisation | 🔬 | R1.2-1024 = 2,6256 (point isolé) ; viser 1 000 octets stable ; R13 octets décidé |
| **R2.1** | mémoire de travail/gist : table d'entités, concurrents, gist appris | 🔬 | 2 graines table 30/30, gist 93,3 %, gist160 46,7 %, 32 sections OOM ; à éprouver sur corpus réel |
| **R2.2** | mémoire épisodique/relecture : store, éviction, relecture | 🔬 | 2 graines relecture 29–30/30 (122 j) sur synthétique ; retrieval non scopé/bruité à tester |
| **R3.1–R3.2** | SFT de lecture ; citations/provenance | 🔬 / ⏳ | **R3.1** : baseline 6/24 ; diagnostic + éval 112 ; variante house-name 19/72–31/72 ; contraste apparié 56/72–46/72 ; **ablation négatifs seuls 2 graines : 8/24 + 8/24, 72/72 + 72/72, 0 code/cible → critère primaire satisfait** (positifs seuls 1/72, 66 codes) ; **à 112 o : critère maintenu, `resumer` format 6/6 contenu 0/6** ; **early stop 400 : primaire maintenu, contenu 0/6, pas de gain vs 800** ; reste **test 8/24 loin de ≥ 80 %**, prochaine : **contenu** (cible/supervision) + checkpoints 400/800 sur val+contrôles, généralisation hors synthétique ; R3.2 après ([diagnostic](../../reports/rapport-r31-diagnostic-sft.md) · [112](../../reports/rapport-r31-eval-maxoctets.md) · [variante](../../reports/rapport-r31-variante.md) · [contraste](../../reports/rapport-r31-contraste.md) · [ablation](../../reports/rapport-r31-ablation.md) · [112 neg](../../reports/rapport-r31-ablation-112.md) · [early400](../../reports/rapport-r31-early400.md)) |
| **R4.1–R4.4** | tableaux, code, maths, vision/OCR | ✅ / 🔬 | R4.1–R4.3 mesurés ; **R4.4** : 10 pages scannées réelles avec vérité humaine manquent |
| **R5.1–R5.2** | lecture croisée multi-documents, lecture en traduction | ⏳ | après R3 et B10.3 ; chrF > 39,6 |

## Voir aussi

- [Roadmap maître](roadmap.md) · [Capacités](capacites.md) · [Manques](manques.md) · [Charte R](programme-r.md) · [Backlog R](backlog/index.md)
- [R21](../../reports/rapport-r21-table-entites-seed2.md) · [R22](../../reports/rapport-r22-memoire-episodique.md) · [R31](../../reports/rapport-r31-sft-court-seed2.md)
- [Archive R détaillée](../archive/roadmap-r-lecteur-2026-12-19.md)
