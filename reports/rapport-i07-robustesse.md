# I07 robustesse (A3) — 60 documents, 3 classes, 5 folds : sonde format 0,3333, classe 1,0 → mélangée 0,0

> **Ligne de roadmap** : I1.3 · **Date** : 2026-12-16 · **Verdict** : ✅ **les contrôles de I07
> tiennent sur un corpus élargi** — **60 documents** (3 classes équilibrées de 20, 5 folds
> stratifiés de 12) × 3 formats = **180 surfaces** ; **invariance 60/60**, **0 collision** ;
> sur les **5 folds** : sonde de format **0,3333** partout (hasard 0,3333), **fuite injectée
> 1,0** (min 1,0), sonde de classe **1,0** (min 1,0), **étiquettes tournées 0,0** (max 0,0) ;
> actions 12 × 3 surfaces : **36/36**, parité **12/12**.
>
> **Dispositif** : CPU seul, bibliothèque standard, sans modèle ; extension de
> [`corpus_interactions.py`](../tools/interactions/corpus_interactions.py), seuils
> **pré-enregistrés** dans `SEUILS_ROBUSTESSE` (`format_max ≤ 0,45`, `classe_min ≥ 0,85`,
> `melangee_max ≤ 0,50`, `fuite_min ≥ 0,90`, `chute_min ≥ 0,40`) ; tests
> [`test_i07_robustesse.py`](../tools/tests/interactions/test_i07_robustesse.py), porte
> [`porte-i07-robustesse.sh`](../tools/porte-i07-robustesse.sh), JSON brut
> [`i07-robustesse.json`](i07-robustesse.json). Fiche :
> [`I07-corpus-sondes.md`](../docs/pilotage/backlog/I07-corpus-sondes.md).

## Ce qui est mesuré

| mesure | résultat | conditions |
|---|---:|---|
| corpus | **60** docs, **3** classes (A/B/C, 20 chacune), **5** folds (12 test/fold) | documents construits par le code, vocabulaires distincts |
| invariance multi-formats | **60/60** | 60 docs × 3 formats → même empreinte |
| collisions | **0** | 60 corps distincts → 60 empreintes |
| **sonde de format** (corps → format) | **0,3333** sur les 5 folds (max 0,3333) | Naïve Bayes, découpage par fold stratifié |
| **sonde format, fuite injectée** | **1,0** (min 1,0) | format injecté dans le corps : la sonde l'attrape |
| **sonde de classe** (corps → classe) | **1,0** (min 1,0) | 3 classes, features du corps seul |
| **sonde de classe, étiquettes tournées** | **0,0** (max 0,0) | rotation cyclique des classes côté train |
| actions (reprises de I07) | **36/36**, parité **12/12** | 12 actions × 3 surfaces |

**Pourquoi les folds.** Chaque fold est stratifié (4 documents de chaque classe dans le test,
16 en train) ; le découpage est **par document**, jamais par format, pour que la sonde de format
ne mesure pas la mémorisation. Les seuils ont été écrits **avant** la mesure dans
`SEUILS_ROBUSTESSE` ; les 6 contrôles sont vrais (format au hasard, fuite attrapée, classe
réussit, mélangée chute, invariance complète, aucune collision).

## Les contrôles négatifs

- **format injecté dans le corps** → sonde de format **1,0** (le contrôle attrape la fuite) ;
- **classes tournées côté train** → sonde de classe **0,0** (chute de 1,0) ;
- **paires négatives** : 0 collision entre 60 corps distincts ;
- **actions** : 12 actions × 3 surfaces, 36/36, parité 12/12 ;
- **seuils pré-enregistrés** : tout écart au-delà des seuils ferait échouer la porte.

## Ce qui pourrait le rendre faux

- **corpus synthétique** : 60 documents construits, 3 vocabulaires distincts de 6 mots ;
  le succès de la sonde de classe mesure la séparation lexicale du corpus, pas la qualité
  d'un modèle ou d'un texte réel.
- **sonde Naïve Bayes** : une sonde plus puissante ou un corpus déséquilibré par format
  pourrait changer les chiffres ; l'équilibre 3 formats et le découpage par fold sont la garde.
- **trois formats pilotes** : les conclusions ne portent pas sur des formats non testés.
- **petit vocabulaire** : chaque classe a 6 mots ; le corpus ne teste pas la morphologie ni
  les ambiguïtés lexicales.

## Limites nommées

- Le corpus reste **engendré par le code** ; pas de gold humain tenu à l'écart ici (le
  découpage est le fold, le contrôle négatif est l'injection/rotation).
- La sonde de format suppose que le même corps existe dans les 3 formats (c'est le contrat
  testé) ; un format qui ne serait pas rendu par le codec ne serait pas couvert.
- 5 folds, 60 documents : un ordre de grandeur de robustesse, pas une preuve statistique.

## Reproduire

```bash
bash tools/porte-i07-robustesse.sh
python3 -m tools.interactions.corpus_interactions --mesure-robustesse reports/i07-robustesse.json
```

## Fichiers

- [`tools/interactions/corpus_interactions.py`](../tools/interactions/corpus_interactions.py) — corpus robuste, folds, seuils.
- [`tools/tests/interactions/test_i07_robustesse.py`](../tools/tests/interactions/test_i07_robustesse.py) — 3 tests.
- [`tools/porte-i07-robustesse.sh`](../tools/porte-i07-robustesse.sh) — porte A3/I07.
