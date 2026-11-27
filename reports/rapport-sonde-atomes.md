# La sonde des atomes — l'état du natif ne les contient pas (encore)

> **Ligne de roadmap** : **N6.2** (les trois mondes) · **Date** : 2026-11-27
> **Verdict** : ⚠️ **négatif, et c'est le résultat attendu d'une sonde.** `z`, la lecture déclarée du
> sens du natif (moyenne des états cachés), **ne décode pas linéairement** les 14 atomes V14 : sur le
> texte vu, R² = **−0,045** (nul **−0,115**, p = **0,067**) ; à travers la traduction, R² = **−0,099**
> (nul **−0,119**, p = **0,334**). Le seul atome qui approche est ∆ (+0,331 en A), et il ne survit pas
> au contrôle. **Conséquence : le chef `v14` n'est pas un simple probe linéaire — il faut l'entraîner,
> et pour l'entraîner il faut une signature V14 dans la langue du modèle (le français), qui n'existe
> pas encore.** C'est la mesure manquante de J3.2, et elle devient la première action de N6.3.
> **Dispositif** : 30 articles de la DUDH ; source **française** pour le modèle (dans sa langue
> d'entraînement), cible **anglaise** pour les atomes (l'instrument fort : décomposeur à graphe,
> **7 542** mots) ; fenêtre **192 octets** des deux côtés ; `z` = moyenne des états cachés ;
> ridge LOO sur les **6** premières ACP de `z` (n ≪ p), **1 000** permutations des cibles.
> **Contrôles** : autotest du banc (signal synthétique R² **+0,907**, p **0,005** ; cible aléatoire
> R² **−0,107**, p **0,373**), permutation des cibles, et la sonde A (même texte) contre la sonde B
> (traduction).
> **Ce qui pourrait le rendre faux** : n = 30 articles ; la sonde ne teste que le sous-espace des
> **6** premières ACP (un signal dans les directions de faible variance serait invisible) ; elle est
> **linéaire** (un signal non linéaire serait invisible) ; la fenêtre de 192 octets ; l'anglais est
> hors distribution du modèle ; la cible est un **sac lexical**, pas le sens. Voir § 5.
> **JSON** : [`sonde-atomes.json`](sonde-atomes.json) · **Outil** :
> [`../tools/sonde_atomes.py`](../tools/sonde_atomes.py) · **Théorie** :
> [`../docs/theorie/trois-mondes.md`](../docs/theorie/trois-mondes.md).

## 1. La question, et pourquoi elle se pose avant d'entraîner

Le programme des trois mondes dit que le natif doit **intégrer les atomes** de Nipada. La tentation
est d'ajouter un chef `v14` et de l'entraîner. Avant cette dépense, une question moins chère :

> L'information est-elle **déjà** dans l'état caché ? Si oui, un chef linéaire suffit ; si non, il
> faut entraîner — et la sonde le dit.

C'est aussi un test de la lecture `z` : si `z` ne porte pas les atomes, il n'est pas le canoniseur
que le protocole sémantique voudrait qu'il soit (voir [`rapport-ecart-natif-nipada.md`](rapport-ecart-natif-nipada.md)).

## 2. Le dispositif

| pièce | choix | pourquoi |
|---|---|---|
| **source** | texte **français** | le natif est entraîné sur la Wikipédia française : c'est sa langue |
| **cible** | signature V14 du texte **anglais** du même article | l'instrument fort (7 542 mots) n'existe qu'en anglais ; le français n'a que 113 mots-clés |
| **lecture** | `z` = moyenne des états cachés, fenêtre 192 octets | la lecture déclarée du protocole sémantique |
| **sonde A** | `z(EN) → v14(EN)` | contrôle lexical : le modèle lit-il les atomes du texte qu'il voit ? |
| **sonde B** | `z(FR) → v14(EN)` | la question : les atomes traversent-ils la traduction ? |
| **régression** | ridge LOO sur les 6 premières ACP de `z` | n = 30, p = 384 : sans réduction, un ridge interpole même une cible aléatoire |
| **inférence** | 1 000 permutations des lignes de la cible | la distribution nulle est celle du banc, pas une formule |

## 3. Les résultats

| sonde | R² moyen | nul moyen | p | ACP | atomes valides |
|---|---:|---:|---:|---|---:|
| **A — `z(EN) → v14(EN)`** | **−0,0446** | −0,1149 | **0,067** | 6 (62 %) | 14 |
| **B — `z(FR) → v14(EN)`** | **−0,0987** | −0,1186 | **0,334** | 6 (64 %) | 14 |

**Les meilleurs atomes** (R² LOO par atome) :

| sonde | atome | R² | lecture |
|---|---|---:|---|
| A | ∆ DIFFÉRENCE | **+0,331** | le seul au-dessus de 0,2 ; probablement la densité de négations, pas une sémantique |
| A | № NOMBRE | +0,161 | des chiffres dans l'article |
| A | ∼ RAPPORT | +0,138 | des prépositions |
| B | ⧖ TEMPS | +0,207 | le seul au-dessus de 0,2 |
| B | № NOMBRE | +0,102 | — |

**Le contrôle du banc passe** : sur un signal synthétique placé dans le sous-espace des 6 ACP, la
sonde rend R² **+0,907** (p **0,005**) ; sur une cible aléatoire, R² **−0,107** (p **0,373**). Le banc
n'est donc pas cassé : c'est bien la cible réelle qui n'est pas décodable.

## 4. Ce que cela dit

1. **`z` ne porte pas les atomes de façon linéaire.** Ni le texte vu (A, p = 0,067, un marginal qui ne
   franchit pas 0,05), ni la traduction (B, p = 0,334, nul franc). C'est cohérent avec la mesure de
   l'écart : `z` est une statistique de bas niveau, pas un canoniseur.
2. **L'anglais est un mauvais terrain pour A.** Le modèle est français ; la sonde A lit de l'anglais
   (hors distribution) et compare à une cible anglaise. Le résultat marginal de A ne dit pas que le
   modèle ne lit pas les atomes de sa langue : il dit qu'il ne les lit pas **dans ce montage**.
3. **Le verrou n'est pas le chef, c'est la cible.** Pour entraîner un chef `v14` dans la langue du
   modèle, il faut des annotations V14 **françaises**. L'instrument français (113 mots-clés) est trop
   pauvre : il rend une signature vide sur 3/5 articles de la DUDH. C'est exactement la mesure
   manquante de J3.2 (« une signature V14 multilingue sur le corpus commun »).
4. **La sonde est un résultat, pas un échec.** Elle dit **où** est le travail : pas dans un probe
   linéaire, dans la **construction d'un instrument V14 français** (ou d'un corpus annoté), puis dans
   un chef entraîné. C'est plus utile qu'un score.

## 5. Ce qui pourrait rendre cette fiche fausse

1. **Le sous-espace.** La sonde ne regarde que les **6** premières ACP de `z` (62–64 % de la variance).
   Un signal porté par des directions de faible variance serait **invisible** ; c'est le prix de la
   réduction qui évite l'interpolation (n ≪ p). Un test en PLS ou une régression parcimonieuse
   pourrait le voir — ou confirmer le nul.
2. **La linéarité.** Un signal non linéaire (produit, seuil, attention) n'est pas vu par un ridge. La
   sonde ne teste que l'hypothèse linéaire ; c'est la moins chère, pas la plus générale.
3. **La taille.** 30 articles, 192 octets : la cible V14 d'un préfixe de 192 octets est bruitée, et
   les 14 cibles sont **colinéaires** (mesuré en J2.1 : 33 paires à |r| ≥ 0,5). Un R² par atome peut
   donc être porté par un autre atome ; la lecture « ∆ +0,331 » est indicative, pas causale.
4. **La langue.** La source est française, la cible anglaise : la sonde B teste la traduction, mais
   l'alignement des articles est celui de la DUDH (même article, traductions officielles). Un
   désalignement de longueur ou de ponctuation peut ajouter du bruit ; les fenêtres sont appariées en
   octets, pas en mots.
5. **La cible est un sac.** Le V14 du décomposeur est une somme d'atomes de mots de contenu : la
   sonde teste la prédiction d'un **sac**, pas d'un sens ordonné. Un modèle qui ne prédit pas le sac
   peut très bien porter l'ordre (c'est le résultat de la fiche de l'écart : `z` réagit à l'ordre).
6. **Le modèle.** `mix1024-60k` est un 34,3 M entraîné 3,7 h sur 1 Go : un résultat de sonde sur ce
   modèle ne dit rien d'un modèle plus grand. Il dit ce que **ce** modèle donne à lire.

## 6. Ce que cela change pour la suite

| action | pourquoi | mesure |
|---|---|---|
| **N6.3a — une signature V14 française** | le chef a besoin d'une cible dans la langue du modèle | couverture sur la DUDH ; accord avec la signature anglaise du même article |
| **N6.3b — le chef `v14`** | l'information n'est pas dans `z` | R² > sonde, ou `inconnu` calibré |
| **N6.2b — la sonde non linéaire** | le nul linéaire n'épuise pas la question | PLS / forêt sur les mêmes 30 articles |
| **N6.2c — la sonde par token** | `z` est une moyenne ; les atomes sont locaux | sonde sur les états par position, pas sur la moyenne |

**L'ordre** : N6.3a d'abord — sans cible française, le chef n'a rien à apprendre. C'est la même
conclusion que J3.2 : la signature V14 multilingue est **la** mesure qui manque, et elle bloque deux
chantiers à la fois (la généalogie et l'intégration du natif).

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/sonde_atomes.py`](../tools/sonde_atomes.py) | la sonde, l'ACP, le ridge LOO, les permutations, l'autotest |
| [`sonde-atomes.json`](sonde-atomes.json) | les deux sondes, les R² par atome, les nuls, l'autotest |
| [`rapport-rsn-atomes.md`](rapport-rsn-atomes.md) | le corps à deux identités (ce que le natif doit rendre) |
| [`rapport-ecart-natif-nipada.md`](rapport-ecart-natif-nipada.md) | l'écart mesuré (pourquoi `z` n'est pas un canoniseur) |
| [`../docs/theorie/trois-mondes.md`](../docs/theorie/trois-mondes.md) | la théorie (N6, les ports) |

Reproduction :

```bash
python3 tools/sonde_atomes.py --autotest          # le banc : signal synthétique + cible aléatoire
python3 tools/sonde_atomes.py --articles 30       # la sonde réelle
```

## 8. Verdict

- **La sonde est négative** : `z` ne décode pas linéairement les atomes V14, ni sur le texte vu
  (p = 0,067), ni à travers la traduction (p = 0,334). Le banc, lui, retrouve un signal synthétique
  (R² 0,907, p 0,005) : le nul est dans la cible, pas dans l'instrument.
- **La conséquence est une action, pas une conclusion** : le chef `v14` doit être **entraîné**, et il
  lui faut une **cible française** — la signature V14 multilingue qui manque depuis J3.2.
- **Ce n'est pas un échec de l'intégration** : c'est la mesure qui dit **où** elle commence. Le contrat
  (N6.1) tient ; le modèle (N6.3) demande une cible ; la cible demande un instrument.
