# I10c — Performance des interfaces du programme I : p50 de 0,005 à 0,490 ms en processus, 1,147/1,392 ms en HTTP local

> **Ligne de roadmap** : I0.5 · **Date** : 2026-12-16 · **Verdict** : ✅ **banc reproductible et
> rapide** — 7 commandes du routeur mesurées **en processus** (50 appels chacune, échauffement 5) :
> p50 de **0,005 ms** (`sante`) à **0,490 ms** (`promotion.detecter`) ; **HTTP local** sur serveur
> éphémère `127.0.0.1:0` : `GET /api/v1/sante` p50 **1,147 ms** (854,360 req/s), `POST
> /api/v1/commande` p50 **1,392 ms** (707,306 req/s) ; **contrôle négatif** : commande inconnue
> refusée **50/50** (`COMMANDE_INCONNUE`, HTTP 400, sans exception) en p50 **0,003 ms** ; serveur
> arrêté **proprement** (thread arrêté, socket fermé).
>
> **Dispositif** : CPU seul, bibliothèque standard uniquement (`time.perf_counter`,
> `http.client.HTTPConnection`, `http.server`), sans numpy, aucun modèle, hors réseau (boucle
> locale) ; routeur [`commandes.py`](../tools/interfaces/commandes.py), serveur
> [`serveur.py`](../tools/interfaces/serveur.py), mesure
> [`mesure_perf.py`](../tools/interfaces/mesure_perf.py), tests
> [`test_perf.py`](../tools/tests/interactions/test_perf.py), JSON brut
> [`i10c-performance.json`](i10c-performance.json). Mesure sur Python 3.13.18, linux x86_64.
> Fiche : [`I10-interfaces.md`](../docs/pilotage/backlog/I10-interfaces.md).

## Ce qui est mesuré

Latences en millisecondes, arrondies à 3 décimales, triées par interpolation linéaire pour
p50/p95 ; `n` = nombre d'échantillons retenus (après échauffement). Tous les appels ont rendu
`statut = ok`, `échecs = 0`.

| cas (en processus, appel direct à `commandes.executer`) | n | min | moyenne | p50 | p95 | max |
|---|---:|---:|---:|---:|---:|---:|
| `sante` | 50 | 0,005 | 0,006 | **0,005** | 0,006 | 0,011 |
| `format.lire` (html) | 50 | 0,076 | 0,079 | **0,078** | 0,087 | 0,090 |
| `action.interpreter` (commande-console) | 50 | 0,091 | 0,094 | **0,093** | 0,101 | 0,114 |
| `maths.calculer` (`2*x+3`, x=4) | 50 | 0,054 | 0,057 | **0,056** | 0,062 | 0,064 |
| `socle.enregistrer` (texte varié, socle mémoire) | 50 | 0,374 | 0,385 | **0,382** | 0,397 | 0,464 |
| `promotion.detecter` (2 textes dragon) | 50 | 0,482 | 0,490 | **0,490** | 0,498 | 0,541 |
| `session.creer` (magasin mémoire) | 50 | 0,018 | 0,029 | **0,021** | 0,035 | 0,337 |
| **contrôle négatif** : `commande.inconnue` (refus) | 50 | 0,003 | 0,003 | **0,003** | 0,004 | 0,010 |

| cas HTTP local (serveur éphémère `127.0.0.1:0`) | n | min | moyenne | p50 | p95 | max | débit |
|---|---:|---:|---:|---:|---:|---:|---:|
| `GET /api/v1/sante` | 30 | 0,925 | 1,170 | **1,147** | 1,494 | 1,620 | **854,360 req/s** |
| `POST /api/v1/commande` (`sante`) | 20 | 1,158 | 1,414 | **1,392** | 1,571 | 1,608 | **707,306 req/s** |

Le débit total du banc (somme des deux débits) est **1 561,666 req/s** ; il est approximatif
(rafales courtes, connexion neuve par requête, mesure en processus du client).

**Dispositif exact** : échauffement de 5 appels avant chaque série ; 50 itérations pour chaque
commande et pour le contrôle négatif ; 30 GET et 20 POST pour l'HTTP ; `time.perf_counter`
autour de chaque appel (unité ms) ; 3 décimales. Le socle est **en mémoire** (aucun fichier
`DRAVE_SOCLE` touché) et le magasin de sessions est neuf avec `max_sessions=128` (la borne par
défaut de 32 aurait refusé les 55 créations). Chaque requête HTTP ouvre et ferme sa propre
`HTTPConnection` (pas de keep-alive) et le corps réponse est décodé en JSON. La mesure restaure
la configuration globale de `commandes` en `finally`.

## Le contrôle négatif

**Commande inconnue** : `C.executer({"commande": "commande.inconnue", "params": {}})` × 50.
Résultat : **50/50** `statut = refus`, `code = COMMANDE_INCONNUE`, code HTTP `400`, **aucune
exception**, refus **stable** (mêmes statut/code sur tous les échantillons), latence mesurée
(min 0,003 · moyenne 0,003 · p50 0,003 · p95 0,004 · max 0,010 ms). Ce que le contrôle établit :
le chronomètre mesure bien un appel réel du routeur ; le chemin de rejet (validation avant tout
noyau) est borné, stable et beaucoup moins coûteux que les commandes utiles (`promotion.detecter`
p50 0,490 ms contre 0,003 ms, soit ~160×) ; une réponse de refus ne lève pas d'exception et son
coût est distinct. Il ne remplace pas une mesure du refus métier (422 après exécution d'un
noyau), qui n'est pas dans ce banc.

## Ce qui pourrait le rendre faux

- **Latences très courtes** (µs) : sur une machine partagée, la charge, le CPU, la fréquence et
  l'ordonnanceur déplacent les chiffres absolus ; un autre run ne redonne pas exactement ces
  valeurs. C'est pourquoi `test_perf.py` n'asserte que des propriétés robustes (0 < p50 < 5000 ms,
  ordre min ≤ p50 ≤ p95 ≤ max, `n`, refus stable), jamais les chiffres exacts.
- **Mesure en processus** : les commandes n'incluent ni le démarrage de l'interpréteur, ni la
  sérialisation CLI, ni la latence réseau ; l'HTTP local inclut le serveur et une connexion TCP
  locale neuve par requête, mais pas de réseau réel.
- **État mémoire** : `socle.enregistrer` mesure un socle neuf en mémoire (pas d'écriture disque) ;
  `promotion.detecter` enregistre deux textes puis détecte ; `session.creer` crée une session à
  vide dans un magasin neuf agrandi à 128 (sans atteindre la borne), pas une session remplie.
- **Refus mesuré = refus d'usage** : commande inconnue rejetée par le routeur avant noyau ; un
  refus métier plus coûteux ou une erreur interne (500) donnerait une autre latence.
- **Contrôle négatif mesuré après l'échauffement** : il partage le même processus et le même
  cache d'instructions ; la séparation chaud/froid n'est pas mesurée.
- **Échantillonnage** : 30 GET et 20 POST seulement ; p95 HTTP repose sur peu de points (max
  proche de p95), donc peu discriminant sur les queues lentes.

## Limites nommées

- **Pas de test de charge longue** : rafales courtes (50 appels routeur, 30 GET et 20 POST HTTP).
- **Pas de réseau** : serveur éphémère sur `127.0.0.1` uniquement, boucle locale.
- **Machine partagée** : latences indicatives, non comparables entre machines.
- **Pas de GPU** : mesures CPU seul.
- **Pas de cache chaud/froid séparé** : même processus et même état mémoire après échauffement.
- **Sans numpy** : percentiles par interpolation linéaire en Python standard.
- **Port éphémère** : le port du serveur (port 0) change à chaque run ; seul `127.0.0.1` est fixe.

## Reproduire

```bash
python3 -m tools.interfaces.mesure_perf --porte
python3 -m unittest tools.tests.interactions.test_perf -v
python3 -m tools.interfaces.mesure_perf --mesure reports/i10c-performance.json
```

`--porte` vérifie : nombres finis et positifs, ordre des statistiques, p50/p95 < 5 000 ms,
7 commandes × 50 échantillons + contrôle négatif, 30 GET / 20 POST HTTP avec `ok` complet et
débit positif, refus stable (`COMMANDE_INCONNUE`, HTTP 400, sans exception), serveur arrêté
proprement (thread mort, socket fermé). Les tests `test_perf.py` durent ~2 s (< 10 s).

## Fichiers

- [`tools/interfaces/mesure_perf.py`](../tools/interfaces/mesure_perf.py) — banc de mesure et CLI
  `--porte` / `--mesure`.
- [`tools/tests/interactions/test_perf.py`](../tools/tests/interactions/test_perf.py) — 8 tests
  d'invariants robustes (échantillons, statistiques, HTTP/débit, contrôle négatif, serveur,
  limites, porte, CLI).
- [`reports/rapport-i10c-performance.md`](rapport-i10c-performance.md) — ce rapport.
- [`reports/i10c-performance.json`](i10c-performance.json) — mesure brute (mêmes chiffres).

Dépendances lues, non modifiées : [`commandes.py`](../tools/interfaces/commandes.py),
[`serveur.py`](../tools/interfaces/serveur.py), [`sessions.py`](../tools/interactions/sessions.py).
