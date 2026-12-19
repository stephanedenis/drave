# Roadmap — programme A, le moteur (la drave, les flux)

> **Résumé.** Le moteur est **mature** sur A1–A8 (bus, DRVM/DRVF, trace/rejeu, placement, grappe) ; les lignes ouvertes sont **A5.4** (lien NIC/AOC, design 2 ports), **A6.2** (robustesse/30B), **A3.4** (runtime Colab, compte fourni) et **A8.3e** (défaut/opt-in). Les détails et mesures complètes sont dans [`archive/etat-detail-2026-12-19.md`](../archive/etat-detail-2026-12-19.md) et [`reports/`](../../reports/README.md) ; les capacités acquises dans [`capacites.md`](capacites.md). **Plan FPGA** : [`plan-blocs-fpga.md`](../implantation/plan-blocs-fpga.md).

| # | chantier | état | prochaine action |
|---|---|---|---|
| **A1** | observer et régler : trace v3, diff par couche, profilage | ✅ | aucune |
| **A2** | placer sur une machine : KV paginé, GPU, top-k, ordonnanceur | ✅ / ⚠️ | A2.6 clos ; tête 4 bits refusée → [bilan](../../reports/rapport-a26-bilan.md) |
| **A3** | répartir : protocole v5, granularité, seuil, Colab | ✅ / 🧱 | A3.2/A3.3 mesurées ; **A3.4** : compte Colab fourni, valider runtime/recette |
| **A4** | rejouer, comparer : portes, références indépendantes, diff | ✅ | aucune |
| **A5** | formats, matériels, énergie : SIMD, PTX, FPGA, KV | ✅ / 🧱 | **A5.4** : horloge MAC/PCS **312,5 MHz** corrigée ; 4/4 loopback, **3 liens DAC** carte↔carte ; NIC **0/2** (`Disabled`) → isoler NIC/AOC puis design deux ports QSFP0+QSFP1 ; voir [horloge/loopback](../../reports/rapport-fpga-40g-horloge-loopback.md), [PHY 40G](../../reports/rapport-ring-40g-phy.md) |
| **A6** | apprendre des flux : capteur hebbien, routage MoE, élagage | ✅ / 🔬 | **A6.2** : int4 G=32 ÷10 local (3/3 graines), robustesse négative FR/EN2, latence/calibration négatives ; 30B à décider → [int4](../../reports/rapport-a6.2-flux-int6.md), [latence](../../reports/rapport-a6.2-latence.md) |
| **A7** | grappe déportée : relais, grappe intra-couche, format sparse | ✅ | suite WAN hors plan |
| **A8** | ordonnanceur place **et** perte : `choisir_avec_perte` | ✅ opt-in | **A8.3e** : décider le défaut ou garder opt-in |

## Voir aussi

- [Roadmap maître](roadmap.md) · [Capacités](capacites.md) · [Manques](manques.md) · [Backlog A](backlog/index.md)
- [Blocs fonctionnels](../theorie/blocs-fonctionnels.md) · [Plan blocs FPGA](../implantation/plan-blocs-fpga.md) · [Stratégies FPGA](../implantation/strategies-fpga.md)
- [Archive A détaillée](../archive/roadmap-a-moteur-2026-12-19.md)
