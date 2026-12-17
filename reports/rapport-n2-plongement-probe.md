# N2 plongement — probe légère sur les états poolés q28

**Ligne N** · **Verdict** : ⚠️ **signal N2 linéairement accessible mais non compétitif avec la
surface pour texte→RSN ; positif borné pour question→fait en domaine synthétique.** La sonde
(ridge surtout ; MLP non supérieur) augmente nettement le retrieval par rapport au cosinus natif
sur `reel61` (top-1 0,377→0,738, MRR 0,494→0,825) et `naturel300` (0,180→0,590, MRR
0,274→0,659), et fait émerger `gold_question_fait` (top-1 0,143→0,571, MRR 0,231→0,724 ;
holdout 0,167→0,500, MRR 0,316→0,632). Mais elle reste **très loin de TF-IDF** sur texte→RSN
(0,984/1,000 de top-1) et n'améliore pas le meilleur cosinus natif en top-1 sur requête
RSN→fait (0,440 natif vs 0,400 sonde ; MRR 0,607 MLP vs 0,574 natif). Les contrôles (hasard,
20 permutations de test, cibles d'entraînement permutées) restent au bruit. **Négatifs nommés** :
« plongement N2 non compétitif avec le lexical pour texte→RSN » et « sonde requête→fait sans
gain net en top-1 sur le cosinus natif ». `head_rsn` (120 d) est systématiquement sous `thought`
(896 d) avec pooling moyenne.

## Dispositif

- **Modèle** : `drave-n0` q28 (`tools/native_model.py`, `NativeModel`), 141 935 400 paramètres,
  `thought` (B,S,896) et `rsn`/`head_rsn` (B,S,120). Checkpoints inchangés (sha256 identiques au
  rapport N2) : `q28_base` (`work/nuit-26-11/q28.pt`), `q28_gabarits_16k`
  (`work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt`), `q28_nat_mix_16k`
  (`work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt`).
- **États** : pooling `dernier` (dernier octet réel) et `moyenne` (positions réelles) de `thought`
  et de `rsn` (sortie de `head_rsn`) ; 9 103 textes uniques, extraction unique par checkpoint
  (81,6 / 79,1 / 79,1 s, cache `work/n2-plongement-probe/emb_*.npz`).
- **Tâches** : les 4 tâches exactes de `n2_plongement` + extension `holdout_question_fait`
  (18 questions valides → 30 faits extraits par `N1Surface` depuis `holdout.json`).

| tâche | requêtes | docs | sonde | entraînement (paires) | validation |
|---|---:|---:|---|---|---:|
| `gold_requete_rsn_fait` | 25 | 34 faits | requête→fait | 1 500 req. synth. (`corpus_grand/train` décontaminé) | 300 |
| `gold_question_fait` | 21 | 34 faits | question→fait | 1 500 questions gabarits (même corpus décontaminé) | 300 |
| `holdout_question_fait` | 18 | 30 faits | question→fait | idem (holdout interdit) | 300 |
| `reel61_texte_rsn` | 61 | 61 | phrase→compact | 2 000 paires naturelles (`corpus_naturel/train`) | 300 |
| `naturel300_texte_rsn` | 300 | 300 | phrase→compact | idem (`corpus_naturel/train`) | 300 |

- **Décontamination** : aucun texte/compact de test, aucune requête/question, ni fait gold ou
  holdout dans l'entraînement (exclusions train synthétique : 23 lignes, 19 requêtes, 34 questions ;
  val : 4 lignes, 3 requêtes, 14 questions ; 34 faits gold + 30 faits holdout interdits ; 0
  exclusion côté naturel). Splits naturels séparés par source (`train.txt` vs `val.txt`/`test.txt`,
  `test_reel_64` tenu à part).
- **Sondes** : (1) **ridge fermé** source→cible avec intercept, `X W ≈ Y`, `W = V diag(s/(s²+λ)) Uᵀ Y`,
  λ choisi sur validation par MRR (`0.001 … 10000`) ; (2) **MLP 1 couche** ReLU (H=256), MSE, Adam
  lr=1e-3, weight decay 1e-4, arrêt anticipé (patience 8, 60 époques max). Score : cosinus entre
  requête projetée et document cible (score euclidien négatif aussi calculé, proche).
- **Contrôles** : hasard analytique (classement uniforme), TF-IDF mots (baseline de
  `n2_plongement`), 20 permutations des étiquettes de test (graine 0), **cibles d'entraînement
  permutées** (ridge : 5 tirages, MLP : 1 tirage), et cosinus natif recalculé (identique au
  rapport N2 : 24/24 comparaisons, écart max 0,0).

## Résultats

Meilleure configuration par tâche et méthode (max MRR, puis top-1 ; le JSON contient les 3
checkpoints × 4 états × 3 sondes). Cellules : **top-1 / top-5 / MRR** pour TF-IDF, natif, ridge et
MLP ; **top-1 / MRR** pour hasard, permutation de test et cibles permutées.

| tâche | n q/d | hasard (t1/MRR) | TF-IDF (t1/t5/MRR) | natif (t1/t5/MRR) | **ridge** (t1/t5/MRR) | **MLP** (t1/t5/MRR) | permuté test (t1/MRR) | cibles permutées (t1/MRR) |
|---|---:|---|---|---|---|---|---|---|
| `gold_requete_rsn_fait` | 25/34 | 0,033 / 0,129 | 0,080 / 0,600 / 0,346 | **0,440 / 0,680 / 0,574** (gabarits, thought-der) | 0,400 / 0,760 / 0,571 (gabarits, thought-moy, λ=0,1) | 0,400 / **0,880 / 0,607** (nat_mix, thought-moy) | 0,034 / 0,126 | 0,040 / 0,113 |
| `gold_question_fait` | 21/34 | 0,031 / 0,124 | 0,000 / 0,857 / 0,309 | 0,143 / 0,286 / 0,231 (nat_mix, rsn-moy ; thought : 0,095 / 0,206) | **0,571 / 0,952 / 0,724** (nat_mix, thought-der, λ=100) | 0,381 / 0,905 / 0,607 (gabarits, thought-der) | 0,041 / 0,137 | 0,019 / 0,097 |
| `holdout_question_fait` | 18/30 | 0,046 / 0,161 | 0,000 / 0,833 / 0,279 | 0,167 / 0,500 / 0,316 (gabarits, rsn-moy) | **0,500 / 0,778 / 0,632** (base, thought-moy, λ=10) | 0,444 / 0,722 / 0,599 (base, thought-moy) | 0,033 / 0,154 | 0,067 / 0,170 |
| `reel61_texte_rsn` | 61/61 | 0,016 / 0,077 | **0,984 / 1,000 / 0,992** | 0,377 / 0,607 / 0,494 (gabarits, thought-moy) | 0,738 / 0,934 / 0,825 (base, thought-moy, λ=1) | 0,508 / 0,803 / 0,634 (base, thought-moy) | 0,016 / 0,075 | 0,026 / 0,087 |
| `naturel300_texte_rsn` | 300/300 | 0,003 / 0,021 | **1,000 / 1,000 / 1,000** | 0,180 / 0,380 / 0,274 (nat_mix, thought-moy) | 0,590 / 0,730 / 0,659 (base, thought-moy, λ=1) | 0,493 / 0,663 / 0,577 (nat_mix, thought-moy) | 0,004 / 0,021 | 0,006 / 0,022 |

**Lecture.**

- **Texte→RSN** : le ridge rend le signal beaucoup plus accessible (top-1 0,738 sur `reel61`,
  0,590 sur `naturel300`) mais **reste sous TF-IDF** (0,984 / 1,000), avec un écart de 0,25 à 0,41
  en top-1 et 0,17 à 0,34 en MRR. Le MLP fait moins bien que le ridge (0,508 / 0,493). Le
  checkpoint pré-SFT `q28_base` donne les meilleurs résultats de sonde sur ces deux tâches ; le
  SFT n'améliore pas l'accessibilité linéaire.
- **Question→fait** : positif net en domaine synthétique (gold 0,095/0,206 en thought natif →
  0,571/0,724 en ridge ; holdout 0,056/0,280 en thought natif → 0,500/0,632), au-dessus de
  TF-IDF (top-1 0,000 ; MRR 0,309/0,279). Mais les meilleures configurations diffèrent entre gold
  (`nat_mix`, thought-dernier) et holdout (`base`, thought-moyenne), et l'effectif est faible.
- **Requête RSN→fait** : la sonde améliore le pooling moyenne (0,120/0,224 natif → 0,400/0,571
  ridge ; 0,607 MRR MLP) mais ne dépasse pas le cosinus natif `dernier` des gabarits en top-1
  (0,440/0,574), ce qui suggère un appariement de sérialisation que la sonde ne surpasse pas.
- **États** : `thought` pooling moyenne > `thought` pooling dernier pour texte→RSN ; `rsn`
  (`head_rsn`, 120 d) est systématiquement inférieur au `thought` 896 d avec pooling moyenne
  (meilleur ridge `rsn_moyenne` : `reel61` 0,623/0,730 vs 0,738/0,825 ; `naturel300`
  0,370/0,465 vs 0,590/0,659). Le goulot 120 d perd de l'information linéaire.
- **Contrôles** : sur les 540 comparaisons de matrices de scores, l'écart max entre permutation de
  test et hasard est 0,021 en top-1 (0,071 en top-5 sur holdout n=18) ; les cibles
  d'entraînement permutées s'effondrent au hasard (ex. gold question : ridge 0,019/0,097 et MLP
  0,048/0,133 vs 0,571/0,724 et 0,381/0,607 ; texte→RSN : ≤ 0,026/0,087). La vérification du
  cosinus natif contre `reports/n2-plongement.json` est exacte (écart max 0,0).

## Limites et ce qui pourrait rendre faux

- **Petits effectifs** : 25/21/61/300 requêtes (gold/holdout 18–21), pas d'intervalle de confiance ;
  quelques requêtes déplacent le top-1.
- **Sélection post hoc** : le tableau montre le meilleur checkpoint/état/pooling choisi sur le test
  (λ et époque choisis sur validation) ; le classement change entre gold et holdout. Le JSON donne
  toutes les configurations.
- **Proximité de domaine** : l'entraînement gold/holdout vient de `corpus_grand`, qui partage
  gabarits et lexique avec gold/holdout. La décontamination exacte est stricte (faits/textes/
  requêtes/questions exclus, comptes ci-dessus), mais le positif question→fait est **en-domaine**,
  pas une généralisation sémantique zero-shot.
- **Sonde supervisée** : une projection mesure l'accessibilité linéaire, pas la qualité sémantique
  intrinsèque ; le MLP (H=256, MSE) n'est pas réglé finement et ne bat pas le ridge.
- **Requêtes** : l'entraînement synthétique ne couvre pas `profondeur>1` (3 des 25 requêtes gold) ;
  `head_rsn` seul est un mauvais choix ; le pooling dernier est peu exploitable pour texte→RSN.
- **Baselines** : TF-IDF profite du recouvrement lexical phrase↔compact RSN (surface réutilisée) ;
  pas de baseline char n-grammes/ordre pour séparer appariement positionnel et sémantique.
- **Holdout ajouté** hors dispositif N2 initial : 30 faits dérivés par `N1Surface`, 18 questions
  valides (2 sans réponse, doublons conservés), effectif très faible.
- **Exécution** : GPU partagé (`cuda:1`), embeddings en cache, une seule exécution (pas de
  vérification bit-à-bit inter-run) ; mesures d'entrée seulement, sans génération/restitution.

## Recommandation (suite)

1. **Ne pas intégrer** ces sondes au noyau/N3 ; garder le noyau symbolique comme référence exacte
   (100 % gold/holdout/chaînes du rapport N2).
2. Nommer le négatif « plongement N2 non compétitif avec la surface pour texte→RSN » et tester un
   **objectif contrastif dédié** (InfoNCE phrase↔RSN1 et requête↔fait, négatifs durs, split
   propre, éventuellement 16k paires naturelles décontaminées) plutôt que d'empiler des sondes.
3. Confirmer le positif question→fait sur un jeu plus grand et **hors gabarits/lexique
   synthétique**, avec intervalles de confiance et protocole held-out-fact/LOO.
4. Explorer pooling appris/attention et états intermédiaires plutôt que `head_rsn` seul ; garder
   `thought` pooling moyenne comme référence de probe.
5. Ajouter une baseline lexicale ordre-sensible (char n-grammes) et une sonde sur features
   lexicales pour chiffrer la part de surface dans texte→RSN ; sélectionner checkpoint/pooling sur
   validation plutôt que sur test.

## Fichiers, tests et commandes

- Créés : `tools/n2_plongement_probe.py`, `tools/tests/test_n2_plongement_probe.py`,
  `reports/rapport-n2-plongement-probe.md`, `reports/n2-plongement-probe.json`,
  `work/n2-plongement-probe/` (jeux, embeddings en cache, logs).
- Tests CPU : `python3 tools/tests/test_n2_plongement_probe.py` → **5/5** (chemin numpy sans torch),
  `~/gpu-env/bin/python tools/tests/test_n2_plongement_probe.py` → **5/5** (numpy + torch) ;
  `python3 tools/tests/test_n2_plongement.py` → **6/6** inchangé.
- Extraction : `PYTHONPATH=. ~/gpu-env/bin/python tools/n2_plongement_probe.py extraire --device cuda:1`
  (9 103 textes, 3 checkpoints, ~240 s).
- Évaluation : `PYTHONPATH=. ~/gpu-env/bin/python tools/n2_plongement_probe.py eval --json
  reports/n2-plongement-probe.json` (290,6 s, ridge + MLP + contrôles).
- Aucun `git add`/`commit`/`push` ; aucun fichier de pilotage, journal, backlog, README, INDEX ou
  `tools/n2_plongement.py` modifié.
