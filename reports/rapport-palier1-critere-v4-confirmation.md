# N — confirmation du critère palier 1 v4 : q28 et 142 M RoPE **refusés en A**, B échoue (2,6835 > 2,5), palier 1 **NON validé**

> **Ligne de roadmap** : **N** (le palier 1) · **Date** : 2026-12-17 · **Statut** : confirmation exécutée
> sur les 5 graines pré-enregistrées (2 026, 2 718, 31 415, 1 618, 4 242), sans entraînement.
> **Verdict** : ❌ **le palier 1 reste NON validé**.
> **A (génération) v4** : aucun candidat ne passe les 25 sorties. **q28 base refusé** (R1 UTF-8
> **24/25** — une troncature à 200 o au milieu d'un caractère, 0 octet de remplacement — et R3
> **trigrammes max 4 > 3** ; boucles 2/25 = 8 % ≤ 10 %, V14 0,6786 et GV min 4/5 conformes).
> **`142m_rope_8k` refusé** (R1 25/25 et R4 min 4/5 conformes, mais R2 V14 **0,1139** et R3
> **13/25 = 52 % de boucles, trigrammes max 60** : générations dégradées, chiffres/zéros en boucle).
> **Noté 73 M refusé** (R1, R3, R4), **34 M refusé** (R2 ; 0,0586 avec le chargeur absolu v3,
> **0,0920 avec le chargeur RoPE correct** — les deux échouent), **aléatoire et unigramme refusés**
> (R1/R2). **La falsification n° 3 de v4 est déclenchée** : q28 échoue A sur les nouvelles graines,
> et pas seulement par l'artefact de troncature (R3 trigramme 4 indépendant). Les seuils n'ont pas
> été modifiés (JSON v4 sha256 `9c23e044…315e1` vérifié).
> **B (porte N2) échoue** : `work/n2-clean-nuit/142m_rope_8k.pt` (sha256 `c1203b2a…825f`) donne
> **2,6835** en val 1 024 (déterminisme 2,6835 = 2,6835), **2,7368** en test, permutation
> **2 113,0265** ; seuil **2,5 non atteint**, manque **0,1835**. Re-vérifié par
> `tools/porte-n2.sh --mode chantier` (code 1 attendu).
> **Dispositif** : [`tools/banc_palier1_critere_v4.py`](../tools/banc_palier1_critere_v4.py), top-40 /
> T = 0,5, 200 octets, 5 prompts v3, 5 graines neuves = **25 sorties par modèle** ; métrique v3
> exacte (parité vérifiée avec `v2.mesurer_gen`), juge `bl.Heuristique` ; **596,4 s** (GPU partagé,
> un seul GPU). **Reproductibilité** : seconde exécution q28 indépendante → **25/25 sorties
> identiques octet pour octet** (hash concaténé `1759033d…ab31` identique), décisions identiques.
> **Tests CPU** : 14/14 passent (`tools/tests/test_banc_palier1_v4.py`).
> **Limite de chargeur** : le sidecar de `work/n2ac/mix1024-60k.pt` (34 M) déclare `positions=rope` ;
> v3 le chargeait en absolu (même erreur que celle documentée par `porte_n2.py`). Mesuré avec les
> deux chargeurs : refus R2 dans les deux cas, verdict inchangé, mais les chiffres 34 M de v3/v4
> sont issus du mauvais chargeur.
> **JSON** : [`palier1-critere-v4-confirmation.json`](palier1-critere-v4-confirmation.json) (sha256
> `8895cab70729bc60412ffaa68ba39f15554d7addcf49723adac6661397f6a07d`, 341 207 o) ·
> **Critère** : [`palier1-critere-v4.md`](palier1-critere-v4.md) · [`palier1-critere-v4.json`](palier1-critere-v4.json) ·
> **v3** : [`rapport-palier1-critere-v3.md`](rapport-palier1-critere-v3.md) ·
> **Porte N2** : [`porte-n2-repin.json`](porte-n2-repin.json) · [`../tools/porte-n2.sh`](../tools/porte-n2.sh).

## 1. Dispositif exécuté

- **Critère pré-enregistré** : `reports/palier1-critere-v4.json`, sha256
  `9c23e04404191de5e128d2a9ab6a7a467f9383304007ff441b2642e649c315e1` (conforme avant et après la
  mesure ; aucun seuil ni règle modifié).
- **Génération** : top-40 / T = 0,5, 200 octets, prompts « La France est », « Le chat », « Dans la
  ville », « Le gouvernement a décidé », « Paris est », graines **2 026, 2 718, 31 415, 1 618,
  4 242** (aucune graine de développement v3 réutilisée) → **25 sorties** par modèle et par
  contrôle. Greedy non mesuré (non jugeant) ; les métriques des 50 premiers octets sont dans le
  JSON à titre indicatif.
- **Modèles** : `q28_142m` (`work/nuit-26-11/q28.pt`, sha256 `eb9606b1…c52e`, absolu, fenêtre 256),
  `142m_rope_8k` (`work/n2-clean-nuit/142m_rope_8k.pt`, sha256 `c1203b2a…825f`, **RoPE**, fenêtre
  512, chargeur `work/n2ac/rope_model.charge_rope`), `palier1_73m`
  (`work/n2ac/mix1024-100m-palier1.pt`, sha256 `cfef5fe0…424b`, absolu), `reference_34m`
  (`work/n2ac/mix1024-60k.pt`, sha256 `582fc97f…672c`, chargé comme en v3 en absolu) et
  `reference_34m_rope` (même checkpoint, chargé en RoPE selon son sidecar).
- **Contrôles négatifs** : poids au hasard (architecture q28, graine de poids 1 234) et unigramme
  d'octets du corpus, tirés sur les **5 graines de confirmation** (25 sorties chacun).
- **Métrique** : celle de `tools/banc_palier1_critere.mesurer_gen` (UTF-8 strict, cycles/segments,
  V14, trigrammes, GV/ciment par `bl.Heuristique`) ; parité v3 vérifiée sur la première sortie de
  chaque modèle. Les sorties brutes sont conservées en hexadécimal + sha256 + texte dans le JSON.
- **Commande** :
  `PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/banc_palier1_critere_v4.py --graines 2026,2718,31415,1618,4242 --modeles q28_142m,142m_rope_8k,palier1_73m,reference_34m,reference_34m_rope --controles --device cuda --sortie reports/palier1-critere-v4-confirmation.json`
  (log `work/palier1-v4/confirmation.log`).

## 2. Résultats par modèle et par critère (25 sorties)

| modèle / contrôle | R1 UTF-8 strict | R2 mots V14 (moyenne ; min graine) | R3 boucles (n/25 ; taux) et trigr. max | R4 GV (min/graine) | ciment (diag.) | **A v4** |
|---|---:|---:|---:|---:|---:|:---:|
| **q28 142 M** (`q28.pt`) | ❌ 24/25 | ✅ **0,6786** (0,6111) | ❌ 2/25 = 8,0 % (≤ 10 %) ; **trigr. 4** | ✅ 4/5 | 0,5897 | **refusé** (R1, R3) |
| **142 M RoPE 8k** (`142m_rope_8k.pt`) | ✅ 25/25 | ❌ **0,1139** (0,0717) | ❌ **13/25 = 52,0 %** ; **trigr. 60** | ✅ 4/5 | 0,2406 | **refusé** (R2, R3) |
| palier 1 73 M (absolu) | ❌ 23/25 | ✅ 0,6299 (0,5359) | ❌ 11/25 = 44,0 % ; trigr. 9 | ❌ 3/5 | 0,5679 | **refusé** (R1, R3, R4) |
| référence 34 M (chargeur absolu v3) | ✅ 25/25 | ❌ 0,0586 (0,0483) | ✅ 0/25 ; trigr. 1 | ✅ 5/5 | 0,3153 | **refusé** (R2) |
| référence 34 M (**chargeur RoPE**) | ✅ 25/25 | ❌ 0,0920 (0,0506) | ✅ 0/25 ; trigr. 1 | ✅ 5/5 | 0,3159 | **refusé** (R2) |
| contrôle aléatoire (poids g1234) | ❌ 0/25 | ❌ 0,0000 | ✅ 0/25 ; trigr. 1 | ✅ 5/5 | **0,8069** | **refusé** (R1, R2) |
| contrôle unigramme | ❌ 0/25 | ❌ 0,0106 | ✅ 0/25 ; trigr. 1 | ✅ 5/5 | 0,4335 | **refusé** (R1, R2) |

**Détail par graine** :

- **q28** : V14 0,7091 / 0,6200 / 0,6111 / 0,7382 / 0,7148 ; GV 5/5/5/4/5 ; boucles 0/0/0/1/1
  (graines 1 618 et 4 242). La graine 1 618 « La France est » cumule une boucle (cycle 29 o,
  segment 31 o ×2) et le trigramme 4 (`de voitures de communication` /
  `construction de voitures de comm…`) ; la graine 4 242 « Dans la ville » boucle sur 21 o
  (`…r et de Sandra Brunge`).
- **142 M RoPE** : V14 0,1285 / 0,1155 / 0,1817 / 0,0717 / 0,0722 ; GV 5/5/4/5/4 ; boucles
  0/1/5/4/3 ; sorties saturées de suites de chiffres et de zéros (« 0 0 0… », « 19 19… »,
  « 0000… »), trigrammes jusqu'à 60.
- **73 M** : V14 0,6478 / 0,6340 / 0,6826 / 0,5359 / 0,6492 ; GV 5/5/5/**3**/5 ; boucles
  3/1/1/2/4 ; trigrammes max 9 ; deux sorties coupées en fin de multioctet (R1 23/25).
- **34 M** : V14 0,0864 / 0,0506 / 0,0959 / 0,0642 / 0,1628 avec RoPE (contre 0,0486 / 0,0803 /
  0,0599 / 0,0483 / 0,0560 avec le chargeur absolu) ; 0 boucle, trigrammes 1, 5/5 GV dans les deux
  cas.
- **Contrôles** : aléatoire UTF-8 0/25 (2 038 octets de remplacement), V14 0,0000 ; unigramme
  UTF-8 0/25 (345 remplacements), V14 0,0106. Le ciment élevé du contrôle aléatoire (0,8069 >
  q28 0,5897) confirme qu'il n'est pas un juge de qualité et justifie son retrait des règles
  décisives.

## 3. Lecture et falsifiabilité

1. **Falsification n° 3 déclenchée** : « q28 échoue A sur les 5 nouvelles graines → la prédiction
   “q28 atteint la génération du palier 1” est réfutée ». q28 échoue sur **deux règles
   indépendantes** : R1 (une sortie de 200 octets s'arrête sur l'octet `0xC3`, début d'un
   caractère UTF-8 non terminé ; 0 octet de remplacement) et R3 (trigrammes max 4 > 3). Même en
   neutralisant l'artefact de troncature à 200 octets, R3 reste rouge : le refus n'est pas
   seulement un effet de bord de la longueur fixe.
2. **Falsification n° 1 non déclenchée** : aléatoire et unigramme échouent A (R1 et R2), comme
   prévu.
3. **Falsification n° 2 non déclenchée** : 73 M et 34 M échouent A (73 M sur R1/R3/R4, 34 M sur
   R2) ; aucun petit modèle ne passe pendant que q28 échoue.
4. **Falsification n° 4 réalisée** : B reste ≥ 2,5 (**2,6835**, manque 0,1835 en val ;
   2,7368, manque 0,2368 en test). Le palier 1 n'est pas atteint.
5. **Falsification n° 5 non déclenchée** : seuils et règles inchangés, JSON v4 au sha256
   pré-enregistré.
6. **Falsification n° 6 non déclenchée** : sha256 du checkpoint 142 M RoPE conforme à l'épinglé
   (`c1203b2a…825f`), sidecar conforme (window 512, positions rope, corpus propre) ; autres
   checkpoints identifiés par sha256 dans le JSON.

**Découplage PPL / génération** : `142m_rope_8k` est le meilleur point de la porte N2 (2,6835)
mais s'effondre en génération libre (V14 0,114, 52 % de boucles, trigrammes 60), tandis que q28
base reste proche du seuil de langue (V14 0,679) mais échoue v4 sur R1/R3. La PPL à 1 024 octets
avec canal ne prédit pas la génération top-40/T = 0,5 : la règle du miroir invite à ne pas
présenter 142m_rope_8k comme un candidat palier 1 malgré sa meilleure PPL.

## 4. Reproductibilité et tests

- **Reproductibilité q28** : deux exécutions indépendantes (`reports/palier1-critere-v4-confirmation.json`
  et `work/palier1-v4/repro-q28.json`, 121,2 s) donnent **25/25 sorties identiques** (sha256 des
  200 octets et hexadécimal égaux), hash de la concaténation des sha256
  `1759033d1fba83fa8d6a766fabfa503a10ec590faab15989481534a2dbb9ab31` pour les deux exécutions,
  décisions identiques (`refusé`, motifs R1/R3). Détail :
  `work/palier1-v4/reproductibilite.json`.
- **Tests CPU** : `python3 tools/tests/test_banc_palier1_v4.py` → **14/14 OK** (unittest) et
  `python3 -m pytest -q tools/tests/test_banc_palier1_v4.py` → **14 passed**. Ils couvrent UTF-8
  strict/invalide, V14 sur texte synthétique, seuils de boucle (cycle ≥ 12, segment ≥ 16 ×3,
  bornes basses), trigrammes, GV/ciment sur analyseur synthétique et Heuristique réelle, agrégation,
  et décision jointe R1–R4 (dont ciment non décisif, 10 % sur 25 et 15 sorties, 4/5 GV par graine).

## 5. Limites de chargeur et ce qui pourrait rendre ce rapport faux

- **La référence 34 M de v3/v4 était chargée avec le mauvais chargeur** : son sidecar
  (`work/n2ac/mix1024-60k.pt.json`) et son script d'entraînement (`work/n2ac/entrainer_rope.py`)
  disent `positions=rope`, `window=1024`, alors que `banc_palier1_critere_v3.py` la charge avec
  `NativeModel` absolu. `tools/porte_n2.py` documente déjà ce piège (8,02 vs 2,7856 sur un point
  RoPE). Mesurée avec `charge_rope`, la 34 M monte de V14 0,0586 à 0,0920 mais reste très loin de
  0,50 et échoue toujours A (R2) ; les chiffres 34 M de v3/v4 (0,0638 en développement) ne
  doivent donc pas être cités comme mesure du modèle RoPE correct.
- **Artefact de troncature UTF-8** : R1 exige un décodage strict des 200 octets ; une sortie qui
  coupe un caractère multioctet en position 200 échoue même avec 0 octet de remplacement (cas q28
  et 73 M). C'est la règle pré-enregistrée, non modifiée ici ; q28 échoue aussi R3 indépendamment.
- **142m_rope_8k** : le côté génération est mesuré avec le chargeur RoPE et la fenêtre 512 du
  checkpoint ; la séquence max (prompt + 200 o) reste sous 256 o, donc sous les fenêtres de tous
  les modèles. La porte N2 mesure une PPL avec canal à 1 024 o sur `data/corpus_propre`, pas la
  même chose que la génération libre.
- **Limites du critère v4** (déjà écrites dans v4) : 5 prompts fixes, juge heuristique, 25 sorties,
  une seule graine d'entraînement par checkpoint, `work/` et `data/` non versionnés. Greedy non
  mesuré (non jugeant) ; 50 premiers octets rapportés dans le JSON.
- **B** : non remesuré en entraînement (aucun entraînement ici) ; seule la porte N2 a été rejouée
  en mode chantier sur le checkpoint épinglé (log `work/palier1-v4/porte-n2-chantier.log`, code 1
  attendu, val 2,6835 = val_bis, test 2,7368, permutation 2 113,0265).

## 6. Suite pour B et pour le palier 1

- **Palier 1 : non validé.** A échoue sur q28 et sur le checkpoint exact de B ; B échoue
  (2,6835 > 2,5, manque 0,1835 en val et 0,2368 en test). Les deux conditions conjointes v4 sont
  donc rouges.
- **Prochaine action (B)** : faire baisser la PPL val 1 024 de `142m_rope_8k` de 2,6835 à < 2,5
  (0,1835 à gagner) **sans sacrifier A** — mesurer A et B sur le **même** checkpoint candidat
  épinglé, avec les 5 graines de confirmation ; ne pas promouvoir un point seulement sur la PPL
  (142m_rope_8k en est le contre-exemple). En parallèle, si la référence 34 M est réutilisée dans
  un document de critère, corriger son chargeur RoPE explicitement.
- **Ne pas modifier les seuils v4 après avoir vu ces sorties** ; une éventuelle v5 devrait être
  pré-enregistrée avant toute nouvelle mesure (notamment la question de la troncature stricte à
  200 octets).
- **Prochaine action court terme** : conserver v4 tel quel comme critère du palier 1, acter que
  la prédiction q28 est réfutée sur les graines de confirmation, et orienter l'entraînement vers
  un checkpoint qui passe A (R1/R2/R3/R4) et B (< 2,5) simultanément.

## 7. Fichiers créés

| fichier | rôle |
|---|---|
| [`../tools/banc_palier1_critere_v4.py`](../tools/banc_palier1_critere_v4.py) | banc v4 (options `--graines`, `--modeles`, `--device`, `--controles` ; chargeurs absolu et RoPE ; sorties brutes et verdicts) |
| [`../tools/tests/test_banc_palier1_v4.py`](../tools/tests/test_banc_palier1_v4.py) | 14 tests CPU purs (V14, boucles, trigrammes, GV, agrégation, décision R1–R4) |
| [`palier1-critere-v4-confirmation.json`](palier1-critere-v4-confirmation.json) | confirmation complète : 25 sorties × 5 modèles + 2 contrôles, empreintes, décisions, reproductibilité, vérification B (sha256 `8895cab7…a07d`) |
| `work/palier1-v4/` | logs de confirmation, `repro-q28.json`, `reproductibilite.json`, `porte-n2-chantier.log` (non versionné) |

```bash
# tests CPU
python3 tools/tests/test_banc_palier1_v4.py
python3 -m pytest -q tools/tests/test_banc_palier1_v4.py

# confirmation A (déjà exécutée ; ~10 min sur un GPU partagé)
PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/banc_palier1_critere_v4.py \
  --graines 2026,2718,31415,1618,4242 \
  --modeles q28_142m,142m_rope_8k,palier1_73m,reference_34m,reference_34m_rope \
  --controles --device cuda \
  --sortie reports/palier1-critere-v4-confirmation.json

# condition B (re-vérifiée)
CUDA_VISIBLE_DEVICES=1 bash tools/porte-n2.sh --mode chantier   # code 1 attendu : 2,6835 ≥ 2,5
```
