# En ce moment

**Mis à jour : 2026-11-23, 13 h 20 HNE (l'agent local : 5/5, 3,2× ; règle 11 amendée, garde-fou allowlist testé)**

> **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).

## Sessions en cours

> Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
> [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
> `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
> le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pause`.
>
> **Règle 11** : serveurs locaux arrêtés ; professeurs par l'**API DeepSeek** ; GPU à Drave.

### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût, les deux usages de DeepSeek *(actif)*

- **Id** : `a9775987-49a7-4c03-82b1-375e8f0c5e03` — [`plan.md`](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md).
- **Rôle** : **Coût** — mesurer l'agent (**DSH**) et le **professeur**, corriger la règle de la fenêtre pleine.
- **Plan** : coût.
- **Ambition** : le prix d'une tâche en deux lignes, et la nuit plus jamais « gratuite » par convention.
- **Stratégie** : les traces d'abord, le prix par fenêtre, puis la règle.
- **Objectif final** : deux compteurs, une règle de nuit, des leviers chiffrés.
- **Fait** : **1 005×** — **149,03 $** DSH contre **0,148 $** professeur ; **60 %** au plein tarif ; **56 %** en lecture de cache ; borne haute **169,41 $** ; **règle 12** et **cycle de préparation** ; **5/5** mandats clos (`d916d591`) ; [fiche](../../reports/rapport-cout-deux-usages.md), [JSON](../../reports/cout-api.json).
- **Ce qu'elle fait** : les **deux usages** et les leviers : **−44,67 $** en déplaçant le plein, **−41,9 $** (projection) par un contexte court, la nuit à scripts.
- **Ce que font les autres** : N (le palier 1) ; B13 et R0.7 attendent **J4** et la décision `auto`.
- **Prochaine action** : **session longue DSH** (compaction à 32 k), **routeur frontière**, **préemption automatique** (claim GPU → `serve.sh stop`).
- **Bloquants** : aucun ; la remise du week-end est à confirmer (borne **169,41 $**).
- **Journal** : [la session](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/).

## Ce qui est en cours

- **Coût et agent local** : **149,03 $** DSH contre **0,148 $** professeur (**1 005×**) ; **Qwen3-30B-A3B local** : **5/5** outils, **0,42 s** contre **1,34 s** (**3,2×**), DSH headless répond, **0 $** ; **règle 11** : agent local GPU0, allowlist testée ; [coût](../../reports/rapport-cout-deux-usages.md), [local](../../reports/rapport-agent-local-qwen3.md).
- **N2 — 100 M mesuré · corpus épinglé** : banc apparié — greedy **0,882** vs **0,884** (34 M), répétition **6** vs **9** ; [fiche](../../reports/rapport-banc-generation-100m.md) ; **corpus épinglé** (`fae5bb73…`) ; **val épinglé 4,6792** contre **4,0139** (**+16,57 %**) — [pin](../../reports/rapport-corpus-epingle.md), [val](../../reports/rapport-natif-val-deux-decoupages.md).
- **L — le bloc langue** : contrat ; frontière script 1,0 / langue 0,137/0,9687 ; fusion réparée **0,9309/0,8226/0,8784/0,9954**.
- **R0.7 / W2–W3 — le tagger** : 402 **0,9198 → 0,9643**, H50 **0,6842 → 0,8607** ; défaut hors ligne **0 socket**, `--tagger` **code 4** sans clé ; **lot 612 exécuté** (11:30, **608 appels**, 87 550 tokens, **0,01869 $**) : POS **0,9572** contre **0,8625** (**+9,47**), ouvert **0,978** contre 0,7918, fermé à parité, **0 refus** — [W2](../../reports/rapport-tagger-h50.md), [lot](../../reports/rapport-tagger-612.md).
- **Panini** : **14 atomes** ; UDHR **418/438** ; J3.2 **5/21** langues, **V14 3/21** ; B2 **négatif** ; B1 **60 paires**, **27/60**, calibration **42/44** ; CIC **42/42**, B3 **42/42** types de Bruijn ; [atomes](../../reports/rapport-atomes-niveaux.md), [B1](../../reports/rapport-protocole-date.md), [CIC](../../reports/rapport-cic-verificateur.md), [v2](../../reports/rapport-cic-v2.md).
- **N4 — grammaticalité et données** (18/11) : GV **6,90 → 1,45** (34 → 73 M) ; **135,5 Go**, **7,5 Go** exploitable ; dédup **par ligne** **8,042 %** — corpus v2 **6,90 Go** épinglé (`9861fb39…`) ; [grammaticalité](../../reports/rapport-grammaticalite-100m.md), [données](../../reports/rapport-donnees-inventaire.md), [blocs](../../reports/rapport-dedup-blocs.md), [lignes](../../reports/rapport-dedup-lignes.md).
- **N — l'entraînement, les corpus et le décodage** (18-21/11) : 73 M **4,6792 → 3,0098** ; **150 M** v1 **2,844** / v2 **3,038** ; **nuit** : palier 1 (3,69 Go) **7,03-7,05** à 110k, il plafonne ; **rejeu des fenêtres** (défaut trouvé, `--compteur-suite` validé) ; **matrice** : dans le registre 2,68-2,74 pour tous, **hors registre le plein texte gagne** (3,58) ; [nuit](../../reports/rapport-nuit-palier1-110k.md), [matrice](../../reports/ppl-matrice-bloc2.json), [rejeu](../../reports/rapport-rejeu-des-fenetres.md), [sélection](../../reports/rapport-selection-contenu.md).
- **A2.6 — la règle des experts** (18-19/11) : bande **7,0 Go/s** (16 : aucun gain), chemins optimisés lents, PPL **37,2013** ; **branchée** en trace sous opt-in sur le vrai 30B (**1,10 Go/jeton · 156,9 ms → VRAM**), **15/15** tests, **porte** dédiée ; la **décision**, les **bandes** et le garde des clusters ; **lire** les clusters reste ; [recon](../../reports/rapport-a2.6-reconnaissance.md), [bande](../../reports/rapport-a2.6-bande-experts.md), [branchement](../../reports/rapport-a2.6-branchement.md).
- **A5 — localité des poids, 27B** (22/11) : fenêtre **nulle** (droite 45° au bf16 comme au ternaire, couche 63 exceptée), lignes **gaussiennes** ; **seul gain, le seuil 0,75× : 1,55 b/p contre 1,71** à erreur égale (**−9 à −13 %**) — [fiche](../../reports/rapport-localite-poids-27b.md), [JSON](../../reports/localite-poids-27b.json). Suite : **PPL** contre 4,7165.
- **A5 clos / A6 ouvert** (22/11-23/11) : le ternaire est au **plancher d'entropie** ([rapport final](../../reports/rapport-final-bonsai-ternaire.md)) ; la **carte des 64 couches** (hubs dans le dernier tiers, FFN plat, modularité faible) et la **segmentation** (pas de groupes partagés) ; les **dérivés** : hubs/coût à bas bits, magnitude à haut bits. **Théorie** : [les deux entropies](../../docs/theorie/deux-entropies.md) — l'ordre n'est pas apprenable, la géométrie l'est ; A/B/N/R réajustés dans la roadmap.

## Les chiffres de l'état

> Vérifié par `tools/revue_documentation.py`.

| invariant | valeur | contrôle |
|---|---|---|
| portes | **91** (dont `porte-a2.6-experts` le 18/11) | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **841** / **1159** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **132** (hors archive et README) | `docs/**/*.md` |
| coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
| sessions / mandats | **240** / **15** (14 terminés, 1 ouvert) | `python3 tools/audit_sessions.py` |
| dernière passe | **22/11 22 h 51 → 23/11 00 h 49** : **91** portes, **88/3** — `indice` (829 s) et `melange` (107 s) structurelles, `sessions` transiente (heartbeat périmé de 651 min) **rejouée verte** ; machine au repos | `work/portes/nuit-1122-2250/registre.txt` |

## Les chantiers et leurs bloquants

**Dépendances** : [le graphe](backlog/dependances.md) ; cette table ne garde que les **bloquants
externes** et la **prochaine action**.

| chantier | frontière (graphe) | bloquant (ressource) | prochaine action |
|---|---|---|---|
| **A — le moteur** | **A2.6** | A3.4 Colab ; A5.4 rig+ring ; **A6.2 libre** (MoE 18,56 Go, PPL 37,2013 ; résidence 16 GiB) | **A2.6** (experts et tête) ; **A6.2** rapport + A8.3b2 |
| **B — l'intelligence** | **B13** | **B13 : 183/183, F1 0,7902, 238/239** ; le produit installable (roue, quickstart) ; le tagger 95,75 % ; D1–E2 ; le natif (le banc, la numpy) | **le palier 1** (le corpus épinglé) ; B10.3 bloqué |
| **N — le natif** | **N2, N4** | N2 : **1 024 — 2,3911 / 2,3522** ; porte 2,7856 ; **[v2](../../reports/rapport-coordination-n2-v2.md)** ; **N4 tranché** — le banc (0,87, répétition 15), l'échelle (le vocabulaire seul), **la numpy (4/4)**, **le 2,40 non reproductible** ([alerte](../../reports/rapport-native-reproductibilite.md)) ; N5 gelé | **épingler le corpus** ([le plan](../../docs/pilotage/natif-plan.md)) ; la porte propre |
| **R — le lecteur** | **R0.7** | **R0.7 — tagger 612 0,9575 ; réel 452 0,9500 ; W2 402 0,9643, H50 0,8607 ; W3 défaut hors ligne ; X3 1 000 items 0,022 $ ; Y1 `auto` | **J4 — l'or de rôles** ; Panini (les 26 signatures) |
| **C1** **C2** **C3** **C4** **C5** **C6** **C7** | hors graphe (transférés au journal) | aucun (hors plan) | — |
| **Backlog — graphe** | **37 fiches, 43 arêtes, 3 à la frontière** | 1 ligne sans fiche | `verifie_backlog.py` |


## Ce qui reste

**N** : un run à `--compteur-suite` (données neuves) ; la porte propre (0,29) ; N4.
**A** : les clusters et les bandes d'A2.6 ; A3.4 (Colab), A5.4 (FPGA : P2 + RTL), A6.2. **R** : la
décision de routage du tagger (note prête, option b) ; J4 — l'or de rôles **mesuré** (second annotateur **0,71**, adjudication à faire). **S — clos** : rétro-traduction (**14/14**) et clitiques (16/16, 65 tests) livrées ; plus de travail de session.
**B** : B13 (gold neuronal) ; B10.3. **Panini** : 26 signatures V14, calibration 42/44. **L** : la
pragmatique, r353. **D** : la diversité — débloquée par les **Pages** Wikisource (**11 livres, 8,76 Mo**) ; Gutenberg 503 ; étendre.
**Sessions** : **5/5** mandats ouverts clos le 22/11, **0** abandonné ([fiche](../../reports/rapport-cloture-sessions.md)).
**Coût** : le **plein** de l'agent (**89,35 $**) — déplacer le travail lourd en remisée, sessions courtes, nuit à scripts ; la remise du week-end à confirmer (**169,41 $** si fausse).
**Agent local** : session longue, routeur frontière, préemption automatique ; le profil `local` et la règle 11 sont faits.

## Les questions ouvertes

- **R1** : **1 024 octets** ? → **R1.2** (3,0107 à octets constants).
- **N2** : **< 2,5** ? → **oui par la fenêtre** : 2,4759 / 2,4373 au grand corpus (1 024, 30 k pas) ; la porte **propre** reste à 2,7856.
- **A5.4** : 4 cartes + ring 40G (17/11) ; **P1 tranché** : la dispersion GPU **29,37 G év/s** bat la projection FPGA (19,3) → le kernel GPU.
- **Coût** : la **remise du week-end** est-elle réelle ? → vérifier la page officielle ; sans elle, la borne est **169,41 $** au lieu de **149,03 $**.
- **Pensée** : l'**absence** est-elle annotable ? → le **v0 suivant** tranche ; la
  restitution v1 **ne monte pas** (0,1087) ; la v3 sépare les cinq rôles (**18/18**) mais le
  gold v2 reste à **20/46** ; J4 (or de rôles) suit.

## La carte

- Méthode : [contexte](../methode/contexte.md) · [continuité](../methode/continuite.md) ·
  [résultats](../methode/resultats.md) · [portes](../methode/portes.md) · plan : [roadmap](roadmap.md) ·
  [semaine 2](semaine-2.md) · [backlog](backlog/index.md) · preuves : [reports/](../../reports/) ·
  [journal/](../../journal/).
