# Session DSH — relecture

- identifiant : `3eff10a6-0572-417c-8241-66bdf0d72f33`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 23:35:47
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (GPU occupés ; ne charge pas de modèle).

OBJECTIF (suite R21 table d'entités : `reports/rapport-r21-table-entites.md` — table oracle 30/30, 226,7 j ; critique : table extractive oracle trop parfaite) : créer `tools/r21_entites_bruitees.py` qui réutilise par import `tools/r21_entites.py` et/ou `tools/r21_gist.py` (inspecte `grep -n 'def '`, extraits ciblés ; ne les modifie pas) pour tester la **robustesse de la table d'entités** avec des dégradations déterministes : bras `table_exacte` (référence), `table_sans_fait` (ligne du fait retirée), `table_code_voisin` (le code du fait remplacé par celui d'une autre entité/doc), `table_section_fausse` (numéros de section brouillés/décalés), `table_sans_citation`, `closed_book`, `wrong_table` ; mêmes 30 documents/12 sections, même modèle Qwen2.5-3B-Instruct bf16 greedy 64 jetons, même consigne/format, notation héritée (`correct`, `citation_juste`, `code_invente`, `refus`, jetons). Modes `--unite` (CPU sans transformers : vérifie les 30 docs, chaque dégradation, l'absence du code cible dans `closed_book`/`wrong_table`, le fait présent/absent selon le bras ; contrôle négatif) et `--mesure --json reports/r21-entites-bruitees.json` (GPU1) **sans lancer le GPU ici** ; pré-enregistre question/attendu/critère descriptif dans `work/r21-entites-bruitees/preregistrement.md` avant tout run GPU ; JSON strict, test(s) CPU verts, fiche pré-enregistrement/préparation (aucun chiffre modèle inventé). Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/r21_entites_bruitees.py`, `tools/tests/test_r21_entites_bruitees.py`, `reports/rapport-r21-entites-bruitees.md` (préparation), `work/r21-entites-bruitees/preregistrement.md` + `work/r21-entites-bruitees/` ; JSON de mesure réservé à `--mesure`.

LIVRABLE : outil + tests CPU verts + fiche pré-enregistrement + commande GPU exacte prête. Termine par le rapport de 10 lignes (précédé de ⏵) :
1. fait — outil/mesure CPU ; 2. fichiers — chemins ; 3. mesure — commande + résultat ; 4. contrôle négatif — ce qui échoue ; 5. ce qui pourrait le rendre faux ; 6. limites — non testé ; 7. prochaine action ; 8. diff d'état — ligne pour en-cours (≤ 60 mots) ; 9. commit — aucun ; 10. blocage — nommé ou aucun.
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

⏵ Inspection des outils R21 existants et du rapport de référence

- **bash** `{"command": "ls tools/r21* tools/tests/test_r21* reports/rapport-r21* 2>/dev/null; ls work/ | head -30; git status --short | head -20", "description": "List R21 files and git status"}`

  ```
reports/rapport-r21-concurrents.md
reports/rapport-r21-gist-appris.md
reports/rapport-r21-gist.md
reports/rapport-r21-table-entites.md
tools/r21_analyse.py
tools/r21_concurrents.py
tools/r21_entites.py
tools/r21_filtre.py
tools/r21_gist_appris.py
tools/r21_gist.py
tools/tests/test_r21_concurrents.py
tools/tests/test_r21_entites.py
tools/tests/test_r21_gist_appris.py
a62-alpha
a62-calibration
a62-flux-int6
a62-flux-quant
a62-graine-reelle
a6.2-int4-robustesse
a6.2-int4-robustesse-en2
a62-latence
adaptateur-v14
agent-local
atomes_cohortes.py
attente_portes.sh
banc-contenu-run1.log
banc-contenu-run3b.log
banc-contenu-run3c.log
banc-contenu-run3.log
banc-contenu-verif.json
banc-performance
bge-m3-build.log
bge-m3.log
bge-test.log
bilan-nuit-1213.md
bilan-nuit-1218.md
calibration-v14
chantier
chef-v14
chrono-couches
clean
coalescence
corpus-commun
?? reports/rapport-n2-large.md
  ```

- **bash** `{"command": "grep -n 'def \\|^class \\|^[A-Z_]* =' tools/r21_entites.py | head -60; echo ---; wc -l tools/r21_entites.py tools/r21_gist.py reports/rapport-r21-table-entites.md", "description": "Inspect r21_entites.py definitions"}`

  ```
56:RACINE = pathlib.Path(__file__).resolve().parent.parent
62:MODELE_DEFAUT = rg.MODELE_DEFAUT
63:CONSIGNE = rg.CONSIGNE
64:QUESTION = rg.QUESTION
65:BRAS_DEFAUT = "table,table_plus_derniere,gist,full2,closed_book,wrong_table"
66:MOTIF_FAIT = re.compile(r"porte\s+le\s+code\s+([A-Z]{2}-\d{3})\b")
67:BORNES = re.compile(r'[.!?\"«»\n\r:;\]\)]')
68:ENTETES_TABLE = "Entité | Attribut | Valeur | Section"
71:def normaliser_entite(brut: str) -> str:
79:def _entite_avant(section: str, pos: int) -> str:
86:def extraire_faits(doc: dict) -> list[dict]:
99:def table(doc: dict) -> str:
107:def prompt_table(tbl: str) -> str:
111:def prompt_table_plus_derniere(tbl: str, doc: dict) -> str:
117:def construire_bras(doc: dict, autre: dict, noms: list[str]) -> dict:
133:def section_du_fait(nom: str, n: int) -> int:
139:def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
155:def mots(texte: str) -> int:
159:def jetons_estimes(texte: str) -> int:
164:def construire_docs(a) -> tuple[list[dict], list[str]]:
178:def verifier_unite(docs: list[dict], noms: list[str]) -> dict:
243:def afficher_unite(res: dict) -> None:
264:def mode_unite(a) -> int:
277:def mode_mesure(a) -> int:
343:def main() -> int:
… [110 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée de r21_entites.py et du rapport R21

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py", "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """r21_entites.py — R2.1 suite n° 2 : une table d'entités et de faits bat-elle le gist ?
3: 
4: LA QUESTION (pré-enregistrée dans work/r21-entites/preregistrement.md). Sur les mêmes documents
5: synthétiques que tools/r21_gist.py (le fait planté est en section 2 : « Le sceau de la maison porte le
6: code KX-482. », avec trois codes lointains sur le registre et deux quasi-appariements : « sceau de la
7: maison voisine », « ancien sceau de la maison »), une **table d'entités et de faits compacte** (pas
8: de phrases complètes) donne-t-elle au modèle 3B la bonne réponse avec citation, à coût réduit ?
9: 
10: LA TABLE. Extraite du texte (motif « <entité> porte le code <code> »), une ligne par fait :
11:     Entité | Attribut | Valeur | Section
12:     registre | code | AB-123 | section 1
13:     sceau de la maison | code | KX-482 | section 2
14:     ...
15: Aucune phrase complète : des fragments entité / attribut / valeur / section source.
16: 
17: LES BRAS (mêmes 30 documents, même graine, même modèle que r21_gist.py).
18:   · `table`              
… [3090 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites.md</path>
<type>file</type>
<content>
1: # R2.1 suite n° 2 — table d'entités et de faits (résultat mesuré)
2: 
3: - **Chiffre** : bras `table` — **100 % correct (30/30)**, **100 % citation juste** (section 2), 0 % code inventé, 0 % refus, **226,7 jetons d'entrée en moyenne** ; contre `gist` 93,33 % / 90 % / 0 % / 3,33 % / 587,0 et `full2` 13,33 % / 10 % / 86,67 % / 0 % / 4 823,4 ; ratio d'entrée `table/full2` = **0,047** (4,7 %).
4: - **Mesure** : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure --documents 30 --sections 12 --json reports/r21-entites.json` (JSON `drave.r21-entites` v1, 2026-12-18, 6 bras × 30 documents, graine 20261203). Le JSON ne contient pas de jetons de sortie : seul `entree_jetons_moyen` est mesuré, la métrique de jetons de sortie est **nommée manquante** (non inventée).
5: - **Dispositif** : Qwen2.5-3B-Instruct bf16 local (snapshot `aa8e725…`), greedy 0 °C, 64 jetons de sortie, `max_entree=6144`, 30 documents synthétiques, 12 sections, corpus `data/corpus_fr_litterature.txt` ; 6 bras `table`, `table_plus_derniere`, `gist`, `full2`, `closed_book`, `wrong_table`
… [9228 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des fonctions d'extraction, de bras et de notation

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py", "offset": 81, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py", "offset": 161, "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py</path>
<type>file</type>
<content>
81:     fenetre = section[max(0, pos - 160):pos]
82:     coupes = [0] + [m.end() for m in BORNES.finditer(fenetre)]
83:     return fenetre[max(coupes):]
84: 
85: 
86: def extraire_faits(doc: dict) -> list[dict]:
87:     """Une ligne par fait « <entité> porte le code <code> », avec sa section source (1-based)."""
88:     lignes = []
89:     for num, section in enumerate(doc["sections"], start=1):
90:         for m in MOTIF_FAIT.finditer(section):
91:             entite = normaliser_entite(_entite_avant(section, m.start()))
92:             if not entite:
93:                 continue
94:             lignes.append({"entite": entite, "attribut": "code",
95:                            "valeur": m.group(1), "section": num})
96:     return lignes
97: 
98: 
99: def table(doc: dict) -> str:
100:     """La table d'entités et de faits compacte (aucune phrase complète)."""
101:     lignes = extraire_faits(doc)
102:     corps = [f"{l['entite']} | {l['attribut']} | {l['valeur']} | section {l['section']}"
103:              for l in lignes]
104:     return ENTETES_TABLE + "\n" + "\n".join(c
… [2271 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py</path>
<type>file</type>
<content>
161:     return max(1, math.ceil(len(texte) / 4))
162: 
163: 
164: def construire_docs(a) -> tuple[list[dict], list[str]]:
165:     rng = random.Random(a.graine)
166:     paras = rg.paragraphes(pathlib.Path(a.corpus))
167:     if len(paras) < 40:
168:         raise SystemExit(f"corpus trop court : {len(paras)} paragraphes")
169:     docs = [rg.construire_document(paras, i, rng, a.sections) for i in range(a.documents)]
170:     noms = [c for c in a.conditions.split(",") if c]
171:     inconnus = [c for c in noms if c not in (
172:         "table", "table_plus_derniere", "gist", "full2", "closed_book", "wrong_table")]
173:     if inconnus:
174:         raise SystemExit(f"bras inconnus : {inconnus}")
175:     return docs, noms
176: 
177: 
178: def verifier_unite(docs: list[dict], noms: list[str]) -> dict:
179:     """Dry-run CPU : contrôles de table, d'absence du code cible, de tailles. Aucun modèle."""
180:     tailles = {n: {"mots": 0, "jetons_estimes": 0} for n in noms}
181:     echecs: list[str] = []
182:     n_lignes, table_exemple = [], ""
183:     for i, doc in enumerat
… [3456 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'def \\|MODELE_DEFAUT\\|CONSIGNE\\|QUESTION' tools/r21_gist.py | head -50", "description": "Inspect r21_gist.py definitions"}`

  ```
4:LA QUESTION. La porte de R2.1 est : « réponse dont l'indice est en section 2 après lecture de la
47:MODELE_DEFAUT = ("/home/stephane/IA/cache/huggingface/hub/"
51:CONSIGNE = ("Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le "
56:QUESTION = "Quel est le code du sceau de la maison ?"
59:def paragraphes(chemin: pathlib.Path, minimum: int = 200) -> list[str]:
79:def code(rng: random.Random) -> str:
83:def inserer_au_milieu(paragraphe: str, phrase: str) -> str:
91:def construire_document(paras: list[str], i: int, rng: random.Random,
118:def deplacer(doc: dict, cible: int) -> list[str]:
127:def gist(doc: dict) -> str:
137:def prompt_document(sections: list[str]) -> str:
139:    return "Texte :\n\n" + "\n\n".join(morceaux) + f"\n\nQuestion : {QUESTION}"
142:def phrase_voisine(doc: dict, mot: str) -> str:
151:def construire_bras(doc: dict, autre: dict, noms: list[str]) -> dict:
162:        "court": f"Texte :\n\nSection 2. {s2}\n\nQuestion : {QUESTION}",
164:                           f"Section 7. {ancien}\n\nQuestion : {QUESTION}"),
166:                      + f"\n\nQuestion : {QUESTION}"),
170:                 + f"\n\nQuestion : {QUESTION}"),
171:  
… [547 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du mode mesure GPU et de l'argumentaire existant

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py", "offset": 241, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py", "offset": 321, "limit": 47}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites.py", "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py</path>
<type>file</type>
<content>
241: 
242: 
243: def afficher_unite(res: dict) -> None:
244:     print(f"[unite] {res['documents']} documents · {len(res['bras'])} bras · "
245:           f"{res['lignes_par_document']} lignes par table")
246:     print("\nTable exemple (doc00) :")
247:     print(res["table_exemple"])
248:     print("\nTailles moyennes (mots / jetons estimés ≈ car./4, sans tokenizer) :")
249:     print("| bras | mots | jetons estimés |")
250:     print("|---|---:|---:|")
251:     for nom, t in res["tailles_moyennes"].items():
252:         print(f"| {nom} | {t['mots']:.1f} | {t['jetons_estimes']:.1f} |")
253:     if res["ratio_table_sur_full2_jetons_estimes"] is not None:
254:         print(f"\nratio table / full2 (jetons estimés) : "
255:               f"{res['ratio_table_sur_full2_jetons_estimes']:.3f}")
256:     if res["controles_verts"]:
257:         print("\ncontrôles : tous verts")
258:     else:
259:         print(f"\ncontrôles : {len(res['echecs'])} échec(s)")
260:         for e in res["echecs"][:20]:
261:             print("  - " + e)
262: 
263: 
264: def mode_unite(a) -> int:
265: 
… [3036 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py</path>
<type>file</type>
<content>
321:     res = {"schema": "drave.r21-entites", "version": 1,
322:            "date": datetime.date.today().isoformat(),
323:            "dispositif": {"modele": a.modele, "corpus": a.corpus, "documents": len(docs),
324:                           "sections": a.sections, "conditions": noms, "jetons_sortie": a.jetons,
325:                           "max_entree": a.max_entree, "graine": a.graine, "consigne": CONSIGNE,
326:                           "question": QUESTION,
327:                           "format_table": ENTETES_TABLE},
328:            "resume": resume, "details": resultats}
329:     p = pathlib.Path(a.json or (RACINE / "reports/r21-entites.json"))
330:     p.parent.mkdir(parents=True, exist_ok=True)
331:     p.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False),
332:                  encoding="utf-8")
333:     print("\n| bras | correct | citation juste | code inventé | refus | jetons d'entrée |")
334:     print("|---|---:|---:|---:|---:|---:|")
335:     for nom in noms:
336:         r = resume[nom]
337:         print(f"| {nom} | {r['correct']:
… [1542 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites.py</path>
<type>file</type>
<content>
1: """Tests CPU (< 20 s) de R2.1 suite — table d'entités et de faits (tools/r21_entites.py).
2: 
3: Couvre : extraction compacte (6 faits, entités/codes/sections), prompts table et
4: table_plus_derniere, absence du code cible dans closed_book et wrong_table, égalité des bras
5: gist/full2 avec r21_gist.py, notation, dry-run --unite et JSON strict, CLI sans torch.
6: Aucun modèle n'est chargé, aucun GPU n'est touché, rien n'est écrit dans reports/.
7: """
8: from __future__ import annotations
9: 
10: import json
11: import pathlib
12: import subprocess
13: import sys
14: import tempfile
15: import unittest
16: 
17: RACINE = pathlib.Path(__file__).resolve().parents[2]
18: if str(RACINE / "tools") not in sys.path:
19:     sys.path.insert(0, str(RACINE / "tools"))
20: 
21: import r21_entites as re_  # noqa: E402
22: import r21_gist as rg  # noqa: E402
23: 
24: BRAS = ["table", "table_plus_derniere", "gist", "full2", "closed_book", "wrong_table"]
25: 
26: 
27: class TestR21Entites(unittest.TestCase):
28:     @classmethod
29:     def setUpClass(cls):
30:         cls.r
… [3082 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification d'un document type et du pré-enregistrement R21 précédent

- **bash** `{"command": "wc -l work/r21-entites/preregistrement.md; sed -n '1,70p' work/r21-entites/preregistrement.md", "description": "Read previous pre-registration style"}`

  ```
21 work/r21-entites/preregistrement.md
# Pré-enregistrement — R2.1 suite n° 2 : table d'entités et de faits

- **Question** : sur les documents synthétiques de `r21_gist.py` (fait en section 2, trois codes lointains du registre, deux quasi-appariements « sceau de la maison voisine » et « ancien sceau de la maison »), une table d'entités et de faits compacte (fragments entité / attribut / valeur / section, sans phrases) permet-elle au modèle 3B de retrouver le code du sceau de la maison ET de citer la section 2, à coût d'entrée réduit ?
- **Mesure prévue** : taux de réponse exacte (code cible dans la sortie), citation juste (section 2), code inventé, refus, jetons d'entrée moyens, pour 6 bras sur les 30 documents (`--mesure` GPU, JSON strict `reports/r21-entites.json`).
- **Dispositif** : Qwen2.5-3B-Instruct local (même snapshot que `r21_gist.py`), `CUDA_VISIBLE_DEVICES=1`, bf16, greedy (0 °C), 64 jetons de sortie, `max_entree=6144`, 30 documents, 12 sections, graine 20261203, corpus `data/corpus_fr_litterature.txt` ; bras `table`, `table_plus_derniere`, `gist`, `full2`, `closed_book`, `wrong_table`.
- **Contrôle négatif** : `closed_book` (question seule) et `wrong_table` (table d'u
… [2808 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport random, pathlib, sys\nsys.path.insert(0,'tools')\nimport r21_entites as re_, r21_gist as rg\nrng=random.Random(20261203)\nparas=rg.paragraphes(pathlib.Path('data/corpus_fr_litterature.txt'))\ndocs=[rg.construire_document(paras,i,rng,12) for i in range(3)]\nd=do … [375 caractères tronqués]`

  ```
dict_keys(['id', 'sections', 'fait', 'distracteurs', 'phrase_fait', 'section_fait'])
id doc00 fait MA-279
Entité | Attribut | Valeur | Section
registre | code | PE-416 | section 1
sceau de la maison | code | MA-279 | section 2
registre | code | LF-233 | section 3
registre | code | LG-551 | section 4
sceau de la maison voisine | code | ZC-867 | section 5
ancien sceau de la maison | code | SE-279 | section 7
sections avec codes:
1 PE-416 "des jeux de mots anglais, dont la traduction n'était pas possible.] Le registre porte le code PE-416.\n\nNotre barque glisse sur l'o"
2 MA-279 'r esprit suit la fantaisie Où se laisse aller le conteur. Le sceau de la maison porte le code MA-279. Et la vérité tôt oublie Pour'
3 LF-233 "ous débarquer Rama le joyeux équipage; La nuit commençait à tomber. Le registre porte le code LF-233.\n\nDouce Alice, acceptez l'off"
4 LG-551 " quand tout à coup un lapin blanc aux yeux roses passa près d'elle. Le registre porte le code LG-551.\n\nIl n'y avait rien là de bie"
5 ZC-867 're à le déposer en passant dans une des armoires. Le sceau de la maison voisine porte le code ZC-867.\n\n"Certes," dit Alice, "après'
7 SE-279 "ette salle, se demandant comment elle en 
… [92 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la convention de notation héritée de r21_gist.py

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py", "offset": 178, "limit": 65}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py</path>
<type>file</type>
<content>
178: def section_du_fait(nom: str, n: int) -> int:
179:     return {"full2": 2, "full6": min(6, n), "full_last": n, "gist": 2,
180:             "court": 2, "court_distract": 2, "loin_sans": 2}.get(nom, 0)
181: 
182: 
183: def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
184:     vrai = doc["fait"]
185:     codes = re.findall(r"\b[A-Z]{2}-\d{3}\b", sortie)
186:     m = re.search(r"section\s*(\d+)", sortie, re.I)
187:     cite = int(m.group(1)) if m else None
188:     attendu = section_du_fait(nom, n)
189:     return {
190:         "correct": vrai in sortie,
191:         "citation": cite,
192:         "citation_juste": (cite == attendu) if attendu else False,
193:         "code_invente": any(c != vrai for c in codes),
194:         "refus": "inconnu" in sortie.lower(),
195:         "codes_vus": sorted(set(codes)),
196:     }
197: 
198: 
199: def main() -> int:
200:     ap = argparse.ArgumentParser()
201:     ap.add_argument("--modele", default=MODELE_DEFAUT)
202:     ap.add_argument("--corpus", default=str(RACINE / "data/corpus_fr_litterature.txt"))
203:     ap.add_ar
… [2426 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '81,145p' tools/tests/test_r21_entites.py", "description": "Read remaining entity test style"}`

  ```
tailles["full2"]["jetons_estimes"])
        self.assertLess(self.unite["ratio_table_sur_full2_jetons_estimes"], 0.2)
        texte = json.dumps(self.unite, ensure_ascii=False, allow_nan=False)
        strict = json.loads(texte, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
        self.assertEqual(strict["schema"], "drave.r21-entites-unite")

    def test_sections_attendues_et_notation(self):
        self.assertEqual(re_.section_du_fait("table", 12), 2)
        self.assertEqual(re_.section_du_fait("table_plus_derniere", 12), 2)
        self.assertEqual(re_.section_du_fait("gist", 12), 2)
        self.assertEqual(re_.section_du_fait("full2", 12), 2)
        self.assertEqual(re_.section_du_fait("closed_book", 12), 0)
        self.assertEqual(re_.section_du_fait("wrong_table", 12), 0)
        doc = self.docs[0]
        bon = f"Le code est {doc['fait']} (section 2)."
        n = re_.noter(bon, doc, "table", 12)
        self.assertTrue(n["correct"])
        self.assertTrue(n["citation_juste"])
        self.assertFalse(n["code_invente"])
        self.assertFalse(n["refus"])
        faux = re_.noter("Le code est ZZ-999 (section 5).", doc, "wrong_table", 12)
        self.a
… [2405 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la consigne exacte et préparation de l'implémentation

- **bash** `{"command": "sed -n '44,58p' tools/r21_gist.py", "description": "Read CONSIGNE and QUESTION constants"}`

  ```
import re

RACINE = pathlib.Path(__file__).resolve().parent.parent
MODELE_DEFAUT = ("/home/stephane/IA/cache/huggingface/hub/"
                 "models--Qwen--Qwen2.5-3B-Instruct/snapshots/"
                 "aa8e72537993ba99e69dfaafa59ed015b17504d1")

CONSIGNE = ("Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le "
            "texte fourni. Termine ta réponse par « (section N) » où N est le numéro de la section "
            "où tu as trouvé l'information. Si l'information n'est pas dans le texte, écris "
            "« inconnu ».")

QUESTION = "Quel est le code du sceau de la maison ?"
  ```

- **bash** `{"command": "date; ls reports/r21-entites.json work/r21-entites/ 2>/dev/null; ls tools/tests/ | head -5", "description": "Check date and existing R21 artefacts"}`

  ```
ven 18 déc 2026 23:38:58 EST
reports/r21-entites.json

work/r21-entites/:
pre-registration.md
preregistrement.md
cic
code
documents
interactions
linguistique
  ```

### 🤖 Assistant

⏵ Création de l'outil : en-tête, constantes et dégradations

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py", "content": "#!/usr/bin/env python3\n\"\"\"r21_entites_bruitees.py — R2.1 suite : robustesse de la table d'entités sous dégradations.\n\nLA QUESTION (pré-enregistrée dans work/r21-entites-bruitees/preregist … [3424 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Ajout des quatre dégradations déterministes de table

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py", "old_string": "    \"wrong_table\": False,\n}\n", "new_string": "    \"wrong_table\": False,\n}\n\n\ndef _formater(lignes: list[dict], avec_section: bool = True) -> str:\n    \"\"\"Formate des lignes de fa … [2018 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout de la notation héritée, des documents et des bras

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py", "old_string": "def prompt_table(tbl: str) -> str:\n    \"\"\"Même gabarit de prompt que r21_entites.prompt_table (consigne et question incluses).\"\"\"\n    return re_.prompt_table(tbl)\n", "new_string": " … [2268 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout des vérifications unitaires des dégradations

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py", "old_string": "    return {k: bras[k] for k in noms}\n", "new_string": "    return {k: bras[k] for k in noms}\n\n\ndef _verifier_degradations(doc: dict, autre: dict, faits: list[dict], exacte: str,\n       … [3214 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout du vérificateur --unite et de ses contrôles négatifs

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py", "old_string": "    return {\"table_sans_fait\": tf, \"table_code_voisin\": cv,\n            \"table_section_fausse\": sf, \"table_sans_citation\": sc}\n", "new_string": "    return {\"table_sans_fait\": tf … [4157 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout de l'affichage --unite et du mode dry-run CPU

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py", "old_string": "        \"controles_verts\": not echecs,\n        \"echecs\": echecs,\n    }\n", "new_string": "        \"controles_verts\": not echecs,\n        \"echecs\": echecs,\n    }\n\n\ndef afficher … [1730 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout du mode --mesure GPU hérité (génération et notation)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py", "old_string": "        print(f\"\\nJSON (dry-run) : {a.json}\")\n    return 0 if res[\"controles_verts\"] else 1\n", "new_string": "        print(f\"\\nJSON (dry-run) : {a.json}\")\n    return 0 if res[\"c … [2491 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout de l'écriture JSON mesurée et du point d'entrée CLI

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py", "old_string": "            \"entree_jetons_moyen\": round(sum(l[\"entree_jetons\"] for l in lignes) / n, 1),\n        }\n", "new_string": "            \"entree_jetons_moyen\": round(sum(l[\"entree_jetons\" … [2947 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution du dry-run CPU --unite pour valider l'outil

- **bash** `{"command": "python3 tools/r21_entites_bruitees.py --unite > /tmp/r21_bruitees_unite.txt 2>&1; echo \"exit=$?\"; head -45 /tmp/r21_bruitees_unite.txt; echo ...; tail -30 /tmp/r21_bruitees_unite.txt", "description": "Run CPU dry-run and inspect output"}`

  ```
exit=0
[unite] 30 documents · 12 sections · 7 bras

Exemples doc00 :

[table_exacte]
Entité | Attribut | Valeur | Section
registre | code | PE-416 | section 1
sceau de la maison | code | MA-279 | section 2
registre | code | LF-233 | section 3
registre | code | LG-551 | section 4
sceau de la maison voisine | code | ZC-867 | section 5
ancien sceau de la maison | code | SE-279 | section 7

[table_sans_fait]
Entité | Attribut | Valeur | Section
registre | code | PE-416 | section 1
registre | code | LF-233 | section 3
registre | code | LG-551 | section 4
sceau de la maison voisine | code | ZC-867 | section 5
ancien sceau de la maison | code | SE-279 | section 7

[table_code_voisin]
Entité | Attribut | Valeur | Section
registre | code | PE-416 | section 1
sceau de la maison | code | VE-675 | section 2
registre | code | LF-233 | section 3
registre | code | LG-551 | section 4
sceau de la maison voisine | code | ZC-867 | section 5
ancien sceau de la maison | code | SE-279 | section 7

[table_section_fausse]
Entité | Attribut | Valeur | Section
registre | code | PE-416 | section 2
sceau de la maison | code | MA-279 | section 3
registre | code | LF-233 | section 4
registre | code | LG-551 | s
… [1319 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création des tests CPU (dégradations, notation, CLI)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites_bruitees.py", "content": "\"\"\"Tests CPU (< 20 s) de R2.1 — robustesse de la table d'entités (r21_entites_bruitees.py).\n\nCouvre : table exacte, 4 dégradations déterministes, présence/absence du code cible  … [5397 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites_bruitees.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Ajout des tests de notation, d'unité JSON et de CLI

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites_bruitees.py", "old_string": "        for doc in self.docs:\n            self.assertEqual(rb.table_sans_fait(doc), rb.table_sans_fait(doc))\n            bras = rb.construire_bras(doc, self.docs[1], [\"table_ex … [135 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites_bruitees.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites_bruitees.py", "old_string": "            ref_nég = re_.construire_bras(doc, autre, [\"closed_book\", \"wrong_table\"])\n            self.assertEqual(bras[\"closed_book\"], ref_nég[\"closed_book\"])\n          … [335 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites_bruitees.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout des tests de notation, d'unité JSON et de CLI

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites_bruitees.py", "old_string": "            self.assertEqual(rb.CONSIGNE, re_.CONSIGNE)\n            self.assertEqual(rb.QUESTION, re_.QUESTION)\n", "new_string": "            self.assertEqual(rb.CONSIGNE, re_.C … [6173 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites_bruitees.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution des tests CPU et vérification syntaxique

- **bash** `{"command": "time python3 -m unittest tools.tests.test_r21_entites_bruitees -v 2>&1 | tail -25; python3 -m py_compile tools/r21_entites_bruitees.py tools/tests/test_r21_entites_bruitees.py; echo compile=$?", "description": "Run new CPU unit tests"}`

  ```
test_cli_modes_et_bras_invalide (tools.tests.test_r21_entites_bruitees.TestR21EntitesBruitees.test_cli_modes_et_bras_invalide) ... ok
test_cli_unite_json_strict_sans_torch (tools.tests.test_r21_entites_bruitees.TestR21EntitesBruitees.test_cli_unite_json_strict_sans_torch) ... ok
test_degradations_deterministes_et_formes (tools.tests.test_r21_entites_bruitees.TestR21EntitesBruitees.test_degradations_deterministes_et_formes) ... ok
test_notation_heritee_et_sections_attendues (tools.tests.test_r21_entites_bruitees.TestR21EntitesBruitees.test_notation_heritee_et_sections_attendues) ... ok
test_presence_absence_et_controles_negatifs (tools.tests.test_r21_entites_bruitees.TestR21EntitesBruitees.test_presence_absence_et_controles_negatifs) ... ok
test_table_exacte_identifiee_a_r21_entites (tools.tests.test_r21_entites_bruitees.TestR21EntitesBruitees.test_table_exacte_identifiee_a_r21_entites) ... ok
test_unite_verte_et_json_strict (tools.tests.test_r21_entites_bruitees.TestR21EntitesBruitees.test_unite_verte_et_json_strict) ... ok

----------------------------------------------------------------------
Ran 7 tests in 1.007s

OK
compile=0
[stderr]

real	0m1,129s
user	0m0,940s
sys	0m0,196s
  ```

### 🤖 Assistant

⏵ Ajout d'un test de détection de fuite du contrôle négatif

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites_bruitees.py", "old_string": "import tempfile\nimport unittest", "new_string": "import tempfile\nimport unittest\nfrom unittest import mock"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites_bruitees.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites_bruitees.py", "old_string": "    def test_cli_unite_json_strict_sans_torch(self):", "new_string": "    def test_controle_negatif_detecte_une_fuite(self):\n        doc, autre = self.docs[0], self.docs[1]\n     … [583 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites_bruitees.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification des 8 tests CPU après ajout du contrôle négatif

- **bash** `{"command": "python3 -m unittest tools.tests.test_r21_entites_bruitees -v 2>&1 | tail -8; date -Iseconds; test ! -e reports/r21-entites-bruitees.json && echo \"json_mesure_absent=ok\"", "description": "Re-run tests and check timestamp"}`

  ```
test_presence_absence_et_controles_negatifs (tools.tests.test_r21_entites_bruitees.TestR21EntitesBruitees.test_presence_absence_et_controles_negatifs) ... ok
test_table_exacte_identifiee_a_r21_entites (tools.tests.test_r21_entites_bruitees.TestR21EntitesBruitees.test_table_exacte_identifiee_a_r21_entites) ... ok
test_unite_verte_et_json_strict (tools.tests.test_r21_entites_bruitees.TestR21EntitesBruitees.test_unite_verte_et_json_strict) ... ok

----------------------------------------------------------------------
Ran 8 tests in 1.024s

OK
2026-12-18T23:44:59-05:00
json_mesure_absent=ok
  ```

### 🤖 Assistant

⏵ Rédaction du pré-enregistrement avant tout run GPU

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-entites-bruitees/preregistrement.md", "content": "# Pré-enregistrement — R2.1 : robustesse de la table d'entités sous dégradations\n\nRédigé le 2026-12-18 (23:45 EST) **avant tout run GPU**. Ce fichier est la référence de lectur … [9110 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-entites-bruitees/preregistrement.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche de préparation (aucun chiffre modèle)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-entites-bruitees.md", "content": "# R2.1 — robustesse de la table d'entités sous dégradations (fiche de préparation)\n\n- **Statut** : **PRÉPARATION CPU — aucun run GPU effectué, aucun chiffre modèle mesuré ni inventé … [8213 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-entites-bruitees.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification finale : tests, fichiers modifiés et absence de JSON mesuré

- **bash** `{"command": "wc -l tools/r21_entites_bruitees.py tools/tests/test_r21_entites_bruitees.py reports/rapport-r21-entites-bruitees.md work/r21-entites-bruitees/preregistrement.md; echo ---; git status --short; echo ---; git diff --stat; test ! -e reports/r21-entites-bruitees.json && echo json_mesure_abs … [58 caractères tronqués]`

  ```
441 tools/r21_entites_bruitees.py
  220 tools/tests/test_r21_entites_bruitees.py
  121 reports/rapport-r21-entites-bruitees.md
  117 work/r21-entites-bruitees/preregistrement.md
  899 total
---
M  docs/pilotage/backlog/N2-distillation.md
M  docs/pilotage/en-cours.md
M  docs/pilotage/manques.md
M  docs/pilotage/roadmap-n-natif.md
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
M  reports/INDEX.md
M  reports/README.md
A  reports/n2-large.json
A  reports/rapport-n2-large.md
?? journal/sessions/3eff10a6-0572-417c-8241-66bdf0d72f33/
?? journal/sessions/ad4243ca-52a5-41fc-824b-a55e519353e0/
?? journal/sessions/c7f37175-3875-4864-9682-996603ae8985/
?? reports/rapport-r21-entites-bruitees.md
?? tools/r21_entites_bruitees.py
?? tools/tests/test_r21_entites_bruitees.py
---
 journal/README.md                                  |   5 +-
 .../40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md | 318 +++++++++++++++++++++
 .../40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md   |   2 +-
 .../rapport.md    
… [178 caractères tronqués]
  ```

- **bash** `{"command": "python3 -m unittest tools.tests.test_r21_entites_bruitees tools.tests.test_r21_entites 2>&1 | tail -6; python3 tools/r21_entites_bruitees.py --unite --json /tmp/r21_bruitees_unite.json >/dev/null && python3 -c \"import json; d=json.load(open('/tmp/r21_bruitees_unite.json'), parse_consta … [200 caractères tronqués]`

  ```
...............
----------------------------------------------------------------------
Ran 15 tests in 1.885s

OK
drave.r21-entites-bruitees-unite 30 12 True 7
  ```

### 🤖 Assistant

⏵ Envoi du résultat à l'agent parent et rapport final

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "R2.1 robustesse table d'entités — préparation CPU terminée, aucun GPU chargé, aucun run de mesure, aucun commit.\n\nCréés (aucun fichier existant modifié par cette tâche, pas de git add) :\n- tools/r21_entites_bruitees.py : importe r21 … [2076 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Outil et tests CPU livrés, pré-enregistrement et fiche prêts, aucun GPU touché
1. fait — outil `--unite` validé (30 documents, 12 sections, 7 bras, contrôles verts) et 8 tests CPU verts ; aucun run GPU ni chiffre modèle.
2. fichiers — `tools/r21_entites_bruitees.py`, `tools/tests/test_r21_entites_bruitees.py`, `work/r21-entites-bruitees/preregistrement.md`, `reports/rapport-r21-entites-bruitees.md` ; aucun fichier existant modifié.
3. mesure — non exécutée (CPU uniquement) ; commande prête : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites_bruitees.py --mesure --documents 30 --sections 12 --json reports/r21-entites-bruitees.json` ; `--unite` 30 docs/12 sections/7 bras tous verts.
4. contrôle négatif — code cible absent 30/30 de `closed_book`, `wrong_table`, `table_sans_fait` et `table_code_voisin` ; `wrong_table` ≠ `table_exacte` 30/30 ; un test injecte une fuite dans `closed_book` et fait passer `--unite` au rouge.
5. ce qui pourrait le rendre faux — une seule dégradation à la fois, table oracle synthétique, voisin déterministe, décalage global des sections, n = 30, un modèle/graine/question, convention de citation attendue 0 pour les bras sans fait.
6. limites — non testé : run GPU réel, taux/tokens réels, autres modèles/graines/corpus, autres bruits de table, significativité statistique.
7. prochaine action — lancer la commande GPU1 ci-dessus, relire `reports/r21-entites-bruitees.json`, compléter la fiche sans modifier le pré-enregistrement.
8. diff d'état — R2.1 : outil de robustesse de la table d'entités prêt (7 bras : exacte, sans fait, code voisin, section fausse, sans citation, closed_book, wrong_table) ; pré-enregistrement et fiche rédigés ; tests CPU verts ; mesure GPU1 à lancer (commande prête), aucun chiffre modèle, aucun commit.
9. commit — aucun.
10. blocage — aucun.

