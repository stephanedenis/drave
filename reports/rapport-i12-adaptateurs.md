# I12 (partiel) — Réseau, sessions, rôles et persistance : jeton 5/5, quota 4/4, sessions 11/11, multi-utilisateurs 8/8, TLS 3/3, persistance 5/5, sessions persistées 8/8

> **Ligne de roadmap** : I4.1 · **Date** : 2026-12-16 · **Verdict** : ⚠️ **partiel — la couche
> réseau/multi-utilisateur est mesurée ; FUSE et OntoWave restent différés** — **jeton 5/5**
> (401 sans, 403 faux, 200 vrai, non divulgué, UI statique sans jeton) ; **quota 4/4** (2 ok,
> 3ᵉ → 429 `QUOTA_DEPASSE` + `Retry-After`, reset de fenêtre) ; **sessions 11/11** (interaction,
> exécuteur, isolation, permissions non élargies, rejeu, annulation, audit, fermeture) ;
> **persistance 5/5** (JSONL, rechargement fidèle, candidats) ; **TTL 2/2** ; **sessions persistées 8/8** (snapshot JSON atomique 0600, reprise après redémarrage, reprise HTTP) ; **multi-utilisateurs 8/8** (rôles par jeton, quota par identité, non-élévation 403, sessions concurrentes) ; **TLS 3/3** (HTTPS, refus HTTP en clair, config incomplète refusée) ; **concurrence 5/5** ; **socle concurrent 5/5**.
>
> **Dispositif** : CPU seul, bibliothèque standard, sans modèle ; sessions
> [`sessions.py`](../tools/interactions/sessions.py), serveur
> [`serveur.py`](../tools/interfaces/serveur.py), routeur
> [`commandes.py`](../tools/interfaces/commandes.py), mesure
> [`mesure_i12.py`](../tools/interfaces/mesure_i12.py), tests
> [`test_i12.py`](../tools/tests/interactions/test_i12.py), porte
> [`porte-i12.sh`](../tools/porte-i12.sh), JSON brut
> [`i12-adaptateurs.json`](i12-adaptateurs.json). Fiche :
> [`I12-adaptateurs-lourds.md`](../docs/pilotage/backlog/I12-adaptateurs-lourds.md).

**A85 (16/12)** : `test_sessions_persistance.py` (3 tests, 0,01 s) : TTL après rechargement
(`SESSION_EXPIREE` persistée, session retirée du snapshot), ids qui continuent (`sess-3` après
rechargement), permissions et genres conservés, exécuteur/annulation après reload, fermeture
persistée, snapshot corrompu → `SESSIONS_ILLISIBLE` (JSON invalide, mauvais schéma, session
sans champ requis), fichier absent non créé avant le premier enregistrement, mode `0600`.

**A109 (16/12)** : `test_concurrence_sessions.py` (6 tests, 0,36 s) : **80 créations
concurrentes** (8 threads × 10, interaction/exécuteur, permissions variées, fichier 0600) →
80/80 ok, 80 ids uniques, rechargement 80 sessions ; **32 événements concurrents** sur une
session d'interaction (16 ok, 16 refus nommés, audit 32, snapshot relisible, parents/empreintes
valides) ; **8 exécutions concurrentes** morpion sur une session (succès/refus nommés,
`execution_id` uniques, audit cohérent, annulation, rechargement journal+état) ;
`max_sessions=3` avec 5 threads → 3 ok + 2 `TROP_DE_SESSIONS` ; session inconnue/fermée →
`SESSION_INCONNUE` ; permission retirée → `PERMISSION_REFUSEE`. Aucun bug.

**A291/A297 (16/12)** : `test_fuzz_sessions_evenements.py` (7 tests, 0,087 s : 150 appels
malformés `creer`/`evenement`/`executer`/`annuler`/`audit`/`fermer` + cas fichier) a révélé
**3 bugs réels** corrigés en A297 : `creer(max_noeuds=10**5000)` puis sauvegarde JSONL
levaient `ValueError` (borne `max_noeuds ≤ 1 000 000`), contexte non dict d'`executer`
levait `TypeError: int not iterable` (`CONFIG_INVALIDE`), événement à entier géant levait
`ValueError` à `_sauver()` après mutation (validation `_json_sur` avant mutation :
`EVENEMENT_INVALIDE`/`ETAT_INVALIDE`), `genre=10**5000` levait `ValueError` dans le message
(`_court`) ; 24 tests sessions/persistance/I12 verts.

**A181 (16/12)** : `test_fuzz_sessions_fichier.py` (6 tests, 0,018 s) : **9 sous-cas
précédemment en échec corrigés** — `permissions` non liste, `_etats` interaction non dict,
`journal` exécuteur non dict, `ttl_s`/`dernier` infinis (`1e400`), `seq` texte/objet,
`evenements` non liste ; `_charger()` valide désormais strictement types/structures/valeurs
finies et rend `Refus SESSIONS_ILLISIBLE` (jamais `ValueError`/`TypeError` non rattrapée),
`seq` suit le plus grand suffixe `sess-N`, snapshot valide minimal/absent, rechargement valide,
corruption après coup refusée, mode `0600` atomique sans `.tmp.*` résiduels, expiration TTL.
Autres cas valides : JSON cassé, entier >4300 chiffres, UTF-8 invalide, racine `[]`, schéma/
version, sessions non liste, champs manquants, genre inconnu, TTL non numérique/`10**5000`.

## Ce qui est mesuré

| famille | résultat | conditions |
|---|---:|---|
| **jeton** | **5/5** | serveur avec `jeton="jeton-test-123"` ; `GET /api/v1/sante` |
| **quota** | **4/4** | `limite_requetes=2`, `fenetre_s=60`, horloge injectée ; 3ᵉ → 429, `Retry-After`, puis reset à +61 s |
| **sessions** | **11/11** | 2 sessions d'interaction + 3 d'exécution (permissions, état initial, fermeture) |
| **persistance** | **5/5** | `--socle` JSONL : enregistrer, lire par HTTP, recharger dans un `Socle(chemin)`, décoder fidèle, candidats |
| **TTL / borne** | **2/2** | `SessionStore(horloge injectée, ttl=10, max=2)` : expirée, `TROP_DE_SESSIONS` |
| **sessions persistées** | **8/8** | snapshot JSON atomique (`--sessions` / `DRAVE_SESSIONS`, mode `0600`) : liste, audit interaction/exécuteur, événement continué, annulation après reprise, fichier 0600, création HTTP, reprise HTTP après redémarrage |
| **multi-utilisateurs** | **8/8** | `--jetons-fichier` / `DRAVE_JETONS_FICHIER` : rôles `{jeton: {nom, permissions}}`, quota par identité (alice 429, bob 200), jeton inconnu 403, permissions par défaut du rôle, escalade 403 `PERMISSION_REFUSEE`, action hors rôle 422, jetons non divulgués, 5 sessions concurrentes |
| **socle concurrent** | **5/5** | 5 écritures simultanées via HTTP (verrou), 5 identifiants uniques, rechargement fidèle des 5 textes, 6 objets au total |
| **TLS** | **3/3** | `--cert`/`--cle` (ou `DRAVE_TLS_CERT`/`DRAVE_TLS_KEY`), TLS ≥ 1.2, certificat auto-signé de test : HTTPS 200 `ok`, HTTP en clair refusé, config incomplète refusée |
| **concurrence** | **5/5** | 5 requêtes HTTP simultanées sur `/api/v1/sante` → 200 |

**Auth** : sans en-tête `Authorization` → **401 `JETON_MANQUANT`** ; mauvais jeton → **403
`JETON_REFUSE`** ; bon jeton → **200** ; le jeton n'apparaît pas dans la réponse ; la **page
statique** `/` reste servie sans jeton (l'UI ne contient aucun secret ; l'API est protégée).
`DRAVE_API_TOKEN` est lu si `--jeton` n'est pas fourni.

**Quota** : fenêtre fixe par client (IP), `429 QUOTA_DEPASSE` avec `Retry-After` ;
`--limite-requetes 0` (défaut) = illimité pour l'usage local.

**Multi-utilisateurs** : `--jetons-fichier FICHIER` (ou `DRAVE_JETONS_FICHIER`) charge
`{jeton: {nom, permissions}}` ; chaque jeton porte un rôle et un quota par identité (clé
IP+nom) ; une session créée sans `permissions` reçoit celles du rôle, et une demande
d'élargissement est refusée **403 `PERMISSION_REFUSEE`**. Un jeton seul (`--jeton` /
`DRAVE_API_TOKEN`) reste un opérateur sans restriction de rôle (compatibilité). L'UI a un champ
jeton `password` non conservé (en-tête `Authorization` seulement en mémoire de page).

**TLS** : `--cert CERT.pem --cle CLE.pem` (ou `DRAVE_TLS_CERT`/`DRAVE_TLS_KEY`) active HTTPS
sur le serveur (TLS ≥ 1.2) ; fournir l'un sans l'autre est refusé ; le port TLS refuse le
HTTP en clair. Le certificat et sa clé restent à la charge de l'exploitant (pas d'ACME, pas de
renouvellement automatique).

**Sessions** : `POST /api/v1/sessions` crée une session `interaction` ou `executeur` (état
initial optionnel) ; `POST /api/v1/sessions/{id}/evenement` (interaction), `/executer`,
`/annuler` (exécuteur), `GET /api/v1/sessions`, `/audit`, `DELETE /api/v1/sessions/{id}`.
Les **permissions sont accordées à la création** et **ne peuvent pas être élargies** par une
requête (test : session sans permission + `contexte.permissions` → `PERMISSION_REFUSEE`).
Deux sessions d'interaction gardent des audits séparés ; une session d'exécution réexécute la
même action sur le même état initial avec le même `execution_id` dans une seconde session ;
l'annulation restaure l'état ; une session fermée rend `SESSION_INCONNUE`.

**Persistance du socle** : `--socle work/socle.jsonl` (ou `DRAVE_SOCLE`) ; `socle.enregistrer`
ajoute au JSONL, `socle.lire` retrouve par id (chaque appel recharge le fichier), un
`Socle(chemin)` neuf décode le texte à l'identique et retrouve le candidat porteur de patch.

## Les contrôles négatifs

- **sans jeton** → 401 `JETON_MANQUANT` ; **mauvais jeton** → 403 `JETON_REFUSE` ;
- **quota dépassé** → 429 + `Retry-After` ; fenêtre avancée de 61 s → 200 ;
- **session sans permission** avec permissions demandées dans le corps → `PERMISSION_REFUSEE` ;
- **session fermée** → `SESSION_INCONNUE` ;
- **session expirée** → `SESSION_EXPIREE` ; **borne de sessions** → `TROP_DE_SESSIONS` ;
- **audit isolé** : la session 1 n'a qu'un événement, la session 2 un autre ;
- **persistance** : un rechargement neuf décode sans perte et garde les candidats.

## Ce qui pourrait le rendre faux

- **persistance des sessions** : les sessions survivent désormais au redémarrage via un snapshot
  JSON atomique (`--sessions` / `DRAVE_SESSIONS`, mode `0600`) ; mais **plusieurs instances** ne
  partagent pas le même fichier en direct et un écrivain concurrent écraserait le snapshot
  (pas de verrou inter-processus). Le socle reste en JSONL (ajout sous verrou).
- **un seul processus** : `--limite-requetes` et les sessions ne sont pas partagés entre
  plusieurs instances ; il faudrait un magasin externe (I12 complet, non fait).
- **rôles par jeton** : plusieurs jetons/rôles sont lus dans un fichier JSON, comparés avec
  `hmac.compare_digest` ; pas de comptes persistants, pas d'interface d'administration, pas de
  rotation/révocation, pas de TLS ; le fichier de jetons est en clair (permissions et noms
  seulement, aucun secret n'est journalisé).
- **quota par IP** : derrière un proxy, tous les clients partagent l'IP du proxy ; la clé de
  quota devrait inclure le jeton ou un `X-Forwarded-For` de confiance (non fait).
- **UI** : le champ jeton `password` n'est pas conservé (ni `localStorage` ni cookie) ; il
  faut le ressaisir à chaque chargement ; la page statique reste servie sans jeton.
- **concurrence** : 5 requêtes simultanées, 5 sessions concurrentes et 5 écritures concurrentes
  du socle vérifiées ; le socle est sérialisé par un verrou (pas de débit parallèle) ; pas de
  test de charge long.

## Limites nommées (ce qui reste hors du partiel)

- **FUSE** et **OntoWave** ne sont pas implémentés (ni installés) : différés.
- **TLS optionnel** livré (certificat/clé PEM, TLS ≥ 1.2) ; pas d'ACME/renouvellement, pas de
  certificats clients, pas de révocation ; **comptes persistants**, administration des rôles,
  rotation/révocation des jetons, verrou inter-processus du fichier de sessions : non faits
  (I12 complet).
- **Pas de stockage atomique** : le JSONL du socle est ajouté sous verrou, sans fichier
  temporaire ni fsync ; un crash pendant l'écriture peut laisser une ligne partielle.

## Reproduire

```bash
bash tools/porte-i12.sh
python3 -m tools.interfaces.mesure_i12 --mesure reports/i12-adaptateurs.json
```

## Fichiers

- [`tools/interactions/sessions.py`](../tools/interactions/sessions.py) — `SessionStore` (interaction/exécuteur, TTL, borne, persistance atomique `--sessions`).
- [`tools/interfaces/serveur.py`](../tools/interfaces/serveur.py) — jeton, quota, routes sessions, `--socle`.
- [`tools/interfaces/commandes.py`](../tools/interfaces/commandes.py) — 34 commandes, socle persisté, sessions.
- [`tools/interfaces/mesure_i12.py`](../tools/interfaces/mesure_i12.py) — mesure.
- [`tools/tests/interactions/test_i12.py`](../tools/tests/interactions/test_i12.py) — 2 tests.
- [`tools/porte-i12.sh`](../tools/porte-i12.sh) — porte I12 (partielle).


## Mise à jour du 2026-12-17 — clôture I12

Adaptateurs lourds livrés : comptes persistants/admin (`rapport-i12-comptes.md`, 14 tests),
verrou inter-processus sessions (`rapport-i12-verrou-sessions.md`, 3 processus, pertes 0),
adaptateurs fichiers/OntoWave (`rapport-i12-adaptateurs-fichiers.md`, 10/10 objets fidèles,
42 fichiers, 9 304 o, 24 tests), FUSE noyau réel via ctypes/libfuse3
(`rapport-i12-fuse.md`, 4 objets/16 fichiers, montage 97,6 ms, EROFS/ENOENT, 5 tests),
file d'exécution durable (`rapport-i12-file-execution.md`, 40 threads + 30 processus,
4 tests), mTLS/CRL (`rapport-i12-tls-mtls.md`, client valide 200, sans certificat/révoqué
refusés, 5 tests), parcours intégral (`rapport-i12-parcours.md`, 1 test 2,26 s). Contrat :
[`adaptateurs-i12.md`](../docs/implantation/adaptateurs-i12.md). Limites nommées : FUSE ABI
x86_64/glibc via ctypes sans en-têtes, OntoWave cible externe absente (vue neutre), ACME non
géré, CRL manuelle, PBKDF2 10k local, file sans bail de worker.
