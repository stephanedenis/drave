# Roadmap — programme N, le natif (DRVM, `drave-n0`, distillation)

> **Résumé.** La plomberie native est faite (DRVM, N3, preuve N6.6f, OCR N6.7 clos) ; N1 **classique reste le défaut** ; N2 reste au-dessus de 2,5 ; N4 tient sur les règles couvertes mais pas en zéro-shot ; N6.6f v14 n'est pas intégré ; N5 est gelé. Capacités acquises : [`capacites.md`](capacites.md) ; manques : [`manques.md`](manques.md) ; détail : [`archive/etat-detail-2026-12-19.md`](../archive/etat-detail-2026-12-19.md).

| # | chantier | état | prochaine action |
|---|---|---|---|
| **N0** | format DRVM : manifeste, payload, lecture, convertisseurs, trace/rejeu, refus | ✅ | aucune — N0.3b close, 6/6 |
| **N1** | `drave-n0` : 11,47 M, 6 blocs, octets, attention locale, FFN creux | ✅ / 🔬 | classique = défaut (3 niveaux 22/22, miroir 28/64) ; neural 40k 14,33 ± 1,53, 48k 12,67 ± 2,08 ; **corpus 20× (60 948) 40k : 16/61, F1 0,5225, litt. 48/300, ext. 43/500, gabarits 99,0/96,5 %** (positif pré-enregistré, seuil 50 % exact non atteint) → **second seed 20× / 16k pas (contrôle époques)** ; garder classique défaut ([rapport](../../reports/rapport-n1-40k-20x.md)) |
| **N2** | distillation : corpus, professeur, curriculum | 🔬 | 5 graines 2,6864 ± 0,0039, 0/5 < 2,5 (manque 0,1835) ; large 3,0255 ; **3mo seed1/seed2 3,5783/3,6374 (test 3,5716/3,6001), val appariée pire que large (3,88/3,63/3,88 et 3,93/3,69/3,97 vs 3,17/2,70/3,00)** ; palier 1 v4 non validé ; **ne pas relancer 3mo** → payer la dette de domaine (mélange réel, sous-corpus plus grand/curriculum) avant la porte propre ([N2 s2](../../reports/rapport-n2-3mo-seed2.md)) |
| **N3** | opérations natives : k-WTA, routes, sortie précoce, pont, rejeu, placement | ✅ | couvert (22 portes) ; N3.2–N3.10 mesurés |
| **N4** | usage : génération, service, SFT, sûreté | 🔬 | **N4.11 73/80** sur 8 règles couvertes, **N4.15 75,00 ± 2,55**, N4.16–N4.18 négatifs, **zéro-shot 0/98** ; R31 |
| **N5** | échelle 50–100 M, corpus élargi | ⏸ | gelé après le verdict de R11 ; pas de réouverture sans critère |
| **N6** | les trois mondes : RSN, ports, bloc preuve, banc à trois colonnes | 🔬 / ✅ | **N6.6f** preuve 42/42, N6.7 **clos** ; **N6.6f v14 non intégré** (chef sous lexique) ; **N6.3** signature V14 multilingue à faire |

## Voir aussi

- [Roadmap maître](roadmap.md) · [Capacités](capacites.md) · [Manques](manques.md) · [Backlog N](backlog/index.md)
- [Blocs fonctionnels](../theorie/blocs-fonctionnels.md) · [Plan blocs FPGA](../implantation/plan-blocs-fpga.md) · [Plan natif](natif-plan.md)
- [Archive N détaillée](../archive/roadmap-n-natif-2026-12-19.md)
