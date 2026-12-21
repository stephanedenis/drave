# En ce moment

**Mis à jour : 2026-12-21, 04 h 10 HNE (passe 115 : 111 vertes, 2 tolérées + 2 corrigées/rejouées ; 1 245 fiches / 1 722 JSON)**

> **État courant, pas histoire.** Une page courte pour entretenir : les **capacités** sont dans [`capacites.md`](capacites.md), les **manques** dans [`manques.md`](manques.md), le **plan** dans [`roadmap.md`](roadmap.md), le détail complet dans l'[archive](../archive/etat-detail-2026-12-19.md). Les sessions actives gardent leur plan lié.

## Sessions en cours

### Session `a1801d4d-74cf-44ec-a409-c240e11ff56c` — Chantiers FPGA *(en pause)*

- **Id** : `a1801d4d-74cf-44ec-a409-c240e11ff56c` — [`plan.md`](../../journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/plan.md).
- **Rôle** : FPGA (A5.4), 40G/ring.
- **Plan** : **A5.4 reporté (décision humaine 19/12)** ; acquis P2-lite/M2-M3 ; retest 4 JTAG/VJTAG/I2C/lien 40G en attente.
- **Ambition** : lien 40G.
- **Stratégie** : mesurer, consigner, isoler.
- **Objectif final** : lien NIC mesuré.
- **Ce qu'elle fait** : **horloge MAC/PCS 312,5 MHz** corrigée, **4/4 loopback** `0xA5A503E3`, **3 liens DAC** carte↔carte, **NIC 0/2** (`Disabled`) ; **P2-lite** MLP int8 413 M20K (21 %), 3,25 µs, erreur 1,26–1,33 %, **tuile M2/M3** bit-exact up/down, 1 115/1 119 ALM, 40 DSP, 9/66 M20K, cœur 224/221 MHz ([horloge](../../reports/rapport-fpga-40g-horloge-loopback.md), [poids fixe](../../reports/rapport-modele-poids-fixe-fpga.md), [tuile](../../reports/rapport-tuile-mlp-fpga.md)).
- **Ce que font les autres** : pilotage docs/blocs fonctionnels/suites immédiates (session 40e0).
- **Prochaine action** : **reporté** — intervention matérielle NIC/AOC/optique pour le lien 40G ; ne pas attendre.
- **Bloquants** : NIC `phys_state Disabled` ; AOC/NIC 40G ; lien `1-3.3 QSFP0` non relu des deux côtés.
- **Journal** : [la session](../../journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/).

### Session `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Pilotage docs, blocs fonctionnels, suites immédiates *(active)*

- **Id** : `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — [`plan.md`](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md).
- **Rôle** : pilotage local (GPU/CPU, sous-agents légers), intégration et docs.
- **Plan** : refonte docs (capacités/manques/roadmap/archive) ; P0/M1 DRVM/MLP et profil exécutable ; P1 ring hôte ; A6.2/N1/N2/R31 ; suivi A5.4 via session a1801d4d.
- **Ambition** : documents vivants courts et exacts, décisions techniques écrites.
- **Stratégie** : archiver les détails, référencer les fiches, valider par les portes Drave.
- **Objectif final** : suites immédiates mesurées/écrites/committées, prochaine action unique par programme.
- **Ce qu'elle fait** : P0 DRVM + A/B MLP réel (×6,24) + `Bloc`/garde moteur + **profils exécutables `matriciel` et `natif` Rust (tenseurs `bf.*`, trace/rejeu DRVF v4 de surface SHA identique, A/B réel écart 0,0 pour les deux, porte shell P1–P6 verte 4,1 s, 115 portes, 181 tests Rust, 18 Python P0)** ; P1 ring hôte (5 hops bit-exact, 12/12 négatifs) ; A6.2 politique quantifiée ; R31 ablation neg seule 2 graines 8/24, 72/72, 0 code ; **+57 docs : 9/24+9/24, 72/72, 0 code** ; **+127 docs : seed1 10/24 mais 71/72 + 1 code émis, seed2 9/24 72/72 → mitigé** ; **lr 1e-4 : 9/24+9/24, seed2 69/72 + 1 code → négatif** ; **supervision contenu 2x + refus conditionné : 10/24+8/24, 72/72+71/72 (typo), resumer 0/6 → mitigé** ; **curriculum 200 négatifs + checkpoints : seed1 11/24, seed2 9/24, 72/72+72/72, 0 code cible, resumer 0/6 → critère primaire réussi sur 2 graines** ; N1 20× **8k 2 graines (16/61, 14/61) + 16k 2 graines (reel 19/61 F1 0,5358 ; 18/61 F1 0,560 ; nature 48/45 ; externe 51/53 ; gabarits 99,0–99,5/95,0–96,0 %) → répliqué ; 24k (suite 16k seed1) : reel 16/61 F1 0,5366, nature 48/300 F1 0,4673, externe 55/500 F1 0,4124, gabarits 196/192 (200) → plateau/négatif exact réel** ; N2 large **32k : 2,7280/2,7150** ; **40k : val 2,7087 / test 2,7068, appariée 2,846/2,695/2,808** (test bat réf. 10 époques 2,7368, val au-dessus de 0,0252, porte 2,5 manque ~0,21) ; **hors-ligne H : porte verte, harnais 9 outils, banc 12 tâches (30B 11/12), 30B et bout en bout sous unshare, emballage/démo/manifeste** ; A5.4 reporté.
- **Ce que font les autres** : session FPGA A5.4 ci-dessus (reportée) ; session Coût en pause (Windows).
- **Prochaine action** : P0 trace/rejeu surface modèle + A/B corpus/GPU (GGUF refusé documenté) ; R31 checkpoints/curriculum ; N2 40k (en cours) ; N1 24k (en cours) ; A5.4 reporté.
- **Bloquants** : aucun.
- **Journal** : [la session](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/).

## Ce qui est en cours

- **Maintenant** : P0 profils `matriciel`/`natif` + porte 115 + `Native::open` modèle complet (9,5e-6) ; P1 ring ; A6.2 ; R31 curriculum 11/24+9/24 et copie 11/24+10/24, 72/72 sur 2 graines, resumer 0/6 ; N1 16k répliqué, lr5e-6 positif partiel répliqué (nature 57/47, reel 16/17), N1 24k plateau 16/61 ; N2 48k 2,6898/2,6904 (test>val, porte 2,5 manque ~0,19) ; H 30B 11/12 ; passe 114 portes (2 tolérées, 3 corrigées) ([roadmap](roadmap.md)).
- **P0 exécutable/natif/porte/modèle — fait 20/12** : profils `matriciel` dense et `natif` creux, trace/rejeu DRVF v4 de surface SHA identique, refus nommés, porte verte 4,1 s (P1–P6) ; `Native::open` intégré au modèle complet (variante `b0` FFN dense, 256 logits écart 9,5e-6, GGUF refusé) ; A/B MLP 0,0 ; corpus 6 prompts modèle (1,14e-5 ≤ bruit 1,53e-5) ; 181 tests Rust + 19 Python P0 ([porte/natif](../../reports/rapport-bloc-fonctionnel-porte-natif.md), [modèle](../../reports/rapport-bloc-fonctionnel-modele-complet.md)) ; reste trace modèle, GGUF, A/B corpus/GPU.
- **Hors-ligne (H) — fait 20/12** : porte verte sous `unshare -rn` (réseau externe bloqué, sockets produit interdites, CLI/drave inspect/harnais + 0,6 B local) ; **30 B et harnais+0,6B/30B auto-démarrés vérifiés sous `unshare -rn`** (lecture `note.md`, réponse correcte, externe bloqué) ; harnais 9 outils allowlistés/sandbox/trace SHA ; banc 12 tâches : oracle 12/12, vide 0/12, 0,6B 4/12, 30B 11/12 ([notice](../produit/hors-ligne.md), [porte](../../reports/rapport-hors-ligne-porte.md), [harnais](../../reports/rapport-harnais-local.md)).
- **A5.4 — reporté (décision humaine 19/12)** : horloge 312,5 MHz, loopback 4/4, 3 liens DAC, NIC 0/2 ; P2-lite MLP int8 413 M20K (21 %), 3,25 µs, erreur 1,26–1,33 % ; tuile M2/M3 bit-exact, 1 115/1 119 ALM, 40 DSP, 9/66 M20K, 224/221 MHz ; lien 40G en attente d'intervention NIC/AOC/optique ([plan FPGA](../implantation/plan-blocs-fpga.md)).
- **MLP FPGA M2b/M3b** : fiche [`rapport-tuile-mlp-fpga.md`](../../reports/rapport-tuile-mlp-fpga.md) — chaîne complète 224→2304→224 bit-exacte (2 560 comparaisons, 0 divergence, négatif en échec) ; bloc biais+ReLU+requantification 1 469 ALM, 41 DSP, 10 M20K, cœur ≈ 214 MHz ; extrapolation 855–982 M20K, 38 blocs 1 558 DSP ; prochaine : stockage résident + réduction multi-tuiles.
- **Chantiers** : **C1**, **C2**, **C3**, **C4**, **C5**, **C6**, **C7** clos ou hors graphe — détails archivés ([archive](../archive/etat-detail-2026-12-19.md)), capacités résumées dans [`capacites.md`](capacites.md).
- **Veille et outils** : Sophontic/QSD/porte-perturbation mesurés et référencés dans [`reports/README.md`](../../reports/README.md) ; **115 portes** (passe 21/12 01:53→03:59 : 111 vertes, 2 tolérées `indice`/`melange`, 2 transitoires `interlingua`/`n3-court` corrigées/rejouées vertes → 113/2 effectif ; `porte-bloc-fonctionnel` verte 4 s).

## Les chiffres de l'état

| invariant | valeur | contrôle |
|---|---|---|
| portes | **115** | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **1245** / **1722** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **166** | `docs/**/*.md` |
| dernière passe complète | **21/12 01 h 53 → 03 h 59** : 115 portes, 111 vertes, 2 tolérées (`indice`, `melange`), 2 transitoires (`interlingua`, `n3-court`) corrigées/rejouées vertes | `work/portes-1221-01h53/registre.txt` (local) |

## Les chantiers et leurs bloquants

| chantier | état court | bloquant / prochaine action | page |
|---|---|---|---|
| **A — le moteur** | A1–A8 mesurés ; P0 `Bloc`/garde + **profils `matriciel`/`natif` Rust** + **porte shell P1–P6 (115 portes)** + **intégration `Native::open` modèle complet** (logits 9,5e-6) + A/B MLP réel ; A5.4 4/4 loopback, 3 liens DAC, NIC 0/2, P2-lite/M2-M3 ; A6.2 ÷10 local + politique quantifiée | **P0** trace surface modèle + A/B corpus/GPU (GGUF refusé) ; **A5.4 reporté** (NIC/AOC/optique, intervention matérielle) ; **A6.2** robustesse/30B ; **A3.4** runtime Colab | [A](roadmap-a-moteur.md) |
| **B — l'intelligence** | étage 1 : R0.7, B1–B12, I13 ; étage 2 : B13 partiel | **B10.3** encodeur ; **B13** T15/T132/T133 | [B](roadmap-b-intelligence.md) |
| **N — le natif** | DRVM, N3, N6.6f, N6.7 clos, N4 règles couvertes ; N1 20× **8k 2 graines (16/61, 14/61) + 16k 2 graines (19/61 F1 0,5358 ; 18/61 F1 0,560 ; nature 48/45 ; externe 51/53 ; gabarits 99,0–99,5/95,0–96,0 %) — répliqué ; 24k lr1e-5 reel 16/61 (plateau) ; 24k lr5e-6 reel 16/61, nature 57/300 F1 0,4757, externe 59/500, gabarits 199/192 (positif partiel)** ; **N2 large 32k : 2,7280/2,7150 ; 40k : 2,7087/2,7068, appariée 2,846/2,695/2,808 (test bat réf. 10 époques, val manque 0,0252)** | **N1** lr/contrastif ou 24k (50 % exact loin, 30,3 %) ; **N2** 40k/curriculum (porte 2,5 manque ~0,22, test≤val), 3mo épuisé ; **N4** zéro-shot ; **N6.6f** intégration ; N5 gelé | [N](roadmap-n-natif.md) |
| **R — le lecteur** | R0.1–R0.3/R0.6/R0.7 ; R21/R22/R31 prototypes ; R4.1–R4.3 ; R31 ablation neg seule 2 graines : 8/24, 72/72, 0 code ; 112 o format 6/6 contenu 0/6 ; **+57 docs : 9/24+9/24, 0 code** ; **+127 docs : seed1 10/24 mais 71/72 + 1 code, seed2 9/24 72/72 (mitigé)** ; **lr 1e-4 : 9/24+9/24, seed2 69/72 + 1 code (négatif)** ; **supervision+refus : 10/24+8/24, 72/72+71/72 (typo), resumer 0/6 → mitigé** ; **curriculum : seed1 11/24, seed2 9/24, 72/72+72/72, 0 code, resumer 0/6 → primaire réussi** ; **copie : seed1 11/24, seed2 10/24, 72/72+72/72, 0 code, resumer 0/6 → léger +1 test** | **R31** lecture ciblée distracteurs/contrastif, test ≥ 80 %, hors synthétique ; **R1/R2/R3/R5** ; **R4.4** vérité humaine | [R](roadmap-r-lecteur.md) |
| **H — hors-ligne** | porte hors-ligne verte ; harnais local 9 outils ; banc 12 tâches (30B 11/12, 0.6B 4/12) ; 30B et harnais bout en bout sous unshare | **H** 30B sous porte + tâches réelles variées ; **W4** qualité native | [notice](../produit/hors-ligne.md) · [bilan 8 h](../../reports/rapport-hors-ligne-8h.md) |

## Ce qui reste

**Prochaine action** : **P0** trace surface modèle + A/B corpus/GPU (GGUF refusé) ; **R31** lecture ciblée distracteurs/contrastif ; **N2** 56k/curriculum ; **N1** objectif contrastif/corpus réel ciblé (lr5e-6 répliqué positif partiel nature/externe/gabarits) ; **A5.4 reporté** → [`roadmap.md`](roadmap.md) et [`manques.md`](manques.md).

## Les questions ouvertes

- **A5.4 / FPGA** : **reporté (décision humaine 19/12)** — horloge 312,5 MHz et 3 liens DAC acquis ; lien NIC 0/2 → intervention matérielle NIC/AOC/optique pour le lien 40G ([fiche](../../reports/rapport-fpga-40g-horloge-loopback.md), [backlog A5.4](backlog/A5.4-fpga.md)) ; plan FPGA [`plan-blocs-fpga.md`](../implantation/plan-blocs-fpga.md).
- **A3.4 / Colab** : compte fourni le 19/12 → valider l'accès/runtime et lancer la recette ([roadmap A](roadmap-a-moteur.md)).
- **N1/N2** : N1 16k **répliqué 2 graines** : reel 19/61 F1 0,5358 et 18/61 F1 0,560 (moyenne 18,5/61, F1 0,548), externe 51/53, nature 48/45, gabarits ≥95 % — **24k lr1e-5 plateau (16/61) ; 24k lr5e-6 2 graines : reel 16/17 (moyenne 16,5, F1 0,553), nature 57/47 (moyenne 52), externe 59/58 (58,5), gabarits 199/199-192/193 → positif partiel répliqué nature/externe/gabarits/F1, reel sous 16k** ; 50 % exact loin ; N2 large **32k : 2,7280/2,7150, val appariée 2,86/2,68/2,80**, test bat la référence 10 époques (2,7368) mais val au-dessus (2,6835) ; porte 2,5 manque ~0,22, test≤val → 40k/curriculum ([manques](manques.md)).
- **Pensée / J4** : gold de pensée T15 et 41 désaccords → décision humaine ([manques](manques.md)).
- **R4.4 / R31** : R31 ablation neg seule 2 graines (8/24, 72/72, 0 code) ; **+57 docs : 9/24+9/24, 0 code** ; **+127 docs : seed1 10/24 mais 71/72 + 1 code, seed2 9/24 72/72 (mitigé)** ; **lr 1e-4 : 9/24+9/24, seed2 69/72 + 1 code (négatif)** ; **supervision+refus : 10/24+8/24, 72/72+71/72 (typo), resumer 0/6 → mitigé** ; **curriculum : 11/24+9/24, 72/72 sur 2 graines, 0 code cible, resumer 0/6 → primaire réussi** ; **copie/lecture : 11/24+10/24, 72/72, 0 code, resumer 0/6 → léger +1 test** → lecture ciblée distracteurs/contrastif ; R4.4 : 10 pages à transcrire ([manques](manques.md)).

## La carte

[`capacites.md`](capacites.md) · [`manques.md`](manques.md) · [`roadmap.md`](roadmap.md) · [programme A](roadmap-a-moteur.md) · [B](roadmap-b-intelligence.md) · [N](roadmap-n-natif.md) · [R](roadmap-r-lecteur.md) · [blocs fonctionnels](../theorie/blocs-fonctionnels.md) · [plan FPGA](../implantation/plan-blocs-fpga.md) · [archive détaillée](../archive/etat-detail-2026-12-19.md) · [reports](../../reports/README.md) · [journal](../../journal/README.md).
