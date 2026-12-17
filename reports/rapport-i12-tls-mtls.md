# I12 — TLS : mTLS (CA clients) et révocation CRL (A306)

> **Ligne de roadmap** : I4.1 · **Date** : 2026-12-17 · **Verdict** : ✅ contexte TLS ≥1.2 avec
> vérification mutuelle optionnelle (`--ca-clients`/`DRAVE_CA_CLIENTS`) et CRL
> (`--crl`/`DRAVE_CRL`, `VERIFY_CRL_CHECK_LEAF`) ; client valide accepté, sans certificat et
> client révoqué refusés ; combinaisons incohérentes refusées avant écoute.
>
> **Dispositif** : CPU seul, stdlib `ssl`, certificats auto-signés générés par `openssl` en
> répertoire temporaire ; [`tls_extra.py`](../tools/interfaces/tls_extra.py),
> [`serveur.py`](../tools/interfaces/serveur.py), [`console.py`](../tools/interfaces/console.py),
> tests [`test_tls_extra.py`](../tools/tests/interactions/test_tls_extra.py), JSON
> [`i12-tls-mtls.json`](i12-tls-mtls.json).

## Ce qui est mesuré

| mesure | résultat | conditions |
|---|---:|---|
| TLS simple | accepté | `cert`/`cle`, TLS ≥ 1.2, pas de mTLS |
| mTLS client valide (CA) | **200** | certificat client signé par `--ca-clients` |
| mTLS sans certificat client | **refusé** | `CERT_REQUIRED` |
| CRL : client révoqué | **refusé** | CRL signée CA, `VERIFY_CRL_CHECK_LEAF` |
| CRL : autre client valide | **200** | non révoqué |
| combinaisons invalides | `ValueError` | cert sans clé, CRL sans CA, fichiers absents, cert/clé invalides |
| options | CLI + env | `--ca-clients`/`DRAVE_CA_CLIENTS`, `--crl`/`DRAVE_CRL`, `serve` console |
| tests | **5 tests**, 1,2 s | `test_tls_extra.py` ; suites TLS/CLI/comptes existantes vertes |

## Contrôles négatifs

- sans certificat client : la poignée de main échoue (pas de repli silencieux en TLS simple) ;
- client révoqué par CRL : refusé même si signé par la CA ;
- CRL sans CA clients → erreur de configuration, jamais de CRL ignorée silencieusement ;
- CA ou CRL absente/invalide → `ValueError` au démarrage, serveur non lancé.

## Ce qui pourrait le rendre faux

- ACME et certificats publics ne sont pas gérés (pas de réseau/clé) : la révocation repose sur
  une CRL fournie manuellement ; une CRL expirée n'est pas contrôlée automatiquement ;
- `VERIFY_CRL_CHECK_LEAF` vérifie la feuille, pas toute la chaîne (`CHAIN` non activé) ;
- le certificat serveur et la clé restent des fichiers locaux ; pas de rotation à chaud ;
- les tests utilisent des certificats auto-signés de 2 jours générés à la volée.
