# Session 977989e2 — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `977989e2-c2f7-4e05-b77e-11e6678e8d35` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 08:46 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 36 |
| Appels d'outils | 63 |
| Fichiers touchés | 2 |
| Commandes | 49 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome, bornée à ~60 min : construire un corpus français naturel ~10× plus grand et divers que work/n1-neural/corpus_naturel_grand, pour le N1 neural q28.  CONTRAINTES ABSOLUES : ne touche JAMAIS à docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, backlog/, et ne fais  … [3551 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome, borné … [3831 caractères tronqués]

*63 appels d'outils.* Actions notables :

- bash — List corpus and data directories
- bash — Inspect N1 neural RSN module API
- bash — List tests and git status
- read
- bash — Inspect existing natural corpus and JSON sources
- bash — Inspect text source formats and samples
- bash — Inspect JSON source structures
- bash — Locate N1Surface and normaliser definitions
- bash — Inspect wiki, literature, and existing test
- bash — Read normaliser and N1Surface encoder code
- bash — Test N1Surface on samples and exclusions count
- bash — Inspect JSON French text availability
- bash — Inspect corpus sizes and line format
- bash — Check jw languages and corpus_fr_val nature
- … et 46 autres

**Synthèse produite :**

⏵ Livrable terminé et rapporté au parent.

**Livrable — corpus naturel français 10× pour N1 neural**

**Fichiers créés**
- `tools/n1_neural_naturel.py` (887 l.) : extraction multi-sources, exclusion `_jeu_reel_exclu()`, cible RSN neutre (`N1Surface.encoder_texte` + `rendre_compact`), splits + holdout wiki par hachage de document, normalisation rôles/forme/cible, CLI `corpus` / `normaliser`.
- `tools/tests/test_n1_neural_naturel.py` (260 l.) : test pur Python sans torch.
- `work/n1-naturel-10x/` (~71 Mo pour mes fichiers) :
  - `train.jsonl` 33 Mo / **45 000** ; `val.jsonl` 731 K / **1 000** ; `test.jsonl` 727 K / **1 000** ; `test_externe.jsonl` 402 K / **500**
  - `train_norm.jsonl`, `val_norm.jsonl`, `test_norm.jsonl`, `test_externe_norm.jsonl` (mêmes volumes)
  - `corpus.json` (stats par split/source, compteurs, exclusions, maxlen, temps, normalisation, holdout) et `empreintes.json` (manifeste de hachés ids/textes pour le test de non-fuite).
  - Observation : `train_mix10.jsonl` (31 Mo) est apparu dans ce dossier pendant la mission ; il n'est pas produit par ce sous-agent et n'a pas été modifié.

**Stats clés**
- Train : 41 736 `litt_propre/train` + 246 `corpus_fr_litterature` + 3 018 `wiki_fr/articles`.
- Val / test : `litt_propre/{val,test}` ; test_externe : presse 47, ONU 5, UDHR 10, `corpus_fr_val` 60, wiki tenu à l'écart 378 (135 documents, critère `hash(titre)%200==0`, disjoint du train `hash%20!=0`/`hash%100<8`).
- Exclusions : 64 clés normalisées de `_jeu_reel_exclu()` (61 gold + 5 EN), absentes de tous les splits ; golds intacts.
- Longueur : **maxlen 288** (max observé 288 ; 320 non utilisé).
- Refus/écarts (tous splits) : refus 1 603, trop_long 45 141, interdits 4, rejetés texte 75 271, doublons 769, exclus réels 0.
- Normalisation : 164 948 faits, **20 398 rôles normalisés (12,37 %)**, 4 633 formes, 32 cibles, 24 437 faits affectés (14,82 %), 19 052 lignes ; `complément→complement` 7 608, `groupe nominal→groupe_nominal` 7 730, `qualité→qualite` 5 060.
- `jw_2026.json` : aucune langue française (0/139) → ignoré et documenté.
- Génération : 231,9 s (< 5 min, budget non atteint), seed 7.

**Test** : `python3 tools/tests/test_n1_neural_naturel.py` → **3/3 OK en 3,0 s** (format RSN1, exclusions, longueur, sources multiples, non-fuite ids/textes normalisés, holdout wiki, normalisation).

**Diff résumé** : seuls `tools/n1_neural_naturel.py` et `tools/tests/test_n1_neural_naturel.py` sont nouveaux côté dépôt (git status `??`) ; aucun fichier protégé
… [78 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py` | 1 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_naturel.py` | 1 | 1 |

### Commandes exécutées (échantillon)

- **T1** List corpus and data directories
- **T1** Inspect N1 neural RSN module API
- **T1** List tests and git status
- **T1** Inspect existing natural corpus and JSON sources
- **T1** Inspect text source formats and samples
- **T1** Inspect JSON source structures
- **T1** Locate N1Surface and normaliser definitions
- **T1** Inspect wiki, literature, and existing test
- **T1** Read normaliser and N1Surface encoder code
- **T1** Test N1Surface on samples and exclusions count
- **T1** Inspect JSON French text availability
- **T1** Inspect corpus sizes and line format
- **T1** Check jw languages and corpus_fr_val nature
- **T1** Find corpus construction scripts and document metadata
- **T1** Count real excluded phrases sources
- **T1** Estimate external test sentence supply
- **T1** Inspect wiki source formats
- **T1** Check literature overlap and sentence supply estimates
- **T1** Find wiki/litt corpus scripts
- **T1** Inspect presse/onu unit metadata
- **T1** Inspect wiki article and propre line structure
- **T1** Benchmark encoding acceptance and speed per source
- **T1** Analyze role distribution in encoded sentences
- **T1** Check corpus_fr_val external contribution
- **T1** Read contamination note about corpus_fr_val
- **T1** Parse wiki propre val and benchmark yield
- **T1** Inspect corpus_fr_val candidate sentences quality
- **T1** Compute paragraph overlap matrix for literature sources
- **T1** Verify wiki articles.txt line pattern globally
- **T1** Check propre val header lines
- **T1** Benchmark full wiki scan and selection yields
- **T1** Check literature unique paragraphs and CPU load
- **T1** Inspect test entry point convention and date
- **T1** Run mini corpus build and validation
- **T1** Rerun mini corpus build and validation
- **T1** Generate full natural 10x corpus
- **T1** Run natural corpus test suite
- **T1** Inspect full corpus stats and files
- **T1** Rerun natural corpus test suite
- **T1** Check external docs holdout and sample quality
- … et 9 autres

## 4. Mesures et résultats marquants

- **T1** `"article": "St%C3%A9phane-Landeroin-My-Grand-Creator-Noticed-Me",`
- **T1** `T1 noyau 4 (UN lancement) : 0.13 ms · écart max 1.268e-4 sur 1.244e-1 (relatif 1.02e-3)`
- **T1** `T1 [] noyau 4 (UN lancement) : 0.14 ms · écart max 8.941e-8 sur 1.244e-1 (relatif 7.19e-7)`
- **T1** `tools/dedup_lignes.py:5:retire rien sur `data/corpus_wiki_fr_texte/train.txt` (112 blocs sur 112 gardés, 0 %) : la`
- **T1** `litt: ok<=288 204/400 refus 4 trop 192 inter 0 dt 0.88s rate 2.21ms/sent`
- **T1** `protocole (8 lots × 16 × 128, compteur 0) apparaissent **verbatim** dans`
- **T1** `ppl_protocole    : 8 × 16 × 128 depuis le compteur 0 — le protocole publié ;`
- **T1** `ppl_129          : 8 × 15 × 129 — le protocole de N2.33 ;`
- **T1** `titles sample ["minisation et de l'humanité. Le terme anthropologie vient de deux mots grecs, , qui signifie , et , qui signifie science, parole, discours. L'anthropologie constitue jusqu'au  une bran`
- **T1** `- Les deux seules mesures « inter-nœuds » du dépôt donnent 3 % et 4 % — de l'ordre du bruit de cette machine.`
- **T1** `- Et surtout, l'expérience qui devait montrer le coût du QPI montre l'inverse : restreindre un calcul au seul socket 1 le ralentit de 19 %.`
- **T1** `- Le facteur limitant n'est pas la liaison QPI (3 à 4 % d'écart entre nœuds en calcul pur et en lecture NVMe) mais la bande passante mémoire d'un socket.`
- **T1** `holdout wiki {'hachage': "sha256(titre.encode('utf-8'))[:8] big-endian", 'document_tenu': 'hash % 20 == 0 (5 %)', 'document_externe': 'hash % 200 == 0 (0,5 %, inclus dans tenu)', 'echantillon_train': `
- **T1** `SANS  | sda est occupé 85% du temps et le CPU ne`
- **T1** `- Le facteur limitant n'est pas la liaison QPI (3 à 4 % d'écart entre nœuds en calcul pur et en lecture NVMe) mais la bande passante mémoire d'un socket`
- **T1** `- Le décodage spéculatif naïf vaut ×1,2 — mesuré avant d'écrire une ligne de moteur.`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 17, in <module>   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py", line 665, in construire_corpus  
- **T1** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_naturel.py", line 260, in <module>     main()     ~~~~^^   File "/home/st

