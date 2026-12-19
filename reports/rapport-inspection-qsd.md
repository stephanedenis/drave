Objet : inspection locale de Quantitative Symbolic Dynamics (QSD) v0.13.0 (SophonticAI, Julian D. Michels)
Question : les affirmations du dépôt sont-elles vérifiables localement, et que réutiliser pour Drave ?
Verdict : affirmations principales vérifiées (16 tests, 55 obligations, build Lean 4 v4.32.2) ; réutilisation partielle, limitée par la réserve de brevets et l'absence de lien empirique avec Drave.
Date : 2026-12-19

- Chiffre : commit dd7cf3b93097a829739a71d1ccae90bcc66d1f68 (tag v0.13.0), 31 fichiers, 54 entrées, 55 obligations, 16 tests OK, Lean 8 jobs OK (6 modules), 0 sorry.
- Mesure : pytest 16 passed en 1,29 s ; audit registry/obligations ; lake build exit 0 en 33,31 s (recompilation à cache 0,16 s) ; logs sous work/qsd-inspection/.
- Dispositif : clone public dans work/qsd (shallow, tag v0.13.0), exécution Python hors dépôt (PYTHONDONTWRITEBYTECODE=1), elan/Lean locaux dans work/qsd-inspection/elan.
- Contrôle négatif : imposteur identité rejeté sur axis:polarity ; noyau neg saboté rejeté par AssertionError ; copie avec obligation omise (pol) passe à 54 obligations et laisse l'imposteur violer l'obligation retirée.
- Ce qui pourrait le rendre faux : README annonce 17 law forms alors que le schéma en compte 25 (23 utilisées) ; « 8 cibles » = 8 jobs Lake pour 6 modules ; aucune validation empirique/neuronale dans ce dépôt.

## 1. Cible, clone et licence

- URL : `https://github.com/SophonticAI/Quantitative-Symbolic-Dynamics.git` ; clone `--branch v0.13.0 --depth 1` dans `work/qsd`.
- Tags distants : un seul tag, `v0.13.0` (`work/qsd-inspection/remote-tags.log`).
- Commit : `dd7cf3b93097a829739a71d1ccae90bcc66d1f68`, date `2026-12-08T09:15:36+08:00`, sujet « Prepare standalone Quantitative Symbolic Dynamics release » (`commit.log`).
- Snapshot source : 31 fichiers suivis, 837 211 octets hors `.git`/`.lake` (263 056 octets pour `.git`, soit 1 100 267 octets source+git avant build) ; 18 868 lignes suivies : noyau Python 10 588 (8 fichiers), Lean 5 695 (6 fichiers), tests 1 468 (1 fichier), docs 436 (5 fichiers), exemple 89 (1 fichier), README 273, `sorts.json` 172.
- Arborescence : `docs/` (5 md), `examples/heuristic_null_pair.py`, `lean/` (lakefile, manifest, toolchain, `QSD.lean` + 5 modules `QSD/*.lean`), `qsd/` (8 `.py` + `sorts.json`), `tests/test_qsd_formalism.py`, `LICENSE`, `NOTICE`, `PROVENANCE.md`, `README.md`, `pyproject.toml`.
- Licence : duale. Partie I (README, PROVENANCE, docs, Lean, `qsd/sorts.json`) = CC-BY-4.0 **sans licence de brevets** ; Partie II (`qsd/*.py`, examples, tests, pyproject) = BSD 3-Clause avec **Clause 4 « Explicit Patent Reservation »** (tous droits de brevets réservés à Sophontic Inc.). `NOTICE` confirme. Fichiers de licence : `LICENSE` (65 lignes), `NOTICE` (7 lignes).
- Le dépôt cloné reste propre après inspection (`git status --porcelain` vide ; seul `lean/.lake/` non suivi, ignoré par `.gitignore`).

## 2. Vérification des affirmations README par le code

| Affirmation README | Observé localement | Statut |
| :--- | :--- | :--- |
| Lean 4, toolchain `v4.32.2`, 0 dépendance externe | 6 modules `.lean` (5 695 lignes), `lake-manifest.json` packages `[]`, build exit 0 | Vérifié |
| `0 sorry` | 0 occurrence de `sorry` dans les sources (commentaires inclus), 0 `admit`, 0 `axiom` déclaré, 0 `unsafe`, 0 `native_decide` (1 token `axiom` dans un commentaire `EpochI.lean:573`) | Vérifié |
| Noyau exact-rationnel Python sans dépendance | `pyproject.toml` dependencies `[]` ; imports AST uniquement stdlib (`fractions`, `dataclasses`, `itertools`, `json`, `pathlib`, `ast`, `hashlib`, `importlib`, `typing`, `builtins`) ; 254 occurrences de `Fraction` dans `qsd/*.py` ; 4 tokens `float` dans `epoch_i.py` | Vérifié (exact-rationnel là où numérique) |
| 21 opérateurs | `sorts.json` enum `operator` = 21 ; registre distinct = 21 | Vérifié |
| 54 facettes / entrées | `validate_registry()` : 54 entrées (53 `claim_bearing`, 1 `baseline_only`), 54 clés et 54 facettes distinctes | Vérifié |
| 33 axes de contraste | `verify_registry_necessity_and_impostor_separation().axis_count == 33` | Vérifié |
| 55 obligations | 55 = 33 axes + 21 invariantes + 1 relation (`sup` SupportTransition) | Vérifié |
| Tous noyaux vrais / imposteurs séparés | `all_true_kernels_pass == True`, `all_impostors_separated == True`, `compositional_xor_requires_product_grid == True`, 55/55 entrées avec `passes_when_omitted` et `refuted_when_retained` vrais | Vérifié |
| Schéma `v13` : 22 carriers, 33 axes, 17 law forms | 22 carriers dans `value_type` (17 carriers distincts utilisés dans le registre) ; 33 axes dérivés ; **25 law forms dans `law_form`**, 23 utilisées dans les entrées, 22 dans `OPERATOR_LAW_FORMS` | **Écart doc** : « 17 law forms » non retrouvé ; 17 = carriers utilisés |
| « 8/8 Build Targets » | Lake affiche `Build completed successfully (8 jobs).` ; lakefile déclare 6 racines, 6 modules `.lean`, 6 `.olean` produits | Vérifié pour le compteur de jobs ; pas 8 modules |
| Grilles `FLIP / HOLD / TRANSFER` | `FLIP`/`TRANSFER` absents du code Python (mention README seulement) ; `derive_grid`/`Cell`/`grid_sha256` et dispositions `operative_MOVE`/`law_required_HOLD` + relation `MOVE`/`HOLD` présents | Vocabulaire README, API différente |

Champs exacts du rapport d'obligations (`ImpostorSeparationReport`, `qsd/cells.py`) : `operators_verified` (21), `axis_count` (33), `invariance_count` (21), `relation_count` (1), `total_obligations_verified` (55), `entries` (55, champs `operator`, `obligation_kind`, `obligation_id`, `impostor_name`, `passes_when_omitted`, `refuted_when_retained`), `all_true_kernels_pass`, `all_impostors_separated`, `compositional_xor_requires_product_grid`. Le champ exact `every_omission_breaks` n'existe pas ; l'équivalent mesuré est 55/55 entrées avec `passes_when_omitted=True` et `refuted_when_retained=True`.

## 3. Tests Python et audit registry

- Commande : `cd work/qsd && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 -m pytest -q -p no:cacheprovider` (Python 3.13.18, pytest 9.1.1). Résultat : **16 passed, 0 failed en 1,29 s** (paroi 1,93 s), exit 0 (`pytest.log`). Aucun cache/`__pycache__` écrit dans le dépôt. Tests couvrant Quickstart README, synchro schéma, 55 obligations, 14 opérateurs Epoch I, clauses B1–B8, 7 obligations Weave, extension/transduction, dispositions de fibres et stabilité `q`.
- Commande audit : `cd work/qsd-inspection && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=../qsd python3 audit_qsd.py` → exit 0 (`audit.json`).
- `validate_registry()` : 54 entrées ; 21 opérateurs ; carriers 17 distincts ; statuts `integrated` 53 + `baseline_only` 1. `sorts.json` : 22 `value_type`, 21 `operator`, 25 `law_form`, 41 `factor`, 5 `support_strength`.
- `verify_registry_necessity_and_impostor_separation()` : total 55 ; répartition par type 33 `contrast_axis`, 21 `invariance`, 1 `relation` ; par opérateur : `Cl` 4, `cpl` 6, `saddle` 5, `cgr` 5, `sat` 4, `inv` 3, `compare` 3, autres 1–2 (somme 55) ; `all_true_kernels_pass=true`, `all_impostors_separated=true`, `compositional_xor_requires_product_grid=true`.

## 4. Contrôle négatif reproductible

Script `work/qsd-inspection/negative_controls.py` (chaque essai isolé dans un sous-processus avec `PYTHONPATH` pointant sur la copie ; sortie `negative_controls.json`, journal `negative_controls.log`). Copies modifiées uniquement sous `work/qsd-inspection/` ; le dépôt `work/qsd` n'est pas modifié.

1. Imposteur nommé d'origine (`neg`, cible `axis:polarity`) : `identity_polarity_noop` (`lambda a: a`) donne `{"axis:polarity": false, "invariance:neg_involution_law": true}` → `passes_others=true`, `refuted_on_target=true`.
2. Noyau saboté sur copie `tamper_kernel/` : remplacement du noyau `neg` par l'identité dans le harness ; `verify_registry_necessity_and_impostor_separation()` lève `AssertionError: Reference kernel for 'neg' failed its own obligation 'axis:polarity'`. La vérification rejette bien un noyau non conforme.
3. Obligation omise sur copie `tamper_omission/` : retrait de `axis:policy_partition` de `pol` (axes + check + imposteur). Le garde d'import « Unaccounted empty-axis operator(s) » a dû être désarmé dans la copie pour simuler l'omission. Le vérificateur retourne alors 54 obligations, `all_true_kernels_pass=true`, `all_impostors_separated=true`, 21 opérateurs : l'imposteur retiré (`closed_world_only_policy`) passe tous les contrôles restants de `pol` (aucun) tout en violant l'obligation retirée. Sur le registre original, ce même imposteur échoue `axis:policy_partition` (`passes_others=true`, `refuted_on_target=true`).
4. Observation : une première tentative d'omission de `axis:polarity` sur `neg` échoue en plus sur le témoin XOR interne (`KeyError: 'polarity'`), autre garde intégré.

## 5. Build Lean 4 réel

- Installation locale : elan dans `work/qsd-inspection/elan` (2 944 349 183 octets ≈ 2,8 Gio), `HOME` local `work/qsd-inspection/home`, `--no-modify-path`, aucun `~/.elan`. Toolchain épinglée lue dans `lean/lean-toolchain` : `leanprover/lean4:v4.32.2`, téléchargée par elan au premier build (`releases.lean-lang.org/.../lean-4.32.2-linux.tar.zst`).
- Commande : `cd work/qsd/lean && ELAN_HOME=... PATH=... lake build`.
- Premier build : **exit 0**, `Build completed successfully (8 jobs).`, paroi **33,31 s** (téléchargement/installation de la toolchain inclus), user 38,11 s, sys 7,37 s, max RSS 845 752 Ko. Temps par module dans le log : `QSD.ExtensionCalculus` 3,0 s, `QSD.Carriers` 3,3 s, `QSD.EpochI` 3,6 s, `QSD.Weave` 1,2 s, `QSD.EpochII` 5,1 s, `QSD` 365 ms. 0 avertissement. Journal `work/qsd-inspection/lean-build.log`.
- Rebuild à cache : `lake build` exit 0, `Build completed successfully (8 jobs).`, paroi **0,16 s** (`lean-build-cached.log`).
- Version réelle : `Lean (version 4.32.2, x86_64-unknown-linux-gnu, commit f3b06c705e6c85f5314019d5d3baab0fec5b580c, Release)` (`lean-version.log`).
- Artefacts : 6 `.olean` dans `lean/.lake/build/lib/lean/` (`QSD.olean` + 5 modules `QSD/`), 12 Mo pour `lean/.lake/` (11 975 726 octets), ignoré par git. `grep -R "sorry" lean` (hors `.lake`) : aucune occurrence ; 0 déclaration d'axiome, 0 `admit`/`unsafe`/`native_decide`/`implemented_by`.
- Écart de libellé : Lake compte 8 jobs mais le lakefile déclare 6 racines et 6 modules `.lean` produisent 6 `.olean`. `lean/lake-manifest.json` : `packages: []`.

## 6. Réutilisabilité pour Drave

### Ce qui est concrètement réutilisable

- **Séparation imposteurs/obligations comme portes à témoins** (`qsd/cells.py`) : 55 obligations pour 21 opérateurs, chacune avec un imposteur nommé qui passe les autres contrôles et échoue la cible. C'est le patron le plus directement transposable aux portes Drave (Python/Rust) : une porte = noyau vrai + témoin + imposteur explicite + flags `passes_when_omitted`/`refuted_when_retained`.
- **Grilles de contraste et dispositions** (`ContrastAxis`, `derive_grid`, `Cell`, `grid_sha256`, `CONTRAST_FIBER_DISPOSITION_RULES`) : 33 axes, cellules `(generation, values)` et pin SHA-256 déterministe ; dispositions `operative_MOVE`, `law_required_HOLD`, couverture/non-comparabilité. Utile pour une grille FLIP/HOLD/TRANSFER côté Drave, sachant que `FLIP`/`TRANSFER` ne sont pas des constantes du code et que `HOLD`/`MOVE` viennent de `SupportTransition`.
- **Noyau exact-rationnel sans dépendance** (`qsd/epoch_i.py`, `pointer_action.py`, `transduction.py`, `cells.py`) : 0 dépendance externe, 254 usages de `Fraction`, évaluateurs déterministes (`transduce`, `guarded_or_rescue`, `support_transition`, etc.) ; utile comme référence de calculs rationnels exacts et de tests.
- **Calcul d'extension et Weave** (`qsd/extension_calculus.py`, `qsd/weave.py`, docs et Lean associés) : posets de dépendance, presheaf de réalisations, sibling exchange, contrats de ports P1–P4 et composition cross-epoch ; modèle possible d'ordonnancement/composition de modules Drave, mais sémantique riche et éloignée du bus d'événements neural.
- **Preuves Lean 4 sans dépendance** (`lean/QSD/*.lean`, 6 modules, 5 695 lignes) : build local reproductible en 33 s avec toolchain téléchargée (0,16 s à cache), 0 sorry ; gabarits possibles pour `QRat`, ensembles finis, matrices et théorèmes de composition, à garder comme référence optionnelle hors build Drave.

### Frictions

- **Réserve de brevets / licence** : CC-BY-4.0 sans licence de brevets pour la prose/Lean/schéma ; BSD-3-Clause avec Clause 4 réservant explicitement tous droits de brevets à Sophontic Inc. pour le Python/tests. Toute copie de code doit passer par une validation juridique/attribution ; préférer une réimplémentation propre des idées génériques (obligation+imposteur, grille, SHA-256).
- **Périmètre mathématique très large** : 14 opérateurs Epoch I (logique, argumentation, contraintes) + 7 Epoch II (cybernétique multi-agents, pointeurs/Levin, coarse-graining), soit un vocabulaire hétérogène sans lien direct avec le modèle neural ou le raisonnement latent de Drave.
- **Absence de lien empirique** : dépôt purement mathématique, 0 corpus NLP/checkpoint ; l'étude 124M (`SophonticAI/Geometric-Reasoner-124M`) est externe et non inspectée. **Validité formelle ≠ performance empirique** : les 55 obligations et le build Lean ne mesurent aucune performance ni fidélité neuronale.
- **Intégration Python/Rust** : code Python uniquement (stdlib), pas de Rust ; API large (`__all__` = 298 exports) et schéma v13 dense ; les portes Drave devront réécrire/porter et retester.
- **Taille du corpus** : dépôt source petit (31 fichiers, 18 868 lignes suivies) mais dense (10 588 lignes Python noyau, 5 695 Lean, 1 468 tests) ; aucun corpus empirique à réutiliser.

### Recommandation

Réutilisation **sélective comme patron de conception et gabarit de preuve**, pas comme dépendance directe : (1) reprendre le schéma obligation+imposteur dans les portes Python/Rust de Drave via réimplémentation propre et attribution ; (2) prototyper grilles de contraste + pins SHA-256 en s'inspirant de `derive_grid`/`grid_sha256` ; (3) garder les preuves Lean comme référence optionnelle hors build Drave ; (4) faire relire la licence/réserve de brevets avant toute copie ; (5) ne pas invoquer QSD comme validation empirique du modèle Drave.

## 7. Limites et non-testé

- Pas d'audit sémantique exhaustif des 5 695 lignes Lean ni de `#print axioms` par théorème : seuls le build, l'absence de tokens interdits et l'absence de déclaration d'axiome ont été vérifiés.
- Pas de vérification d'une correspondance formelle entre les 55 obligations Python et les théorèmes Lean.
- Pas de fuzzing ni de test aléatoire massif au-delà des 16 tests fournis et des contrôles négatifs ciblés.
- Dépôt compagnon `Geometric-Reasoner-124M` non cloné/inspecté (hors périmètre).
- Pas de mesure de performance des évaluateurs au-delà de la durée des tests (1,29 s).
- Le premier chronométrage Lean (33,31 s) inclut le téléchargement/installation de la toolchain ; le rebuild à cache est de 0,16 s.
- Clone shallow (`--depth 1`) : pas d'historique complet ni de comparaison aux autres versions/tags (un seul tag `v0.13.0` distant).

## 8. Artefacts et conformité

- Clone : `work/qsd/` (sources intactes, `git status` propre ; `lean/.lake/` ignoré).
- Mesures/logs : `work/qsd-inspection/` — `clone.log`, `remote-tags.log`, `commit.log`, `tracked-files.txt`, `source-files.txt`, `pytest.log`, `audit_qsd.py`, `audit.json`, `audit.stdout`, `negative_controls.py`, `negative_controls.json`, `negative_controls.log`, `tamper_kernel/`, `tamper_omission/`, `elan/`, `elan-install.log`, `lean-build.log`, `lean-build-cached.log`, `lean-version.log`, `example.log`, `make_report_json.py`.
- Livrables : `reports/rapport-inspection-qsd.md`, `reports/inspection-qsd.json` (JSON strict validé avec `parse_constant` rejetant NaN/Infinity, 22 235 octets).
- Aucun fichier existant de Drave modifié, aucun `git add`, aucun commit, aucune écriture dans `en-cours`/`roadmap`/`AGENTS`/`journal`. Tous les téléchargements/outils sont sous `work/`. Blocage : aucun.

