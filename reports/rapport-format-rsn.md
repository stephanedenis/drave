# Le format RSN v0 — le sens devient un fichier qu'on refuse

> **Ligne de roadmap** : **N6.1a** (les trois mondes) · **Date** : 2026-11-27
> **Verdict** : ✅ **le contrat est devenu un format.** Le codec encode le corps exact (comptes,
> ordre, niveaux), les deux identités (produit de premiers, hash), l'annotation floue, et **refuse**
> tout ce qui n'est pas conforme : **12/12** refus nommés dans l'autotest, aller-retour canonique,
> **8/8** documents de la DUDH valides, **0** refus. Le coût est mesuré : corps **416 o** en moyenne
> (2,1–3,0× le texte), document **1 106 o** (3,3–13,1×), encodeur **0,036 ms**, vérificateur
> **0,056 ms** — la construction du corps (décomposeur) coûte **7,8 ms**, trois ordres de grandeur
> au-dessus. **Ce qui n'est pas encore fait** : le moteur DRVM ne connaît pas les blocs `identite`,
> `flou`, `preuve` ; le format est un **sidecar**, pas une porte du moteur.
> **Dispositif** : 8 articles de la DUDH anglaise ; le corps construit par le décomposeur à graphe de
> Panini (7 542 mots, MWE désactivés pour une boucle de l'instrument — voir § 6) ; le codec
> [`../tools/rsn_codec.py`](../tools/rsn_codec.py) ; la spécification
> [`../docs/implantation/format-rsn.md`](../docs/implantation/format-rsn.md).
> **Contrôles négatifs** : 12 refus (format, version, clé, atome, compte, flottant, ordre, niveaux,
> hash, produit, fuite, clé en trop), l'aller-retour canonique, et **le hash qui ne couvre pas
> l'annotation**.
> **Ce qui pourrait le rendre faux** : la quantification par atome dominant ; les niveaux
> heuristiques ; le produit qui grandit ; le sidecar qui n'est pas encore une porte ; la
> canonicalisation qui est une convention. Voir § 6.
> **JSON** : [`format-rsn.json`](format-rsn.json) · **Codec** :
> [`../tools/rsn_codec.py`](../tools/rsn_codec.py) · **Théorie** :
> [`../docs/theorie/trois-mondes.md`](../docs/theorie/trois-mondes.md).

## 1. Pourquoi un format, et pas une structure en mémoire

Le corps à deux identités existait en mémoire ([fiche](rapport-rsn-atomes.md)). Une structure en
mémoire ne se **rejoue** pas, ne se **refuse** pas, ne se **compare** pas entre deux machines. Le
format RSN existe pour trois raisons, et chacune est une propriété mesurable :

| propriété | ce qu'elle demande | où elle se mesure |
|---|---|---|
| **identité calculable** | `produit` et `hash` sont des fonctions du corps | deux encodages du même corps → même hash |
| **refus explicite** | l'inconnu est une erreur, pas une extension | 12 refus nommés, chacun avec son code |
| **coût mesurable** | la taille, le temps, le nombre de tokens | le tableau § 3 |

## 2. Le fichier et le corps

Un `.rsn.json` à **six clés** : `format`, `version`, `corps`, `annotation`, `identites`, `sha256`.
Le corps ne contient **jamais** un flottant, une langue, une date, une confiance, un degré. Ces
choses sont dans l'annotation, et l'annotation **n'entre pas dans le hash**.

**La canonicalisation** : JSON à clés triées, séparateurs `,` et `:`, UTF-8 ; le hash est le SHA-256
de cette forme. Un corps non canonique est refusé à la lecture : un corps qui ne se rejoue pas n'est
pas un corps.

## 3. La mesure — 8 documents, 0 refus

| article | jetons | corps (o) | doc (o) | corps / texte | doc / texte | produit (ch.) | refus |
|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 30 | 449 | 1 122 | 2,6× | 6,6× | 11 | aucun |
| 2 | 77 | 1 008 | 1 723 | 1,9× | 3,3× | 32 | aucun |
| 3 | 12 | 199 | 878 | 3,0× | 13,1× | 4 | aucun |
| 4 | 20 | 294 | 980 | 2,6× | 8,7× | 4 | aucun |
| 5 | 16 | 254 | 946 | 2,7× | 10,0× | 5 | aucun |
| 6 | 13 | 199 | 887 | 2,6× | 11,7× | 3 | aucun |
| 7 | 39 | 522 | 1 225 | 2,1× | 4,9× | 10 | aucun |
| 8 | 27 | 399 | 1 087 | 2,4× | 6,6× | 9 | aucun |

**Le coût, en temps** : la construction du corps (le décomposeur) coûte **7,82 ms** par article ;
l'encodage **0,036 ms** ; la vérification **0,056 ms**. Autrement dit, **le format ne coûte rien** :
c'est l'instrument qui coûte. C'est une bonne nouvelle pour l'usage optimisable : une fois le corps
produit, l'identité, la vérification et la comparaison sont gratuites.

**Le coût, en taille** : le corps est **2,1–3,0×** le texte ; le document complet **3,3–13,1×**. Le
document est dominé par l'**annotation** (les 14 degrés, le statut Ł3, les métadonnées), surtout sur
les textes courts. C'est le premier levier d'optimisation : **une annotation creuse** (ne garder que
les degrés non nuls), et un corps **incrémental** (Merkle par bloc, produit par compte). La version 0
paie la simplicité ; la version 1 doit payer la taille.

## 4. Les refus — 12/12

L'autotest construit 12 documents fautifs et vérifie que le codec rend **le** refus attendu :

| refus | code | ce qu'il empêche |
|---|---|---|
| format inconnu | `RSN_FORMAT` | un GGUF qui s'appelle RSN |
| version inconnue | `RSN_VERSION` | un format qui change en silence |
| clé en trop | `RSN_CLE` | une extension non déclarée |
| atome inconnu | `RSN_ATOME` | un symbole hors des 14 |
| compte négatif | `RSN_COMPTE` | un compte qui n'existe pas |
| flottant | `RSN_FLOTTANT` | un degré dans le corps (la fuite du flou) |
| ordre inconnu | `RSN_ORDRE` | un symbole hors des 14 (hors `·`) |
| niveaux incohérents | `RSN_NIVEAUX` | un rôle sans token |
| hash faux | `RSN_HASH` | un corps modifié après coup |
| produit faux | `RSN_PRODUIT` | une identité qui ne suit pas les comptes |
| fuite | `RSN_FUITE` | la langue, la confiance ou le degré dans le corps |
| clé en trop (corps) | `RSN_CLE` | une clé d'annotation déguisée |

**Le refus `RSN_FUITE` est le plus important** : c'est l'anti-patron « l'annotation dans le corps »
que la théorie nomme depuis le début. Le codec le refuse **avant** de vérifier le hash — un corps qui
contient sa langue n'a pas d'identité neutre.

## 5. L'intégration DRVM — ce qui est fait, ce qui ne l'est pas

**Fait** : le format, le codec, les refus, la spécification ([`format-rsn.md`](../docs/implantation/format-rsn.md)
§ 7) qui déclare la section `rsn` du manifeste et les trois kinds (`identite`, `flou`, `preuve`).

**Pas fait** : le moteur numpy de `drave-n0` est un **forward** de l'architecture, pas un exécuteur de
graphe général ; il ne connaît pas ces kinds. Le sidecar est donc un **outil**, pas une **porte**. La
porte est N6.6 (le banc à trois colonnes) : un modèle qui rend un `rsn` invalide doit être **refusé**
par le moteur, comme un DRVM qui nomme un bloc inconnu.

**Ce que le moteur doit gagner** : une section `rsn` dans le manifeste ; le refus d'un `kind`
inconnu (la règle existante s'y étend) ; la trace de l'identité (le hash) dans le rejeu ; et le coût
par bloc (le format est gratuit, l'instrument ne l'est pas).

## 6. Ce qui pourrait rendre cette fiche fausse

1. **La quantification par atome dominant.** Le corps ne garde qu'un atome par token ; un token à deux
   atomes proches rend le hash instable. Le remède est la quantification par **seuils** (tous les
   atomes au-dessus de τ), et c'est une version 1.
2. **Les niveaux sont heuristiques.** Les rôles viennent de `l2_syntax`, pas d'un gold. Ils sont dans
   le hash : un rôle instable change l'identité ordonnée. À refaire avec le gold J4.
3. **Le produit grandit.** À 10⁶ tokens, les exposants sont grands (des centaines de chiffres) :
   exact, mais il faut un codec d'entiers et un test à l'échelle.
4. **Le sidecar n'est pas une porte.** Tant que le moteur ne refuse pas un `rsn` invalide, le format
   est un outil. La porte est N6.6 ; sans elle, « le format refuse » est une propriété du codec, pas
   du système.
5. **La canonicalisation est une convention.** Un changement de sérialisation change tous les hash.
   C'est une version de format (`version: 0`), pas une erreur — mais elle doit être déclarée, et elle
   l'est.
6. **Un défaut de l'instrument, contourné et déclaré.** La boucle MWE de `V14Projector.project`
   n'incrémente pas `i` quand elle trouve une expression multi-mots : elle **boucle à l'infini** sur
   un texte qui en contient une (DUDH article 26). Les deux outils désactivent les **57 MWE** ; le
   corps perd les expressions, pas les mots simples. C'est un défaut de l'instrument, pas du format,
   et il est écrit ici pour que personne ne le redécouvre.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/rsn_codec.py`](../tools/rsn_codec.py) | le codec : encoder, vérifier, autotest, construire |
| [`format-rsn.json`](format-rsn.json) | les 8 documents complets + les 12 refus + les coûts |
| [`../docs/implantation/format-rsn.md`](../docs/implantation/format-rsn.md) | la spécification v0 |
| [`rapport-rsn-atomes.md`](rapport-rsn-atomes.md) | le corps à deux identités (la mesure fondatrice) |
| [`../docs/theorie/trois-mondes.md`](../docs/theorie/trois-mondes.md) | la théorie (le contrat, N6) |

Reproduction :

```bash
python3 tools/rsn_codec.py --autotest     # 12/12 refus + aller-retour
python3 tools/rsn_codec.py --articles 8   # 8 documents, 0 refus, les coûts
```

## 8. Verdict

- **Le contrat est un format** : six clés, un corps exact, une annotation floue, deux identités,
  **12/12** refus, aller-retour, **8/8** documents valides.
- **Le format est gratuit, l'instrument ne l'est pas** : encodeur **0,036 ms**, vérificateur
  **0,056 ms**, corps **7,82 ms** — optimiser l'instrument, pas le codec.
- **La taille est le premier levier** : le corps est **~2,5×** le texte, le document **~8×** ; une
  annotation creuse et un corps incrémental sont la version 1.
- **La porte manque** : le moteur ne refuse pas encore un `rsn` invalide. C'est N6.6, et c'est ce qui
  transformera l'outil en contrat de système.
