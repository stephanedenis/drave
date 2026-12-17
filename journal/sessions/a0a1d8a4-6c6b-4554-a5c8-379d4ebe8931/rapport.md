# Session a0a1d8a4 — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `a0a1d8a4-6c6b-4554-a5c8-379d4ebe8931` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 08:46 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 38 |
| Appels d'outils | 62 |
| Fichiers touchés | 5 |
| Commandes | 32 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~60 min : intégrer proprement un adaptateur N1Neural (q28) avec REPLI sur le N1 classique, sans casser le modèle à trois niveaux.  CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, backlog/ ; aucun git add/commit/ … [3832 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée … [4112 caractères tronqués]

*62 appels d'outils.* Actions notables :

- todo_write
- read
- bash — List neural artifacts, tests, and git status
- glob
- bash — Inspect checkpoints, datasets, and GPU state
- bash — Locate context validation in rsn_interface
- bash — Check torch environment and checkpoint presence
- bash — Inspect existing evals and checkpoint metadata
- bash — Read existing eval results and logs
- bash — Inspect native model class and natural corpus metadata
- bash — Read canonicaliser and RSNNatif assertion context code
- bash — Run baseline 3-level and holdout tests
- bash — Check RSN corps validation and known roles usage
- bash — Preview natural test sample
- … et 41 autres

**Synthèse produite :**

⏵ Synthèse finale de l'intégration N1Neural et des mesures

Mission terminée, aucun blocage. Résultat transmis à l'agent parent (`send_message`).

\## Fichiers

- **Créé** `tools/n1_neural_adapter.py`
  - `N1Neural(chemin_modele=None, device="cpu", langue="fr", max_octets=160, lot=16, degre=0.5, classique=None)` : chargement paresseux, aucun import `torch` avant usage réel, mode dégradé explicite (`mode_degrade`, `raison_degrade`, `erreur_chargement`) si checkpoint absent/illisible.
  - API compatible `N1Surface` : `encoder_texte(texte, source_id="")` (`""` → `"s0"`), `requete_texte`, `decoder`, `lire_canonique`, `empreinte` ; plus `encoder_texte_neurale`, `encoder_textes_lot`, `statistiques`.
  - Repli classique sur sortie vide, erreur de génération, `lire_compact` en échec ou aucune prédication valide ; `derniere_voie`, `compteurs`, `journal`.
  - Occurrences neutres `{type, role, forme, cible}` triées/dédoublonnées, contexte valide `{texte, span:[0,len], langue, version:"n1-neural", source_id}`, degré borné.
  - Greedy via `generer_greedy_lot`.
  - `construire_modele(chemin_modele=None, device="cpu", n1=None, **kwargs)` : `None` → modèle par défaut inchangé, chemin fourni → adaptateur ; CLI de démo.
- **Modifié additivement** `tools/modele_natif_3niveaux.py` : `ModeleNatif3Niveaux(n1=None)`, défaut `N1Surface()` inchangé (+3 lignes).
- **Créé** `tools/tests/test_n1_neural_adapter.py` : 8 tests sans GPU.
- **Créé** `work/n1-adapter/{mesurer.py, mesures_160.json, mesures_280.json, synthese.md}`.

\## Tests

- `test_modele_natif_3_niveaux.py` : **22/22 critères**, FONCTIONNEL.
- `test_modele_natif_3_niveaux_holdout.py` : **20/20** questions, **3/3** chaînes.
- `test_n1_neural_adapter.py` : **8/8** (python3 et `~/gpu-env/bin/python`).
- `test_n1_neural_rsn.py` : **6/6** (non modifié).

\## Mesures (checkpoint `q28_nat_grand_continue_mix_16000.pt`, GPU 0)

À `max_octets=160` (défaut adaptateur) :
- **Réel 61** : voies **61 neurale / 0 classique**, parse **61/61**, exact **9/61**, F1 **0,4308**, contexte valide 153/153.
- **Naturel 30** : voies **28 neurale / 2 classique**, parse **28/30**, exact neurale seule **2/28**, exact effectif 4/30, F1 neurale seule **0,2887**, F1 brut **0,2800**, contexte valide 101/101. Les 2 replis viennent de sorties tronquées en milieu d'UTF-8 → `lire_compact` échoue → classique.
- **Test réel court** : 3 phrases GPU, voie neurale, ~0,9–1,1 s/phrase.

À `max_octets=280` : réel 61 = exact 9/61, parse 61/61, F1 0,4308 (identique à l'é
… [527 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_adapter.py` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_natif_3niveaux.py` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py` | 1 | 6 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesurer.py` | 1 | 4 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/synthese.md` | 1 | 2 |

### Commandes exécutées (échantillon)

- **T1** List neural artifacts, tests, and git status
- **T1** Inspect checkpoints, datasets, and GPU state
- **T1** Locate context validation in rsn_interface
- **T1** Check torch environment and checkpoint presence
- **T1** Inspect existing evals and checkpoint metadata
- **T1** Read existing eval results and logs
- **T1** Inspect native model class and natural corpus metadata
- **T1** Read canonicaliser and RSNNatif assertion context code
- **T1** Run baseline 3-level and holdout tests
- **T1** Check RSN corps validation and known roles usage
- **T1** Preview natural test sample
- **T1** Check for empty fields in reference predications
- **T1** Inspect final eval chain script and timing
- **T1** Check active GPU processes before measurement
- **T1** Run new adapter tests and existing model tests
- **T1** Smoke test adapter CLI in degraded mode
- **T1** Rerun new adapter tests
- **T1** Rerun adapter tests after source_id fix
- **T1** Rerun adapter tests after empreinte fix
- **T1** Rerun adapter tests after sid fix
- **T1** Rerun adapter tests after chain variable fix
- **T1** Create measurement output directory
- **T1** Run GPU measurements with max_octets 160
- **T1** Inspect measurement loop for variable shadowing
- **T1** Number lines around measurement error
- **T1** Run GPU measurements with max_octets 160
- **T1** Rerun GPU measurements with corrected metrics
- **T1** Inspect measurement JSON details
- **T1** Run GPU measurements at max_octets 280 for comparison
- **T1** Run all relevant tests with both interpreters
- **T1** Inspect git status and diff of modified files
- **T1** Fix test filename typo in synthesis

## 4. Mesures et résultats marquants

- **T1** `> $LG/sft_q28_nat_grand_mix_lr1e4.log 2>&1 && log "sft q28_nat_grand_mix_lr1e4 ok" || log "sft q28_nat_grand_mix_lr1e4 KO"`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesurer.py", line 233, in <module>     main()     ~~~~^^   File "/home/stephane/Data

