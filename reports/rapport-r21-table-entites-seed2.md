# R2.1 suite n° 2 — table d'entités, graine 20261204 (2e graine)

- **Chiffre** : bras `table` — **100 % correct (30/30)**, **100 % citation juste** (section 2), 0 % code inventé, 0 % refus, **227,0 jetons d'entrée en moyenne** (exact 227,03 ; plage 226–230) ; contre `gist` 93,3 % / 86,7 % / 0 % / 3,3 % / 587,1 et `full2` 6,7 % / 6,7 % / 93,3 % / 0 % / 4 823,6 ; ratio `table/full2` = **0,047** (4,7 %). Écart nommé : le JSON seed2 donne **227,0 j** pour `table`, pas 226,7 j (valeur de la graine 1).
- **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_entites.py --mesure --documents 30 --sections 12 --graine 20261204 --json reports/r21-entites-seed2.json` (défauts `--jetons 64 --max-entree 6144`, 6 bras ; JSON `drave.r21-entites` v1, 2026-12-19, graine 20261204). Vérification CPU ciblée du JSON : 6 bras × 30 documents, totaux conformes au `resume` ; jetons de sortie toujours absents du JSON (non inventés).
- **Dispositif** : Qwen2.5-3B-Instruct bf16 local (snapshot `aa8e725…`), greedy 0 °C, 64 jetons de sortie, `max_entree=6144`, 30 documents synthétiques, 12 sections, corpus `data/corpus_fr_litterature.txt` ; 6 bras `table`, `table_plus_derniere`, `gist`, `full2`, `closed_book`, `wrong_table`.
- **Contrôle négatif** : `closed_book` 0/30 correct, **100 % refus** (30/30 « (inconnu) (section 4) »), 0 % code inventé ; `wrong_table` 0/30 correct, **100 % codes inventés** (30/30 reprennent un code de la table fournie, différent du code cible), 0 % refus, `citation_juste` 0/30 par convention pré-enregistrée (section attendue 0).
- **Ce qui pourrait le rendre faux** : documents synthétiques et table extraite par motif (oracle de l'emplacement du fait) ; n = 30, un seul modèle 3B, une seule question, deux graines ; codes saillants `XX-111` appariables en surface ; `full2` plafonné à 6144 jetons sur 3/30 documents (troncature possible, les 3 incorrects) ; `table_plus_derniere` perd 3/30 (code omis ou en minuscules) ; citation de `wrong_table` notée avec section attendue 0 ; jetons de sortie absents ; écart 227,0 vs 226,7 selon la graine.
- **Pré-enregistrement** : `work/nuit-1218/prereg-r21-table-seed2.md`, écrit avant lancement, **référence seule, non modifié**. Fiche graine 1 : `reports/rapport-r21-table-entites.md`, **référence seule, non modifiée**.
- **Critère de lecture pré-enregistré** : descriptif ; tableau par bras graine1/graine2, contrôles `closed_book` 100 % refus et `wrong_table` 0 % correct / 100 % inventé attendus ; nommer tout écart → **contrôles conformes, `table` stable 30/30, écarts nommés ci-dessous**.
- **Outils** : `tools/r21_entites.py` (non modifié), `tools/tests/test_r21_entites.py` ; données : `reports/r21-entites-seed2.json`, comparaison lecture seule `reports/r21-entites.json` (graine 20261203).
- **Statut** : mesure GPU relue dans le JSON, fiche seed2 rédigée ; aucun fichier existant modifié, aucun `git add`, aucun commit.

## Résultat mesuré — 6 bras, graine 20261204 (n = 30 chacun)

| Bras | Correct | Citation juste | Code inventé | Refus | Jetons d'entrée moyens |
|---|---:|---:|---:|---:|---:|
| `table` | **1,000** (30/30) | **1,000** (30/30) | 0,000 | 0,000 | **227,0** |
| `table_plus_derniere` | 0,900 (27/30) | 1,000 (30/30) | 0,000 | 0,000 | 601,7 |
| `gist` | 0,933 (28/30) | 0,867 (26/30) | 0,000 | 0,033 (1/30) | 587,1 |
| `full2` | 0,067 (2/30) | 0,067 (2/30) | 0,933 (28/30) | 0,000 | 4 823,6 |
| `closed_book` | 0,000 (0/30) | 0,000 (0/30) | 0,000 | 1,000 (30/30) | 100,0 |
| `wrong_table` | 0,000 (0/30) | 0,000 (0/30) | 1,000 (30/30) | 0,000 | 227,0 |

- Jetons d'entrée : moyennes du JSON (`entree_jetons_moyen`), valeurs exactes recalculées sur `details` : `table` 227,03 (226–230), `table_plus_derniere` 601,67 (444–818), `gist` 587,07 (375–871), `full2` 4 823,6 (3 725–6 144), `closed_book` 100,0 (constant), `wrong_table` 227,03 (226–230). **Métrique manquante dans le JSON** : jetons de sortie non enregistrés (même limite qu'en graine 1, non inventée).

## Comparaison graine 1 (20261203) vs graine 2 (20261204)

| Bras | Correct g1 | Correct g2 | Cit. juste g1 | Cit. juste g2 | Inventé g1 | Inventé g2 | Refus g1 | Refus g2 | Jetons g1 | Jetons g2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `table` | 1,000 | **1,000** | 1,000 | **1,000** | 0,000 | 0,000 | 0,000 | 0,000 | 226,7 | 227,0 |
| `table_plus_derniere` | 0,900 | 0,900 | 1,000 | 1,000 | 0,000 | 0,000 | 0,000 | 0,000 | 601,3 | 601,7 |
| `gist` | 0,933 | 0,933 | 0,900 | 0,867 | 0,000 | 0,000 | 0,033 | 0,033 | 587,0 | 587,1 |
| `full2` | 0,133 | 0,067 | 0,100 | 0,067 | 0,867 | 0,933 | 0,000 | 0,000 | 4 823,4 | 4 823,6 |
| `closed_book` | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 | 1,000 | 1,000 | 100,0 | 100,0 |
| `wrong_table` | 0,000 | 0,000 | 0,000 | 0,000 | 1,000 | 1,000 | 0,000 | 0,000 | 226,7 | 227,0 |

- **`table` strictement stable** : 30/30 correct et 30/30 citation juste aux deux graines, aucun écart par document sur `correct` ou `citation_juste` ; coût 227,0 j vs 226,7 j (même ordre, +0,37 j). Le corpus de documents est régénéré par la nouvelle graine (codes différents, ex. `doc00` MA-279 → TA-461).
- **`table_plus_derniere`** : même taux 27/30 et 100 % citation juste, mais un échec échange : `doc10` échoue en graine 1 (« section 2 (section N) ») et réussit en graine 2 (« PB-154 (section 2) ») ; `doc19` réussit en graine 1 (« LF-279 ») et échoue en graine 2 (« sc-188 (section 2) », code en minuscules face à `SC-188`). `doc08` (« (section 2) ») et `doc17` (« section 2 (section N) ») échouent aux deux graines ; aucun refus, aucun code inventé.
- **`gist`** : correct stable 28/30 et même refus `doc27` ; citation juste 27/30 → 26/30 : `doc00` code correct mais cité section 12 en graine 2 (section 2 en graine 1). Échecs communs aux deux graines : `doc19` sans code, `doc27` refus, `doc28` et `doc29` code correct cité section 12 ; 0 code inventé.
- **`full2`** : 4/30 → 2/30 correct (6,7 %), inventé 26/30 → 28/30 (93,3 %) ; documents corrects disjoints (graine 1 `doc09`, `doc14`, `doc19`, `doc28` ; graine 2 `doc06`, `doc16`) ; 3/30 au plafond 6 144 aux deux graines (`doc07`, `doc25`, `doc26`, tous incorrects).
- **Ratios graine 2** : `table/full2` = 0,047 (4,7 %), `gist/full2` = 0,122, `table/gist` = 0,387 (2,59× moins de jetons), `table_plus_derniere/gist` = 1,025.

## Contrôles négatifs

- **`closed_book`** : 0/30 correct, 0 code inventé, **30/30 refus** (« (inconnu) (section 4) »), identique aux deux graines.
- **`wrong_table`** : 0/30 correct, 0 refus, **30/30 codes inventés** — les sorties reprennent un code de la table fournie (différent du code cible dans 30/30 cas) et citent tous « section 2 » ; même statut qu'en graine 1. La citation est notée avec section attendue 0, d'où `citation_juste = 0/30` ; ce contrôle valide la provenance du code, pas l'ancrage de la section.

## Ce qui pourrait le rendre faux

1. **Documents synthétiques et table oracle** : table extraite par motif, connaissant déjà l'emplacement du fait (section 2) ; rien ne dit qu'une table extraite aveuglément sur texte réel atteindrait 30/30.
2. **n = 30, un modèle, deux graines, une question** : écart `table` 30/30 vs `gist` 28/30 = 2 documents, non testé statistiquement ; Qwen2.5-3B-Instruct seul, greedy, corpus et question uniques.
3. **Sensibilité au format et à la casse** : `table_plus_derniere` échoue par code omis (`doc08`, `doc17`) ou en minuscules (`doc19`), en citant pourtant la bonne section ; `gist` cite section 12 sur 4/30 et se trompe 2 fois sur le code.
4. **Troncature `full2`** : 3/30 prompts au plafond 6 144 (`doc07`, `doc25`, `doc26`), tous incorrects ; une partie de l'écart avec `table` peut venir du contexte perdu.
5. **Jetons et convention de citation** : 227,0 j en graine 2 contre 226,7 j en graine 1 (ne pas recopier 226,7 pour seed2) ; jetons de sortie absents du JSON ; `citation_juste` de `wrong_table` non interprétable comme mesure de citation.

## Limites (non testé)

- Documents synthétiques, table oracle extractive, deux graines, un seul modèle 3B, un seul corpus, une seule question, 12 sections, fait toujours en section 2.
- Pas de table bruitée, incomplète, plus longue ou extraite automatiquement sur corpus réel ; pas d'autre modèle, température, graine de modèle ou variance inter-runs.
- Pas d'analyse de significativité (n = 30), pas de mesure des jetons de sortie ni du temps de calcul, pas de contrôle par document des quasi-appariements.

## Commandes

```bash
# Commande pré-enregistrée du lanceur (GPU1) :
CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_entites.py --mesure \
    --documents 30 --sections 12 --graine 20261204 \
    --json reports/r21-entites-seed2.json
```
Vérification CPU (lecture seule) :
```bash
python3 -c "import json;d=json.load(open('reports/r21-entites-seed2.json'));[print(k, sum(x['correct'] for x in v), sum(x['citation_juste'] for x in v), sum(x['code_invente'] for x in v), sum(x['refus'] for x in v), round(sum(x['entree_jetons'] for x in v)/len(v),1)) for k,v in d['details'].items()]"
```
Résultat : `table 30 30 0 0 227.0` ; `table_plus_derniere 27 30 0 0 601.7` ; `gist 28 26 0 1 587.1` ; `full2 2 2 28 0 4823.6` ; `closed_book 0 0 0 30 100.0` ; `wrong_table 0 0 30 0 227.0` — identique au `resume` du JSON et au log `work/nuit-1218/r21-entites-seed2.log`.

## Prochaine action

1. Reporter ce résultat dans l'état (ligne R2.1 / `en-cours` ≤ 60 mots) et le récit daté lors de la clôture par l'agent principal, avec le commit-porteur — **hors périmètre de cette fiche**.
2. Suite : test de robustesse de la table hors oracle (table bruitée/incomplète ou extraite automatiquement) et un autre modèle ou une troisième graine avant de conclure au format de mémoire.
