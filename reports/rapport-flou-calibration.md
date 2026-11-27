# La calibration floue — le degré est une confiance pour la présence, pas pour l'absence

> **Ligne de roadmap** : **N6.2c** (les trois mondes) · **Date** : 2026-11-27
> **Verdict** : ✅ **le degré est calibré pour la présence** : au-dessus de **0,02**, une perturbation
> d'un mot de contenu ne fait **jamais** basculer la présence d'un atome (**0/2 922**) ; en dessous de
> **0,005**, elle bascule **5,8 %** du temps. Le seuil Ł3 `vrai` se **mesure** : **τ_haut = 0,01**
> (la première tranche où le basculement passe sous 5 %). ⚠️ **L'absence ne se certifie pas** : aucune
> tranche n'atteint 50 % de basculements, donc un degré nul ne prouve pas `faux` — il faut la
> **couverture** pour trancher, et c'est exactement la règle `inconnu` du corps. ❌ **L'`inconnu` ne
> prédit pas l'instabilité** de l'article (ρ = **+0,19**, p = **0,29**, n = 30) : la corrélation
> `inconnu` → WER observée sur 5 articles ne se généralise pas à cette mesure.
> **Dispositif** : 30 articles de la DUDH anglaise ; 10 perturbations par article (un mot de contenu
> remplacé par un autre mot du corpus) ; le décomposeur à graphe (7 542 mots, MWE désactivés — voir
> [la fiche du format](rapport-format-rsn.md) § 6) ; le basculement de présence et |Δdegré| par atome ;
> le taux de basculement par tranche de degré ; Spearman `inconnu` ↔ instabilité avec **1 000**
> permutations.
> **Contrôles négatifs** : auto-remplacement d'un mot par lui-même (Δmax = **0,0**), permutations des
> `inconnu` (nul **+0,003**), et la fréquence de base de chaque atome.
> **Ce qui pourrait le rendre faux** : le lien mécanique entre le degré et la présence (un degré élevé
> est loin de zéro) ; une seule perturbation par tirage ; l'instabilité mesurée par |Δ| moyen ;
> l'instrument de couverture. Voir § 5.
> **JSON** : [`flou-calibration.json`](flou-calibration.json) · **Outil** :
> [`../tools/flou_calibration.py`](../tools/flou_calibration.py) · **Théorie** :
> [`../docs/theorie/trois-mondes.md`](../docs/theorie/trois-mondes.md).

## 1. La question : une annotation est-elle une confiance ?

Le contrat des trois mondes fait du degré une **annotation** et de l'`inconnu` un **statut** Ł3. Une
annotation n'est utile que si elle est **calibrée** :

- un degré élevé doit être **stable** : une perturbation d'un mot ne doit pas faire disparaître
  l'atome ;
- un `inconnu` élevé doit annoncer une signature **fragile**.

Si le degré n'est pas stable, le flou est un vocabulaire ; si l'`inconnu` n'annonce rien, il est un
chiffre. Ce banc teste les deux, sur la DUDH anglaise, avec l'instrument fort.

## 2. Le dispositif

Pour chaque article (30) :

1. on calcule les **degrés V14** (somme des signatures des mots de contenu, normalisée) et l'`inconnu`
   (part des mots de contenu dont l'atome vient du repli morphologique, pas du lexique) ;
2. on **perturbe** un mot de contenu : on le remplace par un autre mot de contenu du corpus, et on
   recalcule les degrés ;
3. on mesure, par atome, le **basculement de présence** (présent → absent, ou l'inverse) et la
   **variation** |Δdegré| ; on répète 10 fois par article.

**Le contrôle du dispositif** : remplacer un mot par lui-même donne Δ = **0,0** (exactement). La
perturbation est donc bien la seule source de variation.

## 3. La calibration du degré — τ_haut = 0,01

| tranche de degré | basculements | échantillons | taux |
|---|---:|---:|---:|
| [0 ; 0,005) | 51 | 886 | **5,76 %** |
| [0,005 ; 0,01) | 1 | 109 | 0,92 % |
| [0,01 ; 0,02) | 4 | 269 | 1,49 % |
| [0,02 ; 0,05) | **0** | 889 | **0,00 %** |
| [0,05 ; 0,10) | **0** | 1 277 | **0,00 %** |
| [0,10 ; 0,20) | **0** | 467 | **0,00 %** |
| [0,20 ; 1,01) | **0** | 289 | **0,00 %** |

**Deux lectures.**

1. **La présence est robuste au-dessus de 0,02** : **0 basculement sur 2 922** échantillons. Une
   perturbation d'un mot ne retire pas un atome établi : le degré est une **confiance de présence**.
2. **Le seuil est mesuré, pas choisi** : la première tranche où le taux passe sous 5 % est
   `[0,005 ; 0,01)`, donc **τ_haut = 0,01**. La tranche `[0,01 ; 0,02)` remonte à 1,5 % (4/269), ce qui
   est dans le bruit d'un petit échantillon — le seuil est un **ordre de grandeur**, pas une
   frontière au centième.

**Ce que cela donne pour Ł3** : `vrai` si `degré ≥ 0,01` (et le mot couvert) ; `inconnu` si
`0 < degré < 0,01` ; `faux` si `degré = 0` **et** la couverture est complète.

## 4. L'absence ne se certifie pas

**Aucune tranche n'atteint 50 % de basculements** : le τ_bas qui ferait de l'absence une certitude
n'existe pas dans ces données. La raison est structurelle : un atome absent a un degré **nul**, et un
mot peut le faire apparaître ; le silence de l'instrument n'est pas une preuve d'absence, c'est
souvent un trou de couverture.

**La conséquence est la règle du corps** ([fiche RSN](rapport-rsn-atomes.md) § 4) : un atome à degré
nul est `faux` **seulement** si la couverture est complète ; sinon il est `inconnu`. La calibration
donne raison à la conception : **l'absence se déclare, elle ne se déduit pas**.

## 5. L'`inconnu` ne prédit pas l'instabilité

Par article, l'`inconnu` (couverture) et l'instabilité moyenne (|Δdegré| sous perturbation) :

| mesure | valeur |
|---|---|
| ρ de Spearman | **+0,189** |
| p (1 000 permutations) | **0,292** |
| n | 30 |
| nul moyen | +0,003 |
| instabilité (min–max) | 0,0014 – 0,0150 |

**Le résultat est nul.** La corrélation `inconnu` → WER de la DTP observée sur **5** articles
(ρ = 1,0, [fiche de l'écart](rapport-ecart-natif-nipada.md)) **ne se généralise pas** à l'instabilité
sous perturbation sur 30 articles. Les deux mesures ne mesurent pas la même chose : le WER mesurait
la **restitution** (le mot manquant), l'instabilité mesure la **sensibilité** de la distribution
(qu'un mot remplacé déplace). L'`inconnu` est une mesure de **couverture**, pas de **stabilité**.

**Ce que cela change** : l'`inconnu` reste utile pour le statut Ł3 (il interdit de certifier une
absence), mais il ne faut pas le vendre comme un prédicteur de fragilité. C'est une **limite nommée**
du monde flou, et elle est mesurée.

## 6. Ce qui pourrait rendre cette fiche fausse

1. **Le lien mécanique.** Un degré élevé est la somme de nombreux mots : une seule perturbation ne
   peut pas le faire basculer. Le 0/2 922 est donc en partie **mécanique**. Ce qui n'est pas
   mécanique, c'est le **seuil** (à partir de quel degré la présence est robuste) et l'**asymétrie**
   (l'absence ne se certifie pas) — et ce sont les deux résultats retenus.
2. **Une perturbation par tirage.** Dix perturbations par article, un mot remplacé à chaque fois :
   c'est un échantillon. Un mot rare ou un mot fonctionnel changerait le résultat ; le tirage est
   uniforme sur les mots de contenu, et la graine est fixée.
3. **L'instabilité est un |Δ| moyen.** Elle mélange les atomes forts et faibles ; une mesure par
   atome (le basculement) est plus robuste, et c'est celle du § 3. Le § 5 est une mesure d'article,
   plus grossière.
4. **L'instrument.** Le décomposeur a un repli morphologique qui répond toujours (l'`inconnu` doit
   être déclaré par la source, pas par la sortie) et une boucle MWE contournée. Les deux sont
   déclarés dans [la fiche du format](rapport-format-rsn.md) § 6.
5. **Le corpus.** 30 articles de la DUDH, un seul genre, une seule époque : la courbe de calibration
   est celle de ce corpus, pas des langues.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/flou_calibration.py`](../tools/flou_calibration.py) | les perturbations, les basculements, les deux calibrations, les contrôles |
| [`flou-calibration.json`](flou-calibration.json) | la courbe, les τ, les ρ, les 30 articles |
| [`rapport-format-rsn.md`](rapport-format-rsn.md) | le format qui utilise ces seuils |
| [`rapport-rsn-atomes.md`](rapport-rsn-atomes.md) | le corps et la règle `inconnu` |
| [`../docs/theorie/trois-mondes.md`](../docs/theorie/trois-mondes.md) | la théorie (Ł3, le flou) |

Reproduction :

```bash
python3 tools/flou_calibration.py --articles 30 --perturbations 10
```

## 8. Verdict

- **Le degré est une confiance pour la présence** : 0/2 922 basculements au-dessus de 0,02, 5,8 % en
  dessous de 0,005. **τ_haut = 0,01**, mesuré. Le monde flou **informe**.
- **L'absence ne se certifie pas** : aucun seuil ne donne `faux` ; il faut la couverture. La règle
  `inconnu` du corps est **justifiée par la mesure**, pas par une intuition.
- **L'`inconnu` n'est pas un prédicteur de stabilité** : ρ = 0,19, p = 0,29. La corrélation à 5
  articles ne se généralise pas ; c'est une limite nommée, et elle oriente la suite : l'`inconnu`
  pour le statut, pas pour la confiance.
- **Ce qui reste** : une calibration par atome (pas par article), un corpus multi-genre, et le chef
  `v14` qui produira des degrés **appris** — à calibrer de la même manière.
