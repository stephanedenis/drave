# L'écart entre le modèle natif Drave et Panini-Nipada — mesuré

> **Ligne de roadmap** : **N2** (le natif) / **R0.7** (le bloc langue) · **Date** : 2026-11-27
> **Verdict** : ✅ **l'écart est mesuré, et ce n'est pas un classement.** Les deux bords n'ont pas le
> même objet sous le mot « sens » : Nipada tient une **identité** (14 atomes, un lexique fermé de
> **7 542** mots, **0** paramètre entraîné) dont la signature est **exactement aveugle à l'ordre**
> (ratio **0,000**, sans variance) ; Drave tient une **ouverture** (256 octets, **34,3 M** paramètres)
> dont la lecture déclarée `z` **réagit à l'ordre** (ratio **0,94–1,05**) — mais ne sépare pas le
> **non-sens** d'un autre texte (**0,86–0,95**). Aucun des deux ne tient l'**identité ordonnée** :
> Panini a l'identité sans l'ordre dans sa lecture ; Drave a l'ordre dans son architecture et dans sa
> prédiction, mais sa lecture `z` ne le distingue pas du contenu. Et la **restitution** de Nipada est un **codec de positions** : le WER de
> la DTP est **identique** sur un texte mélangé (**5/5**) — elle ne modélise pas l'ordre, elle le copie.
> **Dispositif** : 5 articles de la DUDH × 2 langues (eng, fra), fenêtre **192 octets** ; lecture
> Panini = projecteur V14 v360 (EN/FR) ; lecture Drave = `drave-n0-rope` (34,3 M) en numpy sans torch,
> `z` = moyenne des états cachés (la lecture du protocole sémantique) et dernière position ; voie
> produit Nipada = `MultiLevelDecomposer.reconstruct_dtp` (graphe 33,2 Mo, lexique **7 542** mots EN).
> **Contrôles négatifs** : non-sens (caractères mélangés), dénominateur apparié en longueur (un autre
> article concaténé à la même taille), WER du texte mélangé, et les transformations qui devraient
> laisser une **identité** inchangée (casse, ponctuation, ordre) — elles ne la laissent qu'à V14.
> **Ce qui pourrait le rendre faux** : le projecteur V14 v360 n'est pas l'instrument des signatures
> publiées (WordNet, anglais seul) ; le lexique français du projecteur fait **113 mots** et rend une
> signature **vide sur 3/5 articles** ; l'échantillon est de 5 articles par langue ; la fenêtre de
> 192 octets ; le modèle natif est **hors distribution** en anglais ; la DTP est anglais seulement.
> Voir § 8.
> **JSON** : [`ecart-natif-nipada.json`](ecart-natif-nipada.json) · **Outil** :
> [`../tools/ecart_natif_nipada.py`](../tools/ecart_natif_nipada.py).

## 1. La question, et ce qui n'est pas comparable

La demande — « étudier l'écart entre le modèle natif Drave et Panini-Nipada » — suppose qu'il y ait
**un** écart, donc une **unité commune**. Ce banc commence par vérifier cette unité, et il trouve
qu'elle manque : les deux projets n'ont ni le même objet, ni le même instrument, ni la même langue de
travail.

| ce qui est comparé | Panini-Nipada | Drave natif | commensurable ? |
|---|---|---|---|
| **l'unité du sens** | 14 atomes, produit de nombres premiers | un état continu de 384 dimensions, une RSN typée | **non** : discret exact contre continu tolérant |
| **la lecture déclarée** | la signature V14 d'un texte | `z`, la moyenne des états cachés | **oui**, comme *vecteur* ; c'est la seule commune |
| **le langage** | lexique anglais (WordNet pour les signatures publiées ; **7 542** mots dans le graphe DTP) | octets, entraîné sur la Wikipédia **française** | **non** : les deux instruments ne sont jamais à force égale |
| **la restitution** | DTP déterministe, lexique fermé | génération ouverte, 256 octets | **non** : codec contre générateur |
| **le coût** | 0 paramètre entraîné, 33,2 Mo de graphe | 34,3 M paramètres, 137,2 Mo, 3,7 h de CPU | **oui**, en ordres de grandeur |

**Ce que « commensurable » veut dire ici.** Deux mesures sont commensurables si elles peuvent être
faites **sur le même texte, dans la même langue, avec la même unité**. Sur la DUDH, une seule chose
l'est : le **vecteur** que chaque bord appelle sa lecture du sens (14 nombres contre 384). Tout le
reste se compare en **structure**, pas en score — et c'est déjà un résultat.

## 2. Les deux objets

**Panini-Nipada** est un **code**. Le sens d'un token est une distribution sur 14 atomes, projetée
depuis un lexique ; le sens d'un texte est la somme normalisée de ces distributions. L'identité est
**exacte** (le produit des premiers d'un ensemble d'atomes est unique), la restitution est
**déterministe**, le vocabulaire est **fermé** (7 542 mots anglais dans le graphe utilisé ici), et
rien n'est entraîné : le « modèle » est un lexique, des règles et un graphe.

**Drave natif** est un **prédicteur**. `drave-n0-rope` lit des octets (256 valeurs), sur 1 024 octets
de contexte, avec 6 blocs, une attention locale, une MoE à 8 experts, 3 têtes précoces, une cellule
de pensée et un pont. Son « sens » n'est pas une valeur discrète : c'est un état caché ; la lecture
que le protocole sémantique en fait est `z`, la **moyenne** des états sur les positions.

Le tableau de la § 1 dit déjà l'essentiel : **l'un a une identité, l'autre une ouverture**. La suite
mesure ce que chacun **garde** quand la surface change.

## 3. M1 — le profil d'invariance

**La question.** Quelles transformations de surface laissent la représentation inchangée ? On mesure
`d(T(x), x)` et on le divise par `d(y, x)`, où `y` est un **autre texte de même longueur** (les autres
articles concaténés puis coupés à la taille de `x`). Un ratio **0** dit « invariance » ; un ratio **1**
dit « l'ordre compte autant que le contenu » ; **> 1** dit « la transformation est plus qu'un autre
texte ».

**Le tableau** (moyenne sur les articles ; `n` = articles mesurables ; l'écart-type est dans le JSON) :

| lecture | langue | ordre | ponctuation | casse | diacritiques | non-sens |
|---|---|---:|---:|---:|---:|---:|
| **V14** | eng | **0,000** ± 0,000 (5) | **0,000** (5) | **0,000** (5) | — | 0,714 (5) |
| **V14** | fra | **0,000** ± 0,000 (**2**) | **0,000** (2) | **0,000** (2) | **0,000** (2) | 0,500 (2) |
| **`z`** (moyenne) | eng | **1,048** ± 0,903 (5) | 0,124 (5) | 0,213 (5) | — | 0,856 (5) |
| **`z`** (moyenne) | fra | **0,941** ± 0,094 (5) | 0,115 (5) | 0,187 (5) | 0,357 (4) | 0,946 (5) |
| **dernière position** | eng | 0,970 ± 0,108 (5) | 0,914 (5) | 0,041 (5) | — | **1,155** (5) |
| **dernière position** | fra | 0,871 ± 0,279 (5) | 1,032 (5) | 0,041 (5) | 0,517 (4) | **1,119** (5) |

**Quatre lectures, et une seule est un résultat fort.**

1. **La signature V14 est exactement un sac.** Ordre, ponctuation, casse, diacritiques : **0,000**, sans
   variance. Ce n'est pas une découverte expérimentale — c'est une propriété **par construction** du
   projecteur (il passe en minuscules, découpe sur `\w+`, et compte des mots-clés). Mais c'est la
   propriété qui compte pour la comparaison : **la lecture déclarée du sens de Nipada ne contient pas
   l'ordre**, et elle ne peut pas le contenir.
2. **`z` n'est pas un sac, et ce n'est pas non plus une identité.** L'ordre le déplace autant qu'un
   autre texte (0,94 en français, 1,05 en anglais), mais le **non-sens** aussi (0,86–0,95) : à cette
   échelle, `z` **ne sépare pas** « même contenu, autre ordre », « autre contenu » et « aucun mot ».
   C'est une statistique de bas niveau, pas un canoniseur. Le résultat est stable en français
   (écart-type **0,094**), instable en anglais (0,903) — le modèle est entraîné en français, et
   l'anglais est hors distribution.
3. **La dernière position est la seule lecture qui classe le non-sens en dernier** (1,12–1,16) : elle
   est aussi sensible à la ponctuation (0,91–1,03) qu'à l'ordre — elle voit les derniers octets, pas
   le sens. Ce n'est pas une lecture sémantique, c'est une lecture de séquence.
4. **L'instrument français de V14 est vide sur 3/5 articles.** La signature V14 des articles 3, 4 et 5
   est nulle : le dénominateur est nul, le ratio n'existe pas. Le projecteur français dispose de
   **113 mots-clés** (contre 467 en anglais) ; sur la DUDH, cela ne suffit pas. C'est la version
   mesurée de l'avertissement déjà connu : **les atomes ne couvrent que ce que le lexique couvre**.

## 4. M2 — la restitution est un codec de positions

**La question.** La voie produit de Nipada (`decompose → DTP → execute`) annonce **0 % de WER** sur son
banc de 48 textes. Est-ce une **reconstruction sémantique** (le sens suffit à retrouver la surface) ou
un **codec** (les positions sont transmises, et le sens ne fait qu'identifier les mots) ?

**Le test.** On reconstruit le texte, puis le **même texte dont les mots sont mélangés**. Un modèle de
séquence devrait voir la différence ; un codec position-wise rendra **exactement le même WER**, parce
qu'il traite chaque position indépendamment.

| article | tokens | WER (DTP) | WER (mélangé) | identique ? | couverture du lexique |
|---:|---:|---:|---:|:---:|---:|
| 1 | 30 | 0,0333 | 0,0333 | **oui** | 0,567 |
| 2 | 77 | 0,1169 | 0,1169 | **oui** | 0,584 |
| 3 | 12 | 0,2500 | 0,2500 | **oui** | 0,250 |
| 4 | 20 | 0,2000 | 0,2000 | **oui** | 0,400 |
| 5 | 16 | 0,3125 | 0,3125 | **oui** | 0,375 |

**Ce que cela dit.** Le WER est **identique sur 5/5** : la DTP ne lit pas l'ordre, elle le **copie**
(c'est la position du token qui porte la séquence, pas la signature). Le WER moyen sur la DUDH est
**0,183** (3,3 % à 31,3 %), alors que leur banc annonce **0 %** : la différence n'est pas une
contradiction, c'est la **couverture** — leur banc de 48 textes est **curaté** pour rendre l'identité,
la DUDH ne l'est pas, et ses mots de contenu ne sont couverts qu'à **25–58 %** (mots de contenu dans le lexique de 7 542 mots ; les mots fonction sont émis
exactement par règle, ce qui explique que le WER reste bas malgré la couverture partielle).

**Le contrôle négatif passe** : sur un texte aux caractères mélangés (aucun mot), le WER monte à
**0,943** — le codec ne restitue pas n'importe quoi.

**La conséquence pour la comparaison.** « 0 % de WER » et « 0,87 de mots valides » ne sont pas deux
mesures du même objet : l'un est un **codec fermé** qui restitue exactement ce qu'il a dans son
lexique, l'autre un **générateur ouvert** qui produit des mots plausibles sans garantie. Comparer les
deux comme un score serait une erreur d'unité.

## 5. M3 — le coût et la couverture

| | Drave natif (`mix1024-60k`) | Nipada (voie DTP) |
|---|---|---|
| paramètres entraînés | **34 301 224** | **0** |
| conteneur | DRVM **137 224 476** octets | graphe **33 200 274** octets |
| lexique | 256 valeurs d'octets | **7 542** mots anglais |
| corpus d'entraînement | **1 017 487 092** octets | — |
| entraînement | **30 000** pas, **13 331 s** (CPU) | — |
| perplexité de validation | **2,4038** (65 536 jetons) | — |
| couverture mesurée sur la DUDH | **100 %** des octets | **25–58 %** des mots de contenu ; signature vide sur 3/5 articles FR |
| restitution | génération ouverte (0,87 mot valide) | DTP **0,183** de WER sur la DUDH (0 % sur leur banc) |

**Le rapport qui résume le mieux le choix** : **4 548 paramètres par mot de lexique** d'un côté,
**0** de l'autre ; et **0,135 octet de modèle par octet de corpus**. Ce ne sont pas deux points d'un
même curseur : ce sont deux façons de payer. Le natif paie **l'ouverture** (des paramètres pour
couvrir n'importe quel octet) ; Nipada paie **la fermeture** (un lexique pour garantir l'identité).

## 6. L'écart, en une phrase

> **Panini-Nipada a une identité sans l'ordre ; Drave a l'ordre sans l'identité — et sa lecture
> déclarée n'est pas encore l'ordre.**

Les deux architectures portent l'ordre : Nipada le transporte dans les **positions** et les arêtes de
son graphe ; Drave le porte dans son **attention** et ses positions. Mais les deux **lectures
déclarées du sens** — la signature V14 et `z` — ne le portent pas : l'une est un sac exact, l'autre
une statistique de bas niveau qui ne sépare ni l'ordre du contenu, ni le non-sens d'un texte.

**Ce n'est pas un classement.** Chacun tient une promesse que l'autre ne tient pas : l'identité exacte
et la restitution déterministe d'un côté, l'ouverture et la prédiction de l'autre. Ce qui manque aux
deux, c'est **la même chose** : une lecture du sens qui soit à la fois **exacte** (une identité) et
**ordonnée** (une séquence). C'est cette mesure-là qui rendrait les deux projets commensurables.

## 7. Ce que cela change pour Drave

1. **`z` n'est pas un canoniseur.** Le protocole sémantique arrête l'étage 1 sur la convergence de
   `z` et le rappel parallèle. À 34,3 M et sur la DUDH, `z` ne sépare pas un texte mélangé d'un autre
   texte (0,94–1,05), ni un non-sens d'un texte (0,86–0,95). Il peut être **discriminant** (le rappel
   parallèle le montre) sans être **neutre** : deux propriétés différentes. La sonde de neutralité
   doit inclure une **sonde d'ordre**, pas seulement une sonde de langue.
2. **Le contrat RSN doit déclarer l'invariance, pas seulement le type.** Un bloc qui rend un sac ne
   peut pas se déclarer N2 sans le dire ; un bloc qui rend une séquence doit fournir son canoniseur.
   C'est la version mesurée de « le niveau est un contrat de port, pas un algorithme ».
3. **Ne pas confondre codec et modèle.** Le « 0 % de WER » de Nipada est une propriété de **codec**
   (positions copiées, lexique fermé) ; le « 0,87 mot valide » du natif est une propriété de
   **générateur**. Un banc de restitution qui ne mélange pas les positions ne mesure pas la
   compréhension de l'ordre — c'est vrai des deux côtés.
4. **L'observatoire commun manque toujours.** La signature V14 mesurée est anglaise (WordNet pour les
   signatures publiées, 467 mots-clés dans le projecteur v360, 7 542 dans le graphe) ; le natif est
   français. La prochaine mesure n'est pas un score : c'est **une signature V14 multilingue** ou **un
   natif anglais**, pour que les deux instruments soient à force égale sur le même texte.

## 8. Ce qui pourrait rendre cette fiche fausse

1. **L'instrument V14 n'est pas celui des signatures publiées.** `analytic_sigs_v1.json` est produit
   par `sign_analytic` (WordNet → supersense → V14, anglais seul) ; le profil d'invariance utilise le
   **projecteur v360** (EN/FR/DE), qui est un instrument plus léger. La conclusion « sac » vaut pour
   tout projecteur lexical (elle est structurelle), mais les **valeurs** de couverture et les
   signatures vides sont propres au v360.
2. **Le lexique français fait 113 mots-clés** et rend une signature vide sur 3/5 articles : les ratios
   français de V14 reposent sur **2 articles**. Ils ne sont pas une mesure de la France, seulement un
   signe que l'instrument ne couvre pas.
3. **Cinq articles par langue, 192 octets.** L'échantillon est petit ; les distances de `z` sont
   petites (0,015–0,038) et leur ratio est sensible au dénominateur. Le résultat français (z : 0,94)
   est stable (écart-type 0,09), le résultat anglais l'est beaucoup moins (0,90) : le modèle est
   français, l'anglais est hors distribution.
4. **La lecture `z` est un choix.** Le protocole sémantique définit `z` par mean pooling ; un autre
   pooling (attention, dernière position, état centré) pourrait se comporter autrement. La dernière
   position est mesurée ici : elle classe le non-sens en dernier, mais elle est aussi sensible à la
   ponctuation.
5. **La DTP est anglais seulement** (le graphe ne charge que `lang == 'eng'`). Le résultat « codec
   position-wise » vaut pour cette voie-là ; la voie `.nipada` du format porte des arêtes `order` qui
   pourraient, elles, modéliser l'ordre — mais elles ne sont pas dans la signature V14.
6. **Le dénominateur est construit.** L'autre texte de même longueur est une concaténation d'articles ;
   un autre choix (même genre, même époque, même source) changerait l'échelle des ratios. Le **signe**
   des résultats (0 contre ~1) ne dépend pas de ce choix ; les valeurs, si.
7. **Le modèle natif n'est pas un assistant.** 34,3 M et 192 octets : il ne compose pas (voir
   [`fiche-modele-natif.md`](fiche-modele-natif.md)). Un résultat sur `z` à cette taille ne dit rien
   d'un modèle plus grand ; il dit ce que **ce** modèle-là donne à lire.

## 9. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/ecart_natif_nipada.py`](../tools/ecart_natif_nipada.py) | le banc : corpus, transformations, deux instruments, trois mesures, contrôles |
| [`ecart-natif-nipada.json`](ecart-natif-nipada.json) | tous les chiffres : par article, par transformation, agrégats, contrôles, coût |
| [`fiche-modele-natif.md`](fiche-modele-natif.md) | l'identité du modèle natif (34,3 M, PPL 2,40, limites) |
| [`rapport-semantique.md`](rapport-semantique.md) | le protocole sémantique : `z`, rappel parallèle, chrF |
| [`rapport-atomes-niveaux.md`](rapport-atomes-niveaux.md) | la table 14 atomes × 8 niveaux, la calibration |
| [`rapport-genealogie-deux-faces.md`](rapport-genealogie-deux-faces.md) | la confrontation précédente (généalogie, corpus commun) |

Reproduction (le moteur numpy du natif, sans torch) :

```bash
python3 tools/ecart_natif_nipada.py --langues eng,fra --articles 5 --graines 3 --fenetre 192
```

Le script lit `data/udhr/articles.jsonl` (Drave), `../Panini-Research/src` (lecture seule) et
`work/n2ac/mix1024-60k.drvm`. Les graines sont fixes ; deux exécutions donnent le même JSON.

## 10. Verdict

- **L'écart est réel, et il est structurel** : identité discrète et fermée contre état continu et
  ouvert. Ce n'est pas une différence de qualité sur une même tâche.
- **Le seul axe commensurable — l'invariance — donne un contraste net** : la signature V14 est
  **exactement** aveugle à l'ordre (0,000), la lecture `z` du natif ne l'est pas (0,94–1,05) et ne
  sépare pas non plus le non-sens d'un texte (0,86–0,95).
- **La restitution de Nipada est un codec de positions** : WER identique sur un texte mélangé (5/5),
  WER moyen 0,183 sur la DUDH, 0,943 sur un non-sens. Ce n'est pas une reconstruction sémantique.
- **Ce qui manque aux deux** : une lecture **exacte et ordonnée**. C'est la mesure qui rendrait les
  deux projets commensurables — et elle n'existe ni d'un côté ni de l'autre aujourd'hui.
