# Morphologie anglaise par défaut (F4-bis) — F2 re-mesuré : sémantique 49,73 (+0,98), couverture 46,84 % (+8,08), hash 3/3

> **Suite** : la dérivation morphologique F6 est dans [`rapport-fr-rsn-lex-en-derivation.md`](rapport-fr-rsn-lex-en-derivation.md) (F2 sémantique 49,82, couverture 47,99 %) ; cette fiche reste le résultat F4-bis.
> **Ligne de roadmap** : **F4-bis** (fr-RSN, décision morphologie par défaut) · **Date** : 2026-12-21
> **Verdict** : ✅ **la morphologie devient le défaut du pack `en`** ; les sorties F2 sont
> re-mesurées : chrF sémantique macro **48,75 → 49,73** (+0,98), `semantique_nu`
> **25,03 → 26,11** (+1,08), couverture moyenne **38,76 → 46,84 %** (+8,08 pts), inconnu
> moyen 61,24 → 53,16 %, confiance moyenne 0,1173 → 0,1419 ; **complet exact 3/3, lignes
> 3/3, miroir hash sémantique 3/3**, RSN valide 3/3, codec compact 3/3. La table de
> réalisation anglaise reconstruite avec morphologie passe de 163 à **174 entrées** (toujours
> 0 ligne longue partagée avec le banc). **Contrôles** : le défaut est identique à
> `extension_lexicale="morphologie"` explicite (test) ; `aucune` redonne exactement la
> baseline F4 (48,7549, 25,0309, hash 3/3) ; le ridge `morphologie+modele` reste **non
> retenu** (48,7036, hash 1/3). **Limites** : morphologie limitée aux flexions régulières
> (noms propres et irréguliers restent inconnus, couverture 39,4–57,4 %), 3 documents
> anglais, pas de gold humain, changement de défaut = les RSN anglais antérieurs diffèrent
> (atomes et annotation `extension_lexicale`), `aucune` les reproduit. **JSON** :
> [`fr-rsn-lex-en-bis.json`](fr-rsn-lex-en-bis.json) · **F2 re-mesuré** :
> [`fr-rsn-en.json`](fr-rsn-en.json) · **Fiche F2** :
> [`rapport-modele-fr-rsn-en.md`](rapport-modele-fr-rsn-en.md) · **F4** :
> [`rapport-fr-rsn-lex-en.md`](rapport-fr-rsn-lex-en.md).

## 1. Ce qui change

| élément | avant (F2) | après (F4-bis) |
|---|---|---|
| extension par défaut du pack `en` | `aucune` (lexique Panini seul) | **`morphologie`** (lexique + repli morphologique) |
| `--analyser-en` / `analyser_en` / `construire_table_realisation_en` / `mesurer_en` | défaut `aucune` | défaut **`morphologie`** ; `--extension-lex-en aucune` désactive |
| annotation RSN anglaise | pas de clé `extension_lexicale` | clé `extension_lexicale` (`mode`, `lexique`, `morphologie`, `modele`) |
| table de réalisation anglaise | 163 entrées | **174 entrées** |
| ridge `morphologie+modele` | non retenu | **non retenu** (diagnostic/dernier recours) |

Le moteur universel, la structure, le style, la ponctuation, la morphosyntaxe, le codec
compact et le pack français sont **inchangés**. Seul le défaut de l'extension lexicale
anglaise change.

## 2. F2 re-mesuré (3 documents anglais complets)

| document | couverture | inconnu | confiance | Ł3 vrai/inconnu/faux | chrF sémantique | chrF nu | miroir hash sém. |
|---|---:|---:|---:|---|---:|---:|---|
| `udhr_en` | 0,5742 | 0,4258 | 0,1695 | 11 / 3 / 0 | **42,64** | 25,39 | oui |
| `alice_en` | 0,4369 | 0,5631 | 0,1348 | 11 / 3 / 0 | **58,72** | 29,73 | oui |
| `romeo_en` | 0,3940 | 0,6060 | 0,1215 | 11 / 3 / 0 | **47,84** | 23,21 | oui |
| **macro / moyenne** | **0,4684** | **0,5316** | **0,1419** | — | **49,73** | **26,11** | **3/3** |

**Agrégat** : RSN valides 3/3, complet exact 3/3, lignes complètes 3/3, lignes sémantiques
3/3, miroir hash complet 3/3, miroir hash sémantique **3/3**, codec compact 3/3,
`chrf_complet_macro` 100,00, `sans_style` 96,95, `sans_structure` 90,37 ; sonde de style
100 % (p 0,045) inchangée (la morphologie ne touche pas la structure/style).

**Comparaison** : F2 avant F4-bis : sémantique 48,7549, nu 25,0309, couverture moyenne
0,3876, inconnu moyen 0,6124, confiance moyenne 0,1173, table 163 entrées. Delta :
**+0,9767** chrF sémantique, **+1,0791** nu, **+0,0808** couverture, table **+11** entrées.

## 3. Contrôles

| contrôle | valeur |
|---|---|
| défaut == `extension_lexicale="morphologie"` explicite | oui (test unitaire) |
| `extension_lexicale="aucune"` redonne F4 baseline | 48,7549 / 25,0309 / hash 3/3 (F4 JSON `aval.aucune`) |
| `morphologie+modele` (ridge) | 48,7036 / 27,2446 / **hash sém. 1/3** → non retenu (F4 JSON) |
| corpus d'entraînement de la table | `germinal/en.txt`, 996 801 o, sha256 `8045578e…`, **0** ligne longue partagée avec le banc |
| tests | 17 tests modèle + 4 tests gold + 3 tests extension = **24**, tous verts ; porte `porte-fr-rsn` verte (17 tests) |

## 4. Ce qui pourrait rendre ce résultat faux

1. **Morphologie incomplète** : seules les flexions régulières sont couvertes ; les verbes
   irréguliers (`said`, `went`), pronoms archaïques (`thou`, `thy`) et noms propres
   (`Alice`, `Romeo`, `Juliet`) restent inconnus → couverture 39,4–57,4 %.
2. **Gain modeste** : +0,98 chrF sur 3 documents, +1,08 sur `semantique_nu` ; pas de gold
   humain de sémantique, un seul document par genre.
3. **Changement de défaut** : les RSN anglais produits avant F4-bis diffèrent (corps :
   atomes des mots fléchis ; annotation : clé `extension_lexicale` ; table : 174 entrées) ;
   les comparaisons avec les JSON F2 antérieurs doivent utiliser
   `--extension-lex-en aucune` (les chiffres F4 `aucune` sont conservés).
4. **Morphologie non validée par humain** : le test synthétique (93,45–100 %) mesure la
   reconnaissance de formes générées, pas la justesse linguistique des lemmes.
5. **Ridge toujours faible** : il n'est pas activé par défaut ; son évaluation F4 reste
   valable (top1 30,64 % vs 26,92 %, cos 0,7807 vs 0,7654, p 0,048).
6. **Table reconstruite** : 174 entrées au lieu de 163, toujours apprise sur un seul
   document hors banc ; les lignes longues partagées restent 0.

## 5. Décision et prochaine action

**F4-bis est mesuré, écrit et rejouable** : la morphologie est activée par défaut dans le
pack `en` (F2 49,73, hash 3/3), le ridge reste non retenu, `aucune` désactive. La fiche F2
et son JSON sont mis à jour ; les fiches F4/F1a-ter/F1b restent les résultats historiques
de leurs commits. **Prochaine action F3/T2** : brancher le pack `fr-RSN` dans les modules
langue de traduction (session T) ; puis **F1a-quater** (titres/couvertures/numéraux sur un
6e gold aveugle).

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-lex-en-bis.json`](fr-rsn-lex-en-bis.json) | avant/après F2, delta, contrôles, documents |
| [`fr-rsn-en.json`](fr-rsn-en.json) | F2 re-mesuré avec morphologie par défaut |
| [`fr-rsn-lex-en.json`](fr-rsn-lex-en.json) | évaluation F4 : ridge, morphologie, aval 3 modes (dont `aucune`) |
| [`../tools/fr_rsn.py`](../tools/fr_rsn.py) | `EXTENSION_LEX_EN_DEFAUT = "morphologie"`, API et CLI |
| [`../tools/fr_rsn_lex_en.py`](../tools/fr_rsn_lex_en.py) | morphologie + ridge |
| [`../tools/tests/test_fr_rsn_lex_en.py`](../tools/tests/test_fr_rsn_lex_en.py) | 3 tests |
| [`rapport-modele-fr-rsn-en.md`](rapport-modele-fr-rsn-en.md) · [`rapport-fr-rsn-lex-en.md`](rapport-fr-rsn-lex-en.md) | fiches F2 mise à jour et F4 |

```bash
python3 tools/fr_rsn.py --mesurer-en --json reports/fr-rsn-en.json --work work/fr-rsn-en
python3 tools/fr_rsn.py --analyser-en data/udhr/_eng.txt --extension-lex-en aucune --sortie /tmp/base.rsn.json
python3 tools/fr_rsn.py --analyser-en data/udhr/_eng.txt --sortie /tmp/defaut.rsn.json
python3 tools/tests/test_fr_rsn_lex_en.py -v
```

## 7. Verdict

- **Défaut `en` = morphologie** : F2 sémantique **49,73** (contre 48,75), nu **26,11**
  (contre 25,03), couverture **46,84 %** (contre 38,76 %), **hash 3/3**, complet exact 3/3.
- **Contrôles** : défaut == morphologie explicite ; `aucune` restaure F4 ; ridge non retenu
  (48,70, hash 1/3) ; table 174 entrées, 0 chevauchement.
- **Tests** : 24 tests (17 modèle + 4 gold + 3 extension), porte fr-RSN verte.
- **Reste** : F3/T2 intégration, F1a-quater titres/couvertures.
