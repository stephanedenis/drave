# Session c7f37175 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `c7f37175-3875-4864-9682-996603ae8985` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 23:34 |
| Durée | 0.0 h |
| Tours | 1 |
| Messages | 13 |
| Appels d'outils | 12 |
| Fichiers touchés | 1 |
| Commandes | 5 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis les JSON par script python ciblé. CPU uniquement.  OBJECTIF : écrire la fiche de résultat du run **N2 142 M sur corpus propre élargi** à partir de `work/nuit-1218/n2-large/{mesure-large.json,courbe-large.json,1 … [2312 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2592 caractères tronqués]

*12 appels d'outils.* Actions notables :

- bash — List source files and line counts
- read
- bash — Inspect JSON result files with Python
- bash — Read JSON limits and training log excerpts
- bash — Check target files do not already exist
- write `reports/rapport-n2-large.md`
- bash — Generate and validate strict N2 JSON
- send_message

**Synthèse produite :**

⏵ Rapport final N2 large

1. fait — val 1 024 **3,0255**, test **3,0011** ; vs référence 2,6835 / 2,7368 : **+0,3420** / +0,2643 ; verdict **négatif nommé** (seuils non appliqués, mode mesure).
2. fichiers — créés : `reports/rapport-n2-large.md`, `reports/n2-large.json` (JSON strict, 5 200 o, schéma `n2-large/v1`).
3. mesure — `tools/porte-n2.sh work/nuit-1218/n2-large/142m_large_8k.pt --mode mesure --json work/nuit-1218/n2-large/mesure-large.json` ; courbe `eval_longueurs.py --rope` → L128 3,3908, L256 3,1792, L512 3,0976, L1024 3,0255.
4. contrôle négatif — permutation 257,6271 (> 100) sensible, déterminisme identique (3,0255 = 3,0255), contamination 0/2 814 val/test ; échoue : **test ≤ val** (alerte split à vérifier).
5. ce qui pourrait le rendre faux — split anormal test < val ; confusion volume / époques (~1,13 vs ~10,1) et volume / domaines (52,8 % litt., 36,1 % wiki, 11,2 % dépôt) ; un seul seed ; contamination exacte seulement.
6. limites — corpus_litt_propre non revérifié, un seed, un lr, PPL ≠ lecture, mètre CUDA-only, pas de preuve volume vs pas, autres probes OOD non testées.
7. prochaine action — vérifier le split val/test, tester le volume à époques égales ou sur sous-échantillon apparié, évaluer sur `corpus_litt_propre/val.txt`, répliquer avec un 2e seed.
8. diff d'état — « N2 large 142 M (29,06 Mo, 8 000 pas) : val 3,0255, test 3,0011 vs 2,6835/2,7368 → négatif nommé (+0,3420) ; alerte test ≤ val ; 1,13 époque et domaines mêlés confondus ; prochaine : époques égales + split. »
9. commit — aucun (aucun `git add`, fichiers laissés non suivis).
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `reports/rapport-n2-large.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List source files and line counts
- **T1** Inspect JSON result files with Python
- **T1** Read JSON limits and training log excerpts
- **T1** Check target files do not already exist
- **T1** Generate and validate strict N2 JSON

