# Pont dhātu × V14 sur les 75 textes OCR bruts de la campagne — 0,4753 contre 0,1520 (N6.7)

> **Statut** : ✅ **mesuré le 2026-12-18** — mesure inédite sur les **75 textes OCR bruts** de la campagne (`work/n6-7-ocr-brut-campagne/*.txt`), roadmap **N6.7** ; aucun fichier existant modifié, aucun commit.
> **Chiffre** : pool des **75 textes** = **4 355 observables, 2 070 succès, taux 0,4753** ; nul table **0,1520**, **p 0,0001** (10 000 tirages, graine 20261203) ; comparaison : **−0,17 pt** vs termes top-600 (0,4770 / 0,1529), **−0,95 pt** vs 76 contenus uniques (0,4848 / 0,1512), **−7,28 pts** vs pool CEGEP brut (0,5481 / 0,1649) ; **59/75** textes ont ≥ 1 observable, **16/75** aucun.
> **Mesure** : `python3 tools/mesurer_pont_ocr_campagne_brut.py --json reports/n6-7-pont-campagne-brut.json` → `[pool 75] 4355 observables, 2070 succes, taux 0.4753` ; `[controle table_permutee] nul 0.152 p 0.0001 tirages 10000` ; `[duree] 53.04 s` ; JSON strict 100 117 o (`allow_nan=False`) ; `python3 tools/tests/test_pont_ocr_campagne_brut.py` → **3 tests, 0,15 s, OK**.
> **Dispositif** : imports de `tools/dhatu_v14_fr.py` (`ATOMES`, `GRAINE`, `LIMITE`, `N_PERM`, `controle_constante`, empreintes) et `tools/mesurer_pont_ocr_fr.py` (`observables_depuis_texte`, `mesure`), lexique V14 30k (22 999 mots, sha `aaa505f7…`), listes `FRANCAIS` (132 entrées / 128 mots uniques), table gelée identique à `MAPPING` (sha `737a72d6…`) ; population principale = **75 `.txt` non vides** (0 vide, 0 exclu), **25 tronqués** au plafond 40 000 car. (1 247 458 / 2 650 025 car. utilisés) ; refus **`OCR_VIDE`**, id **`4167db004ad76d13`** (`001.0 f1556658616.pdf`, 40 p. déclarées), **sans `.txt`** ; par document = table permutée 10 000 tirages + atome constant, pool = 4 contrôles 10 000 tirages + constante.
> **Contrôle négatif** : sur le pool, **table permutée 0,1520** (p 0,0001), **atomes mélangés 0,1676** (p 0,0001), **listes mélangées 0,1553** (p 0,0001), **listes échangées 0,1543** (p 0,0005), **atome constant 0,1871** (`∃`→LOCATE), borne haute d'un prédicteur constant **0,2512** (COMM) : tous nettement sous **0,4753** ; par document, table permutée sur les 59 textes observables (31/59 p ≤ 0,05 brut, non corrigé du multiple).
> **Ce qui pourrait le rendre faux** : (1) l'artefact V14 est une **projection apprise** (ridge, bruit) ; (2) les listes `FRANCAIS` sont **petites** (128 mots uniques, 35 absents de l'artefact) ; (3) **sac de mots** : ordre, syntaxe, négations ignorés — **le pont ne valide pas le sens** ; (4) **ré-OCR ≠ original** (tesseract, aucune mesure WER ici) ; (5) **troncature** à 40 000 car. (25/75 docs, 47 % des caractères) ; (6) **16/75** textes sans observable et libellé `fra` hérité de la campagne non revérifié mot à mot ; (7) p par document non corrigées, p conditionnel à la table déclarée.
> **Limites non testées** : cosinus/vecteur global 7 dims, direction inverse, sens/ordre, fidélité OCR/WER, sensibilité « clés normalisées » sur ces 75 textes (elle baissait déjà les chiffres dans `n6-7-ocr-fr.json`), comparaison anglaise recalculée.
> **Prochaine action** : intégrer **0,4753** comme chiffre brut de référence N6.7, statuer sur le refus `4167db004ad76d13` (`OCR_VIDE`) et clore N6.7 ; JSON [`n6-7-pont-campagne-brut.json`](n6-7-pont-campagne-brut.json), outil [`../tools/mesurer_pont_ocr_campagne_brut.py`](../tools/mesurer_pont_ocr_campagne_brut.py), test [`../tools/tests/test_pont_ocr_campagne_brut.py`](../tools/tests/test_pont_ocr_campagne_brut.py).

## 1. Population, exclusions et refus nommé

- **75 `.txt`** dans `work/n6-7-ocr-brut-campagne/`, **75 non vides** (min 51 o, max 443 241 o, total 2 753 315 o), **0 fichier vide**, **aucun exclu** : la population principale est bien les **75 textes**.
- Manifeste de campagne : **76 contenus uniques** (`75 ok`, `1 refus`) ; le refus **`OCR_VIDE`** est l'id **`4167db004ad76d13`**, `relpath` `collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf` (**40 pages déclarées**, `txt_ecrit=false`), **sans `.txt`** — il n'entre donc pas dans la mesure et est nommé ici et dans le JSON (`population.refus_sans_txt`).
- **59/75** textes ont ≥ 1 observable ; **16/75** n'en ont aucun (textes courts ou hors des petites listes `FRANCAIS`), noms dans le JSON (`population.sans_observables_noms`) : `00ef43742237f5ce.txt`, `059f5a65f460e372.txt`, `121a73e298ec947a.txt`, `1c3e6ec58ae332c5.txt`, `37c5164f1f454af4.txt`, `4023af686a2331f8.txt`, `4b29bcf8ab6b94b1.txt`, `4d39e951f210e470.txt`, `5d464305ecf61f8c.txt`, `7743c6c93bc30284.txt`, `7bbc5f6d909221d1.txt`, `8ef50095bb005c25.txt`, `b21be3bd6dfa4535.txt`, `b3b8c11248dfb2b9.txt`, `c7aaf6bd4f2c6614.txt`, `d3fbb7489aed9813.txt`.
- **25/75** textes dépassent 40 000 caractères et sont tronqués par le protocole exact (`population.textes_tronques_noms` dans le JSON) : **1 247 458** caractères utilisés sur **2 650 025** disponibles (47,1 %), d'où la couverture pool **0,0364** (4 355 observables / 119 588 mots de contenu).

## 2. Protocole exact et imports

Le script `tools/mesurer_pont_ocr_campagne_brut.py` réutilise **par import** les fonctions du pont FR, sans modifier aucun fichier :

- `tools/dhatu_v14_fr.py` : `tokeniser` et `est_contenu` (via `observables_depuis_texte`), `LIMITE=40000`, `GRAINE=20261203`, `N_PERM=10000`, `controle_constante`, empreintes SHA-256 ;
- `tools/mesurer_pont_ocr_fr.py` : `observables_depuis_texte` (tokenisation `[^\W\d_]+`, NFC, minuscule, élisions coupées, mots de contenu longueur ≥ 2 hors 71 stopwords, atome dominant = argmax 14 dims du lexique V14, observable si ≥ 1 dhātu déclenché dans `FRANCAIS`) et `mesure` (contrôles permutés) ;
- `tools/lexique_v14.py` : `charger` sur `reports/lexique-v14-30k.meta.json` (22 999 mots, sha256 NPZ `aaa505f70c33…`) ;
- `tools/dhatu_v14.py` : `DHATUS`, `FRANCAIS`, `MAPPING` ; table gelée `reports/table-pont-dhatu-v14.json` (sha256 `737a72d66ecb…`, `egale_a_MAPPING=true`).

## 3. Résultat du pool et comparaisons

| Population | Observables | Succès | Taux | Nul table | p table |
|---|---:|---:|---:|---:|---:|
| **75 textes bruts campagne (cette mesure)** | **4 355** | **2 070** | **0,4753** | **0,1520** | **0,0001** |
| Termes campagne top-600, 186 docs (`n6-7-ocr-fr.json`) | 11 690 | 5 576 | 0,4770 | 0,1529 | 0,0001 |
| Termes campagne, 76 contenus uniques (`n6-7-ocr-fr.json`) | 3 894 | 1 888 | 0,4848 | 0,1512 | 0,0001 |
| OCR bruts CEGEP, pool FR 6 textes (`n6-7-ocr-fr.json`) | 374 | 205 | 0,5481 | 0,1649 | 0,0001 |

- Le chiffre brut de campagne **0,4753** est quasi identique au chiffre sur termes top-600 **0,4770** (−0,17 pt, −0,36 %), légèrement sous les 76 uniques **0,4848** (−0,95 pt), et **7,28 pts sous le pool CEGEP brut 0,5481** (−13,3 %) — corpus et taille d'échantillon différents (4 355 vs 374 observables).
- Contrôles négatifs du pool (10 000 tirages, graine 20261203) : table permutée **0,1520** (p 0,0001, min/max/écart-type dans le JSON), atomes mélangés **0,1676** (p 0,0001), listes mélangées **0,1553** (p 0,0001), listes échangées **0,1543** (p 0,0005), atome constant `∃`→LOCATE **0,1871** ; meilleur dhātu constant COMM **0,2512** — tous sous 0,4753.
- Par document : chaque texte est mesuré seul (table permutée **10 000 tirages**, graine 20261203, plus atome constant). Les 59 textes observables ont de 3 à 332 observables (médiane pool 7, max `715c16c291760223.txt` = 332), taux par document de 0,0 à 1,0 (médiane 0,3918) ; **31/59** ont p_table ≤ 0,05 (dont 2 à 0,0001), sans correction pour tests multiples — seuls le pool et les contrôles globaux portent l'inférence principale.

## 4. Ce que la mesure ne dit pas (limites)

- **Le pont ne valide pas le sens** : il mesure la concordance `mot → atome dominant (argmax appris) → dhātu déclaré`, pas une compréhension ; c'est un **sac de mots** (ordre, syntaxe, négations perdus).
- **Projection apprise** : le lexique V14 français est une prédiction ridge des atomes anglais (bruit hérité) ; les **listes `FRANCAIS` sont petites** (128 mots uniques, 132 entrées, 35 absents de l'artefact) et de la main de l'auteur de la table.
- **Ré-OCR ≠ original** : ces 75 `.txt` sont une ré-OCRisation de la campagne, pas le texte OCR d'origine ; aucune mesure WER/fidélité, pas de vérification langue mot à mot (libellé `fra` hérité de `ocr_scans.py`).
- **Troncature** à 40 000 car. : 25 documents sur 75 sont coupés (47,1 % des caractères de la campagne utilisés) ; les résultats ne concernent que ces préfixes.
- **Couverture faible** (0,0364) et **16/75** documents sans observable ; p par document non corrigées ; p de permutation conditionnel à la table déclarée ; la sensibilité « clés normalisées » (qui baissait les taux dans `n6-7-ocr-fr.json`) n'est pas recalculée ici.

## 5. Reproductibilité

```
python3 tools/mesurer_pont_ocr_campagne_brut.py --json reports/n6-7-pont-campagne-brut.json
python3 tools/tests/test_pont_ocr_campagne_brut.py
```

JSON complet strict : [`n6-7-pont-campagne-brut.json`](n6-7-pont-campagne-brut.json) (100 117 o, `allow_nan=False`, vérifié par relecture JSON) ; test léger : `protocole/borne`, `inventaire/refus`, `2 textes réels + pool 25 tirages` (3 tests OK en 0,15 s). Durée du run complet : **53,04 s** (CPU).
