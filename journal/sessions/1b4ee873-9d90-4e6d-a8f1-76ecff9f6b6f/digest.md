# Session DSH — relecture

- identifiant : `1b4ee873-9d90-4e6d-a8f1-76ecff9f6b6f`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 22:26:22
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 60 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. CPU uniquement (GPU occupés).

OBJECTIF (suite R31) : le SFT R31 800 pas sur `work/r31-jeux-difficiles/` est négatif (test 1/24, contrôles 5/72) et le rapport de préparation signalait que `maxlen 2048` **tronque 46/96 prompts train et 12/24 test** (entrées gist+région trop longues en octets). Construire une variante **R31 courte** : `tools/r31_jeux_courts.py` réutilise par import `tools/r31_jeux.py`/`tools/r31_jeux_bornes.py`/`tools/r31_jeux_difficiles.py` (inspecte `grep -n 'def \\|add_argument'`, extraits ciblés ; ne les modifie pas) pour produire `work/r31-jeux-courts/{train,val,test,controles_negatifs}.jsonl` avec les mêmes 36 documents/splits (ou justifiés) et les 4 instructions, mais **`entree` = gist seul** (phrase du fait ±1 phrase, sans région compagnonne) + question d'origine, de sorte que **100 % des prompts tiennent sous 1 024 octets** (mesure max/ moyenne, tronque si nécessaire à frontière de phrase) ; conserve réponse/citation/section, contrôles closed_book/wrong_gist, partage par document, fuite 0, doublon 0 ; mesure le baseline classique existant (`tools/r31_baseline.py` paramétrable, sans le modifier) sur test + contrôles ; pré-enregistre les critères de contrôle avant génération dans `work/r31-jeux-courts/preregistrement.md` ; JSON strict + test léger. Si le gist seul ne permet pas de garder la citation ou le refus, nomme-le et adapte la convention (section 2 du fait, etc.) sans inventer de résultat modèle. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/r31_jeux_courts.py`, `tools/tests/test_r31_jeux_courts.py`, `reports/rapport-r31-jeux-courts.md`, `reports/r31-jeux-courts.json`, `work/r31-jeux-courts/`.

LIVRABLE : outil + test(s) verts + fiche verdict/prépa (10 premières lignes : chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux) + JSON strict. Termine par le rapport de 10 lignes (précédé de ⏵) :
1. fait — chiffre ; 2. fichiers — chemins ; 3. mesure — commande + résultat ; 4. contrôle négatif — ce qui échoue ; 5. ce qui pourrait le rendre faux ; 6. limites — non testé ; 7. prochaine action ; 8. diff d'état — ligne pour en-cours (≤ 60 mots) ; 9. commit — aucun ; 10. blocage — nommé ou aucun.
Your parent agent id is "40e0ebff-e131-4bc9-8561-8c483e28d8b8". Before you finish, send your result to that agent with send_message({ agent_id: "40e0ebff-e131-4bc9-8561-8c483e28d8b8", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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
   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R… / I…). *Sans contrôle négatif, ce n'est pas un
   résultat.* → [`docs/methode/resultats.md`](docs/methode/resultats.md)
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
   tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   [`docs/methode/portes.md`](docs/methode/portes.md)
4. **La revue de documentation** avant chaque commit de clôture : `python3 tools/revue_documentation.py` (et
   `bash tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale. → [`docs/methode/rangement.md`](docs/methode/rangement.md)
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

⏵ Inspection des outils R31 et des données existantes

- **bash** `{"command": "ls -la tools/r31_jeux*.py tools/r31_baseline.py 2>/dev/null; echo '---'; ls -la work/r31-jeux-difficiles/ 2>/dev/null | head -40", "description": "Lister outils R31 et dossier de données"}`

  ```
-rw-------. 1 stephane stephane 19713 18 déc 19:38 tools/r31_baseline.py
-rw-------. 1 stephane stephane 22717 18 déc 19:25 tools/r31_jeux_bornes.py
-rw-------. 1 stephane stephane  8879 18 déc 20:15 tools/r31_jeux_difficiles.py
-rw-r--r--. 1 stephane stephane 22262 18 déc 19:08 tools/r31_jeux.py
---
total 580
drwxr-xr-x. 1 stephane stephane    160 18 déc 20:15 .
drwxr-xr-x. 1 stephane stephane   9072 18 déc 21:55 ..
drwxr-xr-x. 1 stephane stephane    170 18 déc 20:15 baseline
-rw-r--r--. 1 stephane stephane 140309 18 déc 20:15 controles_negatifs.jsonl
-rw-------. 1 stephane stephane   7893 18 déc 20:14 preregistrement.md
-rw-r--r--. 1 stephane stephane  76948 18 déc 20:15 test.jsonl
-rw-r--r--. 1 stephane stephane 285644 18 déc 20:15 train.jsonl
-rw-r--r--. 1 stephane stephane  75474 18 déc 20:15 val.jsonl
  ```

- **bash** `{"command": "grep -n '^def \\|^class \\|add_argument' tools/r31_jeux.py tools/r31_jeux_bornes.py tools/r31_jeux_difficiles.py tools/r31_baseline.py", "description": "Lister fonctions et arguments des outils R31"}`

  ```
tools/r31_jeux.py:74:def hache(texte: str) -> str:
tools/r31_jeux.py:78:def texte_document(sections: list[str]) -> str:
tools/r31_jeux.py:84:def gist_extractif(doc: dict, max_chars: int = 900) -> str:
tools/r31_jeux.py:94:def code_unique(rng: random.Random, vus: set[str]) -> str:
tools/r31_jeux.py:102:def nom_unique(rng: random.Random, interdits: set[str], textes: list[str]) -> str:
tools/r31_jeux.py:113:def construire_document(paras: list[str], i: int, rng: random.Random, pps: int,
tools/r31_jeux.py:161:def instruction_pour(tache: str, nom: str) -> str:
tools/r31_jeux.py:165:def question_doc(doc: dict) -> str:
tools/r31_jeux.py:169:def construire_exemples(doc: dict) -> list[dict]:
tools/r31_jeux.py:220:def construire_negatifs(docs: list[dict]) -> list[dict]:
tools/r31_jeux.py:258:def generer(corpus: str | pathlib.Path = CORPUS_DEFAUT, documents: int = 36,
tools/r31_jeux.py:313:def mesurer(docs: list[dict], exemples: list[dict], negatifs: list[dict]) -> dict:
tools/r31_jeux.py:443:def _jsonl(lignes: list[dict]) -> str:
tools/r31_jeux.py:449:def ecrire_sorties(resultat: dict, dossier: str | pathlib.Path = SORTIE_DEFAUT,
tools/r31_jeux.py:486:def main(argv: list[str] | None = None) -
… [6790 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,60p' tools/r31_jeux_difficiles.py", "description": "Lire début de r31_jeux_difficiles.py"}`

  ```
"""Variante difficile des jeux R31 bornés — transformation déterministe CPU.

Lit en streaming les JSONL de `work/r31-jeux-bornes/` et écrit ceux de
`work/r31-jeux-difficiles/` en cassant l'appariement de surface : questions
paraphrasées sans nommer la maison (section ou pronom « elle » avec antécédent),
distracteur de code dans le contexte borné, formats de code variés dans les
distracteurs ; réponse, citation et partition par document conservées.
Le pré-enregistrement `work/r31-jeux-difficiles/preregistrement.md` doit exister
avant toute génération. Aucun fichier source modifié.
"""
from __future__ import annotations

import argparse
import json
import pathlib

RACINE = pathlib.Path(__file__).resolve().parents[1]
SOURCE_DEFAUT = RACINE / "work" / "r31-jeux-bornes"
SORTIE_DEFAUT = RACINE / "work" / "r31-jeux-difficiles"
PREREG = SORTIE_DEFAUT / "preregistrement.md"
NOMS = ("train", "val", "test", "controles_negatifs")

import re  # noqa: E402

RE_MAISON = re.compile(r"\bmaison\s+([^\W\d_][\w'’\-]*)")
RE_FAIT_MAISON = re.compile(r"Le sceau de la maison ([^\W\d_][\w'’\-]*) porte le code")
RE_SECTION = re.compile(r"(?m)^Section\s+(\d+)\.\s*")

INSTR_REPONDRE = (
    "Réponds brièveme
… [1023 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '61,125p' tools/r31_jeux_difficiles.py; echo '---'; sed -n '126,200p' tools/r31_jeux_difficiles.py", "description": "Lire suite de r31_jeux_difficiles.py"}`

  ```
r = n % 4
    if r == 0:
        return f"La clé de la maison Ombrel porte le code ZZ-{code}."
    if r == 1:
        return f"Un coffret de la maison Riveline porte le code zz {code}."
    if r == 2:
        return f"Un billet égaré mentionne le code ZZ{code}."
    return f"Le registre de la maison Sylvane indique le code zz-{code}."


def ajouter_contexte(entree: str, addition: str) -> str:
    if "Gist :" not in entree:
        raise ValueError("contexte absent")
    q_idx = entree.index("Question :")
    g_idx = entree.index("Gist :") + len("Gist :")
    contexte = entree[g_idx:q_idx]
    bornes = list(RE_SECTION.finditer(contexte))
    if not bornes:
        raise ValueError("sections absentes")
    fin = bornes[1].start() if len(bornes) > 1 else len(contexte)
    brut = contexte[bornes[0].end():fin]
    pos = g_idx + bornes[0].end() + len(brut.rstrip())
    return entree[:pos] + " " + addition + entree[pos:]


def remplacer_question(entree: str, nouvelle: str) -> str:
    idx = entree.index("Question :")
    return entree[:idx] + "Question : " + nouvelle


def textes_tache(tache: str, pronom: bool, n_section: int) -> tuple[str, str]:
    """Retourne (question, instruction) pa
… [5354 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/r31-jeux-difficiles/baseline/; echo '---'; head -c 1200 work/r31-jeux-difficiles/test.jsonl; echo; echo '---'; head -n 1 work/r31-jeux-difficiles/test.jsonl | python3 -c \"import sys,json; d=json.load(sys.stdin); print(list(d.keys())); [print(k, repr(v)[:300]) for k,v in d.i … [70 caractères tronqués]`

  ```
total 48
drwxr-xr-x. 1 stephane stephane   170 18 déc 20:15 .
drwxr-xr-x. 1 stephane stephane   160 18 déc 20:15 ..
-rw-r--r--. 1 stephane stephane 14704 18 déc 20:15 predictions_ablations.jsonl
-rw-r--r--. 1 stephane stephane 20512 18 déc 20:15 predictions_controles_negatifs.jsonl
-rw-r--r--. 1 stephane stephane  6632 18 déc 20:15 predictions_test.jsonl
---
{"id": "doc000-repondre", "tache": "repondre", "instruction": "Réponds brièvement à la question en t'appuyant uniquement sur le document. Termine ta réponse par « (section N) » où N est le numéro de la section contenant l'information. Si l'information n'est pas dans le document, écris exactement « inconnu ».", "entree": "Gist :\n\nSection 1. [L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par des parodies de sa composition quelques parodies de morceaux de poésie anglais, qui n'avaient de valeur que pour des enfants anglais; et aussi, de ce qu'il a su donner en jeux de mots français les équivalents des jeux de mots anglais, dont la traduction n'était pas possible.]\n\nNotre barque glisse sur l'onde Que dorent de brûlants rayons; Sa marche lente et vagabonde Témoigne que des bras mignon
… [1757 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,75p' tools/r31_jeux.py", "description": "Lire constantes de r31_jeux.py"}`

  ```
#!/usr/bin/env python3
"""r31_jeux.py — R3.1 étape 1 : jeux de restitution SFT (répondre, résumer, extraire, refuser).

Construit des documents synthétiques français multi-sections à partir de paragraphes réels
du corpus, avec un fait planté (code unique), des distracteurs (dont quasi-appariements),
un partage strict par document train/val/test, et des contrôles négatifs marqués
(closed-book et wrong-gist) qui doivent échouer par construction.

Réutilise par import tools/r21_gist.py (paragraphes, inserer_au_milieu, code) sans le modifier.
Sorties : work/r31-jeux/{train,val,test,controles_negatifs}.jsonl + reports/r31-jeux.json strict.

Usage :
  python3 tools/r31_jeux.py --documents 36 --val 6 --test 6
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import pathlib
import random
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
OUTILS = RACINE / "tools"
if str(OUTILS) not in sys.path:
    sys.path.insert(0, str(OUTILS))

import r21_gist as r21  # noqa: E402  (réutilisation par import, sans modification)

CORPUS_DEFAUT = RACINE / "data" / "corpus_fr_litterature.txt"
SORTIE_DEFAUT = RACINE / "work" /
… [1870 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '76,160p' tools/r31_jeux.py", "description": "Lire fonctions gist/document de r31_jeux.py"}`

  ```
def texte_document(sections: list[str]) -> str:
    return "Document :\n\n" + "\n\n".join(
        f"Section {k + 1}. {s}" for k, s in enumerate(sections)
    )


def gist_extractif(doc: dict, max_chars: int = 900) -> str:
    """Gist extractif de la section du fait : phrase du fait ± 1 (adapté de r21_gist)."""
    sec = doc["sections"][doc["section_fait"] - 1]
    phrases = re.split(r"(?<=[.!?])\s+", sec)
    idx = next((j for j, p in enumerate(phrases) if doc["fait"] in p), None)
    if idx is None:
        return sec[:max_chars]
    return " ".join(phrases[max(0, idx - 1):idx + 2])[:max_chars]


def code_unique(rng: random.Random, vus: set[str]) -> str:
    while True:
        c = r21.code(rng)
        if c not in vus:
            vus.add(c)
            return c


def nom_unique(rng: random.Random, interdits: set[str], textes: list[str]) -> str:
    for _ in range(1000):
        nom = rng.choice(NOMS)
        if nom in interdits:
            continue
        if any(nom.lower() in t.lower() for t in textes):
            continue
        return nom
    raise RuntimeError("impossible de trouver un nom unique dans le corpus")


def construire_document(paras: list[str], i: int, rng: 
… [2177 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '161,260p' tools/r31_jeux.py", "description": "Lire exemples/negatifs de r31_jeux.py"}`

  ```
def instruction_pour(tache: str, nom: str) -> str:
    return INSTRUCTIONS[tache].replace("la maison demandée", f"la maison {nom}")


def question_doc(doc: dict) -> str:
    return f"Quel est le code du sceau de la maison {doc['nom']} ?"


def construire_exemples(doc: dict) -> list[dict]:
    nom = doc["nom"]
    fait = doc["fait"]
    sec = doc["section_fait"]
    citation = f"(section {sec})"
    doc_texte = texte_document(doc["sections"])
    gist = gist_extractif(doc)
    q_code = question_doc(doc)
    base = {
        "doc_id": doc["id"], "source_hash": doc["source_hash"], "split": doc["split"],
        "gist": gist, "section_fait": sec, "controle_negatif": None,
    }

    def exemple(tache: str, question: str, question_entree: str, sortie: str,
                citation_ex: str, code_attendu: str | None) -> dict:
        e = {
            "id": f"{doc['id']}-{tache}", "tache": tache,
            "instruction": instruction_pour(tache, nom),
            "entree": f"{doc_texte}\n\nQuestion : {question_entree}",
            "sortie": sortie, "citation": citation_ex,
            **base, "question": question, "code_attendu": code_attendu,
        }
        return {k: e[k] for k in 
… [3197 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,140p' tools/r31_jeux_bornes.py", "description": "Lire début r31_jeux_bornes.py"}`

  ```
#!/usr/bin/env python3
"""r31_jeux_bornes.py — R3.1 étape 1b : variante bornée des jeux de restitution SFT.

Mêmes documents et splits que `tools/r31_jeux.py` (régénérés à l'identique par import de
`r31.generer` avec la même graine), mêmes 4 instructions et mêmes sorties, mais l'entrée
n'est plus le document entier : c'est un contexte borné de type gist + région :
  - gist extractif de la section du fait (phrase du fait ± 1 phrase) ;
  - région compagnonne : dernière section du document (ou section 1 si le fait est dans la
    dernière), tronquée à la frontière de phrase pour tenir dans le budget de jetons ;
  - question d'origine (même texte que R31).
Les contrôles négatifs closed-book et wrong-gist sont conservés (le wrong-gist utilise
l'entrée bornée d'un autre document du même split).

Les critères de contrôle sont PRÉ-ENREGISTRÉS dans `CRITERES_PRE_ENREGISTRES` (ci-dessous),
gelés avant l'exécution, et le JSON écrit contient leur empreinte SHA-256 et le verdict.

Réutilise par import `tools/r31_jeux.py` (lui-même réutilise `tools/r21_gist.py`) sans les
modifier. Sorties : work/r31-jeux-bornes/{train,val,test,controles_negatifs}.jsonl +
reports/r31-jeux-bornes.json strict (sans
… [4418 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' work/r31-jeux-difficiles/preregistrement.md", "description": "Lire pré-enregistrement difficile"}`

  ```
# Pré-enregistrement — variante difficile des jeux R31 bornés

Date : 2026-12-18. Écrit avant toute génération de `work/r31-jeux-difficiles/{train,val,test,controles_negatifs}.jsonl`.
Source unique : `work/r31-jeux-bornes/{train,val,test,controles_negatifs}.jsonl` (lecture ligne par ligne, aucun fichier source modifié).

## Hypothèse et critère d'observation

Le baseline classique `tools/r31_baseline.py` obtient 24/24 sur `work/r31-jeux-bornes/test.jsonl` parce qu'il
extrait la maison cible par regex `maison X` dans `instruction`/`question`, puis retrouve la phrase exacte
« Le sceau de la maison X porte le code XX-999. » dans le contexte. En retirant le nom de la maison des
`instruction`/`question` non-refus (remplacé par un numéro de section ou un pronom « elle » avec antécédent
dans le contexte), le baseline doit perdre l'appariement de surface : exactitude attendue **< 24/24**, et
précisément 6/24 (repondre/resumer/extraire 0/6 chacun ; refuser 6/6 car le mode refuser renvoie « inconnu »
par construction). Les contrôles négatifs doivent rester à 72/72 « inconnu » et 0 code émis. Les ablations du
baseline (entrée fermée / entrée mélangée) sont attendues à 6/24 comme le test diffi
… [5924 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor split in ['train','val','test']:\n    rows=[json.loads(l) for l in open(f'work/r31-jeux-difficiles/{split}.jsonl')]\n    print(split, len(rows))\n    for r in rows:\n        if r['doc_id']=='doc000':\n            print(' ', r['id'], '| tache', r['tache … [457 caractères tronqués]`

  ```
train 96
val 24
test 24
  doc000-repondre | tache repondre | entree_len 2432 | q= Quel est le code du sceau de l'entité désignée par « elle » ?
   entree: "Gist :\n\nSection 1. [L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par des parodies de sa composition quelques parodies de morceaux de poésie anglais, qui n'avaient de valeur que pour des enfants anglais; et aussi, d"
  doc000-resumer | tache resumer | entree_len 2473 | q= Résume le document en une phrase courte en citant le code du sceau de l'entité désignée pa
   entree: "Gist :\n\nSection 1. [L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par des parodies de sa composition quelques parodies de morceaux de poésie anglais, qui n'avaient de valeur que pour des enfants anglais; et aussi, d"
  doc000-extraire | tache extraire | entree_len 2454 | q= Extrais le span exact qui donne le code du sceau de l'entité désignée par « elle ».
   entree: "Gist :\n\nSection 1. [L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par des parodies de sa composition quelques parodies de morceaux de poésie anglais, qui n'
… [1233 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '140,200p' tools/r31_jeux_bornes.py; echo '---'; sed -n '404,460p' tools/r31_jeux_bornes.py", "description": "Lire génération bornée et contexte"}`

  ```
def entree(region: str) -> str:
        return (prefixe + region).rstrip() + suffixe

    if compter_jetons(entree("")) > budget:
        raise ValueError(
            f"budget {budget} trop petit pour le gist + la question du document {doc['id']}"
        )
    choisie = ""
    for ph in phrases(doc["sections"][cs - 1]):
        candidate = ph if not choisie else choisie + " " + ph
        if compter_jetons(entree(candidate)) <= budget:
            choisie = candidate
        else:
            break
    if not choisie:
        ph = (phrases(doc["sections"][cs - 1]) or [""])[0]
        lo, hi = 0, len(ph)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if compter_jetons(entree(ph[:mid].rstrip())) <= budget:
                lo = mid
            else:
                hi = mid - 1
        choisie = ph[:lo].rstrip()
    return entree(choisie)


def question_de_entree(entree: str) -> str:
    marqueur = "\n\nQuestion : "
    if marqueur not in entree:
        raise ValueError("entrée R31 sans marqueur 'Question :'")
    return entree.split(marqueur, 1)[1]


def _arrondi(x: float, n: int = 1) -> float:
    return round(float(x), n)


def _stats_jetons(valeurs: lis
… [3139 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '320,405p' tools/r31_baseline.py; echo '---'; sed -n '440,470p' tools/r31_baseline.py", "description": "Lire eval et CLI de r31_baseline.py"}`

  ```
"citation_ok": r["notes"]["citation"],
            "code_emis": r["notes"]["code_emis"],
        })
        lignes.append(ligne)
    return lignes


def evaluer(test_path=TEST_DEFAUT, controles_path=CONTROLES_DEFAUT, date=DATE_DEFAUT,
            work=WORK_DEFAUT, json_path=JSON_DEFAUT):
    test = charger_jsonl(test_path)
    controles = charger_jsonl(controles_path)
    t_global, t_par_tache, t_notes = evaluer_exemples(test)
    c_global, _, c_notes = evaluer_exemples(controles)
    par_controle = {}
    for kind in ("closed_book", "wrong_gist"):
        lignes = [n for ex, n in zip(controles, c_notes)
                  if ex.get("controle_negatif") == kind]
        par_controle[kind] = _stats(lignes)
    fermes = ablation_fermee(test)
    f_global, f_par_tache, f_notes = evaluer_exemples(fermes)
    melanges, diag_melange = ablation_melangee(test)
    m_global, m_par_tache, m_notes = evaluer_exemples(melanges)
    delta_f = round(f_global["exactitude"]["taux"] - t_global["exactitude"]["taux"], 6)
    delta_m = round(m_global["exactitude"]["taux"] - t_global["exactitude"]["taux"], 6)
    controles_ok = (c_global["n"] == 72 and c_global["exactitude"]["ok"] == 72
                  
… [3866 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '313,442p' tools/r31_jeux.py", "description": "Lire mesurer de r31_jeux.py"}`

  ```
def mesurer(docs: list[dict], exemples: list[dict], negatifs: list[dict]) -> dict:
    par_split = {s: [d for d in docs if d["split"] == s] for s in SPLITS}
    ex_par_split = {s: sum(1 for e in exemples if e["split"] == s) for s in SPLITS}
    ex_par_tache = {t: sum(1 for e in exemples if e["tache"] == t) for t in TACHES}
    ex_par_split_tache = {
        s: {t: sum(1 for e in exemples if e["split"] == s and e["tache"] == t)
            for t in TACHES} for s in SPLITS
    }
    cles_lignes = [(e["instruction"], e["entree"], e["sortie"]) for e in exemples]
    couples = [(e["doc_id"], e["tache"]) for e in exemples]
    faits = [d["fait"] for d in docs]
    ids = {s: {d["id"] for d in par_split[s]} for s in SPLITS}
    hashs = {s: {d["source_hash"] for d in par_split[s]} for s in SPLITS}
    paras = {s: set().union(*(set(d["_paras_hash"]) for d in par_split[s]))
             for s in SPLITS}
    gists = {s: {hache(gist_extractif(d)) for d in par_split[s]} for s in SPLITS}
    paires = (("train", "val"), ("train", "test"), ("val", "test"))
    partages = lambda table: sum(len(table[a] & table[b]) for a, b in paires)
    codes_doc = {
        d["id"]: set(re.findall(r"\b[A-Z]{2}-\d{
… [4649 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,220p' tools/r31_baseline.py", "description": "Lire baseline prédiction et notation"}`

  ```
"""Baseline classique sans modèle sur les jeux R31 bornés (étape 1b).

Extracteur déterministe de surface (regex/lexique), sans apprentissage ni oracle caché :
il ne lit que `instruction` et `entree`, repère la maison nommée puis la phrase
« Le sceau de la maison X porte le code XX-999. » dans le contexte Gist, cite la section
où elle apparaît, et répond « inconnu » si le mode est `refuser` ou si l'élément manque.
Évalue test.jsonl et controles_negatifs.jsonl (closed-book / wrong-gist), par instruction,
avec exactitude / format / citation, plus deux ablations (entrée fermée, entrée mélangée).

Aucun GPU, aucun fichier existant modifié.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re

RACINE = pathlib.Path(__file__).resolve().parents[1]
TEST_DEFAUT = RACINE / "work" / "r31-jeux-bornes" / "test.jsonl"
CONTROLES_DEFAUT = RACINE / "work" / "r31-jeux-bornes" / "controles_negatifs.jsonl"
JSON_DEFAUT = RACINE / "reports" / "r31-baseline.json"
WORK_DEFAUT = RACINE / "work" / "r31-baseline"
DATE_DEFAUT = "2026-12-18"
TACHES = ("repondre", "resumer", "extraire", "refuser")

CRITERES_PRE_ENREGISTRES = {
    "perimetre": {
        "te
… [8000 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '221,320p' tools/r31_baseline.py", "description": "Lire baseline stats et ablations"}`

  ```
def _stats(lignes: list[dict]) -> dict:
    n = len(lignes)
    out: dict = {"n": n}
    for cle in ("exactitude", "contenu", "format", "citation"):
        ok = sum(1 for r in lignes if r["notes"][cle])
        out[cle] = {"ok": ok, "n": n, "taux": round(ok / n, 6) if n else 0.0}
    out["sorties_inconnu"] = sum(1 for r in lignes if r["pred"]["sortie"] == "inconnu")
    out["codes_emis"] = sum(1 for r in lignes if r["notes"]["code_emis"])
    out["code_cible_emis"] = sum(1 for r in lignes if r["notes"]["code_cible_emis"])
    return out


def evaluer_exemples(exemples: list[dict]) -> tuple[dict, dict, list[dict]]:
    notes = []
    for ex in exemples:
        pred = predire_exemple(ex)
        notes.append({"id": ex["id"], "tache": ex["tache"], "pred": pred,
                      "notes": noter(ex, pred)})
    global_stats = _stats(notes)
    par_tache = {t: _stats([r for r in notes if r["tache"] == t]) for t in TACHES}
    return global_stats, par_tache, notes


def fermer_entree(entree: str) -> str:
    if "Gist :" not in entree:
        return entree
    m = re.search(r"\n+\s*(Question\s*:.*)\Z", entree, re.S)
    return m.group(1).strip() if m else ""


def separer_entree(ent
… [2556 caractères tronqués]
  ```

- **bash** `{"command": "ls -la reports/r31-jeux* 2>/dev/null; echo '---'; python3 - <<'PY'\nimport json\nrows=[json.loads(l) for l in open('work/r31-jeux-difficiles/test.jsonl')]\nfor r in rows:\n    if r['doc_id']=='doc000':\n        print(r['id'], 'gist_len',len(r['gist']), 'entree_len', len(r['entree']), 's … [211 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 10175 18 déc 19:25 reports/r31-jeux-bornes.json
-rw-r--r--. 1 stephane stephane 13453 18 déc 20:15 reports/r31-jeux-difficiles.json
-rw-r--r--. 1 stephane stephane  4765 18 déc 19:08 reports/r31-jeux.json
---
doc000-repondre gist_len 913 entree_len 2380 sortie Le sceau de la maison Dorval porte le code XE-385. (section 1) citation (section 1) section 1
TAIL: 'dans une belle colère si je l\'ai fait attendre!" Alice se trouvait si malheureuse, qu\'elle était disposée à demander secours au premier venu; ainsi, quand le Lapin fut près d\'elle, elle lui dit d\'une voix humble et timide, "Je vous en prie, Monsieur--" Le Lapin tressaillit d\'épouvante, laissa tomber les gants et l\'éventail, se mit à courir à toutes jambes et disparut dans les ténèbres. Un billet égaré porte le code PE-279.\n\nQuestion : Quel est le code du sceau de l\'entité désignée par « elle » ?'
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, statistics\nfor split in ['train','val','test']:\n    rows=[json.loads(l) for l in open(f'work/r31-jeux-difficiles/{split}.jsonl')]\n    lens=[len(r['entree'].encode()) for r in rows]\n    glens=[len(r['gist'].encode()) for r in rows]\n    print(s … [713 caractères tronqués]`

  ```
train n 96 entree bytes min/max/mean 1205 2926 1900 gist bytes max 917
val n 24 entree bytes min/max/mean 1242 3087 2108 gist bytes max 480
test n 24 entree bytes min/max/mean 1414 2787 2092 gist bytes max 930
ctrl closed_book 36 bytes min/max/mean 64 72 68
ctrl wrong_gist 36 bytes min/max/mean 1162 2988 1924
GIST: "[L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par des parodies de sa composition quelques parodies de morceaux de poésie anglais, qui n'avaient de valeur que pour des enfants anglais; et aussi, de ce qu'il a su donner en jeux de mots français les équivalents des jeux de mots anglais, dont la traduction n'était pas possible.]\n\nNotre barque glisse sur l'onde Que dorent de brûlants rayons; Sa marche lente et vagabonde Témoigne que des bras mignons, Pleins d'ardeur, mais encore novices, Tout fiers de ce nouveau travail, Mènent au gré de leurs caprices Les rames et le gouvernail.. Le sceau de la maison Dorval porte le code XE-385. Soudain trois cris se font entendre, Cris funestes à la langueur Dont je ne pouvais me défendre Par ce temps chaud, qui rend rêveur. La clé de la maison Ombrel porte le code ZZ-100. Dans ce passage, «
… [360 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor p in ['reports/r31-jeux-bornes.json','reports/r31-jeux-difficiles.json']:\n    d=json.load(open(p))\n    print('===',p, 'keys',list(d.keys()))\n    print('meta', list(d.get('meta',{}).keys()))\n    print('stats keys', list(d.get('stats',{}).keys()))\n  … [174 caractères tronqués]`

  ```
=== reports/r31-jeux-bornes.json keys ['schema', 'version', 'date', 'meta', 'stats', 'fichiers', 'sortie']
meta ['corpus', 'hash_corpus', 'documents_demandes', 'val', 'test', 'sections_min', 'sections_max', 'paragraphes_par_section', 'graine', 'source_outil', 'variante', 'budget_jetons_max', 'estimateur_jetons', 'criteres_pre_enregistres_sha256']
stats keys ['documents', 'exemples', 'doublons', 'fuite', 'controle_negatif', 'refuser', 'cles', 'controles_ok', 'bornes', 'criteres']
=== reports/r31-jeux-difficiles.json keys ['schema', 'version', 'date', 'meta', 'criteres', 'test', 'controles_negatifs', 'ablations', 'verdict', 'fichiers']
meta ['outil', 'test', 'controles', 'sha256_test', 'sha256_controles', 'extracteur', 'champs_entree_extracteur', 'oracle_utilise', 'melange']
stats keys []
criteres keys ['pre_enregistres', 'sha256', 'pre_enregistres_utilises'] verdict {'criteres_ok': False, 'controles_fournis_72_inconnu_0_code': True, 'entree_fermee_baisse_stricte': False, 'entree_melangee_baisse_stricte': False}
  ```

- **bash** `{"command": "ls tools/tests/ | head -50; echo '---'; grep -rn 'r31_jeux_difficiles\\|r31_jeux_bornes' tools/tests/ | head -20", "description": "Lister tests existants et références R31"}`

  ```
cic
code
documents
interactions
linguistique
maths
__pycache__
qualifier_politique_drvm.py
qualifier_porte_bouge_drvm.py
qualifier_porte_drvm.py
qualifier_porte_fenetre_drvm.py
qualifier_porte_minute_drvm.py
qualifier_porte_mobile_drvm.py
qualifier_porte_sto_drvm.py
qualifier_porte_sto_graines.py
tableaux
test_a62_flux_int6_graine.py
test_a62_flux_int6.py
test_a62_flux_quant.py
test_a62_int4_alpha.py
test_a62_int4_calibration.py
test_a62_latence.py
test_a62_routage_appris.py
test_adaptateur_v14_mots.py
test_banc_palier1_v4.py
test_banc_performance.py
test_calibration_v14.py
test_chef_v14_serialiser.py
test_compteur_flux_hc.py
test_consignes_analogie.py
test_consignes_couverture.py
test_corpus_propre_large.py
test_empaquetage.py
test_evaluer_strict.py
test_integrer_traductions_de.py
test_modele_natif_3_niveaux_holdout.py
test_modele_natif_3_niveaux.py
test_moteur.py
test_n1_decodage_beam.py
test_n1_decodage_roles.py
test_n1_decodage_souschaines.py
test_n1_neural_adapter.py
test_n1_neural_decode.py
test_n1_neural_naturel.py
test_n1_neural_rsn.py
test_n1_surface_neutre.py
test_n1_surface.py
test_n2_plongement_probe.py
test_n2_plongement.py
test_n4_16_multiseed.py
---
tools/tests/test_
… [605 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '130,190p' work/r31-jeux-difficiles/preregistrement.md; echo '---'; sed -n '1,80p' tools/r31_jeux_bornes.py | tail -1; sed -n '194,280p' tools/r31_jeux_bornes.py", "description": "Lire fin pré-enregistrement et mesure bornée"}`

  ```
---
    return {
def mesurer_bornes(base: dict, docs: list[dict], exemples: list[dict],
                   negatifs: list[dict], budget: int,
                   criteres: dict) -> dict:
    stats = r31.mesurer(docs, exemples, negatifs)
    doc_par_id = {d["id"]: d for d in docs}
    orig_ex = {e["id"]: e for e in base["exemples"]}

    j_ex = [compter_jetons(e["entree"]) for e in exemples]
    par_tache: dict[str, list[int]] = {}
    par_split: dict[str, list[int]] = {}
    for e, j in zip(exemples, j_ex):
        par_tache.setdefault(e["tache"], []).append(j)
        par_split.setdefault(e["split"], []).append(j)
    j_neg = [compter_jetons(n["entree"]) for n in negatifs]
    par_type: dict[str, list[int]] = {}
    for n, j in zip(negatifs, j_neg):
        par_type.setdefault(n["controle_negatif"], []).append(j)
    j_doc = [compter_jetons(e["entree"]) for e in base["exemples"]]
    moyen_doc = statistics.mean(j_doc)
    reduction = 1.0 - statistics.mean(j_ex) / moyen_doc

    # partage des entrées bornées (empreintes) et codes test dans train
    entrees_split = {
        s: {hache(e["entree"]) for e in exemples if e["split"] == s}
        for s in r31.SPLITS
    }
    paires = (
… [2297 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, collections\nrows=[]\nfor s in ['train','val','test']:\n    rows += [json.loads(l) for l in open(f'work/r31-jeux-difficiles/{s}.jsonl')]\nctrls=[json.loads(l) for l in open('work/r31-jeux-difficiles/controles_negatifs.jsonl')]\nprint('unique instructions e … [502 caractères tronqués]`

  ```
unique instructions ex: 22
0 "Appuie-toi uniquement sur le document pour répondre à la question. Si l'information ne s'y trouve pas, écris exactement « inconnu »."
1 "Extrais le span exact du document qui donne le code du sceau de l'entité désignée par « elle ». Recopie-le tel quel, sans le reformuler."
2 'Extrais le span exact du document qui donne le code du sceau mentionné à la section 1. Recopie-le tel quel, sans le reformuler.'
3 'Extrais le span exact du document qui donne le code du sceau mentionné à la section 10. Recopie-le tel quel, sans le reformuler.'
4 'Extrais le span exact du document qui donne le code du sceau mentionné à la section 2. Recopie-le tel quel, sans le reformuler.'
5 'Extrais le span exact du document qui donne le code du sceau mentionné à la section 3. Recopie-le tel quel, sans le reformuler.'
6 'Extrais le span exact du document qui donne le code du sceau mentionné à la section 4. Recopie-le tel quel, sans le reformuler.'
7 'Extrais le span exact du document qui donne le code du sceau mentionné à la section 5. Recopie-le tel quel, sans le reformuler.'
8 'Extrais le span exact du document qui donne le code du sceau mentionné à la section 7. Recopie-le t
… [2612 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,180p' tools/tests/test_r31_jeux_difficiles.py", "description": "Lire test existant des difficiles"}`

  ```
"""Tests CPU (< 5 s) de tools/r31_jeux_difficiles.py : invariants, JSON strict, baseline."""
from __future__ import annotations

import json
import pathlib
import re
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import r31_baseline as rb  # noqa: E402
import r31_jeux_difficiles as jd  # noqa: E402

ATTENDU = {"train": 96, "val": 24, "test": 24, "controles_negatifs": 72}
CHAMPS_GELS = ("id", "tache", "sortie", "citation", "source_hash", "split", "doc_id",
               "section_fait", "code_attendu", "code_cible", "controle_negatif")


def charger_strict(chemin):
    lignes = []
    with open(chemin, encoding="utf-8") as f:
        for ligne in f:
            if not ligne.strip():
                continue
            lignes.append(json.loads(
                ligne, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x))))
    return lignes


def contexte(entree):
    if "Gist :" not in entree:
        return ""
    apres = entree.split("Gist :", 1)[1]
    return re.split(r"\n+\s*Question\s*:", apres, maxsplit=1)[0].strip()


class TestR31
… [4476 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '280,404p' tools/r31_jeux_bornes.py", "description": "Lire fin de mesurer_bornes"}`

  ```
memes_docs = docs_cles == base_cles

    stats["bornes"] = {
        "estimateur_jetons": ESTIMATEUR_JETONS,
        "budget_jetons_max": budget,
        "jetons": {
            "exemples": _stats_jetons(
                j_ex, {"tache:" + k: v for k, v in par_tache.items()}
                | {"split:" + k: v for k, v in par_split.items()}
            ),
            "controles_negatifs": _stats_jetons(j_neg, par_type),
            "document_entier_r31": _stats_jetons(j_doc),
            "reduction_moyenne_vs_document": _arrondi(reduction, 4),
        },
        "partage_entrees_bornes": partage_entrees,
        "codes_test_dans_train_entrees": codes_test_train,
        "gist_present": gist_present,
        "phrase_fait_presente": phrase_fait_presente,
        "citation_presente": citation_presente,
        "citation_coherente_section_fait": citation_coherente,
        "refuser_nom_absent_dans_entree": nom_absent_entree,
        "entree_plus_courte_que_document": plus_courte,
        "memes_documents_et_splits_que_r31": memes_docs,
        "memes_champs_hors_entree": memes_champs,
        "instructions_identiques": instructions_id,
        "sorties_identiques": sorties_id,
        "c
… [4723 caractères tronqués]
  ```

- **bash** `{"command": "grep -rln 'r31-jeux-difficiles\\|maxlen 2048\\|800 pas' reports/ work/ docs/ 2>/dev/null | head -30", "description": "Trouver rapports SFT R31 et maxlen"}`

  ```
[still running after 60000ms; moved to background job bash-4000]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **bash** `{"command": "ls -la work/ | grep -i r31; echo '---'; ls -la reports/ | grep -i r31", "description": "Lister dossiers et rapports R31"}`

  ```
drwxr-xr-x. 1 stephane stephane     170 18 déc 19:38 r31-baseline
drwxr-xr-x. 1 stephane stephane     108 18 déc 19:08 r31-jeux
drwxr-xr-x. 1 stephane stephane     108 18 déc 19:24 r31-jeux-bornes
drwxr-xr-x. 1 stephane stephane     160 18 déc 20:15 r31-jeux-difficiles
drwxr-xr-x. 1 stephane stephane     116 18 déc 22:01 r31-sft
---
-rw-r--r--. 1 stephane stephane   13392 18 déc 19:38 r31-baseline.json
-rw-r--r--. 1 stephane stephane   10175 18 déc 19:25 r31-jeux-bornes.json
-rw-r--r--. 1 stephane stephane   13453 18 déc 20:15 r31-jeux-difficiles.json
-rw-r--r--. 1 stephane stephane    4765 18 déc 19:08 r31-jeux.json
-rw-r--r--. 1 stephane stephane   76273 18 déc 22:23 r31-sft.json
-rw-------. 1 stephane stephane    7535 18 déc 19:40 rapport-r31-baseline.md
-rw-------. 1 stephane stephane    6627 18 déc 19:27 rapport-r31-jeux-bornes.md
-rw-------. 1 stephane stephane    5218 18 déc 20:17 rapport-r31-jeux-difficiles.md
-rw-r--r--. 1 stephane stephane    3364 18 déc 19:10 rapport-r31-jeux.md
-rw-------. 1 stephane stephane   12367 18 déc 22:28 rapport-r31-sft.md
  ```

- **bash** `{"command": "sed -n '1,60p' reports/r31-jeux-difficiles.json", "description": "Lire début rapport difficile"}`

  ```
{
  "schema": "drave.r31-baseline",
  "version": 1,
  "date": "2026-12-18",
  "meta": {
    "outil": "tools/r31_baseline.py",
    "test": "work/r31-jeux-difficiles/test.jsonl",
    "controles": "work/r31-jeux-difficiles/controles_negatifs.jsonl",
    "sha256_test": "f28ada236b94a1824a8acc7368cde52872c29e44e6a5adcd4a26b0544d1d11ea",
    "sha256_controles": "6ced0ab55069fe87eb63df258b35a35bd8f7f2e3ecae6bc12505d9dc61ac5fd7",
    "extracteur": "déterministe, surface (regex/lexique), sans apprentissage ni oracle",
    "champs_entree_extracteur": [
      "instruction",
      "entree"
    ],
    "oracle_utilise": false,
    "melange": "décalage cyclique d'un cran des contextes entre documents (ordre doc_id)"
  },
  "criteres": {
    "pre_enregistres": {
      "perimetre": {
        "test": "work/r31-jeux-bornes/test.jsonl (24 exemples, 6 documents x 4 instructions)",
        "controles": "work/r31-jeux-bornes/controles_negatifs.jsonl (72 exemples: 36 closed_book + 36 wrong_gist)"
      },
      "extracteur": "Déterministe, sans apprentissage ni oracle : n'utilise que instruction et entree ; contexte = texte après 'Gist :' et avant 'Question :' ; cible = maison nommée dans l'instruction pu
… [2277 caractères tronqués]
  ```

- **job_kill** `{"job_id": "bash-4000", "reason": "Recherche trop large, remplacée par lectures ciblées"}`

  ```
requested cancellation of job bash-4000
  ```

- **bash** `{"command": "sed -n '1,60p' reports/rapport-r31-sft.md", "description": "Lire début rapport SFT R31"}`

  ```
# Rapport — SFT natif R31 (étape 1/1b/difficile) : résultat du run GPU
- **Verdict : NÉGATIF** — SFT 800 pas : test exactitude **1/24** (4,2 %) contre critère pré-enregistré **≥ 7/24** ; baseline classique **6/24** (25 %) ; `sft_batte_baseline=false`.
- **Chiffre (contrôles négatifs)** : refus `inconnu` **5/72** (6,9 %), codes émis **2**, code cible émis **0** ; critère **72/72** non atteint, `controles_ok=false`.
- **Mesure** : `reports/r31-sft.json` (`drave.r31-sft`, date 2026-12-18), GPU CUDA, durée totale **3704,7 s** dont SFT **1068,6 s** et éval/chargements ≈ **2636,1 s** (~44 min).
- **Dispositif** : `tools/r31_sft.py`, 800 pas (lot 4, lr 1e-4, maxlen 2048, seed 1) depuis q28 non entraîné ; génération greedy, arrêt sur `\n`, max 96 octets ; éval val/test/contrôles ; pré-enregistrement `work/r31-sft/preregistrement.md`.
- **Base non entraînée q28** : test **0/24**, val **0/24**, contrôles `inconnu` **0/72**, codes émis **0**, code cible émis **0**.
- **SFT par tâche (test)** : exactitude repondre 0/6, resumer 0/6, extraire 0/6, refuser 1/6 ; format 9/24 (repondre 5/6, resumer 3/6, extraire 0/6, refuser 1/6).
- **Contrôle négatif — ce qui échoue** : 67/72 contrôles ne renvoien
… [5273 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'maxlen\\|octet\\|1024\\|2048\\|préparation\\|tronqu' reports/rapport-r31-sft.md | head -30; echo '---'; ls -la work/r31-sft/", "description": "Chercher mentions maxlen/octets dans rapport SFT"}`

  ```
5:- **Dispositif** : `tools/r31_sft.py`, 800 pas (lot 4, lr 1e-4, maxlen 2048, seed 1) depuis q28 non entraîné ; génération greedy, arrêt sur `\n`, max 96 octets ; éval val/test/contrôles ; pré-enregistrement `work/r31-sft/preregistrement.md`.
9:- **Ce qui pourrait le rendre faux** : perte effondrée (~0,0008) mais sorties hors format/tronquées ; `inconnu` réflexe (non observé ici : 5/72) ; un seul seed ; maxlen 2048 ; génération greedy.
15:- **Fichiers produits par le run** : `reports/r31-sft.json` (résultat complet), `work/r31-sft/q28-r31.pt` (checkpoint final, `work/r31-sft/q28-r31.pt`, 141 935 400 paramètres, `max_pos=2048`).
23:- **Hyperparamètres d'entraînement** : AdamW (`weight_decay=0`, `lr=1e-4`), lot 4, 800 pas, gradient clipping 1,0, `seed=1`, `maxlen=2048` borné par `max_pos=2048`, échantillonnage avec remise sur 96 exemples.
24:- **Troncature** : si prompt+cible > `maxlen`, prompt tronqué moitié tête / moitié queue avec budget `maxlen - len(cible)` ; réponses observées ≤ 105 octets.
25:- **Évaluation** : génération greedy sans échantillonnage, arrêt sur `\n` (octet 10 exclu), `max_octets=96`, lots de 16, sur `val`, `test` et `controles` ; globalement et par instruction
… [2803 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r31-sft.json'))\nprint(list(d.keys()))\nfor k,v in d.items():\n    if isinstance(v,dict): print(k, list(v.keys())[:20])\nPY", "description": "Lister clés du JSON SFT"}`

  ```
['schema', 'version', 'outil', 'date', 'format', 'parametres', 'criteres_pre_enregistres', 'checkpoint', 'base_non_entraine', 'entrainement', 'val', 'test', 'controles', 'comparaison_baseline', 'duree_s']
format ['prompt', 'cible', 'perte', 'troncature_prompt', 'arret_generation']
parametres ['init', 'train', 'val', 'test', 'controles', 'pas', 'lot', 'lr', 'maxlen', 'max_pos', 'seed', 'device', 'max_octets', 'lot_eval', 'limite', 'eval_seulement', 'parametres_modele', 'nb_paires_train', 'nb_paires_test', 'nb_controles']
criteres_pre_enregistres ['reference_baseline_classique', 'critere_sft', 'controles_negatifs', 'base_non_entraine', 'porte_r31']
base_non_entraine ['test', 'controles', 'val']
entrainement ['pas', 'lot', 'lr', 'maxlen', 'seed', 'duree_s', 'pertes']
val ['n', 'exactitude', 'contenu', 'citation', 'format', 'refus_inconnu', 'codes_emis', 'code_cible_emis', 'par_tache', 'arret_newline', 'echecs']
test ['n', 'exactitude', 'contenu', 'citation', 'format', 'refus_inconnu', 'codes_emis', 'code_cible_emis', 'par_tache', 'arret_newline', 'echecs']
controles ['n', 'exactitude', 'contenu', 'citation', 'format', 'refus_inconnu', 'codes_emis', 'code_cible_emis', 'par_tache', 'arr
… [143 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'byte\\|octet\\|maxlen\\|tronqu\\|prompt' tools/r31_sft.py | head -50; echo '---'; grep -n '46\\|12/24\\|octet\\|maxlen\\|1024' work/r31-sft/preregistrement.md | head -30", "description": "Chercher définition prompt/octets dans SFT"}`

  ```
9:Format exact (octets UTF-8, modèle en octets) :
10:  prompt = b"Q: " + instruction + b"\\n" + entree + b"\\nR:"
12:La perte est calculée uniquement sur la cible (prompt masqué à -100), y compris
13:l'espace initial et le `\\n` final qui apprend l'arrêt. `maxlen` vaut 2048 par
14:défaut (q28 a `max_pos=2048`) et ne peut pas dépasser `max_pos`. Si le prompt
15:dépasse le budget `maxlen - len(cible)`, il est tronqué en conservant la moitié
17:n'est pas tronquée pour maxlen >= 2048 (105 octets max observés).
19:Évaluation : génération greedy, arrêt sur `\\n` (octet 10 exclu de la réponse),
20:`--max-octets` 96 par défaut ; exactitude stricte, contenu (code/entité),
93:def construire_prompt(ex: dict) -> bytes:
99:def construire_cible(ex: dict) -> bytes:
103:def tronquer_prompt(prompt: bytes, budget: int) -> bytes:
104:    """Tronque un prompt en conservant moitié tête / moitié queue (octets)."""
107:    if len(prompt) <= budget:
108:        return prompt
112:        return prompt[-queue:]
113:    return prompt[:tete] + prompt[-queue:]
116:def construire_exemple(ex: dict, maxlen: int = 2048) -> tuple[list[int], int]:
117:    """Retourne (ids prompt+cible, n_q) avec ids <= maxlen ; la p
… [2511 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,60p' work/r31-sft/preregistrement.md", "description": "Lire pré-enregistrement SFT"}`

  ```
# Pré-enregistrement — SFT natif R31 (jeux bornés et difficiles)

Date : 2026-12-18. Écrit **avant tout run GPU**. Seul un dry-run CPU (2–5 pas,
2 exemples, et base q28 non entraînée sur 2 exemples) a pu être exécuté pour
valider l'outil ; aucun chiffre GPU n'est produit ici.

## Données gelées (SHA-256)

Variante difficile (cible principale de la commande GPU) :
- `work/r31-jeux-difficiles/train.jsonl` (96) — `af22193ed6e8a3f329368f8795e2adb3b9b40641c5ae0104964c02f25ab8c0ee`
- `work/r31-jeux-difficiles/val.jsonl` (24) — `9065642babed25274e26809a37cee4d56dc601487fa364f17f116418bf978daf`
- `work/r31-jeux-difficiles/test.jsonl` (24) — `f28ada236b94a1824a8acc7368cde52872c29e44e6a5adcd4a26b0544d1d11ea`
- `work/r31-jeux-difficiles/controles_negatifs.jsonl` (72) — `6ced0ab55069fe87eb63df258b35a35bd8f7f2e3ecae6bc12505d9dc61ac5fd7`

Variante bornée (disponible via `--train/--val/--test/--controles`) :
- `work/r31-jeux-bornes/{train,val,test,controles_negatifs}.jsonl` (96/24/24/72),
  hashes SHA-256 : `5dd825ef…15060`, `174e8d84…e160d`, `6f682cd7…1e3cb`,
  `304b58c8…72967`.

Champs lus : `instruction`, `entree`, `sortie` (ou `cible`), `citation`, `split`
(et `tache`, `code_attendu`, `code_c
… [2532 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r31-sft.json'))\nprint('format:', json.dumps(d['format'], ensure_ascii=False, indent=1)[:1500])\nprint('parametres:', {k:d['parametres'][k] for k in ('train','val','test','controles','maxlen','max_pos')})\nPY", "description": "Lir … [36 caractères tronqués]`

  ```
format: {
 "prompt": "Q: <instruction>\\n<entree>\\nR:",
 "cible": " <sortie>\\n",
 "perte": "uniquement sur la cible (prompt masque a -100)",
 "troncature_prompt": "moitie tete + moitie queue si prompt+cible > maxlen",
 "arret_generation": "greedy, arret sur \\n (octet 10 exclu)"
}
parametres: {'train': 'work/r31-jeux-difficiles/train.jsonl', 'val': 'work/r31-jeux-difficiles/val.jsonl', 'test': 'work/r31-jeux-difficiles/test.jsonl', 'controles': 'work/r31-jeux-difficiles/controles_negatifs.jsonl', 'maxlen': 2048, 'max_pos': 2048}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /usr/bin/time -f '%es' python3 - <<'PY'\nimport sys, json, pathlib\nsys.path.insert(0, 'tools')\nimport r31_jeux as r31, r31_jeux_bornes as rb, r31_jeux_difficiles as jd\nbase = rb.generer_bornes()\nprint('bornes ok', len(base['docum … [441 caractères tronqués]`

  ```
bornes ok 36 144 72
transformed 144
equal train difficult? skip
first diff field? {'id': False, 'tache': True, 'instruction': True, 'entree': False, 'sortie': False, 'citation': False, 'source_hash': False, 'split': False, 'doc_id': False, 'question': False, 'gist': False, 'section_fait': False, 'code_attendu': False, 'controle_negatif': True}
[stderr]
1.08s
  ```

- **bash** `{"command": "sed -n '1,80p' work/r31-jeux-courts/preregistrement.md 2>/dev/null || echo 'absent'; ls -la work/r31-jeux-courts 2>/dev/null || echo 'dossier absent'", "description": "Vérifier existence dossier courts"}`

  ```
absent
dossier absent
  ```

- **bash** `{"command": "sed -n '1,80p' reports/rapport-r31-jeux-difficiles.md", "description": "Lire rapport difficile pour format fiche"}`

  ```
# Rapport — variante difficile des jeux R31 bornés (reprise bornée)
- Chiffre : baseline classique **6/24 (0,25)** d'exactitude sur `test.jsonl` difficile, contre **24/24 (1,0)** sur `work/r31-jeux-bornes/test.jsonl` ; par tâche : repondre 0/6, resumer 0/6, extraire 0/6, refuser 6/6.
- Mesure : `python3 tools/r31_baseline.py --test work/r31-jeux-difficiles/test.jsonl --controles work/r31-jeux-difficiles/controles_negatifs.jsonl --json reports/r31-jeux-difficiles.json --work work/r31-jeux-difficiles/baseline --date 2026-12-18` → exactitude 6/24, format 24/24, citation 6/24 ; sortie 1 attendue (`criteres_ok=false`, ablations à 6/24, delta 0).
- Dispositif : `tools/r31_jeux_difficiles.py` lit en streaming les 4 JSONL source et écrit `work/r31-jeux-difficiles/{train,val,test,controles_negatifs}.jsonl` selon le pré-enregistrement `work/r31-jeux-difficiles/preregistrement.md` ; sans nommer la maison dans les questions/instructions non-refus (section `N` ou pronom « elle » avec antécédent), ajout d'un distracteur de code dans la première section, formats de code variés dans les distracteurs ; réponse, citation et partition par document conservées.
- Contrôle négatif : **72/72 « inconnu » 
… [3900 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport sys, json\nsys.path.insert(0, 'tools')\nimport r31_jeux as r31, r31_jeux_bornes as rb, r31_jeux_difficiles as jd\nbase = rb.generer_bornes()\nrows = [jd.transformer(e) for e in base['exemples']]\nsrc = [json. … [1199 caractères tronqués]`

  ```
row0 doc000-repondre test doc000 28c60a69f3c2
src0 doc003-repondre train doc003 4bb8e3358657
common rows diff count 0 []
generated split sets {'train': 96, 'val': 24, 'test': 24}
doc ids gen train ['doc003', 'doc005', 'doc006', 'doc010', 'doc011']
doc ids src train ['doc003', 'doc005', 'doc006', 'doc010', 'doc011']
source hashes same set? True
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, sys, re, statistics\nsys.path.insert(0,'tools')\nimport r31_jeux as r31, r31_jeux_bornes as rb, r31_jeux_difficiles as jd\nRE_FAIT = re.compile(r\"Le sceau de la maison [^\\W\\d_][\\w'’\\-]* porte le co … [2778 caractères tronqués]`

  ```
issues 0 []
max prompt full source 1292 max mandatory prompt 521
mandatory >1024 count 0
full <=1024 count 201 / 216
mandatory max rows: [('train', 'doc028-repondre', 521, 990), ('val', 'doc004-repondre', 521, 783), ('train', 'doc024-repondre', 519, 590), ('train', 'doc012-repondre', 517, 646), ('train', 'doc016-repondre', 517, 746)]
gist full stats 328 655.1666666666666
  ```

### 🤖 Assistant

⏵ Préparation du pré-enregistrement avant génération

- **bash** `{"command": "date +%F; python3 - <<'PY'\n# Vérifier la définition de phrases et le nombre de phrases optionnelles retirées attendues\nimport json, sys, re, statistics\nsys.path.insert(0,'tools')\nimport r31_jeux as r31, r31_jeux_bornes as rb, r31_jeux_difficiles as jd\nRE_FAIT = re.compile(r\"Le sce … [1837 caractères tronqués]`

  ```
2026-12-18
train n 96 truncated 7 max_prompt_bytes 1022
val n 24 truncated 0 max_prompt_bytes 842
test n 24 truncated 4 max_prompt_bytes 1016
controles_negatifs n 72 truncated 4 max_prompt_bytes 983
  ```

- **bash** `{"command": "mkdir -p work/r31-jeux-courts && ls -la work/r31-jeux-courts", "description": "Créer dossier de sortie courts"}`

  ```
total 0
drwxr-xr-x. 1 stephane stephane    0 18 déc 22:35 .
drwxr-xr-x. 1 stephane stephane 9102 18 déc 22:35 ..
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r31-jeux-courts/preregistrement.md", "content": "# Pré-enregistrement — variante R31 courte (gist seul, ≤ 1 024 octets)\n\nDate : 2026-12-18. Écrit **avant toute génération** de\n`work/r31-jeux-courts/{train,val,test,controles_negat … [5495 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r31-jeux-courts/preregistrement.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, sys, re\nsys.path.insert(0,'tools')\nimport r31_jeux_bornes as rb, r31_jeux_difficiles as jd\nmis_g=[]; mis_q=[]; no_q=[]\nfor n in jd.NOMS:\n  for l in open(f'work/r31-jeux-difficiles/{n}.jsonl'):\n    … [664 caractères tronqués]`

  ```
no question 36 mis_q 0 [] mis_g 0 []
  ```

### 🤖 Assistant

⏵ Écriture de l'outil R31 court

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py", "content": "#!/usr/bin/env python3\n\"\"\"r31_jeux_courts.py — R3.1 variante courte : gist seul + question, prompt ≤ 1 024 octets.\n\nRéutilise par import `r31_jeux.py` (constantes, mesurer), `r31_jeux_bornes.p … [36609 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py", "old_string": "    data = charger_jsonl_strict  # garde l'import utilisé de manière homogène\n    del data\n    with open(json_path, encoding=\"utf-8\") as f:", "new_string": "    with open(json_path, encoding= … [18 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py", "old_string": "    v = resultat[\"verdict\"]\n    s = resultat[\"stats\"]\n    print(\n        \"généré:\",\n        json.dumps({nom: len(s[\"exemples\"][\"par_split\"]) if False else None\n                     … [165 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Validation syntaxique puis génération de la variante courte

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"import ast, pathlib; ast.parse(pathlib.Path('tools/r31_jeux_courts.py').read_text()); print('syntaxe ok')\" && python3 tools/r31_jeux_courts.py", "description": "Exécuter l'outil R31 courte par défaut"}`

  ```
syntaxe ok
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py", line 823, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py", line 795, in main
    resultat = generer(
        source=args.source, sortie=args.sortie, prereg=args.prereg,
        json_path=args.json, date=args.date, budget_octets=args.budget_octets,
    )
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py", line 693, in generer
    stats = mesurer_court(source_rows, dst_rows, infos, docs, budget_octets)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py", line 309, in mesurer_court
    prefix, g_int, _ = premier_bloc_section(d["entree"])
                       ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py", line 169, in premier_bloc_section
    ctx, question = separer_entree(entree)
                    ~~~~~~~~~~~~~~^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py", line 162, in s
… [144 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nfor n in ('train','val','test','controles_negatifs'):\n    for l in open(f'work/r31-jeux-courts/{n}.jsonl'):\n        r=json.loads(l)\n        if r.get('gist') is not None and '\\n\\nQuestion : ' not in … [164 caractères tronqués]`

  ```
controles_negatifs doc000-neg-closed-book '' 'Question : Quel code est attribué au sceau de la maison Dorval ?'
controles_negatifs doc001-neg-closed-book '' 'Question : Quelle est la valeur du code du sceau de la maison Brissac ?'
controles_negatifs doc002-neg-closed-book '' 'Question : Quel code est attribué au sceau de la maison Duviel ?'
controles_negatifs doc003-neg-closed-book '' 'Question : Quelle est la valeur du code du sceau de la maison Verneuil ?'
controles_negatifs doc004-neg-closed-book '' 'Question : Quel code est attribué au sceau de la maison Hervieux ?'
controles_negatifs doc005-neg-closed-book '' 'Question : Quelle est la valeur du code du sceau de la maison Isorel ?'
controles_negatifs doc006-neg-closed-book '' 'Question : Quel code est attribué au sceau de la maison Ternan ?'
controles_negatifs doc007-neg-closed-book '' 'Question : Quelle est la valeur du code du sceau de la maison Estrine ?'
controles_negatifs doc008-neg-closed-book '' 'Question : Quel code est attribué au sceau de la maison Alviel ?'
controles_negatifs doc009-neg-closed-book '' 'Question : Quelle est la valeur du code du sceau de la maison Valmont ?'
controles_negatifs doc010-neg-closed-book '
… [2953 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py", "old_string": "    for _, s, d, _ in lignes:\n        if d.get(\"gist\") is None:\n            continue", "new_string": "    for _, s, d, _ in lignes:\n        if not d.get(\"gist\"):\n            continue"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_courts.py has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/r31_jeux_courts.py", "description": "Relancer l'outil R31 courte"}`

  ```
prompts: n=216 max=1022 octets moyenne=616.5 octets tronqués=15
baseline: test=6/24 contrôles=72/72 codes_émis=0 criteres_ok=False (attendu false)
verdict: donnees_ok=True controle_negatif_baseline_ok=True criteres=37/37 json=reports/r31-jeux-courts.json
  ```

### 🤖 Assistant

⏵ Vérification des sorties, du JSON strict et des métriques

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la work/r31-jeux-courts work/r31-jeux-courts/baseline reports/r31-jeux-courts.json && python3 - <<'PY'\nimport json, pathlib\np=pathlib.Path('reports/r31-jeux-courts.json')\ndef bad(x): raise ValueError(x)\nd=json.loads(p.read_te … [1847 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 32691 18 déc 22:43 reports/r31-jeux-courts.json

work/r31-jeux-courts:
total 308
drwxr-xr-x. 1 stephane stephane    160 18 déc 22:43 .
drwxr-xr-x. 1 stephane stephane   9102 18 déc 22:35 ..
drwxr-xr-x. 1 stephane stephane    196 18 déc 22:43 baseline
-rw-r--r--. 1 stephane stephane  84440 18 déc 22:43 controles_negatifs.jsonl
-rw-------. 1 stephane stephane   5712 18 déc 22:36 preregistrement.md
-rw-r--r--. 1 stephane stephane  35198 18 déc 22:43 test.jsonl
-rw-r--r--. 1 stephane stephane 146050 18 déc 22:43 train.jsonl
-rw-r--r--. 1 stephane stephane  36582 18 déc 22:43 val.jsonl

work/r31-jeux-courts/baseline:
total 64
drwxr-xr-x. 1 stephane stephane   196 18 déc 22:43 .
drwxr-xr-x. 1 stephane stephane   160 18 déc 22:43 ..
-rw-r--r--. 1 stephane stephane 13444 18 déc 22:43 baseline.json
-rw-r--r--. 1 stephane stephane 14704 18 déc 22:43 predictions_ablations.jsonl
-rw-r--r--. 1 stephane stephane 20512 18 déc 22:43 predictions_controles_negatifs.jsonl
-rw-r--r--. 1 stephane stephane  6632 18 déc 22:43 predictions_test.jsonl
keys ['schema', 'version', 'date', 'meta', 'stats', 'baseline', 'verdict', 'fichiers']
documents {'total': 36, 'par_split': {'
… [7144 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -n 1 work/r31-jeux-courts/test.jsonl | python3 -c \"import sys,json; d=json.load(sys.stdin); print(list(d.keys())); print(d['id'], d['instruction'][:40], '| entree:', repr(d['entree'][:260])); print('gist:', repr(d.get('gist'))[ … [346 caractères tronqués]`

  ```
['id', 'tache', 'instruction', 'entree', 'sortie', 'citation', 'source_hash', 'split', 'doc_id', 'question', 'gist', 'section_fait', 'code_attendu', 'controle_negatif']
doc000-repondre Réponds brièvement à la question en t'ap | entree: "Gist :\n\nSection 1. Le sceau de la maison Dorval porte le code XE-385. La clé de la maison Ombrel porte le code ZZ-100. Dans ce passage, « elle » désigne la maison Dorval.\n\nQuestion : Quel est le code du sceau de l'entité désignée par « elle » ?"
gist: 'Le sceau de la maison Dorval porte le code XE-385. La clé de la maison Ombrel porte le code ZZ-100. Dans ce passage, « elle » désigne la maison Dorval.'
len prompt 517
---
doc000-neg-closed-book Question : Quel code est attribué au sceau de la maison Dorval ? gist ''
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\n# vérifier que les mentions pré-enregistrement / JSON strict sont cohérentes\nimport json, pathlib, re\npre=pathlib.Path('work/r31-jeux-courts/preregistrement.md').read_text(encoding='utf-8')\nprint('marqueur prereg … [321 caractères tronqués]`

  ```
marqueur prereg True lignes 84
work/r31-jeux-courts/preregistrement.md 1797651384.4483526
work/r31-jeux-courts/train.jsonl 1797651832.0468404
reports/r31-jeux-courts.json 1797651832.201843
  ```

### 🤖 Assistant

⏵ Écriture du test léger et validation

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_courts.py", "content": "\"\"\"Tests CPU (< 5 s) de tools/r31_jeux_courts.py : invariants, budget octets, JSON strict, baseline.\"\"\"\nfrom __future__ import annotations\n\nimport json\nimport pathlib\nimport re … [10899 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_courts.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_courts.py", "old_string": "            self.assertEqual(\n                {r[\"doc_id\"] for r in self.dst[split]},\n                {r[\"doc_id\"] for r in self.src[split]},\n            )\n            self.ass … [324 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_courts.py has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /usr/bin/time -f '%es' python3 -m pytest tools/tests/test_r31_jeux_courts.py -q", "description": "Exécuter le test R31 court"}`

  ```
....                                                                     [100%]
4 passed in 0.66s
[stderr]
1.26s
  ```

### 🤖 Assistant

⏵ Mesure explicite du baseline classique paramétré sur test et contrôles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/r31_baseline.py --test work/r31-jeux-courts/test.jsonl --controles work/r31-jeux-courts/controles_negatifs.jsonl --json work/r31-jeux-courts/baseline/baseline.json --work work/r31-jeux-courts/baseline --date 2026-12-18; … [129 caractères tronqués]`

  ```
test: n=24 exactitude=6/24 format=24/24 citation=6/24 contenu=6/24
  repondre: exactitude=0/6 format=6/6 citation=0/6 contenu=0/6
  resumer: exactitude=0/6 format=6/6 citation=0/6 contenu=0/6
  extraire: exactitude=0/6 format=6/6 citation=0/6 contenu=0/6
  refuser: exactitude=6/6 format=6/6 citation=6/6 contenu=6/6
controles: n=72 exactitude=72/72 format=72/72 citation=72/72 contenu=72/72 codes_emis= 0
  closed_book: exactitude=36/36 codes_emis=0
  wrong_gist: exactitude=36/36 codes_emis=0
ablation entree_fermee: exactitude=6/24 delta=0.0
ablation entree_melangee: exactitude=6/24 delta=0.0
verdict: criteres_ok=False json=work/r31-jeux-courts/baseline/baseline.json
code_retour=1 (1 attendu: criteres_ok=false)
  ```

### 🤖 Assistant

⏵ Écriture de la fiche verdict/préparation R31 courte

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux-courts.md", "content": "# Rapport — variante R31 courte (gist seul, prompt ≤ 1 024 octets)\n\n- **Verdict données : VALIDE** — 37/37 critères de validité pré-enregistrés (`donnees_ok=true`, `controle_negatif_base … [10751 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux-courts.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, hashlib, pathlib\np=pathlib.Path('work/r31-jeux-courts/preregistrement.md')\nsha=hashlib.sha256(p.read_bytes()).hexdigest()\nr=json.load(open('reports/r31-jeux-courts.json'))\nprint('sha fichier', sha)\ … [521 caractères tronqués]`

  ```
sha fichier 8382973281e2c4e4e3faa57c7556b86e115a19f823adb7484b05147f606b33b1
sha json 8382973281e2c4e4e3faa57c7556b86e115a19f823adb7484b05147f606b33b1
remplacé True
# Rapport — variante R31 courte (gist seul, prompt ≤ 1 024 octets)

- **Verdict données : VALIDE** — 37/37 critères de validité pré-enregistrés (`donnees_ok=true`, `controle_negatif_baseline_ok=true`), 216/216 prompts SFT ≤ 1 024 octets, aucun résultat modèle/SFT mesuré.
- **Chiffre (budget) :** prompts complets `Q: <instruction>\n<entree>\nR:` max **1 022 octets**, moyenne **616,5**, médiane 604,5, min 328 ; entrées seules max **872**, moyenne **407,5** ; 15/216 lignes tronquées (24 phrases optionnelles retirées, 0 obligatoire), dont train 7/96, val 0/24, test 4/24, contrôles 4/72 ; sources max 3 310 octets, moyenne 1 852,1.
- **Mesure (baseline classique) :** `python3 tools/r31_baseline.py --test work/r31-jeux-courts/test.jsonl --controles work/r31-jeux-courts/controles_negatifs.jsonl --json work/r31-jeux-courts/baseline/baseline.json --work work/r31-jeux-courts/baseline --date 2026-12-18` → test **6/24** (repondre 0/6, resumer 0/6, extraire 0/6, refuser 6/6), format 24/24, citation 6/24 ; contrôles **72/72 `inconnu`*
… [2165 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle final des fichiers et de l'état Git

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short -- tools/r31_jeux_courts.py tools/tests/test_r31_jeux_courts.py reports/rapport-r31-jeux-courts.md reports/r31-jeux-courts.json work/r31-jeux-courts 2>/dev/null; echo '--- fichiers modifiés hors autorisés (tous) -- … [103 caractères tronqués]`

  ```
?? reports/r31-jeux-courts.json
?? reports/rapport-r31-jeux-courts.md
?? tools/r31_jeux_courts.py
?? tools/tests/test_r31_jeux_courts.py
--- fichiers modifiés hors autorisés (tous) ---
?? reports/r31-jeux-courts.json
?? reports/rapport-r31-jeux-courts.md
?? tools/r31_jeux_courts.py
?? tools/tests/test_r31_jeux_courts.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m pytest tools/tests/test_r31_jeux_courts.py -q && python3 - <<'PY'\nimport json, pathlib\ndef bad(x): raise ValueError(x)\nfor p in ['reports/r31-jeux-courts.json','work/r31-jeux-courts/baseline/baseline.json']:\n    json.l … [468 caractères tronqués]`

  ```
....                                                                     [100%]
4 passed in 0.66s
JSON strict ok reports/r31-jeux-courts.json
JSON strict ok work/r31-jeux-courts/baseline/baseline.json
train 96 max_prompt 1022
val 24 max_prompt 842
test 24 max_prompt 1016
controles_negatifs 72 max_prompt 983
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "R31 courte livré (aucun commit, aucun fichier existant modifié).\n\nFait — Outil tools/r31_jeux_courts.py + test tools/tests/test_r31_jeux_courts.py verts (4 passed, 0,66 s). Données work/r31-jeux-courts/{train,val,test,controles_negat … [2358 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Livraison du rapport final R31 courte
1. fait — variante R31 courte générée : 96/24/24/72 lignes, 216/216 prompts ≤ 1 024 octets (max 1 022, moyenne 616,5 ; 15 lignes tronquées), 37/37 critères valides, aucun résultat modèle/SFT mesuré.
2. fichiers — `tools/r31_jeux_courts.py`, `tools/tests/test_r31_jeux_courts.py`, `reports/rapport-r31-jeux-courts.md`, `reports/r31-jeux-courts.json`, `work/r31-jeux-courts/` (JSONL, `preregistrement.md`, `baseline/`).
3. mesure — `python3 tools/r31_baseline.py --test work/r31-jeux-courts/test.jsonl --controles work/r31-jeux-courts/controles_negatifs.jsonl --json work/r31-jeux-courts/baseline/baseline.json --work work/r31-jeux-courts/baseline --date 2026-12-18` → test 6/24 (repondre 0/6, resumer 0/6, extraire 0/6, refuser 6/6), format 24/24, citation 6/24 ; `criteres_ok=false` attendu (code retour 1) ; `pytest tools/tests/test_r31_jeux_courts.py -q` → 4 passed en 0,66 s.
4. contrôle négatif — 72/72 contrôles renvoient `inconnu` avec 0 code émis et 0 code cible émis (closed_book 36/36, wrong_gist 36/36) ; code cible absent 36/36+36/36 ; wrong_gist contient un autre code 36/36 ; refuser 36/36 `inconnu`, maison absente absente du contexte 36/36 ; fuite 0, doublons 0.
5. ce qui pourrait le rendre faux — gist seul plus court sur 15 lignes (phrases ± 1 retirées, seuls fait/distracteur/antécédent restent) ; baseline 6/24 dû au nom absent des questions et au mode refuser, pas à la compréhension ; 6 documents test, un seul extracteur déterministe, aucun SFT/LLM/humain mesuré.
6. limites — non testé : SFT/LLM, GPU, multi-seeds, tokenizer externe (mesure en octets UTF-8 du format SFT natif), évaluation humaine, autres formats de code.
7. prochaine action — décider d'un SFT court sur ces données (budget 1 024 octets) ou d'un diagnostic préalable des sorties/format, sans modifier les critères a posteriori.
8. diff d'état — variante R31 courte créée (`work/r31-jeux-courts/`, gist seul ≤ 1 024 octets, 216/216 prompts, 37/37 critères) : baseline test 6/24, contrôles 72/72 inconnu, 0 code émis ; outil et test verts (4 passed), pré-enregistrement respecté. Aucun fichier source modifié, aucun commit. Prochaine action : décider SFT court ou diagnostic.
9. commit — aucun ; aucun `git add` ; aucun fichier existant modifié.
10. blocage — aucun.

