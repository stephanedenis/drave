# I10 — Interfaces : parité console/API 12/12, refus 4/4, sécurité 15/15, UI sans CDN

> **Ligne de roadmap** : I0.5 · **Date** : 2026-12-16 · **Verdict** : ✅ **un routeur, trois
> adaptateurs** — **12/12** commandes donnent la réponse canonique identique en console
> (`--json`) et en API HTTP (`POST /api/v1/commande`), **4/4** refus sont mappés
> (console 3↔422, 5↔400), **15/15** contrôles de sécurité et d'UI passent, le **shell** répond.
>
> **Dispositif** : CPU seul, bibliothèque standard (`http.server`, `urllib`, `http.client`),
> aucun modèle, hors ligne ; routeur [`commandes.py`](../tools/interfaces/commandes.py), console
> [`console.py`](../tools/interfaces/console.py), serveur [`serveur.py`](../tools/interfaces/serveur.py),
> UI [`vues/`](../tools/interfaces/vues/), schémas
> [`drave-requete-v1.json`](../tools/schemas/drave-requete-v1.json) et
> [`drave-reponse-v1.json`](../tools/schemas/drave-reponse-v1.json), mesure
> [`mesure_interfaces.py`](../tools/interfaces/mesure_interfaces.py), tests
> [`test_interfaces.py`](../tools/tests/interactions/test_interfaces.py), porte
> [`porte-interfaces.sh`](../tools/porte-interfaces.sh), JSON brut
> [`i10-interfaces.json`](i10-interfaces.json). Fiche :
> [`I10-interfaces.md`](../docs/pilotage/backlog/I10-interfaces.md).

## Ce qui est mesuré

| mesure | résultat | conditions |
|---|---:|---|
| **parité console ↔ API** | **12/12** | même requête : JSON CLI `--json` = réponse HTTP = réponse `exec` |
| commandes couvertes | 12 | `sante`, `version`, `capacites`, `format.{lire,rendre,miroir,detecte}`, `action.interpreter` (2 surfaces), `module.{route,substituer}`, `interaction.rejouer` |
| **refus** console ↔ HTTP | **4/4** | usage `module.route` vide : 5↔400 ; format inconnu : 3↔422 ; hors domaine : 3↔422 ; commande inconnue : 5↔400 |
| **sécurité / UI** | **15/15** | voir ci-dessous |
| shell | **ok** | `shell` avec `sante` puis `quitter` → code 0, `sante : ok` |

**Les 15 contrôles de sécurité et d'UI** : UI 200 ; UI sans `http://`/`https://` externe ;
UI charge `/app.js` ; `Cache-Control: no-store` (UI et API) ; `X-Content-Type-Options: nosniff` ;
CSP `default-src 'self'` ; `/app.js` 200 et appelle `/api/v1/commande` ; JS sans `innerHTML`
(utilise `textContent`) ; `GET /api/v1/sante` 200 ; `GET` inconnu 404 ; `POST` inconnu 404 ;
`Host: evil.example` → 403 ; `Origin: http://evil.example` → 403 ; corps > 1 Mio → 413 ;
`Cache-Control: no-store` sur la réponse d'API.

**Le contrat.** Toute requête `{schema:"drave.commande", version:1, commande, params}` est
validée (clés fermées, commande connue, params objet) puis routée vers un noyau ; la réponse
`schema:"drave.reponse"` porte `statut`, `resultat`, `rsn` (extrait du corps/état), `refus`,
`trace`, `cout`. Aucune durée n'entre dans la réponse : la parité est exacte, pas « à la
latence près ».

## Les contrôles négatifs

- **commande inconnue** → `COMMANDE_INCONNUE`, console 5, HTTP 400 ;
- **paramètre manquant** (`format.lire` sans `surface`) → `PARAMS_INVALIDE`, console 5, HTTP 400 ;
- **refus métier** (format inconnu, module hors domaine) → console 3, HTTP 422 ;
- **Host hors allowlist** → 403 `HOTE_REFUSE` ;
- **Origin hors allowlist** → 403 `ORIGINE_REFUSEE` ;
- **corps > 1 Mio** → 413 `CORPS_TROP_GRAND` ;
- **chemin inconnu** → 404 `CHEMIN_INCONNU` ;
- **UI sans logique** : le JS ne fait qu'afficher ; le test vérifie `textContent` et l'absence de
  `innerHTML`, et la porte `Grep` interdit une ressource externe dans l'UI.

## Ce qui pourrait le rendre faux

- **parité mesurée sur le même processus** : le CLI est un sous-processus et le serveur un autre,
  mais les deux importent le même code ; un adaptateur réécrit (par exemple une UI qui
  post-traiterait la réponse) casserait le test — c'est le but.
- **12 commandes** : la parité porte sur les commandes du programme I présentes au 16/12 ; I11
  ajoute ses commandes et mesure sa propre parité (3/3).
- **pas de TLS ni d'authentification** : le serveur est local (`127.0.0.1`), `Host`/`Origin` sont
  les garde-fous ; l'exposition réseau est I12.
- **CSP avec `'self'`** : les vues sont servies par le serveur ; pas de CDN, pas de police
  externe ; une UI qui chargerait un script distant serait refusée.
- **body 413** : le serveur répond sans lire le corps et ferme la connexion (`Connection: close`).

## Limites nommées

- Console : le REPL `shell` est minimal (lignes, pas d'historique ni d'édition) ; les commandes
  typées et `exec --requete` couvrent le contrat.
- UI : une seule page générique (textarea JSON + panneau RSN/trace) ; I11 fournit les exemples.
- Pas de multi-utilisateur, pas de sessions serveur (l'interaction reste sans état ou rejouée).

## Reproduire

```bash
bash tools/porte-interfaces.sh
python3 -m tools.interfaces.mesure_interfaces --mesure reports/i10-interfaces.json
```

## Fichiers

- [`tools/interfaces/commandes.py`](../tools/interfaces/commandes.py) — routeur unique et enveloppe.
- [`tools/interfaces/console.py`](../tools/interfaces/console.py) — sous-commandes, `exec`, `shell`.
- [`tools/interfaces/serveur.py`](../tools/interfaces/serveur.py) — API HTTP et UI locale.
- [`tools/interfaces/vues/`](../tools/interfaces/vues/) — `index.html`, `app.js`, `style.css`.
- [`tools/interfaces/mesure_interfaces.py`](../tools/interfaces/mesure_interfaces.py) — mesure.
- [`tools/tests/interactions/test_interfaces.py`](../tools/tests/interactions/test_interfaces.py) — tests.
- [`tools/porte-interfaces.sh`](../tools/porte-interfaces.sh) — porte I10 (+ I11).


## Extensions A15/A16/A19/A23 (16/12)

- **A15** : module `tools/interactions/validation.py` (mini-validateur JSON Schema stdlib :
  type/const/enum/required/properties/additionalProperties/items/pattern/minimum/maximum/oneOf),
  CLI `--liste`/`--fichier`, tests `test_validation_schemas.py` (3 tests) en plus de
  `test_schemas_json.py` ; 16 schémas `drave-*-v1` et enveloppes réelles validés.
- **A16** : UI étendue — boutons d'exemple Markdown, socle, promotion, session ; statut HTTP
  et code de refus affichés par `textContent` ; champ jeton `password` non conservé ; sécurité
  statique 15/15 inchangée (`test_interfaces` vert).
- **A19** : banc de performance reproductible [`rapport-i10c-performance.md`](rapport-i10c-performance.md) et
  [`i10c-performance.json`](i10c-performance.json) : 7 commandes en processus (p50 0,005–0,490 ms),
  HTTP local GET p50 1,147 ms / POST p50 1,392 ms, contrôle négatif 50/50 `COMMANDE_INCONNUE`
  (0,003 ms), serveur arrêté proprement ; limites : rafales courtes, 127.0.0.1, machine partagée,
  pas de charge longue.
- **A23** : test d'intégration bout-en-bout
  `test_integration_bout_en_bout.py` (3 tests : formats→action→module→schémas ; socle→promotion
  ; session HTTP interaction→exécuteur→annulation→audit→refus) ; il a révélé un faux positif de
  détection HTML sur un JSON contenant `<html>`, corrigé dans `formats.py` (détection par préfixe).

- **A149/A150/A168 (16/12)** : `test_fuzz_commandes.py` (2 tests, 0,03 s, **250 requêtes**
  aléatoires) : le routeur ne lève jamais, enveloppes valides, 9 refus négatifs nommés ;
  il a révélé 3 bords **corrigés en A150** : entiers >4300 chiffres dans `schema`/`version`
  (`_court` tronqué), format d'action non textuel (`FORMAT_ACTION_INCONNU` au lieu de
  `TypeError`), `ttl_s=10**5000` (`CONFIG_INVALIDE` au lieu de `OverflowError`) ;
  `test_api_executeur.py` (8 tests, 0,66 s) : les 3 capacités via l'API (morpion ok/refus,
  maths ok/refus, traduction `PERMISSION_REFUSEE`/`CONFIRMATION_REQUISE`/`EFFET_NON_VERIFIABLE`),
  cycle session exécuteur (exécution, annulation, audit, rejeu `rejoue:true`), budget 0,
  jetons 401/403, aucune 500 ; note : exécution directe HTTP sans session → idempotence éphémère
  (`rejoue:false`), annulation via session uniquement.
- **A294/A295/A297/A298 (16/12)** : `test_fuzz_socle_diff_lire.py` (3 tests, 0,031 s : 150
  appels + 10 négatifs + positif) a révélé 2 surrogates non encodés dans dictionnaire/objet
  corrigés en A298 (I06) ; `test_fuzz_commandes_v2.py` (3 tests, 0,073 s, seed 20261217,
  300 requêtes + 10 hostiles) aucun bug ; `test_fuzz_sessions_evenements.py` (4 tests,
  0,008 s, 150 appels) + A297 : 3 bugs sessions corrigés (I12).
- **A295/A297 (16/12)** : `test_fuzz_commandes_v2.py` (3 tests, 0,073 s, seed 20261217 :
  300 requêtes + 10 hostiles + 2 positives, aucun `ERREUR_INTERNE`/Traceback/fuite,
  déterminisme, enveloppes valides) ; `test_fuzz_sessions_evenements.py` a révélé 3 bords
  sessions corrigés en A297 (ci-dessous I12) : `max_noeuds` géant, contexte non dict,
  événement à entier géant, message `genre` géant → refus nommés.
- **A285/A286 (16/12)** : `test_http_brut_malforme.py` (4 tests, 1,43 s : **21 requêtes HTTP
  brutes** — ligne vide, méthode 10k, chemin 8000, requête 70k, HTTP/9.9, en-tête sans `:`,
  CRLF/LF nus, Host absent/invalide, valeur 20k, chunked valide/invalide/tronqué, double
  Content-Length, pipelining, octets non UTF-8/NUL, URI absolue, fermeture brutale — codes
  observés {200,400,403,404,414,501,505}, fermeture propre, aucun 500/hang/Traceback, santé
  200 après chaque cas, arrêt <2 s) ; sonde hors test : fermeture client après requête sans
  lecture → `BrokenPipeError` non capturé (`serveur.py:_send`) ; **A286** avale proprement
  `BrokenPipeError`/`ConnectionResetError`/`ConnectionAbortedError` dans `_send` et
  `handle_error`, test dédié sans traceback dans stderr.
- **A278/A279/A280 (16/12)** : `test_fuzz_executeur.py` (3 tests, 0,16 s, 200 combinaisons) a
  révélé **33 exceptions/200** sur entrées malformées : contexte non dict (`dict(str)`),
  capacité/cible/empreinte/état entiers géants (`ValueError` 4300 chiffres), permissions
  action/contexte mal typées (`list(int)`, `set(dict)`), effet `code` liste (unhashable),
  budget géant ; **A280** valide contexte/permissions/effets/budget/capacité et rend des refus
  nommés (`CONFIG_INVALIDE`, `ACTION_INVALIDE`, `BUDGET_INVALIDE`, `EFFET_NON_VERIFIABLE`,
  `PERMISSION_REFUSEE`) sans exception ; `test_fuzz_socle_promotion.py` (3 tests, 0,13 s,
  200 appels) a révélé le `TypeError` de `socle.decoder` sur `dictionnaire.version` non
  textuelle → **A280** `_valide_objet` exige des références textuelles (`OBJET_INVALIDE`),
  surrogates isolés refusés (`TEXTE_INVALIDE`/`DICTIONNAIRE_INVALIDE`), `min_contenus` de
  promotion <2 ou non entier/bool → `SEUIL_INVALIDE`, `annuler` id non textuel →
  `ANNULATION_INCONNUE` ; 24 tests socle/promotion/exécuteur/console verts.
- **A275/A276/A277 (16/12)** : `test_fuzz_machine_interaction_v2.py` (3 tests, 1,92 s :
  **300 séquences / 3 587 transitions**, seed 20261216, budgets 1–8 ; statuts ouvert 1249,
  interrompu 998, epuise 980, settled 445, clarification 123, confirmation 92 ; 0 violation,
  graphe sans orphelin, empreintes/budget ok) ; `test_fuzz_modules_routage.py` (5 tests,
  0,019 s, 200 combinaisons) a révélé **2 bugs réels** corrigés en A277 : `substituer` avec id
  dict/list levait `TypeError: unhashable type` (→ `MODULE_INCONNU` + `_court`), `route` avec
  clés mixtes levait `TypeError` sur `sorted` (→ clés formatées sûres) ; 9 modules, 18
  substitutions, route/manifeste/domaine verts.
- **A272/A273 (16/12)** : `test_charge_tls_roles.py` (1 test, 1,84 s : **120 requêtes HTTPS**
  6 threads × 20 avec rôles alice/bob → 90×200, 20×401 `JETON_MANQUANT`, 10×404, 0×500,
  p50 46,6 ms / p95 57,6 ms / max 64,7 ms, jetons absents, arrêt 0,46 s sans thread résiduel) ;
  `test_sessions_concurrence_redemarrage.py` (1 test, 0,35 s : 8 threads créent 16 sessions
  (10 interaction + 6 exécuteur), 40 événements + 8 opérations morpion, redémarrage →
  audits/états identiques, 0600, aucun `.tmp.*`, `SESSIONS_ILLISIBLE`/`SESSION_INCONNUE`).
- **A263/A269/A270/A271 (16/12)** : `test_executeur_12_actions.py` (9 tests, 0,095 s : les 12
  actions canoniques → 10 ok + 2 refus nommés `PRECONDITION_FAUSSE` sur les 2 formules maths
  (`x^2+3x`, `sqrt(144)` : variable absente) ; refus permission/confirmation/effet non
  vérifiable/budget/action invalide/verbe inconnu ; idempotence `rejoue:true`) ;
  `test_fuzz_detection_formats.py` (4 tests, 0,22 s, 400 chaînes : aucun bug) ;
  `test_fuzz_actions_detection.py` (3 tests, 0,19 s, 300 surfaces) a révélé **2 bugs réels**
  corrigés en A271 : `shlex.split` non protégé dans `detecte`/codec console (guillemets cassés →
  `ValueError`), `encode("utf-8")` sur surrogate isolé (`UnicodeEncodeError`) → refus
  `FORMAT_ILLISIBLE` nommé et comptage d'octets sûr `_octets`.
- **A252/A254/A259 (16/12)** : `test_http_limites_corps.py` (6 tests, 1,08 s : Content-Length
  absent/0/négatif/non numérique → 400, corps JSON invalide/liste → 400, corps > 1 Mio → 413
  `CORPS_TROP_GRAND` sans blocage, santé après chaque groupe) ; `test_proprietes_formats_v2.py`
  (6 tests, 0,26 s : 60 corps × 6 formats = 360 cas fidélité/miroir/empreinte/annotation/
  détection/déterminisme + 18 négatifs + XML DOCTYPE, aucun bug) ; `test_charge_http_finale.py`
  (5 tests, 0,96 s : **200 requêtes** 8 threads × 25 → 180×200, 20×404 nommés, 0×500,
  p50 9,84 ms / p95 60,25 ms / max 87,59 ms, serveur sain, arrêt <2 s).
- **A248/A251 (16/12)** : `test_api_enveloppes_valides.py` (5 tests, 0,69 s : GET sante/version/
  capacites/diagnostic/UI/404, 17 commandes POST, REST sessions, refus 401/403/400/422/404/JSON
  cassé ; toutes enveloppes `drave.reponse` valides, aucune 500) a révélé **2 schémas
  manquants** : `drave.info` et `drave.dictionnaire` ; **A251** ajoute
  `tools/schemas/drave-info-v1.json` (version polymorphe `1` ou `"0.1.0"`) et
  `tools/schemas/drave-dictionnaire-v1.json` (noyau/contenus/patchs) ; catalogue : **19
  fichiers, 36 clés** `charger_schemas()` ; tests A242 (tolérance `drave.info`) et A199
  (compteurs 36) adaptés ; validation/cohérence vertes.
- **A227r (16/12)** : `test_fuzz_http_methodes.py` (1 test, 0,65 s, **82 requêtes** : méthodes
  GET/POST/PUT/PATCH/DELETE/HEAD/OPTIONS/inconnue, chemins `../`, `%2e%2e`, query, URL 2000
  car., Host/Origin invalides, JSON `null`/`[]`/`{`/invalide) : distribution
  `{200:4, 400:24, 403:5, 404:11, 422:1, 501:37}`, aucune 500/Traceback, serveur sain après
  la série, arrêt <2 s, méthode inconnue → 501, JSON cassé → 400.
- **A242/A249 (16/12)** : `test_schemas_metadonnees.py` (8 tests, 0,016 s : 17 fichiers
  `drave-*.json`, 16 `schema.const` distincts, 33 clés `charger_schemas()`, `$schema`/`title`/
  `required`/`$ref`/types/unicité `$id` et couples, contrôle positif/négatif
  `verifier_schema` ; exception de nommage documentée `drave-requete-v1.json` →
  `drave.commande`) ; **A249** `pyproject.toml` complété (`tools.jeux`, `.codecs`, `.regles`,
  `lexique_multilingue.json`) et garde-fou dans `test_paquet_programme_i.py`.
- **A225/A226/A241 (16/12)** : `test_cli_serveur_tls_roles.py` (5 tests, 2,7 s : CLI `serve`
  TLS auto-signé + `--jetons-fichier`/env `DRAVE_*`, rôles alice/bob, Host/Origin, fichiers
  0600, jetons absents, arrêt propre sans orphelin, cert sans clé → échec rapide) ;
  `test_api_ttl_quota.py` (5 tests, 1,58 s : TTL court → `SESSION_EXPIREE` (interaction et
  exécuteur), `ttl_s` invalide → `CONFIG_INVALIDE`, quota remis à zéro après fenêtre et
  compteurs par identité, purge/persistance après expiration sans résurrection ; nuance :
  purge paresseuse si arrêt avant requête) ; `test_reports_json_valides.py` (4 tests, 0,89 s :
  **1583 JSON** `reports/*.json` vérifiés, 3 hérités hors programme I à NaN non standard
  (`NAN_CONNUS`: atomes-prediction*.json, ecart-natif-nipada.json), JSON programme I
  déterministes/non vides, contrôle négatif).
- **A222/A223/A228 (16/12)** : `test_fuzz_validation_schemas.py` (8 tests, 0,12 s : 300
  instances × 33 schémas = 9 900 appels + 300 enveloppes, seed 20261216) a révélé **3 bugs réels
  du validateur**, corrigés en A228 : `const`/`enum` confondaient `true`/`1` (`_egal_json`),
  `repr` d'un entier >4300 chiffres levait `ValueError` (`_court`), champ `schema` non
  hachable/liste/dict levait `TypeError` (garde type) ; 18 tests validation/schémas verts.
  `test_cli_serveur.py` (5 tests, 1,33 s) : serveur CLI `console serve --port 0` réel, arrêt
  propre, jeton + `/api/v1/diagnostic` 16/16 sans fuite, `DRAVE_HOTES`, persistance
  `DRAVE_SOCLE`/`DRAVE_SESSIONS` 0600 + redémarrage, port occupé → code 1 rapide sans orphelin.
- **A206/A207/A221/A224 (16/12)** : `test_artefacts_socle.py` (6 tests, 0,04 s : JSONL,
  sidecar et `.lock` en 0600, aucun `.tmp.*`, autre répertoire isolé, refus sans écriture) ;
  `test_shell_typed_etendu.py` (5 tests, 0,7 s : diagnostic, socle/promotion, exécuteur,
  cycle sessions en mémoire, JSON cassé) — a révélé que le socle en mémoire n'était pas
  partagé entre commandes du même shell ; **A224** le partage par processus (promotion en
  mémoire cohérente, `socle.version` D1, `DEJA_PRESENT`, `socle.lire`) ; `test_api_socle_corrompu.py`
  (3 tests, 1,73 s : sidecar corrompu → 422 `DICTIONNAIRE_ACTIF_INVALIDE` sans réparation,
  routes santé/diagnostic vivantes, JSONL corrompu → `SOCLE_CORROMPU`) ;
  `test_validation_schemas.py` CLI `--liste`/`--fichier` ajouté (A204).
- **A201 (16/12)** : `test_parcours_complet.py` (1 test, 3,88 s) : parcours utilisateur complet
  sur serveur TLS éphémère avec rôles alice/bob + allowlist `exemple.local` + socle/sessions
  temporaires : auth/diagnostic 16/16/UI, 6 formats (rendre/lire/auto), action/module,
  socle→candidats→promotion (D1, sidecar 0600, DEJA_PRESENT, VERSION_DICTIONNAIRE, diff),
  sessions interaction/exécuteur (exécution, annulation, audit, escalade 403), redémarrage
  serveur TLS (D1, sessions retrouvées, jetons absents), 7 contrôles négatifs, aucune 500,
  arrêt propre <2 s ; aucun écart.
- **A187/A199 (16/12)** : `test_api_tls_reseau.py` (6 tests, 4,34 s) : combinaison TLS
  auto-signé + rôles multi-jetons + allowlist `exemple.local` + quota/identité + diagnostic
  16/16 ; Host/Origin https ok, evil 403, HTTP en clair échoue sur port TLS, rôles et
  non-élvation, jetons non divulgués, arrêt propre <2 s. `test_coherence_catalogue_diagnostic.py`
  (15 tests, 1,21 s) : catalogue == diagnostic (6 formats, 9 modules, 3 capacités, 34 commandes,
  33 schémas, dictionnaire `9379c6c6…`), CLI `--porte`/`--json` cohérents, API
  `/api/v1/diagnostic` mêmes `n_ok/n_total`, 7 contrôles négatifs sans faux vert ; note :
  `CAT.verifier(catalogue)` rend une `list[str]` (vide si valide).
- **A171/A172/A173 (16/12)** : `test_fuzz_cli_argv.py` (8 tests, 3,26 s, **80 invocations**
  CLI, seed 20261216 : codes {0,1,3,4,5}, aucun `Traceback`, JSON valide, jeton non divulgué,
  4 contrôles négatifs) ; `test_fuzz_shell.py` (7 tests, 1,9 s, 4 scripts / **98 lignes**,
  seed 20261216) : a révélé un **bug réel** — un JSON invalide dans `exec --requete` tuait le
  shell (SystemExit 5 hors capture) ; **corrigé** dans `shell()` (`SystemExit` de
  `_construire_requete` rattrapé, le shell continue) ; 7/7 verts après correctif ; `A24`
  `test_schemas_commandes` réordonné (`socle.lire` avant la promotion qui réécrit les ids).
- **A148/A175/A177 (16/12)** : `test_cli_sessions_typed.py` (3 tests, 3,3 s, 4 processus CLI :
  sessions typées persistantes `DRAVE_SESSIONS` 0600, cycle interaction complet, cycle exécuteur
  avec rejeu `PRECONDITION_FAUSSE`, annulation, audit relu, refus) ; **A175/A177**
  `test_concurrence_promotion.py` (4 promotions concurrentes via le routeur : **4/4 ok**,
  JSONL réécrit atomiquement sous D1, sidecar valide 0600, 12 objets décodables, re-promotion
  `DEJA_PRESENT`) — a révélé et corrigé le bug de ré-encodage des objets D0 après promotion
  persistée (A177) ; `test_socle_sidecar.py` adapté (ancien id D0 → `OBJET_INCONNU`, objet D0
  fourni → `VERSION_DICTIONNAIRE`, JSONL réécrit sous D1).
- **A121r/A124/A127/A132/A146 (16/12)** : `test_fuzz_formats_nouveaux.py` (3 tests, 0,16 s :
  360 surfaces adversariales markdown/xml/csv + 120 roundtrips, aucun bug) ;
  `test_cli_promotion_sidecar.py` (2 tests, 2,9 s, 17 sous-processus CLI : promotion
  persistant D1, DEJA_PRESENT, VERSION_DICTIONNAIRE, fait incomplet sans écrire) ;
  `test_socle_sidecar.py` (5 tests, 0,04 s : sidecar 0600, rechargement, JSONL absent, **A146**
  sidecar corrompu → `DICTIONNAIRE_ACTIF_INVALIDE`, pas de repli D0) ;
  `test_paquet_programme_i.py` (19 tests, 0,84 s : pyproject/package-data, 24 modules, 34
  commandes, 6 formats, 9 modules, schémas, contrôle négatif `verifier_paquet` ; note
  `natif_multisurface` importe numpy alors que `dependencies=[]`) ; **A249** : `pyproject.toml`
  déclare aussi `tools.jeux`, `tools.jeux.codecs`, `tools.jeux.regles` et
  `lexique_multilingue.json` (morpion embarqué dans la roue) ; reste la dépendance numpy
  implicite de `natif_multisurface`.
- **A141 (16/12)** : route `GET /api/v1/diagnostic` (même auth/quota que l'API) rendant
  l'enveloppe `drave.reponse` du diagnostic 16/16 ; `test_api_diagnostic.py` (3 tests, 1,67 s) :
  401 sans jeton / 200 avec jeton non divulgué, serveur local sans jeton, quota 1 → 429.
- **A116/A118/A122 (16/12)** : `test_ui_exemples_http.py` (5 tests, 0,6 s) : les 9 exemples
  d'`app.js` envoyés en HTTP réel → 8 `ok`, traduction `TRADUCTION_NON_FIDELE` 422, formats
  markdown/xml/csv dans `sante`, session_id, 2 refus négatifs ; `test_api_socle_promotion.py`
  (3 tests, 2,3 s) : socle→candidats→promotion→DEJA_PRESENT→VERSION_DICTIONNAIRE→diff→
  persistance JSONL/redémarrage, 401/OBJET_INCONNU/CIBLE_INVALIDE ; **A122** commande console
  `--json diagnostic` (statut ok, 16/16, test CLI).
- **A113 (16/12)** : `test_integration_formats_cli.py` (4 tests, 5,7 s, **33 sous-processus
  CLI**, 39 vérifications) : pour les 6 formats, `rendre` → `lire --format` → `miroir` →
  `detecte` (24 appels), auto-détection sans `--format` (6), parité CLI↔`commandes.executer`
  (6), 3 contrôles négatifs (`FORMAT_INCONNU`, `FORMAT_ILLISIBLE`, `CORPS_FLOTTANT`) ;
  aucun écart, détection non ambiguë des 6 préfixes.
- **A110 (16/12)** : `ServeurDrave` (`request_queue_size=128`, `daemon_threads`) et `Origin`
  http **ou** https sur hôte autorisé (`evil`/`null` toujours 403) ; `test_serveur_ameliorations.py`
  (7 tests, 2,93 s) : rafale 8×10 GET sante **80/80** 200, TLS https/http Origin, arrêt propre
  clair/TLS <2 s ; 32 tests croisés (contrats/hôtes/interfaces/audit) verts. Limites : allowlist
  par hôte et non par schéma, certificat auto-signé de test.
- **A92 (16/12)** : `test_fuzz_http.py` (seed 20261216, **80 requêtes** déterministes :
  10 méthodes × chemins variés/API/sessions/`%`/`..`/500 car./`//`, Content-Length -1/abc/0/
  >1 Mio sans corps, JSON tronqué ; 36 via http.client + 44 socket brut ; **aucun 500**, aucun
  `Traceback`, serveur vivant 200 après chaque requête, aucun thread résiduel, arrêt <2 s) ;
  3 contrôles négatifs nommés (Host 403, JSON invalide 400, chemin 404) ; 3 tests, 1,24 s.
- **A65 (16/12)** : allowlist d'hôtes supplémentaires (`creer_serveur(..., hotes_supplementaires=...)`,
  `--hotes` / `DRAVE_HOTES`) : Host/Origin supplémentaires acceptés (nom, port, Origin http),
  `evil.example` toujours 403, entrées invalides `ValueError`, 10 tests dédiés ; 127.0.0.1 et
  localhost toujours acceptés. Limites : Origin limité au schéma http, IPv6 non crocheté inchangé.
- **A39 (16/12)** : `tools/interfaces/audit_securite.py` + `rapport-i10e-securite.md` /
  `i10e-securite.json` : **13/13** contrôles (statique serveur/vues/0600 ; HTTP `/` 200 +
  en-têtes ; Host/Origin 403 ; jeton 401/403/200 non divulgué ; JSON invalide 400 ; 413 ;
  404 ; quota 429 + `Retry-After` ; jeton absent des fichiers 0600), 3 tests, 0,24 s,
  aucune faille réelle ; limites : motifs statiques, pas de TLS/chunked/DELETE/quota reset.
- **A61/A74/A78 (16/12)** : `tools/interfaces/catalogue.py` (CLI `--json`/`--porte`/`--mesure` :
  6 formats, 9 modules, 3 capacités, 34 commandes, 36 clés de schémas, dictionnaire `socle-v1`,
  4 contrôles négatifs ; test 4 tests, 0,53 s) ; `test_drvm_modeles.py` (2 tests : modèle absent
  `MODELE_DRVM_ABSENT` + déterminisme) ; exemple XML ajouté au guide (A78).
- **A42/A56 (16/12)** : `test_api_contrats.py` (**9 tests, 44 requêtes**, 1,69 s) couvre
  17 couples méthode+chemin : 7 routes GET (statut, Content-Type, Content-Length, nosniff,
  no-store, CSP), jeton 401/403/200 et serveur sans jeton, cycles complets interaction (6
  étapes) et exécuteur (4 étapes), 4 erreurs de chemin (422/404), 5 corps/méthodes invalides
  (400), sérialisation UTF-8/`schema`/`statut`/refus nommés, absence de `Traceback`/fuite de
  jeton, arrêt propre sans thread bloquant ; aucun écart. **A56** : `--min-contenus` ajouté à
  la console typée `promotion promouvoir` (parité testée, refus au seuil).
- **A44/A46/A48 (16/12)** : `test_shell_console.py` (6 tests, 1,25 s : démarrage/ligne par
  ligne/`quitter`, 9 commandes simples, continuité après commande inconnue/refus/ligne
  illisible, groupes étendus `socle`/`promotion`/`session` persistants en processus, EOF sans
  blocage, aucune fuite de `DRAVE_API_TOKEN` ni fichier écrit) ; **A46** `charger_schemas()`
  charge tous les `drave-*.json` (annotation v1/v2 conservées sous `@1`/`@2`, v2 par défaut,
  sélection par `version`) ; **A48** exemples complets Markdown/promotion/session dans le guide.
- **A35 (16/12)** : `test_doc_exemples.py` (9 tests, 3,5 s) : 21 lignes console du guide parsées, 4 commandes JSON dans `C.COMMANDES`, 16 exemples console exécutés en sous-processus (statut `ok`), 1 refus documenté `TRADUCTION_NON_FIDELE`, 2 contrôles négatifs, 13 portes/3 modules/26 tests du guide présents.
- **A36 (16/12)** : la console CLI lit `DRAVE_SESSIONS` et `DRAVE_SOCLE` : les sessions et le
  socle persistent entre processus (`test_cli_persistance.py` : 2 tests, 0,82 s ; création dans
  un processus, lecture/audit dans un second ; fichier sessions `0600` ; contrôle négatif
  `SESSION_INCONNUE` sans la variable).
- **A29/A30 (16/12)** : `rapport-i10d-concurrence.md` / `i10d-concurrence.json` — 8 threads ×
  20 = **160/160** POST `maths.calculer` (p50 ~8 ms, p95 ~14 ms, 136–141 req/s), 8 × 5 =
  **40/40 sessions** (40 ids uniques, persistance + reprise 40/40), contrôle négatif **40/40**
  refus HTTP 400 `COMMANDE_INCONNUE` (0 succès), 2 serveurs arrêtés proprement ; pic max ~1 s
  attribué à `request_queue_size=5` de `ThreadingHTTPServer` avec connexions neuves.
  `test_fuzz_adversarial.py` (seed 20261216) : 300 surfaces adversariales, 100 actions,
  20 séquences (138 événements), 10 textes socle → a trouvé un **bug réel** :
  `json.loads()` lève un `ValueError` nu sur un entier de >4 300 chiffres (Python ≥3.11), non
  rattrapé par `JSONDecodeError` dans `formats.JsonRsn.lire` et `actions._json_objet` (et
  propageait hors de `Session.evenement`). **Corrigé** : `(json.JSONDecodeError, ValueError)`
  rattrapé dans formats/actions/socle/sessions/serveur/console/commandes, et `Session.evenement`
  rend un refus nommé sur `(ValueError, TypeError, KeyError)`. Tests fuzz 9/9 et propriétés
  27/27 verts après correctif.
- **A31/A32 (16/12)** : `test_invariants_registres.py` (19 tests, 0,021 s) vérifie
  l'appariement formats↔modules↔domaines↔capacités, la réciprocité et l'intégrité des 34
  commandes/handlers, les manifestes fermés et les schémas référencés (0 anomalie) ;
  `test_ui_exemples.py` (3 tests, 0,556 s) vérifie les 9 exemples UI, le champ jeton non
  conservé, l'absence de ressource externe/danger (`innerHTML`/`eval`/`localStorage`), et les
  en-têtes HTTP servis (nosniff, no-store, CSP self).
- **A20b/A24/A26 (16/12)** : `test_proprietes_core.py` (actions/socle/interaction, 11 tests,
  0,062 s) ; `test_schemas_commandes.py` (4 tests, 0,216 s) valide `drave.reponse` et les
  schémas intérieurs pour **33/34 commandes** en `ok` (les 7 `session.*` en processus ; seule
  `traduire` n'a pas de cas `ok` en un appel : refus honnête `TRADUCTION_NON_FIDELE` ou
  professeur indisponible, ce qui est exercé) + 6 contrôles négatifs + validateur cassé rejeté ;
  **A46 (16/12)** : `charger_schemas()` conserve les deux versions sous `nom@version`
  (`drave.annotation@1`, `@2`) et sélectionne par le champ `version` ; `drave.annotation` pointe
  la v2 (test `test_validation_schemas`).
  `tools/interactions/diagnostic.py` : **16/16** contrôles (6 formats, 9 modules) (formats, modules, routes, schémas,
  34 commandes, dictionnaire valide, refus dictionnaire invalide), 3 tests, CLI `--porte`/`--json`.
