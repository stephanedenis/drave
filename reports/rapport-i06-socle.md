# I06 — Socle neutre : fidélité 10/10, déterminisme 10/10, traçabilité 10/10, refus 7/7

> **Ligne de roadmap** : I2.1 · **Date** : 2026-12-16 · **Verdict** : ✅ **un registre d'objets
> neutres et un dictionnaire versionné** — **10/10** restitutions exactes (`décodage == original`),
> **10/10** déterminismes (même entrée → même objet, même id), **10/10** traçabilités (chaque patch
> nomme l'unité et l'écart), **2** objets porteurs de patchs détectés comme **candidats** (10/10
> de détection, aucun faux positif), **7/7** refus nommés ; dictionnaire `socle-v1` version
> `9379c6c6…` (29 structures, 8 contenus).
>
> **Dispositif** : CPU seul, bibliothèque standard, sans modèle ; module
> [`socle.py`](../tools/interactions/socle.py), dictionnaire
> [`dictionnaire.json`](../tools/interactions/dictionnaire.json), schémas
> [`drave-objet-v1.json`](../tools/schemas/drave-objet-v1.json) et
> [`drave-socle-v1.json`](../tools/schemas/drave-socle-v1.json), tests
> [`test_socle.py`](../tools/tests/interactions/test_socle.py), `test_socle_persistance.py`](../tools/tests/interactions/test_socle_persistance.py), porte
> [`porte-socle.sh`](../tools/porte-socle.sh), JSON brut
> [`i06-socle.json`](i06-socle.json). Fiche :
> [`I06-socle-semantique.md`](../docs/pilotage/backlog/I06-socle-semantique.md).

## Ce qui est mesuré

| mesure | résultat | conditions |
|---|---:|---|
| fidélité (`décodage == original`) | **10/10** | 8 textes couverts + 2 textes avec mot hors dictionnaire |
| déterminisme | **10/10** | deux encodages du même texte → même `id` ; décodage identique |
| traçabilité des patchs | **10/10** | chaque patch porte `position`, `ecart`, `raison`, `contenu {type: unité, position}` |
| objets porteurs de patchs | **2** | « Le dragon dort. » (`dragon`), « Le chat dort à Paris. » (`à`) |
| détection des candidats | **10/10** | `candidat == (patchs > 0)` sur les 10 textes (0 faux positif) |
| refus nommés | **7/7** | objet inconnu, hash faux, mauvaise version de dictionnaire, patch supprimé, patch en trop, objet invalide, dictionnaire invalide |

**Le contrat de l'objet** : `id = sha256:<sha>` et `sha256 = SHA-256(corps canonique)` ; le corps
est `{type:"representation", codec:"dictionnaire-v1", unites, patchs}`, **sans flottant** ;
l'annotation est hors empreinte ; la provenance porte le dictionnaire et sa version ; la
référence de dictionnaire est `{nom, version}`. Le dictionnaire est fermé (`noyau.structures`,
`nipada.contenus`, `patchs`), ses tokens sont uniques ; sa **version** est le SHA-256 de son JSON
canonique (git référence ce SHA par le commit qui l'ajoute).

**Le patch est la trace d'un échec, pas une astuce.** Un token absent du dictionnaire n'est pas
inventé ni arrondi : il devient un littéral référencé par un patch (`ecart`), stocké **dans le
corps** (donc dans l'identité). Supprimer le patch casse le décodage (`PATCH_INCONNU`) ; un patch
en trop est aussi refusé. Un contenu porteur de patchs est un **candidat** pour la version
suivante du dictionnaire.

**Le taux n'est pas le critère.** La représentation JSON pilote est plus **volumineuse** que la
source (ex. « Le chat dort. » : 13 octets source, 259 octets de corps JSON) : c'est un **format
d'API** lisible, pas un codec de compression. La compression n'est qu'une conséquence d'une
couverture sémantique ; ici, on mesure **fidélité, déterminisme et traçabilité** — le taux reste
un instrument, jamais un critère (I1–I5 de l'écosystème Panini).

**A20b — propriétés socle (16/12)** : `test_proprietes_core.py` vérifie 25 textes (Unicode,
ponctuation, emoji, mots inconnus) : déterminisme id/sha/corps, décodage fidèle par objet/id,
`diff(x,x)` vide, cohérence patchs/candidats, refus nommés dictionnaire/version/objet ; 0,062 s,
aucun bug produit.

**A294/A298 — fuzz `lire`/`diff`/`decoder`/`versionner`/`candidats` (16/12)** :
`test_fuzz_socle_diff_lire.py` (3 tests, 0,031 s, 150 appels + 10 négatifs + positif) a révélé
**2 bugs réels** corrigés en A298 : dictionnaire avec `patchs=['\ud800']` et objet avec
`corps.patchs[0].ecart='\ud800'` levaient `UnicodeEncodeError` dans `version_dictionnaire`/
`empreinte` → `valide_dictionnaire` vérifie la sérialisation JSON/UTF-8
(`DICTIONNAIRE_INVALIDE`) et `_valide_objet` encadre `empreinte` (`OBJET_INVALIDE`) ;
16 tests socle/persistance/promotion verts.

**A180 — fuzz des fichiers JSONL (16/12)** : `test_fuzz_socle_fichier.py` (8 tests, 0,06 s) :
21 fichiers corrompus (JSON cassé, entier >4300 chiffres, UTF-8 invalide, non-objets, id
absent/non textuel/vide, mélanges valide+corrompu) → `Refus SOCLE_CORROMPU`, jamais
d'exception non rattrapée ; doublons d'id → dernier gagnant, `HASH_INVALIDE` si contenu
incohérent ; lignes vides ignorées ; fichier 0644 resserré `0600` à l'écriture ; corruption
entre ouverture et `enregistrer` → `ok:false`/`SOCLE_CORROMPU`, fichier inchangé ; fichier
vide/absent → 0 objet. Limites : le chargement seul laisse un fichier 0644 existant tel quel
(resserrement à la première écriture), doublon = dernier gagnant silencieux.

## A14 — persistance JSONL durcie (16/12)

La persistance sur disque du socle a été durcie (sans changer l'API publique) :
**verrou inter-processus `fcntl.flock`** (`LOCK_SH` en lecture, `LOCK_EX` autour de la relecture
et de l'ajout), écriture de la ligne canonique en un seul `os.write` sur fd `O_APPEND` suivie de
`os.fsync`, fichier créé/resserré en **`0600`**, rollback (`ftruncate` + `fsync`) en cas d'échec
d'écriture, **déduplication sous verrou** (un id déjà présent → `nouveau: false`, fichier
inchangé), ligne illisible → refus nommé **`SOCLE_CORRUPTE`**, échec d'E/S → **`SOCLE_ECRITURE`**.
Tests `test_socle_persistance.py` (**5 tests, 10 avec `test_socle.py`, 0,11 s**) : roundtrip
persistant, doublon sans duplication de ligne, mode `0600` + resserrement d'un `0644`, **append
concurrent 2 processus** (15 textes uniques/processus + 2 communs = **32 ids**, aucune perte,
aucun doublon, décodage fidèle), refus `SOCLE_CORRUPTE` (JSON invalide, sans id, UTF-8 invalide)
et refus d'append sur fichier corrompu sans le modifier. Limites : POSIX seulement (`flock`,
`pread`) ; pas de `fsync` du répertoire parent ; corruption = fichier entier inouvrable (pas de
récupération partielle) ; une instance déjà ouverte ne voit les écritures d'un autre processus
qu'après rechargement. Porte `porte-socle` verte, `porte-promotion` verte, `porte-i12` verte.

## Les contrôles négatifs

- **objet inconnu** → `OBJET_INCONNU` ;
- **hash faux** (corps modifié sans recalcul) → `HASH_INVALIDE` ;
- **décoder avec une autre version du dictionnaire** → `VERSION_DICTIONNAIRE` ;
- **patch supprimé** (hash recalculé) → `PATCH_INCONNU` (index hors liste) ;
- **patch en trop** (non référencé) → `PATCH_INCONNU` ;
- **objet sans corps** → `OBJET_INVALIDE` ;
- **dictionnaire incomplet** → `DICTIONNAIRE_INVALIDE` ;
- **aucun patch inventé** : les littéraux sont tracés, jamais corrigés en silence.

## Ce qui pourrait le rendre faux

- **c'est un pilote local** : le dictionnaire `socle-v1` est petit (29 structures, 8 contenus) et
  le corpus est synthétique (10 phrases). Ce n'est pas le POC Panini-FS (E2) branché ni un
  système de fichiers : le branchement du capital Panini-FS reste ouvert (Q9/D8).
- **la version est un SHA-256 de contenu**, pas encore un commit/tag git manipulé par l'outil ;
  le lien git est une convention de dépôt (le commit qui ajoute la version référence son SHA).
- **le décodage exige le dictionnaire exact** : aucune migration d'archive n'est automatique ;
  un ré-encodage vérifié (I08) sera nécessaire avant de retirer une version.
- **pas de FUSE, pas de stockage atomique, pas de public/privé** : le registre est en mémoire ou
  un JSONL ; ces points sont I12 / Q19.
- **le patch est dans le corps** : il entre dans l'identité, donc un texte avec un mot inconnu
  n'a pas le même corps qu'avec le dictionnaire suivant — c'est voulu (la trace fait partie du
  contenu), mais il faut le savoir pour les comparaisons d'empreintes.

## Limites nommées

- Dictionnaire par tokens (mots/ponctuation/espaces), pas de morphologie ni de sémantique
  d'atomes ; pas de compression réelle (format JSON lisible).
- Pas de `lire` paginé ni de requête par contenu ; `candidats()` liste les objets porteurs de
  patchs.
- Le codec n'est pas importé du POC E2 ; il est écrit ici comme référence minimale du contrat.

## Reproduire

```bash
bash tools/porte-socle.sh
python3 -m tools.interactions.socle --mesure reports/i06-socle.json
```

## Fichiers

- [`tools/interactions/socle.py`](../tools/interactions/socle.py) — registre, dictionnaire, patchs, mesure.
- [`tools/interactions/dictionnaire.json`](../tools/interactions/dictionnaire.json) — dictionnaire `socle-v1`.
- [`tools/schemas/drave-objet-v1.json`](../tools/schemas/drave-objet-v1.json) · [`drave-socle-v1.json`](../tools/schemas/drave-socle-v1.json) — schémas.
- [`tools/tests/interactions/test_socle.py`](../tools/tests/interactions/test_socle.py) — 5 tests.
- [`tools/porte-socle.sh`](../tools/porte-socle.sh) — porte I06.
