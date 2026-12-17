# Rapport I12 — parcours d'intégration de bout en bout (A309)

**Résultat** : `python3 -m unittest tools.tests.interactions.test_i12_parcours -v` → `Ran 1 test in 2.261s · OK` (2,26–2,30 s selon exécution, < 12 s), porte : `bash tools/porte-i12.sh` verte (`Ran 2 tests`, 5/5 jeton, 4/4 quota, 11/11 sessions, 5/5 persistance, 2/2 TTL, 8/8 sessions persistées, 8/8 multi-utilisateurs, 3/3 TLS).

**Dispositif** : serveur éphémère `127.0.0.1:0` mTLS + CRL (openssl tempfile), comptes persistants admin/opérateur (`partie.jouer`), socle JSONL et sessions temporaires ; HTTPS avec client valide/révoqué/absent ; HTTP `sante`, `diagnostic` 16/16, comptes ; 2 textes « dragon » via `socle.enregistrer`, export/import fichiers fidèles 0600, vue OntoWave vérifiée ; `FileExecution` idempotente + reprise ; session interaction HTTP relue par un second `SessionStore` ; arrêt < 2 s mesuré, fichiers sess/socle/comptes/file en 0600, aucun `.tmp.*`.

**Contrôles négatifs** : sans certificat client et certificat révoqué → échec TLS ; sans jeton → 401 `JETON_MANQUANT` ; mauvais jeton → 403 `JETON_REFUSE` ; opérateur sur `/api/v1/comptes` et élévation `admin` → 403 `PERMISSION_REFUSEE` ; session inconnue → 422 `SESSION_INCONNUE` ; compte inconnu → 404 `COMPTE_INCONNU` nommé ; aucune réponse 500 ni Traceback ; jetons absents des réponses (hors création) et de tous les fichiers.

**Ce qui pourrait rendre faux** : dépendance à `openssl` et au helper `_fabriquer` de `test_tls_extra.py` ; temporisation du serveur éphémère (< 2 s mesuré ici, marge sur machine chargée) ; la vérification des jetons dans les fichiers repose sur les fichiers du répertoire temporaire de ce test.

**Fichiers créés** : `tools/tests/interactions/test_i12_parcours.py`, `reports/rapport-i12-parcours.md`. Aucun autre fichier modifié, aucun commit.
