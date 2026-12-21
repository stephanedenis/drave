# Extension morphologique française opt-in (F7) — T2 FR couverture 57,28 → 58,68 %, sémantique 44,09 → 44,14 ; F1b sémantique 40,82 → 40,67 et hash UDHR perdu → non activée par défaut

> **Suite** : F8 change la définition du contenu français (mots fermés exclus) ; les valeurs F7 ci-dessous restent celles du commit F7, voir [`rapport-fr-rsn-fermes-fr.md`](rapport-fr-rsn-fermes-fr.md) pour le défaut actuel. Re-mesure après F8 : [`rapport-fr-rsn-lex-fr-bis.md`](rapport-fr-rsn-lex-fr-bis.md).
> **Ligne de roadmap** : **F7** (fr-RSN, extension morphologique française) · **Date** : 2026-12-21
> **Verdict** : ⚠️ **résultat mixte ; l'extension reste opt-in, le défaut français ne change
> pas** : sur le test T0 FR (4 739 paragraphes), le repli morphologique fait passer la
> couverture de **57,28 % à 58,68 %** (+1,40 pt), le chrF sémantique de **44,0907 à 44,1386**
> (+0,0479), `semantique_nu` de 18,0176 à 18,0269, avec RSN valides 100 %, complet exact
> 100 %, lignes 100 %, miroir hash 100 %, table 117 → 122 entrées ; mais sur le banc F1b
> FR (4 documents), la couverture monte aussi (UDHR 71,85 → 76,99 %, Alice 53,36 → 54,68 %,
> Roméo 54,36 → 55,80 %, format-rsn 50,70 → 52,85 %) tandis que le **chrF sémantique macro
> baisse de 40,8193 à 40,6656** (−0,1537), `semantique_nu` de 18,6340 à 18,5731, et le
> **miroir hash sémantique perd UDHR (1/4 → 0/4)** ; complet exact 4/4 et RSN valides 4/4
> restent acquis. **Décision** : `extension_lexicale_fr="aucune"` reste le **défaut**
> (F1b/F1c/F2/T2 par défaut inchangés) ; l'extension est disponible en opt-in
> (`--extension-lex-fr morphologie`) pour le T2 FR où elle est légèrement positive, et
> documentée comme **non retenue par défaut** tant que les faux positifs ne sont pas
> réduits (F7-bis). **Dispositif** : [`../tools/fr_rsn_lex_fr.py`](../tools/fr_rsn_lex_fr.py) :
> règles POS-gatées (`NOUN/ADJ` pluriel/féminin, `ADV -ment`, `VERB` conjugaisons,
> `ADJ/VERB -é/-ée/-és/-ées/-ant`), fermés exclus, base refusée si elle finit par `qu`,
> vecteur V14 exact de la base ; exemples contrôlés : `libertés→liberté`,
> `froidement→froid`, `dormait→dormir`, `partit→partir`, `étonné→étonner` ; `quelque` et
> `sans` exclus. **Contrôles** : opt-in (`aucune` == défaut), POS-gating, exemples ;
> **faux positifs possibles** (`berline→berlin`, `sire→sir`, `subite→subit`).
> **Limites** : règles régulières seulement, POS heuristique, 4 documents F1b + test T0,
> pas de gold humain, mixité du gain, changement de corps/hash en opt-in.
> **JSON** : [`fr-rsn-lex-fr.json`](fr-rsn-lex-fr.json) ·
> **Tests** : [`../tools/tests/test_fr_rsn_lex_fr.py`](../tools/tests/test_fr_rsn_lex_fr.py) (2).

## 1. Les règles

Pour un mot de contenu français absent du lexique V14 (22 999 mots), `resoudre_morphologie_fr`
essaie, **selon le POS heuristique** du mot observé :

| POS | règles | exemples |
|---|---|---|
| `NOUN`, `ADJ` | pluriel/féminin `-s/-x/-es/-e` | `libertés→liberté`, `sociale→social`, `grande→grand`, `droits→droit` |
| `ADV` | `-ment` (radical masculin avant forme en `e`, puis `-ement`) | `froidement→froid`, `tristement→triste`, `ordinairement→ordinaire` |
| `VERB` | conjugaisons `-aient/-ais/-ait/-ions/-iez/-ons/-ez/-ent/-es/-e/-it/-is/-îmes/-îtes/-irent/-us/-ue/-ues/-i/-ie/-ies/-u` → base + `er/ir/re` ou base | `dormait→dormir`, `partit→partir`, `courait→courir`, `fixés→fixer` |
| `ADJ`, `VERB` | `-é/-ée/-és/-ées`, `-ant` → infinitif | `étonné→étonner`, `mangeant→manger` (si au lexique) |
| — | fermés exclus (`_vocabulaire_ferme("fr")`, `STOPWORDS_FR`) ; base refusée si elle finit par `qu` (`quelque→quelqu` écarté) | `quelque`, `sans` → aucun |

Le vecteur V14 exact de la base est copié. **Opt-in** : `extension_lexicale_fr="morphologie"`
(API) ou `--extension-lex-fr morphologie` (CLI) ; le défaut reste `aucune`.

## 2. F1b (4 documents FR) : avant / après

| document | couverture avant | après | confiance | chrF sém. avant → après | chrF nu avant → après | hash sém. |
|---|---:|---:|---:|---:|---:|---|
| `udhr_fr` | 0,7185 | **0,7699** | 0,1943 → 0,2087 | 37,53 → 37,18 | 21,67 → 21,46 | oui → **non** |
| `alice_fr` | 0,5336 | **0,5468** | 0,1543 → 0,1588 | 46,18 → 46,09 | 20,49 → 20,46 | non → non |
| `romeo_fr` | 0,5436 | **0,5580** | 0,1585 → 0,1629 | 43,02 → 42,95 | 18,71 → 18,68 | non → non |
| `format_rsn_md` | 0,5070 | **0,5285** | 0,1414 → 0,1478 | 36,56 → 36,44 | 13,66 → 13,69 | non → non |
| **macro** | — | — | — | **40,8193 → 40,6656** | **18,6340 → 18,5731** | **1/4 → 0/4** |

**Complet exact 4/4, RSN valides 4/4** ; le hash sémantique était déjà 1/4 (UDHR seulement)
et passe à 0/4. La baisse sémantique est faible (−0,15) mais réelle, et le hash UDHR est
perdu : c'est ce qui motive le **non-passage en défaut**.

## 3. T2 FR (test T0, 4 739 paragraphes) : avant / après

| métrique | avant | après |
|---|---:|---:|
| couverture moyenne | 0,5728 | **0,5868** |
| inconnu moyen | 0,4272 | **0,4132** |
| confiance moyenne | 0,1665 | **0,1709** |
| chrF sémantique moyen | 44,0907 | **44,1386** |
| `semantique_nu` moyen | 18,0176 | 18,0269 |
| delta sémantique − nu | +26,0731 | **+26,1117** |
| table (entrées) | 117 | **122** |
| RSN valides / complet exact | 4 739 / 4 739 | **4 739 / 4 739** |
| lignes identiques / miroir hash | 4 739 / 4 739 | **4 739 / 4 739** |
| accord atomes moyen | 1,000 | 1,000 |

Le module **français** T2 est le seul endroit où l'extension est légèrement positive
(+0,048 chrF) ; elle reste **opt-in** pour ne pas modifier le défaut T2 (`reports/fr-rsn-t2.json`
inchangé).

## 4. Ce qui pourrait rendre ce résultat faux

1. **Résultat mixte** : gain T2 (+0,048 chrF, +1,40 pt couverture) contre perte F1b
   (−0,154 chrF, hash UDHR 1/4 → 0/4) ; aucun gold humain pour trancher la qualité des
   atomes de base copiés.
2. **Faux positifs morphologiques** : `berline→berlin`, `sire→sir`, `subite→subit`,
   `mare→mar`, `froidement→froide` (corrigé en `froid` par l'ordre des candidats) ; le POS
   heuristique français se trompe (ex. `quelque` vu `NOUN`, `fixés` vu `NOUN`).
3. **Règles régulières seulement** : pas de pluriels irréguliers (`chevaux→cheval`), pas de
   noms propres, pas de dérivation sémantique fine ; les bases copiées ne portent pas le
   sens fléchi.
4. **Contrôles encore légers** : exemples vérifiés à la main, fermés exclus, base en `qu`
   refusée ; pas de gold morphologique ni de test aveugle des analyses.
5. **Opt-in** : le défaut F1b/F1c/F2/T2 reste `aucune` ; l'extension n'affecte pas le codec
   compact ni le pack anglais, et n'est pas activée silencieusement dans `mesurer_en`.
6. **F1b vs T2** : la table sémantique F1b est apprise sur Germinal avec ou sans extension
   et les deux corpus (4 documents vs 4 739 paragraphes T0) ne mesurent pas la même chose ;
   la conclusion « T2 positif, F1b négatif » est spécifique à ces dispositifs.

## 5. Décision et prochaine action

**F7 est mesuré, écrit et rejouable** : le repli morphologique français est implémenté en
**opt-in** ; il améliore légèrement T2 FR mais dégrade F1b sémantique et le hash UDHR ; il
n'est donc **pas activé par défaut**. **Prochaine action F7-bis** : réduire les faux
positifs (filtre de POS/base, priorité aux bases masculines, exclusion des bases
suspectes) et re-mesurer F1b/T2 FR avant toute activation par défaut ; **T2b** `de`/`es` +
parité Rust reste côté T.

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-lex-fr.json`](fr-rsn-lex-fr.json) | résultat strict : F1b avant/après, T2 FR avant/après, contrôles, limites |
| [`../tools/fr_rsn_lex_fr.py`](../tools/fr_rsn_lex_fr.py) | résolveur morphologique FR + banc F7 (F1b, T2 FR) |
| [`../tools/fr_rsn.py`](../tools/fr_rsn.py) | `EXTENSIONS_LEX_FR`, `extension_lexicale_fr`, `--extension-lex-fr` (opt-in) |
| [`../tools/tests/test_fr_rsn_lex_fr.py`](../tools/tests/test_fr_rsn_lex_fr.py) | 2 tests (morphologie POS-gatée, extension optionnelle) |
| [`rapport-traduction-rsn-t2-fr-rsn.md`](rapport-traduction-rsn-t2-fr-rsn.md) | T2 FR par défaut (inchangé) |

```bash
python3 tools/fr_rsn_lex_fr.py --evaluer --json reports/fr-rsn-lex-fr.json
python3 tools/fr_rsn.py --analyser data/udhr/_fra.txt --extension-lex-fr morphologie --sortie /tmp/udhr-ext.rsn.json
python3 tools/tests/test_fr_rsn_lex_fr.py -v
```

## 7. Verdict

- **T2 FR opt-in** : couverture **57,28 → 58,68 %**, sémantique **44,09 → 44,14**, nu
  18,02 → 18,03, table 117 → 122, hash 100 %, exact 100 % — **léger gain**.
- **F1b opt-in** : couverture 53–72 % (hausse) mais sémantique **40,82 → 40,67**,
  `semantique_nu` 18,63 → 18,57, **hash UDHR 1/4 → 0/4** — **non retenu par défaut**.
- **Décision** : `extension_lexicale_fr="aucune"` par défaut ; opt-in disponible et
  documenté ; **F7-bis** pour réduire les faux positifs avant toute activation.
- **Reste** : F7-bis morphologie FR ; T2b `de`/`es` + parité Rust.
