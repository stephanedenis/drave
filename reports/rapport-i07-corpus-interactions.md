# I07 — Corpus et sondes : invariance 12/12, sonde format 0,3333 (fuite attrapée 1,0), classe 1,0 → mélangée 0,0

> **Ligne de roadmap** : I1.3 · **Date** : 2026-12-16 · **Verdict** : ✅ **le corpus et les sondes
> séparent le format du sens** — 12 documents neutres × 3 formats = 36 surfaces, **invariance
> 12/12**, **0 collision** ; **sonde de format 0,3333** (hasard 0,3333), **fuite injectée
> attrapée à 1,0** ; **sonde de classe 1,0**, **étiquettes mélangées 0,0** ; 12 actions ×
> 3 surfaces : **36/36** interprétations, **parité 12/12**, **refus 6/6**.
>
> **Dispositif** : CPU seul, bibliothèque standard, sans modèle ; corpus
> [`corpus_interactions.py`](../tools/interactions/corpus_interactions.py), sondes
> [`sondes.py`](../tools/interactions/sondes.py), tests
> [`test_corpus_interactions.py`](../tools/tests/interactions/test_corpus_interactions.py),
> porte [`porte-corpus-interactions.sh`](../tools/porte-corpus-interactions.sh), JSON brut
> [`i07-corpus-interactions.json`](i07-corpus-interactions.json). Fiche :
> [`I07-corpus-sondes.md`](../docs/pilotage/backlog/I07-corpus-sondes.md).

## Ce qui est mesuré

| mesure | résultat | conditions |
|---|---:|---|
| corpus formats | 12 docs × 3 formats = **36** surfaces | documents construits par le code, deux classes lexicales |
| paires équivalentes | **12/12** | même document dans 3 formats → même empreinte |
| collisions négatives | **0** | 12 corps distincts → 12 empreintes distinctes |
| **sonde de format** (corps → format) | **0,3333** | Naïve Bayes, découpage **par document** (8 train / 4 test) |
| **sonde format avec fuite** (contrôle négatif) | **1,0** | format injecté dans le corps : la sonde **l'attrape** |
| **sonde de classe** (corps → classe) | **1,0** | même features, même découpage |
| **sonde de classe, étiquettes mélangées** | **0,0** | classes inversées côté train : la sonde chute |
| corpus actions | 12 actions × 3 surfaces = **36** | 4 morpion, 4 maths, 4 traduction |
| interprétations | **36/36** | commande console, requête HTTP, événement UI |
| parité actions | **12/12** | même action → même empreinte |
| refus actions | **6/6** | verbe, cible, paramètre, mode, format, JSON |

**Pourquoi ces contrôles comptent.** Une sonde de format qui réussirait sur un corps qui ne
contient pas le format signalerait une fuite ; ici elle est **exactement au hasard**, et le
contrôle négatif montre qu'elle **réussit** dès qu'on injecte le format dans le corps. La sonde
de classe, elle, réussit sur le sens et **s'effondre** quand les étiquettes sont mélangées : le
corps porte bien l'information sémantique, pas le format. Le corpus et les sondes sont
déterministes (`corpus_deterministe`).

## Les contrôles négatifs

- **format injecté dans le corps** → sonde de format **1,0** (le contrôle attrape la fuite) ;
- **étiquettes de classe inversées** → sonde de classe **0,0** (chute de 1,0) ;
- **paires négatives** : 0 collision entre les 12 corps distincts ;
- **actions** : verbes/cibles/paramètres/formats invalides → refus nommés (6/6) ;
- **découpage par document** : un document n'est jamais à la fois dans le train et le test.

## Ce qui pourrait le rendre faux

- **corpus synthétique** : 12 documents construits, deux classes lexicales volontairement
  distinctes, trois formats pilotes. Ce n'est pas un corpus de documents réels ; le succès de la
  sonde de classe mesure la séparation lexicale du corpus, pas la qualité d'un modèle.
- **sonde Naïve Bayes** : une sonde plus puissante ou un corpus déséquilibré par format pourrait
  changer les chiffres ; le découpage par document et l'équilibre 3 formats sont la garde.
- **le contrôle « fuite » injecte le format dans le corps** comme une clé `_format_injecte` ;
  c'est un test de la sonde, pas une fuite du système réel.
- **12 actions** : 3 capacités pilotes ; la couverture d'actions réelles reste à faire.

## Limites nommées

- Pas de gold humain tenu à l'écart ici : le corpus est engendré par le code ; le « tenu à
  l'écart » est le split par document (8/4) et les contrôles négatifs.
- Trois formats, trois surfaces d'action : les autres formats (tableau, diagramme, audio,
  vision) viendront avec leurs codecs.
- Les sondes mesurent la séparation, pas la qualité linguistique.

## Reproduire

```bash
bash tools/porte-corpus-interactions.sh
python3 -m tools.interactions.corpus_interactions --mesure reports/i07-corpus-interactions.json
```

## Fichiers

- [`tools/interactions/corpus_interactions.py`](../tools/interactions/corpus_interactions.py) — corpus, sondes, mesure.
- [`tools/interactions/sondes.py`](../tools/interactions/sondes.py) — Naïve Bayes déterministe.
- [`tools/tests/interactions/test_corpus_interactions.py`](../tools/tests/interactions/test_corpus_interactions.py) — 2 tests.
- [`tools/porte-corpus-interactions.sh`](../tools/porte-corpus-interactions.sh) — porte I07.
