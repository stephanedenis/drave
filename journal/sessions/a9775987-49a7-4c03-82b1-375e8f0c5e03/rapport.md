# Session a9775987 — Clôturer les sessions du workspace

> **Journaux :** [le jour](../../2026-11-22/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `a9775987-49a7-4c03-82b1-375e8f0c5e03` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-22 09:31 |
| Durée | 47.5 h |
| Tours | 23 |
| Messages | 405 |
| Appels d'outils | 449 |
| Fichiers touchés | 26 |
| Commandes | 355 |
| Sous-agents | 1 |
| Commits | 10 |
| Compactages de contexte | 1 |

## 1. Ce qui a été demandé

**Tour 1** — étudie toutes les sessions de ce workspace pouressayer d'en clore le plus

**Tour 2** — la consommation de nuit (à tarif élevé) doit être optimisée d'avantage. Il semble y avoir une confusion entre Utiliser DeepSeek dans dsh et comme professeur. Ces 2 usages doivent être considérés dans l'optimisations des couts des tâches

**Tour 3** — ajuste les directives générales des agents pour que sdh connaisse bien les règles d'économies et reporte intelligemment les travaux couteux aux périodes à rabais et concentrer les travaux lourds localement pour les longues périodes à tarif élevé, moyennant une préparation minutieuse faite pendant la période économique.

**Tour 4** — on est la nuit

**Tour 5** — go

**Tour 6** — maintenant il est 8h04

**Tour 7** — è quelle heure locale commence le tarif réduit et jusqu'à quelle heure

**Tour 8** — devrait-on altérer la politique pour permettre d'utiliser un petit modèle local pendant la période plein tarif?

**Tour 9** — Historiquement, les charges lourdes en gpu de Drave sont rares. On pourrait même utiliser un GPU a temps plein pour le harnais et un second (ou juste partage de mémoiire nvlink) pour avoir un meilleur modèle local. Le coût d'utlisation des GPU et autres ressources locales est zéro. Nous sommes en novembre au Québec. Toute énergie est dissipée en chauffage utile, autant qu'il y ait un rendement int … [18 caractères tronqués]

**Tour 10** — étudie les repos /home/stephane/Data13TB/stephane/GitHub/llama.cpp-k3/ et /home/stephane/Data13TB/stephane/GitHub/llama.cpp/

**Tour 11** — On peut télécharger d'autres modèles au besoin. on peut aussi avoir notre fork de dsh pour une autonomie totale et mettre les frontier model en subagent.

**Tour 12** — oui, et d'ici là on essaie d'avoir tous les fichiers déjà téléchargés pour ne pas perdre de temps

**Tour 13** — ding!

**Tour 14** — go

**Tour 15** — le serveur 127.0.0.1:8000 est-il compatible aux agents? comment l'utiliser dans copilot

**Tour 16** — oui

**Tour 17** — This is an automatically generated checkpoint condensing an earlier span of the conversation to free up context. Treat the captured context as established background and build on it without restating it. Continue the task directly from the messages that follow, without acknowledging this checkpoint.  <compacted-summary> ## Primary Request and Intent - Original: "étudie toutes les sessions de ce wo … [13093 caractères tronqués]

**Tour 18** — go

**Tour 19** — comment-ce fait-il que je sois tarifé DeepSeek Pro? je croyais qu'à partir de 4.1 le pro n'existait plus?

**Tour 20** — on doit toujours utiliser 4.1 enlève toute les configurations qui mènent à l'ancienne version. Elle est beaucoup plus chère et à l'interne est redirrigé vers 4.1 Flash sans changement de tarif!.

**Tour 21** — arrête le service locale llama

**Tour 22** — bien. Maintenant démarre un sous-agent pour étudier comment s'inspirer de https://thinkingmachines.ai/news/inkling-2-mini/ dans drave

**Tour 23** — Agent b241c85d-2496-429c-b70e-fb63308fca7c sent a message:  Résultat — note de veille Inkling 2 Mini → Drave.  FICHIER CRÉÉ : `reports/rapport-inkling-2-mini.md` (249 lignes, sha256 9c571f02…ba143), non committé, non staged. `git diff --no-index --stat /dev/null reports/rapport-inkling-2-mini.md` → 1 file, 249 insertions. Je n'ai touché ni `en-cours`, ni `roadmap`, ni `AGENTS` ; aucun gros entraîn … [3086 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — étudie toutes les sessions de ce workspace pouressayer d'en clore le plus

*138 appels d'outils.* Actions notables :

- bash — List workspace root and git state
- bash — Look for session storage directories
- bash — List session directories
- bash — Read sessions manifest
- bash — Inspect one archived session folder
- bash — Read continuity doc mentions and archive tool header
- bash — Read continuity/session protocol section
- bash — Read current state document
- bash — Read sessions.py tool
- bash — Read two session plans
- bash — Show session status
- bash — Count plans and reports
- bash — Check date, branch and working tree diff
- bash — Read plans of paused hub/OCR sessions
- … et 116 autres

**Synthèse produite :**

⏵ Bilan de la clôture

J'ai audité **tout `journal/sessions/`** : **241 dossiers**, dont **15 mandats** (14 `terminé`, 1 ouvert) et **225 sessions sans mandat**. Cinq mandats étaient encore ouverts — **les cinq sont clos**, avec preuve committée.

\## Les cinq clôtures

| mandat | ce qui le ferme | reste |
|---|---|---|
| **S** `29ad180d` | le « 8 restants » était **faux** : 9/9 paragraphes, 19/19 verdicts ; `s/v7` fusionnée ; dernier travail `6ee4fd41` (20/11) | J4 (humain) |
| **Pensée** `e181ce02` | objectif final atteint : **V3**, 86/82/4 → 84/2, tag `exploitable-2026-11-16` ; le 150 M attendu est fait et mesuré | J4, `auto`, T132/T133 |
| **D** `aeafe951` | l'intégration attendue est là : `3e736901` (fiche liée, compteurs 624, ligne D close) | re-split 8 Ko (autre ligne) |
| **Hub 04/11** `1e7ef596` | état `59329788`, mandats `0582a6e1`, passe **finie** : 83 portes, 79 vertes, 4 rouges catégorisées (`14d2ac7d`) | runs N2 portés par `0733c5bb` |
| **Hub 02/11** `536cd5d6` | relais pris par `1e7ef596` le 04/11 08:55 | aucun |

**3 écarts d'état** ont été corrigés : `1e7ef596`, `536cd5d6` et `aeafe951` étaient `en pause` **hors** de `en-cours` — des plans qui survivaient à leur session.

\## Ce qui reste (et n'est pas un mandat)

- **J4** — adjudication humaine de l'or de rôles (second annotateur **0,71**) ;
- la décision **`auto`** du tagger (humaine, prototype **30/30**) ;
- **T132/T133** — 2/5, B13 ; et le **gold de pensée**.

Ils restent dans `docs/pilotage/en-cours.md` et la roadmap — pas dans un plan mort.

\## Contrôle et livrables

- **Contrôle négatif** : `tools/audit_sessions.py --verifier` trouvait **3** mandats ouverts hors état **avant**, **0 après** ; `--autotest` vérifie les trois refus (mandat hors état, session fantôme, mandat déclaré accepté).
- **Fiche** : `reports/rapport-cloture-sessions.md` ; **inventaire** : `reports/cloture-sessions.json` ; **outil rejouable** : `tools/audit_sessions.py`.
- **Commit** : `d916d591` — *5 mandats ouverts sur 5 clos ; 241 dossiers audités, 3 écarts corrigés, zéro abandonné*.
- **Portes vertes** : `porte-sessions`, `verifie_en_cours` (1354 mots, 1 session), `sessions --check --strict`, `audit --verifier`, `revue_documentation` (835 fiches / 1149 JSON / 131 docs / 91 portes), `verifie_journal` (241 sessions), `taille_documents`, `verifie_etat_a_jour --head`. Arbre propre.

\## Deux limites nommées

1. **Le rapport ne vaut pas clôture** : l'archivage est automatique à chaque commit — les 241 dossiers ont un 
… [541 caractères tronqués]

### Tour 2 — la consommation de nuit (à tarif élevé) doit être optimisée d'avantage. Il semble y avoir une confusion entre Utiliser D … [116 caractères tronqués]

*66 appels d'outils.* Actions notables :

- bash — Read pricing plan document
- bash — Find cost-related tools and reports
- bash — Read cost measurement tools
- bash — Find DSH vs professor mentions
- bash — Inspect teacher client and logs
- bash — Find pricing computation code
- bash — Inspect DSH trace event schema
- bash — Show one assistant message event
- bash — Show step end and delivery events
- bash — Find unit prices in reports/docs
- bash — Read tagger cost details
- bash — Compute one session cost
- bash — Find teacher logs and cache format
- bash — Read teacher usage logging and budget policy
- … et 46 autres

**Synthèse produite :**

⏵ Bilan du coût des deux usages

La confusion est réelle, et elle est **plus grosse que le plan tarifaire ne le supposait** : sur 54 jours de traces, l'agent coûte **1 005×** le professeur.

\## Les deux usages, mesurés

| | DSH (l'agent) | professeur | total |
|---|---:|---:|---:|
| messages / appels | **58 153** | **1 890** | — |
| tokens | **19,51 Md** | **403 823** | — |
| coût | **149,03 $** | **0,148 $** | **149,18 $** |
| part | **99,9 %** | **0,1 %** | 100 % |

L'agent est un client DeepSeek : chaque `assistant/message` est facturé, **la nuit au plein tarif**. Le plan tarifaire ne parlait que du professeur ; le récit de la nuit du 21-22 concluait « **Aucun appel API** » — vrai pour le professeur, faux pour l'agent : cette nuit a coûté **0,512 $** (335 messages). La nuit la plus chère de la semaine est **15 → 16/11 : 4,07 $**, dont **3,16 $** au plein tarif.

\## Où part l'argent

- **60 % au plein tarif** : **89,35 $** ; **74 %** dans la fenêtre **19:30 → 11:30** (**109,73 $**).
- **56 % en lecture de cache** (**83,73 $**) : ce sont les **sessions longues** qui coûtent, pas les tokens de sortie (33,7 %) ni le miss (10,1 %).
- Les **5 sessions les plus longues** font **43,5 %** de la facture (**64,86 $**), toutes > 3 000 messages — la plus grosse : 9 161 messages, **24,41 $**.
- Le **professeur** (0,15 $, + 0,04 $ de lots tagger documentés) est du bruit à cette échelle.

\## Les leviers, chiffrés

1. **Déplacer le travail lourd de l'agent vers 11:30 → 19:30** : le plein (89,35 $) divisé par deux → **−44,67 $ (−30 %)**. Les heures à viser : 19-23 h (≈44,9 $) et 08-11 h (≈36,1 $).
2. **Raccourcir les sessions** : contexte frais au lieu de 3 000-9 000 messages ; projection (à vérifier) **−41,9 $ (−28 %)** si le contexte moyen est divisé par deux. La clôture des cinq mandats (`d916d591`) est déjà ce levier.
3. **La nuit = scripts locaux, agent au minimum** : la nuit 15→16 a consommé **2 345 messages** pour 4,07 $ ; une nuit de scripts (≈100 messages) coûterait **≈0,17 $**. Cible : **< 1 $ de plein par nuit active** (moyenne actuelle **1,07 $**).
4. **Le professeur** : on garde lot en remisée + cache, on n'y investit pas d'ingénierie.

\## Ce qui est en place

- **`tools/cout_api.py`** : sépare **DSH** (traces de session) et **professeur** (journaux `enseignant*.jsonl`), prix chaque message à **sa** fenêtre, sort le coût par jour, **par nuit**, par session et par type (`--seuil`, `--seuil-nuit`, `--autotest`).
- **Règle 12 corrigée** (`AGENTS.md`) : « DSH es
… [1235 caractères tronqués]

### Tour 3 — ajuste les directives générales des agents pour que sdh connaisse bien les règles d'économies et reporte intelligemment  … [200 caractères tronqués]

*21 appels d'outils.* Actions notables :

- bash — Measure directive word budgets
- bash — Rewrite rule 12 and trim to budget
- bash — Add preparation cycle and checklist
- bash — Add night cycle to continuity, state and journal
- bash — Fix continuity budget and timestamps
- bash — Show violation detail
- bash — Trim state and recheck T0 budget
- bash — Final trim for T0 budget
- bash — Read en-cours header line
- bash — Inspect concurrent state changes
- bash — Diff en-cours against HEAD
- bash — Trim cost bullet and recheck budget
- bash — Check journal notes and AGENTS diff
- bash — Run all validators for directive change
- … et 7 autres

**Synthèse produite :**

⏵ Bilan des directives ajustées

Les directives portent maintenant le cycle complet, pas seulement la fenêtre.

\## Ce que dit la règle 12 (`AGENTS.md`)

- **Remisée 11:30 → 19:30** : tout ce qui consomme des **tokens** — penser, écrire les scripts, les lots API, **préparer la nuit**.
- **Pleine 19:30 → 11:30** : tout ce qui consomme du **GPU/CPU** — entraîner, tester, OCR, docs — **par des scripts préparés** ; l'agent **lance, vérifie, note — il n'explore pas**.
- **Deux files** par chantier, et **une tâche coûteuse ne commence pas en pleine**.

La formulation précédente (« le travail lourd en remisée, le local en pleine ») était trop vague : elle ne disait pas que **la préparation de la nuit est elle-même un travail de remisée**, ni que l'agent qui explore à 2 h du matin paie le plein tarif.

\## La préparation minutieuse (`plans-tarif.md` § 3)

Avant 19:30, six points obligatoires :

1. l'**objectif** et le résultat attendu, **chiffré** ;
2. les **scripts** et commandes exactes, **testés sur un échantillon** (dry-run) ;
3. ce qui peut **échouer**, le code de sortie et la conduite (relancer, arrêter, écrire) ;
4. le **contrôle négatif** ;
5. le **budget** de la nuit (`cout_api.py --seuil-nuit`) ;
6. l'**heure d'arrêt** et ce qui doit être écrit au réveil.

Et la limite est nommée : *« une nuit non préparée paie le plein tarif : l'agent qui cherche, teste et relance à 2 h du matin fait exactement ce que la préparation devait lui éviter. »*

`docs/methode/continuite.md` porte le même cycle côté sessions : **un goal de nuit se prépare en remisée et s'exécute en local**.

\## Pourquoi maintenant

C'est la mesure du tour précédent qui rend la règle concrète : **1 005×** entre l'agent et le professeur, **60 %** de la facture au plein tarif, **56 %** en lecture de cache. Les chiffres restent dans la fiche (`reports/rapport-cout-deux-usages.md`) ; les directives ne portent que la règle.

\## Commit et contrôles

- Commit **`cb243843`** : AGENTS, `plans-tarif`, `continuite`, état et récit.
- **T0 : 3 992 / 4 000 mots** (AGENTS 1 199, en-cours 1 593, tâche 1 200) ; pour tenir, j'ai resserré sans perte les règles 1, 3, 5 et 9.
- `verifie_en_cours`, `sessions --check --strict`, `audit --verifier`, `revue_documentation`, `verifie_journal`, `verifie_etat_a_jour` : **verts**. Arbre propre.

**À noter** : une autre session a commité des mesures **A5** pendant ce travail (`3db1ee1e`) et écrit l'état au même moment. Je n'ai pas touché à son contenu ; j'ai vérifié le diff avan
… [246 caractères tronqués]

### Tour 4 — on est la nuit

*5 appels d'outils.* Actions notables :

- bash — Check time, claims, GPU and gates script
- bash — Look for a prepared night plan and last gate pass
- bash — Check gates registry path convention
- bash — Launch the prepared local gate pass detached
- bash — Confirm the detached gate pass is running

**Synthèse produite :**

⏵ Bilan de la nuit

Vu : **22 h 51 EST**, fenêtre **pleine** (19:30 → 11:30). J'applique la règle 12 : pas de travail d'agent coûteux, on exécute local.

\## Lancé

La **passe complète des portes** (script préparé, 91 portes, borne 1 800 s/porte) tourne en détaché :

- **plan** : `work/portes/nuit-1122-2250/plan.md` — objectif, attendu, contrôle, arrêt, budget ;
- **registre** : `work/portes/nuit-1122-2250/registre.txt` ;
- **sortie** : `work/portes/nuit-1122-2250/sortie.txt` ;
- **état** : PID `300016`, première porte `a2.6-experts` ✅ (1 s).

**Attendu** : les vertes + les rouges **tolérées** (`indice`, `melange`, cf. `references-non-regression.md`) ; toute autre rouge est une régression. **Contrôle** : `awk '$2 != 0' work/portes/nuit-1122-2250/registre.txt` — jamais les marqueurs.

\## Ce que je ne fais pas cette nuit

- Pas d'analyse des résultats, pas d'exploration, pas de nouveau chantier : l'agent **lance, vérifie, note**.
- La lecture du registre, la fiche et `cout_api.py --seuil-nuit 1` attendent **11:30**, l'ouverture de la remisée.

Au matin :

```bash
tail -3 work/portes/nuit-1122-2250/sortie.txt
awk '$2 != 0' work/portes/nuit-1122-2250/registre.txt
```

Ce tour est le seul coût agent de la nuit ; le reste est GPU/CPU local. Si une porte rouge non tolérée apparaît, elle sera nommée à 11:30 — pas corrigée à chaud au plein tarif.

### Tour 5 — go

*14 appels d'outils.* Actions notables :

- bash — Check pass progress and tonight's cost guard
- bash — Read gate pass verdict and durations
- bash — Get time, HEAD and heartbeat line
- bash — Read pass row, budget and HEAD date
- read
- bash — Compress A5 bullets, record pass, fix heartbeat
- bash — Read current header exactly
- bash — Apply header, A5 compression and pass row
- bash — Re-run sessions gate after heartbeat fix
- bash — Add pass narrative and check journal
- bash — Commit the night pass result
- job_output
- bash — Post-commit review and freshness
- bash — Post-commit gates and journal

**Synthèse produite :**

⏵ Bilan de la passe de nuit

La passe est finie : **91 portes, 88 vertes, 3 rouges**.

| porte | code | durée | verdict |
|---|---:|---:|---|
| `indice` | 1 | 829 s | rouge **structurelle** connue (l'indice extérieur ne se sépare pas du témoin) |
| `melange` | 1 | 107 s | rouge **structurelle** connue (l'état ne rend pas le code dans l'invite) |
| `sessions` | 1 | 0 s | **transiente** : heartbeat de la session de clôture périmé de 651 min |

La troisième était de mon fait : le mandat n'avait pas été rafraîchi depuis 13 h 45. **Heartbeat remis à 07 h 25, `porte-sessions` rejouée verte.** Les deux autres sont les rouges tolérées de `references-non-regression.md` — rien de nouveau.

\## Ce qui a été fait

- Passe **locale** : 22 h 51 → 00 h 49, 91 portes, borne 1 800 s/porte, machine au repos, **zéro analyse d'agent pendant la nuit** (le registre est la preuve).
- **Registre** : `work/portes/nuit-1122-2250/registre.txt` ; contrôle par `awk '$2 != 0'` → 3 rouges nommées.
- **État** : ligne « dernière passe » mise à jour, en-tête au 23/11.
- **Journal** : récit de la passe ajouté.
- **Budget** : l'état était à **4 045 mots** (les deux puces A5 de l'autre session) ; resserré à **3 954 / 4 000** sans perdre de fait — les fiches portent le détail.
- **Commit** `5cb7a711` ; arbre propre ; revue, journaux, sessions, fraîcheur : verts.

\## La suite

Il est **07 h 25**, encore en **plein tarif** : je n'ouvre pas l'analyse des deux rouges, je ne relance pas de passe. Rendez-vous à **11 h 30** (remisée) pour :

1. lire `indice` et `melange` dans leurs journaux et confirmer qu'elles restent structurelles ;
2. `cout_api.py --seuil-nuit 1` sur la nuit écoulée ;
3. préparer la nuit suivante (scripts, dry-run, budget) avant 19 h 30.

C'est exactement le cycle : la nuit a exécuté, la remisée lira et décidera.

### Tour 6 — maintenant il est 8h04

**Synthèse produite :**

⏵ 8 h 04, plein tarif : je collecte en local pour 11 h 30, sans analyse

### Tour 7 — è quelle heure locale commence le tarif réduit et jusqu'à quelle heure

**Synthèse produite :**

⏵ Réponse directe : la fenêtre remisée en heure locale

**11 h 30 → 19 h 30, heure locale** (America/Toronto, **EST** en novembre).

C'est la traduction de la fenêtre officielle DeepSeek, ancrée en **UTC 16:30 → 00:30** :

| | UTC | Toronto (EST, UTC−5) |
|---|---|---|
| début remisé | 16:30 | **11:30** |
| fin remisé | 00:30 | **19:30** |
| plein tarif | 00:30 → 16:30 | **19:30 → 11:30** |

Aujourd'hui (lundi 23/11), le tarif réduit commence donc à **11 h 30** et finit à **19 h 30** ; à 8 h 04, il reste **3 h 26** de plein tarif.

Deux précisions :

- **La fenêtre est ancrée en UTC**, pas en heure locale : en été (EDT, UTC−4), elle tombe **12 h 30 → 20 h 30** à Toronto. Le dépôt écrit « 11:30 → 19:30 » en EST ; c'est la même règle.
- **Le week-end** : la règle du dépôt ([`plans-tarif.md`](docs/pilotage/plans-tarif.md)) dit « remisé toute la journée », mais elle est à confirmer sur la page officielle — c'est la question ouverte notée dans l'état, avec la borne haute à **169,41 $** si c'est faux.

La page de référence reste celle de DeepSeek (`api-docs.deepseek.com`, section *pricing*) ; le dépôt en est la copie de travail.

### Tour 8 — devrait-on altérer la politique pour permettre d'utiliser un petit modèle local pendant la période plein tarif?

**Synthèse produite :**

⏵ Réponse de politique : le petit modèle local vaut-il une exception ?

Ma recommandation : **non pour le professeur, non pour l'agent en général — oui, éventuellement, pour une classe étroite de tâches, après mesure.**

\## Ce que la politique protège aujourd'hui

- **Règle 11** : les professeurs passent par l'API, **jamais** par un serveur local (`llama-server`, `ollama`) ; le GPU est réservé à Drave.
- **Règle 12** : la nuit (plein tarif), on exécute **des scripts locaux**, l'agent au minimum.

Un petit modèle local touche les deux : c'est un serveur local, et il prend le GPU au moment où le dépôt veut y faire tourner l'entraînement et les mesures.

\## Ce que les chiffres disent

| usage | coût mesuré (54 j) | part | un local le remplace ? |
|---|---:|---:|---|
| **agent (DSH)** | **149,03 $** | **99,9 %** | c'est le seul gros levier… mais il planifie et appelle des outils |
| **professeur** | **0,148 $** | **0,1 %** | aucun intérêt : on économise des centimes |

Le professeur est déjà négligeable ; le localiser serait du travail pour rien. L'agent est le seul enjeu — mais son coût n'est pas « le modèle » : **56 % est de la lecture de cache** (sessions longues) et **43,5 % vient de cinq sessions**. Un petit modèle local ne réduit pas ça : il change la qualité et déplace la dépense vers le GPU.

\## Pourquoi un petit local ne remplace pas l'agent

- **Capacité** : un 0,5B est un modèle de démonstration (les portes rouges l'ont montré) ; un 7B-14B tient sur 16 Go, mais l'agent doit **planifier, choisir des outils, tenir un état** — c'est précisément ce que le 7B local ne fait pas au niveau de `deepseek-flash`. Le dépôt l'a mesuré pour le tagging (POS local 0,8483 contre 0,9572 par l'API) ; pour l'agentique, l'écart serait plus grand.
- **GPU** : la nuit est le créneau des **runs lourds** (entraînement, passes, mesures). Un modèle local d'agent prendrait la carte au détriment de ces runs — l'inverse du cycle qu'on vient d'écrire.
- **Harnais** : DSH tourne sur `deepseek-flash` via `deepseek-official` ; le basculer sur un endpoint local est une capacité du harnais, pas une décision du dépôt.

\## L'exception qui pourrait se défendre

Un local **étroit, borné, sur CPU** (pas sur le GPU de Drave), pour des tâches de **forme** et non de jugement :

- résumer un journal de run, classer des lignes, rédiger un brouillon de message de commit ;
- **jamais** de planification, d'appel d'outils ou d'écriture d'état ;
- **opt-in** par tâche, avec un **contrôle de qualité*
… [867 caractères tronqués]

### Tour 9 — Historiquement, les charges lourdes en gpu de Drave sont rares. On pourrait même utiliser un GPU a temps plein pour le h … [298 caractères tronqués]

*4 appels d'outils.* Actions notables :

- list_subagent_models
- bash — Check local models, GPU memory and DSH config
- bash — Read Bonsai report and locate the 27B model

**Synthèse produite :**

⏵ Révision de la politique : le local devient défendable, avec préemption et porte de qualité

Tu as raison sur le fond, et je révise ma position : mon « non » était trop catégorique. Les faits sont là :

- **Les deux GPU sont à 0 %** (16 Go chacun) ; les charges lourdes de Drave sont rares, comme tu le dis.
- Le **Bonsai 27B ternaire** est déjà sur la machine (`/home/stephane/IA/modeles/bonsai/`, **7,63 Go**) et mesuré : **PPL 4,7165** sur la prose du dépôt, **619,8 t/s** en préfill, **32,94 t/s** en génération sur **une** RTX 5000 ([rapport](reports/rapport-final-bonsai-ternaire.md)).
- Le harnais a déjà un fournisseur local : **`hauru-local`** sert **Codestral 22B Q4** (`list_subagent_models`).
- En novembre au Québec, l'électricité des GPU part en **chaleur utile** : le coût marginal n'est pas zéro, mais il est faible et récupéré.

\## Ce que la politique devrait devenir

Trois clauses, pas un abandon :

1. **Agent local autorisé sur un GPU dédié**, avec un **claim de priorité basse** : les runs lourds de Drave (entraînement, mesures) **préemptent**, et l'agent repasse à l'API pour la durée. C'est le mécanisme `work/ressources.json` qui porte déjà les claims.
2. **Professeurs : API** (0,148 $, 0,1 %) — aucune raison de les localiser ; exception seulement si un banc le justifie.
3. **Porte de qualité** : pas de remplacement du modèle principal avant un **rejeu de 50 tours réels** (mêmes invites, mêmes outils) contre `deepseek-flash` ; en attendant, le local est **opt-in pour les sous-agents** et les tâches de forme.

\## L'architecture qui colle aux mesures

| GPU | usage | pourquoi |
|---|---|---|
| **GPU0** | **agent local** (Bonsai 27B Q2_0, 7,63 Go) | tient sur 16 Go, 33 t/s, laisse de la place au KV |
| **GPU1** | **Drave** (entraînement/mesures) ou **Codestral 22B** pour les sous-agents de code | un modèle par carte |

Le **NVLink en layer split ne vaut pas le coup** : le rapport mesure **+5 %** seulement à deux cartes. Mieux vaut un modèle par GPU qu'un modèle partagé. La vraie contrainte n'est pas la mémoire, c'est le **contexte** : 7,63 Go de poids + le KV sur 16 Go ; il faudra vérifier la longueur utile (32 k ?) avant d'en faire l'agent principal — sinon, sous-agents à contexte court.

\## Le coût, honnêtement

Pas zéro : ~0,4-0,8 kW, soit **~0,8-1,3 $/jour** au tarif québécois — mais en hiver cette chaleur **remplace du chauffage**, donc le coût net est proche de zéro ; en été, il se paie. C'est **~1-2 $/jour** contre les **2,76 $/jour** moyens 
… [923 caractères tronqués]

### Tour 10 — étudie les repos /home/stephane/Data13TB/stephane/GitHub/llama.cpp-k3/ et /home/stephane/Data13TB/stephane/GitHub/llama. … [4 caractères tronqués]

*16 appels d'outils.* Actions notables :

- bash — Inventory both llama.cpp repos
- bash — List repo contents, READMEs, binaries
- bash — Check commits, CUDA flags and versions
- bash — Inspect BeeLlama agentic serving and fork commits
- bash — Check model support and GGUF architecture
- bash — Read CUDA build script, provider config and server flags
- bash — Read local provider endpoint and generic serve script
- bash — Read host model assessment and fork base
- bash — Check running local server and model inventory
- bash — Read the RTX 5000 local tuning notes
- bash — Check qwen35 support in CUDA build and GGUF inventory
- bash — Check upstream k3 qwen35 support and build
- bash — Inspect local GGUF sizes and architectures
- bash — Check DeepSeek and Qwen3 MoE architecture support
- … et 2 autres

**Synthèse produite :**

⏵ Étude terminée : deux rôles distincts, un seul build CUDA

\## 1. Les deux dépôts

| | `llama.cpp-k3` | `llama.cpp` |
|---|---|---|
| **nature** | amont **ggml-org** propre, `edd6e2b` (03/10) | **fork BeeLlama** (Anbeeld), branche `kvarn-full`, `origin` = ton dépôt |
| **build** | `build/` **CPU seul** (`GGML_CUDA=OFF`, v0.25.3) | `build-cuda/` **CUDA ON, SM 7.5**, v11017 (`aca5f933b`), + `build/` CPU |
| **usage** | **référence/oracle** : analyses CPU, PPL, correction | **stack de service locale** : agentique, KV, tuning |
| **état** | propre, un seul commit visible, aucun patch | HEAD `a8f2635f8` (docs), build à **1 commit** de HEAD |

Le « k3 » n'est pas un fork : c'est un checkout amont récent. Le fork, lui, porte tout le travail local.

\## 2. Ce que le fork apporte (et qui compte pour l'agent)

- **KVarN** : quantification du KV (cache) + « tail » de précision, mesurée sur Codestral — `kvarn4 + tail 1024` : **KLD 0,0010**, **98,6 %** de même top-p ; Qwen2.5-Coder-32B : 98,6 %.
- **Serveur agentique** (`scripts/serve-agentic.sh` : gpt-oss-120b + étage « réflexe » `/v1/decision` en 55-80 ms), correctifs **d'appels d'outils** (gpt-oss `final + constrain`), protection anti-boucle de raisonnement, draft adaptatif, EAGLE3.
- **Tuning mesuré sur ce host** (`docs/local-tuning-rtx5000.md`) : `-t 20` **sans** `--numa` ; `-sm tensor` + NCCL = **59,7 t/s** contre 39,2 en layer (**+54 %**), préfill 1604 contre 1094 ; `-fa on` (+8 %/+4 %) ; NCCL dans `~/.local/nccl` ; modèles sur NVMe.
- **Build CUDA maison** (`scripts/build-cuda.sh`) : CUDA 13 + GCC 15 + glibc 2.43 contournés, `CMAKE_CUDA_ARCHITECTURES=75`, `GGML_CUDA_FA=ON`.

Donc : **k3 = oracle CPU**, **llama.cpp = serveur GPU**. C'est le fork qu'il faut lancer.

\## 3. Les modèles réellement présents

| modèle | taille | arch | tien | note |
|---|---:|---|---|---|
| **Bonsai 27B Q2_0** | 7,2 Go | `qwen35` | **1 GPU** | 256 k de contexte, template de chat, **PPL 4,7165**, 33 t/s ; appels d'outils **non testés** |
| **Qwen3-30B-A3B-Instruct-2507 Q4_K_M** | 18 Go | `qwen3moe` (128 experts, 8 actifs) | **2 GPU** (tensor) | 256 k, template **avec outils** ; 3 B actifs → rapide ; **meilleur candidat agent** |
| Qwen3-0.6B Q8 | 610 Mo | `qwen3` | 1 GPU | jouet |
| DeepSeek-V4.1-Flash Q2 | **3 Ko** | — | — | **stub inutilisable** : le V4.1 Flash local n'existe pas, seule l'API l'a |
| Codestral 22B (fournisseur) | **absent** | — | — | le GGUF n'est plus sur disque |

Les deux arbres supportent `qwen35`, `qwen3moe`, `d
… [2377 caractères tronqués]

### Tour 11 — On peut télécharger d'autres modèles au besoin. on peut aussi avoir notre fork de dsh pour une autonomie totale et mettr … [33 caractères tronqués]

*7 appels d'outils.* Actions notables :

- bash — Locate DSH installation and processes
- bash — Read DSH profile config and look for source
- bash — Inspect DSH package, plugins and docs
- bash — Inspect the default-model plugin implementation
- bash — Check profile structure and CLI options
- bash — Read imported settings and subagent docs
- bash — Check disk space and model inventory

**Synthèse produite :**

⏵ DSH est MIT et à plugins : l'inversion est un profil, pas un fork

Bonne nouvelle : **le fork n'est pas nécessaire pour l'inversion**. DSH (`@deepseek-ai/dsh` **0.2.0-rc.2**, **MIT**, monorepo `deepseek-ai/deepseek-harness`) est un harnais **à plugins Cordis**, et le modèle principal est un simple champ de configuration.

\## Ce qui est déjà possible sans toucher au code

```yaml
\# ~/.dsh/profiles/local/cordis.patch.yml
- id: agent-default-model            # le modèle PRINCIPAL
  config:
    provider: hauru-local
    model: Qwen3-30B-A3B-Instruct-2507-Q4_K_M.gguf
- id: llm-pi-ai                      # la route locale (OpenAI-compatible)
  config:
    providers:
      hauru-local:
        baseURL: http://127.0.0.1:8000/v1
        headers: { Authorization: "Bearer hauru-local" }
        models:
          - id: Qwen3-30B-A3B-Instruct-2507-Q4_K_M.gguf
            contextWindow: 32768
- id: subagent-model-selection-settings   # la frontière en SOUS-AGENT
  config:
    allowedModels:
      - { provider: hauru-local, model: Qwen3-30B-A3B-Instruct-2507-Q4_K_M.gguf }
      - { provider: deepseek-official, model: deepseek-flash }
```

Le CLI sait créer le profil : `dsh local --from-default-profile web`, puis on édite son `cordis.patch.yml` (ou `dsh tui --patch ./local.yml` sans modifier le profil). Le plugin `dsh-tool-subagent` accepte déjà `provider`/`model` par délégation : **le modèle frontière en sous-agent est natif**, il suffit de l'autoriser et de dire dans les instructions quand déléguer.

\## Ce qui manque, et où le mettre

| besoin | profil | plugin | fork du harnais |
|---|:--:|:--:|:--:|
| modèle principal local | ✅ | | |
| frontière en sous-agent | ✅ | | |
| démarrage/santé du serveur llama.cpp | | ✅ | |
| **repli automatique** local → API si outil invalide/timeout | | ✅ | |
| garde de contexte pour un 32 k | | ✅ | |
| compteur de coût local (kWh) + API | | ✅ | |
| routage « tâche dure → sous-agent frontière » | | ✅ (prompt/plugin) | si heuristique profonde |
| boucle d'agent modifiée | | | ✅ |

Le **fork utile est donc un plugin** (`dsh-plugin-local-router`), pas le harnais : le monorepo est en RC, et un fork complet coûterait le rebasage à chaque version. Le fork du harnais ne se justifie que si la boucle elle-même doit changer (routage, compaction, budgets) au-delà de ce que Cordis expose.

\## Les modèles

- **Qwen3-30B-A3B-Instruct-2507 Q4_K_M** — déjà là (18 Go), `qwen3moe`, 128 experts/8 actifs, template **avec outils**, 256 k nominal. **Premier c
… [2425 caractères tronqués]

### Tour 12 — oui, et d'ici là on essaie d'avoir tous les fichiers déjà téléchargés pour ne pas perdre de temps

*25 appels d'outils.* Actions notables :

- bash — Check network, HF CLI and model download references
- bash — Find download URLs and sizes
- bash — Read fork notes on gpt-oss model sources
- bash — List HF files for gpt-oss and Qwen2.5 7B
- bash — Get download sizes and locate vision 7B
- bash — Start model copies and downloads in background
- bash — Relaunch downloads with absolute paths
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/agent-local/PLAN.md`
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/agent-local/serve.sh`
- bash — Check llama-server flags
- bash — Check load-mode and cmoe flags
- bash — Check cmoe flag and download progress
- bash — Find the CPU-MoE flag name
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/agent-local/serve.sh`
- … et 10 autres

**Synthèse produite :**

⏵ Tous les fichiers sont téléchargés et vérifiés

**Les quatre fichiers sont prêts sur `~/FastNVMe/models/`** (620 Go libres) :

| fichier | taille | vérification |
|---|---:|---|
| `qwen3-30b-a3b-Q4_K_M.gguf` | 18,56 Go | copié du HDD |
| `Ternary-Bonsai-2-27B-Q2_0.gguf` | 7,63 Go | copié du HDD |
| `gpt-oss-120b-MXFP4.gguf` | 63,39 Go | **SHA-256 = `582bd40f…`**, celui de HF |
| `eagle3-gpt-oss-120b-Q8_0.gguf` | 0,85 Go | **SHA = `1f428ef9…`**, celui de HF |

Le téléchargement du gpt-oss a tenu ~100 Mo/s (≈10 min) ; le SHA de 63 Go a pris 5 min 22. Aucun appel API, aucun serveur lancé, aucun GPU occupé.

\## Les scripts de 11 h 30

Tout est dans `work/agent-local/` (ignoré par git) :

- **`serve.sh`** — `qwen3` (2 GPU, tensor, 32 k), `bonsai` (1 GPU, 16 k), `gpt-oss` (experts en RAM, EAGLE3, NUMA), port 8000, alias stables.
- **`cordis.local.yml`** — agent principal **local** (Qwen3), sous-agent **frontière** `deepseek-flash` ; les trois modèles locaux déclarés.
- **`banc.py`** — 5 tâches d'outils (météo, lecture, grep, diff, calcul) ; local seul, ou `--api` pour comparer à `deepseek-flash`.
- **`check.sh`** — tailles, SHA (`--sha`), santé du serveur.
- **`PLAN.md`** — la checklist, les risques, le critère de passage (5/5 outils).
- **`MANIFEST.json`** — les SHA et tailles attendus.

\## À 11 h 30 (dans ~2 h 15)

```bash
systemctl --user stop hauru-gpu-guard.timer 2>/dev/null || true
work/agent-local/serve.sh qwen3                 # 2 GPU, tensor, 32 k
work/agent-local/check.sh                       # health + /v1/models
dsh local --from-default-profile web            # puis copier cordis.local.yml
work/agent-local/banc.py --api                  # 5/5 ? + comparaison remisée
```

Si le 30B charge mal ou échoue aux outils : `serve.sh gpt-oss` (63 Go en RAM, 12,9 t/s avec EAGLE3, appels d'outils natifs déjà validés par le fork).

Les deux risques à surveiller au premier lancement : le **KV à 32 k** sur 18,5 Go de poids (si OOM, `-c 16384`), et `-sm tensor` si le build n'a pas NCCL (repli `-sm layer`). Le reste — profil, banc, garde-fou — est prêt.

### Tour 13 — ding!

*33 appels d'outils.* Actions notables :

- bash — Check time, GPU, guard and API key
- bash — Stop guard, start Qwen3 server, wait for health
- job_output
- bash — Run 5-tool benchmark local vs API
- bash — Fix accent normalization and rerun benchmark
- bash — Run DSH headless with local model
- bash — Test frontier model as subagent from local main
- bash — Inspect trace for subagent delegation
- bash — Inspect both headless traces and subagent config
- bash — Show subagent call arguments and result
- bash — Extract bench stats and GPU memory
- bash — Separate local model usage in cost meter
- bash — Copy benchmark JSON to reports
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-agent-local-qwen3.md`
- … et 16 autres

**Synthèse produite :**

⏵ Bilan : l'agent local tourne, DSH est dessus

**Ça tourne.** Le timer a sonné à 11 h 31 ; à 11 h 45, DSH répondait avec un modèle **100 % local**.

\## Les chiffres

| | local Qwen3-30B-A3B | frontière deepseek-flash |
|---|---:|---:|
| outils | **5/5** | **5/5** |
| latence moyenne | **0,42 s** (0,17-0,57) | **1,34 s** (1,20-1,44) |
| débit | **52-60 t/s** | — |

- Serveur monté en **13 s**, **10 732 MiB par GPU**, `n_ctx = 32768`, 4 slots.
- `dsh headless` sur « Lis README.md » : **« # Drave »**, prompt de **3 672 tokens**, **0 troncature**.
- Le modèle local **appelle l'outil `subagent`** (`subagent({"description":"calcul","prompt":"Combien font 17 × 23 ?"})` → 391) : la délégation fonctionne.
- Coût API du run local : **0 $** — 53 208 tokens locaux, comptés séparément par `cout_api.py`.

\## Ce qui est en place

- **Commit `b404eeaf`** : fiche [`rapport-agent-local-qwen3.md`](reports/rapport-agent-local-qwen3.md), banc [`banc-agent-local.json`](reports/banc-agent-local.json), scripts versionnés dans [`tools/agent-local/`](tools/agent-local/) (`serve.sh`, `banc.py`, `check.sh`, `cordis.local.yml`, `MANIFEST.json`).
- État, journal, roadmap : à jour ; revue, portes, journaux, budgets **verts** ; arbre propre.
- **Le serveur tourne** sur `127.0.0.1:8000` (health ok) ; le **garde-fou est arrêté** pour le test.

\## Ce qui reste ouvert

1. **Le sous-agent n'est pas forcé vers la frontière** : le modèle local appelle `subagent` mais ne passe pas `provider: deepseek-official` ; l'enfant prend le modèle par défaut. Il faut un **routeur** (prompt ou plugin) pour les tâches dures.
2. **La session longue** : 5 tâches courtes, 32 k ; la compaction et les cycles de 20 tours ne sont pas testés.
3. **La politique** : la règle 11 dit encore « GPU réservé à Drave, pas de serveur local ». Le garde-fou est arrêté ; il faut soit le **remettre** (et le serveur meurt), soit **écrire l'amendement** : agent local sur GPU0, préemption par les runs Drave, allowlist du serveur désigné, professeurs à l'API.

Pour essayer tout de suite :

```bash
dsh headless --patch tools/agent-local/cordis.local.yml "Lis README.md et dis-moi la première ligne."
```

**La prochaine action, c'est l'amendement de la règle 11 et l'allowlist du garde-fou** — ou je remets le garde-fou et j'arrête le serveur. Tu veux que je l'écrive maintenant ?

### Tour 14 — go

*25 appels d'outils.* Actions notables :

- bash — Read GPU guard script and systemd units
- read
- bash — Backup the guard script
- write `/home/stephane/.local/bin/hauru-gpu-guard`
- bash — Test guard allowlist in dry run with second server
- bash — Run guard for real and restart timer
- bash — Inspect and clean the killed second server
- bash — Harden kill and re-test guard control
- bash — Fix guard, create local profile and validate config
- bash — Inspect merged subagent entries
- bash — Fix TUI subagent models and validate
- bash — Add stop mode and version allowlist
- bash — Amend AGENTS rule 11 and trim to budget
- bash — Show the two budget violations
- … et 10 autres

**Synthèse produite :**

⏵ Bilan : la politique de l'agent local est en place et testée

**La règle 11 est amendée, le garde-fou est allowlisté, et le test a tranché.**

\## Ce qui a changé

- **`AGENTS.md` règle 11** : « GPU : Drave d'abord, l'agent local en priorité basse » — un `llama.cpp` **désigné** peut servir l'agent ; un run lourd le **préempte** (`serve.sh stop`) ; les **professeurs restent à l'API**. Le budget AGENTS tient (1 192/1 200).
- **`ressources.md`** : la section GPU/agent local/professeurs, l'allowlist, la porte de qualité.
- **`plans-tarif.md`** : les **trois usages** — agent local (GPU, kWh), agent DSH (API), professeur (API) — et la fenêtre de chacun.
- **`tools/agent-local/`** : `serve.sh` gagne `stop` (préemption manuelle), l'allowlist est versionnée (`gpu-guard.allow`).

\## Le garde-fou, testé

`hauru-gpu-guard` lit `~/.config/drave/gpu-guard.allow` : le serveur désigné (port 8000 + qwen3-30b-a3b / bonsai-27b / gpt-oss-120b) est **laissé**, les autres sont **tués** (SIGINT puis SIGKILL).

| processus | port | verdict |
|---|---|---|
| Qwen3-30B principal | 8000 | **laissé** |
| Qwen3-0.6B de contrôle | 8001 | **tué** |

Testé en dry-run puis en réel ; le **timer est réactivé** (`active`), et le serveur principal est toujours **healthy** (10,7 Go par GPU).

\## Le profil `local` persistant

`~/.dsh/profiles/local` (copie de `dsh-tui` + l'overlay) : agent principal **local**, sous-agent **`deepseek-flash`** ; les deux entrées de sélection de sous-agent (TUI et générique) sont alignées sur qwen3/gpt-oss/deepseek. Validation : `dsh local --dump-config` montre `provider: hauru-local`, `model: qwen3-30b-a3b`.

\## Commits

- `c50c719e` — la politique (règle 11, docs, garde-fou, profil, fiche mise à jour).
- `c1618277` — heartbeat à 13 h 20 + la politique dans le plan.

Arbre propre ; sessions, état, journal, revue, fraîcheur, audit : **verts**.

\## Deux rouges qui ne sont pas de moi

`python3 tools/taille_documents.py` signale :

- `docs/README.md` : **1 022** mots > 1 000 ;
- `docs/pilotage/roadmap.md` : **9 275** mots > 9 000.

Ce sont des ajouts **A6/théorie de l'autre session**, commités, que je n'ai pas touchés pour ne pas écraser son travail. La revue de documentation passe (elle ne vérifie pas ces budgets), mais la **passe de portes les verra**. Ils sont à resserrer — les fiches portent déjà le détail.

\## Où on en est

Le serveur local tourne sur `127.0.0.1:8000`, le garde-fou est actif, et `dsh local` lance la TUI avec l'agent local. La suite, dans l'état
… [172 caractères tronqués]

### Tour 15 — le serveur 127.0.0.1:8000 est-il compatible aux agents? comment l'utiliser dans copilot

*7 appels d'outils.* Actions notables :

- bash — Check Copilot/VS Code installation and network
- bash — Test models, tool call and Responses API
- bash — Read Copilot local-model extensions configs
- bash — Check Copilot CLI and Continue config
- bash — Read Copilot LLM gateway README and commands
- bash — Read gateway readme and defaults
- bash — Read gateway setup steps and picker

**Synthèse produite :**

⏵ Réponse : compatible agents, et deux chemins Copilot (BYOK natif ou la passerelle déjà installée)

**Oui, le serveur est compatible agents** — et je l'ai vérifié à l'instant :

- `/v1/models` → `qwen3-30b-a3b` ;
- `/v1/chat/completions` avec `tools` → `finish_reason: "tool_calls"` et `get_weather({"city":"Montréal"})` correct ;
- `/v1/responses` → **200** ;
- streaming et appels d'outils OpenAI ; DSH tourne dessus (5/5 au banc), et 4 slots sont ouverts.

Les limites à connaître : **32 k de contexte** (`-c 32768`), **texte seulement**, 4 requêtes simultanées, 10,7 Go par GPU.

\## Dans Copilot (VS Code 1.144)

Deux chemins ; les deux extensions sont **déjà installées** chez toi.

\### 1. La passerelle installée (`github-copilot-llm-gateway`)

Son `serverUrl` par défaut est **déjà** `http://localhost:8000` — c'est exactement le serveur. Il ne reste qu'à préciser le contexte et à rafraîchir :

```jsonc
{
  "github.copilot.llm-gateway.serverUrl": "http://localhost:8000",
  "github.copilot.llm-gateway.modelContextWindows": { "qwen3-30b-a3b": 32768 },
  "github.copilot.llm-gateway.defaultMaxOutputTokens": 4096,
  "github.copilot.llm-gateway.enableToolCalling": true,
  "github.copilot.llm-gateway.parallelToolCalling": false,
  "github.copilot.llm-gateway.agentTemperature": 0.2,
  "github.copilot.llm-gateway.requestTimeout": 600000,
  "github.copilot.llm-gateway.enableImageInput": false
}
```

Puis, dans la palette : **« Configure Server »** (URL `http://localhost:8000`, clé vide — le serveur n'en demande pas), **« Test Server Connection »**, **« Refresh Models »**. Le modèle apparaît dans le sélecteur de Copilot Chat ; choisis `qwen3-30b-a3b`, mode **Agent**. La passerelle répare en plus les appels d'outils tronqués, route les blocs `<think>` et **détecte le contexte** (`meta.n_ctx`) ; l'override `modelContextWindows` évite qu'elle prenne les 262 144 par défaut.

\### 2. Le BYOK natif de VS Code (≥ 1.122)

Palette → **« Chat: Manage Language Models »** → **Custom Endpoint** :

- URL : `http://127.0.0.1:8000/v1`
- clé : n'importe quoi (`hauru-local`)
- modèle : `qwen3-30b-a3b`
- contexte : **32768**, sortie 4096, tool calling activé.

C'est le chemin le plus simple pour un modèle bien élevé ; la passerelle est le filet de sécurité.

\### 3. Continue (déjà installé)

Ton `~/.continue/config.yaml` pointe déjà `http://localhost:8000/v1` avec l'ancien Codestral ; remplace le modèle :

```yaml
- name: Qwen3 30B local
  provider: llama.cpp
  model: qwen3-30b-a3b
  apiBase
… [1099 caractères tronqués]

### Tour 16 — oui

*5 appels d'outils.* Actions notables :

- read
- bash — Check code CLI, VS Code process, model metadata
- bash — Find the gateway context-window setting key
- bash — Write gateway settings and validate JSON
- bash — Run server-side gateway connection tests

**Synthèse produite :**

⏵ C'est écrit et testé

\## Réglages écrits

`~/.config/Code/User/settings.json` (sauvegarde : `settings.json.bak-20261123`, JSON valide) :

```jsonc
"github.copilot.llm-gateway.serverUrl": "http://127.0.0.1:8000",
"github.copilot.llm-gateway.modelContextWindows": { "qwen3-30b-a3b": 32768 },
"github.copilot.llm-gateway.defaultMaxTokens": 32768,
"github.copilot.llm-gateway.defaultMaxOutputTokens": 4096,
"github.copilot.llm-gateway.enableToolCalling": true,
"github.copilot.llm-gateway.parallelToolCalling": false,
"github.copilot.llm-gateway.agentTemperature": 0.2,
"github.copilot.llm-gateway.requestTimeout": 600000,
"github.copilot.llm-gateway.enableImageInput": false
```

J'ai mis `127.0.0.1` et non `localhost` (le serveur n'écoute qu'en IPv4) ; le contexte est épinglé à 32 k, le serveur le confirme.

\## Test « Test Server Connection », côté serveur

Je ne peux pas déclencher une commande VS Code depuis le shell ; j'ai donc exécuté **les mêmes appels** que la passerelle :

| test | résultat |
|---|---|
| `/v1/models` | `qwen3-30b-a3b`, `n_ctx=32768`, `n_ctx_train=262144` |
| `/v1/chat/completions` | `"OK"`, 16 tokens |
| outils | `tool_calls : get_weather({"city":"Montréal"})` |
| streaming | SSE `data:` avec `Bonjour` |
| `/props` | `n_ctx=32768`, `total_slots=4` |

Tout est **vert** : la connexion de la passerelle passera.

\## Le clic qui reste, dans VS Code

1. `Ctrl+Shift+P` → **« GitHub Copilot LLM Gateway: Test Server Connection »** (confirme dans la barre d'état) ;
2. **« Refresh Models »** ;
3. dans le sélecteur de Copilot Chat, choisis **`qwen3-30b-a3b`**, puis le mode **Agent**.

Si la clé est demandée : **« Configure Server »** avec n'importe quoi (`hauru-local`) — le serveur n'a pas d'authentification. La passerelle détecte aussi le contexte via `meta.n_ctx` ; l'override est une ceinture.

\## Les alternatives

- **BYOK natif** (VS Code ≥ 1.122) : `Chat: Manage Language Models` → **Custom Endpoint** → URL `http://127.0.0.1:8000/v1`, clé libre, modèle `qwen3-30b-a3b`, contexte 32768, outils.
- **Continue** : ton `~/.continue/config.yaml` pointe déjà `http://localhost:8000/v1` ; l'entrée s'appelle encore `Codestral 22B` et ce fichier n'existe plus — remplace `model: codestral-22b` par `model: qwen3-30b-a3b` (rôles `chat`/`edit`/`apply`).
- **Copilot CLI** : `/usr/bin/copilot` n'est qu'un stub et le CLI ne prend pas d'endpoint local ; pour le terminal, c'est DSH (`dsh local`) ou `aider`/`opencode`.

\## À savoir

- **32 k de contexte** : le gateway fa
… [611 caractères tronqués]

### Tour 17 — This is an automatically generated checkpoint condensing an earlier span of the conversation to free up context. Treat t … [13373 caractères tronqués]

*5 appels d'outils.* Actions notables :

- bash — Check DSH portability, server options, firewall and LAN peers
- bash — Locate dsh CLI and TUI package
- bash — Inspect DSH CLI and TUI package platform fields
- bash — Check TUI license, bash tool and DSH CLI help
- bash — Confirm pwsh and bash tool platform support

**Synthèse produite :**

⏵ Réponse : oui, et le TUI est déjà un paquet MIT forkable ; Windows natif est supporté via `pwsh`

**Oui — et c'est plus simple que prévu.** Le TUI que tu utilises n'est pas dans le cœur DSH : c'est un paquet **séparé, MIT** — `@deepseek-harness-tui/dsh-tui` 0.14.0, dépôt [`ccch1mneyyy/dsh-TUI`](https://github.com/ccch1mneyyy/dsh-TUI). C'est du **Node/Ink**, sans restriction d'OS (`engines: node ^22.19 || >=24`), et le DSH de base fournit un outil **`pwsh`** (le jumeau PowerShell de `bash`) : **Windows natif est supporté**, pas seulement WSL.

\## L'architecture

```
Windows : dsh-tui (Node) ──HTTP──> Hauru : llama-server 192.168.1.101:8000/v1
          outils pwsh/fs/git                 modèle qwen3-30b-a3b (GPU)
```

Le TUI, les fichiers et les outils tournent **sur Windows** ; le modèle et le GPU restent **sur Hauru**. Les outils `fs`, `fs-search`, `pwsh` sont cross-platform ; `bash` n'est nécessaire que si tu veux Git Bash/WSL.

\## Côté Hauru (le vrai prérequis)

Le serveur n'écoute que `127.0.0.1` : Windows ne peut pas le joindre. Il faut :

1. **`serve.sh`** : ajouter `HOST`/`KEY` → `--host 0.0.0.0 --api-key hauru-local` (le profil DSH envoie déjà `Authorization: Bearer hauru-local`).
2. **Firewall LAN** : `sudo ufw allow from 192.168.1.0/24 to any port 8000 proto tcp` (le `sudo -n` demande ton mot de passe ; je ne peux pas le faire seul).
3. **Test** : `curl -H 'Authorization: Bearer hauru-local' http://192.168.1.101:8000/v1/models` ; le garde-fou reste inchangé (port 8000 + modèle désigné).

C'est ~30 min, et ça profite aussi à ton VS Code Windows.

\## Côté Windows

**Natif (recommandé si PowerShell 7 est là)** :

- Node **22.19+** ; `npm i -g @deepseek-ai/dsh` ;
- profil `%USERPROFILE%\.dsh\profiles\local-win` : copie du profil `dsh-tui` (`package.json` + `cordis.yml` + ton patch) avec l'URL `http://192.168.1.101:8000/v1`, la clé, le modèle, le contexte 32768 ;
- `dsh plugin --profile local-win install` puis `dsh local-win` ;
- le `pwsh` tool (PowerShell 7) ; le `bash` désactivé dans le patch pour ne pas tenter Git Bash ;
- un launcher `dsh-local.ps1` qui teste `/v1/models` puis lance le TUI ;
- Windows Terminal pour l'Ink/ANSI.

**WSL2 (le filet)** : Ubuntu + Node + DSH + le même profil ; le TUI dans Windows Terminal ; les outils Linux (`bash`, `rg`) ; le workspace dans WSL (`/mnt/c/...` ou un clone). C'est la voie la plus proche de ce que tu as sur Hauru.

**Copilot/Continue Windows** : mêmes clés que sur Hauru, mais dans `%APPDATA%\Code\User\se
… [2075 caractères tronqués]

### Tour 18 — go

*34 appels d'outils.* Actions notables :

- bash — Inspect local profile and tool plugin ids
- bash — Find bash/pwsh entries in dsh-base bundle
- bash — Read base tool entries and composed tool config
- bash — Check TUI package for shell tool overrides
- read
- bash — Add HOST and API key to serve.sh
- bash — Restart server on LAN with key and test
- bash — Wait for server and test auth on LAN
- bash — Test whether API key protects inference
- bash — Test LAN chat auth and DSH local with key
- bash — Create Windows profile from local overlay
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/windows/install.ps1`
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/windows/dsh-local.ps1`
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/windows/settings.snippet.json`
- … et 20 autres

**Synthèse produite :**

⏵ Bilan : le client Windows est prêt, le serveur est sur la LAN avec clé

**C'est fait et commité (`c7fec807`).** Le TUI DSH peut tourner sur Windows, les modèles restent sur Hauru.

\## Côté Hauru — le serveur est maintenant sur la LAN

`serve.sh` accepte `HOST` et `HAURU_LOCAL_KEY` ; le serveur tourne en `0.0.0.0:8000` avec la clé :

| route | sans clé | avec `Bearer hauru-local` |
|---|---|---|
| `/health` | 200 | 200 |
| `/v1/models` | **200** (public) | 200 |
| `/v1/chat/completions` | **401** | **200** |
| `/props`, `/slots` | 401 | 200 |

Testé depuis `192.168.1.101` (chat 200 avec la clé, 401 sans), avec DSH headless local (exit 0) et le garde-fou actif (le serveur désigné est laissé). Le serveur tourne toujours (`pid 1437292`, 4 slots, 32 k).

\## Côté Windows — le kit est dans `tools/windows/`

- **`README.md`** — le mode d'emploi complet (natif, WSL2, Copilot/Continue, sécurité, fork, dépannage).
- **`profile/`** — le profil `local-win` : agent `hauru-local/qwen3-30b-a3b` (32 k), sous-agent `deepseek-flash` optionnel, LAN + clé.
- **`install.ps1`** — Node ≥ 22.19, CLI DSH, profil, pnpm, test du serveur, clés Copilot (`-ConfigureVsCode`).
- **`dsh-local.ps1`** — vérifie `/health`, puis lance `dsh local-win` sur le workspace.
- **`settings.snippet.json`** — les clés Copilot pour `%APPDATA%\Code\User\settings.json`.

Le TUI est `@deepseek-harness-tui/dsh-tui` **0.14.0, MIT** (`ccch1mneyyy/dsh-TUI`), Node/Ink, sans restriction d'OS ; le DSH de base **active `pwsh` sur Windows** et désactive `bash`. Le natif fonctionne ; WSL2 est le filet.

\## Côté Hauru — les clients sont alignés sur la clé

`~/.config/Code/User/settings.json` : `apiKey: hauru-local` (en plus du `serverUrl` 127.0.0.1) ; `~/.continue/config.yaml` : l'entrée locale est devenue **Qwen3 30B + `apiKey`**. Dans VS Code : **« Configure Server »** (clé), **« Test Server Connection »**, **« Refresh Models »**.

\## Ce qui te reste à faire

1. **Firewall** (une fois, avec ton mot de passe) :
   ```bash
   sudo ufw allow from 192.168.1.0/24 to any port 8000 proto tcp
   ```
2. **Windows** :
   ```powershell
   cd tools\windows
   .\install.ps1 -ServerUrl http://192.168.1.101:8000 -ApiKey hauru-local
   .\dsh-local.ps1 -Workspace C:\Users\denst02\gits\Qtrinet
   ```
3. **Copilot Windows** : coller `settings.snippet.json` dans `%APPDATA%\Code\User\settings.json`, puis les trois commandes de la passerelle.
4. **Le fork** (optionnel) : `ccch1mneyyy/dsh-TUI` est MIT ; on peut y mettre un preset Window
… [541 caractères tronqués]

### Tour 19 — comment-ce fait-il que je sois tarifé DeepSeek Pro? je croyais qu'à partir de 4.1 le pro n'existait plus?

*8 appels d'outils.* Actions notables :

- bash — Inspect Copilot/DeepSeek settings and extension models
- bash — Check trace models and DeepSeek API model list
- bash — Inspect extension model mapping and professor model
- web_search
- bash — Inspect professor journal model field
- web_fetch

**Synthèse produite :**

⏵ Réponse : la V4.1-Pro n'existe pas, mais la V4-Pro-0813 est toujours facturée — et c'est Copilot qui l'appelle

**Tu as raison sur un point, mais l'API ne l'a pas suivi.** La **V4.1-Pro** n'existe pas ; en revanche la **V4-Pro-0813** est toujours dans la grille tarifaire, et c'est elle qui te facture.

\## Ce que dit l'API de ton compte

`GET /models` avec ta clé renvoie **deux** modèles :

- `deepseek-flash` — **DeepSeek-V4.1-Flash-1017** ;
- **`deepseek-v4-pro`** — **DeepSeek-V4-Pro-0813**.

L'annonce du 10/09 disait bien « *We're phasing out V4-Pro* » et routait les requêtes `deepseek-v4-pro` vers le Flash **jusqu'au lancement de V4.1-Pro** ([news officielle](https://api-docs.deepseek.com/news/news260910.md)). Mais le changelog a **annulé** cette suppression, et la [grille actuelle](https://api-docs.deepseek.com/quick_start/pricing/) liste toujours le Pro séparément, à ses propres tarifs ([synthèse](https://deepseek-usa.ai/models/deepseek-v4-1-flash/)). V4.1-Pro n'est pas sorti ; V4-Pro-0813, si.

| $/M tokens | Flash (V4.1) | Pro (V4-Pro-0813) |
|---|---:|---:|
| entrée, cache hit (off-peak/peak) | 0,003 / 0,006 | **0,022 / 0,044** |
| entrée, cache miss | 0,15 / 0,30 | **0,66 / 1,32** |
| sortie | 0,60 / 1,20 | **1,98 / 3,96** |

Le Pro coûte **4,4×** le Flash en entrée et **3,3×** en sortie — et il ne voit pas les images.

\## D'où vient ta facture « Pro »

Ce n'est ni DSH ni le professeur : les deux sont sur `deepseek-flash`. C'est **Copilot** :

```jsonc
"chat.utilityModel": "deepseek/deepseek-v4-pro-thinking",   // ← le Pro
"chat.utilitySmallModel": "deepseek/deepseek-v4-flash-thinking",
```

L'extension `denizhandaklr.copilot-vscode-deepseek` expose `deepseek-v4-flash` et **`deepseek-v4-pro`** ; le modèle d'**utilité** de Copilot (titres de chat, résumés) est réglé sur le **Pro**. Chaque conversation déclenche donc des appels au Pro, facturés au tarif Pro. Le « Flash » du petit modèle passe par le nom legacy `deepseek-v4-flash`, que l'API accepte et facture au prix Flash — lui ne pose pas de problème.

Le **trou du compteur** : `tools/cout_api.py` ne voit que les traces DSH et les journaux `enseignant*.jsonl`. Les appels **directs** de l'extension Copilot à l'API DeepSeek ne sont dans aucune des deux sources : c'est une **quatrième** usage (après le local, DSH et le professeur), et il est invisible dans `plans-tarif`/`rapport-cout-deux-usages`.

\## Le correctif

1. **`chat.utilityModel`** → le **local** (`qwen3-30b-a3b`, gratuit) ou le **Flash** 
… [1313 caractères tronqués]

### Tour 20 — on doit toujours utiliser 4.1 enlève toute les configurations qui mènent à l'ancienne version. Elle est beaucoup plus ch … [74 caractères tronqués]

*18 appels d'outils.* Actions notables :

- bash — Inventory old DeepSeek model configs
- bash — Find active old-model configs outside archive
- bash — Remove old model configs from active clients
- bash — Check remaining active old-model mentions
- bash — Fix docs/tests, remove Continue legacy, run tests
- bash — Update AGENTS, pricing doc and tests
- bash — Trim AGENTS and verify budget/tests
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-deepseek-v41.md`
- bash — Update state, journal, plan and index
- bash — Read current state bullet and counters
- bash — Read A5 bullets and remaining section
- bash — Apply V4.1 state, journal, plan and check budgets
- bash — Reconcile counters and regenerate index
- bash — Check Windows report Copilot section and git status
- … et 4 autres

**Synthèse produite :**

⏵ C'est fait : tout est à `deepseek-flash` (V4.1), le Pro est sorti des configs

**Commit `e808a346`** (31 fichiers). Toutes les **configs actives** qui menaient au Pro ou aux noms legacy sont retirées ; il ne reste que `deepseek-flash` (V4.1-Flash-1017).

\## Ce qui a été retiré

| config | avant | après |
|---|---|---|
| VS Code `chat.utilityModel` | `deepseek/deepseek-v4-pro-thinking` | **supprimé** (`byokUtilityModelDefault: mainAgent`) |
| VS Code `chat.utilitySmallModel` | `deepseek/deepseek-v4-flash-thinking` | **supprimé** |
| extension `denizhandaklr…deepseek` 0.5.1 | exposait `deepseek-v4-flash`/`deepseek-v4-pro` | **désinstallée** |
| Continue `config.yaml` | `model: deepseek-chat` | **`deepseek-flash`** |
| Continue `config.json` (legacy 1.x) | Ollama `deepseek-r1:14b` | **déplacé en `.bak-legacy-20261123`** |
| professeur `tools/llm/deepseek.py` | `MODELE_DEFAUT = "deepseek-chat"` | **`deepseek-flash`** |
| tests du professeur | `deepseek-chat` | **`deepseek-flash`** — **20 tests verts** |
| profils DSH `web`/`headless`/`dsh-tui`/`local` + `tools/windows` | « remplace V4 Pro/Flash » | **« V4.1-Flash-1017 ; le V4 Pro n'est pas utilisé »** |
| `docs/produit` (exemples tagger) | `modèle=deepseek-chat` | **`modèle=deepseek-flash`** |

Le `grep` des configs actives ne trouve plus `deepseek-chat`/`v4-pro`/`v4-flash` (hors archives et le `.bak` de sauvegarde). L'**API** liste encore `deepseek-v4-pro` — c'est le service qui le sert, mais **plus aucune config ne l'appelle**. Le Pro reste facturé 4,4×/3,3× le Flash ; c'est exactement le piège que tu décris.

\## Ce qui reste à faire côté Windows

Les réglages `%APPDATA%\Code\User\settings.json` ne sont pas accessibles depuis Hauru : il faut y appliquer le même retrait (`chat.utilityModel`/`Small` supprimés, extension `denizhandaklr` désinstallée) et ajouter le **DeepSeek 4.1 en BYOK natif** : `Chat: Manage Language Models` → custom endpoint `https://api.deepseek.com`, modèle **`deepseek-flash`**, clé. Sinon, le **local** `qwen3-30b-a3b` reste le modèle d'utilité gratuit.

\## Note sur l'autre session

Elle est très active : elle a ajouté **2 JSON/fiches** (compteurs 1 166 → **1 168**), modifié `reports/listes-natif-12m.*`, et poussé l'état à **T0 4 004** ; les deux budgets rouges **docs/README.md 1 022** et **roadmap 9 339** sont ses ajouts. Son heartbeat `1fb7c4cb` est à **222 min** — c'est son plan à rafraîchir, je ne l'ai pas écrasé. La revue signale ces compteurs (1 anomalie) et le `sessions --strict` 
… [493 caractères tronqués]

### Tour 21 — arrête le service locale llama

*2 appels d'outils.* Actions notables :

- bash — Stop local llama server and verify GPU freed
- bash — Identify remaining GPU process

**Synthèse produite :**

⏵ Le serveur llama est arrêté ; le GPU0 est occupé par un run Drave de l'autre session

**Le serveur llama local est arrêté.**

- `serve.sh stop` → **« serveur local arrêté (port 8000) »** ;
- plus aucun processus `llama-server` ;
- **port 8000 libre**, `/health` ne répond plus ;
- le log se termine par `cleaning up before exit...`.

\## Le GPU

| GPU | mémoire | utilisation | processus |
|---|---:|---:|---|
| 0 | **5 168 MiB** | **99 %** | `tools/bench_listes.py` (PID 2091773, **run Drave de l'autre session**, 26 min) |
| 1 | **4 MiB** | 0 % | libre |

Le GPU0 n'est **pas** occupé par llama : c'est le banc `listes` de la session concurrente (Drave, prioritaire ; le garde-fou le laisse). Je ne l'ai pas touché — dis-moi si tu veux aussi l'arrêter.

Le garde-fou `hauru-gpu-guard.timer` est **actif** ; plus aucun serveur d'inférence local.

\## Ce qui en dépend

Tombent avec le serveur : le **gateway Copilot local** (`qwen3-30b-a3b`), **Continue local**, `dsh local` et le profil Windows `local-win`. Le **DeepSeek 4.1** (`deepseek-flash`, API) reste disponible.

Pour le relancer :

```bash
\# local seulement
tools/agent-local/serve.sh qwen3

\# LAN (Copilot Windows)
HOST=0.0.0.0 HAURU_LOCAL_KEY=hauru-local tools/agent-local/serve.sh qwen3
```

`serve.sh stop` reste le geste de **préemption** avant un run lourd ; le garde-fou ne laisse que le serveur désigné.

### Tour 22 — bien. Maintenant démarre un sous-agent pour étudier comment s'inspirer de https://thinkingmachines.ai/news/inkling-2-min … [13 caractères tronqués]

*3 appels d'outils.* Actions notables :

- web_fetch
- bash — Fetch and extract Inkling article text
- sous-agent — Étude Inkling 2 Mini → Drave

**Synthèse produite :**

⏵ Sous-agent lancé : `b241c85d-2496-429c-b70e-fb63308fca7c` (en arrière-plan)

Le sous-agent étudie l'article et rendra **`reports/rapport-inkling-2-mini.md`** (≤ 250 lignes) + un diff + les 3 expériences proposées avec leur contrôle négatif. Il ne touche ni à `en-cours`, ni à `roadmap`, ni à `AGENTS` ; je relirai et committerai ensuite.

\## Ce que dit l'article (pour cadrer la lecture)

**Inkling 2 Mini** (Thinking Machines Lab, 20/11/2026) : un modèle **open-weights assez petit pour un laptop**, mais surtout un **transformer bouclé** — il exécute ses **couches médianes trois fois par jeton**. Résultat : plus de raisonnement par jeton, moins de jetons, et un modèle **MoE 26,4 B total / 3,4 B actifs** (5,4 B d'activations de poids par jeton, comptabilité des boucles). Il mène les open-weights < 100 B sur **DeepSWE v1.1 (48,2 %)** et **Vals Index v2.2 (46,5 %)**. Il est entraîné/déployé en **NVFP4**, avec **pruning and healing**.

Le point le plus intéressant pour Drave est la **monitorabilité** : l'horizon sans chaîne de pensée passe de **16 s à 37 s** avec 3 boucles, le raisonnement sériel s'améliore jusqu'à **10 boucles** (2× l'entraînement), le CoT **raccourcit mais reste lisible**, et la sabotage agentique ne monte pas. Autrement dit : **le raisonnement se fait dans les boucles, pas dans les tokens** — donc là où on peut l'observer, le rejouer, le borner.

\## Ce que le sous-agent va tester comme pistes

- **A/N — boucle et compute adaptatif** : réutiliser les blocs médians dans le moteur natif, avec le **nombre de boucles comme budget** (qualité vs jetons vs latence vs VRAM) ; contrôle : le même modèle sans boucle.
- **A5/A6 — quantification et élagage** : le NVFP4 (la RTX 5000 Turing n'a pas le NVFP4 natif — le MXFP4/Q4 et les listes/Huffman sont nos pistes), le pruning + healing, les hubs.
- **B/R — monitorabilité et rejeu** : les états des boucles comme **faits/événements** observables (le bus, le RSN, le rejeu), l'interprétabilité mécaniste ; contrôle : la CoT et l'horizon sans CoT.
- **N/B13 — le petit modèle agentique** : le 26,4 B/3,4 B face au 30B-A3B local ; le DeepSWE comme banc agentique du harnais DSH.
- **Professeur** : le Tinker (fine-tuning API) comme inspiration pour la distillation/LoRA du local.

\## Le temps et le coût

Il est **19 h 08** : on est encore en **remisée** jusqu'à **19 h 30**. Le sous-agent tourne sur l'**API** (`deepseek-flash`) puisque le serveur llama local est **arrêté** ; c'est une tâche « penser/écrire », mais si el
… [429 caractères tronqués]

### Tour 23 — Agent b241c85d-2496-429c-b70e-fb63308fca7c sent a message:  Résultat — note de veille Inkling 2 Mini → Drave.  FICHIER C … [3366 caractères tronqués]

*13 appels d'outils.* Actions notables :

- read
- bash — Verify Inkling note claims and status
- bash — Verify note claims against tools and reports
- bash — Rerun 1s weight-read accounting
- bash — Verify flags and remaining numbers
- bash — Fix note flags and source number
- bash — Restore 354.88, regenerate index, read state
- bash — Update state, journal, plan and validate
- bash — Trim state and run gates
- bash — Refresh heartbeat and commit Inkling note
- job_output
- bash — Post-commit review and gates
- bash — Measure subagent API cost

**Synthèse produite :**

⏵ La note est commitée ; le coût du sous-agent reste à mesurer sur sa trace.

**La note de veille est commitée : `53fb1a29`** (15 fichiers). Le sous-agent a livré `reports/rapport-inkling-2-mini.md` (249 lignes), et je l'ai vérifiée avant intégration.

\## Ce que la note a trouvé

- **Le cœur mécanique** : Inkling boucle le **milieu** (prélude et bloc final à une passe), partage les poids du milieu, et met une **porte nulle à l'init** — chaque passe repart identique, donc \(t=1\) vaut le non-bouclé, puis le gain monte. C'est précisément le degré de liberté qui manque à `--recurrence-max` (la falaise **82,9 → 88,0/88,4** de `rapport-modele-drave` §16–18).
- **La comptabilité** : 5,4 = 2 × 2,7 et 3,4 = 2,7 + 0,7, mais 5,4 est le **total lu par jeton**, pas les actifs — convention à nommer. Sur le 30B local : **1,097 Go d'experts/jeton** (2,095 Go au total), 3,731 Go si le milieu boucle ×3 (+78,1 %), 20,1 % des poids/jeton (Inkling : 20,5 %).
- **NVFP4** = « entraîner dans le format » : +18,6 % en post-hoc contre +0,15 % en imposé (`liste-h`), mais pas de FP4 sur Turing SM 7.5.
- **Élagage** 384 → 128 : à 8 actifs constants, il réduit l'**empreinte**, pas les lectures ; l'ingrédient manquant est le **professeur** (1 T jetons).
- **Les 3 expériences** : (1) comptabilité + trace des passes (1 s), (2) boucle du milieu + porte 0 (~8 min GPU, contrôles dernier bloc/porte=1/bras existants), (3) transitif natif 1 vs 3 passes (~6 min, contrôle mémorisé).

\## Ce que j'ai corrigé dans la note

- `--elagage-experts 3` n'existe pas : le trainer a **`--elagage`** (fraction) → **`--elagage 0.625`** (8→3).
- Vérifié au passage : `--partage`, `--enseignant`, `--alpha-distill`, `--recurrence-max` (l. 749) ; 82,9 / 88,4 dans les fiches ; **354,88 M** dans `rapport-harnais` ; 1,097 Go d'experts confirmés par `analyse_octets_par_jeton.py`.
- La note avait raison sur la date (2026-11-24) et le « ce matin ».

\## L'état et les portes

- Revue : **850 fiches / 1 182 JSON**, tout passe.
- Les **2 budgets rouges** restent `docs/README.md` (1 022 / 1 000) et `roadmap.md` (9 339 / 9 000) — les ajouts de l'autre session ; je ne les ai pas touchés.
- Le heartbeat `1fb7c4cb` est rafraîchi ; l'état est à `53fb1a29`.
- Le sous-agent a tourné sur l'**API pendant la nuit** (plein tarif) : `cout_api --source live` n'a pas vu sa trace (0 message) — il faut pointer explicitement `--source ~/.dsh/sessions/…` ou lire l'usage du platform pour chiffrer le coût réel. C'est le point à corriger : un sous
… [322 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/audit_sessions.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md` | 3 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/aeafe951-9c3d-4bb5-8af7-0246a4f3d51d/plan.md` | 0 | 4 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/536cd5d6-94ac-4057-8fe9-11709a4587c7/plan.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/1e7ef596-93e6-45f1-b7f2-2940044b6e3a/plan.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/e181ce02-cd50-488a-a6be-e84b79d40dcc/plan.md` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/29ad180d-38a5-4481-a9a7-ec6ab31c895f/plan.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-cloture-sessions.md` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md` | 0 | 6 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/2026-11-22/README.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/cout_api.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-cout-deux-usages.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/agent-local/PLAN.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/agent-local/serve.sh` | 2 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/agent-local/cordis.local.yml` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/agent-local/banc.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/agent-local/check.sh` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-agent-local-qwen3.md` | 1 | 0 |
| `/home/stephane/.local/bin/hauru-gpu-guard` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/windows/install.ps1` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/windows/dsh-local.ps1` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/windows/settings.snippet.json` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/windows/README.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-agent-local-windows.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-deepseek-v41.md` | 1 | 0 |

### Sous-agents lancés

- tour 22 — Étude Inkling 2 Mini → Drave

### Commandes exécutées (échantillon)

- **T1** List workspace root and git state
- **T1** Look for session storage directories
- **T1** List session directories
- **T1** Read sessions manifest
- **T1** Inspect one archived session folder
- **T1** Read continuity doc mentions and archive tool header
- **T1** Read continuity/session protocol section
- **T1** Read current state document
- **T1** Read sessions.py tool
- **T1** Read two session plans
- **T1** Show session status
- **T1** Count plans and reports
- **T1** Check date, branch and working tree diff
- **T1** Read plans of paused hub/OCR sessions
- **T1** Inspect branches and divergence
- **T1** Check OCR report integration and commits
- **T1** Find sessions without report; read index
- **T1** Compare s/v7 with master
- **T1** Read closed session plan and handmade closure
- **T1** Read N2 plan closure style
- **T1** Inspect live DSH session traces for this workspace
- **T1** Verify OCR integration evidence
- **T1** Diff live sessions vs journal archives
- **T1** Inspect recent and legacy session dirs
- **T1** Read en-cours validator
- **T1** Read today's journal and sessions gate
- **T1** Run session checks
- **T1** Locate remaining items T132/T133/J4/auto
- **T1** Read session verifier rules
- **T1** Trace S session recent activity
- **T1** Check paragraph validation status
- **T1** Read S status report section
- **T1** Read tail of Pensée session report
- **T1** Find hub integration commits
- **T1** Inspect hub period commits and S last change
- **T1** Check Pensée session last turns
- **T1** Inspect uncommitted archive diffs
- **T1** Inspect en-cours format without long session
- **T1** Read results protocol
- **T1** Read continuity intro and filing rules
- … et 315 autres

## 4. Mesures et résultats marquants

- **T1** `7690c5f9 README — LE PALIER 1 DANS LA VITRINE : LE 34 M ÉCRIT 67 % DE MOTS RÉELS, LE 100 M 75 %, LE 100 M SUR 3,4 Go 85 % — LA DONNÉE EST LE LEVIER, PAS LA TAILLE (30× MOINS DE JETONS VUS)`
- **T1** `| `00221850` | 2026-10-27 11:34 | 2.6 Mo | 558 Ko | 6 | 469 | 529 | 7 | 0 |`
- **T1** `| `04ed1834` | 2026-10-08 09:18 | 0.3 Mo | 67 Ko | 1 | 27 | 42 | 0 | 0 |`
- **T1** `| `0733c5bb` | 2026-11-02 16:14 | 3.2 Mo | 567 Ko | 10 | 861 | 794 | 2 | 0 |`
- **T1** `| `082fe8ca` | 2026-11-06 11:17 | 1.0 Mo | 154 Ko | 1 | 118 | 144 | 1 | 0 |`
- **T1** `| `0b0a6a0d` | 2026-10-31 17:17 | 6.4 Mo | 1148 Ko | 20 | 1709 | 1565 | 5 | 4 |`
- **T1** `| `0b2c86eb` | 2026-10-27 10:29 | 0.9 Mo | 148 Ko | 1 | 123 | 128 | 0 | 0 |`
- **T1** `| `0b69f616` | 2026-10-30 21:46 | 0.8 Mo | 197 Ko | 1 | 180 | 200 | 0 | 0 |`
- **T1** `| `0c631fa9` | 2026-10-27 14:55 | 0.2 Mo | 33 Ko | 1 | 16 | 15 | 0 | 0 |`
- **T1** `| `0f3b6070` | 2026-10-31 18:02 | 0.0 Mo | 12 Ko | 1 | 4 | 0 | 0 | 0 |`
- **T1** `| `11b2d312` | 2026-10-01 02:50 | 0.5 Mo | 82 Ko | 1 | 42 | 60 | 0 | 0 |`
- **T1** `| `13446299` | 2026-10-01 00:54 | 0.5 Mo | 84 Ko | 1 | 50 | 68 | 0 | 0 |`
- **T1** `| `14114f3d` | 2026-11-06 09:31 | 1.2 Mo | 168 Ko | 1 | 124 | 140 | 0 | 0 |`
- **T1** `| `1555bdd3` | 2026-11-06 09:31 | 1.1 Mo | 197 Ko | 1 | 139 | 164 | 4 | 0 |`
- **T1** `| `15d4e6f4` | 2026-10-22 08:28 | 0.1 Mo | 28 Ko | 1 | 23 | 18 | 0 | 0 |`
- **T1** `| `15fd322f` | 2026-09-30 11:47 | 0.6 Mo | 66 Ko | 1 | 57 | 67 | 0 | 0 |`
- **T1** `| `163d631a` | 2026-10-31 17:39 | 0.0 Mo | 0 Ko | 0 | 0 | 0 | 0 | 0 |`
- **T1** `| `174fd5ef` | 2026-11-18 09:15 | 0.7 Mo | 108 Ko | 1 | 68 | 84 | 0 | 0 |`
- **T1** `| `1820cf6b` | 2026-10-02 19:29 | 0.3 Mo | 30 Ko | 1 | 23 | 21 | 0 | 0 |`
- **T1** `| `18b8879c` | 2026-10-02 15:03 | 0.4 Mo | 78 Ko | 1 | 33 | 55 | 3 | 0 |`
- **T1** `| `18c3f6d0` | 2026-10-01 05:20 | 0.3 Mo | 51 Ko | 1 | 26 | 38 | 0 | 0 |`
- **T1** `| `1966e052` | 2026-10-08 09:18 | 0.3 Mo | 57 Ko | 1 | 22 | 33 | 0 | 0 |`
- **T1** `| `1b0cf09a` | 2026-11-05 14:22 | 0.8 Mo | 102 Ko | 1 | 99 | 100 | 1 | 0 |`
- **T1** `| `1e7ef596` | 2026-11-04 07:25 | 9.6 Mo | 2304 Ko | 276 | 1525 | 1512 | 12 | 6 |`
- **T1** `| `1f9394fb` | 2026-10-29 14:10 | 0.0 Mo | 0 Ko | 0 | 0 | 0 | 0 | 0 |`
- **T1** `| `206a4022` | 2026-11-04 15:56 | 0.4 Mo | 73 Ko | 1 | 38 | 46 | 0 | 0 |`
- **T1** `| `22bcae27` | 2026-09-25 11:56 | 14.8 Mo | 1398 Ko | 54 | 1250 | 1227 | 19 | 4 |`
- **T1** `| `22e518ee` | 2026-10-31 11:13 | 0.6 Mo | 175 Ko | 1 | 129 | 171 | 5 | 0 |`
- **T1** `| `235066f5` | 2026-10-27 11:38 | 0.3 Mo | 60 Ko | 1 | 31 | 39 | 0 | 0 |`
- **T1** `| `24001907` | 2026-11-05 19:25 | 0.9 Mo | 163 Ko | 1 | 106 | 141 | 0 | 0 |`
- **T1** `| `24529ced` | 2026-11-05 19:25 | 1.0 Mo | 131 Ko | 1 | 99 | 97 | 0 | 0 |`
- **T1** `| `24e34ad3` | 2026-11-14 09:53 | 0.9 Mo | 170 Ko | 1 | 142 | 165 | 1 | 0 |`
- **T1** `| `27c99b10` | 2026-09-25 19:40 | 1.0 Mo | 61 Ko | 1 | 57 | 54 | 1 | 0 |`
- **T1** `| `29ad180d` | 2026-11-02 16:14 | 4.0 Mo | 540 Ko | 18 | 449 | 430 | 4 | 2 |`
- **T1** `| `2c2a6595` | 2026-10-02 15:03 | 0.4 Mo | 66 Ko | 1 | 29 | 44 | 0 | 0 |`
- **T1** `| `2cc1ad4a` | 2026-11-05 19:25 | 0.7 Mo | 135 Ko | 1 | 79 | 96 | 2 | 0 |`
- **T1** `| `2f51f17f` | 2026-10-22 08:14 | 0.1 Mo | 26 Ko | 1 | 18 | 17 | 0 | 0 |`
- **T1** `| `2fd56aa5` | 2026-10-27 18:48 | 0.3 Mo | 57 Ko | 1 | 30 | 37 | 0 | 0 |`
- **T1** `| `3144cf23` | 2026-11-05 14:47 | 0.9 Mo | 111 Ko | 1 | 82 | 83 | 0 | 0 |`
- **T1** `| `31f26a6e` | 2026-10-02 19:26 | 0.9 Mo | 171 Ko | 1 | 85 | 111 | 0 | 0 |`
- **T1** `| `338f8b55` | 2026-11-06 18:33 | 1.0 Mo | 136 Ko | 1 | 98 | 101 | 0 | 0 |`
- **T1** `| `34e1d4be` | 2026-10-02 09:52 | 0.6 Mo | 105 Ko | 1 | 38 | 53 | 0 | 0 |`
- **T1** `| `3ccd8d09` | 2026-11-06 18:33 | 0.8 Mo | 131 Ko | 1 | 113 | 117 | 0 | 0 |`
- **T1** `| `3d5618a0` | 2026-10-02 15:02 | 1.1 Mo | 387 Ko | 1 | 73 | 85 | 1 | 0 |`
- **T1** `| `3de141c0` | 2026-10-29 11:32 | 0.6 Mo | 79 Ko | 1 | 57 | 75 | 0 | 0 |`
- **T1** `| `3f8f2bb8` | 2026-11-05 14:22 | 1.0 Mo | 142 Ko | 1 | 98 | 108 | 0 | 0 |`
- **T1** `| `3fb87dc7` | 2026-11-05 23:24 | 1.0 Mo | 131 Ko | 1 | 92 | 99 | 1 | 0 |`
- **T1** `| `42059fde` | 2026-09-30 12:20 | 1.0 Mo | 158 Ko | 1 | 112 | 157 | 1 | 0 |`
- **T1** `| `482522d1` | 2026-10-08 09:18 | 0.5 Mo | 138 Ko | 1 | 54 | 58 | 0 | 0 |`
- **T1** `| `48ec07ab` | 2026-10-08 09:18 | 0.5 Mo | 121 Ko | 1 | 50 | 62 | 0 | 0 |`
- **T1** `| `49721012` | 2026-10-27 12:11 | 0.6 Mo | 84 Ko | 1 | 57 | 67 | 0 | 0 |`
- **T1** `| `4a342d0f` | 2026-10-29 11:32 | 0.3 Mo | 65 Ko | 1 | 33 | 38 | 0 | 0 |`
- **T1** `| `4b146dfd` | 2026-10-02 09:52 | 0.4 Mo | 47 Ko | 1 | 18 | 23 | 0 | 0 |`
- **T1** `| `4d7a793b` | 2026-09-30 22:59 | 0.7 Mo | 93 Ko | 1 | 43 | 63 | 0 | 0 |`
- **T1** `| `4e786d3f` | 2026-10-02 10:08 | 0.8 Mo | 178 Ko | 1 | 80 | 129 | 0 | 0 |`
- **T1** `| `4e86f5e2` | 2026-10-27 14:55 | 0.3 Mo | 60 Ko | 1 | 25 | 37 | 0 | 0 |`
- **T1** `| `4f3e8570` | 2026-10-12 15:30 | 4.5 Mo | 845 Ko | 13 | 865 | 822 | 9 | 2 |`
- **T1** `| `5185ccb1` | 2026-09-30 17:03 | 1.2 Mo | 158 Ko | 1 | 102 | 123 | 0 | 0 |`
- **T1** `| `536cd5d6` | 2026-11-02 15:33 | 4.8 Mo | 809 Ko | 79 | 571 | 501 | 1 | 4 |`
- **T1** `| `538288b3` | 2026-11-06 21:13 | 0.6 Mo | 151 Ko | 1 | 73 | 126 | 0 | 0 |`
- **T1** `| `53bc3288` | 2026-11-05 13:16 | 0.8 Mo | 116 Ko | 1 | 99 | 105 | 0 | 0 |`
- **T1** `| `54621513` | 2026-10-27 09:41 | 0.9 Mo | 114 Ko | 1 | 74 | 78 | 0 | 0 |`
- **T1** `| `564fbe3a` | 2026-09-30 18:07 | 0.7 Mo | 60 Ko | 1 | 25 | 35 | 0 | 0 |`
- **T1** `| `56879594` | 2026-10-02 15:03 | 0.5 Mo | 137 Ko | 1 | 17 | 29 | 0 | 0 |`
- **T1** `| `56f3ba0f` | 2026-10-27 10:30 | 0.9 Mo | 138 Ko | 1 | 116 | 144 | 3 | 0 |`
- **T1** `| `599e9c0e` | 2026-11-06 21:13 | 0.6 Mo | 124 Ko | 1 | 65 | 107 | 0 | 0 |`
- **T1** `| `5c1bbea7` | 2026-10-02 09:52 | 0.6 Mo | 88 Ko | 1 | 43 | 52 | 0 | 0 |`
- **T1** `| `5ce3f080` | 2026-09-30 15:32 | 0.9 Mo | 101 Ko | 1 | 70 | 77 | 0 | 0 |`
- **T1** `| `63d4c619` | 2026-11-05 13:11 | 0.5 Mo | 89 Ko | 1 | 53 | 70 | 0 | 0 |`
- **T1** `| `65495a29` | 2026-11-05 13:16 | 0.8 Mo | 125 Ko | 1 | 80 | 93 | 0 | 0 |`
- **T1** `| `6551e4dc` | 2026-10-01 11:57 | 0.6 Mo | 87 Ko | 1 | 50 | 63 | 0 | 0 |`
- **T1** `| `657779e6` | 2026-10-27 18:48 | 0.6 Mo | 76 Ko | 1 | 55 | 61 | 0 | 0 |`
- **T1** `| `67637ea9` | 2026-10-08 09:19 | 0.2 Mo | 45 Ko | 1 | 19 | 28 | 0 | 0 |`
- **T1** `| `6d0c1d28` | 2026-09-30 20:04 | 0.6 Mo | 58 Ko | 1 | 31 | 36 | 0 | 0 |`
- **T1** `| `6e7ba93b` | 2026-11-18 11:47 | 0.7 Mo | 100 Ko | 1 | 71 | 87 | 1 | 0 |`
- **T1** `| `6f54102b` | 2026-10-27 09:41 | 0.7 Mo | 81 Ko | 1 | 67 | 69 | 1 | 0 |`
- **T1** `| `6f65acfe` | 2026-10-27 15:11 | 0.2 Mo | 34 Ko | 1 | 15 | 16 | 0 | 0 |`
- **T1** `| `71d57f53` | 2026-10-29 07:42 | 7.5 Mo | 1522 Ko | 55 | 1174 | 1128 | 12 | 6 |`
- **T1** `| `7263ca42` | 2026-11-05 14:22 | 0.6 Mo | 79 Ko | 1 | 55 | 58 | 0 | 0 |`
- **T1** `| `7557cea8` | 2026-10-28 15:21 | 0.0 Mo | 0 Ko | 0 | 0 | 0 | 0 | 0 |`
- **T1** `| `7635f5f5` | 2026-11-06 21:13 | 0.9 Mo | 184 Ko | 1 | 108 | 159 | 0 | 0 |`
- **T1** `| `77d26bc7` | 2026-11-07 00:49 | 0.6 Mo | 120 Ko | 1 | 66 | 94 | 0 | 0 |`
- **T1** `| `7a63b441` | 2026-10-27 12:03 | 0.6 Mo | 106 Ko | 1 | 71 | 81 | 0 | 0 |`
- **T1** `| `7c876089` | 2026-09-30 13:10 | 0.6 Mo | 93 Ko | 1 | 45 | 62 | 0 | 0 |`
- **T1** `| `7d0d2578` | 2026-09-30 11:47 | 0.6 Mo | 68 Ko | 1 | 41 | 53 | 0 | 0 |`
- **T1** `| `7f247e9c` | 2026-11-07 02:09 | 0.1 Mo | 24 Ko | 1 | 8 | 8 | 0 | 0 |`
- **T1** `| `7f3f463f` | 2026-10-02 19:29 | 0.2 Mo | 45 Ko | 1 | 21 | 28 | 0 | 0 |`
- **T1** `| `8156fdcb` | 2026-10-29 08:40 | 4.5 Mo | 827 Ko | 23 | 750 | 805 | 15 | 2 |`
- **T1** `| `8288d350` | 2026-10-01 05:52 | 0.4 Mo | 75 Ko | 1 | 33 | 51 | 1 | 0 |`
- **T1** `| `850eebf1` | 2026-10-08 09:18 | 0.4 Mo | 95 Ko | 1 | 35 | 60 | 0 | 0 |`
- **T1** `| `8549abcb` | 2026-10-02 15:03 | 0.6 Mo | 124 Ko | 1 | 20 | 28 | 0 | 0 |`
- **T1** `| `861d98b1` | 2026-10-19 14:15 | 0.9 Mo | 135 Ko | 1 | 102 | 102 | 1 | 0 |`
- **T1** `| `8734fc13` | 2026-10-02 18:10 | 1.1 Mo | 158 Ko | 1 | 96 | 108 | 0 | 0 |`
- **T1** `| `8a0aa6e5` | 2026-10-01 11:15 | 0.5 Mo | 91 Ko | 1 | 47 | 66 | 0 | 0 |`
- **T1** `| `8b315bb2` | 2026-10-02 09:51 | 0.4 Mo | 61 Ko | 1 | 23 | 30 | 0 | 0 |`
- **T1** `| `8b6d46ab` | 2026-10-02 08:44 | 0.9 Mo | 163 Ko | 1 | 100 | 155 | 3 | 0 |`
- **T1** `| `8c024745` | 2026-11-18 08:58 | 0.6 Mo | 100 Ko | 1 | 74 | 90 | 1 | 0 |`
- **T1** `| `8e04c99a` | 2026-09-30 18:07 | 0.7 Mo | 118 Ko | 1 | 59 | 85 | 0 | 0 |`
- **T1** `| `8eda56f8` | 2026-10-27 15:11 | 0.2 Mo | 43 Ko | 1 | 19 | 27 | 1 | 0 |`
- **T1** `| `9f4f7b6d` | 2026-11-18 10:17 | 0.4 Mo | 68 Ko | 1 | 49 | 61 | 1 | 0 |`
- **T1** `| `9fffd87b` | 2026-10-27 18:48 | 0.2 Mo | 35 Ko | 1 | 19 | 22 | 0 | 0 |`
- **T1** `| `a0d33fb7` | 2026-11-06 09:31 | 0.8 Mo | 179 Ko | 1 | 119 | 140 | 0 | 0 |`
- **T1** `| `a117a3c1` | 2026-10-27 10:30 | 0.7 Mo | 106 Ko | 1 | 76 | 83 | 0 | 0 |`
- **T1** `| `a4277668` | 2026-10-08 09:18 | 0.2 Mo | 68 Ko | 1 | 24 | 54 | 0 | 0 |`
- **T1** `| `a4eaa4c8` | 2026-10-08 09:18 | 0.3 Mo | 60 Ko | 1 | 28 | 38 | 0 | 0 |`
- **T1** `| `a8035275` | 2026-11-05 13:11 | 0.5 Mo | 78 Ko | 1 | 50 | 60 | 0 | 0 |`
- **T1** `| `a9e308b7` | 2026-10-08 09:19 | 0.3 Mo | 44 Ko | 1 | 20 | 20 | 0 | 0 |`
- **T1** `| `aa5f9fc5` | 2026-09-30 15:07 | 0.8 Mo | 129 Ko | 1 | 78 | 100 | 0 | 0 |`
- **T1** `| `abb58991` | 2026-11-02 16:15 | 8.2 Mo | 1459 Ko | 173 | 1254 | 1021 | 12 | 8 |`
- **T1** `| `aeafe951` | 2026-11-04 09:25 | 1.4 Mo | 273 Ko | 7 | 227 | 256 | 1 | 0 |`
- **T1** `| `b13a6032` | 2026-10-02 15:03 | 0.3 Mo | 88 Ko | 1 | 17 | 43 | 0 | 0 |`
- **T1** `| `b3d82ad5` | 2026-11-05 14:47 | 0.8 Mo | 113 Ko | 1 | 68 | 95 | 0 | 0 |`
- **T1** `| `b6a672ec` | 2026-11-01 13:28 | 0.3 Mo | 67 Ko | 2 | 59 | 59 | 1 | 0 |`
- **T1** `| `b7d4678e` | 2026-11-02 16:16 | 4.5 Mo | 903 Ko | 83 | 948 | 826 | 7 | 2 |`
- **T1** `- **Fait** : B13 **183/183** ; **POS 86,25 %**, **238/239**.`
- **T1** `- **N2 — 100 M mesuré · corpus épinglé** : banc apparié — greedy **0,882** vs **0,884** (34 M), répétition **6** vs **9** ; [fiche](../../reports/rapport-banc-generation-100m.md) ; **corpus épinglé** `
- **T1** `- **N4 — grammaticalité et données** (18/11) : GV **6,90 → 1,45** (34 → 73 M) ; **135,5 Go**, **7,5 Go** exploitable ; dédup **par ligne** **8,042 %** — corpus v2 **6,90 Go** épinglé (`9861fb39…`) ; [`
- **T1** `- **A2.6 — la règle des experts** (18-19/11) : bande **7,0 Go/s** (16 : aucun gain), chemins optimisés lents, PPL **37,2013** ; **branchée** en trace sous opt-in sur le vrai 30B (**1,10 Go/jeton · 156`
- **T1** `| **B — l'intelligence** | **B13** | **B13 : 183/183, F1 0,7902, 238/239** ; le produit installable (roue, quickstart) ; le tagger 95,75 % ; D1–E2 ; le natif (le banc, la numpy) | **le palier 1** (le `
- **T1** `pragmatique, r353. **D** : la diversité — débloquée par les **Pages** Wikisource (**11 livres, 8,76 Mo**) ; Gutenberg 503 ; étendre.`
- … (tronqué)

## 5. Erreurs rencontrées

3 sorties en erreur ou divergentes. Les premières :

- **T1** : backup/pre-scrub-20261101-133055   master   s/close * s/v7   remotes/origin/HEAD -> origin/master   remotes/origin/master   remotes/origin/s/close   remotes/origin/s/v7 --- ahead of main? 0 --- main v
- **T10** : -rw-r--r--. 1 stephane stephane 3,0K  1 oct 08:57 /home/stephane/FastNVMe/models/DeepSeek-V4.1-Flash/DeepSeek-V4.1-Flash-Q2.gguf -rw-r--r--. 1 stephane stephane 610M  7 oct 21:05 /home/stephane/FastNV
- **T11** : /home/stephane/.dsh/profiles/headless: total 20 drwxr-xr-x. 1 stephane stephane  210 12 oct 10:14 . drwxr-xr-x. 1 stephane stephane   60 12 oct 10:07 .. -rw-r--r--. 1 stephane stephane 1835 12 oct 10:

## 6. Commits

- SESSIONS — 5 MANDATS OUVERTS SUR 5 CLOS (4 EN PAUSE + S ACTIF) ; 241 DOSSIERS AUDITÉS, 3 ÉCARTS D'ÉTAT CORRIGÉS, ZÉRO ABANDONNÉ" -m "L'audit (tools/audit_sessio
- COÛT — L'AGENT DSH COÛTE 1 005× LE PROFESSEUR (149,03 \$ CONTRE 0,148 \$ SUR 54 JOURS) ; 60 % AU PLEIN TARIF, 56 % EN LECTURE DE CACHE — LA NUIT N'EST PAS « ZÉR
- DIRECTIVES — LA NUIT SE PRÉPARE EN REMISÉE ET S'EXÉCUTE EN LOCAL : LA RÈGLE 12, PLANS-TARIF ET CONTINUITÉ PORTENT LE CYCLE ; L'AGENT LANCE, VÉRIFIE, N'EXPLORE P
- PASSE DE NUIT — 91 PORTES, 88 VERTES, 3 ROUGES : INDICE (829 S) ET MELANGE (107 S) STRUCTURELLES, SESSIONS TRANSIENTE (HEARTBEAT PÉRIMÉ DE 651 MIN) REJOUÉE VERT
- AGENT LOCAL — QWEN3-30B-A3B PILOTE DSH : 5/5 OUTILS COMME LA FRONTIÈRE, 0,42 S CONTRE 1,34 S (3,2×), 52-60 T/S, 32 K SANS TRONCATURE ; LE SOUS-AGENT EST APPELÉ"
- RÈGLE 11 — L'AGENT LOCAL ENTRE DANS LA POLITIQUE : GPU0 EN PRIORITÉ BASSE, PRÉEMPTION (serve.sh stop), ALLOWLIST DU GARDE-FOU TESTÉE (PRINCIPAL LAISSÉ, SECOND T
- ÉTAT — HEARTBEAT À 13 H 20 ; LA POLITIQUE EST COMMITÉE (RÈGLE 11, GARDE-FOU ALLOWLISTÉ, PROFIL local), LA PRÉEMPTION EST serve.sh stop"
- AGENT LOCAL — LE CLIENT WINDOWS EST PRÊT : TUI MIT (NODE/INK, PWSH NATIF), PROFIL local-win, INSTALLATEUR/LAUNCHER POWERSHELL, SERVEUR LAN 0.0.0.0 + CLÉ (CHAT 4
- DEEPSEEK — TOUT PASSE À V4.1 (deepseek-flash) : LE PRO ET LES NOMS LEGACY SORTIS DES CONFIGS (VS CODE, EXTENSION, CONTINUE, PROFESSEUR, DSH), 20 TESTS VERTS ; L
- VEILLE — INKLING 2 MINI : LA BOUCLE DU MILIEU AVEC PORTE NULLE (LE DEGRÉ DE LIBERTÉ QUI MANQUE À --recurrence-max), LA COMPTABILITÉ DES PASSES, LE NVFP4/ÉLAGAGE

