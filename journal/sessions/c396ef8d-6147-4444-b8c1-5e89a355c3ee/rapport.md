# Session c396ef8d — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `c396ef8d-6147-4444-b8c1-5e89a355c3ee` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 19:46 |
| Durée | 0.3 h |
| Tours | 1 |
| Messages | 29 |
| Appels d'outils | 36 |
| Fichiers touchés | 4 |
| Commandes | 20 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (GPU occupés ; ne charge pas de modèle).  OBJECTIF (suite R21, next action n° 3 de `reports/rapport-r21-gist.md` § 8 : « Plus de concurrents séparés  … [2806 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [3086 caractères tronqués]

*36 appels d'outils.* Actions notables :

- bash — List function definitions in r21_gist.py
- bash — Find section 8 of R21 report
- bash — Read first 80 lines of r21_gist.py
- bash — Read lines 81-180 of r21_gist.py
- bash — Read rest of r21_gist.py
- bash — Read report section 8 and dispositif
- bash — Inspect date and existing r21 test conventions
- bash — Check corpus and r21-gist JSON schema keys
- bash — Peek at r21-gist JSON structure
- bash — Inspect r21_entites.py structure
- bash — Read rest of r21_entites tests
- bash — Read preregistration example
- bash — Read unite implementation in r21_entites.py
- bash — Read modes mesure and main in r21_entites.py
- … et 22 autres

**Synthèse produite :**

⏵ Livrable R2.1 concurrents terminé, tests CPU verts

1. **Fait** — outil `tools/r21_concurrents.py` créé (import de `r21_gist.py` sans modification) ; `--unite` vérifie 30 documents, 7 bras, contrôles tous verts ; 8 tests CPU verts (1,3 s, sans torch) ; aucune mesure GPU.
2. **Fichiers** — `tools/r21_concurrents.py`, `tools/tests/test_r21_concurrents.py`, `reports/rapport-r21-concurrents.md`, `work/r21-concurrents/preregistrement.md` ; `reports/r21-concurrents.json` absent (réservé à `--mesure`).
3. **Mesure** — commande prête non lancée : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_concurrents.py --mesure --documents 30 --sections 12 --json reports/r21-concurrents.json` ; résultat CPU `--unite` : fait §2 30/30, positions 30/30, longueur constante 30/30, code cible absent `closed_book`/`wrong_gist` 30/30.
4. **Contrôle négatif** — `closed_book` et `wrong_gist` sans code cible sur 30/30 ; tests CPU : fait déplacé/absent, quasi-appariement absent, longueur asymétrique ou code cible injecté dans la question font échouer `--unite`.
5. **Ce qui pourrait le rendre faux** — documents synthétiques et codes saillants, positions corrélées au rang dans le document, longueur vérifiée en mots/caractères sans tokenizer, un seul modèle/graine/question, gist hérité tronqué à 900 caractères (doc27 sans fait dans le gist).
6. **Limites** — mesure GPU non lancée, aucun chiffre modèle, pas de tokenizer ni de contrôle de troncature réelle à 6144 jetons, pas de seconde graine ni de croisement `gist` × distance.
7. **Prochaine action** — lancer la commande GPU ci-dessus quand le GPU est libre, puis reporter les chiffres mesurés dans la fiche et le JSON.
8. **Diff d'état** — `R2.1 suite n° 3 : tools/r21_concurrents.py (bras adjacent/separes_d3/d6/d10 + gist/closed_book/wrong_gist, longueur constante) et tests CPU verts (8/8, --unite 30/30) ; pré-enregistrement écrit, mesure GPU Qwen2.5-3B non lancée.`
9. **Commit** — aucun (aucun `git add`).
10. **Blocage** — aucun (mesure GPU volontairement non lancée ici).

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py` | 1 | 7 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-concurrents/preregistrement.md` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_concurrents.py` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-concurrents.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List function definitions in r21_gist.py
- **T1** Find section 8 of R21 report
- **T1** Read first 80 lines of r21_gist.py
- **T1** Read lines 81-180 of r21_gist.py
- **T1** Read rest of r21_gist.py
- **T1** Read report section 8 and dispositif
- **T1** Inspect date and existing r21 test conventions
- **T1** Check corpus and r21-gist JSON schema keys
- **T1** Peek at r21-gist JSON structure
- **T1** Inspect r21_entites.py structure
- **T1** Read rest of r21_entites tests
- **T1** Read preregistration example
- **T1** Read unite implementation in r21_entites.py
- **T1** Read modes mesure and main in r21_entites.py
- **T1** Compile and run CPU --unite mode
- **T1** Inspect doc26/27 codes and collisions
- **T1** Re-run CPU --unite checks
- **T1** Run CPU unit tests for r21_concurrents
- **T1** Run tests and verify git status
- **T1** Verify unite output and file inventory

## 4. Mesures et résultats marquants

- **T1** `184:concurrents sont sous ses yeux, le modèle compare les qualificatifs. Le document entier : **10,0 %**.`
- **T1** `220:| le fait **seul**, sans concurrent | 486 | **94,4 %** |`
- **T1** `221:| le fait **loin** des concurrents, sans quasi-appariement | 860 | **83,4 %** |`
- **T1** `222:| le fait **proche** mais les concurrents **séparés** par des sections | 544 | **4,4 %** |`
- **T1** `225:Le modèle **sait** comparer les qualificatifs quand les concurrents sont sous ses yeux (98,3 %) ; il`
- **T1** `227:la présence des concurrents seule (98,3 % à 168) : c'est leur **séparation**.`
- **T1** `| documents | 30 × 12 sections, ~4 800 jetons | le fait est loin de la question |`
- **T1** `- **Contrôle négatif** : `closed_book` (question seule) et `wrong_table` (table d'un AUTRE document, donc sans le code cible) ; vérifié en `--unite` sur les 30 documents : le code cible est ABSENT des`
- **T1** `- **Critère de lecture** : résultat jugé actionable si `table` ≥ `gist` en réponses exactes ET ratio d'entrée `table/full2` très inférieur à 1, avec contrôles négatifs à ~0 % ; sinon, la table n'est p`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : [unite] 30 documents · 12 sections · 7 bras Positions attendues des quasi-appariements (fait en section 2) :   adjacent : section 2, adjacents au fait   separes_d3 : sections 3/4   separes_d6 : sectio

