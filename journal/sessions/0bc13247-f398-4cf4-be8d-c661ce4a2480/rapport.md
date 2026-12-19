# Session 0bc13247 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `0bc13247-f398-4cf4-be8d-c661ce4a2480` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 02:32 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 20 |
| Appels d'outils | 29 |
| Fichiers touchés | 2 |
| Commandes | 13 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis les JSON par script python ciblé. CPU uniquement.  OBJECTIF : écrire la fiche de résultat du run **N2 142 M sur le sous-corpus apparié 3,24 Mo** à partir de `work/nuit-1218/n2-3mo/{142m_3mo.log,mesure-3mo.log,c … [2528 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2808 caractères tronqués]

*29 appels d'outils.* Actions notables :

- bash — List target run files and line counts
- read
- bash — Print measurement JSON contents
- bash — Check corpus sizes, reference files, and PPL val logic
- bash — Inspect subcorpus manifest JSON
- bash — Locate key sections in referenced reports
- bash — Summarize subcorpus manifest and list N2 reports
- bash — Compare sidecars of reference, large, and 3mo runs
- bash — Read contamination results from manifest
- bash — Inspect schema shape of similar result JSONs
- bash — Preview headers of related result sheets
- bash — Compute epochs, shares, deltas, and check new paths
- write `reports/rapport-n2-3mo.md`
- bash — Write strict JSON result file
- … et 5 autres

**Synthèse produite :**

⏵ Fiche et JSON N2 3mo écrits et validés

1. fait — val 1 024 = 3,5783, test = 3,5716, permutation = 1 353,4991, 10,0984 époques ; +0,8948 en val vs référence 2,6835, +0,5528 vs large 3,0255 : négatif nommé, anomalie à investiguer (sur-apprentissage visible : PPL val interne ~3,251→4,210 ; 11,16 % dépôt répété 10,1×).
2. fichiers — `reports/rapport-n2-3mo.md` (92 lignes, 10 premières = synthèse) et `reports/n2-3mo.json` (strict, `allow_nan=False`, 20 clés) ; aucun fichier existant modifié.
3. mesure — `bash tools/porte-n2.sh work/nuit-1218/n2-3mo/142m_3mo_8k.pt --mode mesure --json work/nuit-1218/n2-3mo/mesure-3mo.json` → val 3,5783 = val bis, test 3,5716, perm 1 353,4991 ; validation `json.loads(..., parse_constant=reject)` OK, 0 NaN/Inf, recoupement sources OK.
4. contrôle négatif — les deux branches pré-enregistrées échouent (ni ≤ large−0,10 ni ±0,05 du large ; écarts +0,5528/+0,8948) et le garde-fou test > val échoue (3,5716 ≤ 3,5783) ; seuil < 2,5 non atteint (manque 1,0783).
5. ce qui pourrait le rendre faux — un seul seed/lr ; val/test = dépôt alors que le sous-corpus n'a que 11,16 % dépôt (3 912 passages) répété 10,1× ; qualité/mélange, canal et fenêtres non écartés ; alerte split non résolue ; config sidecar non épinglée par sha256.
6. limites — non testé : 29 Mo × 10 époques, val appariée littérature/wiki, autre seed, contamination non exacte (< 96 o/paraphrases), rejeu bit-à-bit ; PPL ≠ lecture.
7. prochaine action — évaluer le checkpoint 3mo sur une val appariée littérature/wiki (ou les fenêtres du sous-corpus), vérifier canal/fenêtres, répliquer avec un autre seed.
8. diff d'état — N2 3mo (142 M, 8 000 pas, 10,1 époques, mélange 11,16/52,77/36,07) : val 3,5783 / test 3,5716, négatif nommé plus mauvais que référence 2,6835 et large 3,0255 ; anomalie à investiguer (sur-apprentissage, dépôt 11,16 %) ; fiche reports/rapport-n2-3mo.md + n2-3mo.json ; prochaine : val appariée litt/wiki et autre seed.
9. commit — aucun (pas de git add/commit ; seuls les 2 fichiers créés, untracked).
10. blocage — aucun ; anomalie nommée à investiguer.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `reports/rapport-n2-3mo.md` | 1 | 0 |
| `reports/n2-3mo.json` | 0 | 2 |

### Commandes exécutées (échantillon)

- **T1** List target run files and line counts
- **T1** Print measurement JSON contents
- **T1** Check corpus sizes, reference files, and PPL val logic
- **T1** Inspect subcorpus manifest JSON
- **T1** Locate key sections in referenced reports
- **T1** Summarize subcorpus manifest and list N2 reports
- **T1** Compare sidecars of reference, large, and 3mo runs
- **T1** Read contamination results from manifest
- **T1** Inspect schema shape of similar result JSONs
- **T1** Preview headers of related result sheets
- **T1** Compute epochs, shares, deltas, and check new paths
- **T1** Write strict JSON result file
- **T1** Validate strict JSON, cross-check values, check MD headers

## 4. Mesures et résultats marquants

- **T1** `work/nuit-1218/n2-3mo/:`
- **T1** `-rw-r--r--. 1 stephane stephane      9676 19 déc 02:28 142m_3mo.log`
- **T1** `-rw-r--r--. 1 stephane stephane       154 19 déc 02:29 courbe-3mo.json`
- **T1** `-rw-r--r--. 1 stephane stephane       262 19 déc 02:29 courbe-3mo.log`
- **T1** `-rw-r--r--. 1 stephane stephane      4227 19 déc 02:29 mesure-3mo.json`
- **T1** `-rw-r--r--. 1 stephane stephane      1091 19 déc 02:29 mesure-3mo.log`
- **T1** `1813839 work/nuit-1218/n2-3mo/142m_3mo_8k.drvm`
- **T1** `1813878 work/nuit-1218/n2-3mo/142m_3mo_8k.pt`
- **T1** `21 work/nuit-1218/n2-3mo/142m_3mo_8k.pt.json`
- **T1** `188 work/nuit-1218/n2-3mo/142m_3mo.log`
- **T1** `9 work/nuit-1218/n2-3mo/courbe-3mo.json`
- **T1** `6 work/nuit-1218/n2-3mo/courbe-3mo.log`
- **T1** `139 work/nuit-1218/n2-3mo/mesure-3mo.json`
- **T1** `16 work/nuit-1218/n2-3mo/mesure-3mo.log`
- **T1** `"commande": "tools/porte-n2.sh work/nuit-1218/n2-3mo/142m_3mo_8k.pt --mode mesure --json work/nuit-1218/n2-3mo/mesure-3mo.json",`
- **T1** `"chemin": "work/nuit-1218/n2-3mo/142m_3mo_8k.pt",`
- **T1** `"corpus": "data/corpus_propre_large_3mo/train.txt",`
- **T1** `"drvm": "work/nuit-1218/n2-3mo/142m_3mo_8k.drvm",`
- **T1** `data/corpus_propre_large_3mo/train.txt 3244855`
- **T1** `data/corpus_propre_large_3mo/train.canal 3244855`
- **T1** `reports/rapport-n2-large-diagnostic.md:1:# N2 large — audit du split val/test et sous-corpus apparié 3,24 Mo`
- **T1** `reports/rapport-n2-large-diagnostic.md:3:> **Ligne de roadmap** : N2 · **Date** : 2026-12-19 · **Verdict** : split exactement propre ≥ 96 o mais non « zéro » pour les fragments < 96 o (172 shingles de`
- **T1** `reports/rapport-n2-large-diagnostic.md:8:> **Ce qui pourrait le rendre faux** : le n-gramme d'octets n'est pas le modèle neural (contexte court, pas de sémantique) et ses écarts val/test sont minuscul`
- **T1** `reports/rapport-n2-large-diagnostic.md:10:> **Prochaine action** : lancer la commande GPU pré-enregistrée sur `data/corpus_propre_large_3mo/` (8 000 pas, 142 M q28, graine 1), comparer val/test/courbe`
- **T1** `reports/rapport-n2-large-diagnostic.md:32:  - **Lecture honnête sur test ≤ val** : aucune métrique simple ne montre un test uniformément plus facile ; les écarts sont minuscules et changent de signe s`
- **T1** `reports/rapport-n2-large-diagnostic.md:49:- **Ce que le sous-corpus teste** : à volume et nombre de pas égaux (3,24 Mo, 8 000 pas → ~10,1 époques comme la référence), avec **le mélange de domaines du `
- **T1** `reports/rapport-n2-large-diagnostic.md:67:Critères pré-enregistrés (descriptifs) : comparer val 1024 à référence **2,6835** / test **2,7368** et au large **3,0255** / **3,0011** ; si val(3mo) ≤ large `
- **T1** `reports/rapport-n2-large-diagnostic.md:73:3. **Sous-corpus** : échantillonnage sans remise avec déduplication par domaine et suppression des lignes vides ; les proportions sont en octets, pas en passa`
- **T1** `reports/rapport-n2-large.md:23:| grandeur | référence (`data/corpus_propre`, 3,24 Mo) | large (`data/corpus_propre_large`, 29,06 Mo) | écart |`
- **T1** `reports/rapport-n2-large.md:27:| époques vues (32,77 Mo / train) | ~10,1 | ~1,13 | — |`
- **T1** `reports/rapport-n2-seeds-n5.md:7:> **Ce qui pourrait le rendre faux** : n=5 et une seule recette (init q28, lr 1e-4, archi 142 M, corpus 3,24 Mo) ; entraînements CUDA (noyaux variables, pas de rejeu b`
- **T1** `reports/rapport-n2-seeds-n5.md:43:| recette | seq 512, window 512, lot 8, lr 1e-4, 8 000 pas = 33 Mo vus (~10 époques) |`
- **T1** `reports/rapport-n2-seeds-n5.md:144:- **Un seul corpus** : `data/corpus_propre`, train 3,24 Mo (3 244 858 o) ; 8 000 pas = 33 Mo vus`
- **T1** `reports/rapport-n2-seeds-n5.md:251:  (3,24 Mo ≈ 10 époques).`
- **T1** `TOP KEYS: ['schema', 'preregistrement', 'audit_split', 'sous_corpus_3mo', 'comparaison', 'fichiers_produits']`
- **T1** `sous_corpus_3mo {`
- **T1** `"graine": "n2-large-diagnostic-3mo-v1",`
- **T1** `"chemin": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre_large_3mo/train.txt",`
- **T1** `"chemin": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre_large_3mo/train.canal",`
- **T1** `"commande": "/usr/bin/python3 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/canal_structure.py --entree /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre_large_3mo/train.txt -`
- **T1** `"sortie": "3244855 octets de canal · /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre_large_3mo/train.canal",`
- **T1** `"commande": "/usr/bin/python3 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/verifie_contamination.py --train /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre_large_3mo/train.`
- **T1** `work/nuit-1218/n2-3mo/142m_3mo_8k.pt.json`
- **T1** `corpus data/corpus_propre_large_3mo/train.txt`
- **T1** `"train": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre_large_3mo/train.txt",`
- **T1** `"sous_corpus_3mo": {`
- **T1** `"commande_gpu": "set -u; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1\nexport PYTHONPATH=. CUDA_VISIBLE_DEVICES=0\nD=work/n2-large-diagnostic/run-3mo; mkdir -p \"$D\"\n~/gpu-env/bin/py`
- **T1** `> **Dispositif** : 142 M q28, RoPE 512, 8 000 pas, lr 1e-4, graine 1, init q28, sur `data/corpus_propre_large/train.txt` (29,06 Mo, 297 715 passages, canal, contamination 0 val/test) ; évaluation sur `
- **T1** `> **Mesure** : `tools/porte-n2.sh <pt> --mode mesure --json …` (val deux fois, test, permutation graine 0 ; mètre `work/n2ac/eval_longueurs.py --rope`, 8 lots × 16 fenêtres, canal fourni, L 1 024) ; c`
- **T1** `> **Dispositif** : 142 M q28 (`work/nuit-26-11/q28.pt`, dim 896, expert-hidden 896), RoPE, seq/window 512, lot 8, lr 1e-4, 8 000 pas = 33 Mo vus, corpus `data/corpus_propre` (train 3 244 858 o, val/te`
- **T1** `> **Ce qui pourrait le rendre faux** : n=5 et une seule recette (init q28, lr 1e-4, archi 142 M, corpus 3,24 Mo) ; entraînements CUDA (noyaux variables, pas de rejeu bit-à-bit) ; seed 1 mesurée le 15/`
- **T1** `3mo vus 32768000 epochs 10.0984`
- **T1** `ecrit reports/n2-3mo.json 11416 octets`
- **T1** `1: # N2 142 M sur sous-corpus apparié 3,24 Mo — négatif nommé, encore plus mauvais`
- **T1** `4: > **Mesure** : `bash tools/porte-n2.sh work/nuit-1218/n2-3mo/142m_3mo_8k.pt --mode me`
- **T1** `8: > **Limites** : 3mo ne teste pas « 29 Mo × 10 époques » ; un seul seed/lr ; pas de va`
- **T1** `9: > **Prochaine action** : investiguer l'anomalie 3mo (évaluer le même point sur une va`
- **T1** `10: > **Fichiers** : [`rapport-n2-3mo.md`](rapport-n2-3mo.md) · [`n2-3mo.json`](n2-3mo.js`
- **T1** `?? reports/n2-3mo.json`
- **T1** `?? reports/rapport-n2-3mo.md`

