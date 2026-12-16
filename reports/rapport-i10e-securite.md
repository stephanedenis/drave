# Rapport I10e — audit sécurité (A39)

**Résultat : 13/13 contrôles vrais**, runtime mesuré ≈ 0,3 s, aucun écart produit détecté.
JSON : [`i10e-securite.json`](i10e-securite.json) (`schema: drave.mesure.securite`, version 1).
Outil : `tools/interfaces/audit_securite.py` · test : `tools/tests/interactions/test_audit_securite.py`.

## Dispositif

- **Statique** : lecture de `serveur.py`, `vues/index.html`, `vues/app.js`, `sessions.py`, `socle.py`.
- **HTTP réel** : serveur éphémère `127.0.0.1:0`, jeton `secret-audit` ; un serveur principal sans quota
  et un serveur dédié `limite_requetes=1` pour le quota ; requêtes via `http.client` et socket brut
  (en-tête `Content-Length` > 1 Mio seul) ; répertoire temporaire pour `sessions.json` et `socle.jsonl`.
- **Secret non écrit** : création de session et enregistrement socle via HTTP, puis inspection du mode
  (`0600`) et du contenu des fichiers (absence de `secret-audit`).

## Contrôles

| Contrôle | Vérifie | Résultat |
|---|---|---|
| `statique_serveur_sans_exec` | `serveur.py` sans `shell=True`, `os.system`, `eval(`, `exec(` | vrai |
| `statique_serveur_garde_fous` | `hmac.compare_digest`, `MAX_CORPS`, `nosniff`, `no-store`, `default-src 'self'`, `_hote_ok`, `_origine_ok` | vrai |
| `statique_vues_sures` | vues sans `innerHTML`, `eval(`, `document.write`, `localStorage`, `http://`, `https://`, `//cdn` ; `type="password"` et `Authorization` présents | vrai |
| `statique_perm_0600` | `0o600` dans `sessions.py` et `0o600`/`0600` dans `socle.py` | vrai |
| `http_ui_200_entetes` | `GET /` → 200, `nosniff`, `no-store`, CSP `default-src 'self'` | vrai |
| `http_hote_et_origine_refuses` | mauvais `Host` → 403 `HOTE_REFUSE` ; mauvais `Origin` POST → 403 `ORIGINE_REFUSEE` | vrai |
| `http_jeton_manquant_401` | sans jeton → 401 `JETON_MANQUANT` | vrai |
| `http_jeton_refuse_403` | mauvais jeton → 403 `JETON_REFUSE` | vrai |
| `http_jeton_valide_non_divulgue` | bon jeton → 200 ; `secret-audit` absent des réponses | vrai |
| `http_corps_invalide_ou_trop_grand` | JSON illisible → 400 `REQUETE_INVALIDE` ; `Content-Length` > 1 Mio → 413 | vrai |
| `http_route_inconnue_404` | `/api/v1/foo` → 404 `CHEMIN_INCONNU` | vrai |
| `http_quota_429_retry_after` | quota 1 : 1ʳᵉ requête 200, 2ᵉ → 429 `QUOTA_DEPASSE` + `Retry-After` | vrai |
| `secret_non_ecrit_fichiers` | sessions et socle créés en `0600`, sans `secret-audit` ; jeton absent des réponses | vrai |

## Contrôle négatif

- Les refus ci-dessus sont les cas hostiles réels : `Host`/`Origin` étrangers (403), jeton absent ou faux
  (401/403), JSON invalide (400), corps hors limite (413), route inconnue (404), quota dépassé (429).
- Le détecteur statique est testé sur des cas sales synthétiques (`os.system('id')`, `innerHTML`,
  `https://cdn…`) : il retourne faux, donc il n'est pas trivialement toujours vrai.

## Limites nommées

- Détection **statique par motifs** : contournable par concaténation, alias ou `getattr` ; ne remplace
  pas une revue de code.
- **Sans TLS** : le serveur testé est en HTTP local ; le chemin TLS (`--cert`/`--cle`) n'est pas exercé.
- En-têtes vérifiés seulement sur `/` (pas `/app.js` ni `/style.css`) ; rôles multi-utilisateurs
  (`--jetons-fichier`), `DELETE` et les routes `evenement`/`executer`/`annuler` ne sont pas couverts.
- **Quota** testé sur fenêtre réelle de 60 s avec limite 1, sans test de réinitialisation de fenêtre.
- Non-divulgation vérifiée dans les réponses de cet audit et les deux fichiers persistés de ce scénario,
  pas dans stdout/stderr du serveur.
- 413 testé avec en-tête seul, sans corps ni transfert chunked.

## Reproduire

```bash
python3 -m tools.interfaces.audit_securite --porte
python3 -m tools.interfaces.audit_securite --mesure reports/i10e-securite.json
python3 -m unittest tools.tests.interactions.test_audit_securite -v
```
