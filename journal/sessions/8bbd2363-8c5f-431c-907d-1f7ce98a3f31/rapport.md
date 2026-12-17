# Session 8bbd2363 — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `8bbd2363-8c5f-431c-907d-1f7ce98a3f31` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 09:11 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 42 |
| Appels d'outils | 81 |
| Fichiers touchés | 9 |
| Commandes | 38 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~60 min : attaquer les deux restes N6.6f (« brancher le bloc preuve dans le moteur ; exécuter le chef v14 au lieu de l'instrument »), au moins le bloc `preuve` de bout en bout, avec mesures et tests.  CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cours.md, docs/pilo … [3964 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée … [4244 caractères tronqués]

*81 appels d'outils.* Actions notables :

- bash — List relevant files and reports
- read
- bash — Read format doc, porte script, and list tests
- bash — Search Rust main.rs for rsn entry points
- bash — Locate v14/chef/instrument reports
- bash — Inspect CIC verifier and corpus structure
- bash — Inspect RSN manifest validation in Rust/Python
- bash — Inspect Rust CLI rsn entry and crate config
- bash — Read chef v14 reports and locate N6.3b3
- bash — Read existing RSN tests and three-level gate
- bash — Search Rust CIC code and read preuve report
- bash — Read chef v14 3b, mots and mlp reports
- bash — Read CIC tests, check binaries and git status
- bash — Inspect CIC serialization and kernel code
- … et 58 autres

**Synthèse produite :**

⏵ Livrable N6.6f terminé : preuve Python branché, Rust refusé nommément, v14 audité, rapport envoyé

\## Résumé du diff
- **Modifiés** : `tools/rsn_blocs.py`, `tools/drvm_infere.py`, `tools/drvm.py`, `tools/porte-rsn.sh`, `drave-core/src/drvm.rs`, `drave-core/src/rsn_blocs.rs`.
- **Nouveaux** : `tools/tests/test_rsn_preuve.py`, `reports/rapport-rsn-preuve.md`, `reports/rsn-preuve.json`, `work/n6-6f-preuve/`.
- Aucun fichier interdit touché, aucun `git add/commit/push`.

\## Chiffres clés
- **Bloc `preuve` Python** : 42/42 parité verdict+code avec `bloc_preuve.py` (36 `accepte`, 6 `rejette`), 36/36 altérées rejetées, 42/42 rejeux identiques, 6/6 refus typés à parité, `PREUVE_CLE` code 3, coût moyen **4,384 ms**.
- **Composition `identite,flou,preuve`** (DUDH art. 1–3) : document RSN **inchangé** (`4cfe5c19…`, `47651c6e…`, `c3b41454…`), lié par `sha256` au verdict, 0,13–0,18 ms pour `preuve` ; **18/18 contrôles**.
- **Rust** : kind `preuve` déclarable ; exécution refusée nommément **`RSN_PREUVE_RUST`** (code 3) ; noyau CIC non porté → pas de parité octet sur `preuve`, plan précis en 5 étapes dans le rapport §4. `identite`/`flou` Rust inchangés.
- **Tests/portes** : `test_rsn_preuve.py` 7/7, `pytest` 38 passed, `porte-rsn.sh` **12 cas verte** (17,8 s), `porte-trois-niveaux.sh` verte (2,9 s), `cargo test --release` **168 passed**, mesure N6.6f existante **11/11** inchangée.

\## v14
Aucune intégration : le chef reste sous le lexique (MLP torch corr +0,088 / 0,0209 vs lexique +0,162 / 0,0262) et il manque checkpoint sérialisé, adaptateur fins-de-mots natif→degrés, calibration τ/inconnu et rôles/tokenisation du corps. Détail et artefacts dans `reports/rapport-rsn-preuve.md` §5.

\## Blocages
Aucun technique. Reste hors périmètre : mise à jour de `docs/implantation/format-rsn.md` §6–7 et de `reports/README.md` / `reports/INDEX.md`, puis commit.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_blocs.py` | 0 | 10 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm_infere.py` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm.py` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/drvm.rs` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/rsn_blocs.rs` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_rsn_preuve.py` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-rsn.sh` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n6-6f-preuve/mesurer.py` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-rsn-preuve.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List relevant files and reports
- **T1** Read format doc, porte script, and list tests
- **T1** Search Rust main.rs for rsn entry points
- **T1** Locate v14/chef/instrument reports
- **T1** Inspect CIC verifier and corpus structure
- **T1** Inspect RSN manifest validation in Rust/Python
- **T1** Inspect Rust CLI rsn entry and crate config
- **T1** Read chef v14 reports and locate N6.3b3
- **T1** Read existing RSN tests and three-level gate
- **T1** Search Rust CIC code and read preuve report
- **T1** Read chef v14 3b, mots and mlp reports
- **T1** Read CIC tests, check binaries and git status
- **T1** Inspect CIC serialization and kernel code
- **T1** Verify drvm_infere patched flow
- **T1** Smoke test Python preuve block integration
- **T1** Smoke test preuve CLI and composed execution
- **T1** Check pytest and locate Rust tests
- **T1** Test refusal, malformed, altered, and composed CLI
- **T1** Read Rust drvm RSN test block
- **T1** Run new preuve Python tests
- **T1** Build drave-core release binary
- **T1** Read tail of porte-rsn for adding preuve case
- **T1** Run drave-core Rust release test suite
- **T1** Run new preuve and RSN test suites
- **T1** Run porte-rsn gate with new preuve cases
- **T1** Run three-level gate for regression check
- **T1** Run existing N6.6f measure regression
- **T1** Inventory chef v14 tools, artifacts and JSON reports
- **T1** Inspect v14 scripts for saved model artifacts
- **T1** Inspect v14 reader and available lexique artifacts
- **T1** Inspect instrument decomposition interface
- **T1** Run preuve measurements and write JSON
- **T1** Inspect measured JSON values
- **T1** Rerun measurements with accurate block costs
- **T1** Verify remaining preuve refusal codes and date
- **T1** Rerun tests, measurements, and summarize diff
- **T1** Final check of JSON, diff scope, and forbidden files
- **T1** Fix new file permissions and rerun pytest suite

## 4. Mesures et résultats marquants

- **T1** `- Le coût des blocs est négligeable (0,1–0,2 ms par bloc sur 12–77 jetons) ; le coût du moteur`
- **T1** `2723:            // fenêtre est un bloc de 4 × 4 jetons fusionnés, soit 8 × 8 patchs.`
- **T1** `[30 000 paires](rapport-v14-francais-30k.md) : couverture 90 %, p = 0,010). La question de N6.3b :`
- **T1** `| chef | ACP 20 (62 % de variance) + ridge λ 10, fermé |`
- **T1** `1. **Le chef est au-dessus du hasard, à peine** : 0,0169 contre 0,0164, soit **+3 %** — et p = 0,317.`
- **T1** `split répété (5 folds) dirait si le +3 % est stable ; p = 0,317 dit déjà que non.`
- **T1** `> et la meilleure des quatre — elle ferme **87 %** de l'écart au lexique. **Aucune ne bat le lexique** :`
- **T1** `> **Contrôles négatifs** : permutation de l'appariement (100 × 4), hasard du retrieval (0,0164), et le`
- **T1** `**87 %** de l'écart au lexique (0,0190 / 0,0219). C'est la première lecture de l'état qui porte un`
- **T1** `**87 %** de l'écart au lexique — mais l'avantage sur `moyenne` est **dans le bruit** (le p = 0,040`
- **T1** `> une entrée malformée en la nommant, et coûte **4,27 ms** par preuve. C'est la **colonne M** du banc`
- **T1** `> vérificateur, pas du bloc ; et le coût (4,27 ms) est celui d'un fragment, pas d'une preuve réelle.`
- **T1** `| coût moyen par preuve | **4,27 ms** |`
- **T1** `| **coût** | 4,27 ms par preuve (mesuré, pas estimé) |`
- **T1** `4. **Le coût est celui d'un fragment.** 4,27 ms pour `eq(2,2)` ne dit rien d'une preuve de 10⁶`
- **T1** `> articles depuis les états **français** : **R² +0,390** (7 dhātu, ACP 16) et **+0,293** (ACP 6),`
- **T1** `La sonde N6.2 a montré que les 7 dhātu sont **décodables** dans `z` (R² +0,239, p 0,001, couche 30,`
- **T1** `> **Dispositif** : `tools/etats_mots.py` (l'état du natif à la fin de chaque mot, `X` 11 315 × 384) ;`
- **T1** `**dropout 0,2** et **arrêt précoce** (10 % du train en validation, patience 20) :`
- **T1** `approche (0,0209 / 0,0262 = 80 %).`
- **T1** `......................................                                   [100%]`
- **T1** `OK non-fuite : langue brute (100 %), normalisation langue=0, surface encore fuitée`
- **T1** `tools/etats_mots.py:10:SORTIE. `work/nuit-27-11/etats-mots.npz` : `X` (mots × 384), `offsets` (paires + 1), `Y` (paires × 14),`
- **T1** `SORTIE. `work/nuit-27-11/etats-mots.npz` : `X` (mots × 384), `offsets` (paires + 1), `Y` (paires × 14),`
- **T1** `parite 42/42 · alterees 36/36 · rejeux 42/42 · cout bloc 6.128 ms · controles 18/18`
- **T1** `parite 42/42 · alterees 36/36 · rejeux 42/42 · cout bloc 4.756 ms · controles 18/18`
- **T1** `parite 42/42 · alterees 36/36 · rejeux 42/42 · cout bloc 4.384 ms · controles 18/18`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : ok eq(2,2) accepte {  "schema": "drave.rsn-execution",  "version": 1,  "blocs": [   {    "id": "preuve",    "kind": "preuve"   }  ],  "preuve": {   "verdict": "accepte",   "code": "OK",   "rsn_valide"

