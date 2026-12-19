# A6.2 — Compromis par alpha fixe de clipping int4 groupé G=32 : négatif (trade-off EN/FR)
- **Chiffre** : **aucun α fixe ne tient les deux bornes naïves** ; le meilleur compromis α=0,95 donne PPL test EN **32,0500** (gain **1,3137 %** vs naïf 32,4768, f32 32,2952) mais FR **4,0151** (dégradée **+0,6317 %** vs naïf 3,9899, f32 3,9254).
- **Chiffre (tableau)** : EN décroît linéairement avec α (0,80 : **31,3174** · 0,85 : 31,5781 · 0,90 : 31,8625 · 0,95 : 32,0500 · 1,00 : 32,4768) tandis que FR se dégrade d'autant plus que α baisse (0,80 : **4,2039** · 0,85 : 4,1296 · 0,90 : 4,0341 · 0,95 : 4,0151 · 1,00 : 3,9899) ; flux **727 920 o/jeton** constant pour tous les α.
- **Verdict** : **`NEGATIF_TRADE_OFF_ALPHA`** (`positif=false`, `alphas_positifs=[]`) — aucun candidat α ∈ {0,80, 0,85, 0,90, 0,95} n'a EN ≤ 32,4768 ET FR ≤ 3,9899 ; tous gagnent en EN et perdent en FR, de façon monotone ; aucun seuil caché.
- **Mesure** : commande `~/gpu-env/bin/python tools/a62_int4_alpha.py --mesure --json reports/a6.2-int4-alpha.json`, **37,085 s** CPU (1 thread), JSON strict **44,8 Ko** ; références reproduites (EN f32 32,2952 / naïf 32,4768 ; FR f32 3,9254 / naïf 3,9899) ; test léger `python -m unittest tools.tests.test_a62_int4_alpha -v` : **7 tests OK en 10,286 s**.
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M, 6 blocs, 8 experts, top-2), corpus EN et FR `*_val.txt`, tranches 0..2048 / 10000..10512 / 20000..21024, seq 128, politique apprise top-1 k=1 (fidélité EN 0,993, FR 0,9904), PTQ sans réentraînement, 30 tenseurs d'experts, échelle f32 unique par groupe de 32 = `α × max_abs / 7`, quantification symétrique `round(x/scale)` bornée [−7, +7], sans zéro-point, α global unique par modèle.
- **Contrôle négatif** : poids d'experts aléatoires → PPL EN **62,6681** (+94,05 % vs f32) et FR **26,0807** (+564,41 %) → chute confirmée ; α=1,00 reproduit bit-à-bit `a62_flux_int6` et les PPL naïves **32,4768 / 3,9899** (écart **0,0 ≤ 1e-4**) ; déterminisme 2 passes vrai (écart quantification 0,0, PPL identique) ; flux 727 920 constant ; fuite splits 0 ; original intact SHA-256 `4577eb03…ffe880` ; 15 refus nommés ; JSON strict rejette NaN/Inf.
- **Ce qui pourrait le rendre faux** : 1 024 jetons de test par corpus seulement, un seul petit modèle 11,8 M et une seule graine ; politique apprise entraînée sur f32 et non réentraînée ; α fixe global ne peut pas compenser les disparités locales des groupes ; l'erreur de reconstruction maximale vaut exactement (1−α)·max_abs (saturation des poids) et les faibles α dégradent FR ; un autre corpus/découpage/graine pourrait déplacer le point de croisement.
- **Limites** : pas de 30B, pas de QAT, pas de réentraînement de politique quantifiée, 5 α seulement sans intervalles de confiance bootstrap, flux = compte d'octets (données + échelles f32) et non mesure matérielle, un seul corpus FR court.
- **Prochaine action** : tester une calibration conjointe/multi-corpus (par groupe ou par tenseur) ou une politique réentraînée sur modèle quantifié, puis robustesse multi-graines/corpus et transposition 30B.
- **JSON / outil / tests** : `reports/a6.2-int4-alpha.json` · `tools/a62_int4_alpha.py` · `tools/tests/test_a62_int4_alpha.py` · `work/a62-alpha/` (`preregistrement.md`, `mesure.log`, `resume.txt`, `test.log`) · aucun fichier existant modifié, aucun commit.

## 1. Pré-enregistrement

Critères écrits avant exécution dans `work/a62-alpha/preregistrement.md` (SHA dans le JSON) :
positif si un α candidat ∈ {0,80, 0,85, 0,90, 0,95} satisfait PPL test EN ≤ 32,4768 ET
PPL test FR ≤ 3,9899 (bornes naïves, PPL arrondies à 4 décimales), flux 727 920 o/jeton
et contrôles valides ; α=1,00 est le contrôle naïf, pas un candidat ; sinon négatif nommé
`NEGATIF_TRADE_OFF_ALPHA` avec tableau complet ; aucun autre seuil. Ce pré-enregistrement
n'a pas été modifié (SHA avant = après dans le JSON).

## 2. Résultats mesurés (PPL test, politique apprise top-1 k=1)

| corpus | format | PPL | ΔPPL vs f32 | gain vs naïf | flux o/jeton |
|---|---|---:|---:|---:|---:|
| EN | f32 (réf) | 32,2952 | — | — | 4 658 688 |
| EN | naïf (α=1,00) | 32,4768 | +0,56 % | — | 727 920 |
| EN | α=0,80 | **31,3174** | −3,03 % | **+3,5694 %** | 727 920 |
| EN | α=0,85 | 31,5781 | −2,22 % | +2,7669 % | 727 920 |
| EN | α=0,90 | 31,8625 | −1,34 % | +1,8912 % | 727 920 |
| EN | α=0,95 | 32,0500 | −0,76 % | +1,3137 % | 727 920 |
| EN | α=1,00 (contrôle) | 32,4768 | +0,56 % | 0,0000 % | 727 920 |
| FR | f32 (réf) | 3,9254 | — | — | 4 658 688 |
| FR | naïf (α=1,00) | 3,9899 | +1,64 % | — | 727 920 |
| FR | α=0,80 | 4,2039 | +7,09 % | **−5,3611 %** | 727 920 |
| FR | α=0,85 | 4,1296 | +5,20 % | −3,5013 % | 727 920 |
| FR | α=0,90 | 4,0341 | +2,77 % | −1,1084 % | 727 920 |
| FR | α=0,95 | 4,0151 | +2,29 % | −0,6317 % | 727 920 |
| FR | α=1,00 (contrôle) | 3,9899 | +1,64 % | 0,0000 % | 727 920 |

- **Lecture** : le compromis simple ne fonctionne pas : le clipping global aide EN
  (tous les α < 1 sont ≤ 32,4768, le meilleur α=0,80 atteint 31,3174) mais dégrade FR
  d'autant plus (α=0,80 : 4,2039) ; même le plus conservateur α=0,95 reste au-dessus de
  la borne FR 3,9899 (4,0151). Le verdict est donc **négatif nommé**
  `NEGATIF_TRADE_OFF_ALPHA` ; le tableau complet est publié.
- **Erreur de reconstruction** : `erreur_rel_moyenne` = 0,200 pour α=0,80, 0,150 pour
  α=0,85, 0,100 pour α=0,90, 0,0663 pour α=0,95 et 0,0694 pour le naïf ; l'erreur
  maximale vaut (1−α)·max_abs car le poids maximal est écrêté (saturation).

## 3. Contrôles

| contrôle | EN | FR | statut |
|---|---:|---:|---|
| poids aléatoires PPL (attendu > 1,01 × f32) | 62,6681 | 26,0807 | chute confirmée |
| α=1,00 vs naïf (PPL / écart max quantification) | 32,4768 / 0,0 | 3,9899 / 0,0 | reproduit bit-à-bit |
| déterminisme 2 passes (écart quant / PPL) | 0,0 / 0,0 | 0,0 / 0,0 | vrai |
| références f32 / naïf reproduites | 32,2952 / 32,4768 | 3,9254 / 3,9899 | vrai |
| fuite splits (octets) | 0 | 0 | vrai |
| flux constant (attendu 727 920) | 727 920 | 727 920 | vrai |

- Original intact : SHA-256 modèle avant = après = `4577eb03fd3b8db7…b34ffe880` (attendu) ;
  `tools/a62_flux_int6.py`, `tools/a62_int4_calibration.py` et pré-enregistrement intacts ;
  aucun tenseur non fini.
- Refus nommés 15/15 (`ALPHA_INVALIDE` ×7, `BITS_INVALIDE`, `GROUPE_INVALIDE`,
  `TYPE_INVALIDE`, `TENSEUR_VIDE`, `VALEUR_NON_FINIE`, `NE_INVALIDE`,
  `DIVISIBILITE_EXPERT`, `AXE_EXPERT_INCONNU`), JSON strict NaN/Inf rejetés,
  sérialisation stricte.

## 4. Limites et prochaine action

- Limites : petit modèle 11,8 M (pas 30B), 1 024 jetons de test par corpus, corpus FR court,
  PTQ sans réentraînement, une seule graine, 5 α sans IC bootstrap, flux = compte d'octets
  non matériel.
- Ce qui pourrait rendre faux : la monotonie EN/FR pourrait dépendre du corpus ou de la
  graine ; la politique apprise sur f32 peut favoriser un régime de routage ; un α par
  tenseur ou par groupe (calibration conjointe) pourrait trouver un compromis absent ici.
- Prochaine action : calibration conjointe EN+FR (par groupe/tenseur) ou politique
  réentraînée sur modèle quantifié, puis robustesse multi-graines/corpus et transposition 30B.
