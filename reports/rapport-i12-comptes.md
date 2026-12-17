# Rapport I12 — comptes persistants + administration

> **Date** : 2026-12-17 · **Session** : e860c41f · **Mission** : A303
> **Ligne de roadmap** : I4.1 (I12 adaptateurs lourds) · **Statut** : livré et mesuré
> **Fiche** : [`I12-adaptateurs-lourds.md`](../docs/pilotage/backlog/I12-adaptateurs-lourds.md)

## Ce qui est livré

- **`tools/interfaces/comptes.py`** : magasin JSON persistant et atomique de comptes
  (`{nom, role, permissions, actif, sel, empreinte_jeton, algorithme, iterations, cree,
  modifie}`), écriture temporaire + `fsync` + `os.replace` en mode `0600`, verrou fichier
  inter-processus. Jetons **jamais en clair** : PBKDF2-HMAC-SHA256 salé (sel aléatoire de
  16 octets, 50 000 itérations par défaut, configurable par constructeur ou
  `DRAVE_PBKDF2_ITERATIONS` ; voir section 17/12), comparaison
  `hmac.compare_digest`. Rôles `admin`, `operateur`, `lecteur` et rôles personnalisés avec
  permissions explicites. Opérations : création, liste publique (sans `sel` ni
  `empreinte_jeton`), révocation, réactivation, rotation de jeton, changement de
  permissions/rôle. Refus nommés : `COMPTES_ILLISIBLES`, `COMPTE_INCONNU`,
  `COMPTE_EXISTANT`, `JETON_INVALIDE`, `PARAMS_INVALIDE`, `PERMISSION_REFUSEE` (via
  `exiger_admin`). Un fichier corrompu ou d'un schéma inattendu est refusé et n'est
  jamais réécrit.
- **`tools/interfaces/serveur.py`** : option CLI `--comptes-fichier` / env `DRAVE_COMPTES`
  (exclusive avec `--jeton` et `--jetons-fichier`, documentée dans l'aide et vérifiée par
  `ValueError`). Authentification Bearer vérifiée contre les comptes (rôles, permissions,
  quota par identité, non-élévation des sessions). Routes d'administration protégées
  admin : `GET /api/v1/comptes` (liste sans secrets), `POST /api/v1/comptes` (création,
  jeton rendu une fois), `DELETE /api/v1/comptes/<nom>` (révocation),
  `POST /api/v1/comptes/<nom>/jeton` (rotation), plus `POST /api/v1/comptes/<nom>/reactiver`
  et `POST /api/v1/comptes/<nom>/permissions`. Refus HTTP nommés : 401 `JETON_MANQUANT`,
  403 `JETON_REFUSE`/`PERMISSION_REFUSEE`, 404 `COMPTE_INCONNU`, 422 `COMPTE_EXISTANT`/
  `PARAMS_INVALIDE`/`COMPTES_ILLISIBLES`. Compatibilité totale conservée pour `--jeton`,
  `--jetons-fichier` et sans jeton ; aucune logique métier dans l'UI.
- **`tools/interfaces/console.py`** : sous-commandes typées
  `comptes creer|lister|revoquer|reactiver|rotation|permissions`, sur `--comptes-fichier`
  ou `DRAVE_COMPTES`, sortie `--json` en enveloppe `drave.reponse` (résultat
  `drave.comptes`), codes 0 (succès), 3 (refus métier), 5 (usage). Le REPL `shell`
  expose le groupe ; `serve` expose `--comptes-fichier`.
- **Tests** : trois fichiers dédiés `test_comptes_magasin.py`,
  `test_comptes_serveur.py` (dont un scénario TLS par comptes) et
  `test_comptes_console.py`.

## Mesures

| dispositif | résultat |
|---|---|
| `python3 -m unittest tools.tests.interactions.test_comptes_*` | **14/14**, **7,65 s** (< 10 s) |
| Tests existants concernés (`test_api_tls_reseau`, `test_cli_serveur_tls_roles`, `test_cli_serveur`, `test_api_contrats`, `test_api_diagnostic`, `test_serveur_ameliorations`, `test_hotes_reseau`, `test_ui_exemples_http`, `test_doc_exemples`) | **59/59**, 20,66 s |
| Tests complémentaires shell/HTTP (`test_shell_console`, `test_shell_typed_etendu`, `test_fuzz_shell`, `test_api_enveloppes_valides`, `test_http_limites_corps`) | **29/29**, 6,02 s |
| `bash tools/porte-interfaces.sh` | verte (8 tests, 34 commandes) |
| `bash tools/porte-i12.sh` | verte (jeton 5/5, quota 4/4, sessions 11/11, persistance 5/5, TTL 2/2, sessions persistées 8/8, multi-utilisateurs 8/8, TLS 3/3) |
| `bash tools/porte-i10b-parite.sh` | verte (parité 27/27, refus/dépendances 9/9, sécurité 15/15) |

## Contrôles négatifs

- fichier corrompu (`{pas du json`, mauvais schéma, compte incomplet) → refus
  `COMPTES_ILLISIBLES`, contenu d'origine intact (aucune réécriture) ;
- jeton absent du fichier et des listes ; `sel` et `empreinte_jeton` absents des listes
  et des réponses de liste ; aucun jeton dans stdout/stderr du serveur ;
- mauvais jeton 403, sans jeton 401, jeton révoqué 403 ; non-admin sur
  `/api/v1/comptes` 403 `PERMISSION_REFUSEE` ; compte inconnu 404 `COMPTE_INCONNU` ;
  doublon 422 `COMPTE_EXISTANT` ;
- non-élévation : un opérateur demandant `admin` ou un lecteur demandant `ecriture`
  obtient 403 `PERMISSION_REFUSEE` ;
- quota par identité : 3ᵉ requête d'Alice 429 `QUOTA_DEPASSE` + `Retry-After`, Bob
  200 sur la même fenêtre ;
- persistance : compte créé et compte révoqué survivent au redémarrage du serveur.

## Limites et ce qui pourrait rendre faux

- FUSE et OntoWave restent différés (inchangés).
- Les comptes vivent dans un fichier JSON local `0600` ; la protection repose sur les
  permissions du système de fichiers et le verrou `flock` (un seul écrivain actif à la
  fois). PBKDF2 à 50 000 itérations (section 17/12) reste un compromis local ; à durcir
  si exposition réseau au-delà de TLS local.
- Les routes d'administration supposent le mode comptes ; en mode `--jeton` ou sans
  jeton elles répondent 403 `PERMISSION_REFUSEE` (aucune administration ouverte).
- Un rôle personnalisé peut porter la permission `admin` : `est_admin` accepte le rôle
  `admin` ou la permission `admin` ; ne pas accorder `admin` par inadvertance.
- Un jeton fourni explicitement à la création n'est pas comparé aux comptes existants
  (collision volontaire possible) ; les jetons générés sont aléatoires (`secrets`).

## 17/12 — PBKDF2 renforcé/configurable et rotation

- **Avant** : `ITERATIONS = 10_000` (≈ 5,4 ms/hachage) ; comptes historiques à
  10 000 itérations ou champ `iterations` absent ; rotation réécrivait avec
  `self.iterations` (10 000 par défaut).
- **Après** : `ITERATIONS = 50_000` (×5). Configurable par `ComptesStore(iterations=...)`
  ou variable `DRAVE_PBKDF2_ITERATIONS` (entier > 0 ; priorité argument > env > défaut ;
  valeur invalide → `PARAMS_INVALIDE`). Le champ absent d'un fichier historique reste
  interprété comme 10 000 itérations.
- **Coût mesuré** (PBKDF2-HMAC-SHA256, sel 16 octets, médiane de 7 essais) :
  10 000 = **5,41 ms**, 50 000 = **27,19 ms**, 100 000 = **52,56 ms**. Le défaut
  100 000 a été essayé : 14,34 s pour les 3 suites comptes seules, trop proche de la
  cible ≤ 15 s ; 50 000 retenu (5× le coût historique, marge de temps).
- **Compatibilité et mise à niveau** : les comptes 10 000 (ou champ `iterations`
  absent) se vérifient toujours. Mise à niveau à la **rotation** et à la **première
  authentification réussie** (`authentifier`/`verifier_jeton`) lorsque
  `rec["iterations"] < self.iterations` : nouveau sel + empreinte + `iterations` cible,
  réécriture atomique sous verrou fichier, mode `0600` conservé, identité retournée
  inchangée, clair jamais écrit. Contrôles négatifs : un jeton refusé, un compte
  révoqué ou un fichier corrompu ne sont jamais réécrits ; format JSON
  `drave.comptes` v1 et jeu de clés inchangés.
- **Tests** : `test_comptes_magasin` 5/5, `test_comptes_serveur` 6/6,
  `test_comptes_console` 3/3 = **14/14 en 10,56 s** ; nouveau
  `test_comptes_pbkdf2.py` **7/7 en 0,56 s** ; total **21/21 en 11,31 s** (≤ 15 s).
- **Limites** : pas de calibration mémoire ni de fonction *memory-hard* (PBKDF2 seul,
  pas de paramètre mémoire ; Argon2/scrypt hors périmètre) ; le jeton en clair reste en
  mémoire Python le temps de la vérification ; stockage local JSON `0600` protégé par
  les permissions FS et `flock`.
- **Fichiers touchés** : `tools/interfaces/comptes.py`,
  `tools/tests/interactions/test_comptes_pbkdf2.py`, ce rapport.
