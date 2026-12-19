# N2 — corpus propre élargi : 29,06 Mo, contamination 0/2 814 en val et en test

> **Ligne de roadmap** : N2 (levier § 5 du rapport 142m) · **Date** : 2026-12-18 · **Verdict** : `data/corpus_propre_large/train.txt` fait **29 057 860 o (29,06 Mo)**, **297 715 passages** (lignes non vides), soit **8,95×** les 3,24 Mo de `data/corpus_propre/train.txt`.
> **Chiffre** : 29 057 860 o · 297 715 passages · 375 275 lignes · canal 29 057 860 o · 21 lignes exclues (1 692 o) · **0** contamination.
> **Mesure** : `python3 tools/verifie_contamination.py --train data/corpus_propre_large/train.txt --val data/corpus_propre/val.txt --test data/corpus_propre/test.txt --eval data/corpus_propre/val.txt --eval data/corpus_propre/test.txt --fenetre 128 --pas 64 --echantillon 0` → val **0/2 814**, test **0/2 814**, doublons de lignes **0/1 617** et **0/1 641**.
> **Dispositif** : `tools/corpus_propre_large.py` assemble 3 sources en flux (11,2 % dépôt, 52,8 % littérature propre, 36,1 % wiki FR échantillonné 10 Mio en 5 blocs) et retire toute ligne touchée par une fenêtre exacte de 128 o ou une ligne exacte ≥ 64 o de `data/corpus_propre/{val,test}.txt` (référence inchangée).
> **Contrôle négatif** : 220 o de la référence injectés dans une source synthétique → **93 fenêtres détectées, 1 ligne exclue**, fenêtre absente après ; avec `verifie_contamination.recouvrement`, brut > 0 / filtré 0 ; tests **6/6 verts**.
> **Ce qui pourrait le rendre faux** : contrôle exact seulement (paraphrase, fragment < 128 o hors ligne retirée) ; wiki échantillonné en 5 blocs de 2 Mio sur 186 Mo ; le probe brut `corpus_fr_litterature.txt` est largement vu (probe tenu à l'écart : `corpus_litt_propre/val.txt`) ; le mélange déplace le domaine (52,8 % littérature) — un gain N2 confondrait volume et diversité.
> **Limites** : mesures et canal en CPU uniquement ; aucun entraînement N2 lancé dans cette fiche ; autres probes OOD (anglais, wikitext2) non revérifiés.
> **Fichiers** : `tools/corpus_propre_large.py`, `tools/tests/test_corpus_propre_large.py`, `data/corpus_propre_large/{train.txt,train.canal}`, `reports/corpus-propre-large.json`, `work/corpus-propre-large/verification.json`.

## Ce qui est produit

Le levier suivant nommé par [`rapport-n2-porte-propre-142m.md`](rapport-n2-porte-propre-142m.md) § 5 était un
corpus propre plus large que les 3,24 Mo de `data/corpus_propre/train.txt`. Aucun fichier existant n'a été
modifié : `data/corpus_propre/` reste la référence, ses empreintes sont inchangées (val
`d9ffb0bb49d5fe088062d411e0b1b7b1d373c2d602e2c6f4556c93a101819f57`, test
`566d467e3c7ecdbd280fbc6766627adc6d8d37560c04a69d6b8c554be6983531`).

| source | octets source | retenus | passages | exclues | sha256 retenu |
|---|---:|---:|---:|---:|---|
| `data/corpus_propre/train.txt` | 3 244 858 | 3 243 167 | 35 732 | 21 (1 692 o) | `618708de…` |
| `data/corpus_litt_propre/train.txt` | 15 332 926 | 15 332 927 | 249 513 | 0 | `303e5f1a…` |
| `data/wiki_fr/propre/train.txt:10485760` | 186 089 472 | 10 481 766 | 12 470 | 0 | `eca7a45a…` |
| **total `train.txt`** | — | **29 057 860** | **297 715** | **21** | **`45385a22f6da2000bb85b8233fc5af577594ceaba9c1c4abd348d75178121d51`** |

Le wiki est échantillonné à des offsets linéaires (0, 45 998 364, 91 998 062, 137 994 328, 183 992 373),
5 blocs de 2 097 152 o coupés à la fin de ligne. Les deux sources qui ne finissaient pas par un saut de
ligne en reçoivent un (+1 o chacune, compté dans `octets_separateur_ajoute`).

Canal : `data/corpus_propre_large/train.canal`, **29 057 860 o** (même longueur que le texte), sha256
`d80bc6ae71f598c78a03221d45eaaf3a3a26a34ca8c30da043565fc19b30a46a`, produit par
`python3 tools/canal_structure.py --entree data/corpus_propre_large/train.txt --sortie data/corpus_propre_large/train.canal`
(sans `--frontieres`, comme `data/corpus_propre/train.canal` : la régénération de ce dernier redonne
exactement son sha256 `a7ecc843…`). Classes 0–4 : 16 854 760 / 6 090 687 / 4 913 042 / 858 143 / 341 228.

## Dispositif et mesures

- **Assemblage en flux** : lecture ligne à ligne, index des 360 194 fenêtres de 128 o de val+test
  (set de hachages + vérification exacte des octets), contexte `fenetre - 1` pour voir les fenêtres à
  cheval sur un saut de ligne, mémoire bornée par `fenetre` + une ligne.
- **Exclusion double** : fenêtres exactes de 128 o (toutes positions) **et** lignes exactes ≥ 64 o
  (`.strip()`), l'unité de `doublons_entre_splits` du vérificateur existant. Le train d'origine portait
  déjà 13/1 617 et 6/1 641 doublons de lignes courtes (< 96 o, hors shingle) ; 21 occurrences ont été
  retirées de la source dépôt, 0 des deux autres sources, et 0 fenêtre de 128 o n'a été trouvée.
- **Vérification existante** : le script appelle `tools/verifie_contamination.py` en sous-processus
  (commande et résultat dans le JSON, copie dans `work/corpus-propre-large/verification.json`) et
  **échoue** si une fenêtre ou un doublon de ligne subsiste. Résultat : **0/2 814** val, **0/2 814**
  test, **0/1 617** et **0/1 641** doublons de lignes.
- **JSON strict** : `reports/corpus-propre-large.json` (`schema: corpus-propre-large/v1`, pas de NaN,
  re-parsé avec `parse_constant` qui rejette les constantes non standard) porte sources, sha256, octets,
  passages, split, exclusion, contamination, canal et contrôle négatif.
- **Tests** : `python3 -m pytest -q tools/tests/test_corpus_propre_large.py` → **6 passed** (0,23 s).

## Contrôles

- **Négatif intégré** : une source synthétique de 3 lignes dont une contient 220 o de la référence →
  **93 fenêtres détectées**, **1 ligne exclue**, les 2 lignes propres conservées, fenêtre présente avant
  et absente après (`controle_negatif.passe = true` dans le JSON).
- **Négatif outil existant** (test) : `recouvrement` sur le train brut injecté trouve > 0 fenêtre ;
  après `filtre_contamination`, il en trouve **0**.
- **Non-régression des sources** : sha256 des sources et des références recalculés et vérifiés dans le
  JSON ; `data/corpus_propre/{train,val,test}.{txt,canal}` n'ont pas été écrits.

## Ce qui pourrait rendre le résultat faux, et limites

1. **Contrôle exact seulement** : une paraphrase, ou un fragment de moins de 128 o qui ne constitue pas
   une ligne entière ≥ 64 o, passe ; la fenêtre 128 o est vérifiée à toutes les positions par le filtre
   mais le vérificateur CLI échantillonne aux pas 64 (2 814 fenêtres par split).
2. **Échantillon wiki borné** : 10 Mio sur 186 Mo (5,6 %), en 5 blocs contigus répartis ; ces blocs
   peuvent être localement corrélés (ordre alphabétique des titres) et ne représentent pas tout le wiki.
3. **Mélange de domaines** : 52,8 % littérature, 36,1 % wiki, 11,2 % dépôt. Un gain de PPL sur
   `data/corpus_propre/{val,test}` confondrait donc volume, propreté et déplacement de domaine ; le probe
   brut `data/corpus_fr_litterature.txt` d'`eval_n2_propre.py` est largement vu. Le probe littérature
   tenu à l'écart est `data/corpus_litt_propre/val.txt` (split d'origine, contamination 0/3 000 au
   manifeste `corpus-litt-propre.json`), non revérifié ici.
4. **Non testé** : entraînement N2 (aucun pas, CPU uniquement), autres probes OOD (anglais, wikitext2),
   et réutilisation par un entraîneur qui attend val/test dans le même répertoire (`data/corpus_propre/`
   reste la référence à passer séparément).

## Prochaine action

Entraîner N2 (même recette 142m_rope, 8 000 pas, prior q28) sur
`data/corpus_propre_large/train.txt` + `train.canal`, évaluer sur `data/corpus_propre/{val,test}` et
`data/corpus_litt_propre/val.txt` inchangés, et comparer au **2,6835** de la fiche 142m.

```bash
python3 tools/corpus_propre_large.py \
  --source data/corpus_propre/train.txt \
  --source data/corpus_litt_propre/train.txt \
  --source data/wiki_fr/propre/train.txt:10485760 \
  --sortie data/corpus_propre_large/train.txt --canal \
  --manifeste reports/corpus-propre-large.json \
  --verification-json work/corpus-propre-large/verification.json
python3 -m pytest -q tools/tests/test_corpus_propre_large.py
```
