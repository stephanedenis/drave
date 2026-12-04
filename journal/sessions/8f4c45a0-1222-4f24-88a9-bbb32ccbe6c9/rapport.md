# Session 8f4c45a0 — Tu travailles dans /home/stephane/Data13

> **Journaux :** [le jour](../../2026-12-03/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `8f4c45a0-1222-4f24-88a9-bbb32ccbe6c9` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-03 22:36 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 79 |
| Appels d'outils | 83 |
| Fichiers touchés | 2 |
| Commandes | 59 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu travailles dans /home/stephane/Data13TB/stephane/GitHub/Qtrinet (dépôt Drave, tout en français). Date : 2026-12-03. Règles absolues : ne commite pas ; ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/ ; n'écris que les fichiers listés ci-dessous ; ne modifie pas tools/dhatu_v14.py ni tools/memoire_travail.py. Utilise python3 (numpy 2.5.3 disponible). Pas  … [5074 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu travailles dans /home/stephane/Data13TB/stephane/GitHub/Qtrinet (dépôt Drave, tout en français). Date : 2026-12-03. R … [5354 caractères tronqués]

*83 appels d'outils.* Actions notables :

- bash — List reports, data and relevant tools
- read
- bash — Inspect V14 lexique artifact and verify checksum
- bash — Inspect UDHR French articles and corpus excerpts
- bash — Find existing French stopword lists
- bash — Inspect artifact words, accents, argmax distribution
- bash — Read existing stopword definitions
- bash — Check artifact lookup coverage on French corpus
- bash — Read consolidated lexicon report
- bash — Inspect French dhatu lists and UDHR French records
- bash — Compare tokenizers and coverage on two corpora
- bash — Prototype observed rates on three French texts
- bash — Prototype three nulls, constant atom and margins
- bash — Full prototype with per-text p, variants, types
- … et 63 autres

**Synthèse produite :**

1. **Fait** : le pont dhātu × V14 est mesuré en français sur **319 observables, 149 succès, taux 0,4671** contre un nul de table de **0,1557**, **p 0,0012** — pont positif, avec une réserve d'ampleur (0,3539 après réparation des clés sales, p 0,0175).
2. **Fichiers** : `tools/dhatu_v14_fr.py` ; `reports/pont-dhatu-v14-fr.json` (sha256 `665be38d…`) ; `reports/rapport-pont-dhatu-v14-fr.md` (98 lignes).
3. **Mesure** : `python3 tools/dhatu_v14_fr.py --json reports/pont-dhatu-v14-fr.json` → UDHR 25 obs, 0,4000 (p 0,0838) ; *corpus_fr* 158 obs, 0,4684 (p 0,0026) ; littérature 136 obs, 0,4779 (p 0,0037) ; réunis 319 obs, 0,4671 (p 0,0012) ; artefact sha256 `aaa505f7…` ; deux exécutions byte-identiques.
4. **Contrôles négatifs** : table permutée 0,1557 (p 0,0012) ; atomes mélangés 0,1860 (p 0,0001) ; listes mélangées au niveau des types 0,1596 (p 0,0001) ; variante listes échangées 0,1647 (p 0,0022) ; constante ∃→LOCATE 0,2288 (= marge LOCATE), sous le taux.
5. **Ce qui pourrait le rendre faux** : artefact = projection apprise (corr 0,340), pas un lexique ; 17,4 % de clés sales → 0,3539 (p 0,0175) ; listes FR petites (128 mots, 35 absents) ; cible V14 française = prédiction ; p de jetons, pas de mots indépendants.
6. **Limites** : 3 textes (2 registres + juridique), couverture 3,9 %, sac de mots, pas d'OCR/parlé, une seule table/liste, pas de réplication indépendante.
7. **Prochaine action** : reconstruire l'artefact avec des clés propres et rejouer (~0,35 attendu) ; puis pré-enregistrement par un tiers et élargissement des listes FR.
8. **Diff d'état** (ligne pour en-cours) : `- **N6.7** — pont dhātu × V14 mesuré en français : 319 observables, 0,4671 contre 0,1557 (p 0,0012) ; réserve clés sales 0,3539 (p 0,0175) ; fiche reports/rapport-pont-dhatu-v14-fr.md, outil tools/dhatu_v14_fr.py.`
9. **Commit** : aucun.
10. **Blocage** : aucun. (Note : `docs/pilotage/roadmap.md` et `en-cours.md` ont changé pendant la session — pas par moi ; je n'y ai pas touché.)

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py` | 1 | 8 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md` | 4 | 3 |

### Commandes exécutées (échantillon)

- **T1** List reports, data and relevant tools
- **T1** Inspect V14 lexique artifact and verify checksum
- **T1** Inspect UDHR French articles and corpus excerpts
- **T1** Find existing French stopword lists
- **T1** Inspect artifact words, accents, argmax distribution
- **T1** Read existing stopword definitions
- **T1** Check artifact lookup coverage on French corpus
- **T1** Read consolidated lexicon report
- **T1** Inspect French dhatu lists and UDHR French records
- **T1** Compare tokenizers and coverage on two corpora
- **T1** Prototype observed rates on three French texts
- **T1** Prototype three nulls, constant atom and margins
- **T1** Full prototype with per-text p, variants, types
- **T1** Full prototype corrected
- **T1** Sensitivity to English cognates and multi-dhatu words
- **T1** Compare all-token vs content-word observable populations
- **T1** Check stopwords and list words in artifact
- **T1** Inspect rsn_atomes imports and overhead
- **T1** Measure import time and git state
- **T1** Recompute table null with correct atom indexing
- **T1** Inspect ATOMES structure
- **T1** Recompute corrected table null
- **T1** Count dirty-only artifact forms
- **T1** Sensitivity with normalized merged artifact keys
- **T1** Sensitivity normalized keys (fixed)
- **T1** List recovered words and their failure pattern
- **T1** Normalized-keys variant restricted to content words
- **T1** Cleaned-keys variant p-values and source keys
- **T1** Locate lines to clean
- **T1** Compile and run autotest
- **T1** Run full measurement and write JSON
- **T1** Inspect JSON key fields
- **T1** Second full run and byte comparison
- **T1** Print exact values for the report
- **T1** Check report length and stopword consistency
- **T1** Check report length after tightening
- **T1** Check lines and longest lines
- **T1** List lines over 200 chars
- **T1** Check final report length and long lines
- **T1** Check documentation linter line-length rules
- … et 19 autres

## 4. Mesures et résultats marquants

- **T1** `> et refusable (22 999 mots, **0,86 Mo**, float16, sha256, Ȳ), un **jeu de données caché** (30 000`
- **T1** `> mesuré (Verne : corr. **0,220** contre **0,067** pour la constante, couverture **68 %**), et un`
- **T1** `| taille | **856 713 o** (contre 6,0 Mo en JSON) |`
- **T1** `(`cibles.npy`, 30 000 × 14), les **mots** français (`docs.json`), et `meta.json` avec les **sha256**`
- **T1** `> graine 20261203) ; atomes mélangés 0,1860 (p 0,0001), listes mélangées 0,1855 (p 0,0001). ⚠️ **Réserve** : 17,4 % des clés de l'artefact sont sales ; réparées, le`
- **T1** `**Lecture.** Réunis, le taux fait **3,0×** le nul des tables ; la couverture est le facteur limitant (**3,9 %** des mots de contenu). Deux textes sur trois sont`
- **T1** `4:> graine 20261203) ; atomes mélangés 0,1860 (p 0,0001), listes mélangées 0,1596 (p 0,0001). ⚠️ **Réserve** : 17,4 % des clés de l'artefact sont sales ; réparées, le`

## 5. Erreurs rencontrées

3 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 74, in <module>   File "<stdin>", line 74, in <genexpr> ValueError: not enough values to unpack (expected 3, got 2)  real	0m0,942s us
- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 32, in <module> KeyError: '∼' [exit code: 1]
- **T1** : formes normalisees 22842 [stderr] Traceback (most recent call last):   File "<stdin>", line 33, in <module>   File "<stdin>", line 33, in <genexpr> ValueError: not enough values to unpack (expected 3,

