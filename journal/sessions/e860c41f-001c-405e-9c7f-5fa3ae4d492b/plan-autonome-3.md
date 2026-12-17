# Plan autonome — journée du 2026-12-17 (session e860c41f, Programme I)

Objectif : **atteindre le bout du plan Programme I avant 17 h 00 HNE** (I09/I12 clos ou bloqué externe nommé, durcissements finis, état/roadmap/fiches/commits à jour). Sous-agents en parallèle, territoires disjoints, aucun sous-agent ne commit ni ne touche `en-cours`/`roadmap`/`AGENTS.md`/`journal/`.

## Règles

1. Un sous-agent = fichiers autorisés explicites ; il rend diff + preuves (commandes/sorties) sans commit.
2. Le principal intègre, met à jour fiches/JSON/état/roadmap/backlog, lance portes, commite.
3. Jamais bloquer : un échec = diagnostic nommé + item suivant.
4. Ne pas toucher les fichiers de la session `5bfd42e1` (N/A/B/R, `tools/rsn_blocs.py`, `tools/n1_neural_rsn.py`, `work/`, `docs/pilotage/natif-plan.md`, `reports/rsn-blocs*`, `reports/README.md`).
5. `docs/pilotage/en-cours.md` ≤ 2 000 mots ; toute preuve committée a sa ligne d'état.

## Vagues du jour

| # | item | porteur | fichiers autorisés (écriture) | critère de sortie |
|---|---|---|---|---|
| **A301 ✅** | **I09 — drave-n0 entraîné (numpy) + A/B étendu + DRVM étendu** (livré 17/12, commit f26b560b3 ; négatif écrit) | sous-agent 1 | `tools/interactions/natif_multisurface.py`, `tools/interactions/drave_n0.py`, `tools/tests/interactions/test_i09_*.py`, `reports/rapport-i09-drave-n0.md`, `reports/i09-drave-n0.json` | vrai modèle entraîné déterministe (pas une référence), split tenu à l'écart, contrôles négatifs (étiquettes aléatoires/unigramme/permuté), A/B honnête 6 formats + actions, port N1/N2/N3, φ invariant, rejeu ; négatif écrit ou gain mesuré ; JSON/porte compatibles |
| **A302 ✅** | **I12 — verrou inter-processus sessions** (livré 17/12, commit b211e140e) | sous-agent 2 | `tools/interactions/sessions.py`, `tools/tests/interactions/test_sessions_verrou_processus.py`, `reports/rapport-i12-verrou-sessions.md` | 2 processus écrivent le même snapshot sans perte, relecture cohérente, mode 0600, aucun `.tmp.*`, refus nommés, tests sessions existants verts |
| **A303 ✅** | **I12 — comptes persistants/admin** (livré 17/12, commit 7137e611d) | sous-agent 3 | `tools/interfaces/comptes.py`, `tools/interfaces/serveur.py`, `tools/interfaces/console.py`, `tools/tests/interactions/test_comptes_*.py`, `reports/rapport-i12-comptes.md` | comptes persistants atomiques 0600 (rôles/permissions/révocation/rotation, secrets non divulgués), admin CLI/HTTP, compat `--jeton`/`--jetons-fichier`, tests |
| **A304 ✅** | **I12 — adaptateurs fichiers + OntoWave** (livré 17/12, commit adcd28cd2) | sous-agent 4 | `tools/interactions/adaptateur_fichiers.py`, `tools/interactions/adaptateur_ontowave.py`, `tools/tests/interactions/test_adaptateurs_*.py`, `reports/rapport-i12-adaptateurs-fichiers.md` | export/import fidèle du socle (mêmes ids/empreintes/décodage), refus des objets/dictionnaires inconnus/corrompus, vue OntoWave neutre sans logique métier, mesures volume/temps ; FUSE non installé nommé (lib runtime sans en-têtes/bindings) |
| **A305 ✅** | **File d'exécution durable** (I12, livré 17/12, commit 176bdd173) | principal | `tools/interactions/file_execution.py`, tests, rapport | file JSONL 0600 avec flock, enqueue/dequeue/ack/retry/audit, reprise après redémarrage, idempotence, refus nommés |
| **A306 ✅** | **Durcissements** : numpy optionnel, 2 actions maths, A296 fuzz surfaces, mTLS/CRL | principal + sous-agents ciblés | `tools/interactions/actions.py`, `tools/tests/interactions/test_*`, rapports | chaque durcissement mesuré/testé/committé ; numpy absent -> refus nommé ou dépendance déclarée ; 12/12 actions exécutables |
| **A307 ✅** | **Intégration, docs, portes, clôture** (560 tests, 13/13 portes I, 17/12) | principal | `reports/`, `docs/pilotage/*`, fiches I09/I12, roadmap I, en-cours, journal session | I09/I12 au statut final (clos ou bloqué externe nommé), 13+ portes I vertes, tests complets verts, revue docs/état/backlog/schémas/tableaux/journal, commits, clôture avant 17 h |

## Fichiers partagés réservés au principal

`docs/pilotage/en-cours.md`, `docs/pilotage/roadmap.md`, `docs/pilotage/plan-interactions.md`, `docs/pilotage/backlog/I09-*.md`, `docs/pilotage/backlog/I12-*.md`, `reports/rapport-i09-*.md` (intégration), `reports/rapport-i12-*.md` (intégration), `reports/rapport-vague2-*.md`, `journal/sessions/e860c41f-*/`.

## Clôture du 17/12 (09 h 35)

- ✅ **I09 clos** par le négatif : `drave-n0` MLP numpy entraîné (split 8/2/2, N1/N2 égalité 1,0, N3 0,1667 vs minimax 1,0, φ 12/12, contrôles négatifs, refus 5/5) ; `torch`/B13-T15 absents nommés.
- ✅ **I12 clos** : comptes persistants/admin, verrou inter-processus sessions, adaptateurs fichiers/OntoWave, FUSE noyau réel (ctypes/libfuse3), file d'exécution durable, mTLS/CRL, parcours intégral ; limites nommées (ABI FUSE x86_64, OntoWave cible externe, ACME, PBKDF2 10k).
- ✅ **Durcissements** : actions maths 12/12 exécutables, surfaces formats non UTF-8 refusées (A296), numpy optionnel (`DEPENDANCE_ABSENTE`).
- ✅ **Vérification** : **560 tests interaction verts**, 13/13 portes I, portes produit/jeux/bloc-maths, docs/backlog/schémas/tableaux/journal/en-cours verts ; arbre commité hors session `5bfd42e1`.
