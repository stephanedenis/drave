# En ce moment

**Mis à jour : 2026-12-18, 13 h 15 HNE (**A6.2** int4 G=32 atteint sur le corpus de référence, graine 3/3 ; robustesse négative FR/EN2 ; **N4.13–15** 78/80 et 5 seeds 75,00 ± 2,55 ; **N4.16** 76/80 négatif ; **v14** pièces 1–4 ; **N6.7 clos** 75/76 bruts, pont 0,4753 ; **1 164 f. / 1 642 JSON**)**A6.2** int4 G=32 atteint sur le seul corpus de référence, robustesse négative FR/EN2 ; **N4.13–15** 78/80, 5 seeds 75,00 ± 2,55 ; **v14** pièces 1–4 ; **N6.7 clos** 75/76 bruts, pont 0,4753 ; **1 163 f. / 1 641 JSON**)**

> **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
> **Comment lire** : identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
> **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire.

## Sessions en cours

### Session `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Pilotage documentaire et relance *(active)*

- **Id** : `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — [`plan.md`](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md).
- **Rôle** : pilotage documentaire, simplification / découpage de la roadmap, puis file « jamais en attente » en sous-agents.
- **Plan** : mettre à jour et découper les documents de pilotage, vérifier la cohérence, puis enchaîner des sous-agents légers jusqu'à 17 h.
- **Ambition** : un état court, fiable et reprenable ; des tâches mesurées livrées sans attendre.
- **Stratégie** : réécriture et découpage des docs, portes ciblées puis passe complète, sous-agents 2–4 par vague, intégration et commit par le principal.
- **Objectif final** : docs cohérents committés, passe complète des 113 portes, résultats mesurés/écrits/committés jusqu'à 17 h.
- **Ce qu'elle fait** : docs remis à plat (roadmap découpée A/B/N/R, backlog 50/68/3) ; vagues 1–8 livrées : N4.11–16, A6.2 int4 + robustesse FR/EN2 + graine réelle 3/3, N1 rôles/sous-chaînes, v14 pièces 1–4, OCR brut 75/76 + pont 0,4753 + diagnostic PDF vectoriel (N6.7 clos), audit final docs ; passe complète des 113 portes à lancer.
- **Ce que font les autres** : session Coût en pause (Windows).
- **Prochaine action** : lancer la passe complète des 113 portes, puis clôturer la journée à 17 h.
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

- **I — interactions (17–18/12).** I01–I12 clos/mesurés ; **I13 Interlingua** mesuré : 6 chantiers, vagues 1–10, **713 tests**, `porte-interlingua` **128 tests**, gold de référence non humain 1 014 items. Limites nommées : gold humain T15/B13, ACME/HSM, décodeur hybride non full neural, tête DRVM hors binaire Rust, A6.2 ÷10/30B. [Synthèse](../../reports/rapport-interlingua-synthese.md).
- **A6.2 — flux, routage, quantification (17–18/12).** Flux 16,6 Mo = 3,12 % ; routage ÷2 top-2 ; **int4 G=32 : PPL 32,4768 ≤ 32,6182, flux 727 920 o/jeton = ÷12,8 top-2 → porte ÷10 vs top-2 atteinte sur le corpus de référence** ; **graine réelle 3/3** (init aléatoire 0/1/2, écart ≤ 0,42 %) ; **robustesse hors corpus négative** : FR +1,64 %, wikitext2 +1,58 %, corpus_en +1,75 % ; 30B non relancé ([routage](../../reports/rapport-a6.2-routage-appris.md) · [int6](../../reports/rapport-a6.2-flux-int6.md) · [graine](../../reports/rapport-a6.2-int4-graine-reelle.md) · [EN2](../../reports/rapport-a6.2-int4-robustesse-en2.md)).
- **N1 neural — naturel 10× (17/12).** 45 000 paires, 1 000 val/test, 500 externes ; **24k : 13/61 (21,31 %), F1 0,474** ; 32k : 11/61, **F1 0,505**, littérature 10,67 %, externe 6,6 % ; gabarits 96–99 % ; **critère 50 %/F1 0,5 non atteint**, **N1 classique reste défaut** ([fiche](../../reports/rapport-n1-neural-naturel-10x.md)).
- **N1 surface, adaptateur, décodages (17–18/12).** Projection neutre : fuite **2 438 → 0**, 171/171 prédications, miroir 28/64 ; `N1Neural` + repli 8/8 ; décodage contraint/beam 8/61 vs 9/61 ; **rôles connus 8/61 F1 0,3730** et **sous-chaînes exactes 8/61 F1 0,3718** vs standard 9/61 F1 0,4308 (négatifs) ([surface](../../reports/rapport-n1-surface-v2.md) · [adaptateur](../../reports/rapport-n1-neural-adapter.md) · [décodage](../../reports/rapport-n1-neural-decode.md) · [rôles](../../reports/rapport-n1-decodage-roles.md) · [sous-chaînes](../../reports/rapport-n1-decodage-souschaines.md)).
- **N2 — porte re-pinnée, palier 1 v4 (17/12).** Porte sur `142m_rope_8k.pt` : val **2,6835**, test 2,7368, manque **0,1835** ; critère v4 : aucun candidat ne passe A, B échoue → **palier 1 non validé** ; **34 M RoPE** rechargé et évalué en confirmation : refusé R2 (0,0920), verdict inchangé ([re-pin](../../reports/rapport-porte-n2-repin.md) · [v4](../../reports/palier1-critere-v4.md) · [confirmation](../../reports/rapport-palier1-critere-v4-confirmation.md)).
- **N4 / N6 / N6.7 (15–17/12).** N4.9 inédites 9/20 exact, N4.10 casse 0/20 ; **N6.6f preuve Python+Rust 42/42**, 36/36 altérées, 6/6 refus, `porte-rsn` 12 cas, `cargo test` 174 ; v14 audit ; **N6.7 clos** : OCR FR 0,477, **pont brut 0,4753 vs 0,1520** (75 textes), **campagne brut 75/76** (1 refus `OCR_VIDE` diagnostiqué PDF vectoriel sans texte) ([N4.9](../../reports/rapport-n4-9-regles-analogues.md) · [preuve](../../reports/rapport-rsn-preuve.md) · [campagne](../../reports/rapport-n6-7-ocr-brut-campagne.md) · [pont brut](../../reports/rapport-n6-7-pont-campagne-brut.md) · [diagnostic](../../reports/rapport-n6-7-ocr-vide-diagnostic.md)).
- **N4.11–N4.15 — consignes courtes (18/12).** 8 règles couvertes, mots tenus exclus : **N4.11 73/80 (91,25 %)** ; **N4.12 robuste** (34 M 66/80 ; 1 200 pas 70/80) ; **N4.13 diacritiques 78/80 (97,5 %)** ; **N4.14 seed 2 73/80** ; **N4.15 5 seeds : 75,00/80 ± 2,55** ; **N4.16 (î) 76/80 négatif vs N4.13** ; contrôles 0/80, fuite 0 ; limite : zéro-shot **0/98** ([N4.11](../../reports/rapport-n4-11-couverture-regles.md) · [N4.12](../../reports/rapport-n4-12-robustesse.md) · [N4.13](../../reports/rapport-n4-13-diacritiques.md) · [N4.14](../../reports/rapport-n4-14-seed2.md) · [N4.15](../../reports/rapport-n4-15-multiseed.md) · [N4.16](../../reports/rapport-n4-16-diacritiques-ile.md)).
- **N6.6f v14 — pièces 1–4 (18/12).** Checkpoint MLP torch sérialisé/rejoué (MRR 0,0209 vs lexique 0,0262, rechargement 1,5e-7 ; sous le lexique, non intégré) ; adaptateur fins-de-mots (150 mots vs 146 tokens, 4 en trop, 1,351 %, 18 tests) ; calibration (couverture 0,8053, inconnu 0,1947, 33 vrai/9 inconnu/0 faux, 11 tests)  ; **proxy** 3 articles/53 paires : corr. centrée 0,0745, MRR 0,1262, chef sous lexique, non intégré ([checkpoint](../../reports/rapport-chef-v14-checkpoint.md) · [adaptateur](../../reports/rapport-adaptateur-v14-mots.md) · [calibration](../../reports/rapport-calibration-v14.md) · [proxy](../../reports/rapport-proxy-v14-chef.md)).
- **R / D / décisions (17/12).** J4 41/46 désaccords, Panini 26 signatures/21 langues, R4.4 30 pages/10 prêtes ([dossier](../../reports/dossier-decisions-2026-12-17.md)) ; **D** : 3/3 traductions DE intégrées dans Panini (non committé là-bas), Dracula FR bloquée ; R0.1–R0.3, R0.6, R0.7 (398 langues 0,9687) et R4.1–R4.3 mesurés ([D](../../reports/rapport-integration-traductions-de.md)).
- **Pilotage (18/12).** Roadmap découpée en pages A/B/N/R ; backlog 50 fiches / 68 arêtes / frontière 3 (A6.2, N2, N4) ; I13/vague 10 et JTAG 3/4 corrigés ; manques et références remis à jour.

## Les chiffres de l'état

| invariant | valeur | contrôle |
|---|---|---|
| portes | **113** | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **1164** / **1642** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **162** (hors archive, README et cartes) | `docs/**/*.md` |
| coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
| dernière passe complète | **17/12 13 h 36** : 112 portes, 109 vertes, 3 rouges — `indice` (859 s) et `melange` (105 s) tolérées ; `sessions` corrigée/rejouée verte | `work/portes/jour-1217/registre.txt` (local) |
| 113ᵉ porte | `porte-interlingua` **verte isolément** le 18/12 : 128 tests, 44,12 s | passe complète du 18/12 à jouer |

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
**N** : N1 neural corpus/contrastif (seuil 50 %/F1 0,5 non atteint) ; N2 porte propre 2,6835 et palier 1 v4 (34 M RoPE évalué, refusé R2) ; **N4.11 73/80**, **N4.12 robuste** (34 M 66/80 ; 1 200 pas 70/80), **N4.13 78/80**, **N4.14 seed2 73/80**, **N4.15 5 seeds 75,00 ± 2,55**, **N4.16 76/80 (négatif)** ; zéro-shot 0/98 ; prochaine : R31 ; N6.6f v14 pièces 1–4 mesurées (proxy inclus), intégration restante ; rôles/tokenisation, kind v14, golden ; **N6.7 clos** (brut 75/76, pont 0,4753, refus PDF vectoriel non textuel) ; N5 gelé.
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
