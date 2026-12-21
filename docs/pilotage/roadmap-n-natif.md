# Roadmap — programme N, le natif (DRVM, `drave-n0`, distillation)

> **Résumé.** La plomberie native est faite (DRVM, N3, preuve N6.6f, OCR N6.7 clos) ; N1 **classique reste le défaut** ; N2 reste au-dessus de 2,5 ; N4 tient sur les règles couvertes mais pas en zéro-shot ; N6.6f v14 n'est pas intégré ; N5 est suspendu. Capacités acquises : [`capacites.md`](capacites.md) ; manques : [`manques.md`](manques.md) ; détail : [`archive/etat-detail-2026-12-19.md`](../archive/etat-detail-2026-12-19.md).

| # | chantier | état | prochaine action |
|---|---|---|---|
| **N0** | format DRVM : manifeste, payload, lecture, convertisseurs, trace/rejeu, refus | ✅ | aucune — N0.3b close, 6/6 |
| **N1** | `drave-n0` : 11,47 M, 6 blocs, octets, attention locale, FFN creux | ✅ / 🔬 | classique = défaut (3 niveaux 22/22, miroir 28/64) ; neural 40k 3 graines 14,33 ± 1,53 ; **20× 8k 2 graines : 16/61 F1 0,5225, 14/61 F1 0,5165** ; **16k 2 graines : reel 19/61 F1 0,5358 et 18/61 F1 0,560 (moyenne 18,5/61, F1 0,548), nature 48/45, externe 51/53, gabarits 99,0–99,5/95,0–96,0 %** — positif pré-enregistré **répliqué** ; **24k lr1e-5 : reel 16/61 F1 0,5366, nature 48/300 F1 0,4673, externe 55/500, gabarits 196/192 → plateau réel** ; **24k lr5e-6 : reel 16/61 F1 0,5394, nature 57/300 F1 0,4757, externe 59/500, gabarits 199/192 → positif partiel nature/externe/gabarits, réel stable** → objectif contrastif ou corpus réel ciblé ; garder classique défaut ([16k s2](../../reports/rapport-n1-40k-20x-16k-seed2.md) · [16k s1](../../reports/rapport-n1-40k-20x-16k.md) · [24k](../../reports/rapport-n1-40k-20x-24k.md) · [24k lr5e-6](../../reports/rapport-n1-40k-20x-24k-lr5e6.md) · [8k s2](../../reports/rapport-n1-40k-20x-seed2.md)) |
| **N2** | distillation : corpus, professeur, curriculum | 🔬 | meilleur contexte 129 o **2,6998** (archive) ; **porte sous 2,5 non atteinte** ; 5 graines 2,6864 ± 0,0039, 0/5 < 2,5 (manque 0,1835) ; large 8k 3,0255 ; **contrôle 1 époque** ; **16k : 2,8532/2,8355** ; **24k : 2,7709/2,7541** ; **32k : val 2,7280 / test 2,7150** ; **40k (~5,64 époques) : val 2,7087 / test 2,7068, appariée 2,846/2,695/2,808** — **test bat la référence 10 époques (2,7368)**, val encore au-dessus (2,6835, manque 0,0252), litt mieux / wiki-mix légèrement dégradés ; **porte 2,5 manque ~0,21, test≤val** → poursuivre 48k/curriculum + vérifier split ; 3mo 2 graines négatives (3,58/3,64) → ne pas relancer ; palier 1 v4 non validé ([large 32k](../../reports/rapport-n2-large-32k.md) · [24k](../../reports/rapport-n2-large-24k.md) · [16k](../../reports/rapport-n2-large-16k.md) · [1 époque](../../reports/rapport-n2-ref-1ep.md) · [40k](../../reports/rapport-n2-large-40k.md)) |
| **N3** | opérations natives : k-WTA, routes, sortie précoce, pont, rejeu, placement | ✅ | couvert (22 portes) ; N3.2–N3.10 mesurés |
| **N4** | usage : génération, service, SFT, sûreté | 🔬 | **N4.11 73/80** sur 8 règles couvertes, **N4.15 75,00 ± 2,55**, N4.16–N4.18 négatifs, **zéro-shot 0/98** ; R31 |
| **N5** | échelle 50–100 M, corpus élargi | ⏸ | **N5 est gelé** après le verdict de R11 ; pas de réouverture sans critère |
| **N6** | les trois mondes : RSN, ports, bloc preuve, banc à trois colonnes | 🔬 / ✅ | **N6.6f** preuve 42/42, N6.7 **clos** ; **N6.6f v14 non intégré** (chef sous lexique) ; **N6.3** signature V14 multilingue à faire |

## Voir aussi

- [Roadmap maître](roadmap.md) · [Capacités](capacites.md) · [Manques](manques.md) · [Backlog N](backlog/index.md)
- [Blocs fonctionnels](../theorie/blocs-fonctionnels.md) · [Plan blocs FPGA](../implantation/plan-blocs-fpga.md) · [Plan natif](natif-plan.md)
- [Archive N détaillée](../archive/roadmap-n-natif-2026-12-19.md)
