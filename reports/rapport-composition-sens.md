# La composition exécutée — un texte traverse les trois mondes

> **Ligne de roadmap** : **N6.6e** (les trois mondes) · **Date** : 2026-11-28
> **Verdict** : ✅ **la composition n'est plus seulement spécifiée : elle s'exécute.** Sur 3 articles
> de la DUDH, le pipeline **M → F → N** produit le corps exact (produit de premiers, hash), les
> degrés et le statut Ł3 (τ_haut = 0,01), et la **porte** valide le document : **8/8 contrôles** —
> tous les documents sont **valides** et **cohérents**, le mélange donne le **même produit** et un
> **hash différent**, la **corruption est refusée** (`RSN_HASH`), et le non-sens a un `inconnu` ≥ 0,9
> et un produit différent.
> **Dispositif** : `tools/compose_sens.py` ; le décomposeur à graphe de Panini (7 542 mots) comme
> instrument de surface ; le corps/annotation de `rsn_atomes.py` ; le codec `rsn_codec.py` (encodeur +
> vérificateur) ; τ_haut **0,01** (calibré, [fiche](rapport-flou-calibration.md)).
> **Contrôles** : mélange (sac/hash/degrés), corruption du document, non-sens, et la cohérence
> interne (atomes du corps ⊆ degrés, produit et hash recalculés, statuts conformes).
> **Ce qui pourrait le rendre faux** : l'instrument est le **décomposeur**, pas le chef `v14` du
> natif (N6.3b3) ; la composition est **outillée**, pas encore exécutée par le **moteur DRVM** ; le
> corpus est de 3 articles anglais ; les niveaux sont heuristiques.
> **JSON** : [`composition-sens.json`](composition-sens.json) · **Outil** :
> [`../tools/compose_sens.py`](../tools/compose_sens.py) · **Banc** :
> [`rapport-banc-trois-mondes.md`](rapport-banc-trois-mondes.md).

## 1. Le pipeline

| étape | ce qu'elle fait | la garantie | le contrôle |
|---|---|---|---|
| **M — le mathématique** | le corps exact : les comptes d'atomes, l'ordre (un atome par token), les niveaux ; le **produit de premiers** et le **hash** | identité exacte | le produit et le hash sont **recalculés** et comparés |
| **F — le flou** | les **degrés** V14 (annotation), l'**inconnu** (couverture), le **statut Ł3** (τ_haut = 0,01) | degrés, ambiguïté, inconnu | les statuts sont conformes à la règle τ/coverage |
| **N — le neuronal** | l'instrument qui lit la surface (le décomposeur) et la **porte** qui vérifie le document (le codec) | prédire, couvrir l'ouvert | la porte refuse un document corrompu |

**L'ordre d'exécution** : le corps d'abord (M), l'annotation ensuite (F), la validation à la fin
(N). C'est l'ordre des garanties : l'exact avant le flou, le flou avant la porte.

## 2. Les résultats

| art | jetons | atomes | vrai | inconnu | faux | inconnu (couverture) | produit (ch.) | cohérent | mélange : sac = / hash ≠ | corruption refusée |
|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|:---:|
| 1 | 30 | 7 | 12 | 1 | 1 | 0,000 | 11 | oui | oui / oui | oui |
| 2 | 77 | 8 | 11 | 3 | 0 | 0,214 | 32 | oui | oui / oui | oui |
| 3 | 12 | 3 | 9 | 5 | 0 | 0,500 | 4 | oui | oui / oui | oui |

**Les statuts sont la partie neuve.** Sur l'article 1 (couverture parfaite), **12 atomes sont
`vrai`**, **1 `inconnu`** (un degré faible, 0 < v < τ) et **1 `faux`** (degré nul, couverture
complète). Sur l'article 3 (couverture 0,5), **5 atomes sont `inconnu`** — l'absence n'est pas
certifiée : c'est la règle mesurée ([flou-calibration](rapport-flou-calibration.md) : l'absence ne se
certifie pas).

## 3. Les contrôles — 8/8

| contrôle | résultat |
|---|---|
| tous les documents **cohérents** (produit, hash, atomes ⊆ degrés, statuts) | **oui** (3/3) |
| tous les documents **valides** (le codec) | **oui** (3/3) |
| le mélange : **même produit** | **oui** (3/3) |
| le mélange : **hash différent** | **oui** (3/3) |
| le mélange : **mêmes degrés** (le sac) | **oui** (3/3) |
| la **corruption** refusée (`RSN_HASH`) | **oui** (3/3) |
| le non-sens : `inconnu` ≥ 0,9 | **oui** (3/3) |
| le non-sens : produit différent | **oui** (3/3) |

## 4. Ce que cela change

Le [banc à trois colonnes](rapport-banc-trois-mondes.md) disait la pièce manquante : « la composition
n'est pas exécutée ». Elle l'est désormais, **au niveau de l'outil** : un texte entre, un document
RSN sort, validé, avec ses deux identités, ses degrés et ses statuts. Ce n'est pas encore le
**moteur DRVM** qui exécute les blocs (N6.6f), mais c'est la chaîne complète **exécutée** et
**contrôlée**.

**La leçon pour le natif** : le pipeline n'a besoin ni de chef ni de modèle — il a besoin de
l'instrument (le décomposeur) et du codec. Le natif n'entre dans cette chaîne qu'au moment où son
chef `v14` remplacera l'instrument (N6.3b3). C'est **pourquoi** N6.3b (le chef négatif) ne bloque pas
la composition : la composition sait déjà tourner **sans** lui.

## 5. Ce qui pourrait rendre cette fiche fausse

1. **L'instrument est le décomposeur**, pas le modèle natif : la composition exécute le **contrat**,
   pas l'intégration du modèle. Le chef `v14` (N6.3b3) n'est pas dans cette chaîne.
2. **La composition est outillée, pas dans le moteur** : le codec valide, mais le moteur DRVM
   n'exécute pas les blocs `identite`/`flou` (N6.6f). La porte `porte-rsn` est dans le moteur ; les
   blocs, non.
3. **3 articles anglais**, un seul genre, une seule époque. Les statuts (12/1/1, 11/3/0, 9/5/0) sont
   des exemples, pas une distribution.
4. **Les niveaux sont heuristiques** (`l2_syntax`), et ils entrent dans le hash : un rôle instable
   change l'identité ordonnée.
5. **Le non-sens** est un mélange de caractères : son `inconnu` élevé est attendu, mais il ne teste
   pas la sémantique — il teste la couverture.

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/compose_sens.py`](../tools/compose_sens.py) | le pipeline M → F → N, la cohérence, les 8 contrôles |
| [`composition-sens.json`](composition-sens.json) | les 3 textes, les identités, les statuts, les contrôles |
| [`rapport-rsn-atomes.md`](rapport-rsn-atomes.md) · [`rapport-flou-calibration.md`](rapport-flou-calibration.md) · [`rapport-format-rsn.md`](rapport-format-rsn.md) · [`rapport-porte-rsn.md`](rapport-porte-rsn.md) | les pièces |
| [`../docs/theorie/trois-mondes.md`](../docs/theorie/trois-mondes.md) | la théorie (le contrat, N6) |

Reproduction :

```bash
python3 tools/compose_sens.py --articles 3
```

## 7. Verdict

- **La composition s'exécute** : un texte → le corps exact, les degrés, les statuts, la validation.
- **8/8 contrôles** : le sac tient, l'ordre change, la corruption est refusée, le non-sens est
  inconnu.
- **La règle mesurée est appliquée** : `vrai` au-dessus de τ = 0,01 ; l'absence n'est pas certifiée
  quand la couverture est trouée.
- **Ce qui reste** : le moteur exécute les blocs (N6.6f), et le chef `v14` remplace l'instrument
  (N6.3b3).
