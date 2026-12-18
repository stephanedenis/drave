# N6.6f — Adaptateur fins-de-mots natif → 14 degrés (pièce n°2)
> **Ligne de roadmap** : N6.6f (les trois mondes, pièce n°2 de l'audit chef v14) · **Date** : 2026-12-18
> **Verdict** : ✅ l'adaptateur est **mesuré** (bornes de mots en octets, états natifs aux fins de mots, alignement sur les tokens du décomposeur) — **pas intégré** ; aucune prétention que le chef bat le lexique.
> **Chiffre** : 3 articles DUDH français : **150** mots adaptateur pour **146** tokens décomposeur, **146 appariés, 0 manquant, 4 en trop** (désalignement symétrique **1,351 %**, couverture des lettres **97,77 %**, des caractères **79,19 %**) ; `SEPARATEURS` : 148 tokens, 146 appariés, 2 en trop (**0,680 %**), mêmes tokens appariés mais 2 fins de mots internes perdues.
> **Mesure** : art. 1 34/34 appariés (0 %) · art. 2 99 vs 95, 95 appariés, 4 en trop (2,062 %, lettres 96,85 %) · art. 3 17/17 (0 %) ; couverture caractères 81,18 % / 78,97 % / 76,00 % ; `SEPARATEURS` identique art. 1 et 3, art. 2 97 vs 95 (2 en trop, 1,042 %) ; états natifs 150×384, déterministes.
> **Dispositif** : `tools/adaptateur_v14_mots.py` (`spans_mots`, `etats_fins_de_mots`, `aligner_tokens`, `mesurer_article`) ; natif `work/n2ac/mix1024-60k.drvm` ; décomposeur Panini (MWE désactivées) ; `data/udhr/_fra.txt` lignes 1–3 (= `articles.jsonl` `iso3=fra` art. 1–3, vérifié identique) ; lexique `reports/lexique-v14-30k.npz` vérifié par sha256 ; **18 tests verts**.
> **Contrôle négatif** : texte vide (0 token, 0 état), texte mélangé (spans valides, rejeu identique), UTF-8 multi-octets (`é à café` : spans `[[0,2],[3,5],[6,11]]`, indices `[1,4,10]` en **octets** pas en caractères), refus nommé **`DECOMPOSEUR_ABSENT`** (code 3 en CLI), déterminisme bit à bit (art. 3 et texte court, sha256 identiques).
> **Ce qui pourrait le rendre faux** : corpus limité à 3 articles DUDH ; le décomposeur filtre `isalpha()` et perd `d’opinion`/`d’origine` (2 tokens) ; l'adaptateur coupe les clitiques (4 mots lexicaux, dont `opinion` et `origine` couverts par le lexique) : le taux symétrique le pénalise face à `SEPARATEURS` sur ce corpus propre ; fenêtre native 1024 octets non découpée ; un seul modèle natif ; rejeu de déterminisme limité à l'art. 3 et un texte court (coût CPU).
> **Limites / pièce restante** : projection **état natif → 14 degrés indisponible** (`CHECKPOINT_CALIBRATION_ABSENTS`) : aucune tête 384→14 ni calibration sérialisée n'est fournie dans cette pièce ; l'adaptateur fournit 150 états, 55 mots couverts par le lexique et 53 paires alignées état+lexique, plus une projection lexicale de référence par article ; l'intégration n'est pas faite.
> **JSON** : [adaptateur-v14-mots.json](adaptateur-v14-mots.json) · **Work** : [../work/adaptateur-v14/etats-fins-mots-dudh.npz](../work/adaptateur-v14/etats-fins-mots-dudh.npz) · **Tests** : [../tools/tests/test_adaptateur_v14_mots.py](../tools/tests/test_adaptateur_v14_mots.py) · **Outil** : [../tools/adaptateur_v14_mots.py](../tools/adaptateur_v14_mots.py).

## 1. L'adaptateur

Le natif est un modèle d'**octets** (`Natif.etats(ids)`, 384 dimensions, fenêtre 1024) ;
le décomposeur Panini tokenise en **mots** (`rsn_atomes.surface` : `text.lower()`,
suppression de `.` et `,`, `split()`, filtre `isalpha()`) ; `etats_mots.py` approxime les
fins de mots par `SEPARATEURS` (`b" .,;:!?\n\t-'\"()"`). L'adaptateur expose :

| fonction | rôle |
|---|---|
| `spans_mots(texte)` | runs de lettres Unicode (accents précomposés + marques combinantes, ligatures `œ`), bornes **`[debut, fin)` en octets UTF-8** et `index_etat = fin - 1` (dernier octet du mot) ; aucune normalisation avant calcul des offsets ; clitiques séparés (`d’opinion` → `d`, `opinion`). |
| `etats_fins_de_mots(texte, natif)` | une passe `Natif.etats(ids)` sur tout le texte, puis `x[index_etat]` pour chaque mot ; refus `TEXTE_TROP_LONG` au-delà de la fenêtre, sans découpage silencieux. |
| `aligner_tokens(...)` | appariement ordonné exact normalisé minuscules (`SequenceMatcher`, `autojunk=False`) natif ↔ tokens du décomposeur, avec paires et listes manquants/en trop. |
| `mesurer_article(...)` | métriques des deux côtés, comparaison `SEPARATEURS`, états natifs, couverture et projection lexicale V14. |
| refus | `DECOMPOSEUR_ABSENT`, `DRVM_ABSENT`, `TEXTE_INVALIDE`, `TEXTE_TROP_LONG`, `SURFACE_INCOHERENCE`, `LEXIQUE_ABSENT`/`LEXIQUE_INVALIDE`. |

## 2. Mesure sur les 3 articles DUDH français

Source : `data/udhr/_fra.txt` lignes non vides 1–3 (art. 1 : 186 car./191 oct. ; art. 2 :
623 car./636 oct. ; art. 3 : 75 car./81 oct.) ; contenu vérifié identique aux entrées
`iso3=fra`, `art=1,2,3` de `data/udhr/articles.jsonl`.

| article | tokens adaptateur | tokens décomposeur | appariés | manquants (décomp.) | en trop (natif) | désalignement | couv. caractères | couv. lettres |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| art. 1 | 34 | 34 | 34 | 0 | 0 | 0,000 % | 81,18 % | 100,00 % |
| art. 2 | 99 | 95 | 95 | 0 | 4 | 2,062 % | 78,97 % | 96,85 % |
| art. 3 | 17 | 17 | 17 | 0 | 0 | 0,000 % | 76,00 % | 100,00 % |
| **total** | **150** | **146** | **146** | **0** | **4** | **1,351 %** | **79,19 %** | **97,77 %** |

Définitions : `taux_desalignement = (manquants_decomp + en_trop_natif) / (n_natif + n_decomp)` ;
`manquants` = tokens du décomposeur sans fin de mot appariée ; `en trop` = fins de mots
natives sans token du décomposeur ; `couverture_caracteres` = caractères des mots appariés /
caractères du texte ; `couverture_lettres` = lettres des mots appariés / lettres du texte.
Tous les spans sont valides (décodage UTF-8 identique au mot) et ordonnés.

Le désalignement de l'art. 2 vient de **deux tokens du décomposeur absents** :
`d’opinion` et `d’origine` sont rejetés par `isalpha()` (apostrophe typographique), donc
absents de `tokens_decomp`. L'adaptateur retrouve les **4 mots lexicaux** `d`, `opinion`,
`d`, `origine` ; `opinion` et `origine` sont couverts par le lexique V14.

## 3. Comparaison avec l'approximation `SEPARATEURS`

`SEPARATEURS` est reproduit à l'identique (même règle que `etats_mots.py`, y compris son
omission du dernier mot quand le texte ne finit pas par un séparateur et contient déjà un
séparateur). Sur les 3 articles DUDH :

| article | tokens `SEPARATEURS` | appariés | en trop | désalignement | couv. caractères | couv. lettres |
|---|---:|---:|---:|---:|---:|---:|
| art. 1 | 34 | 34 | 0 | 0,000 % | 81,18 % | 100,00 % |
| art. 2 | 97 | 95 | 2 (`d’opinion`, `d’origine`) | 1,042 % | 78,97 % | 96,85 % |
| art. 3 | 17 | 17 | 0 | 0,000 % | 76,00 % | 100,00 % |
| **total** | **148** | **146** | **2** | **0,680 %** | **79,19 %** | **97,77 %** |

Honnêtement : sur ce corpus propre, `SEPARATEURS` a un **taux de désalignement plus bas**
(2 tokens graphiques en trop contre 4 mots lexicaux) parce qu'il garde les élisions comme
un seul token, ce qui masque la frontière interne et ne donne pas d'état natif à la fin de
`d`. L'adaptateur apporte : des spans exacts en octets pour tout l'Unicode, un état par mot
lexical (clitiques compris), la prise en charge des textes sans séparateur final, et des
fins de mots correctes autour des emoji/ponctuations hors `SEPARATEURS`. La couverture des
tokens appariés est identique sur les 3 articles.

## 4. Contrôles négatifs et déterminisme

| contrôle | résultat |
|---|---|
| texte vide `""` | 0 token adaptateur, 0 token décomposeur, 0 état `(0,384)`, désalignement 0 ; pas d'appel natif |
| texte mélangé (caractères mélangés, graine 42) | spans valides et ordonnés, états finis, tokens rejoués identiques, 6/6 tokens appariés |
| UTF-8 multi-octets `é à café` | 8 caractères / 11 octets ; spans `[[0,2],[3,5],[6,11]]`, indices d'état `[1,4,10]` ; `é` est `[0,2]`, `à` commence à l'octet 3 (pas au caractère 2) ; `a😀b` → `[[0,1],[5,6]]` |
| décomposeur absent | `RefusAdaptateur.code == "DECOMPOSEUR_ABSENT"` (fonction) et CLI code **3** avec JSON `{"refus": "DECOMPOSEUR_ABSENT", ...}` sur stderr, aucun fichier de sortie écrit |
| texte trop long | `TEXTE_TROP_LONG` au-delà de 1024 octets (testé avec 1025 `a`) |
| déterminisme | texte court `Été à Noël, déjà !` rejoué : états bit à bit identiques (`sha256 3c509d56…`) ; art. 3 rejoué : états identiques (`sha256 2599bffc…`) |

## 5. Projection vers les 14 degrés V14

- **État natif → 14 degrés : indisponible dans cette pièce** (`CHECKPOINT_CALIBRATION_ABSENTS`).
  Aucune tête 384→14 (poids, scaler/ACP, vocabulaire) ni calibration
  (`inconnu`/`couverture`/`confiance`/`statut_l3`) n'est sérialisée ici ; ces pièces
  (checkpoint/calibration) restent hors de cette pièce et ne sont pas consommées.
- **Ce que l'adaptateur fournit** : `work/adaptateur-v14/etats-fins-mots-dudh.npz` avec
  `X` **(150, 384)**, `spans_octets` (150, 2), `indices_etats` (150,), `mots`,
  `apparie_decomp`, `lexique_couvert`, `Y_lexique` (150, 14) ; soit **150 états de fin de
  mot** et **53 paires alignées (état natif, vecteur lexique)** prêtes pour une tête.
- **Projection lexicale de référence sur les mots de l'adaptateur** (lexique
  `reports/lexique-v14-30k.npz`, sha256 vérifié, 22 999 mots) : **55/150** mots couverts
  (16/34 art. 1, 34/99 art. 2, 5/17 art. 3) ; `mots_fr` couvert à 100 % / 77,27 % / 100 %
  (16, 34, 5 mots). Vecteurs normalisés (somme 1) dans le JSON, champ
  `lexique.projection_lexique_14` par article. **Ce n'est pas** une projection des états
  natifs et cela ne mesure aucune performance du chef.

## 6. Reproduction et limites

```bash
python3 tools/adaptateur_v14_mots.py \
  --json reports/adaptateur-v14-mots.json --work work/adaptateur-v14
python3 -m unittest tools.tests.test_adaptateur_v14_mots -v   # 18/18 verts
```

Limites : 3 articles DUDH seulement ; un seul modèle natif (`mix1024-60k.drvm`, 384 d.,
fenêtre 1024, pas de découpage au-delà) ; le décomposeur perd les tokens non `isalpha()`
(apostrophes, chiffres, ponctuation collée) ; `SEPARATEURS` omet le dernier mot sans
séparateur final et ignore la ponctuation hors de sa liste ; la projection native→14 reste
à calibrer avec un checkpoint sérialisé (pièce restante) ; le rejeu de déterminisme complet
des 3 articles n'est pas fait (coût CPU : 2,3 s art. 3, 5,8 s art. 1, 20,5 s art. 2 sur
cette machine), seul l'art. 3 et un texte court sont rejoués.
