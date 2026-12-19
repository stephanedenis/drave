# En ce moment

**Mis à jour : 2026-12-19, 12 h 45 HNE (veille Sophontic, porte-perturbation, QSD ; FPGA 4/4 JTAG ; **1 205 f. / 1 682 JSON**)**

> **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
> **Comment lire** : identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
> **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire.

## Sessions en cours

### Session `a1801d4d-74cf-44ec-a409-c240e11ff56c` — Chantiers FPGA *(active)*

- **Id** : `a1801d4d-74cf-44ec-a409-c240e11ff56c` — [`plan.md`](../../journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/plan.md).
- **Rôle** : FPGA (A5.4), 40G/ring.
- **Plan** : retest 4 JTAG, VJTAG/I2C, lien 40G.
- **Ambition** : lien 40G.
- **Stratégie** : mesurer, consigner, isoler.
- **Objectif final** : lien NIC mesuré.
- **Ce qu'elle fait** : **4/4 JTAG**, **4/4 cartes** `0xA5A501E6`, **8/8 cages**, **0/2 liens** ([fiche](../../reports/rapport-fpga-jtag-4-sur-4.md)).
- **Ce que font les autres** : Pilotage nuit.
- **Prochaine action** : fiabiliser `1-3.1`/optique, lien 40G.
- **Bloquants** : carrier 0, TX `1-3.1`, optique fluctuante.
- **Journal** : [la session](../../journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/).

### Session `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Pilotage nuit locale *(active)*

- **Id** : `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — [`plan.md`](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md).
- **Rôle** : pilotage de la nuit locale (GPU/CPU, sous-agents légers) et intégration des résultats.
- **Plan** : exécuter la file locale du roadmap (N1/N2/R21/N4/A6.2/R31/L/S) en mode nuit et carpe-diem jusqu'à 08:00.
- **Ambition** : des heures locales pleines, des résultats mesurés et reprenables au réveil.
- **Stratégie** : jobs locaux longs en fond, sous-agents 2–3 par vague (10–45 min), intégration/commit par le principal.
- **Objectif final** : résultats mesurés/écrits/committés/poussés avant 08:00 ; passe complète verte ; bilan de nuit.
- **Ce qu'elle fait** : trois suites Sophontic livrées — veille normalisée (`rapport-veille-sophontic.md`), porte-perturbation R31/R21 (102 paires, `--porte` code 0 ; raccourci de surface 18/18 et 30/30), inspection QSD (16 tests, 55 obligations, Lean 8 jobs, 0 sorry) ; docs/état à committer.
- **Ce que font les autres** : session Coût en pause (Windows).
- **Prochaine action** : committer/pousser les trois suites ; décider d'un prototype de porte à témoin Drave et appliquer `porte-perturbation` à un modèle (Qwen) ou à d'autres jeux ; questions consolidées dans `en-cours`.
- **Bloquants** : aucun.
- **Journal** : [la session](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/).

### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût & agent local *(en pause)*

- **Id** : `a9775987-49a7-4c03-82b1-375e8f0c5e03` — [`plan.md`](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md).
- **Rôle** : **Coût** — les deux usages de DeepSeek, la fenêtre, l'agent local.
- **Plan** : règle 12, deux compteurs, agent local (Windows, session longue, routeur, préemption).
- **Ambition** : le prix d'une tâche en deux lignes ; la nuit n'est plus « gratuite » par convention.
- **Stratégie** : mesurer, corriger la règle, porter l'agent local sur Windows.
- **Objectif final** : deux compteurs, une règle de nuit explicite, une fiche chiffrée avec contrôle.
- **Ce qu'elle fait** : rien — **en pause** (Windows manque).
- **Ce que font les autres** : pilotage documentaire (session active).
- **Prochaine action** : **Windows** (test, ufw, BYOK 4.1) ; session longue, routeur, préemption.
- **Bloquants** : une machine Windows.
- **Journal** : [la session](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/).

## Ce qui est en cours

- **I — interactions (17–18/12).** I01–I12 clos ; **I13 Interlingua** : 6 chantiers, vagues 1–10, **713 tests**, `porte-interlingua` **128 tests**, gold non humain 1 014 items ; limites : gold humain T15/B13, ACME/HSM, décodeur hybride, tête DRVM hors Rust, A6.2 ÷10/30B ([synthèse](../../reports/rapport-interlingua-synthese.md)).
- **A6.2 — flux, routage, quantification, calibration (17–19/12).** **int4 G=32 : PPL 32,4768 ≤ 32,6182, flux 727 920 o/jeton = ÷12,8 top-2 → porte ÷10 atteinte sur le corpus de référence** ; **robustesse négative** (FR, wikitext2, corpus_en) ; **latence** flux ×51,2 → temps ×1,045 ; **calibration** : clipping MSE EN 31,82 / FR 4,04 ; aucun α 0,80–1,00 ne gagne les deux ; 30B non relancé ([int6](../../reports/rapport-a6.2-flux-int6.md) · [graine](../../reports/rapport-a6.2-int4-graine-reelle.md) · [latence](../../reports/rapport-a6.2-latence.md) · [calibration](../../reports/rapport-a6.2-int4-calibration.md) · [alpha](../../reports/rapport-a6.2-int4-alpha.md)).
- **N1 neural — naturel 10×, seeds 1–3 (17–19/12).** **40k : 14,33 ± 1,53 exact (13–16/61), F1 0,4935, littérature 43,67, externe 35,67 ± 3,51** ; **48k : 12,67 ± 2,08 exact (11–15), F1 0,4903, littérature 45,00 ± 2,00, externe 31,00 ± 5,29** ; gabarits 96–100 %, **positif pré-enregistré** ; 40k meilleur exact/externe, 48k littérature (direction incohérente), F1 0,5 non atteint ; s3 48k 15/61, F1 0,5046 ([40k s3](../../reports/rapport-n1-40k-seed3.md) · [48k s3](../../reports/rapport-n1-48k-seed3.md) · [40k/48k](../../reports/rapport-n1-40k-48k.md)).
- **N1 surface, adaptateur, décodages (17–18/12).** Projection neutre : fuite **2 438 → 0**, 171/171 prédications ; `N1Neural` + repli 8/8 ; **rôles 8/61 F1 0,3730**, **sous-chaînes 8/61 F1 0,3718** et **beam l4 8/61 F1 0,3733** vs standard 9/61 F1 0,4308 (négatifs) ([surface](../../reports/rapport-n1-surface-v2.md) · [adaptateur](../../reports/rapport-n1-neural-adapter.md) · [rôles](../../reports/rapport-n1-decodage-roles.md) · [sous-chaînes](../../reports/rapport-n1-decodage-souschaines.md) · [beam](../../reports/rapport-n1-decodage-beam.md)).
- **N2 — porte, seeds n=5, corpus large (17–19/12).** Référence **2,6835/2,7368**, manque 0,1835 ; **5 graines : val 2,6864 ± 0,0039, test 2,7346 ± 0,0092, 0/5 < 2,5** ; **corpus large 29,06 Mo : négatif 3,0255/3,0011** (~1,1 époque, test≤val) ; **sous-corpus 3,24 Mo (10,1 époques) : négatif 3,5783/3,5716** (sur-apprentissage, dépôt 11,2 % ×10) ([seeds](../../reports/rapport-n2-seeds-n5.md) · [large](../../reports/rapport-n2-large.md) · [3mo](../../reports/rapport-n2-3mo.md)).
- **N4 / N6 / N6.7 (15–18/12).** N4.9 inédites 9/20 exact, N4.10 casse 0/20 ; **N6.6f preuve Python+Rust 42/42**, `porte-rsn` 12 cas, cargo 174 ; **N6.7 clos** : OCR FR 0,477, **pont brut 0,4753 vs 0,1520** (75 textes), **campagne brut 75/76** (1 refus `OCR_VIDE` diagnostiqué PDF vectoriel sans texte) ([N4.9](../../reports/rapport-n4-9-regles-analogues.md) · [preuve](../../reports/rapport-rsn-preuve.md) · [campagne](../../reports/rapport-n6-7-ocr-brut-campagne.md) · [pont brut](../../reports/rapport-n6-7-pont-campagne-brut.md) · [diagnostic](../../reports/rapport-n6-7-ocr-vide-diagnostic.md)).
- **N4.11–N4.18 — consignes courtes (18–19/12).** **N4.11 73/80**, **N4.12 robuste** (66/80, 70/80), **N4.13 78/80**, **N4.14 seed2 73/80**, **N4.15 5 seeds 75,00 ± 2,55**, **N4.16 76/80 (négatif)**, **N4.17 multi-seed 72,20 ± 6,98 (négatif)**, **N4.18 variante 1354 paires 72/80 (négatif)** ; contrôles 0/80, fuite 0 ; zéro-shot **0/98** ([N4.11](../../reports/rapport-n4-11-couverture-regles.md) · [N4.15](../../reports/rapport-n4-15-multiseed.md) · [N4.16](../../reports/rapport-n4-16-diacritiques-ile.md) · [N4.17](../../reports/rapport-n4-17-multiseed.md) · [N4.18](../../reports/rapport-n4-18-variante-1354.md)).
- **N6.6f v14 — pièces 1–4 (18/12).** Checkpoint MLP torch rejoué (MRR 0,0209 vs lexique 0,0262 ; rechargement 1,5e-7) ; adaptateur fins-de-mots (150 vs 146 tokens, 4 en trop, 1,351 %, 18 tests) ; calibration (couverture 0,8053, inconnu 0,1947, 33/9/0) ; **proxy** 3 articles/53 paires (corr. centrée 0,0745, MRR 0,1262) ; **chef sous le lexique, non intégré** ([checkpoint](../../reports/rapport-chef-v14-checkpoint.md) · [adaptateur](../../reports/rapport-adaptateur-v14-mots.md) · [calibration](../../reports/rapport-calibration-v14.md) · [proxy](../../reports/rapport-proxy-v14-chef.md)).
- **R / D / décisions (17–19/12).** **R31** difficile 6/24, courts, SFT long 1/24, court s1 8/24 (62/72), **s2 8/24 (70/72)** ; **R21** table 2 graines 30/30 (226,7/227 j), bruitée 0/30 sans fait/voisin, gist160 46,7 %, 16 s gist 93,3 %, full2 16,7 %, filtre 2 graines 88,3 %, bm25_top3 98,3 % ; **R22** store 2 graines **100 %/96,7 %** (122 j) vs full2 6,7–13,3 % ([R31](../../reports/rapport-r31-sft-court-seed2.md) · [table s2](../../reports/rapport-r21-table-entites-seed2.md) · [R22 s2](../../reports/rapport-r22-store-seed2.md) · [16s](../../reports/rapport-r21-gist-16sections.md) · [filtre](../../reports/rapport-r21-filtre-16sections-seed2.md) · [R22](../../reports/rapport-r22-memoire-episodique.md)).
- **Pilotage (18–19/12).** Roadmap A/B/N/R, backlog 50/68/3, manques et références à jour ; **passe matin 113 portes : 111 vertes, 2 rouges tolérées (`indice` 841 s, `melange` 104 s)** ; 18 vagues + **3 suites veille Sophontic** (porte-perturbation 102 paires, QSD 16 tests/55 obligations/Lean 8 jobs/0 sorry) ; 1 205 fiches / 1 682 JSON ([veille](../../reports/rapport-veille-sophontic.md) · [porte-perturbation](../../reports/rapport-porte-perturbation.md) · [QSD](../../reports/rapport-inspection-qsd.md)).

## Les chiffres de l'état

| invariant | valeur | contrôle |
|---|---|---|
| portes | **113** | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **1205** / **1682** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **162** (hors archive, README et cartes) | `docs/**/*.md` |
| coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
| dernière passe complète | **19/12 11 h 17** : **113 portes, 111 vertes, 2 rouges** — `indice` (841 s) et `melange` (104 s) tolérées ; `lecteur`, `vision`, `interlingua` vertes | `work/portes/matin-1219/registre.txt` (local) |
| `porte-interlingua` | **verte dans la passe** (128 tests, 44 s) | `portes/18-12-autonomie` |

## Les chantiers et leurs bloquants

| chantier | ligne ouverte | bloquant (ressource) | prochaine action |
|---|---|---|---|
| **A — le moteur** | **A6.2**, **A5.4**, A3.4 | A3.4 (Colab) ; A5.4 (carrier 0, 1-3.1/optique, DAC/CDR) | **A6.2** : int4 porte ÷10 sur corpus de référence (graine 3/3), robustesse hors corpus négative, décision 30B ; **A5.4** : 1-3.1/optique, lien ; **A8.3** : défaut ou opt-in |
| **B — l'intelligence** | **B13**, B10.3 | B1.5 (corpus) ; B10.3 (encodeur) ; J4 (humain) | **gold B13** (T15), T132/T133 ; **J4** 41 désaccords |
| **N — le natif** | **N1, N2, N4** | aucun (N5 gelé par choix) | **N1 neural** : corpus + objectif contrastif/décodage rôles ; **N2** : reste 0,1835, palier 1 v4 ; **N6.6f** v14 pièces 1–4 (intégration restante) ; **N4.10** 0/20 ; N1 classique reste défaut |
| **R — le lecteur** | **J4** | J4 (humain) ; Panini (26 signatures) ; R4.4 (vérité humaine) | **J4** 41 désaccords ; Panini inventaire ; **R4.4** 10 pages à transcrire ; R2/R3 attendent N5/N4 |
| **I — les interactions** | clos (I01–I13) | — (limites : gold humain T15/B13, ACME/HSM, A6.2 ÷10, décodeur hybride, tête DRVM hors Rust) | aucune — mesuré/clos le 18/12 (13 fiches I, porte `porte-interlingua` 128 tests) |
| **Backlog — graphe** | **50 fiches, 68 arêtes, 3 à la frontière** | — (1 ligne sans fiche : N5) | `python3 tools/verifie_backlog.py` |
| **C1** **C2** **C3** **C4** **C5** **C6** **C7** | hors graphe (transférés au journal) | aucun (hors plan) | — |

## Ce qui reste

**A** : A6.2 int4 atteint ÷10 vs top-2 sur le corpus de référence (graine 3/3) mais robustesse négative FR/EN2 ; calibration/QAT, latence et run 30B à décider ; A5.4 4/4 JTAG, lien 0/2, DAC/CDR ; A3.4 bloqué (Colab) ; A8.3e défaut à trancher.
**N** : N1 neural corpus/contrastif (seuil 50 %/F1 0,5 non atteint) ; N2 porte propre 2,6835 et palier 1 v4 (34 M RoPE évalué, refusé R2) ; **N4.11 73/80**, **N4.12 robuste** (34 M 66/80 ; 1 200 pas 70/80), **N4.13 78/80**, **N4.14 seed2 73/80**, **N4.15 5 seeds 75,00 ± 2,55**, **N4.16 76/80 (négatif)**, **N4.17 72,20 ± 6,98 (négatif)**, **N4.18 72/80 (négatif)** ; zéro-shot 0/98 ; prochaine : R31 (SFT) ; N6.6f v14 pièces 1–4 mesurées (proxy inclus), intégration restante ; rôles/tokenisation, kind v14, golden ; **N6.7 clos** (brut 75/76, pont 0,4753, refus PDF vectoriel non textuel) ; N5 gelé.
**B** : B13 gold de pensée (T15), T132/T133 ; B10.3 bloqué par l'encodeur ; B1.5 corpus ; J4 41 désaccords.
**R** : J4 ; Panini 26 signatures/21 langues ; R4.4 10 pages à transcrire ; R2/R3 attendent N5/N4.
**D** : 3/3 DE intégrées dans Panini (non committé là-bas) ; Dracula FR bloquée ; Les Misérables / Vingt mille lieues à faire.
**Coût** : Windows manque (en pause). **Publication** : `s/v7` synchronisée avec `origin/s/v7` (`ce89e8c64`).

## Les questions ouvertes

- **R1** : 1 024 octets ? → R1.2 (3,0107 à octets constants).
- **N2 / palier 1** : < 2,5 ? → porte propre 2,6835 (manque 0,1835) ; palier 1 v4 non validé ; 34 M RoPE évalué (refusé R2, 0,0920) ; chiffres v3/v4 corrigés.
- **A5.4** : TX 1-3.1 instable, optique fluctuante, NIC→FPGA → fiabiliser puis DAC/CDR.
- **Coût** : remise week-end réelle ? → sinon borne 169,41 $.
- **Pensée / J4** : l'absence est-elle annotable ? → le v0 suivant tranche ; gold v2 20/46 ; J4 41 désaccords à arbitrer.

## La carte

- Méthode : [contexte](../methode/contexte.md) · [continuité](../methode/continuite.md) ·
  [résultats](../methode/resultats.md) · [portes](../methode/portes.md) · plan : [roadmap](roadmap.md) ·
  [programme A](roadmap-a-moteur.md) · [B](roadmap-b-intelligence.md) · [N](roadmap-n-natif.md) · [R](roadmap-r-lecteur.md) ·
  [I](programme-i.md) · [backlog](backlog/index.md) · preuves : [reports/](../../reports/) ·
  [journal/](../../journal/).
