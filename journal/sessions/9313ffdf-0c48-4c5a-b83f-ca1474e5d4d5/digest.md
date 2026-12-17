# Session DSH — relecture

- identifiant : `9313ffdf-0c48-4c5a-b83f-ca1474e5d4d5`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 18:32:11
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C6d — audit HMAC + ancre externe** (≤15 min, écris directement). Tu peux modifier UNIQUEMENT : `tools/interactions/boucle_verification.py`, `tools/tests/interactions/test_boucle_verification.py`, `reports/rapport-interlingua-verification.md`, `reports/interlingua-verification.json`. Ne touche AUCUN autre fichier ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1. Conserve l'API et les 10 tests existants verts (ou adapte sans casser les contrats).
Contexte existant : `BoucleVerification(..., journal_path=...)` écrit un JSONL 0600 chaîné (`prev_hash`, `hash=sha256(prev_hash+canon(evt))`, genesis) ; `verifier_journal(...)` détecte 8/8 altérations ; limites : pas d'HMAC externe, remplacement complet détectable seulement avec ancre/empreinte de tête externe.
Ajoute :
1. **HMAC-SHA256 optionnel** : paramètre `audit_key`/`hmac_key` (str/bytes ou lecture d'un fichier de clé `audit_key_path`/`DRAVE_AUDIT_HMAC_KEY` ? choisis simple et documente ; ne stocke JAMAIS la clé dans le journal, les événements ou les rapports). Chaque événement reçoit un champ `hmac` = HMAC-SHA256(clé, `prev_hash + "|" + canon(evt sans hmac)` ou formule documentée) ; `verifier_journal(cle=...)` recalcule et refuse `AUDIT_HMAC_INVALIDE`/`AUDIT_CLE_INVALIDE` sur clé absente/mauvaise/altération. Sans clé fournie à l'écriture : mode chaîne simple existant conservé ; sans clé à la vérification d'un journal HMAC → refus nommé. Vérifie qu'aucune clé n'apparaît dans le fichier.
2. **Ancre externe** : option `ancre_path` (fichier 0600 écrit atomiquement avec la tête de chaîne/hash final + éventuel compteur) mise à jour à chaque événement ou sur demande `ancrer()` ; `verifier_journal(..., ancre_path=...)` compare la tête au contenu de l'ancre et refuse `ANCRE_INVALIDE`/`AUDIT_ALTERE` si divergence ou remplacement complet ; redémarrage sur même journal/ancre continue la chaîne ; si ancre absente/invalide → refus nommé (ou mode sans ancre documenté).
3. **Tests** (<15 s) : 10 tests existants verts ; nouveaux : HMAC écrit/vérifié, mauvaise clé/absence clé refusées, clé absente du journal, ancre écrite/vérifiée, remplacement complet du journal + ancre ancienne détecté, altération event/ancre refusée, redémarrage/rejeu identique, JSON strict ; pas de fichier hors tmpdir.
4. Rapport/JSON : mets à jour limites (HMAC/ancre désormais disponibles ; limites restantes : clé à protéger hors dépôt, rotation de clé, sécurité locale 0600/flock, pas de signature asymétrique), chiffres (events/octets/HMAC/ancre/tampering), commandes. Lance `python3 -m unittest tools.tests.interactions.test_boucle_verification -v` + `bash tools/porte-interlingua.sh`. Vérifie qu'aucun autre rapport suivi n'est modifié. Compte rendu ≤7 lignes : API HMAC/ancre, preuves, tests/porte/temps, limites, fichiers. Ne commit pas.
Your parent agent id is "e860c41f-001c-405e-9c7f-5fa3ae4d492b". Before you finish, send your result to that agent with send_message({ agent_id: "e860c41f-001c-405e-9c7f-5fa3ae4d492b", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants** : [`en-cours`](docs/pilotage/en-cours.md).

> **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
> **routage** vers le document de chaque tâche. L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
> [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).

## 1. La vision (l'essentiel)

**Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. L'approche par **bus d'événements** rend chaque bloc fonctionnel optimisable, comparable et substituable (neuronal là où l'intuition aide, computationnel là où la fiabilité prime).

Né du besoin de faire tourner des modèles **de types différents** sur des machines **limitées**, de les
**combiner**, de les **décomposer** en couches et grappes exécutables par du matériel divers, voire **distribué
en réseau**, de les **diagnostiquer** en étudiant leurs **flux**, et de **rejouer** des événements.


## 2. Les règles non négociables

1. **Rangement** : `docs/` = état, vision, concepts ; `reports/` =
   résultats mesurés, fiches, JSON ; `journal/` = récit daté ; `data/` = corpus. *Un résultat dans
   `docs/` **déménage**.* → [`docs/methode/rangement.md`](docs/methode/rangement.md)
2. **Un résultat** porte le chiffre, la mesure, le dispositif, un **contrôle négatif**, et **ce qui pourrait le
   rendre faux** — puis un **commit**, la **fiche** dans `reports/`, le **récit** dans `journal/`, l'**état** dans
   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R…). *Sans contrôle négatif, ce n'est pas un
   résultat.* → [`docs/methode/resultats.md`](docs/methode/resultats.md)
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
   tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   [`docs/methode/portes.md`](docs/methode/portes.md)
4. **La revue de documentation** avant chaque commit de clôture : `python3 tools/revue_documentation.py` (et
   `tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale. → [`docs/methode/rangement.md`](docs/methode/rangement.md)
5. **Panini et Nipada** à chaque cycle : lire ce qui a bougé chez eux, confronter ; la théorie va dans
   [`docs/theorie/genealogie-des-langues.md`](docs/theorie/genealogie-des-langues.md), **jamais** les chiffres. La surface capte **l'époque** (β +0,138) bien plus que la **filiation** (β +0,049) — contrôler la date dans tout
   test de style, la surface dans tout test de famille. → [`docs/methode/panini-nipada.md`](docs/methode/panini-nipada.md)
   **Carte des projets et de leurs statuts : [`../Panini/ECOSYSTEME.md`](../Panini/ECOSYSTEME.md)** (source unique côté Panini).
6. **Le miroir entrée/sortie** : toute mesure d'entrée se double d'une mesure de **sortie** (restitution, boucle) ;
   la **fluidité n'est pas la fidélité**. → [`docs/methode/miroir.md`](docs/methode/miroir.md)
7. **La roadmap** ([`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md)) : chaque chantier a une **prochaine action** ; l'ordre est la **valeur** et les **dépendances**, jamais une date. Un chantier est **fini** quand il est
   mesuré, écrit et committé ; il est **marqué**, et le suivant désigné.
8. **Ne jamais bloquer, ne jamais rester en attente** : une question humaine se **consolide** dans `en-cours` et on **continue** ; si une ligne est bloquée (corpus, compte, matériel), on prend la suivante
   — la **file « jamais en attente »** de la roadmap. → [`docs/methode/ressources.md`](docs/methode/ressources.md)
9. **Les illustrations sont des SVG.** Aucun **ASCII art**. Un schéma est un **`.svg`**
   (direct ou généré par **docwatch** depuis `.mmd`/`.puml`) avec `viewBox`, `<title>`, `<desc>`, liens relatifs ; il vit dans
   `docs/schemas/` ou `docs/theorie/synthese/schemas/`. Vérifier : `python3 tools/verifier_schemas.py`.
   → [`docs/methode/illustrations.md`](docs/methode/illustrations.md)
10. **Pilotage : cycles longs, sous-agents, état unique.** Un goal par programme (`max_goal_rounds`
    1 000) ; on s'arrête sur un résultat mesuré, écrit, committé, ou un blocage. **L'agent principal
    coordonne, les sous-agents exécutent** : 2–4 par vague, brief autoporteur, diff et preuves, sans
    toucher `en-cours`/`roadmap`/`AGENTS`/`journal` ni committer. **Un pas de plus de 30 min sans
    résultat : Échap, `tools/garde_boucle.py`, relance étroite.** **État** : une session
    écrit `en-cours` à la fois ; aucun fait sans sa ligne (`verifie_etat_a_jour.py`). Git : `git add`
    explicite. Clôture : `en-cours` à jour (≤ 2 000 mots).
    → [`docs/methode/continuite.md`](docs/methode/continuite.md)

11. **GPU : Drave d'abord, l'agent local en priorité basse.** Un `llama.cpp` **désigné** peut
    servir l'**agent** ; un run lourd de Drave le **préempte** (`serve.sh stop`). Les
    **professeurs** restent à l'API ; **réseau local** (clé + firewall).
    Garde-fous : `hauru-gpu-guard` (allowlist), `porte-ressources`. → [`ressources.md`](docs/methode/ressources.md)

12. **Trois usages de DeepSeek, trois coûts** : **DSH** (DeepSeek Harness, l'agent) est un client API, plein
    tarif ; le **professeur** (`tools/llm/`) et **Copilot** les autres. **Remisée 11:30 → 19:30** :
    les **tokens** — penser, écrire les scripts, **préparer la nuit** ; **pleine
    19:30 → 11:30** : le **GPU/CPU** (entraîner, tester, OCR, docs) par scripts préparés,
    **l'agent au minimum** (lancer, vérifier, noter). **Deux files** ; pas de tâche
    coûteuse en pleine. `tools/cout_api.py`. →
    [`plans-tarif.md`](docs/pilotage/plans-tarif.md)

## 3. Routage : lire le document de sa tâche, pas les autres

| si la tâche est… | lire |
|---|---|
| comprendre la **vision** (les flots, les cinq axes, ce qu'elle n'est pas) | [`docs/theorie/vision.md`](docs/theorie/vision.md) |
| la **roadmap** (A/B/N/R, l'ordre, la file « jamais en attente ») | [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) |
| **la lecture rapide** et son backlog | [`docs/theorie/lecture-rapide.md`](docs/theorie/lecture-rapide.md) · [`docs/pilotage/backlog/index.md`](docs/pilotage/backlog/index.md) |
| comprendre la mission et les priorités | [`docs/methode/mission.md`](docs/methode/mission.md) |
| écrire un résultat (fiche, JSON, commit, journal) | [`docs/methode/resultats.md`](docs/methode/resultats.md) |
| ranger un fichier, revue de documentation, synthèse | [`docs/methode/rangement.md`](docs/methode/rangement.md) |
| **charger le contexte** | [`docs/methode/contexte.md`](docs/methode/contexte.md) |
| **cycles DSH, sous-agents, reprise** | [`docs/methode/continuite.md`](docs/methode/continuite.md) |
| **rapporter à l'humain, un round** | [`docs/methode/relations-humaines.md`](docs/methode/relations-humaines.md) |
| **dessiner un schéma** | [`docs/methode/illustrations.md`](docs/methode/illustrations.md) |
| lancer ou lire les portes | [`docs/methode/portes.md`](docs/methode/portes.md) |
| étudier Panini/Nipada, la généalogie | [`docs/methode/panini-nipada.md`](docs/methode/panini-nipada.md) |
| concevoir un test d'entrée/sortie, corriger | [`docs/methode/miroir.md`](docs/methode/miroir.md) |
| planifier une campagne, le matériel | [`docs/methode/ressources.md`](docs/methode/ressources.md) |
| **les jeux symboliques** (surface → RSN-jeu → pensée, 71 langues, maîtres) | [`docs/theorie/jeux-symboliques.md`](docs/theorie/jeux-symboliques.md) |
| **le protocole sémantique** (rejouer, convergence, sens → texte, raisonnement gelé) | [`docs/theorie/protocole-semantique.md`](docs/theorie/protocole-semantique.md) |
| **l'état courant** (synthèse + chantiers + questions) | [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) |
| le **vocabulaire** (couche vs étage, termes du dépôt) | [`docs/theorie/glossaire.md`](docs/theorie/glossaire.md) |
| **trouver un sujet** (un concept, un chantier, une phase) | [`docs/theorie/carte.md`](docs/theorie/carte.md) |
| la carte de la documentation | [`docs/README.md`](docs/README.md) |

> **Chargement facultatif.** Sauf `en-cours` (toujours lu), les documents de cette table, `roadmap`, `reports/` et
> `journal/` ne se lisent **que pour la tâche** : le document de tâche suffit. Charger « pour être complet » coûte.

> **Le contexte est un budget** : `AGENTS.md` + `en-cours` + **un** document de tâche ; `tools/taille_documents.py`.

## 4. Le minimum avant de conclure

- l'état est à jour dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) (synthèse, chantiers, questions en attente) ;
- la **roadmap** est à jour : le chantier fini y est marqué, le suivant est désigné ;
- la fiche est dans `reports/`, le récit dans `journal/`, le commit porte le chiffre ;
- les portes sont vertes, **hors les rouges tolérées listées dans `docs/pilotage/references-non-regression.md`** ;
- la revue de documentation passe, et les liens résolvent.
- le budget de contexte est vérifié : `python3 tools/taille_documents.py`.
- l'état est court et reprenable : `tools/verifie_en_cours.py` ; journal : `tools/verifie_journal.py`.
- les schémas sont des SVG valides et référencés : `tools/verifier_schemas.py`.

</system-reminder>

### 👤 Utilisateur

Current runtime context. This snapshot supersedes earlier runtime-context snapshots.

Current DSH file policy: danger-full-access. The DSH file sandbox does not restrict file modifications by available operations.

Approval prompts are disabled in this session: actions that require approval are rejected automatically — do not request sandbox escalation (do not set `sandbox_permissions`).

You are a delegated subagent: your permission scope was fixed when you were started and cannot be widened from inside this session — operations that require approval are rejected automatically. When the task needs access beyond that scope, do not retry the denied operation; state the limitation in your reply so the delegating agent can handle it.

### 👤 Utilisateur

<system-reminder>
A skill is a reusable set of task-specific instructions. The following skills are available in this session:

<available_skills>
- `microsoft-foundry`: Deploy, evaluate, fine-tune, and manage Foundry agents end-to-end with azd: hosted agent scaffold/run/deploy, prompt agent create, batch eval, continuous eval, prompt optimizer, Agent Optimizer scaffold, agent.yaml, dataset curation from traces, model fine-tuning (SFT/DPO/RFT). USE FOR: azd ai agent, azd provision/deploy, deploy agent, hosted agent, create agent, add tool to agent, invoke agent, evaluate agent, continuous eval, continuous monitoring, agent CI/CD, optimize prompt, improve prom...
</available_skills>

If the user names a skill, or the task clearly matches a skill's description, call the `skill` tool with the exact skill name before taking task actions. Load all applicable skills, then follow their full instructions. This catalog contains summaries only; do not infer or follow a skill's instructions until it has been loaded.
A user may also invoke a skill directly; its <skill_content> block then appears in this conversation. Follow it, and do not call the `skill` tool again for that skill.
</system-reminder>

### 🤖 Assistant

⏵ Inspection des fichiers cibles et de l'état du dépôt

- **bash** `{"command": "git status --short && git branch --show-current && wc -l tools/interactions/boucle_verification.py tools/tests/interactions/test_boucle_verification.py reports/rapport-interlingua-verification.md reports/interlingua-verification.json", "description": "Check git status, branch, and targe … [14 caractères tronqués]`

  ```
s/v7
  1576 tools/interactions/boucle_verification.py
   447 tools/tests/interactions/test_boucle_verification.py
   113 reports/rapport-interlingua-verification.md
   143 reports/interlingua-verification.json
  2279 total
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_boucle_verification.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-verification.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/interlingua-verification.json"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """boucle_verification.py — Chantier 6 : proposer → qualifier → exécuter → auditer → rejouer.
3: 
4: Formalise la barrière de sûreté : une proposition (symbolique ou « modèle natif » factice)
5: n'est **jamais** exécutée sans qualification acceptée, scellée par un jeton/empreinte de
6: qualification. Toute modification après qualification, toute proposition non qualifiée ou
7: refusée est rejetée par un refus nommé (`NON_QUALIFIEE`, `JETON_INVALIDE`,
8: `PROPOSITION_MODIFIEE`, `ACTION_INCONNUE`, `PARAMS_INVALIDE`, `HORS_DOMAINE`,
9: `PERMISSION_REFUSEE`, `PROPOSITION_INVALIDE`, `CONFIANCE_INSUFFISANTE`). L'exécution passe
10: par `Executeur` (I04) ; l'audit est une liste d'événements rejouables et empreintée.
11: 
12: Usage :
13:   python3 -m tools.interactions.boucle_verification --porte
14:   python3 -m tools.interactions.boucle_verification --mesure reports/interlingua-verification.json
15:   python3 -m tools.interactions.boucle_verification --demo
16: """
17: from __future__ import annotations
18: 
19: import argparse
20
… [55139 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_boucle_verification.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_boucle_verification.py — C6b : boucle proposer → qualifier → exécuter → auditer → rejouer.
3: 
4: Vérifie la barrière de sûreté (aucune exécution sans qualification scellée), les refus nommés,
5: l'exécution via `Executeur` sur les 12 actions / 3 surfaces / 3 capacités, l'audit empreinté,
6: le rejeu identique/altéré et le proposeur « neural » factice à confiance faible.
7: """
8: from __future__ import annotations
9: 
10: import copy
11: import json
12: import pathlib
13: import stat
14: import sys
15: import tempfile
16: import unittest
17: 
18: RACINE = pathlib.Path(__file__).resolve().parents[3]
19: if str(RACINE) not in sys.path:
20:     sys.path.insert(0, str(RACINE))
21: 
22: from tools.interactions import actions as A  # noqa: E402
23: from tools.interactions import boucle_verification as BV  # noqa: E402
24: from tools.interactions import executeur as E  # noqa: E402
25: 
26: SURFACES = ("commande-console", "requete-http", "evenement-ui")
27: CAPACITES = {"morpion.jouer", "maths.calculer", "traduc
… [22360 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-verification.md</path>
<type>file</type>
<content>
1: # Rapport — C6c audit persistant/signé et rejeu de la boucle de vérification
2: 
3: - **Données** : [`interlingua-verification.json`](interlingua-verification.json)
4: - **Module** : `tools/interactions/boucle_verification.py` (audit persistant chaîné, vérification
5:   d'intégrité et rejeu ; corrige aussi `permissions_fournies` sur `None` dans `qualifier`).
6: - **Tests** : `tools/tests/interactions/test_boucle_verification.py` (10 tests, 0,35 s) ;
7:   `python3 -m unittest tools.tests.interactions.test_boucle_verification -v` → **OK**.
8: - **Porte** : `python3 -m tools.interactions.boucle_verification --porte` → **verte** ;
9:   `bash tools/porte-interlingua.sh` → **verte**.
10: 
11: ## Contrat
12: 
13: `BoucleVerification` enchaîne `proposer` (codec de surface → proposition typée empreintée, sans
14: exécution), `qualifier` (verdict accepté/refusé nommé + jeton scellé), `executer` (barrière de
15: qualification puis `Executeur`), `auditer` (journal + empreintes) et `rejouer`/`verifier_rejeu`
16: (rejeu sur boucle neuve, empreinte comparable). A
… [6243 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/interlingua-verification.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.mesure.boucle_verification",
3:  "version": 1,
4:  "ok": true,
5:  "dispositif": {
6:   "module": "tools/interactions/boucle_verification.py",
7:   "executeur": "tools/interactions/executeur.py",
8:   "capacites": 3,
9:   "actions_canoniques": 12,
10:   "surfaces": {
11:    "console": "commande-console",
12:    "api_http": "requete-http",
13:    "ui": "evenement-ui"
14:   },
15:   "seuil_confiance": 0.5,
16:   "passes": [
17:    "proposer",
18:    "qualifier",
19:    "executer",
20:    "auditer",
21:    "rejouer",
22:    "verifier_rejeu",
23:    "verifier_journal"
24:   ],
25:   "cpu_only": true,
26:   "modele_natif_branche": false,
27:   "client_traduction": "client_faux deterministe (sans reseau)"
28:  },
29:  "chiffres": {
30:   "actions": 12,
31:   "surfaces": 3,
32:   "propositions": 36,
33:   "qualifications_acceptees": 36,
34:   "qualifications_refusees_parcours": 0,
35:   "executions_ok": 36,
36:   "executions_refusees_parcours": 0,
37:   "effets_verifies": 36,
38:   "parite_surfaces": 12,
39:   "parite_total": 12,
40:   "a
… [4314 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la suite du module (mesure, porte, CLI)

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py", "offset": 1035}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py</path>
<type>file</type>
<content>
1035:                 r = neuve.annuler(rejeu.get("execution_id"))
1036:                 resultats.append(_resume_annulation(r))
1037:             else:
1038:                 resultats.append({"ok": False, "code": "EVENEMENT_INCONNU"})
1039:         return neuve, resultats
1040: 
1041:     def verifier_rejeu(self, evenements: list[dict] | None = None,
1042:                        empreinte_attendue: str | None = None) -> dict:
1043:         source = copy.deepcopy(self._journal if evenements is None else evenements)
1044:         attendue = (_sha(_json_safe(source)) if empreinte_attendue is None
1045:                     else empreinte_attendue)
1046:         rejeu = self.rejouer(source)
1047:         identique = bool(attendue == rejeu["empreinte"])
1048:         return {"schema": "drave.boucle.verifier_rejeu", "version": 1,
1049:                 "operation": "verifier_rejeu", "ok": identique, "identique": identique,
1050:                 "empreinte_originale": attendue, "empreinte_rejeu": rejeu["empreinte"],
1051:                 "empreinte_resultats_re
… [29323 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/porte-interlingua.sh && sed -n '1,160p' tools/porte-interlingua.sh && git status --porcelain=v1 && git diff --stat", "description": "Inspect porte script and git status"}`

  ```
tools/porte-interlingua.sh
#!/bin/bash
# porte-interlingua.sh — I-8 : porte de conformité Interlingua.
#
# Ce qu'elle verrouille (6 chantiers) :
#   1. tests unitaires des six modules Interlingua (interlingua, corpus, contrats,
#      panini_hub, boucle_verification, modele_interlingua) ;
#   2. modules importables, 6 formats au registre, 12 actions / 3 capacités,
#      1 interaction, équivalents + projection RSN, rapports JSON stricts ;
#   3. contrôle négatif : objet hash altéré et requête d'action invalide refusés ;
#   4. temps total et ligne finale verte, code non nul sinon.
set -euo pipefail
cd "$(dirname "$0")/.."

T0=$(date +%s%N)
echo "=== PORTE INTERLINGUA — CONFORMITÉ I-8 ==="

echo "[1/3] tests Interlingua (6 chantiers)"
LOG=$(mktemp)
trap 'rm -f "$LOG"' EXIT
if ! python3 -m unittest \
  tools.tests.interactions.test_interlingua \
  tools.tests.interactions.test_corpus_interlingua \
  tools.tests.interactions.test_contrats_modules \
  tools.tests.interactions.test_panini_hub \
  tools.tests.interactions.test_boucle_verification \
  tools.tests.interactions.test_modele_interlingua tools.tests.interactions.test_parcours_interlingua tools.tests.interactions.test_interling
… [5175 caractères tronqués]
  ```

