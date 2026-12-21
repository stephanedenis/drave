# Morphologie française après F8 (F7-bis) — T2 FR couverture 67,74 → 69,48 %, sémantique 44,09 → 44,14 ; F1b 41,31 → 41,21 et hash UDHR 1/4 → 0/4 → toujours non activée par défaut

> **Ligne de roadmap** : **F7-bis** (fr-RSN, re-mesure de la morphologie française sur la définition F8) · **Date** : 2026-12-21
> **Suite** : **F7-ter** active cette morphologie **par défaut dans T2 FR uniquement** (T2 FR couverture 0,6948, sémantique 44,1386 ; F1b garde `aucune` et 41,31) ; voir [`rapport-fr-rsn-lex-fr-ter.md`](rapport-fr-rsn-lex-fr-ter.md).
> **Verdict** : ⚠️ **le résultat mixte de F7 se confirme après F8, en plus faible** :
> l'extension morphologique française **opt-in** fait passer sur le test T0 FR la couverture
> de **67,74 % à 69,48 %** (+1,74 pt), le chrF sémantique de **44,0907 à 44,1386**
> (+0,0479), `semantique_nu` de 17,5170 à 17,5253, delta 26,5737 → **26,6134**, table
> 115 → **120 entrées**, RSN valides/complet exact/lignes/miroir hash 4 739/4 739,
> accord atomes 1,000 ; mais sur F1b (4 documents), la couverture monte encore (UDHR
> 0,7513 → 0,8075, Alice 0,6116 → 0,6280, Roméo 0,6350 → 0,6528, format 0,5259 → 0,5483)
> tandis que le **chrF sémantique macro baisse de 41,3082 à 41,2070** (−0,1012),
> `semantique_nu` de 18,5854 à 18,5643 et le **miroir hash sémantique perd UDHR (1/4 →
> 0/4)** ; RSN valides 4/4 et complet exact 4/4 restent acquis. **Décision** :
> `extension_lexicale_fr="aucune"` reste le **défaut** ; l'extension opt-in est
> légèrement positive côté T2 FR mais négative côté F1b et ne conserve pas le hash UDHR ;
> **F7-ter** devra réduire les faux positifs / préserver le hash avant toute activation.
> **Contrôles** : valeurs F1b/T2 avant = F8 (fermés exclus, `fr-rsn-fermes-fr.json`) ;
> `aucune` == défaut ; `quelque`/`sans` exclus ; base en `qu` refusée ; exemples
> (`libertés→liberté`, `froidement→froid`, `dormait→dormir`, `partit→partir`,
> `étonné→étonner`) ; 30 tests. **Limites** : mêmes règles régulières et faux positifs que
> F7 (`berline→berlin`, `sire→sir`), POS heuristique, 4 documents F1b + test T0, pas de gold
> humain, durée du banc F7-bis 132,7 s (les deux modes F1b/T2 FR). **JSON** :
> [`fr-rsn-lex-fr-bis.json`](fr-rsn-lex-fr-bis.json) ·
> **F7** : [`rapport-fr-rsn-lex-fr.md`](rapport-fr-rsn-lex-fr.md) ·
> **F8** : [`rapport-fr-rsn-fermes-fr.md`](rapport-fr-rsn-fermes-fr.md).

## 1. F1b : avant / après (défaut F8 → extension morphologie)

| document | couverture avant | **après** | confiance | chrF sém. avant → après | chrF nu avant → après | hash sém. |
|---|---:|---:|---:|---:|---:|---|
| `udhr_fr` | 0,7513 | **0,8075** | 0,2031 → 0,2188 | 38,42 → 38,17 | 21,95 → 21,77 | oui → **non** |
| `alice_fr` | 0,6116 | **0,6280** | 0,1771 → 0,1827 | 46,54 → 46,52 | 19,96 → 20,00 | non → non |
| `romeo_fr` | 0,6350 | **0,6528** | 0,1854 → 0,1908 | 43,38 → 43,35 | 18,37 → 18,40 | non → non |
| `format_rsn_md` | 0,5259 | **0,5483** | 0,1466 → 0,1533 | 36,90 → 36,79 | 14,06 → 14,08 | non → non |
| **macro** | — | — | — | **41,3082 → 41,2070** | **18,5854 → 18,5643** | **1/4 → 0/4** |

**Complet exact 4/4, RSN valides 4/4, lignes 4/4** ; jetons résolus par morphologie :
42 (UDHR), 250 (Alice), 380 (Roméo), 32 (format-rsn). La baisse sémantique est plus faible
qu'en F7 (−0,1012 contre −0,1537) grâce à F8, mais le hash UDHR reste perdu.

## 2. T2 FR : avant / après (test T0, 4 739 paragraphes)

| métrique | avant (F8) | après (F7-bis opt-in) |
|---|---:|---:|
| couverture moyenne | 0,6774 | **0,6948** |
| inconnu moyen | 0,3226 | **0,3052** |
| confiance moyenne | 0,1976 | **0,2030** |
| chrF sémantique moyen | 44,0907 | **44,1386** |
| `semantique_nu` moyen | 17,5170 | 17,5253 |
| delta sémantique − nu | +26,5737 | **+26,6134** |
| table (entrées) | 115 | **120** |
| RSN valides / complet exact | 4 739 / 4 739 | **4 739 / 4 739** |
| lignes identiques / miroir hash | 4 739 / 4 739 | **4 739 / 4 739** |
| accord atomes moyen | 1,000 | 1,000 |

## 3. Ce qui pourrait rendre ce résultat faux

1. **Même tension que F7** : +0,048 chrF et +1,74 pt de couverture T2 FR contre −0,101
   chrF et perte du hash UDHR en F1b ; pas de gold humain pour arbitrer.
2. **Faux positifs** : `berline→berlin`, `sire→sir`, `subite→subit`, `mare→mar` (cette
   dernière évitée si base < 4, non appliqué ici) ; POS heuristique français.
3. **Sens approximé** : vecteur V14 de la base copié ; les mots fléchis ne portent pas
   leur propre sémantique.
4. **Petit corpus** : 4 documents F1b, 4 739 paragraphes T0, un seul document
   d'entraînement de table par langue ; pas de test aveugle morphologique.
5. **Opt-in** : le défaut reste `aucune` (F1b/F1c/F2/T2 par défaut inchangés) ; F7-bis ne
   modifie ni le codec, ni le pack anglais, ni la structure/style.

## 4. Décision et prochaine action

**F7-bis est mesuré, écrit et rejouable** : après F8, l'extension morphologique française
reste **opt-in** — T2 FR légèrement positif, F1b sémantique et hash UDHR toujours en
retrait. **Prochaine action F7-ter** : filtrer les bases suspectes et préserver le hash
(ou activer la morphologie seulement côté T2 FR), puis **T2b** `de`/`es` + parité Rust côté T.

## 5. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-lex-fr-bis.json`](fr-rsn-lex-fr-bis.json) | résultat strict F7-bis : F1b et T2 FR avant/après, contrôles |
| [`../tools/fr_rsn_lex_fr.py`](../tools/fr_rsn_lex_fr.py) | même module que F7 (règles inchangées) |
| [`../tools/fr_rsn.py`](../tools/fr_rsn.py) | option `extension_lexicale_fr="morphologie"` (défaut `aucune`) |
| [`rapport-fr-rsn-lex-fr.md`](rapport-fr-rsn-lex-fr.md) · [`rapport-fr-rsn-fermes-fr.md`](rapport-fr-rsn-fermes-fr.md) | fiches F7 et F8 |

```bash
python3 tools/fr_rsn_lex_fr.py --evaluer --json reports/fr-rsn-lex-fr-bis.json
python3 tools/tests/test_fr_rsn_lex_fr.py -v
```

## 6. Verdict

- **F1b** : couverture 75–81 % (hausse) mais sémantique **41,31 → 41,21** (−0,10),
  nu 18,59 → 18,56, **hash UDHR 1/4 → 0/4** → non défaut.
- **T2 FR** : couverture **67,74 → 69,48 %**, sémantique **44,09 → 44,14**, delta 26,57 →
  26,61, table 115 → 120, hash 100 %, exact 100 % — léger gain opt-in.
- **Décision** : défaut `aucune` conservé ; F7-ter pour réduire les faux positifs ;
  T2b `de`/`es` + Rust côté T.
