# Les trois mondes — neuronal, flou, mathématique — et le contrat qui les compose

> **Ce que cette page est.** La **théorie** du programme qui fait de Drave le **meilleur des trois
> mondes** : le **neuronal** (apprendre, prédire, couvrir l'ouvert), le **flou** (les degrés,
> l'ambiguïté, l'inconnu) et le **mathématique** (l'identité exacte, la preuve, le rejeu). Elle dit
> **ce que chaque monde garantit**, **où il échoue**, et **comment le contrat RSN les compose** sans
> les confondre. Les **mesures** sont dans [`reports/rapport-ecart-natif-nipada.md`](../../reports/rapport-ecart-natif-nipada.md)
> (l'écart mesuré), [`reports/rapport-rsn-atomes.md`](../../reports/rapport-rsn-atomes.md) (le corps
> exact à deux identités) et [`reports/rapport-sonde-atomes.md`](../../reports/rapport-sonde-atomes.md)
> (la sonde cross-lingue des atomes). La **ligne de roadmap** est **N6**.

## 1. La demande, et ce qu'elle exige

La demande est : *Drave doit pouvoir devenir le meilleur des trois mondes, et le modèle natif doit
intégrer les notions de Nipada et les aspects linguistiques et généalogiques de Panini.* Elle a une
conséquence précise : **« le meilleur » ne peut pas être un score unique**, parce que les trois mondes
ne mesurent pas la même chose. Un modèle qui gagne en perplexité peut perdre l'identité exacte ; un
codec qui gagne l'identité exacte peut ne rien prédire ; une logique qui gagne la preuve peut ne rien
couvrir.

Le critère n'est donc pas un classement, c'est un **Pareto de garanties** :

> Sur chaque colonne — **N** (prédire), **F** (graduez, douter), **M** (identifier, prouver) — Drave
> doit être au moins aussi bon que le meilleur des trois mondes pris seul, **sans reculer** sur les
> deux autres. Le gain doit être dans la **composition**, pas dans la fusion des algorithmes.

C'est ce que le contrat RSN rend possible : il ne fusionne pas les trois mondes en un seul calcul, il
leur donne **trois ports** et **trois garanties**, et il laisse le bus router.

## 2. Les trois mondes : promesse, mécanisme, échec

| monde | ce qu'il promet | son mécanisme | où il échoue seul |
|---|---|---|---|
| **Neuronal** (le natif) | prédire, couvrir l'**ouvert** (256 octets), apprendre du corpus, résister au bruit | blocs, attention, MoE, pertes, distillation | pas d'**identité** discrète ; `z` n'est pas un canoniseur ; pas de **preuve** |
| **Flou** (Nipada descriptif) | des **degrés** (14 atomes, poids), l'**ambiguïté**, l'**inconnu**, la couverture déclarée | lexique, projection, graphe, Ł3, seuils | pas d'**exactitude** : le degré n'est pas un fait ; la couverture est celle du lexique |
| **Mathématique** (le noyau Panini) | l'**identité exacte** (produit de premiers), la **preuve** (CIC), le **rejeu** | arithmétique, types, Déduction, SHA-256 | pas d'**apprentissage** ; pas de couverture ouverte ; coût |

Les trois échecs sont **symétriques** : chacun est aveugle à ce que les deux autres garantissent. Un
modèle qui voudrait les trois en un seul calcul devrait être à la fois ouvert, exact et prouvable —
c'est-à-dire n'avoir aucun des trois échecs, ce qui n'existe pas. **La composition est la seule voie.**

## 3. Le principe : composer des garanties, pas des algorithmes

Le bus de Drave ne voit pas des neurones, il voit des **types**. C'est ce qui rend la composition
possible : chaque monde devient un **bloc** avec une signature, un contrat et une trace.

| le monde devient… | un bloc de type | ce qu'il reçoit | ce qu'il rend | sa garantie |
|---|---|---|---|---|
| neuronal | `encodeur`, `pensee`, `v14_head`, `niveau_head`, `langue_head` | surface, `rsn` | `rsn`, `v14`, `niveaux`, `langue` | **prédiction** (à ε près, tolérante) |
| flou | `flou` (classique, déterministe) | `v14` (les degrés), le lexique, les seuils | `statut` (Ł3), `inconnu`, la couverture | **degré + inconnu** (déclaré) |
| mathématique | `preuve` (classique), `identite` (classique) | `rsn` (corps), une preuve | `verdict`, `produit`, `hash` | **exactitude** (bit-exact) |

**La règle de composition** est celle du contrat, pas de l'algorithme : un bloc qui rend un `statut`
Ł3 ne rend pas un `rsn` ; un bloc qui rend une preuve ne lit pas la surface ; le neuronal ne décide
jamais de l'identité, et le mathématique ne prédit jamais. **Chaque monde reste dans son type.**

## 4. La RSN en trois parties

La RSN n'est pas un vecteur : c'est un objet à **trois parties**, et chacune porte un monde.

| partie | contenu | monde | dans le hash ? |
|---|---|---|---|
| **corps** (`body`) | les **comptes** d'atomes V14 (entiers), l'**ordre** (un atome — ou `·` — par token), les **niveaux** (rôle, POS) | mathématique | **oui** |
| **annotation** | les **degrés** (14 flottants), la **confiance**, l'**inconnu**, la **langue**, la **généalogie**, l'époque | flou | **non** |
| **trace** | le bloc, la version, la graine, le coût | neuronal | non (mais rejouée) |

**Pourquoi cette séparation.** Le corps est **exact et sans flottant** : des entiers, une suite de
symboles, des étiquettes. L'annotation est **bruitée par construction** : des degrés, une langue, une
époque. Si l'annotation entrait dans le corps, deux textes du même sens n'auraient plus la même
identité ; si les degrés entraient dans le corps, l'identité dépendrait de l'arrondi. C'est la règle
déjà écrite de la RSN comme **quotient** — le corps est l'invariant, l'annotation est le chemin.

## 5. Les deux identités — la réconciliation de Nipada et de Drave

C'est le point central, et c'est ce que la mesure de l'écart a rendu nécessaire. Un texte a **deux**
identités, et il faut les deux :

| identité | formule | ce qu'elle voit | ce qu'elle ignore | le monde |
|---|---|---|---|---|
| **le sac** | `produit = ∏ p_a^{compte_a}` | le **multiset** d'atomes — exact, unique (FTA) | l'ordre | mathématique (Nipada) |
| **l'ordre** | `hash = H(corps)` | le sac **et** l'ordre **et** les niveaux | les degrés | mathématique (Drave) |

**Un texte et son mélange de mots ont le même `produit` et deux `hash` différents.** C'est
exactement la distinction que la confrontation a montrée manquante : la signature V14 est un sac
(0,000 sur l'ordre), `z` ne sépare pas l'ordre du contenu. Le contrat les réunit : le **sac** donne
l'identité de Nipada, l'**ordre** donne l'identité de Drave, et les deux sont **exacts**.

**Ce que cela change pour le natif.** Le modèle n'a plus à choisir entre « apprendre le sens » et
« rendre une identité » : il apprend les **degrés** (le monde flou, dans l'annotation) et il rend
l'**ordre** (le corps) ; l'identité exacte se calcule, elle ne s'apprend pas. Le `z` reste la lecture
neuronale — utile pour prédire, pas pour identifier.

## 6. Le statut Ł3 : le pont entre le flou et le noyau

Le noyau mathématique n'accepte que des **certitudes** (des énoncés clos, `vrai` ou `faux`) ; le monde
flou ne produit que des **degrés**. Le pont est un **statut à trois valeurs**, dérivé des degrés et de
la couverture :

| statut | condition | ce qui l'utilise |
|---|---|---|
| **vrai** | degré ≥ τ_haut **et** segment couvert par le lexique | le noyau (certitude) |
| **faux** | degré ≤ τ_bas **et** segment couvert | le noyau (certitude) |
| **inconnu** | entre les deux, **ou** segment hors lexique, **ou** ambiguïté déclarée | la couche descriptive (hypothèse) |

**La règle d'or** : `inconnu` n'est pas une erreur, c'est une **information**. Un modèle qui ne peut
pas dire `inconnu` invente une certitude ; un noyau qui accepte un degré comme un fait prouve du
bruit. Le statut Ł3 est ce qui permet aux deux mondes de se parler **sans se mentir**.

## 7. Les ports du natif — ce qu'il faut ajouter au modèle

Le modèle natif actuel rend des octets et des états. Pour intégrer Nipada et Panini, il lui faut
**quatre ports** et les pertes correspondantes :

| port | signature | ce qu'il rend | perte | contrôle |
|---|---|---|---|---|
| **`v14`** | `h → v14` (14 logits) | les **degrés** d'atomes par segment | distillation de l'instrument lexical, ou supervision du corpus annoté | sonde de permutation : permuter les cibles → R² nul |
| **`niveaux`** | `h → niveaux` (POS, rôle, frontière) | les **étiquettes** linguistiques | gold du tagger (R0.7/W2), gold de rôles (J4) | gold tenu à l'écart |
| **`langue`** | `h → langue` (code + famille) | la **langue** et le chemin Glottolog | UDHR/Glottolog | split de langue : entraîner sans une langue |
| **`preuve`** | `rsn → verdict` | un **verdict** vérifiable | aucune (classique) | le corpus d'or CIC 42/42, un octet altéré → rejet |

**Ce que ces ports ne font pas.** Ils ne remplacent pas le corps : le `v14` du modèle est une
**annotation** (des degrés), pas l'identité ; les `niveaux` sont des étiquettes, pas l'ordre ; la
`langue` est une annotation, jamais le corps (sinon deux traductions du même sens n'ont plus le même
corps). Le modèle **propose**, le contrat **décide**.

**Le premier pas n'est pas d'entraîner, c'est de sonder.** Si l'état du modèle contient déjà les
atomes, un petit chef suffit ; si l'état ne les contient pas, il faut entraîner — et la sonde le dit
avant la dépense.

Sur le **natif**, la sonde est **négative** : `z` ne décode pas les 14 atomes
([`rapport-sonde-atomes.md`](../../reports/rapport-sonde-atomes.md)). Sur un **3B**, elle est
**positive au grain des 7 dhātu** — R² **0,239** (p 0,001, couche 30, à travers la traduction) — et la
table 14 → 7 est **spécifique au fond** dès la couche 12, pas à la couche 0
([`rapport-sonde-atomes-3b.md`](../../reports/rapport-sonde-atomes-3b.md)). Le grain fin (14 atomes)
reste partiel (+0,110).

Le premier pas n'est donc pas « construire la cible » mais **choisir le grain** : un chef `v14` à
**7 dhātu** est viable sur un grand modèle, un chef à **14 atomes** demande encore d'entraîner. La
distinction est celle de la RSN : les 7 opérateurs sont une **annotation** lisible, les 14 atomes sont
une **projection** plus fine que l'état ne porte qu'à moitié.

## 8. La généalogie : une annotation, pas une couche

La généalogie de Panini/Glottolog n'entre pas dans le corps : deux traductions du même article n'ont
pas la même langue, donc pas le même chemin Glottolog, mais elles doivent avoir le même corps. La
généalogie va donc dans l'**annotation** (`langue`, `famille`, `branche`, `niveau`, `script`,
`époque`), et elle sert à **router** et à **contrôler** :

- **router** : la langue du document choisit le lexique, le canoniseur, les seuils ;
- **contrôler** : une même famille doit donner des corps proches **à écriture contrôlée** (leçon de
  J3.2 : le script est une porte, la famille est un résidu intra-écriture) ;
- **ne pas confondre** : la généalogie n'est pas la sémantique ; un arbre de langues ne valide pas une
  théorie du sens.

**Le port `langue` du natif** rend une distribution sur les langues et les familles ; il est entraîné
sur l'UDHR (456 langues) et contrôlé par un split de langue. Il ne remplace pas le retrieval : il
l'**annote**.

## 9. La règle de décision — le banc à trois colonnes

« Le meilleur des trois mondes » se mesure sur un **banc à trois colonnes**, et la composition doit
battre (ou égaler) chaque monde seul **sur sa colonne**, sans reculer sur les autres :

| colonne | tâche | référence (le monde seul) | seuil de la composition |
|---|---|---|---|
| **N** | prédire le prochain octet ; robustesse au bruit ; ouverture | le natif seul (PPL, génération) | ≤ la PPL du natif + ε ; ≥ la robustesse |
| **F** | degrés d'atomes ; taux d'`inconnu` ; calibration | le projecteur lexical seul | l'`inconnu` doit **prédire l'erreur** (courbe de fiabilité) |
| **M** | identité du sac (produit) ; identité ordonnée (hash) ; preuve (CIC) | le codec seul | **exact** : même sac → même produit ; ordre différent → hash différent ; 42/42 |

**Le critère de victoire** n'est pas « un score plus haut » : c'est **aucune régression sur les trois
colonnes, et un gain là où la composition apporte**. Si la composition ne gagne nulle part, les trois
mondes sont un vocabulaire, pas une architecture.

## 10. Ce que cela impose à la roadmap (N6)

| # | étape | mesure | contrôle |
|---|---|---|---|
| **N6.1** | **le corps exact à deux identités** : comptes + ordre + niveaux, produit premier, hash | même sac → même produit ; mélange → hash différent | texte différent → produit différent ; non-sens → `inconnu` |
| **N6.1a** | **le format** : le corps sérialisable, versionné, refusé | 12 refus nommés, aller-retour, coût | une clé d'annotation dans le corps → refus |
| **N6.2c** | **la calibration floue** : le degré est-il une confiance ? | le seuil `vrai` est mesuré ; la présence est stable | l'absence ne se certifie pas ; l'`inconnu` n'est pas la stabilité |
| **N6.3a** | **la cible française** : un lexique V14 par projection parallèle | un signal cross-lingue > hasard, contrôlé par permutation | un lexique n'est pas une identité : il va dans l'annotation |
| **N6.4** | **le bloc `preuve`** : le monde mathématique comme bloc | 42/42, preuves altérées rejetées, rejeu identique | le fragment est un jouet ; la composition reste à mesurer |
| **N6.2** | **la sonde des atomes** : l'état du natif contient-il les atomes de la traduction ? | R² hors échantillon > null | permutations des cibles |
| **N6.3** | **le chef `v14`** : degrés prédits par le natif | R² > sonde, ou `inconnu` calibré | ablation du chef |
| **N6.4** | **le bloc `preuve`** : le corpus d'or CIC rejoué dans un bloc Drave | 42/42 | un octet altéré → rejet |
| **N6.5** | **le port `langue` + généalogie** : langue, famille, split | famille > hasard à écriture contrôlée | split de langue |
| **N6.6** | **le banc à trois colonnes** : la composition contre chaque monde seul | aucune régression | le meilleur des trois |
| **N6.6f** | **l'exécution par le moteur** : `drvm_infere` exécute `identite` et `flou` sur un texte | document RSN valide, identique au codec, trace déterministe — 11/11 | kind inconnu → `RSN_BLOC` ; corrompu → `RSN_HASH` (code 3) |

**La première action** est **N6.1** (le contrat), puis **N6.2** (la sonde) : ils ne demandent ni
entraînement ni GPU, et ils disent si le reste vaut la dépense.

## 11. Ce qui pourrait rendre ce programme faux

1. **Le flou est décoratif.** Si les degrés n'ajoutent rien au corps exact + la prédiction neurale —
   si l'`inconnu` ne prédit pas l'erreur —, le monde flou est un vocabulaire, pas une garantie.
2. **Le mathématique ne tire jamais.** Si le bloc `preuve` ne sert aucune tâche (le corpus CIC est un
   jouet), le monde mathématique est un ornement. Le critère : une tâche réelle où la preuve tranche
   là où le neuronal et le flou ne peuvent pas.
3. **Le neuronal ne porte pas les atomes.** Si la sonde est nulle et que l'entraînement d'un chef
   n'améliore pas, l'intégration est un **re-labeling** : le natif reste un prédicteur, et les atomes
   restent un lexique à côté.
4. **Le contrat est trop cher.** Si le corps exact (comptes, ordre, niveaux) coûte plus que le gain
   d'identité, la composition n'est pas rentable — la mesure est le coût par token, pas l'élégance.
5. **La généalogie contamine le corps.** Si la langue entre dans le corps (directement ou par le
   lexique), deux traductions du même sens n'ont plus la même identité : c'est l'anti-patron déjà
   nommé (« l'annotation dans le corps »).

## 12. Les questions ouvertes

| question | ce qui la trancherait |
|---|---|
| **la granularité du corps** : par token, par segment, par phrase ? | le coût et la stabilité du hash sur des paraphrases |
| **les seuils Ł3** : τ_haut, τ_bas — fixes ou calibrés par langue ? | une courbe de fiabilité par langue |
| **l'`inconnu`** : le déclarer par le lexique, par le modèle, ou par les deux ? | l'accord entre les deux sources sur un corpus annoté |
| **le chef `v14`** : distillation du lexical ou supervision humaine ? | le budget d'annotation et l'écart au gold |
| **le produit de premiers** : jusqu'où tient-il (comptes grands, overflow) ? | un test à 10⁶ tokens, et un codec d'entiers |
| **la preuve** : quel fragment de la logique est utile au modèle ? | une tâche où le noyau tranche |

## 13. Où lire la suite

- **L'écart mesuré** (ce qui manque aux deux) : [`reports/rapport-ecart-natif-nipada.md`](../../reports/rapport-ecart-natif-nipada.md).
- **Le contrat RSN** : [`modele-natif.md`](modele-natif.md) § 2 et [`protocole-semantique.md`](protocole-semantique.md).
- **Le corps à deux identités** : [`reports/rapport-rsn-atomes.md`](../../reports/rapport-rsn-atomes.md).
- **La sonde des atomes** : [`reports/rapport-sonde-atomes.md`](../../reports/rapport-sonde-atomes.md).
- **La généalogie** : [`genealogie-des-langues.md`](genealogie-des-langues.md).
- **Le plan et l'état** : [`roadmap-n-natif.md`](../pilotage/roadmap-n-natif.md) · [`en-cours.md`](../pilotage/en-cours.md).
