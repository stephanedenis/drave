# A6.2 — Calibration des échelles int4 groupé G=32 : gain EN, perte FR (croisement de corpus)
- **Chiffre** : `clipping_mse` (grille alpha, MSE par groupe) PPL test **EN 31,8228** (réf f32 **32,2952**, naïf **32,4768** → gain **2,0137 %** vs naïf, **−1,46 %** vs f32, ≥0,1 % pré-enregistré) mais PPL **FR 4,0371** (naïf **3,9899**, f32 **3,9254** → **dégradée +1,183 %** vs naïf, IC95 ΔNLL vs f32 [0,01344 ; 0,04327]) ; flux **727 920 o/jeton** constant.
- **Chiffre (seconde calibration)** : `asymetrique_sans_zero` (min/max, niveaux −8..7, sans zéro-point) PPL **FR 3,9698** (gain **0,5038 %** vs naïf) mais PPL **EN 32,6215** (dégradée **+0,4455 %** vs naïf) → **aucun format ne gagne sur les deux corpus** ; verdict JSON `POSITIF_EN_GAIN_0_1_PCT_NEGATIF_FR` (positif branche gain EN, négatif robustesse FR nommé `NEGATIF_ROBUSTESSE_FR`, `positif_complet_sans_degrader_fr=false`).
- **Mesure** : commande `~/gpu-env/bin/python tools/a62_int4_calibration.py --mesure --json reports/a6.2-int4-calibration.json`, **29,61 s** CPU (1 thread), JSON strict 31 Ko ; références reproduites (EN f32 32,2952 / naïf 32,4768 ; FR f32 3,9254 / naïf 3,9899) ; naïf de l'outil identique bit-à-bit à `a62_flux_int6` (écart 0,0) ; test léger `python -m unittest tools.tests.test_a62_int4_calibration -v` : **6 tests OK en 9,15 s**.
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M, 6 blocs, 8 experts, top-2), corpus EN et FR `*_val.txt`, tranches 0..2048 / 10000..10512 / 20000..21024, seq 128, politique apprise top-1 k=1 (fidélité EN 0,993, FR 0,9904), PTQ sans réentraînement, 30 tenseurs d'experts, une échelle f32 par groupe de 32, aucun zéro-point.
- **Contrôle négatif** : poids d'experts aléatoires → PPL EN **62,6681** (+94,05 % vs f32) et FR **26,0807** (+564,41 %) → chute confirmée ; déterminisme 2 passes vrai (écart quantification 0,0, PPL identique) ; original intact SHA-256 `4577eb03…ffe880` avant/après et attendu, `tools/a62_flux_int6.py` intact ; 13 refus nommés ; fuite splits 0 ; JSON strict rejette NaN/Inf.
- **Ce qui pourrait le rendre faux** : 1 024 jetons de test seulement, un seul petit modèle 11,8 M et une seule graine ; la politique apprise est entraînée sur le f32 et non réentraînée ; la MSE locale des poids n'est pas corrélée à la PPL (clipping MSE améliore EN mais dégrade FR, IC95 EN vs f32 inclut 0) ; l'asymétrique −8..7 est un choix simple non optimisé ; un autre corpus/graine/découpage pourrait inverser le croisement.
- **Limites** : pas de 30B, pas de QAT, pas de mesure matérielle (727 920 o/jeton = compte d'octets données + échelles f32), pas de réentraînement de politique quantifiée, un seul corpus FR court.
- **Prochaine action** : tester une calibration conjointe/multi-corpus (ou une politique réentraînée sur le modèle quantifié) pour tenir EN et FR simultanément, puis vérifier graines et 30B.
- **JSON / outil / tests** : `reports/a6.2-int4-calibration.json` · `tools/a62_int4_calibration.py` · `tools/tests/test_a62_int4_calibration.py` · `work/a62-calibration/` (`preregistrement.md`, `mesure.log`, `resume.txt`, `test.log`) · aucun fichier existant modifié, aucun commit.

## 1. Pré-enregistrement

Critères écrits avant exécution dans `work/a62-calibration/preregistrement.md` (SHA dans le JSON) :
positif si PPL int4_EN ≤ 32,4768 (réduction vs naïf) sans dégrader FR (PPL FR ≤ 3,9899),
ou gain ≥ 0,1 % documenté ; sinon négatif nommé. Flux constant attendu 727 920 o/jeton
(une échelle f32 par groupe, pas de zéro-point). Contrôles : poids aléatoires, déterminisme
2 passes, original intact SHA, JSON strict, test léger. Ce pré-enregistrement n'a pas été modifié.

## 2. Résultats mesurés (PPL test, politique apprise top-1 k=1)

| corpus | format | PPL | ΔPPL vs f32 | gain vs naïf | flux o/jeton | α choisis (groupes) |
|---|---|---:|---:|---:|---:|---|
| EN | f32 (réf) | 32,2952 | — | — | 4 658 688 | — |
| EN | naïf | 32,4768 | +0,56 % | — | 727 920 | — |
| EN | **clipping_mse** | **31,8228** | **−1,46 %** | **+2,0137 %** | 727 920 | 0,80:19 · 0,85:6639 · 0,90:69978 · 0,95:128802 · 1,00:85730 |
| EN | asymetrique_sans_zero | 32,6215 | +1,01 % | −0,4455 % | 727 920 | — |
| FR | f32 (réf) | 3,9254 | — | — | 4 658 688 | — |
| FR | naïf | 3,9899 | +1,64 % | — | 727 920 | — |
| FR | clipping_mse | 4,0371 | +2,85 % | **−1,1830 %** | 727 920 | (mêmes α) |
| FR | asymetrique_sans_zero | **3,9698** | +1,13 % | **+0,5038 %** | 727 920 | — |

- **Lecture** : `clipping_mse` est positif sur la branche EN (31,8228 ≤ 32,4768 et gain 2,0137 % ≥ 0,1 %)
  mais **dégrade la robustesse FR** (4,0371 > 3,9899) ; `asymetrique_sans_zero` fait l'inverse
  (FR 3,9698 < 3,9899, EN 32,6215 > 32,4768). Le verdict global est donc **croisé** :
  `POSITIF_EN_GAIN_0_1_PCT_NEGATIF_FR`, `positif_complet_sans_degrader_fr=false`,
  négatif nommé `NEGATIF_ROBUSTESSE_FR`.
- **Erreur de reconstruction** : `clipping_mse` erreur_rel_moyenne 0,11796 (contre naïf 0,06937)
  car le clipping privilégie la MSE locale au détriment de l'erreur max ; l'asymétrique 0,06419.
- **IC95 ΔNLL** (bootstrap, 1 000, nll vs f32) : EN clipping [−0,03790 ; +0,00805] (inclut 0) ;
  FR clipping [+0,01344 ; +0,04327] (dégradation nette) ; FR asymétrique [−0,00677 ; +0,03216].

## 3. Contrôles

| contrôle | EN | FR | statut |
|---|---:|---:|---|
| poids aléatoires PPL (attendu > 1,01 × f32) | 62,6681 | 26,0807 | chute confirmée |
| déterminisme 2 passes (écart quant / PPL) | 0,0 / 0,0 | 0,0 / 0,0 | vrai |
| références f32 / naïf reproduites | 32,2952 / 32,4768 | 3,9254 / 3,9899 | vrai |
| fuite splits (octets) | 0 | 0 | vrai |
| naïf identique à `a62_flux_int6` | écart 0,0 | écart 0,0 | vrai |
| flux constant (attendu 727 920) | 727 920 | 727 920 | vrai |

- Original intact : SHA-256 modèle avant = après = `4577eb03fd3b8db7…b34ffe880` (attendu),
  `tools/a62_flux_int6.py` avant = après, aucun tenseur non fini.
- Refus nommés 13/13 (`METHODE_INVALIDE`, `ALPHAS_INVALIDE` ×4, `BITS_INVALIDE`,
  `GROUPE_INVALIDE`, `VALEUR_NON_FINIE` ×2, `TENSEUR_VIDE`, `NE_INVALIDE`,
  `DIVISIBILITE_EXPERT`, `AXE_EXPERT_INCONNU`), JSON strict NaN/Inf rejetés, sérialisation stricte.

## 4. Limites et prochaine action

- Limites : petit modèle 11,8 M (pas 30B), 1 024 jetons de test par corpus, corpus FR court,
  PTQ sans réentraînement, une seule graine, flux = compte d'octets non matériel.
- Ce qui pourrait rendre faux : gain EN non significatif au bootstrap vs f32 (IC95 inclut 0),
  calibration MSE non optimisée pour la PPL, possible sur-ajustement au corpus EN d'entraînement
  de la politique, découpage des groupes non testé autrement.
- Prochaine action : calibration conjointe EN+FR ou politique réentraînée sur modèle quantifié,
  puis robustesse multi-graines/corpus et transposition 30B.
