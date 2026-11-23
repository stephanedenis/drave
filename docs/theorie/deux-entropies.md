# Les deux entropies — pourquoi l'ordre des neurones n'a jamais été appris

> **En une ligne** : dans un modèle entraîné, l'entropie mesurée sur les **axes** (le support, les blocs, les
> adresses, les listes) est un **artefact** — de la symétrie de permutation, de l'initialisation, et de la base choisie
> par l'encodeur. L'entropie **sans coordonnées** (le spectre, le rang) est, elle, une **propriété de la fonction**,
> forcée par la donnée. Drave doit donc cesser de *chercher* la première, l'**imposer** quand elle en a besoin, et
> s'appuyer sur la seconde.

Ce document est la **théorie** : les chiffres qui la portent vivent dans les fiches, liées au § 9.

## 1. La question

Sept mesures indépendantes ont trouvé la même chose sur un modèle entraîné : support quasi i.i.d., lignes gaussiennes,
aucune localité d'ordre, modularité faible, pas de groupes partagés, adresses presque équiprobables, ordonnancement
sans gain. Faut-il en conclure que la donnée est ainsi — ou que le **mode d'apprentissage** ne peut pas produire autre
chose ?

La réponse est : **les deux, mais pas sur le même objet**, et c'est la distinction qui commande la stratégie.

## 2. La symétrie de permutation : l'ordre n'est pas apprenable

Permuter les neurones d'une couche — avec la permutation correspondante de l'entrée et de la sortie — laisse la
fonction **identique**. Un réseau n'a donc aucune base canonique, et rien dans l'apprentissage ne peut l'obliger à en
choisir une : deux entraînements de la même architecture donnent deux bases différentes pour la même fonction.

Conséquence directe : **toute structure alignée sur les axes est accidentelle**. Chercher des blocs, des listes
partageables ou un arbre d'adresses dans une matrice entraînée revient à chercher une structure qui n'a jamais eu de
raison d'exister. Ce n'est pas une propriété manquante du modèle, c'est une **symétrie**.

Ce qui survit à la permutation est **sans coordonnées** : le Gram, le spectre, les similarités entre lignes. C'est là
que la structure réelle se trouve — et c'est là qu'il faut la chercher.

## 3. L'initialisation et la décroissance : le prior gaussien

Les poids partent d'une gaussienne i.i.d. de variance contrôlée — la distribution d'**entropie maximale** à norme
donnée. La décroissance des poids les retient près de l'origine, et la normalisation par ligne homogénéise les
profils. L'entraînement **déplace** les poids dans un espace de grande dimension sans les **réorganiser** : la
distribution reste gaussienne, et c'est mesuré (la part du décile supérieur vaut celle d'une gaussienne, à quelques
millièmes).

Ce n'est pas un défaut : c'est le prix de l'**over-parameterization**. La paramétrisation contient bien plus de
degrés de liberté que la fonction n'en demande — d'où la compression qui fonctionne (un facteur dix en bits par poids
pour quelques pour cent de qualité) — mais cette redondance est **répartie** sur tous les poids, pas concentrée dans
des blocs. Un réseau creux entraîné peut égaler le dense : la redondance est dans la **paramétrisation**, pas dans la
fonction.

## 4. La rotation de l'encodeur : le blanchiment délibéré

Un format de quantification ternaire applique une rotation orthogonale avant de réduire les poids à trois valeurs :
c'est ce qui rend la ternarisation acceptable, en supprimant les valeurs aberrantes. Cette rotation **efface** la seule
structure alignée qui subsistait — le profil d'importance des colonnes.

Il faut donc lire la « platitude » d'un fichier ternaire comme un **fait du format**, pas du modèle : la structure a
été retirée à la conversion, et son absence dans le fichier ne dit rien sur le modèle d'origine.

## 5. Le spectre : ce que la donnée force

Le spectre de la matrice des corrélations entre dimensions est, lui, **invariant par permutation** : il décrit la
fonction. Les mesures le trouvent **proche du bruit** — beaucoup de directions significatives, peu d'énergie
concentrée. Autrement dit : la fonction utilise réellement une grande variété de directions.

C'est ce que la littérature appelle la **superposition** : le réseau représente bien plus de « features » qu'il n'a de
dimensions, donc les features ne sont pas orthogonales, ni alignées sur les axes. Cette richesse-là n'est pas un
artefact de l'entraînement : elle est **imposée par la donnée**.

D'où la formule à retenir :

> **L'entropie alignée est le prix de la liberté de base ; l'entropie spectrale est le prix de la donnée.**

## 6. Trois régimes, et il faut choisir le bon

| ce qu'on veut | régime | coût |
|---|---|---|
| **exploiter** ce qui existe déjà | la géométrie sans coordonnées : spectre, hubs, profils de colonnes | nul — c'est déjà là |
| **imposer** une structure alignée | quantification structurée (groupes, spans partagés, masques), entraînement avec pénalité de localité | le **coût de qualité**, à mesurer |
| **chercher** une structure alignée dans un modèle entraîné | — | mesuré : nul, et c'est une **symétrie**, pas un manque |

Le troisième régime est celui que le projet a pratiqué pendant tout le chantier A5/A6 : il est clos, et il ne faut
plus y retourner.

## 7. Ce que chaque chantier peut en tirer

**A — le moteur (les flux, les formats, le placement).**
Le levier n'est ni l'ordre des poids ni la compaction : c'est le **choix de représentation** et la **géométrie réelle**.
À retenir : les hubs forment le seul préfixe dense légitime (un bloc partagé, lu par presque toutes les destinations) ;
le profil de colonnes est la seule structure alignée qui vaut d'être préservée, et il coûte un vecteur par matrice ;
les **plans de bits** donnent une précision progressive et emboîtée — un bouton qualité-coût par couche, pas par
événement (la géométrie est uniforme) ; l'ordonnancement ne paie que group-aware, et faiblement ; et le vrai levier
d'activité est la **parcimonie d'activation**, pas la troncature des listes. Placement : la partition par **lignes** est
gratuite (aucun all-reduce), la partition par colonnes en exige un.

**N — le natif (le modèle, la distillation, l'entraînement).**
C'est le programme qui hérite du plus gros changement : **la structure doit être imposée dès l'init**, pas compressée
après coup. Un modèle natif entraîné avec une pénalité de localité ou une quantification structurée dès le départ
n'aura pas à payer la découverte impossible ; et la distillation doit viser un **élève structuré** (groupes, spans,
listes tronquables) plutôt qu'un élève dense qu'on élaguera. La thèse du projet devient : *la structure s'impose, elle
ne se découvre pas*.

**B — l'intelligence (l'étage, le sens, les relations).**
La géométrie sans coordonnées est le bon support : les relations entre neurones se lisent dans le Gram et dans les
similarités, pas dans les indices. Corollaire : les groupes sémantiques doivent venir des **activations et des
relations**, jamais de la topologie des poids — la liste afférente d'un neurone est une empreinte de sens faible, pas
un groupe. L'étage se construit sur les relations, pas sur l'ordre.

**R — le lecteur (la lecture rapide, la mémoire, la restitution).**
Le lecteur travaille sur les **flux d'activation**, qui sont creux et structurés — l'inverse des poids. La troncature
et la sortie précoce doivent être pilotées par l'**amplitude d'activation**, pas par la longueur des listes de poids.
Et le miroir entrée/sortie reste la règle : la fluidité n'est pas la fidélité.

## 8. Les erreurs que cette conclusion interdit

1. **Croire qu'un réordonnancement révélera des groupes** — mesuré, et c'est une symétrie qui l'interdit.
2. **Croire que le support des poids porte le sens** — les listes sont une empreinte faible (traductions et
   morphologie à un taux modeste), pas une structure exploitable.
3. **Lire la platitude d'un fichier quantifié comme celle du modèle** — la rotation du format l'a produite.
4. **Attendre une géométrie variable par événement** sur les poids — elle est uniforme ; seule l'activation la porte.
5. **Confondre le coût d'exécution et le coût de stockage** — les listes de bits gagnent en applications, pas en octets.

## 9. Ce qui pourrait renverser cette conclusion

- **Un modèle entraîné avec une contrainte de localité** : s'il montre des groupes partagés, c'est que la symétrie
  était *brisée* par l'objectif, et le régime « imposer » devient « trouver puis imposer ».
- **Une architecture alignée par construction** : un modèle à base fixe (paramétrage de Fourier, Hadamard, ondelettes)
  n'a pas la symétrie de permutation ; la structure y serait apprise.
- **Une mesure d'activation** : la structure dynamique (co-activation, features) peut être forte là où la géométrie
  statique est plate — c'est la seule mesure qui manque à ce dossier.

## 10. Les fiches

- [Localité et structure des poids](../../reports/rapport-localite-poids-27b.md) — le dé-tournement, la fenêtre, le
  seuil ternaire.
- [Indices sémantiques et deux axes](../../reports/rapport-indices-semantiques-27b.md) — l'empreinte de sens, les hubs,
  le spectre, l'ordre des adresses.
- [Topologie des 64 couches](../../reports/rapport-topologie-64-couches.md) — la carte par couche, la modularité, la
  Pareto des dérivés.
- [Rapport final du ternaire](../../reports/rapport-final-bonsai-ternaire.md) — la synthèse et les corrections.
