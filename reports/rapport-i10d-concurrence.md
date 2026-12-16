# I10d — Concurrence HTTP locale : 160/160 commandes, 40 sessions uniques, 40/40 refus, pics max ~1 s

> **Mission** : A29 · **Ligne** : I10d (concurrence HTTP) · **Date** : 2026-12-16 · **Verdict** : ✅
> **mesure concurrente réelle** — serveur éphémère `127.0.0.1:0`, **8 threads** Python :
> **charge** 8 × 20 = **160** `POST /api/v1/commande` (`maths.calculer`, `2*x+3`, x=4) : **160/160**
> `ok`, HTTP `[200]`, aucune exception, durée **1,178789 s**, débit **135,733 req/s**, latences
> p50 **7,971 ms** · p95 **14,231 ms** · max **1044,435 ms** ; **sessions** 8 × 5 = **40**
> `session.creer` : **40/40** HTTP 200, **40 identifiants uniques**, persistance et reprise HTTP
> **40/40**, durée **1,086603 s**, débit **36,812 créations/s**, p50 **20,055 ms** · p95
> **26,507 ms** · max **1066,003 ms** ; **contrôle négatif** 8 × 5 = **40** commandes inconnues :
> **40/40** refus HTTP **400** `COMMANDE_INCONNUE`, enveloppes valides **40/40**, aucune exception,
> **succès 0/40** (pas 160/160), p50 **6,875 ms** · p95 **10,5 ms** · max **1063,758 ms** ;
> **bilan HTTP 200 : 200/200** (160 charge + 40 sessions) ; **2 serveurs arrêtés proprement**
> (thread arrêté, socket fermé).
>
> **Dispositif** : CPU seul, bibliothèque standard uniquement (`http.client`, `http.server`,
> `threading`, `time.perf_counter`), sans numpy, boucle locale `127.0.0.1` sur port éphémère ;
> serveur [`serveur.py`](../tools/interfaces/serveur.py), routeur
> [`commandes.py`](../tools/interfaces/commandes.py), mesure
> [`mesure_concurrence.py`](../tools/interfaces/mesure_concurrence.py), tests
> [`test_concurrence.py`](../tools/tests/interactions/test_concurrence.py), JSON brut
> [`i10d-concurrence.json`](i10d-concurrence.json). Mesure sur Python 3.13.18, linux x86_64.

## Chiffres

Latences en millisecondes par requête, arrondies à 3 décimales ; p50/p95 par interpolation
linéaire sur échantillons triés ; durée totale mesurée de l'instant de lancement des threads à
la fin de tous les `join`, débit = nombre de requêtes / durée totale. Tous les appels ont rendu
`sans_exception = true`, `threads_restants = 0`, et aucune réponse hors schéma.

| lot concurrent (serveur éphémère `127.0.0.1:0`, 8 threads) | n | min | moyenne | p50 | p95 | max | durée totale | débit | OK |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **charge** : `POST /api/v1/commande` `maths.calculer` (`2*x+3`, x=4) | 160 | 1,617 | 20,505 | **7,971** | 14,231 | 1044,435 | 1,178789 s | **135,733 req/s** | **160/160** HTTP 200, statut `ok` |
| **sessions** : `POST /api/v1/sessions` `{"genre":"interaction"}` | 40 | 3,843 | 44,449 | **20,055** | 26,507 | 1066,003 | 1,086603 s | **36,812 créations/s** | **40/40** HTTP 200, **40 ids uniques** |
| **contrôle négatif** : `POST /api/v1/commande` `commande.inconnue` | 40 | 1,552 | 32,98 | **6,875** | 10,5 | 1063,758 | 1,074412 s | **37,23 req/s** | **40/40** refus HTTP 400 `COMMANDE_INCONNUE` |

Détails de cohérence de la charge : `reponses = 160`, `ok = 160`, `echecs = 0`, `codes_http =
[200]`, `statuts = ["ok"]`, `enveloppes_valides = 160`. Détails des sessions : `reponses = 40`,
`ok = 40`, `echecs = 0`, `codes_http = [200]`, `statuts = ["ok"]`, `enveloppes_valides = 40`,
`ids_uniques = 40`. Le bilan agrégé vaut **`http_200_ok = 200` / `http_200_attendus = 200`**
(160 requêtes de charge + 40 créations de session), **`ids_uniques = 40`**, **`refus = 40` /
`refus_attendus = 40`**.

Persistance et reprise des sessions (magasin temporaire
`SessionStore(max_sessions=128, chemin=...)`, sans quota) : `chemin_fourni = true`,
`fichier_existe = true`, `fichier_non_vide = true`, `fichier_0600 = true`, `rechargement_direct_n
= 40`, `ids_recharges_identiques = true` ; **reprise HTTP** sur un second serveur éphémère avec
un magasin rechargé depuis le fichier : `reprise_http_200 = true`, `reprise_http_n = 40`,
`reprise_http_ids_inclus = true`.

Préliminaire sur le premier serveur : `GET /api/v1/sante` → 200 `ok` et
`POST /api/v1/commande` `sante` → 200 `ok` (`get_sante_200 = true`,
`post_commande_sante_200 = true`).

Les trois lots présentent un **pic max ~1 s** (1044,435 ms en charge, 1066,003 ms en sessions,
1063,758 ms en contrôle négatif) alors que p50/p95 restent à quelques millisecondes : voir
« Ce qui pourrait le rendre faux » et « Limites nommées ».

**Dispositif exact** : `C.creer_serveur("127.0.0.1", 0, socle_path=...)` avec socle JSONL
temporaire et magasin `SessionStore(max_sessions=128, chemin=...)` temporaire ; 8 threads
synchronisés par une `threading.Barrier(8)` ; chaque requête utilise une
`http.client.HTTPConnection` neuve (pas de keep-alive) et le corps réponse est décodé en JSON ;
`time.perf_counter` autour de chaque requête (unité ms) et autour de la rafale complète ; charge
en `POST /api/v1/commande` (`maths.calculer`, `formule="2*x+3"`, `variables={"x":4}`), sessions
en `POST /api/v1/sessions` (`genre="interaction"`), contrôle négatif en `POST /api/v1/commande`
(`commande="commande.inconnue"`). Le serveur principal est arrêté, puis un second serveur
éphémère relit le fichier de sessions pour la reprise HTTP. Les deux serveurs sont arrêtés puis
fermés (ports éphémères `36903` et `24933` pour ce run ; thread arrêté, socket fermé,
`arret_propre = true`, `serveurs_arretes = true`). La configuration globale de `commandes` est
restaurée en `finally` et le répertoire temporaire est supprimé.

## Le contrôle négatif

**Requête invalide** : `POST /api/v1/commande` avec `{"commande":"commande.inconnue","params":{}}`,
8 threads × 5 = **40** requêtes concurrentes. Résultat : **40/40** réponses HTTP **400**, enveloppe
canonique `drave.reponse` valide **40/40**, statut `refus`, code de refus unique
`COMMANDE_INCONNUE`, **aucune exception**, `threads_restants = 0`, latences p50 6,875 ms · p95
10,5 ms · max 1063,758 ms.

**Succès 0/40, pas 160/160** : sur ce lot, le compteur de succès (HTTP 200 + statut `ok`) vaut
**0 / 40** et `succes_est_160_sur_160 = false` (référence nominale `succes_nominal_reference =
160`). Le contrôle vérifie donc que le critère de succès de la charge nominale (`160/160`) ne
peut pas passer à tort sur les requêtes invalides, que le chemin de refus reste stable sous
concurrence et qu'une enveloppe de refus est distinguable d'une réponse `ok`. Il ne remplace pas
un contrôle de refus métier (422 après exécution d'un noyau) ni une erreur interne (500), qui ne
sont pas dans ce banc.

## Ce qui pourrait le rendre faux

- **Pic max ~1 s** : les trois lots de ce run montrent un max proche de 1044–1066 ms. C'est
  cohérent avec une saturation de la file d'écoute par défaut du `ThreadingHTTPServer`
  (`request_queue_size = 5`) quand 8 threads ouvrent simultanément des connexions neuves : une
  partie des connexions attend une retransmission TCP (~1 s). Ce pic déplace la **durée totale**,
  le **débit** et le **max**, pas p50/p95 ; une machine ou un serveur avec une file d'écoute plus
  grande, ou des connexions établies à l'avance, donnerait un débit plus élevé et un max plus bas.
- **Machine partagée** : charge CPU, fréquence, ordonnanceur et autres processus déplacent les
  chiffres absolus ; un autre run ne redonne pas exactement ces valeurs (déjà observé : les pics
  ~1 s tombent sur des lots différents d'un run à l'autre). C'est pourquoi `test_concurrence.py`
  n'asserte que des propriétés robustes (comptes, statuts, unicité, ordre min ≤ p50 ≤ p95 ≤ max,
  valeurs finies positives < 5 000 ms), jamais les chiffres exacts.
- **8 threads Python et GIL** : un seul processus Python, le GIL sérialise une partie du travail
  CPU ; la mesure montre la concurrence HTTP/IO du serveur local, pas un parallélisme multi-cœur
  ni multi-processus.
- **Connexion neuve par requête** : chaque requête ouvre et ferme sa propre connexion HTTP
  (pas de keep-alive) ; le débit et les latences incluent ce coût de connexion TCP local, et pas
  de réseau réel (boucle locale `127.0.0.1`).
- **Persistance des sessions** : les 40 créations écrivent un snapshot JSON avec `fsync` sous
  verrou (et `chmod 0600`), coût disque inclus ; le pic ~1 s peut aussi tomber sur ce lot, ce qui
  explique le débit `36,812 créations/s` de ce run. Un magasin en mémoire sans fichier donnerait
  d'autres chiffres.
- **Commande choisie simple** : `maths.calculer` sur `2*x+3` est léger ; une commande plus
  coûteuse, un socle sur disque ou un refus métier donnerait d'autres latences.
- **Échantillonnage court** : 160 requêtes de charge, 40 créations et 40 refus ; p95 repose sur
  peu de points et les queues lentes (dont le pic ~1 s) ne sont pas caractérisées finement.
- **Mesure côté client** : les latences sont mesurées par le client dans le même processus
  Python que les threads ; le coût du client et du GIL est inclus.
- **Ports et fichiers temporaires** : les ports éphémères et le répertoire temporaire changent à
  chaque run ; seuls `127.0.0.1` et le schéma de mesure sont fixes.

## Limites nommées

- **Machine partagée** : latences et débits indicatifs, non comparables entre machines ni entre
  runs.
- **8 threads Python dans un seul processus** : le GIL sérialise une partie du travail CPU, ce
  n'est pas un test multi-processus.
- **Pas de test de charge longue** : rafales courtes (160 requêtes de charge, 40 créations,
  40 refus).
- **Réseau local uniquement** : serveur éphémère sur `127.0.0.1` (port 0), pas de réseau réel.
- **Latences côté client avec une connexion HTTP neuve par requête** (pas de keep-alive), donc
  indicatives.
- **Pic de latence max possible (~1 s)** quand 8 threads ouvrent simultanément des connexions et
  saturent la file d'écoute par défaut (`request_queue_size=5`) du `ThreadingHTTPServer`.
- **Sessions persistées** : 40 écritures JSON avec `fsync` sous verrou, coût disque inclus dans
  la mesure.
- **Pas de GPU** : mesure CPU seul, bibliothèque standard uniquement (sans numpy).

## Reproduire

```bash
python3 -m tools.interfaces.mesure_concurrence --porte
python3 -m unittest tools.tests.interactions.test_concurrence -v
python3 -m tools.interfaces.mesure_concurrence --mesure reports/i10d-concurrence.json
```

`--porte` vérifie : préliminaire `sante`/`commande` 200, charge **160/160** (`ok`, HTTP 200,
enveloppes, sans exception), sessions **40/40** et **40 ids uniques**, persistance directe et
reprise HTTP **40/40**, contrôle négatif **40/40** refus HTTP 400 `COMMANDE_INCONNUE` avec
succès **0/40** (pas 160/160), bilan **HTTP 200 200/200**, statistiques finies/positives et
ordonnées, p50/p95 < 5 000 ms, **2 serveurs arrêtés proprement** (thread arrêté, socket fermé).
Les tests `test_concurrence.py` (11 tests) durent ~2,5 s (< 10 s) et un run de mesure ~2,7 s
(< 20 s). `--mesure` réécrit le JSON avec de nouvelles latences indicatives ; les chiffres de ce
rapport sont ceux du JSON [`i10d-concurrence.json`](i10d-concurrence.json) généré par le dernier
run.

## Fichiers

- [`tools/interfaces/mesure_concurrence.py`](../tools/interfaces/mesure_concurrence.py) — banc de
  mesure de concurrence HTTP et CLI `--porte` / `--mesure`.
- [`tools/tests/interactions/test_concurrence.py`](../tools/tests/interactions/test_concurrence.py)
  — 11 tests unittest d'invariants robustes (préliminaire, charge, statistiques, sessions et
  persistance/reprise, contrôle négatif, bilan 200/200, serveurs, limites, porte, CLI).
- [`reports/rapport-i10d-concurrence.md`](rapport-i10d-concurrence.md) — ce rapport.
- [`reports/i10d-concurrence.json`](i10d-concurrence.json) — mesure brute (mêmes chiffres).

Dépendances lues, non modifiées : [`serveur.py`](../tools/interfaces/serveur.py),
[`commandes.py`](../tools/interfaces/commandes.py),
[`sessions.py`](../tools/interactions/sessions.py),
[`mesure_interfaces.py`](../tools/interfaces/mesure_interfaces.py) (helper `http_req`).

## Mises à jour ultérieures (16/12)

- **A110** : `ServeurDrave` porte `request_queue_size` de 5 à 128 (`daemon_threads`) ; le pic
  max ~1 s observé ici était lié à l'ancienne file de 5 ; rafale 8 threads × 10 GET `/api/v1/sante`
  → **80/80** 200 dans `test_serveur_ameliorations.py` (7 tests).
- **A141/A145** : route `GET /api/v1/diagnostic` (auth/quota) et schéma `drave.diagnostic`.
- **A146** : un sidecar de dictionnaire corrompu est refusé `DICTIONNAIRE_ACTIF_INVALIDE`
  (pas de repli silencieux D0) ; **A190** : verrou inter-processus `flock` sur `socle.jsonl.lock`
  pour les promotions/socle (2 processus → 2/2, deux tokens persistés).
