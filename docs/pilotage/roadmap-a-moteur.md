# Roadmap — programme A, le moteur (la drave, les flux)

> **Résumé.** Le moteur est **mature** sur A1–A8 (bus, DRVM/DRVF, trace/rejeu, placement, grappe) ; les lignes ouvertes sont **A5.4** (lien NIC/AOC, design 2 ports), **A6.2** (robustesse/30B), **A3.4** (runtime Colab, compte fourni) et **A8.3e** (défaut/opt-in). Les détails et mesures complètes sont dans [`archive/etat-detail-2026-12-19.md`](../archive/etat-detail-2026-12-19.md) et [`reports/`](../../reports/README.md) ; les capacités acquises dans [`capacites.md`](capacites.md). **Plan FPGA** : [`plan-blocs-fpga.md`](../implantation/plan-blocs-fpga.md).

| # | chantier | état | prochaine action |
|---|---|---|---|
| **A1** | observer et régler : trace v3, diff par couche, profilage | ✅ | aucune |
| **A2** | placer sur une machine : KV paginé, GPU, top-k, ordonnanceur | ✅ / ⚠️ | A2.6 clos ; tête 4 bits refusée → [bilan](../../reports/rapport-a26-bilan.md) |
| **A3** | répartir : protocole v5, granularité, seuil, Colab | ✅ / 🧱 | A3.2/A3.3 mesurées ; **A3.4** : compte Colab fourni, valider runtime/recette |
| **A4** | rejouer, comparer : portes, références indépendantes, diff | ✅ | aucune |
| **A5** | formats, matériels, énergie : SIMD, PTX, FPGA, KV | ✅ / 🧱 | **A5.4** : horloge MAC/PCS **312,5 MHz** corrigée ; 4/4 loopback, **3 liens DAC** carte↔carte ; **AOC 2/2 boucle NIC↔NIC 40G** ; cause AOC carte isolée : rail **QSFP 2,68 V côté cartes vs 3,25 V NIC** (hors spec) → tester carte en slot PC direct puis design deux ports QSFP0+QSFP1 ; **P2-lite/M2-M3** : MLP int8 413 M20K (21 %), 3,25 µs, erreur 1,26–1,33 %, tuile bit-exact 1 115/1 119 ALM, 40 DSP, 9/66 M20K, 224/221 MHz → [horloge](../../reports/rapport-fpga-40g-horloge-loopback.md), [poids fixe](../../reports/rapport-modele-poids-fixe-fpga.md), [tuile](../../reports/rapport-tuile-mlp-fpga.md), [PHY 40G](../../reports/rapport-ring-40g-phy.md) |
| **A6** | apprendre des flux : capteur hebbien, routage MoE, élagage | ✅ / 🔬 | **A6.2** : int4 G=32 ÷10 local (3/3 graines), robustesse négative FR/EN2, latence/calibration négatives ; **politique quantifiée EN 32,4704 / FR 3,9837** (vs naïf 32,4768/3,9899, gain 0,006 dans le bruit, IC vs f32 inclut 0) ; 30B à décider → [politique](../../reports/rapport-a6.2-politique-quantifiee.md), [int4](../../reports/rapport-a6.2-flux-int6.md), [latence](../../reports/rapport-a6.2-latence.md) |
| **A7** | grappe déportée : relais, grappe intra-couche, format sparse | ✅ | suite WAN hors plan |
| **A8** | ordonnanceur place **et** perte : `choisir_avec_perte` | ✅ opt-in | **A8.3e** : décider le défaut ou garder opt-in |

## Voir aussi

- [Roadmap maître](roadmap.md) · [Capacités](capacites.md) · [Manques](manques.md) · [Backlog A](backlog/index.md)
- [Blocs fonctionnels](../theorie/blocs-fonctionnels.md) · [Plan blocs FPGA](../implantation/plan-blocs-fpga.md) · [Stratégies FPGA](../implantation/strategies-fpga.md)
- [Archive A détaillée](../archive/roadmap-a-moteur-2026-12-19.md)
