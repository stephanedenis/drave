# Rapport I12 — adaptateur FUSE noyau minimal (lecture seule)

**Mission A308 · ligne I12 · dépôt Qtrinet, branche s/v7, session e860c41f.**
Fichiers créés uniquement : `tools/interactions/adaptateur_fuse.py`,
`tools/tests/interactions/test_adaptateur_fuse.py`, `reports/rapport-i12-fuse.md`.
Aucun autre fichier modifié, aucun commit.

## Résultat

**Montage noyau réel : OUI.** Le socle est exposé en lecture seule via FUSE3 sur
un point de montage réel, sans en-têtes `fuse3` installés (`/usr/include/fuse3`
absent, `pkg-config fuse3` absent) : `ctypes` dialogue directement avec
`/usr/lib64/libfuse3.so.4` (SONAME `libfuse3.so.4`, version 3.18.3) en
redéclarant localement l'ABI minimale (`struct fuse_operations` jusqu'à `lseek`,
`struct stat` glibc Linux x86_64, signatures des callbacks). Les callbacks
`getattr/readdir/open/read` servent l'arbre exporté par
`adaptateur_fichiers.exporter` (mêmes octets, ids, empreintes et décodage),
chargé en mémoire.

API : `monter(socle, point_montage, timeout=5.0, libfuse=None) -> Montage`
(`demonter()`/`fermer()`, contexte `with`, idempotent) ; `probe()` et
`mesurer()` ; codes nommés `FUSE_INDISPONIBLE` (prérequis absents) et
`FUSE_NON_SUPPORTE` (échec/timeout/point invalide/ABI), levés en `Refus` avec
preuve textuelle.

## Preuves et chiffres

Environnement sondé (preuve exacte de `probe()`) :
`libfuse3 chargée : /usr/lib64/libfuse3.so.4 ; /dev/fuse ouvrable en O_RDWR ;
fusermount : /usr/bin/fusermount3 ; architecture : x86_64`.

Mesure `mesurer()` (4 textes, 4 objets) :

| grandeur | valeur |
|---|---|
| montage | oui, `code: null` |
| racine montée | `dictionnaire.json`, `index.json`, `objets` |
| objets | 4 |
| fichiers lus | 16 (`4 fichiers × 4 objets`), 2 623 octets |
| fidélité `texte.txt` == texte décodé | 4/4 |
| `index.json` valide | oui (`drave.adaptateur.fichiers.index`) |
| temps de montage | 97,6 ms |
| temps de lecture (16 fichiers + index/dico) | 4,36 ms |
| temps de démontage | 23,9 ms |
| démontage | `fusermount3 -u` rc=0, `residuel: false` |
| montages/processus/temp résiduels | 0 (`/proc/self/mountinfo`, `/tmp`) |

Dans les tests, les 4 fichiers de chaque objet et `index.json`/`dictionnaire.json`
sont comparés **octet pour octet** à un export de référence
`adaptateur_fichiers.exporter` ; `texte.txt` est comparé au décodage
`socle.decoder` pour les 10 textes.

## Contrôles négatifs

- Fichier inconnu (`/inconnu.txt`, `/objets/<sha inconnu>/texte.txt`,
  `os.listdir` d'un objet inconnu) → `ENOENT` (2), `FileNotFoundError`.
- Écriture sur fichier existant (`texte.txt`) → `EROFS` (30).
- Création de fichier (`/nouveau.txt`) → `EROFS` (30).
- Suppression (`unlink`), création de dossier (`mkdir`), renommage (`rename`)
  → `EROFS` (30), contenu inchangé après refus.
- `probe(libfuse="/chemin/inexistant/...")` → `disponible: false`,
  `code: FUSE_INDISPONIBLE`, preuve nommée ; `monter(..., libfuse=...)` lève
  `Refus(FUSE_INDISPONIBLE)` sans montage ni processus.
- Point de montage absent ou déjà monté, `timeout <= 0` → `Refus(FUSE_NON_SUPPORTE)`
  borné (< 1 s), sans montage résiduel.
- Démontage idempotent : second appel retourne `ok`, aucun montage résiduel.

## Limites

- ABI redéclarée pour **Linux x86_64 / glibc** seulement (probe renvoie
  `FUSE_NON_SUPPORTE` sur une autre architecture) ; en-têtes fuse3 absents donc
  pas de vérification de dérive d'ABI à la compilation.
- Seul **libfuse3** est piloté (SONAME `libfuse3.so.4`/`.so.3`) ; `libfuse.so.2`
  n'est pas utilisé. Le helper `fusermount3`/`fusermount` setuid est requis.
- Le contenu provient d'un export temporaire déterministe
  (`adaptateur_fichiers.exporter`) détruit au démontage : ce n'est pas une
  source de vérité, seulement une surface en lecture seule ; les mutations
  sont refusées (`EROFS`), aucune réparation/écriture n'est possible.
- Un sous-processus Python `--servir` porte la boucle FUSE ; le démontage est
  borné (`fusermount3 -u`, puis `-z`, puis `terminate`/`kill` après timeout).
- Modes exposés fixes (`0555` dossiers, `0444` fichiers) ; horodatages figés au
  chargement.

## Ce qui pourrait être faux

- Si `libfuse3` change d'ABI majeure (ordre/taille de `struct fuse_operations`
  ou `struct stat`), le montage pourrait échouer ou mal lire : le probe et les
  tests comparant octet pour octet sont le garde-fou ; un échec de montage
  donne `FUSE_NON_SUPPORTE` avec le log du sous-processus.
- Si `fusermount3` n'est plus setuid ou si `/dev/fuse` est révoqué, le probe
  nomme `FUSE_INDISPONIBLE`/`FUSE_NON_SUPPORTE` et les tests vérifient ce
  comportement nommé sans hang (branche prévue dans
  `test_montage_reel_ou_nomme`).
- Si l'export temporaire diffère de `adaptateur_fichiers` (modification futur de
  ce module), les octets servis suivraient ce module ; le test de comparaison
  octet pour octet le détecterait.
- La mesure de temps dépend de la machine ; elle borne surtout le timeout et
  l'absence de blocage, pas une performance FUSE.

## Tests et porte

- `python3 -m unittest tools.tests.interactions.test_adaptateur_fuse -v` :
  **5 tests, OK, 0,283 s** (temps réel 0,402 s).
- `bash tools/porte-i12.sh` : **porte I12 verte** (code 0 ; sessions, tests I12
  2/2, jeton 5/5, quota 4/4, sessions 11/11, persistance 5/5, TTL 2/2, TLS 3/3).

## 17/12 — Portabilité de l'adaptateur FUSE (mission A312)

Fichiers modifiés uniquement : `tools/interactions/adaptateur_fuse.py`,
`tools/tests/interactions/test_adaptateur_fuse.py`, `reports/rapport-i12-fuse.md`.
Aucun autre fichier touché, aucun commit.

### Améliorations

- **Recherche libfuse3 portable et prouvée** : priorité à un chemin explicite
  (`probe(libfuse=...)` puis `DRAVE_LIBFUSE3`, exclusif : un chemin invalide
  refuse sans retomber sur une autre bibliothèque), puis
  `ctypes.util.find_library("fuse3")`, puis candidats multi-chemins
  (`/usr/lib64`, `/usr/lib/x86_64-linux-gnu`, `/lib/x86_64-linux-gnu`,
  `/lib64`, `/usr/local/lib`, `/usr/lib`, `/lib` × `libfuse3.so.4`/`.3`/`.so`).
  Chaque candidat testé est consigné (`chemins_testes`: candidat, ok, erreur) et
  chaque échec apparaît dans `preuve`.
- **Variables d'environnement** : `DRAVE_LIBFUSE3` (bibliothèque explicite),
  `DRAVE_FUSERMOUNT` (helper de démontage explicite, prioritaire et exclusif),
  `DRAVE_FUSE_DEV` (périphérique FUSE, défaut `/dev/fuse`). Valeur vide, chemin
  absent, non exécutable ou répertoire → refus nommé, jamais de crash.
- **Diagnostic `probe()` enrichi** : `os`, `machine`, `libfuse`,
  `libfuse_version` (lisible via `fuse_version()`, ici `3.18`), `dev_fuse`,
  `dev_fuse_chemin`, `acces_dev_fuse`, `fusermount`, `chemins_testes`, `preuve`.
- **Refus nommés** : lib absente/invalide ou `/dev/fuse`/`fusermount` absents →
  `FUSE_INDISPONIBLE` ; architecture non `x86_64` → `FUSE_NON_SUPPORTE` avec
  message explicite « ABI struct stat non fournie pour l'architecture <arch>
  (seulement Linux x86_64 glibc) », sans montage ni temporaire résiduel.

Sonde réelle mesurée (branche s/v7, x86_64) :
`libfuse3.so.4` (source `find_library('fuse3')`, version `3.18`),
`/dev/fuse` ouvrable en `O_RDWR`, `fusermount3=/usr/bin/fusermount3`,
`os=Linux 7.3.0-1-default`, `machine=x86_64`, `disponible=true`, `code=null`.

### Preuves tests

- `python3 -m unittest tools.tests.interactions.test_adaptateur_fuse -v` :
  **11 tests, OK, 0,426 s** (5 tests existants dont montage noyau réel +
  démontage propre + idempotence, et 6 nouveaux tests de portabilité).
- Nouveaux tests : `probe` enrichi et `chemins_testes` ; candidats multi-chemins
  et priorité env/argument ; env `DRAVE_LIBFUSE3` absent, répertoire, fichier non
  ELF, vide → `FUSE_INDISPONIBLE` + preuve, argument valide prioritaire sur env
  invalide ; `DRAVE_FUSERMOUNT` absent/non exécutable/vide et `DRAVE_FUSE_DEV`
  absent/vide → `FUSE_INDISPONIBLE` ; architecture `aarch64` simulée →
  `FUSE_NON_SUPPORTE` avec message ABI ; tous candidats en échec → preuve de
  chaque échec. Aucun montage résiduel (`_est_monte` faux, aucun processus
  `--servir` résiduel, `dossier_export` supprimé).
- `bash tools/porte-i12.sh` : **porte I12 verte** (code 0 ; sessions, tests I12
  2/2, jeton 5/5, quota 4/4, sessions 11/11, persistance 5/5, TTL 2/2, TLS 3/3).

### Limites restantes

- ABI `struct stat` / `struct fuse_operations` **redéclarée en ctypes pour Linux
  x86_64 / glibc seulement** ; pas d'en-têtes `fuse3` installés, donc aucune
  vérification de dérive d'ABI à la compilation (garde-fous : probe, échec nommé,
  tests octet pour octet).
- Seule **libfuse3** est pilotée (`libfuse3.so.4`/`.3`) ; `libfuse2`
  (`libfuse.so.2`/`fusermount` v2) n'est pas pilotée.
- La détection de version via `fuse_version()` donne `majeur.mineur` (`3.18`) ;
  le correctif n'est lu que si le chemin réel de la bibliothèque est résolu.
- Le helper `fusermount3`/`fusermount` setuid et l'ouverture de `/dev/fuse`
  restent des prérequis d'environnement (refus nommé sinon).
