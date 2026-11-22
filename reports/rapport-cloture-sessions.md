# Les sessions — l'audit du 2026-11-22 : 5 mandats clos sur 5, 0 abandonné

> **Le chiffre.** **5 mandats ouverts sur 5 sont clos** (quatre `en pause`, un `actif`) ; **0
> mandat abandonné** ; **3 écarts d'état** trouvés puis corrigés (trois mandats ouverts absents
> d'`en-cours`) ; **241 dossiers** inventoriés — **15 mandats** (14 terminés, 1 ouvert), **225
> sessions sans mandat archivées**, **1 session vivante hors mandat**. Chaque clôture a sa preuve
> committée ; les trois restes sont des **décisions humaines**, pas des travaux de session.

> **Ligne de roadmap** : aucune ligne nouvelle — la clôture **rend visibles** les restes de
> **B13** (T132/T133) et de **R0.7** (J4, `auto`) au lieu de les laisser dans des plans morts.

## 1. Le dispositif

- **Quand** : 2026-11-22, 09 h 35 → 09 h 45 HNE ; dépôt `Qtrinet`, branche `s/v7` = `master`.
- **Quoi** : `journal/sessions/` — **241 dossiers** de session, **15 `plan.md`** (les 14 mandats
  archivés + la session de clôture), **240 traces DSH** (`session*.jsonl.zstd`) et **1 session
  sans trace** (`N2-GPU`, rapport écrit à la main). **Toutes** ont un `rapport.md` : l'archivage
  est automatique à chaque commit et **ne vaut donc pas clôture** — c'est le **plan** qui fait le
  mandat, et la **trace récente** qui fait la session vivante.
- **Le corpus** : **19** sessions ouvertes en septembre, **91** en octobre, **131** en novembre ;
  **209** tiennent en **un tour**, **27** en plusieurs (jusqu'à **390**), **4** sont des archives
  **vides** (0 tour) — des sessions ouvertes puis fermées sans travail, pas des mandats. Les
  **15 mandats** vivent en octobre (9) et novembre (6, la clôture comprise).
- **La session vivante** : `be8f61ed` (Ternary-Bonsai-2-27B, ouverte à 09 h 43 **pendant** l'audit)
  n'a pas de plan : ce n'est pas un mandat et elle reste hors périmètre ; l'archivage du hook l'a
  ajoutée à l'inventaire à 09 h 47.
- **Comment** : `python3 tools/audit_sessions.py` lit les dossiers, distingue **session archivée**
  (un `rapport.md`) et **mandat** (un `plan.md`), et croise l'état des plans avec
  `docs/pilotage/en-cours.md`. `--verifier` refuse un mandat ouvert hors état, une session d'état
  sans plan et une session fantôme (ni rapport ni mandat ouvert) ; `--autotest` rejoue les trois
  cas sur un dépôt temporaire ; `--json` écrit l'inventaire complet.
- **Définition de « clos »** : un mandat est clos quand sa **prochaine action est livrée** (commit
  ou fiche), ou quand elle a été **reprise nommément par un autre mandat**, et que son `État` passe
  à `terminé`. Une session archivée est close par son archive.

## 2. Les cinq mandats ouverts, et ce qui les ferme

| session | rôle | dernier travail réel | preuve de clôture | reste |
|---|---|---|---|---|
| `29ad180d` | **S — les structures** | 20/11 23:08 (`6ee4fd41`) | types **61/61**, rôles **144/144**, **19/19** verdicts, **56 tests** ; rétro-traduction **9/9**, **14/14** gold ; clitiques **16/16** (`6ee4fd41`) ; **9/9** paragraphes, **19/19** verdicts — le « 8 restants » est faux ([etat-s](rapport-etat-s.md) § 2) ; `s/v7` fusionnée dans `master` | **J4** (adjudication humaine) |
| `e181ce02` | **Pensée — RSN et N3** | 22/11 05:33 (dernière trace) | objectif final atteint : **V3**, 86/82/4 → 84/2, tag `exploitable-2026-11-16` ([bilan 2](rapport-bilan-exploitable-2.md)) ; l'entraînement long attendu est fait ([150 M](rapport-150m-nuit.md), 19-20/11) | **J4**, décision **`auto`**, **T132/T133** |
| `aeafe951` | **D — les données (8 `.PDF`)** | 04/11 15:33 (`3e736901`) | fiche liée, compteurs **623→624**, ligne D close « 8 `.PDF` OCRisés, 4 documents, 49 p, 54 167 car. » ([fiche](rapport-ocr-pdf-restants.md)) | re-split 8 Ko du corpus CEGEP (autre ligne, D2/hub) |
| `1e7ef596` | **Hub du 04/11** | 05/11 02:14 (`b08db744`) | état au 04/11 (`59329788`), mandats alignés (`0582a6e1`), passe **complète** finie : **83 portes, 79 vertes, 4 rouges catégorisées** (`14d2ac7d`) | runs N2, portés par `0733c5bb` (close le 05/11) |
| `536cd5d6` | **Hub du 02/11** | 03/11 13:42, reboot 19:33 | relais pris par `1e7ef596` le 04/11 08:55 (`59329788`) ; la passe et les runs sont allés au bout | aucun |

Les cinq plans portent désormais `État : terminé` et un bloc **Clôture** daté, avec le hash de la
preuve et le reste nommé : [`29ad180d`](../journal/sessions/29ad180d-38a5-4481-a9a7-ec6ab31c895f/plan.md),
[`e181ce02`](../journal/sessions/e181ce02-cd50-488a-a6be-e84b79d40dcc/plan.md),
[`aeafe951`](../journal/sessions/aeafe951-9c3d-4bb5-8af7-0246a4f3d51d/plan.md),
[`1e7ef596`](../journal/sessions/1e7ef596-93e6-45f1-b7f2-2940044b6e3a/plan.md),
[`536cd5d6`](../journal/sessions/536cd5d6-94ac-4057-8fe9-11709a4587c7/plan.md).

## 3. Ce qui reste ouvert, et pourquoi ce n'est pas un mandat

Les cinq mandats ne laissent **aucun travail de session** derrière eux. Trois lignes restent
ouvertes, et elles sont **humaines ou mesurées ailleurs** — elles vivent dans l'état, pas dans un
plan mort :

| reste | nature | où il est suivi |
|---|---|---|
| **J4 — l'or de rôles** | adjudication humaine (second annotateur **0,71**) | [`en-cours`](../docs/pilotage/en-cours.md) « Ce qui reste », roadmap R |
| la décision **`auto`** | choix humain (défaut hors ligne ou `auto`) ; prototype Y1 **30/30** | [bilan 2](rapport-bilan-exploitable-2.md) § 8.3 |
| **T132/T133** | deux tests B13 **2/5** (distracteurs r428–r432) | roadmap B13 |
| **le gold de pensée** | annotable ou non — question ouverte | [`en-cours`](../docs/pilotage/en-cours.md) « Les questions ouvertes » |

## 4. Le contrôle négatif

1. **Avant la clôture**, l'audit a trouvé **3 écarts** : `1e7ef596`, `536cd5d6` et `aeafe951`
   étaient `en pause` **hors** de `docs/pilotage/en-cours.md` — un plan qui survit à son état.
   **Après la clôture**, `--verifier` sort **0 erreur** ; le seul mandat ouvert est la session de
   clôture elle-même, déclarée dans `en-cours`.
2. **Le témoin** : `--autotest` construit un dépôt temporaire et vérifie les trois refus — mandat
   ouvert hors état (refusé), mandat ouvert déclaré (accepté), session fantôme sans rapport ni
   mandat (refusée). Il sort **0**.
3. **Ce qui aurait dû échouer** : les cinq « prochaines actions » devaient être soit livrées par
   un commit, soit reprises par un autre mandat. Chacune est rattachée à un hash ci-dessus ; aucune
   n'est « à faire ».
4. **La fusion** : `git merge-base --is-ancestor s/v7 master` est vrai — la branche que S disait
   « à fusionner » l'est.

## 5. Ce qui pourrait le rendre faux

- **Le rapport ne vaut pas clôture.** L'archivage est automatique à chaque commit : **241
  dossiers sur 241** ont un `rapport.md`, y compris les deux sessions vivantes. Un rapport dit ce
  qui a été fait, pas que le mandat est fini — c'est le **plan** qui le dit. Les **225 sessions
  sans mandat** ne sont pas des mandats : leur archive est tout ce qu'on peut vérifier d'elles.
- **La session vivante dépend de l'instant.** `be8f61ed` était vivante à 09 h 52 ; elle peut
  avoir fini à 09 h 53. Le décompte des sessions vivantes est une **photographie**, pas un état.
- **Un heartbeat rafraîchi masque une session morte.** S a un heartbeat du 22/11 00:50 alors que
  son dernier travail réel date du **20/11 23:08** : le heartbeat a été remis à jour par une passe
  de portes (`aee709d9`), pas par un cycle. L'audit ne s'y fie donc pas et lit les **commits**
  (`git log -1 -- tools/structures/`).
- **Les mandats clos peuvent rouvrir.** J4, `auto` et T132/T133 peuvent redonner du travail à un
  successeur ; ils sont dans l'état pour cette raison.
- **Le rapport de la session de clôture est partiel** (généré à 09 h 47) ; il sera réécrit à sa
  fin. L'inventaire la compte comme **mandat ouvert**, pas comme archive.
- **`N2-GPU` n'a pas de trace DSH** : son rapport est écrit à la main ; l'audit le signale sans
  pouvoir le rejouer.

## 6. Prochaine action

**Aucune des cinq sessions à rouvrir** ; la seule vivante est la session de clôture. La prochaine
action humaine est **J4** — l'adjudication de l'or de rôles (script prêt, fenêtre remisée
11 h 30 → 19 h 30) — puis la décision **`auto`**. Si elle tombe, B13 et R0.7 se referment par une
mesure, pas par un plan.

## 7. Rejouer

```bash
python3 tools/audit_sessions.py                 # l'inventaire et les écarts
python3 tools/audit_sessions.py --verifier      # 0 = aucun mandat ouvert hors état
python3 tools/audit_sessions.py --autotest      # le contrôle négatif
python3 tools/audit_sessions.py --json reports/cloture-sessions.json
```
