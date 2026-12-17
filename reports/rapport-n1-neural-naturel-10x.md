# N1 neural sur texte naturel 10× — corpus multi-sources, mélange synthétique et 13/61 réelles

**Ligne N** · **Verdict** : ⚠️ **critère 50 % exact / F1 0,5 toujours non atteint**, mais le passage
au corpus **45 000 paires multi-sources** + mélange synthétique fait progresser le meilleur
modèle naturel de **9/61 (14,75 %) à 13/61 (21,31 %) exact** sur les 61 phrases réelles, avec
**F1 0,474** (stable) et des gabarits préservés à **96–98 %**. La pente continue ; le N1
classique reste le défaut. **Décision : pas d'intégration par défaut**, adapter le repli plus tard.

## Dispositif

- **Corpus** [`../tools/n1_neural_naturel.py`](../tools/n1_neural_naturel.py) (`corpus-naturel`) :
  **45 000 train** (littérature propre 41 736 + littérature 246 + Wikipédia FR 3 018), **1 000 val**,
  **1 000 test** (littérature), **500 test_externe** (presse 47, ONU 5, UDHR 10, `corpus_fr_val` 60,
  Wikipédia **378** de 135 documents tenus à l'écart par hash de titre). Exclusions : 64 clés
  normalisées des 61 phrases réelles (0 dans les splits) ; refus 1 603, trop long 45 141,
  rejets texte 75 271, doublons 769 ; **maxlen 288**, longueur moyenne 179 octets.
- **Normalisation** documentée (`*_norm.jsonl`) : rôles NFD sans accents / espaces → `_`
  (`qualité→qualite`, `complément→complement`, `groupe nominal→groupe_nominal`), formes NFC,
  apostrophes ASCII ; **20 398 rôles (12,37 %)**, 4 633 formes, 32 cibles, **24 437 faits
  (14,82 %)**, 19 052 lignes affectées ; les fichiers bruts sont conservés.
- **Mélange d'entraînement** `train_mix10.jsonl` (44 000) : 40 000 naturels + 2 500 gabarits
  (`corpus_grand`) + 1 500 rich (`corpus_riche`) ; **train_norm_mix** équivalent normalisé.
- **Modèles** : q28 142 M, `lr=5e-5`, lot 4, maxlen 300, `Q: phrase\nR: RSN1|…\n` :
  - `nat10_base_mix_16000` : init q28 de base, 16 000 pas ;
  - `nat10_continue_mix_24000` : init N1 gabarits (`q28_grand_lr5e5_16000`), 24 000 pas ;
  - variante normalisée `nat10_norm_mix_8000` (init gabarits, 8 000 pas) : résultats en § variante.
- **Jeux** : 61 phrases réelles (`test_reel_64`), littérature tenue `corpus_naturel/test` (300),
  externe 500, gabarits `test_random`/`test_lexical` (200 chacun). Exact / parse / F1 des faits.
- **Contrôles négatifs** : q28 sans SFT 0/100 naturel et 0/61 réel (24/12) ; sans mélange
  synthétique, les gabarits s'oublient (10–13,5 %, nuit 16/12) ; cibles permutées/négatives des
  autres bancs ; le test externe est tenu par document (hash de titre).

## Résultats (0-shot, sans réglage sur les tests)

| modèle | 61 réelles exact / parse / F1 | littérature 300 exact / parse / F1 | externe 500 exact / parse / F1 | gabarits random / lexical |
|---|---:|---:|---:|---:|
| q28 sans SFT | 0/61 · 0 % · 0 % · 0 | 0/100 · — · — | — | — |
| **nat10_base_mix_16000** | **12/61 · 19,67 % · 100 % · 0,474** | 23/300 · 7,67 % · 100 % · 0,312 | 27/500 · 5,4 % · 98,8 % · 0,273 | **98,0 % / 97,0 %** |
| **nat10_continue_mix_24000** | **13/61 · 21,31 % · 100 % · 0,474** | 16/300 · 5,33 % · 100 % · 0,323 | 23/500 · 4,6 % · 99,0 % · 0,294 | 96,0 % / 97,0 % |
| nat10_norm_mix_8000 / 16000 | voir § variante normalisée | — | — | — |

- **Progression vs nuit 16/12** (corpus 16 000, mix 16k/24k) : réel61 **9/61 (14,75 %) → 13/61
  (21,31 %)** ; F1 réel **0,431 → 0,474** ; littérature **F1 0,295 → 0,323** (exact 5,2 → 5,33 %) ;
  externe **F1 0,294**, exact 4,6–5,4 % (nouveau jeu, non comparable à l'ancien).
- **Gabarits** : 98,0/97,0 (base) et 96,0/97,0 (continue) — le mélange synthétique préserve la
  compétence gabarits malgré 40 000 paires naturelles.
- **Ce qui reste sous le seuil** : 21,31 % exact < 50 % et F1 0,474 < 0,5 ; la littérature tient
  à 5–7,7 % exact (F1 0,31–0,32) et l'externe 4,6–5,4 % (F1 0,27–0,29).
- **Variante normalisée** (44 000 paires normalisées, init gabarits, `train_norm_mix`) :

| modèle | 61 réelles norm exact / F1 | test_norm 200 exact / F1 | externe_norm 200 exact / F1 | gabarits norm random / lexical |
|---|---:|---:|---:|---:|
| `nat10_norm_mix_8000` (8k pas) | 4/61 · 6,56 % · 0,375 | 7/200 · 3,5 % · 0,187 | 5/200 · 2,5 % · 0,138 | 97,5 % / 96,5 % |
| `nat10_norm_mix_16000` (16k pas) | **9/61 · 14,75 % · 0,425** | **14/200 · 7,0 % · 0,266** | **8/200 · 4,0 % · 0,244** | 98,0 % / 96,5 % |

  **Lecture** : le passage de 8k à 16k pas améliore nettement la variante normalisée (F1 réel
  0,375 → 0,425 ; test 0,187 → 0,266 ; externe 0,138 → 0,244), mais à budget comparable elle reste
  **sous le modèle brut** (16k base : 12/61, F1 0,474 ; externe 500 F1 0,273) et les protocoles de
  cibles diffèrent (14,8 % des faits changés). **La normalisation est apprenable, pas un gain à ce
  budget ; elle n'est pas retenue** ; à rejouer à 24k et/ou avec les cibles normalisées au sein du
  mélange brut.
- **Test littérature élargi (1 000 phrases tenues, `test.jsonl`)** — meilleur modèle continue 24k :
  **62/1000 exact (6,2 %)**, parse **99,7 %**, F1 **0,307** — cohérent avec les 300 phrases
  (5,33 % / F1 0,323) ; aucun réglage sur ce jeu.

## Limites / ce qui pourrait le rendre faux

- **Cibles = sorties du N1 classique** (bruit, rôles idiosyncrasiques) : l'exact stricte est
  sensible aux variantes de forme ; F1 0,31–0,47 mesure un accord partiel, pas la sémantique.
- **Holdout externe** : Wikipédia tenu par hash de document et sources presse/ONU/UDHR/corpus_fr_val
  jamais vues en train, mais le style reste proche ; la mesure n'est pas un gold humain.
- **Corpus normalisé** : 14,8 % des faits changent de rôle/forme ; les résultats normalisés ne
  sont pas directement comparables aux résultats bruts (les deux protocoles sont rapportés).
- **Mélange** : 10 % de synthétique (gabarits + rich) ; sans lui, oubli massif (mesuré 16/12) ;
  la proportion optimale n'est pas cherchée.
- **Taille** : 45 000 paires, une graine, 16k/24k pas ; la pente 4k → 16k → 45k suggère qu'un
  corpus plus grand et un objectif contrastif/structurel pourraient encore progresser.
- **Coût/état** : 2 GPU ~1 h par run + ~25 min d'évaluation ; corpus `work/` non versionné
  (régénérable par `tools/n1_neural_naturel.py`).

## Fichiers et commandes

- [`../tools/n1_neural_naturel.py`](../tools/n1_neural_naturel.py) · test
  [`../tools/tests/test_n1_neural_naturel.py`](../tools/tests/test_n1_neural_naturel.py) (3/3) ;
  JSON [`n1-neural-naturel-10x.json`](n1-neural-naturel-10x.json) ; corpus et checkpoints
  `work/n1-naturel-10x/`, `work/n1-neural/ckpt/q28_nat10_*.pt`.
- Commandes : `python3 tools/n1_neural_naturel.py corpus --sortie work/n1-naturel-10x` ;
  `python3 tools/n1_neural_rsn.py sft --init … --train …/train_mix10.jsonl --pas 16000 --lr 5e-5 --maxlen 300` ;
  `python3 tools/n1_neural_rsn.py eval --modele … --data work/n1-neural/test_reel_64.jsonl`.
