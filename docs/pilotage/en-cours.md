# En ce moment

**Mis à jour : 2026-12-18, 11 h 10 HNE (**I13 Interlingua vagues 1–10** 713 tests / porte 128 ; **A6.2** routage appris ÷2 vs top-2 ; **N1 neural naturel 10×** 13/61 exact 21,31 %, F1 0,474 ; **N2** porte 2,6835, palier 1 v4 non validé ; **N6.6f preuve** Python+Rust 42/42 ; **D** 3/3 DE intégrées ; **backlog** 50 fiches / 68 arêtes / frontière 3 ; **roadmap découpée** en pages A/B/N/R)**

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
- **Ce qu'elle fait** : roadmap découpée (A/B/N/R), backlog et compteurs à jour (50 fiches / 68 arêtes / frontière 3), I13/vague 10, JTAG 3/4, manques et références corrigés ; vérifications en cours.
- **Ce que font les autres** : session Coût en pause (Windows).
- **Prochaine action** : passer les validateurs, committer, lancer la passe complète des 113 portes et les vagues de sous-agents.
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
- **A6.2 — flux et routage appris (17–18/12).** Flux **16,6 Mo = 3,12 %** du fichier, **5 400 o/bloc/jeton** ; experts **1,097 Go/jeton** en RAM ; HC 1 638 400 val/jeton, 838,86 Mo/passe de 128 ; routage appris top-1 0,993, k=1 **÷2 vs top-2 / ÷8 vs dense**, PPL 32,30 vs 35,99 ; **porte ÷10 non atteinte**, **30B non relancé** ([routage](../../reports/rapport-a6.2-routage-appris.md) · [flux](../../reports/rapport-flux-a6.2.md) · [HC](../../reports/rapport-a6.2-hc.md)).
- **N1 neural — naturel 10× (17/12).** 45 000 paires, 1 000 val/test, 500 externes ; **24k : 13/61 (21,31 %), F1 0,474** ; 32k : 11/61, **F1 0,505**, littérature 10,67 %, externe 6,6 % ; gabarits 96–99 % ; **critère 50 %/F1 0,5 non atteint**, **N1 classique reste défaut** ([fiche](../../reports/rapport-n1-neural-naturel-10x.md)).
- **N1 surface neutre, adaptateur, décodage (17/12).** Projection neutre : fuite langue/span/surface **2 438 → 0**, 171/171 prédications, miroir sémantique 28/64 ; `N1Neural` + repli 8/8 ; décodage contraint/beam **8/61** vs 9/61 (négatif) ([surface](../../reports/rapport-n1-surface-v2.md) · [adaptateur](../../reports/rapport-n1-neural-adapter.md) · [décodage](../../reports/rapport-n1-neural-decode.md)).
- **N2 — porte re-pinnée, palier 1 v4 (17/12).** Porte sur `142m_rope_8k.pt` : val **2,6835**, test 2,7368, manque **0,1835** ; critère v4 : aucun candidat ne passe A, B échoue → **palier 1 non validé** ; 34 M est un checkpoint RoPE à recharger ([re-pin](../../reports/rapport-porte-n2-repin.md) · [v4](../../reports/palier1-critere-v4.md)).
- **N4 / N6 / N6.7 (15–17/12).** N4.9 inédites 9/20 exact (0/10 crochets + 9/10 trois_fois), tenues 15/20 ; N4.10 casse 0/20 ; **N6.6f preuve Python+Rust 42/42**, 36/36 altérées, 6/6 refus, 3/3 DUDH, `porte-rsn` 12 cas, `cargo test` 174 ; v14 audit seulement ; **N6.7 OCR FR 0,477** vs nul 0,1529 (p 0,0001), texte brut non conservé ([N4.9](../../reports/rapport-n4-9-regles-analogues.md) · [preuve](../../reports/rapport-rsn-preuve.md) · [OCR](../../reports/rapport-n6-7-ocr-fr.md)).
- **R / D / décisions (17/12).** J4 41/46 désaccords, Panini 26 signatures/21 langues, R4.4 30 pages/10 prêtes ([dossier](../../reports/dossier-decisions-2026-12-17.md)) ; **D** : 3/3 traductions DE intégrées dans Panini (non committé là-bas), Dracula FR bloquée ; R0.1–R0.3, R0.6, R0.7 (398 langues 0,9687) et R4.1–R4.3 mesurés ([D](../../reports/rapport-integration-traductions-de.md)).
- **Pilotage (18/12).** Roadmap découpée en pages A/B/N/R ; backlog 50 fiches / 68 arêtes / frontière 3 (A6.2, N2, N4) ; I13/vague 10 et JTAG 3/4 corrigés ; manques et références remis à jour.

## Les chiffres de l'état

| invariant | valeur | contrôle |
|---|---|---|
| portes | **113** | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **1143** / **1620** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **162** (hors archive et README) | `docs/**/*.md` |
| coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
| dernière passe complète | **17/12 13 h 36** : 112 portes, 109 vertes, 3 rouges — `indice` (859 s) et `melange` (105 s) tolérées ; `sessions` corrigée/rejouée verte | `work/portes/jour-1217/registre.txt` (local) |
| 113ᵉ porte | `porte-interlingua` **verte isolément** le 18/12 : 128 tests, 43,8 s | passe complète du 18/12 à jouer |

## Les chantiers et leurs bloquants

| chantier | ligne ouverte | bloquant (ressource) | prochaine action |
|---|---|---|---|
| **A — le moteur** | **A6.2**, **A5.4**, A3.4 | A3.4 (Colab) ; A5.4 (carrier 0, 3/4 JTAG, DAC/CDR) | **A6.2** : porte ÷10 (÷2 atteint), décision 30B ; **A5.4** : `ring_phy` + DAC/CDR ; **A8.3** : défaut ou opt-in |
| **B — l'intelligence** | **B13**, B10.3 | B1.5 (corpus) ; B10.3 (encodeur) ; J4 (humain) | **gold B13** (T15), T132/T133 ; **J4** 41 désaccords |
| **N — le natif** | **N1, N2, N4** | aucun (N5 gelé par choix) | **N1 neural** : corpus + objectif contrastif/décodage rôles ; **N2** : reste 0,1835, palier 1 v4 ; **N6.6f** v14 audit ; **N6.7** texte brut OCR ; **N4.10** 0/20 ; N1 classique reste défaut |
| **R — le lecteur** | **J4** | J4 (humain) ; Panini (26 signatures) ; R4.4 (vérité humaine) | **J4** 41 désaccords ; Panini inventaire ; **R4.4** 10 pages à transcrire ; R2/R3 attendent N5/N4 |
| **I — les interactions** | clos (I01–I13) | — (limites : gold humain T15/B13, ACME/HSM, A6.2 ÷10, décodeur hybride, tête DRVM hors Rust) | aucune — mesuré/clos le 18/12 (13 fiches I, porte `porte-interlingua` 128 tests) |
| **Backlog — graphe** | **50 fiches, 68 arêtes, 3 à la frontière** | — (1 ligne sans fiche : N5) | `python3 tools/verifie_backlog.py` |
| **C1** **C2** **C3** **C4** **C5** **C6** **C7** | hors graphe (transférés au journal) | aucun (hors plan) | — |

## Ce qui reste

**A** : A6.2 ÷10 et run 30B (décision) ; A5.4 `ring_phy` + DAC/CDR ; A3.4 bloqué (Colab) ; A8.3e défaut à trancher.
**N** : N1 neural corpus/contrastif (seuil 50 %/F1 0,5 non atteint) ; N2 porte propre 2,6835 et palier 1 v4 ; N4.9 9/20, N4.10 0/20 ; N6.6f v14 audit ; N6.7 texte brut OCR ; N5 gelé.
**B** : B13 gold de pensée (T15), T132/T133 ; B10.3 bloqué par l'encodeur ; B1.5 corpus ; J4 41 désaccords.
**R** : J4 ; Panini 26 signatures/21 langues ; R4.4 10 pages à transcrire ; R2/R3 attendent N5/N4.
**D** : 3/3 DE intégrées dans Panini (non committé là-bas) ; Dracula FR bloquée ; Les Misérables / Vingt mille lieues à faire.
**Coût** : Windows manque (en pause). **Publication** : `s/v7` synchronisée avec `origin/s/v7` (`ce89e8c64`).

## Les questions ouvertes

- **R1** : 1 024 octets ? → R1.2 (3,0107 à octets constants).
- **N2 / palier 1** : < 2,5 ? → porte propre 2,6835 (manque 0,1835) ; palier 1 v4 non validé ; 34 M RoPE à recharger correctement.
- **A5.4** : 3/4 JTAG ; voie 1 et sens NIC→FPGA → DAC/CDR.
- **Coût** : remise week-end réelle ? → sinon borne 169,41 $.
- **Pensée / J4** : l'absence est-elle annotable ? → le v0 suivant tranche ; gold v2 20/46 ; J4 41 désaccords à arbitrer.

## La carte

- Méthode : [contexte](../methode/contexte.md) · [continuité](../methode/continuite.md) ·
  [résultats](../methode/resultats.md) · [portes](../methode/portes.md) · plan : [roadmap](roadmap.md) ·
  [programme A](roadmap-a-moteur.md) · [B](roadmap-b-intelligence.md) · [N](roadmap-n-natif.md) · [R](roadmap-r-lecteur.md) ·
  [I](programme-i.md) · [backlog](backlog/index.md) · preuves : [reports/](../../reports/) ·
  [journal/](../../journal/).
