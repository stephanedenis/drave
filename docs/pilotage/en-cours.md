# En ce moment

**Mis à jour : 2026-12-19, 00 h 20 HNE (nuit : R22 store prépa, R21 bruitée prépa, diagnostic N2 large ; N2 seeds 4–5 et files GPU en cours ; **1 186 f. / 1 662 JSON**)**1 183 f. / 1 661 JSON**)**1 182 f. / 1 660 JSON**)**1 181 f. / 1 659 JSON**)**1 180 f. / 1 658 JSON**)**1 179 f. / 1 656 JSON**)**1 179 f. / 1 655 JSON**)**1 178 f. / 1 653 JSON**)**1 176 f. / 1 651 JSON**)**1 173 f. / 1 650 JSON**)**1 170 f. / 1 648 JSON**)**1 168 f. / 1 646 JSON**)**1 165 f. / 1 643 JSON**)**

> **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
> **Comment lire** : identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
> **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire.

## Sessions en cours

### Session `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Pilotage nuit locale *(active)*

- **Id** : `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — [`plan.md`](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md).
- **Rôle** : pilotage de la nuit locale (GPU/CPU, sous-agents légers) et intégration des résultats.
- **Plan** : exécuter la file locale du roadmap (N1/N2/R21/N4/A6.2/R31/L/S) en mode nuit et carpe-diem jusqu'à 08:00.
- **Ambition** : des heures locales pleines, des résultats mesurés et reprenables au réveil.
- **Stratégie** : jobs locaux longs en fond, sous-agents 2–3 par vague (10–45 min), intégration/commit par le principal.
- **Objectif final** : résultats mesurés/écrits/committés/poussés avant 08:00 ; passe complète verte ; bilan de nuit.
- **Ce qu'elle fait** : N1 40k/48k positif ; R21 table 100 %, concurrents et gist appris mesurés ; A6.2 calibration/alpha ; SFT R31 négatif ; N1 seed2 et N2 large en cours ; **vagues 1–9 rendues**.
- **Ce que font les autres** : session Coût en pause (Windows).
- **Prochaine action** : suivre N2 seeds 4–5, SFT court, gist160, 16s/filtre16, bruitée, N2 3mo, N1 48k seed2, R22 store ; rapports.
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
- **N1 neural — naturel 10×, 40k/48k (17–18/12).** 45 000 paires ; **40k : 14/61 exact (22,95 %), F1 0,4909, littérature 42/300, externe 32/500** ; **seed2 : 13/61, littérature 44/300, externe 36/500** ; **48k : 11/61, littérature 45/300** ; gabarits 96–100 % ; **positif pré-enregistré** (exact/littérature), F1 0,5 et externe non atteints ; deux graines ([10×](../../reports/rapport-n1-neural-naturel-10x.md) · [40k/48k](../../reports/rapport-n1-40k-48k.md) · [seed2](../../reports/rapport-n1-40k-seed2.md)).
- **N1 surface, adaptateur, décodages (17–18/12).** Projection neutre : fuite **2 438 → 0**, 171/171 prédications ; `N1Neural` + repli 8/8 ; **rôles 8/61 F1 0,3730**, **sous-chaînes 8/61 F1 0,3718** et **beam l4 8/61 F1 0,3733** vs standard 9/61 F1 0,4308 (négatifs) ([surface](../../reports/rapport-n1-surface-v2.md) · [adaptateur](../../reports/rapport-n1-neural-adapter.md) · [rôles](../../reports/rapport-n1-decodage-roles.md) · [sous-chaînes](../../reports/rapport-n1-decodage-souschaines.md) · [beam](../../reports/rapport-n1-decodage-beam.md)).
- **N2 — porte re-pinnée, corpus large (17–19/12).** Référence `142m_rope_8k.pt` : val **2,6835**, test 2,7368, manque **0,1835** ; palier 1 v4 **non validé** ([re-pin](../../reports/rapport-porte-n2-repin.md) · [v4](../../reports/palier1-critere-v4.md)) ; **corpus propre large** 29,06 Mo (0 contamination, canal) ; **run 8k : val 3,0255 / test 3,0011** (vs 2,6835/2,7368, **négatif**, ~1,1 époque, test≤val à vérifier) ([large](../../reports/rapport-corpus-propre-large.md) · [large-run](../../reports/rapport-n2-large.md)) ; **diagnostic** split : 0 contamination ≥96 o, 172 shingles 64 o, test≤val non expliqué ; **sous-corpus apparié 3,24 Mo prêt** ([diag](../../reports/rapport-n2-large-diagnostic.md)).
- **N4 / N6 / N6.7 (15–18/12).** N4.9 inédites 9/20 exact, N4.10 casse 0/20 ; **N6.6f preuve Python+Rust 42/42**, `porte-rsn` 12 cas, cargo 174 ; **N6.7 clos** : OCR FR 0,477, **pont brut 0,4753 vs 0,1520** (75 textes), **campagne brut 75/76** (1 refus `OCR_VIDE` diagnostiqué PDF vectoriel sans texte) ([N4.9](../../reports/rapport-n4-9-regles-analogues.md) · [preuve](../../reports/rapport-rsn-preuve.md) · [campagne](../../reports/rapport-n6-7-ocr-brut-campagne.md) · [pont brut](../../reports/rapport-n6-7-pont-campagne-brut.md) · [diagnostic](../../reports/rapport-n6-7-ocr-vide-diagnostic.md)).
- **N4.11–N4.18 — consignes courtes (18–19/12).** **N4.11 73/80**, **N4.12 robuste** (66/80, 70/80), **N4.13 78/80**, **N4.14 seed2 73/80**, **N4.15 5 seeds 75,00 ± 2,55**, **N4.16 76/80 (négatif)**, **N4.17 multi-seed 72,20 ± 6,98 (négatif)**, **N4.18 variante 1354 paires 72/80 (négatif)** ; contrôles 0/80, fuite 0 ; zéro-shot **0/98** ([N4.11](../../reports/rapport-n4-11-couverture-regles.md) · [N4.15](../../reports/rapport-n4-15-multiseed.md) · [N4.16](../../reports/rapport-n4-16-diacritiques-ile.md) · [N4.17](../../reports/rapport-n4-17-multiseed.md) · [N4.18](../../reports/rapport-n4-18-variante-1354.md)).
- **N6.6f v14 — pièces 1–4 (18/12).** Checkpoint MLP torch rejoué (MRR 0,0209 vs lexique 0,0262 ; rechargement 1,5e-7) ; adaptateur fins-de-mots (150 vs 146 tokens, 4 en trop, 1,351 %, 18 tests) ; calibration (couverture 0,8053, inconnu 0,1947, 33/9/0) ; **proxy** 3 articles/53 paires (corr. centrée 0,0745, MRR 0,1262) ; **chef sous le lexique, non intégré** ([checkpoint](../../reports/rapport-chef-v14-checkpoint.md) · [adaptateur](../../reports/rapport-adaptateur-v14-mots.md) · [calibration](../../reports/rapport-calibration-v14.md) · [proxy](../../reports/rapport-proxy-v14-chef.md)).
- **R / D / décisions (17–19/12).** J4 41/46, Panini 26/21, R4.4 30 p./10 prêtes ([dossier](../../reports/dossier-decisions-2026-12-17.md)) ; **R31** jeux/difficile 6/24, courts, SFT 1/24 ([difficile](../../reports/rapport-r31-jeux-difficiles.md) · [SFT](../../reports/rapport-r31-sft.md)) ; **R21** table 30/30/226,7 j, concurrents adj. 53,3 %→10–23 %, gist appris 2/30, bruitée prépa ([table](../../reports/rapport-r21-table-entites.md) · [concurrents](../../reports/rapport-r21-concurrents.md) · [gist appris](../../reports/rapport-r21-gist-appris.md) · [bruitée](../../reports/rapport-r21-entites-bruitees.md)) ; **R22** store prépa ([R22](../../reports/rapport-r22-store.md)) ; **D** 3/3 DE, R0.1–R0.7/R4.1–R4.3 ([D](../../reports/rapport-integration-traductions-de.md)).
- **Pilotage (18/12).** Roadmap A/B/N/R, backlog 50/68/3, manques et références à jour ; **passe 113 portes : 110 vertes / 3 rouges (2 tolérées, `lecteur` corrigée/rejouée verte)** ; **mode nuit 18/12** : N2 seeds 2–3 et N1 40k/48k en cours, file sous-agents préparée.

## Les chiffres de l'état

| invariant | valeur | contrôle |
|---|---|---|
| portes | **113** | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **1186** / **1662** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **162** (hors archive, README et cartes) | `docs/**/*.md` |
| coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
| dernière passe complète | **18/12 16 h 00** : **113 portes, 110 vertes, 3 rouges** — `indice` (863 s) et `melange` (109 s) tolérées ; `lecteur` corrigée/rejouée verte ; `interlingua` verte (44 s) | `work/portes/18-12-autonomie/registre.txt` (local) |
| `porte-interlingua` | **verte dans la passe** (128 tests, 44 s) | `portes/18-12-autonomie` |

## Les chantiers et leurs bloquants

| chantier | ligne ouverte | bloquant (ressource) | prochaine action |
|---|---|---|---|
| **A — le moteur** | **A6.2**, **A5.4**, A3.4 | A3.4 (Colab) ; A5.4 (carrier 0, 3/4 JTAG, DAC/CDR) | **A6.2** : int4 porte ÷10 sur corpus de référence (graine 3/3), robustesse hors corpus négative, décision 30B ; **A5.4** : `ring_phy` + DAC/CDR ; **A8.3** : défaut ou opt-in |
| **B — l'intelligence** | **B13**, B10.3 | B1.5 (corpus) ; B10.3 (encodeur) ; J4 (humain) | **gold B13** (T15), T132/T133 ; **J4** 41 désaccords |
| **N — le natif** | **N1, N2, N4** | aucun (N5 gelé par choix) | **N1 neural** : corpus + objectif contrastif/décodage rôles ; **N2** : reste 0,1835, palier 1 v4 ; **N6.6f** v14 pièces 1–4 (intégration restante) ; **N4.10** 0/20 ; N1 classique reste défaut |
| **R — le lecteur** | **J4** | J4 (humain) ; Panini (26 signatures) ; R4.4 (vérité humaine) | **J4** 41 désaccords ; Panini inventaire ; **R4.4** 10 pages à transcrire ; R2/R3 attendent N5/N4 |
| **I — les interactions** | clos (I01–I13) | — (limites : gold humain T15/B13, ACME/HSM, A6.2 ÷10, décodeur hybride, tête DRVM hors Rust) | aucune — mesuré/clos le 18/12 (13 fiches I, porte `porte-interlingua` 128 tests) |
| **Backlog — graphe** | **50 fiches, 68 arêtes, 3 à la frontière** | — (1 ligne sans fiche : N5) | `python3 tools/verifie_backlog.py` |
| **C1** **C2** **C3** **C4** **C5** **C6** **C7** | hors graphe (transférés au journal) | aucun (hors plan) | — |

## Ce qui reste

**A** : A6.2 int4 atteint ÷10 vs top-2 sur le corpus de référence (graine 3/3) mais robustesse négative FR/EN2 ; calibration/QAT, latence et run 30B à décider ; A5.4 `ring_phy` + DAC/CDR ; A3.4 bloqué (Colab) ; A8.3e défaut à trancher.
**N** : N1 neural corpus/contrastif (seuil 50 %/F1 0,5 non atteint) ; N2 porte propre 2,6835 et palier 1 v4 (34 M RoPE évalué, refusé R2) ; **N4.11 73/80**, **N4.12 robuste** (34 M 66/80 ; 1 200 pas 70/80), **N4.13 78/80**, **N4.14 seed2 73/80**, **N4.15 5 seeds 75,00 ± 2,55**, **N4.16 76/80 (négatif)**, **N4.17 72,20 ± 6,98 (négatif)**, **N4.18 72/80 (négatif)** ; zéro-shot 0/98 ; prochaine : R31 (SFT) ; N6.6f v14 pièces 1–4 mesurées (proxy inclus), intégration restante ; rôles/tokenisation, kind v14, golden ; **N6.7 clos** (brut 75/76, pont 0,4753, refus PDF vectoriel non textuel) ; N5 gelé.
**B** : B13 gold de pensée (T15), T132/T133 ; B10.3 bloqué par l'encodeur ; B1.5 corpus ; J4 41 désaccords.
**R** : J4 ; Panini 26 signatures/21 langues ; R4.4 10 pages à transcrire ; R2/R3 attendent N5/N4.
**D** : 3/3 DE intégrées dans Panini (non committé là-bas) ; Dracula FR bloquée ; Les Misérables / Vingt mille lieues à faire.
**Coût** : Windows manque (en pause). **Publication** : `s/v7` synchronisée avec `origin/s/v7` (`ce89e8c64`).

## Les questions ouvertes

- **R1** : 1 024 octets ? → R1.2 (3,0107 à octets constants).
- **N2 / palier 1** : < 2,5 ? → porte propre 2,6835 (manque 0,1835) ; palier 1 v4 non validé ; 34 M RoPE évalué (refusé R2, 0,0920) ; chiffres v3/v4 corrigés.
- **A5.4** : 3/4 JTAG ; voie 1 et sens NIC→FPGA → DAC/CDR.
- **Coût** : remise week-end réelle ? → sinon borne 169,41 $.
- **Pensée / J4** : l'absence est-elle annotable ? → le v0 suivant tranche ; gold v2 20/46 ; J4 41 désaccords à arbitrer.

## La carte

- Méthode : [contexte](../methode/contexte.md) · [continuité](../methode/continuite.md) ·
  [résultats](../methode/resultats.md) · [portes](../methode/portes.md) · plan : [roadmap](roadmap.md) ·
  [programme A](roadmap-a-moteur.md) · [B](roadmap-b-intelligence.md) · [N](roadmap-n-natif.md) · [R](roadmap-r-lecteur.md) ·
  [I](programme-i.md) · [backlog](backlog/index.md) · preuves : [reports/](../../reports/) ·
  [journal/](../../journal/).
