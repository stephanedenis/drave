# I12/A302 — Verrou inter-processus du magasin de sessions

> **Ligne de roadmap** : I4.1 · **Mission** : A302 (I12) · **Date** : 2026-12-17 ·
> **Verdict** : ✅ **verrou `flock` + read-modify-write sûr** — 3 sous-processus réels,
> **12 sessions créées** (12 ids uniques), **12 événements**, **6 fermetures**, **6 sessions
> relues** après convergence, **0 perte silencieuse**, JSON sain, `0600`, aucun `.tmp.*`,
> codes de retour 0 ; attente sur verrou tenu démontrée ; refus nommés
> `SESSIONS_ILLISIBLE` sur snapshot corrompu et verrou impossible.

## Design

- **Verrou** : pour un magasin avec `chemin`, chaque opération prend le `threading.RLock`
  intra-processus puis un `fcntl.flock(fd, LOCK_EX)` exclusif sur `<sessions>.lock`
  (`O_CREAT | O_RDWR`, `fchmod 0600`). Le fichier de verrou est **persistant** (pas de
  `unlink`, sinon course d'inodes classique). Sans `chemin` (mémoire), seul le `RLock` est
  utilisé, aucun verrou fichier.
- **Read-modify-write** : sous les deux verrous, `_recharger()` relit et valide le snapshot
  disque (pure `_lire_snapshot()` puis affectation atomique de `_seq`/`_sessions`) avant
  d'appliquer l'opération, puis `_sauver()` écrit `<sessions>.tmp.<pid>` avec `flush` +
  `fsync`, `chmod 0600`, `os.replace` ; un `OSError` supprime le temporaire et rend un
  `Refus("SESSIONS_ILLISIBLE")`.
- **Robustesse** : snapshot corrompu à la construction → `Refus SESSIONS_ILLISIBLE` ;
  corruption après ouverture ou verrou non créable → enveloppe de refus nommée
  `SESSIONS_ILLISIBLE` (pas d'exception non rattrapée). Horloges injectables, TTL, borne,
  API et enveloppes inchangés ; l'expiration TTL persistée passe par le même chemin
  verrouillé.

## Preuves mesurées

- **Concurrence 3 processus** (`test_sessions_verrou_processus.py`, 0,69–0,70 s) :
  3 sous-processus créent chacun 4 sessions (interaction/exécuteur), émettent 2 événements
  par session d'interaction, ferment 2 sessions. Bilan : 12 créations / 12 ids uniques,
  12 événements attendus, 6 fermées, 6 relues sur le fichier (3 interaction avec 2
  événements chacune + 3 exécuteur), `seq = 12`, **pertes = 0** ; fichier JSON valide
  `0600`, verrou `0600`, aucun `.tmp.*`, stdout JSON et `rc = 0` pour les 3 processus.
- **Attente sur verrou** : un processus tient `flock` exclusif sur `sessions.json.lock`,
  un second tente une création (marqueur écrit avant l'appel) ; après 0,3 s le second est
  toujours bloqué, puis réussit après libération ; relecture neuve = 1 session.
- **Contrôles négatifs** : snapshot corrompu (avant/après ouverture) → `SESSIONS_ILLISIBLE`
  nommé ; `.lock` remplacé par un répertoire → `creer` et `lister` rendent
  `ok=false`, `refus.code=SESSIONS_ILLISIBLE`, sans crash.
- **Tests** : `test_sessions_verrou_processus` **3 tests, 0,70 s** ; les 6 suites demandées
  (`test_sessions_verrou_processus`, `test_sessions_persistance`,
  `test_fuzz_sessions_fichier`, `test_concurrence_sessions`, `test_api_ttl_quota`,
  `test_cli_sessions_typed`) : **26 tests, 6,44 s, OK** ; `bash tools/porte-i12.sh` :
  **verte** (2 tests + mesure I12, 9,25 s).

## Risques et limites

- **Test antérieur hors périmètre** : `test_sessions_concurrence_redemarrage.py` assert
  que le répertoire ne contient que `["sessions.json"]` ; le verrou persistant ajoute
  `sessions.json.lock` et fait échouer cette assertion (fichier non modifié, périmètre
  interdit). À mettre à jour lors d'une tâche autorisée.
- Le verrou est **local** (`flock` POSIX, pas de garantie NFS) et **sans délai d'attente** :
  un processus bloqué/figé bloque les autres (libération automatique à sa mort) ; toutes
  les sessions d'un même fichier sont sérialisées.
- Le `.lock` est créé même pour une première lecture sur fichier absent (verrou obligatoire
  avant relecture) ; la construction hors verrou lit le snapshot grâce au `replace` atomique.

## Fichiers

- [`tools/interactions/sessions.py`](../tools/interactions/sessions.py) — verrou fichier,
  relecture sous verrou, sauvegarde atomique avec nettoyage du temporaire.
- [`tools/tests/interactions/test_sessions_verrou_processus.py`](../tools/tests/interactions/test_sessions_verrou_processus.py)
  — 3 tests inter-processus/attente/contrôles négatifs.
- [`reports/rapport-i12-verrou-sessions.md`](rapport-i12-verrou-sessions.md) — ce rapport.
