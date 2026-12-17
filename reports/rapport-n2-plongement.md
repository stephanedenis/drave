# N2 plongement neuronal — première mesure bornée (retrieval RSN ↔ espace q28)

**Ligne N** · **Verdict** : ⚠️ signal neuronal **faible mais réel, non exploitable en l'état**. Le
plongement cosinus brut des états cachés q28 (sortie `thought`, pooling dernier jeton ou moyenne)
dépasse le hasard et le contrôle permuté sur les 4 tâches, et le SFT améliore le retrieval
texte→RSN (moyenne : `reel61` top-1 0,164→0,377, MRR 0,283→0,494 ; `naturel300` top-1
0,080→0,180, MRR 0,130→0,274). Mais il reste **très loin de la baseline TF-IDF** sur texte→RSN
(`reel61` 0,984/0,992 ; `naturel300` 1,000/1,000) et **proche du hasard** sur question
naturelle→fait (top-1 max 0,095 vs hasard 0,031 ; MRR 0,206 vs 0,124 ; TF-IDF MRR 0,309). Seule
exception favorable : requête RSN→fait avec pooling **dernier jeton** et SFT gabarits (top-1
0,440, MRR 0,574 contre TF-IDF 0,080/0,346 et hasard 0,033/0,129), qui peut refléter un
appariement lexical/positionnel de la sérialisation plutôt qu'une sémantique N2. Le noyau
symbolique reste exact à 100 % (gold 29/29, holdout 20/20, chaînes 3/3). **Conclusion : piste N2
neuronale non réfutée mais non validée ; ne pas l'intégrer au noyau.**

## Dispositif

- **Modèle** : `drave-n0` q28 (`tools/native_model.py`, `NativeModel`), 141 935 400 paramètres,
  octets (vocab 256), `d_model=896`, 6 blocs, 4 têtes, FFN creux routé, **fenêtre locale 256**,
  `max_pos=2048`, 2 pas de pensée contractante, `rsn_dim=120`. `forward()` renvoie `logits`
  (B,S,256), `early` (3 têtes), `local` (6 têtes), **`thought` (B,S,896)** et `rsn` (B,S,120) ;
  les états poolés sont ceux de `thought`. Les textes évalués font **≤ 183 octets** (aucune
  troncature de fenêtre).
- **Checkpoints** (`tools/generer_natif.py:charger`, inférence seule, sans gradient, lot 16,
  `cuda:1`, 802 textes uniques, ~8 s de passe avant par checkpoint) :
  - `q28_base` : `work/nuit-26-11/q28.pt` (sans SFT, sha256 `eb9606b1e51b…`) ;
  - `q28_gabarits_16k` : `work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt` (SFT surface→RSN1
    synthétique, sha256 `05674880f16c…`) ;
  - `q28_nat_mix_16k` : `work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt` (continuation
    depuis `q28_gabarits_16k` sur mélange naturel, sha256 `6db2a2a5a574…`).
- **Tâches de retrieval** (déterministes, `tools/n2_plongement.py:charger_taches`) :

| tâche | requêtes | documents | cibles |
|---|---:|---:|---|
| `gold_requete_rsn_fait` | 25 requêtes RSN non nulles (sérialisées `RSNQ\|demande\|filtres`) | 34 faits RSN uniques (`RSN1\|role=forme>cible`, 36 prédications dédupliquées) | 1 à 3 faits par requête (2 requêtes multi-cibles) |
| `gold_question_fait` | 21 questions naturelles du gold | mêmes 34 faits | 1 à 2 faits (1 question multi-cible) |
| `reel61_texte_rsn` | 61 phrases réelles (`work/n1-neural/test_reel_64.jsonl`) | leurs 61 compacts RSN1 | identité (1 cible) |
| `naturel300_texte_rsn` | 300 phrases littéraires tenues (`work/n1-neural/corpus_naturel/test.jsonl`) | leurs 300 compacts RSN1 | identité (1 cible) |

  Les requêtes/questions gold sans réponse (4 requêtes, 3 questions) sont exclues du retrieval.
- **Plongements** : pooling **`dernier`** (état du dernier octet réel) ou **`moyenne`** (moyenne
  des états réels, padding ignoré), normalisation L2, similarité cosinus. Aucun entraînement.
- **Baseline obligatoire** : TF-IDF mots (IDF sur les documents, tf brut, cosinus, réimplémenté
  sans sklearn). **Contrôles** : hasard analytique (classement uniforme) et **paires permutées**
  (20 permutations aléatoires des étiquettes de documents, graine 0) ; contraste avec le noyau
  symbolique (`tools/modele_natif_3niveaux.py`, gold + holdout).

## Résultats

Top-1 / top-5 / MRR ; `hasard` et `permuté` sont donnés en top-1 / MRR. `n` = nombre de requêtes.

| tâche | modèle | pooling | n | top-1 | top-5 | MRR | hasard top-1 / MRR | permuté top-1 / MRR |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `gold_requete_rsn_fait` | **TF-IDF mots** | lexical | 25 | 0.080 | 0.600 | 0.346 | 0.033 / 0.129 | 0.040 / 0.136 |
| `gold_requete_rsn_fait` | q28 base | dernier | 25 | 0.280 | 0.800 | 0.506 | 0.033 / 0.129 | 0.042 / 0.132 |
| `gold_requete_rsn_fait` | q28 base | moyenne | 25 | 0.080 | 0.320 | 0.214 | 0.033 / 0.129 | 0.038 / 0.134 |
| `gold_requete_rsn_fait` | q28 gabarits 16k | dernier | 25 | **0.440** | 0.680 | **0.574** | 0.033 / 0.129 | 0.028 / 0.128 |
| `gold_requete_rsn_fait` | q28 gabarits 16k | moyenne | 25 | 0.120 | 0.200 | 0.224 | 0.033 / 0.129 | 0.028 / 0.132 |
| `gold_requete_rsn_fait` | q28 nat mix 16k | dernier | 25 | 0.320 | 0.600 | 0.468 | 0.033 / 0.129 | 0.046 / 0.141 |
| `gold_requete_rsn_fait` | q28 nat mix 16k | moyenne | 25 | 0.120 | 0.360 | 0.235 | 0.033 / 0.129 | 0.028 / 0.127 |
| `gold_question_fait` | **TF-IDF mots** | lexical | 21 | 0.000 | 0.857 | 0.309 | 0.031 / 0.124 | 0.038 / 0.133 |
| `gold_question_fait` | q28 base | dernier | 21 | 0.048 | 0.143 | 0.134 | 0.031 / 0.124 | 0.029 / 0.121 |
| `gold_question_fait` | q28 base | moyenne | 21 | 0.095 | 0.286 | 0.206 | 0.031 / 0.124 | 0.036 / 0.131 |
| `gold_question_fait` | q28 gabarits 16k | dernier | 21 | 0.000 | 0.238 | 0.132 | 0.031 / 0.124 | 0.033 / 0.127 |
| `gold_question_fait` | q28 gabarits 16k | moyenne | 21 | 0.095 | 0.191 | 0.182 | 0.031 / 0.124 | 0.038 / 0.133 |
| `gold_question_fait` | q28 nat mix 16k | dernier | 21 | 0.048 | 0.143 | 0.127 | 0.031 / 0.124 | 0.019 / 0.110 |
| `gold_question_fait` | q28 nat mix 16k | moyenne | 21 | 0.095 | 0.238 | 0.204 | 0.031 / 0.124 | 0.050 / 0.142 |
| `reel61_texte_rsn` | **TF-IDF mots** | lexical | 61 | 0.984 | 1.000 | 0.992 | 0.016 / 0.077 | 0.016 / 0.073 |
| `reel61_texte_rsn` | q28 base | dernier | 61 | 0.033 | 0.131 | 0.109 | 0.016 / 0.077 | 0.016 / 0.077 |
| `reel61_texte_rsn` | q28 base | moyenne | 61 | 0.164 | 0.410 | 0.283 | 0.016 / 0.077 | 0.009 / 0.074 |
| `reel61_texte_rsn` | q28 gabarits 16k | dernier | 61 | 0.049 | 0.164 | 0.122 | 0.016 / 0.077 | 0.016 / 0.074 |
| `reel61_texte_rsn` | q28 gabarits 16k | moyenne | 61 | **0.377** | 0.607 | **0.494** | 0.016 / 0.077 | 0.020 / 0.079 |
| `reel61_texte_rsn` | q28 nat mix 16k | dernier | 61 | 0.016 | 0.131 | 0.093 | 0.016 / 0.077 | 0.020 / 0.081 |
| `reel61_texte_rsn` | q28 nat mix 16k | moyenne | 61 | 0.311 | 0.541 | 0.425 | 0.016 / 0.077 | 0.012 / 0.074 |
| `naturel300_texte_rsn` | **TF-IDF mots** | lexical | 300 | 1.000 | 1.000 | 1.000 | 0.003 / 0.021 | 0.003 / 0.021 |
| `naturel300_texte_rsn` | q28 base | dernier | 300 | 0.010 | 0.027 | 0.031 | 0.003 / 0.021 | 0.003 / 0.021 |
| `naturel300_texte_rsn` | q28 base | moyenne | 300 | 0.080 | 0.160 | 0.130 | 0.003 / 0.021 | 0.004 / 0.021 |
| `naturel300_texte_rsn` | q28 gabarits 16k | dernier | 300 | 0.003 | 0.030 | 0.026 | 0.003 / 0.021 | 0.002 / 0.020 |
| `naturel300_texte_rsn` | q28 gabarits 16k | moyenne | 300 | 0.160 | 0.290 | 0.232 | 0.003 / 0.021 | 0.004 / 0.022 |
| `naturel300_texte_rsn` | q28 nat mix 16k | dernier | 300 | 0.010 | 0.033 | 0.030 | 0.003 / 0.021 | 0.004 / 0.022 |
| `naturel300_texte_rsn` | q28 nat mix 16k | moyenne | 300 | **0.180** | 0.380 | **0.274** | 0.003 / 0.021 | 0.002 / 0.020 |

**Lecture chiffrée.**

- **Effet du SFT** : sur `reel61` (moyenne), top-1 0,164 (base) → **0,377** (gabarits) → 0,311
  (nat mix), MRR 0,283 → **0,494** → 0,425 ; sur `naturel300` (moyenne), top-1 0,080 → 0,160 →
  **0,180**, MRR 0,130 → 0,232 → **0,274**. Sur `gold_requete` (dernier), top-1 0,280 → **0,440** →
  0,320. Sur `gold_question`, aucun gain (top-1 0,095 partout, MRR 0,182–0,206). La moyenne est
  nettement meilleure que le dernier jeton pour texte→RSN ; l'inverse pour requête RSN→fait.
- **Contraste baseline** : TF-IDF mots écrase le neuronal sur texte→RSN (0,984–1,000 de top-1
  contre 0,180–0,377), ce qui est attendu puisque le compact RSN1 réutilise les mots de surface
  — mais le neuronal ne s'en approche pas. Sur `gold_question_fait`, TF-IDF a un top-1 nul (0/21)
  mais un top-5 0,857 et un MRR 0,309 supérieurs au meilleur neuronal (MRR 0,206). Seul
  `gold_requete_rsn_fait` voit le neuronal dépasser TF-IDF (top-1 0,440 vs 0,080 ; MRR 0,574 vs
  0,346), sans que cela suffise à conclure au sens.
- **Contraste noyau symbolique** : `ModeleNatif3Niveaux` répond exactement **29/29** requêtes gold,
  **20/20** questions holdout et **3/3** requêtes de chaîne holdout (taux 1,0), contre un meilleur
  retrieval neuronal de 0,440 de top-1 sur 25 requêtes gold et 0,377 sur 61 phrases réelles. Le
  noyau symbolique reste la référence ; le plongement n'est pas un substitut.
- **Contrôles négatifs** : le hasard analytique et les 20 permutations restent dans le bruit du
  hasard pour tous les modèles et la baseline (écarts ≤ 0,02 en top-1 et ≤ 0,02 en MRR autour de
  l'espérance) : la métrique ne fabrique pas de signal, et les scores neuronaux ne sont pas un
  artefact de fréquence des documents.

## Limites et ce qui pourrait rendre faux

- **Petits effectifs** : n=25/21 requêtes/questions, 34/61/300 candidats ; pas d'intervalle de
  confiance ni de test de significativité ; un écart de quelques requêtes déplace le top-1.
- **Sérialisation arbitraire** : `RSNQ|demande|filtres` n'a jamais été vu par le modèle entraîné
  sur `Q: phrase / R: RSN1|…` ; la similarité cosinus sur les suffixes/roles partagés (p. ex.
  toutes les requêtes/finissant par la même cible) peut favoriser le pooling `dernier`. La baseline
  TF-IDF sac-de-mots ignore l'ordre et sous-estime peut-être la similarité positionnelle.
- **Un seul choix de représentation** : pooling cosinus brut de la sortie `thought` uniquement ;
  ni états intermédiaires (`local`/`early`), ni `rsn` (120 d), ni état pré-pensée, ni
  probe/projection entraînée. On mesure l'alignement cosinus natif, pas l'accessibilité linéaire
  d'une information sémantique.
- **Dépendance à la fenêtre** : fenêtre locale 256 octets ; tous les textes ici font ≤ 183 octets
  (pas de troncature), mais un fait plus long perdrait ses premiers octets au pooling `dernier`.
- **Checkpoints confondus avec les données SFT** : `q28_nat_mix_16k` est initialisé depuis
  `q28_gabarits_16k` ; `q28_base` est un contrôle pré-entraîné, pas un contrôle aléatoire.
- **Couverture incomplète** : requêtes/questions sans réponse exclues (4 et 3) → aucune mesure de
  détection d'absence ; 2 requêtes gold multi-cibles. Recouvrement possible de pré-entraînement
  wiki/littéraire non totalement exclu, même si `test_reel_64` est exclu du train et
  `corpus_naturel/test` est tenu à part.
- **Mesure d'entrée seule** (similarité), sans mesure de sortie (génération/restitution) ; inférence
  GPU partagée (`cuda:1`, GPU occupés à 99 %), résultat non vérifié bit-à-bit sur un second run.

## Recommandation

1. **Ne pas intégrer** ce plongement naïf au noyau/N3 ; garder le N2/N3 symbolique comme référence
   exacte (100 % gold/holdout/chaînes).
2. Tester l'**accessibilité linéaire** avant de conclure : probe ridge/MLP léger sur les états
   poolés (ou `head_rsn`) entraînée sur les splits train existants (`corpus_naturel_grand/train_mix`,
   `corpus_grand/train`), évaluée à l'identique sur `reel61`/`naturel300`/gold/holdout.
3. Si la probe confirme un signal, entraîner un **objectif contrastif dédié** (paires phrase↔RSN1,
   requête↔fait, négatifs durs, split tenu) ou une projection N2 supervisée ; sinon nommer le
   négatif « plongement cosinus natif insuffisant » et réorienter vers des représentations dédiées.
4. Élargir les jeux (candidats plus nombreux, requêtes multi-sauts, questions sans réponse) et
   ajouter une baseline char n-grammes/ordre pour séparer similarité lexicale positionnelle et
   sémantique.

## Fichiers et commandes

- Créés : `tools/n2_plongement.py`, `tools/tests/test_n2_plongement.py`,
  `reports/rapport-n2-plongement.md`, `reports/n2-plongement.json`,
  `work/n2-plongement/eval.log`.
- Tests CPU (6/6, sans torch) :
  `python3 tools/tests/test_n2_plongement.py`
- Mesure (inférence seule, 50,6 s au total, 3 checkpoints × 802 textes uniques) :
  `~/gpu-env/bin/python tools/n2_plongement.py eval --device cuda:1 --json reports/n2-plongement.json`
- Aucun entraînement, aucun `git add`/`commit`/`push`, aucun fichier de pilotage/journal/backlog
  modifié.
