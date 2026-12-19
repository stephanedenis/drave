# Session cf5c637f — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `cf5c637f-c9fc-40f7-87a6-1699d5df8707` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 01:04 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 28 |
| Appels d'outils | 40 |
| Fichiers touchés | 1 |
| Commandes | 35 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis les JSON par script python ciblé. CPU uniquement.  OBJECTIF : écrire la fiche de résultat **N2 142 M, graines 1–5 (n=5)** à partir des mesures `work/nuit-1218/n2/mesure-142m_seed{2,3,4,5}.json` et `courbe-142m_ … [2075 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2355 caractères tronqués]

*40 appels d'outils.* Actions notables :

- bash — List N2 measurement and prereg files
- bash — Inspect JSON keys of seed measurements
- bash — Find preregistration files for N2 seeds
- bash — Parse targeted fields of four measurement JSONs
- bash — Read curve JSONs and seeds45 prereg
- bash — Count lines and read seeds preregistration
- bash — Read first 80 lines of reference report
- bash — List related N2 reports and seed1 artifacts
- bash — Read end of reference report
- bash — Inspect structure of reference result JSON
- bash — Inspect training logs for device and run metadata
- bash — Inspect log headers and seed1 sidecar metadata
- bash — Extract controls and curve values per seed
- bash — Compute n=5 statistics for val, test, curves, permutation
- … et 25 autres

**Synthèse produite :**

⏵ Livraison de la fiche N2 graines 1–5 et du JSON strict
1. Fait — N2 142 M graines 1–5 (n=5) : val 2,6864 ± 0,0039 (min 2,6834, max 2,6920), test 2,7346 ± 0,0092 (min 2,7198, max 2,7443) ; 0/5 graine < 2,5 (manque 0,1864 val, 0,2346 test).
2. Fichiers — reports/rapport-n2-seeds-n5.md ; reports/n2-seeds-n5.json (créés seuls ; aucun existant modifié).
3. Mesure — script Python de relecture stricte + recalcul des 10 JSON sources (statistics.mean/stdev ddof=1, contrôles) : « VALIDATION FINALE OK: JSON strict sans NaN, 5 mesures conformes, stats ddof=1, 5/5 controles, 0/5 < 2,5 », exit 0.
4. Contrôle négatif — le seuil scientifique < 2,5 échoue pour les 5 graines (val min 2,6834, test min 2,7198) ; aucun contrôle de porte n'échoue (déterminisme, permutation 1932–2115 > 100, test > val, corpus intact).
5. Ce qui pourrait le rendre faux — n=5, une seule recette (init q28, lr 1e-4, archi 142 M, corpus 3,24 Mo), entraînements CUDA non rejoués bit-à-bit, sidecar config non épinglé par sha256, incertitude du mètre sur 180 224 o non quantifiée, PPL n'est pas lecture.
6. Limites — non testé : autre lr/architecture/budget, autre corpus, n>5, graine négative dédiée, intervalle de confiance, généralisation 30B ; mètre CUDA-only non rejoué en CPU ; checkpoints work/ non suivis ; seed 1 en porte v1 vs seeds 2–5 v2 ; prereg réel prereg-n2-seeds.md (pas prereg-n2-seeds23.md).
7. Prochaine action — ne pas empiler les graines (effet ~0,004 vs manque 0,1834) ; suivre le levier nommé en amont : corpus propre plus large (3,24 Mo ≈ 10 époques).
8. Diff d'état — en-cours (non écrit) : « N2 142 M graines 1–5 (n=5) : val 2,6864 ± 0,0039, test 2,7346 ± 0,0092, 0/5 < 2,5 (manque 0,1834) ; contrôles OK (déterminisme, permutation, test > val, corpus) ; variabilité faible ; prochain levier : corpus propre plus large. »
9. Commit — aucun (pas de git add).
10. Blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `reports/rapport-n2-seeds-n5.md` | 1 | 1 |

### Commandes exécutées (échantillon)

- **T1** List N2 measurement and prereg files
- **T1** Inspect JSON keys of seed measurements
- **T1** Find preregistration files for N2 seeds
- **T1** Parse targeted fields of four measurement JSONs
- **T1** Read curve JSONs and seeds45 prereg
- **T1** Count lines and read seeds preregistration
- **T1** Read first 80 lines of reference report
- **T1** List related N2 reports and seed1 artifacts
- **T1** Read end of reference report
- **T1** Inspect structure of reference result JSON
- **T1** Inspect training logs for device and run metadata
- **T1** Inspect log headers and seed1 sidecar metadata
- **T1** Extract controls and curve values per seed
- **T1** Compute n=5 statistics for val, test, curves, permutation
- **T1** Locate seed1 measurement JSON and check reference entry
- **T1** Verify seed1 raw measurements and controls
- **T1** Find existing reports with seed variability conventions
- **T1** Check statistical field naming in reports JSON
- **T1** Check seed1 metadata and recompute corpus hashes
- **T1** Print full precision statistics
- **T1** Inspect gate version differences
- **T1** Show concise diff of gate script v1 to v2
- **T1** Filter non-comment changes in gate script
- **T1** Locate JSON generator for gate measurements
- **T1** Check version constant and history in gate Python helper
- **T1** Count lines of seed launcher scripts
- **T1** Inspect seed1 measurement metadata and checkpoint sizes
- **T1** Generate strict aggregated JSON result file
- **T1** Inspect first 10 lines of the report
- **T1** Validate JSON strictness, stats, controls, report keywords
- **T1** Check git status for created files only
- **T1** Inspect actual Python gate changes v1 to v2
- **T1** Verify report values and links; strict JSON re-dump
- **T1** Update JSON version note and run final validation
- **T1** Recheck first 10 lines and created file status

## 4. Mesures et résultats marquants

- **T1** `lancer_n1_seed3_48k_apres_3mo.sh`
- **T1** `- **Limites** : un corpus de 3,24 Mo, un lr/architecture, entraînements CUDA possiblement`
- **T1** `- **Limites attendues** : 3 graines seulement, un corpus propre de 3,24 Mo, un seul lr/architecture ;`
- **T1** `> — **−0,1021** sous la référence 2,7856, **36 %** de l'écart au seuil 2,5 comblé ; il reste`
- **T1** `> 8 000 pas = 33 Mo vus ; lr 1e-4 sauf mention) ; `tools/porte-n2.sh <pt> --mode mesure --json …``
- **T1** `> (mètre RoPE L 1 024, 8 lots × 16 fenêtres, canal fourni) et `work/n2ac/eval_longueurs.py --rope``
- **T1** `> **confondus** ; `corpus_propre` est **3,24 Mo** (8 000 pas = 33 Mo vus ≈ 10 époques) ; le seuil`
- **T1** `init `base-wiki-45m`, lr 3e-4, 8 000 pas = 33 Mo vus), soit **0,2856** au-dessus du seuil. Le`
- **T1** `Tous : RoPE, **seq 512 = window 512**, lot 8, graine 1, **8 000 pas = 33 Mo vus** (le budget de`
- **T1** `**8 lots × 16 fenêtres**, canal fourni, **L 1 024**) et courbe `eval_longueurs.py --rope`
- **T1** `**36 %** de l'écart comblé. **Décomposition** : +0,2777 pour le prior q28 (vs aléatoire), +0,1335`
- **T1** `levier suivant nommé est un **corpus propre plus large** (3,24 Mo ≈ 10 époques) — pas plus de`
- **T1** `4. **`corpus_propre` est petit** (3,24 Mo, 8 000 pas = 33 Mo vus ≈ 10 époques) : la val est`
- **T1** `disjointe (0 % de fuite, sha256 épinglés) mais la marge est mince.`
- **T1** `6. **Le meilleur checkpoint est dans `work/`** (non suivi, 568 Mo) : il n'est pas épinglé ; un`
- **T1** `- **Meilleur point : 2,6835** (test 2,7368), **−0,1021** sous 2,7856, **36 %** de l'écart comblé ;`
- **T1** `recette : "RoPE, seq 512, window 512, lot 8, graine 1, 8 000 pas = 33 Mo vus (budget de propre512-8k) ; lr 1e-4 sauf mention"`
- **T1** `[list len 6 ] ["une graine (1)", "8 000 pas = 33 Mo vus sur 3,24 Mo (~10 époques) : allonger peut mémoriser"]`
- **T1** `aed66be91 17/12 — N1 neural naturel 10× 13/61 (F1 0,474), N4.9 analogues 9/20, N6.6f preuve Python+Rust 42/42, N2 2,6835 / v4 non validé, N6.7 OCR FR, N2 plongement, D 3/3 DE, décisions, docs budgets`
- **T1** `> **Mesure** : `tools/porte-n2.sh <pt> --mode mesure --json …` (val deux fois, test, permutation graine 0 ; mètre `work/n2ac/eval_longueurs.py --rope`, 8 lots × 16 fenêtres, canal fourni, L 1 024) ; c`
- **T1** `> **Dispositif** : 142 M q28 (`work/nuit-26-11/q28.pt`, dim 896, expert-hidden 896), RoPE, seq/window 512, lot 8, lr 1e-4, 8 000 pas = 33 Mo vus, corpus `data/corpus_propre` (train 3 244 858 o, val/te`
- **T1** `> **Ce qui pourrait le rendre faux** : n=5 et une seule recette (init q28, lr 1e-4, archi 142 M, corpus 3,24 Mo) ; entraînements CUDA (noyaux variables, pas de rejeu bit-à-bit) ; seed 1 mesurée le 15/`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : total 4435900 drwxr-xr-x. 1 stephane stephane      1430 19 déc 01:03 . drwxr-xr-x. 1 stephane stephane      2220 19 déc 01:03 .. -rw-r--r--. 1 stephane stephane      9682 18 déc 20:25 142m_seed2.log -
- **T1** : JSON strict OK, schema= drave.n2-seeds-n5 bytes= 19952 mesures seeds 1-5 OK ; 5/5 val/test > 2,5 ; 5/5 controles vrais stats n=5 val/test/courbe OK (ddof=1) val {'moyenne': 2.68636, 'ecart_type_echant

