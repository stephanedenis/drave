# Session DSH — relecture

- identifiant : `aed44b73-d356-401f-9360-1e682d58433f`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 11:45:22
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 50 min (si dépassé, arrête-toi proprement et rends le partiel mesuré). **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`sed`/`grep`) ; pas de gros JSON avec read. CPU uniquement, **8 workers max** (40 cœurs disponibles ; les autres sous-agents occupent GPU 1 et un peu de CPU).

OBJECTIF (suite N6.7) : lancer la **campagne des 76 contenus uniques `fra`** de `work/dossier-vivant/ocr-index.jsonl` pour stocker leur texte OCR brut, en parallèle. L'outil existant `tools/ocr_brut.py` (lis `grep -n "add_argument\\|def "` et ≤ 80 lignes autour de `main`) sait déjà ré-OCRiser un `--id` avec `--sortie <dossier>` et sélectionner la campagne (déduplication par `hash` de `ocr-index.jsonl`, 76 contenus uniques). Écris un orchestrateur **nouveau** `tools/ocr_brut_campagne.py` qui : (1) reproduit exactement la sélection campagne (76 ids uniques, représentant = plus petit id, même logique que `ocr_brut.py` — vérifie par comparaison du nombre 76) ; (2) lance les 76 ré-OCRisations en parallèle (ex. `concurrent.futures` ou sous-processus `python3 tools/ocr_brut.py --id <id> --sortie <worker_dir> --pages-max 40` avec 4–8 répertoires worker pour éviter les collisions de manifeste), récupère chaque `.txt` et construit un manifeste agrégé dans `work/n6-7-ocr-brut-campagne/` (id, sha256, octets, pages, durée, source, ok/refus) ; (3) **ne modifie pas** `tools/ocr_brut.py` ni `work/n6-7-ocr-brut/` (l'échantillon existant reste intact) ; (4) mesure : nb succès/refus, pages, caractères/octets, durée totale et par worker, stabilité d'un rejeu, refus nommés éventuels ; (5) contrôle négatif : un id absent/PDF inexistant échoue sans créer de `.txt` fantôme ; test(s) rapides sur la sélection (76 ids, déduplication, manifeste) sans relancer l'OCR complet. Rapport fiche (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict. Sois honnête : si la campagne n'atteint pas 76/76 dans le temps, écris le compte exact, les ids manquants/refus et le temps restant estimé ; ne prétends pas 76/76 sans les fichiers.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/ocr_brut_campagne.py`, `tools/tests/test_ocr_brut_campagne.py`, `reports/rapport-n6-7-ocr-brut-campagne.md`, `reports/n6-7-ocr-brut-campagne.json`, `work/n6-7-ocr-brut-campagne/` (et répertoires temporaires sous `work/ocr-tmp/` si besoin). Ne modifie aucun fichier existant, ne commite pas, pas de git add.

RENDS EXACTEMENT CE RAPPORT DE 10 LIGNES (précédé de ⏵ sur la première) :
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

⏵ Inspection de l'outil existant et de l'index OCR

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/ocr_brut.py tools/tests/ 2>/dev/null | head -20 && echo \"---\" && wc -l tools/ocr_brut.py work/dossier-vivant/ocr-index.jsonl 2>/dev/null && echo \"---\" && grep -n \"add_argument\\|^def \\|^class \" tools/ocr_brut.py | hea … [58 caractères tronqués]`

  ```
tools/ocr_brut.py

tools/tests/:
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
test_a62_flux_quant.py
---
   372 tools/ocr_brut.py
  1232 work/dossier-vivant/ocr-index.jsonl
  1604 total
---
54:class RefusOCR(ValueError):
63:def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
82:def _id_valide(xid) -> bool:
87:def selectionner_echantillon(lignes: list[dict], n: int,
114:def charger_hashes(chemin: pathlib.Path = OCR_INDEX_DEFAUT) -> dict[str, str]:
136:def selectionner_campagne(lignes: list[dict],
155:def ocr_defaut(pdf: pathlib.Path, max_pages: int) -> tuple[str, int]:
166:def traiter_document(ligne: dict, sortie: pathlib.Path, max_pages: int = 40,
239:def ecrire_manifeste(sortie: pathlib.Path, manifeste: dict) -> pathlib.Path:
248:def executer(mode: str, nombre: int | None = None, entree: pathlib.Path = TERMES_DEFAUT,
330:def main(argv=None) -> int:
333:    g.add_argument("--echantillon", type=int, metavar="N",
335:    g.add
… [440 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la work/n6-7-ocr-brut/ 2>/dev/null | head -15 && echo \"---\" && head -c 600 work/dossier-vivant/ocr-index.jsonl && echo \"\" && echo \"---\" && ls reports/ | grep -i \"n6-7\\|ocr\" | head -20 && date", "description": "Inspecter  … [35 caractères tronqués]`

  ```
total 24
drwxr-xr-x. 1 stephane stephane  148 18 déc 11:42 .
drwxr-xr-x. 1 stephane stephane 8236 18 déc 11:45 ..
-rw-r--r--. 1 stephane stephane  363 18 déc 11:41 00ef43742237f5ce.txt
-rw-r--r--. 1 stephane stephane 3502 18 déc 11:41 01ddd1cb88a1ef00.txt
-rw-r--r--. 1 stephane stephane 9593 18 déc 11:42 045fff6a8cfbf10d.txt
-rw-r--r--. 1 stephane stephane 3216 18 déc 11:42 manifeste.json
---
{"id": "5ed8bf62c18e6cd8", "source": "Bibliotheque", "relpath": "Dewey/000_Informatique_et_Généralités/f314172880_Application_Security_in_NET_Succinctly.pdf", "erreur": "OCR vide", "ms": 4122}
{"id": "9412db21dff2ae7d", "source": "Bibliotheque", "relpath": "Dewey/000_Informatique_et_Généralités/Ian_Sommerville_-_Software_Engineering.pdf", "erreur": "OCR vide", "ms": 15365}
{"id": "c7fbabc5cdef3ccc", "source": "Bibliotheque", "relpath": "Divers/Biblio/Dictionnaire étymologique de la langue grecque  Histoire des mots (Pierre Chantraine) (z-lib.org).pdf", "langue": "fra", "pages": 40, "jet
---
n6-7-ocr-brut.json
n6-7-ocr-fr.json
ocr-campagne-etat.json
ocr-cegep-64.json
ocr-pdf-cegep-contamination.json
ocr-pdf-cegep-detection.json
ocr-pdf-cegep.json
ocr-pdf-contamination.json
ocr-pdf.json
ocr-pdf-
… [288 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py", "offset": 1, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py", "offset": 81, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py", "offset": 240, "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """ocr_brut.py — ré-OCRise les PDF de la campagne OCR N6.7 en texte brut stocké.
3: 
4: LIMITE N6.7 VISÉE. Le rapport N6.7 signale que « le texte brut des 186 documents OCR de la
5: campagne n'est pas stocké ». Cet outil ré-OCRise un PDF avec le même chemin que
6: `tools/ocr_scans.py` (`ocr_pdf`, tesseract 5.5.4, pdftoppm 150 dpi) et écrit le texte brut
7: dans `work/n6-7-ocr-brut/<id>.txt` avec un manifeste JSON (sha256, octets, pages, durée,
8: source). Il n'importe et ne modifie aucun autre fichier du dépôt ; le dossier temporaire de
9: `ocr_scans.ocr_pdf` est redirigé vers un `TemporaryDirectory` nettoyé après chaque document.
10: 
11: SÉLECTION DÉTERMINISTE.
12:   * `--echantillon N` : parmi les lignes `langue == "fra"` de `termes-ocr.jsonl` avec
13:     `1 <= pages <= 5`, uniques par `id`, triées par `id` croissant, on prend les N premières.
14:   * `--campagne` : lignes `fra` dédupliquées par le champ `hash` de
15:     `work/dossier-vivant/ocr-index.jsonl` (76 contenus uniques attendus sur les 186 documents),
16:     représentant = plus peti
… [2467 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py</path>
<type>file</type>
<content>
81: 
82: def _id_valide(xid) -> bool:
83:     return (isinstance(xid, str) and bool(xid) and "/" not in xid
84:             and "\\" not in xid and xid not in (".", ".."))
85: 
86: 
87: def selectionner_echantillon(lignes: list[dict], n: int,
88:                              pages_max: int = PAGES_MAX_ECHANTILLON) -> list[dict]:
89:     """N documents fra uniques (par id), 1..pages_max pages, triés par id croissant."""
90:     if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
91:         raise RefusOCR("ECHANTILLON_INVALIDE", f"n doit être un entier >= 1 (reçu {n!r})")
92:     vus: set[str] = set()
93:     selection: list[dict] = []
94:     for x in sorted(lignes, key=lambda o: str(o.get("id", ""))):
95:         if x.get("langue") != "fra":
96:             continue
97:         pg = x.get("pages")
98:         if not isinstance(pg, int) or isinstance(pg, bool) or not (1 <= pg <= pages_max):
99:             continue
100:         xid = x.get("id")
101:         if not _id_valide(xid) or xid in vus:
102:             continue
103:         vus.add(xid)
104:         selection
… [2447 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py</path>
<type>file</type>
<content>
240:     chemin = pathlib.Path(sortie) / "manifeste.json"
241:     chemin.write_text(
242:         json.dumps(manifeste, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
243:         encoding="utf-8",
244:     )
245:     return chemin
246: 
247: 
248: def executer(mode: str, nombre: int | None = None, entree: pathlib.Path = TERMES_DEFAUT,
249:              sortie: pathlib.Path = SORTIE_DEFAUT, id_cible: str | None = None,
250:              index_ocr: pathlib.Path = OCR_INDEX_DEFAUT, max_pages: int = 40,
251:              ocr_fn=None, tmp_parent=None) -> dict:
252:     if mode not in {"echantillon", "campagne", "id"}:
253:         raise RefusOCR("MODE_INVALIDE", f"mode inconnu : {mode!r}")
254:     sortie = pathlib.Path(sortie)
255:     sortie.mkdir(parents=True, exist_ok=True)
256:     lignes = lire_jsonl(entree)
257: 
258:     if mode == "echantillon":
259:         docs = selectionner_echantillon(lignes, int(nombre), PAGES_MAX_ECHANTILLON)
260:         selection = {
261:             "critere": "langue == 'fra', 1 <= pages <= 5, uniques par id, "
262:                    
… [2722 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py", "offset": 160, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py", "offset": 320, "limit": 55}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py</path>
<type>file</type>
<content>
160:         try:
161:             return ocr_scans.ocr_pdf(str(pdf), max_pages)
162:         finally:
163:             ocr_scans.TMP = ancien
164: 
165: 
166: def traiter_document(ligne: dict, sortie: pathlib.Path, max_pages: int = 40,
167:                      ocr_fn=None, tmp_parent=None) -> tuple[dict, str]:
168:     """Valide une ligne, OCRise, écrit <id>.txt et retourne (entrée manifeste, texte)."""
169:     xid = ligne.get("id")
170:     if not _id_valide(xid):
171:         raise RefusOCR("ID_INVALIDE", f"id invalide : {xid!r}")
172:     langue = ligne.get("langue")
173:     if langue != "fra":
174:         raise RefusOCR("LANGUE_NON_FRA", f"langue={langue!r} (fra attendu)")
175:     pg = ligne.get("pages")
176:     if not isinstance(pg, int) or isinstance(pg, bool) or pg <= 0:
177:         raise RefusOCR("PAGES_ZERO", f"pages={pg!r} (entier > 0 attendu)")
178:     source = ligne.get("path")
179:     if not isinstance(source, str) or not source:
180:         raise RefusOCR("PDF_ABSENT", "champ path absent ou vide")
181:     pdf = pathlib.Path(source)
182:     if not pdf
… [2453 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py</path>
<type>file</type>
<content>
320:                 "source": ligne.get("path"),
321:             })
322:             print(f"REFUS {xid} {ex.code}: {ex.message}", file=sys.stderr)
323:         manifeste["duree_totale_s"] = round(time.perf_counter() - t0, 3)
324:         ecrire_manifeste(sortie, manifeste)
325:     manifeste["statut"] = "termine" if not manifeste["refus"] else "termine_avec_refus"
326:     ecrire_manifeste(sortie, manifeste)
327:     return manifeste
328: 
329: 
330: def main(argv=None) -> int:
331:     ap = argparse.ArgumentParser(description="Ré-OCRise les PDF OCR N6.7 en texte brut.")
332:     g = ap.add_mutually_exclusive_group(required=True)
333:     g.add_argument("--echantillon", type=int, metavar="N",
334:                    help="N documents fra uniques <= 5 pages, triés par id")
335:     g.add_argument("--campagne", action="store_true",
336:                    help="76 contenus uniques fra (via hash ocr-index), NON lancé ici")
337:     g.add_argument("--id", dest="id_cible", help="traite une ligne précise (rejeu/refus)")
338:     ap.add_argument("--entree", type=pathlib.Path, defa
… [1624 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -c 1000 work/n6-7-ocr-brut/manifeste.json && echo \"\" && echo \"---\" && head -n 1 work/dossier-vivant/termes-ocr.jsonl | head -c 500 && echo \"\" && echo \"---\" && python3 -c \"\nimport json\nterms=[json.loads(l) for l in ope … [708 caractères tronqués]`

  ```
{
  "outil": "tools/ocr_brut.py",
  "version": 1,
  "mode": "echantillon",
  "cree_le": "2026-12-18T16:41:10+00:00",
  "entree": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/termes-ocr.jsonl",
  "index_ocr": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/ocr-index.jsonl",
  "sortie": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n6-7-ocr-brut",
  "pages_max": 40,
  "min_caracteres": 50,
  "selection": {
    "critere": "langue == 'fra', 1 <= pages <= 5, uniques par id, tri croissant par id, N premiers",
    "n_demandes": 3,
    "n_selectionnes": 3,
    "pages_max_selection": 5,
    "ids": [
      "00ef43742237f5ce",
      "01ddd1cb88a1ef00",
      "045fff6a8cfbf10d"
    ],
    "sources": [
      "/home/stephane/Data13TB/stephane/Documents/pdf/f202028024_Radar_de_positionnement_facilitation_visuelle.png.pdf",
      "/home/stephane/Data13TB/stephane/GitHub/Biblio/catalogue_OLD_20260419/Inconnu(e)/001.0 Plans annotes (418)/001.0 Plans a
---
{"id": "d1808a8e53eddc8b", "source": "Bibliotheque", "relpath": "Divers/Biblio/How to Calculate Quickly Full Course in Speed Arithmetic (Henry Sticker) (z-lib.org).pdf", "path": "/home/stephane/D
… [562 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport json, os, pathlib\nfrom tools.ocr_brut import charger_hashes, selectionner_campagne, lire_jsonl\nlignes=lire_jsonl(pathlib.Path('work/dossier-vivant/termes-ocr.jsonl'))\nh=charger_hashes()\nsel=selectionner_camp … [906 caractères tronqués]`

  ```
n 76
pages types {'int'} sum 1270 minmax 1 40
sans hash []
pdf manquants []
pages nulle/nonint []
pages>40 0
premiers [('00ef43742237f5ce', 1), ('01ddd1cb88a1ef00', 4), ('02aa29c0d3a47a26', 40), ('045fff6a8cfbf10d', 4), ('059f5a65f460e372', 1)]
derniers [('d8f901cddd64fe01', 1), ('e00c6f36bcb922b4', 1), ('f0ad6f4befae6c0c', 40)]
---
/usr/bin/pdftoppm
/usr/bin/pdfinfo
[stderr]
which: no tesseract in (/home/stephane/IA/outils:/usr/local/cuda-13/bin:/home/stephane/.lmstudio/bin:/home/stephane/IA/outils:/home/stephane/.local/share/../bin:/home/stephane/.cargo/bin:/usr/local/cuda-13/bin:/home/stephane/.lmstudio/bin:/home/stephane/.local/bin:/usr/local/bin:/usr/bin:/bin:/home/stephane/.dotnet/tools:/home/stephane/.lmstudio/bin:/home/stephane/.lmstudio/bin:/home/stephane/.lmstudio/bin)
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def ocr_pdf\\|TMP\\|subprocess\\|threads\\|OMP\\|max_pages\\|dpi\" tools/ocr_scans.py | head -40 && echo \"---\" && sed -n '1,60p' tools/ocr_scans.py | head -60", "description": "Inspecter ocr_scans.py"}`

  ```
11:pages) ; `pdftoppm` (les images, 150 dpi) ; `tesseract` (le texte, fra+eng) ; le signataire du CLI ;
20:import argparse, glob, json, os, pathlib, subprocess, sys, time
31:TMP = RACINE / "work/ocr-tmp" / f"p{os.getpid()}"
51:        r = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, timeout=30)
58:def ocr_pdf(pdf, max_pages):
59:    n = min(pages(pdf), max_pages)
62:    TMP.mkdir(parents=True, exist_ok=True)
63:    for f in TMP.glob("*.png"):
65:    subprocess.run(["pdftoppm", "-f", "1", "-l", str(n), "-r", "150", "-png", pdf, str(TMP / "page")], timeout=900)
67:    for img in sorted(TMP.glob("page-*.png")):
68:        r = subprocess.run([str(OCR), str(img), "-", "-l", "fra+eng"], capture_output=True, text=True, timeout=240)
---
#!/usr/bin/env python3
"""ocr_scans.py — la campagne OCR des scans du dossier vivant.

POURQUOI. Le run des 17 537 documents a laissé 1 232 « texte vide (scan ?) » : des PDF dont les
pages sont des images (pdfinfo rend leurs pages), et 166 PDF corrompus (pas de Pages, exclus). Ce
script prend les vrais scans, océrise leurs pages avec tesseract 5.5.4 (installé sans root dans
work/ocr/root), signe le texte (la RSN : le lexique pour le fran
… [1962 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport json\nm=json.load(open('work/n6-7-ocr-brut/manifeste.json'))\nprint('statut',m['statut'],'duree_totale',m['duree_totale_s'])\nfor d in m['documents']:\n    print(d['id'], 'pages',d['pages'],'octets',d['octets'], … [346 caractères tronqués]`

  ```
statut termine duree_totale 87.865
00ef43742237f5ce pages 1 octets 363 car 352 duree 1.214 s/page 1.21
01ddd1cb88a1ef00 pages 4 octets 3502 car 3403 duree 11.099 s/page 2.77
045fff6a8cfbf10d pages 4 octets 9593 car 9255 duree 75.55 s/page 18.89
---
-rwxr-xr-x. 1 stephane stephane 55672 16 oct 07:05 work/ocr/root/usr/bin/tesseract
tesseract 5.5.4
 leptonica-1.87.0
---
def ocr_pdf(pdf, max_pages):
    n = min(pages(pdf), max_pages)
    if n <= 0:
        return "", 0
    TMP.mkdir(parents=True, exist_ok=True)
    for f in TMP.glob("*.png"):
        f.unlink()
    subprocess.run(["pdftoppm", "-f", "1", "-l", str(n), "-r", "150", "-png", pdf, str(TMP / "page")], timeout=900)
    textes = []
    for img in sorted(TMP.glob("page-*.png")):
        r = subprocess.run([str(OCR), str(img), "-", "-l", "fra+eng"], capture_output=True, text=True, timeout=240)
        textes.append(r.stdout)
    return " ".join(" ".join(t.split()) for t in textes), n


def fmt(s):
    s = max(0, int(s))
    h, r = divmod(s, 3600)
    return f"{h} h {r // 60:02d}" if h else f"{r // 60} min"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limite", type=int, default=0)
    ap.add_argument("-
… [989 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/tests/ | grep -i \"ocr\\|brut\" && grep -rn \"ocr_brut\" tools/tests/ | head -20 && echo \"---\" && ls tools/tests/ | head -30", "description": "Chercher tests existants ocr_brut"}`

  ```
test_ocr_brut.py
test_pont_ocr_fr.py
tools/tests/test_ocr_brut.py:2:"""test_ocr_brut.py — tests rapides de tools/ocr_brut.py (limite N6.7).
tools/tests/test_ocr_brut.py:13:    python3 tools/tests/test_ocr_brut.py
tools/tests/test_ocr_brut.py:14:    python3 -m pytest tools/tests/test_ocr_brut.py
tools/tests/test_ocr_brut.py:31:from tools import ocr_brut as ob  # noqa: E402
tools/tests/test_ocr_brut.py:33:OUTIL = RACINE / "tools/ocr_brut.py"
---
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
test_a62_flux_quant.py
test_a62_routage_appris.py
test_adaptateur_v14_mots.py
test_banc_palier1_v4.py
test_banc_performance.py
test_calibration_v14.py
test_chef_v14_serialiser.py
test_compteur_flux_hc.py
test_consignes_analogie.py
test_consignes_couverture.py
test_empaquetage.py
test_evaluer_strict.py
test_integrer_traductions_de.py
test_modele_natif_3_niveaux_holdout.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,120p' reports/rapport-n6-7-ocr-brut.md | head -60 && echo \"---JSON---\" && python3 -c \"\nimport json\nj=json.load(open('reports/n6-7-ocr-brut.json'))\nprint(list(j.keys()))\nfor k in list(j)[:12]:\n    v=j[k]\n    print(k … [140 caractères tronqués]`

  ```
# OCR brut de l'échantillon N6.7 — 3 documents fra, 9 pages (limite « texte brut non stocké »)

> **Statut** : ✅ **mesuré le 2026-12-18** — **échantillon** de 3 documents `fra` ≤ 5 pages (9 pages OCRisées) sur les 186 documents / 76 contenus uniques de la campagne ; campagne **non lancée**.
> **Chiffre** : 3/3 succès, 0 refus, **13 010 caractères**, **13 458 octets**, **9 pages**, **87,865 s** au total (1,214 s ; 11,099 s ; 75,550 s) ; rejeu `00ef43742237f5ce` : sha256 identique `98250e35…` (1,209 s).
> **Mesure** : `python3 tools/ocr_brut.py --echantillon 3` → `termine: 3 ok, 0 refus, duree_totale_s=87.865` ; sélection : 92 documents fra uniques 1..5 pages, tri par id croissant, 3 premiers = `00ef43742237f5ce` (1 p., f202028024_Radar_de_positionnement_facilitation_visuelle.png.pdf), `01ddd1cb88a1ef00` (4 p., 001.0 Plans annotes - Inconnu(e).pdf), `045fff6a8cfbf10d` (4 p., 004.0 Inconnu(e) 2022, DiagSamCD Douglas - Inconnu(e).pdf) ; chemins complets dans le manifeste.
> **Dispositif** : [`../tools/ocr_brut.py`](../tools/ocr_brut.py) ré-utilise par import `tools/ocr_scans.py:ocr_pdf` (tesseract 5.5.4, pdftoppm 150 dpi) avec TMP privé nettoyé ; sortie `work/n6-7-ocr-brut/<id>.txt` + 
… [3365 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l tools/tests/test_ocr_brut.py && grep -n \"def test\\|if __name__\\|unittest\\|import \" tools/tests/test_ocr_brut.py | head -40 && echo \"---\" && sed -n '1,55p' tools/tests/test_ocr_brut.py", "description": "Lire style test_oc … [11 caractères tronqués]`

  ```
261 tools/tests/test_ocr_brut.py
16:from __future__ import annotations
18:import hashlib
19:import json
20:import math
21:import pathlib
22:import subprocess
23:import sys
24:import tempfile
25:import unittest
31:from tools import ocr_brut as ob  # noqa: E402
49:class TestSelection(unittest.TestCase):
50:    def test_echantillon_deterministe_synthetique(self):
74:    def test_echantillon_reel_3_documents(self):
84:    def test_campagne_76_contenus_uniques(self):
103:class TestRefusEtControleNegatif(unittest.TestCase):
111:    def test_refus_nommes(self):
137:    def test_controle_negatif_non_pdf_vide_et_ocr_vide(self):
158:    def test_cli_non_pdf_echec_non_silencieux(self):
179:class TestEcritureEtStabilite(unittest.TestCase):
180:    def test_manifeste_champs_et_rejeu_identique(self):
229:    def test_ocr_reel_echantillon_et_rejeu(self):
260:if __name__ == "__main__":
261:    unittest.main()
---
#!/usr/bin/env python3
"""test_ocr_brut.py — tests rapides de tools/ocr_brut.py (limite N6.7).

Couvre :
  * sélection échantillon déterministe (fra, 1..5 pages, unique par id, tri par id) ;
  * sélection campagne = 76 contenus uniques (hash ocr-index), sans lancer d'OCR ;
  * refus nommé
… [1597 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '55,150p' tools/tests/test_ocr_brut.py", "description": "Lire suite test_ocr_brut.py"}`

  ```
{"id": "c", "langue": "eng", "pages": 1, "path": "/x/c.pdf"},
            {"id": "d", "langue": "fra", "pages": 0, "path": "/x/d.pdf"},
            {"id": "e", "langue": "fra", "pages": 6, "path": "/x/e.pdf"},
            {"id": "f", "langue": "fra", "pages": 1, "path": "/x/f.pdf"},
        ]
        sel = ob.selectionner_echantillon(lignes, 2)
        self.assertEqual([x["id"] for x in sel], ["a", "b"])
        self.assertEqual(len({x["id"] for x in sel}), 2)
        self.assertTrue(all(x["langue"] == "fra" and 1 <= x["pages"] <= 5 for x in sel))
        # L'ordre d'entrée ne change pas la sélection.
        sel_inv = ob.selectionner_echantillon(list(reversed(lignes)), 2)
        self.assertEqual([x["id"] for x in sel_inv], ["a", "b"])
        with self.assertRaises(ob.RefusOCR) as cm:
            ob.selectionner_echantillon(lignes, 10)
        self.assertEqual(cm.exception.code, "ECHANTILLON_INSUFFISANT")
        with self.assertRaises(ob.RefusOCR) as cm:
            ob.selectionner_echantillon(lignes, 0)
        self.assertEqual(cm.exception.code, "ECHANTILLON_INVALIDE")

    def test_echantillon_reel_3_documents(self):
        if not ob.TERMES_DEFAUT.is_file():
            self
… [3674 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création de l'orchestrateur `tools/ocr_brut_campagne.py`

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py", "content": "#!/usr/bin/env python3\n\"\"\"ocr_brut_campagne.py — orchestre la campagne des 76 contenus `fra` uniques (N6.7).\n\nSélection IDENTIQUE à `tools/ocr_brut.py --campagne` (importe `lire_jsonl`,\n`ch … [2767 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py", "old_string": "def id_valide(xid) -> bool:\n    return (isinstance(xid, str) and bool(xid) and \"/\" not in xid\n            and \"\\\\\" not in xid and xid not in (\".\", \"..\"))", "new_string": "def id_val … [2465 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py", "old_string": "    return docs, resume", "new_string": "    return docs, resume\n\n\ndef ecrire_json(chemin: pathlib.Path, obj: dict) -> pathlib.Path:\n    chemin = pathlib.Path(chemin)\n    chemin.parent.mkd … [3588 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py", "old_string": "    if duree_s is not None:\n        rec[\"duree_s\"] = duree_s\n    return rec", "new_string": "    if duree_s is not None:\n        rec[\"duree_s\"] = duree_s\n    return rec\n\n\ndef _analys … [4254 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py", "old_string": "    sortie.mkdir(parents=True, exist_ok=True)\n    final.write_bytes(data)\n    return rec", "new_string": "    sortie.mkdir(parents=True, exist_ok=True)\n    final.write_bytes(data)\n    retur … [4649 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py", "old_string": "        \"pages_rejeu\": rec.get(\"pages\"), \"duree_s\": rec.get(\"duree_s\"),\n        \"duree_wall_s\": rec.get(\"duree_wall_s\"), \"worker\": worker,\n    }", "new_string": "        \"pages … [2084 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py", "old_string": "    rec.update({\n        \"ok\": False, \"statut\": \"refus\", \"code\": code, \"message\": message,\n        \"rc\": res.get(\"rc\"), \"duree_wall_s\": res.get(\"duree_wall_s\"),\n        \"t … [576 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py", "old_string": "        \"duree_totale_s\": duree, \"resultats\": resultats,\n    }", "new_string": "        \"duree_totale_s\": duree, \"resultats\": resultats,\n    }\n\n\ndef executer_campagne(docs: list[di … [2658 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py", "old_string": "    controle_res = None\n    stabilite_res = None", "new_string": "    controle_res = None\n    stabilite_res = None\n\n    def _fabriquer(statut: str) -> dict:\n        maintenant = time.perf_ … [3269 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py", "old_string": "    def _publier(statut: str) -> dict:\n        man = _fabriquer(statut)\n        ecrire_json(man_chemin, man)\n        return man", "new_string": "    def _publier(statut: str) -> dict:\n      … [3805 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py", "old_string": "        shutil.rmtree(run_dir, ignore_errors=True)", "new_string": "        shutil.rmtree(run_dir, ignore_errors=True)\n\n\ndef main(argv=None) -> int:\n    ap = argparse.ArgumentParser(\n      … [3240 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_campagne.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification syntaxe, sélection 76 et contrôle négatif

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m py_compile tools/ocr_brut_campagne.py && python3 -c \"\nfrom tools import ocr_brut_campagne as oc\ndocs, sel = oc.preparer_selection()\nprint('sel', sel['n_selectionnes'], sel['n_hash_uniques'], sel['n_documents_fra'], sel … [392 caractères tronqués]`

  ```
sel 76 76 186 True ['00ef43742237f5ce', '01ddd1cb88a1ef00'] f0ad6f4befae6c0c
pages_decl 1270
refus attendu SELECTION_INATTENDUE
---neg---
{
  "id_absent": {
    "id": "absent-neg-0000000000",
    "code": "DOCUMENT_INTROUVABLE",
    "rc": 1,
    "ok_sortie": false,
    "txt_crees": 0,
    "conforme": true
  },
  "pdf_absent": {
    "id": "pdfabsent-neg-000000",
    "code": "PDF_ABSENT",
    "rc": 1,
    "ok_sortie": false,
    "txt_crees": 0,
    "conforme": true
  },
  "txt_crees_total": 0,
  "ok": true
}
rc=0
ven 18 déc 2026 11:50:44 EST
[stderr]

real	0m0,337s
user	0m0,291s
sys	0m0,046s
  ```

### 🤖 Assistant

⏵ Lancement de la campagne 76 contenus (8 workers, rejeu 3)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sha256sum tools/ocr_brut.py work/n6-7-ocr-brut/* | tee work/ocr-tmp/avant-campagne-sha256.txt 2>/dev/null || { mkdir -p work/ocr-tmp && sha256sum tools/ocr_brut.py work/n6-7-ocr-brut/* > work/ocr-tmp/avant-campagne-sha256.txt; cat wo … [177 caractères tronqués]`

  ```
a2d0eb5bb6db6a30ccaee6e78e81500d927dfa20fbe9325ab33b175c4d2025c9  tools/ocr_brut.py
98250e358c862fb38d6df9660940bce453877523d5bccf1629a993669545b630  work/n6-7-ocr-brut/00ef43742237f5ce.txt
742032a752e53f9e4b53bf184cc4b5f4356b87f4f410a7edb7fbe276d1247c7c  work/n6-7-ocr-brut/01ddd1cb88a1ef00.txt
14a11ba39aa953511fd600c938b83165587aa842af29a31dfaaa5c7bf3968529  work/n6-7-ocr-brut/045fff6a8cfbf10d.txt
d25346239427fc8084af8186130c76b6f4de4ada077286f890fc532341efd1ae  work/n6-7-ocr-brut/manifeste.json
sortie campagne absente (neuve)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && mkdir -p work/n6-7-ocr-brut-campagne && python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3 > work/n6-7-ocr-brut-campagne/campagne.log 2>&1; echo \"EXIT=$?\" >> work/n6-7-ocr-brut-campagne/campagne.log", "description": "Lancer l … [62 caractères tronqués]`

  ```
started background job bash-2613
  ```

### 🤖 Assistant

⏵ Écriture des tests rapides de sélection, manifeste et contrôle négatif

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_ocr_brut_campagne.py", "content": "#!/usr/bin/env python3\n\"\"\"test_ocr_brut_campagne.py — tests rapides de tools/ocr_brut_campagne.py (N6.7).\n\nSans lancer l'OCR complet : sélection 76 ids uniques / déduplication par … [9886 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_ocr_brut_campagne.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des tests rapides et suivi de la campagne

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 tools/tests/test_ocr_brut_campagne.py 2>&1 | tail -30", "description": "Lancer les tests rapides de campagne"}`

  ```
......
----------------------------------------------------------------------
Ran 6 tests in 0.427s

OK
[stderr]

real	0m0,538s
user	0m0,471s
sys	0m0,070s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport json, pathlib, time\np=pathlib.Path('work/n6-7-ocr-brut-campagne/manifeste.json')\nif not p.exists():\n    print('manifeste pas encore écrit')\nelse:\n    m=json.loads(p.read_text())\n    ch=m['chiffre']\n    pr … [616 caractères tronqués]`

  ```
statut en_cours traites 6 / 76 ok 6 refus 0 pages 15 duree 14.65
workers [(0, 1, 1, 0, 14.6, ['00ef43742237f5ce']), (1, 2, 2, 0, 14.6, ['01ddd1cb88a1ef00', '14a1cfc3f157bbeb']), (2, 0, 0, 0, 14.6, []), (3, 0, 0, 0, 14.6, []), (4, 1, 1, 0, 14.6, ['059f5a65f460e372']), (5, 0, 0, 0, 14.6, []), (6, 0, 0, 0, 14.6, []), (7, 2, 2, 0, 14.6, ['0afdc6466cc7351e', '121a73e298ec947a'])]
---log---
---ps---
1931771  0.2       00:40 bash -c cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && mkdir -p work/n6-7-ocr-brut-campagne && python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3 > work/n6-7-ocr-brut-campagne/campagne.log 2>&1; echo "EXIT=$?" >> work/n6-7-ocr-brut-campagne/campagne.log
1931781  0.5       00:40 python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3
1931791  0.5       00:39 /usr/bin/python3 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py --id 045fff6a8cfbf10d --entree /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/termes-ocr.jsonl --index-ocr /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/ocr-index.jsonl --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-tmp/ocr-brut-campagne-kwy6m90y/worker-03 --
… [4329 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Suivi de la campagne et vérification du dispositif

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport json, pathlib\nm=json.loads(pathlib.Path('work/n6-7-ocr-brut-campagne/manifeste.json').read_text())\nch=m['chiffre']\nprint('statut', m['statut'], 'traites', ch['documents_traites'], '/', ch['documents_selection … [534 caractères tronqués]`

  ```
statut en_cours traites 6 / 76 ok 6 refus 0 pages 15 car 14402 oct 14822 duree 14.65
controle {'id_absent': {'id': 'absent-neg-0000000000', 'code': 'DOCUMENT_INTROUVABLE', 'rc': 1, 'ok_sortie': False, 'txt_crees': 0, 'conforme': True}, 'pdf_absent': {'id': 'pdfabsent-neg-000000', 'code': 'PDF_ABSENT', 'rc': 1, 'ok_sortie': False, 'txt_crees': 0, 'conforme': True}, 'txt_crees_total': 0, 'ok': True}
workers [(0, 1, 1, 14.6), (1, 2, 6, 14.6), (2, 0, 0, 14.6), (3, 0, 0, 14.6), (4, 1, 1, 14.6), (5, 0, 0, 14.6), (6, 0, 0, 14.6), (7, 2, 7, 14.6)]
refus []
6
ven 18 déc 2026 11:51:54 EST
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nfrom tools import ocr_brut_campagne as oc\ndocs, sel = oc.preparer_selection()\npages=[d['pages'] for d in docs]\nimport collections\nbins=collections.Counter()\nfor p in pages:\n    if p==1: bins['1']+=1\n    elif p<= … [552 caractères tronqués]`

  ```
Counter({'1': 37, '21-40': 30, '2-5': 8, '6-10': 1})
docs 20+ [(40, 'f0ad6f4befae6c0c'), (40, 'c7fbabc5cdef3ccc'), (40, 'b69def7c6ef68c9f'), (40, 'b21e396430a652df'), (40, 'b2084b26efdcf02d'), (40, '9e140ab91c994010'), (40, '8cf4b93aba7e1f42'), (40, '8b1454a4f49b76f8'), (40, '86bd3f1f7eca4d90'), (40, '85bd5c4d6e7942d6'), (40, '7d650ac61d911abc'), (40, '7b905367e5355a18'), (40, '73a97aefd86ce845'), (40, '715c16c291760223'), (40, '68cb800c9f00d39d')]
sum 1270
---etat---
7 55 63.435
  ```

### 🤖 Assistant

⏵ Attente de l'avancement de la campagne OCR

- **job_output** `{"job_id": "bash-2613", "wait": true, "timeout_ms": 120000}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport json, pathlib, time\nm=json.loads(pathlib.Path('work/n6-7-ocr-brut-campagne/manifeste.json').read_text())\nch=m['chiffre']\nprint('statut', m['statut'], 'traites', ch['documents_traites'], '/', ch['documents_sel … [480 caractères tronqués]`

  ```
statut en_cours traites 37 / 76 ok 36 refus 1 pages 447 car 737660 duree 191.83
workers [(0, 9, 48, 191.8), (1, 5, 87, 191.8), (2, 4, 43, 191.8), (3, 1, 4, 191.8), (4, 4, 82, 191.8), (5, 2, 44, 191.8), (6, 4, 47, 191.8), (7, 8, 92, 191.8)]
refus [('4167db004ad76d13', 'OCR_VIDE')]
ven 18 déc 2026 11:54:12 EST
36
  ```

### 🤖 Assistant

⏵ Attente de la fin de la campagne (37/76 déjà tracés)

- **job_output** `{"job_id": "bash-2613", "wait": true, "timeout_ms": 180000}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport json, pathlib\nm=json.loads(pathlib.Path('work/n6-7-ocr-brut-campagne/manifeste.json').read_text())\nch=m['chiffre']\nprint('statut', m['statut'], 'traites', ch['documents_traites'], '/', ch['documents_selection … [529 caractères tronqués]`

  ```
statut en_cours traites 68 / 76 ok 67 refus 1 pages 910 car 1439286 duree 379.684
workers [(0, 13, 13, 0, 130, 379.7), (1, 8, 8, 0, 172, 379.7), (2, 5, 5, 0, 83, 379.7), (3, 7, 7, 0, 88, 379.7), (4, 4, 4, 0, 82, 379.7), (5, 13, 13, 0, 134, 379.7), (6, 5, 5, 0, 85, 379.7), (7, 13, 12, 1, 136, 379.7)]
refus [('4167db004ad76d13', 'OCR_VIDE')]
ven 18 déc 2026 11:57:24 EST
8
  ```

### 🤖 Assistant

⏵ Attente des 8 derniers contenus OCR

- **job_output** `{"job_id": "bash-2613", "wait": true, "timeout_ms": 180000}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport json, pathlib\nm=json.loads(pathlib.Path('work/n6-7-ocr-brut-campagne/manifeste.json').read_text())\nch=m['chiffre']\nprint('statut', m['statut'], 'traites', ch['documents_traites'], '/', ch['documents_selection … [552 caractères tronqués]`

  ```
statut en_cours traites 75 / 76 ok 74 refus 1 pages 1190 car 2224620 duree 570.437
workers [(0, 14, 170, 452.7), (1, 8, 172, 570.4), (2, 6, 123, 414.4), (3, 8, 128, 431.3), (4, 5, 122, 414.9), (5, 14, 174, 570.4), (6, 6, 125, 427.4), (7, 14, 176, 441.5)]
refus [('4167db004ad76d13', 'OCR_VIDE')]
ven 18 déc 2026 12:00:33 EST
1936022  0.0       03:48 /usr/bin/python3 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py --id c7fbabc5cdef3ccc
1937928  100       00:01 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr/root/usr/bin/tesseract /tmp/ocr-brut-053kzuz7/page-021.png - -l fra+eng
  ```

### 🤖 Assistant

⏵ Attente du dernier contenu (c7fbabc5cdef3ccc) puis rejeu

- **job_output** `{"job_id": "bash-2613", "wait": true, "timeout_ms": 180000}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport json, pathlib\nm=json.loads(pathlib.Path('work/n6-7-ocr-brut-campagne/manifeste.json').read_text())\nch=m['chiffre']\nprint('statut', m['statut'], 'traites', ch['documents_traites'], '/', ch['documents_selection … [534 caractères tronqués]`

  ```
statut en_cours traites 75 / 76 ok 74 refus 1 pages 1190 car 2224620 duree 570.437
stabilite None
refus [('4167db004ad76d13', 'OCR_VIDE', '53 caractère(s) OCR (< 50) : /home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf')]
ven 18 déc 2026 12:03:40 EST
1931771  0.0       12:43 bash -c cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && mkdir -p work/n6-7-ocr-brut-campagne && python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3 > work/n6-7-ocr-brut-campagne/campagne.log 2>&1; echo "EXIT=$?" >> work/n6-7-ocr-brut-campagne/campagne.log
1931781  0.0       12:43 python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3
1936022  0.0       06:55 /usr/bin/python3 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py --id c7fbabc5cdef3ccc
1938917  100       00:10 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr/root/usr/bin/tesseract /tmp/ocr-brut-053kzuz7/page-037.png - -l fra+eng
---log---
  ```

### 🤖 Assistant

⏵ Attente de la fin du dernier document puis rejeu de stabilité

- **job_output** `{"job_id": "bash-2613", "wait": true, "timeout_ms": 180000}`

  ```
(no new output)
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Contrôle du manifeste final, des fichiers et de l'intégrité

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport json, pathlib\np=pathlib.Path('work/n6-7-ocr-brut-campagne/manifeste.json')\nm=json.loads(p.read_text())\nprint('statut', m['statut'], 'date', m['date'])\nprint('chiffre', json.dumps(m['chiffre'], ensure_ascii=F … [1089 caractères tronqués]`

  ```
statut termine_avec_refus date 2026-12-18T17:04:16+00:00
chiffre {"documents_selection": 76, "documents_traites": 76, "documents_ok": 75, "refus": 1, "taux_succes": 0.9868, "pages": 1230, "caracteres": 2650025, "octets": 2753315, "duree_totale_s": 799.343, "somme_durees_documents_s": 3949.981, "duree_moyenne_document_wall_s": 51.973, "duree_worker_min_s": 414.421, "duree_worker_max_s": 797.695, "debit_pages_par_s": 1.539}
selection {'n_documents_fra': 186, 'n_hash_uniques': 76, 'n_selectionnes': 76, 'n_attendu': 76, 'conforme_attendu': True, 'pages_declarees_total': 1270}
workers [(0, 14, 14, 0, 170, 452.655, 452.602), (1, 9, 9, 0, 212, 797.695, 797.645), (2, 6, 6, 0, 123, 414.421, 414.39), (3, 8, 8, 0, 128, 431.306, 431.268), (4, 5, 5, 0, 122, 414.927, 414.905), (5, 14, 14, 0, 174, 570.435, 570.357), (6, 6, 6, 0, 125, 427.406, 427.377), (7, 14, 13, 1, 176, 441.502, 441.437)]
refus [('4167db004ad76d13', 'OCR_VIDE', '53 caractère(s) OCR (< 50) : /home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf', '/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Impor
… [2887 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification indépendante des 75 fichiers et du refus

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport json, pathlib, hashlib\nbase=pathlib.Path('work/n6-7-ocr-brut-campagne')\nm=json.loads((base/'manifeste.json').read_text(encoding='utf-8'))\njson.dumps(m, ensure_ascii=False, allow_nan=False)\ntxts={p.name for p … [1469 caractères tronqués]`

  ```
ok 75 refus 1 txt 75 bad []
totaux recalcules 1230 2650025 2753315
totaux manifeste 1230 2650025 2753315
fichiers manquants [] extra []
refus fichier present False
tous champs requis True
refus detail [('4167db004ad76d13', 'OCR_VIDE', 40, '/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf')]
---test---
----------------------------------------------------------------------
Ran 6 tests in 0.459s

OK
---git status---
 M docs/README.md
 M docs/implantation/plan-4-fpga-40g.md
 M docs/methode/continuite.md
 M docs/methode/mission.md
 M docs/methode/organisation-du-depot.md
 M docs/pilotage/README.md
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/backlog/index.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/interlingua-6-chantiers.md
 M docs/pilotage/manques.md
 M docs/pilotage/natif-plan.md
 M docs/pilotage/plan-interactions.md
 M docs/pilotage/roadmap-a-moteur.md
 M docs/pilotage/roadmap-n-natif.md
 M docs/pilotage/roadmap.md
 M docs/produit/interactions.md
 M docs/theorie/glossaire.md
 M docs/theorie/interact
… [378 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Génération du JSON strict de la campagne

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, pathlib\nbase = pathlib.Path('work/n6-7-ocr-brut-campagne')\nman = json.loads((base / 'manifeste.json').read_text(encoding='utf-8'))\nch = man['chiffre']\nst = man['stabilite']\nws = man['workers']\nref … [2894 caractères tronqués]`

  ```
JSON écrit reports/n6-7-ocr-brut-campagne.json 65825 octets ; clés ['tache', 'statut', 'date', 'chiffre', 'selection', 'documents', 'refus', 'ids_sans_txt', 'ids_manquants_temporel', 'workers', 'stabilite', 'controle_negatif', 'dispositif', 'limites']
chiffre {"documents_selection": 76, "documents_traites": 76, "documents_ok": 75, "refus": 1, "taux_succes": 0.9868, "pages": 1230, "caracteres": 2650025, "octets": 2753315, "duree_totale_s": 799.343, "somme_durees_documents_s": 3949.981, "duree_moyenne_document_wall_s": 51.973, "duree_worker_min_s": 414.421, "duree_worker_max_s": 797.695, "debit_pages_par_s": 1.539, "fichiers_txt": 75, "durees_workers_s": {"0": 452.655, "1": 797.695, "2": 414.421, "3": 431.306, "4": 414.927, "5": 570.435, "6": 427.406, "7": 441.502}, "pages_declarees_selection": 1270, "rejeu_identiques": 3, "rejeu_total": 3, "rejeu_duree_totale_s": 1.643}
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche `reports/rapport-n6-7-ocr-brut-campagne.md`

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-ocr-brut-campagne.md", "content": "# Campagne OCR brut N6.7 — 76 contenus uniques `fra` : 75/76 ok, 1 refus nommé `OCR_VIDE`\n\n> **Statut** : ✅ **campagne lancée et mesurée le 2026-12-18** — les **76/76** contenus u … [5733 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-ocr-brut-campagne.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Contrôles finaux des livrables et nettoyage du temporaire

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && rm -f /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-tmp/avant-campagne-sha256.txt && python3 - <<'PY'\nimport json, pathlib\np = pathlib.Path('reports/n6-7-ocr-brut-campagne.json')\nobj = json.loads(p.read_text(encoding='u … [1147 caractères tronqués]`

  ```
JSON strict OK ; 76 documents ; 1 refus ; 75 txt
md lignes 46
1 # Campagne OCR brut N6.7 — 76 contenus uniques `fra` : 75/76 ok, 1 refus nommé `OCR_VIDE`
2 
3 > **Statut** : ✅ **campagne lancée et mesurée le 2026-12-18** — les **76/76** contenus uniques tentés en 13 min 19 s ; *
4 > **Chiffre** : **75/76 succès** (98,68 %), **1 refus** `OCR_VIDE`, **1 230 pages**, **2 650 025 caractères**, **2 753 3
5 > **Mesure** : `python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3` → `termine_avec_refus: 75 ok, 1 refus / 76 ; p
6 > **Dispositif** : [`../tools/ocr_brut_campagne.py`](../tools/ocr_brut_campagne.py) importe la sélection de `tools/ocr_b
7 > **Contrôle négatif** : id absent `absent-neg-0000000000` → `DOCUMENT_INTROUVABLE`, rc 1, **0 `.txt`** ; PDF inexistant
8 > **Ce qui pourrait le rendre faux** : (1) la ré-OCRisation n'est pas le texte OCR de la campagne d'origine (non stocké)
9 > **Limites** : pas de comparaison au texte OCR d'origine non stocké ; un seul refus nommé (`OCR_VIDE`) sans ré-essai av
10 > **Prochaine action** : statuer sur `4167db004ad76d13` (`001.0 f1556658616.pdf`, 40 p., OCR quasi vide : refus document
fichiers sortie 77 txt 75
work/ocr-tmp restes campagne []

… [780 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat au parent puis rapport final

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Résultat N6.7 campagne OCR brut (76 contenus fra uniques) — terminé, partiel honnête 75/76 + 1 refus nommé.\n\nFichiers créés (aucun fichier existant modifié, aucun commit/git add) :\n- tools/ocr_brut_campagne.py (sélection identique à … [2244 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — 76/76 contenus `fra` uniques tentés, **75/76 stockés** (75 `.txt`, 1 230 pages, 2 650 025 caractères, 2 753 315 octets), **1 refus nommé `OCR_VIDE`** (`4167db004ad76d13`, `001.0 f1556658616.pdf`, 40 p. déclarées), 0 non tenté, aucun `.txt` fantôme.
2. fichiers — `tools/ocr_brut_campagne.py`, `tools/tests/test_ocr_brut_campagne.py`, `reports/rapport-n6-7-ocr-brut-campagne.md`, `reports/n6-7-ocr-brut-campagne.json`, `work/n6-7-ocr-brut-campagne/` (75 `.txt` + `manifeste.json` + `campagne.log`) ; `tools/ocr_brut.py` et `work/n6-7-ocr-brut/` intacts (sha256 identiques avant/après).
3. mesure — `python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3` → `termine_avec_refus: 75 ok, 1 refus / 76 ; pages=1230 caracteres=2650025 octets=2753315 duree_totale_s=799.343` (13 min 19 s) ; durées workers 0→7 : 452,655 / 797,695 / 414,421 / 431,306 / 414,927 / 570,435 / 427,406 / 441,502 s ; rejeu `3/3 identiques` (1,643 s) ; vérification indépendante des 75 sha256/octets/caractères/pages : 0 écart ; tests 6/6 OK (0,44 s).
4. contrôle négatif — id absent `absent-neg-0000000000` → `DOCUMENT_INTROUVABLE`, rc 1, **0 `.txt`** ; PDF inexistant `pdfabsent-neg-000000` → `PDF_ABSENT`, rc 1, **0 `.txt`** ; test sha256 incohérent → `INCOHERENCE_SORTIE`, aucun `.txt` final.
5. ce qui pourrait le rendre faux — texte OCR d'origine non stocké (pas de comparaison bit à bit) ; rejeu limité à 3 documents courts ; le refus `OCR_VIDE` laisse 1 contenu sur 76 sans `.txt` ; `--pages-max 40` plafonne ; durées/horodatages non déterministes et CPU partagé.
6. limites — non testé : comparaison au texte OCR d'origine, ré-essai du refus avec prétraitement, rejeu des 75 documents, OCR réel dans les tests unitaires (runner factice + contrôle négatif réel seulement).
7. prochaine action — statuer sur `4167db004ad76d13` (`001.0 f1556658616.pdf`, 40 p., OCR quasi vide) : refus documenté ou prétraitement dédié, puis clore N6.7.
8. diff d'état — Campagne OCR brut N6.7 : 76 contenus `fra` uniques tentés en parallèle (8 workers CPU), 75 `.txt` stockés (1 230 pages, 2 650 025 caractères), 1 refus nommé `OCR_VIDE` (`4167db004ad76d13`), rejeu 3/3 identique ; manifeste et JSON dans `work/n6-7-ocr-brut-campagne/` et `reports/`.
9. commit — aucun.
10. blocage — aucun (1 refus nommé `OCR_VIDE` documenté, campagne terminée sans id non tenté).

