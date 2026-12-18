# A6.2 — int4 groupé G=32 à la graine réelle (politique à init aléatoire, seeds 0/1/2) : porte **ATTEINTE 3/3**
- **Chiffre** : pour les 3 graines (0, 1, 2), la qualité int4 G=32 reste **≤ 1,01 × la PPL f32 du même seed** et le flux vaut **727 920 o/jeton ≤ 931 737,6** → **verdict pré-enregistré POSITIF_GRAINE_3_SUR_3** ; aucun négatif nommé.
- **Chiffre par seed** : seed 0 PPL f32 **32,2777** / int4 **32,3338** (écart **+0,174 %**, seuil 32,600477) ; seed 1 **32,3484** / **32,3643** (+0,049 %, seuil 32,671884) ; seed 2 **31,8656** / **31,9996** (+0,421 %, seuil 32,184256).
- **Mesure** : `~/gpu-env/bin/python tools/a62_flux_int6_graine.py --mesure --json reports/a6.2-int4-graine-reelle.json` → **29,614 s** (CPU, 1 thread), JSON strict sans NaN/Inf ; tests **5 verts** en **7,251 s** (`~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6_graine -v`).
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M, 6 blocs, 8 experts), corpus `data/corpus_en_val.txt`, splits disjoints 0..2048 / 10000..10512 / 20000..21024 (fuite 0), seq 128, politique linéaire `etat` top-1, **init aléatoire `0.01 * torch.randn(..., generator=g)`**, 250 époques, lr 0,05, L2 choisie sur dev (1e-4 pour les 3 seeds), PPL test en boucle fermée sur copie int4 G=32 (routeur et `down.bias` en f32).
- **Fidélité/stabilité** : fidélité top-1 test **0,9930 / 0,9928 / 0,9774** ; PPL f32 étendue **0,4828** (31,8656–32,3484), PPL int4 étendue **0,3647** (31,9996–32,3643), écart relatif int4/f32 **+0,049 % à +0,421 %**, poids finaux distincts **3/3** (écart max W entre graines 0,058–0,073).
- **Contrôle négatif** : int2 G=32 par graine → PPL **35,3948 / 35,5061 / 35,3325** (chute confirmée 3/3) ; étiquettes permutées (seed 0, L2 1e-4) → fidélité top-1 **0,1896**, PPL f32 **34,4075** (+6,598 % vs réf, seuil 32,600477), échec confirmé.
- **Déterminisme** : seed 0 réentraînée → écart max poids **0,0**, empreinte politique identique, PPL f32 **32,2777** deux fois (écart 0,0), fidélité identique ; original intact (SHA et empreinte modèle avant/après identiques), 8 refus nommés, JSON strict OK.
- **Ce qui pourrait le rendre faux** : 3 graines seulement, init aléatoire faible (0,01) autour de zéro (les politiques restent proches), un seul corpus anglais et 1 024 jetons de test, PTQ sans calibration ni réentraînement, évaluation de la politique apprise sur le modèle f32 puis quantifié, flux = compte d'octets et non mesure matérielle ; aucun contrôle FR/wikitext2 ni 30B.
- **Limites / prochaine action / fichiers** : petit modèle local uniquement, **aucune généralisation au 30B** ; prochaine action = tester d'autres corpus (wikitext2, FR) et la calibration/QAT ; `reports/a6.2-int4-graine-reelle.json` · `tools/a62_flux_int6_graine.py` · `tools/tests/test_a62_flux_int6_graine.py` · `work/a62-graine-reelle/` · aucun fichier existant modifié, aucun commit.

## 1. Question et pré-enregistrement

Suite de `reports/rapport-a6.2-int4-robustesse-en2.md` : la porte int4 G=32 ne tenait que sur le
corpus anglais de référence et la graine par défaut (init zéro). On teste la **vraie variabilité de
graine** en réentraînant la politique linéaire `etat` top-1 avec une initialisation aléatoire de
`W, b` (`0.01 * torch.randn(..., generator=g)` avec `torch.manual_seed(seed)`), pour **3 seeds
(0, 1, 2)**, mêmes hyperparamètres (250 époques, lr 0,05, L2 choisie sur dev, splits 0/2048,
10000/512, 20000/1024, seq 128).

Critère pré-enregistré (écrit avant mesure dans `work/a62-graine-reelle/pre_enregistrement.json`) :
pour **chaque seed**, `PPL_test(int4_g32, politique du seed) ≤ 1,01 × PPL_test(f32, même
politique)` **ET** `flux(int4_g32, k=1) ≤ 931 737,6 o/jeton` ; positif si **3/3**, sinon négatif
nommé (`NEGATIF_..._n_SUR_3`).

## 2. Dispositif exact

- Modèle `work/n2h/base-propre.drvm` (11,8 M paramètres, 6 blocs, 8 experts, top-2 oracle),
  SHA-256 `4577eb03fd3b8db7…` avant/après identique.
- Corpus `data/corpus_en_val.txt`, tranches disjointes train 0..2048, dev 10000..10512, test
  20000..21024, fenêtres de 128 octets, fuite 0.
- Politique : features `etat` (224 dims + position normalisée), régression softmax linéaire par
  bloc entraînée par `entrainer_lineaire_graine` (Adam pleine passe, init aléatoire 0,01, graine
  `seed + 101*bloc + round(log10(l2)*100)`), sélection L2 sur dev parmi `{1e-4, 1e-2}`.
- Quantification : int4 par groupes contigus de 32 poids (échelle f32 par groupe), copie du modèle
  par `a62_flux_int6.quantifier_modele_groupes`, PTQ sans calibration ; routeur et `down.bias`
  restent en f32. PPL test en boucle fermée via `a62_routage_appris.eval_perplexite`.

## 3. Résultats par seed

| Seed | Fidélité top-1 | PPL f32 | PPL int4 G=32 | Écart int4/f32 | Seuil 1,01×f32 | PPL int2 G=32 | Flux o/jeton | Porte |
|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| 0 | 0,9930 | 32,2777 | 32,3338 | +0,174 % | 32,600477 | 35,3948 | 727 920 | OUI |
| 1 | 0,9928 | 32,3484 | 32,3643 | +0,049 % | 32,671884 | 35,5061 | 727 920 | OUI |
| 2 | 0,9774 | 31,8656 | 31,9996 | +0,421 % | 32,184256 | 35,3325 | 727 920 | OUI |

- Score dev des politiques : 0,9954 / 0,9961 / 0,9821 (L2 1e-4 retenue pour les 3 seeds ;
  score dev à L2 1e-2 : 0,8678 / 0,8610 / 0,8714).
- Recouvrement top-2 oracle : 0,4998 / 0,4998 / 0,4992 ; delta NLL moyen int4 − f32 :
  +0,00173 / +0,00049 / +0,00419.
- Flux : 727 920 o/jeton = **÷12,8** vs top-2 f32 (9 317 376) et **÷51,2** vs dense f32
  (37 269 504), indépendant de la graine (top-1 toujours 1 expert par bloc) et conforme à
  l'attendu `727 920`.
- Stabilité inter-seeds : PPL f32 étendue 0,4828, PPL int4 étendue 0,3647, écart relatif
  int4/f32 de 0,000492 à 0,004205, fidélité top-1 de 0,9774 à 0,9930 ; empreintes politiques
  distinctes 3/3 ; écart max des poids entre seeds 0,058 à 0,073 (W) et 0,042 à 0,066 (b).

## 4. Contrôles négatifs et déterminisme

- **Int2 G=32** (3 niveaux −1/0/+1) sur chaque politique : PPL 35,3948 / 35,5061 / 35,3325,
  toutes > seuil 1,01×f32 du même seed → chute confirmée 3/3 (flux int2 436 752 o/jeton).
- **Étiquettes permutées** (seed 0, L2 1e-4, permutation seed 99991) : fidélité top-1 0,1896,
  PPL f32 34,4075 (seuil 32,600477, +6,598 %) et PPL int4 33,7226 → échec qualité confirmé.
- **Déterminisme** : seed 0 réentraînée intégralement → écart max poids 0,0, empreinte identique,
  même L2, PPL f32 32,2777 deux fois, fidélité identique → vrai.
- **Intégrité / refus / JSON** : modèle original intact bit-à-bit (SHA et empreinte identiques),
  8 refus nommés (`SEEDS_VIDES`, `SEEDS_DUPLIQUES`, `SEED_INVALIDE`, `INIT_INVALIDE`,
  `TAILLE_NON_MULTIPLE_SEQ`, `TAILLE_INVALIDE`, `HYPERPARAM_INVALIDE`), JSON strict rejette
  NaN/Inf.

## 5. Limites, ce qui pourrait rendre le résultat faux, prochaine action

- 3 graines seulement et initialisation faible (0,01) : les poids finaux restent proches entre
  seeds ; une initialisation plus large ou un entraînement plus long pourrait révéler plus de
  variabilité.
- Un seul corpus anglais, 1 024 jetons de test, PTQ naïf sans calibration ni réentraînement ;
  aucun résultat FR, wikitext2 ni 30B n'est établi ici.
- Le flux est un compte d'octets (données + échelles f32 par groupe), pas une mesure matérielle.
- Contrôle étiquettes permutées évalué sur la graine 0 et sa L2 uniquement.
- Prochaine action : tester la robustesse de graine sur d'autres corpus (wikitext2, FR) et avec
  calibration/QAT ou réentraînement, mesurer latence/coût réel, puis transposer au 30B.
- Fichiers : `tools/a62_flux_int6_graine.py`, `tools/tests/test_a62_flux_int6_graine.py`,
  `reports/a6.2-int4-graine-reelle.json`, `work/a62-graine-reelle/` ; aucun fichier existant
  modifié, aucun commit.
