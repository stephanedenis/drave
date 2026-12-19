# N2 large — audit du split val/test et sous-corpus apparié 3,24 Mo

> **Ligne de roadmap** : N2 · **Date** : 2026-12-19 · **Verdict** : split exactement propre ≥ 96 o mais non « zéro » pour les fragments < 96 o (172 shingles de 64 o val↔test, 13/1 617 + 6/1 641 lignes ≥ 64 o partagées avec train) ; alertes test ≤ val non expliquée par une facilité intrinsèque robuste (métriques hors modèle mixtes, écart neural −0,8 %).
> **Chiffre** : val = test = **180 224 o** (22 chunks de 8 192 o) ; train **3 244 858 o** ; contamination outil **0/2 814** partout ; LCS val↔test **94 o** ; n-gramme ordre 4 : val **2,2843** / test **2,2801** bits/octet (fichiers), fenêtres L1024 **2,2758** / **2,3249** (moyenne test plus haute, médiane −0,0112) ; sous-corpus **3 244 855 o**, **32 461 passages**, canal **3 244 855 o**.
> **Mesure** : `python3 tools/n2_large_diagnostic.py tout` (60 s CPU, JSON strict `reports/n2-large-diagnostic.json`, 49 925 o) ; contamination via `tools/verifie_contamination.py --fenetre 128 --pas 64 --echantillon 0` ; contrôle canal `tools/canal_structure.py` (sans `--frontieres`) ; tests `python3 -m pytest -q tools/tests/test_n2_large_diagnostic.py` → **9 passed** (0,25 s).
> **Dispositif** : audit CPU hors modèle du split `data/corpus_propre` (outil existant + shingles exhaustifs toutes positions k=16..128 + lignes exactes + plus longue sous-chaîne commune + positions Van der Corput des 128 fenêtres d'évaluation L=128..1024 + n-gramme d'octets ordre 4 interpolé entraîné sur `train.txt` + entropies internes + zlib/bz2) ; sous-corpus stratifié déterministe depuis `data/corpus_propre_large/train.txt` (proportions du large 11,16 % dépôt / 52,77 % littérature / 36,07 % wiki, graine `n2-large-diagnostic-3mo-v1`, clé blake2b, passages entiers dédupliqués par domaine), pré-enregistré dans `work/n2-large-diagnostic/preregistrement.md` (sha256 `22df0f8c…`).
> **Contrôle négatif** : permutation des octets de val (graine 0) → CE **15,1339** vs **2,2843** bits/octet (+12,8496, sensible) ; injection d'une fenêtre exacte de 128 o dans un train synthétique → **1/9** fenêtre trouvée avant retrait, **0/9** après (`passe: true`) ; seconde génération du sous-corpus → sha256 identique ; sha256 des sources val/test/train/large inchangés.
> **Ce qui pourrait le rendre faux** : le n-gramme d'octets n'est pas le modèle neural (contexte court, pas de sémantique) et ses écarts val/test sont minuscules et de signes opposés (fichier −0,0042 bit, fenêtres éval +0,0491 bit moyen, médiane −0,0112, 67/128 fenêtres test<val, p=0,659 ; chunk 13 outlier +1,279) ; la contamination n'est exacte que ≥ 96 o (paraphrases et fragments < 96 o non couverts) ; le sous-corpus déduplique les passages et omet les lignes vides, donc diffère structurellement du large ; 8 000 pas n'isolent que mélange vs époques à volume de référence, pas 29 Mo × 10 époques ; un seul seed/lr, 128 fenêtres d'évaluation seulement, aucun run GPU fait ici.
> **Limites** : aucun entraînement GPU/CPU du sous-corpus ; pas de second seed ; pas de probe `corpus_litt_propre/val.txt` ; PPL ≠ lecture ; contrôle exact seulement (shingles k<96 présents : 172 à 64 o val↔test, 0 à 96/128 o) ; canal et empreintes vérifiés mais pas de régénération complète du split source.
> **Prochaine action** : lancer la commande GPU pré-enregistrée sur `data/corpus_propre_large_3mo/` (8 000 pas, 142 M q28, graine 1), comparer val/test/courbe à la référence 2,6835/2,7368 et au large 3,0255/3,0011, appliquer les règles de lecture pré-enregistrées ; vérifier si test ≤ val se reproduit (3e point).

## 1. Audit du split `data/corpus_propre/`

| fichier | octets | sha256 | lignes / passages | chunks 8 192 o | UTF-8 | H ordre 1 (bits/o) | ASCII % |
|---|---:|---|---:|---:|---|---:|---:|
| `train.txt` | 3 244 858 | `8a1856022ed5eb58…` | 36 291 / 35 753 | 397 (396 × 8 192 + 826 o) | invalide (5 U+FFFD) | 4,9448 | 92,597 |
| `val.txt` | 180 224 | `d9ffb0bb49d5fe08…` | 1 966 / 1 940 | 22 | invalide (1, pos 65 535) | 4,9516 | 92,429 |
| `test.txt` | 180 224 | `566d467e3c7ecdbd…` | 1 973 / 1 949 | 22 | invalide (1, pos 114 688) | 4,9425 | 92,358 |

- **Structure du split** (manifeste `reports/corpus-propre.json`) : chunks de 8 192 o, `test i%20==18`, `val i%20==19`. Chaque chunk test **précède immédiatement** le chunk val apparié dans la source : val et test sont 22 paires de chunks adjacents, pas des tirages indépendants. Les fenêtres d'évaluation (`evalue_canal.fenetres`, Van der Corput, 8 lots × 16) ont des offsets **identiques** dans val et test (mêmes tailles), 128 offsets uniques, 0 fenêtre traversant un chunk, les 22 chunks sont couverts (5 ou 6 fenêtres par chunk) pour L=128/256/512/1024.
- **Distribution** : longueurs de lignes moyennes 90,62 (val) vs 90,30 (test), médianes 82 vs 82, p95 173 vs 171 ; espaces 16,00 % vs 15,88 % ; sauts de ligne 1,09 % vs 1,09 % ; octets distincts 146 vs 143. Distributions très proches ; test légèrement moins ASCII et d'entropie d'ordre 1 un peu plus basse.
- **Contamination exacte** :
  - Outil existant (`--fenetre 128 --pas 64 --echantillon 0`) : val→test **0/2 814**, test→val **0/2 814**, train→val **0/2 814**, train→test **0/2 814** ; lignes ≥ 64 o (strippées) val↔test **0/1 617** et **0/1 641** ; mais train partage **13/1 617** (0,804 %) lignes val et **6/1 641** (0,366 %) lignes test ≥ 64 o (toutes < 96 o, résidu de la déduplication à 96 o ; comptage strippé strict : 11 et 6 lignes ≥ 64 o).
  - Shingles exhaustifs toutes positions : val↔test k=16 **6 052** (4,70 % positions), k=32 **1 078** (0,665 %), k=64 **172** (0,0955 %), k=96 **0**, k=128 **0** ; plus longue sous-chaîne commune val↔test = **94 o** (`Question (registre des manques, M8) : « le défaut de sauvegarde du variant log-normal — le…`, positions 169 523 / 64 291). Train contre val/test : k=32 19 185/19 302 shingles uniques, k=64 4 431/4 574, k=96 **0/0**, k=128 **0/0**.
  - Conclusion : **exactement propre au sens ≥ 96 o** (donc pour les fenêtres d'évaluation 128 o et la dédup 96 o), mais pas « zéro contamination » pour les fragments < 96 o (172 shingles de 64 o val↔test, 13+6 lignes courtes train↔val/test).
- **Métrique hors modèle** (n-gramme d'octets ordre 4 interpolé α=0,5 entraîné sur `train.txt`, bits/octet, plus bas = plus facile) :
  - Fichiers entiers : val **2,284307** (PPL 4,8713), test **2,280139** (4,8572) → test **−0,004168 bit** (−0,18 %) ;
  - 22 chunks appariés : diff moyenne **−0,004072**, médiane −0,001412, **11/22** test<val (p signes = 1,0) → aucun avantage systématique ;
  - Fenêtres d'évaluation L=1024 appariées (mêmes offsets) : val **2,275821**, test **2,324941**, diff moyenne **+0,049120 bit** (test plus difficile en moyenne), médiane **−0,011196**, **67/128** test<val (p = 0,659) ; moyenne tirée par 3 chunks : chunk 13 **+1,279**, chunk 6 **+0,499**, chunk 2 **−0,267** ;
  - Entropies conditionnelles internes ordres 1/2/3/4 : val 4,9516 / 3,5196 / 2,6402 / 1,8566 ; test 4,9425 / 3,5057 / 2,6443 / 1,8646 (signes opposés selon l'ordre) ;
  - Compression : zlib9 val 68 647 o (ratio 0,380898) vs test 69 837 o (0,387501) ; bz2 val 57 138 (0,317039) vs test 57 288 (0,317871) → test légèrement moins compressible (plus difficile).
  - **Lecture honnête sur test ≤ val** : aucune métrique simple ne montre un test uniformément plus facile ; les écarts sont minuscules et changent de signe selon l'extrait/métrique (fichier : test un peu plus facile ; fenêtres éval en moyenne : test plus difficile ; médiane des fenêtres : test un peu plus facile ; zlib/bz2 : test plus difficile). L'écart neural (3,0011 vs 3,0255 = −0,0244 PPL, −0,8 % ; ≈ −0,0117 bit/octet) est du même ordre que l'hétérogénéité de contenu entre chunks adjacents (outlier chunk 13) et n'est **pas** une preuve de facilité intrinsèque ni de fuite ; l'alerte est compatible avec un bruit d'échantillonnage (un seul run, 128 fenêtres) et la structure en paires adjacentes. Impossible de trancher définitivement sans réplication (autre seed/corpus).

## 2. Sous-corpus apparié `data/corpus_propre_large_3mo/`

Pré-enregistrement : `work/n2-large-diagnostic/preregistrement.md` (sha256 `22df0f8ccf0f1d2c053047d095f89d6a38c59fb9cffdc3ff16da1902eda1e58a`), écrit avant génération. Source : `data/corpus_propre_large/train.txt` sha256 `45385a22f6da2000bb85b8233fc5af577594ceaba9c1c4abd348d75178121d51` ; segments de domaines vérifiés par sha256 (`618708de…` dépôt, `303e5f1a…` littérature, `eca7a45a…` wiki).

| domaine | quota | octets retenus | part | passages retenus / uniques disponibles |
|---|---:|---:|---:|---:|
| dépôt | 362 161 | 362 160 | 11,161 % | 3 912 / 35 142 |
| littérature | 1 712 210 | 1 712 209 | 52,770 % | 27 157 / 240 543 |
| wiki | 1 170 487 | 1 170 486 | 36,069 % | 1 392 / 12 436 |
| **total** | **3 244 858** | **3 244 855** | 100 % | **32 461** |

- **Fichiers** : `data/corpus_propre_large_3mo/train.txt` — **3 244 855 o** (−3 o vs cible, granularité de ligne), **32 461 passages**, sha256 `d66aed6cf460cfc0c8adf1e4a9f7299497d115c9b5885da958ee69b3c85337e9` ; `train.canal` — **3 244 855 o**, sha256 `6e7ac741e4979c380d864470ff98ad4b27ce249242e5cf12e76e9b53c8b6ebcb`, classes 0–4 : 1 881 912 / 689 687 / 541 354 / 94 693 / 37 209, sans `--frontieres` (même recette que `data/corpus_propre/train.canal`).
- **Méthode** : passages = lignes non vides, dédupliquées exactement par domaine (première occurrence), classement déterministe par `blake2b(graine|domaine|ligne, 16)`, ajout tant que le quota du domaine est respecté, réécriture dans l'ordre source, domaines concaténés dépôt→littérature→wiki ; lignes vides omises.
- **Contamination** : `tools/verifie_contamination.py` → val **0/2 814**, test **0/2 814**, doublons de lignes **0/1 617** et **0/1 641** ; shingles exhaustifs 128 o toutes positions contre val/test → **0** et **0**.
- **Contrôles** : seconde génération indépendante → sha256 identique (`determinisme_echantillonnage: true`) ; sha256 des sources val/test/train/large recalculés inchangés (`d9ffb0bb…`, `566d467e…`, `8a185602…`, `45385a22…`).
- **Ce que le sous-corpus teste** : à volume et nombre de pas égaux (3,24 Mo, 8 000 pas → ~10,1 époques comme la référence), avec **le mélange de domaines du large** (11,2/52,8/36,1) au lieu du dépôt seul de la référence. Il sépare donc l'effet **mélange/domaines** de l'effet **époques/volume** à budget de pas égal : si val(3mo) reste ≈ 3,0255 (large) et > référence, l'écart est compatible avec le mélange/domaines ; si val(3mo) redescend vers 2,6835, l'écart large était compatible avec le sous-entraînement (1,13 vs 10,1 époques). Il ne teste pas « 29 Mo vus 10 fois » (coûteux) ni un autre seed.

## 3. Commande GPU prête (à lancer après ce diagnostic ; aucun GPU utilisé ici)

```bash
set -u; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
export PYTHONPATH=. CUDA_VISIBLE_DEVICES=0
D=work/n2-large-diagnostic/run-3mo; mkdir -p "$D"
~/gpu-env/bin/python work/n2ac/entrainer_rope.py \
  --corpus data/corpus_propre_large_3mo/train.txt --canal data/corpus_propre_large_3mo/train.canal \
  --seq 512 --window 512 --lot 8 --lr 1e-4 --graine 1 \
  --dim 896 --expert-hidden 896 --init work/nuit-26-11/q28.pt --pas 8000 \
  --sortie "$D/142m_3mo_8k.pt" --drvm "$D/142m_3mo_8k.drvm" > "$D/142m_3mo.log" 2>&1
bash tools/porte-n2.sh "$D/142m_3mo_8k.pt" --mode mesure --json "$D/mesure-3mo.json"
~/gpu-env/bin/python work/n2ac/eval_longueurs.py "$D/142m_3mo_8k.pt" \
  --longueurs 128,256,512,1024 --rope --val data/corpus_propre --sortie "$D/courbe-3mo.json"
```

Critères pré-enregistrés (descriptifs) : comparer val 1024 à référence **2,6835** / test **2,7368** et au large **3,0255** / **3,0011** ; si val(3mo) ≤ large − 0,10 et proche de la référence (|Δ| ≤ 0,15) → effet époques/volume ; si |val(3mo) − 3,0255| ≤ 0,05 et > référence + 0,10 → effet mélange/domaines ; sinon mixte/indéterminé. Noter aussi si l'alerte test ≤ val se reproduit (3e point).

## 4. Ce qui pourrait rendre faux, limites et non-testé

1. **Métrique hors modèle ≠ modèle neural** : n-gramme d'octets ordre 4, contexte court, pas de sémantique ; differences val/test infimes et hétérogènes ; les fenêtres d'évaluation sont appariées aux mêmes offsets (les 22 chunks test/val adjacents), mais 128 fenêtres seulement et un chunk 13 extrême pèse sur la moyenne. Ne prouve pas que le modèle neural n'a pas une légère asymétrie de contenu.
2. **Contrôle exact seulement** : la propreté est établie pour les fenêtres ≥ 96 o (0), pas pour les paraphrases ni les fragments < 96 o (172 shingles 64 o val↔test, LCS 94 o, 13/6 lignes courtes train↔val/test). La contamination « 0/2 814 » de l'outil existant porte sur les fenêtres 128 o échantillonnées au pas 64.
3. **Sous-corpus** : échantillonnage sans remise avec déduplication par domaine et suppression des lignes vides ; les proportions sont en octets, pas en passages (wiki = longues lignes : 12 470 passages pour 10,48 Mo) ; les passages wiki/littérature ne sont pas dédupliqués en shingles comme le train d'origine. Le sous-corpus est un contrôle « même mélange à volume de référence », pas une réplication du large à 10 époques.
4. **Limites non testées** : aucun entraînement (CPU uniquement) ; un seul seed/lr ; pas de mesure sur `corpus_litt_propre/val.txt` ni probes OOD ; PPL ≠ lecture ; le canal est vérifié en longueur/classes mais aucune génération du split source n'a été refaite ; le seuil scientifique < 2,5 reste hors de portée de ce diagnostic.

## 5. Fichiers produits

- `tools/n2_large_diagnostic.py` (outil : `audit`, `sous-corpus`, `tout` ; CPU déterministe)
- `tools/tests/test_n2_large_diagnostic.py` (**9 tests verts**, 0,25 s)
- `reports/rapport-n2-large-diagnostic.md` (cette fiche)
- `reports/n2-large-diagnostic.json` (JSON strict, `allow_nan=False`, re-parsé avec rejet NaN/Infinity, 49 925 o)
- `data/corpus_propre_large_3mo/train.txt`, `data/corpus_propre_large_3mo/train.canal`
- `work/n2-large-diagnostic/preregistrement.md` (pré-enregistrement, sha256 `22df0f8c…`), `work/n2-large-diagnostic/sortie-tout.txt`
- Aucun fichier existant modifié, aucun commit, aucun `git add`.
