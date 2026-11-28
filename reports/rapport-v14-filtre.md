# Le filtre de noms du lexique — il retire du signal, pas du bruit

> **Ligne de roadmap** : **N6.3e2** (les trois mondes) · **Date** : 2026-11-28
> **Verdict** : ❌ **le filtre de noms ne paie pas.** Sur 2 000 paires (5 folds), retirer les mots
> majoritairement capitalisés hors début de phrase **baisse** le MRR (0,0243 contre **0,0262** pour
> la base, écart-type 0,0027) : les noms portent du **signal de paire** (un nom identifie le film ou
> la scène, donc le contenu), et les retirer retire de l'information. La **normalisation par la
> longueur** de la paire donne 0,0275 (+0,0013), soit **dans le bruit des folds** (écart-type 0,003).
> Et les noms ne sont que **6/84** des top-6 : le « les noms dominent » de N6.3c décrivait les
> **extrêmes** (les 1-2 premiers mots), pas le lexique entier.
> **Dispositif** : `tools/v14_filtre.py` ; les 2 000 paires dont les états et les cibles sont sauvés
> (`work/nuit-27-11/etats-2k.npz`) ; quatre variantes du centroïde — base, filtre, longueur
> (poids 1/len), filtre+longueur — en 5 folds ; la part de noms dans les top-6.
> **Contrôles** : la variance entre folds (le filtre est **sous** la base dans 4 folds sur 4 ; la
> longueur gagne dans 3 folds sur 4) ; et le comptage des noms dans les top-6.
> **Ce qui pourrait le rendre faux** : 2 000 paires (un sous-ensemble du corpus 30 k) ; le détecteur
> de noms est une heuristique de capitalisation ; le centroïde n'est pas le ridge (le ridge fait
> 0,0288 sur le 30 k) ; et la « lisibilité » n'est pas mesurée, seulement la part de noms.
> **JSON** : [`v14-filtre.json`](v14-filtre.json) · **Outil** :
> [`../tools/v14_filtre.py`](../tools/v14_filtre.py) · **Lexique** :
> [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md).

## 1. La question

La fiche du lexique 30 k dit : « les noms dominent les top mots ; un filtre de noms ou une pondération
IDF est la prochaine étape ». La question : **retirer les noms améliore-t-il le lexique ?** Et la
**longueur** des paires (les longues dominent le centroïde) est-elle un confondant ?

## 2. Le dispositif

| pièce | choix |
|---|---|
| corpus | les **2 000** paires dont les états et les cibles sont sauvés (sous-ensemble du 30 k) |
| variantes | **base** (centroïde), **filtre** (noms retirés), **longueur** (poids 1/len), **filtre+longueur** |
| noms | un mot est « nom » si ses occurrences **capitalisées hors début de phrase** sont majoritaires |
| évaluation | **5 folds** : le MRR et la corrélation centrée, par variante |
| lecture | la part de noms dans les **top-6** par atome |

## 3. Les résultats

| variante | MRR moyen | écart-type | corr. moyenne |
|---|---:|---:|---:|
| base | **0,0262** | 0,0027 | +0,162 |
| **filtre** | **0,0243** | 0,0027 | +0,158 |
| **longueur** | **0,0275** | 0,0029 | **+0,165** |
| filtre+longueur | 0,0261 | 0,0047 | +0,162 |

**Deux lectures.**

1. **Le filtre de noms retire du signal** : 0,0243 contre 0,0262, et il est **sous** la base dans
   **4 folds sur 4**. Les noms ne sont pas du bruit : un nom propre est un marqueur de **paire**
   (le film, le personnage), et le centroïde apprend la déviation de la paire par ses noms. Le
   retirer appauvrit le lexique.
2. **La longueur est marginale** : 0,0275 (+0,0013), gagnante dans 3 folds sur 4, mais l'écart-type
   entre folds est de 0,003 — l'effet est **dans le bruit**. Ce n'est pas un levier.

## 4. La part de noms — 6/84

Sur les top-6 par atome (84 mots), **6** sont des noms (7 %). Les exemples :

| atome | top-6 | noms |
|---|---|---:|
| ⧖ TEMPS | `troisième`, `coucheras`, `demanderons`, `studio`, `passes`, `excusez-moi` | 0 |
| ⊗ OPÉRATION | `rater`, `piloté`, `perçait`, `partez`, `pareil`, `nulle` | 0 |
| ⊞ STRUCTURE | `émotionnellement`, `gendarmes`, `catastrophe`, `journaux`, `technique`, `opération` | 0 |

**Le « les noms dominent » de N6.3c était vrai des extrêmes** (les 1-2 premiers mots de chaque
atome, sur le corpus 30 k complet), pas des top-6 ni du lexique entier. Sur ce sous-ensemble, les
top mots sont des mots **communs** — pas très sémantiques, mais pas des noms.

## 5. Ce que cela change

| action | pourquoi | mesure |
|---|---|---|
| **ne pas filtrer les noms** | ils portent du signal de paire | — |
| **tester la longueur sur le ridge** | le centroïde ne montre qu'un effet marginal | le ridge (0,0288) avec et sans poids de longueur |
| **chercher la lisibilité ailleurs** | les top mots sont communs, pas des noms | une mesure de cohérence sémantique (un juge ou un dictionnaire) |
| **le vrai levier reste le ridge** | 0,0288 contre 0,0262 au centroïde | la comparaison est déjà faite (N6.3e) |

## 6. Ce qui pourrait rendre cette fiche fausse

1. **2 000 paires** : un sous-ensemble ; le corpus 30 k complet peut se comporter autrement (les
   top mots y étaient plus bruités).
2. **Le détecteur de noms est une heuristique** de capitalisation ; il rate les noms en début de
   phrase et les mots toujours capitalisés par style.
3. **Le centroïde n'est pas le ridge** : le filtre pourrait aider le ridge (qui a plus de degrés de
   liberté) ; ce n'est pas testé ici.
4. **La lisibilité n'est pas mesurée** : on compte les noms, on ne mesure pas si les top mots sont
   sémantiquement cohérents. Un juge externe serait nécessaire.
5. **Un seul jeu de folds** (graine 0) : le filtre est sous la base dans les 4 folds, ce qui est
   robuste ; la longueur, non.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/v14_filtre.py`](../tools/v14_filtre.py) | les quatre variantes, les 5 folds, la part de noms |
| [`v14-filtre.json`](v14-filtre.json) | les MRR par fold, les top-6 |
| [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) | le lexique (la limite nommée) |
| [`rapport-chef-v14-lectures.md`](rapport-chef-v14-lectures.md) | le ridge (le vrai levier) |

Reproduction :

```bash
python3 tools/v14_filtre.py
```

## 8. Verdict

- **Le filtre de noms ne paie pas** : il baisse le MRR (0,0243 contre 0,0262) dans 4 folds sur 4.
  Les noms portent du signal de paire ; les retirer appauvrit le lexique.
- **La longueur est marginale** (0,0275, dans le bruit des folds) : ce n'est pas un levier.
- **La limite nommée de N6.3c est close par un négatif** : la lisibilité ne se règle pas en filtrant
  les noms ; le levier reste le **ridge** (0,0288) et, pour la sémantique, un juge externe.
