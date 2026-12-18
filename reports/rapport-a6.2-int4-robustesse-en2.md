# A6.2 — robustesse int4 groupé G=32 : NÉGATIF qualité sur `wikitext2_test.txt` et `corpus_en.txt`
- **Chiffre** : `wikitext2_test.txt` `int4_g32` PPL **29,0286** (réf f32 **28,5767**, +1,58 %, **> seuil 28,862467**), flux **727 920 o/jeton** (≤ 931 737,6, ÷12,8 vs top-2) → qualité NON, flux OUI → **PORTE_NON_ATTEINTE_QUALITE** ; repli `corpus_en.txt` PPL **24,3462** (réf **23,9284**, +1,75 %, **> seuil 24,167684**), flux **727 920** → **PORTE_NON_ATTEINTE_QUALITE**. Verdict global **ROBUSTESSE_NEGATIVE (0/2)** : la porte ne tient sur aucun des deux nouveaux corpus anglais.
- **Mesure** : CLI existant `tools/a62_flux_int6.py --mesure --json ... --corpus <corpus>` ; W 15,089 s (17,768 s process), repli E 14,877 s (17,337 s process), CPU ; seuil relatif désormais correct dans le CLI (`seuil_qualite_ppl_mesure` = 28,862467 / 24,167684, booléens cohérents) ; JSON agrégé strict sans NaN/Inf ; test léger `TEST_LEGER_OK`.
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M, 6 blocs, 8 experts, top-2), tranches 0..2048 / 10000..10512 / 20000..21024, seq 128, graine par défaut 20261218, politique apprise top-1, PTQ int4 groupé G=32 (routeur et biais f32), 1 024 jetons de test par corpus.
- **Contrôle négatif** : `int2_g32` PPL **30,0141** (+5,03 % vs réf, > 28,862467) sur W et **26,7908** (+11,96 %, > 24,167684) sur E → **chute confirmée dans les deux cas** ; poids aléatoires PPL 65,4139 (W) / 59,9421 (E) ; déterminisme vrai, original intact (SHA), 13 refus nommés, fuite 0.
- **Ce qui pourrait le rendre faux** : marges de dépassement modestes (PPL +0,58 % au-delà du seuil 1,01× en W, +0,74 % en E) ; IC95 du ΔNLL int4 vs f32 **inclut 0** dans les deux cas (W [−0,00348 ; +0,03589], E [−0,00760 ; +0,03958]) ; test court (1 024 jetons) et un seul modèle ; graine de politique déterministe non variable ; flux = compte d'octets, pas mesure matérielle.
- **Limites** : petit modèle 11,8 M (pas 30B), PTQ naïf sans calibration ni QAT, 1 024 jetons de test, un seul modèle/architecture, un seul corpus historique positif (`corpus_en_val.txt`) contre deux nouveaux corpus anglais en échec, pas de latence ni de mesure matérielle.
- **Prochaine action** : qualifier la qualité int4 (calibration/QAT, marge au seuil 1 %, intervalles et corpus plus variés), puis transposer à l'échelle 30B avant toute conclusion de robustesse.
- **JSON / outil / tests** : `reports/a6.2-int4-robustesse-en2.json` · `tools/a62_int4_robustesse_en2.py` · `work/a6.2-int4-robustesse-en2/` (`mesure_wikitext2.json`, `mesure_corpus_en.json`, logs, `test_leger.py`) · aucun fichier existant modifié, CLI intact, aucun commit.

## 1. Pré-enregistrement (écrit avant exécution ; critères conservés tels quels)

- **Date de pré-enregistrement** : 2026-12-18 (avant le lancement de la mesure).
- **Question** : la porte A6.2 `int4 groupé G=32` (déjà atteinte sur
  `data/corpus_en_val.txt`, graine 20261218 : PPL 32,4768 / flux 727 920 o/jeton,
  ÷12,8 vs top-2 ; échec qualité sur `data/corpus_fr_val.txt` à +1,64 %) tient-elle
  sur un **second corpus anglais** `data/wikitext2_test.txt` ?
- **Préalable corpus vérifié avant ce pré-enregistrement** :
  `data/wikitext2_test.txt` existe (359 041 octets, 358 464 caractères, 1 995 lignes),
  UTF-8 valide, et les tranches 0..2048 / 10 000..10 512 / 20 000..21 024 tiennent
  (max 21 024 ≤ 359 041 octets). Sinon le refus nommé aurait été
  `PREALABLE_CORPUS_SLICES`, `PREALABLE_CORPUS_ABSENT` ou `PREALABLE_CORPUS_NON_UTF8`.
- **Dispositif** : CLI existant `tools/a62_flux_int6.py --mesure`, modèle
  `work/n2h/base-propre.drvm` (11,8 M), tranches 0..2048 / 10000..10512 /
  20000..21024, seq 128, device cpu, graine par défaut 20261218, corpus
  `data/wikitext2_test.txt`. Aucun algorithme nouveau, CLI non modifié.
- **Commande exacte pré-enregistrée** :
  `~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json work/a6.2-int4-robustesse-en2/mesure_wikitext2.json --corpus data/wikitext2_test.txt`
- **Critères de verdict (calculés sur le JSON du même run)** :
  1. **Qualité** : `PPL(int4_g32_appris_top1) <= 1,01 × PPL(controle_f32_appris_top1)`
     (référence f32 du run ; seuil relatif désormais corrigé dans le CLI, recalculé
     aussi par l'orchestrateur pour vérifier la cohérence des booléens CLI).
  2. **Flux** : `octets_experts_par_jeton <= 931 737,6` (= top-2 f32 / 10) **ou**
     `reduction_flux_vs_top2_f32 >= 10`. Le flux est un compte d'octets sur le même modèle.
  3. **Porte** = qualité ET flux. La porte tient si les deux sont vrais.
  4. **Contrôle négatif int2** : `PPL(int2_g32_appris_top1) > 1,01 × PPL(controle_f32_appris_top1)`
     du même run (chute confirmée).
  5. **Second choix** : `data/corpus_en.txt` n'est testé **que** si `wikitext2_test.txt`
     échoue ou est trop court ; sinon un seul corpus suffit.
  6. Toute configuration qui échoue ou refuse est rapportée comme **négatif nommé**
     (`PORTE_NON_ATTEINTE_QUALITE`, `PORTE_NON_ATTEINTE_FLUX`,
     `CONTROLE_INT2_NON_CONCLUANT`, `REFUS_<CODE>`), jamais masquée.
  7. **JSON agrégé** : `reports/a6.2-int4-robustesse-en2.json` (strict, sans NaN/Inf).

### 1 bis. Pré-enregistrement du second choix `data/corpus_en.txt` (après échec wikitext2)

- **Déclencheur** : la mesure `wikitext2_test.txt` a échoué la porte qualité
  (PPL int4 29,0286 > seuil 28,862467, +1,58 %, flux OK 727 920 ≤ 931 737,6) ;
  le second choix prévu est donc exécuté et pré-enregistré avant son lancement.
- **Préalable corpus vérifié** : `data/corpus_en.txt` existe (100 276 153 octets,
  100 008 433 caractères), UTF-8 valide, tranches 0..2048 / 10 000..10 512 /
  20 000..21 024 présentes (max 21 024 ≤ 100 276 153). Sinon refus nommé
  `PREALABLE_CORPUS_ABSENT`, `PREALABLE_CORPUS_SLICES` ou `PREALABLE_CORPUS_NON_UTF8`.
- **Commande exacte pré-enregistrée** :
  `~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json work/a6.2-int4-robustesse-en2/mesure_corpus_en.json --corpus data/corpus_en.txt`
- **Critères** : identiques à ceux du §1 (qualité ≤ 1,01 × réf f32 du run ;
  flux ≤ 931 737,6 ou ÷≥10 vs top-2 ; porte = qualité ET flux ; contrôle négatif
  int2 > 1,01 × réf f32 du run ; négatifs nommés ; JSON strict).

## 2. Résultats mesurés (JSON du même run pour chaque critère)

| Config | corpus | réf f32 PPL | seuil 1,01×réf | int4 PPL | ΔPPL | flux o/jeton | ÷top2 | ÷dense | qualité | flux | porte | int2 PPL | chute int2 |
|---|---|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|:---:|---:|:---:|
| W | `data/wikitext2_test.txt` | 28,5767 | 28,862467 | 29,0286 | +1,58 % | 727 920 | 12,8000 | 51,20 | **non** | oui | **non** | 30,0141 | oui |
| E | `data/corpus_en.txt` | 23,9284 | 24,167684 | 24,3462 | +1,75 % | 727 920 | 12,8000 | 51,20 | **non** | oui | **non** | 26,7908 | oui |

- **W (`wikitext2_test.txt`)** : `int4_g32` qualité **29,0286 > 28,862467**
  (+1,58 %, ΔNLL +0,01569, IC95 [−0,00348 ; +0,03589]) → **PORTE_NON_ATTEINTE_QUALITE** ;
  flux 727 920 ≤ 931 737,6 (÷12,8 vs top-2 9 317 376, ÷51,2 vs dense 37 269 504) → flux oui.
  Préalable corpus : 359 041 o, UTF-8, tranches présentes, fuite 0.
  CLI corrigé cohérent : `seuil_qualite_ppl_mesure` = 28,862467, booléens qualité=false,
  porte=false, int2 chute=true ; `f32_reference_reproduite=false` vient seulement de la
  constante historique attendue (32,2952), pas du seuil relatif.
- **E (`corpus_en.txt`, repli déclenché par l'échec de W)** : `int4_g32` qualité
  **24,3462 > 24,167684** (+1,75 %, ΔNLL +0,01731, IC95 [−0,00760 ; +0,03958])
  → **PORTE_NON_ATTEINTE_QUALITE** ; flux 727 920 (÷12,8 vs top-2) → flux oui.
  Préalable corpus : 100 276 153 o, UTF-8, tranches présentes, fuite 0.
- **Contrôle négatif int2** : 30,0141 > 28,862467 en W (ΔNLL +0,04908, IC95
  [−0,0195 ; +0,12038]) et 26,7908 > 24,167684 en E (ΔNLL +0,11299, IC95
  [+0,03979 ; +0,18362]) → **chute confirmée** dans les deux cas ; poids aléatoires
  65,4139 (W) / 59,9421 (E), chute confirmée aussi ; déterminisme vrai, modèle
  original intact, 13 refus tous nommés, JSON strict valide.
- **Contexte int6 (même run)** : `int6_g64` passe qualité en W (28,7686 ≤ 28,862467)
  et E (23,7105 ≤ 24,167684) mais son flux 946 320 > 931 737,6 (÷9,85) échoue le
  ÷10 vs top-2 ; aucun candidat ne franchit qualité ET flux. Le compromis A6.2
  reste donc non qualifié sur ces deux corpus.
- **Verdict global** : `ROBUSTESSE_NEGATIVE` ; négatifs nommés
  `W:PORTE_NON_ATTEINTE_QUALITE` et `E:PORTE_NON_ATTEINTE_QUALITE`. Les booléens CLI
  sont cohérents avec les critères relatifs (aucune incohérence de seuil).

## 3. Limites (non testé)

- Petit modèle **11,8 M** (pas 30B), PTQ naïf sans calibration ni QAT.
- **1 024 jetons** de test par corpus, tranches très courtes ; IC95 du ΔNLL int4
  inclut 0 dans les deux cas, donc la baisse de qualité n'est pas séparée de zéro
  statistiquement même si le critère ponctuel pré-enregistré échoue.
- Un seul modèle et une seule architecture ; graine de politique déterministe par
  défaut (variabilité de graine non testée ici).
- Un seul corpus historique positif (`data/corpus_en_val.txt`) contre deux nouveaux
  corpus anglais en échec ; pas de latence ni de mesure matérielle, flux = compte d'octets.
- Les corpus sont anglais uniquement ; l'échec français précédent n'est pas retesté.

## 4. Reproductibilité, fichiers, tests

- Commandes exécutées : `~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json
  work/a6.2-int4-robustesse-en2/mesure_wikitext2.json --corpus data/wikitext2_test.txt`
  puis (repli) `... --json work/a6.2-int4-robustesse-en2/mesure_corpus_en.json
  --corpus data/corpus_en.txt`.
- Agrégation : `~/gpu-env/bin/python tools/a62_int4_robustesse_en2.py --reutiliser`
  → `verdict_global=ROBUSTESSE_NEGATIVE`, JSON strict relu avec rejet des constantes
  non finies ; test léger `~/gpu-env/bin/python work/a6.2-int4-robustesse-en2/test_leger.py`
  → `TEST_LEGER_OK` ; compilation Python OK.
- Fichiers créés uniquement dans le périmètre autorisé : rapport, JSON, orchestrateur,
  `work/a6.2-int4-robustesse-en2/`. Aucun fichier existant modifié, CLI intact, aucun
  commit, aucun `git add`.
