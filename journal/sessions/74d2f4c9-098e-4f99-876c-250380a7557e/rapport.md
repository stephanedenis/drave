# Session 74d2f4c9 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `74d2f4c9-098e-4f99-876c-250380a7557e` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 01:15 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 19 |
| Appels d'outils | 30 |
| Fichiers touchés | 1 |
| Commandes | 28 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis `reports/r21-filtre-16sections.json` par script python ciblé. CPU uniquement.  OBJECTIF : écrire la fiche de résultat **R21 filtre classique, fenêtre 16 sections bornée à 6 144 jetons** à partir de `reports/r21 … [2077 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2357 caractères tronqués]

*30 appels d'outils.* Actions notables :

- bash — List source files and line counts
- bash — Inspect JSON top-level structure
- bash — Find R21 filtre reports and read prereg
- bash — Compute exact counts from JSON details
- bash — List R21 reports and find 12-section sheet
- bash — Read first part of gist 16-section report
- bash — Check truncation, failures, and citation anomaly
- bash — Locate 12-section filtre sheet and arm definitions
- bash — Recompute citation distributions and arm failures
- bash — Read middle of gist 16-section report
- bash — Check status and references of missing 12-section sheet
- bash — Read 16-section launcher and 12-section run log tail
- bash — Inspect 12-section filtre JSON summary
- bash — Check timestamps of R21 filtre artifacts
- … et 16 autres

**Synthèse produite :**

⏵ Fiche R21 filtre 16 sections écrite, vérifiée et transmise
1. Fait — fiche `reports/rapport-r21-filtre-16sections.md` créée : filtre 93,3 % (28/30), bm25_top3 100 % (citation §2 1/30), full 16,7 % (22/30 codes inventés, 20/30 tronqués à 6 144), closed_book 0 %/100 % refus ; instrument 30/30, précision 1,0.
2. Fichiers — créé `reports/rapport-r21-filtre-16sections.md` uniquement ; sources `reports/r21-filtre-16sections.json`, `work/nuit-1218/prereg-r21-filtre-16sections.md`, `reports/rapport-r21-gist.md`, `reports/r21-filtre.json`, `reports/rapport-r21-gist-16sections.md` ; `reports/rapport-r21-filtre.md` absent.
3. Mesure — lecture Python ciblée du JSON : tous les effectifs et les 10 premières lignes (chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux) confirmés ; `git status --short` : seul le fichier autorisé créé.
4. Contrôle négatif — `closed_book` 0/30 exact et 30/30 refus ; `full` 22/30 codes inventés ; `filtre_section` 5/30 échoue avec seul « (section 16) » sans code ; 2 échecs `filtre` sur phrase extraite correcte.
5. Ce qui pourrait le rendre faux — troncature gauche à 6 144 non marquée dans le JSON (20/30 `full`), lexique de modificateurs et entité fixés à la main, n = 30 avec un seul modèle 3B et une seule graine, `citation_2` deviné sur les bras sans étiquette, `rapport-r21-filtre.md` absent, champ `date` JSON codé en dur à `2026-12-04`.
6. Limites — 32 sections non mesuré (OOM CUDA côté gist, aucun chiffre inventé) ; autres modèles, graines, corpus et questions non testés ; nombre de jetons coupés par document inconnu ; 12 sections comparées sur graine appariée (`filtre` 93,3 % = 93,3 %, sorties identiques 30/30) et agrégat deux graines (88,3 %).
7. Prochaine action — acter/reconstituer la fiche 12 sections absente, rejouer la graine 20261204 à 16 sections pour un appariement deux graines, et n'aborder 32 sections qu'avec un budget tenant en VRAM (ex. 6 144) en déclarant la troncature.
8. Diff d'état — R2.1 : fiche R21 filtre classique 16 sections (`reports/rapport-r21-filtre-16sections.md`) écrite depuis le JSON ; filtre 93,3 % (28/30), bm25_top3 100 % (citation §2 1/30), full 16,7 % (20/30 tronqués), closed_book 0/100 % refus ; `rapport-r21-filtre.md` 12 sections absente ; prochaine : 2e graine à 16 sections.
9. Commit — aucun (pas de `git add`).
10. Blocage — aucun (`reports/rapport-r21-filtre.md` absent, contourné par `rapport-r21-gist.md` et les JSON à 12 sections).

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `reports/rapport-r21-filtre-16sections.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List source files and line counts
- **T1** Inspect JSON top-level structure
- **T1** Find R21 filtre reports and read prereg
- **T1** Compute exact counts from JSON details
- **T1** List R21 reports and find 12-section sheet
- **T1** Read first part of gist 16-section report
- **T1** Check truncation, failures, and citation anomaly
- **T1** Locate 12-section filtre sheet and arm definitions
- **T1** Recompute citation distributions and arm failures
- **T1** Read middle of gist 16-section report
- **T1** Check status and references of missing 12-section sheet
- **T1** Read 16-section launcher and 12-section run log tail
- **T1** Inspect 12-section filtre JSON summary
- **T1** Check timestamps of R21 filtre artifacts
- **T1** Compare summaries across all R21 filtre JSONs
- **T1** Search references to 12-section filtre result
- **T1** Find 88.3% context in related reports
- **T1** Check preregs and order JSON for 12-section filtre
- **T1** Inspect r21_filtre.py definitions and metrics
- **T1** Read targeted sections of r21_filtre.py
- **T1** Read 12-section filtre context in gist report
- **T1** Check 16-section run artifacts and seed2 summary
- **T1** Inspect JSON date code and truncation counts 12 vs 16
- **T1** Inspect sample outputs and failure details
- **T1** Check paired outputs and 12-section truncation effects
- **T1** Check git baseline, bf16 setting, and target absence
- **T1** Verify fiche header lines and git status
- **T1** Cross-check fiche key figures and 10-line header

## 4. Mesures et résultats marquants

- **T1** `- **Question** : le filtre d'entités classique R2.1 (12 sections : filtre 88,3 % à 118 jetons,`
- **T1** `- **Critère** : descriptif ; comparer aux 12 sections (filtre 88,3 %, full/closed_book) ; noter`
- **T1** `la troncature éventuelle à 6 144 et les contrôles closed_book ~0 % ; si OOM/échec, négatif`
- **T1** `> **Chiffre** : 30 documents, 16 sections, plafond 6 144 jetons — gist extractif **93,3 % (28/30)**, stable vs 12 sections (93,3 %) ; citation juste **80,0 % (24/30)** contre 90,0 % ; `full2` **16,7 %`
- **T1** `> **Mesure** : JSON strict [`reports/r21-gist-16sections.json`](r21-gist-16sections.json) (schéma `drave.r21-gist` v2, n = 30 par bras, 5 bras), run terminé le 2026-12-19 01:00:10 EST (`rc=0`) ; **20/`
- **T1** `> **Contrôle négatif** : `closed_book` 0/30 exact et 30/30 refus ; `wrong_gist` 0/30 exact, 27/30 codes inventés (90,0 %), 1/30 refus, 2 sorties sans code ; le contrôle de position reste discriminant `
- **T1** `> **Référence 12 sections** : [`reports/rapport-r21-gist.md`](rapport-r21-gist.md) (full2 13,3 %, full_last 76,7 %, gist 93,3 %, citation 90 %, 4 823 / 587 jetons) · **Ligne de roadmap** : R2.1.`
- **T1** `troncature à 6 144 ; les contrôles négatifs `closed_book` et `wrong_gist` sont attendus à 0 %. En cas`
- **T1** `| `full2` | 16,7 % (5/30) | 3,3 % (1/30) | 73,3 % (22/30) | 0,0 % (0/30) | 5 937,7 |`
- **T1** `| `full_last` | 63,3 % (19/30) | 23,3 % (7/30) | 40,0 % (12/30) | 0,0 % (0/30) | 5 938,1 |`
- **T1** `| `gist` | **93,3 % (28/30)** | **80,0 % (24/30)** | 0,0 % (0/30) | 0,0 % (0/30) | **648,9** |`
- **T1** `| `closed_book` | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) | **100,0 % (30/30)** | 100,0 |`
- **T1** `| `wrong_gist` | 0,0 % (0/30) | 0,0 % (0/30) | **90,0 % (27/30)** | 3,3 % (1/30) | 648,9 |`
- **T1** `- `full2` : **20/30 (66,7 %) à 6 144** ; les 10 non tronqués vont de 4 847 à 6 079 jetons.`
- **T1** `- `full_last` : **20/30 (66,7 %) à 6 144** ; les 10 non tronqués vont de 4 849 à 6 080 jetons.`
- **T1** `pleins (10,0 %).`
- **T1** `| `full2` exact | 13,3 % (4/30) | 16,7 % (5/30) | +3,3 pts (+1 cas) |`
- **T1** `| `full2` citation juste | 10,0 % (3/30) | 3,3 % (1/30) | −6,7 pts (−2 cas) |`
- **T1** `| `full_last` exact | 76,7 % (23/30) | 63,3 % (19/30) | −13,3 pts (−4 cas) |`
- **T1** `| `full_last` citation juste | 66,7 % (20/30) | 23,3 % (7/30) | −43,3 pts (−13 cas) |`
- **T1** `| `gist` exact | 93,3 % (28/30) | 93,3 % (28/30) | 0 pt (0 cas) |`
- **T1** `| `gist` citation juste | 90,0 % (27/30) | 80,0 % (24/30) | −10,0 pts (−3 cas) |`
- **T1** `| `closed_book` exact / refus | 0 % / 100 % (30/30) | 0 % / 100 % (30/30) | 0 |`
- **T1** `| `wrong_gist` exact / codes inventés | 0 % / 96,7 % (29/30) | 0 % / 90,0 % (27/30) | 0 / −6,7 pts |`
- **T1** `| entrées au plafond 6 144 (bras pleins) | 3/30 (10,0 %) | 20/30 (66,7 %) | +17 cas |`
- **T1** `(93,3 %), exactement comme à 12 sections, pour 648,9 jetons d'entrée soit ~9,1× moins que les bras`
- **T1** `**`full2` reste très bas.** 5/30 (16,7 %), soit +1 cas seulement vs 12 sections (4/30, 13,3 %). La`
- **T1** `**Conclusion.** Sur 16 sections bornées à 6 144 jetons : gist extractif stable à 93,3 % (citation`
- **T1** `80,0 %), `full2` reste bas (16,7 %), `full_last` baisse (63,3 %), les contrôles négatifs restent à`
- **T1** `0 %. La comparaison 12 → 16 sections est **confondue par la troncature** (3/30 → 20/30 entrées au`
- **T1** `Loading weights:   0%|          | 0/434 [00:00<?, ?it/s]`
- **T1** `Loading weights:   6%|▌         | 27/434 [00:00<00:01, 257.05it/s]`
- **T1** `Loading weights:  12%|█▏        | 53/434 [00:00<00:01, 258.40it/s]`
- **T1** `Loading weights:  20%|██        | 87/434 [00:00<00:01, 290.62it/s]`
- **T1** `Loading weights:  27%|██▋       | 117/434 [00:00<00:01, 289.85it/s]`
- **T1** `Loading weights:  34%|███▍      | 148/434 [00:00<00:00, 288.75it/s]`
- **T1** `Loading weights:  41%|████      | 179/434 [00:00<00:00, 294.91it/s]`
- **T1** `Loading weights:  48%|████▊     | 209/434 [00:00<00:00, 279.88it/s]`
- **T1** `Loading weights:  56%|█████▌    | 242/434 [00:00<00:00, 283.86it/s]`
- **T1** `Loading weights:  63%|██████▎   | 275/434 [00:00<00:00, 297.35it/s]`
- **T1** `Loading weights:  70%|███████   | 305/434 [00:01<00:00, 278.24it/s]`
- **T1** `Loading weights:  78%|███████▊  | 337/434 [00:01<00:00, 289.98it/s]`
- **T1** `Loading weights:  85%|████████▍ | 367/434 [00:01<00:00, 272.24it/s]`
- **T1** `Loading weights:  92%|█████████▏| 398/434 [00:01<00:00, 278.87it/s]`
- **T1** `Loading weights:  98%|█████████▊| 427/434 [00:01<00:00, 271.93it/s]`
- **T1** `Loading weights: 100%|██████████| 434/434 [00:01<00:00, 283.47it/s]`
- **T1** `reports/README.md:24:| [`rapport-r21-gist.md`](rapport-r21-gist.md) | **R2.1** — séparation des concurrents : adjacents **100 %**, absents **94,4 %**, séparés **4,4 %** ; filtre d'entités classique **`
- **T1** `reports/rapport-r21-gist.md:9:> (lexique de modificateurs, **sans oracle**) retrouve **30/30** la phrase exacte et rend **88,3 %** à`
- **T1** `reports/rapport-r21-gist.md:180:**Lecture.** Le filtre rend **88,3 %** à **118 jetons**, sans oracle — le gist n'est pas nécessaire.`
- **T1** `work/nuit-1218/prereg-r21-16sections-6k.md:12:  full_last 76,7 %, gist 93,3 %, citation 90 % ; closed_book/wrong_gist 0 %) ; noter la`
- **T1** `work/nuit-1218/prereg-r21-32sections-8k.md:15:  `full_last` 76,7 %, `gist` 93,3 %, citation 90 %, `closed_book` 0 %, `wrong_gist` 0 %) ; noter`
- **T1** `work/nuit-1218/prereg-r21-32sections.md:5:  gist 93,3 %, citation 90 %) tient-elle à **32 sections** (~12 800 jetons) ? Le gist extractif`
- **T1** `work/nuit-1218/prereg-r21-filtre-16sections.md:4:- **Question** : le filtre d'entités classique R2.1 (12 sections : filtre 88,3 % à 118 jetons,`
- **T1** `work/nuit-1218/prereg-r21-filtre-16sections.md:10:- **Critère** : descriptif ; comparer aux 12 sections (filtre 88,3 %, full/closed_book) ; noter`
- **T1** `**Lecture.** Le filtre rend **88,3 %** à **118 jetons**, sans oracle — le gist n'est pas nécessaire.`
- **T1** `lexical ne l'explique pas). `bm25_top3` (les trois mentions **adjacentes**) : **98,3 %** — quand les`
- **T1** `concurrents sont sous ses yeux, le modèle compare les qualificatifs. Le document entier : **10,0 %**.`
- **T1** `Le modèle **sait** comparer les qualificatifs quand les concurrents sont sous ses yeux (98,3 %) ; il`
- **T1** `les perd quand du texte les sépare. Ce n'est ni la distance au fait seule (83,4 % à 860 jetons), ni`
- **T1** `la présence des concurrents seule (98,3 % à 168) : c'est leur **séparation**.`
- **T1** `ou après → une autre entité) retrouve **30/30** la bonne phrase et rend **93,3 %** à **118 jetons**,`
- **T1** `sans savoir où est le fait. Le gist oracle (93,3 %, citation 90 %) fait un peu mieux ; le filtre, lui,`
- **T1** `1	# R2.1 — R21 filtre classique, fenêtre 16 sections bornée à 6 144 jetons : filtre 93,3 %, bm25_top3 100 %, full 16,7 % et 20/30 entrées tronquées`
- **T1** `2	> **Chiffre** : 30 documents, 16 sections, plafond 6 144 jetons — `filtre` **93,3 % (28/30)** (citation §2 33,3 %, 118,1 jetons), `filtre_section` **83,3 % (25/30)**, `bm25` **93,3 % (28/30)**, `bm2`
- **T1** `5	> **Contrôle négatif** : `closed_book` 0/30 exact et 30/30 refus (« inconnu »), citation inventée §4 sur 30/30 ; `full` 22/30 codes inventés (73,3 %) pour 5/30 exact ; `filtre_section` échoue 5/30 a`
- **T1** `8	> **Référence 12 sections** : [`reports/rapport-r21-gist.md`](rapport-r21-gist.md) § 3 quinquies (deux graines : `filtre` 88,3 %, `bm25_top3` 98,3 %, `full` 10,0 %) ; graine 20261203 seule ([`r21-fi`
- **T1** `9	> **Référence 16 sections gist** : [`reports/rapport-r21-gist-16sections.md`](rapport-r21-gist-16sections.md) (`gist` 93,3 %, `full2` 16,7 %, 20/30 tronqués à 6 144 ; 32 sections OOM CUDA non mesuré`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : ls: cannot access 'reports/rapport-r21-filtre.md': No such file or directory -rw-r--r--. 1 stephane stephane 49617 19 déc 01:09 reports/r21-filtre-16sections.json -rw-------. 1 stephane stephane 13217

