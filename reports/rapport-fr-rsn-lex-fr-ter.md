# Activation de la morphologie française dans T2 FR (F7-ter) — T2 FR couverture 67,74 → 69,48 %, sémantique 44,09 → 44,14, table 120 ; F1b reste à 41,31

> **Ligne de roadmap** : **F7-ter** (fr-RSN, décision morphologie française : T2 FR seulement) · **Date** : 2026-12-21
> **Verdict** : ✅ **la morphologie française est activée par défaut dans les modules T2 FR**
> (`EXTENSION_LEX_FR_T2 = "morphologie"` dans `traduction_rsn_t2_fr_rsn.py`), **et seulement
> là** : le banc T2 FR passe de couverture **0,6774 à 0,6948** (+1,74 pt), de chrF sémantique
> **44,0907 à 44,1386** (+0,0479), `semantique_nu` 17,5170 → 17,5253, delta 26,5737 →
> **26,6133**, table 115 → **120 entrées**, avec RSN valides 4 739/4 739, complet exact
> 4 739/4 739, lignes 4 739/4 739, miroir hash 4 739/4 739, accord d'atomes 1,000 ; **T2 EN
> reste inchangé** (couverture 0,4358, sémantique 49,1363, nu 21,6715, table 181). Le
> **défaut de F1b/fr_rsn reste `aucune`** : F1b conserve **sémantique 41,31**, exact 4/4,
> hash sémantique 1/4 (la morphologie globale y baissait le sémantique et perdait le hash
> UDHR en F7/F7-bis). **Contrôles** : T2 FR validé/lignes/hash/exact 100 %, déterminisme
> 50/50, `de`/`es` refusés (`FR_RSN_LANGUE`), fuite lignes longues 0 ; tests T2 2/2 ;
> le banc T2 par défaut reflète désormais F7-ter (`reports/fr-rsn-t2.json`). **Limites** :
> décision limitée à T2 FR (défaut core inchangé), gain modeste (+0,048 chrF), règles
> régulières et faux positifs possibles (`berline→berlin`, `sire→sir`), POS heuristique,
> pas de gold humain, F9/F9-bis restent mesurés sur T2 avant F7-ter (note de suite).
> **JSON** : [`fr-rsn-lex-fr-ter.json`](fr-rsn-lex-fr-ter.json) ·
> **T2** : [`fr-rsn-t2.json`](fr-rsn-t2.json) · **Fiche T2** :
> [`rapport-traduction-rsn-t2-fr-rsn.md`](rapport-traduction-rsn-t2-fr-rsn.md) ·
> **F7-bis** : [`rapport-fr-rsn-lex-fr-bis.md`](rapport-fr-rsn-lex-fr-bis.md) ·
> **F9-bis** : [`rapport-fr-rsn-rendement-bis.md`](rapport-fr-rsn-rendement-bis.md).

## 1. Ce qui change

| élément | avant (F8) | après (F7-ter) |
|---|---|---|
| défaut morphologie dans `traduction_rsn_t2_fr_rsn.py` | `aucune` | **`morphologie` pour `fr` uniquement** |
| T2 FR couverture / sémantique / nu | 0,6774 / 44,0907 / 17,5170 | **0,6948 / 44,1386 / 17,5253** |
| T2 FR delta sémantique − nu | 26,5737 | **26,6133** |
| T2 FR table (entrées) | 115 | **120** |
| T2 EN | 0,4358 / 49,1363 / 21,6715 | **inchangé** |
| F1b (`fr_rsn.py` défaut) | 41,3082 | **inchangé** |
| CLI T2 | — | `--extension-lex-fr {aucune,morphologie}` (défaut `morphologie`) |

## 2. T2 FR : avant / après (test T0, 4 739 paragraphes)

| métrique | avant | après |
|---|---:|---:|
| couverture moyenne | 0,6774 | **0,6948** |
| inconnu moyen | 0,3226 | **0,3052** |
| confiance moyenne | 0,1976 | **0,2030** |
| chrF sémantique moyen | 44,0907 | **44,1386** |
| `semantique_nu` moyen | 17,5170 | 17,5253 |
| delta sémantique − nu | +26,5737 | **+26,6133** |
| table (entrées) | 115 | **120** |
| RSN valides / complet exact | 4 739 / 4 739 | **4 739 / 4 739** |
| lignes identiques / miroir hash | 4 739 / 4 739 | **4 739 / 4 739** |
| accord atomes moyen | 1,000 | 1,000 |

T2 EN (5 721 paragraphes) : couverture 0,4358, sémantique 49,1363, `semantique_nu`
21,6715, table 181, lignes 94,49 %, miroir hash 100 %, exact 100 % — **inchangé**.
Durée du banc T2 complet : **90,0 s** (tables ~12,8 s FR + ~14,1 s EN, évaluation
séquentielle).

## 3. Ce qui pourrait rendre ce résultat faux

1. **Décision asymétrique** : la morphologie n'est activée que dans T2 FR ; F1b garde
   `aucune` (41,31) car la morphologie globale baisse le sémantique (−0,10) et perd le hash
   UDHR (1/4 → 0/4). Ce n'est pas un défaut unique du modèle, c'est un choix par usage.
2. **Gain modeste** : +0,048 chrF sémantique, +1,74 pt de couverture sur le test T0 FR ;
   pas de gold humain pour confirmer la qualité des atomes copiés.
3. **Faux positifs morphologiques** : mêmes règles que F7 (`berline→berlin`, `sire→sir`,
   `subite→subit`), POS heuristique français.
4. **Table T2 FR** : 120 entrées (vs 115) apprises sur le train T0 avec la morphologie ;
   toujours 0 fuite de lignes longues train/test.
5. **F9/F9-bis** : mesurés avant F7-ter (T2 sans morphologie FR) ; le banc T2 par défaut
   utilise désormais F7-ter. Les notes de suite dans les fiches F9/F9-bis le précisent.
6. **Pas de port Rust** : la parité Python/Rust de T2 reste ouverte.

## 4. Décision et prochaine action

**F7-ter est mesuré, écrit et rejouable** : la morphologie française est activée dans les
modules T2 FR (couverture 69,48 %, sémantique 44,14, hash 100 %), le défaut core/F1b reste
41,31. **Prochaine action T2b** : modules `de`/`es` et parité Python/Rust côté T ;
**F9-ter** : cache d'analyses / invalidation par hash de code / port Rust ciblé ;
**F7-quater** : si besoin, réduire les faux positifs de la morphologie FR.

## 5. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-lex-fr-ter.json`](fr-rsn-lex-fr-ter.json) | avant/après T2 FR, contrôles, limites |
| [`fr-rsn-t2.json`](fr-rsn-t2.json) | T2 re-mesuré avec F7-ter |
| [`../tools/traduction_rsn_t2_fr_rsn.py`](../tools/traduction_rsn_t2_fr_rsn.py) | `EXTENSION_LEX_FR_T2="morphologie"`, CLI `--extension-lex-fr` |
| [`../tools/tests/test_traduction_rsn_t2_fr_rsn.py`](../tools/tests/test_traduction_rsn_t2_fr_rsn.py) | 2 tests T2 |
| [`rapport-traduction-rsn-t2-fr-rsn.md`](rapport-traduction-rsn-t2-fr-rsn.md) · [`rapport-fr-rsn-lex-fr-bis.md`](rapport-fr-rsn-lex-fr-bis.md) | fiches T2 et F7-bis mises à jour |

```bash
python3 tools/traduction_rsn_t2_fr_rsn.py --mesurer --json reports/fr-rsn-t2.json
python3 tools/traduction_rsn_t2_fr_rsn.py --mesurer --extension-lex-fr aucune --json /tmp/t2-sans-fr.json
python3 tools/tests/test_traduction_rsn_t2_fr_rsn.py -v
```

## 6. Verdict

- **T2 FR** : couverture **67,74 → 69,48 %**, sémantique **44,09 → 44,14**, nu 17,52 → 17,53,
  delta 26,57 → **26,61**, table 115 → **120**, RSN/exact/lignes/hash 100 %.
- **T2 EN** : inchangé (0,4358 / 49,1363 / 21,6715 / table 181).
- **F1b** : inchangé (41,31) — la morphologie reste opt-in hors T2 FR.
- **Contrôles** : `de`/`es` refusés, fuite 0, déterminisme 50/50, 2 tests T2.
- **Reste** : T2b `de`/`es` + Rust ; F9-ter cache d'analyses/invalidation/Rust ;
  F7-quater faux positifs.
