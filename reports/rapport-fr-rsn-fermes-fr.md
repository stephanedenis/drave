# Mots fermés exclus du contenu français (F8) — F1b sémantique 40,82 → 41,31, T2 FR couverture 57,28 → 67,74 %, hash 3/3 conservé (F1b 1/4 inchangé)

> **Ligne de roadmap** : **F8** (fr-RSN, cohérence de la définition du contenu fermé) · **Date** : 2026-12-21
> **Verdict** : ✅ **le pack français exclut désormais du contenu les mots fermés par POS
> (`_est_ferme` : DET, PREP, PRON, CONJ, AUX + vocabulaire fermé), comme le pack anglais** :
> sur **F1b**, le chrF sémantique macro passe de **40,82 à 41,31** (+0,49 ; UDHR 37,53 →
> 38,42, Alice 46,18 → 46,54, Roméo 43,02 → 43,38, format-rsn 36,56 → 36,90), la couverture
> passe de **71,85 → 75,13 %** (UDHR), **53,36 → 61,16 %** (Alice), **54,36 → 63,50 %**
> (Roméo), **50,70 → 52,59 %** (format-rsn), `semantique_nu` reste 18,63 → **18,59**,
> RSN valides 4/4, complet exact 4/4, miroir hash sémantique **1/4 inchangé** ; sur le
> **test T0 FR**, la couverture monte de **57,28 % à 67,74 %** (+10,46 pts), le sémantique
> reste **44,0907**, `semantique_nu` 18,0176 → **17,5170**, le delta sémantique − nu passe
> de 26,0731 à **26,5737**, la table de 117 à **115 entrées**, RSN valides/complet exact/
> lignes/miroir hash 4 739/4 739 ; **EN inchangé** (couverture 43,58 %, sémantique 49,14,
> nu 21,67). Le codec compact passe de **651 028 à 647 100 o** (1,446× source, ÷16,85) et
> la fiche F1b est mise à jour. **Contrôles** : même filtre `_est_ferme` que le pack `en` ;
> borne du test UDHR ajustée de 0,70–0,73 à 0,73–0,78 ; `de`/`es` T2 toujours refusés ;
> fuite T2 0 ; 30 tests verts. **Limites** : changement de définition du contenu (couverture
> non comparable aux fiches F1b/F0 antérieures), corps français allégé des atomes de mots
> fermés (d'où le gain sémantique et la baisse de taille), `semantique_nu` légèrement
> inférieur, NUM reste contenu, liste fermée = heuristique POS + vocabulaire fermé, pas de
> gold humain. **JSON** : [`fr-rsn-fermes-fr.json`](fr-rsn-fermes-fr.json) ·
> **F1b** : [`fr-rsn-v1.json`](fr-rsn-v1.json) · **F1c** : [`fr-rsn-compact.json`](fr-rsn-compact.json) ·
> **T2** : [`fr-rsn-t2.json`](fr-rsn-t2.json) · **Tests** : [`../tools/tests/test_fr_rsn.py`](../tools/tests/test_fr_rsn.py) (17).

## 1. Le correctif

Dans `_info_contenu_fr` de [`../tools/fr_rsn.py`](../tools/fr_rsn.py), un jeton n'est
compté comme mot de contenu que si `len(norm) >= 2 and norm not in STOPWORDS_FR and not
_est_ferme(t["pos"], raw)` — exactement le filtre déjà utilisé par `_info_contenu_en`
(`_est_ferme_en`) et par le constructeur de table (`not _est_ferme`). Avant F8, le pack
français n'excluait que la liste `STOPWORDS_FR` (71 mots) et comptait donc les pronoms,
déterminants, prépositions, conjonctions et auxiliaires dans le dénominateur de couverture
et dans les degrés de contenu ; certains recevaient même un atome du lexique V14, alors
qu'ils n'ont pas de contenu lexical.

**Conséquences attendues** : dénominateur de couverture réduit aux mots de contenu
(comme en anglais) ; les mots fermés ne reçoivent plus d'atome de contenu (`·`), ce qui
allège le corps et améliore la réalisation sémantique ; les degrés/statuts Ł3 portent sur
le contenu lexical seul.

## 2. F1b : avant / après

| document | couverture avant | **couverture après** | inconnu après | confiance après | chrF sém. avant → après | chrF nu avant → après |
|---|---:|---:|---:|---:|---:|---:|
| `udhr_fr` | 0,7185 | **0,7513** | 0,2487 | 0,2031 | 37,53 → **38,42** | 21,67 → 21,95 |
| `alice_fr` | 0,5336 | **0,6116** | 0,3884 | 0,1771 | 46,18 → **46,54** | 20,49 → 19,96 |
| `romeo_fr` | 0,5436 | **0,6350** | 0,3650 | 0,1854 | 43,02 → **43,38** | 18,71 → 18,37 |
| `format_rsn_md` | 0,5070 | **0,5259** | 0,4741 | 0,1466 | 36,56 → **36,90** | 13,66 → 14,06 |
| **macro** | — | — | — | — | **40,8193 → 41,3082** | **18,6340 → 18,5854** |

**Contrôles F1b** : RSN valides 4/4, complet exact 4/4 (chrF 100), structure lignes 4/4,
miroir hash sémantique **1/4** (UDHR seul, inchangé), accord d'atomes sémantique 1,000,
sonde de style FR **93,75 %** (p 0,005) inchangée, blocs/structure/style inchangés.
**Coût** : analyse 1,49 s, réalisation 0,13 s. **Codec** : JSON compact 10 900 900 o,
conteneur **647 100 o** (1,446× source, ÷16,85), décodage exact 4/4.

## 3. T2 FR : avant / après (test T0, 4 739 paragraphes)

| métrique | avant | après |
|---|---:|---:|
| couverture moyenne | 0,5728 | **0,6774** |
| inconnu moyen | 0,4272 | **0,3226** |
| confiance moyenne | 0,1665 | **0,1976** |
| chrF sémantique moyen | 44,0907 | **44,0907** (inchangé) |
| `semantique_nu` moyen | 18,0176 | **17,5170** |
| delta sémantique − nu | +26,0731 | **+26,5737** |
| table (entrées) | 117 | **115** |
| RSN valides / complet exact | 4 739 / 4 739 | **4 739 / 4 739** |
| lignes identiques / miroir hash | 4 739 / 4 739 | **4 739 / 4 739** |
| accord atomes moyen | 1,000 | 1,000 |

**T2 EN** : couverture 0,4358, sémantique 49,1363, nu 21,6715 — **inchangé** (le pack
anglais utilisait déjà `_est_ferme_en`). `de`/`es` restent refusés (`FR_RSN_LANGUE`),
fuite train/test 0, durée 92,1 s.

## 4. Ce qui pourrait rendre ce résultat faux

1. **Changement de définition du contenu** : les couvertures F1b/T2 FR après F8 ne sont pas
   directement comparables aux fiches F0/F1b antérieures ; F1b JSON et la fiche F1b sont
   mis à jour (note F8), la fiche F7 (opt-in) reste celle de son commit.
2. **Corps modifié** : les mots fermés qui recevaient un atome du lexique V14 ne le
   reçoivent plus ; c'est ce qui explique le gain sémantique (+0,49) et la baisse du
   conteneur compact (651 028 → 647 100 o), mais les RSN français antérieurs diffèrent.
3. **`semantique_nu` baisse légèrement** : 18,63 → 18,59 en F1b, 18,02 → 17,52 en T2 FR ;
   le delta sémantique − nu augmente (26,07 → 26,57), interprétation à ne pas confondre avec
   un gain du squelette nu.
4. **Liste fermée** : dépend de l'heuristique POS française et de `_vocabulaire_ferme("fr")`
   (155 mots) ; `NUM` reste compté comme contenu ; pas de gold humain de contenu.
5. **F7 opt-in non rejoué** : ses chiffres (F1b 40,67, T2 FR 58,68 %) datent d'avant F8 ;
   une note de suite le signale ; F7-bis devra re-mesurer sur la nouvelle définition.
6. **Anglais inchangé** : F2/T2 EN ne bougent pas ; F1c/F1b chiffres mis à jour, F2 JSON et
   fiches non touchés.

## 5. Décision et prochaine action

**F8 est mesuré, écrit et rejouable** : le pack français utilise le même filtre de mots
fermés que le pack anglais ; le sémantique F1b progresse (+0,49), la couverture T2 FR
gagne +10,46 pts, le hash sémantique F1b reste 1/4 et T2 FR 100 %, aucun contrôle négatif
ne régresse. **Prochaine action F7-bis** : re-mesurer et affiner la morphologie française
sur cette définition ; **T2b** `de`/`es` + parité Rust côté T.

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-fermes-fr.json`](fr-rsn-fermes-fr.json) | avant/après F1b/T2 FR, contrôles, limites |
| [`fr-rsn-v1.json`](fr-rsn-v1.json) · [`fr-rsn-compact.json`](fr-rsn-compact.json) · [`fr-rsn-t2.json`](fr-rsn-t2.json) | bancs régénérés |
| [`rapport-modele-fr-rsn-v1.md`](rapport-modele-fr-rsn-v1.md) · [`rapport-rsn-compact.md`](rapport-rsn-compact.md) · [`rapport-traduction-rsn-t2-fr-rsn.md`](rapport-traduction-rsn-t2-fr-rsn.md) | fiches F1b/F1c/T2 mises à jour |
| [`../tools/fr_rsn.py`](../tools/fr_rsn.py) | filtre `_est_ferme` dans `_info_contenu_fr` |
| [`../tools/tests/test_fr_rsn.py`](../tools/tests/test_fr_rsn.py) | borne de couverture UDHR 0,73–0,78 |

```bash
python3 tools/fr_rsn.py --mesurer --json reports/fr-rsn-v1.json --work work/fr-rsn-v1
python3 tools/fr_rsn.py --mesurer-codec --json reports/fr-rsn-compact.json --work work/fr-rsn-v1
python3 tools/traduction_rsn_t2_fr_rsn.py --mesurer --json reports/fr-rsn-t2.json
python3 tools/tests/test_fr_rsn.py -v
```

## 7. Verdict

- **F1b** : sémantique **40,82 → 41,31**, nu 18,63 → 18,59, couverture 50,7–75,1 % (hausse),
  RSN 4/4, exact 4/4, hash sémantique 1/4 inchangé ; codec **651 028 → 647 100 o**.
- **T2 FR** : couverture **57,28 → 67,74 %**, sémantique 44,09 inchangé, nu 18,02 → 17,52,
  delta 26,07 → 26,57, table 117 → 115, hash 100 %, exact 100 % ; **T2 EN inchangé**.
- **Contrôles** : même filtre que le pack anglais, 30 tests verts, `de`/`es` refusés,
  fuite 0 ; **limites** : définition du contenu modifiée, `semantique_nu` en baisse,
  F7 opt-in à re-mesurer.
- **Reste** : F7-bis morphologie FR ; T2b `de`/`es` + parité Rust.
