# N1 — la surface réelle : encodeur 64/64 déterministe, décodeur 61/64, miroir exact **28/64** (négatif nommé) ; la fuite de surface reste

> **Ligne de roadmap** : **N** (modèle natif à trois niveaux, N1 surface) · **Date** : 2026-12-15
> **Verdict** : ⚠️ **N1 est fonctionnel en entrée (encodeur + refus), partiel en sortie** —
> sur **64 phrases réelles** (59 fr + 5 en : gold-analyseur 61 dédupliqué + 5 en du gold v2), le
> **déterminisme est 64/64** (même empreinte `29a82cd1271a0c6f…` aux deux exécutions), le décodeur
> rend **61/64** phrases (0,9531), mais le **miroir exact du texte naturel échoue : 28/64**
> (0,4375) des corps canoniques et **27/64** (0,4219) des empreintes brutes. L'**invariance**
> sur 11 groupes de paraphrases est **5/11** (0,4545) pour le corps canonique et **8/11**
> (0,7273) pour la décision (cadre + rôles). Les **contrôles négatifs** tombent : rôles permutés
> → **0/61** de miroir et **0/11** d'invariance ; textes vides **4/4** refusés ; RSN corrompue
> **7/7** détectée. **La non-fuite n'est pas acquise** : le corps brut porte la langue dans
> **2 438/2 438** candidats (100 %) et le texte source dans **64/64** phrases ; retirer la langue
> ramène **0/2 438** mais **0,9000** des tokens source restent dans le corps canonique et la
> reconstruction par les faits `graphème` est exacte **64/64**.
> **Dispositif** : [`../tools/n1_surface.py`](../tools/n1_surface.py) (encodeur
> `Heuristique` + rôles v3 → `rsn.depuis_annotation` ; décodeur canonique des seules
> prédications, sans lire `Annotation.texte` ; `normaliser_rsn` ; banc 64 phrases) ;
> `tools/tests/test_n1_surface.py` (**7/7**) ; résultats [`n1-surface.json`](n1-surface.json).
> **Contrôles** : vide 4/4 (0 candidat, statut `refus`) ; RSN corrompue 7/7 (inspection +
> décodeur) ; rôles permutés → miroir 0/61 et invariance 0/11 ; deux exécutions identiques.
> **Ce qui pourrait le rendre faux** : les 11 groupes de paraphrases sont **construits à la
> main** (pas un gold) ; dépendance au vocabulaire fermé des règles et à la v3 ; « décision » =
> cadre + rôles, proxy grossier (8/11 dont 3 corps différents) ; 2 doublons du gold S
> dédupliqués ; le miroir teste le texte naturel re-parsé, pas une sémantique de référence.
> **Limites** : le décodeur sémantique est **lossy** (jetons hors prédication, verbes sans
> attachement, ponctuation interne, faits de surface absents) ; la RSN v1 est un **quotient
> avec spans/formes** et stocke `langue` et des faits `graphème`/`mot`/`pos` qui contiennent le
> texte source ; pas de lemmatisation → paraphrases lexicales et passif ne convergent pas ;
> 3/64 non rendues (`Une belle maison.`, `La ferme.`, `Don't forget to bring your passport.`).
> **JSON** : [`n1-surface.json`](n1-surface.json) · **Fiche du modèle** :
> [`rapport-modele-natif-3-niveaux.md`](rapport-modele-natif-3-niveaux.md).

## 1. Les chiffres

| mesure | valeur | total | taux |
|---|---:|---:|---:|
| déterminisme de l'encodeur (2 exécutions) | 64 | 64 | **1,0000** |
| phrases rendues par le décodeur | 61 | 64 | 0,9531 |
| **miroir : corps canonique égal** | **28** | **64** | **0,4375** |
| miroir : empreinte brute égale | 27 | 64 | 0,4219 |
| invariance : même corps canonique | 5 | 11 | 0,4545 |
| invariance : même décision (cadre + rôles) | 8 | 11 | 0,7273 |
| non-fuite : langue dans le corps **brut** | 2 438 | 2 438 | **1,0000** |
| non-fuite : langue après `normaliser_rsn` | 0 | 2 438 | 0,0000 |
| texte source dans un corps (brut) | 64 | 64 | 1,0000 |
| reconstruction exacte par les faits `graphème` | 64 | 64 | 1,0000 |
| tokens source retrouvés dans le corps canonique | 360 | 400 | 0,9000 |

**Contrôles négatifs** : vide **4/4** refusé (0 candidat, `refus`, décodeur vide) ; RSN corrompue
**7/7** détectée (`forme_manquante`, `role_inconnu`, `cible_non_dict`, `type_inconnu`,
`flottant_dans_corps`, `debut_fin_inverses`, `corps_non_dict`) ; rôles permutés → miroir
**0/61** (contre 28/64) et invariance **0/11** (contre 5/11).

## 2. Ce que ça change

1. **L'encodeur N1 est fonctionnel** (déterminisme 64/64, refus 4/4, 61/64 rendues) ; le
   **décodeur sémantique** ne l'est pas pour un miroir exact : la surface naturelle perdue par
   le quotient ne revient pas (28/64).
2. **La fuite de surface est un défaut du format RSN v1**, pas du décodeur : `langue` (100 %)
   et les faits de surface (texte source 64/64) sont dans les corps. Le modèle à trois niveaux
   utilise donc une **projection neutre** (prédications normalisées `role/forme/cible`, sans
   spans/langue/texte) et une **notation canonique** pour le miroir exact (fiche du modèle).
3. **La décision survit mieux que le corps** (8/11 contre 5/11) : les paraphrases changent les
   formes lexicales, pas le cadre agent/prédicat/lieu — ce que la RSN de travail doit porter.
4. **Prochaine action** : réduire la fuite (retirer langue/spans/faits de surface du corps
   canonique, déplacer le contexte source dans l'annotation), enrichir le décodeur (GV sans
   attachement, jetons hors prédication) ou assumer le quotient ; puis mesurer N2/N3.

## 3. Fichiers et reproduction

```bash
python3 tools/n1_surface.py --bench
python3 tools/tests/test_n1_surface.py
```

| fichier | rôle |
|---|---|
| [`../tools/n1_surface.py`](../tools/n1_surface.py) | N1 surface (encodeur, décodeur, normalisation, banc 64 phrases) |
| [`../tools/tests/test_n1_surface.py`](../tools/tests/test_n1_surface.py) | 7 tests (déterminisme, refus, miroir, non-fuite, contrôles) |
| [`n1-surface.json`](n1-surface.json) | toutes les mesures et détails |
