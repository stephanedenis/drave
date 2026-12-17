# Contrat des adaptateurs I12 — fichiers, FUSE, OntoWave, file, comptes, TLS

> **Date** : 2026-12-17 · **Programme** : I (I12) · **Théorie** : [interactions-modules.md](../theorie/interactions-modules.md)
> **Fiches** : [I12](../pilotage/backlog/I12-adaptateurs-lourds.md) · **Rapports** : voir la
> section [Rapports](#rapports) plus bas.
>
> **Principe** : un adaptateur expose le socle ou le routeur **sans changer le noyau ni les
> schémas**. Les objets, annotations, identifiants, empreintes, refus nommés et versions du
> dictionnaire restent ceux de I06/I08/I09/I10 ; l'adaptateur n'est jamais une seconde source de
> vérité.

## 1. Adaptateurs livrés

| adaptateur | module | contrat |
|---|---|---|
| **fichiers** | [`tools/interactions/adaptateur_fichiers.py`](../../tools/interactions/adaptateur_fichiers.py) | `exporter(socle, dossier)` / `importer(dossier)` : arborescence déterministe (`index.json`, `dictionnaire.json`, `objets/<sha>/{corps,texte,annotation,provenance}`), 0700/0600, refus d'un fichier/dossier supplémentaire, hash/id incohérent, JSON cassé, dictionnaire absent/invalide ; import sans réparation ni écriture |
| **FUSE noyau** | [`tools/interactions/adaptateur_fuse.py`](../../tools/interactions/adaptateur_fuse.py) | `monter(socle, point_montage)` en lecture seule via `ctypes`/`libfuse3` (sans en-têtes) : `/`, `/objets/<sha>/{corps.json,texte.txt,annotation.json,provenance.json}`, `/index.json`, `/dictionnaire.json` ; écriture/création = `EROFS`, inconnu = `ENOENT`, démontage propre ; `DRAVE_LIBFUSE3`/`DRAVE_FUSERMOUNT`/`DRAVE_FUSE_DEV`, recherche `find_library` + multi-chemins, `probe()` enrichi (version 3.18) ; ABI x86_64/glibc uniquement, lib/arch/env invalide → `FUSE_INDISPONIBLE`/`FUSE_NON_SUPPORTE` |
| **OntoWave (vue)** | [`tools/interactions/adaptateur_ontowave.py`](../../tools/interactions/adaptateur_ontowave.py) | `vue_ontowave(socle)` → JSON `drave.vue_ontowave` v1 (nœuds objets/dictionnaire/annotations/tokens, arêtes typées triées, `meta.empreinte` vérifiable) ; aucune logique métier, aucune exécution ; la cible OntoWave externe reste hors dépôt |
| **file d'exécution** | [`tools/interactions/file_execution.py`](../../tools/interactions/file_execution.py) | file JSON durable 0600 (`<file>.lock` flock) : soumission idempotente, réservation avec **bail d'expiration** (`bail_s=300`), `liberer_expires()` (reprise automatique des `en_cours` orphelins), exécution via `commandes.executer`, reprises bornées, annulation, audit, reprise après redémarrage ; aucune logique métier |
| **comptes/admin** | [`tools/interfaces/comptes.py`](../../tools/interfaces/comptes.py) | comptes persistants JSON atomique 0600 (PBKDF2-HMAC-SHA256 salé **50 000 itérations** (×5, `DRAVE_PBKDF2_ITERATIONS`), mise à niveau à la rotation et à la première auth réussie, jamais de jeton en clair), rôles/permissions, création/liste/révocation/rotation, CLI `comptes` + routes admin ; `--comptes-fichier`/`DRAVE_COMPTES` exclusif des jetons simples |
| **TLS/mTLS/CRL** | [`tools/interfaces/tls_extra.py`](../../tools/interfaces/tls_extra.py) | TLS ≥ 1.2 ; `--ca-clients`/`DRAVE_CA_CLIENTS` (vérification mutuelle `CERT_REQUIRED`) ; `--crl`/`DRAVE_CRL` (`VERIFY_CRL_CHECK_LEAF`) ; configurations incohérentes refusées avant écoute |
| **verrou sessions** | [`tools/interactions/sessions.py`](../../tools/interactions/sessions.py) | `flock` exclusif `<sessions>.lock` 0600 + relecture sous verrou + snapshot atomique 0600 ; magasin mémoire sans verrou fichier ; erreurs → `SESSIONS_ILLISIBLE` |

## 2. Invariants et refus

- **Identité** : tout objet traversant un adaptateur conserve son `id`, son `sha256`, son corps
  neutre et son décodage exact ; un objet/dictionnaire inconnu ou corrompu est refusé comme dans
  le socle (`OBJET_INCONNU`, `HASH_INVALIDE`, `DICTIONNAIRE_INVALIDE`, `ADAPTATEUR_ILLISIBLE`…).
- **Pas de logique dans l'adaptateur** : pas de décision, pas d'exécution d'action, pas de
  format dans le corps ; le routeur `commandes.executer` reste le seul chemin métier.
- **Secrets** : jetons/clés jamais en clair sur disque ou dans les listes ; réponses et logs ne
  divulguent pas les jetons.
- **Concurrence** : écritures atomiques (`tmp`+`fsync`+`replace`, mode 0600) et verrous `flock`
  pour les mutations partagées ; aucun `.tmp.*` résiduel.

## 3. Limites nommées

- **FUSE** : ABI redéclarée via `ctypes` pour x86_64/glibc, libfuse3 sans en-têtes ; libfuse2
  non pilotée ; recherche multi-chemins + `DRAVE_LIBFUSE3`/`DRAVE_FUSERMOUNT`/`DRAVE_FUSE_DEV` ;
  lecture seule.
- **OntoWave** : cible externe absente ; seule la vue neutre est livrée (pas un remplacement).
- **TLS** : ACME/certificats publics non gérés (pas de réseau), CRL fournie manuellement sans
  contrôle automatique d'expiration, pas de rotation à chaud.
- **Comptes** : stockage local 0600/flock, PBKDF2 50 000 itérations (27,2 ms/hachage,
  pas de memory-hard ; 100k écarté car 14,34 s pour les 3 suites), permission `admin`
  possible sur rôle custom.
- **File** : bail d'expiration 300 s par défaut (horloge locale, pas de heartbeat ; reprise à
  l'appel de `liberer_expires`/`reserver`/`traiter_un`, double exécution possible si l'ancien
  worker continue) ; verrou POSIX.

## Rapports

[`rapport-i12-adaptateurs.md`](../../reports/rapport-i12-adaptateurs.md) ·
[`rapport-i12-adaptateurs-fichiers.md`](../../reports/rapport-i12-adaptateurs-fichiers.md) ·
[`rapport-i12-fuse.md`](../../reports/rapport-i12-fuse.md) ·
[`rapport-i12-file-execution.md`](../../reports/rapport-i12-file-execution.md) ·
[`rapport-i12-comptes.md`](../../reports/rapport-i12-comptes.md) ·
[`rapport-i12-tls-mtls.md`](../../reports/rapport-i12-tls-mtls.md) ·
[`rapport-i12-verrou-sessions.md`](../../reports/rapport-i12-verrou-sessions.md) ·
[`rapport-i12-parcours.md`](../../reports/rapport-i12-parcours.md).
