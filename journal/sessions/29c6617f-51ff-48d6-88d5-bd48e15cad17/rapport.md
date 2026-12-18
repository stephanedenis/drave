# Session 29c6617f — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `29c6617f-51ff-48d6-88d5-bd48e15cad17` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 11:12 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 37 |
| Appels d'outils | 122 |
| Fichiers touchés | 15 |
| Commandes | 70 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome, échéance 60 min, contexte léger.  OBJECTIF : auditer les documents vivants hors pilotage mis à jour, corriger uniquement les faits manifestement périmés/contradictoires, et lister les cas ambigus. Lis d'abord `docs/pilotage/en-cours.md` (résumé) et `docs/pilotage/roadmap.md` (index), puis cherche dans `docs/` (hors `d … [3170 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome, échéance 60 min, contexte léger.  OBJEC … [3450 caractères tronqués]

*122 appels d'outils.* Actions notables :

- bash — Lister racine, docs et pilotage
- read
- bash — Chercher affirmations périmées connues dans docs
- bash — Chercher 27/10 et renvois roadmap.md#
- bash — Lister docs vivants et rapports
- bash — Chercher JTAG et renvois manques
- bash — Chercher compteurs I et backlog
- bash — Vérifier état git et liste outils
- bash — Lancer la revue de documentation (base)
- bash — Lancer taille documents et porte tableaux
- bash — Repérer les documents datés
- bash — Lire l'outil de revue et reports/README
- bash — Chercher compteurs obsolètes restants
- bash — Chercher renvois aux sections roadmap
- … et 88 autres

**Synthèse produite :**

⏵ 1. fait — 31 corrections dans 15 docs vivants autorisés + reports/INDEX régénéré (18 fiches ajoutées, 1123→1141)
2. fichiers — docs/implantation/plan-4-fpga-40g.md, docs/methode/{continuite,mission,organisation-du-depot}.md, docs/pilotage/{README,interlingua-6-chantiers,natif-plan,plan-interactions}.md, docs/produit/interactions.md, docs/theorie/{glossaire,interactions-modules,lecture-rapide,modele-natif,parcours,trois-mondes}.md, reports/INDEX.md
3. mesure — `python3 tools/revue_documentation.py` code 1 (1144 fiches/1621 JSON/162 doc/113 portes/8 chapitres ; ❌ compteurs en-cours 1143/1620 vs disque 1144/1621) ; `python3 tools/taille_documents.py` code 0 (T0 max 3650/4000 ; ✅ tous les documents chargeables dans leur budget) ; `bash tools/porte-tableaux.sh` code 1 (❌ docs/pilotage/roadmap-n-natif.md:21 — 5 cellules ≠ 4 attendues ; 2439 fichiers examinés)
4. contrôle négatif — 0 lien cassé dans mes 15 docs, 0 ancre introduite cassée, budgets respectés (organisation 1603/1800, glossaire 1180/1500, mission 763/1200, reports/README 2779/2800 inchangé), `index_reports.py --verifier`=0, aucun tableau cassé par mes edits, aucun fichier ajouté/supprimé, pas de git add/commit
5. ce qui pourrait le rendre faux — éditions concurrentes pendant l'audit (N4.11 + rapport/JSON n4-11 créés, roadmap-n-natif.md:21 cassé, en-cours non recompté) et reports/README non complété pour les fiches 18/12
6. limites — cas ambigus laissés : docs/README.md:45 utilisation.md encore *(daté 27/10)* (exclu ; en-tête dit 28/11–29/11, pilotage/README corrigé en 29/11), backlog/{A5.4:135 4/4 cartes historique, I13:82 701/124 historique}, backlog/index:156 omet I (exclu), compteurs de lignes obsolètes glossaire/parcours (vision 121 vs 147, format-flux 209 vs 187, resultats 47 vs 54), reports/README sans les fiches 18/12 (budget plein), 2 ancres cassées dans fiches historiques reports/ (rapport-a2.6-branchement.md, rapport-r0.7-decision.md) signalées seules, plan-interactions §9 reste daté 16–17/12
7. prochaine action — corriger roadmap-n-natif.md:21 (fusionner la 5e cellule N4) et en-cours compteurs 1144/1621, docs/README utilisation 29/11, puis relancer revue/tableaux et intégrer/committer
8. diff d'état — 18/12 — Audit docs vivants : 15 docs corrigés (I01–I13, JTAG 3/4, N2 34 M, renvois roadmap, compteurs), reports/INDEX régénéré (1141 fiches) ; taille verte ; revue/tableaux rouges sur edits concurrents hors périmètre (compteurs en-cours, tableau roadmap-n-natif N4).
9. commit — aucun
10. bl
… [159 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md` | 0 | 8 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/interactions-modules.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/mission.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/modele-natif.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/trois-mondes.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/lecture-rapide.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/organisation-du-depot.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/README.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/interlingua-6-chantiers.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/natif-plan.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/plan-interactions.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/parcours.md` | 0 | 1 |

### Commandes exécutées (échantillon)

- **T1** Lister racine, docs et pilotage
- **T1** Chercher affirmations périmées connues dans docs
- **T1** Chercher 27/10 et renvois roadmap.md#
- **T1** Lister docs vivants et rapports
- **T1** Chercher JTAG et renvois manques
- **T1** Chercher compteurs I et backlog
- **T1** Vérifier état git et liste outils
- **T1** Lancer la revue de documentation (base)
- **T1** Lancer taille documents et porte tableaux
- **T1** Repérer les documents datés
- **T1** Lire l'outil de revue et reports/README
- **T1** Chercher compteurs obsolètes restants
- **T1** Chercher renvois aux sections roadmap
- **T1** Inspecter le plan FPGA 40G et ses 4/4 JTAG
- **T1** Lire index_reports et suite revue documentation
- **T1** Comparer reports/INDEX.md au disque
- **T1** Chercher renvois/sections roadmap cassés
- **T1** Chercher les faits périmés listés et vérifier README reports
- **T1** Voir ce qui a été modifié au dernier commit
- **T1** Examiner les renvois roadmap dans théorie
- **T1** Examiner docs interactions périmés
- **T1** Examiner plan-interactions état et historique
- **T1** Chercher 49/65/112/158 dans docs vivants
- **T1** Chercher fiches I et RoPE dans docs vivants
- **T1** Chercher renvois manques/INDEX et dates 27/10
- **T1** Lire page roadmap N et titres des pages programme
- **T1** Lire le plan parent et l'état git courant
- **T1** Vérifier compteurs glossaire, hub 07 et README reports
- **T1** Lire la synthèse Interlingua et dates des fiches manquantes
- **T1** Chercher occurrences vagues/701/713 et fiches 18/12
- **T1** Lire confirmation N2 et structure manques.md
- **T1** Vérifier les ancres des liens locaux docs/reports
- **T1** Chercher références fiches I et I13 hors pilotage
- **T1** Voir les modifications en cours du parent
- **T1** Lire renvois roadmap dans méthode et glossaire
- **T1** Lire contextes modele-natif, trois-mondes et plan FPGA
- **T1** Lire fin interactions, 577 et budgets des fichiers cibles
- **T1** Lister dates des 17 fiches absentes de INDEX
- **T1** Lire l'outil budget, comptes de lignes et contexte 577 tests
- **T1** Chercher renvois § et mentions roadmap restants
- … et 30 autres

## 4. Mesures et résultats marquants

- **T1** `docs/pilotage/natif-plan.md:171:**N3 neural direct (question → réponse) : ~15 %** (q28/34 M) contre **100 %** pour le N3 symbolique :`
- **T1** `docs/implantation/strategies-fpga.md:387:**Quand elle gagne** : le 34 M (8–10 Mo quantifiés, 2,5 Mo/carte), le 100 M, la démonstration`
- **T1** `docs/implantation/strategies-fpga.md:667:2. **Le natif 11 M en S3, puis le 34 M/73 M en S4.** **M1** (le fit ; **calcul 4,40 Mo à 256**,`
- **T1** `docs/pilotage/plan-interactions.md:198:| V1 | I11, I04, I07 | ✅ mesurées | morpion 12/12 sans perte, maths 6/6 + refus 4/4, traduction honnête, parité 3/3 ; 10/10 exécutions, effets/idempotence 10/10,`
- **T1** `docs/pilotage/plan-interactions.md:218:**Vague 26 (16/12)** : A294/A298 fuzz socle diff/lire 150 appels + 2 bugs corrigés (surrogates) ;  A291/A297 fuzz événements sessions + 3 bugs corrigés ; A295 fu`
- **T1** `docs/pilotage/roadmap-a-moteur.md:21:| **A5** | formats, matériels, énergie : SIMD, PTX, FPGA, KV | ✅ / 🧱 | **A5.4** : M0/M1 faits ; **NIC 2 × 40G** installée (10/12, x8 Gen3, NUMA 1, 2/2 liens down) `
- **T1** `docs/pilotage/roadmap.md:53:| **[A — le moteur](roadmap-a-moteur.md)** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : ring 5 nœuds 7/7 en simulation`
- **T1** `docs/pilotage/roadmap.md:115:| A5.4 FPGA | ring matériel : **carrier 0**, NIC ne verrouille pas (modules sans CDR), **3/4 JTAG** (`1-3.2` HS), DAC/CDR | `ring_phy` (refclk 644,53125 MHz, 4 × 10,3125 G`
- **T1** `docs/implantation/strategies-fpga.md:577:| **M4** | le ring tient-il 4,8 Go/s ? | P0/P2 du rig : cartes visibles, JTAG, PCIe, I2C QSFP, deux cartes en ring | 4,8 Go/s mesurés, 4 cartes visibles, aucun`
- **T1** `docs/implantation/plan-4-fpga-40g.md:201:| JTAG FT232H | **4/4** (le 10/12) | OpenOCD 0.12, `interface/ftdi/um232h.cfg`, `ftdi_location` ; 2–6 MHz, ~43 s/carte ; `1-3.1`…`1-3.4` répondent (`0x029070dd`
- **T1** `docs/implantation/contexte-long.md:367:6 192 demandes, 2 880 manques (53,5 % de succès) et 10,64 Go montés sur le bus.`
- **T1** `docs/pilotage/en-cours.md:3:**Mis à jour : 2026-12-18, 11 h 10 HNE (**I13 Interlingua vagues 1–10** 713 tests / porte 128 ; **A6.2** routage appris ÷2 vs top-2 ; **N1 neural naturel 10×** 13/61 exact `
- **T1** `> **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko : la lire **par partie**,`
- **T1** `| [`rapport-r21-gist.md`](rapport-r21-gist.md) | **R2.1** — séparation des concurrents : adjacents **100 %**, absents **94,4 %**, séparés **4,4 %** ; filtre d'entités classique **88,3 %** à **118 jeto`
- **T1** `| [`rapport-format-rsn.md`](rapport-format-rsn.md) | **N6.1a** — format RSN v0 : 12/12 refus, 8/8 documents, corps 2,5× texte, encodeur 0,036 ms ; sidecar, pas encore la porte |`
- **T1** `| [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) | **N6.3c** — lexique élargi : 22 999 mots, couverture 90,4 % (vs 57,4 %), corr. 0,346 (vs 0,209), MRR 2,3× hasard, p 0,010 ; ridge MRR 0`
- **T1** `| [`rapport-banc-trois-mondes.md`](rapport-banc-trois-mondes.md) | **N6.6** — banc trois colonnes : N (PPL 2,40, `mots` 0,0190), F (τ 0,01, couverture 90,4 %), M (sac 8/8, ordre 8/8, preuve 42/42) ; c`
- **T1** `| [`rapport-a83e-lot.md`](rapport-a83e-lot.md) | **A8.3e** — lot aligné sur le jeton : lots 1/2/4/8 = 61,9920 (Q8_0), 47,3769 (Q4_0), écart 0,00 % ; références `porte-flux` unifiées |`
- **T1** `| [`rapport-n1-surface.md`](rapport-n1-surface.md) | **N1** — surface réelle : 64 phrases, déterminisme 64/64, décodeur 61/64, **miroir 28/64** (négatif), invariance 5/11, rôles permutés 0/61 ; fuite `
- **T1** `| [`rapport-n1-neural.md`](rapport-n1-neural.md) | **N** — **N1 neural q28** : surface → `RSN1` 100 % aléatoire (1000/1000) / 99,28 % lexical (1382/1392) à lr 5e-5 16k ; 8k 99,2 / 96,4 % ; 5ᵉ gabarit `
- **T1** `| [`rapport-n1-neural-naturel.md`](rapport-n1-neural-naturel.md) | **N** — **N1 neural sur texte naturel** : F1 faits **0,295** (littérature 500) / **0,395** (61 réelles), exact 5,2–9,8 %, parse 95–99`
- **T1** `| [`rapport-lexique-consolide.md`](rapport-lexique-consolide.md) | **N6.3a** — lexique consolidé : artefact 0,86 Mo refusable (float16, sha256, Ȳ), jeu 30 k caché, 5 folds (corr 0,342 ; ridge λ=1 MRR `
- **T1** `| [`rapport-bloc-preuve.md`](rapport-bloc-preuve.md) | **N6.4** — bloc `preuve` : 42/42, 36/36 altérées, rejeu 42/42, refus nommés, 4,27 ms/preuve |`
- **T1** `| [`rapport-ocr-campagne.md`](rapport-ocr-campagne.md) | **R4.4** — OCR de masse : 1 232/1 232 traités, 285 succès (23,1 %), 947 erreurs nommées (646 pages < 50 car., 210 sans pages, 91 minuscules), 2`
- **T1** `| [`rapport-banc-rag.md`](rapport-banc-rag.md) | **R / Phase D** — banc RAG à gold : 50 questions « qui a écrit X ? », 3 répétitions 0 °C, 3 B — retrieval@3 70 %, réponse@1 60 %, citation@1 58 %, fidé`
- **T1** `| [`rapport-modele-local.md`](rapport-modele-local.md) | **B / Phase C** — modèle local 3–7 B : Qwen2.5-3B-Instruct 23/24 (95,8 %) et 10/10 au banc dur à 126 tok/s, 7B 23/24 et 10/10 à 71 tok/s, 0,5B `
- **T1** `| [`rapport-recherche-quotidien.md`](rapport-recherche-quotidien.md) | **R/D — Phase A** : bibliothèque interrogeable — 7 335 textes distincts / 16 563 fichiers (9 228 copies, hash), 299 329 termes, B`
- **T1** `| [`rapport-base-reelle.md`](rapport-base-reelle.md) | **B13** — base honnête : `--reel`, 452 phrases, POS 88,91 %, F1 79,06 % |`
- **T1** `docs/pilotage/roadmap.md:55:| **[N — le natif](roadmap-n-natif.md)** | DRVM, `drave-n0`, distillation, usage, échelle, **les trois mondes (N6)** | N6.1/N6.2/N6.3/N6.6f mesurés (preuve Python+Rust **42`
- **T1** `> cartes n'émet pas encore. Le câblage **B** (anneau à 5 nœuds, 3 DAC + 2 AOC, 2 × 40G) est **câblé**.`
- **T1** `| Les quatre cartes | Stratix V GS D5, **172 600 ALM**, **1 963 M20K** (4,9 Mo), **4 Go DDR3** (9,66 Go/s lecture), 2 Hard IP PCIe x8, **2 × QSFP+ 40GbE**, FT232H, flash 256 Mbit | `FPGA-Stratix-V/doc`
- **T1** `| Hauru (T7910) | deux slots ×16 Gen3 sur le CPU2 (NUMA 1) ; **Slot1_CPU2 porte la NIC `a1:00.0`** (la Radeon retirée), les 4 NVMe `a2–a5` sur les root ports `a0:03.0–.3` ; **Slot2_CPU2 à vérifier** (`
- **T1** `| Le 40G | 4 voies × 10,3125 Gbps par port, 64b/66b, **≈ 4,8 Go/s utiles** par lien, **full-duplex** | `carte-storey-peak.md` |`
- **T1** `| La licence | Quartus Prime **Standard 21.1** ; licence `~/.altera.quartus/license.dat` **validée le 07/12** : `safe_idle` compile **0 erreur** (24 Mo, 1:56) | `quartus_env.sh` · `safe_idle` (07/12) `
- **T1** `| Le fit du natif | **3,61 Mo** de poids mesurés pour le 11 M ; **M1 calculé** : **4,40 Mo** à fenêtre 256 (**89,7 %** M20K), **5,09 Mo** à 512 ; le 73 M ferait ~18 Mo à 2 bits | [stratégies](strategi`
- **T1** `| Le débit dense | GPU **29,37 G év/s** contre **19,3 G** projetés pour quatre cartes : le FPGA ne gagne pas le débit | [rapport GPU scatter](../../reports/rapport-gpu-scatter.md) |`
- **T1** `| La trace | **16,6 Mo** par passe de 128 jetons, soit **130 Ko/jeton** ; à 10–40 k tok/s, **1,3–5,2 Go/s** | [rapport flux A6.2](../../reports/rapport-flux-a6.2.md) |`
- **T1** `(4,8 Go/s par sens) tient, l'agrégation des deux ports dans le même sens (9,6 Go/s) non.`
- **T1** `sur Hauru (2 × 40G = 9,6 Go/s ; un slot x8 Gen3 plafonne à ~6,5 Go/s utiles).`
- **T1** `- Le **fit M1** : **4,40 Mo** calculés à fenêtre 256 (89,7 % M20K), **à la limite** ; le **fit Quartus**`
- **T1** `reste à faire ; 5,09 Mo à 512. Le découpage S4 s'il échoue.`
- **T1** `**5 liens × 2 extrémités = 10 ports** : 8 côté FPGA, 2 côté NIC. C'est le seul câblage qui utilise`
- **T1** `23-| Les quatre cartes | Stratix V GS D5, **172 600 ALM**, **1 963 M20K** (4,9 Mo), **4 Go DDR3** (9,66 Go/s lecture), 2 Hard IP PCIe x8, **2 × QSFP+ 40GbE**, FT232H, flash 256 Mbit | `FPGA-Stratix-V/`
- **T1** `26-| Hauru (T7910) | deux slots ×16 Gen3 sur le CPU2 (NUMA 1) ; **Slot1_CPU2 porte la NIC `a1:00.0`** (la Radeon retirée), les 4 NVMe `a2–a5` sur les root ports `a0:03.0–.3` ; **Slot2_CPU2 à vérifier*`
- **T1** `200-| Licence `.dat` | **validée (07/12)** | `safe_idle` compile 0 erreur ; 24 Mo ; 1:56 ; aucune image bloquée |`
- **T1** `201:| JTAG FT232H | **4/4** (le 10/12) | OpenOCD 0.12, `interface/ftdi/um232h.cfg`, `ftdi_location` ; 2–6 MHz, ~43 s/carte ; `1-3.1`…`1-3.4` répondent (`0x029070dd`) ; le port `1-3.2` est revenu après`
- **T1** `203-| `otma_bringup.svf` | en SRAM | design **2 HIP x8** (référence) ; 52 Mo, md5 `a067f1ea…c4e490` ; le dossier `work/x1` est un nom de log |`
- **T1** `559-**Le 11/12, le 40G est construit.** L'IP **`alt_e40_e100`** (MAC & PHY, 40GbE, **4 × 10,3125**,`
- **T1** `docs/theorie/modele-natif.md:460:| **FFN creux routé** | 8 experts, top-2, k-WTA 25 % : la sparsité est un budget | [`roadmap.md`](../pilotage/roadmap.md) § N |`
- **T1** `docs/pilotage/backlog/A5.4-fpga.md:4:> **État matériel (14/12)** : licence 07/12 ; **NIC 2×40G installée 10/12**, x8 Gen3, câblée en B ; **accès rig opérationnel**, **3/4 cartes en JTAG** (`1-3.2` : c`
- **T1** `11:> **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko : la lire **par partie**,`
- **T1** `460:| **FFN creux routé** | 8 experts, top-2, k-WTA 25 % : la sparsité est un budget | [`roadmap.md`](../pilotage/roadmap.md) § N |`
- **T1** `capacité à budget égal donne −8,1 %, mais le prior domine — la structure d'abord ;`
- **T1** `| modèle natif | `drave-n0` 11,47 M ; N1 neural q28 1–3/61 hors gabarits ; N3 neural ~15 % contre 100 % symbolique | I09 : ports et A/B par surface/action, après les corpus |`
- **T1** `| **I02 actions** | `action.interpreter` | 12 actions × 3 surfaces, parité 12/12, 8/8 refus ([rapport](../../reports/rapport-i02-actions.md)) | 3 capacités, interprétation sans exécution |`
- **T1** `| V1 | I11, I04, I07 | ✅ mesurées | morpion 12/12 sans perte, maths 6/6 + refus 4/4, traduction honnête, parité 3/3 ; 10/10 exécutions, effets/idempotence 10/10, annulations 4/4, refus 7/7 ; invarianc`
- **T1** `**Vague 3 (16/12)** : A65 allowlist hôtes (`--hotes`/`DRAVE_HOTES`, 10 tests) ; A85 persistance sessions TTL/ids/corruption (3 tests) ; A62 CSV (6 formats/9 modules) ; A39 audit sécurité (13/13) ; A61`
- **T1** `**Vague 26 (16/12)** : A294/A298 fuzz socle diff/lire 150 appels + 2 bugs corrigés (surrogates) ;  A291/A297 fuzz événements sessions + 3 bugs corrigés ; A295 fuzz routeur seed 2 300 requêtes ; A294/A`
- **T1** `docs/methode/ressources.md:56:10,70 M, 16,02 M, 22,54 M, +1,65 à 1,92 %) ; le **masque calibré** à 4,04 M est **quasi égal** (0,02 %). Prochaine`
- **T1** `docs/pilotage/backlog/N2-distillation.md:48:Prochaine action : **corpus propre plus large** (3,24 Mo ≈ 10 époques ; la règle d'arrêt ≤ 2,65 n'a`
- **T1** `docs/pilotage/plan-travail.md:41:| **N2 — le natif (session `0733c5bb`)** | entraîner et évaluer le modèle natif sur les corpus D, mesurer longueur, capacité, diversité | N2, N4, le mètre honnête | **`
- **T1** `docs/theorie/vision.md:105:  à 750, −0,49 % à 1 000) et un **négatif à 30 langues**. La capacité ne paie **qu'avec les données**.`
- **T1** `docs/theorie/synthese/05-la-pensee-sans-verbaliser.md:60:   d'écart ; et l'empreinte de copie à **49,3 % contre 76,9 %** en lecture (trois exécutions) ;`
- **T1** `docs/implantation/format-flux.md:55:| trace dense, 512 jetons | 132 396 736 o | **66 370 408 o (−49,87 %)** |`
- **T1** `docs/implantation/contexte-long.md:152:| int4 | 63,6107 (+384 %) | **41,9442 (+219 %)** | **49,9438 (+287 %)** |`
- **T1** `docs/implantation/contexte-long.md:239:| f32 | 65 536 | 16,0 | **1,2** | ×13 | 1,5e-5 |`
- **T1** `docs/implantation/llm-externe.md:42:| natif, 610/20 | 3,71 % à 500 pas, **1,29 %** à 750, **−0,49 %** à 1 000 |`
- **T1** `docs/implantation/encodeur-visuel.md:189:- **Pas de déconvolution** : un flou σ=4 n'est pas réparé (49,6 % brut → 53,2 % après`
- **T1** `docs/implantation/strategies-fpga.md:222:| DRVM f32 complet (11,65 Mo) | 11,65 | 1,38 | 0,10 | 13,13 | **268 %** | non |`
- **T1** `docs/implantation/strategies-fpga.md:565:  mortes retirées ; le f32 complet fait 11,65 Mo et ne tient pas.`
- **T1** `docs/pilotage/roadmap-b-intelligence.md:22:| **B5** | la sémantique des jeux : contrat [RSN-jeu](../theorie/glossaire/entrees/rsn-jeu.md), cinq niveaux, bruit | ✅ | aucune — 112 items, **100 %** au ni`
- **T1** `docs/theorie/carte.md:44:| **B5/B6** jeux symboliques | **faits** — 112 items, 100 % niveau 4, pensée 5/5 | [concept](jeux-symboliques.md) · [fiche](../../reports/rapport-jeux-symboliques.md) |`
- **T1** `docs/implantation/strategies-fpga.md:113:| PE événementiel | **176 ALM**, 0 DSP, 5 M20K, **112,5 MHz** | mesuré (synthèse) |`
- **T1** `docs/implantation/strategies-fpga.md:175:| **attention** (`qkv` + `out`) | **4,838 Mo** | **41,5 %** | 6 blocs × (602 112 + 200 704 o f32) |`
- **T1** `docs/implantation/strategies-fpga.md:416:0 DSP, 112,5 MHz**) montre que l'arithmétique entière n'a pas besoin de DSP ni de fréquence ;`
- **T1** `docs/implantation/strategies-fpga.md:605:  hors dépôt) — 176 ALM, 0 DSP, 112,5 MHz ; 1 202 ALM, 0,86 évt/cycle.`
- **T1** `docs/implantation/contexte-long.md:527:3. **Tous les régimes se dégradent fortement avec la longueur** (×9 pour le RoPE`
- **T1** `docs/theorie/histoire.md:11:| **Qtrinet** (origine) | inférence de LLM en ternaire / multi-bits sur un cluster de cartes **Stratix V** (Microsoft Storey Peak), 100 % logique, sans DSP. Le cahier des c`
- **T1** `docs/theorie/glossaire.md:100:À la racine, `README.md` (19 ko) donne l'état général et `REPRISE.md` (12 ko) la`
- **T1** `docs/produit/demarrage.md:93:> pour `evaluer` F1 **79,02 %** / attachement **99,58 %** (voir [`README.md`](README.md) § 3.1`
- **T1** `| **N1** | `drave-n0` : 11,47 M, 6 blocs, octets, attention locale, FFN creux | ✅ / 🔬 **Classique = défaut** : 3 niveaux 22/22, porte 99, miroir réel **28/64**, surface neutre fuite **0/171** (2 438 →`
- **T1** `| **N6** | **les trois mondes** : corps RSN à deux identités, ports `v14`/`niveaux`/`langue`, bloc `preuve`, banc à trois colonnes | 🔬 **N6.1** sac exact/invariant 8/8, ordre 8/8, `inconnu` WER ρ 1,0 `
- **T1** `32,8 %) ; N2.h3 : la **position apprise** verrouille jusqu'à 256 (PPL 256 : 14,11 → 3,25 avec`
- **T1** `2. **Le saut de calcul existe, le saut de contenu n'existe pas.** Sortie précoce : −24,05 % de`
- **T1** `3. **La mémoire manque.** Signal courant R² 0,992, il y a 8 pas −0,681, l'entraînement l'aggrave`
- **T1** `| **C3 corpus/gold** | [`corpus_interlingua.py`](../tools/interactions/corpus_interlingua.py) | 60 docs × 6 formats × 3 seeds = **1 080 surfaces**, 5 folds disjoints, fuite=0 ; chutes négatives 1,0 / `
- **T1** `| **C5 Panini hub** | [`panini_hub.py`](../tools/interactions/panini_hub.py) | index 3 303 o reconstruit/vérifié, 6 requêtes [4,2,1,1,2,0], 24 projections 100 % fidèles, export 4 046→4 233 o (**non co`
- **T1** `- **C5c Panini hub** : **FUSE réel** (montage 102,1 ms, 4/4 objets, 18 fichiers/4 142 o, fidélité`
- **T1** `100 %, démontage rc=0 sans résidu, refus nommé `FUSE_INDISPONIBLE`) ; **persistance verrouillée**`
- **T1** `processus × 3 annotations → 6/6 sans perte) ; tests 9 (0,58 s).`
- **T1** `fit moyen 115 ms, mesure 3 seeds 33,7 s ; contrôles négatifs tous vrais.`
- **T1** `(46 Mo, 11,8 M params, 6 blocs, d_model 224, bytes) chargé en torch CUDA ; **parité torch/numpy`
- **T1** `(6 formats), CUDA, 15 époques, 56 s ; **exact test 0/180 = 0,0** (char accuracy 11,15 %,`
- **T1** `> le `drave --config` et la sonde GGUF lisent **40 couches × 2 raccords × 4 copies ×`
- **T1** `> 47,28 Mo), une politique linéaire apprise par bloc à partir de l'**état d'entrée`
- **T1** `> du routeur + position** retrouve le routage oracle à **99,3 % (top-1)** et`
- **T1** `> **99,6 % (recouvrement top-2)** ; au budget **k = 1 expert/jeton/bloc**, elle`
- **T1** `> **trigrammes max 4 > 3** ; boucles 2/25 = 8 % ≤ 10 %, V14 0,6786 et GV min 4/5 conformes).`
- **T1** `> **13/25 = 52 % de boucles, trigrammes max 60** : générations dégradées, chiffres/zéros en boucle).`
- **T1** `| **q28 142 M** (`q28.pt`) | ❌ 24/25 | ✅ **0,6786** (0,6111) | ❌ 2/25 = 8,0 % (≤ 10 %) ; **trigr. 4** | ✅ 4/5 | 0,5897 | **refusé** (R1, R3) |`
- **T1** `| **142 M RoPE 8k** (`142m_rope_8k.pt`) | ✅ 25/25 | ❌ **0,1139** (0,0717) | ❌ **13/25 = 52,0 %** ; **trigr. 60** | ✅ 4/5 | 0,2406 | **refusé** (R2, R3) |`
- **T1** `| palier 1 73 M (absolu) | ❌ 23/25 | ✅ 0,6299 (0,5359) | ❌ 11/25 = 44,0 % ; trigr. 9 | ❌ 3/5 | 0,5679 | **refusé** (R1, R3, R4) |`
- **T1** `segment 31 o ×2) et le trigramme 4 (`de voitures de communication` /`
- **T1** `mais s'effondre en génération libre (V14 0,114, 52 % de boucles, trigrammes 60), tandis que q28`
- **T1** `- **A6.2 — flux et routage appris (17–18/12).** Flux **16,6 Mo = 3,12 %** du fichier, **5 400 o/bloc/jeton** ; experts **1,097 Go/jeton** en RAM ; HC 1 638 400 val/jeton, 838,86 Mo/passe de 128 ; rout`
- **T1** `- **N1 neural — naturel 10× (17/12).** 45 000 paires, 1 000 val/test, 500 externes ; **24k : 13/61 (21,31 %), F1 0,474** ; 32k : 11/61, **F1 0,505**, littérature 10,67 %, externe 6,6 % ; gabarits 96–9`
- **T1** `littérature 10,67 %, externe 6,6 %) ; critère 50 % / F1 0,5 non atteint ; **N1 classique reste`
- **T1** `2 319 lignes de Rust sans dépendance, 5,3 G événements/s sur CPU, 16 jetons`
- **T1** `du projet : le chemin « push » (listes) bat le dense en dessous de ~22 % de`
- **T1** `> fichier de 179 Ko, et des **dates dans le futur**.`
- **T1** `attention locale (fenêtre 256), un **FFN creux routé** (8 experts, top-2, k-WTA 25 %), **3 têtes précoces**`
- **T1** `| **FFN creux routé** | 8 experts, top-2, k-WTA 25 % : la sparsité est un budget | [`roadmap.md`](../pilotage/roadmap.md) § N |`
- **T1** `| **G0 — licence** | `safe_idle` compile | **fait le 07/12** : 0 erreur, 24 Mo, 1:56 | sans `.dat`, le compile échoue |`
- **T1** `| **G1 — M1** | fit du 11 M | **calcul 4,40 Mo** (89,7 %) à 256 ; fit Quartus à faire | 5,09 Mo à 512 ; le 4,20 Mo de poids ne tient pas |`
- **T1** `| **G2 — PCIe x8** | **conditionnel (F+ riser)** ; `lspci -d 1172:00a7` (référence) et `-d 1414:` (usine), `LnkSta` | x8 Gen3, DMA ~6,5 Go/s | l'image x1 n'existe pas ; une carte en PCH ne s'énumère p`
- **T1** `| **G2b — opérateur PCIe** | **conditionnel (F+ riser)** ; `event_pe` + `event_reader` + DDR3 sur la carte labo, listes réelles | bit-exact vs CPU, DMA 6,5 Go/s | mauvaise liste/opcode refusé ; compte`
- **T1** `| **G4 — MAC** | trames entre 2 cartes | 0 CRC, débit ~4,8 Go/s | FCS corrompu rejeté ; mauvais dst rejeté |`
- **T1** `| **G6b — lien hôte** | B, 3 DAC + 2 AOC ; les ports montent quand les cartes émettent (après G3/G5) | 2 ports up, echo, 4,8 Go/s/port | un AOC coupé → l'autre côté reste atteignable ; AOC retourné → `
- **T1** `| **G9 — bus** | trace 16,6 Mo/passe | rejeu déterministe | liste corrompue → identité RSN refusée |`
- **T1** `- **refclk 644,53125 MHz** (`CLK_QSFP_OSC`, `T7/T6`) — c'est la refclk du 10,3125 Gbps, donc du 40G ;`
- … (tronqué)

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : docs/pilotage/backlog/I13-interlingua-semantique.md:24:| **coût** | CPU seul, numpy/PyTorch optionnel ; porte `porte-interlingua` ≈ 44 s (128 tests) ; pas de réseau/GPU | docs/pilotage/backlog/I13-int
- **T1** : [stderr] bash: -c: line 1: unexpected EOF while looking for matching ``' [exit code: 2]

