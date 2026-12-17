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
