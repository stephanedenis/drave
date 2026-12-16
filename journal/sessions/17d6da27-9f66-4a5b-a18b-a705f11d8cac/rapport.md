# Session 17d6da27 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-12-16/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `17d6da27-9f66-4a5b-a18b-a705f11d8cac` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-16 16:35 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 20 |
| Appels d'outils | 43 |
| Fichiers touchés | 0 |
| Commandes | 41 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission STRICTEMENT LECTURE SEULE (ne crée/modifie AUCUN fichier, ne commit pas) : auditer la fiche `reports/rapport-vague2-programme-i.md` contre les faits du dépôt : vérifier chaque chiffre clé (6 formats, 9 modules, 3 capacités, 34 commandes, 19 fichiers schémas/36 clés via `python3 -m tools.interfaces.catalogue --json`, diag … [1006 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission STRICTEMENT LECTURE SEULE (ne crée/modifie … [1286 caractères tronqués]

*43 appels d'outils.* Actions notables :

- bash — Check branch and target file size
- read
- bash — Run catalogue, diagnostic, audit commands
- bash — Inspect test log /tmp/broad_final5.log
- bash — List schemas, gates and verify links exist
- bash — Check en-cours counters, journal session, dates
- bash — Parse catalogue summary and run security audit
- bash — Inspect report I01 headings and A refs
- bash — Inspect A refs in I02 I06 I08 I10 I12
- bash — Count files and read perf report
- bash — Locate each cited A number across reports
- bash — Check gate count and docs counter definition
- bash — List all A numbers per cited report
- bash — Read A sections of I01, I02, I06
- … et 29 autres

**Synthèse produite :**

Écarts précis (lecture seule, aucun fichier modifié) :
1. `reports/rapport-vague2-programme-i.md:1,3` — plage « A13–A279 » obsolète ; la fiche cite des correctifs jusqu'à A298 (lignes 69-71) et le commit `6ef4841d9` annonce « A13–A298 ». Attendu A298, obtenu A279.
2. `reports/rapport-vague2-programme-i.md:34` (A259) — p50 6,8 / p95 35,3 / max 53,0 ms ; attendu selon `rapport-i10-interfaces.md:180-181` p50 9,84 / p95 60,25 / max 87,59 ms ; le log final `/tmp/broad_final5.log:4` donne 6.440 / 38.828 / 71.923 ms (les valeurs de la fiche viennent d'un run antérieur, `digest.md:21679`).
3. `reports/rapport-vague2-programme-i.md:52` — « HTML par préfixe » attribué à A62/A91 ; attendu A23 (`rapport-i01-formats.md:129`). A62 = ajout CSV (I01:118), A91 = détection CSV/console (I01:113).
4. `reports/rapport-vague2-programme-i.md:53` — A89 absent des six rapports I01/I02/I06/I08/I10/I12 ; documenté uniquement dans `rapport-i03-interaction.md:68-75` (I03 est lié ligne 97).
5. `reports/rapport-vague2-programme-i.md:54` — A132 n'est pas un correctif de bug dans I10:259 (création du test sidecar) ; le correctif sidecar corrompu est A146 (I08:53, I10:263).
Conformes : 6 formats, 9 modules, 3 capacités, 34 commandes, 19 fichiers/36 clés (`catalogue --json`), diagnostic 16/16, audit 13/13, 494 tests interaction (log final 494 OK ; découverte actuelle 496 = 494 + 2 `test_natif_multisurface` exclus/couverts par la porte native), 21 items de bugs, 13 portes I existantes et vertes (log de clôture : 13 code=0), portes produit/jeux/bloc-maths vertes (`digest:22003-22005`), 26/26 liens relatifs résolvent, compteurs en-cours (1099/1583/155/112) conformes, dates cohérentes au 2026-12-16.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Check branch and target file size
- **T1** Run catalogue, diagnostic, audit commands
- **T1** Inspect test log /tmp/broad_final5.log
- **T1** List schemas, gates and verify links exist
- **T1** Check en-cours counters, journal session, dates
- **T1** Parse catalogue summary and run security audit
- **T1** Inspect report I01 headings and A refs
- **T1** Inspect A refs in I02 I06 I08 I10 I12
- **T1** Count files and read perf report
- **T1** Locate each cited A number across reports
- **T1** Check gate count and docs counter definition
- **T1** List all A numbers per cited report
- **T1** Read A sections of I01, I02, I06
- **T1** Read A sections of I08 and I12
- **T1** Read bug sections of I10
- **T1** Check A89 in I03 and charger_schemas location
- **T1** Investigate docs document count 155
- **T1** Read I10 sections for A30, A132, A228
- **T1** Read concurrency report I10d
- **T1** Inspect test log head and I05/I02 reports
- **T1** Search concurrency latencies in reports and JSON
- **T1** Search A132, A279, 33/34 and traduction refs
- **T1** Check genre test codes, A23, gate evidence
- **T1** Verify all relative links and session journal
- **T1** Investigate A259 latency figures and test file
- **T1** Count tests and inspect docs counter logic
- **T1** Read log middle and session plan refs
- **T1** Check gate registries and worktree status
- **T1** Read documentation review tool
- **T1** Inspect closure commit and fiche diff
- **T1** Check file dates and test method count
- **T1** Compute official counters and A259 log line
- **T1** Check fiche title history and commits
- **T1** Search origin of A259 latencies in session records
- **T1** Check test discovery and gate evidence in session
- **T1** Verify gate scripts and packaging test existence
- **T1** Count discovered interaction tests without running
- **T1** Inspect session digest around final 494-test run
- **T1** Look for excluded slow tests and recent modifications
- **T1** Trace A259 latency origins in session digest
- … et 1 autres

## 4. Mesures et résultats marquants

- **T1** `mesure perf : 7 commandes × 50 (échauffement 5) · HTTP GET 30 / POST 20 · contrôle négatif × 50`
- **T1** `sante              : min 0.011 · moy 0.011 · p50 0.011 · p95 0.012 · max 0.024 ms (n=50)`
- **T1** `format.lire        : min 0.145 · moy 0.151 · p50 0.148 · p95 0.167 · max 0.188 ms (n=50)`
- **T1** `action.interpreter : min 0.169 · moy 0.175 · p50 0.173 · p95 0.191 · max 0.194 ms (n=50)`
- **T1** `maths.calculer     : min 0.103 · moy 0.106 · p50 0.105 · p95 0.116 · max 0.121 ms (n=50)`
- **T1** `socle.enregistrer  : min 0.312 · moy 0.341 · p50 0.34 · p95 0.356 · max 0.378 ms (n=50)`
- **T1** `promotion.detecter : min 4.675 · moy 4.741 · p50 4.712 · p95 4.942 · max 5.275 ms (n=50)`
- **T1** `session.creer      : min 0.018 · moy 0.021 · p50 0.021 · p95 0.024 · max 0.027 ms (n=50)`
- **T1** `http get_sante     : min 0.911 · moy 1.076 · p50 0.986 · p95 1.344 · max 1.409 ms (n=30) · débit 929.707 req/s`
- **T1** `http post_commande : min 1.052 · moy 1.119 · p50 1.109 · p95 1.169 · max 1.404 ms (n=20) · débit 893.508 req/s`
- **T1** `contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True · min 0.003 · moy 0.003 · p50 0.003 · p95 0.004 · max 0.008 ms (n=50)`
- **T1** `sante              : min 0.012 · moy 0.014 · p50 0.013 · p95 0.015 · max 0.035 ms (n=50)`
- **T1** `format.lire        : min 0.194 · moy 0.202 · p50 0.198 · p95 0.218 · max 0.232 ms (n=50)`
- **T1** `action.interpreter : min 0.227 · moy 0.235 · p50 0.231 · p95 0.248 · max 0.252 ms (n=50)`
- **T1** `maths.calculer     : min 0.136 · moy 0.142 · p50 0.14 · p95 0.155 · max 0.158 ms (n=50)`
- **T1** `socle.enregistrer  : min 0.319 · moy 0.383 · p50 0.371 · p95 0.466 · max 0.477 ms (n=50)`
- **T1** `promotion.detecter : min 4.683 · moy 4.748 · p50 4.726 · p95 4.883 · max 5.225 ms (n=50)`
- **T1** `session.creer      : min 0.019 · moy 0.021 · p50 0.02 · p95 0.024 · max 0.028 ms (n=50)`
- **T1** `http get_sante     : min 0.924 · moy 1.073 · p50 1.009 · p95 1.314 · max 1.338 ms (n=30) · débit 931.931 req/s`
- **T1** `http post_commande : min 0.961 · moy 1.052 · p50 1.05 · p95 1.146 · max 1.206 ms (n=20) · débit 950.333 req/s`
- **T1** `contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True · min 0.003 · moy 0.003 · p50 0.003 · p95 0.004 · max 0.004 ms (n=50)`
- **T1** `3:**Mis à jour : 2026-12-16, 16 h 35 HNE (**programme I** 8 mesurées + I09/I12 partiels + A3/A4 ; **N1 neural q28** 100 % aléatoire / 99,28 % lexical ; **naturel** F1 0,295/0,395, critère non atteint `
- **T1** `50d3591783069e9aa75b2dda805119b051fcb061 2026-12-16 16:28:45 -0500 Journal — heartbeat session 5bfd42e1 à 16 h 30 ; N1 neural naturel : critère non atteint, meilleur compromis 9/61 exact (14,75 %), F1`
- **T1** `# I10c — Performance des interfaces du programme I : p50 de 0,005 à 0,490 ms en processus, 1,147/1,392 ms en HTTP local`
- **T1** `> p50 de **0,005 ms** (`sante`) à **0,490 ms** (`promotion.detecter`) ; **HTTP local** sur serveur`
- **T1** `> éphémère `127.0.0.1:0` : `GET /api/v1/sante` p50 **1,147 ms** (854,360 req/s), `POST`
- **T1** `> /api/v1/commande` p50 **1,392 ms** (707,306 req/s) ; **contrôle négatif** : commande inconnue`
- **T1** `> refusée **50/50** (`COMMANDE_INCONNUE`, HTTP 400, sans exception) en p50 **0,003 ms** ; serveur`
- **T1** `**Commande inconnue** : `C.executer({"commande": "commande.inconnue", "params": {}})` × 50.`
- **T1** `(min 0,003 · moyenne 0,003 · p50 0,003 · p95 0,004 · max 0,010 ms). Ce que le contrôle établit :`
- **T1** `p50 0,490 ms contre 0,003 ms, soit ~160×) ; une réponse de refus ne lève pas d'exception et son`
- **T1** `valeurs. C'est pourquoi `test_perf.py` n'asserte que des propriétés robustes (0 < p50 < 5000 ms,`
- **T1** `(4 tests, 0,031 s : 150 corps × 6 formats = 900 appels + 72 négatifs + 6 positifs) a révélé`
- **T1** `0,008 s, 37 appels chronométrés, max 3,2 ms) : entité interne simple développée, entité externe`
- **T1** `bombe 8×10 refusée par la limite d'amplification Expat (aucune expansion, réponse <5 Ko),`
- **T1** `documents** de bord + aléatoires × 6 formats = **480 cas**, 7 tests, 0,28 s) vérifie rendre/lire`
- **T1** `0,062 s) couvre 8 actions × 3 surfaces = 24 surfaces valides + 12 invalides + 3 paires de`
- **T1** `concurrentes** (8 threads × 10, interaction/exécuteur, permissions variées, fichier 0600) →`
- **T1** `6 threads × 20 avec rôles alice/bob → 90×200, 20×401 `JETON_MANQUANT`, 10×404, 0×500,`
- **T1** `p50 46,6 ms / p95 57,6 ms / max 64,7 ms, jetons absents, arrêt 0,46 s sans thread résiduel) ;`
- **T1** `(6 tests, 0,26 s : 60 corps × 6 formats = 360 cas fidélité/miroir/empreinte/annotation/`
- **T1** `(5 tests, 0,96 s : **200 requêtes** 8 threads × 25 → 180×200, 20×404 nommés, 0×500,`
- **T1** `p50 9,84 ms / p95 60,25 ms / max 87,59 ms, serveur sain, arrêt <2 s).`
- **T1** `327-  20 = **160/160** POST `maths.calculer` (p50 ~8 ms, p95 ~14 ms, 136–141 req/s), 8 × 5 =`
- **T1** `instances × 33 schémas = 9 900 appels + 300 enveloppes, seed 20261216) a révélé **3 bugs réels`
- **T1** `> **charge** 8 × 20 = **160** `POST /api/v1/commande` (`maths.calculer`, `2*x+3`, x=4) : **160/160**`
- **T1** `> p50 **7,971 ms** · p95 **14,231 ms** · max **1044,435 ms** ; **sessions** 8 × 5 = **40**`
- **T1** `> **40/40**, durée **1,086603 s**, débit **36,812 créations/s**, p50 **20,055 ms** · p95`
- **T1** `> **26,507 ms** · max **1066,003 ms** ; **contrôle négatif** 8 × 5 = **40** commandes inconnues :`
- **T1** `> **succès 0/40** (pas 160/160), p50 **6,875 ms** · p95 **10,5 ms** · max **1063,758 ms** ;`
- **T1** `Les trois lots présentent un **pic max ~1 s** (1044,435 ms en charge, 1066,003 ms en sessions,`
- **T1** `1063,758 ms en contrôle négatif) alors que p50/p95 restent à quelques millisecondes : voir`
- **T1** `8 threads × 5 = **40** requêtes concurrentes. Résultat : **40/40** réponses HTTP **400**, enveloppe`
- **T1** ``COMMANDE_INCONNUE`, **aucune exception**, `threads_restants = 0`, latences p50 6,875 ms · p95`
- **T1** `10,5 ms · max 1063,758 ms.`
- **T1** `- **Pic max ~1 s** : les trois lots de ce run montrent un max proche de 1044–1066 ms. C'est`
- **T1** `valeurs finies positives < 5 000 ms), jamais les chiffres exacts.`
- **T1** `[A259] n=200 p50=6.440 ms p95=38.828 ms max=71.923 ms`
- **T1** `A272 charge TLS : requetes=120 distribution={200: 90, 401: 20, 404: 10} p50=46.8ms p95=59.1ms max=69.3ms total=1.50s arret=0.461s refus_401=20 500=0`
- **T1** `| interprétations réussies | **36/36** | 12 actions × 3 surfaces |`
- **T1** `reports/rapport-i10d-concurrence.md:9:> **40/40**, durée **1,086603 s**, débit **36,812 créations/s**, p50 **20,055 ms** · p95`
- **T1** `reports/rapport-i10d-concurrence.md:12:> **succès 0/40** (pas 160/160), p50 **6,875 ms** · p95 **10,5 ms** · max **1063,758 ms** ;`
- **T1** `reports/rapport-i10d-concurrence.md:77:`COMMANDE_INCONNUE`, **aucune exception**, `threads_restants = 0`, latences p50 6,875 ms · p95`
- **T1** `reports/rapport-vague2-programme-i.md:34:| concurrence HTTP | **200/200** (8×25), 180×200 + 20×404, 0×500 ; p50 6,8 ms / p95 35,3 ms / max 53,0 ms | A259, file 128 |`
- **T1** `docs/pilotage/plan-interactions.md:214:**Vague 3 (16/12)** : A65 allowlist hôtes (`--hotes`/`DRAVE_HOTES`, 10 tests) ; A85 persistance sessions TTL/ids/corruption (3 tests) ; A62 CSV (6 formats/9 modu`
- **T1** `200 requêtes HTTP réparties sur 8 threads × 25 sur un serveur éphémère`
- **T1** `"""Construit le mélange déterministe de 200 requêtes (10 types × 20)."""`
- **T1** `tools/recherche.py:183:    """La matrice (documents × 14) des degrés RSN, alignée sur les documents de l'index."""`
- **T1** `**Mis à jour : 2026-12-16, 16 h 35 HNE (**programme I** 10 mesurées + I09/I12 partiels + A3/A4 ; **N1 neural q28** 100 % aléatoire / 99,28 % lexical ; **naturel** F1 0,295/0,395, critère non atteint ;`
- **T1** `journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-2.md:87:- **Vagues 17–23** : A222/A228 fuzz validateur 9 900 appels + 3 bugs (bool/int, entiers géants, schéma non hachable) ; A223 `
- **T1** `journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md:292:- A252 limites corps HTTP (6 tests) ; A254 propriétés 6 formats 360 cas (6 tests) ; A259 charge mixte 200 requêtes 0×500 (5 tests).`
- **T1** `| charge TLS multi-rôles | **120/120** (90×200, 20×401 nommés, 10×404), 0×500 ; p50 46,6 ms / p95 57,6 ms | A272 |`
- **T1** `4:[A259] n=200 p50=6.440 ms p95=38.828 ms max=71.923 ms`
- **T1** `5:A272 charge TLS : requetes=120 distribution={200: 90, 401: 20, 404: 10} p50=46.8ms p95=59.1ms max=69.3ms total=1.50s arret=0.461s refus_401=20 500=0`
- **T1** `7d439c892 Programme I — vague 25 : A285 HTTP brut 21 requêtes (codes 200/400/403/404/414/501/505, 0×500), A286 BrokenPipe/ConnectionReset propres dans _send et handle_error (4 tests)`
- **T1** `21679:tests code=0 [A259] n=200 p50=6.843 ms p95=35.345 ms max=53.016 ms`
- **T1** `=== 35.3 / 53.0 ms anywhere digest ===`

