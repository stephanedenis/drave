# Session a9775987 — Clôturer les sessions du workspace

> **Journaux :** [le jour](../../2026-11-22/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `a9775987-49a7-4c03-82b1-375e8f0c5e03` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-22 09:31 |
| Durée | 22.6 h |
| Tours | 6 |
| Messages | 199 |
| Appels d'outils | 244 |
| Fichiers touchés | 12 |
| Commandes | 189 |
| Sous-agents | 0 |
| Commits | 4 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — étudie toutes les sessions de ce workspace pouressayer d'en clore le plus

**Tour 2** — la consommation de nuit (à tarif élevé) doit être optimisée d'avantage. Il semble y avoir une confusion entre Utiliser DeepSeek dans dsh et comme professeur. Ces 2 usages doivent être considérés dans l'optimisations des couts des tâches

**Tour 3** — ajuste les directives générales des agents pour que sdh connaisse bien les règles d'économies et reporte intelligemment les travaux couteux aux périodes à rabais et concentrer les travaux lourds localement pour les longues périodes à tarif élevé, moyennant une préparation minutieuse faite pendant la période économique.

**Tour 4** — on est la nuit

**Tour 5** — go

**Tour 6** — maintenant il est 8h04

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
- … et 149 autres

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

1 sorties en erreur ou divergentes. Les premières :

- **T1** : backup/pre-scrub-20261101-133055   master   s/close * s/v7   remotes/origin/HEAD -> origin/master   remotes/origin/master   remotes/origin/s/close   remotes/origin/s/v7 --- ahead of main? 0 --- main v

## 6. Commits

- SESSIONS — 5 MANDATS OUVERTS SUR 5 CLOS (4 EN PAUSE + S ACTIF) ; 241 DOSSIERS AUDITÉS, 3 ÉCARTS D'ÉTAT CORRIGÉS, ZÉRO ABANDONNÉ" -m "L'audit (tools/audit_sessio
- COÛT — L'AGENT DSH COÛTE 1 005× LE PROFESSEUR (149,03 \$ CONTRE 0,148 \$ SUR 54 JOURS) ; 60 % AU PLEIN TARIF, 56 % EN LECTURE DE CACHE — LA NUIT N'EST PAS « ZÉR
- DIRECTIVES — LA NUIT SE PRÉPARE EN REMISÉE ET S'EXÉCUTE EN LOCAL : LA RÈGLE 12, PLANS-TARIF ET CONTINUITÉ PORTENT LE CYCLE ; L'AGENT LANCE, VÉRIFIE, N'EXPLORE P
- PASSE DE NUIT — 91 PORTES, 88 VERTES, 3 ROUGES : INDICE (829 S) ET MELANGE (107 S) STRUCTURELLES, SESSIONS TRANSIENTE (HEARTBEAT PÉRIMÉ DE 651 MIN) REJOUÉE VERT

