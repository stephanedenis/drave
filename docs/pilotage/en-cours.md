# En ce moment

**Mis à jour : 2026-12-21, 09 h 32 HNE (priorité T — traduction RSN/Gutenberg ; 1 247 fiches / 1 724 JSON)**

> **État courant, pas histoire.** Une page courte pour entretenir : les **capacités** sont dans [`capacites.md`](capacites.md), les **manques** dans [`manques.md`](manques.md), le **plan** dans [`roadmap.md`](roadmap.md), le détail complet dans l'[archive](../archive/etat-detail-2026-12-19.md). Les sessions actives gardent leur plan lié.

## Sessions en cours

### Session `85de8da3-77bb-49c2-b528-794d39c04040` — Priorité T : traduction RSN du Gutenberg multilingue au paragraphe *(active)*

- **Id** : `85de8da3-77bb-49c2-b528-794d39c04040` — [`plan.md`](../../journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/plan.md).
- **Rôle** : priorité T — traduction RSN du Gutenberg multilingue au paragraphe.
- **Plan** : audit 21/12 : RSN mature en format/preuve, pas moteur de traduction ; **T0** inventaire/alignement/banc ; **T1** baseline RSN ; **T2** modules langue ; **T3** décodeur ; **T4/T5** portes et hors-ligne ([roadmap T](roadmap-t-traduction.md)).
- **Ambition** : traduire des paragraphes simples dans les langues du corpus Gutenberg multilingue via la RSN, avec chrF/plancher mesurés.
- **Stratégie** : figer corpus/alignement d'abord, baseline négative mesurée, puis modules langue et décodeur, portes et contrôles.
- **Objectif final** : porte de traduction RSN au paragraphe au-dessus du plancher sur chaque paire/langue documentée.
- **Ce qu'elle fait** : session préparée le 21/12 ; T0 à lancer (inventaire, alignement, banc chrF/plancher) ; RSN v0/interlingua acquis comme format, pas comme traduction.
- **Ce que font les autres** : session 40e0 en pause (nuit autonome livrée) ; session FPGA a1801d4d en pause.
- **Prochaine action** : **T0** — figer l'inventaire Gutenberg multilingue (langues/œuvres/paires), l'alignement au paragraphe et le banc chrF/plancher avec contrôle de fuite ([R53](backlog/R53-traduction-rsn-paragraphe.md)).
- **Bloquants** : aucun ; corpus local partiel (4 langues documentées, versions manquantes à nommer en T0).
- **Journal** : [la session](../../journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/).

### Session `a1801d4d-74cf-44ec-a409-c240e11ff56c` — Chantiers FPGA *(en pause)*

- **Id** : `a1801d4d-74cf-44ec-a409-c240e11ff56c` — [`plan.md`](../../journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/plan.md).
- **Rôle** : FPGA (A5.4), 40G/ring.
- **Plan** : **A5.4 reporté (décision humaine 19/12)** ; acquis P2-lite/M2-M3 ; retest 4 JTAG/VJTAG/I2C/lien 40G en attente.
- **Ambition** : lien 40G.
- **Stratégie** : mesurer, consigner, isoler.
- **Objectif final** : lien NIC mesuré.
- **Ce qu'elle fait** : P2-lite MLP int8, tuile M2/M3 bit-exact ; **A5.4 reporté** (NIC/AOC/optique).
- **Ce que font les autres** : pilotage docs/blocs fonctionnels/suites immédiates (session 40e0).
- **Prochaine action** : **reporté** — intervention matérielle NIC/AOC/optique pour le lien 40G ; ne pas attendre.
- **Bloquants** : NIC `phys_state Disabled` ; AOC/NIC 40G ; lien `1-3.3 QSFP0` non relu des deux côtés.
- **Journal** : [la session](../../journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/).

### Session `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Pilotage docs, blocs fonctionnels, suites immédiates *(en pause)*

- **Id** : `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — [`plan.md`](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md).
- **Rôle** : pilotage local (GPU/CPU, sous-agents légers), intégration et docs.
- **Plan** : refonte docs (capacités/manques/roadmap/archive) ; P0/M1 DRVM/MLP et profil exécutable ; P1 ring hôte ; A6.2/N1/N2/R31 ; suivi A5.4 via session a1801d4d.
- **Ambition** : documents vivants courts et exacts, décisions techniques écrites.
- **Stratégie** : archiver les détails, référencer les fiches, valider par les portes Drave.
- **Objectif final** : suites immédiates mesurées/écrites/committées, prochaine action unique par programme.
- **Ce qu'elle fait** : nuit autonome livrée (P0 natif/porte 115/modèle complet, R31 curriculum/copie, N2 48k, N1 lr5e-6 2 graines, 2 passes 115 → 113/2) ; pause pour la priorité T.
- **Ce que font les autres** : session FPGA A5.4 ci-dessus (reportée) ; session Coût en pause (Windows).
- **Prochaine action** : en pause — travaux livrés ; priorité T dans la session 85de8da3.
- **Bloquants** : aucun.
- **Journal** : [la session](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/).

## Ce qui est en cours

- **Maintenant** : priorité **T/R53** (T0 inventaire/alignement/banc Gutenberg) ; P0 natif/porte 115/modèle complet ; R31 curriculum/copie ; N1 lr5e-6 répliqué ; N2 48k 2,6898/2,6904 (test>val) ; H 30B 11/12 ; passe 115 → 113/2 effectif ([roadmap](roadmap.md)).
- **Priorité T — traduction RSN/Gutenberg (nouvelle priorité 21/12)** : audit : RSN mature comme format/preuve (42/42, 300/300, 128 tests), pas comme moteur (décodeur chrF 5,3–7,8 contre plancher 39,6 ; pas de banc Gutenberg) → T0 inventaire/alignement/banc, T1 baseline RSN, T2 modules langue, T3 décodeur, T4/T5 porte hors-ligne ([audit](../../reports/rapport-rsn-traduction-gutenberg.md), [T](roadmap-t-traduction.md), [R53](backlog/R53-traduction-rsn-paragraphe.md)).
- **P0 exécutable/natif/porte/modèle — fait 20/12** : profils `matriciel`/`natif`, porte 115 verte 4,1 s (P1–P6), `Native::open` modèle complet (logits 9,5e-6), A/B MLP 0,0 ; 181 Rust + 19 Python P0 ; reste trace modèle/GGUF ([porte](../../reports/rapport-bloc-fonctionnel-porte-natif.md), [modèle](../../reports/rapport-bloc-fonctionnel-modele-complet.md)).
- **Hors-ligne (H) — fait 20/12** : porte verte sous `unshare -rn` (réseau externe bloqué, sockets produit interdites, CLI/drave inspect/harnais + 0,6 B local) ; **30 B et harnais+0,6B/30B auto-démarrés vérifiés sous `unshare -rn`** (lecture `note.md`, réponse correcte, externe bloqué) ; harnais 9 outils allowlistés/sandbox/trace SHA ; banc 12 tâches : oracle 12/12, vide 0/12, 0,6B 4/12, 30B 11/12 ([notice](../produit/hors-ligne.md), [porte](../../reports/rapport-hors-ligne-porte.md), [harnais](../../reports/rapport-harnais-local.md)).
- **Nuit autonome 19:45→08:00** : P0 natif/porte 115/modèle complet ; R31 curriculum 11/24+9/24 et copie 11/24+10/24 (72/72 sur 2 graines, resumer 0/6) ; N2 48k 2,6898/2,6904 (test>val) ; N1 lr5e-6 répliqué partiel (nature 57/47, reel 16/17) ; 2 passes 115 → 113/2 ; [bilan](../../reports/rapport-nuit-autonome-1221.md).
- **A5.4 — reporté (décision humaine 19/12)** : horloge 312,5 MHz, loopback 4/4, 3 liens DAC, NIC 0/2 ; P2-lite MLP int8 413 M20K (21 %), 3,25 µs, erreur 1,26–1,33 % ; tuile M2/M3 bit-exact, 1 115/1 119 ALM, 40 DSP, 9/66 M20K, 224/221 MHz ; lien 40G en attente d'intervention NIC/AOC/optique ([plan FPGA](../implantation/plan-blocs-fpga.md)).
- **Chantiers** : **C1**, **C2**, **C3**, **C4**, **C5**, **C6**, **C7** clos ou hors graphe — détails archivés ([archive](../archive/etat-detail-2026-12-19.md)), capacités résumées dans [`capacites.md`](capacites.md).
- **Veille et outils** : Sophontic/QSD/porte-perturbation mesurés et référencés dans [`reports/README.md`](../../reports/README.md) ; **115 portes** (passe 21/12 04:10→06:16 : 112 vertes, 2 tolérées `indice`/`melange`, `n3-court` corrigée/rejouée verte → 113/2 effectif ; `porte-bloc-fonctionnel` verte 4 s).

## Les chiffres de l'état

| invariant | valeur | contrôle |
|---|---|---|
| portes | **115** | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **1247** / **1724** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **168** | `docs/**/*.md` |
| dernière passe complète | **21/12 04 h 10 → 06 h 16** : 115 portes, 112 vertes, 2 tolérées (`indice`, `melange`), 1 transitoire (`n3-court`, CV 25 %) corrigée/rejouée verte → 113/2 effectif | `work/portes-1221-04h10/registre.txt` (local) |

## Les chantiers et leurs bloquants

| chantier | état court | bloquant / prochaine action | page |
|---|---|---|---|
| **A — le moteur** | A1–A8 mesurés ; P0 `Bloc`/garde + **profils `matriciel`/`natif` Rust** + **porte shell P1–P6 (115 portes)** + **intégration `Native::open` modèle complet** (logits 9,5e-6) + A/B MLP réel ; A5.4 4/4 loopback, 3 liens DAC, NIC 0/2, P2-lite/M2-M3 ; A6.2 ÷10 local + politique quantifiée | **P0** trace surface modèle + A/B corpus/GPU (GGUF refusé) ; **A5.4 reporté** (NIC/AOC/optique, intervention matérielle) ; **A6.2** robustesse/30B ; **A3.4** runtime Colab | [A](roadmap-a-moteur.md) |
| **B — l'intelligence** | étage 1 : R0.7, B1–B12, I13 ; étage 2 : B13 partiel | **B10.3** encodeur ; **B13** T15/T132/T133 | [B](roadmap-b-intelligence.md) |
| **N — le natif** | DRVM, N3, N6.6f, N6.7 clos, N4 règles couvertes ; N1 20× **8k 2 graines (16/61, 14/61) + 16k 2 graines (19/61 F1 0,5358 ; 18/61 F1 0,560 ; nature 48/45 ; externe 51/53 ; gabarits 99,0–99,5/95,0–96,0 %) — répliqué ; 24k lr1e-5 reel 16/61 (plateau) ; 24k lr5e-6 reel 16/61, nature 57/300 F1 0,4757, externe 59/500, gabarits 199/192 (positif partiel)** ; **N2 large 32k : 2,7280/2,7150 ; 40k : 2,7087/2,7068, appariée 2,846/2,695/2,808 (test bat réf. 10 époques, val manque 0,0252)** | **N1** lr/contrastif ou 24k (50 % exact loin, 30,3 %) ; **N2** 40k/curriculum (porte 2,5 manque ~0,22, test≤val), 3mo épuisé ; **N4** zéro-shot ; **N6.6f** intégration ; N5 gelé | [N](roadmap-n-natif.md) |
| **R — le lecteur** | R0.1–R0.3/R0.6/R0.7 ; R21/R22/R31 prototypes ; R4.1–R4.3 ; R31 ablation neg seule 2 graines : 8/24, 72/72, 0 code ; 112 o format 6/6 contenu 0/6 ; **+57 docs : 9/24+9/24, 0 code** ; **+127 docs : seed1 10/24 mais 71/72 + 1 code, seed2 9/24 72/72 (mitigé)** ; **lr 1e-4 : 9/24+9/24, seed2 69/72 + 1 code (négatif)** ; **supervision+refus : 10/24+8/24, 72/72+71/72 (typo), resumer 0/6 → mitigé** ; **curriculum : seed1 11/24, seed2 9/24, 72/72+72/72, 0 code, resumer 0/6 → primaire réussi** ; **copie : seed1 11/24, seed2 10/24, 72/72+72/72, 0 code, resumer 0/6 → léger +1 test** | **R31** lecture ciblée distracteurs/contrastif, test ≥ 80 %, hors synthétique ; **R1/R2/R3/R5** ; **R4.4** vérité humaine | [R](roadmap-r-lecteur.md) |
| **H — hors-ligne** | porte hors-ligne verte ; harnais local 9 outils ; banc 12 tâches (30B 11/12, 0.6B 4/12) ; 30B et harnais bout en bout sous unshare | **H** 30B sous porte + tâches réelles variées ; **W4** qualité native | [notice](../produit/hors-ligne.md) · [bilan 8 h](../../reports/rapport-hors-ligne-8h.md) |
| **T — traduction RSN** | audit 21/12 : RSN format/preuve mature, pas moteur de traduction ; décodeur sous plancher chrF ; pas de banc Gutenberg | **T0** inventaire/alignement/banc ; **T1** baseline RSN ; **T2/T3** langue/décodeur | [T](roadmap-t-traduction.md) · [audit](../../reports/rapport-rsn-traduction-gutenberg.md) |

## Ce qui reste

**Prochaine action** : **Priorité T — R53/T0** figer l'inventaire Gutenberg multilingue (en/fr/de/es), l'alignement au paragraphe et le banc chrF/plancher avec contrôle de fuite, puis T1 baseline RSN ([roadmap T](roadmap-t-traduction.md)) ; le reste hors priorité : **P0** trace surface modèle + A/B corpus/GPU, **R31** lecture ciblée distracteurs/contrastif, **N2** 56k/curriculum, **N1** objectif contrastif, **A5.4 reporté** → [`roadmap.md`](roadmap.md) et [`manques.md`](manques.md).

## Les questions ouvertes

- **A5.4 / FPGA** : **reporté (décision humaine 19/12)** — horloge 312,5 MHz et 3 liens DAC acquis ; lien NIC 0/2 → intervention matérielle NIC/AOC/optique pour le lien 40G ([fiche](../../reports/rapport-fpga-40g-horloge-loopback.md), [backlog A5.4](backlog/A5.4-fpga.md)) ; plan FPGA [`plan-blocs-fpga.md`](../implantation/plan-blocs-fpga.md).
- **A3.4 / Colab** : compte fourni le 19/12 → valider l'accès/runtime et lancer la recette ([roadmap A](roadmap-a-moteur.md)).
- **N1/N2** : N1 16k **répliqué 2 graines** : reel 19/61 F1 0,5358 et 18/61 F1 0,560 (moyenne 18,5/61, F1 0,548), externe 51/53, nature 48/45, gabarits ≥95 % — **24k lr1e-5 plateau (16/61) ; 24k lr5e-6 2 graines : reel 16/17 (moyenne 16,5, F1 0,553), nature 57/47 (moyenne 52), externe 59/58 (58,5), gabarits 199/199-192/193 → positif partiel répliqué nature/externe/gabarits/F1, reel sous 16k** ; 50 % exact loin ; N2 large **32k : 2,7280/2,7150, val appariée 2,86/2,68/2,80**, test bat la référence 10 époques (2,7368) mais val au-dessus (2,6835) ; porte 2,5 manque ~0,22, test≤val → 40k/curriculum ([manques](manques.md)).
- **R4.4 / R31** : R31 ablation neg seule 2 graines (8/24, 72/72, 0 code) ; **+57 docs : 9/24+9/24, 0 code** ; **+127 docs : seed1 10/24 mais 71/72 + 1 code, seed2 9/24 72/72 (mitigé)** ; **lr 1e-4 : 9/24+9/24, seed2 69/72 + 1 code (négatif)** ; **supervision+refus : 10/24+8/24, 72/72+71/72 (typo), resumer 0/6 → mitigé** ; **curriculum : 11/24+9/24, 72/72 sur 2 graines, 0 code cible, resumer 0/6 → primaire réussi** ; **copie/lecture : 11/24+10/24, 72/72, 0 code, resumer 0/6 → léger +1 test** → lecture ciblée distracteurs/contrastif ; R4.4 : 10 pages à transcrire ([manques](manques.md)).
- **T — traduction RSN** : définition de « simple » (phrase vs paragraphe littéraire), langues initiales (en/fr puis de/es), élargissement du corpus, professeur local Qwen → T0 et décision humaine ([roadmap T](roadmap-t-traduction.md)).

## La carte

[`capacites.md`](capacites.md) · [`manques.md`](manques.md) · [`roadmap.md`](roadmap.md) · [programme A](roadmap-a-moteur.md) · [T](roadmap-t-traduction.md) · [B](roadmap-b-intelligence.md) · [N](roadmap-n-natif.md) · [R](roadmap-r-lecteur.md) · [blocs fonctionnels](../theorie/blocs-fonctionnels.md) · [plan FPGA](../implantation/plan-blocs-fpga.md) · [archive détaillée](../archive/etat-detail-2026-12-19.md) · [reports](../../reports/README.md) · [journal](../../journal/README.md).
