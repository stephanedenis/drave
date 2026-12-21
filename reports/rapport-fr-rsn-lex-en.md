# Extension lexicale anglaise (F4) — morphologie : couverture 38,8 → 46,8 %, chrF sémantique +0,98, hash 3/3 ; ridge de caractères : signal faible, non retenu

> **Ligne de roadmap** : **F4** (fr-RSN, extension du lexique anglais) · **Date** : 2026-12-21
> **Suite** : la décision d'activer la morphologie par défaut est dans [`rapport-fr-rsn-lex-en-bis.md`](rapport-fr-rsn-lex-en-bis.md) ; cette fiche reste le résultat F4 (défaut `aucune` à l'époque).
> **Verdict** : ✅/⚠️ **le repli morphologique est un gain net et sûr** : sur les 3 documents
> anglais du banc, la couverture des mots de contenu passe de **38,76 % à 46,84 %**
> (+8,08 pts, 60 / 1 143 / 827 jetons résolus), le chrF sémantique de **48,75 à 49,73**
> (+0,98), le `semantique_nu` de 25,03 à 26,11 (+1,08), le mode complet reste exact 3/3,
> les lignes 3/3 et le miroir hash sémantique **3/3**. En revanche, le **modèle ridge de
> caractères** (n-grammes 2–4, 1 024 dimensions, λ = 10) n'a qu'un **faible signal** :
> top1 **30,64 %** contre 26,92 % pour la constante/majorité, cosinus **0,7807** contre
> **0,7654**, MAE 0,0522 contre 0,0546, p = 0,048 (20 permutations, résolution 1/21) sur
> la découpe aléatoire ; 29,97 % / 0,7830 contre 0,7712 en découpe groupée par préfixe.
> Intégré en dernier recours (`morphologie+modele`), il sature la couverture à 100 % mais
> fait **baisser** le chrF sémantique à 48,70 (−0,05 vs lexique seul, −1,03 vs morphologie)
> et casse le miroir hash sémantique (**1/3**). **Décision** : l'extension reste **opt-in**
> (`--extension-lex-en morphologie`), le **défaut du pack `en` reste le lexique Panini
> seul** (F2 inchangé, 48,75) ; le ridge est conservé comme diagnostic/dernier recours
> documenté, pas comme défaut. **Limites** : morphologie = flexions régulières seulement
> (pas d'irréguliers, noms propres, mots jamais vus), test synthétique de formes générées,
> pas de validation humaine, lexique Panini externe (7 542 mots), 3 documents, contrôle
> ridge à 20 permutations. **JSON** : [`fr-rsn-lex-en.json`](fr-rsn-lex-en.json) ·
> **Outil** : [`../tools/fr_rsn_lex_en.py`](../tools/fr_rsn_lex_en.py) ·
> **Tests** : [`../tools/tests/test_fr_rsn_lex_en.py`](../tools/tests/test_fr_rsn_lex_en.py) (3).

## 1. Les deux apports, mesurés séparément

| apport | ce qu'il fait | où il intervient |
|---|---|---|
| **repli morphologique** | pour un mot de contenu inconnu du lexique Panini, essayer des formes de base par suffixe (possessif `'s`, pluriel `-s/-es/-ies`, passé `-ed/-ied`, participe `-ing`, adverbe `-ly`) et reprendre le **vecteur V14 exact** de la base si elle est au lexique | après le lexique, avant le modèle ; déterministe, sans apprentissage |
| **ridge de caractères** | n-grammes de caractères 2–4 avec bords `^`/`$`, hachage signé 1 024 dimensions, L2, régression ridge λ = 10 des 7 542 vecteurs V14 | dernier recours seulement (`morphologie+modele`) ; **non retenu par défaut** |

Le pack `en` par défaut (`extension_lexicale="aucune"`) est **inchangé** : `analyser_en`,
`construire_table_realisation_en` et `mesurer_en` gardent leurs sorties F2 (48,75). L'option
est exposée par l'API (`extension_lexicale=`) et le CLI (`--extension-lex-en`, `--mesurer-lex-en`).

## 2. Modèle ridge : évaluation sur le lexique Panini

Deux découpes 80/20 des 7 542 mots (graine 20261221) :

| découpe | n train / test | top1 | majorité | cosinus | constante Ȳ | MAE | MAE Ȳ | p (20 perm.) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| aléatoire | 6 034 / 1 508 | **0,3064** | 0,2692 | **0,7807** | 0,7654 | 0,0522 | 0,0546 | 0,048 |
| groupée (préfixe 4) | 5 974 / 1 568 | **0,2997** | 0,2557 | **0,7830** | 0,7712 | 0,0519 | 0,0539 | 0,048 |

- **Contrôle négatif** : 20 permutations des cibles à l'entraînement donnent un nul
  cosinus 0,7599 (aléa) / 0,7662 (groupé), top1 0,2670 / 0,2548 ; le modèle ne dépasse le
  nul que de **+0,021** (cos) et **+0,039** (top1), p = 0,048 (borne de résolution à
  20 permutations) ; la **constante Ȳ** fait déjà 0,7654 / 0,7712. Le signal est **faible**.
- **Coût** : évaluation 23,0 s (20 permutations × 2 découpes), entraînement plein 0,60 s
  (7 542 mots, 1 024 + biais), 0,39 s par résolution d'équations normales.
- **Lecture** : le nom d'un mot anglais prédit mal son atome V14 (la sémantique n'est pas
  dans l'orthographe) ; le ridge est un lisseur vers la moyenne, pas un lexique.

## 3. Morphologie : test synthétique + couverture réelle

**Test synthétique** (formes régulières générées sur les 1 568 mots de la découpe groupée,
formes déjà au lexique exclues) :

| règle | n | corrects | taux |
|---|---:|---:|---:|
| pluriel `-s` | 1 435 | 1 341 | 0,9345 |
| pluriel `-es` | 1 454 | 1 454 | 1,0000 |
| passé `-ed` | 1 446 | 1 446 | 1,0000 |
| participe `-ing` | 1 439 | 1 439 | 1,0000 |
| adverbe `-ly` | 1 454 | 1 454 | 1,0000 |

**Couverture réelle sur les 3 documents anglais** (mots de contenu) :

| document | couverture lexique | couverture morphologie | inconnu après | résolus morphologie |
|---|---:|---:|---:|---:|
| `udhr_en` | 0,4833 | **0,5742** | 0,4258 | 60 |
| `alice_en` | 0,3450 | **0,4369** | 0,5631 | 1 143 |
| `romeo_en` | 0,3344 | **0,3940** | 0,6060 | 827 |
| **moyenne** | **0,3876** | **0,4684** | **0,5316** | — |

## 4. Aval sur le banc anglais (3 documents, 3 modes)

| mode | couverture moy. | inconnu moy. | chrF sém. macro | chrF nu macro | complet exact | lignes | miroir hash sém. |
|---|---:|---:|---:|---:|---:|---:|---:|
| `aucune` (F2) | 0,3876 | 0,6124 | 48,75 | 25,03 | 3/3 | 3/3 | **3/3** |
| **`morphologie`** | **0,4684** | **0,5316** | **49,73** | **26,11** | **3/3** | **3/3** | **3/3** |
| `morphologie+modele` | 1,0000 | 0,0000 | 48,70 | 27,24 | 3/3 | 3/3 | **1/3** |

**Par document (morphologie)** : `udhr_en` chrF sém. 41,95 → **42,64** ; `alice_en`
57,51 → **58,72** ; `romeo_en` 46,80 → **47,84** ; `semantique_nu` : 24,40 → 25,39,
28,32 → 29,73, 22,37 → 23,21. En mode `morphologie+modele`, **Alice** retombe à 57,23
et **Roméo** à 45,67, et le hash sémantique échoue sur ces deux documents (corps modifié
par les atomes prédits).

**Interprétation** : la morphologie apporte des **vecteurs exacts de lemmes** et améliore
légèrement la réalisation sémantique sans toucher au hash ; le ridge, qui invente des
vecteurs moyens pour 7 007 / 8 419 jetons inconnus, dégrade le chrF et le hash.

## 5. Ce qui pourrait rendre ce résultat faux

1. **Gold/lexique externe** : le lexique Panini (7 542 mots) est externe au dépôt et sa
   couverture reste partielle ; l'extension ne crée pas de sens, elle réutilise des
   vecteurs de base. Les 60 / 1 143 / 827 jetons résolus ne sont pas validés par un humain.
2. **Morphologie irrégulière non couverte** : `said`, `went`, `thou`, `thy`, noms propres
   (`Alice`, `Romeo`, `Juliet`) et mots jamais vus restent inconnus ; le test synthétique
   ajoute des suffixes naïfs et ne mesure pas l'orthographe anglaise complète.
3. **Ridge faible** : top1 30,64 % contre 26,92 % (majorité) et cosinus 0,7807 contre
   0,7654 (constante), p = 0,048 avec **20 permutations** (la borne de résolution est
   0,048) ; un échantillon de 1 508–1 568 mots n'est pas une preuve de généralisation
   sémantique. La découpe groupée par préfixe ne contrôle pas les familles de mots.
4. **Aval petit** : 3 documents anglais, 1 par genre ; l'amélioration chrF de +0,98 est
   dans le bruit d'un seul document et ne remplace pas un gold humain de sémantique.
5. **Défaut inchangé** : le mode par défaut reste le lexique Panini seul ; l'extension est
   opt-in, donc F2 (48,75, hash 3/3) et les fiches F1b/F1c/F1a-ter ne sont pas modifiés.
6. **`semantique_nu`** : le ridge améliore le nu (27,24) en ajoutant des atomes prédits
   mais dégrade le sémantique et le hash ; ne pas lire le nu seul.

## 6. Décision et prochaine action

**F4 est mesuré, écrit et rejouable** : la **morphologie** est un gain net (+8,08 pts de
couverture, +0,98 chrF sémantique, hash 3/3) et devient l'extension recommandée
(`--extension-lex-en morphologie`) ; le **ridge** est documenté comme négatif/faible et
n'est pas retenu par défaut. **Prochaine action F4-bis** : activer la morphologie par
défaut dans le pack `en` ? (à décider : gain de 0,98 chrF mais changement des sorties F2)
ou **F3/T2** : brancher le pack `fr-RSN` dans les modules langue de traduction.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-lex-en.json`](fr-rsn-lex-en.json) | résultat strict F4 : ridge (2 découpes, baselines, permutations), morphologie, aval 3 modes |
| [`../tools/fr_rsn_lex_en.py`](../tools/fr_rsn_lex_en.py) | module : morphologie, ridge, évaluation, `mesurer` |
| [`../tools/fr_rsn.py`](../tools/fr_rsn.py) | intégration opt-in `EXTENSIONS_LEX_EN`, `_info_contenu_en`, `analyser_en`, `construire_table_realisation_en`, `mesurer_en`, CLI |
| [`../tools/tests/test_fr_rsn_lex_en.py`](../tools/tests/test_fr_rsn_lex_en.py) | 3 tests (morphologie, ridge, extension optionnelle) |
| `data/livres_paralleles/germinal/en.txt` | entraînement de la table seulement (hors banc) |

```bash
python3 tools/fr_rsn_lex_en.py --evaluer --json reports/fr-rsn-lex-en.json --work work/fr-rsn-en-lex
python3 tools/fr_rsn.py --analyser-en data/udhr/_eng.txt --extension-lex-en morphologie --sortie /tmp/udhr-en.rsn.json
python3 tools/tests/test_fr_rsn_lex_en.py -v
```

## 8. Verdict

- **Morphologie** : couverture **38,76 → 46,84 %**, chrF sémantique **48,75 → 49,73**,
  `semantique_nu` 25,03 → 26,11, complet exact 3/3, lignes 3/3, **hash 3/3** — **retenue
  comme extension opt-in**.
- **Ridge de caractères** : top1 **30,64 %** vs 26,92 %, cosinus **0,7807** vs 0,7654,
  p 0,048 (20 permutations) — **signal faible, non retenu par défaut** ; en dernier recours
  il baisse le chrF sémantique (48,70) et casse le hash (1/3).
- **Défaut `en` inchangé** (F2 48,75, hash 3/3) ; prochaine action F4-bis (défaut morphologie)
  ou F3/T2.
