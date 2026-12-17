# Journée du 2026-12-17 — clôture du programme I (I09/I12) et durcissements

> **Ligne de roadmap** : Programme I (I3/I4) · **Date** : 2026-12-17 · **Verdict** : ✅
> **I09 et I12 clos** — `drave-n0` (MLP numpy entraîné) donne un **négatif écrit** (N1/N2
> égalité 1,0 ; N3 0,1667 vs minimax 1,0, classique conservé) ; les adaptateurs lourds I12
> sont livrés et mesurés (comptes persistants/admin, verrou inter-processus sessions,
> adaptateurs fichiers/OntoWave, **FUSE noyau réel**, file d'exécution durable, mTLS/CRL,
> parcours intégral). Durcissements : 12 actions maths exécutables, surfaces formats non
> UTF-8 refusées, numpy optionnel (`DEPENDANCE_ABSENTE` nommé), A296 fuzz surfaces.
>
> **Dispositif** : CPU seul, stdlib + numpy (optionnel depuis A306), openssl local, libfuse3
> runtime (`/usr/lib64/libfuse3.so.4`) via ctypes, `/dev/fuse` + `fusermount3` ; aucun réseau,
> aucun GPU ; branche `s/v7` ; tests `tools/tests/interactions/` ; portes `tools/porte-*.sh`.

## I09 — `drave-n0` et A/B honnête (A301b)

| port | n test | classique | `drave-n0` MLP | verdict |
|---|---:|---:|---:|---|
| N1 surface→format (6 formats) | 12 | 1,0000 | 1,0000 | égalité, négatif écrit |
| N2 corps→classe | 2 | 1,0000 | 1,0000 | égalité, négatif écrit |
| N3 état→coup (morpion) | 6 | 1,0000 | 0,1667 | négatif net (≈ hasard 1/9) |

- MLP numpy : tanh(16) + softmax, init seedée, Adam plein lot déterministe, L2=1e-4, arrêt
  anticipé dev ; sans `torch` ; split **disjoint** 8/2/2 (fuite surfaces/corps/états = 0) ;
  φ invariant format **12/12** (6 formats), refus `PORT_NON_ENTRAINE`/`HORS_DOMAINE` **5/5**,
  déterminisme 2 fits ; contrôles négatifs : N1 1,0→0,25 (étiquettes permutées, chute 0,75),
  0,1667 (corpus permuté/unigramme) ; N2 1,0→0,0 (permuté), 0,5 (corpus permuté/unigramme).
- DRVM réel (A2) reste négatif (0,3333/0,5/0,5) ; **limites nommées** : `torch` absent (tête hors
  DRVM), B13/T15 absents, corpus jouet, tests très petits (N2 2 docs, N3 6 positions), un seed.
- Rapports : [`rapport-i09-drave-n0.md`](rapport-i09-drave-n0.md),
  [`i09-drave-n0.json`](i09-drave-n0.json) ; fiche [`I09`](../docs/pilotage/backlog/I09-natifs-multisurfaces.md).

## I12 — adaptateurs lourds (A302–A309)

| adaptateur | mesure | contrôle négatif |
|---|---|---|
| comptes persistants/admin | PBKDF2-HMAC-SHA256 salé, JSON 0600/flock, rôles/permissions, CLI+HTTP, 14 tests | hash/jetons non divulgués, corrompu `COMPTES_ILLISIBLES`, non-élévation 403 |
| verrou sessions inter-processus | 3 processus, 12 sessions/12 événements/6 fermetures, pertes 0, `.lock` 0600 | snapshot/verrou corrompu → `SESSIONS_ILLISIBLE` |
| adaptateurs fichiers/OntoWave | 10/10 objets fidèles, 42 fichiers, 9 304 o, export 8,7 ms, import 10,0 ms, 24 tests | objet/hash/dico/fichier supplémentaire/mode/symlink refusés ; vue altérée rejetée |
| FUSE noyau (ctypes/libfuse3) | 4 objets, 16 fichiers lus fidèles, montage 97,6 ms, démontage 23,9 ms, 5 tests | inconnu ENOENT, écriture EROFS, lib absente `FUSE_INDISPONIBLE` |
| file d'exécution durable | JSON 0600/flock, idempotence, reprises, audit, 40 threads + 30 processus, 4 tests | transitions/jobs inconnus refusés, corruption `FILE_ILLISIBLE` |
| TLS mTLS/CRL | TLS ≥1.2, CA clients, CRL `VERIFY_CRL_CHECK_LEAF` : client valide 200, sans cert/refusé, révoqué refusé, 5 tests | config incohérente `ValueError`, CA/CRL absentes refusées |
| parcours intégral | mTLS+comptes+socle+adaptateurs+file+sessions, 1 test 2,26 s | 401/403/422/404 nommés, aucune 500, 0600, arrêt <2 s |

- Contrat : [`adaptateurs-i12.md`](../docs/implantation/adaptateurs-i12.md) ; fiche
  [`I12`](../docs/pilotage/backlog/I12-adaptateurs-lourds.md) ; rapports
  [`rapport-i12-adaptateurs-fichiers.md`](rapport-i12-adaptateurs-fichiers.md),
  [`rapport-i12-fuse.md`](rapport-i12-fuse.md),
  [`rapport-i12-comptes.md`](rapport-i12-comptes.md),
  [`rapport-i12-file-execution.md`](rapport-i12-file-execution.md),
  [`rapport-i12-tls-mtls.md`](rapport-i12-tls-mtls.md),
  [`rapport-i12-verrou-sessions.md`](rapport-i12-verrou-sessions.md),
  [`rapport-i12-parcours.md`](rapport-i12-parcours.md).
- **Limites nommées** : FUSE ABI x86_64/glibc via ctypes sans en-têtes (libfuse2 non pilotée),
  OntoWave cible externe absente (vue neutre), ACME/certificats publics non gérés, CRL manuelle
  sans contrôle d'expiration ; finitions 17/12 : PBKDF2 50k local, bail worker 300 s, FUSE env/multi-chemins.

## Durcissements A296/A306

- 12 actions canoniques **toutes exécutables** (`2^2+3*2`, `\\sqrt{144}`, cible console quotée
  pour préserver le backslash) ; parité 3 surfaces 12/12 ; `porte-action` verte.
- Surfaces formats non encodables UTF-8 refusées `FORMAT_ILLISIBLE` ; A296 : 120 surfaces
  (surrogates/NUL/JSON cassé/XML/CSV/Markdown/HTML) sans exception, 3 tests.
- **numpy optionnel** : `drave_n0`/`natif_multisurface` importables sans numpy → refus nommé
  `DEPENDANCE_ABSENTE` (test en sous-processus avec import bloqué) ; `pyproject` garde
  `dependencies = []`.
- Vérification finale : suite interaction **577** tests verts (hors porte native lente
  couverte séparément) + **7** tests A6.2 HC ; 13 portes I vertes, portes produit/jeux/bloc-maths
  vertes, revue documentaire/schémas/backlog/tableaux/journal/en-cours verts, budgets
  documentaires verts (`T0 3994/4000`, `taille_documents.py` exit 0).
