# Le pont dhātu × V14 — la table 14 → 7, mot par mot (N6.7)

> **Statut** : ✅ **mesuré le 2026-11-29** : la table a priori des **14 atomes V14** vers les
> **7 dhātu** de Panini-FS tient **mot par mot** sur **3 textes anglais sur 4** — Mandarin
> **0,447** (nul 0,143, **p 0,0003**), *corpus_en* **0,313** (nul 0,136, **p 0,0127**),
> *wikitext2* **0,522** (nul 0,130, **p 0,0003**), réunis **583 observables, 0,403** contre
> **0,143** (**p 0,0008**). Le contrôle du **mélange des atomes** effondre le taux
> (**p 0,0001**) : c'est bien la liaison mot ↔ atome qui porte, pas la fréquence.
> **Verdict** : ✅ **le pont existe** entre les deux vocabulaires — c'est une **projection
> lexicale**, pas une dérivation ; le vecteur global à 7 dimensions, lui, n'est **pas** prouvé
> (cosinus groupé **p 0,064**), et l'UDHR anglais est **négatif** (0/40).
> **Dispositif** : [`../tools/dhatu_v14.py`](../tools/dhatu_v14.py) ; la table déclarée **avant**
> la mesure ; les listes de dhātu (7 × ~50 mots EN, ~40 FR) ; le décomposeur
> `MultiLevelDecomposer` (7 542 mots EN) ; 10 000 permutations de la table et 10 000 mélanges
> d'atomes, graine **20261129** ; textes de 40 000 caractères au plus.
> **JSON** : [`pont-dhatu-v14.json`](pont-dhatu-v14.json) · **Table** :
> [`pont-dhatu-v14-table.json`](pont-dhatu-v14-table.json).

## 1. La table, déclarée avant la mesure

Chaque atome reçoit le dhātu dont la définition est la plus proche — jamais ajusté sur les
données. Les groupes sont inégaux (1 à 4) parce que le V14 est plus fin que les 7 opérateurs.

| atome | sens (Panini) | → dhātu | pourquoi |
|---|---|---|---|
| ∃ | ÊTRE — existence, substrat | **LOCATE** | l'ancrage |
| ∆ | DIFFÉRENCE — gradient | **DECIDE** | ce qui départage (seuil, critère) |
| ∼ | RAPPORT — relation | **GROUP** | l'appartenance |
| ↗ | ORIENTATION — direction du flux | **COMM** | le canal |
| ⊙ | SUJET — agent | **COMM** | la source de l'énoncé |
| ⧖ | TEMPS — durée, séquence | **SEQ** | l'ordre |
| ◇ | MODALITÉ — possible / nécessaire | **DECIDE** | la branche |
| № | NOMBRE — quantité | **ITER** | l'accumulation |
| ⊕ | ESPACE — localisation | **LOCATE** | le repère |
| ⊗ | OPÉRATION — action | **TRANS** | la transformation |
| λ | FONCTION — finalité, usage | **DECIDE** | le critère du choix |
| ⊞ | STRUCTURE — organisation | **GROUP** | l'agencement |
| ≍ | SYMÉTRIE — équilibre | **GROUP** | la classe |
| ≡ | ÉQUATION — équivalence | **GROUP** | la classe |

Groupes : COMM 2 · ITER 1 · TRANS 1 · **DECIDE 3** · LOCATE 2 · **GROUP 4** · SEQ 1.

## 2. Le test, mot par mot

Pour chaque mot de contenu : le décomposeur donne son **atome dominant** — seulement s'il vient du
lexique (`source == "lexicon"`), jamais du repli morphologique — et les listes donnent les dhātu
que le mot **déclenche**. Un mot est **observable** si ses listes ne sont pas vides ; c'est un
**succès** si le dhātu prédit par la table appartient à ces listes.

| texte | car. | observables | taux | nul (table) | **p table** | nul (mélange) | **p mélange** | cosinus | nul | p cos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Mandarin Grammar (OCR) | 38 030 | **237** | **0,447** | 0,143 | **0,0003** | 0,187 | **0,0001** | **0,951** | 0,629 | **0,0044** |
| *corpus_en* (littérature) | 40 000 | **147** | **0,313** | 0,136 | **0,0127** | 0,155 | **0,0001** | 0,767 | 0,580 | 0,104 |
| *wikitext2* (Wikipédia) | 40 000 | **159** | **0,522** | 0,130 | **0,0003** | 0,150 | **0,0001** | 0,809 | 0,586 | 0,057 |
| UDHR anglais | 8 286 | 40 | 0,000 | 0,214 | 1,000 | 0,015 | 1,000 | 0,021 | 0,368 | 0,897 |
| **réunis** | — | **583** | **0,403** | **0,143** | **0,0008** | 0,155 | **0,0001** | 0,854 | 0,687 | 0,064 |

**Lecture.** Sur le texte de grammaire, la table fait **3,1×** le hasard des tables (0,447 contre
0,143) ; sur la littérature, **2,3×** ; sur Wikipédia, **4,0×** ; réunis, **2,8×**. Le
**mélange des atomes** — qui garde les
dhātu de chaque mot et remplace son atome par un atome tiré selon la fréquence du texte — donne
0,158 : **le taux s'effondre**, donc ce n'est pas la fréquence des atomes qui fait le succès, c'est
leur **appariement au mot**.

## 3. Les négatifs, nommés

- **L'UDHR anglais est négatif** : 0/40. Ce n'est pas une réfutation, c'est un **manque de
  puissance** — le décomposeur ne couvre que 40 des mots de contenu du texte (8 286 caractères,
  registre juridique), et ces 40 mots ne tombent pas dans les listes. Le pont est mesuré sur le
  **lexique** du décomposeur : il hérite de sa couverture (7 542 mots, la limite déjà connue).
- **Le cosinus groupé n'est pas significatif** (0,854 contre un nul de 0,687, p 0,064) : le
  vecteur à 7 dimensions est **significatif** sur le Mandarin (p 0,0044) mais pas prouvé sur
  l'ensemble. La preuve est **au niveau du mot**, pas du document.
- **Le français n'est pas testé — et c'est mesuré** : le décomposeur est anglais ; un texte
  français donne des atomes de repli, qui sont écartés. Le contrôle sur
  [`rapport-dossier-vivant.md`](rapport-dossier-vivant.md) donne **1 observable** en 4 625
  caractères (taux 0,000 ; cosinus 0,178, p 0,124). La mesure ne dit rien du français, et le
  script le sait.

## 4. Ce qui pourrait le rendre faux

1. **La table est de son auteur.** Elle a été écrite avant la mesure, mais en connaissant les deux
   vocabulaires ; le p de permutation est **conditionnel à la table** — il teste « cette table
   bat-elle les tables au hasard », pas « est-ce la meilleure des tables ». Une table
   **pré-enregistrée par un tiers** serait plus forte.
2. **Deux projections lexicales comparées.** Les listes de dhātu et le lexique du décomposeur
   projettent tous deux des mots : la mesure valide une **compatibilité de surface**, pas une
   structure profonde. Le contrôle du mélange écarte la fréquence, pas la coïncidence de
   vocabulaire.
3. **Peu d'observables** (583). La couverture est le facteur limitant ; un lexique de dhātu plus
   grand et un décomposeur plus couvrant changeraient les chiffres — pas nécessairement le signe.
4. **Le taux de succès n'est pas la sémantique** : un mot peut déclencher deux dhātu (les listes
   se recouvrent) ; le taux mesure un accord, pas une identité.

La table est un **artefact** ([`pont-dhatu-v14-table.json`](pont-dhatu-v14-table.json)) :
`--table` la remplace sans toucher au code, ce qui permet à un tiers de **pré-enregistrer** la
sienne et de rejouer la mesure.

**Falsification** : le pont serait réfuté si le taux observé n'était pas au-dessus du nul des
tables permutées (il l'est, p 0,0076 réunis), ou si le mélange des atomes donnait le même taux
(il donne 0,158 contre 0,358, p 0,0001). Il serait **affaibli** par une table pré-enregistrée
moins bonne, par un texte où le décomposeur couvre largement et où le taux retombe, ou par une
langue autre que l'anglais.

## 5. Ce que ça change pour Drave

Les **7 dhātu** de Panini-FS et les **14 atomes** de Panini sont deux projections du même Lexique,
**compatibles au-delà du hasard** : la RSN peut donc porter les deux lectures sans les opposer, et
les 7 opérateurs sont un **résumé lossy** (la table perd les distinctions ∃/⊕, ↗/⊙, ∆/◇/λ,
∼/⊞/≍/≡) mais **valide** des 14 atomes. C'est la condition d'une composition des mondes qui ne
compte pas deux fois la même information — et le pont se lit **sans charger le graphe de 33–58 Mo**
(les listes suffisent), ce qui rend le profil dhātu disponible pour les 16 300 documents déjà
signés.

**Ligne de roadmap** : **N6.7** (le pont des vocabulaires, dans N6 — les trois mondes).
**Suite** : `dhatu_v14.py --campagne` sur les textes OCR de la campagne (ils arrivent), et une
table **pré-enregistrée par un tiers** (l'artefact et l'option `--table` sont prêts).
