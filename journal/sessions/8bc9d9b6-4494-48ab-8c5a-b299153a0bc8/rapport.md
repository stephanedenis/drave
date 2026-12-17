# Session 8bc9d9b6 — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `8bc9d9b6-4494-48ab-8c5a-b299153a0bc8` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 09:28 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 39 |
| Appels d'outils | 48 |
| Fichiers touchés | 3 |
| Commandes | 25 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~50 min : implémenter et exécuter la confirmation pré-enregistrée du critère palier 1 v4 (25 sorties, 5 nouvelles graines) sur q28 et les contrôles, et mesurer la partie A sur le checkpoint 142 M RoPE si possible, sans entraînement lourd.  CONTRAINTES ABSOLUES : ne touche jama … [4554 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée … [4834 caractères tronqués]

*48 appels d'outils.* Actions notables :

- bash — List palier1 reports, tools and checkpoints
- read
- bash — Inspect checkpoints, scripts, git status and GPU state
- bash — Inspect sidecars and checkpoint configs
- bash — Inspect NativeModel and Heuristique entry points
- bash — Check position keys, training scripts and v3 report
- bash — Verify resources and inspect grammar measurer
- bash — Check how mix1024-60k was trained and evaluated
- bash — Inspect repin analysis and porte N2
- bash — Inspect test style and v3 JSON schema
- bash — Read repin analysis output and N2 JSON
- bash — Check Python environments and test conventions
- bash — Check pytest availability and bloc imports
- bash — Check bloc imports and Heuristique under system python
- … et 18 autres

**Synthèse produite :**

⏵ Clôture : livrables v4, verdicts et limites

**Livrables créés**
- `tools/banc_palier1_critere_v4.py` (nouveau banc v4 : `--graines`, `--modeles`, `--device`, `--controles`, chargeur RoPE, sorties brutes hex/sha256/texte)
- `tools/tests/test_banc_palier1_v4.py` — 14 tests CPU, **14/14 OK** (unittest + pytest)
- `reports/palier1-critere-v4-confirmation.json` — sha256 `8895cab7…a07d`, 341 207 o
- `reports/rapport-palier1-critere-v4-confirmation.md`
- `work/palier1-v4/` : logs de confirmation, `repro-q28.json`, `reproductibilite.json`, `porte-n2-chantier.log`

**R1–R4 et décision A (25 sorties : 5 prompts × graines 2026/2718/31415/1618/4242)**

| modèle / contrôle | R1 UTF-8 | R2 V14 (min graine) | R3 boucles ; trigr max | R4 GV min | A v4 |
|---|---|---|---|---|---|
| q28_142m | ❌ 24/25 | ✅ 0,6786 (0,6111) | ❌ 2/25=8 % ; **4** | ✅ 4/5 | **refusé** (R1,R3) |
| 142m_rope_8k | ✅ 25/25 | ❌ 0,1139 (0,0717) | ❌ 13/25=52 % ; **60** | ✅ 4/5 | **refusé** (R2,R3) |
| palier1_73m | ❌ 23/25 | ✅ 0,6299 (0,5359) | ❌ 11/25=44 % ; 9 | ❌ 3/5 | **refusé** |
| reference_34m (absolu v3) | ✅ 25/25 | ❌ 0,0586 | ✅ 0/25 ; 1 | ✅ 5/5 | **refusé** (R2) |
| reference_34m_rope | ✅ 25/25 | ❌ 0,0920 | ✅ 0/25 ; 1 | ✅ 5/5 | **refusé** (R2) |
| contrôle aléatoire | ❌ 0/25 | ❌ 0,0000 | ✅ 0/25 ; 1 | ✅ 5/5 | **refusé** |
| contrôle unigramme | ❌ 0/25 | ❌ 0,0106 | ✅ 0/25 ; 1 | ✅ 5/5 | **refusé** |

**Décisions et points clés**
- **Aucun candidat ne passe A** ; falsification n° 3 de v4 déclenchée (q28 échoue sur les nouvelles graines, R1 troncature à 200 o + R3 trigramme 4 indépendant). Seuils non modifiés (JSON v4 `9c23e044…` vérifié).
- **B échoue** : re-vérifiée porte N2 mode chantier (code 1 attendu) → val **2,6835** (= val_bis), test 2,7368, permutation 2113,0265, manque **0,1835** à 2,5. **Palier 1 NON validé**.
- **Reproductibilité** : 2e exécution q28 indépendante → **25/25 sorties identiques octet pour octet**, décisions identiques.
- **Limite de chargeur** : `mix1024-60k.pt` (34 M) est un checkpoint **RoPE** (sidecar + `entrainer_rope.py`) chargé en absolu en v3/v4 ; au chargeur correct V14 = 0,0920 au lieu de 0,0586, mais refus R2 dans les deux cas — verdict inchangé, chiffres 34 M v3/v4 à corriger dans la documentation future.
- Aucun fichier protégé modifié, aucun git add/commit/push, aucun processus tué.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/banc_palier1_critere_v4.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_banc_palier1_v4.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-palier1-critere-v4-confirmation.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List palier1 reports, tools and checkpoints
- **T1** Inspect checkpoints, scripts, git status and GPU state
- **T1** Inspect sidecars and checkpoint configs
- **T1** Inspect NativeModel and Heuristique entry points
- **T1** Check position keys, training scripts and v3 report
- **T1** Verify resources and inspect grammar measurer
- **T1** Check how mix1024-60k was trained and evaluated
- **T1** Inspect repin analysis and porte N2
- **T1** Inspect test style and v3 JSON schema
- **T1** Read repin analysis output and N2 JSON
- **T1** Check Python environments and test conventions
- **T1** Check pytest availability and bloc imports
- **T1** Check bloc imports and Heuristique under system python
- **T1** Compute checkpoint and criterion hashes
- **T1** Run v4 bench CPU tests with unittest and pytest
- **T1** Verify metric parity and RoPE loader on GPU 1
- **T1** Run full v4 confirmation bench on GPU 1
- **T1** Summarize confirmation results and failure details
- **T1** Run q28 again for reproducibility check
- **T1** Extract hashes, failure lines and per-seed stats
- **T1** Compare runs and inject reproducibility into report JSON
- **T1** Run N2 gate in chantier mode on GPU 1
- **T1** Inject B verification and rerun CPU tests
- **T1** Check system date and JSON timestamps
- **T1** Validate deliverables and check git status

## 4. Mesures et résultats marquants

- **T1** `0, Quadro RTX 5000, 5386 MiB, 16384 MiB, 99 %`
- **T1** `1, Quadro RTX 5000, 4309 MiB, 16384 MiB, 99 %`
- **T1** `work/n2ac/chaine_prod1024_60k.sh:3:# De mix1024-30k, +30 000 pas → 491 Mo vus à 1 024 (552 Mo au total avec la base N2.ac).`
- **T1** `| [`palier1-critere-v3.json`](palier1-critere-v3.json) | les 3 modèles × 3 graines, les contrôles, les jugements |`
- **T1** `# De mix1024-30k, +30 000 pas → 491 Mo vus à 1 024 (552 Mo au total avec la base N2.ac).`
- **T1** `..............                                                           [100%]`

