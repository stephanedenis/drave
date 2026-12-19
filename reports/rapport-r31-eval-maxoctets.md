# R31 — étape 0 : `max_octets=112` corrige le format de `resumer`, pas l'exact ni les contrôles

**Ligne R31** · **Verdict** : ❌ **négatif sur l'exact et les contrôles** — à 112 octets, `resumer` passe de sorties tronquées à **6/6 format** (102–106 o) mais reste **0/6 exact** ; test **8/24** aux deux graines, contrôles inconnu **62/72** (g1) et **70/72** (g2), codes cibles **3** et **1** inchangés. La relance doit porter sur les exemples `repondre→inconnu`/checkpoints, pas sur le plafond.
- **Chiffre** : g1 test **8/24** (format 20/24 vs 14/24 à 96) ; g2 **8/24** (format 18/24 vs 12/24) ; contrôles **62/72** (codes émis 10, code cible 3) et **70/72** (2, code cible 1) inchangés ; `resumer` 0/6 exact, citation 3/6, format **6/6** aux deux graines.
- **Mesure** : `tools/r31_sft.py --eval-seulement --init <checkpoint> --val work/r31-jeux-courts/val.jsonl --test work/r31-jeux-courts/test.jsonl --controles work/r31-jeux-courts/controles_negatifs.jsonl --max-octets 112 --maxlen 1024 --device cuda` ; durées 511,0 s (g1) et 372,7 s (g2) ; JSON strict [`r31-eval-maxoctets.json`](r31-eval-maxoctets.json).
- **Dispositif** : checkpoints SFT courts existants `work/r31-sft/q28-r31-court.pt` (g1) et `q28-r31-court-seed2.pt` (g2), aucun entraînement, mêmes 96/24/72 exemples ; pré-enregistrement `work/r31-diagnostic/prereg-etape0-maxoctets.md` (SHA `23aad662…`).
- **Contrôle négatif** : une première invocation sans `--val/--test/--controles` a évalué par défaut `work/r31-jeux-difficiles` (0/24, 35/72 inconnu) — **écartée et conservée** (`eval-invalide-difficiles-g1-112.json`, note `note-eval-invalide.md`), pas un résultat court ; les compteurs 96 publiés sont reproduits en référence ; codes cibles non émis depuis le gist (0/12).
- **Ce qui pourrait le rendre faux** : `128` non exécuté ; un seul checkpoint par graine ; jeu synthétique/greedy ; pas de réentraînement ni de logits ; la sortie formatée peut être sémantiquement fausse (c'est le cas : mauvais code/maison/section).
- **Limites** : éval-only, 2 graines, 1 checkpoint, jeu court synthétique ; la cause du refus conditionné à l'instruction (`repondre→inconnu` 0/24 en train) reste entière ; le diagnostic complet est dans [`rapport-r31-diagnostic-sft.md`](rapport-r31-diagnostic-sft.md).
- **Prochaine action** : variante gelée ajoutant `repondre→inconnu` (gist présent, entité absente, équilibré présent/absent), checkpoints intermédiaires sélectionnés sur val+contrôles seulement, critères primaires inchangés (test ≥ 7/24, contrôles 72/72, 0 code cible).
- **Fichiers** : [`rapport-r31-diagnostic-sft.md`](rapport-r31-diagnostic-sft.md) · [`r31-diagnostic-sft.json`](r31-diagnostic-sft.json) · [`rapport-r31-eval-maxoctets.md`](rapport-r31-eval-maxoctets.md) · [`r31-eval-maxoctets.json`](r31-eval-maxoctets.json) ; logs `work/r31-diagnostic/eval-court-{g1,g2}-112.log`.

## Tableau comparatif 96 → 112

| graine | test exact | test format | contrôles inconnu | codes émis / cible | `resumer` format |
|---|---:|---:|---:|---:|---:|
| g1 à 96 | 8/24 | 14/24 | 62/72 | 10 / 3 | 0/6 (tronqué) |
| **g1 à 112** | **8/24** | **20/24** | **62/72** | **10 / 3** | **6/6** |
| g2 à 96 | 8/24 | 12/24 | 70/72 | 2 / 1 | 0/6 (tronqué) |
| **g2 à 112** | **8/24** | **18/24** | **70/72** | **2 / 1** | **6/6** |

**Lecture** : `max_octets=112` lève bien la **troncature** de `resumer` (les cibles font 101–104 o, sorties 102–106 o avec `\n`), ce qui améliore le format global ; mais le contenu reste faux (0/6 exact, citation 3/6) et les contrôles `wrong_gist` ne bougent pas. Le manque n'est donc pas la longueur de génération : c'est la **généralisation** (codes/maisons recyclés du train, refus appris sous la seule instruction `refuser`). La prochaine relance est celle recommandée par le diagnostic, avec critères gelés.
