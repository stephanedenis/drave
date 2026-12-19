# Session DSH — relecture

- identifiant : `31dd16bb-a03d-41e4-9502-9b9b619fd3db`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 19:32:22
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (GPU occupés ; ne charge pas de modèle).

OBJECTIF (suite R21, next action n° 2 de `reports/rapport-r21-gist.md` § 8 : « La table d'entités : un gist d'entités et de faits (pas de phrases), pour la question multi-sections ») : écrire l'outil `tools/r21_entites.py` qui construit, pour chaque document synthétique de `r21_gist.py` (inspecte `grep -n 'def '`, extraits ciblés ; ne le modifie pas), une **table d'entités et de faits compacte** (pas de phrases complètes) : entités (ex. `sceau de la maison`, `sceau voisin`, `ancien sceau`), attributs/codes associés, section source ; construire les prompts `table` (table seule + question) et `table_plus_derniere` (table + dernière section) et comparer aux bras `gist`, `full2`, `closed_book`, `wrong_table` (table d'un autre document) sur les 30 documents. L'outil doit avoir un mode `--unite` (test/dry-run CPU sans transformers : vérifie la table, l'absence du code cible dans closed_book/wrong_table, la taille en mots/jetons estimés, les contrôles) et un mode `--mesure --json …` (même modèle Qwen2.5-3B-Instruct que `r21_gist.py`, `CUDA_VISIBLE_DEVICES=1`, bf16 greedy 64 jetons) **sans le lancer ici** (le GPU1 tourne un job de fond ; le principal le lancera). Pré-enregistre la question/attendu dans `work/r21-entites/preregistrement.md` avant tout run GPU ; JSON strict, test(s) CPU verts, fiche courte. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/r21_entites.py`, `tools/tests/test_r21_entites.py`, `reports/rapport-r21-table-entites.md` (fiche pré-enregistrement/préparation, pas de chiffre modèle inventé), `work/r21-entites/pre-registration.md` et `work/r21-entites/` ; le JSON final sera écrit plus tard par `--mesure` (ne pas inventer de résultat GPU).

LIVRABLE : outil + tests CPU verts + fiche pré-enregistrement (10 premières lignes : question, mesure prévue, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + commande GPU exacte prête. Réponds en 10 lignes (précédé de ⏵) :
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

⏵ Inspection de r21_gist.py et du rapport R21 pour cadrer l'outil.

- **bash** `{"command": "ls tools/r21_gist.py tools/tests/ 2>/dev/null | head; wc -l tools/r21_gist.py reports/rapport-r21-gist.md 2>/dev/null; ls work/ | grep -i r21 | head", "description": "Locate R21 files and line counts"}`

  ```
tools/r21_gist.py

tools/tests/:
cic
code
documents
interactions
linguistique
maths
__pycache__
  285 tools/r21_gist.py
  285 reports/rapport-r21-gist.md
  570 total
  ```

- **bash** `{"command": "grep -n 'def \\|^class ' tools/r21_gist.py | head -50", "description": "List functions in r21_gist.py"}`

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
  ```

- **bash** `{"command": "sed -n '1,80p' tools/r21_gist.py", "description": "Read head of r21_gist.py"}`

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

- **bash** `{"command": "sed -n '81,180p' tools/r21_gist.py", "description": "Read middle of r21_gist.py"}`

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

- **bash** `{"command": "sed -n '181,285p' tools/r21_gist.py", "description": "Read tail of r21_gist.py"}`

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

- **bash** `{"command": "sed -n '230,285p' reports/rapport-r21-gist.md", "description": "Read tail of R21 report"}`

  ```
ou après → une autre entité) retrouve **30/30** la bonne phrase et rend **93,3 %** à **118 jetons**,
sans savoir où est le fait. Le gist oracle (93,3 %, citation 90 %) fait un peu mieux ; le filtre, lui,
est **déployable** — c'est le levier de R2.1 : **réduire le contexte à l'entité**, pas l'agrandir.

**Le coût.** 587 jetons contre 4 823 : **8,2× moins** d'entrée pour **7× plus** de réponses justes.
C'est la courbe que R demande : la compréhension par unité de calcul, pas le débit.

## 5. Les contrôles, un par un

- **Closed-book** : **0 % de bonnes réponses, 100 % de refus** (« inconnu ») — sans le texte, le
  modèle ne devine pas ; le protocole ne fuit pas et le fait planté n'est pas dans ses poids.
- **Wrong-gist** : **0 % de bonnes réponses et 96,7 % de codes inventés** — le modèle répond avec le
  code de l'autre document, sans hésiter : la forme du gist ne suffit pas, son **contenu** porte.
- **Position** : `full6` et `full_last` contre `full2` — **0,133 → 0,100 → 0,767** de la section 2 à
  la section 6 puis à la dernière : la courbe est plate au milieu et décolle à la fin. Le fait en
  § 6 fait **moins bien** qu'en § 2 (0,100 contre 0,133) ; seule la fin protège.
- **Citat
… [2591 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/tests/*.py 2>/dev/null | head -20; ls tools/tests | head; ls tools | grep -i 'test\\|porte' | head -20", "description": "Inspect test layout in tools"}`

  ```
tools/tests/qualifier_politique_drvm.py
tools/tests/qualifier_porte_bouge_drvm.py
tools/tests/qualifier_porte_drvm.py
tools/tests/qualifier_porte_fenetre_drvm.py
tools/tests/qualifier_porte_minute_drvm.py
tools/tests/qualifier_porte_mobile_drvm.py
tools/tests/qualifier_porte_sto_drvm.py
tools/tests/qualifier_porte_sto_graines.py
tools/tests/test_a62_flux_int6_graine.py
tools/tests/test_a62_flux_int6.py
tools/tests/test_a62_flux_quant.py
tools/tests/test_a62_latence.py
tools/tests/test_a62_routage_appris.py
tools/tests/test_adaptateur_v14_mots.py
tools/tests/test_banc_palier1_v4.py
tools/tests/test_banc_performance.py
tools/tests/test_calibration_v14.py
tools/tests/test_chef_v14_serialiser.py
tools/tests/test_compteur_flux_hc.py
tools/tests/test_consignes_analogie.py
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
exporter_gguf_dense.py
exporter_gguf.py
importer_udhr.py
porte-a2.6-experts.sh
porte-action.sh
porte-adaptateur-sortie.sh
porte-audit-drapeaux.sh
porte-b1110-hybride.sh
porte-balayage.sh
porte-banc-performance.sh
porte-bloc-code.sh
porte-bloc-linguistique.sh
porte-bloc-maths.sh
… [132 caractères tronqués]
  ```

- **bash** `{"command": "ls work/ 2>/dev/null | head -30; ls reports/r21* 2>/dev/null; grep -n 'r21_gist\\|test_r21' tools/toutes-les-portes.sh tools/*.sh 2>/dev/null | head -20", "description": "Check work dir and R21 wiring"}`

  ```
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
corpus-propre-large
corpus-wiki-langues.log
reports/r21-analyse.json
reports/r21-filtre-05b.json
reports/r21-filtre.json
reports/r21-filtre-ordre.json
reports/r21-filtre-seed2.json
reports/r21-gist-05b.json
reports/r21-gist-isolement-05b.json
reports/r21-gist-isolement.json
reports/r21-gist.json
reports/r21-gist-seed2.json
reports/r21-gist-seed3.json
  ```

- **bash** `{"command": "sed -n '1,50p' tools/tests/test_a62_flux_quant.py; echo ---; grep -n 'unittest\\|pytest' tools/tests/test_r21* 2>/dev/null | head", "description": "Check existing test style"}`

  ```
"""Tests rapides (<20 s) de A6.2 — flux d'experts quantifié (f16/int8/int2).

Couvre :
  * formule d'octets quantifiés (f16, int8 par tenseur/expert, int2, échelles),
    sur un modèle synthétique paramétré et sur le petit modèle local ;
  * cast f16 et quantification int8/int2 : échelles, erreurs, déterminisme ;
  * copie de modèle : l'original n'est jamais modifié ;
  * refus nommés (schéma, NaN/Inf, divisibilité, axe) et JSON strict ;
  * CLI borné sur le petit modèle local (échantillon réduit, tmpdir).
Aucun gros GGUF n'est lu, rien n'est écrit dans reports/.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

import numpy as np
import torch

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import a62_flux_quant as fq  # noqa: E402
import a62_routage_appris as a62  # noqa: E402


def _manifest_et_tenseurs(ne: int, eh: int, d: int, nb: int,
                          graine: int = 0) -> tuple[dict, dict[str, torch.Tensor], dict]:
    """Petit manifeste complet (architecture + nbytes) et tenseurs FFN synthétiques.
… [664 caractères tronqués]
  ```

- **bash** `{"command": "ls data/corpus_fr_litterature.txt 2>/dev/null; grep -c '' work/r21-entites 2>/dev/null; ls work/r21-entites 2>/dev/null; git status --short | head -10", "description": "Check corpus, work dir, git state"}`

  ```
data/corpus_fr_litterature.txt
M  docs/pilotage/backlog/N4-usage-sft.md
M  docs/pilotage/backlog/R31-restitution-sft.md
M  docs/pilotage/en-cours.md
M  docs/pilotage/manques.md
M  docs/pilotage/roadmap-n-natif.md
M  docs/pilotage/roadmap.md
 M journal/README.md
 M journal/sessions/1f489064-e132-49fb-ac9d-c473c963974b/digest.md
 M journal/sessions/1f489064-e132-49fb-ac9d-c473c963974b/rapport.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
  ```

### 🤖 Assistant

⏵ Écriture de tools/r21_entites.py (table d'entités, bras, modes --unite/--mesure).

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py", "content": "#!/usr/bin/env python3\n\"\"\"r21_entites.py — R2.1 suite n° 2 : une table d'entités et de faits bat-elle le gist ?\n\nLA QUESTION (pré-enregistrée dans work/r21-entites/preregistrement.md). Sur les mêm … [17214 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Test du dry-run CPU --unite sur les 30 documents.

- **bash** `{"command": "python3 tools/r21_entites.py --unite", "description": "Run CPU dry-run unite mode"}`

  ```
[unite] 30 documents · 6 bras · [6] lignes par table

Table exemple (doc00) :
Entité | Attribut | Valeur | Section
[l'auteur désire exprimer ici sa reconnaissance envers le traducteur de ce qu'il a remplacé par des parodies de sa composition quelques parodies de morceaux de poésie anglais, qui n'avaient de valeur que pour des enfants anglais; et aussi, de ce qu'il a su donner en jeux de mots français les équivalents des jeux de mots anglais, dont la traduction n'était pas possible.] le registre | code | PE-416 | section 1
sceau de la maison | code | MA-279 | section 2
registre | code | LF-233 | section 3
registre | code | LG-551 | section 4
sceau de la maison voisine | code | ZC-867 | section 5
ancien sceau de la maison | code | SE-279 | section 7

Tailles moyennes (mots / jetons estimés ≈ car./4, sans tokenizer) :
| bras | mots | jetons estimés |
|---|---:|---:|
| table | 106.9 | 130.0 |
| table_plus_derniere | 321.0 | 448.7 |
| gist | 291.3 | 425.9 |
| full2 | 2785.9 | 4149.1 |
| closed_book | 12.0 | 13.0 |
| wrong_table | 106.9 | 130.0 |

ratio table / full2 (jetons estimés) : 0.031

contrôles : 20 échec(s)
  - doc00 : 2 codes du registre (3 attendus)
  - doc01 : 1 codes du regi
… [969 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys, pathlib, random\nsys.path.insert(0,'tools')\nimport r21_gist as rg, r21_entites as e\nrng=random.Random(20261203)\nparas=rg.paragraphes(pathlib.Path('data/corpus_fr_litterature.txt'))\nfor i in (0,2):\n d=rg.construire_document(paras,i,rng,12)\n for k,s in  … [209 caractères tronqués]`

  ```
0 1 'Les rames et le gouvernail.\n\nSoudain trois cris se font entendre, Cris funestes à la langueur Dont je ne pouvais me défendre Par ce temps chaud, qui rend rêveur'
0 2 'Le sceau de la maison porte le code MA-279'
0 3 's yeux sur le livre que lisait sa sœur; mais quoi! pas d\'images, pas de dialogues! "La belle avance," pensait Alice, "qu\'un livre sans images, sans causeries!".'
0 4 "regarda, puis se prit à courir de plus belle, Alice sauta sur ses pieds, frappée de cette idée que jamais elle n'avait vu de lapin avec un gousset et une montre"
0 5 'était bien probable.)\n\nTombe, tombe, tombe! "Cette chute n\'en finira donc pas! Je suis curieuse de savoir combien de milles j\'ai déjà faits," dit-elle tout haut'
0 7 " porte le code SE-279.\n\nTout à coup elle rencontra sur son passage une petite table à trois pieds, en verre massif, et rien dessus qu'une toute petite clef d'or"
2 1 'is vraiment fatiguée de n\'être qu\'une petite nabote!" Le registre porte le code TC-756.\n\nC\'est ce qui arriva en effet, et bien plus tôt qu\'elle ne s\'y attendait'
2 2 'Le sceau de la maison porte le code VE-675'
2 3 'registre porte le code SA-503.\n\n"Marianne! Marianne!" criait la voix; "allez
… [595 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction de l'extraction (bornes de phrase manquantes dans le corpus).

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py", "old_string": "MOTIF_FAIT = re.compile(r\"(.+?)\\s+porte\\s+le\\s+code\\s+([A-Z]{2}-\\d{3})\\b\")\nMOTIF_CODE = re.compile(r\"\\b[A-Z]{2}-\\d{3}\\b\")\nENTETES_TABLE = \"Entité | Attribut | Valeur | Section\"", "ne … [188 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py", "old_string": "def extraire_faits(doc: dict) -> list[dict]:\n    \"\"\"Une ligne par phrase « <entité> porte le code <code> », avec sa section source (1-based).\"\"\"\n    lignes = []\n    for num, section in enume … [1323 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/r21_entites.py --unite", "description": "Re-run CPU dry-run unite mode"}`

  ```
[unite] 30 documents · 6 bras · [6] lignes par table

Table exemple (doc00) :
Entité | Attribut | Valeur | Section
] le registre | code | PE-416 | section 1
sceau de la maison | code | MA-279 | section 2
registre | code | LF-233 | section 3
registre | code | LG-551 | section 4
sceau de la maison voisine | code | ZC-867 | section 5
ancien sceau de la maison | code | SE-279 | section 7

Tailles moyennes (mots / jetons estimés ≈ car./4, sans tokenizer) :
| bras | mots | jetons estimés |
|---|---:|---:|
| table | 87.7 | 102.3 |
| table_plus_derniere | 301.7 | 421.0 |
| gist | 291.3 | 425.9 |
| full2 | 2785.9 | 4149.1 |
| closed_book | 12.0 | 13.0 |
| wrong_table | 87.7 | 102.3 |

ratio table / full2 (jetons estimés) : 0.025

contrôles : 6 échec(s)
  - doc00 : 2 codes du registre (3 attendus)
  - doc21 : 2 codes du registre (3 attendus)
  - doc25 : 2 codes du registre (3 attendus)
  - doc27 : entité « sceau de la maison voisine » absente
  - doc28 : entité « sceau de la maison voisine » absente
  - doc28 : 0 codes du registre (3 attendus)
[exit code: 1]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys, pathlib, random\nsys.path.insert(0,'tools')\nimport r21_gist as rg, r21_entites as e\nrng=random.Random(20261203)\nparas=rg.paragraphes(pathlib.Path('data/corpus_fr_litterature.txt'))\nfor i in (27,28):\n d=rg.construire_document(paras,i,rng,12)\n print('do … [428 caractères tronqués]`

  ```
doc 27 fait MA-279 dist ['PE-416', 'LF-233', 'LG-551', 'ZC-867', 'SE-279']
 sec 1 found PE-416 entite= 'registre'
 sec 2 found MA-279 entite= 'sceau de la maison'
 sec 3 found LF-233 entite= 'registre'
 sec 4 found LG-551 entite= 'registre'
 sec 5 found ZC-867 entite= 'se tratasen los andantes caballeros; y que si él hubiera recebido la orden de caballería, que él le diera a entender su alevosía: le sceau de la maison voisine'
   ctx voisine: 'ido la orden de caballería, que él le diera a entender su alevosía: Le sceau de la maison voisine porte le code ZC-867.\n\nDecía esto con tanto brío y denuedo, qu'
 sec 7 found SE-279 entite= 'ancien sceau de la maison'
doc 28 fait VE-675 dist ['TC-756', 'SA-503', 'VH-138', 'TA-689', 'TC-405']
 sec 1 found TC-756 entite= 'a él por tales los tenía y juzgaba; y, cuando llegaron a trecho que se pudieron ver y oír, levantó don quijote la voz, y con ademán arrogante dijo: le registre'
 sec 2 found VE-675 entite= 'sceau de la maison'
 sec 3 found SA-503 entite= 'y, entretanto que pugnaba por levantarse y no podía, estaba diciendo: le registre'
 sec 4 found VH-138 entite= 'de grande sentimiento, se comenzó a volcar por la tierra y a decir con debili
… [405 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py", "old_string": "BORNES = re.compile(r'[.!?\\\"«»\\n\\r]')", "new_string": "BORNES = re.compile(r'[.!?\\\"«»\\n\\r:;\\]\\)]')"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py", "old_string": "    e = re.sub(r\"^(?:Le|La|Les|L')\\s*\", \"\", brut.strip(), flags=re.I)\n    e = re.sub(r\"\\s+\", \" \", e).strip(\" .,;:\")\n    return e.lower()", "new_string": "    e = re.sub(r\"^[^A-Za-zÀ-ÿ0 … [170 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/r21_entites.py --unite", "description": "Re-run CPU dry-run unite mode"}`

  ```
[unite] 30 documents · 6 bras · [6] lignes par table

Table exemple (doc00) :
Entité | Attribut | Valeur | Section
registre | code | PE-416 | section 1
sceau de la maison | code | MA-279 | section 2
registre | code | LF-233 | section 3
registre | code | LG-551 | section 4
sceau de la maison voisine | code | ZC-867 | section 5
ancien sceau de la maison | code | SE-279 | section 7

Tailles moyennes (mots / jetons estimés ≈ car./4, sans tokenizer) :
| bras | mots | jetons estimés |
|---|---:|---:|
| table | 83.0 | 96.0 |
| table_plus_derniere | 297.0 | 414.6 |
| gist | 291.3 | 425.9 |
| full2 | 2785.9 | 4149.1 |
| closed_book | 12.0 | 13.0 |
| wrong_table | 83.0 | 96.0 |

ratio table / full2 (jetons estimés) : 0.023

contrôles : tous verts
  ```

### 🤖 Assistant

⏵ Écriture des tests CPU pour la table d'entités et les contrôles négatifs.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites.py", "content": "\"\"\"Tests CPU (< 20 s) de R2.1 suite — table d'entités et de faits (tools/r21_entites.py).\n\nCouvre : extraction compacte (6 faits, entités/codes/sections), prompts table et\ntable_plus_de … [7595 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des tests CPU de r21_entites.

- **bash** `{"command": "python3 -m unittest tools.tests.test_r21_entites -v 2>&1 | tail -30", "description": "Run CPU unit tests for r21_entites"}`

  ```
test_cli_modes_et_bras_invalide (tools.tests.test_r21_entites.TestR21Entites.test_cli_modes_et_bras_invalide) ... ok
test_cli_unite_json_strict_sans_torch (tools.tests.test_r21_entites.TestR21Entites.test_cli_unite_json_strict_sans_torch) ... ok
test_gist_et_full2_identiques_a_r21_gist (tools.tests.test_r21_entites.TestR21Entites.test_gist_et_full2_identiques_a_r21_gist) ... ok
test_prompts_et_controles_negatifs (tools.tests.test_r21_entites.TestR21Entites.test_prompts_et_controles_negatifs) ... ok
test_sections_attendues_et_notation (tools.tests.test_r21_entites.TestR21Entites.test_sections_attendues_et_notation) ... ok
test_tables_compactes_et_exactes (tools.tests.test_r21_entites.TestR21Entites.test_tables_compactes_et_exactes) ... ok
test_unite_verte_et_json_strict (tools.tests.test_r21_entites.TestR21Entites.test_unite_verte_et_json_strict) ... ok

----------------------------------------------------------------------
Ran 7 tests in 0.903s

OK
  ```

### 🤖 Assistant

⏵ Rédaction du pré-enregistrement et de la fiche de préparation (sans chiffre modèle).

- **bash** `{"command": "mkdir -p work/r21-entites && ls -d work/r21-entites", "description": "Create work/r21-entites directory"}`

  ```
work/r21-entites
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-entites/preregistrement.md", "content": "# Pré-enregistrement — R2.1 suite n° 2 : table d'entités et de faits\n\n- **Question** : sur les documents synthétiques de `r21_gist.py` (fait en section 2, trois codes lointains du regis … [3806 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-entites/preregistrement.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-entites/pre-registration.md", "content": "# Pré-enregistrement — R2.1 suite n° 2 : table d'entités et de faits\n\nCopie du pré-enregistrement (fichier de référence : `work/r21-entites/preregistrement.md`).\n\n- **Question** : su … [3129 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-entites/pre-registration.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites.md", "content": "# R2.1 suite n° 2 — table d'entités et de faits (fiche de pré-enregistrement et de préparation)\n\n- **Question** : sur les 30 documents synthétiques de `r21_gist.py` (fait en section 2, … [4876 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification finale : tests, JSON strict, état git et fichiers autorisés.

- **bash** `{"command": "python3 -m unittest tools.tests.test_r21_entites 2>&1 | tail -6; python3 -m py_compile tools/r21_entites.py tools/tests/test_r21_entites.py && echo COMPILE_OK; ls -l reports/r21-entites.json 2>/dev/null || echo \"pas de JSON final (attendu)\"", "description": "Re-run tests, compile, che … [18 caractères tronqués]`

  ```
.......
----------------------------------------------------------------------
Ran 7 tests in 0.869s

OK
COMPILE_OK
pas de JSON final (attendu)
  ```

- **bash** `{"command": "git status --short -- tools/r21_entites.py tools/tests/test_r21_entites.py reports/rapport-r21-table-entites.md work/r21-entites/ reports/r21-entites.json; echo ---; wc -l tools/r21_entites.py tools/tests/test_r21_entites.py reports/rapport-r21-table-entites.md work/r21-entites/*.md; ec … [127 caractères tronqués]`

  ```
?? reports/rapport-r21-table-entites.md
?? tools/r21_entites.py
?? tools/tests/test_r21_entites.py
---
  367 tools/r21_entites.py
  145 tools/tests/test_r21_entites.py
   55 reports/rapport-r21-table-entites.md
   13 work/r21-entites/pre-registration.md
   21 work/r21-entites/preregistrement.md
  601 total
---
# R2.1 suite n° 2 — table d'entités et de faits (fiche de pré-enregistrement et de préparation)

- **Question** : sur les 30 documents synthétiques de `r21_gist.py` (fait en section 2, trois codes lointains du registr
- **Mesure prévue** : réponse exacte (code cible), citation juste (section 2), code inventé, refus, jetons d'entrée moye
- **Dispositif** : Qwen2.5-3B-Instruct local (même snapshot que `r21_gist.py`), bf16, greedy 0 °C, 64 jetons de sortie, 
- **Contrôle négatif** : `closed_book` (question seule) et `wrong_table` (table d'un autre document) ; le code cible doi
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "R2.1 suite n° 2 (table d'entités) — préparation CPU terminée, mesure GPU NON lancée.\n\nFichiers créés (aucun fichier existant modifié, aucun commit/git add, en-cours/roadmap/AGENTS/journal intacts) :\n- tools/r21_entites.py (367 l.) : … [1786 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Préparation R2.1 table d'entités terminée, tests CPU verts, GPU non lancé.

1. **Fait** — `tools/r21_entites.py` construit la table compacte (6 faits/doc), les 6 bras (`table`, `table_plus_derniere`, `gist`, `full2`, `closed_book`, `wrong_table`) et les modes `--unite` (CPU, sans torch/transformers) et `--mesure` (Qwen2.5-3B, bf16, greedy 64 jetons, JSON strict).
2. **Fichiers** — `tools/r21_entites.py`, `tools/tests/test_r21_entites.py`, `reports/rapport-r21-table-entites.md`, `work/r21-entites/preregistrement.md`, `work/r21-entites/pre-registration.md` ; aucun fichier existant modifié.
3. **Mesure** — `python3 tools/r21_entites.py --unite` : 30/30 documents, 6 lignes/table, contrôles tous verts ; tailles estimées (car./4, sans tokenizer) table 96,0 vs full2 4149,1 (ratio ≈ 0,023) ; `python3 -m unittest tools.tests.test_r21_entites` : 7 tests verts (0,9 s) ; commande GPU prête : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure --documents 30 --sections 12 --json reports/r21-entites.json` (non lancée).
4. **Contrôle négatif** — code cible absent de `closed_book` et `wrong_table` sur 30/30 (vérifié) ; attendu quasi 0 % de bonnes réponses, `wrong_table` produisant surtout des codes inventés.
5. **Ce qui pourrait le rendre faux** — documents synthétiques/table extractive oracle, format de table inconnu du modèle, n = 30 un seul modèle/graine, quasi-appariements échouant sur l'entité plutôt que le format, jetons estimés ≠ jetons réels.
6. **Limites** — aucun run GPU ni chargement de modèle effectué ici ; un seul corpus, une seule question, modèle 3B prévu ; citation `wrong_table` notée attendue section 0 (toujours fausse, comme `wrong_gist`).
7. **Prochaine action** — lancer la commande GPU quand GPU1 est libre, lire `reports/r21-entites.json`, comparer table/gist/full2 et contrôles négatifs, puis suite n° 3.
8. **Diff d'état (pour en-cours, ≤ 60 mots)** — « R2.1 suite n° 2 : table d'entités pré-enregistrée (`work/r21-entites/preregistrement.md`), outil `tools/r21_entites.py` et 7 tests CPU verts (`--unite` 30/30, contrôles négatifs OK) ; mesure GPU Qwen2.5-3B non lancée, commande prête vers `reports/r21-entites.json`. »
9. **Commit** — aucun (ni `git add`).
10. **Blocage** — aucun.

