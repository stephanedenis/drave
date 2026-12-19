# A6.2 — Politique apprise top-1 réentraînée sur modèle quantifié int4 G=32 : positif conjoint EN+FR (gain faible)
- **Chiffre** : `naif_pol_quant` (politique réentraînée sur le modèle int4 G=32 naïf) PPL test **EN 32,4704** (≤ 32,4768 naïf, gain 0,0064 / 0,0197 % ; f32 32,2952) et **FR 3,9837** (≤ 3,9899 naïf, gain 0,0062 / 0,1554 % ; f32 3,9254) → critère conjoint pré-enregistré satisfait, verdict `POSITIF_POLITIQUE_QUANTIFIEE_EN_ET_FR` (`positif_principal=true`) ; secondaires : `clipping_mse_pol_quant` EN 31,7960 mais FR 4,0253 (échoue FR), `asymetrique_sans_zero_pol_quant` EN 32,6496 (échoue EN) mais FR 3,9676 ; flux **727 920 o/jeton** constant pour tous les int4.
- **Mesure** : commande `~/gpu-env/bin/python tools/a62_politique_quantifiee.py --mesure --json reports/a6.2-politique-quantifiee.json`, **109,091 s** CPU (1 thread), JSON strict 49 648 octets ; références reproduites à 1e-4 (EN f32 32,2952 / naïf 32,4768 / clipping 31,8228 / asym 32,6215 ; FR 3,9254 / 3,9899 / 4,0371 / 3,9698) ; test léger `~/gpu-env/bin/python -m unittest tools.tests.test_a62_politique_quantifiee -v` : **5 tests OK en 14,075 s**.
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M, 6 blocs, 8 experts, top-2), corpus `corpus_en_val.txt` et `corpus_fr_val.txt`, tranches 0..2048 / 10000..10512 / 20000..21024, seq 128, politique top-1 k=1 réentraînée par format sur les états/logits oracle du modèle quantifié (L2 choisi sur dev, 250 époques, lr 0,05, graine 20261218), PPL en boucle fermée `a62.eval_perplexite` ; pré-enregistrement `work/a62-politique-q/preregistrement.md` SHA-256 `24368005…e2d4ef57` avant=après.
- **Contrôle négatif** : poids d'experts aléatoires (seed 424242) → PPL EN **62,6681** (politique f32) et **62,8480** (politique réentraînée sur le modèle corrompu), FR **26,0807** et **26,1415**, toutes > 1,01 × f32 (chute confirmée) ; déterminisme 2 passes vrai pour les 3 formats (écarts quantification, Ws, Bs, PPL = 0,0) ; SHA modèle avant=après=`4577eb03…ffe880` attendu, `a62_flux_int6.py` intact, 13 refus nommés, JSON strict rejette NaN/Inf.
- **Ce qui pourrait le rendre faux** : gain minime (0,006 PPL) et IC95 ΔNLL vs f32 incluent 0 pour `naif_pol_quant` (EN [−0,01676 ; +0,02944], FR [−0,00266 ; +0,03483]) ; 1 024 jetons de test par corpus, un seul petit modèle et une seule graine ; la politique réentraînée peut sur-ajuster train/dev ; le corpus FR est court ; l'écart alpha=1 vs naïf n'est pas bit-à-bit (2,98e-8, ordre flottant) même si la PPL 32,4768/3,9899 est reproduite.
- **Limites** : pas de 30B, pas de QAT, pas de flux matériel (727 920 o/jeton = compte d'octets données + échelles f32), politique linéaire d'état seulement, pas d'IC du delta vs naïf dans le JSON, repli calibration conjointe EN+FR non nécessaire (réentraînement faisable proprement).
- **Prochaine action** : reproduire sur plusieurs graines/corpus et sur modèle plus grand/30B, ajouter l'IC apparié vs naïf et tester QAT ou calibration conjointe EN+FR par groupe.
- **JSON / outil / tests** : `reports/a6.2-politique-quantifiee.json` · `tools/a62_politique_quantifiee.py` · `tools/tests/test_a62_politique_quantifiee.py` · `work/a62-politique-q/` (`preregistrement.md`, `mesure.log`, `resume.txt`, `test.log`) · aucun fichier existant modifié, aucun commit, aucun `git add`.

## 1. Pré-enregistrement et écart déclaré

Critères écrits avant la mesure dans `work/a62-politique-q/preregistrement.md` (SHA-256 dans le JSON,
identique avant/après) : positif si la configuration principale `naif_pol_quant` obtient
PPL test EN ≤ 32,4768 **et** PPL test FR ≤ 3,9899 (seuils naïf publiés, aucun seuil caché) ;
secondaires `clipping_mse_pol_quant` et `asymetrique_sans_zero_pol_quant` jugés sur le même critère ;
sinon négatif nommé/tableau complet. Un benchmark technique de durée (sans valeur de référence) a
été exécuté avant l'écriture du pré-enregistrement ; il est mentionné dans celui-ci.
**Écart avec le pré-enregistrement** : celui-ci attendait alpha=1 bit-à-bit identique au naïf ;
l'écart max des tenseurs est 2,98e-8 (multiplication `alpha/qmax` vs division `max_abs/qmax`),
donc `identique_bit_a_bit_vs_naif=false`, mais la PPL alpha=1 reproduit bien **32,4768** (EN) et
**3,9899** (FR), comme le naïf (`ppl_reproduite=true`).

## 2. Résultats mesurés (PPL test, politique top-1 k=1)

| corpus | modèle | politique | PPL test | ΔPPL vs f32 | flux o/jeton |
|---|---|---|---:|---:|---:|
| EN | f32 | f32 | 32,2952 | — | 4 658 688 |
| EN | naïf | f32 | 32,4768 | +0,56 % | 727 920 |
| EN | naïf | **réentraînée naïf** | **32,4704** | +0,54 % | 727 920 |
| EN | clipping_mse | f32 | 31,8228 | −1,46 % | 727 920 |
| EN | clipping_mse | réentraînée clipping | 31,7960 | −1,55 % | 727 920 |
| EN | asymétrique | f32 | 32,6215 | +1,01 % | 727 920 |
| EN | asymétrique | réentraînée asym | 32,6496 | +1,10 % | 727 920 |
| FR | f32 | f32 | 3,9254 | — | 4 658 688 |
| FR | naïf | f32 | 3,9899 | +1,64 % | 727 920 |
| FR | naïf | **réentraînée naïf** | **3,9837** | +1,49 % | 727 920 |
| FR | clipping_mse | f32 | 4,0371 | +2,85 % | 727 920 |
| FR | clipping_mse | réentraînée clipping | 4,0253 | +2,54 % | 727 920 |
| FR | asymétrique | f32 | 3,9698 | +1,13 % | 727 920 |
| FR | asymétrique | réentraînée asym | 3,9676 | +1,07 % | 727 920 |

- **Tableau du critère conjoint** (`EN ≤ 32,4768 ET FR ≤ 3,9899`) :
  - `naif_pol_quant` : EN 32,4704 (OK), FR 3,9837 (OK) → **positif conjoint** ;
  - `clipping_mse_pol_quant` : EN 31,7960 (OK), FR 4,0253 (manque `fr>3.9899`) → négatif conjoint ;
  - `asymetrique_sans_zero_pol_quant` : EN 32,6496 (manque `en>32.4768`), FR 3,9676 (OK) → négatif conjoint.
- **Lecture** : le réentraînement de la politique sur le modèle quantifié améliore légèrement la PPL
  du naïf sur les deux corpus (EN −0,0064, FR −0,0062) et suffit au critère pré-enregistré, mais le
  gain est très faible et l'IC95 ΔNLL vs f32 inclut 0 sur les deux corpus. Le croisement EN/FR des
  formats reste : clipping gagne EN mais dégrade FR (encore 4,0253), asymétrique gagne FR mais dégrade EN.
- **Politiques réentraînées** : L2 choisi 1e-4 partout ; score dev et fidélité test top-1 —
  EN naïf 0,9941 / 0,9932, clipping 0,9961 / 0,9937, asym 0,9967 / 0,9930 (f32 0,9954 / 0,9930) ;
  FR naïf 0,9932 / 0,9884, clipping 0,9941 / 0,9915, asym 0,9893 / 0,9865 (f32 0,9948 / 0,9904).

## 3. Contrôles

| contrôle | EN | FR | statut |
|---|---:|---:|---|
| f32 / naïf / clipping / asym avec politique f32 (attendu) | 32,2952 / 32,4768 / 31,8228 / 32,6215 | 3,9254 / 3,9899 / 4,0371 / 3,9698 | 8/8 reproduits à 1e-4 |
| alpha=1 PPL (attendu naïf) | 32,4768 | 3,9899 | reproduit (écart tenseurs 2,98e-8) |
| naïf identique bit-à-bit à `a62_flux_int6` | écart 0,0 | écart 0,0 | vrai |
| poids aléatoires, politique f32 / réentraînée | 62,6681 / 62,8480 | 26,0807 / 26,1415 | chute confirmée > 1,01 × f32 |
| déterminisme 2 passes (quant, Ws, Bs, PPL) | écarts 0,0 | écarts 0,0 | vrai (3 formats) |
| fuite splits (octets) | 0 | 0 | vrai |
| flux constant 727 920 o/jeton | 727 920 | 727 920 | vrai |
| SHA modèle avant/après/attendu | `4577eb03…ffe880` | idem | intact |
| pré-enregistrement SHA avant/après | `24368005…e2d4ef57` | idem | intact |

- Refus nommés 13/13 (`METHODE_INVALIDE`, `ALPHAS_INVALIDE` ×4, `BITS_INVALIDE`,
  `GROUPE_INVALIDE`, `VALEUR_NON_FINIE` ×2, `TENSEUR_VIDE`, `NE_INVALIDE`,
  `DIVISIBILITE_EXPERT`, `AXE_EXPERT_INCONNU`), JSON strict NaN/Inf rejetés, sérialisation stricte.
- 30 tenseurs d'experts quantifiés, 291 168 échelles par modèle (une f32 par groupe de 32),
  erreur relative moyenne 0,06937 (naïf), 0,11796 (clipping), 0,06419 (asymétrique).

## 4. Limites et prochaine action

- Limites : petit modèle 11,8 M (pas 30B), 1 024 jetons de test par corpus, corpus FR court,
  PTQ sans réentraînement des poids, une seule graine, politique linéaire d'état, flux = compte
  d'octets non matériel, pas d'IC du delta vs naïf.
- Ce qui pourrait rendre faux : gain de 0,006 PPL très proche du bruit (IC95 vs f32 inclut 0),
  sur-ajustement possible de la politique réentraînée au petit train/dev, autre découpage/corpus
  ou graine pourrait inverser le signe.
- Prochaine action : multi-graines/corpus et modèle plus grand/30B, IC apparié vs naïf, puis QAT
  ou calibration conjointe EN+FR par groupe/tenseur pour supprimer le croisement EN/FR.
