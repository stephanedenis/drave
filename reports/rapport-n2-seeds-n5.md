# N2 142 M, graines 1–5 (n=5) : val **2,6864 ± 0,0039**, test **2,7346 ± 0,0092** — seuil < 2,5 non atteint (manque 0,1864 en val)
> **Ligne de roadmap** : N2 (la porte propre < 2,5) · **Date** : 2026-12-19 · **Verdict descriptif** : 5 graines, 5 résultats au-dessus de 2,5 ; val 2,6834–2,6920, test 2,7198–2,7443 ; variabilité inter-graines faible (~24–48× plus petite que le manque au seuil).
> **Mesure** : `tools/porte-n2.sh <pt> --mode mesure --json …` (val deux fois, test, permutation graine 0 ; mètre `work/n2ac/eval_longueurs.py --rope`, 8 lots × 16 fenêtres, canal fourni, L 1 024) ; courbe `eval_longueurs.py --rope --longueurs 128,256,512,1024` ; agrégation n=5 recalculée par script Python (moyenne, écart-type d'échantillon ddof=1, min/max).
> **Dispositif** : 142 M q28 (`work/nuit-26-11/q28.pt`, dim 896, expert-hidden 896), RoPE, seq/window 512, lot 8, lr 1e-4, 8 000 pas = 33 Mo vus, corpus `data/corpus_propre` (train 3 244 858 o, val/test 180 224 o, sha256 épinglés) ; graines 1–5, seule la graine change ; pré-enregistrements `work/nuit-1218/prereg-n2-seeds.md` (graines 2–3) et `prereg-n2-seeds45.md` (graines 4–5).
> **Contrôles** : déterminisme `val == val_bis` sur les 5 ; permutation 1 931,98–2 115,08 > 100 (moyenne 2 038,51 ± 77,13) ; `test > val` sur les 5 (0,0358–0,0556) ; corpus intact (sha256 val/test conformes, contamination_val 0,0) ; verdict porte code 0, aucune anomalie ni avertissement, seuils non appliqués.
> **Contrôle négatif** : le seuil scientifique < 2,5 n'est atteint par aucune graine — val min 2,6834 (manque 0,1834), test min 2,7198 (manque 0,2198) ; moyenne val 2,6864 (manque 0,1864), moyenne test 2,7346 (manque 0,2346).
> **Ce qui pourrait le rendre faux** : n=5 et une seule recette (init q28, lr 1e-4, archi 142 M, corpus 3,24 Mo) ; entraînements CUDA (noyaux variables, pas de rejeu bit-à-bit) ; seed 1 mesurée le 15/12 en `porte-n2` v1, seeds 2–5 les 18–19/12 en v2 (mêmes paramètres de mètre) ; config lue dans le sidecar non épinglé par le sha256 des poids ; incertitude du mètre sur 180 224 o non quantifiée ; PPL n'est pas lecture (miroir).
> **JSON** : [`n2-seeds-n5.json`](n2-seeds-n5.json) · **Amont** : [`rapport-n2-porte-propre-142m.md`](rapport-n2-porte-propre-142m.md) · **Porte** : [`../tools/porte-n2.sh`](../tools/porte-n2.sh) · **Corpus** : [`corpus-propre.json`](corpus-propre.json).

## 1. Question, sources et pré-enregistrements

**Question** : le meilleur point N2 142 M (graine 1 : val 2,6835 / test 2,7368 ; courbe
2,8610 / 2,7666 / 2,7323 / 2,6835) tient-il sur d'autres graines, et quelle est la variabilité
inter-graines sur **n=5** (val, test, courbe L128–L1024) ? **Critère descriptif** : moyenne,
écart-type d'échantillon (ddof=1), min/max sur n=5 ; le seuil scientifique **< 2,5** reste
inchangé ; un négatif est nommé si un contrôle de porte échoue (déterminisme, permutation,
test > val, corpus intact). Aucun nouveau seuil caché.

**Sources** (lues, non modifiées) :

| graine | mesure | courbe | date mesure (UTC) | version porte |
|---|---|---|---|---|
| 1 | `work/n2-clean-nuit/mesure-142m.json` | `work/n2-clean-nuit/courbe-142m.json` | 2026-12-15T00:28:45Z | 1 |
| 2 | `work/nuit-1218/n2/mesure-142m_seed2.json` | `work/nuit-1218/n2/courbe-142m_seed2.json` | 2026-12-19T01:26:46Z | 2 |
| 3 | `work/nuit-1218/n2/mesure-142m_seed3.json` | `work/nuit-1218/n2/courbe-142m_seed3.json` | 2026-12-19T02:58:23Z | 2 |
| 4 | `work/nuit-1218/n2/mesure-142m_seed4.json` | `work/nuit-1218/n2/courbe-142m_seed4.json` | 2026-12-19T05:30:46Z | 2 |
| 5 | `work/nuit-1218/n2/mesure-142m_seed5.json` | `work/nuit-1218/n2/courbe-142m_seed5.json` | 2026-12-19T06:03:16Z | 2 |

- **Référence seed 1** : `reports/rapport-n2-porte-propre-142m.md` et `reports/n2-porte-propre-142m.json`
  (val 2,6835 / test 2,7368 ; courbe 2,8610 / 2,7666 / 2,7323 / 2,6835 ; permuté 2 113,0265), recoupés
  avec les JSON bruts `work/n2-clean-nuit/mesure-142m.json` et `courbe-142m.json`.
- **Pré-enregistrements** (référencés, non réécrits) : `work/nuit-1218/prereg-n2-seeds.md`
  (graines 2 et 3, horodaté 2026-12-18 18:55 EST ; nommé `prereg-n2-seeds23.md` dans la commande,
  nom réel du fichier : `prereg-n2-seeds.md`) et `work/nuit-1218/prereg-n2-seeds45.md`
  (graines 4 et 5, 2026-12-18 21:27 EST).

## 2. Dispositif et mesure

| paramètre | valeur |
|---|---|
| modèle | `drave-n0-rope`, 141 935 400 paramètres, dim 896, expert-hidden 896, positions RoPE |
| init / graine | `work/nuit-26-11/q28.pt` ; graines 1, 2, 3, 4, 5 (seule la graine change) |
| recette | seq 512, window 512, lot 8, lr 1e-4, 8 000 pas = 33 Mo vus (~10 époques) |
| corpus | `data/corpus_propre/train.txt` (3 244 858 o) ; val/test 180 224 o chacun ; sha256 val `d9ffb0bb…`, test `566d467e…` |
| entraînement | `work/nuit-1218/lancer_n2_seeds23.sh` (graines 2–3, GPU0, séquentielles) ; `work/nuit-1218/lancer_n2_seed.sh <gpu> <seed>` (graines 4–5, GPU1 puis GPU0, lancées en parallèle) ; seed 1 : fiche amont (`CUDA_VISIBLE_DEVICES=0`) |
| mesure | `tools/porte-n2.sh <pt> --mode mesure --json …` ; mètre `work/n2ac/eval_longueurs.py --rope`, 8 lots × 16 fenêtres, canal fourni, L 1 024 ; durée 51,1–57,2 s par graine |
| courbe | `work/n2ac/eval_longueurs.py <pt> --longueurs 128,256,512,1024 --rope --val data/corpus_propre` |
| agrégation | Python `statistics.mean` / `statistics.stdev` (ddof=1) sur les 10 JSON sources ; JSON strict `allow_nan=False` |

```bash
# graines 2–5 (les graines 2–3 passent par lancer_n2_seeds23.sh ; 4–5 par lancer_n2_seed.sh <gpu> <seed>)
PYTHONPATH=. CUDA_VISIBLE_DEVICES=<gpu> ~/gpu-env/bin/python work/n2ac/entrainer_rope.py \
  --corpus data/corpus_propre/train.txt --canal data/corpus_propre/train.canal \
  --seq 512 --window 512 --lot 8 --lr 1e-4 --graine <k> \
  --dim 896 --expert-hidden 896 --init work/nuit-26-11/q28.pt --pas 8000 \
  --sortie work/nuit-1218/n2/142m_seed<k>_rope_8k.pt --drvm work/nuit-1218/n2/142m_seed<k>_rope_8k.drvm
bash tools/porte-n2.sh work/nuit-1218/n2/142m_seed<k>_rope_8k.pt --mode mesure \
  --json work/nuit-1218/n2/mesure-142m_seed<k>.json
~/gpu-env/bin/python work/n2ac/eval_longueurs.py work/nuit-1218/n2/142m_seed<k>_rope_8k.pt \
  --longueurs 128,256,512,1024 --rope --val data/corpus_propre \
  --sortie work/nuit-1218/n2/courbe-142m_seed<k>.json
```

## 3. Résultats par graine et statistiques n=5

### 3.1 Mesures de la porte (L 1 024)

| graine | val | val_bis | test | test − val | permuté (g. 0) | déterm. | test > val |
|---:|---:|---:|---:|---:|---:|:---:|:---:|
| 1 | 2,6835 | 2,6835 | 2,7368 | 0,0533 | 2 113,0265 | oui | oui |
| 2 | 2,6920 | 2,6920 | 2,7443 | 0,0523 | 2 115,0793 | oui | oui |
| 3 | 2,6840 | 2,6840 | 2,7198 | 0,0358 | 2 020,6601 | oui | oui |
| 4 | 2,6834 | 2,6834 | 2,7390 | 0,0556 | 1 931,9756 | oui | oui |
| 5 | 2,6889 | 2,6889 | 2,7331 | 0,0442 | 2 011,7918 | oui | oui |

Les JSON sources portent `val=2.692` pour la graine 2 et `test=2.739` pour la graine 4
(affichés ici à 4 décimales). `val == val_bis` pour les 5 graines ; `test > val` pour les 5.

### 3.2 Courbe de longueur (val, octets)

| graine | L128 | L256 | L512 | L1024 |
|---:|---:|---:|---:|---:|
| 1 | 2,8610 | 2,7666 | 2,7323 | 2,6835 |
| 2 | 2,8906 | 2,7854 | 2,7471 | 2,6920 |
| 3 | 2,8523 | 2,7644 | 2,7408 | 2,6840 |
| 4 | 2,8989 | 2,7748 | 2,7408 | 2,6834 |
| 5 | 2,8764 | 2,7751 | 2,7469 | 2,6889 |

### 3.3 Statistiques sur n=5 (écart-type d'échantillon, ddof=1)

| grandeur | moyenne | écart-type | min (graine) | max (graine) | étendue |
|---|---:|---:|---:|---:|---:|
| val 1 024 | **2,6864** | **0,0039** | 2,6834 (g. 4) | 2,6920 (g. 2) | 0,0086 |
| test 1 024 | **2,7346** | **0,0092** | 2,7198 (g. 3) | 2,7443 (g. 2) | 0,0245 |
| L128 | 2,8758 | 0,0195 | 2,8523 (g. 3) | 2,8989 (g. 4) | 0,0466 |
| L256 | 2,7733 | 0,0083 | 2,7644 (g. 3) | 2,7854 (g. 2) | 0,0210 |
| L512 | 2,7416 | 0,0060 | 2,7323 (g. 1) | 2,7471 (g. 2) | 0,0148 |
| L1024 | 2,6864 | 0,0039 | 2,6834 (g. 4) | 2,6920 (g. 2) | 0,0086 |

`L1024 == val` pour les 5 graines (le mètre de la porte est la courbe à L 1 024). Le JSON
`reports/n2-seeds-n5.json` conserve les valeurs à 6 décimales pour les statistiques et les
valeurs sources pour les mesures.

### 3.4 Verdict descriptif

1. **Seuil scientifique < 2,5 : non atteint** — 0/5 graines. Le meilleur val (g. 4, 2,6834)
   manque le seuil de **0,1834** ; le meilleur test (g. 3, 2,7198) de **0,2198**. La moyenne val
   (2,6864) manque **0,1864** ; la moyenne test (2,7346) manque **0,2346**. Tous les points de
   courbe des 5 graines sont > 2,5 (minimum 2,8523 en L128, g. 3).
2. **Variabilité inter-graines faible** — val : écart-type 0,0039 (~0,145 % de la moyenne),
   étendue 0,0086 ; test : écart-type 0,0092, étendue 0,0245 ; L128 : écart-type 0,0195,
   étendue 0,0466. L'écart-type inter-graines est ~48× plus petit que le manque moyen en val
   (0,1864 / 0,0039) et ~25× en test (0,2346 / 0,0092) : la graine ne comble pas l'écart au
   seuil.
3. **Classements instables à l'échelle du millième** — le meilleur val (g. 4, 2,6834) n'est
   qu'à **0,0001** sous la seed 1 (2,6835) ; la graine 2 est la plus haute en val (2,6920,
   +0,0085 vs seed 1) et en test (2,7443) ; la graine 3 est la meilleure en test (2,7198,
   −0,0170 vs seed 1) mais 3e en val. Aucune graine ne domine sur val et test à la fois ; ces
   écarts sont descriptifs, sans test d'hypothèse sur n=5.
4. **Écart de généralisation stable** — `test − val` vaut 0,0358–0,0556 (moyenne 0,0482) et
   reste positif pour les 5 graines.

## 4. Contrôles et contrôle négatif

- **Déterminisme** : `val == val_bis` pour les 5 graines (deux exécutions du val).
- **Permutation** (graine 0, octets de validation permutés, même canal) : 1 931,9756–2 115,0793,
  moyenne 2 038,5067, écart-type 77,1324 — toutes très au-dessus du seuil 100 (`sensible: true`).
- **Test > val** : vrai pour les 5 graines (écarts 0,0358–0,0556).
- **Corpus** : les 5 JSON rapportent `val.conforme=true`, `test.conforme=true`,
  `contamination_val=0.0` ; sha256 recalculés localement : val `d9ffb0bb49d5fe088062d411e0b1b7b1d373c2d602e2c6f4556c93a101819f57`
  (180 224 o), test `566d467e3c7ecdbd280fbc6766627adc6d8d37560c04a69d6b8c554be6983531` (180 224 o),
  train `8a1856022ed5eb58e773652fb2fcba827cb9d30958a39c3f2cf05c69efb73a71` (3 244 858 o).
- **Verdict de porte** : code 0 pour les 5 ; `seuils_appliques=false` ; aucune anomalie ni
  avertissement. Durées de mesure 51,1–57,2 s.
- **Contrôle négatif** : le seuil < 2,5 échoue pour les 5 graines (val min 2,6834, test min
  2,7198, moyennes 2,6864 / 2,7346). Aucun contrôle de porte n'échoue ; aucune graine négative
  dédiée n'a été entraînée (les contrôles négatifs de recette — 142 M aléatoire 2,9612, lr 2e-4
  2,8170, palier 1 2,9303 — sont ceux de la fiche amont, non rejoués ici).

## 5. Limites

- **n=5 seulement** : statistiques descriptives ; pas d'intervalle de confiance ni de test
  inférentiel ; l'écart-type échantillon sur 5 points est fragile.
- **Un seul corpus** : `data/corpus_propre`, train 3,24 Mo (3 244 858 o) ; 8 000 pas = 33 Mo vus
  ≈ 10 époques ; val/test 180 224 o chacun.
- **Une seule recette** : un lr (1e-4), une architecture (142 M q28 RoPE 512, dim 896,
  expert-hidden 896, lot 8), 8 000 pas ; pas de balayage lr/archi/budget.
- **Entraînements CUDA anciens** : seeds issues de runs CUDA (seed 1 `CUDA_VISIBLE_DEVICES=0` ;
  seeds 2–3 GPU0 séquentielles ; seeds 4–5 GPU1/GPU0 lancées en parallèle), durées
  4 536–5 476 s ; noyaux CUDA possiblement variables, pas de rejeu bit-à-bit. La variabilité
  inter-graines inclut cette source d'environnement.
- **Pas de graine négative** : aucune graine dégradée volontairement ; les contrôles négatifs
  sont la permutation (graine 0) et les bras amont.
- **Une évaluation par checkpoint** : val deux fois, test une fois, courbe une fois ;
  l'incertitude du mètre sur 180 224 o (8 lots × 16 fenêtres) n'est pas quantifiée.
- **Mètre CUDA-only** : `work/n2ac/eval_longueurs.py --rope` n'est pas rejoué ici en CPU ; seuls
  les JSON de mesure et de courbe sont agrégés.
- **Portée** : PPL n'est pas lecture (règle du miroir) ; aucune généralisation 30B ; le seuil
  < 2,5 reste ouvert.
- **Traçabilité locale** : checkpoints (568 Mo chacun) et mètre vivent dans `work/` non suivi ;
  non rejouables sur un clone neuf ; la config est lue dans le sidecar `.pt.json` (le sha256
  épingle les poids, pas la config).
- **Versions** : seed 1 mesurée le 15/12 avec `porte-n2` v1, seeds 2–5 les 18–19/12 avec v2 ;
  mêmes paramètres de mètre dans les JSON (script `eval_longueurs.py --rope`, L 1 024, 8 lots ×
  16 fenêtres, canal fourni) ; v2 re-pinne la référence active (2,6835 / 2,7368) et ajoute
  `--archive` (diff `tools/porte-n2.sh` : commentaires seulement), mais JSON de versions
  différentes.
- **Nom de fichier** : le pré-enregistrement graines 2–3 est
  `work/nuit-1218/prereg-n2-seeds.md` (et non `prereg-n2-seeds23.md`, nom cité dans la commande).

## 6. Ce qui pourrait rendre cette fiche fausse

1. **Changement de mètre, de corpus ou de recette** : la comparabilité repose sur le même mètre
   RoPE L 1 024, le même corpus (sha256 val/test épinglés) et les mêmes hyperparamètres ; toute
   variation invaliderait le chiffre.
2. **n=5** : l'écart-type peut sous-estimer la variabilité réelle ; une graine rare sous 2,5
   n'est pas exclue par cette description (même si l'étendue observée 0,0086 en val est ~21×
   plus petite que le manque 0,1834).
3. **Config non épinglée** : l'architecture/lr sont lus dans le sidecar `.pt.json`, non couverts
   par le sha256 des poids ; un sidecar erroné passerait inaperçu si le mètre reste conforme.
4. **Entraînements CUDA non rejoués** : les noyaux, GPU et heures diffèrent (seeds 4–5
   simultanées sur deux GPU) ; les chiffres peuvent varier de quelques millièmes d'un run à
   l'autre.
5. **Incertitude du mètre** : non quantifiée sur les 180 224 o de val/test ; le seuil manque de
   0,1834, bien au-delà de l'étendue inter-graines observée, mais un biais de mètre de cette
   taille n'est pas testé ici.
6. **Fuite ou corpus modifié après mesure** : contrôles JSON et sha256 locaux conformes, mais
   `work/` et `data/` ne sont pas suivis ; un clone neuf ne rejoue pas les checkpoints.
7. **PPL n'est pas lecture** : même sous 2,5, le chiffre ne prouverait pas la restitution
   (règle du miroir).

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`rapport-n2-seeds-n5.md`](rapport-n2-seeds-n5.md) | cette fiche (chiffre, mesure, dispositif, contrôle négatif, risques, limites) |
| [`n2-seeds-n5.json`](n2-seeds-n5.json) | JSON strict `allow_nan=False` : 5 mesures, courbes, contrôles, statistiques n=5, limites, sources, sha256 |
| [`rapport-n2-porte-propre-142m.md`](rapport-n2-porte-propre-142m.md) | fiche amont de la référence seed 1 (2,6835 / 2,7368) |
| [`n2-porte-propre-142m.json`](n2-porte-propre-142m.json) | JSON amont seed 1 |
| [`../tools/porte-n2.sh`](../tools/porte-n2.sh) | la porte (mètre RoPE L 1 024, mode mesure sans seuil) |

Sources externes non modifiées : `work/nuit-1218/n2/mesure-142m_seed{2,3,4,5}.json`,
`work/nuit-1218/n2/courbe-142m_seed{2,3,4,5}.json`, `work/n2-clean-nuit/mesure-142m.json`,
`work/n2-clean-nuit/courbe-142m.json`, `work/nuit-1218/prereg-n2-seeds.md`,
`work/nuit-1218/prereg-n2-seeds45.md`. **Aucun fichier existant modifié, aucun `git add`,
aucun commit ; `en-cours`, `roadmap`, `AGENTS`, `journal` non touchés.**

Agrégation et validation (recalcul indépendant depuis les JSON sources) :

```bash
python3 - <<'PY'
import json, statistics as st
seeds = [1, 2, 3, 4, 5]
paths = {1: 'work/n2-clean-nuit/', 2: 'work/nuit-1218/n2/', 3: 'work/nuit-1218/n2/',
         4: 'work/nuit-1218/n2/', 5: 'work/nuit-1218/n2/'}
def m(s, name):
    if s == 1:
        f = paths[s] + ('mesure-142m.json' if name == 'mesure' else 'courbe-142m.json')
    else:
        f = paths[s] + ('mesure-142m_seed%d.json' if name == 'mesure' else 'courbe-142m_seed%d.json') % s
    return json.load(open(f))
# vérifie les statistiques publiées dans reports/n2-seeds-n5.json
out = json.load(open('reports/n2-seeds-n5.json'))
for key, vals in [
    ('val', [m(s, 'mesure')['mesures']['val'] for s in seeds]),
    ('test', [m(s, 'mesure')['mesures']['test'] for s in seeds]),
    ('L128', [m(s, 'courbe')['L128'] for s in seeds]),
    ('L256', [m(s, 'courbe')['L256'] for s in seeds]),
    ('L512', [m(s, 'courbe')['L512'] for s in seeds]),
    ('L1024', [m(s, 'courbe')['L1024'] for s in seeds]),
]:
    ref = out['statistiques']['val' if key == 'val' else 'test' if key == 'test' else 'courbe']
    ref = ref[key] if key in ('L128', 'L256', 'L512', 'L1024') else ref
    assert abs(ref['moyenne'] - st.mean(vals)) < 1e-6
    assert abs(ref['ecart_type_echantillon'] - st.stdev(vals)) < 1e-6
    assert ref['min'] == min(vals) and ref['max'] == max(vals)
    assert ref['etendue'] == round(max(vals)-min(vals), 6)
print('OK stats n=5, JSON strict relu, 0/5 < 2,5')
PY
```

## 8. Verdict et prochaine action

- **Verdict descriptif** : les 5 graines se tiennent entre **2,6834 et 2,6920** en val
  (moyenne **2,6864 ± 0,0039**) et **2,7198–2,7443** en test (moyenne **2,7346 ± 0,0092**) ;
  la variabilité inter-graines est faible et ne rapproche pas du seuil **< 2,5** (manque 0,1864
  en val, 0,2346 en test ; meilleur val 0,1834). Le résultat de la seed 1 **tient** sur les
  autres graines ; aucune graine ne ferme la porte.
- **Prochaine action** : ne pas empiler les graines sur ce corpus (effet graine ~0,004 en val
  contre 0,1834 de manque) ; suivre le levier nommé en amont — **corpus propre plus large**
  (3,24 Mo ≈ 10 époques).
- **Ligne proposée pour `en-cours` (non appliquée)** : « N2 142 M graines 1–5 (n=5) : val
  2,6864 ± 0,0039, test 2,7346 ± 0,0092, 0/5 < 2,5 (manque 0,1834) ; contrôles OK
  (déterminisme, permutation, test > val, corpus) ; variabilité faible ; prochain levier :
  corpus propre plus large. »
