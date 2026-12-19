# Session DSH — relecture

- identifiant : `c396ef8d-6147-4444-b8c1-5e89a355c3ee`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 19:46:55
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (GPU occupés ; ne charge pas de modèle).

OBJECTIF (suite R21, next action n° 3 de `reports/rapport-r21-gist.md` § 8 : « Plus de concurrents séparés : un document où les mentions concurrentes sont éloignées du fait, à distance de fait constante — le facteur mesuré, pas la longueur ») : écrire `tools/r21_concurrents.py` qui réutilise par import `tools/r21_gist.py` (inspecte `grep -n 'def '`, extraits ciblés ; ne le modifie pas) pour construire un **jeu à distance constante** : le fait reste en section 2 ; les deux quasi-appariements (« sceau de la maison voisine », « ancien sceau ») sont placés soit **dans la même section 2** (proches/adjacents au fait), soit dans des sections **séparées** à distances croissantes (ex. sections 3/4, 6/7, 10/11) avec une longueur totale de contexte **constante** (mêmes sections remplies de texte neutre ou même nombre de sections/tokens) ; bras `adjacent`, `separes_d3`, `separes_d6`, `separes_d10`, `gist`, `closed_book` (et contrôle `wrong_gist` si simple), prompts et notation hérités de `r21_gist.py` (code cible, citation juste, code inventé, refus). Modes `--unite` (CPU sans torch : vérifie les 30 documents, fait toujours en §2, positions des concurrents, même longueur en sections/mots, code cible absent de closed_book) et `--mesure --json reports/r21-concurrents.json` (Qwen2.5-3B-Instruct bf16 greedy 64 jetons, `CUDA_VISIBLE_DEVICES=1`, même consigne/format que `r21_gist.py`) **sans lancer le GPU ici** ; pré-enregistre question/attendu dans `work/r21-concurrents/preregistrement.md` avant tout run GPU ; JSON strict, test(s) CPU verts, fiche pré-enregistrement/préparation (aucun chiffre modèle inventé). Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/r21_concurrents.py`, `tools/tests/test_r21_concurrents.py`, `reports/rapport-r21-concurrents.md`, `work/r21-concurrents/preregistrement.md` + `work/r21-concurrents/` ; JSON de mesure réservé à `--mesure` (ne pas inventer).

LIVRABLE : outil + tests CPU verts + fiche pré-enregistrement + commande GPU exacte prête. Réponds en 10 lignes (précédé de ⏵) :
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

⏵ Inspection de r21_gist.py et du rapport R21 pour préparer l'outil

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n 'def ' tools/r21_gist.py && wc -l tools/r21_gist.py && ls tools/tests/ | grep r21; ls work/ | grep r21; ls reports/ | grep r21", "description": "List function definitions in r21_gist.py"}`

  ```
59:def paragraphes(chemin: pathlib.Path, minimum: int = 200) -> list[str]:
79:def code(rng: random.Random) -> str:
83:def inserer_au_milieu(paragraphe: str, phrase: str) -> str:
91:def construire_document(paras: list[str], i: int, rng: random.Random,
118:def deplacer(doc: dict, cible: int) -> list[str]:
127:def gist(doc: dict) -> str:
137:def prompt_document(sections: list[str]) -> str:
142:def phrase_voisine(doc: dict, mot: str) -> str:
151:def construire_bras(doc: dict, autre: dict, noms: list[str]) -> dict:
178:def section_du_fait(nom: str, n: int) -> int:
183:def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
199:def main() -> int:
285 tools/r21_gist.py
test_r21_entites.py
r21-entites
r21-analyse.json
r21-filtre-05b.json
r21-filtre.json
r21-filtre-ordre.json
r21-filtre-seed2.json
r21-gist-05b.json
r21-gist-isolement-05b.json
r21-gist-isolement.json
r21-gist.json
r21-gist-seed2.json
r21-gist-seed3.json
rapport-r21-gist.md
rapport-r21-table-entites.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n '^##\\|concurrent\\|§ 8\\|8\\.' reports/rapport-r21-gist.md | head -40", "description": "Find section 8 of R21 report"}`

  ```
1:# R2.1 — la désambiguïsation se joue sur la séparation des concurrents, et un filtre classique la fait
5:> **résout** l'entité quand les concurrents sont **adjacents** (les trois mentions se suivent :
8:> fait coûte 11 points, la **séparation** des concurrents **90**. Un **filtre d'entités** classique
28:## 1. La question, et la porte qu'elle doit franchir
39:## 2. Le dispositif
61:## 3. Résultats
76:### 3 bis. Le 0,5 B — un contre-exemple de taille (ajouté le 04/12)
96:### 3 ter. Proximité ou distracteurs ? (ajouté le 04/12)
113:**désambiguïsation**. Le gist gagne (0,933) parce qu'il **retire les entités concurrentes**, pas
131:### 3 quater. Le 0,5 B est moins sensible aux quasi-appariements (ajouté le 04/12)
147:### 3 quinquies. Le filtre d'entités, sans oracle (ajouté le 04/12)
184:concurrents sont sous ses yeux, le modèle compare les qualificatifs. Le document entier : **10,0 %**.
192:## 4. Lecture
214:**La séparation des concurrents décide.** Cinq contextes, les mêmes trois codes (§ 3 ter et
220:| le fait **seul**, sans concurrent | 486 | **94,4 %** |
221:| le fait **loin** des concurrents, sans quasi-appariement | 860 | **83,4 %** |
222:| le fait **proche** mais les concurr
… [548 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,80p' tools/r21_gist.py", "description": "Read first 80 lines of r21_gist.py"}`

  ```
#!/usr/bin/env python3
"""r21_gist.py — R2.1 : une mémoire de travail (gist) bat-elle le contexte long ?

LA QUESTION. La porte de R2.1 est : « réponse dont l'indice est en section 2 après lecture de la
section N, avec citation ; closed-book échoue ». Autrement dit : un document long garde-t-il
l'information assez loin, et une **mémoire de travail** compressée (le gist de la section qui porte
l'indice) la garde-t-elle **mieux ou aussi bien à moindre coût** ?

LE DISPOSITIF (synthétique, déclaré). Des documents français de N sections (~5 500 jetons),
construits par juxtaposition de paragraphes réels du corpus. Un **fait planté** est posé dans la
section 2 : « Le sceau de la maison porte le code KX-482. » Cinq **distracteurs** portent d'autres
codes, dont deux **quasi-appariements** (« le sceau de la maison voisine », « l'ancien sceau de la
maison ») : une lecture de surface peut se tromper d'entité. La question ne dit pas la section.

LES BRAS.
  · `full2`      : le document entier, le fait en section 2 (la porte) ;
  · `full6`      : le fait déplacé en section 6 (contrôle de distance) ;
  · `full_last`  : le fait déplacé dans la dernière section (contrôle de position) ;
  · `gist` 
… [2734 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '81,180p' tools/r21_gist.py", "description": "Read lines 81-180 of r21_gist.py"}`

  ```
def inserer_au_milieu(paragraphe: str, phrase: str) -> str:
    phrases = paragraphe.split(". ")
    milieu = max(1, len(phrases) // 2)
    phrases.insert(milieu, phrase.rstrip("."))
    p = ". ".join(phrases)
    return p if p.endswith(".") else p + "."


def construire_document(paras: list[str], i: int, rng: random.Random,
                        n_sections: int = 12) -> dict:
    """`n_sections` sections de 3 paragraphes ; le fait est au milieu de la section 2."""
    besoin = 3 * n_sections
    debut = (i * besoin) % max(1, len(paras) - besoin)
    blocs = paras[debut:debut + besoin]
    while len(blocs) < besoin:
        blocs.append(paras[0])
    fait = code(rng)
    phrase_fait = f"Le sceau de la maison porte le code {fait}."
    blocs[4] = inserer_au_milieu(blocs[4], phrase_fait)
    # cinq distracteurs : trois loin, deux quasi-appariements (l'entité est presque la bonne)
    lointains = [code(rng) for _ in range(3)]
    voisin = code(rng)
    ancien = code(rng)
    for section, d in zip((0, 6, 9), lointains):
        blocs[section] = blocs[section].rstrip() + f" Le registre porte le code {d}."
    blocs[min(3 * 4, besoin - 1)] = (blocs[min(3 * 4, besoin - 1)].rstrip()
    
… [3497 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '181,285p' tools/r21_gist.py", "description": "Read rest of r21_gist.py"}`

  ```
def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
    vrai = doc["fait"]
    codes = re.findall(r"\b[A-Z]{2}-\d{3}\b", sortie)
    m = re.search(r"section\s*(\d+)", sortie, re.I)
    cite = int(m.group(1)) if m else None
    attendu = section_du_fait(nom, n)
    return {
        "correct": vrai in sortie,
        "citation": cite,
        "citation_juste": (cite == attendu) if attendu else False,
        "code_invente": any(c != vrai for c in codes),
        "refus": "inconnu" in sortie.lower(),
        "codes_vus": sorted(set(codes)),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--modele", default=MODELE_DEFAUT)
    ap.add_argument("--corpus", default=str(RACINE / "data/corpus_fr_litterature.txt"))
    ap.add_argument("--documents", type=int, default=30)
    ap.add_argument("--sections", type=int, default=12)
    ap.add_argument("--conditions", default="full2,full6,full_last,gist,closed_book,wrong_gist")
    # ajout 04/12 : court,court_distract,loin_sans isolent proximité et distracteurs
    ap.add_argument("--jetons", type=int, default=64)
    ap.add_argument("--max-entree", type=int, default=6144,
                    help="tronque
… [3855 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '278,290p' reports/rapport-r21-gist.md && echo ---- && sed -n '39,60p' reports/rapport-r21-gist.md", "description": "Read report section 8 and dispositif"}`

  ```
## 8. Suite

1. **Le gist appris** : remplacer le gist extractif par un résumé du modèle, et mesurer la perte.
2. **La table d'entités** : un gist d'entités et de faits (pas de phrases), pour la question
   multi-sections.
3. **Plus de concurrents séparés** : un document où les mentions concurrentes sont éloignées du fait, à distance de fait constante — le facteur mesuré, pas la longueur.
4. **Le miroir** : une mesure de sortie (la réponse est-elle fidèle au gist ?) et pas seulement
   d'entrée.
----
## 2. Le dispositif

| pièce | choix | pourquoi |
|---|---|---|
| documents | 30 × 12 sections, ~4 800 jetons | le fait est loin de la question |
| fait | un code unique, planté au milieu de la section 2 | localisable et vérifiable |
| distracteurs | 3 lointains + 2 quasi-appariements | une lecture de surface doit pouvoir se tromper **d'entité** |
| question | « Quel est le code du sceau de la maison ? » | ne dit pas la section |
| consigne | réponse en une phrase + « (section N) » | la citation est la moitié de la porte |
| modèle | Qwen2.5-3B-Instruct, bf16, greedy | le modèle local recommandé ; 0 °C, rejouable |
| bras | `full2`, `full6`, `full_last`, `gist`, `closed_book`, `wrong_g
… [659 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des tests existants, du corpus et des conventions JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date +%F && ls -la work/r21-entites/ 2>/dev/null | head && wc -l tools/tests/test_r21_entites.py && sed -n '1,80p' tools/tests/test_r21_entites.py", "description": "Inspect date and existing r21 test conventions"}`

  ```
2026-12-18
total 8
drwxr-xr-x. 1 stephane stephane   74 18 déc 19:38 .
drwxr-xr-x. 1 stephane stephane 8912 18 déc 19:38 ..
-rw-------. 1 stephane stephane 3386 18 déc 19:38 pre-registration.md
-rw-------. 1 stephane stephane 4073 18 déc 19:38 preregistrement.md
145 tools/tests/test_r21_entites.py
"""Tests CPU (< 20 s) de R2.1 suite — table d'entités et de faits (tools/r21_entites.py).

Couvre : extraction compacte (6 faits, entités/codes/sections), prompts table et
table_plus_derniere, absence du code cible dans closed_book et wrong_table, égalité des bras
gist/full2 avec r21_gist.py, notation, dry-run --unite et JSON strict, CLI sans torch.
Aucun modèle n'est chargé, aucun GPU n'est touché, rien n'est écrit dans reports/.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import r21_entites as re_  # noqa: E402
import r21_gist as rg  # noqa: E402

BRAS = ["table", "table_plus_derniere", "gist", "full2", "closed_book", "wrong_table"]


class TestR21Entites(unittest
… [2881 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la data/corpus_fr_litterature.txt data/corpus_fr.txt 2>/dev/null; python3 -c \"import json;d=json.load(open('reports/r21-gist.json'));print(list(d));print(d.get('schema'),d.get('version'),d.get('date'));print(list(d.get('resume', … [77 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 17031747 17 oct 18:26 data/corpus_fr_litterature.txt
-rw-r--r--. 1 stephane stephane  4633889 17 oct 15:01 data/corpus_fr.txt
['schema', 'version', 'date', 'dispositif', 'resume', 'details']
drave.r21-gist 2 2026-12-03
['full2', 'full6', 'full_last', 'gist', 'closed_book', 'wrong_gist']
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,70p' reports/r21-gist.json | head -70", "description": "Peek at r21-gist JSON structure"}`

  ```
{
 "schema": "drave.r21-gist",
 "version": 2,
 "date": "2026-12-03",
 "dispositif": {
  "modele": "/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1",
  "corpus": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_fr_litterature.txt",
  "documents": 30,
  "sections": 12,
  "conditions": [
   "full2",
   "full6",
   "full_last",
   "gist",
   "closed_book",
   "wrong_gist"
  ],
  "jetons_sortie": 64,
  "max_entree": 6144,
  "graine": 20261203,
  "consigne": "Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le texte fourni. Termine ta réponse par « (section N) » où N est le numéro de la section où tu as trouvé l'information. Si l'information n'est pas dans le texte, écris « inconnu ».",
  "question": "Quel est le code du sceau de la maison ?"
 },
 "resume": {
  "full2": {
   "n": 30,
   "correct": 0.1333,
   "citation_juste": 0.1,
   "code_invente": 0.8667,
   "refus": 0.0,
   "entree_jetons_moyen": 4823.4
  },
  "full6": {
   "n": 30,
   "correct": 0.1,
   "citation_juste": 0.1333,
   "code_invente": 0.9,
   "refus": 0.0,
   "entree_jetons_moyen": 4824.4
  },
  "ful
… [584 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de r21_entites.py comme précédent de structure et style

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l tools/r21_entites.py && grep -n 'def ' tools/r21_entites.py && sed -n '1,90p' tools/r21_entites.py", "description": "Inspect r21_entites.py structure"}`

  ```
367 tools/r21_entites.py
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
#!/usr/bin/env python3
"""r21_entites.py — R2.1 suite n° 2 : une table d'entités et de faits bat-elle le gist ?

LA QUESTION (pré-enregistrée dans work/r21-entites/preregistrement.md). Sur les mêmes documents
synthétiques que tools/r21_gist.py (le fait planté est en section 2 : « Le sceau de la maison porte le
code KX-482. », avec trois codes lointains sur le registre et de
… [3835 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '81,160p' tools/tests/test_r21_entites.py", "description": "Read rest of r21_entites tests"}`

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

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,70p' work/r21-entites/preregistrement.md", "description": "Read preregistration example"}`

  ```
# Pré-enregistrement — R2.1 suite n° 2 : table d'entités et de faits

- **Question** : sur les documents synthétiques de `r21_gist.py` (fait en section 2, trois codes lointains du registre, deux quasi-appariements « sceau de la maison voisine » et « ancien sceau de la maison »), une table d'entités et de faits compacte (fragments entité / attribut / valeur / section, sans phrases) permet-elle au modèle 3B de retrouver le code du sceau de la maison ET de citer la section 2, à coût d'entrée réduit ?
- **Mesure prévue** : taux de réponse exacte (code cible dans la sortie), citation juste (section 2), code inventé, refus, jetons d'entrée moyens, pour 6 bras sur les 30 documents (`--mesure` GPU, JSON strict `reports/r21-entites.json`).
- **Dispositif** : Qwen2.5-3B-Instruct local (même snapshot que `r21_gist.py`), `CUDA_VISIBLE_DEVICES=1`, bf16, greedy (0 °C), 64 jetons de sortie, `max_entree=6144`, 30 documents, 12 sections, graine 20261203, corpus `data/corpus_fr_litterature.txt` ; bras `table`, `table_plus_derniere`, `gist`, `full2`, `closed_book`, `wrong_table`.
- **Contrôle négatif** : `closed_book` (question seule) et `wrong_table` (table d'un AUTRE document, donc sans le code cib
… [2769 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '155,245p' tools/r21_entites.py", "description": "Read unite implementation in r21_entites.py"}`

  ```
def mots(texte: str) -> int:
    return len(texte.split())


def jetons_estimes(texte: str) -> int:
    """Estimation sans tokenizer : ≈ 4 caractères par jeton (français / Qwen)."""
    return max(1, math.ceil(len(texte) / 4))


def construire_docs(a) -> tuple[list[dict], list[str]]:
    rng = random.Random(a.graine)
    paras = rg.paragraphes(pathlib.Path(a.corpus))
    if len(paras) < 40:
        raise SystemExit(f"corpus trop court : {len(paras)} paragraphes")
    docs = [rg.construire_document(paras, i, rng, a.sections) for i in range(a.documents)]
    noms = [c for c in a.conditions.split(",") if c]
    inconnus = [c for c in noms if c not in (
        "table", "table_plus_derniere", "gist", "full2", "closed_book", "wrong_table")]
    if inconnus:
        raise SystemExit(f"bras inconnus : {inconnus}")
    return docs, noms


def verifier_unite(docs: list[dict], noms: list[str]) -> dict:
    """Dry-run CPU : contrôles de table, d'absence du code cible, de tailles. Aucun modèle."""
    tailles = {n: {"mots": 0, "jetons_estimes": 0} for n in noms}
    echecs: list[str] = []
    n_lignes, table_exemple = [], ""
    for i, doc in enumerate(docs):
        autre = docs[(i + 1) % len
… [3236 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '246,367p' tools/r21_entites.py", "description": "Read modes mesure and main in r21_entites.py"}`

  ```
print("\nTable exemple (doc00) :")
    print(res["table_exemple"])
    print("\nTailles moyennes (mots / jetons estimés ≈ car./4, sans tokenizer) :")
    print("| bras | mots | jetons estimés |")
    print("|---|---:|---:|")
    for nom, t in res["tailles_moyennes"].items():
        print(f"| {nom} | {t['mots']:.1f} | {t['jetons_estimes']:.1f} |")
    if res["ratio_table_sur_full2_jetons_estimes"] is not None:
        print(f"\nratio table / full2 (jetons estimés) : "
              f"{res['ratio_table_sur_full2_jetons_estimes']:.3f}")
    if res["controles_verts"]:
        print("\ncontrôles : tous verts")
    else:
        print(f"\ncontrôles : {len(res['echecs'])} échec(s)")
        for e in res["echecs"][:20]:
            print("  - " + e)


def mode_unite(a) -> int:
    docs, noms = construire_docs(a)
    res = verifier_unite(docs, noms)
    afficher_unite(res)
    if a.json:
        p = pathlib.Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False),
                     encoding="utf-8")
        print(f"\nJSON (dry-run) : {a.json}")
    return 0 if res["controles_verts"] else 1


def 
… [4624 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création de tools/r21_concurrents.py en blocs de ≤80 lignes

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py", "content": "#!/usr/bin/env python3\n\"\"\"r21_concurrents.py — R2.1 suite n° 3 : concurrents séparés à longueur constante.\n\nLA QUESTION (pré-enregistrée dans work/r21-concurrents/preregistrement.md). Dans too … [6313 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Ajout des bras, notation héritée et construction des documents

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py", "old_string": "    else:\n        s_voisin, s_ancien = pair\n        ajouter(3 * (s_voisin - 1), doc[\"phrase_voisin\"])\n        ajouter(3 * (s_ancien - 1), doc[\"phrase_ancien\"])\n    return [\"\\n\\n\".join … [2889 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout des contrôles CPU par document

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py", "old_string": "    docs = [construire_document(paras, i, rng, a.sections) for i in range(a.documents)]\n    return docs, noms", "new_string": "    docs = [construire_document(paras, i, rng, a.sections) for i in … [5249 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout du vérificateur --unite et de son affichage

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py", "old_string": "    return {\"echecs\": echecs, \"ok_fait\": ok_fait, \"ok_positions\": ok_positions,\n            \"ok_longueur\": ok_longueur, \"ok_closed\": ok_closed, \"ok_wrong\": ok_wrong,\n            \"l … [4217 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout du mode --mesure (garde pré-enregistrement) et de la CLI

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py", "old_string": "    return 0 if res[\"controles_verts\"] else 1", "new_string": "    return 0 if res[\"controles_verts\"] else 1\n\n\ndef verifier_preregistrement() -> pathlib.Path:\n    \"\"\"Garde : aucun run  … [4387 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py", "old_string": "    print(f\"\\nJSON : {p}\")\n    return 0", "new_string": "    print(f\"\\nJSON : {p}\")\n    return 0\n\n\ndef main() -> int:\n    ap = argparse.ArgumentParser()\n    mode = ap.add_mutually_ex … [1150 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Rédaction du pré-enregistrement CPU avant toute mesure

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-concurrents/preregistrement.md", "content": "# Pré-enregistrement — R2.1 suite n° 3 : concurrents séparés à longueur constante\n\n- **Question** : sur des documents synthétiques à **longueur totale constante** (30 × 12 sections, … [5291 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-concurrents/preregistrement.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution du mode --unite pour valider la construction CPU

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m py_compile tools/r21_concurrents.py && time python3 tools/r21_concurrents.py --unite", "description": "Compile and run CPU --unite mode", "timeoutMs": 120000}`

  ```
[unite] 30 documents · 12 sections · 7 bras
Positions attendues des quasi-appariements (fait en section 2) :
  adjacent : section 2, adjacents au fait
  separes_d3 : sections 3/4
  separes_d6 : sections 6/7
  separes_d10 : sections 10/11

Tailles moyennes des prompts (sections / mots / caractères) :
| bras | sections | mots | caractères |
|---|---:|---:|---:|
| adjacent | 12 | 2785.9 | 16595.3 |
| separes_d3 | 12 | 2785.9 | 16595.3 |
| separes_d6 | 12 | 2785.9 | 16595.3 |
| separes_d10 | 12 | 2785.9 | 16595.3 |
| gist | 2 | 291.3 | 1701.4 |
| closed_book | 0 | 12.0 | 51.0 |
| wrong_gist | 2 | 291.3 | 1701.4 |

Contrôles : fait_en_section_2=29 · positions_concurrents=30 · longueur_constante=30 · code_cible_absent_closed_book=30 · code_cible_absent_wrong_gist=29
contrôles : 2 échec(s)
  - doc26 : wrong_gist n'apporte pas le fait d'un autre document
  - doc27 : code cible absent du prompt gist
[stderr]

real	0m0,315s
user	0m0,264s
sys	0m0,051s
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Diagnostic des deux échecs --unite (doc26, doc27)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib, random, sys\nsys.path.insert(0,'tools')\nimport r21_gist as rg, r21_concurrents as rc\nparas=rg.paragraphes(pathlib.Path('data/corpus_fr_litterature.txt'))\nrng=random.Random(20261203)\ndocs=[rc.cons … [530 caractères tronqués]`

  ```
25 doc25 VD-608 ['VA-331', 'LA-566', 'VC-350', 'MA-232', 'NE-439']
 gist: 'Les cinq collègues se regardaient. Le sceau de la maison porte le code VD-608. On peut croire que les battements de leur coeur avaient subi une légère accélérat'
 fait in gist: True
26 doc26 LA-161 ['PA-765', 'VB-553', 'VG-232', 'MA-661', 'KD-996']
 gist: 'Orlando soy, Quijote, que, perdido por Angélica, vi remotos mares, ofreciendo a la Fama en sus altares aquel valor que respetó el olvido. Le sceau de la maison '
 fait in gist: True
27 doc27 NE-732 ['MH-829', 'TC-718', 'NH-596', 'XC-693', 'XD-151']
 gist: 'El ventero, que, como está dicho, era un poco socarrón y ya tenía algunos barruntos de la falta de juicio de su huésped, acabó de creerlo cuando acabó de oírle '
 fait in gist: False
28 doc28 LG-360 ['XC-186', 'XA-108', 'LH-401', 'XD-794', 'ZF-355']
 gist: '— Señor caballero —replicó el mercader—, suplico a vuestra merced, en nombre de todos estos príncipes que aquí estamos, que, porque no encarguemos nuestras conc'
 fait in gist: True
collisions:
  ```

### 🤖 Assistant

⏵ Correction des contrôles --unite : héritage du gist tronqué à 900 caractères

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py", "old_string": "    bras = construire_bras(doc, autre, noms)\n    ok_closed = ok_wrong = True\n    for nom, prompt in bras.items():\n        if nom in (\"closed_book\", \"wrong_gist\"):\n            if fait in p … [2551 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Nouvelle exécution de --unite après correction

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/r21_concurrents.py --unite", "description": "Re-run CPU --unite checks", "timeoutMs": 120000}`

  ```
[unite] 30 documents · 12 sections · 7 bras
Positions attendues des quasi-appariements (fait en section 2) :
  adjacent : section 2, adjacents au fait
  separes_d3 : sections 3/4
  separes_d6 : sections 6/7
  separes_d10 : sections 10/11

Tailles moyennes des prompts (sections / mots / caractères) :
| bras | sections | mots | caractères |
|---|---:|---:|---:|
| adjacent | 12 | 2785.9 | 16595.3 |
| separes_d3 | 12 | 2785.9 | 16595.3 |
| separes_d6 | 12 | 2785.9 | 16595.3 |
| separes_d10 | 12 | 2785.9 | 16595.3 |
| gist | 2 | 291.3 | 1701.4 |
| closed_book | 0 | 12.0 | 51.0 |
| wrong_gist | 2 | 291.3 | 1701.4 |

Contrôles : fait_en_section_2=30 · positions_concurrents=30 · longueur_constante=30 · code_cible_absent_closed_book=30 · code_cible_absent_wrong_gist=30
contrôles : tous verts
  ```

### 🤖 Assistant

⏵ Création des tests CPU tools/tests/test_r21_concurrents.py

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_concurrents.py", "content": "\"\"\"Tests CPU (< 20 s) de R2.1 suite n° 3 — concurrents séparés, longueur constante.\n\nCouvre : construction des 30 documents, fait toujours en section 2, positions des deux\nquasi-app … [5335 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_concurrents.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction de deux assertions du premier bloc de tests

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_concurrents.py", "old_string": "                else:\n                    self.assertEqual((vus_voisin, vus_ancien),\n                                     (list(rc.POSITIONS_CONCURRENTS[nom])[0],\n                   … [4170 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_concurrents.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajustements du vérificateur et ajout des tests de notation/négatifs/CLI

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py", "old_string": "    pair = POSITIONS_CONCURRENTS[nom]\n    if pair is None:\n        if doc[\"phrase_fait\"] not in blocs[4]:\n            raise ValueError(\"phrase du fait absente de la section 2\")\n        bl … [413 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_concurrents.py", "old_string": "            for nom in rc.BRAS_CONTENU:\n                self.assertIn(doc[\"fait\"], bras[nom])\n                self.assertEqual(bras[nom].count(\"\\n\\nSection \"), 11)\n            … [3475 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_concurrents.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout des contrôles négatifs CPU et tests CLI

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_concurrents.py", "old_string": "        texte = json.dumps(res, ensure_ascii=False, allow_nan=False)\n        strict = charger_strict(texte)\n        self.assertEqual(strict[\"schema\"], \"drave.r21-concurrents-unite … [4734 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_concurrents.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution des tests CPU

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m unittest tools.tests.test_r21_concurrents -v", "description": "Run CPU unit tests for r21_concurrents", "timeoutMs": 120000}`

  ```
[stderr]
test_cli_modes_et_bras_invalide (tools.tests.test_r21_concurrents.TestR21Concurrents.test_cli_modes_et_bras_invalide) ... ok
test_cli_unite_json_strict_sans_torch (tools.tests.test_r21_concurrents.TestR21Concurrents.test_cli_unite_json_strict_sans_torch) ... ok
test_controles_negatifs_cpu (tools.tests.test_r21_concurrents.TestR21Concurrents.test_controles_negatifs_cpu) ... ok
test_documents_fait_lointains_positions_et_longueur (tools.tests.test_r21_concurrents.TestR21Concurrents.test_documents_fait_lointains_positions_et_longueur) ... ok
test_notation_heritee (tools.tests.test_r21_concurrents.TestR21Concurrents.test_notation_heritee) ... ok
test_preregistrement_et_garde_mesure (tools.tests.test_r21_concurrents.TestR21Concurrents.test_preregistrement_et_garde_mesure) ... ok
test_prompts_controles_et_heritage_r21_gist (tools.tests.test_r21_concurrents.TestR21Concurrents.test_prompts_controles_et_heritage_r21_gist) ... ok
test_unite_verte_et_json_strict (tools.tests.test_r21_concurrents.TestR21Concurrents.test_unite_verte_et_json_strict) ... ok

----------------------------------------------------------------------
Ran 8 tests in 1.348s

OK

real	0m1,498s
user	0m1,252s
sys	0m
… [6 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout des preuves CPU au pré-enregistrement et rédaction du rapport de préparation

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-concurrents/preregistrement.md", "old_string": "- **Garde-fous** : aucun fichier existant modifié, aucun commit, aucun `git add`, `en-cours`/`roadmap`/`AGENTS`/`journal` non touchés. Le JSON de mesure `reports/r21-concurrents.js … [1766 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-concurrents/preregistrement.md has been updated successfully.
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-concurrents.md", "content": "# R2.1 suite n° 3 — concurrents séparés à longueur constante : pré-enregistrement et préparation\n\n> **Statut** : outil écrit, tests CPU verts, pré-enregistrement écrit. **Mesure GPU non  … [6032 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-concurrents.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification finale : tests CPU, état git et absence de JSON de mesure

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m unittest tools.tests.test_r21_concurrents -v 2>&1 | tail -14 && echo \"---- git status ----\" && git status --short && echo \"---- json mesure present? ----\" && ls reports/r21-concurrents.json 2>/dev/null || echo \"absent … [75 caractères tronqués]`

  ```
test_cli_modes_et_bras_invalide (tools.tests.test_r21_concurrents.TestR21Concurrents.test_cli_modes_et_bras_invalide) ... ok
test_cli_unite_json_strict_sans_torch (tools.tests.test_r21_concurrents.TestR21Concurrents.test_cli_unite_json_strict_sans_torch) ... ok
test_controles_negatifs_cpu (tools.tests.test_r21_concurrents.TestR21Concurrents.test_controles_negatifs_cpu) ... ok
test_documents_fait_lointains_positions_et_longueur (tools.tests.test_r21_concurrents.TestR21Concurrents.test_documents_fait_lointains_positions_et_longueur) ... ok
test_notation_heritee (tools.tests.test_r21_concurrents.TestR21Concurrents.test_notation_heritee) ... ok
test_preregistrement_et_garde_mesure (tools.tests.test_r21_concurrents.TestR21Concurrents.test_preregistrement_et_garde_mesure) ... ok
test_prompts_controles_et_heritage_r21_gist (tools.tests.test_r21_concurrents.TestR21Concurrents.test_prompts_controles_et_heritage_r21_gist) ... ok
test_unite_verte_et_json_strict (tools.tests.test_r21_concurrents.TestR21Concurrents.test_unite_verte_et_json_strict) ... ok

----------------------------------------------------------------------
Ran 8 tests in 1.328s

OK
---- git status ----
?? reports/rapport-r21-
… [119 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/r21_concurrents.py --unite | tail -8 && echo \"---- diff r21_gist ----\" && git diff --stat -- tools/r21_gist.py && echo \"---- allowed files ----\" && ls -la tools/r21_concurrents.py tools/tests/test_r21_concurrents.py … [155 caractères tronqués]`

  ```
| separes_d6 | 12 | 2785.9 | 16595.3 |
| separes_d10 | 12 | 2785.9 | 16595.3 |
| gist | 2 | 291.3 | 1701.4 |
| closed_book | 0 | 12.0 | 51.0 |
| wrong_gist | 2 | 291.3 | 1701.4 |

Contrôles : fait_en_section_2=30 · positions_concurrents=30 · longueur_constante=30 · code_cible_absent_closed_book=30 · code_cible_absent_wrong_gist=30
contrôles : tous verts
---- diff r21_gist ----
---- allowed files ----
-rw-------. 1 stephane stephane  6266 18 déc 20:01 reports/rapport-r21-concurrents.md
-rw-------. 1 stephane stephane 22777 18 déc 20:00 tools/r21_concurrents.py
-rw-------. 1 stephane stephane 12192 18 déc 20:00 tools/tests/test_r21_concurrents.py
-rw-------. 1 stephane stephane  6849 18 déc 20:01 work/r21-concurrents/preregistrement.md
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "R2.1 suite n° 3 livrée (aucun commit, aucun fichier existant modifié, GPU non touché).\nFichiers créés : tools/r21_concurrents.py, tools/tests/test_r21_concurrents.py, reports/rapport-r21-concurrents.md, work/r21-concurrents/preregistr … [1695 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Livrable R2.1 concurrents terminé, tests CPU verts

1. **Fait** — outil `tools/r21_concurrents.py` créé (import de `r21_gist.py` sans modification) ; `--unite` vérifie 30 documents, 7 bras, contrôles tous verts ; 8 tests CPU verts (1,3 s, sans torch) ; aucune mesure GPU.
2. **Fichiers** — `tools/r21_concurrents.py`, `tools/tests/test_r21_concurrents.py`, `reports/rapport-r21-concurrents.md`, `work/r21-concurrents/preregistrement.md` ; `reports/r21-concurrents.json` absent (réservé à `--mesure`).
3. **Mesure** — commande prête non lancée : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_concurrents.py --mesure --documents 30 --sections 12 --json reports/r21-concurrents.json` ; résultat CPU `--unite` : fait §2 30/30, positions 30/30, longueur constante 30/30, code cible absent `closed_book`/`wrong_gist` 30/30.
4. **Contrôle négatif** — `closed_book` et `wrong_gist` sans code cible sur 30/30 ; tests CPU : fait déplacé/absent, quasi-appariement absent, longueur asymétrique ou code cible injecté dans la question font échouer `--unite`.
5. **Ce qui pourrait le rendre faux** — documents synthétiques et codes saillants, positions corrélées au rang dans le document, longueur vérifiée en mots/caractères sans tokenizer, un seul modèle/graine/question, gist hérité tronqué à 900 caractères (doc27 sans fait dans le gist).
6. **Limites** — mesure GPU non lancée, aucun chiffre modèle, pas de tokenizer ni de contrôle de troncature réelle à 6144 jetons, pas de seconde graine ni de croisement `gist` × distance.
7. **Prochaine action** — lancer la commande GPU ci-dessus quand le GPU est libre, puis reporter les chiffres mesurés dans la fiche et le JSON.
8. **Diff d'état** — `R2.1 suite n° 3 : tools/r21_concurrents.py (bras adjacent/separes_d3/d6/d10 + gist/closed_book/wrong_gist, longueur constante) et tests CPU verts (8/8, --unite 30/30) ; pré-enregistrement écrit, mesure GPU Qwen2.5-3B non lancée.`
9. **Commit** — aucun (aucun `git add`).
10. **Blocage** — aucun (mesure GPU volontairement non lancée ici).

