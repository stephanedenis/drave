# Programme I — la console, l'API et l'UI des interactions

> **Ce que ce document est.** La **notice d'usage** du programme I (formats, actions,
> interactions, socle sémantique, exécuteur, cas d'usage pilotes). Elle dit comment lancer la
> console, l'API HTTP et l'UI locale, quelles commandes existent, ce qu'elles garantissent et
> ce qu'elles ne font pas. La **théorie** est dans
> [`interactions-modules.md`](../theorie/interactions-modules.md), la **charte** dans
> [`programme-i.md`](../pilotage/programme-i.md), le **plan** dans
> [`plan-interactions.md`](../pilotage/plan-interactions.md), les **résultats** dans
> [`reports/`](../../reports/) (fiches `rapport-i*` et `rapport-interlingua-*`) et l'**état** dans
> [`en-cours.md`](../pilotage/en-cours.md).
>
> **État au 2026-12-18** : **I01–I13 mesurés/clos** — I09 clos par le négatif (17/12), I12 clos
> (17/12), **I13 Interlingua** mesuré (vagues 1–10, **713 tests**, porte `porte-interlingua`
> 128 tests ; voir [`programme-i.md`](../pilotage/programme-i.md) et
> [`rapport-interlingua-synthese.md`](../../reports/rapport-interlingua-synthese.md)) ;
> **hors ligne, CPU, bibliothèque standard**.

## 1. Démarrage

Tout se lance depuis la racine du dépôt, sans installation :

```bash
python3 -m tools.interfaces.console --version       # drave-interactions 0.1.0
python3 -m tools.interfaces.console --json sante    # formats, capacités, modules
python3 -m tools.interfaces.console shell           # REPL : sante, format … , quitter
python3 -m tools.interfaces.console serve --port 8765   # API + UI sur http://127.0.0.1:8765
```

La console, l'API et l'UI appellent **le même** routeur (`tools.interfaces.commandes.executer`) :
une requête donne la **même réponse canonique** par les trois voies (parité mesurée 12/12 pour
I10, 3/3 pour I11). Codes console : **0** succès, **3** refus métier, **4** dépendance absente,
**5** usage, **1** autre erreur.

## 2. Les commandes (console typée et `exec`)

Chaque commande accepte `--json` (réponse `drave.reponse` ; en mode humain, un refus va sur
`stderr`). `exec --requete JSON` exécute n'importe quelle requête `drave.commande` :

```bash
# I01 — formats
python3 -m tools.interfaces.console --json format lire '<html><body><h1>T</h1><p>Le chat dort.</p></body></html>' --format html
python3 -m tools.interfaces.console --json format rendre --corps '{"type":"document","titre":"T","paragraphes":["x"],"liste":[]}' --format console-texte
python3 -m tools.interfaces.console --json format miroir 'TITRE: T\nPARAGRAPHE: x\n' --format console-texte
python3 -m tools.interfaces.console --json format detecte 'TITRE: T\n'
python3 -m tools.interfaces.console --json format lire '# Titre' --format markdown
python3 -m tools.interfaces.console --json format lire '<document><titre>Titre</titre><paragraphes><p>Le chat dort.</p></paragraphes><liste><item>x</item></liste></document>' --format xml

# A13/A48 — commandes typées étendues
python3 -m tools.interfaces.console --json promotion detecter --texte 'Le dragon dort.' --texte 'Le dragon mange.'
python3 -m tools.interfaces.console --json session creer

# I02 — actions
python3 -m tools.interfaces.console --json action interpreter 'jouer case:4' --format commande-console
python3 -m tools.interfaces.console --json action interpreter '{"domaine":"morpion","verbe":"jouer","cible":"case:4","parametres":{}}' --format requete-http

# I05 — modules
python3 -m tools.interfaces.console --json module route --format html
python3 -m tools.interfaces.console --json module substituer format.html format.json-rsn

# I11 — cas d'usage
python3 -m tools.interfaces.console --json morpion lire 'XOX/.../...'
python3 -m tools.interfaces.console --json maths calculer '\frac{1}{3}+\frac{1}{6}'
python3 -m tools.interfaces.console --json maths resoudre '2x+3=7' --variable x
python3 -m tools.interfaces.console --json traduire 'Le chat dort.' --de fr --vers en --mode natif
```

`exec` couvre aussi les modules I03/I04/I06/I08 et l'interaction :

```bash
python3 -m tools.interfaces.console --json exec --requete '{"commande":"interaction.rejouer","params":{"evenements":[{"type":"demande","surface":"jouer case:4","format":"commande-console"}]}}'
python3 -m tools.interfaces.console --json exec --requete '{"commande":"socle.enregistrer","params":{"texte":"Le dragon dort.","langue":"fr"}}'
python3 -m tools.interfaces.console --json exec --requete '{"commande":"promotion.detecter","params":{"textes":["Le dragon dort.","Le dragon mange."]}}'
```

**Console typée étendue (A13)** : les modules I04/I06/I08 et les sessions ont leurs
sous-commandes typées, équivalentes au routeur et à `exec` :
`executeur executer --action JSON [--etat JSON] [--permission PERM] [--confirmation] [--budget N]` ;
`socle enregistrer|lire|decoder|diff|version|candidats` ; `promotion detecter|promouvoir` ;
`session creer|lister|evenement|executer|annuler|audit|fermer`. Exemple :
`python3 -m tools.interfaces.console --json socle candidats --texte "Le dragon dort." --texte "Le dragon mange."`

**Liste des commandes** : `sante`, `version`, `capacites`, `format.{lire,rendre,miroir,detecte}`,
`action.interpreter`, `module.{route,substituer}`, `interaction.rejouer`, `morpion.{lire,coup,decision}`,
`maths.{calculer,deriver,resoudre}`, `traduire`, `executeur.executer`, `socle.{enregistrer,decoder,diff,version,candidats}`,
`promotion.{detecter,promouvoir}`. Les capacités et formats sont déclarés dans
[`capacites.json`](../../tools/interactions/capacites.json),
[`formats.json`](../../tools/interactions/formats.json),
[`modules.json`](../../tools/interactions/modules.json), et les schémas dans
[`tools/schemas/`](../../tools/schemas/).

## 3. L'API HTTP et l'UI

```bash
python3 -m tools.interfaces.console serve --port 8765
curl -s http://127.0.0.1:8765/api/v1/sante
curl -s -X POST http://127.0.0.1:8765/api/v1/commande \
  -H 'Content-Type: application/json' \
  -d '{"schema":"drave.commande","version":1,"commande":"maths.calculer","params":{"formule":"\\frac{1}{3}+\\frac{1}{6}"}}'
```

- `GET /` : UI locale (HTML + JS vanilla, **sans CDN**) ; elle appelle uniquement l'API et
  affiche la réponse, la **RSN**, la **trace** et le **statut HTTP** avec `textContent`.
  Boutons d'exemple : format (HTML), action, morpion, maths, traduction, Markdown, socle,
  promotion, session ; champ **jeton** `password` non conservé.
- `GET /api/v1/{sante,version,capacites,diagnostic}` (`diagnostic` : contrôle de santé, 16 contrôles) ; `POST /api/v1/commande` avec une requête
  `{schema:"drave.commande", version:1, commande, params}`.
- **Réponse** `drave.reponse` : `{statut: "ok"|"refus"|"indisponible"|"erreur", resultat, rsn,
  refus, trace, cout}` ; codes HTTP `200`, `400` (usage), `422` (refus métier), `503`
  (dépendance), `500` ; `413` corps > 1 Mio, `404` chemin inconnu, `403` Host/Origin hors
  allowlist.
- **Sécurité** : écoute `127.0.0.1` par défaut, `Host`/`Origin` en allowlist, `Cache-Control:
  no-store`, `X-Content-Type-Options: nosniff`, CSP `default-src 'self'` ; aucune clé côté
  client. **Jeton optionnel** `--jeton` / `DRAVE_API_TOKEN` (401 manquant, 403 faux),
  **quota** `--limite-requetes N --fenetre S` (429 + `Retry-After`), **socle persisté**
  `--socle JSONL` / `DRAVE_SOCLE`, `--sessions JSON` / `DRAVE_SESSIONS` (aussi lus par la console CLI : persistance inter-processus des sessions et du socle), **rôles multi-jetons**
  `--jetons-fichier JSON` / `DRAVE_JETONS_FICHIER` (`{jeton: {nom, permissions}}` ; quota par
  identité ; escalade de permissions refusée **403**), **allowlist d'hôtes** `--hotes "a.local,b.local"` / `DRAVE_HOTES` (Host/Origin http ou https acceptés sur hôte autorisé ; file d'écoute 128) pour exposer le serveur (Host/Origin acceptés en plus de 127.0.0.1/localhost) ; entrées invalides refusées ; **TLS optionnel** `--cert/--cle` /
  `DRAVE_TLS_CERT`/`DRAVE_TLS_KEY` (TLS ≥ 1.2, HTTP en clair refusé) ; **comptes persistants**
  `--comptes-fichier`/`DRAVE_COMPTES` (rôles/permissions, CLI `comptes` + routes admin, I12 clos
  17/12) ; limites : ACME non géré, PBKDF2 local.
- **Sessions** (`I12`) : `POST /api/v1/sessions` `{genre:"interaction"|"executeur",
  permissions?, etat?}` → `{session_id}` ; `POST /api/v1/sessions/{id}/evenement` (interaction),
  `/executer` `{action, contexte?}`, `/annuler` `{execution_id}` (exécuteur) ;
  `GET /api/v1/sessions`, `GET /api/v1/sessions/{id}/audit`, `DELETE /api/v1/sessions/{id}`. Les sessions sont persistées en JSON atomique avec `--sessions FICHIER` / `DRAVE_SESSIONS` (mode `0600`) et reprises au redémarrage.
  L'UI propose un champ **jeton** (`password`, non conservé) envoyé en `Authorization: Bearer`.
  Les permissions d'une session sont accordées à la création (ou celles du rôle) et **ne
  peuvent pas être élargies** par une requête ; les sessions sont en mémoire (TTL, borne), le socle est sur
  disque si `--socle` est donné. Commandes équivalentes : `session.creer`, `session.lister`,
  `session.evenement`, `session.executer`, `session.annuler`, `session.audit`, `session.fermer`.

## 4. Ce que chaque brique garantit

| brique | commande / doc | résultat mesuré | limite nommée |
|---|---|---|---|
| **I01 formats** | `format.*` ([fiche](../theorie/interactions-modules.md)) | 6 formats, miroir 144/144, invariance 24/24, sonde format 0,1667 ([rapport](../../reports/rapport-i01-formats.md)) | 6 formats pilotes (dont `markdown`, `xml`, `csv`), corps `document` |
| **I02 actions** | `action.interpreter` | 12 actions × 3 surfaces, parité 12/12, 8/8 refus ([rapport](../../reports/rapport-i02-actions.md)) | 3 capacités, interprétation sans exécution |
| **I03 interaction** | `interaction.rejouer` | 36 demandes, 12 confirmations, invariance 12/12, clarification/annulation/rejeu ([rapport](../../reports/rapport-i03-interaction.md)) | en mémoire, transport-agnostique |
| **I04 exécuteur** | `executeur.executer` | 10/10 exécutions, effets 10/10, idempotence 10/10, annulations 4/4 ([rapport](../../reports/rapport-i04-executeur.md)) | journal en mémoire, 3 handlers |
| **I05 modules** | `module.route`, `module.substituer` | 9 modules, routage 9/9, domaines 9/9, substitution 18/18 ([rapport](../../reports/rapport-i05-modules.md)) | registre statique |
| **I06 socle** | `socle.*` | dictionnaire `socle-v1`, fidélité/déterminisme/traçabilité 10/10, 2 candidats, 7/7 refus ([rapport](../../reports/rapport-i06-socle.md)) | pilote local, pas de FUSE/POC E2 branché |
| **I07 corpus** | (banc) | invariance 12/12, sonde format 0,1667 (fuite 1,0), classe 1,0 → mélangée 0,0, actions 36/36 ([rapport](../../reports/rapport-i07-corpus-interactions.md)) ; **A3** 60 docs, 3 classes, 5 folds : format 0,1667, classe 1,0, mélangée 0,0, invariance 60/60 ([rapport](../../reports/rapport-i07-robustesse.md)) | corpus synthétique |
| **I08 promotion** | `promotion.*` | `dragon` 3 contenus promu, `à` refusé, patchs 4→1, ré-encodage 6/6 fidèle, 8/8 refus ([rapport](../../reports/rapport-i08-promotion.md)) | fait passé en paramètre, version SHA-256 |
| **I09 natif** | (banc) | ports N1/N2/N3 + A/B négatif (classique 1,0 vs 1,0/1,0/0,4), φ 12/12 ([rapport](../../reports/rapport-i09-natifs-multisurfaces.md)) ; **DRVM réel** (19 blocs, 126 tenseurs) en features top-5 : A/B négatif (1,0 vs 0,3333/0,5/0,5) ([rapport](../../reports/rapport-i09b-drvm.md)) ; **A301b `drave-n0`** MLP numpy entraîné (N1/N2 égalité 1,0, N3 0,1667 vs minimax 1,0, négatif écrit) ([rapport](../../reports/rapport-i09-drave-n0.md)) | **clos (17/12, négatif)** : tête hors DRVM, `torch`/B13-T15 absents |
| **I10 interfaces** | console/API/UI | parité 12/12, refus 4/4, sécurité 15/15 ([rapport](../../reports/rapport-i10-interfaces.md)) ; **A4** parité étendue 27/27, refus/dépendances 9/9 ([rapport](../../reports/rapport-i10b-parite-etendue.md)) ; **A19** performance ([rapport](../../reports/rapport-i10c-performance.md)) ; **A29** concurrence ([rapport](../../reports/rapport-i10d-concurrence.md)) ; **A39** audit sécurité 13/13 ([rapport](../../reports/rapport-i10e-securite.md)) | jeton/quota/sessions/TLS portés par I12 **clos (17/12)** ; un seul écrivain |
| **I11 cas d'usage** | `morpion.*`, `maths.*`, `traduire` | morpion 12/12 sans perte, maths 6/6 + refus 4/4, traduction natif refusé 4/4 / professeur 4/4 ([rapport](../../reports/rapport-i11-cas-usage.md)) | traduction native refusée (plancher chrF 39,6) ; maths sous-ensemble LaTeX ; morpion stateless |
| **I12 réseau/sessions** | `serve --jeton --limite-requetes --socle --sessions --comptes-fichier --ca-clients --crl` | jeton **5/5**, quota **4/4**, sessions **11/11**, persistance **5/5**, TTL **2/2**, sessions persistées **8/8**, multi-utilisateurs **8/8**, TLS **3/3**, concurrence **5/5** ([rapport](../../reports/rapport-i12-adaptateurs.md)) ; **comptes/admin**, verrou sessions, **FUSE noyau**, adaptateurs fichiers/OntoWave, file durable, **mTLS/CRL**, parcours intégral ([contrat](../implantation/adaptateurs-i12.md)) | **clos (17/12)** : FUSE ABI ctypes, OntoWave cible externe, ACME non géré, PBKDF2 local |

### Socle, promotion et dictionnaire actif

Avec `--socle` / `DRAVE_SOCLE`, `promotion.promouvoir` persiste le dictionnaire promu dans le
**sidecar** `socle.jsonl.dico.json` (écriture atomique, mode `0600`) : `socle.version` rend
alors la version promue, re-promouvoir le même token rend `DEJA_PRESENT`, décoder un objet
encodé sous l'ancienne version rend `VERSION_DICTIONNAIRE` ; un sidecar corrompu est refusé
`DICTIONNAIRE_ACTIF_INVALIDE` (pas de repli silencieux). Sans `--socle`, le socle vit **en mémoire pour le processus** (shell ou serveur) :
`enregistrer`/`lire`/`candidats`/promotion y partagent le même état (version promue,
re-promotion `DEJA_PRESENT`) mais rien n'est persisté et l'état disparaît à l'arrêt (A224). `GET /api/v1/diagnostic` (auth/quota) rend le diagnostic 16/16.

## 5. Ce que ce produit ne fait pas

- **Traduction native** : le décodeur RSN est sous le plancher chrF 39,6 ; `natif-rsn` rend un
  **refus nommé** `TRADUCTION_NON_FIDELE` ; `professeur-api` exige un client/clé côté serveur
  (non configuré par défaut). La RSN source est publiée en **observation** (`rsn_utilisee:
  false`).
- **Solveur général** : pas d'intégrale, somme, matrice, équation non linéaire ; refus nommés.
- **Adaptateurs I12 — limites nommées** : I12 est clos (17/12), mais FUSE est en lecture seule
  (ABI ctypes x86_64/glibc), OntoWave n'a que sa vue neutre (cible externe absente), ACME n'est
  pas géré, PBKDF2 local à 50 000 itérations, CRL manuelle sans expiration automatique.
- **Modèle natif réel** : I09 est clos (17/12, négatif) — `drave-n0` MLP numpy entraîné (N1/N2
  égalité 1,0, N3 0,1667 vs minimax 1,0, négatif écrit) ; la tête reste hors DRVM (`torch`/B13-T15
  absents).

## 6. Vérifier

```bash
for p in format action interaction modules interfaces executeur socle corpus-interactions promotion \
         natif-multisurface i07-robustesse i10b-parite i12; do
  bash tools/porte-$p.sh || echo "ROUGE : $p"
done
python3 -m tools.interfaces.mesure_perf --porte
python3 -m tools.interfaces.mesure_concurrence --porte
python3 -m tools.interactions.diagnostic --porte
python3 -m tools.interfaces.console --json diagnostic
python3 -m tools.interfaces.catalogue --porte
python3 -m tools.interfaces.audit_securite --porte
# ou les tests seuls
python3 -m unittest tools.tests.interactions.test_formats tools.tests.interactions.test_actions \
  tools.tests.interactions.test_interaction tools.tests.interactions.test_modules \
  tools.tests.interactions.test_interfaces tools.tests.interactions.test_cas_usage \
  tools.tests.interactions.test_i12 tools.tests.interactions.test_i07_robustesse tools.tests.interactions.test_i10b \
  tools.tests.interactions.test_executeur tools.tests.interactions.test_socle \
  tools.tests.interactions.test_corpus_interactions tools.tests.interactions.test_promotion \
  tools.tests.interactions.test_natif_multisurface tools.tests.interactions.test_console_etendue \
  tools.tests.interactions.test_socle_persistance tools.tests.interactions.test_perf \
  tools.tests.interactions.test_validation_schemas tools.tests.interactions.test_schemas_json \
  tools.tests.interactions.test_integration_bout_en_bout \
  tools.tests.interactions.test_proprietes_formats tools.tests.interactions.test_proprietes_core \
  tools.tests.interactions.test_schemas_commandes tools.tests.interactions.test_diagnostic \
  tools.tests.interactions.test_invariants_registres tools.tests.interactions.test_ui_exemples \
  tools.tests.interactions.test_fuzz_adversarial tools.tests.interactions.test_concurrence \
  tools.tests.interactions.test_cli_persistance tools.tests.interactions.test_format_xml \
  tools.tests.interactions.test_doc_exemples tools.tests.interactions.test_shell_console \
  tools.tests.interactions.test_api_contrats tools.tests.interactions.test_proprietes_promotion \
  tools.tests.interactions.test_drvm_erreurs tools.tests.interactions.test_drvm_modeles \
  tools.tests.interactions.test_catalogue tools.tests.interactions.test_audit_securite tools.tests.interactions.test_hotes_reseau \
  tools.tests.interactions.test_sessions_persistance tools.tests.interactions.test_format_csv \
  tools.tests.interactions.test_machine_interaction \
  tools.tests.interactions.test_chaines_promotion tools.tests.interactions.test_fuzz_http \
  tools.tests.interactions.test_integration_formats_cli tools.tests.interactions.test_serveur_ameliorations \
  tools.tests.interactions.test_concurrence_sessions tools.tests.interactions.test_ui_exemples_http \
  tools.tests.interactions.test_api_socle_promotion tools.tests.interactions.test_api_diagnostic tools.tests.interactions.test_cli_promotion_sidecar \
  tools.tests.interactions.test_parcours_complet tools.tests.interactions.test_format_xml_securite \
  tools.tests.interactions.test_artefacts_socle tools.tests.interactions.test_shell_typed_etendu \
  tools.tests.interactions.test_api_socle_corrompu tools.tests.interactions.test_cli_serveur \
  tools.tests.interactions.test_fuzz_validation_schemas tools.tests.interactions.test_cli_serveur_tls_roles \
  tools.tests.interactions.test_api_ttl_quota tools.tests.interactions.test_reports_json_valides tools.tests.interactions.test_schemas_metadonnees tools.tests.interactions.test_promotion_cibles \
  tools.tests.interactions.test_fuzz_http_methodes tools.tests.interactions.test_api_enveloppes_valides tools.tests.interactions.test_http_limites_corps \
  tools.tests.interactions.test_proprietes_formats_v2 tools.tests.interactions.test_charge_http_finale tools.tests.interactions.test_executeur_12_actions \
  tools.tests.interactions.test_fuzz_detection_formats tools.tests.interactions.test_fuzz_actions_detection tools.tests.interactions.test_charge_tls_roles \
  tools.tests.interactions.test_sessions_concurrence_redemarrage tools.tests.interactions.test_fuzz_machine_interaction_v2 \
  tools.tests.interactions.test_fuzz_modules_routage tools.tests.interactions.test_fuzz_executeur \
  tools.tests.interactions.test_fuzz_socle_promotion tools.tests.interactions.test_fuzz_formats_rendre tools.tests.interactions.test_http_brut_malforme tools.tests.interactions.test_fuzz_commandes_v2 \
  tools.tests.interactions.test_fuzz_sessions_evenements tools.tests.interactions.test_fuzz_socle_diff_lire \
  tools.tests.interactions.test_socle_sidecar tools.tests.interactions.test_fuzz_formats_nouveaux \
  tools.tests.interactions.test_paquet_programme_i tools.tests.interactions.test_cli_sessions_typed \
  tools.tests.interactions.test_concurrence_promotion tools.tests.interactions.test_fuzz_commandes \
  tools.tests.interactions.test_api_executeur tools.tests.interactions.test_fuzz_cli_argv \
  tools.tests.interactions.test_fuzz_shell tools.tests.interactions.test_fuzz_socle_fichier \
  tools.tests.interactions.test_fuzz_sessions_fichier tools.tests.interactions.test_concurrence_promotion_processus \
  tools.tests.interactions.test_api_tls_reseau tools.tests.interactions.test_coherence_catalogue_diagnostic
```

Validation des schémas : `python3 -m tools.interactions.validation --liste` ou
`--fichier enveloppe.json` ; tests `test_schemas_json`, `test_validation_schemas`.

Chaque résultat a sa fiche dans [`reports/`](../../reports/) et sa ligne d'état dans
[`en-cours.md`](../pilotage/en-cours.md) ; les limites sont nommées dans les fiches et dans les
rapports.


Tests ajoutés le 17/12 : `tools.tests.interactions.test_i09_drave_n0`, `test_adaptateur_fichiers`, `test_adaptateur_ontowave`, `test_adaptateur_fuse`, `test_file_execution`, `test_tls_extra`, `test_sessions_verrou_processus`, `test_comptes_magasin`, `test_comptes_serveur`, `test_comptes_console`, `test_i12_parcours`, `test_fuzz_formats_lire_surfaces`, `test_numpy_optionnel`.
