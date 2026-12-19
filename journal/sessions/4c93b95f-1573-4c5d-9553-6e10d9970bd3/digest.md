# Session DSH — relecture

- identifiant : `4c93b95f-1573-4c5d-9553-6e10d9970bd3`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 19:56:51
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (GPU occupés ; ne charge pas de modèle).

OBJECTIF (suite R21, next action n° 1 de `reports/rapport-r21-gist.md` § 8 : « Le gist appris : remplacer le gist extractif par un résumé du modèle, et mesurer la perte ») : écrire `tools/r21_gist_appris.py` qui réutilise par import `tools/r21_gist.py` (inspecte `grep -n 'def '`, extraits ciblés ; ne le modifie pas) pour construire un **gist appris** : demander au modèle Qwen2.5-3B-Instruct de résumer la section 2 (et éventuellement la région compagnonne) en un texte court (ex. 48–64 jetons, consigne « Résume en 2 phrases, garde les entités et codes exacts »), puis utiliser ce résumé comme `gist` à la place du gist extractif ; bras `gist_extractif`, `gist_appris`, `gist_appris_plus_derniere`, `full2`, `closed_book`, `wrong_gist` (même consigne/format que `r21_gist.py`), mesure de la fidélité du résumé au fait (code présent dans le résumé), exactitude/citation/code inventé/refus, coût en jetons. Modes `--unite` (CPU sans transformers : vérifie les 30 documents, la structure, les contrôles closed_book/wrong_gist, les prompts) et `--mesure --json reports/r21-gist-appris.json` (Qwen2.5-3B-Instruct bf16 greedy, `CUDA_VISIBLE_DEVICES=1`, deux passes : résumé puis réponse, 64 jetons) **sans lancer le GPU ici** ; pré-enregistre question/attendu/critère descriptif dans `work/r21-gist-appris/preregistrement.md` avant tout run GPU ; JSON strict, test(s) CPU verts, fiche pré-enregistrement/préparation (aucun chiffre modèle inventé). Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/r21_gist_appris.py`, `tools/tests/test_r21_gist_appris.py`, `reports/rapport-r21-gist-appris.md` (préparation), `work/r21-gist-appris/preregistrement.md` + `work/r21-gist-appris/` ; JSON de mesure réservé à `--mesure` (ne pas inventer).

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

⏵ Inspection de r21_gist.py et du rapport R21 pour réutiliser l'API

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l tools/r21_gist.py reports/rapport-r21-gist.md 2>/dev/null; grep -n 'def \\|^class \\|^BRAS\\|^ARMS\\|^SYSTEM\\|^PROMPT' tools/r21_gist.py | head -60", "description": "Inspect r21_gist.py structure"}`

  ```
285 tools/r21_gist.py
  285 reports/rapport-r21-gist.md
  570 total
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

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/tests/ | head -30; ls reports/ | grep r21; ls work/ 2>/dev/null | head -20; git status --short | head -20", "description": "List tests, reports, work dirs and status"}`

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
banc-
… [123 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py", "offset": 1, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py", "offset": 81, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py", "offset": 161, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py", "offset": 241, "limit": 45}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """r21_gist.py — R2.1 : une mémoire de travail (gist) bat-elle le contexte long ?
3: 
4: LA QUESTION. La porte de R2.1 est : « réponse dont l'indice est en section 2 après lecture de la
5: section N, avec citation ; closed-book échoue ». Autrement dit : un document long garde-t-il
6: l'information assez loin, et une **mémoire de travail** compressée (le gist de la section qui porte
7: l'indice) la garde-t-elle **mieux ou aussi bien à moindre coût** ?
8: 
9: LE DISPOSITIF (synthétique, déclaré). Des documents français de N sections (~5 500 jetons),
10: construits par juxtaposition de paragraphes réels du corpus. Un **fait planté** est posé dans la
11: section 2 : « Le sceau de la maison porte le code KX-482. » Cinq **distracteurs** portent d'autres
12: codes, dont deux **quasi-appariements** (« le sceau de la maison voisine », « l'ancien sceau de la
13: maison ») : une lecture de surface peut se tromper d'entité. La question ne dit pas la section.
14: 
15: LES BRAS.
16:   · `full2`      : le document entier, le fait en section 2 (la porte) ;
17:   ·
… [3220 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py</path>
<type>file</type>
<content>
81: 
82: 
83: def inserer_au_milieu(paragraphe: str, phrase: str) -> str:
84:     phrases = paragraphe.split(". ")
85:     milieu = max(1, len(phrases) // 2)
86:     phrases.insert(milieu, phrase.rstrip("."))
87:     p = ". ".join(phrases)
88:     return p if p.endswith(".") else p + "."
89: 
90: 
91: def construire_document(paras: list[str], i: int, rng: random.Random,
92:                         n_sections: int = 12) -> dict:
93:     """`n_sections` sections de 3 paragraphes ; le fait est au milieu de la section 2."""
94:     besoin = 3 * n_sections
95:     debut = (i * besoin) % max(1, len(paras) - besoin)
96:     blocs = paras[debut:debut + besoin]
97:     while len(blocs) < besoin:
98:         blocs.append(paras[0])
99:     fait = code(rng)
100:     phrase_fait = f"Le sceau de la maison porte le code {fait}."
101:     blocs[4] = inserer_au_milieu(blocs[4], phrase_fait)
102:     # cinq distracteurs : trois loin, deux quasi-appariements (l'entité est presque la bonne)
103:     lointains = [code(rng) for _ in range(3)]
104:     voisin = code(rng)
105:     ancien = code(rng)

… [2875 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py</path>
<type>file</type>
<content>
161:         # dernière section seule (loin d'environ une section, sans distracteurs).
162:         "court": f"Texte :\n\nSection 2. {s2}\n\nQuestion : {QUESTION}",
163:         "court_distract": (f"Texte :\n\nSection 2. {s2}\n\nSection 5. {voisin}\n\n"
164:                            f"Section 7. {ancien}\n\nQuestion : {QUESTION}"),
165:         "loin_sans": (f"Texte :\n\nSection 2. {s2}\n\nSection {n}. " + doc["sections"][-1]
166:                       + f"\n\nQuestion : {QUESTION}"),
167:         "full6": prompt_document(deplacer(doc, min(5, n - 1))),
168:         "full_last": prompt_document(deplacer(doc, n - 1)),
169:         "gist": ("Texte :\n\nSection 2. " + gist(doc) + f"\n\nSection {n}. " + doc["sections"][-1]
170:                  + f"\n\nQuestion : {QUESTION}"),
171:         "closed_book": f"Question : {QUESTION}",
172:         "wrong_gist": ("Texte :\n\nSection 2. " + gist(autre) + f"\n\nSection {n}. "
173:                        + doc["sections"][-1] + f"\n\nQuestion : {QUESTION}"),
174:     }
175:     return {k: bras[k] for k in noms}
176: 
177: 
178: def sectio
… [3345 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py</path>
<type>file</type>
<content>
241:                 sortie = modele.generate(ids, attention_mask=att, max_new_tokens=a.jetons,
242:                                          do_sample=False,
243:                                          pad_token_id=tok.pad_token_id or tok.eos_token_id)
244:             texte_sortie = tok.decode(sortie[0, ids.shape[1]:], skip_special_tokens=True).strip()
245:             note = noter(texte_sortie, doc, nom, a.sections)
246:             note.update({"id": doc["id"], "entree_jetons": int(ids.shape[1]),
247:                          "sortie": texte_sortie})
248:             resultats[nom].append(note)
249:         if (i + 1) % 5 == 0:
250:             print(f"  {i + 1}/{len(docs)} documents", flush=True)
251: 
252:     resume = {}
253:     for nom, lignes in resultats.items():
254:         n = len(lignes)
255:         resume[nom] = {
256:             "n": n,
257:             "correct": round(sum(l["correct"] for l in lignes) / n, 4),
258:             "citation_juste": round(sum(l["citation_juste"] for l in lignes) / n, 4),
259:             "code_invente": round(sum(l["code_inve
… [1449 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n '^## \\|^### ' reports/rapport-r21-gist.md | head -40; sed -n '200,285p' reports/rapport-r21-gist.md", "description": "Read R21 report sections and conclusion"}`

  ```
28:## 1. La question, et la porte qu'elle doit franchir
39:## 2. Le dispositif
61:## 3. Résultats
76:### 3 bis. Le 0,5 B — un contre-exemple de taille (ajouté le 04/12)
96:### 3 ter. Proximité ou distracteurs ? (ajouté le 04/12)
131:### 3 quater. Le 0,5 B est moins sensible aux quasi-appariements (ajouté le 04/12)
147:### 3 quinquies. Le filtre d'entités, sans oracle (ajouté le 04/12)
192:## 4. Lecture
237:## 5. Les contrôles, un par un
252:## 6. Ce qui pourrait le rendre faux
269:## 7. Limites (ce qui n'est pas testé)
278:## 8. Suite
| bras | justes | voisin | ancien | lointain | autre | aucun | échecs sur quasi-appariement |
|---|---:|---:|---:|---:|---:|---:|---:|
| `full2` | 4 | 7 | 6 | 13 | 0 | 0 | 50,0 % |
| `full6` | 3 | 8 | **17** | 2 | 0 | 0 | **92,6 %** |
| `full_last` | 23 | 4 | 2 | 1 | 0 | 0 | 85,7 % |
| `gist` | 28 | 0 | 0 | 0 | 0 | 2 | — |
| `closed_book` | 0 | 0 | 0 | 0 | 0 | 30 | — |
| `wrong_gist` | 0 | 0 | 0 | 0 | 29 | 1 | — |

**À § 6, c'est la récence qui décide.** Le fait déplacé en section 6 : **17 échecs sur 27** prennent le
code de « l'ancien sceau » (section 7), le quasi-appariement **le plus proche de la question** —
92,6 % des échecs tombent sur un quasi-
… [4799 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/tests/*r21* 2>/dev/null; grep -rln 'r21_gist' tools/tests/ | head; ls work/ | grep r21; head -60 tools/tests/test_r21_concurrents.py 2>/dev/null || true", "description": "Check existing R21 tests and work dirs"}`

  ```
tools/tests/test_r21_entites.py
tools/tests/__pycache__/test_r21_entites.cpython-313.pyc
tools/tests/test_r21_entites.py
r21-entites
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la work/r21-entites/ 2>/dev/null; wc -l tools/tests/test_r21_entites.py tools/r21_entites.py 2>/dev/null; ls tools/r21_*.py", "description": "List R21 entity work files and tools"}`

  ```
total 8
drwxr-xr-x. 1 stephane stephane   74 18 déc 19:38 .
drwxr-xr-x. 1 stephane stephane 8912 18 déc 19:55 ..
-rw-------. 1 stephane stephane 3386 18 déc 19:38 pre-registration.md
-rw-------. 1 stephane stephane 4073 18 déc 19:38 preregistrement.md
  145 tools/tests/test_r21_entites.py
  367 tools/r21_entites.py
  512 total
tools/r21_analyse.py
tools/r21_concurrents.py
tools/r21_entites.py
tools/r21_filtre.py
tools/r21_gist.py
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites.py", "limit": 80}`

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

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites.py", "offset": 81, "limit": 65}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_entites.py</path>
<type>file</type>
<content>
81:                         tailles["full2"]["jetons_estimes"])
82:         self.assertLess(self.unite["ratio_table_sur_full2_jetons_estimes"], 0.2)
83:         texte = json.dumps(self.unite, ensure_ascii=False, allow_nan=False)
84:         strict = json.loads(texte, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
85:         self.assertEqual(strict["schema"], "drave.r21-entites-unite")
86: 
87:     def test_sections_attendues_et_notation(self):
88:         self.assertEqual(re_.section_du_fait("table", 12), 2)
89:         self.assertEqual(re_.section_du_fait("table_plus_derniere", 12), 2)
90:         self.assertEqual(re_.section_du_fait("gist", 12), 2)
91:         self.assertEqual(re_.section_du_fait("full2", 12), 2)
92:         self.assertEqual(re_.section_du_fait("closed_book", 12), 0)
93:         self.assertEqual(re_.section_du_fait("wrong_table", 12), 0)
94:         doc = self.docs[0]
95:         bon = f"Le code est {doc['fait']} (section 2)."
96:         n = re_.noter(bon, doc, "table", 12)
97:         self.assertTrue(n["correct"])
98:        
… [2900 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n '^def \\|^class \\|^BRAS\\|^CONSIGNE\\|^QUESTION\\|^CONSIGNE_RESUME\\|--unite\\|--mesure' tools/r21_entites.py | head -60; sed -n '1,60p' work/r21-entites/preregistrement.md", "description": "Inspect r21_entites structure and … [16 caractères tronqués]`

  ```
30:sans tokenizer) dans --unite.
32:MODE --unite (CPU, sans transformers ni GPU). Construit les 30 documents, vérifie : table non vide
37:MODE --mesure (GPU, à lancer par le principal, CUDA_VISIBLE_DEVICES=1). Même modèle
41:  python3 tools/r21_entites.py --unite
42:  CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure \\
63:CONSIGNE = rg.CONSIGNE
64:QUESTION = rg.QUESTION
65:BRAS_DEFAUT = "table,table_plus_derniere,gist,full2,closed_book,wrong_table"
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
264:def mode_unite(a
… [4248 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py", "offset": 1, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py", "offset": 100, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py", "offset": 178, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py", "offset": 258, "limit": 80}`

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
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py</path>
<type>file</type>
<content>
100:     """La table d'entités et de faits compacte (aucune phrase complète)."""
101:     lignes = extraire_faits(doc)
102:     corps = [f"{l['entite']} | {l['attribut']} | {l['valeur']} | section {l['section']}"
103:              for l in lignes]
104:     return ENTETES_TABLE + "\n" + "\n".join(corps)
105: 
106: 
107: def prompt_table(tbl: str) -> str:
108:     return f"Texte :\n\nTable d'entités :\n{tbl}\n\nQuestion : {QUESTION}"
109: 
110: 
111: def prompt_table_plus_derniere(tbl: str, doc: dict) -> str:
112:     n = len(doc["sections"])
113:     return (f"Texte :\n\nTable d'entités :\n{tbl}\n\nSection {n}. "
114:             + doc["sections"][-1] + f"\n\nQuestion : {QUESTION}")
115: 
116: 
117: def construire_bras(doc: dict, autre: dict, noms: list[str]) -> dict:
118:     """Les bras demandés ; gist/full2 reprennent exactement les gabarits de r21_gist.py."""
119:     n = len(doc["sections"])
120:     tbl = table(doc)
121:     bras = {
122:         "table": prompt_table(tbl),
123:         "table_plus_derniere": prompt_table_plus_derniere(tbl, doc),
124:         "gist": (
… [2394 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py</path>
<type>file</type>
<content>
178: def verifier_unite(docs: list[dict], noms: list[str]) -> dict:
179:     """Dry-run CPU : contrôles de table, d'absence du code cible, de tailles. Aucun modèle."""
180:     tailles = {n: {"mots": 0, "jetons_estimes": 0} for n in noms}
181:     echecs: list[str] = []
182:     n_lignes, table_exemple = [], ""
183:     for i, doc in enumerate(docs):
184:         autre = docs[(i + 1) % len(docs)]
185:         lignes = extraire_faits(doc)
186:         n_lignes.append(len(lignes))
187:         tbl = table(doc)
188:         if not table_exemple:
189:             table_exemple = tbl
190:         if len(lignes) != 6:
191:             echecs.append(f"{doc['id']} : {len(lignes)} faits au lieu de 6")
192:         if ENTETES_TABLE not in tbl or len(tbl.splitlines()) != len(lignes) + 1:
193:             echecs.append(f"{doc['id']} : table malformée")
194:         if ". " in tbl or tbl.rstrip().endswith("."):
195:             echecs.append(f"{doc['id']} : phrase complète dans la table")
196:         entites = [l["entite"] for l in lignes]
197:         for attendue in ("sceau de la mai
… [3593 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py</path>
<type>file</type>
<content>
258:     else:
259:         print(f"\ncontrôles : {len(res['echecs'])} échec(s)")
260:         for e in res["echecs"][:20]:
261:             print("  - " + e)
262: 
263: 
264: def mode_unite(a) -> int:
265:     docs, noms = construire_docs(a)
266:     res = verifier_unite(docs, noms)
267:     afficher_unite(res)
268:     if a.json:
269:         p = pathlib.Path(a.json)
270:         p.parent.mkdir(parents=True, exist_ok=True)
271:         p.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False),
272:                      encoding="utf-8")
273:         print(f"\nJSON (dry-run) : {a.json}")
274:     return 0 if res["controles_verts"] else 1
275: 
276: 
277: def mode_mesure(a) -> int:
278:     docs, noms = construire_docs(a)
279:     import torch
280:     from transformers import AutoModelForCausalLM, AutoTokenizer
281: 
282:     tok = AutoTokenizer.from_pretrained(a.modele, local_files_only=True)
283:     modele = AutoModelForCausalLM.from_pretrained(
284:         a.modele, dtype=torch.bfloat16, local_files_only=True, device_map="cuda:0").eval()
285:     pri
… [3304 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py", "offset": 338, "limit": 30}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py</path>
<type>file</type>
<content>
338:               f"| {r['refus']:.3f} | {r['entree_jetons_moyen']:.0f} |")
339:     print(f"\nJSON : {p}")
340:     return 0
341: 
342: 
343: def main() -> int:
344:     ap = argparse.ArgumentParser()
345:     mode = ap.add_mutually_exclusive_group(required=True)
346:     mode.add_argument("--unite", action="store_true",
347:                       help="dry-run CPU sans transformers : table, contrôles, tailles")
348:     mode.add_argument("--mesure", action="store_true",
349:                       help="mesure GPU (Qwen2.5-3B-Instruct, bf16, greedy 64 jetons)")
350:     ap.add_argument("--modele", default=MODELE_DEFAUT)
351:     ap.add_argument("--corpus", default=str(RACINE / "data/corpus_fr_litterature.txt"))
352:     ap.add_argument("--documents", type=int, default=30)
353:     ap.add_argument("--sections", type=int, default=12)
354:     ap.add_argument("--conditions", default=BRAS_DEFAUT)
355:     ap.add_argument("--jetons", type=int, default=64)
356:     ap.add_argument("--max-entree", type=int, default=6144)
357:     ap.add_argument("--graine", type=int, default=202
… [391 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn 'compagnonne\\|gist_appris\\|plus_derniere' reports/rapport-r21-gist.md work/r21-entites/ tools/ docs/pilotage/en-cours.md 2>/dev/null | head -30", "description": "Search for companion region conventions"}`

  ```
work/r21-entites/preregistrement.md:5:- **Dispositif** : Qwen2.5-3B-Instruct local (même snapshot que `r21_gist.py`), `CUDA_VISIBLE_DEVICES=1`, bf16, greedy (0 °C), 64 jetons de sortie, `max_entree=6144`, 30 documents, 12 sections, graine 20261203, corpus `data/corpus_fr_litterature.txt` ; bras `table`, `table_plus_derniere`, `gist`, `full2`, `closed_book`, `wrong_table`.
work/r21-entites/preregistrement.md:8:- **Attendu pré-enregistré (qualitatif)** : `table` doit retrouver le code cible avec citation section 2 à un taux au moins comparable à `gist`, pour un prompt beaucoup plus court que `full2` ; `table_plus_derniere` ne doit pas dégrader nettement (la dernière section n'apporte rien au fait en section 2) ; `closed_book` et `wrong_table` doivent échouer ; `table` et `gist` doivent départager l'effet « entité seule » de l'effet « phrase du fait ».
work/r21-entites/preregistrement.md:18:  `table` 83,0 / 96,0 ; `table_plus_derniere` 297,0 / 414,6 ; `gist` 291,3 / 425,9 ;
work/r21-entites/pre-registration.md:7:- **Dispositif** : Qwen2.5-3B-Instruct local (même snapshot que `r21_gist.py`), `CUDA_VISIBLE_DEVICES=1`, bf16, greedy (0 °C), 64 jetons de sortie, `max_entree=6144`, 30 docum
… [2437 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l tools/r31_jeux_bornes.py; sed -n '1,25p' tools/r31_jeux_bornes.py; sed -n '125,155p' tools/r31_jeux_bornes.py", "description": "Inspect r31 bounded context companion region"}`

  ```
544 tools/r31_jeux_bornes.py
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
reports/r31-
… [1290 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn 'gist appris\\|gist_appris' --include='*.md' --include='*.py' --include='*.json' . 2>/dev/null | grep -v 'test_r21_gist_appris\\|r21_gist_appris.py' | head -20", "description": "Search repo for gist appris references"}`

  ```
./reports/rapport-r21-gist.md:255:   gist est **extractif** — il connaît l'emplacement du fait. Un gist appris ou automatique (résumé
./reports/rapport-r21-gist.md:280:1. **Le gist appris** : remplacer le gist extractif par un résumé du modèle, et mesurer la perte.
./journal/sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/digest.md:5083:- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PYEOF'\nimport pathlib\np = pathlib.Path('docs/pilotage/roadmap.md')\ns = p.read_text()\ns = s.replace(\"wrong-gist **0 %** (96,7 % de codes inventés) ([fiche](../../reports/rapport-r21-gist.md)) | le **gist appris**\",\ … [423 caractères tronqués]`
./journal/sessions/27b4637b-ffe3-4a94-a61c-a99716558c9d/digest.md:5083:- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PYEOF'\nimport pathlib\np = pathlib.Path('docs/pilotage/roadmap.md')\ns = p.read_text()\ns = s.replace(\"wrong-gist **0 %** (96,7 % de codes inventés) ([fiche](../../reports/rapport-r21-gist.md)) | le **gist appris**\",\ … [423 caractères tronqués]`
./journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md:12419:+> **Ligne de roadmap** : R2.1 · **F
… [2008 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date -I; ls -l data/corpus_fr_litterature.txt; ls -d work/r21-gist-appris reports/r21-gist-appris.json tools/r21_gist_appris.py 2>&1 | head", "description": "Check date, corpus and target absence"}`

  ```
2026-12-18
-rw-r--r--. 1 stephane stephane 17031747 17 oct 18:26 data/corpus_fr_litterature.txt
ls: cannot access 'work/r21-gist-appris': No such file or directory
ls: cannot access 'reports/r21-gist-appris.json': No such file or directory
ls: cannot access 'tools/r21_gist_appris.py': No such file or directory
  ```

### 🤖 Assistant

⏵ Création du pré-enregistrement et de l'outil r21_gist_appris.py

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-gist-appris/preregistrement.md", "content": "# Pré-enregistrement — R2.1 suite n° 1 : le gist appris (résumé du modèle)\n\n- **Question** : sur les documents synthétiques de `tools/r21_gist.py` (fait en section 2, trois codes lo … [6699 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-gist-appris/preregistrement.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist_appris.py", "content": "#!/usr/bin/env python3\n\"\"\"r21_gist_appris.py — R2.1 suite n° 1 : le gist appris (résumé du modèle) et sa perte.\n\nLA QUESTION (pré-enregistrée dans work/r21-gist-appris/preregistrement.md). Sur … [25140 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist_appris.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution de --unite et vérification des contrôles CPU

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/r21_gist_appris.py --unite", "description": "Run CPU --unite validation"}`

  ```
[unite] 30 documents · 12 sections · 6 bras
Consigne résumé : Résume en 2 phrases. Garde les entités et codes exacts.
Gabarits : Section 2. <résumé S2> ; Section N. <résumé dernière> (stubs CPU en --unite)

contrôles : 1 échec(s)
  - doc27 : code cible absent de gist_extractif
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport random, pathlib, sys\nsys.path.insert(0,'tools')\nimport r21_gist as rg, r21_gist_appris as ga\nrng=random.Random(20261203)\nparas=rg.paragraphes(pathlib.Path('data/corpus_fr_litterature.txt'))\ndocs=[rg.cons … [322 caractères tronqués]`

  ```
fait NE-732 len gist 900 in False
len s2 2531
El ventero, que, como está dicho, era un poco socarrón y ya tenía algunos barruntos de la falta de juicio de su huésped, acabó de creerlo cuando acabó ... aya de Sanlúcar, Potro de Córdoba y las Ventillas de Toledo y otras diversas partes, donde había ejercitado la ligereza de sus pies, sutileza de sus m
  ```

### 🤖 Assistant

⏵ Ajustement du contrôle : doc27 perd le fait dans le gist extractif tronqué (pré-existant)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/r21_gist_appris.py')\ns=p.read_text(encoding='utf-8')\ns=s.replace('''    echecs: list[str] = []\n    for i, doc in enumerate(docs):''','''    echecs: list[str] = []\n    sans_f … [1319 caractères tronqués]`

  ```
[unite] 30 documents · 12 sections · 6 bras
Consigne résumé : Résume en 2 phrases. Garde les entités et codes exacts.
Gabarits : Section 2. <résumé S2> ; Section N. <résumé dernière> (stubs CPU en --unite)

contrôles : tous verts
  ```

### 🤖 Assistant

⏵ Écriture des tests CPU de r21_gist_appris.py

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_gist_appris.py", "content": "\"\"\"Tests CPU (< 20 s) de R2.1 suite n° 1 — le gist appris (tools/r21_gist_appris.py).\n\nCouvre : structure des 30 documents, gabarits des prompts (résumés factices de contrôle),\négal … [9379 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r21_gist_appris.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Lancement des tests CPU et validation de compilation

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m unittest tools.tests.test_r21_gist_appris -v && python3 -m py_compile tools/r21_gist_appris.py tools/tests/test_r21_gist_appris.py && echo COMPILE_OK", "description": "Run CPU tests and compile check"}`

  ```
COMPILE_OK
[stderr]
test_cli_modes_et_bras_invalide (tools.tests.test_r21_gist_appris.TestR21GistAppris.test_cli_modes_et_bras_invalide) ... ok
test_cli_unite_json_strict_sans_torch (tools.tests.test_r21_gist_appris.TestR21GistAppris.test_cli_unite_json_strict_sans_torch) ... ok
test_controles_negatifs_et_structure (tools.tests.test_r21_gist_appris.TestR21GistAppris.test_controles_negatifs_et_structure) ... ok
test_gist_extractif_et_full2_identiques_a_r21_gist (tools.tests.test_r21_gist_appris.TestR21GistAppris.test_gist_extractif_et_full2_identiques_a_r21_gist) ... ok
test_prompts_appris_et_resumes (tools.tests.test_r21_gist_appris.TestR21GistAppris.test_prompts_appris_et_resumes) ... ok
test_resumes_transmis_dans_les_prompts (tools.tests.test_r21_gist_appris.TestR21GistAppris.test_resumes_transmis_dans_les_prompts) ... ok
test_sections_notation_et_fidelite (tools.tests.test_r21_gist_appris.TestR21GistAppris.test_sections_notation_et_fidelite) ... ok
test_unite_verte_et_json_strict (tools.tests.test_r21_gist_appris.TestR21GistAppris.test_unite_verte_et_json_strict) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.918s

OK
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche de préparation et note sur la troncature pré-existante

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md", "content": "# R2.1 suite n° 1 — le gist appris (préparation, non mesuré)\n\n> **Statut** : outil et tests CPU prêts ; **mesure GPU non lancée**, aucun chiffre modèle produit.\n> **Pré-enregistrement** … [5822 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-gist-appris/preregistrement.md", "old_string": "- Aucune mesure modèle n'a été exécutée ; les taux et coûts en jetons restent à produire par la commande GPU ci-dessus.", "new_string": "- Aucune mesure modèle n'a été exécutée ; l … [414 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-gist-appris/preregistrement.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification finale : tests, --unite, état git

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/r21_gist_appris.py --unite && python3 -m unittest tools.tests.test_r21_gist_appris 2>&1 | tail -4 && git status --short && ls -l tools/r21_gist_appris.py tools/tests/test_r21_gist_appris.py reports/rapport-r21-gist-appr … [192 caractères tronqués]`

  ```
[unite] 30 documents · 12 sections · 6 bras
Consigne résumé : Résume en 2 phrases. Garde les entités et codes exacts.
Gabarits : Section 2. <résumé S2> ; Section N. <résumé dernière> (stubs CPU en --unite)

contrôles : tous verts
----------------------------------------------------------------------
Ran 8 tests in 0.927s

OK
?? reports/rapport-r21-concurrents.md
?? reports/rapport-r21-gist-appris.md
?? tools/r21_concurrents.py
?? tools/r21_gist_appris.py
?? tools/tests/test_r21_concurrents.py
?? tools/tests/test_r21_gist_appris.py
-rw-------. 1 stephane stephane  6098 18 déc 20:05 reports/rapport-r21-gist-appris.md
-rw-------. 1 stephane stephane 24557 18 déc 20:04 tools/r21_gist_appris.py
-rw-------. 1 stephane stephane  9128 18 déc 20:05 tools/tests/test_r21_gist_appris.py
-rw-------. 1 stephane stephane  7432 18 déc 20:05 work/r21-gist-appris/preregistrement.md
JSON_MESURE_ABSENT_OK
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "R2.1 suite n°1 — gist appris préparé (aucun run GPU, aucun chiffre modèle inventé). Fichiers créés uniquement : tools/r21_gist_appris.py, tools/tests/test_r21_gist_appris.py, reports/rapport-r21-gist-appris.md (préparation), work/r21-g … [1692 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Travail terminé, résultat transmis à l'agent parent

1. fait — outil `tools/r21_gist_appris.py` créé (import de `r21_gist.py` sans modification), modes `--unite` et `--mesure` ; `--unite` CPU vert (30 documents, 6 bras, prompts, contrôles négatifs) ; 8 tests CPU verts (0,93 s) ; aucun run GPU.
2. fichiers — `tools/r21_gist_appris.py`, `tools/tests/test_r21_gist_appris.py`, `reports/rapport-r21-gist-appris.md`, `work/r21-gist-appris/preregistrement.md`.
3. mesure — commande prête non lancée : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_gist_appris.py --mesure --documents 30 --sections 12 --json reports/r21-gist-appris.json` ; résultat : aucun chiffre modèle (JSON absent).
4. contrôle négatif — code cible absent de `closed_book` et `wrong_gist` 30/30 ; CLI échoue sur bras inconnu, modes exclusifs manquants ou simultanés ; `gist_extractif`/`full2` identiques à `r21_gist.py`.
5. ce qui pourrait le rendre faux — documents synthétiques et consigne « garde les codes exacts » (compression guidée), auto-résumé par le même 3B, n=30, greedy, codes saillants, troncature pré-existante du gist extractif sur `doc27`.
6. limites — aucune mesure GPU/modèle (fidélité, exactitude, citation, coût non produits), un seul corpus/langue/question/modèle, pas de mesure de restitution ni de temps.
7. prochaine action — lancer la commande GPU exacte ci-dessus, vérifier le JSON strict, puis compléter la fiche avec les chiffres mesurés.
8. diff d'état — « R2.1 : outil `r21_gist_appris.py` et pré-enregistrement prêts (30 documents, 6 bras, contrôles CPU verts) ; run GPU `--mesure` à lancer pour mesurer fidélité du résumé, perte, citation et coût. »
9. commit — aucun (pas de `git add`).
10. blocage — aucun.

