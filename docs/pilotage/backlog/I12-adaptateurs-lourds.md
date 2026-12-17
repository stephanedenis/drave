# I12 — Adaptateurs lourds : FUSE, OntoWave, réseau et multi-utilisateur

> **Statut** : mesurée · **Priorité** : P3 · **Programme** : I · **Dépend de** : I06, I10
> **Ligne de roadmap** : I4.1 · **Résultat** : [`rapport-i12-adaptateurs.md`](../../../reports/rapport-i12-adaptateurs.md) — réseau/sessions/persistance : jeton 5/5, quota 4/4, sessions 11/11, persistance 5/5, TTL 2/2, **sessions persistées 8/8** (reprise HTTP), **multi-utilisateurs 8/8, TLS 3/3** (rôles par jeton, quota par identité, non-élévation 403), concurrence 5/5 ; **17/12** : comptes persistants/admin, verrou sessions inter-processus, adaptateurs fichiers/OntoWave, FUSE noyau réel, file d'exécution, mTLS/CRL, parcours intégral (voir rapports ci-dessous)
> **Résumé** : Brancher le socle sémantique sur des surfaces lourdes — système de fichiers FUSE, affichage OntoWave, exposition réseau et multi-utilisateur — seulement après un usage réel mesuré.
> **Glossaire** : [contrat](../../theorie/glossaire/entrees/contrat.md) · [rejeu](../../theorie/glossaire/entrees/rejeu.md)

## Le besoin

Le socle (I06) et les interfaces (I10) sont d'abord locaux et stateless. FUSE, OntoWave, le réseau
et le multi-utilisateur sont des **adaptateurs lourds** : ils ne doivent venir que lorsqu'un usage
réel les réclame, sans changer le noyau ni les schémas. Panini-FS est en attente (D8) et
l'interface de virtualisation/stockage atomique reste à construire ; OntoWave est une cible
d'affichage (D9). Les supposer acquises serait une promesse non mesurée.

## Le contrat

| adaptateur | ce qu'il fait | ce qu'il ne change pas |
|---|---|---|
| **FUSE / système de fichiers** | expose les objets du registre comme fichiers/répertoires sémantiques | corps, annotation, id, dictionnaire, refus |
| **OntoWave** | affiche des objets sémantiques et neuronaux | le format est une surface ; aucune logique dans la vue |
| **réseau / multi-utilisateur** | TLS par proxy, jeton, quotas, file, sessions signées ou serveur | le routeur de commandes et les schémas |
| **rôles/permissions** | rôles, lecture/écriture, public/privé | le manifeste de module et l'exécuteur |


## L'état

**Clos le 2026-12-17** — les adaptateurs lourds sont livrés et mesurés sans modifier le noyau :
réseau/jeton/quota/sessions/persistance (jeton 5/5, quota 4/4, sessions 11/11, persistance 5/5,
TTL 2/2, sessions persistées 8/8, multi-utilisateurs 8/8, TLS 3/3, concurrence 5/5) ;
**comptes persistants/admin** (`comptes.py`, PBKDF2 salé, 0600, rôles/permissions, CLI+HTTP,
`--comptes-fichier`/`DRAVE_COMPTES`, 14 tests) ; **verrou inter-processus sessions**
(`flock` `.lock` 0600, relecture sous verrou, 3 processus 12 sessions/événements, pertes 0) ;
**adaptateurs fichiers/OntoWave** (export/import fidèle 10/10, 42 fichiers, 9 304 o, vue neutre
vérifiée, 24 tests) ; **FUSE noyau réel** via `ctypes`/libfuse3 (4 objets, 16 fichiers lus
fidèles, montage 97,6 ms, démontage 23,9 ms, EROFS/ENOENT, 5 tests) ; **file d'exécution
durable** JSON 0600/flock (idempotence, reprises, audit, 40 threads + 30 processus sans perte,
4 tests) ; **mTLS/CRL** (CA clients, `VERIFY_CRL_CHECK_LEAF`, client valide 200, sans
certificat/refusé, révoqué refusé, 5 tests) ; **parcours intégral I12** (mTLS+comptes+
adaptateurs+file+sessions, 1 test 2,26 s). Contrat :
[`adaptateurs-i12.md`](../../implantation/adaptateurs-i12.md). Porte `porte-i12.sh` verte ;
rapports [`rapport-i12-adaptateurs.md`](../../../reports/rapport-i12-adaptateurs.md),
[`rapport-i12-adaptateurs-fichiers.md`](../../../reports/rapport-i12-adaptateurs-fichiers.md),
[`rapport-i12-fuse.md`](../../../reports/rapport-i12-fuse.md),
[`rapport-i12-file-execution.md`](../../../reports/rapport-i12-file-execution.md),
[`rapport-i12-comptes.md`](../../../reports/rapport-i12-comptes.md),
[`rapport-i12-tls-mtls.md`](../../../reports/rapport-i12-tls-mtls.md),
[`rapport-i12-verrou-sessions.md`](../../../reports/rapport-i12-verrou-sessions.md),
[`rapport-i12-parcours.md`](../../../reports/rapport-i12-parcours.md).
**Finitions 17/12** : bail d'expiration worker 300 s (`liberer_expires`, 8 tests), PBKDF2 50 000 itérations (×5, 27,2 ms, mise à niveau rotation/auth, 21 tests), FUSE portabilité (`DRAVE_LIBFUSE3`/`DRAVE_FUSERMOUNT`/`DRAVE_FUSE_DEV`, multi-chemins, `probe()` v3.18, 11 tests). **Limites nommées** : FUSE ABI x86_64/glibc via ctypes sans en-têtes, libfuse2 non pilotée ;
OntoWave cible externe absente (vue neutre seulement) ; ACME/certificats publics non gérés,
CRL manuelle sans contrôle automatique d'expiration, pas de rotation TLS à chaud ; PBKDF2 50k
local (pas de memory-hard) ; file avec bail d'expiration local sans heartbeat.

## Ce qui est mesuré

- débit/latence de l'adaptateur ; nombre d'objets servis ;
- intégrité : les identités et le décodage déterministe sont préservés à travers l'adaptateur ;
- sécurité : isolement public/privé, authentification, quotas ; aucun secret côté client.

## Portes

1. L'adaptateur lourd restitue **exactement** les objets du socle (même empreinte, même décodage) ;
   un objet inconnu ou un dictionnaire absent est refusé comme dans le socle.
2. Aucune logique métier n'est ajoutée dans l'adaptateur : les tests du noyau et de parité
   restent verts sans changement de schéma.
3. Un usage réel est mesuré (volume, temps, refus justes) **avant** la mise en service ; le critère
   de sortie est un besoin nommé, pas une démonstration de technologie.

## Contrôles négatifs

- un adaptateur qui « répare » un objet invalide ou ignore un dictionnaire absent → refus attendu,
  la porte échoue ;
- une clé ou un secret exposé côté client/réseau → la porte échoue ;
- un accès hors public/privé → refus, la porte échoue.

## Ce qui pourrait le rendre faux

- l'adaptateur devient une seconde source de vérité du socle ;
- le réseau ou le FS impose un format qui n'est pas une surface (`BlocFormat`) ;
- la démonstration FUSE est présentée comme un stockage atomique achevé ;
- le multi-utilisateur introduit des sessions non rejouables.

## Étapes

1. écrire le contrat d'adaptateur et la liste des prérequis (stockage, auth, affichage) ;
2. attendre un usage réel mesuré et la décision Q9 sur la forme de chargement ;
3. implémenter un adaptateur à la fois, avec les tests du socle rejoués ;
4. écrire la fiche de résultat et le bilan de sécurité.

## Documents à écrire

- un contrat d'adaptateur dans `docs/implantation/` ;
- la fiche de résultat dans `reports/` ; mise à jour de Q9/Q19 dans l'écosystème (hors dépôt).

## Voir aussi

- [Programme I](../programme-i.md) · [Plan détaillé](../plan-interactions.md) · [Backlog](index.md)
- [Écosystème Panini](../../../../Panini/ECOSYSTEME.md) — D8, D9, Q9, Q19
