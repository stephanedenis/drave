# Session 21961e36 — Tu es un DÉVELOPPEUR QUI

> **Journaux :** [le jour](../../2026-11-25/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `21961e36-5f63-404d-ad2b-b3a08f3fa7c1` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-25 21:43 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 33 |
| Appels d'outils | 45 |
| Fichiers touchés | 0 |
| Commandes | 32 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un DÉVELOPPEUR QUI REJOINT le projet Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Tu n'as aucune connaissance préalable du projet. Tu dois évaluer si la documentation permet à un nouveau collaborateur d'être opérationnel rapidement. Ne modifie AUCUN fichier ; tu peux exécuter des commandes en lecture seule ou des commandes produit inoffensives.  Protocole (20 min max … [1937 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un DÉVELOPPEUR QUI REJOINT le projet Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Tu n'as … [2217 caractères tronqués]

*45 appels d'outils.* Actions notables :

- bash — List workspace root and key files
- bash — List docs and tools directories
- read
- bash — Run drave analyser command
- bash — Run drave evaluer
- bash — Run documentation review tool
- bash — Show git state and recent commits
- bash — Run tableaux documentation gate
- bash — Check installed CLI, rejouer, tagger numbers
- bash — Read reprise and docs README headers
- bash — Compare stale gate counts in REPRISE
- bash — Read REPRISE tail
- bash — Locate stale numbers in REPRISE
- bash — Check mtimes and git status for concurrent edits
- … et 20 autres

**Synthèse produite :**

**Audit d'embarquement — Drave** (constaté le 25/11 vers 21:45 ; `REPRISE.md` et `docs/methode/contexte.md` étaient en cours d'édition par une autre session : revérifier les lignes avant correction).

**Q1 — Le projet.** Drave est une vision de l'IA centrée sur les **flots de données** : les activations sont des faits regroupés en listes valuées poussées vers leurs lecteurs, pour un coût proportionnel à l'activité, un modèle décomposable, répartissable et rejouable. Le dépôt porte cette recherche (programmes A moteur, B intelligence, N natif, R lecteur) **et** un produit utilisable : le bloc linguistique `drave` (langue, POS, syntagmes, attachement, pragmatique ; hors ligne CPU, JSON v2 déterministe ; 612 phrases, POS 86,25 %, F1 79,02 %, attachement 99,58 %).

**Q2 — Commandes minimales.** Le CLI `drave` n'était pas installé sur ce clone ; j'ai utilisé le chemin historique, prévu par `demarrage.md` §2 :
```bash
python3 tools/drave.py analyser "Le chat dort."   # OK
python3 tools/drave.py evaluer                    # OK, 86,25 / 79,02 / 99,58
python3 tools/drave.py rejouer "Le chat dort."    # OK, rejeu identique
python3 tools/revue_documentation.py              # OK
bash tools/porte-tableaux.sh                      # OK
python3 tools/verifie_en_cours.py                 # OK (1 599 mots)
```
Installation documentée : `python3 -m venv .venv && source .venv/bin/activate && python3 -m pip install -e .` puis `drave --version`. Passe complète : `bash tools/toutes-les-portes.sh` (~5 h ; registre `work/portes-1125-05h00/registre.txt`, 91/3). Je ne l'ai pas lancée ; j'ai vérifié le registre.

**Q3 — État et chantiers actifs.** Source unique : `docs/pilotage/en-cours.md` (25/11 13:15). Deux sessions actives : **Coût** (`a977…`, coût DSH/professeur, règle 12) et **Listes** (`1fb7…`, A5/A6, Huffman, `liste-h`). Chantiers actifs : A6.2/A5, N2 + palier 1, B13 + J4, R0.7/tagger, Panini, L pragmatique, D livres. La roadmap ordonne : A6.2 le flux, N palier 1, B13, J4, S/L/D. La colonne « bloquant (ressource) » (`en-cours.md:77-84`) mélange chiffres et blocages : elle ne dit pas clairement ce qui est bloqué.

**Q4 — Première tâche.** **N4 — consigne courte**, sous-tâche « construire le jeu tenu à l'écart + le harnais d'évaluation » avant le SFT. C'est le seul item de la frontière calculée qui ne soit ni clos ni déjà dans une session active ; aucune arête dure ; la porte est écrite (≥ 80 % de consignes courtes non vues tenues, refus explicite, pas de fuite) ; l'échec connu 
… [4328 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** List workspace root and key files
- **T1** List docs and tools directories
- **T1** Run drave analyser command
- **T1** Run drave evaluer
- **T1** Run documentation review tool
- **T1** Show git state and recent commits
- **T1** Run tableaux documentation gate
- **T1** Check installed CLI, rejouer, tagger numbers
- **T1** Read reprise and docs README headers
- **T1** Compare stale gate counts in REPRISE
- **T1** Read REPRISE tail
- **T1** Locate stale numbers in REPRISE
- **T1** Check mtimes and git status for concurrent edits
- **T1** Inspect backlog dependency frontier
- **T1** Read backlog index
- **T1** Read dependency frontier section in detail
- **T1** Read A6.2 row context in dependency table
- **T1** Run backlog and state consistency checks
- **T1** Read A6.2 backlog sheet status
- **T1** Find frontier count statements
- **T1** Check statuses of frontier tasks
- **T1** Inspect pre-commit hook installation
- **T1** Check hook documentation and content
- **T1** Inspect product notice structure
- **T1** Check onboarding links to quickstart
- **T1** Test empty-text refusal code
- **T1** Run document budget check
- **T1** Get exact line numbers for contradiction evidence
- **T1** Read latest gate registry failures
- **T1** Locate latest gate registry and cited folder
- **T1** Read cited registry verdict
- **T1** Check commit conventions documentation

## 4. Mesures et résultats marquants

- **T1** `langue=fr script=Latn source=heuristique · 20 étiquettes · unités sémantiques=2 (61.5% du texte)`
- **T1** `POS         exactitude 86.25 %  (fermé 93.73 %, ouvert 79.18 %)`
- **T1** `SYNTAGMES   F1 79.02 %  (P 78.60 % / R 79.44 %)`
- **T1** `tête      F1 90.29 %  (P 92.61 % / R 88.08 %)`
- **T1** `vue linéaire (partition filtrer) F1 81.44 %  · attachement 93.72 % de couverture`
- **T1** `BASE RÉELLE (hand + reel, 452 phrases)  POS 88.91 % · F1 79.06 % · attachement 99.46 %`
- **T1** `ATTACHEMENT exact 99.58 % · couverture 99.58 % · exact sur span 100.00 % · top-k 98.74 %`
- **T1** `tête      couverture 100.00 % · top-k 99.16 %`
- **T1** `PRAGMATIQUE acte 99.67 % · négation 97.71 % · modalité 98.86 % · double sens 94.44 %`
- **T1** `FRACTION SÉMANTIQUE 54.76 %`
- **T1** `CONTRÔLE NÉGATIF cible exacte tirée au hasard 1.67 % (graine 0, 239 cibles)`
- **T1** `61924ddc8 GROS MODÈLES SPIKE — LE NORD 1,088B TOURNE (PPL 458, ZONES 23,6 %, 33 Ko/JETON), LE 618M FAIT 266, LE 140M 415 ; LE SPIKEGPT 216M RESTE LE MEILLEUR (201) ET LE 7B N'A PAS DE POIDS`
- **T1** `a4af2a5ee JOURNAL — SPIKEGPT-216M : 10,3 % DE SPIKES, 2 841 PAR JETON, 3 456 o DE FRAME, PPL 201 ; LE RÉFRACTAIRE EST DANS LE MODÈLE, LA QUALITÉ EST LE PRIX`
- **T1** `README.md:36:**Mesuré au 20/11** : POS **86,25 %** en français (**95,75 %** avec l'option `--tagger`),`
- **T1** `README.md:207:Avec l'option `--tagger` (l'API DeepSeek), le POS monte à **95,75 %** pour ~0,02 $ les 612 phrases.`
- **T1** `docs/produit/README.md:583:95,75 %** (**+9,5 pts**) ; sur le **réel 452**, **88,91 % → 95,00 %** (**+6,1 pts**) — le`
- **T1** `docs/produit/README.md:971:**86,25 % à 95,75 %** (**+9,5 pts**) ; sur le réel 452, de **88,91 % à 95,00 %** (**+6,1**).`
- **T1** `docs/pilotage/en-cours.md:80:| **B — l'intelligence** | **B13** | **B13 : 183/183, F1 0,7902, 238/239** ; le produit installable (roue, quickstart) ; le tagger 95,75 % ; D1–E2 ; le natif (le banc, la `
- **T1** `Le **KV l'applique** : à 8 k, **×1,93 / ×5,8** ([fiche](../../../reports/rapport-placement-kv-8k.md)).`
- **T1** `Le service tourne (69 octets, 611 ms) mais le SFT mémorise : 24/24 vus, 0/4 tenus. Sans tenue à l'écart, il n'y a pas d'assistant.`
- **T1** `≥ 80 % des instructions tenues sur des **consignes courtes non vues, sans document** ; refus explicite ; pas de fuite.`
- **T1** `| **B — l'intelligence** | **B13** | **B13 : 183/183, F1 0,7902, 238/239** ; le produit installable (roue, quickstart) ; le tagger 95,75 % ; D1–E2 ; le natif (le banc, la numpy) | **le palier 1** (le `
- **T1** `| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go lus `
- **T1** `| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (négatifs)** ; **R1.2-1024** `

