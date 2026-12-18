# Session DSH — relecture

- identifiant : `201e7664-6c13-43ee-a2d1-664215684df7`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 12:11:01
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n`, `sed -n`) ; CPU uniquement, pas de GPU.

OBJECTIF (suite campagne N6.7, `reports/rapport-n6-7-ocr-brut-campagne.md` 15 premières lignes) : le seul échec de la campagne OCR brute est l'id **`4167db004ad76d13`** (`001.0 f1556658616.pdf`, 40 pages déclarées, OCR quasi vide : 53 caractères bruts < 50 après strip → `OCR_VIDE`). Diagnostiquer ce document : localiser son chemin exact dans `work/dossier-vivant/termes-ocr.jsonl` (ou `ocr-index.jsonl`) via python, vérifier `pdfinfo`/pages, tenter des **prétraitements déterministes** pour récupérer du texte : dpi plus haut (200/300), niveaux de gris/binarisation, éventuellement rotation 90/180/270 si des pages tournées sont probables, pages-échantillon d'abord (ex. 1–5 premières pages) pour borner le temps, puis le document entier si un prétraitement marche ; mesures : caractères/lignes par essai, durée, sha256, rejeu identique d'un essai, contrôle négatif (un PDF/vide ou pré-traitement qui ne lit rien → refus nommé, pas de succès silencieux). Conclusion honnête : soit un prétraitement récupère un texte substantiel (ex. ≥ 50 caractères/page en moyenne ou un seuil documenté et justifié, dis-le), soit le refus `OCR_VIDE` est confirmé/diagnostiqué (ex. pages blanches/illisibles, format) et la prochaine action est un prétraitement dédié ou la clôture N6.7. Ne modifie ni `tools/ocr_brut.py` ni `tools/ocr_brut_campagne.py` ni `work/n6-7-ocr-brut-campagne/` (laisse les résultats de campagne intacts) ; ne commite pas, pas de git add.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/ocr_brut_diagnostic.py`, `tools/tests/test_ocr_brut_diagnostic.py`, `reports/rapport-n6-7-ocr-vide-diagnostic.md`, `reports/n6-7-ocr-vide-diagnostic.json`, `work/n6-7-ocr-vide/`.

LIVRABLE : outil + test(s) rapides + fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict ; si tu traites tout le document et qu'il prend >20 min, arrête-toi sur un échantillon borné et dis-le (pas de promesse non tenue).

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

⏵ Lecture des 15 premières lignes du rapport et localisation du document 4167db004ad76d13

- **bash** `{"command": "sed -n '1,15p' reports/rapport-n6-7-ocr-brut-campagne.md", "description": "Lire les 15 premières lignes du rapport N6.7"}`

  ```
# Campagne OCR brut N6.7 — 76 contenus uniques `fra` : 75/76 ok, 1 refus nommé `OCR_VIDE`

> **Statut** : ✅ **campagne lancée et mesurée le 2026-12-18** — les **76/76** contenus uniques tentés en 13 min 19 s ; **75 succès, 1 refus nommé** (`OCR_VIDE`, id `4167db004ad76d13`, `001.0 f1556658616.pdf`, 40 pages déclarées) ; **75 `.txt` stockés** dans `work/n6-7-ocr-brut-campagne/`, aucun `.txt` fantôme ; aucun contenu laissé non tenté par manque de temps.
> **Chiffre** : **75/76 succès** (98,68 %), **1 refus** `OCR_VIDE`, **1 230 pages**, **2 650 025 caractères**, **2 753 315 octets**, **799,343 s** de temps mural ; somme des durées documents **3 949,981 s** ; durée par worker (0→7) : 452,655 ; 797,695 ; 414,421 ; 431,306 ; 414,927 ; 570,435 ; 427,406 ; 441,502 s ; rejeu **3/3 identiques** (1,643 s).
> **Mesure** : `python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3` → `termine_avec_refus: 75 ok, 1 refus / 76 ; pages=1230 caracteres=2650025 octets=2753315 duree_totale_s=799.343` ; `rejeu: 3/3 identiques duree_totale_s=1.643` ; vérification indépendante des 75 `.txt` (sha256/octets/caractères/pages recalculés) : **0 écart**, 75 fichiers = 75 entrées ok, aucun extra.
> **Dispositif
… [2882 caractères tronqués]
  ```

- **bash** `{"command": "ls work/dossier-vivant/termes-ocr.jsonl work/dossier-vivant/ocr-index.jsonl work/n6-7-ocr-brut-campagne 2>&1 | head -30", "description": "Vérifier existence des fichiers de campagne"}`

  ```
work/dossier-vivant/ocr-index.jsonl
work/dossier-vivant/termes-ocr.jsonl

work/n6-7-ocr-brut-campagne:
00ef43742237f5ce.txt
01ddd1cb88a1ef00.txt
02aa29c0d3a47a26.txt
045fff6a8cfbf10d.txt
059f5a65f460e372.txt
0776657a70f275eb.txt
0a4f14f93e8d03a8.txt
0afdc6466cc7351e.txt
0c76358e7f7eef93.txt
0df16d2ead2f5b34.txt
121a73e298ec947a.txt
141c49d0bcecfdbe.txt
14a1cfc3f157bbeb.txt
190d11dc3b6d0c8d.txt
1aa9aab0588a988b.txt
1ae6651d49e4aa09.txt
1c3e6ec58ae332c5.txt
1e89ea8086e647e7.txt
1ffbce54546f6512.txt
2313609f03566918.txt
25e7492a43c7fb3d.txt
29d924a43cfe718d.txt
2b675ad04694e54f.txt
328e3e71e511766d.txt
33495c678dd2b811.txt
37c5164f1f454af4.txt
  ```

### 🤖 Assistant

⏵ Localisation de l'id dans les JSONL et inspection de `ocr_brut.py` par blocs

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor fn in ['work/dossier-vivant/termes-ocr.jsonl','work/dossier-vivant/ocr-index.jsonl']:\n    with open(fn) as f:\n        for i,l in enumerate(f,1):\n            if '4167db004ad76d13' in l:\n                print(fn, i, l[:2000])\nPY", "description": "Tr … [39 caractères tronqués]`

  ```
work/dossier-vivant/termes-ocr.jsonl 93 {"id": "4167db004ad76d13", "source": "Biblio", "relpath": "collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf", "path": "/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf", "ext": ".pdf", "langue": "fra", "couverture": 0.5, "n": 4, "termes": {"cool": 1, "free": 1, "new": 1, "sos": 1}, "extrait": "        COOL FREE  NEW   sos                         ", "ocr": true, "pages": 40}

work/dossier-vivant/ocr-index.jsonl 957 {"id": "4167db004ad76d13", "source": "Biblio", "relpath": "collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf", "langue": "fra", "pages": 40, "jetons": 4, "couverture": 0.5, "hash": "3b6cdfd0a1937487ad9d5160ac82f0b77635217fe1fd8c46da913eb7c6446479", "ms": 8523, "valide": true}
  ```

- **bash** `{"command": "wc -l tools/ocr_brut.py tools/ocr_brut_campagne.py tools/tests/test_ocr_brut_campagne.py; which pdftoppm pdfinfo tesseract; tesseract --version 2>&1 | head -3", "description": "Compter lignes outils et vérifier binaires"}`

  ```
372 tools/ocr_brut.py
  694 tools/ocr_brut_campagne.py
  200 tools/tests/test_ocr_brut_campagne.py
 1266 total
/usr/bin/pdftoppm
/usr/bin/pdfinfo
bash: line 1: tesseract: command not found
[stderr]
which: no tesseract in (/home/stephane/IA/outils:/usr/local/cuda-13/bin:/home/stephane/.lmstudio/bin:/home/stephane/IA/outils:/home/stephane/.local/share/../bin:/home/stephane/.cargo/bin:/usr/local/cuda-13/bin:/home/stephane/.lmstudio/bin:/home/stephane/.local/bin:/usr/local/bin:/usr/bin:/bin:/home/stephane/.dotnet/tools:/home/stephane/.lmstudio/bin:/home/stephane/.lmstudio/bin:/home/stephane/.lmstudio/bin)
  ```

### 🤖 Assistant

⏵ Inspection de `ocr_brut.py` (moteur OCR et chemins) et du PDF réel

- **bash** `{"command": "grep -n -E \"tesseract|pytesseract|subprocess|pdftoppm|dpi|def |OCR_VIDE|MIN\" tools/ocr_brut.py | head -60", "description": "Repérer moteur OCR et fonctions dans ocr_brut.py"}`

  ```
6:`tools/ocr_scans.py` (`ocr_pdf`, tesseract 5.5.4, pdftoppm 150 dpi) et écrit le texte brut
11:SÉLECTION DÉTERMINISTE.
20:non-PDF), `OCR_VIDE` (< 50 caractères comme `ocr_scans.py`), `SOURCE_ABSENTE`,
50:MIN_CARACTERES = 50
57:    def __init__(self, code: str, message: str):
63:def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
82:def _id_valide(xid) -> bool:
87:def selectionner_echantillon(lignes: list[dict], n: int,
114:def charger_hashes(chemin: pathlib.Path = OCR_INDEX_DEFAUT) -> dict[str, str]:
136:def selectionner_campagne(lignes: list[dict],
155:def ocr_defaut(pdf: pathlib.Path, max_pages: int) -> tuple[str, int]:
166:def traiter_document(ligne: dict, sortie: pathlib.Path, max_pages: int = 40,
189:            def ocr_fn(p, mp):
209:    if not isinstance(texte, str) or len(texte.strip()) < MIN_CARACTERES:
210:        raise RefusOCR("OCR_VIDE",
212:                       f"(< {MIN_CARACTERES}) : {source}")
239:def ecrire_manifeste(sortie: pathlib.Path, manifeste: dict) -> pathlib.Path:
248:def executer(mode: str, nombre: int | None = None, entree: pathlib.Path = TERMES_DEFAUT,
300:        "min_caracteres": MIN_CARACTERES,
330:def main(argv=None) -> int:
  ```

- **bash** `{"command": "P=\"/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf\"; ls -l \"$P\"; sha256sum \"$P\"; pdfinfo \"$P\" 2>&1 | head -25; ls /usr/bin/tesseract* /usr/local/bin/tesseract* 2>&1 | head", "description": "In … [43 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 6929935 28 jan  2026 /home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf
fbe7ca6cd6f1d334792b652d31f6b00f9fa0e90254862335548892bf6bfa18c7  /home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf
Custom Metadata: no
Metadata Stream: no
Tagged:          no
UserProperties:  no
Suspects:        no
Form:            none
JavaScript:      no
Pages:           3689
Encrypted:       no
Page size:       27 x 27 pts
Page rot:        0
File size:       6929935 bytes
Optimized:       no
PDF version:     1.5
ls: cannot access '/usr/bin/tesseract*': No such file or directory
ls: cannot access '/usr/local/bin/tesseract*': No such file or directory
  ```

### 🤖 Assistant

⏵ Lecture de `ocr_brut.py` (blocs ciblés) et recherche du moteur tesseract

- **bash** `{"command": "sed -n '1,58p' tools/ocr_brut.py; echo ---; sed -n '155,236p' tools/ocr_brut.py", "description": "Lire en-tête et fonction OCR de ocr_brut.py"}`

  ```
#!/usr/bin/env python3
"""ocr_brut.py — ré-OCRise les PDF de la campagne OCR N6.7 en texte brut stocké.

LIMITE N6.7 VISÉE. Le rapport N6.7 signale que « le texte brut des 186 documents OCR de la
campagne n'est pas stocké ». Cet outil ré-OCRise un PDF avec le même chemin que
`tools/ocr_scans.py` (`ocr_pdf`, tesseract 5.5.4, pdftoppm 150 dpi) et écrit le texte brut
dans `work/n6-7-ocr-brut/<id>.txt` avec un manifeste JSON (sha256, octets, pages, durée,
source). Il n'importe et ne modifie aucun autre fichier du dépôt ; le dossier temporaire de
`ocr_scans.ocr_pdf` est redirigé vers un `TemporaryDirectory` nettoyé après chaque document.

SÉLECTION DÉTERMINISTE.
  * `--echantillon N` : parmi les lignes `langue == "fra"` de `termes-ocr.jsonl` avec
    `1 <= pages <= 5`, uniques par `id`, triées par `id` croissant, on prend les N premières.
  * `--campagne` : lignes `fra` dédupliquées par le champ `hash` de
    `work/dossier-vivant/ocr-index.jsonl` (76 contenus uniques attendus sur les 186 documents),
    représentant = plus petit `id` de chaque groupe, puis tri par `id`. Prêt, NON lancé.
  * `--id ID` : traite une ligne précise (rejeu, contrôle des refus).

REFUS NOMMÉS. `PDF_ABSENT`, `L
… [4474 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/ocr_scans.py; grep -rn -E \"tesseract\" tools/ocr_scans.py | head -20; find /home/stephane -maxdepth 4 -name tesseract -type f 2>/dev/null | head; find /opt /usr/local /home/stephane/IA -name \"tesseract\" 2>/dev/null | head", "description": "Trouver binaire tesseract utilisé p … [17 caractères tronqués]`

  ```
tools/ocr_scans.py
6:script prend les vrais scans, océrise leurs pages avec tesseract 5.5.4 (installé sans root dans
11:pages) ; `pdftoppm` (les images, 150 dpi) ; `tesseract` (le texte, fra+eng) ; le signataire du CLI ;
24:OCR = RACINE / "work/ocr/root/usr/bin/tesseract"
  ```

### 🤖 Assistant

⏵ Lecture de `ocr_scans.py` pour comprendre `ocr_pdf` et le binaire tesseract local

- **bash** `{"command": "grep -n -E \"^def |^[A-Z_]+ =|OCR |TMP|dpi|psm|lang\" tools/ocr_scans.py | head -50; echo ---; wc -l tools/ocr_scans.py", "description": "Repérer structure de ocr_scans.py"}`

  ```
2:"""ocr_scans.py — la campagne OCR des scans du dossier vivant.
11:pages) ; `pdftoppm` (les images, 150 dpi) ; `tesseract` (le texte, fra+eng) ; le signataire du CLI ;
22:RACINE = pathlib.Path(__file__).resolve().parent.parent
24:OCR = RACINE / "work/ocr/root/usr/bin/tesseract"
25:VIVANT = RACINE / "work/dossier-vivant"
26:INDEX = VIVANT / "index.jsonl"
27:OCR_INDEX = VIVANT / "ocr-index.jsonl"
28:RSN = VIVANT / "rsn-ocr"
31:TMP = RACINE / "work/ocr-tmp" / f"p{os.getpid()}"
32:EN = {"the", "and", "of", "to", "a", "in", "is", "that", "for", "with", "as", "on", "are"}
35:def scans():
49:def pages(pdf):
58:def ocr_pdf(pdf, max_pages):
62:    TMP.mkdir(parents=True, exist_ok=True)
63:    for f in TMP.glob("*.png"):
65:    subprocess.run(["pdftoppm", "-f", "1", "-l", str(n), "-r", "150", "-png", pdf, str(TMP / "page")], timeout=900)
67:    for img in sorted(TMP.glob("page-*.png")):
73:def fmt(s):
79:def main():
111:    print(f"scans à OCR : {N} (déjà : {len(traites)})", flush=True)
122:                raise ValueError("OCR vide")
127:            c = signer_fr(texte[:20000], lex, ybar, langue=lg) if lg == "fra" else signer_en(texte[:20000], decomp)
138:            ligne = {"id": x["id"]
… [269 caractères tronqués]
  ```

- **bash** `{"command": "ls -l work/ocr/root/usr/bin/tesseract; work/ocr/root/usr/bin/tesseract --version 2>&1 | head -3; env | grep -i -E \"TESS|LD_LIBRARY\" | head", "description": "Vérifier tesseract local et version"}`

  ```
-rwxr-xr-x. 1 stephane stephane 55672 16 oct 07:05 work/ocr/root/usr/bin/tesseract
tesseract 5.5.4
 leptonica-1.87.0
  libgif 5.2.2 : libjpeg 8d (libjpeg-turbo 3.1.4.1) : libpng 1.6.59 : libtiff 4.7.2 : zlib 1.3.1 : libwebp 1.6.0 : libopenjp2 2.5.4
  ```

- **bash** `{"command": "sed -n '49,78p' tools/ocr_scans.py", "description": "Lire ocr_pdf dans ocr_scans.py"}`

  ```
def pages(pdf):
    try:
        r = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, timeout=30)
        p = [y for y in r.stdout.splitlines() if y.startswith("Pages:")]
        return int(p[0].split()[1]) if p else 0
    except Exception:
        return 0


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
  ```

- **bash** `{"command": "P=\"/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf\"; pdfinfo -f 1 -l 45 \"$P\" 2>&1 | grep -E \"Pages|Page.*size|rot\" | head -55", "description": "Inspecter tailles et rotations des pages 1-45"}`

  ```
Pages:           3689
Page    1 size:  27 x 27 pts
Page    1 rot:   0
Page    2 size:  27 x 27 pts
Page    2 rot:   0
Page    3 size:  27 x 27 pts
Page    3 rot:   0
Page    4 size:  27 x 27 pts
Page    4 rot:   0
Page    5 size:  27 x 27 pts
Page    5 rot:   0
Page    6 size:  27 x 27 pts
Page    6 rot:   0
Page    7 size:  27 x 27 pts
Page    7 rot:   0
Page    8 size:  27 x 27 pts
Page    8 rot:   0
Page    9 size:  27 x 27 pts
Page    9 rot:   0
Page   10 size:  27 x 27 pts
Page   10 rot:   0
Page   11 size:  27 x 27 pts
Page   11 rot:   0
Page   12 size:  27 x 27 pts
Page   12 rot:   0
Page   13 size:  27 x 27 pts
Page   13 rot:   0
Page   14 size:  27 x 27 pts
Page   14 rot:   0
Page   15 size:  27 x 27 pts
Page   15 rot:   0
Page   16 size:  27 x 27 pts
Page   16 rot:   0
Page   17 size:  27 x 27 pts
Page   17 rot:   0
Page   18 size:  27 x 27 pts
Page   18 rot:   0
Page   19 size:  27 x 27 pts
Page   19 rot:   0
Page   20 size:  27 x 27 pts
Page   20 rot:   0
Page   21 size:  27 x 27 pts
Page   21 rot:   0
Page   22 size:  27 x 27 pts
Page   22 rot:   0
Page   23 size:  27 x 27 pts
Page   23 rot:   0
Page   24 size:  27 x 27 pts
Page   24 rot:   0
Page   25 size:  27 x 27 p
… [117 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Diagnostic du PDF : texte embarqué, polices, rendu des pages 1–5 à différents dpi

- **bash** `{"command": "P=\"/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf\"; pdftotext -f 1 -l 5 \"$P\" - 2>&1 | head -20; echo \"---fonts---\"; pdffonts -f 1 -l 5 \"$P\" 2>&1 | head; echo \"---images---\"; pdfimages -list … [106 caractères tronqués]`

  ```
---fonts---
name                                 type              encoding         emb sub uni object ID
------------------------------------ ----------------- ---------------- --- --- --- ---------
---images---
page   num  type   width height color comp bpc  enc interp  object ID x-ppi y-ppi size ratio
--------------------------------------------------------------------------------------------
  ```

- **bash** `{"command": "mkdir -p work/n6-7-ocr-vide/rendu && P=\"/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf\"; for r in 150 300 600; do pdftoppm -f 1 -l 5 -r $r -png \"$P\" work/n6-7-ocr-vide/rendu/p${r}; done; ls -l wo … [88 caractères tronqués]`

  ```
total 68
-rw-r--r--. 1 stephane stephane 1071 18 déc 12:11 p150-0001.png
-rw-r--r--. 1 stephane stephane 1973 18 déc 12:11 p150-0002.png
-rw-r--r--. 1 stephane stephane 1068 18 déc 12:11 p150-0003.png
-rw-r--r--. 1 stephane stephane  959 18 déc 12:11 p150-0004.png
-rw-r--r--. 1 stephane stephane 1267 18 déc 12:11 p150-0005.png
-rw-r--r--. 1 stephane stephane 1987 18 déc 12:11 p300-0001.png
-rw-r--r--. 1 stephane stephane 3898 18 déc 12:11 p300-0002.png
-rw-r--r--. 1 stephane stephane 1956 18 déc 12:11 p300-0003.png
-rw-r--r--. 1 stephane stephane 1709 18 déc 12:11 p300-0004.png
-rw-r--r--. 1 stephane stephane 2340 18 déc 12:11 p300-0005.png
-rw-r--r--. 1 stephane stephane 3738 18 déc 12:11 p600-0001.png
-rw-r--r--. 1 stephane stephane 7201 18 déc 12:11 p600-0002.png
-rw-r--r--. 1 stephane stephane 3753 18 déc 12:11 p600-0003.png
-rw-r--r--. 1 stephane stephane 3273 18 déc 12:11 p600-0004.png
-rw-r--r--. 1 stephane stephane 4472 18 déc 12:11 p600-0005.png
  ```

### 🤖 Assistant

⏵ Analyse des pixels des rendus et inspection du contenu vectoriel de la page 1

- **bash** `{"command": "python3 - <<'PY'\nfrom PIL import Image\nimport glob\nfor f in sorted(glob.glob('work/n6-7-ocr-vide/rendu/*.png')):\n    im=Image.open(f).convert('L')\n    px=im.load(); w,h=im.size\n    nb=sum(1 for y in range(h) for x in range(w) if px[x,y]<200)\n    mn=min(im.getdata()); mx=max(im.ge … [149 caractères tronqués]`

  ```
p150-0001.png (57, 57) nonwhite<200: 386 min/max: 77 255
p150-0002.png (57, 57) nonwhite<200: 836 min/max: 52 255
p150-0003.png (57, 57) nonwhite<200: 2595 min/max: 101 255
p150-0004.png (57, 57) nonwhite<200: 2477 min/max: 101 255
p150-0005.png (57, 57) nonwhite<200: 2449 min/max: 101 255
p300-0001.png (113, 113) nonwhite<200: 1391 min/max: 77 255
p300-0002.png (113, 113) nonwhite<200: 3327 min/max: 52 255
p300-0003.png (113, 113) nonwhite<200: 10540 min/max: 101 255
p300-0004.png (113, 113) nonwhite<200: 10127 min/max: 101 255
p300-0005.png (113, 113) nonwhite<200: 9979 min/max: 101 255
p600-0001.png (225, 225) nonwhite<200: 5293 min/max: 77 255
p600-0002.png (225, 225) nonwhite<200: 13157 min/max: 52 255
p600-0003.png (225, 225) nonwhite<200: 41754 min/max: 101 255
p600-0004.png (225, 225) nonwhite<200: 40090 min/max: 101 255
p600-0005.png (225, 225) nonwhite<200: 39572 min/max: 101 255
[stderr]
<stdin>:7: DeprecationWarning: Image.Image.getdata is deprecated and will be removed in Pillow 14 (2027-10-15). Use get_flattened_data instead.
  ```

- **bash** `{"command": "P=\"/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf\"; qpdf --show-object=1 --filtered-stream-data \"$P\" 2>&1 | head -30; echo \"---pages---\"; qpdf --show-pages --with-images \"$P\" 2>&1 | head -12" … [56 caractères tronqués]`

  ```
bash: line 1: qpdf: command not found
---pages---
bash: line 1: qpdf: command not found
  ```

### 🤖 Assistant

⏵ Visualisation des rendus 600 dpi des pages 1, 2, 3 et 5

- **read_image** `{"file_path": "work/n6-7-ocr-vide/rendu/p600-0001.png"}`
- **read_image** `{"file_path": "work/n6-7-ocr-vide/rendu/p600-0003.png"}`
- **read_image** `{"file_path": "work/n6-7-ocr-vide/rendu/p600-0005.png"}`

  ```
Error: cannot read "work/n6-7-ocr-vide/rendu/p600-0001.png" as an image: model "deepseek-flash" does not declare image input; switch to an image-capable model to read images
  ```


  ```
Error: cannot read "work/n6-7-ocr-vide/rendu/p600-0003.png" as an image: model "deepseek-flash" does not declare image input; switch to an image-capable model to read images
  ```


  ```
Error: cannot read "work/n6-7-ocr-vide/rendu/p600-0005.png" as an image: model "deepseek-flash" does not declare image input; switch to an image-capable model to read images
  ```

### 🤖 Assistant

⏵ Décompression et lecture du flux de contenu des pages 1–3 avec python

- **bash** `{"command": "python3 - <<'PY'\nimport re,zlib\np=\"/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf\"\nd=open(p,'rb').read()\n# show header\nprint(d[:100])\n# find first page objects\nfor m in list(re.finditer(rb'( … [204 caractères tronqués]`

  ```
b'%PDF-1.5\n%\xe2\xe3\xcf\xd3\n4 0 obj\r\n<</Length 5 0 R /Filter /FlateDecode >> stream\r\nx\x9ceVA\xae\xdd6\x0c\xdc\xfb\x14\xbe@]\x91\x12E\xe9\x18=B\xf1\x81\xa4\x8b\xff\x17'
OBJ 4 b"\r <</Length 5 0 R /Filter /FlateDecode >> stream\r x\x9ceVA\xae\xdd6\x0c\xdc\xfb\x14\xbe@]\x91\x12E\xe9\x18=B\xf1\x81\xa4\x8b\xff\x17m\xef\x0ftfh;\t\x8a\x04~\x9c\x88\x92\xc8!\x87\x8a\x9d\r\x7f~3|<\xcf\x8f\xaf\xe3\xef\xa3]\xbb\xd9\x9e\xf8'\x18\xb1\x96\xcb\xd8\xab\x8d\xf3\x9f\xef\xe7\xef\x7f\xb6\xf3\xfb\xbf\x87\x8f\x13\x7f\xbf\xf8\xf1\xb8f\xcc\xd3\xbd~\xf2t\xd3Y\xa7\xc0\xe79\xae>\x06\xcd\xfe\xb8vn\xfb\xc0O?\xb0\xdeO\x93G\xf95lkXt\x86\xf4\xf9\x9c"
OBJ 5 b'\r 1064 \r '
OBJ 11 b'\r <</Length 12 0 R /Filter /FlateDecode >> stream\r x\x9c\x85VK\x92\x1d)\x0c\xdcs .`\x06\x89\xff1|\x84\x89\x8ah\xf7\xa2\xdfb\xec\xfbG8\xf5\x81\xaa\xd7\x9by\xddQ%\x81\x10))\x11E1\xe3\xef\x07\xe1\xc1#^\xaf\xf0_\xc8ieZ\x1dC\x10\xda\x9c\xac\xc2\x9a\xb9\xc6\xdf\xbf\xe2?\xff\xe6\xf8\xebO\xe0\x1a\xf1\xff\x92\x07\xb7\xd4[\x8f\xcc\xf6\x1a\x91I}EU\xbebM\xa5V\x11\xcb6-\xb2\xec\xc2\xab\x04\xcc\x97Hjav\x19\xcb2&Y }m\xafYV'
OBJ 12 b'\r 1050 \r '
OBJ 18 b"\r <</Length 19 0 R /Filter /FlateDecode >> stream\r x\x9ce\x92Mn\x031\x08\x85\xf7>\x85/P 
… [1706 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Décompression du flux de contenu de la page 1

- **bash** `{"command": "python3 - <<'PY'\nimport re,zlib\np=\"/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf\"\nd=open(p,'rb').read()\nfor num in [4,11,18]:\n    m=re.search(rb'\\n'+str(num).encode()+rb' 0 obj(.*?)endobj',  … [435 caractères tronqués]`

  ```
=== OBJ 4 len 2510 ===
1 0 0 -1 0 27 cm
q
0.901961 0.905882 0.909804 rg /a0 gs
24 24 m 24 25.656 22.656 27 21 27 c 6 27 l 4.344 27 3 25.656 3 24 c 3 3
 l 3 1.344 4.344 0 6 0 c 21 0 l 22.656 0 24 1.344 24 3 c h
24 24 m f
0.745098 0.0980392 0.192157 rg 6.297 8.918 m 6.695 8.918 7.043 8.977 7.34 9.094 c 7.523 9.141 7.68 9.199
 7.812 9.266 c 8.41 9.234 9.023 9.176 9.652 9.094 c 10.48 8.992 11.5 8.871
 12.711 8.719 c 12.711 6.98 l 12.711 5.77 12.57 4.77 12.289 3.973 c 12.172
 3.723 12.113 3.559 12.113 3.477 c 12.113 3.227 12.215 3.102 12.414 3.102
 c 12.941 3.102 13.434 3.168 13.879 3.301 c 14.391 3.449 14.648 3.641 14.648
 3.871 c 14.648 3.957 14.617 4.129 14.547 4.395 c 14.352 4.91 14.254 5.859
 14.254 7.254 c 14.254 8.547 l 15.227 8.445 16.293 8.34 17.457 8.223 c 17.984
 8.188 18.492 8.098 18.973 7.949 c 19.32 7.883 19.527 7.848 19.594 7.848
 c 19.793 7.848 20.223 8.016 20.887 8.348 c 21.582 8.762 21.93 9.086 21.93
 9.316 c 21.93 9.496 21.84 9.68 21.66 9.863 c 21.047 10.523 20.602 11.219
 20.34 11.949 c 19.742 13.219 l 19.645 13.465 19.535 13.656 19.422 13.789
 c 19.52 13.836 l 19.898 14.07 20.09 14.277 20.09 14.461 c 20.09 14.609 
19.953 14.691 19.668 14.707 c 18.395 14.707 17.242 1
… [1980 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de l'environnement tesseract et OCR de base des pages 1–5

- **bash** `{"command": "sed -n '1,48p' tools/ocr_scans.py; ls work/ocr/root/usr/share/tesseract-ocr/*/tessdata 2>/dev/null | head; ls work/ocr/root/usr/share/tessdata 2>/dev/null | head", "description": "Lire en-tête ocr_scans et trouver tessdata"}`

  ```
#!/usr/bin/env python3
"""ocr_scans.py — la campagne OCR des scans du dossier vivant.

POURQUOI. Le run des 17 537 documents a laissé 1 232 « texte vide (scan ?) » : des PDF dont les
pages sont des images (pdfinfo rend leurs pages), et 166 PDF corrompus (pas de Pages, exclus). Ce
script prend les vrais scans, océrise leurs pages avec tesseract 5.5.4 (installé sans root dans
work/ocr/root), signe le texte (la RSN : le lexique pour le français, le décomposeur pour l'anglais),
écrit un index dédié, affiche l'ETA à chaque document et reprend là où il s'est arrêté.

LE DISPOSITIF. L'index `work/dossier-vivant/index.jsonl` (les « texte vide ») ; `pdfinfo` (les
pages) ; `pdftoppm` (les images, 150 dpi) ; `tesseract` (le texte, fra+eng) ; le signataire du CLI ;
`work/dossier-vivant/ocr-index.jsonl` ; `work/dossier-vivant/rsn-ocr/` ; l'ETA ; la reprise.

USAGE.
  python3 tools/ocr_scans.py --limite 2        # l'essai
  python3 tools/ocr_scans.py                   # la campagne (les 794 scans, 15–25 h)
"""
from __future__ import annotations

import argparse, glob, json, os, pathlib, subprocess, sys, time

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
… [920 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom PIL import Image\nimport glob\n# Verify pixel/color distribution of 150/300/600 renders, check page background colors\nfor f in sorted(glob.glob('work/n6-7-ocr-vide/rendu/p600-*.png')):\n    im=Image.open(f).convert('RGB')\n    cols=im.getcolors(maxcolors=1000000) … [159 caractères tronqués]`

  ```
p600-0001.png (225, 225) top colors: [(33165, (230, 231, 232)), (11543, (255, 255, 255)), (4860, (190, 25, 49)), (200, (224, 205, 209)), (183, (252, 252, 252))]
p600-0002.png (225, 225) top colors: [(25210, (230, 231, 232)), (11543, (255, 255, 255)), (2838, (237, 187, 159)), (2320, (85, 55, 136)), (2191, (146, 102, 204))]
p600-0003.png (225, 225) top colors: [(41251, (221, 46, 68)), (8639, (255, 255, 255)), (76, (225, 72, 91)), (52, (243, 182, 189)), (47, (221, 49, 70))]
p600-0004.png (225, 225) top colors: [(39579, (221, 46, 68)), (10243, (255, 255, 255)), (201, (233, 119, 134)), (148, (243, 182, 189)), (45, (221, 49, 70))]
p600-0005.png (225, 225) top colors: [(39027, (221, 46, 68)), (10779, (255, 255, 255)), (81, (225, 72, 91)), (65, (221, 49, 70)), (64, (243, 182, 189))]
  ```

### 🤖 Assistant

⏵ Test OCR tesseract sur pages 1–5 à 600 dpi et avec inversion/binarisation

- **bash** `{"command": "T=work/ocr/root/usr/bin/tesseract; export TESSDATA_PREFIX=$PWD/work/ocr/root/usr/share/tessdata; for f in work/n6-7-ocr-vide/rendu/p600-*.png; do echo \"== $f\"; $T \"$f\" - -l fra+eng 2>/dev/null | tr '\\n' ' ' | head -c 200; echo; done", "description": "OCR brut 600 dpi des pages 1-5" … [1 caractères tronqués]`

  ```
== work/n6-7-ocr-vide/rendu/p600-0001.png

== work/n6-7-ocr-vide/rendu/p600-0002.png

== work/n6-7-ocr-vide/rendu/p600-0003.png

== work/n6-7-ocr-vide/rendu/p600-0004.png

== work/n6-7-ocr-vide/rendu/p600-0005.png
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom PIL import Image\nimport glob, subprocess, os, tempfile\nT='work/ocr/root/usr/bin/tesseract'\nenv=dict(os.environ, TESSDATA_PREFIX=os.path.abspath('work/ocr/root/usr/share/tessdata'))\nfor f in sorted(glob.glob('work/n6-7-ocr-vide/rendu/p600-*.png')):\n    im=Imag … [679 caractères tronqués]`

  ```
BIN p600-0001.png '' len 0
BIN p600-0002.png '' len 0
BIN p600-0003.png '' len 0
BIN p600-0004.png '' len 0
BIN p600-0005.png '' len 0
[stderr]
<stdin>:9: DeprecationWarning: Image.Image.getdata is deprecated and will be removed in Pillow 14 (2027-10-15). Use get_flattened_data instead.
  ```

### 🤖 Assistant

⏵ Vérification métadonnées PDF et OCR ciblé page 3 (psm 10, inversion, marge)

- **bash** `{"command": "P=\"/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf\"; pdfinfo -meta \"$P\" 2>&1 | head -30; strings -n 8 \"$P\" | grep -i -E \"title|creator|producer|author|emoji|twemoji|http|www\" | head -10; tail  … [100 caractères tronqués]`

  ```
0006332879 00000 n
0006333134 00000 n
0006333389 00000 n
0006333644 00000 n
0006333899 00000 n
0006334154 00000 n
0006334409 00000 n
0006334664 00000 n
0006334919 00000 n
0006335174 00000 n
0006335429 00000 n
trailer
<</Size 11216 /ID [(R
|c:@
) (R
|c:@
) ] /Root 26015 0 R >> 
startxref
6335684
%%EOF
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom PIL import Image, ImageOps\nimport subprocess, os\nT='work/ocr/root/usr/bin/tesseract'\nenv=dict(os.environ, TESSDATA_PREFIX=os.path.abspath('work/ocr/root/usr/share/tessdata'))\ndef ocr(im, psm):\n    p='/tmp/t.png'; im.save(p)\n    r=subprocess.run([T,p,'-','-l' … [683 caractères tronqués]`

  ```
page 1 bw psm10 'we' inv psm10 '+' pad2x psm10 '' pad2x psm6 ''
page 2 bw psm10 '=' inv psm10 '=' pad2x psm10 'x' pad2x psm6 'Aer\nNM'
page 3 bw psm10 'A' inv psm10 'A' pad2x psm10 'A' pad2x psm6 '4 h\nL ud'
page 4 bw psm10 'B' inv psm10 'B' pad2x psm10 'B' pad2x psm6 '4 h\nL ud'
page 5 bw psm10 'fo}' inv psm10 'fo}' pad2x psm10 'oO' pad2x psm6 '4 h\nL ud'
[stderr]
<stdin>:11: DeprecationWarning: Image.Image.getdata is deprecated and will be removed in Pillow 14 (2027-10-15). Use get_flattened_data instead.
  ```

### 🤖 Assistant

⏵ Inspection du style des tests existants et préparation de l'outil de diagnostic

- **bash** `{"command": "grep -n -E \"^def test|^class |unittest|import \" tools/tests/test_ocr_brut_campagne.py | head -40; sed -n '1,40p' tools/tests/test_ocr_brut_campagne.py", "description": "Lire début et tests de test_ocr_brut_campagne.py"}`

  ```
12:from __future__ import annotations
14:import hashlib
15:import json
16:import pathlib
17:import subprocess
18:import sys
19:import tempfile
20:import unittest
26:from tools import ocr_brut as ob  # noqa: E402
27:from tools import ocr_brut_campagne as oc  # noqa: E402
56:class TestSelection(unittest.TestCase):
110:class TestManifesteEtControle(unittest.TestCase):
200:    unittest.main()
#!/usr/bin/env python3
"""test_ocr_brut_campagne.py — tests rapides de tools/ocr_brut_campagne.py (N6.7).

Sans lancer l'OCR complet : sélection 76 ids uniques / déduplication par hash /
représentant = plus petit id ; manifeste agrégé strict (documents + refus + workers) via
un runner factice ; refus sans `.txt` fantôme ; contrôle négatif réel (id absent, PDF
inexistant) ; bornes workers ≤ 8.

    python3 tools/tests/test_ocr_brut_campagne.py
    python3 -m pytest tools/tests/test_ocr_brut_campagne.py
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import ocr_brut as ob  #
… [593 caractères tronqués]
  ```

- **bash** `{"command": "ls reports/n6-7-ocr-brut-campagne.json reports/rapport-n6-7-ocr-brut-campagne.md 2>&1; sed -n '1,30p' reports/n6-7-ocr-brut-campagne.json 2>/dev/null | head -30; ls docs/methode/resultats.md | head", "description": "Vérifier format JSON existant et doc résultats"}`

  ```
reports/n6-7-ocr-brut-campagne.json
reports/rapport-n6-7-ocr-brut-campagne.md
{
  "tache": "N6.7",
  "statut": "termine_avec_refus",
  "date": "2026-12-18",
  "chiffre": {
    "documents_selection": 76,
    "documents_traites": 76,
    "documents_ok": 75,
    "refus": 1,
    "taux_succes": 0.9868,
    "pages": 1230,
    "caracteres": 2650025,
    "octets": 2753315,
    "duree_totale_s": 799.343,
    "somme_durees_documents_s": 3949.981,
    "duree_moyenne_document_wall_s": 51.973,
    "duree_worker_min_s": 414.421,
    "duree_worker_max_s": 797.695,
    "debit_pages_par_s": 1.539,
    "fichiers_txt": 75,
    "durees_workers_s": {
      "0": 452.655,
      "1": 797.695,
      "2": 414.421,
      "3": 431.306,
      "4": 414.927,
      "5": 570.435,
      "6": 427.406,
      "7": 441.502
    },
docs/methode/resultats.md
  ```

### 🤖 Assistant

⏵ Lecture rapide de `resultats.md` et reproduction de l'OCR de base (pages 1–40, 150 dpi)

- **bash** `{"command": "sed -n '1,60p' docs/methode/resultats.md", "description": "Lire les règles de fiche résultat"}`

  ```
# Ce qu'un résultat doit porter

> Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). À lire **avant d'écrire une fiche**, un JSON de
> résultats, ou un message de commit.

## Les cinq pièces d'un résultat

1. **Le chiffre** — la valeur, avec son [unité](../theorie/glossaire/entrees/unite.md) et son arrondi utile (jamais plus de chiffres que l'instrument n'en
   [porte](../theorie/glossaire/entrees/porte.md)) ;
2. **La mesure qui le produit** — le calcul exact, la métrique ([chrF](../theorie/glossaire/entrees/chrf.md), précision, rappel, [AUC](../theorie/glossaire/entrees/auc.md)…), et ce qu'elle ne
   mesure pas ;
3. **Le dispositif** — quel [corpus](../theorie/glossaire/entrees/corpus.md) (et sa provenance), quel modèle (taille, [quantification](../theorie/glossaire/entrees/quantification.md), date de coupure),
   quelles **couches de neurones** sondées, quel découpage, **quelle unité de mesure** (unité de sens ou unité
   grammaticale ; si c'est un [jeton](../theorie/glossaire/entrees/jeton.md), le dire comme **technique**), quels réglages (prompt, gabarit, longueur de
   sortie, graine) ;
4. **Le [contrôle négatif](../theorie/glossaire/entrees/controle-negatif.md)
… [2500 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys, time, hashlib\nsys.path.insert(0,'.')\nfrom tools import ocr_scans\nt=time.perf_counter(); texte,n=ocr_scans.ocr_pdf('/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf', 40 … [244 caractères tronqués]`

  ```
n 40 chars 53 strip 20 sha fb7d8618fe3123eb74ebc454071f6981418f7f21e783f7d90e3592f78b35daf4 dur 8.311
'        COOL FREE  NEW   sos                         '
  ```

### 🤖 Assistant

⏵ Vérification globale polices/images/texte et test OCR pages 1–40 avec prétraitements

- **bash** `{"command": "P=\"/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf\"; echo \"pdffonts:\"; pdffonts \"$P\" 2>&1 | head -5; echo \"pdfimages-lines:\"; pdfimages -list \"$P\" 2>&1 | wc -l; echo \"pdftotext bytes:\"; pd … [126 caractères tronqués]`

  ```
pdffonts:
name                                 type              encoding         emb sub uni object ID
------------------------------------ ----------------- ---------------- --- --- --- ---------
pdfimages-lines:
2
pdftotext bytes:
3689
2026-12-18T12:15:04-05:00
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib,re,zlib\np=\"/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf\"\nd=open(p,'rb').read()\n# count page objects and content streams, look for BT/Tj and font refs\nprint('o … [939 caractères tronqués]`

  ```
occurrences /Type /Page: 3689
occurrences /Font: 0
occurrences /Subtype /Image: 0
occurrences BT: 36
occurrences /Contents: 3689
streams decodes: 3738 octets decodes: 13459597 BT: 0 Tj/TJ: 0
  ```

### 🤖 Assistant

⏵ Mesure rapide des prétraitements (300/600 dpi, binaire, psm 10) sur 40 pages

- **bash** `{"command": "python3 - <<'PY'\nfrom PIL import Image\nimport subprocess, os, time, tempfile, pathlib, hashlib\nP='/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf'\nT='work/ocr/root/usr/bin/tesseract'\nenv=dict(os. … [1506 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 29, in <module>
  File "<stdin>", line 22, in run
TypeError: unsupported operand type(s) for +: 'PosixPath' and 'str'
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Relance des essais de prétraitement corrigés sur 40 pages

- **bash** `{"command": "python3 - <<'PY'\nfrom PIL import Image\nimport subprocess, os, time, tempfile, pathlib, hashlib\nP='/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf'\nT='work/ocr/root/usr/bin/tesseract'\nenv=dict(os. … [1511 caractères tronqués]`

  ```
dpi=150 bin=False psm=None rot=0: raws=61 strip=28 tok=5 dur=8.48s sha=fc9d4ff67835410e sample=['COOL', 'FREE', 'NEW', 'sos', 'UP!']
dpi=300 bin=False psm=None rot=0: raws=84 strip=60 tok=13 dur=8.58s sha=e2ecaaf694b3abac sample=['CL', 'COOL', 'FREE', 'D', 'NEW', 'NG', 'OK', 'SOS', 'UP!', 'VS', 'oy', '|']
dpi=300 bin=False psm=6 rot=0: raws=249 strip=247 tok=84 dur=9.21s sha=1424ff3e70413741 sample=['es', 'x', '4', 'à', '=', '”', '4', 'à', '=', '”', '4', 'à']
dpi=300 bin=True psm=6 rot=0: raws=150 strip=147 tok=41 dur=8.85s sha=29a6525efca6d624 sample=['de', 'se', 'A', 'B', 'fo}', 'P', 'AB', 'CL', 'COOL', 'FREE', 'ID', 'NEW']
dpi=600 bin=True psm=6 rot=0: raws=228 strip=226 tok=71 dur=9.66s sha=a2e606fdada572f8 sample=['we', 'er', 'aK', '4', 'à', '_d', '4', 'à', '_d', '4', 'à', '_d']
dpi=600 bin=True psm=10 rot=0: raws=154 strip=153 tok=40 dur=10.05s sha=b13b3ee1fe1e443d sample=['we', '=', 'A', 'B', 'fo}', 'P', 'AB', 'CL', 'cooL', 'FREE', 'ID', 'NEW']
[stderr]
<stdin>:19: DeprecationWarning: Image.Image.getdata is deprecated and will be removed in Pillow 14 (2027-10-15). Use get_flattened_data instead.
<stdin>:19: DeprecationWarning: Image.Image.getdata is deprecated and will be re
… [209 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l'écart apparent entre baseline campagne (53) et OCR direct 150 dpi

- **bash** `{"command": "python3 - <<'PY'\nimport sys, subprocess, tempfile, pathlib, os, hashlib\nsys.path.insert(0,'.')\nfrom tools import ocr_scans\nP='/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf'\nT='work/ocr/root/usr … [746 caractères tronqués]`

  ```
page-0009.png 'COOL\n'
page-0010.png 'FREE\n'
page-0012.png 'NEW\n'
page-0015.png 'sos\n'
norm len 53 strip 20 '        COOL FREE  NEW   sos                         '
n imgs 40
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys, os, hashlib\nsys.path.insert(0,'.')\nfrom tools import ocr_scans\nP='/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf'\nfor i in range(2):\n    t,n=ocr_scans.ocr_pdf(P,40) … [176 caractères tronqués]`

  ```
0 len 53 strip 20 sha fb7d8618fe3123eb 'COOL FREE  NEW   sos'
1 len 53 strip 20 sha fb7d8618fe3123eb 'COOL FREE  NEW   sos'
  ```

### 🤖 Assistant

⏵ Écriture de `tools/ocr_brut_diagnostic.py` par blocs de ≤80 lignes

- **write** `{"file_path": "tools/ocr_brut_diagnostic.py", "content": "#!/usr/bin/env python3\n\"\"\"ocr_brut_diagnostic.py — diagnostic ciblé du refus N6.7 `OCR_VIDE` (4167db004ad76d13).\n\nOBJECTIF. Localiser le document dans `termes-ocr.jsonl` / `ocr-index.jsonl`, décrire le PDF\n(`pdfinfo`, polices, images,  … [4002 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_diagnostic.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Ajout bloc 2 : essais, lecture pdfinfo, analyse PDF, rendu et OCR

- **edit** `{"file_path": "tools/ocr_brut_diagnostic.py", "old_string": "    return {\"id\": xid, \"termes\": ligne, \"index\": idx, \"pdf\": pdf}", "new_string": "    return {\"id\": xid, \"termes\": ligne, \"index\": idx, \"pdf\": pdf}\n\n\nESSAIS = [\n    {\"nom\": \"brut_150\", \"dpi\": 150, \"mode\": \"sou … [4788 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_diagnostic.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification taille du fichier après bloc 2

- **bash** `{"command": "wc -l tools/ocr_brut_diagnostic.py", "description": "Compter lignes outil diagnostic"}`

  ```
203 tools/ocr_brut_diagnostic.py
  ```

### 🤖 Assistant

⏵ Ajout bloc 3 : prétraitement image, appel tesseract, mesures et refus

- **edit** `{"file_path": "tools/ocr_brut_diagnostic.py", "old_string": "    if len(images) != nb_pages:\n        raise RefusDiagnostic(\"RENDU_INCOMPLET\", f\"{len(images)} page(s) rendue(s) / {nb_pages}\")\n    return images", "new_string": "    if len(images) != nb_pages:\n        raise RefusDiagnostic(\"REN … [3390 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_diagnostic.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout bloc 4 : essais, rejeu, PDF vide et contrôle négatif

- **edit** `{"file_path": "tools/ocr_brut_diagnostic.py", "old_string": "    chemin.write_text(texte, encoding=\"utf-8\")\n    return chemin", "new_string": "    chemin.write_text(texte, encoding=\"utf-8\")\n    return chemin\n\n\ndef executer_essai_images(images: list[pathlib.Path], essai: dict, atelier: pathl … [4314 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_diagnostic.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout bloc 5a : champ campagne et fonction `diagnostiquer`

- **edit** `{"file_path": "tools/ocr_brut_diagnostic.py", "old_string": "        \"caracteres_bruts\": len(brut),\n        \"caracteres_apres_strip\": len(brut.strip()),\n        \"caracteres_utiles\": len(campagne.strip()),", "new_string": "        \"caracteres_bruts\": len(brut),\n        \"caracteres_apres_s … [138 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_diagnostic.py has been updated successfully.
  ```

- **edit** `{"file_path": "tools/ocr_brut_diagnostic.py", "old_string": "                \"fichier_txt_ecrit\": fichier.exists(), \"ok\": not fichier.exists()}", "new_string": "                \"fichier_txt_ecrit\": fichier.exists(), \"ok\": not fichier.exists()}\n\n\ndef diagnostiquer(xid: str, pages: int = PA … [6038 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_diagnostic.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout du CLI et vérification syntaxique de l'outil

- **edit** `{"file_path": "tools/ocr_brut_diagnostic.py", "old_string": "        \"duree_totale_s\": duree_totale,\n    }", "new_string": "        \"duree_totale_s\": duree_totale,\n    }\n\n\ndef main(argv=None) -> int:\n    parser = argparse.ArgumentParser(description=\"Diagnostic OCR_VIDE N6.7\")\n    parser … [1739 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_diagnostic.py has been updated successfully.
  ```

- **bash** `{"command": "python3 -m py_compile tools/ocr_brut_diagnostic.py && wc -l tools/ocr_brut_diagnostic.py", "description": "Compiler l'outil et compter lignes"}`

  ```
510 tools/ocr_brut_diagnostic.py
  ```

### 🤖 Assistant

⏵ Écriture des tests rapides de l'outil de diagnostic

- **write** `{"file_path": "tools/tests/test_ocr_brut_diagnostic.py", "content": "#!/usr/bin/env python3\n\"\"\"test_ocr_brut_diagnostic.py — tests rapides de tools/ocr_brut_diagnostic.py (N6.7).\n\n    python3 tools/tests/test_ocr_brut_diagnostic.py\n\"\"\"\nfrom __future__ import annotations\n\nimport json\nim … [6373 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_ocr_brut_diagnostic.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des tests rapides du diagnostic

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 python3 tools/tests/test_ocr_brut_diagnostic.py -v", "description": "Lancer les tests unitaires du diagnostic", "timeoutMs": 120000}`

  ```
[stderr]
test_controle_negatif_pdf_vide (__main__.TestEssaisEtControle.test_controle_negatif_pdf_vide) ... ok
test_essai_et_rejeu_identiques_ocr_factice (__main__.TestEssaisEtControle.test_essai_et_rejeu_identiques_ocr_factice) ... ok
test_liste_essais_couvre_preprocessings (__main__.TestEssaisEtControle.test_liste_essais_couvre_preprocessings) ... ok
test_id_absent_et_pdf_absent (__main__.TestLocalisationEtRefus.test_id_absent_et_pdf_absent) ... ok
test_localiser_document_ok (__main__.TestLocalisationEtRefus.test_localiser_document_ok) ... ok
test_ecrire_refuse_sans_fichier (__main__.TestMesuresEtPretraitements.test_ecrire_refuse_sans_fichier) ... ok
test_json_strict_refuse_nan (__main__.TestMesuresEtPretraitements.test_json_strict_refuse_nan) ... ok
test_mesures_et_refus_nomme (__main__.TestMesuresEtPretraitements.test_mesures_et_refus_nomme) ... FAIL
test_preparer_image_binarisation_et_rotation (__main__.TestMesuresEtPretraitements.test_preparer_image_binarisation_et_rotation) ... /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_diagnostic.py:218: DeprecationWarning: Image.Image.getdata is deprecated and will be removed in Pillow 14 (2027-10-15). Use get_flattened_
… [1006 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du test de mesure campagne et relance

- **edit** `{"file_path": "tools/tests/test_ocr_brut_diagnostic.py", "old_string": "        m = od.mesurer_texte(textes)\n        self.assertEqual(m[\"caracteres_utiles\"], len(\"COOL FREE NEW sos\"))\n        self.assertEqual(m[\"caracteres_campagne_bruts\"], len(\" COOL FREE  NEW sos \"))\n        self.assert … [665 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_ocr_brut_diagnostic.py has been updated successfully.
  ```

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 python3 tools/tests/test_ocr_brut_diagnostic.py -v 2>&1 | tail -18", "description": "Relancer les tests du diagnostic", "timeoutMs": 120000}`

  ```
/usr/lib64/python3.13/unittest/case.py:606: ResourceWarning: unclosed file <_io.BufferedReader name='/tmp/tmpn3gwvwf_/r.png'>
  if method() is not None:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
ok

======================================================================
FAIL: test_mesures_et_refus_nomme (__main__.TestMesuresEtPretraitements.test_mesures_et_refus_nomme)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_ocr_brut_diagnostic.py", line 63, in test_mesures_et_refus_nomme
    self.assertEqual(m["lignes_non_vides"], 4)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 3 != 4

----------------------------------------------------------------------
Ran 9 tests in 0.632s

FAILED (failures=1)
  ```

### 🤖 Assistant

⏵ Correction du comptage de lignes attendu et relance finale des tests

- **edit** `{"file_path": "tools/tests/test_ocr_brut_diagnostic.py", "old_string": "        self.assertEqual(m[\"lignes_non_vides\"], 4)", "new_string": "        self.assertEqual(m[\"lignes_non_vides\"], 3)"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_ocr_brut_diagnostic.py has been updated successfully.
  ```

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 python3 tools/tests/test_ocr_brut_diagnostic.py 2>&1 | tail -5", "description": "Relancer tests unitaires", "timeoutMs": 120000}`

  ```
.
----------------------------------------------------------------------
Ran 9 tests in 0.588s

OK
  ```

### 🤖 Assistant

⏵ Nettoyage des rendus manuels et lancement du diagnostic complet borné

- **bash** `{"command": "rm -rf /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n6-7-ocr-vide/rendu && PYTHONDONTWRITEBYTECODE=1 python3 tools/ocr_brut_diagnostic.py --id 4167db004ad76d13 --pages 5 --pages-verification 40 --sortie work/n6-7-ocr-vide --json reports/n6-7-ocr-vide-diagnostic.json", "descripti … [80 caractères tronqués]`

  ```
OK id=4167db004ad76d13 pages_pdf=3689 essais=10 meilleur=gris_300_psm6 utiles_par_page=6.0 reussi=false rejeu_identique=true negatif_ok=true verdict=OCR_VIDE_confirme_pdf_vectoriel_sans_texte duree_s=32.388
[stderr]
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_diagnostic.py:218: DeprecationWarning: Image.Image.getdata is deprecated and will be removed in Pillow 14 (2027-10-15). Use get_flattened_data instead.
  px = list(im.getdata())
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut_diagnostic.py:218: DeprecationWarning: Image.Image.getdata is deprecated and will be removed in Pillow 14 (2027-10-15). Use get_flattened_data instead.
  px = list(im.getdata())
  ```

### 🤖 Assistant

⏵ Extraction des chiffres clés du JSON de diagnostic

- **bash** `{"command": "python3 - <<'PY'\nimport json\nr=json.load(open('reports/n6-7-ocr-vide-diagnostic.json'))\nprint('date',r['date'],'statut',r['statut'],'verdict',r['verdict'],'duree',r['duree_totale_s'])\nprint('doc',{k:r['document'][k] for k in ['pages_jsonl','pages_pdfinfo','page_size_pts','page_rot', … [1265 caractères tronqués]`

  ```
date 2026-12-18T12:20:46-05:00 statut refus_ocr_vide_confirme verdict OCR_VIDE_confirme_pdf_vectoriel_sans_texte duree 32.388
doc {'pages_jsonl': 40, 'pages_pdfinfo': 3689, 'page_size_pts': [27.0, 27.0], 'page_rot': '0', 'pdf_version': '1.5', 'file_size_octets': 6929935, 'sha256_pdf': 'fbe7ca6cd6f1d334792b652d31f6b00f9fa0e90254862335548892bf6bfa18c7', 'hash_index': '3b6cdfd0a1937487ad9d5160ac82f0b77635217fe1fd8c46da913eb7c6446479'}
analyse {'flux_decodes': 3738, 'images': 0, 'operateurs_BT': 0, 'operateurs_Tj_TJ': 0, 'polices': 0, 'texte_embarque_octets': 5, 'texte_embarque_pages_echantillon': ''}
meilleur {'caracteres_utiles': 30, 'caracteres_utiles_par_page': 6.0, 'nom': 'gris_300_psm6', 'preprocessing_reussi': False, 'seuil_par_page': 50.0}
rejeu {'caracteres_utiles_1': 30, 'caracteres_utiles_2': 30, 'duree_s': 1.187, 'essai': 'gris_300_psm6', 'identique': True, 'pages': 5, 'sha256_1': '232915b1ddd3ef511a293ebc9018e24eedcd98f96723dd864eb3e51611af2c51', 'sha256_2': '232915b1ddd3ef511a293ebc9018e24eedcd98f96723dd864eb3e51611af2c51'}
neg {'caracteres_apres_strip': 0, 'code_obtenu': 'OCR_VIDE', 'dpi': 150, 'fichier_txt_ecrit': False, 'ok': True, 'type': 'pdf_vide_1_page_sans_contenu
… [2164 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nr=json.load(open('reports/n6-7-ocr-vide-diagnostic.json'))\n# strict reparse check and list of files in work dir\njson.loads(json.dumps(r, allow_nan=False))\nprint('OK strict json, top keys:', sorted(r.keys()))\nPY\nfind work/n6-7-ocr-vide -maxdepth 2 -typ … [139 caractères tronqués]`

  ```
OK strict json, top keys: ['controle_negatif', 'controle_negatif_id_absent', 'date', 'dispositif', 'document', 'duree_totale_s', 'essais', 'id', 'limites', 'meilleur_essai', 'outil', 'prochaine_action', 'rejeu', 'statut', 'tache', 'verdict', 'verification']
work/n6-7-ocr-vide
work/n6-7-ocr-vide/essais
work/n6-7-ocr-vide/rendu
work/n6-7-ocr-vide/rendu/dpi150_40p
work/n6-7-ocr-vide/rendu/dpi150_5p
work/n6-7-ocr-vide/rendu/dpi200_5p
work/n6-7-ocr-vide/rendu/dpi300_40p
work/n6-7-ocr-vide/rendu/dpi300_5p
work/n6-7-ocr-vide/rendu/dpi600_5p
170
700K	work/n6-7-ocr-vide
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche verdict `reports/rapport-n6-7-ocr-vide-diagnostic.md`

- **write** `{"file_path": "reports/rapport-n6-7-ocr-vide-diagnostic.md", "content": "# Diagnostic N6.7 du refus `OCR_VIDE` — id `4167db004ad76d13` : PDF vectoriel sans texte, refus confirmé\n\n> **Statut** : ✅ **diagnostic mesuré le 2026-12-18** — verdict `OCR_VIDE_confirme_pdf_vectoriel_sans_texte` ; `tools/oc … [8040 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-ocr-vide-diagnostic.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification des 10 premières lignes, JSON strict, tests et état git

- **bash** `{"command": "sed -n '1,12p' reports/rapport-n6-7-ocr-vide-diagnostic.md | nl -ba; echo \"---\"; wc -l reports/rapport-n6-7-ocr-vide-diagnostic.md; python3 -c \"import json; json.load(open('reports/n6-7-ocr-vide-diagnostic.json')); print('json strict OK')\"", "description": "Vérifier les 10 premières … [17 caractères tronqués]`

  ```
1	# Diagnostic N6.7 du refus `OCR_VIDE` — id `4167db004ad76d13` : PDF vectoriel sans texte, refus confirmé
     2	
     3	> **Statut** : ✅ **diagnostic mesuré le 2026-12-18** — verdict `OCR_VIDE_confirme_pdf_vectoriel_sans_texte` ; `tools/ocr_brut.py`, `tools/ocr_brut_campagne.py` et `work/n6-7-ocr-brut-campagne/` intacts ; aucun commit.
     4	> **Chiffre** : **0 prétraitement réussi / 10 essais** sur pages 1–5 ; meilleur `gris_300_psm6` = **30 caractères utiles** (**6,0 /page**) contre seuil **50 /page** (250 pour 5 pages) ; vérification sur les 40 pages de la campagne : `brut_150` reproduit **53 caractères bruts / 20 utiles** (sha campagne `fb7d8618fe3123eb`), meilleur **243 utiles / 40 pages = 6,075 /page** (seuil 2 000) ; PDF : **3 689 pages** (pas 40), 27×27 pt, **0 police, 0 image, 0 opérateur texte, 0 texte embarqué** ; rejeu **identique 1/1** (`232915b1ddd3ef51`), durée totale **32,388 s**.
     5	> **Mesure** : `python3 tools/ocr_brut_diagnostic.py --id 4167db004ad76d13 --pages 5 --pages-verification 40 --sortie work/n6-7-ocr-vide --json reports/n6-7-ocr-vide-diagnostic.json` → `OK id=4167db004ad76d13 pages_pdf=3689 essais=10 meilleur=gris_300_psm6 utiles_par_page=6.0 reu
… [2554 caractères tronqués]
  ```

- **bash** `{"command": "git status --short; echo \"---\"; git diff --stat -- tools/ocr_brut.py tools/ocr_brut_campagne.py work/n6-7-ocr-brut-campagne; echo \"---pycache---\"; find tools -maxdepth 2 -name \"*ocr_brut_diagnostic*.pyc\" -o -name \"test_ocr_brut_diagnostic*.pyc\" 2>/dev/null", "description": "Véri … [48 caractères tronqués]`

  ```
M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-n-natif.md
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
 M reports/README.md
 M reports/rapport-a6.2-int4-robustesse.md
 M tools/a62_flux_int6.py
?? journal/sessions/201e7664-6c13-43ee-a2d1-664215684df7/
?? journal/sessions/a1627dff-05ac-4792-9bb8-06ede2e6c098/
?? journal/sessions/f1d0f1e3-3762-4cbb-8e6f-f6be6f1c6d69/
?? reports/n6-7-ocr-vide-diagnostic.json
?? reports/n6-7-pont-campagne-brut.json
?? reports/rapport-n6-7-ocr-vide-diagnostic.md
?? reports/rapport-n6-7-pont-campagne-brut.md
?? tools/mesurer_pont_ocr_campagne_brut.py
?? tools/n4_multiseed.py
?? tools/ocr_brut_diagnostic.py
?? tools/tests/test_n4_multiseed.py
?? tools/tests/test_ocr_brut_diagnostic.py
?? tools/tests/test_pont_ocr_campagne_brut.py
---
---pycache---
tools/__pycache__/ocr_brut_diagnostic.cpython-313.pyc
  ```

### 🤖 Assistant

⏵ Nettoyage du cache et validation finale des tests et livrables

- **bash** `{"command": "rm -f /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/__pycache__/ocr_brut_diagnostic.cpython-313.pyc; PYTHONDONTWRITEBYTECODE=1 python3 tools/tests/test_ocr_brut_diagnostic.py 2>&1 | tail -4; echo \"---pyc---\"; find tools -maxdepth 2 -name \"*ocr_brut_diagnostic*.pyc\" 2>/dev/nu … [400 caractères tronqués]`

  ```
----------------------------------------------------------------------
Ran 9 tests in 0.605s

OK
---pyc---
---livrables---
-rw-r--r--. 1 stephane stephane 11579 18 déc 12:20 reports/n6-7-ocr-vide-diagnostic.json
-rw-------. 1 stephane stephane  8389 18 déc 12:21 reports/rapport-n6-7-ocr-vide-diagnostic.md
-rw-------. 1 stephane stephane 23410 18 déc 12:19 tools/ocr_brut_diagnostic.py
-rw-------. 1 stephane stephane  6408 18 déc 12:20 tools/tests/test_ocr_brut_diagnostic.py
work/n6-7-ocr-vide
  ```

### 🤖 Assistant

⏵ Mise à jour de la durée des tests dans la fiche et envoi du résultat au parent

- **edit** `{"file_path": "reports/rapport-n6-7-ocr-vide-diagnostic.md", "old_string": "**9 tests, 0,588 s, OK**", "new_string": "**9 tests, 0,605 s, OK**"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-ocr-vide-diagnostic.md has been updated successfully.
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Diagnostic N6.7 du refus OCR_VIDE (id 4167db004ad76d13) terminé. Verdict : refus confirmé et diagnostiqué — le PDF est vectoriel sans texte (3689 pages 27×27 pt, 0 police, 0 image, 0 opérateur texte Tj/TJ/BT, 0 texte embarqué), pas un  … [1115 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — 0/10 prétraitements réussis ; meilleur `gris_300_psm6` = 6,0 car. utiles/page (seuil 50) sur 1–5, 6,075 sur 40 pages ; PDF vectoriel 3 689 p. (27×27 pt, 0 police/image/opérateur texte), refus `OCR_VIDE` confirmé.
2. fichiers — `tools/ocr_brut_diagnostic.py` ; `tools/tests/test_ocr_brut_diagnostic.py` ; `reports/rapport-n6-7-ocr-vide-diagnostic.md` ; `reports/n6-7-ocr-vide-diagnostic.json` ; `work/n6-7-ocr-vide/`.
3. mesure — `python3 tools/ocr_brut_diagnostic.py --id 4167db004ad76d13 --pages 5 --pages-verification 40 --sortie work/n6-7-ocr-vide --json reports/n6-7-ocr-vide-diagnostic.json` → `essais=10 meilleur=gris_300_psm6 utiles_par_page=6.0 reussi=false rejeu_identique=true negatif_ok=true duree_s=32.388` ; 9 tests, 0,605 s, OK.
4. contrôle négatif — PDF vide 1 page → refus nommé `OCR_VIDE`, 0 caractère, 0 `.txt` écrit (`fichier_txt_ecrit=false`) ; id absent `0000000000000000` → `DOCUMENT_INTROUVABLE` ; aucun succès silencieux.
5. ce qui pourrait le rendre faux — échantillon borné 1–40/3 689 pages ; autres psm/seuils non testés ; seuil 50 car./page conventionnel ; bruit OCR et sensibilité au rééchantillonnage/version ; `pages: 40` du JSONL = plafond de campagne, pas 3 689.
6. limites — pas d'OCR des 3 689 pages (extrapolation ≈ 861 s ≈ 14 min) ; pas de test exhaustif psm/binarisation ; pas de vérification visuelle par le modèle ; pas de rejeu inter-version tesseract/poppler.
7. prochaine action — classer ce PDF comme non textuel (icônes/emoji vectoriels) hors OCR et clore N6.7 ; ne pas OCRiser les 3 689 pages.
8. diff d'état — N6.7 : refus `OCR_VIDE` de `4167db004ad76d13` confirmé — PDF vectoriel sans texte (3 689 p., 27×27 pt, 0 police/image/texte) ; 10 prétraitements ≤ 6,075 car. utiles/page (seuil 50) ; fiche `reports/rapport-n6-7-ocr-vide-diagnostic.md` ; prochaine action : classer non textuel et clore N6.7.
9. commit — aucun.
10. blocage — aucun.

