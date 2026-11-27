# Une cible V14 française — le lexique par projection parallèle

> **Ligne de roadmap** : **N6.3a** (les trois mondes) · **Date** : 2026-11-27
> **Verdict** : ✅ **la cible française existe, et elle porte un signal.** Sur **1 000** paires
> FR/EN d'OpenSubtitles, le lexique français apprend **2 265** mots par projection parallèle ; sur
> **200** paires tenues à l'écart, la corrélation **centrée** entre la signature prédite et la
> signature anglaise vaut **+0,209**, le **MRR** vaut **0,044** contre **0,029** de hasard, et la
> permutation de l'appariement donne **p = 0,013** (300 permutations). Le signal est **faible mais
> réel** ; la couverture est **57 %**. **La vérification qualitative est nette** : l'atome ⧖ TEMPS
> apprend `aujourd'hui, semaine, demain, hier, moment` — il a trouvé le temps sans qu'on le lui dise.
> **Dispositif** : `data/opensubtitles/opensubtitles_fr_en.json` (1 000 paires) ; la cible est la
> signature V14 **anglaise** (décomposeur à graphe, 7 542 mots) ; les traits sont les **mots de
> contenu français** ; le lexique est le **centroïde centré** des signatures des paires où le mot
> apparaît ; la prédiction est `Ybar + moyenne(L[w])` ; **découpage par paire** (800/200), jamais par
> mot.
> **Contrôles négatifs** : permutation de l'appariement (300 fois), et le hasard du retrieval
> (1/200). Les trois voies mortes sont documentées : le pipeline français de Panini est **dominé par
> le template** (tous les mots rendent la même signature), le lexique de base fait **391 mots**, et
> la projection sur **30** articles de la DUDH est au hasard (un mot qui n'apparaît que dans
> l'article tenu à l'écart n'a pas de centroïde).
> **Ce qui pourrait le rendre faux** : le corpus est **parlé** (sous-titres), le lexique est un
> centroïde (pas une régression), la couverture est de 57 %, la cible anglaise a son propre bruit,
> et la projection mesure la **co-occurrence** des mots dans la paire, pas leur sens. Voir § 5.
> **JSON** : [`v14-francais.json`](v14-francais.json) · **Lexique** :
> [`v14-lexique-fr.json`](v14-lexique-fr.json) · **Outil** :
> [`../tools/v14_francais.py`](../tools/v14_francais.py).

## 1. La question, et les trois voies mortes

Le chef `v14` du natif a besoin d'une cible **dans la langue du modèle**. Jusqu'ici, trois voies
avaient échoué :

| voie | ce qui a été essayé | pourquoi elle est morte |
|---|---|---|
| **le pipeline de Panini** | `sign_text_encyclopaedic` sur des mots français | **dominé par le template** : « liberté », « dignité », « droits » et « esclavage » rendent la **même** signature |
| **le lexique de base** | `MultilingualLexicon('fra')` | **391 mots** binaires : trop peu pour la DUDH |
| **la projection sur la DUDH** | 30 articles parallèles | au hasard (MRR = 1/30) : un mot qui n'apparaît que dans l'article tenu à l'écart n'a **pas de centroïde** |

La quatrième voie est celle qui marche pour un lexique : un **corpus parallèle de phrases**. Il y
en a un dans le dépôt : `data/opensubtitles/opensubtitles_fr_en.json` (1 000 paires) et le TMX
complet (1,2 Go).

## 2. Le dispositif

| pièce | choix |
|---|---|
| **corpus** | 1 000 paires FR/EN d'OpenSubtitles |
| **cible** | la signature V14 **anglaise** de la paire (décomposeur à graphe, 7 542 mots) |
| **traits** | les mots de contenu **français** de la paire (mots vides retirés) |
| **lexique** | `L[w] = moyenne(Y_a − Ȳ)` sur les paires d'entraînement qui contiennent `w` |
| **prédiction** | `Ȳ + moyenne(L[w])`, normalisée |
| **découpage** | **par paire** : 800 entraînent le lexique, 200 le testent |
| **inférence** | 300 permutations de l'appariement |

**Pourquoi le centroïde centré.** `Y_a − Ȳ` retire le profil commun à toutes les paires (∃ domine
partout) ; ce qui reste est la **déviation** de la paire, et le lexique apprend quelle déviation un
mot transporte. Sans le centrage, la corrélation « prédite vs vraie » vaut 0,97 — c'est le profil
moyen, pas le signal. C'est le piège que la DUDH avait révélé.

## 3. Le résultat

| mesure | valeur |
|---|---:|
| corrélation **centrée** (200 paires de test) | **+0,209** |
| **MRR** (test 200) | **0,0439** |
| MRR au hasard | 0,0294 |
| couverture des mots de test | 57,4 % |
| **p** (permutation de l'appariement) | **0,013** |
| nul (300 permutations) | 0,0300 ± 0,0052 |
| lexique | **2 265** mots |

**Trois lectures.**

1. **Le signal est réel** : p = 0,013, et le MRR est **1,5×** le hasard. Un lexique appris sans
   dictionnaire, sans embedding, sans supervision, retrouve la signature anglaise d'une phrase
   française mieux que le hasard.
2. **Il est faible** : MRR 0,044, corrélation 0,21. Ce n'est pas une signature qu'on puisse utiliser
   comme identité ; c'est une **annotation** — exactement le statut que le contrat lui donne.
3. **La couverture est la limite** : 57 % des mots de test sont dans le lexique d'entraînement. Le
   corpus de 800 paires est petit ; le TMX complet (1,2 Go) en donnerait beaucoup plus.

## 4. La vérification qualitative — ⧖ a trouvé le temps

Les mots les plus forts par atome (fréquence ≥ 3 paires) :

| atome | mots appris (extrait) | lecture |
|---|---|---|
| **⧖ TEMPS** | `aujourd'hui`, `semaine`, `demain`, `hier`, `moment` | **le temps, sans qu'on le lui dise** |
| ⊗ OPÉRATION | `plein`, `demandé`, `cru`, `vient`, `est-ce` | l'acte, le verbe |
| ⊞ STRUCTURE | `présente`, `retour`, `malade`, `plein`, `famille` | la cohésion |
| ⊕ ESPACE | `es-tu`, `hein`, `dites`, `bateau`, `voudrais` | bruité (le sous-titre parle) |
| ∃ ÊTRE | `dites`, `fiche`, `peur`, `parce`, `pourrais` | bruité |

**Le contraste est instructif** : l'atome **⧖** est net, les atomes de **relation** (⊕, ∃) sont
bruités. C'est cohérent avec la nature du corpus : des sous-titres parlés, où le temps est explicite
(« demain », « hier ») et où l'espace est métaphorique. Un corpus littéraire (Verne, déjà aligné)
donnerait un autre profil — c'est la prochaine mesure.

## 5. Ce qui pourrait rendre cette fiche fausse

1. **Le corpus est parlé.** OpenSubtitles est du dialogue sous-titré : le vocabulaire et la syntaxe
   ne sont pas ceux de la DUDH ni de la Wikipédia. Le lexique est **valide pour ce domaine** ; son
   transfert à la DUDH est une autre mesure.
2. **Le centroïde n'est pas une régression.** Il mesure la **co-occurrence** du mot avec la
   déviation de la paire, pas le sens du mot. Un mot qui apparaît dans des paires très diverses
   s'approche de zéro ; un mot rare porte la déviation d'une seule paire (bruit). Le filtre
   « fréquence ≥ 3 » limite le bruit, il ne l'élimine pas.
3. **La cible a son bruit.** La signature anglaise vient d'un décomposeur à lexique : elle est
   elle-même une approximation (repli morphologique, couverture). Le lexique apprend la cible **et
   son bruit**.
4. **La couverture.** 57 % : les 43 % de mots hors lexique ne contribuent pas à la prédiction, et
   leur silence n'est pas distingué d'une absence d'atome. C'est la règle `inconnu` du contrat : la
   couverture doit être dans l'annotation, pas dans le corps.
5. **La taille du test.** 200 paires, un seul découpage (graine 0). Un split répété (5 folds)
   donnerait une estimation plus stable ; le p = 0,013 est la seule inférence, et elle est
   permutationnelle.
6. **Le MWE.** Le décomposeur a une boucle infinie sur les expressions multi-mots (DUDH article 26) ;
   les 57 MWE sont désactivés dans l'instrument. C'est déclaré dans [la fiche du format](rapport-format-rsn.md) § 6.

## 6. Ce que cela change pour la suite

| action | pourquoi | mesure |
|---|---|---|
| **N6.3b — le chef `v14`** | la cible existe ; l'état du natif la porte-t-il ? | un ridge `z(FR) → v14(EN)` entraîné sur 800 paires, testé sur 200 |
| **N6.3c — le lexique sur le TMX** | la couverture de 57 % limite tout | 10× plus de paires ; la couverture et le MRR |
| **N6.3d — le corpus littéraire** | Verne est déjà aligné (`data/alignement/verne_fr_en.json`) | le même protocole, un autre genre |
| **N6.2b — la sonde in-language** | la cible française change la question | `z(FR) → v14_FR` (lexique), avec le contrôle de circularité |

**Le point de conception** : ce lexique est une **annotation**, pas une identité. Il ne remplace pas
le corps exact ; il donne au chef une cible et au flou une couverture. Le contrat du format RSN le
range à sa place : `degres` dans l'annotation, `couverture` dans l'annotation, `inconnu` dans le
statut.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/v14_francais.py`](../tools/v14_francais.py) | le lexique, la projection, le découpage, la permutation |
| [`v14-francais.json`](v14-francais.json) | les mesures, les contrôles, les top mots |
| [`v14-lexique-fr.json`](v14-lexique-fr.json) | les **2 265** mots × 14 atomes appris |
| [`rapport-sonde-atomes.md`](rapport-sonde-atomes.md) | la sonde (négative) qui a motivé la cible |
| [`rapport-format-rsn.md`](rapport-format-rsn.md) | le format qui range le lexique dans l'annotation |

Reproduction :

```bash
python3 tools/v14_francais.py --paires 1000 --test 200 --permutations 300
```

## 8. Verdict

- **La cible française existe** : 2 265 mots, une corrélation centrée de **0,21**, un MRR de
  **0,044** contre 0,029 de hasard, **p = 0,013**.
- **Le signal est réel et faible** : c'est une **annotation**, pas une identité — le contrat le
  range déjà à sa place.
- **La vérification qualitative est nette** : ⧖ a appris le temps (`demain`, `hier`, `semaine`,
  `aujourd'hui`).
- **La limite est la couverture** (57 %) : la prochaine mesure est le TMX complet ou le corpus
  littéraire, puis le chef `v14` (N6.3b) qui testera si l'état du natif porte cette cible.
