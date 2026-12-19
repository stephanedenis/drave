# Session f9efb50d — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `f9efb50d-fe70-453e-866f-0e6a0bb8ada8` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 15:25 |
| Durée | 0.3 h |
| Tours | 1 |
| Messages | 35 |
| Appels d'outils | 63 |
| Fichiers touchés | 8 |
| Commandes | 28 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **45 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, ne lis aucun fichier > 80 lignes d'un coup (`grep -n`, `sed -n`), pas de gros JSON. CPU uniquement.  OBJECTIF (P0 de la suite immédiate, cf. `docs/theorie/blocs-fonctionnels.md` et `docs/implantation/plan-blocs-fpga.md`) : intégrer le champ optionnel `bloc_fonctionnel` da … [3698 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **45 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [3978 caractères tronqués]

*63 appels d'outils.* Actions notables :

- bash — List repo and key directories
- bash — Check file sizes and existing docs/homework
- bash — Locate block-related code and doc sizes
- bash — Read bloc_fonctionnel tool and its test
- bash — Find local DRVM models and Cargo setup
- bash — Read rest of bloc_fonctionnel.py
- bash — Read the two referenced docs
- bash — Read drvm.py header and validation
- bash — Read drvm.rs header and JSON parser
- bash — Read drvm.rs validation section 1
- bash — Read drvm.rs validation section 2
- bash — Read drvm.rs load and tests start
- bash — Read Rust test helpers and cases
- bash — Read end of Rust tests and drvm.py reader
- … et 37 autres

**Synthèse produite :**

⏵ Rapport final — P0 bloc_fonctionnel DRVM et A/B réel mesurés

1. **Fait — chiffres** : champ optionnel `bloc_fonctionnel` validé strictement Rust/Python ; A/B réel MLP 224→2304→224 (`base-propre.drvm`, bloc `b0`, SHA-256 `4577eb03…ffe880`) : écart max 3,1086e-15 ≤ 1e-4 ; médian 0,9914 ms matriciel vs 6,1891 ms natif (×6,24) ; 1 539 événements / 12 312 o natif vs 2 752 valeurs / 11 008 o dense.
2. **Fichiers — chemins** : `drave-core/src/drvm.rs`, `tools/drvm.py`, `tools/bloc_fonctionnel.py`, `tools/tests/test_bloc_fonctionnel.py`, `tools/tests/test_drvm_bloc_fonctionnel.py`, `tools/bloc_fonctionnel_ab.py`, `reports/rapport-bloc-fonctionnel-drvm.md`, `reports/bloc-fonctionnel-drvm.json`, `work/bloc-fonctionnel-drvm/` (pré-reg + logs).
3. **Mesure — commandes + résultats** : `cargo test --release` → 175 passed, 0 failed ; `pytest tools/tests/test_bloc_fonctionnel.py tools/tests/test_drvm_bloc_fonctionnel.py -q` → 14 passed, 30 subtests ; `python3 tools/bloc_fonctionnel.py --porte` → code 0 ; `python3 tools/bloc_fonctionnel_ab.py --repetitions 30 --tolerance 1e-4 --sortie-json reports/bloc-fonctionnel-drvm.json` → ok=True ; `drave --drvm-inspect work/n2h/base-propre.drvm` → 19 blocs, 126 tenseurs, 47259392 o.
4. **Contrôle négatif — ce qui échoue** : poids modifiés → écart 0,013369 > 1e-4 (matriciel et natif) ; entrée modifiée → écart 0,317081 > 1e-4 ; dimension dense 225≠224 → `ENTREE_DIMENSION:225!=224` ; événement indice 224 → `EVENEMENT_HORS_BORNE:224` ; profil inconnu → `PROFIL_INCONNU:inconnu` ; DRVM refuse `profil_actif` hors profils et `trace.interne=true`.
5. **Ce qui pourrait le rendre faux** : un seul MLP (FFN d'un bloc, pas le modèle complet) ; natif mesuré en Python/numpy par événement, pas un noyau Drave Rust/C ; mêmes poids f32 et accumulation float64 dans les deux profils (l'écart 3e-15 ne teste que l'ordre d'accumulation) ; mesure CPU ponctuelle sans contrôle de charge ; champ DRVM validé mais pas encore consommé par le moteur.
6. **Limites — non testé** : pas de GPU, pas d'énergie, pas de modèle complet ni d'attention ; validation du champ sur le fichier réel non testée car il ne porte pas le champ (validé sur manifestes synthétiques + validateur Python sur le champ réel) ; aucun noyau natif Rust/C exécuté pour le profil natif.
7. **Prochaine action** : exposer `bloc_fonctionnel` dans `Bloc` (Rust) et brancher le moteur sur le contrat (surface seule, trace DRVF surface/rejeu, refus des couches internes), puis étendre l'A/B à l'attention/mo
… [437 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/bloc-fonctionnel-drvm/preregistrement.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm.py` | 0 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/drvm.rs` | 0 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bloc_fonctionnel_ab.py` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bloc_fonctionnel.py` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_drvm_bloc_fonctionnel.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_bloc_fonctionnel.py` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-bloc-fonctionnel-drvm.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List repo and key directories
- **T1** Check file sizes and existing docs/homework
- **T1** Locate block-related code and doc sizes
- **T1** Read bloc_fonctionnel tool and its test
- **T1** Find local DRVM models and Cargo setup
- **T1** Read rest of bloc_fonctionnel.py
- **T1** Read the two referenced docs
- **T1** Read drvm.py header and validation
- **T1** Read drvm.rs header and JSON parser
- **T1** Read drvm.rs validation section 1
- **T1** Read drvm.rs validation section 2
- **T1** Read drvm.rs load and tests start
- **T1** Read Rust test helpers and cases
- **T1** Read end of Rust tests and drvm.py reader
- **T1** Inspect base-propre.drvm manifest without full validation
- **T1** List DRVM tests and read helpers
- **T1** Check model hash and toolchain availability
- **T1** Check working tree and related reports
- **T1** Create work directory for measurements
- **T1** Check Rust JSON boolean parsing
- **T1** Run Rust DRVM tests in release mode
- **T1** Rerun Rust tests and save log in work
- **T1** Run Python tests and POC gate
- **T1** Run A/B on real base-propre.drvm MLP
- **T1** Inspect drave CLI for DRVM validation command
- **T1** Build release binary and inspect real DRVM
- **T1** Verify JSON strictness and working tree scope
- **T1** Verify report header lines, logs and final tests

## 4. Mesures et résultats marquants

- **T1** `> **Résumé.** Plan de candidature et d'ordre des **blocs fonctionnels** qui bénéficieront du FPGA quand l'infrastructure A5.4 sera fonctionnelle. Ce n'est pas un engagement RTL : chaque bloc doit d'ab`
- **T1** `| **P2** | **Bloc dense 11 M (attention/projections) en profil matriciel dans un bloc fonctionnel** | résidence 11 M sur connes M20K, énergie, service déterministe ; l'attention est **84,4 %** des évé`
- **T1** `**Lecture.** Le FPGA des 4 cartes n'est **pas** un accélérateur de matrices dense généraliste (le GPU garde le débit dense) ; sa valeur est la **résidence**, l'**énergie**, le **déterminisme**, la **d`
- **T1** `| **J2 — bus** | P1 : codec `liste-h`/DRVF, compactage, worker de service ; rejouer les 16,6 Mo/128 jetons à 40 k tok/s | débit cible, rejeu identique, 0 perte | J1, P0 |`
- **T1** `| **J3 — modèle** | M1 fit 11 M (3,61 Mo quantifié / profil 3,25 Mo) ; M2/M3 simulateur et synthèse | fit ≤ 90 %, 110–177 MHz, énergie mesurée | J1/J2, M1 |`
- **T1** `- **Décision M1** : le point 11 M à fenêtre 512 quantifié (3,61 Mo) ne tient pas (104 % M20K) ; le profil d'inférence (fenêtre 256/KV int4, 3,25 Mo) tient (83 %) : à mesurer, pas à supposer.`
- **T1** `..............                             [100%]`
- **T1** `3	Verdict : oui — validation stricte Rust/Python verte, ancien manifeste inchangé, A/B réel équivalent (écart max 3,11e-15 ≤ tolérance 1e-4), matriciel 0,991 ms médian vs natif 6,189 ms (×6,24).`
- **T1** `5	Chiffre : écart max matriciel/natif 3,1086e-15 (tolérance 1e-4) ; temps médian 0,9914 ms (matriciel) contre 6,1891 ms (natif), rapport 6,24× ; 1 539 événements (12 312 o à 8 o/événement) contre 2 75`

