# En ce moment

**Mis à jour : 2026-12-21, 11 h 00 HNE (priorité T — T0/T1 faits ; F0 fr-RSN fait ; 1 250 fiches / 1 727 JSON)**

> **État courant, pas histoire.** Une page courte pour entretenir : les **capacités** sont dans [`capacites.md`](capacites.md), les **manques** dans [`manques.md`](manques.md), le **plan** dans [`roadmap.md`](roadmap.md), le détail complet dans l'[archive](../archive/etat-detail-2026-12-19.md). Les sessions actives gardent leur plan lié.

## Sessions en cours

### Session `85de8da3-77bb-49c2-b528-794d39c04040` — Priorité T : traduction RSN du Gutenberg multilingue au paragraphe *(active)*

- **Id** : `85de8da3-77bb-49c2-b528-794d39c04040` — [`plan.md`](../../journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/plan.md).
- **Rôle** : priorité T — traduction RSN du Gutenberg multilingue au paragraphe.
- **Plan** : **T0 ✅** banc 16 paires / 26 321 paires 1:1 / plancher macro 23,01 ; **T1 ✅ négatif** baseline RSN/interlingua 15,87 contre plancher 23,33 (0/30 directions positives) ; **T2** modules langue (prochaine) ; **T3** décodeur ; **T4/T5** portes ([roadmap T](roadmap-t-traduction.md)).
- **Ambition** : traduire des paragraphes du corpus Gutenberg via la RSN, chrF/plancher mesurés.
- **Stratégie** : figer corpus/alignement, baseline négative mesurée, puis modules langue et décodeur, portes et contrôles.
- **Objectif final** : porte de traduction RSN au paragraphe au-dessus du plancher sur chaque paire documentée.
- **Ce qu'elle fait** : **T0 fait** (16 paires, 26 321 paires 1:1, plancher macro **23,01**, fuite 0) ; **T1 fait — négatif** : 15,87 contre plancher 23,33 (−7,46, 0/30), interlingua fidèle 11 180/11 180, langue permutée 0/30, allemand 1,61 préd./par ([T0](../../reports/rapport-traduction-rsn-t0.md), [T1](../../reports/rapport-traduction-rsn-t1.md)).
- **Ce que font les autres** : session 40e0 en pause ; session FPGA a1801d4d en pause.
- **Prochaine action** : **T2** — modules langue (analyse + réalisation RSN→surface) pour en/fr puis de/es, spécifier l'implantation dans `docs/implantation/`, mesurer couverture lexicale et parité Python/Rust ([R53](backlog/R53-traduction-rsn-paragraphe.md)).
- **Bloquants** : aucun ; Dracula FR bloquée, Pride EN→DE exploratoire ; allemand/espagnol à couvrir en T2.
- **Journal** : [la session](../../journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/).

### Session `3e90c861-2b12-456d-9251-4f26ed24fa46` — Modèle linguistique fr-RSN en logique floue *(active)*

- **Id** : `3e90c861-2b12-456d-9251-4f26ed24fa46` — [`plan.md`](../../journal/sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/plan.md).
- **Rôle** : modèle fr-RSN flou (CPU).
- **Plan** : **F0 ✅** modèle fr→RSN→fr flou CPU (structure/style + pack FR, 4 documents, contrôles) ; **F1** gold/sémantique (prochaine) ([F](roadmap-fr-rsn.md)).
- **Ambition** : analyser/réaliser des documents français complets vers/depuis la RSN floue.
- **Stratégie** : couches séparées, aller-retour + miroir, ablations, portabilité.
- **Objectif final** : modèle fr-RSN mesuré, reproductible, couches universelles portables.
- **Ce qu'elle fait** : **F0 ✅** RSN valide 4/4, complet exact 4/4 (chrF 100), sans structure 85,93 (0/4), sémantique 18,63 (atomes 1,000), sonde style 81,25 % (p 0,005), portabilité EN ; 14 tests ([fiche](../../reports/rapport-modele-fr-rsn.md), [JSON](../../reports/fr-rsn.json)).
- **Ce que font les autres** : T0/T1 ; FPGA/40e0 en pause.
- **Prochaine action** : **F1** — gold structure/style + réalisation sémantique ; puis **F2** pack `en` ([roadmap F](roadmap-fr-rsn.md)).
- **Bloquants** : aucun.
- **Journal** : [la session](../../journal/sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/).
### Session `a1801d4d-74cf-44ec-a409-c240e11ff56c` — Chantiers FPGA *(en pause)*

- **Id** : `a1801d4d-74cf-44ec-a409-c240e11ff56c` — [`plan.md`](../../journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/plan.md).
- **Rôle** : FPGA (A5.4), 40G/ring.
- **Plan** : **A5.4 reporté (décision humaine 19/12)** ; acquis P2-lite/M2-M3 ; retest 4 JTAG/VJTAG/I2C/lien 40G en attente.
- **Ambition** : lien 40G.
- **Stratégie** : mesurer, consigner, isoler.
- **Objectif final** : lien NIC mesuré.
- **Ce qu'elle fait** : P2-lite MLP int8, tuile M2/M3 bit-exact ; A5.4 reporté.
- **Ce que font les autres** : pilotage docs/blocs fonctionnels/suites immédiates (session 40e0).
- **Prochaine action** : **reporté** — intervention matérielle NIC/AOC/optique pour le lien 40G ; ne pas attendre.
- **Bloquants** : NIC `phys_state Disabled` ; AOC/NIC 40G ; lien `1-3.3 QSFP0` non relu des deux côtés.
- **Journal** : [la session](../../journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/).

### Session `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Pilotage docs, blocs fonctionnels, suites immédiates *(en pause)*

- **Id** : `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — [`plan.md`](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md).
- **Rôle** : pilotage local (GPU/CPU, sous-agents légers), intégration et docs.
- **Plan** : refonte docs ; P0/M1 DRVM/MLP ; P1 ring hôte ; A6.2/N1/N2/R31 ; suivi A5.4 via a1801d4d.
- **Ambition** : documents vivants courts et exacts, décisions écrites.
- **Stratégie** : archiver les détails, référencer les fiches, valider par les portes Drave.
- **Objectif final** : suites immédiates mesurées/écrites/committées, prochaine action unique par programme.
- **Ce qu'elle fait** : nuit autonome livrée ; pause pour la priorité T.
- **Ce que font les autres** : session FPGA A5.4 ci-dessus (reportée) ; session Coût en pause (Windows).
- **Prochaine action** : en pause — priorité T dans la session 85de8da3.
- **Bloquants** : aucun.
- **Journal** : [la session](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/).

## Ce qui est en cours

- **Maintenant** : **T/R53** T0/T1 faits, **T2** prochaine ; **F0 fr-RSN fait** ; P0, R31, N1, N2 48k, H 30B ([roadmap](roadmap.md)).
- **Priorité T — traduction RSN/Gutenberg** : **T0 ✅** 16 paires, 26 321 paires 1:1, plancher macro **23,01**, fuite 0 ; **T1 ✅ négatif** RSN/interlingua **15,87** contre plancher **23,33** (−7,46, 0/30), langue permutée 0/30 ([T0](../../reports/rapport-traduction-rsn-t0.md), [T1](../../reports/rapport-traduction-rsn-t1.md), [T](roadmap-t-traduction.md)).
- **Modèle fr-RSN (F0) — fait 21/12** : RSN valide 4/4, complet exact 4/4 (chrF 100), sans structure 85,93 (0/4), sémantique 18,63 (atomes 1,000) ; sonde style 81,25 % (p 0,005), portabilité EN ([fiche](../../reports/rapport-modele-fr-rsn.md), [JSON](../../reports/fr-rsn.json), [F](roadmap-fr-rsn.md)).
- **P0 exécutable/natif/porte/modèle — fait 20/12** : profils `matriciel`/`natif`, porte 115 (4,1 s), `Native::open` modèle complet (9,5e-6), A/B MLP 0,0 ; 181 Rust + 19 Python ([porte](../../reports/rapport-bloc-fonctionnel-porte-natif.md), [modèle](../../reports/rapport-bloc-fonctionnel-modele-complet.md)).
- **Hors-ligne (H) — fait 20/12** : porte `unshare -rn`, harnais 9 outils, banc 12 tâches (oracle 12/12, vide 0/12, 0,6B 4/12, 30B 11/12) ([notice](../produit/hors-ligne.md), [porte](../../reports/rapport-hors-ligne-porte.md)).
- **Nuit autonome 19:45→08:00** : P0, R31 (72/72, 0 code), N2 48k 2,6898/2,6904, N1 lr5e-6 répliqué partiel, 2 passes 115 → 113/2 ([bilan](../../reports/rapport-nuit-autonome-1221.md)).
- **A5.4 — reporté (décision humaine 19/12)** : horloge 312,5 MHz, loopback 4/4, 3 liens DAC, NIC 0/2 ; P2-lite MLP int8 413 M20K, 3,25 µs ; tuile M2/M3 bit-exact ; lien 40G en attente NIC/AOC/optique ([plan FPGA](../implantation/plan-blocs-fpga.md)).
- **Chantiers** : **C1**, **C2**, **C3**, **C4**, **C5**, **C6**, **C7** clos ou hors graphe — détails archivés ([archive](../archive/etat-detail-2026-12-19.md)), capacités résumées dans [`capacites.md`](capacites.md).
- **Veille et outils** : Sophontic/QSD/porte-perturbation référencés dans [`reports/README.md`](../../reports/README.md) ; **115 portes** (passe 21/12 04:10→06:16 : 112 vertes, 2 tolérées `indice`/`melange`, `n3-court` rejouée verte → 113/2 ; `porte-bloc-fonctionnel` verte 4 s).

## Les chiffres de l'état

| invariant | valeur | contrôle |
|---|---|---|
| portes | **115** | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **1250** / **1727** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **170** | `docs/**/*.md` |
| dernière passe complète | **21/12 04 h 10 → 06 h 16** : 115 portes, 112 vertes, 2 tolérées (`indice`, `melange`), 1 transitoire (`n3-court`, CV 25 %) corrigée/rejouée verte → 113/2 effectif | `work/portes-1221-04h10/registre.txt` (local) |

## Les chantiers et leurs bloquants

| chantier | état court | bloquant / prochaine action | page |
|---|---|---|---|
| **A — le moteur** | A1–A8 ; P0 `Bloc`/garde, profils `matriciel`/`natif` Rust, porte 115, `Native::open` modèle complet (9,5e-6), A5.4 loopback 4/4, 3 DAC, NIC 0/2, A6.2 politique quantifiée | **P0** trace surface + A/B corpus/GPU ; **A5.4 reporté** ; **A6.2** robustesse/30B ; **A3.4** Colab | [A](roadmap-a-moteur.md) |
| **B — l'intelligence** | étage 1 : R0.7, B1–B12, I13 ; étage 2 : B13 partiel | **B10.3** encodeur ; **B13** T15/T132/T133 | [B](roadmap-b-intelligence.md) |
| **N — le natif** | DRVM, N3, N6.6f, N6.7 clos, N4 règles couvertes ; N1 20× **8k 2 graines (16/61, 14/61) + 16k 2 graines (19/61 F1 0,5358 ; 18/61 F1 0,560 ; nature 48/45 ; externe 51/53 ; gabarits 99,0–99,5/95,0–96,0 %) — répliqué ; 24k lr1e-5 reel 16/61 (plateau) ; 24k lr5e-6 reel 16/61, nature 57/300 F1 0,4757, externe 59/500, gabarits 199/192 (positif partiel)** ; **N2 large 32k : 2,7280/2,7150 ; 40k : 2,7087/2,7068, appariée 2,846/2,695/2,808 (test bat réf. 10 époques, val manque 0,0252)** | **N1** lr/contrastif ou 24k (50 % exact loin, 30,3 %) ; **N2** 40k/curriculum (porte 2,5 manque ~0,22, test≤val), 3mo épuisé ; **N4** zéro-shot ; **N6.6f** intégration ; N5 gelé | [N](roadmap-n-natif.md) |
| **R — le lecteur** | R0.1–R0.3/R0.6/R0.7 ; R21/R22/R31 prototypes ; R4.1–R4.3 ; R31 ablation neg seule 2 graines : 8/24, 72/72, 0 code ; 112 o format 6/6 contenu 0/6 ; **+57 docs : 9/24+9/24, 0 code** ; **+127 docs : seed1 10/24 mais 71/72 + 1 code, seed2 9/24 72/72 (mitigé)** ; **lr 1e-4 : 9/24+9/24, seed2 69/72 + 1 code (négatif)** ; **supervision+refus : 10/24+8/24, 72/72+71/72 (typo), resumer 0/6 → mitigé** ; **curriculum : seed1 11/24, seed2 9/24, 72/72+72/72, 0 code, resumer 0/6 → primaire réussi** ; **copie : seed1 11/24, seed2 10/24, 72/72+72/72, 0 code, resumer 0/6 → léger +1 test** | **R31** lecture ciblée distracteurs/contrastif, test ≥ 80 %, hors synthétique ; **R1/R2/R3/R5** ; **R4.4** vérité humaine | [R](roadmap-r-lecteur.md) |
| **H — hors-ligne** | porte hors-ligne verte ; harnais local 9 outils ; banc 12 tâches (30B 11/12, 0.6B 4/12) ; 30B et harnais bout en bout sous unshare | **H** 30B sous porte + tâches réelles variées ; **W4** qualité native | [notice](../produit/hors-ligne.md) · [bilan 8 h](../../reports/rapport-hors-ligne-8h.md) |
| **T — traduction RSN** | **T0 ✅** 16 paires, 26 321 paires 1:1, plancher test macro 23,01, fuite 0 ; **T1 ✅ négatif** baseline RSN/interlingua 15,87 contre plancher 23,33 (0/30), interlingua fidèle 11 180/11 180, langue cible permutée 0/30 | **T2** modules langue (prochaine) ; **T3** décodeur | [T](roadmap-t-traduction.md) · [T1](../../reports/rapport-traduction-rsn-t1.md) · [T0](../../reports/rapport-traduction-rsn-t0.md) · [audit](../../reports/rapport-rsn-traduction-gutenberg.md) |
| **F — fr-RSN** | **F0 ✅** structure/style + pack FR, RSN v0 étendue, 4 modes ; complet exact 4/4 (chrF 100), sémantique 18,63 (atomes 1,000), sonde style 81,25 % (p 0,005), portabilité EN | **F1** gold + sémantique ; **F2** pack `en` | [F](roadmap-fr-rsn.md) · [fiche](../../reports/rapport-modele-fr-rsn.md) |

## Ce qui reste

**Prochaine action** : **Priorité T — R53/T2** modules langue (analyse + réalisation RSN→surface) pour en/fr puis de/es, spécifier l'implantation dans `docs/implantation/`, mesurer couverture lexicale et parité Python/Rust ([roadmap T](roadmap-t-traduction.md), [T1](../../reports/rapport-traduction-rsn-t1.md)) ; **F1** — gold structure/style + réalisation sémantique contextuelle ([roadmap F](roadmap-fr-rsn.md)) ; le reste hors priorité : **P0** trace surface modèle + A/B corpus/GPU, **R31** lecture ciblée distracteurs/contrastif, **N2** 56k/curriculum, **N1** objectif contrastif, **A5.4 reporté** → [`roadmap.md`](roadmap.md) et [`manques.md`](manques.md).

## Les questions ouvertes

- **A5.4 / A3.4** : A5.4 **reporté (décision humaine 19/12)** — horloge 312,5 MHz et 3 liens DAC acquis, NIC 0/2 → intervention matérielle NIC/AOC/optique ([fiche](../../reports/rapport-fpga-40g-horloge-loopback.md), [backlog A5.4](backlog/A5.4-fpga.md)) ; A3.4 compte Colab fourni → valider accès/runtime et lancer la recette ([roadmap A](roadmap-a-moteur.md)).
- **N1/N2** : N1 16k répliqué 2 graines (reel 18,5/61, F1 0,548 ; nature 48/45 ; externe 51/53 ; gabarits ≥95 %) ; 24k lr5e-6 positif partiel (reel 16,5/61) ; 50 % exact loin ; N2 large 40k val 2,7087/test 2,7068, porte 2,5 manque ~0,21, test≤val → 56k/curriculum ([manques](manques.md)).
- **R4.4 / R31** : R31 curriculum 11/24+9/24 et copie 11/24+10/24, 72/72 sur 2 graines, 0 code cible, `resumer` 0/6 → lecture ciblée distracteurs/contrastif ; R4.4 10 pages réelles à transcrire ([manques](manques.md)).
- **T — traduction RSN** : T0/T1 faits (T1 négatif : 15,87 vs 23,33, 0/30 ; allemand 1,61 préd./par, 31,45 % vides) → restent : « simple », élargissement du corpus, Qwen local, modules T2 ([roadmap T](roadmap-t-traduction.md), [T1](../../reports/rapport-traduction-rsn-t1.md)).
- **F — fr-RSN** : pas de gold humain structure/style ; sémantique = squelette `atome|POS` (chrF 18,63) → **F1** gold/validation et réalisation contextuelle, puis pack `en` ([roadmap F](roadmap-fr-rsn.md)).

## La carte

[`capacites.md`](capacites.md) · [`manques.md`](manques.md) · [`roadmap.md`](roadmap.md) · [programme A](roadmap-a-moteur.md) · [T](roadmap-t-traduction.md) · [F](roadmap-fr-rsn.md) · [B](roadmap-b-intelligence.md) · [N](roadmap-n-natif.md) · [R](roadmap-r-lecteur.md) · [blocs fonctionnels](../theorie/blocs-fonctionnels.md) · [plan FPGA](../implantation/plan-blocs-fpga.md) · [archive détaillée](../archive/etat-detail-2026-12-19.md) · [reports](../../reports/README.md) · [journal](../../journal/README.md).
