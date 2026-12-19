# En ce moment

**Mis à jour : 2026-12-19, 15 h 20 HNE (A5.4 : horloge 312,5 MHz, loopback 4/4, 3 liens DAC, NIC 0/2)**

> **État courant, pas histoire.** Une page courte pour entretenir : les **capacités** sont dans [`capacites.md`](capacites.md), les **manques** dans [`manques.md`](manques.md), le **plan** dans [`roadmap.md`](roadmap.md), le détail complet dans l'[archive](../archive/etat-detail-2026-12-19.md). Les sessions actives gardent leur plan lié.

## Sessions en cours

### Session `a1801d4d-74cf-44ec-a409-c240e11ff56c` — Chantiers FPGA *(active)*

- **Id** : `a1801d4d-74cf-44ec-a409-c240e11ff56c` — [`plan.md`](../../journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/plan.md).
- **Rôle** : FPGA (A5.4), 40G/ring.
- **Plan** : retest 4 JTAG, VJTAG/I2C, lien 40G.
- **Ambition** : lien 40G.
- **Stratégie** : mesurer, consigner, isoler.
- **Objectif final** : lien NIC mesuré.
- **Ce qu'elle fait** : **horloge MAC/PCS 312,5 MHz** corrigée, **4/4 loopback** `0xA5A503E3`, **3 liens DAC** carte↔carte, **NIC 0/2** (`Disabled`) ([fiche](../../reports/rapport-fpga-40g-horloge-loopback.md)).
- **Ce que font les autres** : pilotage docs/blocs fonctionnels/plan FPGA (session 40e0).
- **Prochaine action** : design deux ports QSFP0+QSFP1 ; isoler le couple NIC/AOC.
- **Bloquants** : NIC `phys_state Disabled` ; AOC/NIC 40G ; lien `1-3.3 QSFP0` non relu des deux côtés.
- **Journal** : [la session](../../journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/).

### Session `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Pilotage docs, blocs fonctionnels, plan FPGA *(active)*

- **Id** : `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — [`plan.md`](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md).
- **Rôle** : pilotage local (GPU/CPU, sous-agents légers), intégration et docs.
- **Plan** : simplifier en-cours/manques/roadmaps (références + archives), définir les blocs fonctionnels, planifier les blocs FPGA ([plan](../implantation/plan-blocs-fpga.md)).
- **Ambition** : documents vivants courts et exacts, décisions techniques écrites.
- **Stratégie** : archiver les détails, référencer les fiches, valider par les portes Drave.
- **Objectif final** : refonte committée et poussée, prochaine action unique par programme.
- **Ce qu'elle fait** : réécrit [`en-cours`](en-cours.md), [`manques`](manques.md), [`roadmap`](roadmap.md) et les pages A/B/N/R ; crée [`capacites`](capacites.md), [`blocs-fonctionnels`](../theorie/blocs-fonctionnels.md), [`plan-blocs-fpga`](../implantation/plan-blocs-fpga.md) ; archive l'état détaillé du 19/12.
- **Ce que font les autres** : session FPGA A5.4 ci-dessus ; session Coût en pause (Windows).
- **Prochaine action** : valider/committer la refonte ; ensuite prototype `bloc_fonctionnel` (P0) et tests du ring (P1).
- **Bloquants** : aucun.
- **Journal** : [la session](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/).

## Ce qui est en cours

- **Maintenant** : contrat [`bloc fonctionnel`](../theorie/blocs-fonctionnels.md) ; plan FPGA [`plan-blocs-fpga.md`](../implantation/plan-blocs-fpga.md) ; A5.4 horloge corrigée, 3 liens DAC, NIC 0/2 ; les portes restent la référence ([references](references-non-regression.md)).
- **Poids fixe FPGA (candidat P2-lite / P0)** : fiche [`rapport-modele-poids-fixe-fpga.md`](../../reports/rapport-modele-poids-fixe-fpga.md) — MLP réel 224→2304→224 : int8 = 413 M20K (21,0 %), 3,25 µs théoriques (1 590 DSP × 200 MHz, borne), erreur chemin entier 1,26–1,33 % sur activations réelles ; ternaire PTQ 83,5 % ; lien hôte PCIe/NIC bloquant, licence Quartus jusqu'au 2026-12-24.
- **Tuile MLP FPGA M2/M3** : fiche [`rapport-tuile-mlp-fpga.md`](../../reports/rapport-tuile-mlp-fpga.md) — M2 bit-exact up 224 / down 2304 (0 divergence, négatif en échec) ; M3 Quartus : 1 115/1 119 ALM, 40 DSP, 9/66 M20K, cœur ≈ 224/221 MHz ; extrapolation MLP : 851 M20K (42,3 %), 707 compacté ; prochaine action : étage complet (ReLU/requantification, partage bancs) ou M4 JTAG.
- **Chantiers** : **C1**, **C2**, **C3**, **C4**, **C5**, **C6**, **C7** clos ou hors graphe — détails archivés ([archive](../archive/etat-detail-2026-12-19.md)), capacités résumées dans [`capacites.md`](capacites.md).
- **Veille et outils** : Sophontic/QSD/porte-perturbation mesurés et référencés dans [`reports/README.md`](../../reports/README.md) ; 113 portes, 111 vertes / 2 rouges tolérées à la dernière passe.

## Les chiffres de l'état

| invariant | valeur | contrôle |
|---|---|---|
| portes | **113** | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **1212** / **1689** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **165** | `docs/**/*.md` |
| dernière passe complète | **19/12 11 h 17** : 113 portes, 111 vertes, 2 rouges (`indice`, `melange`) | `work/portes/matin-1219/registre.txt` (local) |

## Les chantiers et leurs bloquants

| chantier | état court | bloquant / prochaine action | page |
|---|---|---|---|
| **A — le moteur** | A1–A8 mesurés ; A5.4 4/4 loopback, 3 liens DAC, NIC 0/2 ; A6.2 ÷10 local | **A5.4** NIC/AOC et 2 ports ; **A6.2** robustesse/30B ; **A3.4** runtime Colab | [A](roadmap-a-moteur.md) |
| **B — l'intelligence** | étage 1 : R0.7, B1–B12, I13 ; étage 2 : B13 partiel | **B10.3** encodeur ; **B13** T15/T132/T133 | [B](roadmap-b-intelligence.md) |
| **N — le natif** | DRVM, N3, N6.6f, N6.7 clos, N4 règles couvertes | **N1/N2/N4** seuils ; **R31** SFT ; **N6.6f** intégration ; N5 gelé | [N](roadmap-n-natif.md) |
| **R — le lecteur** | R0.1–R0.3/R0.6/R0.7 ; R21/R22/R31 prototypes ; R4.1–R4.3 | **R31** SFT ; **R1/R2/R3/R5** ; **R4.4** vérité humaine | [R](roadmap-r-lecteur.md) |

## Ce qui reste

**Prochaine action** : **A5.4** (lien 40G), **N2** (val appariée/second seed), **R31** (diagnostic contrôles SFT), **P0** (prototype bloc fonctionnel) → détail et ordre dans [`roadmap.md`](roadmap.md) et [`manques.md`](manques.md).

## Les questions ouvertes

- **A5.4 / FPGA** : quand le lien 40G tient-il ? → horloge 312,5 MHz corrigée, liens DAC OK ; isoler NIC/AOC et faire le design 2 ports ([fiche](../../reports/rapport-fpga-40g-horloge-loopback.md), [backlog A5.4](backlog/A5.4-fpga.md)) ; plan FPGA [`plan-blocs-fpga.md`](../implantation/plan-blocs-fpga.md).
- **A3.4 / Colab** : compte fourni le 19/12 → valider l'accès/runtime et lancer la recette ([roadmap A](roadmap-a-moteur.md)).
- **N1/N2** : quels leviers après les 3 graines et les corpus négatifs ? → corpus/objectif contrastif, val appariée ([manques](manques.md)).
- **Pensée / J4** : gold de pensée T15 et 41 désaccords → décision humaine ([manques](manques.md)).
- **R4.4 / R31** : vérité humaine scans et contrôles SFT → 10 pages à transcrire, diagnostic des 10 contrôles ([manques](manques.md)).

## La carte

[`capacites.md`](capacites.md) · [`manques.md`](manques.md) · [`roadmap.md`](roadmap.md) · [programme A](roadmap-a-moteur.md) · [B](roadmap-b-intelligence.md) · [N](roadmap-n-natif.md) · [R](roadmap-r-lecteur.md) · [blocs fonctionnels](../theorie/blocs-fonctionnels.md) · [plan FPGA](../implantation/plan-blocs-fpga.md) · [archive détaillée](../archive/etat-detail-2026-12-19.md) · [reports](../../reports/README.md) · [journal](../../journal/README.md).
