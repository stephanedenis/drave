# Session 3b84c6f5 — Tu es un DÉVELOPPEUR qui

> **Journaux :** [le jour](../../2026-11-25/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `3b84c6f5-5ac2-4bc4-864a-0da6d0da6237` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-25 22:49 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 25 |
| Appels d'outils | 35 |
| Fichiers touchés | 0 |
| Commandes | 31 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un DÉVELOPPEUR qui rejoint Drave. Tu travailles UNIQUEMENT dans le clone `/tmp/drave-clone-final` (HEAD `105cd4205`), lecture seule, 4 à 5 minutes, ne modifie rien. C'est la validation finale : le clone local représente l'état du dépôt ; la publication sur le remote est une décision humaine séparée, ne la compte pas comme un défaut de documentation.  Vérifie 6 points, avec **corrigé / partie … [1578 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un DÉVELOPPEUR qui rejoint Drave. Tu travailles UNIQUEMENT dans le clone `/tmp/drave-clone-final` (HEAD `105cd4205 … [1858 caractères tronqués]

*35 appels d'outils.* Actions notables :

- bash — Check clone HEAD and top-level layout
- bash — List pilotage/methode docs and grep N2 in roadmap
- bash — Grep clos/frontière markers in roadmap
- bash — Grep N2 in backlog and frontière file
- read
- bash — Read backlog table and dependances frontière
- bash — Locate porte-produit references
- bash — Inspect porte-produit script
- bash — Grep 18 contrôles in docs
- bash — Find quickstart and 6 rouges mentions
- bash — Grep README for rouge/clone/submodule
- bash — Find quickstart file and git clone docs
- bash — Grep 6 rouges and 18 contrôles in key docs
- bash — Read REPRISE.md first half
- … et 19 autres

**Synthèse produite :**

⏵ Résultat final de la validation

**1. N2 — corrigé.** `docs/pilotage/roadmap.md` : « **clos** : B2.6… N0.3b (parité DRVM ↔ GGUF) » — N2 n'y figure plus ; `backlog/index.md` le dit « en cours » et `backlog/dependances.md` le place à la frontière.

**2. `porte-produit.sh` — corrigé.** `README.md` : « (18 contrôles, ~4 min) » ; le script compte bien 18 contrôles. `docs/produit/demarrage.md` : « **Sans le sous-module S**… **6 contrôles rouges attendues sur 18** (rôle=agent, alternative, exemples) ».

**3. Durées — corrigé.** `README.md` : « toutes les portes (~5 h) » ; `REPRISE.md` : « la passe dure **des heures** (≈5 h) ».

**4. Clone — partiel.** La commande est `git clone https://github.com/stephanedenis/drave.git`, sans `--recurse-submodules` (l. 17). La note dit « l'URL de `tools/structures` est **locale** », mais conclut « Un clone public distant ne peut pas les récupérer » et ne donne pas l'URL publique de docwatch (pourtant `https` dans `.gitmodules`).

**5. État — corrigé.** `en-cours.md` : « 2026-11-25, 22 h 45 HNE » (commit à 22 h 46) ; « sessions / mandats | **voir l'outil** » ; registre « local, non versionné ; un clone public ne le porte pas » ; « clone public **distant** » vs « clone **local** ». L'avance de `origin/s/v7` relève de la décision humaine, pas d'un défaut documentaire.

**6. Mesures — corrigé.** `README.md` : « **Mesuré au 20/11 (dépôt de développement)** : POS 86,25 %… F1 0,7902, attachement 238/239 ».

**Note : 9/10 « prêt à contribuer ».**

**Point restant unique** : dans le quickstart §1, préciser que seul `tools/structures` est local/inaccessible et que `tools/docwatch` est public (URL `https`), donc récupérable par un clone distant. La phrase « Un clone public distant ne peut pas les récupérer » est fausse pour docwatch et laisse un contributeur croire qu'aucun sous-module n'est récupérable.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Check clone HEAD and top-level layout
- **T1** List pilotage/methode docs and grep N2 in roadmap
- **T1** Grep clos/frontière markers in roadmap
- **T1** Grep N2 in backlog and frontière file
- **T1** Read backlog table and dependances frontière
- **T1** Locate porte-produit references
- **T1** Inspect porte-produit script
- **T1** Grep 18 contrôles in docs
- **T1** Find quickstart and 6 rouges mentions
- **T1** Grep README for rouge/clone/submodule
- **T1** Find quickstart file and git clone docs
- **T1** Grep 6 rouges and 18 contrôles in key docs
- **T1** Read REPRISE.md first half
- **T1** Read docs/produit/demarrage.md
- **T1** Count checks in porte-produit and read gitmodules
- **T1** Grep README durations and dev repo mentions
- **T1** Read start of en-cours.md
- **T1** Grep demarrage rouges and read README tail
- **T1** Grep en-cours for clone/registre/heartbeat
- **T1** Check system time, commit date and file mtimes
- **T1** Read en-cours tail and publication note
- **T1** Check quickstart report for porte-produit duration
- **T1** Show HEAD commit diff for key docs
- **T1** Grep parent session digest for 6 reds
- **T1** Grep alternative in quickstart docs
- **T1** Read prior validation result in digest
- **T1** Re-read quickstart note and its diff
- **T1** Grep docwatch/structures in quickstart
- **T1** Check recent commits history for quickstart
- **T1** Confirm no recurse flag and find red details
- **T1** Numbered view of quickstart clone note

## 4. Mesures et résultats marquants

- **T1** `111:[N2] lasts 4 days and is 80% complete and is colored in #b26a00`
- **T1** `205:   jeu **contaminé à 32,8 %** — voir [N2.d](../../reports/rapport-n2-budget.md)) ; **N2.h3** montre que le`
- **T1** `50:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go l`
- **T1** `53:| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (négatifs)** ; **R1.2-1024`
- **T1** `56:| **D — les données** | inventaire, corpus 10 langues, texte intégral, PDF/[OCR](../theorie/glossaire/entrees/ocr.md), documents, genres | ✅ inventaire ; **10 corpus texte intégral** (20,53 M art.,`
- **T1** `145:| **A2** | placer sur une machine : [KV](../theorie/glossaire/entrees/kv.md) paginé, [GPU](../theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md), [top-k](../theorie/glossaire/ent`
- **T1** `148:| **A5** | formats, matériels, énergie : SIMD, PTX, FPGA, KV | ✅ / 🧱 | **A5.4** : M0/M1 hors rig, puis rig+ring ; le 8 bits tardif est gratuit (+0,03 %) ; **le ternaire 27B est clos** ([rapport fi`
- **T1** `176:| **B11** | la base d'universaux typés : schéma, [parseur](../theorie/glossaire/entrees/parseur.md), codec, contexte | ✅ | **B11.10 close** (cartes, ambiguïtés refusées) ; le codec lit **100 %** |`
- **T1** `251:| **R0.3** | **[banc de lecture rapide](../theorie/glossaire/entrees/banc-de-lecture-rapide.md)** : 30 documents, 5 types, 10 questions/spans gold, modes intégral/écrémage/balayage/sélectif, contr`
- **T1** `269:| **R1.3** | **tokenisation** : octets ou BPE ; la décision est **mesurée**, pas doctrinale | ✅ **décidée : octets** (R13 close) | à octets égaux, français 2 graines BPE512 **+0,39 %** (bruit), BP`
- **T1** `README.md:37:syntagmes F1 **0,7902**, attachement **238/239** (couverture **99,58 %**), 183/183 portes B13.`
- **T1** `docs/pilotage/chantiers.md:87:| **B — l'intelligence** | le sens, la logique, les jeux, les maîtres : que sait faire le système ? | ✅ B1–B12 ; B10.3 bloqué (encodeur) ; **B13** state store v0 + DRVF +`
- **T1** `docs/pilotage/chantiers.md:91:| **L — le bloc langue** (nouveau) | le CPU peut-il étiqueter la surface et le réseau ne traiter que le résidu ? | ✅ **contrat + bloc v0** : 9 niveaux, **398 langues à 0,`
- **T1** `docs/pilotage/chantiers.md:93:| **B13 — le moteur de pensée** | penser est-il une recherche tracée sur des états pluriels ? | ✅ state store v0 + AC-3/alpha-bêta + **DRVF `thought`** + **banc anytime**`
- **T1** `docs/pilotage/plan-travail.md:42:| **L/B13 — Pensée (session `e181ce02`)** | le bloc langue (contrat heuristique + neuronal), la cascade, la pragmatique ; B13 | L, B13, la couche heuristique | **CPU**`
- **T1** `docs/pilotage/plan-travail.md:198:   **0,7539**, acte **1,0**) ; **DRVM/native** par la règle (**3 nœuds**) ; **DRVM N0.1 6/6** ; **pragmatique 130 : 1,0 / 1,0 / 0,9846 / 0,9769** — elle qualifie ; **`
- **T1** `docs/pilotage/roadmap.md:53:| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (`
- **T1** `docs/pilotage/roadmap.md:55:| **L — le bloc langue** | surface, heuristique CPU + neuronal, contrat, cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 langues à 0,9687**, script 1,0 ; **contrat écr`
- **T1** `docs/pilotage/roadmap.md:253:| **R0.7** | **la couche linguistique** : neuf niveaux (graphème → pragmatique), heuristique CPU + neuronal, substitution/parallèle/cascade, activation sémantique 51–76 % `
- **T1** `docs/pilotage/semaine-autonome.md:201:| **J2** | après-midi : corpus commun | ✅ fait | **21 textes**, 5 familles, 10 écritures, **418/438** paires exactes (95,4 %), 8/8 contrôles | `c3467170` (avec J3`
- **T1** `36:**Mesuré au 20/11 (dépôt de développement)** : POS **86,25 %** en français (**95,75 %** avec l'option `--tagger`),`
- **T1** `37:syntagmes F1 **0,7902**, attachement **238/239** (couverture **99,58 %**), 183/183 portes B13.`
- **T1** `38:Sur les **452 phrases réelles** (hors synthétique) : POS 88,91 %, F1 79,06 %, attachement`
- **T1** `39:99,46 %. Les limites sont dites : **1 span inatteignable** (`g017`), la génération du modèle`
- **T1** `59:~22 %), **plus rapide** que le calcul classique.`
- **T1** `- **sérialiser les gros lecteurs de disque** (deux lecteurs de 63 Go en parallèle : 8,6 Mo/s) ;`
- **T1** `l'Instruct et diffèrent de **1,5 à 2,5 %** de celles du base ; une différence f32 ne peut pas`
- **T1** ``--test m20` n'était pas un test — la fuite valait **×8** sur la perplexité, et trois énoncés`
- **T1** `> pour `evaluer` F1 **79,02 %** / attachement **99,58 %** (voir [`README.md`](README.md) § 3.1`
- **T1** `langue=fr script=Latn source=heuristique · 20 étiquettes · unités sémantiques=2 (61.5% du texte)`
- **T1** `**Clone sans `tools/structures`** : F1 **81,88 %**, attachement **88,70 %** ; le dépôt de développement rend F1 **79,02 %**, attachement **99,58 %**.`
- **T1** `POS         exactitude 86.25 %  (fermé 93.73 %, ouvert 79.18 %)`
- **T1** `SYNTAGMES   F1 81.88 %  (P 86.64 % / R 77.62 %)`
- **T1** `tête      F1 90.83 %  (P 96.11 % / R 86.10 %)`
- **T1** `vue linéaire (partition filtrer) F1 81.88 %  · attachement 93.72 % de couverture`
- **T1** `BASE RÉELLE (hand + reel, 452 phrases)  POS 88.91 % · F1 80.14 % · attachement 91.85 %`
- **T1** `ATTACHEMENT exact 88.70 % · couverture 93.72 % · exact sur span 94.64 % · top-k 89.54 %`
- **T1** `tête      couverture 100.00 % · top-k 95.54 %`
- **T1** `PRAGMATIQUE acte 99.67 % · négation 97.71 % · modalité 98.86 % · double sens 94.44 %`
- **T1** `FRACTION SÉMANTIQUE 54.76 %`
- **T1** `- **Fait** : **1 005×** — **149,03 $** DSH contre **0,148 $** professeur ; **60 %** au plein tarif ; **56 %** en lecture de cache ; borne haute **169,41 $** ; **règle 12** et **cycle de préparation** `
- **T1** `- **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **`liste-h` dans DRVM** (codec, décodeur **Rust** ; parité **1,4·10⁻⁴**) ; non-FFN quantifié **3,61 Mo** ; sortie *`
- **T1** `- **N2 — 100 M mesuré** : greedy **0,882** vs **0,884** (34 M), répétition **6** vs **9** ([banc](../../reports/rapport-banc-generation-100m.md)) ; **val épinglé 4,6792** contre **4,0139** (**+16,57 %`
- **T1** `- **A2.6** (24/11) : bande **7,0 Go/s** ; **branchée** sous opt-in (**1,10 Go/jeton · 157 ms → VRAM**), **15/15** tests ; clusters **comptés**, **décision branchée** ; **clos** ; [fiche](../../reports`
- **T1** `- **A5/A6** : ternaire **plancher** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; **bascule ~5,5e-4** (à 1e-3 **−1,25/−1,91**) ; longueur **+0,32/+`
- **T1** `132:**Clone sans `tools/structures`** : F1 **81,88 %**, attachement **88,70 %** ; le dépôt de développement rend F1 **79,02 %**, attachement **99,58 %**.`
- **T1** `142:POS         exactitude 86.25 %  (fermé 93.73 %, ouvert 79.18 %)`
- **T1** `- **N2** : **< 2,5** ? → **oui par la fenêtre** : 2,4759 / 2,4373 au grand corpus (1 024, 30 k pas) ; la porte **propre** reste à 2,7856. **Listes** : à quelle densité la qualité tient-elle ? → la nui`
- **T1** `- **A5.4** : **P1 tranché** — GPU **29,37 G év/s** contre FPGA projeté (19,3) → le kernel GPU.`
- **T1** `-**Mesuré au 20/11** : POS **86,25 %** en français (**95,75 %** avec l'option `--tagger`),`
- **T1** `+**Mesuré au 20/11 (dépôt de développement)** : POS **86,25 %** en français (**95,75 %** avec l'option `--tagger`),`
- **T1** `syntagmes F1 **0,7902**, attachement **238/239** (couverture **99,58 %**), 183/183 portes B13.`
- **T1** `Sur les **452 phrases réelles** (hors synthétique) : POS 88,91 %, F1 79,06 %, attachement`
- **T1** `99,46 %. Les limites sont dites : **1 span inatteignable** (`g017`), la génération du modèle`
- **T1** `7979:Sans sous-module : les 5 commandes passent (code 0), mais le produit se dégrade (rôle=objet au lieu de rôle=agent ; F1 81,88 %/attachement 88,70 % au lieu de 79,02 %/99,58 %). Surtout, porte-prod`
- **T1** `8003:**Sans sous-module** : les 5 commandes passent (code 0), mais le produit se dégrade (`rôle=objet` au lieu de `rôle=agent` ; F1 81,88 %/attachement 88,70 % au lieu de 79,02 %/99,58 %). Surtout, `p`
- **T1** `docs/produit/exemples.md:494:  (`membres: 3` ; rang 1 = REL longue, rang 2 = GV, rang 3 = REL courte) et `meta.alternative``
- **T1** `Où en est le projet (25/11, nuit close) : moteur mature (A1–A8, quelques lignes bloquées), produit exploitable (POS 86,25 %, F1 79,02 %, attachement 99,58 % avec tools/structures), natif en cours (N2)`
- **T1** `Sans sous-module : les 5 commandes passent (code 0), mais le produit se dégrade (rôle=objet au lieu de rôle=agent ; F1 81,88 %/attachement 88,70 % au lieu de 79,02 %/99,58 %). Surtout, porte-produit.s`
- **T1** `6. README « attachement 238/239 (couverture 99,58 %) » vs exécution sans structures « exact 88.70 % · couverture 93.72 % » (écart expliqué seulement au §3 du quickstart).`
- **T1** `**Où en est le projet (25/11, nuit close)** : moteur mature (A1–A8, quelques lignes bloquées), produit exploitable (POS 86,25 %, F1 79,02 %, attachement 99,58 % avec `tools/structures`), natif en cour`
- **T1** `**Sans sous-module** : les 5 commandes passent (code 0), mais le produit se dégrade (`rôle=objet` au lieu de `rôle=agent` ; F1 81,88 %/attachement 88,70 % au lieu de 79,02 %/99,58 %). Surtout, `porte-`
- **T1** `7973:Où en est le projet (25/11, nuit close) : moteur mature (A1–A8, quelques lignes bloquées), produit exploitable (POS 86,25 %, F1 79,02 %, attachement 99,58 % avec tools/structures), natif en cours`
- **T1** `7997:**Où en est le projet (25/11, nuit close)** : moteur mature (A1–A8, quelques lignes bloquées), produit exploitable (POS 86,25 %, F1 79,02 %, attachement 99,58 % avec `tools/structures`), natif en`

