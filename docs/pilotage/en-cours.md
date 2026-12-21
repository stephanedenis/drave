# En ce moment

**Mis à jour : 2026-12-21, 06 h 30 HNE (bilan nuit autonome : 2 passes 115, 113/2 effectif ; 1 246 fiches / 1 723 JSON)**

> **État courant, pas histoire.** Une page courte pour entretenir : les **capacités** sont dans [`capacites.md`](capacites.md), les **manques** dans [`manques.md`](manques.md), le **plan** dans [`roadmap.md`](roadmap.md), le détail complet dans l'[archive](../archive/etat-detail-2026-12-19.md). Les sessions actives gardent leur plan lié.

## Sessions en cours

### Session `a1801d4d-74cf-44ec-a409-c240e11ff56c` — Chantiers FPGA *(en pause)*

- **Id** : `a1801d4d-74cf-44ec-a409-c240e11ff56c` — [`plan.md`](../../journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/plan.md).
- **Rôle** : FPGA (A5.4), 40G/ring.
- **Plan** : **A5.4 reporté (décision humaine 19/12)** ; acquis P2-lite/M2-M3 ; retest 4 JTAG/VJTAG/I2C/lien 40G en attente.
- **Ambition** : lien 40G.
- **Stratégie** : mesurer, consigner, isoler.
- **Objectif final** : lien NIC mesuré.
- **Ce qu'elle fait** : P0 profils `matriciel`/`natif`, porte 115 (P1–P6), intégration `Native::open` modèle complet (logits 9,5e-6), A/B MLP 0,0 ; P1 ring 5 hops ; A6.2 politique quantifiée ; R31 supervision → curriculum 11/24+9/24 72/72+72/72 → copie 11/24+10/24 72/72+72/72, resumer 0/6 ; N1 8k/16k répliqué, 24k lr1e-5 plateau 16/61, lr5e-6 2 graines positif partiel (nature 57/47, externe 59/58, gabarits 199/199-192/193, reel 16/17) ; N2 32k 2,7280/2,7150, 40k 2,7087/2,7068, 48k 2,6898/2,6904 (test>val) ; hors-ligne H 30B 11/12 ; A5.4 reporté.