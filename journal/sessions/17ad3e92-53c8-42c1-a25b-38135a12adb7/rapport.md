# Session 17ad3e92 — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-01/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `17ad3e92-53c8-42c1-a25b-38135a12adb7` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-01 15:49 |
| Durée | 0.5 h |
| Tours | 1 |
| Messages | 57 |
| Appels d'outils | 90 |
| Fichiers touchés | 1 |
| Commandes | 68 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du projet Drave, chargé de la **vérification croisée** des résultats du 2026-12-01. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Français, ton sobre, chiffres mesurés. Ne committe pas ; ne touche pas docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/. Écris uniquement dans reports/ et work/.  CONTEXTE : six résultats ont été produits le 01/12 p … [2642 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du projet Drave, chargé de la **vérification croisée** des résultats du 2026-12-01. Dépôt : /home/st … [2922 caractères tronqués]

*90 appels d'outils.* Actions notables :

- bash — Lister reports/, work/ et derniers commits
- bash — Compter les lignes des six fiches
- read
- bash — Taille des JSON et du script porte-n2
- bash — Dump structuré des six JSON
- bash — Créer work/verification-croisee et lister artefacts
- bash — Vérifier GPU et état git
- bash — Lancer porte-n2 en arrière-plan
- bash — Inspecter la structure des œuvres du JSON livres
- bash — Vérifier sha256 et comptes de mots des livres
- bash — Vérifier sha256 du checkpoint et du corpus
- bash — Lire le résultat de la porte N2
- bash — Localiser le corpus gutenberg vérifié
- bash — Attendre la fin réelle de la porte N2
- … et 67 autres

**Synthèse produite :**

⏵ Bilan final de la vérification croisée

**Fiche écrite** : `reports/rapport-verification-croisee-2026-12-01.md` (nom demandé), doublon volontaire `reports/verification-croisee-2026-12-01.md` (nom du brief initial), et `reports/verification-croisee.json`. Preuves dans `work/verification-croisee/`. Aucun commit ; `docs/pilotage/`, `AGENTS.md` et `journal/` non touchés.

\## Chiffres

- **78 chiffres contrôlés** ; **72 vérifiés** (68 indépendamment, 4 sur pièces).
- **69 concordants**, **2 nuances de libellé**, **1 discordance interne**.
- **5 non vérifiés**, **1 non vérifiable**.
- **6/6 chiffres-clés concordants.**

Les mesures refaites : passe C du flux → **16 592 092 o à l'octet** ; porte N2 complète → **2,7856 / 2,7856 / 2,8566 / 1 636,1104** en 26,7 s ; dépouillement → `mesures.json` identique ; 10 volumes → **7 330 954 o / 1 226 225 mots** et **10/10 sha256** ; 11 fichiers du corpus « vérifié » → **11/11 sha256** ; OCR → **645 / 1 909 car. / max 48 / 520 à 0 / 0 ≥ 50** ; RAG → **25/25, 21/25, 24/25, 2/2**. Le taux V14 du palier 1 a été recalculé depuis les textes stockés : **0,7146 / 0,5386 / 0,1875 / 0,0667**.

\## Discordances exactes

1. **A6.2, table dérivée du 30B, facteur 48** : « 12 288 o par jeton » est **par couche** ; 12 288 × 192 = 2,36 Mo, pas 113,2 Mo. La passe de 192 jetons vaut bien 113 246 208 o (× 48 couches, 0,61 %). Le total est juste, la colonne « par jeton » devrait dire 589 824 o.
2. **A6.2, JSON `par_couche`** : min/max 343 306 / 345 826 sont par joint ; moyenne et bornes de la fiche (691 337 ; 689 117–691 613) sont par couche. Aucun compte faux, granularités différentes.
3. **OCR** : 605 = documents de source `pdf` ; **611** fichiers ont un basename `f*.pdf` (6 importés de la bibliothèque). 605 est juste pour la source ; la parenthèse « les f*.pdf » est ambiguë.
4. **Palier 1** : le verbatim 34 M inclut le « est » du prompt (« esta dome… ») ; les 50 octets générés commencent à « a dome… ». Présentation seulement.

\## Reste non vérifié

Les mesures lourdes n'ont pas été rejouées : génération du palier 1 (368 s), ré-OCR (457 s), run RAG complet. Restent non vérifiés : 13,4683 au mètre absolu (absent des artefacts), chapitres 31/117, « 5 faux distincts / 6 copies », coût du ré-OCR 457,4 s, temps total RAG 46,8 s. Non vérifiable : le **0/3 de cohérence** (jugement manuel). Non couverts aussi : table des tenseurs GGUF du 30B, parité torch du 73 M (`torch` absent), WER OCR, vérité externe des golds.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md` | 0 | 10 |

### Commandes exécutées (échantillon)

- **T1** Lister reports/, work/ et derniers commits
- **T1** Compter les lignes des six fiches
- **T1** Taille des JSON et du script porte-n2
- **T1** Dump structuré des six JSON
- **T1** Créer work/verification-croisee et lister artefacts
- **T1** Vérifier GPU et état git
- **T1** Lancer porte-n2 en arrière-plan
- **T1** Inspecter la structure des œuvres du JSON livres
- **T1** Vérifier sha256 et comptes de mots des livres
- **T1** Vérifier sha256 du checkpoint et du corpus
- **T1** Lire le résultat de la porte N2
- **T1** Localiser le corpus gutenberg vérifié
- **T1** Attendre la fin réelle de la porte N2
- **T1** Vérifier les sha256 du corpus vérifié Panini
- **T1** Lire le script de mesure du flux
- **T1** Inspecter les textes stockés du banc palier 1
- **T1** Chercher le lexique V14
- **T1** Dumper les lignes et métriques du banc palier 1
- **T1** Lire la méthode V14 du banc
- **T1** Localiser le lexique V14 de 22 882 mots
- **T1** Lire le tokeniseur et le calcul V14
- **T1** Inspecter le lexique V14 npz
- **T1** Inspecter les sorties OCR
- **T1** Détails de classification OCR dans le JSON
- **T1** Re-exécuter une passe de flux avec trace
- **T1** Recompter le lot OCR depuis les JSONL
- **T1** Auditer les agrégats du flux
- **T1** Inspecter la structure du banc RAG
- **T1** Auditer les agrégats du flux (corrigé)
- **T1** Recompter les métriques RAG par question
- **T1** Relever les mesures brutes du flux
- **T1** Recalculer le taux V14 depuis les textes stockés
- **T1** Vérifier sidecars, moteur et tailles du palier 1
- **T1** Vérifier la moyenne des temps RAG
- **T1** Chercher le calcul du temps moyen RAG
- **T1** Vérifier l'existence et l'argparse des scripts cités
- **T1** Lire le calcul du temps moyen du banc RAG
- **T1** Tester les commandes de reproduction en --help
- **T1** Vérifier si merge.py a modifié le JSON du palier 1
- **T1** Vérifier les titres des faux fichiers
- … et 28 autres

## 4. Mesures et résultats marquants

- **T1** `da8f9b66b Phase D — le RAG à gold de contenu : retrieval 100 % (fusion), réponses 84 %, citation 84 %, fidélité 96 %, 2/2 refus ; le maillon faible est le passage (preuve exacte 22/25)`
- **T1** `53d58ec30 A6.2 — le flux mesuré : 16,6 Mo d'activations par passe (3,12 % du fichier) et 502,7 Mio de chargement ; le joint experts du 30B est 210,6 Go/passe en RAM (12× les poids) — la correction d'A`
- **T1** `f70a8966d journal 01/12 — Phase D (fusion 100 %/86 %) et la relève ; index du journal et script Windows de la session fermée`
- **T1** `d03af87a6 Phase D — le retrieval par titre et la fusion BM25+titre : retrieval@3 100 %, réponses 86 % (contre 60 % BM25) ; chat_local --bibliotheque utilise la fusion`
- **T1** `controle_somme: 18,551 Go de tenseurs contre 18,557 Go de fichier (6 Mo d'en-tête/métadonnées)`
- **T1** `[0]: un seul modèle et une seule quantification (Q8_0) : la densité de 99,95 % est celle de la trace 8 bits`
- **T1** `[0]: chronomètre par couche dans forward (4 postes × 48 couches)`
- **T1** `mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)`
- **T1** `part de l'attention dans le flux total : 8.9 %`
- **T1** `[trace] 6144 listes · 5502020 neurones actifs · 17 Mo`
- **T1** `retrieval@3 bm25: 24/25 = 96.0%`
- **T1** `retrieval@3 titre: 22/25 = 88.0%`
- **T1** `retrieval@3 fusion: 25/25 = 100.0%`
- **T1** `retrieval@3 fusion_auteur: 23/25 = 92.0%`
- **T1** `A_froid_128.log: perplexité 22.7321`
- **T1** `B_chaud_128.log: perplexité 22.7321`
- **T1** `C_froid_128_trace.log: perplexité 22.7321`
- **T1** `D_chaud_128_trace.log: perplexité 22.7321`
- **T1** `E_froid_128_c0.log: perplexité 22.7321`
- **T1** `experts30.log: perplexité 141107.8899`
- **T1** `F_froid_32.log: perplexité 26.5973`
- **T1** `G_froid_128_c99.log: perplexité 22.7321`
- **T1** `R1_chaud_sans.log: perplexité 22.7321`
- **T1** `R1_chaud_trace.log: perplexité 22.7321`
- **T1** `R2_chaud_sans.log: perplexité 22.7321`
- **T1** `R2_chaud_trace.log: perplexité 22.7321`
- **T1** `R3_chaud_sans.log: perplexité 22.7321`
- **T1** `R3_chaud_trace.log: perplexité 22.7321`
- **T1** `S1_froid_sans.log: perplexité 22.7321`
- **T1** `S1_froid_trace.log: perplexité 22.7321`
- **T1** `S2_froid_sans.log: perplexité 22.7321`
- **T1** `S2_froid_trace.log: perplexité 22.7321`
- **T1** `S3_froid_sans.log: perplexité 22.7321`
- **T1** `S3_froid_trace.log: perplexité 22.7321`
- **T1** `work/verification-croisee/flux.log:     127 tokens notés — perplexité cumulée 22.732  (26.3 tok/s)`
- **T1** `work/verification-croisee/flux.log:=== perplexité 22.7321 sur 127 tokens (0 événements, 4.8 s) ===`
- **T1** `[still running after 60000ms; moved to background job bash-1813]`
- **T1** `-| **activations** (2 joints × 2048 × 3 o) | 12 288 o | **113,2 Mo** | 0,61 % |`
- **T1** `+| **activations** (2 joints × 2048 × 3 o) | 12 288 o **(par couche)** | **113,2 Mo** (× 48 couches) | 0,61 % |`
- **T1** `| **experts routés** (8 × 2,857 Mo × 48) | **1,097 Go** | **210,6 Go** | **11,4×** |`
- **T1** `| état de frontière (1 coupe, 2048 f32) | 8 192 o | 1,5 Mio | 0,008 % |`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : === PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===   point        : work/n2ac/propre512-8k.pt (137 248 474 o)   sha256       : 37c5673b3d51f6f8…eefc  (référence épinglée)   sidecar
- **T1** : [trace] flux enregistré dans work/verification-croisee/verif.drvf [trace] 6144 listes · 5502020 neurones actifs · 17 Mo     dont en listes (une paire y est un événement) : 0.0 M — le reste est dense (

