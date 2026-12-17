# N4.9 — règles analogues : **9/20 exact sur règles inédites** (0/10 crochets, 9/10 trois_fois) contre 0/20 avant ; N4.10 analogie de casse : **0/20** (négatif)

> **Ligne de roadmap** : **N4** (consignes courtes) · **Date** : 2026-12-17
> **Verdict N4.9** : ✅ **le corpus d'analogie débloque partiellement les règles inédites** —
> le **142 M q28** entraîné sur 4 règles vues + 5 règles analogues (`parenthèses`, `guillemets`,
> `accolades`, `quatre fois`, `cinq fois`) atteint **9/20 exact** (10/20 préfixe) sur
> `consignes_inedites.jsonl` (`crochets`/`trois_fois`) contre **0/20** pour `q28-sft-termin`
> (4 règles vues seules) et `q28-sft-regles23` (2 règles vues). **Mais tout le gain vient de
> `trois_fois` (9/10 exact, 10/10 préfixe) ; `crochets` reste 0/10** malgré les règles analogues
> `parenthèses`/`guillemets`/`accolades`.
> **Verdict N4.10** : ❌ **négatif** — remplacer les tournures tenues (`Mets en majuscules`,
> `Mets en minuscules`) par des règles analogues (`Écris en capitales` / `Écris en bas de casse`,
> puis `Mets en capitales` / `Mets en bas de casse`) avec les 2 règles vues ne débloque rien :
> **0/20** exact et préfixe sur `eval_regles_tenues_mots_tenus` dans les deux runs (0/98 sur
> `eval_regles_tenues_mots_vus`), le modèle **recopie l'entrée** (17/20 et 14/20 recopies exactes).
> **Reproduction du corpus** : `tools/generer_consignes_analogie.py` régénère les **882** paires
> avec le **même multiset** `(q, r, regle)` que `work/n4-sft-142m/consignes_train_analogie.jsonl`,
> **mais pas le même ordre de lignes** (écart documenté ci-dessous).
> **Contrôles négatifs** : base q28 **0 partout** ; faux attendu à **mot permuté 0/3164**
> (exact et préfixe) ; contrôle croisé `eval_consignes.py` = `eval_split.py` au pair près ;
> `crochets` 0/10 même avec règles analogues ; N4.10 0/20 avec `majuscules`/`minuscules` absents
> du train ; **contrôle 34 M** : 3/20 exact (9/20 préfixe) sur inédites, 12/20 sur tenues.
> **JSON** : [`resultats-n4-regles-analogues.json`](resultats-n4-regles-analogues.json) ·
> **Fiches liées** : [`rapport-n4-9-terminateur.md`](rapport-n4-9-terminateur.md),
> [`rapport-n4-10-split-regles.md`](rapport-n4-10-split-regles.md).

## 1. La question

N4.9 a montré que le 142 M q28 apprend le terminateur mais reste **0/20** sur des règles inédites.
N4.9-analogie teste si des **règles analogues** à la règle tenue, vues à l'entraînement, suffisent
à débloquer la règle inédite. N4.10-analogie applique la même idée au split par règle
(`majuscules`/`minuscules` tenues) : des tournures analogues de casse, sans les tournures exactes,
permettent-elles un transfert zéro-shot ?

## 2. Dispositif

| élément | valeur |
|---|---|
| mots | 49 mots vus de `data/consignes_train.jsonl` (10 mots tenus de `data/consignes_val.jsonl` exclus), **tous en minuscules et en MAJUSCULES** (98 formes) |
| règles du corpus N4.9 (9 × 98 = 882) | vues : `repete`, `maj`, `min`, `deux` ; analogues : `parentheses`, `guillemets`, `accolades`, `quatre`, `cinq` |
| règles d'évaluation interdites | `crochets`, `trois_fois` (jamais générées ; test dédié) |
| générateur | `tools/generer_consignes_analogie.py` (pur, déterministe, graine 0, `--sortie`) + `tools/tests/test_consignes_analogie.py` (5 tests OK) |
| modèles N4.9 | `q28-sft-termin`, `q28-sft-regles23`, `q28-analogie400/800/1200/1600`, base `work/nuit-26-11/q28.pt` |
| corpus N4.10 A | 1 176 paires : `Répète`, `Écris deux fois`, `Écris en capitales`→MAJ, `Écris en bas de casse`→min (49 mots × 2 casses × 3) |
| corpus N4.10 B | 1 176 paires : `Répète`, `Écris deux fois`, `Mets en capitales`→MAJ, `Mets en bas de casse`→min |
| exclusion N4.10 | aucune ligne ne contient `majuscules` ni `minuscules` (assert du générateur) |
| recette SFT | `tools/sft_natif.py --terminateur`, 800 pas, lot 4, lr 1e-4, graine 1, init `work/nuit-26-11/q28.pt` |
| évaluation | `work/n4-sft-142m/eval_split.py` : greedy 32 o, arrêt sur `\n`, préfixe et exact ; contrôle croisé `eval_consignes.py` |

**Écart de régénération** : le fichier régénéré (`work/n4-analogie/consignes_train_analogie_regen.jsonl`)
contient exactement les mêmes 882 triplets `(q, r, regle)` que le fichier historique
(`work/n4-sft-142m/consignes_train_analogie.jsonl`, utilisé pour les modèles `q28-analogie*`), mais
dans un **ordre différent** (mélange `random.Random(0)` du générateur vs ordre historique non
retrouvé, testé sans succès sur plusieurs bases/graines). `sft_natif.py` échantillonnant par index
avec `random.Random(0)`, un réentraînement sur le fichier régénéré n'est pas bit-identique mais
suit la même distribution.

## 3. Résultats N4.9 (préfixe · exact)

| modèle | val40 (mots tenus) | train40 | inédites (20) | vues / mots tenus | tenues / mots tenus | vues / mots vus | tenues / mots vus |
|---|---:|---:|---:|---:|---:|---:|---:|
| base q28 | 0/40 · 0/40 | 0/40 · 0/40 | 0/20 · 0/20 | 0/20 · 0/20 | 0/20 · 0/20 | 0/98 · 0/98 | 0/98 · 0/98 |
| q28 SFT toutes règles (`sft-termin`) | 35/40 · 35/40 | 40/40 · 40/40 | 0/20 · 0/20 | 19/20 · 19/20 | 16/20 · 16/20 | 98/98 · 98/98 | 98/98 · 98/98 |
| q28 SFT 2 règles (`regles23`) | 20/40 · 20/40 | 27/40 · 27/40 | 0/20 · 0/20 | 20/20 · 20/20 | 0/20 · 0/20 | 98/98 · 98/98 | 0/98 · 0/98 |
| **q28 analogie 400** | 35/40 · 35/40 | 40/40 · 39/40 | 10/20 · 7/20 | 20/20 · 20/20 | 15/20 · 15/20 | 97/98 · 95/98 | 95/98 · 94/98 |
| **q28 analogie 800** | 35/40 · 35/40 | 40/40 · 40/40 | **10/20 · 9/20** | 20/20 · 20/20 | 15/20 · 15/20 | 98/98 · 97/98 | 96/98 · 96/98 |
| q28 analogie 1200 | 35/40 · 35/40 | 39/40 · 37/40 | 3/20 · 3/20 | 18/20 · 18/20 | 17/20 · 17/20 | 92/98 · 89/98 | 97/98 · 97/98 |
| q28 analogie 1600 | 33/40 · 33/40 | 40/40 · 40/40 | 10/20 · 6/20 | 19/20 · 19/20 | 14/20 · 14/20 | 98/98 · 98/98 | 98/98 · 98/98 |
| **contrôle 34 M analogie 800** | 33/40 · 31/40 | 40/40 · 39/40 | 9/20 · 3/20 | 19/20 · 19/20 | 14/20 · 12/20 | — | — |

**Détail des inédites** (exact / préfixe) : pour `analogie800`, **0/10 crochets** (le modèle rend le
mot, `{mot}`, `« mot »` ou `frère`→`{Frère}`) et **9/10 trois_fois** (10/10 préfixe ; seul `lait`
donne `lait lait lait lait lait`). `analogie400` : 0/10 crochets, 7/10 trois_fois (10/10 préfixe) ;
`analogie1600` : 0/10 crochets, 6/10 trois_fois (10/10 préfixe, souvent 4 ou 5 répétitions) ;
`analogie1200` : 0/10 crochets, 3/10 trois_fois (3/10 préfixe). Le transfert vient donc de la
**famille lexicale « Écris N fois »** (`deux` vu + `quatre`/`cinq` analogues), pas de la famille
`Mets entre …` : `crochets` reste à 0 malgré `parenthèses`/`guillemets`/`accolades`.

**Contrôle 34 M** : `work/n2ac/mix1024-60k.pt` entraîné sur le corpus analogie régénéré (800 pas,
lr 1e-4, terminateur) obtient 3/20 exact (9/20 préfixe) sur inédites — 0/10 crochets, 3/10
`trois_fois` —, 12/20 exact sur `tenues_mots_tenus` (règles vues, mots tenus) et 31/40 exact sur
`val40`. Le signal d'analogie existe donc dès 34 M, mais plus faible et plus bruité qu'à
142 M (3/20 vs 9/20 ; les comptes de répétition sont souvent 4 ou 5). Un seul run, non
désambiguïsé du corpus/ordre/accents : c'est une indication de capacité, pas une preuve.

## 4. Résultats N4.10 — analogie de casse (négatif)

| modèle | val40 | train40 | inédites | vues / mots tenus | **tenues / mots tenus** | vues / mots vus | **tenues / mots vus** |
|---|---:|---:|---:|---:|---:|---:|---:|
| q28 SFT `regles23` (référence) | 20/40 · 20/40 | 27/40 · 27/40 | 0/20 · 0/20 | 20/20 · 20/20 | **0/20 · 0/20** | 98/98 · 98/98 | **0/98 · 0/98** |
| q28 SFT `termin` (règles vues, réf.) | 35/40 · 35/40 | 40/40 · 40/40 | 0/20 · 0/20 | 19/20 · 19/20 | **16/20 · 16/20** | 98/98 · 98/98 | **98/98 · 98/98** |
| **analogie A** (`Écris en capitales` / `bas de casse`) | 18/40 · 18/40 | 27/40 · 27/40 | 0/20 · 0/20 | 18/20 · 18/20 | **0/20 · 0/20** | 98/98 · 98/98 | **0/98 · 0/98** |
| **analogie B** (`Mets en capitales` / `bas de casse`) | 18/40 · 18/40 | 27/40 · 27/40 | 0/20 · 0/20 | 18/20 · 18/20 | **0/20 · 0/20** | 97/98 · 97/98 | **0/98 · 0/98** |

Les modèles A et B apprennent bien leurs règles vues (18/20 sur `vues_mots_tenus` ; les 27/40 de
`train40` = 14 `Répète` + 13 `Écris deux fois` corrects, **0/13** sur les tournures exactes
`majuscules`/`minuscules`). Sur `tenues_mots_tenus`, ils **recopient l'entrée** (17/20 recopies
exactes pour A, 14/20 pour B, reste du bruit) : 0/20 exact et 0/20 préfixe. La tournure exacte
`Mets en majuscules`/`Mets en minuscules` ne déclenche aucune des transformations de casse vues
par ailleurs (`Écris en capitales`, `Mets en capitales`, etc.). C'est cohérent avec N4.10
(`regles23` 0/20) et N4.9 (`crochets` 0/10) : l'analogie lexicale ne suffit pas quand le
déclencheur exact de la règle tenue n'est jamais vu, alors que la famille `Écris N fois` transfère
parce que le gabarit et le nombre changent à l'intérieur d'une même forme.

## 5. Contrôles négatifs et croisement

- **Base q28 0-shot** : 0/40, 0/40, 0/20, 0/20, 0/20, 0/98, 0/98 (aucune fuite de format).
- **Faux attendu à mot permuté** (attendu d'une autre entrée portant un mot différent) :
  **0 exact et 0 préfixe** sur les 10 modèles × 7 jeux (34 M : 5 jeux), soit 3 164 prédictions.
- **Faux attendu aléatoire différent** : 3/3164, tous explicables par la recopie de l'entrée
  tombant sur l'attendu de l'autre règle de casse du même mot (variantes N4.10).
- **Croisement d'évaluation** : `eval_consignes.py` sur `analogie800` rend exactement
  val40 35/40, train40 40/40, inédites préfixe 10/20 · exact 9/20, comme `eval_split.py`.
- **Absence des règles d'évaluation** : test `test_aucune_regle_eval_dans_train` et `assert`
  N4.10 sur l'absence de `majuscules`/`minuscules` dans les corpus.
- **Témoin positif** : les règles vues restent apprises (N4.10 : 18/20 ; N4.9 : 98/98 sur
  `vues_mots_vus`, 20/20 sur `vues_mots_tenus` pour `analogie800`).

## 6. Ce qui pourrait rendre cette fiche fausse

1. **9/20 = 9/10 `trois_fois` + 0/10 `crochets`** : le titre « 9/20 » agrège deux règles très
   inégales ; ne pas lire comme un transfert général des règles inédites.
2. **20 items inédits / 20 items tenus**, une graine, un lr (1e-4), 800 pas, greedy 32 o ;
   `analogie1200` montre que le score peut chuter (3/20) avec plus de pas — instabilité.
3. **Ordre du corpus régénéré différent** du fichier historique ; les modèles `q28-analogie*`
   ont été entraînés sur le fichier historique. Le multiset est identique, l'ordre non.
4. **N4.10** : seulement 2 variantes analogiques, 1 176 paires (3 répétitions) ; les règles vues
   y font 18/20 et non 20/20, et un autre corpus analogique (avec variantes supplémentaires)
   pourrait changer le résultat. Le choix des tournures analogues reste une hypothèse.
5. **Préfixe généreux** sur les répétitions (`lait lait lait lait lait` compte préfixe pour
   `trois_fois`) ; l'exact est le juge principal.
6. **Contrôle 34 M** : un seul run, 5 jeux, corpus régénéré ; la différence 34 M / 142 M peut
   venir de la capacité, de l'ordre ou des accents (échecs accentués dans les deux cas).
7. **Casse des formes** : le corpus inclut les deux casses (dont des cas identité pour `maj`/`min`) ;
   un corpus en minuscules seules pourrait donner un autre équilibre.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/generer_consignes_analogie.py`](../tools/generer_consignes_analogie.py) | générateur pur/déterministe du corpus analogie N4.9 (`--sortie`) |
| [`../tools/tests/test_consignes_analogie.py`](../tools/tests/test_consignes_analogie.py) | tests format, comptes, exclusion `crochets`/`trois_fois`, déterminisme (5 OK) |
| [`resultats-n4-regles-analogues.json`](resultats-n4-regles-analogues.json) | résultats par modèle × jeu, contrôles, dispositif |
| [`../work/n4-analogie/`](../work/n4-analogie/) | corpus régénéré, corpus N4.10 A/B, modèles, JSON d'évaluation, logs, scripts |
| [`../work/n4-sft-142m/eval_split.py`](../work/n4-sft-142m/eval_split.py) · [`../work/n4-sft-142m/eval_consignes.py`](../work/n4-sft-142m/eval_consignes.py) | évaluation |

```bash
python3 tools/tests/test_consignes_analogie.py
python3 tools/generer_consignes_analogie.py --sortie work/n4-analogie/consignes_train_analogie_regen.jsonl
bash work/n4-analogie/evaluer_modeles.sh          # 7 modèles × 7 jeux, GPU1
python3 work/n4-analogie/generer_corpus_n410.py --variante A --sortie work/n4-analogie/consignes_train_n410_analogieA.jsonl
python3 work/n4-analogie/generer_corpus_n410.py --variante B --sortie work/n4-analogie/consignes_train_n410_analogieB.jsonl
bash work/n4-analogie/chaine_n410.sh              # SFT A et B (800 pas, lr 1e-4, terminateur) + éval
bash work/n4-analogie/chaine_34m.sh               # contrôle 34 M sur corpus analogie (800 pas)
python3 work/n4-analogie/controle_negatif.py
PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python work/n4-sft-142m/eval_consignes.py \
  --modele work/n4-sft-142m/q28-analogie800.pt --device cuda \
  --inedites work/n4-sft-142m/consignes_inedites.jsonl \
  --sortie work/n4-analogie/eval_consignes_analogie800.json
```

## 8. Verdict

- **N4.9** : le corpus analogie **débloque 9/20 exact** sur règles inédites (vs 0/20 avant),
  porté par `trois_fois` (9/10) ; `crochets` reste **0/10**. Effet visible mais **étroit**.
- **N4.10** : **négatif net** — l'analogie de casse (`Écris/Mets en capitales`, `bas de casse`)
  ne transfère pas vers `Mets en majuscules/minuscules` : **0/20** et **0/98**, recopie de l'entrée.
- **Contrôles** : base 0 partout, mot permuté 0/3164, croisement d'évaluation exact, 34 M : 3/20
  exact (9/20 préfixe) — capacité/limite à creuser, pas un transfert fiable.
