# Session DSH — relecture

- identifiant : `c60e5e33-08b7-4694-a05b-66ab729c03ce`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 09:07:15
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission ciblée A301b, **budget serré : écris directement, sans longues explorations, ≤ ~15 min**. Tu écris UNIQUEMENT : nouveau `tools/interactions/drave_n0.py`, `tools/interactions/natif_multisurface.py` (intégration minimale), nouveaux `tools/tests/interactions/test_i09_drave_n0.py`, `reports/rapport-i09-drave-n0.md`, `reports/i09-drave-n0.json`. Ne touche AUCUN autre fichier (pas docs/journal/en-cours/roadmap/AGENTS.md, pas work/, pas rapports existants i09-*). Ne commit pas. Ne touche PAS au bloc DRVM existant (pas d'extension DRVM dans cette mission ; garde `PortDRVM` et `drvm` du JSON inchangés autant que possible).

Lis seulement le nécessaire de `tools/interactions/natif_multisurface.py`, `tools/interactions/sondes.py`, `tools/tests/interactions/test_natif_multisurface.py`, `tools/porte-natif-multisurface.sh`.
Objectif : remplacer/compléter le port de référence par un **vrai petit modèle entraîné numpy** `drave-n0` (MLP 1 couche cachée tanh/ReLU + softmax, init seedée, descente de gradient/Adam déterministe, early stop ou epochs fixes, régularisation L2 simple ; tout en numpy, ~100 lignes max), sans torch.
- Ports N1 (surface→format, 6 formats), N2 (corps→classe, φ(RSN) corps seul), N3 (état→coup morpion) : entraîne sur split **train/dev/test disjoint** (ex. corpus `documents_formats(12)`: 8 train / 4 test, ou 8/2/2), écrits les tailles, exactitude/recall, déterminisme (2 fits → mêmes prédictions), φ invariant au format (6 formats), refus `PORT_NON_ENTRAINE`/`HORS_DOMAINE`.
- Contrôles négatifs : étiquettes aléatoires permutées (score ≈ hasard), unigramme, corpus permuté → chute mesurée ; split disjoint vérifié ; aucune fuite de test dans train.
- Intègre au `mesurer()` existant sans casser `porte-natif-multisurface.sh` ni `test_natif_multisurface.py` : ajoute section `drave_n0` (modèle, tailles, A/B N1/N2/N3 classique vs MLP, contrôles négatifs) et garde les clés existantes (`ab`, `drvm`, `phi_*`, `refus`, `classique_gagne_partout`, etc.). Si le MLP ne bat pas le classique, écris le négatif honnêtement (ne maquille pas).
- `reports/i09-drave-n0.json` JSON strict (pas de NaN) + `reports/rapport-i09-drave-n0.md` court (chiffres, dispositif, contrôle négatif, limites : torch absent, tête hors DRVM, B13/T15 absent, ce qui pourrait être faux). Tests `test_i09_drave_n0.py` rapides (<10 s).
- Vérifie : `python3 -m unittest tools.tests.interactions.test_i09_drave_n0 tools.tests.interactions.test_natif_multisurface` et `bash tools/porte-natif-multisurface.sh` (peut prendre ~100 s). Compte rendu ≤8 lignes : fichiers, chiffres A/B classique vs MLP (N1/N2/N3), contrôles négatifs, tests/porte/temps, limites, écarts. Ne commit pas.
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

⏵ Lecture ciblée des fichiers d'intégration existants

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git branch --show-current && wc -l tools/interactions/natif_multisurface.py tools/interactions/sondes.py tools/tests/interactions/test_natif_multisurface.py tools/porte-natif-multisurface.sh && ls reports/ | grep -i i09 | head -20",  … [45 caractères tronqués]`

  ```
s/v7
  568 tools/interactions/natif_multisurface.py
   98 tools/interactions/sondes.py
   65 tools/tests/interactions/test_natif_multisurface.py
   20 tools/porte-natif-multisurface.sh
  751 total
i09-drvm.json
i09-natifs-multisurfaces.json
rapport-i09b-drvm.md
rapport-i09-natifs-multisurfaces.md
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/natif_multisurface.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/sondes.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-natif-multisurface.sh"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/natif_multisurface.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """natif_multisurface.py — I09 (partiel) : ports typés N1/N2/N3 et banc A/B.
3: 
4: Le contrat des ports est posé : chaque port a un **domaine `D`** déclaré, un état
5: `entraine` (sinon `PORT_NON_ENTRAINE`), et opère sur la **RSN** (jamais la surface pour N2/N3).
6: Le banc A/B compare, sur le même corpus tenu à l'écart, un **classique** (détecteur de format,
7: Naive Bayes de classe, minimax exact) à un **port neuronal de référence** (softmax linéaire
8: numpy, déterministe, entraîné par descente de gradient). Règle : le neuronal ne remplace le
9: classique que s'il **bat** ; sinon le négatif est écrit et le classique reste.
10: 
11: **Limite nommée** : le modèle natif `drave-n0` n'est pas entraîné ici (`torch` absent de la
12: machine) ; ce banc mesure le **contrat des ports et l'A/B** avec un port de référence numpy.
13: Le port natif réel (N1 par format, N2 plongement, N3 politique) reste à brancher quand un
14: modèle natif et un corpus/gold seront disponibles. Fiche :
15: [`I09-natifs-multisurfaces.md`](../../docs/pilo
… [28698 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/sondes.py</path>
<type>file</type>
<content>
1: """sondes.py — les sondes déterministes du programme I (neutralité et informativité).
2: 
3: Une sonde est un **petit classifieur** sans dépendance : un Naïve Bayes multinomial à lissage
4: de Laplace sur des comptages de mots. Elle répond à deux questions distinctes :
5: 
6: - **sonde de format** : le corps permet-il de prédire le format de surface ? Elle doit
7:   **échouer** (taux de hasard) — sinon le format fuit dans le corps ;
8: - **sonde de classe** : le corps permet-il de prédire la classe du sens ? Elle doit
9:   **réussir** — sinon le corps a détruit le sens.
10: 
11: Le corpus est découpé **par document** : un document n'est jamais dans le train et dans le test,
12: et ses trois formats restent ensemble, pour que la sonde de format ne mesure pas la mémorisation
13: d'un document.
14: """
15: from __future__ import annotations
16: 
17: import math
18: import re
19: import unicodedata
20: from typing import Callable, Iterable
21: 
22: _MOT = re.compile(r"[a-z0-9_]+")
23: 
24: 
25: def mots_texte(texte: str) -> list[str]:
26:     """Tonalise simplement :
… [3302 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-natif-multisurface.sh</path>
<type>file</type>
<content>
1: #!/bin/bash
2: # porte-natif-multisurface.sh — I09 (partiel) : ports typés N1/N2/N3, domaine D, banc A/B.
3: #
4: # Ce qu'elle vérifie : les ports refusent hors domaine ou non entraînés ; φ(RSN) est invariant
5: # au format ; l'A/B est mesuré sur trois tâches (N1 format, N2 classe, N3 politique) et un
6: # verdict est écrit pour chacune ; drave-n0 n'est pas déclaré entraîné sans mesure.
7: set -u
8: cd "$(dirname "$0")/.."
9: echo "=== PORTE I09 — NATIF MULTI-SURFACES (A/B) ==="
10: python3 -m unittest tools.tests.interactions.test_natif_multisurface >/tmp/porte-natif-tests.log 2>&1
11: if [ $? -ne 0 ]; then
12:   echo "  ❌ tests en échec (voir /tmp/porte-natif-tests.log)"
13:   tail -20 /tmp/porte-natif-tests.log
14:   exit 1
15: fi
16: echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-natif-tests.log | head -1)"
17: python3 -m tools.interactions.natif_multisurface --porte
18: CODE=$?
19: [ "$CODE" = 0 ] && echo "✅ porte natif multi-surfaces verte (partielle)" || echo "❌ porte natif multi-surfaces ROUGE (code $CODE)"
20: exit "$CODE"

(End of file - 
… [26 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des tests existants et des corpus/formats

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_natif_multisurface.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_natif_multisurface.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_natif_multisurface.py — I09 (partiel) : ports N1/N2/N3, domaine D, A/B."""
3: from __future__ import annotations
4: 
5: import pathlib
6: import sys
7: import unittest
8: 
9: RACINE = pathlib.Path(__file__).resolve().parents[3]
10: if str(RACINE) not in sys.path:
11:     sys.path.insert(0, str(RACINE))
12: 
13: from tools.interactions import natif_multisurface as N  # noqa: E402
14: 
15: 
16: class TestNatifMultisurface(unittest.TestCase):
17:     def test_ports_et_domaine(self):
18:         corps = {"type": "document", "titre": "x", "paragraphes": [], "liste": []}
19:         p = N.PortN2(["classe-a", "classe-b"]).entrainer([corps], ["classe-a"])
20:         self.assertEqual(p.phi(corps), p.phi(corps))
21:         with self.assertRaises(N.Refus) as ctx:
22:             N.PortN2(["classe-a"]).predire({"type": "document"})
23:         self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")
24:         with self.assertRaises(N.Refus) as ctx2:
25:             p.predire({"type": "document"}, tache="autre")
26
… [2085 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l tools/interactions/formats.py tools/interactions/corpus_interactions.py tools/cas_usage/morpion.py && grep -n \"def documents_formats\\|def formats_ids\\|def rendre\\|def detecte\\|def lire\" tools/interactions/formats.py tools … [195 caractères tronqués]`

  ```
853 tools/interactions/formats.py
  408 tools/interactions/corpus_interactions.py
  204 tools/cas_usage/morpion.py
 1465 total
tools/interactions/formats.py:82:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
tools/interactions/formats.py:85:    def rendre(self, corps: dict, langue: str | None = None) -> str:
tools/interactions/formats.py:127:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
tools/interactions/formats.py:149:    def rendre(self, corps: dict, langue: str | None = None) -> str:
tools/interactions/formats.py:227:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
tools/interactions/formats.py:241:    def rendre(self, corps: dict, langue: str | None = None) -> str:
tools/interactions/formats.py:267:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
tools/interactions/formats.py:276:    def rendre(self, corps: dict, langue: str | None = None) -> str:
tools/interactions/formats.py:290:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
tools/interactions/formats.py:312:    def rendre(self
… [6960 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/interactions/ tools/tests/interactions/ && python3 -c \"import numpy; print(numpy.__version__)\"; python3 -c \"import torch\" 2>&1 | tail -1", "description": "List modules and check numpy/torch"}`

  ```
tools/interactions/:
actions.py
adaptateur_fichiers.py
adaptateur_ontowave.py
capacites.json
commun.py
corpus_interactions.py
diagnostic.py
dictionnaire.json
drvm_modeles.py
executeur.py
file_execution.py
formats.json
formats.py
__init__.py
interaction.py
modules.json
modules.py
natif_multisurface.py
promotion.py
__pycache__
sessions.py
socle.py
sondes.py
validation.py

tools/tests/interactions/:
__init__.py
__pycache__
test_actions.py
test_adaptateur_fichiers.py
test_adaptateur_ontowave.py
test_api_contrats.py
test_api_diagnostic.py
test_api_enveloppes_valides.py
test_api_executeur.py
test_api_socle_corrompu.py
test_api_socle_promotion.py
test_api_tls_reseau.py
test_api_ttl_quota.py
test_artefacts_socle.py
test_audit_securite.py
test_cas_usage.py
test_catalogue.py
test_chaines_promotion.py
test_charge_http_finale.py
test_charge_tls_roles.py
test_cli_persistance.py
test_cli_promotion_sidecar.py
test_cli_serveur.py
test_cli_serveur_tls_roles.py
test_cli_sessions_typed.py
test_coherence_catalogue_diagnostic.py
test_comptes_console.py
test_comptes_magasin.py
test_comptes_serveur.py
test_concurrence_promotion_processus.py
test_concurrence_promotion.py
test_concurrence.py
test_concurren
… [1918 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '540,650p' tools/interactions/formats.py && python3 -c \"\nfrom tools.interactions import formats as F, corpus_interactions as C\nprint(F.formats_ids())\ndocs=C.documents_formats(12)\nprint(len(docs), [d['_classe'] for d in do … [69 caractères tronqués]`

  ```
raise Refus("FORMAT_INCONNU", f"capacités incomplètes pour {fid}")
        vus.add(fid)
    _REGISTRE = data
    return data


def formats_ids() -> list[str]:
    return [f["id"] for f in charger_registre()["formats"]]


def _bloc(format_id: str | None) -> FormatBase:
    charger_registre()
    if not isinstance(format_id, str) or format_id not in _CLASSES:
        raise Refus("FORMAT_INCONNU", f"format inconnu : {format_id!r}")
    return _CLASSES[format_id]()


# --------------------------------------------------------------------------- API publique

def detecte(surface: str) -> dict:
    """Détecte le format le plus probable d'une surface (sans rien inventer)."""
    if not isinstance(surface, str):
        return enveloppe_refus("drave.format", 1, "detecte", None,
                               Refus("FORMAT_ILLISIBLE", "surface non textuelle").vers_dict())
    try:
        surface.encode("utf-8")
    except UnicodeEncodeError:
        return enveloppe_refus("drave.format", 1, "detecte", None,
                               Refus("FORMAT_ILLISIBLE",
                                     "surface non encodable UTF-8 (surrogate isolé)").vers_dict())
    try:
        charger_regis
… [4427 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,120p' tools/cas_usage/morpion.py", "description": "Inspect morpion API"}`

  ```
#!/usr/bin/env python3
"""morpion.py — I11 : la façade du morpion (codec, règles et minimax existants).

Le noyau réutilise `tools/jeux/codecs/morpion.py`, `tools/jeux/regles/morpion.py` et
`tools/jeux/pensee.py` : surface → RSN-jeu, validation des règles, minimax exact mémoïsé.
L'état est **stateless** : le client porte l'état RSN et le serveur le revalide à chaque coup.
Fiche : [`I11-cas-usage-pilotes.md`](../../docs/pilotage/backlog/I11-cas-usage-pilotes.md).

Usage :
  python3 -m tools.cas_usage.morpion --demo
"""
from __future__ import annotations

import argparse
import json
import pathlib
import random
import sys
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import Refus, valide_corps  # noqa: E402
from tools.jeux import pensee as P  # noqa: E402
from tools.jeux.codecs.morpion import CodecMorpion  # noqa: E402
from tools.jeux.regles import morpion as M  # noqa: E402
from tools.jeux.rsn import Annotation, RSN  # noqa: E402

_CODEC = CodecMorpion()


def _enveloppe(operation: str, ok: bool, **champs: Any) -> dict:
    out = {"schema": "drave.morpio
… [4063 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -c \"\nfrom tools.interactions import natif_multisurface as N\nm=N.mesurer()\nimport json\nprint(json.dumps({k:m[k] for k in ('ab','phi_invariant_format','phi_total','refus','classique_gagne_partout')}, indent=1))\nprint … [150 caractères tronqués]`

  ```
{
 "ab": [
  {
   "tache": "N1 format (surface\u2192format)",
   "n": 24,
   "classique": 1.0,
   "neuronal": 1.0,
   "gagnant": "classique",
   "verdict": "n\u00e9gatif \u00e9crit : le classique reste"
  },
  {
   "tache": "N2 classe (corps\u2192classe)",
   "n": 4,
   "classique": 1.0,
   "neuronal": 1.0,
   "gagnant": "classique",
   "verdict": "n\u00e9gatif \u00e9crit : le classique reste"
  },
  {
   "tache": "N3 politique (\u00e9tat\u2192coup)",
   "n": 10,
   "classique": 1.0,
   "neuronal": 0.4,
   "gagnant": "classique",
   "verdict": "n\u00e9gatif \u00e9crit : le classique reste"
  },
  {
   "tache": "N1 format \u2014 DRVM r\u00e9el (features top-5)",
   "n": 6,
   "classique": 1.0,
   "neuronal": 0.3333,
   "gagnant": "classique",
   "verdict": "n\u00e9gatif \u00e9crit : le classique reste"
  },
  {
   "tache": "N2 classe \u2014 DRVM r\u00e9el (features top-5)",
   "n": 2,
   "classique": 1.0,
   "neuronal": 0.5,
   "gagnant": "classique",
   "verdict": "n\u00e9gatif \u00e9crit : le classique reste"
  },
  {
   "tache": "N3 politique \u2014 DRVM r\u00e9el (features top-5)",
   "n": 2,
   "classique": 1.0,
   "neuronal": 0.5,
   "gagnant": "classique",
   "verdict": "n\u0
… [324 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nfrom tools.interactions import formats as F, corpus_interactions as C\ndocs=C.documents_formats(12)\ncorps={k:v for k,v in docs[0].items() if not k.startswith('_')}\nfor fid in F.formats_ids():\n    print('---',fid)\n  … [109 caractères tronqués]`

  ```
--- console-texte
'TITRE: Document 0 alpha\nPARAGRAPHE: alpha beta gamma delta epsilon zeta\nPARAGRAPHE: alpha beta gamma delta epsilon\nITEM: gamma\n'
--- html
'<!doctype html>\n<html lang="fr">\n<head><meta charset="utf-8"><title>Document 0 alpha</title></head>\n<body>\n<h1>Document 0 alpha</h1>\n<p>alpha beta gamma delta epsilon zeta</p>\n<p>alpha beta gamma delt'
--- json-rsn
'{"liste":["gamma"],"paragraphes":["alpha beta gamma delta epsilon zeta","alpha beta gamma delta epsilon"],"titre":"Document 0 alpha","type":"document"}\n'
--- markdown
'# Document 0 alpha\n\n> alpha beta gamma delta epsilon zeta\n\n> alpha beta gamma delta epsilon\n\n- gamma\n'
--- xml
'<?xml version="1.0" encoding="utf-8"?>\n<document><titre>Document 0 alpha</titre><paragraphes><p>alpha beta gamma delta epsilon zeta</p><p>alpha beta gamma delta epsilon</p></paragraphes><liste><item>g'
--- csv
'type,valeur\nTITRE,Document 0 alpha\nPARAGRAPHE,alpha beta gamma delta epsilon zeta\nPARAGRAPHE,alpha beta gamma delta epsilon\nITEM,gamma\n'
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -c \"\nfrom tools.interactions.natif_multisurface import _positions_morpion\nimport json\np=_positions_morpion(40, seed=3)\nprint(len(p), len({json.dumps(e,sort_keys=True) for e,_ in p}))\nprint([c for _,c in p[:15]])\n\ … [54 caractères tronqués]`

  ```
40 34
[0, 0, 0, 6, 2, 2, 0, 6, 2, 2, 0, 4, 7, 0, 0]
[stderr]

real	0m8,414s
user	0m8,360s
sys	0m0,052s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -c \"\nfrom tools.interactions.natif_multisurface import _positions_morpion\np=_positions_morpion(8, seed=3)\nprint(len(p))\n\"", "description": "Time small morpion position generation"}`

  ```
8
[stderr]

real	0m2,181s
user	0m2,141s
sys	0m0,040s
  ```

### 🤖 Assistant

⏵ Écriture du modèle MLP numpy et des ports drave-n0

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/drave_n0.py", "content": "#!/usr/bin/env python3\n\"\"\"drave_n0.py — I09 : `drave-n0`, petit modèle numpy entraîné (MLP 1 couche cachée tanh + softmax).\n\nSans torch : initialisation seedée, Adam déterministe plein l … [26445 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/drave_n0.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/interactions/drave_n0.py')\ns=p.read_text()\ns=s.replace('''    def predire(self, surface: str) -> str:\n        if not isinstance(surface, str):\n            raise Refus(\"PORT … [3882 caractères tronqués]`

  ```
N1 format — drave-n0 (MLP numpy) : classique 1.0 vs drave-n0 1.0 → classique
  N2 classe — drave-n0 (MLP numpy) : classique 1.0 vs drave-n0 1.0 → classique
  N3 politique — drave-n0 (MLP numpy) : classique 1.0 vs drave-n0 0.1667 → classique
  φ invariant 12/12 · déterminisme True · écrit : /tmp/drave_n0_test.json
ab [{'tache': 'N1 format — drave-n0 (MLP numpy)', 'n': 12, 'classique': 1.0, 'neuronal': 1.0, 'gagnant': 'classique', 'verdict': 'négatif écrit : le classique reste'}, {'tache': 'N2 classe — drave-n0 (MLP numpy)', 'n': 2, 'classique': 1.0, 'neuronal': 1.0, 'gagnant': 'classique', 'verdict': 'négatif écrit : le classique reste'}, {'tache': 'N3 politique — drave-n0 (MLP numpy)', 'n': 6, 'classique': 1.0, 'neuronal': 0.1667, 'gagnant': 'classique', 'verdict': 'négatif écrit : le classique reste'}]
tailles {'N1': {'n_train': 48, 'n_dev': 12, 'n_test': 12, 'dim_entree': 45, 'n_classes': 6, 'epochs': 99}, 'N2': {'n_train': 8, 'n_dev': 2, 'n_test': 2, 'dim_entree': 25, 'n_classes': 2, 'phi_dim': 16, 'epochs': 50}, 'N3': {'n_train': 22, 'n_dev': 6, 'n_test': 6, 'dim_entree': 27, 'n_classes': 9, 'epochs': 40}}
scores {'N1': (1.0, 1.0), 'N2': (1.0, 1.0), 'N3': (0.1667, 0.1667)}
phi 
… [1237 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Intégration minimale de la section drave_n0 dans mesurer()

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/interactions/natif_multisurface.py')\ns=p.read_text()\nold='from tools.interactions import formats as F  # noqa: E402\\n'\nnew='from tools.interactions import drave_n0 as D0  #  … [2356 caractères tronqués]`

  ```
N1 format — drave-n0 (MLP numpy) : classique 1.0 vs drave-n0 1.0 → classique
  N2 classe — drave-n0 (MLP numpy) : classique 1.0 vs drave-n0 1.0 → classique
  N3 politique — drave-n0 (MLP numpy) : classique 1.0 vs drave-n0 0.1667 → classique
  φ invariant 12/12 · déterminisme True · écrit : reports/i09-drave-n0.json
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 - <<'PY'\nfrom tools.cas_usage import morpion as MO\nimport json, random\nbase = MO.lire(\".../.../...\")[\"etat\"]\nrng = random.Random(5)\npos=[]\nfor g in range(12):\n    etat=base\n    for _ in range((g % 4)+1):\n    … [538 caractères tronqués]`

  ```
12 12
[stderr]

real	0m2,312s
user	0m2,292s
sys	0m0,019s
  ```

### 🤖 Assistant

⏵ Écriture des tests rapides drave-n0

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_i09_drave_n0.py", "content": "#!/usr/bin/env python3\n\"\"\"test_i09_drave_n0.py — I09 : modèle numpy drave-n0, ports N1/N2/N3, A/B et contrôles.\"\"\"\nfrom __future__ import annotations\n\nimport json\nimp … [5954 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_i09_drave_n0.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des tests i09 drave-n0 avec chronométrage

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m unittest tools.tests.interactions.test_i09_drave_n0 -v", "description": "Run drave-n0 unit tests with timing"}`

  ```
[stderr]
test_controles_negatifs_chutent (tools.tests.interactions.test_i09_drave_n0.TestDraveN0.test_controles_negatifs_chutent) ... ok
test_mesure_ab_tailles_et_controles (tools.tests.interactions.test_i09_drave_n0.TestDraveN0.test_mesure_ab_tailles_et_controles) ... ok
test_modele_mlp_numpy_deterministe (tools.tests.interactions.test_i09_drave_n0.TestDraveN0.test_modele_mlp_numpy_deterministe) ... ok
test_phi_et_refus_des_ports (tools.tests.interactions.test_i09_drave_n0.TestDraveN0.test_phi_et_refus_des_ports) ... ok

----------------------------------------------------------------------
Ran 4 tests in 2.357s

OK

real	0m2,594s
user	0m2,558s
sys	0m0,036s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nm=json.load(open('reports/i09-drave-n0.json'))\nprint(json.dumps({k:m[k] for k in ('architecture','split','tailles','scores','ab','classique_gagne_partout','phi_invariant_format','phi_total','formats_ve … [312 caractères tronqués]`

  ```
{
 "architecture": {
  "type": "MLP",
  "couche_cachee": "tanh",
  "sortie": "softmax",
  "hidden": 16,
  "optimiseur": "adam",
  "lr": 0.05,
  "l2": 0.0001,
  "epochs_max": 250,
  "patience": 25,
  "init": "seedee (numpy)",
  "early_stop": "dev, meilleur poids restaure",
  "numpy": true,
  "torch": false
 },
 "split": {
  "train": 8,
  "dev": 2,
  "test": 2,
  "stratifie": true,
  "documents_disjoints": true,
  "fuite": {
   "surfaces_train_test": 0,
   "corps_train_test": 0,
   "etats_train_test": 0
  }
 },
 "tailles": {
  "N1": {
   "n_train": 48,
   "n_dev": 12,
   "n_test": 12,
   "dim_entree": 45,
   "n_classes": 6,
   "epochs": 99
  },
  "N2": {
   "n_train": 8,
   "n_dev": 2,
   "n_test": 2,
   "dim_entree": 25,
   "n_classes": 2,
   "phi_dim": 16,
   "epochs": 50
  },
  "N3": {
   "n_train": 22,
   "n_dev": 6,
   "n_test": 6,
   "dim_entree": 27,
   "n_classes": 9,
   "epochs": 40
  }
 },
 "scores": {
  "N1": {
   "n": 12,
   "exactitude": 1.0,
   "recall_macro": 1.0,
   "recall": {
    "console-texte": 1.0,
    "csv": 1.0,
    "html": 1.0,
    "json-rsn": 1.0,
    "markdown": 1.0,
    "xml": 1.0
   }
  },
  "N2": {
   "n": 2,
   "exactitude": 1.0,
   "recall_macro": 1.0,

… [2010 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche rapport i09 drave-n0

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i09-drave-n0.md", "content": "# I09 / A301b — `drave-n0` : petit modèle numpy entraîné (MLP 1 couche cachée)\n\n**Résultat mesuré** (JSON : [`reports/i09-drave-n0.json`](i09-drave-n0.json), section\n`drave_n0` de `natif_m … [3999 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i09-drave-n0.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification des deux suites de tests demandées

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m unittest tools.tests.interactions.test_i09_drave_n0 tools.tests.interactions.test_natif_multisurface", "description": "Run both requested unittest suites", "timeoutMs": 180000}`

  ```
[stderr]
......
----------------------------------------------------------------------
Ran 6 tests in 54.933s

OK

real	0m55,180s
user	0m54,158s
sys	0m0,976s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && git diff --stat && python3 -c \"\nimport json\nm=json.load(open('reports/i09-drave-n0.json'))\nprint('json ok', m['schema'], len(m['ab']))\n\"", "description": "Check git status and JSON validity"}`

  ```
M AGENTS.md
 M docs/README.md
 M docs/methode/ressources.md
 M docs/theorie/carte.md
 M drave-core/src/drvm.rs
 M drave-core/src/rsn_blocs.rs
 M journal/sessions/164252ea-4a61-4d01-963c-1df3e7ac16eb/rapport.md
 M journal/sessions/21d7e728-e57e-4409-b078-eb6cff2243cf/rapport.md
 M journal/sessions/2468e2d5-6f62-431c-996f-09b0e1e24108/digest.md
 M journal/sessions/2468e2d5-6f62-431c-996f-09b0e1e24108/rapport.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/977989e2-c2f7-4e05-b77e-11e6678e8d35/digest.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/c60e5e33-08b7-4694-a05b-66ab729c03ce/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-3.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M journal/sessions/ece498cf-8e90-4e30-945c-a81260470467/digest.md
 M reports/INDEX.md
 M tools/drvm.py
 M tools/drvm_infere.py
 M tools/interactions/natif_multisurface.py
 M tools/modele_natif_3niveaux.py
 M tools/porte-n2.sh
 M tools/porte_n2.py
 M tools/rsn_blocs.py
?? journ
… [3220 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Exécution de la porte natif multisurfaces complète

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time bash tools/porte-natif-multisurface.sh", "description": "Run the natif multisurface gate script", "timeoutMs": 240000}`

  ```
=== PORTE I09 — NATIF MULTI-SURFACES (A/B) ===
  ✅ tests Ran 2 tests
  ✅ porte natif multi-surfaces (partielle) : ports N1/N2/N3, domaine D, A/B négatif écrit, φ invariant 12/12
✅ porte natif multi-surfaces verte (partielle)
[stderr]

real	1m44,469s
user	1m42,142s
sys	0m2,310s
  ```

### 🤖 Assistant

⏵ Contrôle du diff et envoi du compte rendu au parent

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff -- tools/interactions/natif_multisurface.py && wc -l tools/interactions/drave_n0.py tools/tests/interactions/test_i09_drave_n0.py reports/rapport-i09-drave-n0.md reports/i09-drave-n0.json && python3 -c \"import json; t=open( … [172 caractères tronqués]`

  ```
diff --git a/tools/interactions/natif_multisurface.py b/tools/interactions/natif_multisurface.py
index 3ce43d8de..c04264f07 100644
--- a/tools/interactions/natif_multisurface.py
+++ b/tools/interactions/natif_multisurface.py
@@ -36,6 +36,7 @@ if str(RACINE) not in sys.path:
 
 import numpy as np  # noqa: E402
 
+from tools.interactions import drave_n0 as D0  # noqa: E402
 from tools.interactions import formats as F  # noqa: E402
 from tools.interactions.commun import Refus  # noqa: E402
 from tools.interactions.corpus_interactions import documents_formats  # noqa: E402
@@ -487,6 +488,7 @@ def mesurer() -> dict:
         except Refus as exc:
             drvm_info["blocage"] = exc.code
             drvm_info["message"] = exc.message
+    drave_n0_section = D0.mesurer(positions=positions)
     return {
         "schema": "drave.mesure.natifs_multisurfaces",
         "version": 1,
@@ -501,6 +503,7 @@ def mesurer() -> dict:
         "phi_invariant_format": phi_ok, "phi_total": len(docs),
         "refus": refus_cas,
         "classique_gagne_partout": all(x["gagnant"] == "classique" for x in [ab1, ab2, ab3] + drvm_ab),
+        "drave_n0": drave_n0_section,
     }
 
 
@@ -529,6 +532,18
… [1716 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib, inspect, sys\nsys.path.insert(0,'.')\nfrom tools.interactions import drave_n0 as D0\np=pathlib.Path('tools/interactions/drave_n0.py')\ns=p.read_text()\nstart=s.index('class MLP:')\nend=s.index('\\n\\ … [569 caractères tronqués]`

  ```
MLP lines 103
----------------------------------------------------------------------
Ran 4 tests in 2.368s

OK
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "Mission A301b terminée (aucun commit ; seuls 5 fichiers touchés : tools/interactions/drave_n0.py, tools/interactions/natif_multisurface.py (+17 lignes intégration, DRVM intact), tools/tests/interactions/test_i09_drave_n0.py, reports/ra … [1471 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Compte rendu final de la mission A301b

- Fichiers : `tools/interactions/drave_n0.py` (MLP numpy tanh 16 + softmax, Adam déterministe, L2, early stop dev, 103 lignes, sans torch), `tools/interactions/natif_multisurface.py` (intégration +17 lignes, bloc DRVM intact), `tools/tests/interactions/test_i09_drave_n0.py`, `reports/rapport-i09-drave-n0.md`, `reports/i09-drave-n0.json` (JSON strict, sans NaN). Aucun commit, aucun autre fichier touché.
- A/B classique vs MLP : N1 1,0000 vs 1,0000 (égalité, négatif écrit), N2 1,0000 vs 1,0000 (égalité), N3 minimax 1,0000 vs MLP 0,1667 (négatif net) ; `classique_gagne_partout=true`.
- Dispositif : split docs disjoint stratifié 8/2/2, N1 48/12/12, N2 8/2/2, N3 22/6/6 ; fuite train/test = 0 ; φ invariant 12/12 docs × 6 formats ; déterminisme 2 fits OK ; refus 5/5.
- Contrôles négatifs : N1 1,0→0,25 (permuté, chute 0,75), 0,1667 (corpus permuté), 0,1667 (unigramme) ; N2 1,0→0,0 (permuté), 0,5 (corpus permuté/unigramme) ; N3 modèle déjà au hasard 0,1667, contrôles 0,1667–0,3333 (n=6, bruit, négatif assumé).
- Vérifs : `test_i09_drave_n0` 4 tests ~2,4 s ; les deux suites 6 tests OK en 55,2 s ; `porte-natif-multisurface.sh` verte en 1m44.
- Limites : torch absent, tête hors DRVM, B13/T15 absents, corpus jouet et tests très petits (N2 2 docs, N3 6 positions), φ invariant par construction.
- Écarts : un seul seed, exactitudes N1/N2 fragiles, N3 MLP sous-déterminé ; aucun autre fichier modifié.

