# Invalidation automatique du cache des tables (F9-ter) — clé version+langue+sha256(code)+sha256(train), écriture atomique ; total à chaud 4,11 s pour 10 460 paragraphes (×22,3 vs séquentiel froid)

> **Ligne de roadmap** : **F9-ter** (fr-RSN, fiabilité du cache et rendement) · **Date** : 2026-12-21
> **Verdict** : ✅ **le cache des tables devient sûr au changement de code** : la clé
> `fr-rsn-table-v2` inclut désormais **l'empreinte SHA-256 des sources** qui déterminent la
> table (`fr_rsn.py`, `fr_rsn_lex_en.py`, `fr_rsn_lex_fr.py`,
> `traduction_rsn_t2_fr_rsn.py`) en plus de la langue et du texte d'entraînement ; toute
> modification de code invalide donc automatiquement les anciens fichiers, et l'écriture se
> fait en **temporaire + `os.replace`** (pas de fichier partiel visible). Sur le T2
> **courant (F7-ter : morphologie FR par défaut)**, 4 739 paragraphes FR et 5 721 EN :
> tables **120 / 181 entrées** (3 293 o / 4 269 o), construction froide 12,882 s +
> 14,510 s = **27,392 s**, écriture ~0 s, lecture < 1 ms, tables rechargées **strictement
> équivalentes** (`fr: true, en: true`), métriques **strictement identiques** à la référence
> T2 (`fr: true, en: true`) et entre jobs 1/32, déterminisme 50/50 ; évaluation à chaud
> **FR 29,617 s (j1) → 1,901 s (j32, ×15,58, cpu/wall 26,13)** et **EN 34,566 s → 2,211 s
> (×15,63, cpu/wall 27,13)** ; **total à chaud 4,112 s** pour 10 460 paragraphes, contre
> **91,575 s** séquentiel froid (**×22,3**) et **31,504 s** parallèle froid 32 jobs (**×7,66**).
> **Contrôles** : `sha256_code` = `9b1d8aa1…`, version 2, écriture atomique, 2 tests
> parallèle/cache (dont vérification de l'empreinte de code), 32 tests au total. **Limites** :
> l'empreinte couvre les 4 sources de table mais pas les dépendances transitives
> (`rsn_codec`, lexiques externes) ; cache local non versionné, sans verrou (l'écriture
> atomique évite les fichiers partiels mais pas une course de deux écrivains) ; premier
> passage paie 27,4 s ; F9/F9-bis restent mesurés avant F7-ter (notes de suite).
> **JSON** : [`fr-rsn-rendement-ter.json`](fr-rsn-rendement-ter.json) ·
> **Outil** : [`../tools/fr_rsn_parallele.py`](../tools/fr_rsn_parallele.py) ·
> **Tests** : [`../tools/tests/test_fr_rsn_parallele.py`](../tools/tests/test_fr_rsn_parallele.py) (2).

## 1. Ce qui change par rapport à F9-bis

| élément | F9-bis | **F9-ter** |
|---|---|---|
| clé de cache | `fr-rsn-table-v1\|langue\|sha256(train)` | **`fr-rsn-table-v2\|langue\|sha256(code)\|sha256(train)`** |
| invalidation au changement de code | **manuelle** (changer `v1`) | **automatique** (`sha256_code` des 4 sources) |
| écriture du cache | `write_text` direct | **temporaire + `os.replace`** |
| vérification à la lecture | absence | **`sha256_code` contrôlé avant chargement** |
| T2 de référence | avant F7-ter (table FR 115) | **courant F7-ter (table FR 120)** |
| fichiers cache | 3 064 o FR / 4 188 o EN | 3 293 o FR / 4 269 o EN |

## 2. Résultats mesurés (T2 courant F7-ter)

| langue | table froide (s) | entrées | fichier | éval j=1 | éval j=32 | speedup | cpu/wall | total froid j32 | **total chaud j32** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **FR** (4 739 par.) | 12,882 | 120 | 3 293 o | 29,617 | **1,901** | ×15,58 | 26,13 | 14,783 | **1,901 s** |
| **EN** (5 721 par.) | 14,510 | 181 | 4 269 o | 34,566 | **2,211** | ×15,63 | 27,13 | 16,721 | **2,211 s** |
| **total** | **27,392** | — | 7 562 o | 64,183 | **4,112** | — | — | 31,504 | **4,112 s** |

**Comparaisons** : séquentiel froid 91,575 s → **4,112 s** à chaud 32 jobs = **×22,3** ;
parallèle froid 31,504 s → **4,112 s** = **×7,66** ; le gain F9-ter par rapport à F9-bis
est la **fiabilité** (invalidation automatique, écriture atomique) plus qu'un gain de
temps (les mesures restent dans la variabilité de la machine partagée).

## 3. Contrôles

| contrôle | résultat |
|---|---|
| empreinte de code | `9b1d8aa140543511390b782b2c21be1621a7b329a608af57038264c5a414a447` |
| tables froides == tables rechargées | **FR : oui ; EN : oui** |
| métriques == référence T2 (F7-ter) | **FR : oui ; EN : oui** |
| égalité stricte entre jobs 1 et 32 | oui |
| déterminisme 50/50 | oui |
| test cache | `test_cache_table_invalidation_code` (empreinte, version 2, fichier, équivalence) |
| écriture atomique | temporaire + `os.replace`, fichier final toujours complet |

## 4. Ce qui pourrait rendre ce résultat faux

1. **Portée de l'empreinte** : elle couvre les 4 sources de table mais pas les dépendances
   transitives (`rsn_codec`, lexiques externes Panini/V14) ; un changement de format RSN ou
   de lexique externe devrait être documenté/invalidé manuellement (les tables ne dépendent
   que des atomes/POS et des formes, mais le risque est nommé).
2. **Course d'écrivains** : l'écriture atomique évite un fichier partiel, mais deux
   processus écrivant le même fichier peuvent produire le même contenu (déterministe) ;
   aucun verrou n'est posé.
3. **Cache local** : `work/traduction-rsn/cache/tables/` n'est pas versionné ; la clé
   contient l'empreinte de code et le train, donc un clone sans cache repaie 27,4 s au
   premier passage.
4. **Times partagés** : machine partagée, temps muraux ponctuels ; seule l'égalité stricte
   des métriques et des tables est un contrôle solide.
5. **F9/F9-bis historiques** : mesurés sur le T2 d'avant F7-ter (table FR 115) ; F9-ter
   utilise le T2 courant (F7-ter, table FR 120) ; les notes de suite le précisent.
6. **Pas de cache d'analyses ni de port Rust** : les 10 460 paragraphes sont réanalysés à
   chaque run ; le Python reste le goulot (×15,6 à 32 jobs) et la parité Rust de T2 reste
   ouverte.

## 5. Décision et prochaine action

**F9-ter est mesuré, écrit et rejouable** : le cache des tables est invalidé
automatiquement par empreinte de code et écrit atomiquement ; le total à chaud reste
**4,11 s** pour 10 460 paragraphes (×22,3 vs séquentiel froid), avec égalité stricte T2.
**Prochaine action F9-quater** : cache des analyses par `(sha256(texte), options)` et port
Rust ciblé ; **F7-quater** : faux positifs morphologie FR ; **T2b** `de`/`es` + parité Rust.

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-rendement-ter.json`](fr-rsn-rendement-ter.json) | résultat strict F9-ter : cache, empreinte, jobs 1/32, égalités |
| [`../tools/fr_rsn_parallele.py`](../tools/fr_rsn_parallele.py) | `_empreinte_code_tables`, clé v2, écriture atomique |
| [`../tools/tests/test_fr_rsn_parallele.py`](../tools/tests/test_fr_rsn_parallele.py) | 2 tests (égalité jobs, cache + empreinte de code) |
| [`rapport-fr-rsn-rendement-bis.md`](rapport-fr-rsn-rendement-bis.md) · [`rapport-fr-rsn-rendement.md`](rapport-fr-rsn-rendement.md) | fiches F9-bis et F9 |

```bash
python3 tools/fr_rsn_parallele.py --mesurer --jobs 1,32 \
  --cache-dir work/traduction-rsn/cache/tables --json reports/fr-rsn-rendement-ter.json
python3 tools/tests/test_fr_rsn_parallele.py -v
```

## 7. Verdict

- **Cache sûr** : clé version+langue+**sha256(code)**+sha256(train), écriture atomique,
  `sha256_code` contrôlé ; tables strictement équivalentes, métriques strictement
  identiques à T2 F7-ter.
- **Rendement** : éval FR ×15,58 (1,901 s à 32 jobs), EN ×15,63 (2,211 s) ; **total à
  chaud 4,112 s** pour 10 460 paragraphes (×22,3 vs 91,575 s froid, ×7,66 vs 31,504 s
  parallèle froid) ; tables froides 27,392 s.
- **Tests** : 2 tests parallèle/cache, 32 tests au total, porte-fr-rsn verte.
- **Reste** : F9-quater cache d'analyses/Rust ; F7-quater faux positifs ; T2b `de`/`es` +
  Rust.
