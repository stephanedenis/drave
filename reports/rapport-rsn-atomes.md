# Le corps RSN à deux identités — le sac exact et l'ordre exact

> **Ligne de roadmap** : **N6.1** (les trois mondes) · **Date** : 2026-11-27
> **Verdict** : ✅ **le contrat qui réunit Nipada et Drave tient, et il est mesuré.** Le corps exact
> porte **deux identités** : le **sac** (`∏ p_a^{compte_a}`, exact, invariant à l'ordre, **8/8**) et
> l'**ordre** (le hash du corps : atomes + ordre + niveaux, **8/8** différent sur un texte mélangé). Les
> **degrés** restent dans l'annotation — ils y sont **invariants au mélange** (**8/8**), preuve qu'ils
> sont un sac, et **hors du hash** (**8/8**). Et l'**`inconnu` déclaré par la couverture** (et non par
> la sortie de l'instrument, qui répond toujours) **prédit l'erreur de restitution** : Spearman
> **ρ = 1,0** sur 5 articles — descriptif, mais c'est la première preuve que le monde flou **informe**.
> **Dispositif** : 8 articles de la DUDH anglaise, décomposeur à graphe de Panini (lexique **7 542**
> mots), 14 atomes et leurs premiers ; corps = comptes entiers + un atome par token (`·` pour un mot
> fonction) + les rôles ; produit = `∏ p_a^{compte_a}` ; hash = SHA-256 du JSON canonique du corps ;
> annotation = degrés (14 flottants), confiance, `inconnu`, langue.
> **Contrôles négatifs** : texte mélangé (3 graines), autre article, non-sens (caractères mélangés),
> perturbation de l'annotation. Les huit contrôles passent **8/8**.
> **Ce qui pourrait le rendre faux** : la quantification par atome dominant perd les degrés (ils sont
> dans l'annotation) ; le produit ne tient qu'aux comptes (grands entiers) ; la couverture est celle
> d'un lexique anglais ; les rôles viennent d'une heuristique ; l'`inconnu` est corrélé à l'erreur sur
> **5** articles seulement. Voir § 6.
> **JSON** : [`rsn-atomes.json`](rsn-atomes.json) · **Outil** :
> [`../tools/rsn_atomes.py`](../tools/rsn_atomes.py) · **Théorie** :
> [`../docs/theorie/trois-mondes.md`](../docs/theorie/trois-mondes.md).

## 1. La question

La confrontation du natif et de Nipada a montré que les deux lectures déclarées du sens manquent
chacune une moitié de l'objet : la signature V14 est un **sac** (exactement aveugle à l'ordre), et
`z` **ne sépare pas** l'ordre du contenu. Un contrat qui voudrait les réunir doit donc porter **deux
identités** :

| identité | ce qu'elle doit voir | ce qu'elle doit ignorer | exactitude |
|---|---|---|---|
| **le sac** | le multiset d'atomes | l'ordre, les degrés | exacte (FTA) |
| **l'ordre** | le sac **et** l'ordre **et** les niveaux | les degrés | exacte (hash) |

Le banc construit ce corps et vérifie les deux propriétés, plus la séparation de l'annotation.

## 2. Ce que le corps contient

| partie | contenu | exemple (article 1) | dans le hash ? |
|---|---|---|---|
| **atomes** | les comptes d'atomes des mots de contenu | `{∃: 1, ∆: 1, ∼: 2, …}` (7 atomes) | **oui** |
| **ordre** | un atome par token ; `·` pour un mot fonction | `·∃∃·⊗∼·∼·⊙·⊗` (30 positions) | **oui** |
| **niveaux** | le rôle syntaxique de chaque token | `modifier`, `subject`, `object`… | **oui** |
| **annotation** | degrés (14 flottants), confiance, `inconnu`, langue | `{∃: 0.19, …}`, `inconnu` 0.00 | **non** |

**Le produit** est `∏ p_a^{compte_a}` sur les 14 premiers (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31,
37, 41, 43) — la table de Panini. Sur l'article 1, il fait **11 chiffres** ; sur l'article 2, **32**.
**Le hash** est le SHA-256 du JSON canonique du corps : il couvre les comptes, la suite d'atomes et les
rôles ; il ne couvre pas les degrés ni la langue.

## 3. Les mesures

| article | jetons | atomes | produit (chiffres) | hash | sac = | ordre ≠ | annotation = | inconnu | non-sens inconnu |
|---:|---:|---:|---:|---|---|:---:|:---:|:---:|---:|---:|
| 1 | 30 | 7 | 11 | `f22fc9c6cd4dfce3` | oui | oui | oui | 0.000 | 0.963 |
| 2 | 77 | 8 | 32 | `17263a6a60f1c3fd` | oui | oui | oui | 0.214 | 0.983 |
| 3 | 12 | 3 | 4 | `67005f695e7dbee1` | oui | oui | oui | 0.500 | 1.000 |
| 4 | 20 | 2 | 4 | `558497ccc4a2161a` | oui | oui | oui | 0.429 | 1.000 |
| 5 | 16 | 4 | 5 | `81035a8b726f246f` | oui | oui | oui | 0.714 | 0.917 |
| 6 | 13 | 2 | 3 | `2e7bc5280a08e349` | oui | oui | oui | 0.714 | 0.900 |
| 7 | 39 | 4 | 10 | `4a9b94a014776965` | oui | oui | oui | 0.526 | 0.906 |
| 8 | 27 | 4 | 9 | `55bd0bb9f2e3a445` | oui | oui | oui | 0.600 | 0.913 |

**Les huit contrôles passent** : les 8 sacs sont identiques après mélange (`tous_sacs_identiques`),
les 8 hash changent (`tous_hash_changent`), les 8 annotations restent identiques
(`toutes_annotations_identiques`), les 8 autres articles ont un produit et un hash différents, le hash
est indépendant de l'annotation (`hash_hors_annotation`), et les 8 non-sens ont un `inconnu` ≥ 0,9 et
un produit différent.

## 4. Ce que les mesures disent

1. **Les deux identités sont exactes et séparées.** Le sac est **invariant** au mélange (8/8) ; le hash
   est **sensible** au mélange (8/8). C'est la réconciliation : Nipada tient le sac, Drave tient
   l'ordre, et le contrat les porte tous les deux — sans que l'un ait à céder à l'autre.
2. **Les degrés sont un sac, et ils le disent.** L'annotation est **identique** après mélange (8/8) :
   les degrés ne portent pas l'ordre. C'est cohérent avec la mesure de l'écart (la signature V14 est un
   sac), et c'est **pourquoi** l'ordre doit être dans le corps, pas dans l'annotation.
3. **L'`inconnu` doit être déclaré par la couverture, pas par la sortie.** Le décomposeur a un **repli
   morphologique** : il rend toujours un atome (confiance **0,4**), même sur du non-sens. Un `inconnu`
   lu dans sa sortie serait toujours 0. Déclaré par la **source** (`lexicon` contre `morphological`),
   il devient informatif : **0,000 à 0,714** sur les articles réels, **0,900 à 1,000** sur les non-sens.
4. **L'`inconnu` prédit l'erreur de restitution.** Sur les 5 articles où la DTP a été mesurée
   ([fiche de l'écart](rapport-ecart-natif-nipada.md)), le taux d'`inconnu` et le WER de la DTP ont le
   **même ordre** (0,000 / 0,214 / 0,500 / 0,429 / 0,714 contre 0,033 / 0,117 / 0,250 / 0,200 / 0,313) :
   **Spearman ρ = 1,0**. C'est **descriptif** (5 points), mais c'est la première mesure où le monde
   flou **informe** : l'`inconnu` n'est pas décoratif, il annonce l'erreur.

## 5. Ce que cela change pour le modèle natif

Le corps définit ce que le natif doit **rendre**, et l'annotation ce qu'il doit **apprendre** :

| ce que le natif doit rendre | où | comment |
|---|---|---|
| les **comptes** d'atomes | corps | un chef `v14` (14 logits) → le quantiseur ; ou la sonde si l'information y est déjà |
| l'**ordre** | corps | la séquence des tokens, déjà dans le flux : un atome par position |
| les **niveaux** | corps | un chef `niveaux` (POS, rôle) — le gold du tagger (W2) et des rôles (J4) |
| les **degrés**, la confiance, l'`inconnu`, la langue | annotation | un chef `v14` **calibré** + la couverture du lexique ; la langue par le chef `langue` |

**Le point de conception** : le natif **n'a pas à apprendre l'identité** — elle se calcule sur les
comptes et l'ordre. Il apprend les **degrés** (le flou) et les **niveaux** (le linguistique) ; le corps
exact se dérive. C'est ce qui rend les trois mondes composables : le neuronal propose, le flou annote,
le mathématique identifie.

**La sonde est le préalable** : avant d'entraîner un chef `v14`, on mesure si l'état du natif contient
déjà les atomes de la traduction — c'est [`rapport-sonde-atomes.md`](rapport-sonde-atomes.md).

## 6. Ce qui pourrait rendre cette fiche fausse

1. **La quantification par atome dominant perd les degrés.** Le corps ne garde qu'un atome par token ;
   les degrés complets sont dans l'annotation. Un token peut porter deux atomes à parts proches : le
   corps en choisit un, et le hash devient sensible à un choix instable. Le remède est de quantifier
   par **seuils** (tous les atomes au-dessus de τ) et de le mesurer.
2. **Le produit ne tient que par les comptes.** À 10⁶ tokens, les exposants sont grands (le produit
   fait des centaines de chiffres) : c'est encore exact, mais le coût de calcul et la taille du hash
   changent. Il faut un codec d'entiers et un test à grande échelle.
3. **La couverture est celle d'un lexique anglais** (7 542 mots). L'`inconnu` mesure la couverture du
   lexique, pas l'ignorance du modèle. Sur le français, l'instrument est plus pauvre encore (113
   mots-clés) : le taux d'`inconnu` y sera plus haut, et il faudra distinguer « inconnu du lexique »
   de « inconnu du modèle ».
4. **Les rôles viennent d'une heuristique** (`l2_syntax`), pas d'un gold. Ils sont dans le corps et
   donc dans le hash : un rôle instable change l'identité ordonnée. La mesure devra être refaite avec
   le gold de rôles (J4).
5. **La corrélation `inconnu` ↔ WER est descriptive** (5 articles, deux runs). Elle donne un **signe**,
   pas une pente ; elle demande 20–30 articles et un contrôle (l'`inconnu` d'un texte mélangé doit
   prédire le WER du mélange, qui est le même — la corrélation s'effondre).
6. **Le hash dépend du JSON canonique** (clés triées, séparateurs fixes) : un changement de
   sérialisation change tous les hash. C'est une version de format, pas une erreur, mais elle doit
   être déclarée (`version: 0` dans le corps).

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/rsn_atomes.py`](../tools/rsn_atomes.py) | le corps, les deux identités, l'annotation, les huit contrôles |
| [`rsn-atomes.json`](rsn-atomes.json) | les 8 articles : comptes, ordre, rôles, produit, hash, annotation, statut Ł3 |
| [`rapport-ecart-natif-nipada.md`](rapport-ecart-natif-nipada.md) | l'écart mesuré (le sac V14, `z`, la DTP) |
| [`rapport-sonde-atomes.md`](rapport-sonde-atomes.md) | la sonde : l'état du natif contient-il les atomes de la traduction ? |
| [`../docs/theorie/trois-mondes.md`](../docs/theorie/trois-mondes.md) | la théorie (les trois mondes, le contrat, N6) |

Reproduction :

```bash
python3 tools/rsn_atomes.py --articles 8
```

## 8. Verdict

- **Le contrat tient** : deux identités exactes (le sac **8/8**, l'ordre **8/8**), une annotation
  séparée (**8/8**), et huit contrôles négatifs verts.
- **Le flou informe** : l'`inconnu` déclaré par la couverture prédit l'erreur de restitution
  (ρ = 1,0 sur 5 articles) — descriptif, mais c'est le premier signe que le monde flou n'est pas
  décoratif.
- **Le natif n'a pas à apprendre l'identité** : elle se calcule sur les comptes et l'ordre ; il apprend
  les degrés et les niveaux. C'est la division du travail des trois mondes, et elle est **implémentée**.
- **Ce qui reste** : la sonde des atomes (le natif les porte-t-il ?), le chef `v14`, le bloc `preuve`
  (CIC 42/42), le port `langue` + généalogie, et le banc à trois colonnes.
