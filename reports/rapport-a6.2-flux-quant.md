# A6.2 — flux d'experts quantifié (f16/int8/int2) : ÷8 vs top-2 (non ÷10), ÷32 vs dense (÷10 atteint)
- **Chiffre** : int8 symétrique par tenseur à k=1, PPL test **32,0441** (référence f32 apprise top-1 **32,2952**, ΔNLL −0,00781 [IC95 −0,01947 ; +0,00283]), flux **1 164 792 o/jeton** = **÷7,9992** vs top-2 f32 (**9 317 376**) et **÷31,9967** vs dense f32 (**37 269 504**). **La porte « qualité égale, coût ÷10 » vs le routeur existant top-2 n'est PAS atteinte** ; elle l'est vs dense.
- **Chiffre (f16)** : k=1, PPL test **32,2533** (ΔNLL −0,00130 [−0,00535 ; +0,00209]), flux **2 329 344 o/jeton** = **÷4** vs top-2, **÷16** vs dense.
- **Mesure** : `~/gpu-env/bin/python tools/a62_flux_quant.py --mesure --json reports/a6.2-flux-quant.json` → 15,281 s, JSON strict sans NaN/Inf ; 11 tests verts : `~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_quant -v` (7,019 s).
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M paramètres, 6 blocs, 8 experts, top-2), corpus `data/corpus_en_val.txt`, tranches disjointes 0/2048, 10000/512, 20000/1024, seq 128, politique `etat` apprise top-1, PPL test en boucle fermée sur copie du modèle (30 tenseurs d'experts quantifiés ; routeur et `down.bias` restent f32).
- **Contrôle négatif** : int2 grossier à k=1 → PPL **57,8537** (÷31,99 vs top-2 mais qualité effondrée) ; poids d'experts aléatoires → PPL **62,6681** ; référence f32 exacte reproduite (32,2952 / 35,987 / flux 4 658 688, 9 317 376, 37 269 504) ; déterminisme écart 0 ; original intact bit-à-bit ; refus nommés `SCHEME_INCONNU`, `VALEUR_NON_FINIE`, `DIVISIBILITE_EXPERT`, `REFUS_NAN`, `REFUS_DIMENSION` ; JSON strict rejette NaN/Inf.
- **Ce qui pourrait le rendre faux** : un seul corpus, une seule graine, 1 024 jetons de test ; PPL en boucle fermée avec politique entraînée sur le modèle f32 ; quantification post-entraînement sans calibration ni réentraînement ; le débit est un compte d'octets, pas une mesure matérielle (bande passante, échelles, activations, lots) ; un format ≤6,4 bits/paramètre ou un routage k<1 par bloc pourrait changer le verdict coût.
- **Limites** : petit modèle 11,8 M, un corpus, 1 024 jetons de test, pas de run 30B ; int2 seulement comme contrôle négatif ; échelles comptées 4 o/échelle, partagées par bloc pour int8 par tenseur ; pas de mesure de latence.
- **Prochaine action** : tester int6/int4 groupés avec calibration ou réentraînement, ou réduire k par bloc/partager le payload pour viser ÷10 vs top-2 f32 ; sinon acter que la quantification f16/int8 seule ne l'atteint pas.
- **JSON / outil / tests** : `reports/a6.2-flux-quant.json` · `tools/a62_flux_quant.py` · `tools/tests/test_a62_flux_quant.py` · aucun fichier existant modifié, aucun commit.

## 1. Question et définition de la porte

La référence A6.2 (`reports/rapport-a6.2-routage-appris.md`, JSON `reports/a6.2-routage-appris.json`)
définit la porte **« qualité égale, coût ÷10 » contre le routeur existant top-2 f32** :
flux de référence **9 317 376 o/jeton** (top-2, 6 blocs × 2 experts × 776 448 o), donc cible
≤ **931 737,6 o/jeton**. On rapporte aussi la référence **dense f32** (8 experts/bloc,
**37 269 504 o/jeton**, cible ≤ 3 726 950,4 o/jeton) et la référence top-1 f32 (4 658 688 o/jeton).

Critère de qualité retenu dans le JSON : PPL test du régime ≤ **1,01 ×** PPL du contrôle f32
apprise top-1 (**32,2952**), avec ΔNLL apparié et IC bootstrap 95 % (1 000 tirages). La
qualité des régimes top-1 quantifiés est aussi meilleure que l'oracle top-2 f32 (35,987).

## 2. Dispositif exact

- Modèle : `work/n2h/base-propre.drvm` (47 278 428 o, DRVM v0 `drave-n0`, 6 blocs, 8 experts,
  top-2, `d_model` 224, `expert_hidden` 288, 4 têtes, fenêtre 256, `kwta` 0,25, sortie bytes).
- Tenseurs quantifiés : les 5 tenseurs d'experts par bloc (`gate.weight`, `gate.bias`,
  `up.weight`, `up.bias`, `down.weight`), soit 30 tenseurs, 1 552 896 paramètres/bloc,
  **194 112 paramètres/expert/bloc**, **1 164 672 paramètres/expert au total**. Le routeur,
  `down.bias` (partagé) et les autres couches restent en f32.
- Corpus : `data/corpus_en_val.txt`, fenêtres de 128 octets, tranches disjointes
  train 0..2 048, dev 10 000..10 512, test 20 000..21 024 (fuite = 0, SHA-256 dans le JSON).
- Politique : features `etat` (état d'entrée routeur 224 dims + position normalisée), linéaire
  par bloc entraînée par `a62_routage_appris.entrainer_jeu` (250 époques, lr 0,05, L2 choisie
  sur dev = 1e-4, score dev 0,9954, graine 20261218). Évaluation en boucle fermée :
  `a62_routage_appris.eval_perplexite` sur le test, politique apprise k=1 (ou k=2).
- Modèle original jamais modifié : chaque schéma travaille sur une copie (`copier_modele`),
  vérification bit-à-bit contre un rechargement disque (`modele_original_intact = true`).

## 3. Formule d'octets quantifiés

Pour un schéma de `b` bits/paramètre et un routage de `k` experts par jeton et par bloc :

```
flux(k, schéma) = k × Σ_blocs( Σ_tenseurs_experts ⌈n_params_expert × b / 8⌉ )
                + échelles lues au jeton
```

- `f16` : 2 o/paramètre, **aucune échelle** → k=1 : 2 329 344 o/jeton.
- `int8` symétrique : 1 o/paramètre + échelle f32 de 4 o. Par tenseur (une échelle partagée
  par bloc et par tenseur, 5×4 = 20 o/bloc = **120 o/jeton** à k=1) → k=1 : 1 164 672 + 120 =
  **1 164 792 o/jeton**. Par expert (une échelle par tranche d'expert, lue pour chaque expert
  routé) → même coût à k=1, 240 o/jeton d'échelles à k=2.
- `int2` (contrôle négatif, 3 niveaux symétriques −1/0/+1 emballés 2 bits) : 0,25 o/paramètre
  + 120 o/jeton d'échelles → **291 288 o/jeton** à k=1, mais qualité effondrée.
- À k=1, diviser le flux top-2 f32 par 10 exige ≤ **6,4 bits/paramètre** hors échelles
  (`bits_max_pour_div10_vs_top2_a_k1 = 6.4`). Avec 8 bits/paramètre, le rapport maximal
  théorique vs top-2 est donc **÷8** ; int8 réel donne ÷7,9992 (échelles incluses).

## 4. Résultats mesurés (test, 1 024 jetons, seq 128)

| régime | schéma | k | flux o/jeton | ÷ top-2 | ÷ dense | PPL test | ΔPPL vs réf. | qual. | ÷10 top-2 | ÷10 dense |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|
| controle_f32_appris_top1 | f32 | 1 | 4 658 688 | 2,00 | 8,00 | **32,2952** | 0,00 % | oui | non | non |
| controle_f32_oracle_top1 | f32 | 1 | 4 658 688 | 2,00 | 8,00 | 32,3924 | +0,30 % | oui | non | non |
| controle_f32_oracle_top2 | f32 | 2 | 9 317 376 | 1,00 | 4,00 | **35,9870** | +11,43 % | non | non | non |
| f16_appris_top1 | f16 | 1 | 2 329 344 | 4,00 | 16,00 | 32,2533 | −0,13 % | oui | non | **OUI** |
| int8_par_tenseur_appris_top1 | int8/tenseur | 1 | 1 164 792 | 7,9992 | 31,9967 | **32,0441** | −0,78 % | oui | non | **OUI** |
| int8_par_expert_appris_top1 | int8/expert | 1 | 1 164 792 | 7,9992 | 31,9967 | 32,3426 | +0,15 % | oui | non | **OUI** |
| f16_appris_top2 | f16 | 2 | 4 658 688 | 2,00 | 8,00 | 35,4207 | +9,68 % | non | non | non |
| int8_par_tenseur_appris_top2 | int8/tenseur | 2 | 2 329 464 | 3,9998 | 15,9992 | 35,6593 | +10,42 % | non | non | non |
| int2_par_tenseur_appris_top1 | int2 | 1 | 291 288 | 31,9868 | 127,9473 | 57,8537 | +79,14 % | non | non | non |
| poids_aleatoires_appris_top1 | poids aléatoires | 1 | 4 658 688* | 2,00 | 8,00 | 62,6681 | +94,05 % | non | non | non |

\* contrôle négatif de qualité : le flux affiché est celui du schéma f32 pour k=1, pas un format.

Intervalles bootstrap appariés du ΔNLL vs contrôle f32 apprise top-1 :
- f16 top-1 : −0,00130 [−0,00535 ; +0,00209] ; int8/tenseur top-1 : −0,00781
  [−0,01947 ; +0,00283] ; int8/expert top-1 : +0,00146 [−0,01060 ; +0,01170] — les trois
  intervalles contiennent 0 : la qualité est statistiquement égale (voire très légèrement
  meilleure pour int8 par tenseur).
- int2 top-1 : +0,58300 [0,47146 ; 0,68756] ; poids aléatoires : +0,66293 [0,54842 ; 0,77195]
  — chute nette confirmée.
- Fidélité teacher-forced du routage apprise top-1 sur test : exactitude top-1 0,9930,
  recouvrement top-2 0,4998 (identique à A6.2).

## 5. Verdict

- **÷10 vs routeur existant top-2 f32 (9 317 376 o/jeton) : NON ATTEINT** par f16 (÷4) ou
  int8 (÷7,9992, soit 8 bits/paramètre). Pour l'atteindre à k=1 il faut ≤ 6,4 bits/paramètre
  hors échelles, ce qui sort du périmètre f16/int8 testé ; int2 l'atteint en coût (÷31,99)
  mais perd la qualité (PPL 57,85).
- **÷10 vs dense f32 (37 269 504 o/jeton) : ATTEINT** par f16 top-1 (÷16) et int8 top-1
  (÷32), avec qualité égale (PPL 32,25 / 32,04 contre 32,30).
- Meilleur régime à qualité égale : **int8 par tenseur, k=1** — PPL 32,0441, flux
  1 164 792 o/jeton (÷7,9992 vs top-2, ÷31,9967 vs dense). À k=2, f16 et int8 dégradent la
  PPL (35,42 / 35,66) sans passer la porte ÷10.

## 6. Contrôles, refus, déterminisme

- Référence f32 exacte : PPL 32,2952 (attendu 32,2952), oracle top-2 35,9870 (attendu
  35,9870), flux 4 658 688 / 9 317 376 / 37 269 504 — `f32_reference_reproduite = true`.
- Split : chevauchement 0 o, SHA-256 des trois tranches distincts.
- Déterminisme : réentraînement du bloc 0 écart max 0,0 ; quantification répétée écart max 0,0.
- Modèle original intact : comparaison bit-à-bit avec `base-propre.drvm` rechargé = true.
- Refus nommés : `SCHEME_INCONNU`, `VALEUR_NON_FINIE` (NaN et Inf), `DIVISIBILITE_EXPERT`,
  `REFUS_NAN`, `REFUS_DIMENSION` ; JSON strict rejette NaN et Inf (`allow_nan=False`).
- Stats quantification : erreur relative max f16 4,59e-4 ; int8/tenseur 3,94e-3 ;
  int8/expert 3,94e-3 ; int2 0,50 (grossier).

## 7. Limites et honnêteté

- Petit modèle local **11,8 M** paramètres, **un seul corpus**, **1 024 jetons de test**,
  une seule graine ; **aucun run 30B** (les chiffres 30B restent dérivés des fiches A6.2).
- Quantification post-entraînement naïve, sans calibration des échelles ni réentraînement ;
  la politique apprise est entraînée sur le modèle f32 puis évaluée en boucle fermée sur
  le modèle quantifié.
- Le « flux » est un compte d'octets par jeton (données + échelles), pas une mesure de bande
  passante ou de latence réelle ; les activations, le routeur et `down.bias` sont hors flux.
- Le gain théorique maximal vs top-2 f32 à k=1 avec b bits/paramètre est 64/b (soit 8
  pour b=8, 4 pour b=16) ; les échelles réduisent marginalement ce gain.
- Ce qui pourrait rendre le résultat faux : autre corpus/langue, autre graine, échantillon
  de test plus grand, format avec calibration/réentraînement, routage k<1 par bloc ou
  partage de payload, ou contrainte matérielle réelle. Le verdict négatif ÷10 vs top-2 ne
  vaut que pour f16/int8 testés ici à k=1.

## 8. Commandes de reproduction

```bash
~/gpu-env/bin/python tools/a62_flux_quant.py --mesure --json reports/a6.2-flux-quant.json
~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_quant -v
```

Résultat : mesure 15,281 s, JSON strict `reports/a6.2-flux-quant.json` (schema
`drave.a6.2-flux-quant`) ; tests 11/11 verts en 7,019 s. Aucun fichier existant modifié,
aucun commit.
