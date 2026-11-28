# En ce moment

**Mis à jour : 2026-11-27, 10 h 12 HNE (passe complète 94 portes, 91/3 ; `lecteur` corrigée et rejouée verte)**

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

### Session `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Listes, l'adressage des poids *(en pause ; en clôture)*

- **Id** : `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — [`plan.md`](../../journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md).
- **Rôle** : **Listes** — quel code d'adresses pour un poids, après A5/A6. **Plan** : A5 et N.
- **Ambition** : un codec mesuré en bits exacts. **Stratégie** : le codec, puis le banc, puis la nuit.
- **Objectif final** : la liste la moins chère à qualité égale, et le code qui la lit.
- **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **`liste-h` dans DRVM** (codec, décodeur **Rust** ; parité **1,4·10⁻⁴**) ; non-FFN quantifié **3,61 Mo** ; sortie **0,952**/**0,971** ; **alerte** : 73 M ne reproduit pas son PPL — [fiches](../../reports/rapport-listes-huffman.md), [moteur](../../reports/rapport-drvm-listes.md), [alerte](../../reports/rapport-alerte-ppl-73m.md).
- **Ce qu'elle fait** : le codec, le banc, la porte.
- **Ce que font les autres** : N (le palier 1) ; A (A2.6) ; R0.7 (J4).
- **Prochaine action** : **clore la session** — la ligne est close (le pas décide, le format vit par le bus) ; le codec et la parité sont faits.
- **Bloquants** : heartbeat à rafraîchir. **Journal** : [la session](../../journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/).

## Ce qui est en cours

- **Coût, agent local, DeepSeek V4.1** : **149,03 $** DSH contre **0,148 $** professeur (**1 005×**) ; **Qwen3-30B-A3B local** : **5/5** outils, **0,42 s** contre **1,34 s** (**3,2×**), **0 $** ; **règle 11** : GPU0, allowlist ; **Windows** : `local-win` (TUI MIT, `pwsh`), LAN clé ; **DeepSeek** : tout sur `deepseek-flash` (V4.1), le Pro retiré des configs, **20 tests** ; [coût](../../reports/rapport-cout-deux-usages.md), [local](../../reports/rapport-agent-local-qwen3.md), [windows](../../reports/rapport-agent-local-windows.md), [v4.1](../../reports/rapport-deepseek-v41.md).
- **L** : contrat ; frontière 1,0 / langue 0,137/0,9687 ; fusion **0,9309/0,8226/0,8784/0,9954**.
- **R0.7 / W2–W3 — le tagger** : 402 **0,9198 → 0,9643**, H50 **0,6842 → 0,8607** ; défaut hors ligne **0 socket** ; **lot 612** : POS **0,9572** contre **0,8625** (**+9,47**), **0 refus**, **0,01869 $** — [W2](../../reports/rapport-tagger-h50.md), [lot](../../reports/rapport-tagger-612.md).
- **Panini** : UDHR **418/438** ; J3.2 **5/21** langues ; B2 **négatif** ; B1 **60 paires**, **42/44** ; **écart avec le natif (27/11)** : V14 **aveugle à l'ordre** (**0,000**), `z` **0,94–1,05** et ne sépare pas le non-sens (**0,86–0,95**), DTP **codec de positions** (WER mélangé **identique**, **5/5**) — [écart](../../reports/rapport-ecart-natif-nipada.md), [JSON](../../reports/ecart-natif-nipada.json) ; [atomes](../../reports/rapport-atomes-niveaux.md), [B1](../../reports/rapport-protocole-date.md), [CIC](../../reports/rapport-cic-v2.md).
- **N4 — grammaticalité et données** : GV **6,90 → 1,45** ; **135,5 Go** ; corpus v2 **6,90 Go** ; [grammaticalité](../../reports/rapport-grammaticalite-100m.md), [données](../../reports/rapport-donnees-inventaire.md).
- **A2.6** (24/11) : bande **7,0 Go/s** ; **branchée** sous opt-in (**1,10 Go/jeton · 157 ms → VRAM**), **15/15** tests ; clusters **comptés**, **décision branchée** ; **clos** ; [fiche](../../reports/rapport-a2.6-branchement.md).
- **A6.2 / A5** (24/11) : **17,3 Go lus** = le **chargement** (1,96 Go/couche) ; **consolidation** **÷886**/**÷355**, exacte ; **impulsions** 8 bits **26,86**, 1/cycle **2 412**, désync **13 M** ; **préentraînés** : SpikeGPT **201**, Nord **1,088B 458**, **618M 266**, **140M 415**, 7B **sans poids** ; **lot tête** **2-3×**, **14×** le CPU ([gpu-lot](../../reports/rapport-gpu-lot.md), [A6.2](../../reports/rapport-a6.2-residence.md), [A5](../../reports/rapport-localite-poids-27b.md), [consolidation](../../reports/rapport-consolidation-efferente.md), [impulsions](../../reports/rapport-impulsions-activation.md), [SpikeGPT](../../reports/rapport-spikegpt-216m.md), [gros](../../reports/rapport-gros-modeles-spikes.md)) ; **`dp4a` vivant** (`.s32.s32`, ×1,2–1,3, exact ; ×0,8 la petite) après un faux négatif de mesure ([fiche](../../reports/rapport-dp4a-sm75.md)).
- **Boucles** : 27 h en deux pas ; `tools/garde_boucle.py` ([fiche](../../reports/rapport-boucle-raisonnement.md)).
- **N6 — les trois mondes (27/11)** : corps RSN **8/8** (sac), **8/8** (ordre) ; **format** 12/12 refus, encodeur **0,036 ms** ; **degré calibré** τ_haut **0,01** (0/2 922), l'absence ne se certifie pas ; **cible française** **2 265** mots, corr. **0,21**, **p 0,013** ; **lexique 30 k** : **22 999** mots, couverture **90,4 %**, corr. **0,346**, **p 0,010** ; **chef v14 négatif** : MRR **0,0169** contre **0,0219** au lexique, **p 0,317** ; **lecture `mots`** : **0,0190**, **p 0,040** (seule significative) ; **banc N6.6** : N/F/M mesurés, composition outillée ; **porte RSN** : le moteur refuse un RSN invalide (**4/4**, code 3) ; **bloc `preuve`** **42/42**, **36/36** altérées, **4,27 ms** ; **sonde** atomes **négative** (p 0,067/0,334) ; **nuit 27/11** : lexique 30 k + chef `v14` 2 k (19 h 30) ; [N6.1](../../reports/rapport-rsn-atomes.md), [format](../../reports/rapport-format-rsn.md), [flou](../../reports/rapport-flou-calibration.md), [v14 fr](../../reports/rapport-v14-francais.md), [preuve](../../reports/rapport-bloc-preuve.md), [théorie](../theorie/trois-mondes.md).
- **A5/A6** : ternaire **plancher** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; **bascule ~5,5e-4** (à 1e-3 **−1,25/−1,91**) ; longueur **+0,32/+0,21/+0,12** (2,8/11/34 M) ; GPU ×1,3, bus ÷2,7 — [natif](../../reports/rapport-natif-listes-12m.md), [moteur](../../reports/rapport-drvm-listes.md).

## Les chiffres de l'état

> Vérifié par `tools/revue_documentation.py`.

| invariant | valeur | contrôle |
|---|---|---|
| portes | **95** (dont `porte-rsn` le 27/11) | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **873** / **1304** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **136** (hors archive et README) | `docs/**/*.md` |
| coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
| sessions / mandats | **voir l'outil** | `python3 tools/audit_sessions.py` |
| dernière passe | **27/11 16 h 30** : passe **ciblée** sur les changements — **10/10 vertes** ; la **complète** est **programmée à 5 h** (nuit 27/11, `work/nuit-27-11/`) ; la complète du 27/11 10 h 05 : **94** portes, **91/3** — `indice` et `melange` **structurelles**, `lecteur` corrigée | `work/portes-1127-16h30/registre.txt` (local, non versionné) |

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
**N** : un run `--compteur-suite` ; la porte propre (0,29) ; N4.
**A** : A2.6, A3.4, A5.4, A6.2.
**R** : la décision de routage du tagger (option b) ; J4 — l'or de rôles mesuré (second annotateur **0,71**, adjudication à faire).
**B** : B13 (gold neuronal) ; B10.3. **Panini** : 26 signatures V14. **L** : la pragmatique, r353.
**D** : 11 livres Wikisource, Gutenberg.
**Publication** : `s/v7` est **en avance** sur `origin/s/v7` ; **pousser** (décision humaine).
**Sessions** : **5/5** clos le 22/11 ([fiche](../../reports/rapport-cloture-sessions.md)).
**Coût** : le **plein** de l'agent (**89,35 $**) — travail lourd en remisée ; remise du week-end (**169,41 $**).
**Agent local** : Windows (test, ufw, BYOK 4.1), Inkling 2 Mini, session longue, routeur, préemption.

## Les questions ouvertes

- **R1** : **1 024 octets** ? → **R1.2** (3,0107 à octets constants).
- **N2** : **< 2,5** ? → **oui par la fenêtre** : 2,4759 / 2,4373 au grand corpus (1 024, 30 k pas) ; la porte **propre** reste à 2,7856. **Listes** : à quelle densité la qualité tient-elle ? → la nuit (5/10/25 %). **Natif × Nipada** : quelle lecture est **exacte** ET **ordonnée** ? → **N6** la réunit (sac + ordre, exacts) ; la sonde des atomes est **négative**, donc la prochaine mesure est **une signature V14 française** (N6.3a).
- **A5.4** : **P1 tranché** — GPU **29,37 G év/s** contre FPGA projeté (19,3) → le kernel GPU.
- **Coût** : la **remise du week-end** est-elle réelle ? → sans elle, la borne est **169,41 $** au lieu de **149,03 $**.
- **Pensée** : l'**absence** est-elle annotable ? → le **v0 suivant** tranche ; la v3 sépare les cinq rôles (**18/18**) mais le gold v2 reste à **20/46** ; J4 suit.

## La carte

- Méthode : [contexte](../methode/contexte.md) · [continuité](../methode/continuite.md) ·
  [résultats](../methode/resultats.md) · [portes](../methode/portes.md) · plan : [roadmap](roadmap.md) ·
  [semaine 2](semaine-2.md) · [backlog](backlog/index.md) · preuves : [reports/](../../reports/) ·
  [journal/](../../journal/).
