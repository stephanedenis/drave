# A6.2 — robustesse de int4 groupé G=32 : porte tenue sur A (graine 7), négatif nommé sur B (corpus FR)
- **Chiffre** : A (`--seed 7`, anglais) `int4_g32` PPL **32,4768** (réf f32 **32,2952**, +0,56 %, ≤ seuil 32,618152), flux **727 920 o/jeton** (÷12,8 vs top-2 9 317 376, ÷51,2 vs dense) → **porte ATTEINTE** ; B (français, graine 20261218) PPL **3,9899** (réf f32 **3,9254**, +1,64 %, **> seuil 3,964654**), flux **727 920** (÷12,8) → **qualité NON, flux OUI → PORTE_NON_ATTEINTE_QUALITE**. Bilan : **1/2, la porte ne tient pas sur les deux**.
- **Mesure** : CLI existant `tools/a62_flux_int6.py --mesure`, deux runs CPU (~15,5 s chacun ; orchestré : A 15,917 s, B 15,453 s), JSON agrégé strict sans NaN/Inf ; test léger de l'orchestrateur `TEST_LEGER_OK`.
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M, 6 blocs, 8 experts, top-2), tranches 0..2048 / 10000..10512 / 20000..21024, seq 128, politique apprise top-1, PTQ int4 G=32 sur 30 tenseurs d'experts (routeur et `down.bias` f32). Qualité recalculée relativement à la **référence f32 du même run** (≤1,01×) car le CLI utilise `SEUIL_PPL = 32,618152` en dur.
- **Contrôle négatif** : `int2_g32` PPL **35,4535** (+9,78 %) en A et **5,5495** (+41,37 %) en B, toutes deux > seuil du run → **chute confirmée** ; poids aléatoires PPL 62,6681 (A) / 26,0807 (B) ; déterminisme vrai, original intact (SHA), 13 refus nommés, fuite 0. En B, la version d'avant le correctif du 18/12 du CLI déclarait à tort qualité/porte vraies et int2 non concluant (seuil anglais en dur) → **incohérences nommées**.
- **Ce qui pourrait le rendre faux** : marge A faible (0,43 % avant seuil) ; échec B fragile (ΔNLL +0,01631, IC95 [−0,00007 ; +0,03414] inclut 0) ; `--seed` n'a pas modifié la politique (initialisation zéro + Adam pleine passe déterministe : métriques A identiques à la référence, seul le bootstrap change) donc la robustesse à une vraie autre graine **n'est pas testée** ; un seul corpus FR court et très prévisible (PPL réf 3,9254) ; PTQ sans calibration ; flux = compte d'octets, pas mesure matérielle.
- **Limites** : petit modèle 11,8 M (pas 30B), PTQ naïf, 1 024 jetons de test par configuration, un seul autre corpus, « graine » inopérante, pas de latence.
- **Prochaine action** : tester une graine réellement stochastique (init aléatoire) et des corpus plus variés, seuil relatif au run **corrigé le 18/12** dans le CLI `a62_flux_int6.py` (la mesure agrégée ci-dessus reste celle recalculée sur la réf f32 du run), calibration/QAT, puis transposition 30B.
- **JSON / outil / tests** : `reports/a6.2-int4-robustesse.json` · `tools/a62_int4_robustesse.py` · `work/a6.2-int4-robustesse/` (`mesure_A_seed7_en.json`, `mesure_B_seed20261218_fr.json`, `test_leger.py`) · aucun fichier existant modifié, CLI intact, aucun commit.

## 1. Pré-enregistrement (écrit avant exécution ; critères conservés tels quels)

> Ce bloc reprend le pré-enregistrement écrit **avant** l'exécution des deux mesures A et B.
> La fiche verdict ci-dessus a été ajoutée ensuite sans modifier les critères.

- **Question** : la porte A6.2 `int4 groupé G=32` (PPL 32,4768 / flux 727 920 o/jeton,
  ÷12,8 vs top-2 f32, ÷51,2 vs dense) tient-elle sur (A) une autre graine de politique
  (`--seed 7`) avec le corpus anglais, et (B) un autre corpus français
  (`data/corpus_fr_val.txt`, graine par défaut 20261218) ?
- **Dispositif** : CLI existant `tools/a62_flux_int6.py --mesure --json <path>`,
  modèle `work/n2h/base-propre.drvm` (11,8 M), tranches 0..2048 / 10000..10512 /
  20000..21024, seq 128, device cpu. Aucun algorithme nouveau, CLI non modifié.
- **Préalable corpus FR** (vérifié avant ce pré-enregistrement) :
  `data/corpus_fr_val.txt` existe (231 694 octets), les trois tranches tiennent
  (0..2048, 10000..10512, 20000..21024) et sont UTF-8 valides. Sinon le refus nommé
  aurait été `PREALABLE_CORPUS_SLICES`.
- **Commandes exactes pré-enregistrées** :
  - A : `~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json work/a6.2-int4-robustesse/mesure_A_seed7_en.json --seed 7 --corpus data/corpus_en_val.txt`
  - B : `~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json work/a6.2-int4-robustesse/mesure_B_seed20261218_fr.json --corpus data/corpus_fr_val.txt`
- **Critères de verdict (par configuration, calculés sur le JSON du même run)** :
  1. **Qualité** : `PPL(int4_g32_appris_top1) <= 1,01 × PPL(controle_f32_appris_top1)`
     (référence f32 du même run ; le seuil est recalculé par l'orchestrateur car le CLI
     utilise en dur `SEUIL_PPL = 32,618152` dans ses booléens et son verdict).
  2. **Flux** : `octets_experts_par_jeton <= 931 737,6` (= top-2 f32 / 10) **ou**
     `reduction_flux_vs_top2_f32 >= 10`. Le flux est un compte d'octets sur le même modèle.
  3. **Porte** = qualité ET flux. La porte tient sur une configuration si les deux sont vrais.
  4. **Contrôle négatif int2** : `PPL(int2_g32_appris_top1) > 1,01 × PPL(controle_f32_appris_top1)`
     du même run (chute confirmée ; booléen CLI recalculé avec le seuil du run).
  5. Toute configuration qui échoue ou refuse est rapportée comme **négatif nommé**
     (`PORTE_NON_ATTEINTE_QUALITE`, `PORTE_NON_ATTEINTE_FLUX`, `REFUS_<CODE>`,
     `CONTROLE_INT2_NON_CONCLUANT`), jamais masquée.
- **JSON agrégé** : `reports/a6.2-int4-robustesse.json` (strict, sans NaN/Inf).

## 2. Résultats mesurés (JSON du même run pour chaque critère)

| Config | corpus | graine | réf f32 PPL | seuil 1,01×réf | int4 PPL | ΔPPL | flux o/jeton | ÷top2 | ÷dense | qualité | flux | porte | int2 PPL | chute int2 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|:---:|---:|:---:|
| A | `data/corpus_en_val.txt` | 7 | 32,2952 | 32,618152 | 32,4768 | +0,56 % | 727 920 | 12,8000 | 51,20 | oui | oui | **oui** | 35,4535 | oui |
| B | `data/corpus_fr_val.txt` | 20261218 | 3,9254 | 3,964654 | 3,9899 | +1,64 % | 727 920 | 12,8000 | 51,20 | **non** | oui | **non** | 5,5495 | oui |

- **A (autre graine, anglais)** : qualité 32,4768 ≤ 32,618152 ; flux 727 920 ≤ 931 737,6
  (ratio top-2 = 12,8) → **PORTE_ATTEINTE**. ΔNLL +0,00561, IC95 [−0,01787 ; +0,02919].
  Les PPL et flux sont **identiques** à la mesure de référence `reports/a6.2-flux-int6.json`
  (seul l'IC bootstrap change, seed 7) : `--seed` n'agit pas sur les poids de la politique
  (`W=b=0` dans `entrainer_lineaire`, Adam pleine passe, aucun tirage utilisé). A est donc
  une reproduction, **pas un vrai test de variabilité de graine**.
- **B (autre corpus, français)** : qualité **3,9899 > 3,964654** (+1,64 %, ΔNLL +0,01631,
  IC95 [−0,00007 ; +0,03414] inclut 0) → **PORTE_NON_ATTEINTE_QUALITE** ; flux 727 920
  ≤ 931 737,6 (÷12,8) → flux oui. Le préalable corpus est validé (fichier 231 694 o,
  tranches présentes, UTF-8, fuite 0) : la configuration est mesurée, pas refusée.
- **Contrôle négatif int2** : 35,4535 > 32,618152 en A et 5,5495 > 3,964654 en B →
  chute confirmée dans les deux cas (avec le seuil du run). En B, le booléen CLI
  `chute_confirmee` vaut `false` parce qu'il compare à `SEUIL_PPL = 32,618152` en dur :
  **incohérence nommée** `INCOHERENCE_CONTROLE_INT2_CLI`.
- **Incohérences CLI en B** : le CLI déclare `qualite=oui` et `porte=oui` (3,9899 ≤ 32,618152
  en dur) alors que la porte relative au run échoue ; son contrôle `reference_f32` vaut
  `false` car il attend les valeurs anglaises (32,2952 ; 35,987 ; flux). L'orchestrateur
  recalcule tout sur la référence du run et nomme les négatifs :
  `B:PORTE_NON_ATTEINTE_QUALITE`, `B:INCOHERENCE_SEUIL_QUALITE_CLI`,
  `B:INCOHERENCE_PORTE_CLI`, `B:INCOHERENCE_CONTROLE_INT2_CLI`.
- **Autres contrôles** : déterminisme vrai, modèle original intact (SHA identique),
  13 refus nommés (`BITS_INVALIDE`, `GROUPE_INVALIDE`, `VALEUR_NON_FINIE`, `TENSEUR_VIDE`,
  `DIVISIBILITE_EXPERT`, `AXE_EXPERT_INCONNU`, `PARAMETRES_INVALIDES`), JSON strict
  (NaN/Inf rejetés), fuite 0 dans les deux configurations.
- **Verdict global JSON** : `porte_tient_sur_les_deux = false`,
  `configurations_porte_atteinte = ["A"]`, `configurations_refusees = []`.

## 3. Commandes exactes exécutées

```bash
# A — autre graine, corpus anglais (pré-enregistrée)
~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json work/a6.2-int4-robustesse/mesure_A_seed7_en.json --seed 7 --corpus data/corpus_en_val.txt
# → durée 15,599 s ; JSON strict ; verdict CLI ÷10 = True (cohérent avec le run A)

# B — autre corpus français, graine par défaut (pré-enregistrée)
~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json work/a6.2-int4-robustesse/mesure_B_seed20261218_fr.json --corpus data/corpus_fr_val.txt
# → durée 15,484 s ; JSON strict ; verdict CLI = True mais non relatif au run (seuil en dur)

# Agrégation stricte (rejoue les deux commandes via le CLI non modifié)
~/gpu-env/bin/python tools/a62_int4_robustesse.py --json reports/a6.2-int4-robustesse.json --work-dir work/a6.2-int4-robustesse
# → A : PORTE_ATTEINTE ; B : PORTE_NON_ATTEINTE_QUALITE + 3 incohérences CLI nommées
# → GLOBAL : 1/2 ; porte_tient_sur_les_deux = False ; JSON strict écrit

# Test léger de l'orchestrateur (sans relancer le CLI)
~/gpu-env/bin/python work/a6.2-int4-robustesse/test_leger.py
# → TEST_LEGER_OK
```

## 4. Ce qui pourrait le rendre faux

- **Marge qualité en A** : 32,4768 vs 32,618152, soit 0,43 % de marge seulement ; IC95 ΔNLL inclut 0.
- **Échec qualité en B fragile en soi** : +1,64 % au-dessus de 1,01×réf, mais IC95 ΔNLL
  [−0,00007 ; +0,03414] inclut 0 ; un corpus plus long ou un autre découpage pourrait basculer.
- **La graine A n'est pas une vraie perturbation** : le CLI accepte `--seed`, mais
  l'entraînement linéaire part de zéros et est pleinement déterministe ; A reproduit
  exactement les métriques de la référence. La robustesse à une autre politique reste
  **non testée**.
- **Un seul corpus par configuration** : 1 024 jetons de test (8 séquences de 128) ;
  le corpus FR est court (231 694 o) et très prévisible (PPL f32 de référence 3,9254),
  ce qui rend l'écart relatif de int4 G=32 plus sensible.
- **Sensibilité au seuil codé en dur** : si l'on s'en tenait au verdict CLI, B serait
  déclarée « porte atteinte » à tort (seuil 32,618152 au lieu de 3,964654) ; le verdict
  de ce rapport utilise la règle pré-enregistrée (référence f32 du même run).
- **PTQ et débit** : quantification post-entraînement sans calibration ni réentraînement ;
  le flux est un compte d'octets (données + échelles f32 par groupe), pas une mesure
  matérielle (latence, bande passante, accès aux échelles, activations, lots).

## 5. Limites (non testé)

- **Petit modèle 11,8 M** (6 blocs, 8 experts, top-2), **pas le 30B**.
- **PTQ naïf** sans calibration ni réentraînement ; une seule méthode de quantification groupée.
- **Deux configurations seulement** : (A) même corpus anglais avec `--seed 7` (inopérante),
  (B) un autre corpus français avec la graine par défaut ; pas de troisième corpus, pas de
  graine réellement stochastique, pas de mesure de latence.
- **Pas de test lourd** : seul un test léger de l'orchestrateur (`work/a6.2-int4-robustesse/test_leger.py`,
  `TEST_LEGER_OK`) a été ajouté ; `tools/a62_flux_int6.py` n'a pas été modifié.
- Aucun fichier existant touché, aucun `git add`, aucun commit.

## 6. Fichiers produits

- `tools/a62_int4_robustesse.py` — orchestrateur mince (préalable corpus, appels CLI, recalcul relatif au run, JSON strict).
- `reports/rapport-a6.2-int4-robustesse.md` — ce rapport.
- `reports/a6.2-int4-robustesse.json` — JSON agrégé strict (sans NaN/Inf).
- `work/a6.2-int4-robustesse/` — `mesure_A_seed7_en.json`, `mesure_B_seed20261218_fr.json`, `test_leger.py`.
