# Session 30df7382 — Tu travailles dans le dépôt

> **Journaux :** [le jour](../../2026-12-16/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `30df7382-e062-45fd-a238-673c84591357` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-16 13:09 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 20 |
| Appels d'outils | 28 |
| Fichiers touchés | 3 |
| Commandes | 15 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu travailles dans le dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A19 : créer un banc de performance reproductible des interfaces du programme I.  CONTRAINTES STRICTES : - Fichiers que tu peux CRÉER/MODIFIER uniquement : `tools/interfaces/mesure_perf.py`, `tools/tests/interactions/test_perf.py`, `reports/rapport-i10c-performance.md`, `reports/i10c-performance.json … [3213 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu travailles dans le dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A19 : créer un banc  … [3493 caractères tronqués]

*28 appels d'outils.* Actions notables :

- bash — Vérifier état git et lister fichiers pertinents
- read
- bash — Chercher conventions I10c et dépendances
- bash — Chronométrer les commandes du routeur
- bash — Inspecter Socle et SessionStore
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_perf.py`
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_perf.py`
- bash — Lancer la porte du banc de performance
- bash — Lancer les tests de performance
- bash — Diagnostiquer le refus de session.creer
- bash — Lire le constructeur de SessionStore
- bash — Lire l'init de SessionStore
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_perf.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_perf.py`
- … et 10 autres

**Synthèse produite :**

⏵ Résultat A19 transmis, synthèse prête

**Mission A19 terminée — aucun commit, seuls les 4 fichiers autorisés créés.**

\## Fichiers créés
- `tools/interfaces/mesure_perf.py` — banc reproductible + CLI `--porte` / `--mesure`
- `tools/tests/interactions/test_perf.py` — 8 tests robustes (~2,2 s)
- `reports/rapport-i10c-performance.md` — rapport complet
- `reports/i10c-performance.json` — JSON final, chiffres identiques au rapport (écart vérifié : 0)

\## Tableau des chiffres (JSON final)

| cas en processus | n | min | moyenne | p50 | p95 | max |
|---|---:|---:|---:|---:|---:|---:|
| `sante` | 50 | 0,005 | 0,006 | 0,005 | 0,006 | 0,011 |
| `format.lire` html | 50 | 0,076 | 0,079 | 0,078 | 0,087 | 0,090 |
| `action.interpreter` | 50 | 0,091 | 0,094 | 0,093 | 0,101 | 0,114 |
| `maths.calculer` | 50 | 0,054 | 0,057 | 0,056 | 0,062 | 0,064 |
| `socle.enregistrer` | 50 | 0,374 | 0,385 | 0,382 | 0,397 | 0,464 |
| `promotion.detecter` | 50 | 0,482 | 0,490 | 0,490 | 0,498 | 0,541 |
| `session.creer` | 50 | 0,018 | 0,029 | 0,021 | 0,035 | 0,337 |
| **contrôle négatif** `commande.inconnue` (refus 400) | 50 | 0,003 | 0,003 | 0,003 | 0,004 | 0,010 |

| HTTP local (`127.0.0.1:0`) | n | min | moyenne | p50 | p95 | max | débit |
|---|---:|---:|---:|---:|---:|---:|---:|
| `GET /api/v1/sante` | 30 | 0,925 | 1,170 | 1,147 | 1,494 | 1,620 | 854,360 req/s |
| `POST /api/v1/commande` | 20 | 1,158 | 1,414 | 1,392 | 1,571 | 1,608 | 707,306 req/s |

Débit total : **1 561,666 req/s**. Contrôle négatif : **50/50** refus `COMMANDE_INCONNUE`, HTTP 400, sans exception, stable ; établit que le chrono mesure un appel réel du routeur et que le rejet est borné et distinct en coût (~160× moins que `promotion.detecter`).

\## Sorties exactes des commandes
- `python3 -m tools.interfaces.mesure_perf --porte` → `✅ porte perf verte : nombres finis/positifs, p95 raisonnable, refus stable, serveur arrêté proprement` (`exit 0`)
- `python3 -m unittest tools.tests.interactions.test_perf -v` → `Ran 8 tests in 2.185s` · `OK` (`exit 0`)
- `python3 -m tools.interfaces.mesure_perf --mesure reports/i10c-performance.json` → `écrit : reports/i10c-performance.json` + porte verte (`exit 0`)

\## Limites nommées
Pas de test de charge longue (rafales 50/30/20) · pas de réseau (`127.0.0.1` seulement) · machine partagée (latences indicatives) · CPU seul, pas de GPU · pas de cache chaud/froid séparé · sans numpy (percentiles en Python standard) · port éphémère. Le rapport détaille aussi ce qui pourrait rendre les chiff
… [141 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_perf.py` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_perf.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i10c-performance.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Vérifier état git et lister fichiers pertinents
- **T1** Chercher conventions I10c et dépendances
- **T1** Chronométrer les commandes du routeur
- **T1** Inspecter Socle et SessionStore
- **T1** Lancer la porte du banc de performance
- **T1** Lancer les tests de performance
- **T1** Diagnostiquer le refus de session.creer
- **T1** Lire le constructeur de SessionStore
- **T1** Lire l'init de SessionStore
- **T1** Relancer la porte du banc de performance
- **T1** Relancer les tests de performance
- **T1** Écrire le JSON final et l'afficher
- **T1** Obtenir la date du jour
- **T1** Exécuter porte et tests pour vérification finale
- **T1** Vérifier cohérence rapport/JSON et état git

## 4. Mesures et résultats marquants

- **T1** `mesure perf : 7 commandes × 50 (échauffement 5) · HTTP GET 30 / POST 20 · contrôle négatif × 50`
- **T1** `sante              : min 0.005 · moy 0.005 · p50 0.005 · p95 0.006 · max 0.007 ms (n=50)`
- **T1** `format.lire        : min 0.078 · moy 0.083 · p50 0.08 · p95 0.096 · max 0.108 ms (n=50)`
- **T1** `action.interpreter : min 0.092 · moy 0.096 · p50 0.094 · p95 0.103 · max 0.123 ms (n=50)`
- **T1** `maths.calculer     : min 0.052 · moy 0.058 · p50 0.057 · p95 0.068 · max 0.084 ms (n=50)`
- **T1** `socle.enregistrer  : min 0.365 · moy 0.387 · p50 0.384 · p95 0.414 · max 0.419 ms (n=50)`
- **T1** `promotion.detecter : min 0.478 · moy 0.497 · p50 0.497 · p95 0.524 · max 0.539 ms (n=50)`
- **T1** `session.creer      : min 0.013 · moy 0.018 · p50 0.018 · p95 0.025 · max 0.033 ms (n=50)`
- **T1** `http get_sante     : min 0.968 · moy 1.174 · p50 1.134 · p95 1.458 · max 1.533 ms (n=30) · débit 851.892 req/s`
- **T1** `http post_commande : min 0.979 · moy 1.372 · p50 1.312 · p95 1.663 · max 1.698 ms (n=20) · débit 728.849 req/s`
- **T1** `contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True · min 0.003 · moy 0.003 · p50 0.003 · p95 0.004 · max 0.009 ms (n=50)`
- **T1** `sante              : min 0.012 · moy 0.014 · p50 0.014 · p95 0.014 · max 0.029 ms (n=50)`
- **T1** `format.lire        : min 0.19 · moy 0.2 · p50 0.194 · p95 0.225 · max 0.267 ms (n=50)`
- **T1** `action.interpreter : min 0.226 · moy 0.239 · p50 0.233 · p95 0.256 · max 0.335 ms (n=50)`
- **T1** `maths.calculer     : min 0.136 · moy 0.144 · p50 0.142 · p95 0.155 · max 0.165 ms (n=50)`
- **T1** `socle.enregistrer  : min 0.528 · moy 0.685 · p50 0.668 · p95 0.901 · max 0.915 ms (n=50)`
- **T1** `promotion.detecter : min 0.508 · moy 0.573 · p50 0.559 · p95 0.643 · max 0.687 ms (n=50)`
- **T1** `session.creer      : min 0.013 · moy 0.02 · p50 0.021 · p95 0.029 · max 0.033 ms (n=50)`
- **T1** `http get_sante     : min 0.897 · moy 1.221 · p50 1.178 · p95 1.568 · max 1.633 ms (n=30) · débit 818.683 req/s`
- **T1** `http post_commande : min 1.24 · moy 1.433 · p50 1.336 · p95 1.858 · max 2.047 ms (n=20) · débit 697.745 req/s`
- **T1** `contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True · min 0.003 · moy 0.003 · p50 0.003 · p95 0.003 · max 0.004 ms (n=50)`
- **T1** `sante              : min 0.005 · moy 0.006 · p50 0.005 · p95 0.007 · max 0.012 ms (n=50)`
- **T1** `format.lire        : min 0.077 · moy 0.08 · p50 0.079 · p95 0.087 · max 0.092 ms (n=50)`
- **T1** `action.interpreter : min 0.091 · moy 0.094 · p50 0.093 · p95 0.103 · max 0.108 ms (n=50)`
- **T1** `maths.calculer     : min 0.055 · moy 0.058 · p50 0.057 · p95 0.064 · max 0.065 ms (n=50)`
- **T1** `socle.enregistrer  : min 0.374 · moy 0.382 · p50 0.382 · p95 0.391 · max 0.398 ms (n=50)`
- **T1** `promotion.detecter : min 0.482 · moy 0.491 · p50 0.49 · p95 0.498 · max 0.502 ms (n=50)`
- **T1** `session.creer      : min 0.017 · moy 0.028 · p50 0.022 · p95 0.034 · max 0.274 ms (n=50)`
- **T1** `http get_sante     : min 0.888 · moy 1.065 · p50 1.009 · p95 1.41 · max 1.56 ms (n=30) · débit 939.166 req/s`
- **T1** `http post_commande : min 1.04 · moy 1.189 · p50 1.151 · p95 1.383 · max 1.412 ms (n=20) · débit 840.994 req/s`
- **T1** `sante              : min 0.031 · moy 0.033 · p50 0.032 · p95 0.036 · max 0.052 ms (n=50)`
- **T1** `format.lire        : min 0.379 · moy 0.425 · p50 0.427 · p95 0.447 · max 0.454 ms (n=50)`
- **T1** `action.interpreter : min 0.301 · moy 0.379 · p50 0.37 · p95 0.433 · max 0.446 ms (n=50)`
- **T1** `maths.calculer     : min 0.083 · moy 0.136 · p50 0.154 · p95 0.182 · max 0.19 ms (n=50)`
- **T1** `socle.enregistrer  : min 0.421 · moy 0.496 · p50 0.485 · p95 0.575 · max 0.6 ms (n=50)`
- **T1** `promotion.detecter : min 0.497 · moy 0.51 · p50 0.507 · p95 0.538 · max 0.542 ms (n=50)`
- **T1** `session.creer      : min 0.017 · moy 0.021 · p50 0.02 · p95 0.025 · max 0.043 ms (n=50)`
- **T1** `http get_sante     : min 1.301 · moy 1.524 · p50 1.488 · p95 1.83 · max 1.958 ms (n=30) · débit 656.065 req/s`
- **T1** `http post_commande : min 1.512 · moy 1.608 · p50 1.594 · p95 1.674 · max 1.823 ms (n=20) · débit 621.996 req/s`
- **T1** `sante              : min 0.014 · moy 0.015 · p50 0.014 · p95 0.016 · max 0.032 ms (n=50)`
- **T1** `format.lire        : min 0.204 · moy 0.214 · p50 0.209 · p95 0.238 · max 0.263 ms (n=50)`
- **T1** `action.interpreter : min 0.243 · moy 0.256 · p50 0.25 · p95 0.281 · max 0.32 ms (n=50)`
- **T1** `maths.calculer     : min 0.132 · moy 0.148 · p50 0.144 · p95 0.162 · max 0.19 ms (n=50)`
- **T1** `socle.enregistrer  : min 0.503 · moy 0.618 · p50 0.606 · p95 0.754 · max 0.796 ms (n=50)`
- **T1** `promotion.detecter : min 0.515 · moy 0.552 · p50 0.539 · p95 0.616 · max 0.618 ms (n=50)`
- **T1** `session.creer      : min 0.02 · moy 0.026 · p50 0.024 · p95 0.037 · max 0.04 ms (n=50)`
- **T1** `http get_sante     : min 0.943 · moy 1.104 · p50 1.093 · p95 1.27 · max 1.407 ms (n=30) · débit 905.396 req/s`
- **T1** `http post_commande : min 1.14 · moy 1.412 · p50 1.303 · p95 1.966 · max 2.055 ms (n=20) · débit 708.011 req/s`
- **T1** `contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True · min 0.003 · moy 0.003 · p50 0.003 · p95 0.004 · max 0.005 ms (n=50)`
- **T1** `sante              : min 0.005 · moy 0.006 · p50 0.005 · p95 0.006 · max 0.011 ms (n=50)`
- **T1** `format.lire        : min 0.076 · moy 0.079 · p50 0.078 · p95 0.087 · max 0.09 ms (n=50)`
- **T1** `action.interpreter : min 0.091 · moy 0.094 · p50 0.093 · p95 0.101 · max 0.114 ms (n=50)`
- **T1** `maths.calculer     : min 0.054 · moy 0.057 · p50 0.056 · p95 0.062 · max 0.064 ms (n=50)`
- **T1** `socle.enregistrer  : min 0.374 · moy 0.385 · p50 0.382 · p95 0.397 · max 0.464 ms (n=50)`
- **T1** `promotion.detecter : min 0.482 · moy 0.49 · p50 0.49 · p95 0.498 · max 0.541 ms (n=50)`
- **T1** `session.creer      : min 0.018 · moy 0.029 · p50 0.021 · p95 0.035 · max 0.337 ms (n=50)`
- **T1** `http get_sante     : min 0.925 · moy 1.17 · p50 1.147 · p95 1.494 · max 1.62 ms (n=30) · débit 854.36 req/s`
- **T1** `http post_commande : min 1.158 · moy 1.414 · p50 1.392 · p95 1.571 · max 1.608 ms (n=20) · débit 707.306 req/s`
- **T1** `contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True · min 0.003 · moy 0.003 · p50 0.003 · p95 0.004 · max 0.01 ms (n=50)`
- **T1** `sante              : min 0.005 · moy 0.006 · p50 0.005 · p95 0.006 · max 0.007 ms (n=50)`
- **T1** `format.lire        : min 0.078 · moy 0.082 · p50 0.08 · p95 0.091 · max 0.097 ms (n=50)`
- **T1** `action.interpreter : min 0.093 · moy 0.097 · p50 0.095 · p95 0.105 · max 0.112 ms (n=50)`
- **T1** `maths.calculer     : min 0.056 · moy 0.059 · p50 0.058 · p95 0.066 · max 0.074 ms (n=50)`
- **T1** `socle.enregistrer  : min 0.377 · moy 0.388 · p50 0.384 · p95 0.41 · max 0.43 ms (n=50)`
- **T1** `promotion.detecter : min 0.487 · moy 0.494 · p50 0.492 · p95 0.505 · max 0.516 ms (n=50)`
- **T1** `session.creer      : min 0.018 · moy 0.028 · p50 0.023 · p95 0.03 · max 0.27 ms (n=50)`
- **T1** `http get_sante     : min 1.015 · moy 1.246 · p50 1.242 · p95 1.484 · max 1.558 ms (n=30) · débit 802.296 req/s`
- **T1** `http post_commande : min 0.945 · moy 1.033 · p50 1.004 · p95 1.139 · max 1.149 ms (n=20) · débit 968.067 req/s`
- **T1** `contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True · min 0.003 · moy 0.003 · p50 0.003 · p95 0.004 · max 0.004 ms (n=50)`
- **T1** `sante              : min 0.012 · moy 0.012 · p50 0.012 · p95 0.012 · max 0.013 ms (n=50)`
- **T1** `format.lire        : min 0.162 · moy 0.171 · p50 0.166 · p95 0.193 · max 0.226 ms (n=50)`
- **T1** `action.interpreter : min 0.192 · moy 0.198 · p50 0.196 · p95 0.211 · max 0.216 ms (n=50)`
- **T1** `maths.calculer     : min 0.114 · moy 0.12 · p50 0.118 · p95 0.129 · max 0.145 ms (n=50)`
- **T1** `socle.enregistrer  : min 0.526 · moy 0.682 · p50 0.67 · p95 0.836 · max 0.854 ms (n=50)`
- **T1** `promotion.detecter : min 0.493 · moy 0.561 · p50 0.558 · p95 0.645 · max 0.668 ms (n=50)`
- **T1** `session.creer      : min 0.017 · moy 0.021 · p50 0.02 · p95 0.027 · max 0.028 ms (n=50)`
- **T1** `http get_sante     : min 1.235 · moy 1.392 · p50 1.323 · p95 1.66 · max 1.957 ms (n=30) · débit 718.467 req/s`
- **T1** `http post_commande : min 1.499 · moy 1.592 · p50 1.552 · p95 1.748 · max 1.833 ms (n=20) · débit 628.139 req/s`
- **T1** `sante              : min 0.014 · moy 0.014 · p50 0.014 · p95 0.015 · max 0.033 ms (n=50)`
- **T1** `format.lire        : min 0.189 · moy 0.197 · p50 0.193 · p95 0.212 · max 0.222 ms (n=50)`
- **T1** `action.interpreter : min 0.225 · moy 0.235 · p50 0.229 · p95 0.253 · max 0.286 ms (n=50)`
- **T1** `maths.calculer     : min 0.132 · moy 0.139 · p50 0.137 · p95 0.157 · max 0.162 ms (n=50)`
- **T1** `socle.enregistrer  : min 0.527 · moy 0.694 · p50 0.68 · p95 0.921 · max 0.977 ms (n=50)`
- **T1** `promotion.detecter : min 0.491 · moy 0.558 · p50 0.553 · p95 0.635 · max 0.646 ms (n=50)`
- **T1** `session.creer      : min 0.017 · moy 0.021 · p50 0.019 · p95 0.027 · max 0.03 ms (n=50)`
- **T1** `http get_sante     : min 1.163 · moy 1.298 · p50 1.255 · p95 1.528 · max 1.641 ms (n=30) · débit 770.36 req/s`
- **T1** `http post_commande : min 1.279 · moy 1.359 · p50 1.329 · p95 1.526 · max 1.551 ms (n=20) · débit 735.661 req/s`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : mesure perf : 7 commandes × 50 (échauffement 5) · HTTP GET 30 / POST 20 · contrôle négatif × 50   sante              : min 0.005 · moy 0.005 · p50 0.005 · p95 0.006 · max 0.007 ms (n=50)   format.lire
- **T1** : mesure perf : 7 commandes × 50 (échauffement 5) · HTTP GET 30 / POST 20 · contrôle négatif × 50   sante              : min 0.012 · moy 0.014 · p50 0.014 · p95 0.014 · max 0.029 ms (n=50)   format.lire

