# Session e93eca51 — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-01/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `e93eca51-064c-46a4-a1bd-f819b574a421` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-01 14:50 |
| Durée | 0.7 h |
| Tours | 1 |
| Messages | 83 |
| Appels d'outils | 107 |
| Fichiers touchés | 5 |
| Commandes | 92 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du projet Drave. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Travaille en français, ton sobre, chiffres mesurés, négatifs écrits. Ne committe pas ; ne touche pas docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/. Écris uniquement dans reports/ et work/.  MISSION : mesurer le **banc du palier 1** du modèle natif — le critère du plan natif (doc … [2415 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du projet Drave. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Travaille en français, ton … [2695 caractères tronqués]

*107 appels d'outils.* Actions notables :

- bash — List reports and leftover bench files
- bash — Locate model files
- bash — Read inference tool header
- bash — Read native plan palier 1 criterion
- bash — Locate palier 1 and n0 model files
- bash — Inspect grammaticalite q files
- bash — Inspect banc generation q11 structure
- bash — Read inference CLI help and git status
- bash — Search for palier1 and PPL 2.4038 references
- bash — Find 34M candidate drvm files
- bash — Check recent commits and palier reports
- bash — Read existing palier1 bench and report
- bash — Find drave-n0 model metadata
- bash — Inspect 34M and 100M existing generation benches
- … et 88 autres

**Synthèse produite :**

⏵ Bilan final

Le banc du palier 1 est mesuré, écrit et non committé. Verdict : **critère non atteint au sens strict, approché** ; le palier 1 bat nettement le 34 M de référence.

\## Ce que les restes contenaient

Les 32 JSON non committés `banc-generation-q11…q28` / `banc-grammaticalite-q11…q28` sont les checkpoints d'une **autre série** : **141 935 400 paramètres** (`work/nuit-26-11/q11…q28.pt`, 8 tranches chaînées de 10 000 pas depuis `p111`/`p211`), corpus palier1 3,69 Go, PPL val 2,896 → 2,760, **20 prompts × 128 octets**. Agrégat : greedy 0,947 mots / **rép 10,2** ; top-40/0,8 0,889 / **1,62** ; top-20/0,5 0,913 / 4,75. Ils **ne contiennent pas** le banc du palier 1 (73 M), ni les trois prompts, ni 50 octets : le banc a été refait.

\## Les chiffres (50 octets, 3 prompts)

| modèle / décodage | V14 gén. | 50 k gén. | rép. trigrammes | plus long segment | UTF-8 | GV |
|---|---:|---:|---:|---:|---:|---:|
| **palier 1 73 M, greedy** | **0,715** | 0,851 | 2 | **24 o** | 3/3 | 1,33 |
| palier 1, top-40/0,5 | 0,539 | 0,905 | 1 | 13 o | 3/3 | 1,33 |
| 34 M, greedy | 0,188 | **0,912** | 2 | 8 o | 3/3 | 1,00 |
| 34 M, top-40/0,5 | 0,067 | 0,700 | 1 | 7 o | 3/3 | 1,67 |
| poids au hasard | **0,000** | 0,000 | 1 | 17 o* | 0/3 (112 inv.) | 0,33 |
| unigramme d'octets | **0,000** | 0,358 | 1 | 3 o | 0/3 (14 inv.) | 3,33* |

\* segment d'octets invalides ; GV de l'unigramme = artefact de l'analyseur.

Palier 1 greedy : « un film de Jean Bertrand et de Jean Bertrand et d », « te de la commune de Berlin est un chanteur de la c », « de Paris et de la commune de Paris et de la commu ». Palier 1 top-40 : « créée en 1938 par le portrait de l'architecte C », «ine de l'année 1969 est élu à l'année 1960 et », «, comme précisément à Marseille Pays et réalis ». 34 M : « esta dome e don d 2 da 20 20 201… », «tin de en 1 1 de a 1… », «nes d de des d d de del… ».

**Lectures** : le V14 sur la génération sépare (0,715/0,539 contre 0,188/0,067, 0 pour les contrôles) ; le **50 k s'inverse** (le bruit du 34 M fait 0,912, il récompense nombres et fragments) ; la **répétition ≤ 3 est satisfaite par tous** (max 2) et ne sépare rien à 50 octets ; la cohérence stricte est **0/3** pour le palier 1 (2 boucles en greedy ; mot inventé et sémantique en échantillonnage), 3/3 en syntaxe locale seulement.

\## Contrôles

Le numpy **rejoue exactement** le banc torch enregistré le 18/11 sur le 34 M (64/64 octets identiques). Deux runs indépendants de la référence donnent des sorties identiques. Par
… [1256 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/palier1-banc/banc.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/palier1-banc/parite.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/palier1-banc/merge.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-palier1-banc.md` | 1 | 4 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/palier1-banc/fix_unigramme.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List reports and leftover bench files
- **T1** Locate model files
- **T1** Read inference tool header
- **T1** Read native plan palier 1 criterion
- **T1** Locate palier 1 and n0 model files
- **T1** Inspect grammaticalite q files
- **T1** Inspect banc generation q11 structure
- **T1** Read inference CLI help and git status
- **T1** Search for palier1 and PPL 2.4038 references
- **T1** Find 34M candidate drvm files
- **T1** Check recent commits and palier reports
- **T1** Read existing palier1 bench and report
- **T1** Find drave-n0 model metadata
- **T1** Inspect 34M and 100M existing generation benches
- **T1** Find drave-n0 in current state
- **T1** Grep drave-n0 in docs and reports
- **T1** Read context around PPL 2.4038
- **T1** Scan pt.json sidecars for PPL 2.4038
- **T1** Read rest of inference tool
- **T1** Inspect repetition metric and lexicon files
- **T1** Check q11 model sidecar
- **T1** Read generation bench metrics
- **T1** Inspect lexicon metadata and usage
- **T1** Inspect v14 lexicon npz
- **T1** Find cached vocab lists
- **T1** Smoke test inference on 34M model
- **T1** Decode V14 word list
- **T1** Read grammaticality bench interface
- **T1** Grep criterion definition
- **T1** Read native plan intro
- **T1** Read R1 decoding report on repetition criterion
- **T1** Read 13k-step report
- **T1** Check resources and smoke test palier1
- **T1** Inspect palier1 DRVM manifest
- **T1** Inspect 34M reference manifest
- **T1** Smoke test 34M inference
- **T1** Check corpus files
- **T1** Create work directory
- **T1** Run full bench in background
- **T1** Check bench progress
- … et 52 autres

## 4. Mesures et résultats marquants

- **T1** `77-| 1 | **le FFN des vrais natifs en listes** | le codec + les checkpoints | 1 min | **0,571 b/poids** à 10 % (×3,5 le ternaire dense), **0 hub** | ✅ [mesuré](../../reports/rapport-listes-modele-nati`
- **T1** `78-| 2 | **le 11,3 M avec préfixe imposé** | `tools/nuit-natif-listes.sh` | 67 min GPU | bpb contre dense à pas égaux | ✅ [fait](../../reports/rapport-natif-listes-12m.md) : **+10,8 %** à 10 %, le pré`
- **T1** `80-| 4 | **quantifier le dense non-FFN** | un quantificateur 8 bits + la PPL | 1 nuit CPU | le fichier : ×4,4 → ×15 | ⏳ |`
- **T1** `82-| 6 | **le noyau creux** (2:4, tuilage) | un banc GEMV contre BLAS | 1 jour | le temps : aujourd'hui **×0,5** (les listes perdent) | ⏳ |`
- **T1** `89-- **le gain des listes est un gain d'octets, pas de temps** : à 10 % de densité, un GEMV`
- **T1** `91-  qu'un noyau dédié pourrait gagner ×3 — c'est un chantier de **noyau**, pas de format ;`
- **T1** `92-- **le fichier ne gagne que ×4,4** tant que le reste est en f32 : sans la ligne 4, on`
- **T1** `d03af87a6 Phase D — le retrieval par titre et la fusion BM25+titre : retrieval@3 100 %, réponses 86 % (contre 60 % BM25) ; chat_local --bibliotheque utilise la fusion`
- **T1** `| le lot | 8 × 1 024 |`
- **T1** `| le GPU | une RTX 5000, 5,5 Go de VRAM, 99 % |`
- **T1** `1. **la PPL de validation** (le val du corpus, 73 Mo) ;`
- **T1** `73 Mo de `corpus_wiki_fr_palier1`).`
- **T1** `Le run est à **900 / 30 000 pas**, la PPL de validation à **11,97**, le GPU à 99 %. Le résultat`
- **T1** `| **non-UTF-8** | **13** / 602 (2,2 %) | ≈ 0 | ⚠️ (pas 0, mais 2× moins que le 30 k sur 1 Go) |`
- **T1** `[still running after 60000ms; moved to background job bash-1232]`
- **T1** `reports/rapport-etat-n2.md-45-| fenêtre 512 (61,4 Mo) | `work/n2ac/mix512-15k.pt` | 02/11 20:54 | 130,89 | 34,30 M | 15 k × 512 | 2,7312 |`
- **T1** `reports/rapport-etat-n2.md-46-| fenêtre 1 024 (61,4 Mo) | `work/n2ac/mix1024-7.5k.pt` | 02/11 21:50 | 130,89 | 34,30 M | 7,5 k × 1 024 | 2,6579 |`
- **T1** `reports/rapport-etat-n2.md-47-| production 1 024, 30 k | `work/n2ac/mix1024-30k.pt` | 03/11 02:45 | 130,89 | 34,30 M | 30 k × 1 024 | 2,4828 |`
- **T1** `reports/rapport-etat-n2.md:48:| production 1 024, 60 k | `work/n2ac/mix1024-60k.pt` | 03/11 17:22 | 130,89 | 34,30 M | 60 k × 1 024 | 2,4038 |`
- **T1** `reports/rapport-etat-n2.md-49-| **porte propre — val** | **`work/n2ac/propre512-8k.pt`** | **03/11 02:01** | **130,89** | **34,30 M** | **8 k × 512, init wiki** | **3,3639** |`
- **T1** `reports/rapport-etat-n2.md-50-| porte — bras court | `work/n2ac/propre128-32k.pt` | 03/11 02:33 | 130,89 | 34,30 M | 32 k × 128, init wiki | 3,4500 |`
- **T1** `reports/rapport-etat-n2.md-51-| capacité 11,47 M | `work/n2ac/propre-1147m-512z.pt` | 03/11 13:49 | 45,12 | 11,82 M | 8 k × 512, aléatoire | 3,3650 |`
- **T1** `2. **top-40 à T=0,5 domine le greedy sur tous les axes** : +0,005 de mots valides, **×2,5 de`
- **T1** `> perplexité de validation de **4,6792 à 3,4130** (−27 %). Le même pas fait **décoller`
- **T1** `4. **La grammaticalité suit le décodage** : greedy GV 0,50 et **75 % des textes sans verbe**`
- **T1** `(dégénérescence) ; top-40 GV 3,50, ciment 0,547, 5 % sans verbe. Le contrôle aléatoire garde`
- **T1** `[still running after 60000ms; moved to background job bash-1414]`
- **T1** `[still running after 60000ms; moved to background job bash-1441]`

## 5. Erreurs rencontrées

3 sorties en erreur ou divergentes. Les premières :

- **T1** : q11 141935400 pas 10000 lr 0.0001 ppl 2.8964 corpus_octets 3691727067 tetes False q12 141935400 pas 10000 lr 0.0001 ppl 2.87 corpus_octets 3691727067 tetes False q13 141935400 pas 10000 lr 0.0001 ppl 
- **T1** : (no output) [exit code: 2]
- **T1** : total 0 dr-xr-xr-x. 1 root root    0  2 mar  2026 . dr-xr-xr-x. 1 root root 6232 30 nov 13:50 .. /usr/share/hunspell/: total 1952 drwxr-xr-x. 1 root root      96 29 jui 13:32 . dr-xr-xr-x. 1 root root

