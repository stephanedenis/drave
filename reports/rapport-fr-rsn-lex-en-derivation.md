# Dérivation morphologique anglaise (F6) — couverture F2 46,84 → 47,99 %, sémantique 49,73 → 49,82, hash 3/3 ; T2 EN couverture 43,14 → 43,58 %, sémantique 49,11 → 49,14

> **Ligne de roadmap** : **F6** (fr-RSN, dérivation morphologique anglaise) · **Date** : 2026-12-21
> **Verdict** : ✅ **gain faible mais positif, sans régression** : la dérivation contrôlée
> par POS ajoute **19 / 35 / 44 jetons résolus** sur UDHR / Alice / Roméo EN et fait passer
> la couverture F2 de **46,84 % à 47,99 %** (+1,15 pt), le chrF sémantique macro de
> **49,73 à 49,82** (+0,0877), le `semantique_nu` de 26,11 à **26,24**, avec **hash 3/3**,
> complet exact 3/3, lignes 3/3, table 174 entrées inchangée. Sur le **test T0 anglais**
> (5 721 paragraphes), la couverture passe de **43,14 % à 43,58 %**, le sémantique de
> **49,11 à 49,14** (+0,0218), `semantique_nu` 21,64 → **21,67**, table 180 → **181
> entrées**, miroir hash 100 %, fuite train/test 0, `de`/`es` toujours refusés. **Contrôle
> négatif** : sans filtre POS (prototype), 24 / 151 / 194 jetons résolus mais des fausses
> bases (`better→bet`, `master→mast`, `peter→pet`, `hatter→hat`, `dinner→din`,
> `mansion→mane`) → **dérivation non gatée rejetée** ; avec POS : 19 / 37 / 49 (dont les
> 19/35/44 du banc F2 après flexions). **Limites** : gain faible, vecteurs de base réutilisés
> comme approximation du sens dérivé, faux positifs rares (`position→posit`,
> `posterity→poster`), POS heuristique, 3 documents F2 + test T0, lexique Panini externe,
> pas de gold humain. **JSON** : [`fr-rsn-lex-en-derivation.json`](fr-rsn-lex-en-derivation.json) ·
> **F2** : [`fr-rsn-en.json`](fr-rsn-en.json) · **T2** : [`fr-rsn-t2.json`](fr-rsn-t2.json) ·
> **Outil** : [`../tools/fr_rsn_lex_en.py`](../tools/fr_rsn_lex_en.py) ·
> **Tests** : [`../tools/tests/test_fr_rsn_lex_en.py`](../tools/tests/test_fr_rsn_lex_en.py) (4).

## 1. Les règles de dérivation

Ajoutées à `candidats_morphologiques(mot, pos)` de
[`../tools/fr_rsn_lex_en.py`](../tools/fr_rsn_lex_en.py), **après** les flexions F4/F4-bis
(qui restent inchangées) et **seulement si** le POS heuristique du mot observé est :

| POS observé | suffixes | base candidate (au lexique, longueur minimale) |
|---|---|---|
| `NOUN` | `-ness`, `-ity` | radical ≥ 3/4, `i→y` autorisé (`happiness→happy`, `nationality→national`) |
| `NOUN` | `-ment` | radical ≥ 4 (`government→govern`, `banishment→banish`) |
| `NOUN` | `-ation` → `+ate` ; `-tion`/`-sion` → `+t`/`+e` | radical ≥ 4 (ation) ou ≥ 5 (`operation→operate`, `production→produce`, `affection→affect`) |
| `ADJ` | `-ful`, `-less` | radical ≥ 3 (`beautiful→beauty`, `fearful→fear`, `hopeless→hope`) |
| `ADJ` | `-able`, `-ible` | radical ≥ 4 (`reasonable→reason`, `available→avail`, `comfortable→comfort`) |
| `ADJ` | `-ous` (radical ≥ 4, ne finit pas par `u`), `-ive`, `-al` | radical ≥ 4 (`furious→fury`, `effective→effect`, `natural→nature`, `professional→profession`) |
| `ADJ` | `-er`, `-est` | base ≥ 3 dont le POS heuristique est `ADJ`/`ADV` (`higher→high`, `longer→long`) |

Le vecteur V14 de la base est réutilisé **tel quel** ; aucune sémantique de dérivation
n'est inventée. La dérivation n'est appliquée qu'au pack `en` (le français, le codec et la
structure/style ne changent pas). `extension_lexicale="morphologie"` reste le défaut.

## 2. F2 : avant / après

| document | couverture avant | **couverture après** | inconnu | confiance | chrF sém. avant → après | chrF nu avant → après |
|---|---:|---:|---:|---:|---:|---:|
| `udhr_en` | 0,5742 | **0,6030** | 0,3970 | 0,1773 | 42,64 → **42,80** | 25,39 → 25,67 |
| `alice_en` | 0,4369 | **0,4397** | 0,5603 | 0,1356 | 58,72 → **58,77** | 29,73 → 29,77 |
| `romeo_en` | 0,3940 | **0,3971** | 0,6029 | 0,1225 | 47,84 → **47,89** | 23,21 → 23,28 |
| **macro / moyenne** | **0,4684** | **0,4799** | **0,5201** | — | **49,73 → 49,82** | **26,11 → 26,24** |

**Contrôles** : RSN valides 3/3, complet exact 3/3, lignes 3/3, **miroir hash sémantique
3/3**, table 174 entrées, 0 ligne longue partagée ; sonde de style EN 100 % (p 0,045)
inchangée. Jetons résolus par morphologie : 60 → **79** (UDHR), 1 143 → **1 178** (Alice),
827 → **871** (Roméo).

## 3. T2 : avant / après (test T0 anglais, 5 721 paragraphes)

| métrique | avant F4-bis | après F6 |
|---|---:|---:|
| couverture moyenne | 0,4314 | **0,4358** |
| inconnu moyen | 0,5686 | **0,5642** |
| confiance moyenne | 0,1359 | **0,1372** |
| chrF sémantique moyen | 49,1145 | **49,1363** |
| `semantique_nu` moyen | 21,6417 | **21,6715** |
| delta sémantique − nu | +27,4728 | **+27,4648** |
| table (entrées) | 180 | **181** |
| miroir hash sémantique | 100 % | **100 %** |
| fuite lignes longues train/test | 0 | **0** |

Le module **français** T2 est inchangé (couverture 0,5728, sémantique 44,0907, nu 18,0176) ;
`de`/`es` restent refusés (`FR_RSN_LANGUE`). Durée T2 : 92,0 s.

## 4. Contrôle négatif et ce qui pourrait rendre le résultat faux

1. **Dérivation sans filtre POS rejetée** : le prototype non gaté résolvait 24 / 151 / 194
   jetons mais produisait des bases fausses (`better→bet`, `master→mast`, `peter→pet`,
   `hatter→hat`, `dinner→din`, `mansion→mane`) ; le filtre POS (`NOUN`/`ADJ` + contrôle
   `ADJ`/`ADV` pour `-er/-est` + longueurs minimales) réduit à 19 / 35 / 44 tout en gardant
   les dérivations utiles (`jurisdictional→jurisdiction`, `personality→personal`,
   `beautiful→beauty`, `business→busy`, `happiness→happy`).
2. **Gain très faible** : +0,09 chrF F2, +0,02 T2, +1,15 pt de couverture F2 ; sur 3
   documents F2 et un test T0, ce n'est pas une preuve de généralisation ; aucun gold humain.
3. **Sens de la dérivation approximé** : le vecteur de la base est copié ; `business` hérite
   de `busy`, `authority` de `author`, `operation` de `operate` ; c'est une approximation
   distributionnelle, pas une sémantique de dérivation.
4. **Faux positifs résiduels** : `position→posit`, `posterity→poster`, `virtuous→virtu`…
   rares mais possibles ; le POS heuristique anglais peut se tromper (`proposal` vu `ADJ`).
5. **Lexique externe** : Panini 7 542 mots reste la limite de fond (couverture 40–60 % F2,
   43,58 % T2 EN) ; la dérivation ne crée pas de sens.
6. **Défaut changé** : les RSN anglais produits avant F6 diffèrent (atomes supplémentaires
   pour les dérivés) ; `--extension-lex-en aucune` redonne la baseline 48,75.
7. **Ridge toujours non retenu** : `morphologie+modele` reste diagnostic (48,70, hash 1/3).

## 5. Décision et prochaine action

**F6 est mesuré, écrit et rejouable** : la dérivation contrôlée par POS améliore
légèrement la couverture et le sémantique sans casser le hash ni les contrôles ; elle est
intégrée au défaut `morphologie`. **Prochaine action F5** : gold de style élargi
(échantillon aléatoire, co-activation `vers/exclamatif`, calibration) ; **T2b** : modules
`de`/`es` et parité Python/Rust côté T.

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-lex-en-derivation.json`](fr-rsn-lex-en-derivation.json) | avant/après F2 et T2, règles, contrôle sans POS, limites |
| [`../tools/fr_rsn_lex_en.py`](../tools/fr_rsn_lex_en.py) | `candidats_morphologiques(mot, pos)`, `resoudre_morphologie(..., pos)` |
| [`../tools/fr_rsn.py`](../tools/fr_rsn.py) | passage du POS au résolveur (`_info_contenu_en`) |
| [`../tools/tests/test_fr_rsn_lex_en.py`](../tools/tests/test_fr_rsn_lex_en.py) | 4 tests (dont `test_derivation_controlee_pos`) |
| [`fr-rsn-en.json`](fr-rsn-en.json) · [`fr-rsn-t2.json`](fr-rsn-t2.json) | F2 et T2 régénérés |
| [`rapport-modele-fr-rsn-en.md`](rapport-modele-fr-rsn-en.md) · [`rapport-traduction-rsn-t2-fr-rsn.md`](rapport-traduction-rsn-t2-fr-rsn.md) | fiches F2/T2 mises à jour |

```bash
python3 tools/fr_rsn.py --mesurer-en --json reports/fr-rsn-en.json --work work/fr-rsn-en
python3 tools/traduction_rsn_t2_fr_rsn.py --mesurer --json reports/fr-rsn-t2.json
python3 tools/tests/test_fr_rsn_lex_en.py -v
```

## 7. Verdict

- **F2** : couverture **46,84 → 47,99 %**, sémantique **49,73 → 49,82**, nu 26,11 → 26,24,
  hash 3/3, exact 3/3, style 100 % inchangé.
- **T2 EN** : couverture **43,14 → 43,58 %**, sémantique **49,11 → 49,14**, nu 21,64 →
  21,67, hash 100 %, fuite 0, table 181 entrées ; FR inchangé.
- **Contrôle** : dérivation sans POS rejetée ; gain faible mais positif, limites nommées.
- **Reste** : F5 gold de style élargi ; T2b `de`/`es` + parité Rust.
