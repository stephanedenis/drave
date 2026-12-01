# Session edda3594 — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-01/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `edda3594-0c98-4a93-b187-b3e6bb7ecf18` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-01 14:50 |
| Durée | 0.6 h |
| Tours | 1 |
| Messages | 49 |
| Appels d'outils | 57 |
| Fichiers touchés | 3 |
| Commandes | 47 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du projet Drave. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Français, ton sobre, chiffres mesurés, négatifs écrits. Ne committe pas ; ne touche pas docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/. Écris uniquement dans reports/, tools/ (le script de porte) et work/.  MISSION : construire et mesurer la **porte propre de N2** — le mètre RoPE … [2179 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du projet Drave. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Français, ton sobre, chiff … [2459 caractères tronqués]

*57 appels d'outils.* Actions notables :

- bash — Inventaire checkpoints, corpus, reports
- bash — État git du dépôt
- bash — Lister les checkpoints mix1024
- bash — Lire le mètre eval_longueurs
- bash — Lire tous les sidecars mix1024
- bash — Lire le rapport d'état N2
- bash — Vérifier le checkpoint propre512-8k
- bash — Lire le chargeur RoPE
- bash — Fin du rapport d'état N2
- bash — Mètre canal, état GPU et environnement
- bash — Mesurer trois checkpoints à 1024 sur corpus propre
- bash — Chercher le script de contrôle permuté
- bash — Lire le JSON et la fiche de la porte propre
- bash — Lire la méthode des portes
- … et 42 autres

**Synthèse produite :**

⏵ Clôture de la mission et synthèse

**Mission N2 remplie** — porte construite, mesurée, testée. Aucun commit ; `docs/pilotage/en-cours.md`, `roadmap.md`, `AGENTS.md`, `journal/` intacts.

\## Le checkpoint (correction du brief)

Le 2,7856 n'est pas un `mix1024-*` mais **`work/n2ac/propre512-8k.pt`** : 34 301 224 params, RoPE, `window` 512, entraîné sur `data/corpus_propre/train.txt`, 137 248 474 o, sha256 `37c5673b…eefc`. Au même mètre à 1 024 sur le corpus propre : `mix1024-30k` = **4,6855**, `mix1024-60k` = **4,5406** (34 M RoPE, mais corpus wiki_mix de 1 Go).

\## PPL mesurées

| mesure | valeur |
|---|---:|
| val 1 024, exécution 1 | **2,7856** |
| val 1 024, exécution 2 | **2,7856** (déterminisme) |
| test 1 024 | **2,8566** |
| permuté graine 0, même canal | **1 636,1104** |
| **seuil 2,5** | manque **0,2856** (val), **0,3566** (test) |

Le permuté publié (1 692,39) n'est **pas** reproduit à l'identique : son protocole n'est documenté nulle part ; la porte épingle son propre contrôle à `> 100`.

\## La porte

`tools/porte-n2.sh` (+ `tools/porte_n2.py`) :
```bash
tools/porte-n2.sh                                  # non-régression ≤ 2,80, code 0
tools/porte-n2.sh --mode chantier                  # seuil < 2,5, code 1 aujourd'hui
tools/porte-n2.sh --json reports/porte-n2.json
tools/porte-n2.sh work/n2ac/mix1024-100m-palier1.pt --mode mesure
```
Contrôles : sha256 checkpoint + corpus, val 2×, test, permuté, cohérence ±0,01 avec 2,7856. Codes **0/1/2** (2 = mesure non établie). Coût **27 s**. Tests observés : nominal 0, chantier 1, palier 1 mesure 0, mix1024-30k défaut 1, checkpoint absent 2, longueur 512 2, auto-test permutation 1. Intégration : `PORTES=n2 … toutes-les-portes.sh` → **1 verte, 28 s**.

\## Palier 1 — mesuré, pas comparé

`mix1024-100m-palier1.pt` : 73 366 568 params, positions **absolues**, `window` 256, corpus wiki 3,69 Go, `ppl_val` sidecar **3,0209** (fin de train, 65 536 jetons). Sur le corpus propre : absolu fidèle **13,4683** à 1 024 (21,1246 à 256) ; mètre RoPE de la porte (inadapté) **34,4472**. **Aucun** n'est comparable au 3,02 ni à 2,5 : trois écarts (corpus, architecture, protocole). `--mode mesure` n'applique ni n'imprime aucun seuil.

\## Fichiers

`tools/porte-n2.sh`, `tools/porte_n2.py`, `reports/rapport-porte-n2.md`, `reports/porte-n2.json` ; traces non suivies dans `work/porte-n2/` (dont `palier1-mesure.json` et la passe filtrée).

\## Ce qui pourrait être faux

- 2,7856 est le **meilleur de quatre longueurs choisi sur la val
… [793 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-n2.sh` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-porte-n2.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Inventaire checkpoints, corpus, reports
- **T1** État git du dépôt
- **T1** Lister les checkpoints mix1024
- **T1** Lire le mètre eval_longueurs
- **T1** Lire tous les sidecars mix1024
- **T1** Lire le rapport d'état N2
- **T1** Vérifier le checkpoint propre512-8k
- **T1** Lire le chargeur RoPE
- **T1** Fin du rapport d'état N2
- **T1** Mètre canal, état GPU et environnement
- **T1** Mesurer trois checkpoints à 1024 sur corpus propre
- **T1** Chercher le script de contrôle permuté
- **T1** Lire le JSON et la fiche de la porte propre
- **T1** Lire la méthode des portes
- **T1** Lire la passe complète et une porte exemple
- **T1** Lire deux portes pour le style
- **T1** Chercher le contrôle permuté dans les fiches N2
- **T1** Inspecter configurations des deux checkpoints
- **T1** Empreinte du checkpoint et corpus palier1
- **T1** Lire charge et charger_bytes
- **T1** Lire le manifeste du corpus et gitignore
- **T1** Mesurer test et contrôle permuté
- **T1** Mesurer palier1 en absolu et en RoPE
- **T1** Lire le calcul du canal
- **T1** Inspecter les textes
- **T1** Corriger et vérifier la syntaxe
- **T1** Test nominal de la porte
- **T1** Lire le JSON nominal
- **T1** Mode mesure sans seuil et crochet d'auto-test
- **T1** Voir la ligne fautive
- **T1** Corriger la parenthèse et vérifier
- **T1** Mettre à jour l'en-tête et vérifier
- **T1** Tester chantier et palier1 en mode mesure
- **T1** Tester les codes 1 et 2
- **T1** Polir l'affichage et l'en-tête
- **T1** Exécution nominale finale avec JSON
- **T1** Intégrer la porte à la passe complète
- **T1** Vérifier les JSON et l'état des fichiers
- **T1** Refaire la mesure palier 1
- **T1** Corriger les chiffres et ajouter les commandes
- … et 7 autres

## 4. Mesures et résultats marquants

- **T1** `d03af87a6 Phase D — le retrieval par titre et la fusion BM25+titre : retrieval@3 100 %, réponses 86 % (contre 60 % BM25) ; chat_local --bibliotheque utilise la fusion`
- **T1** `dans des chunks de 8192 octets, 8 lots × 16 fenêtres. On peut demander n'importe quelle`
- **T1** `| `work/n2d/`, `work/n2i/` | 633 Mo, 316 Mo | les premières bases et le corpus élargi |`
- **T1** `| N2.ac, production 1 Go | `work/n2ac/mix-60k.pt` | 02/11 13:23 | 130,89 | 34,30 M | 60 k × 128 | 3,3556 |`
- **T1** `| 200 000 pas | `work/n2ac/mix-200k.pt` | 02/11 19:33 | 130,89 | 34,30 M | 200 k × 128 | 2,9801 |`
- **T1** `| fenêtre 512 (61,4 Mo) | `work/n2ac/mix512-15k.pt` | 02/11 20:54 | 130,89 | 34,30 M | 15 k × 512 | 2,7312 |`
- **T1** `| fenêtre 1 024 (61,4 Mo) | `work/n2ac/mix1024-7.5k.pt` | 02/11 21:50 | 130,89 | 34,30 M | 7,5 k × 1 024 | 2,6579 |`
- **T1** `| production 1 024, 30 k | `work/n2ac/mix1024-30k.pt` | 03/11 02:45 | 130,89 | 34,30 M | 30 k × 1 024 | 2,4828 |`
- **T1** `| production 1 024, 60 k | `work/n2ac/mix1024-60k.pt` | 03/11 17:22 | 130,89 | 34,30 M | 60 k × 1 024 | 2,4038 |`
- **T1** `| **porte propre — val** | **`work/n2ac/propre512-8k.pt`** | **03/11 02:01** | **130,89** | **34,30 M** | **8 k × 512, init wiki** | **3,3639** |`
- **T1** `| porte — bras court | `work/n2ac/propre128-32k.pt` | 03/11 02:33 | 130,89 | 34,30 M | 32 k × 128, init wiki | 3,4500 |`
- **T1** `| capacité 11,47 M | `work/n2ac/propre-1147m-512z.pt` | 03/11 13:49 | 45,12 | 11,82 M | 8 k × 512, aléatoire | 3,3650 |`
- **T1** `| capacité 21,65 M | `work/n2ac/propre-2165m-512z.pt` | 03/11 14:10 | 82,62 | 21,65 M | 8 k × 512, aléatoire | 3,4394 |`
- **T1** `| capacité 34,30 M | `work/n2ac/propre-3430m-512z.pt` | 03/11 14:35 | 130,89 | 34,30 M | 8 k × 512, aléatoire | 3,4682 |`
- **T1** `| **le plus récent** | **`work/n2ac/rope2048-20k.pt`** | **04/11 21:09** | **130,89** | **34,30 M** | **20 k × 2 048, init 10 k** | **2,4953** |`
- **T1** `8 000 pas × 8 × 512, lr 3e-4, graine 1, perte finale 0,8525, **26 min** de GPU. Le plus récent`
- **T1** `(`rope2048-20k.pt`) est un modèle du **grand corpus** (`data/wiki_fr/propre/train.txt`, 186 Mo),`
- **T1** `(831 Mo, pas vs texte, mélange, 200 k), `r11`, `fenetre`, `fenetre-r1`, `r12-2048`,`
- **T1** `180 224 ; 397 / 22 / 22 chunks de 8 192 octets ; **0 % de contamination**, manifeste`
- **T1** ``work/n2j/evalue_canal.py` : 8 lots × 16 fenêtres tirées par Van der Corput **dans** les chunks,`
- **T1** `canal fourni, ~131 ko évalués par longueur), checkpoint `work/n2ac/propre512-8k.pt`.`
- **T1** `- **les pas** : le train fait **3,24 Mo**, vu **33 Mo** (≈ 10 époques) ; la validation est`
- **T1** `disjointe par chunks (0 % de fuite), donc allonger le run paierait de la **mémorisation**, pas`
- **T1** `- **la capacité** : à 33 Mo vus, 11,47 / 21,65 / 34,30 M donnent **2,8960 / 2,8688 / 2,8662** à`
- **T1** `- **la fenêtre 2 048** : à octets constants, elle **ne paie pas** (2,048 derrière 1 024 à 61,4 Mo).`
- **T1** `Quadro RTX 5000, 1 MiB, 16384 MiB, 0 %`
- **T1** `[still running after 60000ms; moved to background job bash-1241]`
- **T1** `> fenêtre est le **seul bras dont la courbe descend avec la longueur** : à octets égaux (33 Mo),`
- **T1** `> **capacité ne ferme pas la porte** : à fenêtre 512, init aléatoire et 33 Mo vus, 11,47 M donne`
- **T1** `corpus dédupliqué, split par chunks, **0 % de fuite**). La chaîne honnête y valait **3,0904** avec`
- **T1** `- **Deux bras à octets égaux** (33 Mo vus), RoPE, 34,3 M, lot 8, lr 3e-4, graine 1, init`
- **T1** `1. **fenêtre 512**, 8 000 pas × 8 × 512 ;`
- **T1** `2. **fenêtre 256** (seq 128), 32 000 pas × 8 × 128.`
- **T1** `| bras (33 Mo vus) | val 128 | val 256 | val 512 | val 1 024 | test 128 | test 512 | test 1 024 |`
- **T1** `**33 Mo vus**), sur le corpus propre :`
- **T1** `bruit). À 34,3 M et 33 Mo vus, la porte reste à **0,37** (2,8662 contre 2,5). Pour situer :`
- **T1** `**Donc, sur ce corpus : ni les pas (3,24 Mo vus dix fois), ni la capacité (saturée à 21,65 M) ne`
- **T1** `validation. C'est **moins** que les 0,59 de N2.h, et c'est obtenu avec **33 Mo vus** — 8 000`
- **T1** `2,9027 à 128 octets et **3,1107** à 1 024 : il **perd** 0,21. Sur un corpus de 3,24 Mo, la`
- **T1** `# 1 951 octets à 97,7 % d'activité, 1 096 à 50 % — mesuré). Un contrôle au démarrage ne`
- **T1** `mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)`
- **T1** `64:| permuté, graine 0, **même canal** | **1 636,1104** | contrôle négatif : la PPL monte de ×587 |`

## 5. Erreurs rencontrées

4 sorties en erreur ou divergentes. Les premières :

- **T1** : #!/bin/bash # toutes-les-portes.sh — LA PASSE COMPLÈTE, et l'instrument qui manquait. # # POURQUOI CETTE PORTE EXISTE. Le 12 octobre, `tools/porte-gain.sh` §9 exigeait un REFUS # (`--attn-window` en r
- **T1** : #!/bin/bash # porte-budget.sh — C10 : le BUDGET D'OCTETS par lien, déclaré et vérifié. # # POURQUOI UN BUDGET SE VÉRIFIE AU PREMIER FLUX, ET PAS AU DÉMARRAGE. La taille d'un flux # n'est pas une propr
- **T1** : ok [stderr] Traceback (most recent call last):   File "<string>", line 1, in <module>     import ast,pathlib; ast.parse(pathlib.Path('tools/porte_n2.py').read_text()); print('syntaxe ok')             
- **T1** : ### reports/porte-n2.json  mode: non-regression | durée: 27.3 | point: work/n2ac/propre512-8k.pt | référence: True | metre_conforme: True  mesures: {'val': 2.7856, 'val_bis': 2.7856, 'test': 2.8566, '

