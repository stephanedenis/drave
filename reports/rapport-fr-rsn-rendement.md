# Rendement T2 parallèle (F9) — évaluation ×11,64–15,45 sur 40 threads, métriques strictement identiques ; construction des tables = 12,8–15,3 s restants

> **Ligne de roadmap** : **F9** (fr-RSN, rendement CPU : parallélisme des processus) · **Date** : 2026-12-21
> **Note F7-ter** : T2 FR active la morphologie française par défaut depuis F7-ter ; les mesures F9/F9-bis restent celles du T2 sans extension (avant F7-ter), voir [`rapport-fr-rsn-lex-fr-ter.md`](rapport-fr-rsn-lex-fr-ter.md).
> **Verdict** : ✅ **l'évaluation T2 est embarrassamment parallèle et le gain est mesuré** :
> sur la machine (Intel Xeon E5-2687W v3, **40 threads**, 2 nœuds NUMA, **125,8 Go** de RAM,
> Python 3.13.18), le banc T2 séquentiel évalue **4 739 paragraphes FR** en **29,33 s** et
> **5 721 paragraphes EN** en **35,42 s** sur **1 thread** (`cpu/wall = 1,00`). Avec un pool
> de processus `fork` (tables et lexiques hérités en copy-on-write) :
> **FR : 4,04 s à 8 jobs (×7,25), 2,52 s à 16 jobs (×11,64, efficacité 0,728), 1,90 s à
> 32 jobs (×15,40, efficacité 0,481, `cpu/wall = 26,5`)** ;
> **EN : 5,11 s (×6,93), 2,94 s (×12,06), 2,29 s (×15,45, `cpu/wall = 27,0`)**.
> **Égalité stricte** : toutes les métriques scientifiques (couverture, chrF, hash, lignes,
> exactitude, table, etc., hors temps) sont **identiques au bit près** entre jobs 1/8/16/32
> et à la référence T2 (`reports/fr-rsn-t2.json`) : `egalite_strict_entre_jobs = true`,
> `egalite_strict_reference_t2 = {fr: true, en: true}` ; déterminisme 50/50 FR et EN.
> **Ce qui reste** : la **construction des tables** (12,76 s FR + 15,27 s EN = 28,03 s) n'est
> pas parallélisée ; le total à froid passe de **92,8 s** (tout séquentiel) à **32,4 s** à
> 32 jobs (×2,86) — la table pèse alors ~85 % du temps. **Limites** : pool `fork` Linux
> seulement, mémoire par processus non mesurée, machine partagée (temps ponctuels),
> aucune modification du modèle (garantie par le test d'égalité stricte), **pas de cache
> disque des tables** ni de port Rust dans ce cycle. **JSON** :
> [`fr-rsn-rendement.json`](fr-rsn-rendement.json) ·
> **Outil** : [`../tools/fr_rsn_parallele.py`](../tools/fr_rsn_parallele.py) ·
> **Tests** : [`../tools/tests/test_fr_rsn_parallele.py`](../tools/tests/test_fr_rsn_parallele.py) (1).

## 1. Dispositif

- **Outil** : `tools/fr_rsn_parallele.py` ; pool `multiprocessing` contexte `fork`, blocs de
  64 paragraphes, `initializer` pose `(langue, table)` dans chaque processus ; les tables
  et lexiques (V14, Panini, morphologie) sont hérités en **copy-on-write** — aucune
  sérialisation de table.
- **Agrégation déterministe** : chaque worker renvoie les métriques par paragraphe avec son
  index ; le processus principal trie par index et agrège **dans l'ordre exact du
  séquentiel**, d'où l'égalité stricte (hors durées) avec `evaluer_langue`.
- **Mesures** : FR = 4 739 paragraphes test T0, tables apprises sur le train T0 ; EN =
  5 721 paragraphes ; `wall` par `perf_counter`, CPU parent + enfants par `getrusage` ;
  `speedup = wall(jobs=1) / wall(jobs)`, `efficacité = speedup / jobs`.
- **Commande** : `python3 tools/fr_rsn_parallele.py --mesurer --jobs 1,8,16,32 --json reports/fr-rsn-rendement.json` ;
  durée totale du banc (4 jobs × 2 langues, tables incluses) **112,6 s**.

## 2. Résultats mesurés

| langue | phase | jobs=1 | jobs=8 | jobs=16 | jobs=32 |
|---|---|---:|---:|---:|---:|
| **FR** (4 739 par.) | évaluation (s) | 29,33 | **4,04** | **2,52** | **1,90** |
| | speedup | 1,00 | **7,25** | **11,64** | **15,40** |
| | efficacité | 1,000 | 0,906 | 0,728 | 0,481 |
| | cpu/wall | 1,00 | 7,58 | 13,91 | **26,54** |
| **EN** (5 721 par.) | évaluation (s) | 35,42 | **5,11** | **2,94** | **2,29** |
| | speedup | 1,00 | **6,93** | **12,06** | **15,45** |
| | efficacité | 1,000 | 0,866 | 0,754 | 0,483 |
| | cpu/wall | 1,00 | 7,36 | 14,19 | **27,03** |
| | table (s, séquentiel) | FR **12,76** | EN **15,27** | | |
| | **total à froid** (table + éval) | **FR 42,09 · EN 50,69** | FR 16,81 / EN 20,38 | FR 15,28 / EN 18,20 | **FR 14,67 / EN 17,56** |

**Lecture** : l'évaluation passe de 64,75 s (FR+EN sur 1 thread) à **4,20 s** à 32 jobs, soit
un facteur **15,4** ; l'efficacité décroît de 0,91 (8 jobs) à 0,48 (32 jobs) — contention
mémoire/NUMA et agrégation dans le processus principal, alors que `cpu/wall` atteint 26–27.
À 16 jobs, l'efficacité reste 0,73–0,75 pour un gain déjà ×11,6–12,1 : c'est le meilleur
compromis mesuré. **Construction des tables** : 28,03 s non parallélisés, soit **85 % du
total à froid à 32 jobs** (32,4 s contre 92,8 s tout séquentiel, ×2,86).

## 3. Contrôles

| contrôle | résultat |
|---|---|
| égalité stricte entre jobs | **oui** (jobs 1/8/16/32, FR et EN) |
| égalité stricte avec la référence T2 | **FR : oui ; EN : oui** |
| déterminisme de l'analyse (50 par.) | FR 50/50 ; EN 50/50 |
| modification du modèle | **aucune** (seul le banc est parallélisé) |
| portabilité | `fork` Linux ; pas testé Windows/macOS |
| mémoire | non mesurée (125,8 Go disponibles) ; copy-on-write non quantifié |

## 4. Ce qui pourrait rendre ce résultat faux

1. **Machine partagée** : d'autres sessions tournent ; les temps muraux, le speedup et
   `cpu/wall` sont des mesures ponctuelles (le `cpu/wall` de 26–27 à 32 jobs confirme
   l'usage multi-cœur, mais la variance n'a pas été estimée sur plusieurs répétitions).
2. **Phase table dominante** : 28 s non parallélisés ; le gain total à froid n'est que
   ×2,86 (92,8 → 32,4 s). Sans cache disque/parallélisation des tables, le speedup
   d'évaluation (×15) ne se traduit pas en ×15 global.
3. **Pas de cache** : chaque exécution reconstruit les tables et réanalyse tous les
   paragraphes ; un cache par empreinte de texte/options et un cache de tables sont les
   prochains leviers (F9-bis).
4. **Pas de port Rust** : le Python reste le goulot ; la parité Python/Rust de T2 reste
   ouverte.
5. **Blocs de 64** : la granularité et la charge par paragraphe sont hétérogènes (longs
   paragraphes) ; un découpage dynamique (`chunksize`/file) pourrait améliorer l'efficacité
   à 32 jobs.
6. **Mémoire par processus non mesurée** : les tables sont partagées par copy-on-write,
   mais les structures Python allouées par worker ne sont pas suivies ; sur 125 Go de RAM
   ce n'est pas un risque à 32 jobs, ce le serait sur une machine plus petite.

## 5. Décision et prochaine action

**F9 est mesuré, écrit et rejouable** : l'évaluation T2 est parallélisée par processus avec
égalité stricte des métriques ; ×11,6–15,5 sur l'évaluation, ×2,86 sur le total à froid à
32 jobs. **Prochaine action F9-bis** : cache disque des tables par `(langue, sha256(train),
options)` et/ou parallélisation de la construction des tables (objectif : diviser les 28 s
restants) ; puis **F9-ter** : évaluer un port Rust ciblé (parité T2) et un cache
`(sha256(texte), options)` pour les analyses répétées ; **T2b** `de`/`es` + parité Rust.

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-rendement.json`](fr-rsn-rendement.json) | résultat strict : machine, runs 1/8/16/32, égalités, limites |
| [`../tools/fr_rsn_parallele.py`](../tools/fr_rsn_parallele.py) | banc T2 parallèle (pool fork, agrégation ordonnée) |
| [`../tools/tests/test_fr_rsn_parallele.py`](../tools/tests/test_fr_rsn_parallele.py) | 1 test (égalité stricte jobs 1 vs 2) |
| [`../tools/traduction_rsn_t2_fr_rsn.py`](../tools/traduction_rsn_t2_fr_rsn.py) | banc T2 séquentiel de référence |
| [`rapport-traduction-rsn-t2-fr-rsn.md`](rapport-traduction-rsn-t2-fr-rsn.md) | fiche T2 (métriques de référence) |

```bash
python3 tools/fr_rsn_parallele.py --mesurer --jobs 1,8,16,32 --json reports/fr-rsn-rendement.json
python3 tools/tests/test_fr_rsn_parallele.py -v
```

## 7. Verdict

- **Évaluation T2 parallèle** : FR 29,33 → **1,90 s** (×15,40 à 32 jobs ; ×11,64 à 16) ;
  EN 35,42 → **2,29 s** (×15,45 ; ×12,06 à 16) ; `cpu/wall` 26,5–27,0 ; efficacité 0,73–0,75
  à 16, 0,48 à 32.
- **Égalité stricte** des métriques avec la référence T2 et entre jobs ; modèle inchangé.
- **Reste** : tables 28,03 s séquentielles (85 % du total à froid à 32 jobs), aucun cache
  disque, pas de Rust ; total à froid **92,8 → 32,4 s** (×2,86).
- **Reste** : F9-bis cache/parallélisation des tables ; F9-ter cache d'analyses / Rust ;
  T2b `de`/`es` + parité Rust.
