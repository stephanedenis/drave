# En ce moment

**Mis à jour : 2026-11-25, 22 h 45 HNE (nuit close ; passe 94 portes, 91/3)**

> **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
>
> **Comment lire.** Identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
>
> **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire. Les autres
> rendent un **diff** (voir [continuité](../methode/continuite.md)).

## Sessions en cours

> Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
> [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
> `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
> le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pause`.
>
> **Règle 11** : serveurs locaux arrêtés ; professeurs par l'**API DeepSeek** ; GPU à Drave.

### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût, les deux usages de DeepSeek *(en pause)*

- **Id** : `a9775987-49a7-4c03-82b1-375e8f0c5e03` — [`plan.md`](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md).
- **Rôle** : **Coût** — mesurer l'agent (**DSH**) et le **professeur**, corriger la règle de la fenêtre pleine.
- **Plan** : coût.
- **Ambition** : le prix d'une tâche en deux lignes, et la nuit plus jamais « gratuite » par convention.
- **Stratégie** : les traces d'abord, le prix par fenêtre, puis la règle.
- **Objectif final** : deux compteurs, une règle de nuit, des leviers chiffrés.
- **Fait** : **1 005×** — **149,03 $** DSH contre **0,148 $** professeur ; **60 %** au plein tarif ; **56 %** en lecture de cache ; borne haute **169,41 $** ; **règle 12** et **cycle de préparation** ; **5/5** mandats clos (`d916d591`) ; [fiche](../../reports/rapport-cout-deux-usages.md), [JSON](../../reports/cout-api.json).
- **Ce qu'elle fait** : les **deux usages** et les leviers : **−44,67 $** en déplaçant le plein, **−41,9 $** (projection) par un contexte court, la nuit à scripts.
- **Ce que font les autres** : N (le palier 1) ; B13 et R0.7 attendent **J4** et la décision `auto`.
- **Prochaine action** : **Windows** (test, ufw, BYOK 4.1) ; **Inkling 2 Mini** (#1/#2/#3) ; **session longue**, **routeur**, **préemption**.
- **Bloquants** : aucun ; la remise du week-end est à confirmer (borne **169,41 $**).
- **Journal** : [la session](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/).

### Session `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Listes, l'adressage des poids *(actif ; en clôture)*

- **Id** : `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — [`plan.md`](../../journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md).
- **Rôle** : **Listes** — quel code d'adresses pour un poids, après A5/A6. **Plan** : A5 et N.
- **Ambition** : un codec mesuré en bits exacts. **Stratégie** : le codec, puis le banc, puis la nuit.
- **Objectif final** : la liste la moins chère à qualité égale, et le code qui la lit.
- **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **`liste-h` dans DRVM** (codec, décodeur **Rust** ; parité **1,4·10⁻⁴**) ; non-FFN quantifié **3,61 Mo** ; sortie **0,952**/**0,971** ; **alerte** : 73 M ne reproduit pas son PPL — [fiches](../../reports/rapport-listes-huffman.md), [moteur](../../reports/rapport-drvm-listes.md), [alerte](../../reports/rapport-alerte-ppl-73m.md).
- **Ce qu'elle fait** : le codec, le banc, la porte.
- **Ce que font les autres** : N (le palier 1) ; A (A2.6) ; R0.7 (J4).
- **Prochaine action** : **clore la session** — la ligne est close (le pas décide, le format vit par le bus) ; le codec et la parité sont faits.
- **Bloquants** : heartbeat à rafraîchir (mandat actif). **Journal** : [la session](../../journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/).

## Ce qui est en cours

- **Coût, agent local, DeepSeek V4.1** : **149,03 $** DSH contre **0,148 $** professeur (**1 005×**) ; **Qwen3-30B-A3B local** : **5/5** outils, **0,42 s** contre **1,34 s** (**3,2×**), **0 $** ; **règle 11** : GPU0, allowlist ; **Windows** : `local-win` (TUI MIT, `pwsh`), LAN clé ; **DeepSeek** : tout sur `deepseek-flash` (V4.1), le Pro retiré des configs (VS Code, extension, Continue, professeur, DSH), **20 tests** ; [coût](../../reports/rapport-cout-deux-usages.md), [local](../../reports/rapport-agent-local-qwen3.md), [windows](../../reports/rapport-agent-local-windows.md), [v4.1](../../reports/rapport-deepseek-v41.md).
- **N2 — 100 M mesuré** : greedy **0,882** vs **0,884** (34 M), répétition **6** vs **9** ([banc](../../reports/rapport-banc-generation-100m.md)) ; **val épinglé 4,6792** contre **4,0139** (**+16,57 %**) — [pin](../../reports/rapport-corpus-epingle.md), [val](../../reports/rapport-natif-val-deux-decoupages.md).
- **L** : contrat ; frontière 1,0 / langue 0,137/0,9687 ; fusion **0,9309/0,8226/0,8784/0,9954**.
- **R0.7 / W2–W3 — le tagger** : 402 **0,9198 → 0,9643**, H50 **0,6842 → 0,8607** ; défaut hors ligne **0 socket** ; **lot 612** : POS **0,9572** contre **0,8625** (**+9,47**), **0 refus**, **0,01869 $** — [W2](../../reports/rapport-tagger-h50.md), [lot](../../reports/rapport-tagger-612.md).
- **Panini** : **14 atomes** ; UDHR **418/438** ; J3.2 **5/21** langues ; B2 **négatif** ; B1 **60 paires**, **42/44** ; [atomes](../../reports/rapport-atomes-niveaux.md), [B1](../../reports/rapport-protocole-date.md), [CIC](../../reports/rapport-cic-v2.md).
- **N4 — grammaticalité et données** (18/11) : GV **6,90 → 1,45** ; **135,5 Go** ; corpus v2 **6,90 Go** ; [grammaticalité](../../reports/rapport-grammaticalite-100m.md), [données](../../reports/rapport-donnees-inventaire.md).
- **N — l'entraînement et les corpus** (18-21/11) : 73 M **4,6792 → 3,0098** ; **150 M** v1 **2,844** / v2 **3,038** ; **nuit** : le palier 1 butte à **7,03-7,05 PPL wikitext2** (suivi) ; **rejeu des fenêtres** ; [nuit](../../reports/rapport-nuit-palier1-110k.md), [rejeu](../../reports/rapport-rejeu-des-fenetres.md), [sélection](../../reports/rapport-selection-contenu.md).
- **A2.6** (24/11) : bande **7,0 Go/s** ; **branchée** sous opt-in (**1,10 Go/jeton · 157 ms → VRAM**), **15/15** tests ; clusters **comptés**, **décision branchée** ; **clos** ; [fiche](../../reports/rapport-a2.6-branchement.md).
- **A6.2 / A5** (24/11) : **17,3 Go lus** = le **chargement** (1,96 Go/couche) ; **consolidation** **÷886**/**÷355**, exacte ; **impulsions** 8 bits **26,86**, 1/cycle **2 412**, désync **13 M** ; **préentraînés** : SpikeGPT **201**, Nord **1,088B 458**, **618M 266**, **140M 415**, 7B **sans poids** ; **lot tête** **2-3×**, **14×** le CPU ([gpu-lot](../../reports/rapport-gpu-lot.md), [A6.2](../../reports/rapport-a6.2-residence.md), [A5](../../reports/rapport-localite-poids-27b.md), [consolidation](../../reports/rapport-consolidation-efferente.md), [impulsions](../../reports/rapport-impulsions-activation.md), [SpikeGPT](../../reports/rapport-spikegpt-216m.md), [gros](../../reports/rapport-gros-modeles-spikes.md)).
- **A5/A6** : ternaire **plancher** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; **bascule ~5,5e-4** (à 1e-3 **−1,25/−1,91**) ; longueur **+0,32/+0,21/+0,12** (2,8/11/34 M) ; GPU ×1,3, bus ÷2,7 — [natif](../../reports/rapport-natif-listes-12m.md), [moteur](../../reports/rapport-drvm-listes.md).

## Les chiffres de l'état

> Vérifié par `tools/revue_documentation.py`.

| invariant | valeur | contrôle |
|---|---|---|
| portes | **94** (dont `porte-coalescence` le 24/11) | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **859** / **1242** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **134** (hors archive et README) | `docs/**/*.md` |
| coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
| sessions / mandats | **voir l'outil** | `python3 tools/audit_sessions.py` |
| dernière passe | **25/11 05 h 00** : **94** portes, **91/3** — `indice` (876 s) et `melange` (110 s) structurelles, `sessions` **rouge de circonstance** (heartbeat rafraîchi, **rejouée verte après la passe**) ; `coalescence` verte | `work/portes-1125-05h00/registre.txt` (local, non versionné ; un clone public ne le porte pas) — lire `awk '$1 ~ /^porte-/ && $2'` |

## Les chantiers et leurs bloquants

**Dépendances** : [le graphe](backlog/dependances.md) ; cette table ne garde que les **bloquants
externes** et la **prochaine action**.

| chantier | ligne ouverte | bloquant (ressource) | prochaine action |
|---|---|---|---|
| **A — le moteur** | **A6.2** | A3.4 (Colab) ; A5.4 (rig+ring) | **A6.2** : le flux ; **A5.4** : M0/M1 |
| **B — l'intelligence** | **B13** | B1.5 (corpus) ; B10.3 (encodeur) ; J4 (décision humaine) | **le gold B13** ; la politique DRVM/native ; **J4** |
| **N — le natif** | **N2, N4** | aucun (N5 gelé par choix) | **le palier 1** (corpus épinglé) ; la porte propre (0,29) |
| **R — le lecteur** | **J4** | J4 (décision humaine) ; Panini (26 signatures) ; R4.4 (vérité humaine des scans) | **J4** ; Panini ; R2/R3 attendent N5/N4 |
| **C1** **C2** **C3** **C4** **C5** **C6** **C7** | hors graphe (transférés au journal) | aucun (hors plan) | — |
| **Backlog — graphe** | **37 fiches, 43 arêtes, 3 à la frontière** | — (1 ligne sans fiche) | `verifie_backlog.py` |


## Ce qui reste

**Listes** : clos — la qualité suit le **pas d'apprentissage** (~5,5e-4 ; au-dessus, le dense diverge) ; le format vit par le **bus**.
**N** : un run à `--compteur-suite` (données neuves) ; la porte propre (0,29) ; N4.
**A** : les clusters et les bandes d'A2.6 ; A3.4 (Colab), A5.4 (FPGA : M0/M1, P2, RTL), A6.2.
**R** : la décision de routage du tagger (option b) ; J4 — l'or de rôles mesuré (second annotateur **0,71**, adjudication à faire).
**B** : B13 (gold neuronal) ; B10.3. **Panini** : 26 signatures V14, calibration 42/44. **L** : la pragmatique, r353.
**D** : 11 livres Wikisource, Gutenberg.
**Publication** : `s/v7` est **en avance** sur `origin/s/v7` ; le clone public **distant** ne porte pas les docs du 25/11, alors qu'un clone **local** du dépôt passe la revue — **pousser** (décision humaine).
**Sessions** : **5/5** clos le 22/11 ([fiche](../../reports/rapport-cloture-sessions.md)).
**Coût** : le **plein** de l'agent (**89,35 $**) — travail lourd en remisée ; remise du week-end (**169,41 $**).
**Agent local** : Windows (test, ufw, BYOK 4.1), Inkling 2 Mini, session longue, routeur, préemption.

## Les questions ouvertes

- **R1** : **1 024 octets** ? → **R1.2** (3,0107 à octets constants).
- **N2** : **< 2,5** ? → **oui par la fenêtre** : 2,4759 / 2,4373 au grand corpus (1 024, 30 k pas) ; la porte **propre** reste à 2,7856. **Listes** : à quelle densité la qualité tient-elle ? → la nuit (5/10/25 %).
- **A5.4** : **P1 tranché** — GPU **29,37 G év/s** contre FPGA projeté (19,3) → le kernel GPU.
- **Coût** : la **remise du week-end** est-elle réelle ? → sans elle, la borne est **169,41 $** au lieu de **149,03 $**.
- **Pensée** : l'**absence** est-elle annotable ? → le **v0 suivant** tranche ; la v3 sépare les cinq rôles (**18/18**) mais le gold v2 reste à **20/46** ; J4 suit.

## La carte

- Méthode : [contexte](../methode/contexte.md) · [continuité](../methode/continuite.md) ·
  [résultats](../methode/resultats.md) · [portes](../methode/portes.md) · plan : [roadmap](roadmap.md) ·
  [semaine 2](semaine-2.md) · [backlog](backlog/index.md) · preuves : [reports/](../../reports/) ·
  [journal/](../../journal/).
