# Le lexique V14 français élargi — 30 000 paires, la couverture passe à 90 %

> **Ligne de roadmap** : **N6.3c** (les trois mondes) · **Date** : 2026-11-27
> **Verdict** : ✅ **le corpus plus grand paie, et pas qu'un peu.** Sur **30 000** paires FR/EN
> extraites du TMX OpenSubtitles et **filtrées** (43,9 % de paires gardées), le lexique apprend
> **22 999** mots ; sur **2 000** paires tenues à l'écart, la corrélation **centrée** monte à
> **+0,346** (contre +0,209 à 1 000 paires), la **couverture** à **90,4 %** (contre 57,4 %), le
> **MRR** à **0,0094** contre **0,0041** de hasard (2,3×, contre 1,5×), et **p = 0,010** (100
> permutations). ⚠️ **Mais la lisibilité baisse** : les mots les plus forts sont des **noms**
> (`osborne`, `mado`, `niki`) — le grand corpus achète la **statistique**, pas le **sens**.
> **Dispositif** : `tools/extraire_tmx.py` (filtre : 3–40 mots, ≥ 2 mots vides par langue, recouvrement
> de 3-grammes < 0,6, rapport de longueur 0,4–2,5) ; la cible reste la signature V14 **anglaise**
> (décomposeur à graphe) ; le lexique est le **centroïde centré** ; découpage **par paire**
> (28 000 / 2 000) ; **100** permutations de l'appariement.
> **Contrôles négatifs** : permutation de l'appariement (p = 0,010, nul 0,0042 ± 0,0004), hasard du
> retrieval (1/2 000), et le lexique de 1 000 paires comme référence (même protocole).
> **Ce qui pourrait le rendre faux** : le corpus est **parlé**, le filtre garde 43,9 %, le centroïde
> mesure la co-occurrence, les **noms propres** dominent les extrêmes, et le lexique de 6 Mo n'est pas
> versionné. Voir § 5.
> **JSON** : [`v14-francais-30k.json`](v14-francais-30k.json) · **Lexique** :
> `work/nuit-27-11/v14-lexique-fr-30k.json` (6,0 Mo, hors dépôt) · **Outil** :
> [`../tools/v14_francais.py`](../tools/v14_francais.py) ·
> [`../tools/extraire_tmx.py`](../tools/extraire_tmx.py).

## 1. La question

Le lexique de 1 000 paires ([fiche](rapport-v14-francais.md)) plafonnait à **57,4 %** de couverture :
43 % des mots de test n'avaient pas de centroïde. La question est simple : **un corpus plus grand
achète-t-il la couverture, et le signal suit-il ?**

## 2. Le dispositif

| pièce | choix |
|---|---|
| **source** | `data/opensubtitles/en-fr.tmx.gz` (6,2 Go décompressés), extrait par `tools/extraire_tmx.py` |
| **filtre** | 3–40 mots ; ≥ 2 mots vides par langue ; recouvrement 3-grammes < 0,6 ; rapport de longueur 0,4–2,5 |
| **gardées** | **30 000** paires (43,9 % des vues au test de 2 000) |
| **découpage** | 28 000 entraînent, **2 000** testent (par paire) |
| **cible** | signature V14 **anglaise** (décomposeur à graphe, 7 542 mots) |
| **lexique** | centroïde **centré** `L[w] = moyenne(Y_a − Ȳ)` |
| **inférence** | **100** permutations de l'appariement |

## 3. Le résultat

| mesure | 1 000 paires | **30 000 paires** | lecture |
|---|---:|---:|---|
| corrélation **centrée** | +0,209 | **+0,346** | **+65 %** |
| **couverture** | 57,4 % | **90,4 %** | la grande victoire |
| **MRR** | 0,0439 | 0,0094 | (le test change de taille) |
| MRR / hasard | 1,49× | **2,29×** | le signal relatif progresse |
| **p** (permutation) | 0,013 (300) | **0,010** (100) | significatif |
| lexique | 2 265 mots | **22 999 mots** | ×10 |

**Trois lectures.**

1. **La couverture est le gain principal** : 90,4 % des mots de test ont un centroïde. Le silence des
   43 % de mots hors lexique — le trou de la fiche précédente — est presque refermé.
2. **Le signal progresse** : corrélation +0,35, MRR 2,3× le hasard, p = 0,010. Ce n'est plus un
   signal marginal ; c'est une **annotation** utilisable (pas une identité).
3. **La lisibilité recule** : les top mots du grand corpus sont des **noms** (`osborne`, `mado`,
   `niki`, `adorno`) et des mots de plateau (`grotexes`, `anastomose`). Le corpus de 1 000 paires,
   cohérent (une série), donnait `demain`, `hier`, `semaine` pour ⧖. Le grand corpus **dilue** la
   sémantique dans la co-occurrence : un mot qui apparaît dans trois paires porte la déviation de ces
   paires, et un nom propre est un excellent marqueur de paire.

## 4. Les contrôles

| contrôle | résultat |
|---|---|
| permutation de l'appariement (100) | p = **0,010** ; nul 0,0042 ± 0,0004 |
| hasard du retrieval (2 000) | 0,0041 ; observé 0,0094 (**2,3×**) |
| référence 1 000 paires, même protocole | corr 0,209, couverture 0,574, MRR 0,0439 |
| couverture | 0,904 (le calcul direct, pas une estimation) |

## 5. Ce qui pourrait rendre cette fiche fausse

1. **Le corpus est parlé et bruité.** Le filtre garde 43,9 % ; il élimine les paires copiées et les
   mauvaises langues, pas les erreurs de traduction. Le bruit entre dans la cible.
2. **Le filtre est un choix.** Un autre seuil (recouvrement 0,5, longueur 3–30) changerait la
   couverture et le signal ; le filtre est écrit et reproductible, mais il n'est pas neutre.
3. **Les noms propres dominent.** La tokenisation met tout en minuscules ; `osborne` et `mado` sont
   des noms, et ils portent des déviations fortes. Une pondération **IDF** ou un filtre de noms
   (majuscule d'origine, fréquence) est la prochaine étape.
4. **Le centroïde mesure la co-occurrence.** Ce n'est pas le sens du mot ; un mot fréquent dans des
   paires diverses s'approche de zéro, un mot rare porte une paire. Le filtre `fréquence ≥ 3` limite
   le bruit, il ne l'élimine pas.
5. **Le lexique n'est pas versionné** (6,0 Mo) : il vit dans `work/`, et le JSON de résultat (2 Ko)
   dans `reports/`. Un clone ne le contient pas ; le script le reconstruit en ~12 min.
6. **Un seul découpage** (graine 0). 100 permutations, mais un seul split ; 5 folds donneraient une
   estimation plus stable.

## 6. Ce que cela change pour la suite

| action | pourquoi | mesure |
|---|---|---|
| **N6.3b — le chef `v14`** | la cible est là ; l'état du natif la porte-t-il ? | ridge `z(FR) → v14(EN)` sur 2 000 paires (en cours) |
| **N6.3e — la pondération IDF** | les noms dominent | la corrélation et la lisibilité des top mots |
| **N6.3d — le corpus littéraire** | Verne est aligné, un autre genre | le même protocole |
| **N6.3f — le lexique versionné** | 6 Mo hors dépôt | un codec (quantifié, sparse) et un sha256 |

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/extraire_tmx.py`](../tools/extraire_tmx.py) | l'extraction filtrée du TMX |
| [`../tools/v14_francais.py`](../tools/v14_francais.py) | le lexique, le découpage, la permutation |
| [`v14-francais-30k.json`](v14-francais-30k.json) | les mesures et les top mots |
| `work/nuit-27-11/v14-lexique-fr-30k.json` | les 22 999 mots × 14 atomes (6,0 Mo, hors dépôt) |
| [`rapport-v14-francais.md`](rapport-v14-francais.md) | la référence 1 000 paires |

Reproduction :

```bash
python3 tools/extraire_tmx.py --paires 30000 --sortie work/nuit-27-11/paires-30k.json
python3 tools/v14_francais.py --source work/nuit-27-11/paires-30k.json --paires 30000 \
        --test 2000 --permutations 100 --json reports/v14-francais-30k.json \
        --lexique work/nuit-27-11/v14-lexique-fr-30k.json
```

## 8 bis. N6.3e — le ridge : le retrieval triple

Le centroïde est une **moyenne** : il ignore les corrélations entre mots. Une régression **ridge
sparse** sur les comptes de mots (`lsqr`, λ = 1), sur le **même** découpage et le **même** test :

| méthode | corr. centrée | MRR |
|---|---:|---:|
| centroïde | +0,346 | 0,0094 |
| **ridge** | **+0,342** | **0,0288** |

**La corrélation du profil est la même ; le retrieval triple** (0,0094 → 0,0288, soit **7×** le
hasard 0,0041). Le ridge exploite les mots corrélés que le centroïde moyenne. C'est le nouveau
plafond de l'instrument — et il rend le chef du natif (`mots`, 0,0190) encore plus loin du lexique
(0,0288).

**Limites** : le ridge n'a pas encore son contrôle par permutation (le centroïde a p = 0,010) ; λ = 1
n'est pas réglé ; et il est moins **interprétable** que le centroïde (les poids sont répartis).

## 8. Verdict

- **Le corpus plus grand paie** : couverture **57 → 90 %**, corrélation **0,21 → 0,35**, MRR
  **1,5× → 2,3×** le hasard, **p = 0,010**.
- **Il paie en statistique, pas en sens** : les top mots sont des noms ; la lisibilité du petit
  corpus (⧖ = `demain`, `hier`, `semaine`) est perdue.
- **Le ridge porte le retrieval à 0,0288** (3× le centroïde) : c'est le nouveau plafond de
  l'instrument, et le chef du natif (0,0190) en est plus loin.
- **La prochaine mesure est la pondération IDF** (ou un filtre de noms), et **le chef `v14`** en
  cours : c'est lui qui dira si l'état du natif porte cette cible.
