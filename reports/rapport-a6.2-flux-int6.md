# A6.2 — flux d'experts quantifié par groupes (int6/int4) : porte ÷10 vs top-2 **ATTEINTE** par int4 G=32
- **Chiffre** : quantification **int4 par groupes de 32** (échelle f32/groupe) sur les tenseurs d'experts, politique apprise top-1 k=1 : PPL test **32,4768** (référence f32 apprise top-1 **32,2952**, ΔNLL +0,00561 [IC95 −0,01636 ; +0,02806], +0,56 %), **≤ seuil qualité 32,618152** (1,01 × 32,2952), flux **727 920 o/jeton** = **÷12,8000** vs top-2 f32 (**9 317 376**) et **÷51,2000** vs dense f32 (**37 269 504**) → **porte qualité ET flux ≤ 931 737,6 : ATTEINTE**.
- **Chiffre (int6)** : G=16 PPL 32,2614 / flux 1 164 672 (÷8,00, non) ; G=32 PPL 32,1865 / flux 1 019 088 (÷9,14, non) ; G=64 PPL 32,4714 (qualité oui) / flux **946 320** (÷9,8459, **non** : dépasse 931 737,6 de 14 582,4 o, soit 6,50 bits/param effectifs > 6,4).
- **Mesure** : `~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json reports/a6.2-flux-int6.json` → **14,462 s**, JSON strict sans NaN/Inf ; **10 tests verts** : `~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6 -v` (6,239 s).
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M paramètres, 6 blocs, 8 experts, top-2), corpus `data/corpus_en_val.txt`, tranches disjointes 0..2048 / 10000..10512 / 20000..21024, seq 128, politique `etat` apprise top-1, PPL test en boucle fermée sur copie (30 tenseurs d'experts quantifiés ; routeur et `down.bias` restent f32).
- **Contrôle négatif** : int2 groupé G=32 → PPL **35,4535** (+9,78 %, chute confirmée) ; poids d'experts aléatoires → PPL **62,6681** (+94,05 %) ; déterminisme quantification écart 0 ; référence f32 reproduite (32,2952 ; flux 4 658 688 / 9 317 376 / 37 269 504) ; original intact bit-à-bit (SHA identique) ; 13 refus nommés (`BITS_INVALIDE`, `GROUPE_INVALIDE`, `VALEUR_NON_FINIE`, `TENSEUR_VIDE`, `DIVISIBILITE_EXPERT`, `AXE_EXPERT_INCONNU`, `PARAMETRES_INVALIDES`) ; JSON strict rejette NaN/Inf.
- **Ce qui pourrait le rendre faux** : marge qualité de int4_g32 faible (32,4768 vs 32,618152, soit 0,43 % ; IC95 ΔNLL inclut 0) ; un seul corpus, une seule graine, 1 024 jetons de test ; PPL en boucle fermée avec politique entraînée sur le modèle f32 ; PTQ sans calibration ni réentraînement ; le débit est un compte d'octets, pas une mesure matérielle (bande passante, accès aux échelles, activations, lots) ; un autre découpage des groupes ou une autre graine/corpus pourrait changer le verdict.
- **Limites** : petit modèle 11,8 M, un corpus, 1 024 jetons de test, PTQ naïf, pas de run 30B, pas de mesure de latence ; groupes contigus par tenseur et par expert (dernier groupe partiel).
- **Prochaine action** : qualifier `int4_g32` sur d'autres graines/corpus et avec calibration ou réentraînement, mesurer latence et coût réel d'accès aux échelles, puis vérifier la transposition au 30B.
- **JSON / outil / tests** : `reports/a6.2-flux-int6.json` · `tools/a62_flux_int6.py` · `tools/tests/test_a62_flux_int6.py` · `work/a62-flux-int6/` · aucun fichier existant modifié, aucun commit.

## 1. Question et définition de la porte

Suite de `reports/rapport-a6.2-flux-quant.md` : int8 par tenseur donnait ÷8 vs top-2
(1 164 792 o/jeton, PPL 32,0441). La porte **« qualité égale, coût ÷10 » vs le routeur
existant top-2 f32** exige :

- **qualité** : PPL test ≤ **1,01 × 32,2952 = 32,618152** ;
- **flux** : ≤ **9 317 376 / 10 = 931 737,6 o/jeton** (top-2 f32), ce qui à k=1 équivaut
  à **≤ 6,4 bits/paramètre** (hors arrondis), contre **37 269 504 / 10 = 3 726 950,4**
  pour la référence dense f32.

Question mesurée : une quantification **par groupes** (échelle f32 par groupe de G poids)
sur les tenseurs d'experts — **int6** (6 bits/param, G ∈ {16, 32, 64}) et **int4** (G=32) —
atteint-elle la porte, avec la même politique apprise top-1 k=1 et les mêmes splits ?

## 2. Dispositif exact

- Modèle : `work/n2h/base-propre.drvm` (47 278 428 o, DRVM v0, 6 blocs, 8 experts,
  top-2, `d_model` 224, `expert_hidden` 288, 4 têtes, fenêtre 256, `kwta` 0,25,
  SHA-256 `4577eb03fd3b8db7…` avant et après mesure).
- Tenseurs quantifiés : les 5 tenseurs d'experts par bloc (`gate.weight`,
  `gate.bias`, `up.weight`, `up.bias`, `down.weight`), soit 30 tenseurs,
  **194 112 paramètres/expert/bloc**, **1 164 672 paramètres/expert** sur les 6 blocs.
  Le routeur, `down.bias` (partagé) et les autres couches restent en f32.
- Corpus : `data/corpus_en_val.txt`, fenêtres de 128 octets, train 0..2 048, dev
  10 000..10 512, test 20 000..21 024 (fuite = 0, SHA-256 dans le JSON).
- Politique : features `etat` (état d'entrée routeur 224 dims + position normalisée),
  linéaire par bloc entraînée par `a62_routage_appris.entrainer_jeu` (250 époques,
  lr 0,05, L2 choisie sur dev = 1e-4, score dev 0,9954, graine 20261218) ; évaluation
  en boucle fermée par `a62_routage_appris.eval_perplexite` sur le test (1 024 jetons),
  politique apprise top-1 k=1. Fidélité test top-1 : exactitude 0,993.
- Modèle original jamais modifié : chaque schéma travaille sur une copie
  (`a62_flux_quant.copier_modele`), original comparé bit-à-bit à un rechargement disque
  et SHA-256 du fichier avant/après identique.

## 3. Quantification par groupes et formule d'octets

Quantification **symétrique signée** par groupe de G poids contigus dans chaque tranche
d'expert de chaque tenseur (axe donné par `a62_flux_quant._axe_expert`, groupe jamais
partagé entre experts ni entre tenseurs) : niveaux `q ∈ [-(2^(b-1)-1), +(2^(b-1)-1)]`
(int6 : −31..31 ; int4 : −7..7 ; int2 : −1..1), `échelle f32 = max(|groupe|) / qmax`,
déquantifié `q × échelle`. Le dernier groupe peut être partiel (`ceil(n/G)` groupes).
Déquantification en f32, groupes nuls → échelle 0 sans NaN.

Pour un tenseur d'expert de `n` paramètres (`b` bits/param, groupe G) :
`donnees = ceil(n × b / 8)` et `echelles = ceil(n / G) × 4 o` (échelle f32). Par bloc et
par expert, somme des 5 tenseurs ; flux `= k × Σ_blocs (donnees + echelles)` avec k=1.

| schéma | bits | G | données o/expert/bloc | échelles o/expert/bloc | n échelles/expert/bloc | total o/expert/bloc | flux o/jeton | bits effectifs/param |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| int6_g16 | 6 | 16 | 145 584 | 48 528 | 12 132 | 194 112 | 1 164 672 | 8,0000 |
| int6_g32 | 6 | 32 | 145 584 | 24 264 | 6 066 | 169 848 | 1 019 088 | 7,0000 |
| int6_g64 | 6 | 64 | 145 584 | 12 136 | 3 034 | 157 720 | 946 320 | 6,5002 |
| int4_g32 | 4 | 32 | 97 056 | 24 264 | 6 066 | 121 320 | 727 920 | 5,0000 |
| int2_g32 | 2 | 32 | 48 528 | 24 264 | 6 066 | 72 792 | 436 752 | 3,0000 |

Convention principale : groupes par **tenseur** et par **tranche d'expert** (les 30
tenseurs sont quantifiés séparément). Pour G=64, agréger les 5 tenseurs d'un expert en
un seul pool donnerait 3 033 groupes (au lieu de 3 034, car `gate.bias`/`up.bias` =
288 poids → 5 groupes chacune) et un flux de **946 296 o/jeton** : toujours
> 931 737,6 (le verdict ne change pas). À k=1, le seuil ÷10 vs top-2 (931 737,6 o)
exige **6,4 bits/paramètre effectifs** : int6 G=64 coûte **6,5002 bits/param**
(6 bits de données + 0,5002 bit d'échelles), d'où son échec de flux de 14 582,4 o.

## 4. Résultats mesurés (test, 1 024 jetons, seq 128)

| régime | schéma | k | flux o/jeton | ÷ top-2 | ÷ dense | PPL test | ΔPPL vs réf. | qualité (≤ 32,6182) | porte ÷10 top-2 |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| controle_f32_appris_top1 | f32 | 1 | 4 658 688 | 2,0000 | 8,0000 | **32,2952** | 0,00 % | oui (réf.) | non |
| controle_f32_oracle_top2 | f32 | 2 | 9 317 376 | 1,0000 | 4,0000 | **35,9870** | +11,43 % | non | non |
| int6_g16_appris_top1 | int6/G16 | 1 | 1 164 672 | 8,0000 | 32,0000 | 32,2614 | −0,10 % | oui | non |
| int6_g32_appris_top1 | int6/G32 | 1 | 1 019 088 | 9,1429 | 36,5714 | 32,1865 | −0,34 % | oui | non |
| int6_g64_appris_top1 | int6/G64 | 1 | 946 320 | 9,8459 | 39,3836 | **32,4714** | +0,55 % | oui | **non** |
| int4_g32_appris_top1 | int4/G32 | 1 | **727 920** | **12,8000** | **51,2000** | **32,4768** | +0,56 % | **oui** | **OUI** |
| int2_g32_appris_top1 | int2/G32 | 1 | 436 752 | 21,3333 | 85,3333 | 35,4535 | +9,78 % | non | non (contrôle) |
| poids_aleatoires_appris_top1 | f32* | 1 | 4 658 688* | 2,0000 | 8,0000 | 62,6681 | +94,05 % | non | non (contrôle) |

\* contrôle négatif de qualité : le flux affiché est celui du schéma f32 à k=1, pas un format.

Intervalles bootstrap appariés du ΔNLL vs contrôle f32 apprise top-1 (1 000 tirages) :
int6 G=16 −0,00105 [−0,01338 ; +0,00941] ; int6 G=32 −0,00337 [−0,01429 ; +0,00738] ;
int6 G=64 +0,00544 [−0,00521 ; +0,01621] ; int4 G=32 **+0,00561 [−0,01636 ; +0,02806]** ;
int2 G=32 +0,09330 [+0,01508 ; +0,16888] ; poids aléatoires +0,66293 [+0,54842 ; +0,77195].
Les IC des régimes int6/int4 incluent 0 : pas de dégradation détectable sur 1 024 jetons.

## 5. Verdict

- **Porte ÷10 vs top-2 f32 : ATTEINTE** par **int4 par groupes de 32** (k=1, politique
  apprise top-1) : PPL test **32,4768 ≤ 32,618152** (marge 0,43 %) et flux
  **727 920 ≤ 931 737,6 o/jeton** (marge 203 817,6 o, ÷12,8000 vs top-2 ; ÷51,2000 vs
  dense, donc porte ÷10 vs dense également atteinte).
- **int6** : qualité toujours dans la porte (G=16 : 32,2614 ; G=32 : 32,1865 ;
  G=64 : 32,4714) mais **aucun G ∈ {16, 32, 64} n'atteint le flux ≤ 931 737,6** ;
  le meilleur, G=64, reste à **946 320 o/jeton** (÷9,8459, soit 14 582,4 o au-dessus du
  seuil ; 946 296 avec la convention agrégée, toujours au-dessus).
- **Négatif chiffré** : int6 G=64 est le plus proche — qualité oui, flux non (÷9,8459) ;
  int4 G=32 passe les deux portes. Le contrôle int2 G=32 échoue la qualité (35,4535).

## 6. Contrôles négatifs et refus

- **int2 groupé G=32** (contrôle grossier, 3 niveaux −1/0/+1) : PPL **35,4535**
  (+9,78 %, ΔNLL +0,09330 [+0,01508 ; +0,16888]), qualité non (chute confirmée
  > 32,618152) ; flux 436 752 o/jeton (÷21,33) mais qualité effondrée.
- **Poids d'experts aléatoires** (même moyenne/écart-type, graine 424242) : PPL
  **62,6681** (+94,05 %, ΔNLL +0,66293 [+0,54842 ; +0,77195]), chute confirmée.
- **Déterminisme quantification** : quantification répétée sur `blocks.0.ffn.gate.weight`
  pour les 5 régimes (int6 G=16/32/64, int4 G=32, int2 G=32) → écart max **0,0** et
  échelles identiques ; réentraînement du bloc 0 de la politique → écart max **0,0**
  (L2 = 1e-4, score dev 0,9954).
- **Référence f32 reproduite** : PPL f32 apprise top-1 32,2952 attendue = mesurée ;
  oracle top-2 35,9870 ; flux top-1 4 658 688, top-2 9 317 376, dense 37 269 504 ;
  fidélité apprise top-1 test exactitude 0,993.
- **Original intact bit-à-bit** : les 30 copies quantifiées ne modifient jamais le
  modèle ; `torch.equal` contre un rechargement disque vrai pour tous les tenseurs et
  SHA-256 du fichier avant/après identique.
- **Refus nommés** (13/13) : bits 5/0/3 → `BITS_INVALIDE` ; G 0/24/−16/1,5 →
  `GROUPE_INVALIDE` ; tenseur NaN/Inf → `VALEUR_NON_FINIE` ; tenseur vide →
  `TENSEUR_VIDE` ; divisibilité expert → `DIVISIBILITE_EXPERT` ; axe inconnu →
  `AXE_EXPERT_INCONNU` ; paramètres négatifs → `PARAMETRES_INVALIDES` ; `k=0` →
  `K_INVALIDE` (testé).
- **JSON strict** : `NaN` et `Infinity` rejetés à l'écriture, JSON relu sans
  `NaN`/`Infinity` ; écart relatif max de quantification : int6 G=16 1,60 %,
  G=32 1,61 %, G=64 1,61 %, int4 G=32 7,12 %, int2 G=32 49,91 %.

## 7. Ce qui pourrait le rendre faux

- La marge qualité de `int4_g32` est faible : 32,4768 vs seuil 32,618152 (0,43 %) et
  l'IC95 apparié du ΔNLL vs référence inclut 0 ([−0,01636 ; +0,02806]) ; un autre
  corpus, une autre graine ou une autre politique pourrait la faire basculer.
- Une seule graine, un seul corpus (`data/corpus_en_val.txt`), 1 024 jetons de test
  (8 séquences de 128) : pas de validation croisée ni de test multi-corpus.
- PPL en boucle fermée sur copie quantifiée avec politique entraînée sur le modèle f32 ;
  quantification post-entraînement sans calibration ni réentraînement (PTQ naïf).
- Le débit est un compte d'octets (données compactées + échelles f32 par groupe), pas
  une mesure matérielle : pas de latence, de bande passante réelle, de surcoût d'accès
  aux échelles, d'activations ni de lots.
- La convention de groupes est contiguë par tenseur/expert ; un autre découpage ou
  l'agrégation des 5 tenseurs change le coût de 24 o à G=64 (946 320 vs 946 296), sans
  changer le verdict ici, mais pourrait compter près du seuil.
- Les groupes incluent des extrêmes locaux (max du groupe) ; sans calibration, des
  valeurs aberrantes par groupe pourraient dégrader la qualité sur d'autres poids.

## 8. Limites

Petit modèle local 11,8 M paramètres (6 blocs, 8 experts, top-2), pas le 30B ; un seul
corpus ; 1 024 jetons de test ; PTQ sans calibration/réentraînement ; pas de run 30B ;
pas de mesure de latence ; une seule graine ; groupes contigus par tenseur/expert avec
dernier groupe partiel ; int2 seulement comme contrôle négatif ; aucun fichier existant
modifié, aucun commit.

## 9. Prochaine action

Qualifier `int4_g32` sur d'autres graines/corpus et avec calibration ou réentraînement,
mesurer latence et coût réel d'accès aux échelles, puis vérifier la transposition au 30B ;
en parallèle, tester int6 avec G=128 ou un partage d'échelles (6,4 bits/param requis)
si l'on veut rester à 6 bits de données.

## 10. Reproductibilité et fichiers

```
~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json reports/a6.2-flux-int6.json
~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6 -v
```

- Outil : `tools/a62_flux_int6.py` (réutilise `tools.a62_routage_appris as a62` et
  `tools.a62_flux_quant as q` : `ModeleDRVM.charger`, `copier_modele`,
  `decouper_slices`, `collecter`, `entrainer_jeu`, `PolitiqueApprise`,
  `eval_perplexite`, `tenseurs_experts_par_bloc`, `_axe_expert`, `OCTETS_ECHELLE`).
- Tests : `tools/tests/test_a62_flux_int6.py` (10 tests verts, 6,239 s).
- JSON strict : `reports/a6.2-flux-int6.json` (schéma `drave.a6.2-flux-int6`, v1).
- Travail : `work/a62-flux-int6/resume.txt`, `work/a62-flux-int6/sortie_mesure.log`.
