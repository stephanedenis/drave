# Cache disque des tables (F9-bis) — total à chaud 4,12 s pour 10 460 paragraphes (×22,5 vs 92,8 s séquentiel à froid), tables 3–4 Ko, égalité stricte conservée

> **Ligne de roadmap** : **F9-bis** (fr-RSN, cache disque des tables de réalisation) · **Date** : 2026-12-21
> **Suite** : **F9-ter** ajoute l'invalidation automatique par empreinte de code et l'écriture atomique (voir [`rapport-fr-rsn-rendement-ter.md`](rapport-fr-rsn-rendement-ter.md)).
> **Note F7-ter** : T2 FR active la morphologie française par défaut depuis F7-ter ; les mesures F9/F9-bis restent celles du T2 sans extension (avant F7-ter), voir [`rapport-fr-rsn-lex-fr-ter.md`](rapport-fr-rsn-lex-fr-ter.md).
> **Verdict** : ✅ **le cache disque supprime les 28 s de construction des tables au prix de
> 3,1–4,2 Ko** : les tables T0 (115 entrées FR, 181 EN) sont sérialisées en JSON (`sha256`
> du train + langue + version), relues en **< 1 ms** (arrondi 0,0 s), **strictement
> équivalentes** aux tables reconstruites (`egalite_tables_froide_chaude = {fr: true,
> en: true}`). Avec l'évaluation parallèle F9 à 32 jobs, le **total à chaud** (chargement
> des tables + évaluation) est de **FR 1,86 s + EN 2,26 s = 4,12 s** pour les **10 460
> paragraphes test T0**, contre **FR 42,09 s + EN 50,69 s = 92,78 s** en séquentiel à froid
> et **32,4 s** à 32 jobs à froid — soit **×22,5** vs séquentiel froid et **×7,9** vs
> parallèle froid. Les métriques scientifiques restent **strictement identiques** à la
> référence T2 (`fr: true, en: true`) et entre jobs ; déterminisme 50/50. **Limites** : la
> construction froide reste 12,33 s FR + 15,10 s EN (27,43 s) au premier passage ou après
> changement du train/version ; le cache est local (`work/traduction-rsn/cache/tables/`,
> non versionné), sans verrou ni éviction ; la clé de version `fr-rsn-table-v1` doit être
> incrémentée si le constructeur change ; pas de cache des analyses par paragraphe ni de
> Rust. **JSON** : [`fr-rsn-rendement-bis.json`](fr-rsn-rendement-bis.json) ·
> **Outil** : [`../tools/fr_rsn_parallele.py`](../tools/fr_rsn_parallele.py) ·
> **Tests** : [`../tools/tests/test_fr_rsn_parallele.py`](../tools/tests/test_fr_rsn_parallele.py) (2).

## 1. Dispositif

- Cache : `table-fr-<sha[:16]>.json` / `table-en-<sha[:16]>.json` dans
  `work/traduction-rsn/cache/tables/` ; clé = `sha256("fr-rsn-table-v1|" + langue + "|" +
  texte_train)` ; contenu = `schema`, `langue`, `sha256_train`, `entrees`, `table`
  (`table_serialisable`), JSON strict, écriture atomique non implémentée (fichier petit,
  écrasé).
- Mesure dans **le même run** : construction froide → écriture → relecture (vérification
  d'équivalence après `_normaliser_table`) → évaluation avec la table relue pour jobs=1 et
  jobs=32.
- Commande : `python3 tools/fr_rsn_parallele.py --mesurer --jobs 1,32 --cache-dir
  work/traduction-rsn/cache/tables --json reports/fr-rsn-rendement-bis.json` ; durée totale
  du run (construction froide + jobs 1 et 32, 2 langues) **96,6 s**.

## 2. Résultats

| langue | table froide (s) | écriture cache | lecture cache | entrées | fichier | éval j=1 | éval j=32 | total froid j=32 | **total chaud j=32** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **FR** (4 739 par.) | 12,330 | 0,000 | **0,000** | 115 | 3 064 o | 28,348 | **1,860** (×15,24) | 14,190 | **1,860 s** |
| **EN** (5 721 par.) | 15,096 | 0,000 | **0,000** | 181 | 4 188 o | 35,639 | **2,255** (×15,80) | 17,351 | **2,255 s** |
| **total** | **27,426** | ~0 | ~0 | — | **7 252 o** | 63,987 | **4,115** | **32,4 s** (F9) | **4,115 s** |

**Comparaisons** : séquentiel froid F9 : 92,78 s ; parallèle 32 jobs froid F9 : 32,4 s ;
**parallèle 32 jobs + cache : 4,12 s** → **×22,5** vs séquentiel froid, **×7,9** vs
parallèle froid. `cpu/wall` évaluation : FR 26,33, EN 27,10 (même parallélisme qu'en F9).

## 3. Contrôles

| contrôle | résultat |
|---|---|
| tables froides == tables rechargées | **FR : oui ; EN : oui** |
| métriques scientifiques == référence T2 | **FR : oui ; EN : oui** |
| égalité stricte entre jobs (1 vs 32) | oui |
| déterminisme de l'analyse | FR 50/50, EN 50/50 |
| taille du cache | 3 064 o FR + 4 188 o EN = 7 252 o |
| test unitaire cache | `test_cache_table_equivalente` (équivalence, fichier, entrées) |

## 4. Ce qui pourrait rendre ce résultat faux

1. **Premier passage** : la construction froide (27,4 s) reste payée au premier run ou
   quand le train/la version change ; le cache n'accélère que les passages suivants.
2. **Clé de version manuelle** : `fr-rsn-table-v1` doit être changée à chaque modification
   du constructeur de table, sinon un cache périmé pourrait être relu ; aucune
   invalidation automatique par hash de code.
3. **Cache local non versionné** : `work/traduction-rsn/cache/tables/` est hors dépôt et
   sans verrou ; deux processus écrivant le même fichier pourraient se concurrencer (non
   testé ; la lecture d'un fichier partiel n'est pas protégée).
4. **Métriques mesurées sur machine partagée** : temps ponctuels ; l'égalité stricte des
   métriques est le contrôle solide, pas les durées.
5. **Pas de cache d'analyses** : les 10 460 paragraphes sont réanalysés à chaque run ; un
   cache par `(sha256(texte), options)` reste à faire (F9-ter).
6. **Pas de port Rust** : le Python reste le goulot de l'évaluation (×15,8 max à 32 jobs) ;
   la parité Python/Rust de T2 reste ouverte.

## 5. Décision et prochaine action

**F9-bis est mesuré, écrit et rejouable** : cache disque des tables + parallélisme F9
donnent **4,12 s** pour les 10 460 paragraphes test T0 à chaud (×22,5 vs séquentiel froid),
avec égalité stricte des tables et des métriques. **Prochaine action F9-ter** : cache des
analyses par `(sha256(texte), options)`, invalidation par hash de code, puis port Rust
ciblé ; **F7-ter** filtre/hash morphologie FR ; **T2b** `de`/`es` + parité Rust.

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-rendement-bis.json`](fr-rsn-rendement-bis.json) | résultat strict : cache, tables, jobs 1/32, égalités |
| [`../tools/fr_rsn_parallele.py`](../tools/fr_rsn_parallele.py) | `table_avec_cache`, option `--cache-dir` |
| [`../tools/tests/test_fr_rsn_parallele.py`](../tools/tests/test_fr_rsn_parallele.py) | 2 tests (égalité jobs 1 vs 2, cache) |
| [`rapport-fr-rsn-rendement.md`](rapport-fr-rsn-rendement.md) | fiche F9 (sans cache) |

```bash
python3 tools/fr_rsn_parallele.py --mesurer --jobs 1,32 \
  --cache-dir work/traduction-rsn/cache/tables --json reports/fr-rsn-rendement-bis.json
python3 tools/tests/test_fr_rsn_parallele.py -v
```

## 7. Verdict

- **Cache des tables** : 3,1–4,2 Ko, lecture < 1 ms, tables **strictement équivalentes** ;
  construction froide 27,4 s.
- **Total à chaud 32 jobs** : **4,12 s** pour 10 460 paragraphes (FR 1,86 s, EN 2,26 s) —
  **×22,5** vs séquentiel froid 92,8 s, **×7,9** vs parallèle froid 32,4 s.
- **Contrôles** : égalité stricte métriques T2 et entre jobs, déterminisme 50/50, 2 tests.
- **Reste** : F9-ter cache d'analyses / invalidation par hash / Rust ; F7-ter morphologie
  FR ; T2b `de`/`es` + parité Rust.
