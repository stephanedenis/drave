# Session d2779b1b — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `d2779b1b-8a52-46c1-8072-7c0d4a4f75d5` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 01:04 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 27 |
| Appels d'outils | 27 |
| Fichiers touchés | 1 |
| Commandes | 17 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis `reports/r21-gist-16sections.json` par script python ciblé. CPU uniquement.  OBJECTIF : écrire la fiche de résultat de **R21 fenêtre 16 sections bornée à 6 144 jetons** à partir de `reports/r21-gist-16sections. … [2185 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2465 caractères tronqués]

*27 appels d'outils.* Actions notables :

- bash — List target files and R21 reports
- read
- bash — Inspect top-level keys of JSON 16 sections
- bash — Print dispositif, resume and detail keys
- bash — Print resume metrics for each arm
- bash — Inspect detail entries keys per arm
- bash — Aggregate truncation, citations and errors per arm
- bash — Locate key logic lines in r21_gist.py
- bash — Check OOM traces and 32-section artifacts
- bash — Check report absence and suivi OOM mentions
- bash — Read logs tails for 16 sections and 32 OOMs
- bash — Read launcher scripts, OOM done status, 12-section figures
- bash — Analyze truncation impact, gist citations and errors
- bash — Check current date and working tree status
- … et 6 autres

**Synthèse produite :**

⏵ Fiche R21 16 sections écrite ; rapport final :

1. fait — fiche R21 16 sections bornée 6144 : gist 93,3 % (28/30), citation 80,0 % (24/30), full2 16,7 % (5/30), full_last 63,3 % (19/30), closed_book 0 %, wrong_gist 0 % (90 % codes inventés) ; 20/30 entrées pleines tronquées à 6144 ; jetons 5938 vs 649.
2. fichiers — créé `reports/rapport-r21-gist-16sections.md` uniquement ; sources `reports/r21-gist-16sections.json`, `reports/rapport-r21-gist.md`, `work/nuit-1218/prereg-r21-{16sections-6k,32sections,32sections-8k}.md`, journaux `work/nuit-1218/r21/gist-{16sections,32sections,32sections-8k}.log`.
3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_gist.py --documents 30 --sections 16 --conditions full2,full_last,gist,closed_book,wrong_gist --jetons 64 --max-entree 6144 --graine 20261203 --json reports/r21-gist-16sections.json` → rc=0, 30/bras, gist 28/30, full2 5/30, full_last 19/30, closed_book 0/30, wrong_gist 0/30.
4. contrôle négatif — closed_book 0/30 exact et 30/30 refus ; wrong_gist 0/30 exact, 27/30 codes inventés ; full2 5/30.
5. ce qui pourrait le rendre faux — 30 docs synthétiques, 1 modèle/graine, gist oracle, troncature gauche 6144 coupe la consigne de citation (0/20 full2 et 1/20 full_last tronqués citent vs 10/10 non tronqués), métriques regex/sous-chaîne, 12 vs 16 confondu par troncature.
6. limites — 32 sections non mesuré (2 runs OOM CUDA, rc=1, aucun JSON) ; 30 docs synthétiques ; 1 modèle 3B/graine ; n=30 ; pas d'au-delà de 16 sections.
7. prochaine action — acter l'OOM 32 sections comme négatif d'ingénierie ; si reprise, rejouer avec `--max-entree 6144` (troncature déclarée) ou modèle plus léger, sans extrapoler.
8. diff d'état — R21 16 sections plafond 6144 : fiche `rapport-r21-gist-16sections.md` ; gist 93,3 % stable, full2 16,7 %, full_last 63,3 %, citation 80 %, troncature 20/30 ; 32 sections non mesuré (OOM CUDA).
9. commit — aucun.
10. blocage — aucun ; limite d'ingénierie nommée : OOM CUDA 32 sections.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-16sections.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List target files and R21 reports
- **T1** Inspect top-level keys of JSON 16 sections
- **T1** Print dispositif, resume and detail keys
- **T1** Print resume metrics for each arm
- **T1** Inspect detail entries keys per arm
- **T1** Aggregate truncation, citations and errors per arm
- **T1** Locate key logic lines in r21_gist.py
- **T1** Check OOM traces and 32-section artifacts
- **T1** Check report absence and suivi OOM mentions
- **T1** Read logs tails for 16 sections and 32 OOMs
- **T1** Read launcher scripts, OOM done status, 12-section figures
- **T1** Analyze truncation impact, gist citations and errors
- **T1** Check current date and working tree status
- **T1** Verify 12-section reference tokens and truncation
- **T1** Inspect citation distributions for full arms and gist
- **T1** Check citation presence on truncated vs untruncated prompts
- **T1** Validate first lines, links and git status

## 4. Mesures et résultats marquants

- **T1** `full2 n= 30 jetons min/moy/max= 4847 5937.7 6144 trunc>=6144: 20 (66.7%)`
- **T1** `full_last n= 30 jetons min/moy/max= 4849 5938.1 6144 trunc>=6144: 20 (66.7%)`
- **T1** `gist n= 30 jetons min/moy/max= 378 648.9 1610 trunc>=6144: 0 (0.0%)`
- **T1** `closed_book n= 30 jetons min/moy/max= 100 100 100 trunc>=6144: 0 (0.0%)`
- **T1** `wrong_gist n= 30 jetons min/moy/max= 401 648.9 1502 trunc>=6144: 0 (0.0%)`
- **T1** `lancer_n1_seed3_48k_apres_3mo.sh`
- **T1** `Loading weights:   0%|          | 0/434 [00:00<?, ?it/s]`
- **T1** `Loading weights:   5%|▍         | 21/434 [00:00<00:01, 208.14it/s]`
- **T1** `Loading weights:  12%|█▏        | 53/434 [00:00<00:01, 260.85it/s]`
- **T1** `Loading weights:  20%|██        | 88/434 [00:00<00:01, 282.93it/s]`
- **T1** `Loading weights:  29%|██▊       | 124/434 [00:00<00:00, 311.03it/s]`
- **T1** `Loading weights:  37%|███▋      | 159/434 [00:00<00:00, 322.06it/s]`
- **T1** `Loading weights:  44%|████▍     | 192/434 [00:00<00:00, 323.21it/s]`
- **T1** `Loading weights:  52%|█████▏    | 225/434 [00:00<00:00, 313.25it/s]`
- **T1** `Loading weights:  59%|█████▉    | 257/434 [00:00<00:00, 313.21it/s]`
- **T1** `Loading weights:  67%|██████▋   | 291/434 [00:00<00:00, 319.01it/s]`
- **T1** `Loading weights:  75%|███████▌  | 326/434 [00:01<00:00, 325.77it/s]`
- **T1** `Loading weights:  83%|████████▎ | 359/434 [00:01<00:00, 322.99it/s]`
- **T1** `Loading weights:  90%|█████████ | 392/434 [00:01<00:00, 314.84it/s]`
- **T1** `Loading weights:  98%|█████████▊| 424/434 [00:01<00:00, 307.02it/s]`
- **T1** `Loading weights: 100%|██████████| 434/434 [00:01<00:00, 314.05it/s]`
- **T1** `10:> **118 jetons** (60 documents), contre **10,0 %** pour le document entier (4 823). Le gist oracle`
- **T1** `11:> (93,3 %, citation 90,0 %) fait un peu mieux ; le filtre, lui, ne sait pas où est le fait.`
- **T1** `223:| le document entier | 4 823 | **10,0 %** |`
- **T1** `231:sans savoir où est le fait. Le gist oracle (93,3 %, citation 90 %) fait un peu mieux ; le filtre, lui,`
- **T1** `L02 (438 car.): > **Chiffre** : 30 documents, 16 sections, plafond 6 144 jetons — gist extractif **93,3 % (28/30)**, stable vs`
- **T1** `L09 (194 car.): > **Référence 12 sections** : [`reports/rapport-r21-gist.md`](rapport-r21-gist.md) (full2 13,3 %, full_last 76`

