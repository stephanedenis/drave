# I09 — Ports natifs multi-surfaces (partiel) : A/B négatif écrit, classique conservé, φ invariant 12/12

> **Ligne de roadmap** : I3.1 · **Date** : 2026-12-16 · **Verdict** : ⚠️ **contrat des ports
> et banc A/B livrés ; négatif écrit** — sur trois tâches, le **classique** reste :
> N1 format **1,0 vs 1,0** (égalité), N2 classe **1,0 vs 1,0** (égalité), N3 politique
> **1,0 vs 0,4** (le neuronal perd) ; **φ(RSN) invariant au format 12/12** ; **4/4** refus de
> port (non entraîné / hors domaine `D`). **`drave-n0` n'est pas entraîné ici** (`torch`
> absent de la machine) : le port neuronal est une **référence numpy** (softmax linéaire) qui
> sert à mesurer l'A/B, pas à remplacer le natif.
>
> **Dispositif** : CPU seul, numpy (déjà dans le dépôt), aucun GPU ; module
> [`natif_multisurface.py`](../tools/interactions/natif_multisurface.py), tests
> [`test_natif_multisurface.py`](../tools/tests/interactions/test_natif_multisurface.py),
> porte [`porte-natif-multisurface.sh`](../tools/porte-natif-multisurface.sh), JSON brut
> [`i09-natifs-multisurfaces.json`](i09-natifs-multisurfaces.json). Fiche :
> [`I09-natifs-multisurfaces.md`](../docs/pilotage/backlog/I09-natifs-multisurfaces.md).

**17/12** : voir [`rapport-i09-drave-n0.md`](rapport-i09-drave-n0.md) — `drave-n0` MLP numpy entraîné, A/B négatif écrit (N1/N2 égalité 1,0 ; N3 0,1667 vs minimax 1,0), split disjoint 8/2/2, contrôles négatifs, φ 12/12 ; I09 clos par le négatif (limites : `torch`/B13-T15 absents, tête hors DRVM).

## Ce qui est mesuré

| tâche | classique | port neuronal (référence numpy) | verdict |
|---|---:|---:|---|
| **N1 — surface → format** (24 test) | **1,0** (`F.detecte`) | **1,0** | égalité → **classique** |
| **N2 — corps → classe** (4 test) | **1,0** (Naïve Bayes) | **1,0** (softmax linéaire) | égalité → **classique** |
| **N3 — état → coup** (10 test) | **1,0** (minimax exact) | **0,4** (softmax linéaire) | négatif → **classique** |

| autre mesure | résultat | conditions |
|---|---:|---|
| **φ(RSN) invariant au format** | **12/12** | 12 documents dans 6 formats → même vecteur (le corps seul est lu) |
| refus de port | **4/4** | N2 non entraîné, N3 non entraîné, N2 hors tâche, N3 hors action → `PORT_NON_ENTRAINE` / `HORS_DOMAINE` |
| `drave-n0` entraîné | **non** | `torch` absent ; le rapport le déclare au lieu de le simuler |

**La règle A/B.** Le port neuronal ne remplace le classique que s'il **bat** ; sinon le
négatif est écrit et le classique reste. Sur ce banc, le classique atteint déjà 1,0 sur les
trois tâches : le port neuronal ne peut pas le battre (et perd franchement sur la politique
de jeu). C'est le résultat honnête, pas un échec du contrat : le **contrat des ports** (N1
par surface, N2 plongement `φ(RSN)`, N3 politique d'action, domaine `D`, refus nommés) est
prêt pour un **vrai** modèle natif.

## Les contrôles négatifs

- **port non entraîné** → `PORT_NON_ENTRAINE` (N2, N3) ;
- **hors domaine `D`** (tâche ou action inconnue) → `HORS_DOMAINE` ;
- **ε de comparaison** : égalité (1,0 = 1,0) → `gagnant = classique`, jamais `neuronal` ;
- **`drave-n0` non entraîné** : le JSON porte `port_natif_reel.entraine = false` et la raison
  (`torch` absent) ; la porte échoue si on le déclare entraîné sans mesure ;
- **φ(RSN)** : un port qui lirait l'annotation/le format verrait 3 vecteurs différents ; ici
  12/12 sont identiques ;
- **N3** : le classique exact 1,0 est conservé ; le neuronal 0,4 est rejeté.

## Ce qui pourrait le rendre faux

- **le port neuronal est une référence numpy**, pas `drave-n0` : le verdict « le natif ne bat
  pas » n'est pas établi — c'est « un softmax linéaire numpy ne bat pas, et `drave-n0` n'a pas
  pu être entraîné faute de `torch` ». Une fois `torch` et le corpus/gold disponibles, il
  faudra rejouer le même banc avec le vrai modèle natif (mêmes ports, même règle A/B).
- **corpus synthétique** : 12 documents, 4 test pour N2, 10 positions test pour N3 ; les
  chiffres sont des ordres de grandeur de contrat, pas des généralisations.
- **N1/N2 égalité à 1,0** : les tâches sont faciles ; un corpus plus dur pourrait départager
  le classique et le neuronal.
- **N3** : 40 positions tirées par playouts aléatoires (graines fixes), étiquetées par
  minimax ; ce n'est pas une politique apprise sur des parties humaines.

## Limites nommées

- **I09 est partiel** : le contrat et l'A/B sont mesurés ; le **modèle natif réel**
  (`drave-n0` / DRVM) n'est ni entraîné ni branché ici (torch absent, pas de checkpoint
  compatible, N5 gelé par choix). N3 reste classique.
- Pas de port N2 appris par le modèle natif ; φ est un sac-de-mots normalisé (numpy), pas un
  plongement entraîné.
- Pas de routage par domaine `D` branché sur `modules.py` ici : les ports vérifient leur
  propre domaine (contrat local).

## Reproduire

```bash
bash tools/porte-natif-multisurface.sh
python3 -m tools.interactions.natif_multisurface --mesure reports/i09-natifs-multisurfaces.json
```

## Fichiers

- [`tools/interactions/natif_multisurface.py`](../tools/interactions/natif_multisurface.py) — ports, softmax numpy, banc A/B.
- [`tools/tests/interactions/test_natif_multisurface.py`](../tools/tests/interactions/test_natif_multisurface.py) — 2 tests.
- [`tools/porte-natif-multisurface.sh`](../tools/porte-natif-multisurface.sh) — porte I09 (partielle).
