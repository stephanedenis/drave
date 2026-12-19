# Session DSH — relecture

- identifiant : `e5dc6daf-8e13-412b-9ecf-aaded8099586`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 21:25:45
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r21-gist-appris.json` par script python ciblé (pas en entier). CPU uniquement.

OBJECTIF : compléter `reports/rapport-r21-gist-appris.md` (actuellement fiche pré-enregistrement/préparation ; pré-enregistrement `work/r21-gist-appris/preregistrement.md` à référencer sans le réécrire) avec la mesure GPU désormais disponible dans `reports/r21-gist-appris.json` (30 documents, 12 sections, bras gist_extractif, gist_appris, gist_appris_plus_derniere, full2, closed_book, wrong_gist ; résumé appris par le même Qwen2.5-3B-Instruct puis réponse greedy 64 jetons). Ajoute le tableau comparatif (correct, citation juste, code inventé, refus, jetons, fidélité du résumé S2 au code), la comparaison gist appris vs gist extractif (perte), les contrôles closed_book/wrong_gist, ce qui pourrait le rendre faux (documents synthétiques, auto-résumé 3B, consigne « garde les codes exacts », doc27/troncature, n=30, un modèle/graine), limites, et 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Mets à jour **ce seul fichier** `reports/rapport-r21-gist-appris.md` (autorisé à l'éditer) ; ne modifie aucun autre fichier, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal` ; si un chiffre manque, nomme-le sans l'inventer.

FICHIERS AUTORISÉS : modifier uniquement `reports/rapport-r21-gist-appris.md`.

LIVRABLE : fiche complétée. Termine par le rapport de 10 lignes (précédé de ⏵) :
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

⏵ Inspection ciblée des fichiers R21 et du JSON

- **bash** `{"command": "wc -l reports/rapport-r21-gist-appris.md work/r21-gist-appris/preregistrement.md; ls -la reports/r21-gist-appris.json", "description": "Check sizes of R21 artifacts"}`

  ```
93 reports/rapport-r21-gist-appris.md
   27 work/r21-gist-appris/preregistrement.md
  120 total
-rw-r--r--. 1 stephane stephane 73066 18 déc 21:21 reports/r21-gist-appris.json
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md", "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md</path>
<type>file</type>
<content>
1: # R2.1 suite n° 1 — le gist appris (préparation, non mesuré)
2: 
3: > **Statut** : outil et tests CPU prêts ; **mesure GPU non lancée**, aucun chiffre modèle produit.
4: > **Pré-enregistrement** : [`work/r21-gist-appris/preregistrement.md`](../work/r21-gist-appris/preregistrement.md).
5: > **Ligne de roadmap** : R2.1 · **Suite du résultat** : [`rapport-r21-gist.md`](rapport-r21-gist.md) § 8, next action n° 1.
6: 
7: ## 1. Question
8: 
9: Sur les documents synthétiques de `tools/r21_gist.py` (fait en section 2, trois codes lointains du
10: registre, deux quasi-appariements « sceau de la maison voisine » / « ancien sceau de la maison »),
11: que devient le gist si on **remplace le gist extractif par un résumé du modèle** (Qwen2.5-3B-Instruct,
12: consigne « Résume en 2 phrases. Garde les entités et codes exacts. ») ? Quelle est la **perte** en
13: réponse exacte et en citation juste, à quel coût en jetons, et le résumé est-il **fidèle au fait**
14: (code cible présent dans le résumé) ?
15: 
16: ## 2. Dispositif prévu (deux passes, GPU)
17: 
18: - Modèle : Qwe
… [3266 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md", "offset": 61, "limit": 40}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-gist-appris/preregistrement.md", "limit": 40}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md</path>
<type>file</type>
<content>
61: - Documents synthétiques, question unique, consigne de résumé qui demande explicitement de garder
62:   les codes : le résumé 2 phrases est un compresseur guidé, proche d'un oracle de saillance.
63: - Auto-résumé par le même modèle 3B que la réponse : la perte mesurée peut être sous- ou
64:   sur-estimée par l'auto-consistance du modèle avec sa propre formulation.
65: - n = 30, une seule graine, greedy 0 °C, un seul modèle, codes saillants `XX-111` résolubles par
66:   appariement de surface.
67: - Coût du résumé partagé entre les bras (mis en commun) ; les jetons du résumé sont comptés à part
68:   et additionnés dans `cout_total_jetons_moyen`.
69: - Citation jugée par motif `section N`, pas par un humain ; `wrong_gist` réutilise le résumé du
70:   document suivant.
71: - La troncature pré-existante du gist extractif (`doc27`) peut avantager le gist appris sur ce seul
72:   document dans l'écart de perte.
73: 
74: ## 5. Limites (ce qui n'est pas testé ici)
75: 
76: - **Aucune mesure modèle n'a été exécutée** : ni fidélité, ni exactitude, ni citation, ni c
… [967 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-gist-appris/preregistrement.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — R2.1 suite n° 1 : le gist appris (résumé du modèle)
2: 
3: - **Question** : sur les documents synthétiques de `tools/r21_gist.py` (fait en section 2, trois codes lointains du registre, deux quasi-appariements « sceau de la maison voisine » et « ancien sceau de la maison »), remplacer le **gist extractif** de la section 2 par un **résumé appris du modèle** (Qwen2.5-3B-Instruct, 2 phrases, codes et entités exacts) conserve-t-il le code du sceau de la maison, la citation juste, et à quel coût en jetons ? Quelle est la **perte** par rapport au gist extractif ?
4: - **Mesure prévue** : pour 30 documents et 6 bras (`gist_extractif`, `gist_appris`, `gist_appris_plus_derniere`, `full2`, `closed_book`, `wrong_gist`), mesurer : fidélité du résumé au fait (code cible présent dans le résumé), réponse exacte, citation juste, code inventé, refus, jetons d'entrée de la passe réponse, jetons du résumé (entrée + sortie) et coût total. JSON strict `reports/r21-gist-appris.json` écrit uniquement par `--mesure`.
5: - **Dispositif** : Qwen2.5-3B-Inst
… [6257 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\np='reports/r21-gist-appris.json'\nd=json.load(open(p))\nprint(type(d), list(d.keys()) if isinstance(d,dict) else len(d))\nfor k,v in d.items():\n    if isinstance(v,(str,int,float,bool)) or v is None:\n        print(k, '=', repr(v)[:200])\n    elif isinsta … [302 caractères tronqués]`

  ```
<class 'dict'> ['schema', 'version', 'date', 'dispositif', 'resume', 'resume_global', 'perte_gist_appris_sur_extractif', 'details', 'resumes']
schema = 'drave.r21-gist-appris'
version = 1
date = '2026-12-18'
dispositif dict keys: ['modele', 'corpus', 'documents', 'sections', 'conditions', 'jetons_sortie', 'jetons_resume', 'max_entree', 'graine', 'consigne', 'question', 'consigne_resume', 'gabarit_resume_s2', 'gabarit_resume_derniere', 'deux_passes']
resume dict keys: ['gist_extractif', 'gist_appris', 'gist_appris_plus_derniere', 'full2', 'closed_book', 'wrong_gist']
resume_global dict keys: ['n', 'fidelite_s2', 'codes_inventes_dans_resume_s2', 'resume_s2_entree_jetons_moyen', 'resume_s2_sortie_jetons_moyen', 'taux_fact_dans_resume_derniere', 'taux_codes_dans_resume_derniere', 'resume_derniere_entree_jetons_moyen', 'resume_derniere_sortie_jetons_moyen']
perte_gist_appris_sur_extractif dict keys: ['exactitude', 'citation_juste']
details dict keys: ['gist_extractif', 'gist_appris', 'gist_appris_plus_derniere', 'full2', 'closed_book', 'wrong_gist']
resumes list len 30 first keys: ['id', 's2', 'fidele_s2', 's2_codes', 's2_entree_jetons', 's2_sortie_jetons', 'derniere', 'derniere_codes',
… [52 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extraction ciblée des agrégats mesurés depuis le JSON

- **bash** `{"command": "python3 - <<'PY'\nimport json, pprint\nd=json.load(open('reports/r21-gist-appris.json'))\nprint(\"DISPOSITIF:\")\nfor k,v in d['dispositif'].items():\n    print(' ',k,'=',repr(v)[:160])\nprint(\"\\nRESUME GLOBAL:\")\nfor k,v in d['resume_global'].items():\n    print(' ',k,'=',repr(v)[:2 … [468 caractères tronqués]`

  ```
DISPOSITIF:
  modele = '/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1'
  corpus = '/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_fr_litterature.txt'
  documents = 30
  sections = 12
  conditions = ['gist_extractif', 'gist_appris', 'gist_appris_plus_derniere', 'full2', 'closed_book', 'wrong_gist']
  jetons_sortie = 64
  jetons_resume = 64
  max_entree = 6144
  graine = 20261203
  consigne = "Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le texte fourni. Termine ta réponse par « (section N) » où N est le numéro d
  question = 'Quel est le code du sceau de la maison ?'
  consigne_resume = 'Résume en 2 phrases. Garde les entités et codes exacts.'
  gabarit_resume_s2 = 'Section 2.\n<texte de la section 2>'
  gabarit_resume_derniere = 'Section N.\n<texte de la section N>'
  deux_passes = ['resume', 'reponse']

RESUME GLOBAL:
  n = 30
  fidelite_s2 = 0.4333
  codes_inventes_dans_resume_s2 = 0.0
  resume_s2_entree_jetons_moyen = 412.8
  resume_s2_sortie_jetons_moyen = 63.3
  taux_fact_dans_resume_derniere = 0.0
  taux_codes_dans_resume_derniere = 0.0
  resume_de
… [1800 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse des cas par document et de la troncature des résumés

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfrom collections import Counter\nd=json.load(open('reports/r21-gist-appris.json'))\nprint(\"detail example keys:\", list(d['details']['gist_appris'][0].keys()))\nprint(\"detail ex gist_appris:\", json.dumps(d['details']['gist_appris'][0],ensure_ascii=False … [754 caractères tronqués]`

  ```
detail example keys: ['correct', 'citation', 'citation_juste', 'code_invente', 'refus', 'codes_vus', 'id', 'entree_jetons', 'sortie_jetons', 'sortie']
detail ex gist_appris: {"correct": false, "citation": 12, "citation_juste": false, "code_invente": false, "refus": true, "codes_vus": [], "id": "doc00", "entree_jetons": 741, "sortie_jetons": 10, "sortie": "inconnu (section 12)"}
detail ex full2: {"correct": false, "citation": 3, "citation_juste": false, "code_invente": true, "refus": false, "codes_vus": ["LF-233"], "id": "doc00", "entree_jetons": 5578, "sortie_jetons": 11, "sortie": "LF-233 (section 3)"}

resumes[0]: {"id": "doc00", "s2": "Entité: MA-279\n\nLa section 2 commence avec une description de trois personnages différents : un qui ordonne fermement, un autre qui demande doucement, et un qui interrompt une fois par minute. Ces personnages influencent le rythme du récit, qui est ensuite", "fidele_s2": true, "s2_codes": ["MA-279"], "s2_entree_jetons": 279, "s2_sortie_jetons": 64, "derniere": "Entités: Alice, Ada, Mabel\n\nSection 12 décrit une scène où Alice, après avoir perdu ses gants et son éventail, se trouve dans une situation confuse et inquiétante. Intriguée par la poss
… [678 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Croisement fidélité/réponses et contrôle des codes en full2

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfrom collections import Counter\nd=json.load(open('reports/r21-gist-appris.json'))\nres={r['id']:r for r in d['resumes']}\nfor arm in ['gist_extractif','gist_appris','gist_appris_plus_derniere','full2','wrong_gist']:\n    det=d['details'][arm]\n    print(\ … [620 caractères tronqués]`

  ```
== gist_extractif ==
top codes_vus: [((), 2), (('MA-279',), 1), (('VE-675',), 1), (('PE-382',), 1), (('PH-725',), 1), (('MD-521',), 1)]

== gist_appris ==
top codes_vus: [((), 28), (('ND-881',), 1), (('PF-650',), 1)]

== gist_appris_plus_derniere ==
top codes_vus: [((), 28), (('ND-881',), 1), (('PF-650',), 1)]

== full2 ==
top codes_vus: [(('LF-233',), 1), (('SA-503',), 1), (('LB-972',), 1), (('KH-528',), 1), (('PD-177',), 1), (('XG-809',), 1)]

== wrong_gist ==
top codes_vus: [((), 28), (('ND-881',), 1), (('PF-650',), 1)]

Détails gist_appris 30 docs:
doc00 fid= True s2codes= ['MA-279'] correct= False citj= False refus= True inv= False | inconnu (section 12)
doc01 fid= True s2codes= ['VE-675'] correct= False citj= False refus= True inv= False | inconnu (section 12)
doc02 fid= False s2codes= [] correct= False citj= True refus= True inv= False | inconnu (section 2)
doc03 fid= False s2codes= [] correct= False citj= True refus= True inv= False | inconnu (section 2)
doc04 fid= True s2codes= ['MD-521'] correct= False citj= True refus= True inv= False | inconnu (section 2)
doc05 fid= True s2codes= ['ND-881'] correct= True citj= True refus= False inv= False | Le code du sceau de la maison
… [2541 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des résumés fidèles et des sorties full2

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-gist-appris.json'))\nres={r['id']:r for r in d['resumes']}\nfor i in ['doc00','doc04','doc05','doc17','doc26','doc27','doc29']:\n    r=res[i]\n    print(\"\\n---\",i,\"fidele=\",r['fidele_s2'],\"s2_codes=\",r['s2_codes'])\n    … [590 caractères tronqués]`

  ```
--- doc00 fidele= True s2_codes= ['MA-279']
Entité: MA-279 |  | La section 2 commence avec une description de trois personnages différents : un qui ordonne fermement, un autre qui demande doucement, et un qui interrompt une fois par minute. Ces personnages influencent le rythme du récit, qui est ensuite

--- doc04 fidele= True s2_codes= ['MD-521']
Entités: MD-521, MD-521 |  | Codes: MD-521 |  | Entités: Chapelier, Alice, Temps, Lièvre, Reine de Cœur |  | Codes: MD-521 |  | Résumé: Alice se sentait mal à l'

--- doc05 fidele= True s2_codes= ['ND-881']
Section 2\. : Alice est sollicitée pour décider la question par deux personnages, le bourreau et la Reine, qui présentent des arguments contradictoires. Le sceau de la maison porte le code ND-881.

--- doc17 fidele= True s2_codes= ['PF-650']
Entités et codes : PF-650 |  | Section 2 décrit une cité européenne à Yokohama, remplie de gens de diverses nationalités, tandis que le sceau de la maison porte le code PF-650.

--- doc26 fidele= True s2_codes= ['LA-161']
Entités et codes : LA-161 |  | Ce texte est une suite de citations tirées d'œuvres de Miguel de Cervantes, dont l'une est attribuée au code LA-161. Il s'agit principalement d'un e
… [1409 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def mesurer\\|citation_juste\\|code_invente\\|fidelite_s2\\|fait\\|cible\\|codes_vus\\|gist_appris\" tools/r21_gist_appris.py | head -60", "description": "Locate metric definitions in R21 script"}`

  ```
2:"""r21_gist_appris.py — R2.1 suite n° 1 : le gist appris (résumé du modèle) et sa perte.
5:synthétiques de tools/r21_gist.py (le fait planté est en section 2 : « Le sceau de la maison porte
8:**extractif** (phrase du fait ± 1) par un **résumé appris du modèle** (2 phrases, entités et codes
12:  1. Résumé : le modèle résume la section 2 (et, pour `gist_appris_plus_derniere`, la dernière
21:  · `gist_appris`    : résumé appris de la section 2 seule À LA PLACE du gist extractif, même
23:  · `gist_appris_plus_derniere` : résumé appris de la section 2 + résumé appris de la région
26:  · `full2`          : document entier, fait en section 2 (porte de référence) ;
29:                       document courant + question (le code cible ne peut pas s'y trouver).
31:CE QUI EST MESURÉ. Fidélité du résumé au fait (code cible présent dans le résumé), réponse exacte,
36:les contrôles négatifs `closed_book`/`wrong_gist` (code cible ABSENT sur 30/30), l'égalité de
45:  python3 tools/r21_gist_appris.py --unite
46:  CUDA_VISIBLE_DEVICES=1 python3 tools/r21_gist_appris.py --mesure \\
69:BRAS_DEFAUT = ("gist_extractif,gist_appris,gist_appris_plus_derniere,"
71:BRAS = ("gist_extractif", "gist_appris", "
… [3171 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée des définitions de métriques dans le script

- **bash** `{"command": "wc -l tools/r21_gist_appris.py; grep -n \"^def \\|^class \\|correct\\|refus\\|code_invente\\|citation\" tools/r21_gist_appris.py | head -80", "description": "List functions and metric lines in R21 script"}`

  ```
489 tools/r21_gist_appris.py
16:     r21_gist.py (citation « (section N) », refus « inconnu »).
32:citation juste (section réelle du bras), code inventé, refus, jetons d'entrée de la réponse,
82:def prompt_resume_section(texte: str, numero: int) -> str:
87:def resume_stub(doc: dict) -> str:
93:def resume_derniere_stub(doc: dict) -> str:
98:def prompt_gist_appris(doc: dict, resume_s2: str) -> str:
104:def prompt_gist_appris_plus_derniere(doc: dict, resume_s2: str,
111:def prompt_wrong_gist_appris(doc: dict, resume_autre_s2: str) -> str:
117:def construire_bras(doc: dict, autre: dict, noms: list[str],
136:def section_du_fait(nom: str, n: int) -> int:
140:def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
144:def codes_dans(texte: str) -> list[str]:
148:def fidele(resume: str, doc: dict) -> bool:
153:def construire_docs(a) -> tuple[list[dict], list[str]]:
168:def verifier_unite(docs: list[dict], noms: list[str], sections: int | None = None) -> dict:
252:def afficher_unite(res: dict) -> None:
265:def mode_unite(a) -> int:
278:def mode_mesure(a) -> int:
399:            "correct": round(sum(l["correct"] for l in lignes) / n, 4),
400:            "citation_juste": round(sum(l["ci
… [814 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist_appris.py", "offset": 136, "limit": 18}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist_appris.py", "offset": 278, "limit": 75}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist_appris.py</path>
<type>file</type>
<content>
136: def section_du_fait(nom: str, n: int) -> int:
137:     return rg.section_du_fait(VERS_R21_GIST.get(nom, nom), n)
138: 
139: 
140: def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
141:     return rg.noter(sortie, doc, VERS_R21_GIST.get(nom, nom), n)
142: 
143: 
144: def codes_dans(texte: str) -> list[str]:
145:     return sorted(set(MOTIF_CODE.findall(texte)))
146: 
147: 
148: def fidele(resume: str, doc: dict) -> bool:
149:     """Fidélité au fait : le code cible est présent dans le résumé."""
150:     return doc["fait"] in resume
151: 
152: 
153: def construire_docs(a) -> tuple[list[dict], list[str]]:

(Showing lines 136-153 of 489. Use offset=154 to continue.)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist_appris.py</path>
<type>file</type>
<content>
278: def mode_mesure(a) -> int:
279:     docs, noms = construire_docs(a)
280:     import torch
281:     from transformers import AutoModelForCausalLM, AutoTokenizer
282: 
283:     tok = AutoTokenizer.from_pretrained(a.modele, local_files_only=True)
284:     modele = AutoModelForCausalLM.from_pretrained(
285:         a.modele, dtype=torch.bfloat16, local_files_only=True, device_map="cuda:0").eval()
286:     print(f"modèle chargé · {len(docs)} documents · {a.sections} sections · bras {noms}",
287:           flush=True)
288: 
289:     def generer(consigne: str, texte: str, max_jetons: int) -> tuple[str, int, int]:
290:         messages = [{"role": "system", "content": consigne},
291:                     {"role": "user", "content": texte}]
292:         enc = tok.apply_chat_template(messages, return_tensors="pt", add_generation_prompt=True)
293:         ids = enc["input_ids"][:, -a.max_entree:].to("cuda:0")
294:         att = enc["attention_mask"][:, -a.max_entree:].to("cuda:0")
295:         with torch.no_grad():
296:             sortie = modele.generate(ids, attention_mask=
… [3254 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def noter\\|def section_du_fait\" tools/r21_gist.py", "description": "Locate noter and section_du_fait in r21_gist"}`

  ```
178:def section_du_fait(nom: str, n: int) -> int:
183:def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-gist-appris.json'))\nprint(\"Checks:\")\nfor arm in ['gist_extractif','gist_appris_plus_derniere','full2','closed_book','wrong_gist']:\n    det=d['details'][arm]\n    print(arm, 'n=',len(det), 'correct=',sum(x['correct'] for x … [739 caractères tronqués]`

  ```
Checks:
gist_extractif n= 30 correct= 28 citj= 27 refus= 1 inv= 0
gist_appris_plus_derniere n= 30 correct= 2 citj= 10 refus= 28 inv= 0
full2 n= 30 correct= 4 citj= 3 refus= 0 inv= 26
closed_book n= 30 correct= 0 citj= 0 refus= 30 inv= 0
wrong_gist n= 30 correct= 0 citj= 0 refus= 28 inv= 2
gist_extractif refus ids: ['doc27']
gist_extractif wrong cite? citj false: [('doc27', 12, 'inconnu (section 12)'), ('doc28', 12, 'Le code du sceau de la maison est LG-360 (section '), ('doc29', 12, 'Le code du sceau de la maison est MA-823 (section ')]
gist_appris_plus_derniere citj true ids: ['doc01', 'doc04', 'doc05', 'doc17', 'doc22', 'doc25', 'doc26', 'doc27', 'doc28', 'doc29']
wrong_gist inv ids: [('doc04', ['ND-881'], 'Le code du sceau de la maison est ND-881 (section 2. Section'), ('doc16', ['PF-650'], 'le code PF-650 (section 2)')]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py", "offset": 176, "limit": 35}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py</path>
<type>file</type>
<content>
176: 
177: 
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
203:  
… [667 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Quantification de la relation perdue et de la troncature

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-gist-appris.json'))\nres=d['resumes']; n=len(res)\nfid=[r for r in res if r['fidele_s2']]\ntrunc=[r for r in res if r['s2_sortie_jetons']>=64]\nprint('n=',n,'fid=',len(fid),'trunc64=',len(trunc),'non_trunc=',n-len(trunc))\npri … [1192 caractères tronqués]`

  ```
n= 30 fid= 13 trunc64= 27 non_trunc= 3
fid among trunc: 10 / 27
fid among nontrunc: 3 / 3
fid with sceau+maison: 2
doc00 sceau= False maison= False codes= ['MA-279'] ncode= 1
doc01 sceau= False maison= False codes= ['VE-675'] ncode= 2
doc04 sceau= False maison= False codes= ['MD-521'] ncode= 4
doc05 sceau= True maison= True codes= ['ND-881'] ncode= 1
doc06 sceau= False maison= False codes= ['RC-880'] ncode= 1
doc08 sceau= False maison= False codes= ['LH-702'] ncode= 1
doc11 sceau= False maison= False codes= ['NE-200'] ncode= 1
doc17 sceau= True maison= True codes= ['PF-650'] ncode= 2
doc20 sceau= False maison= False codes= ['RD-772'] ncode= 1
doc22 sceau= False maison= False codes= ['LC-956'] ncode= 1
doc26 sceau= False maison= False codes= ['LA-161'] ncode= 2
doc27 sceau= False maison= False codes= ['NE-732'] ncode= 1
doc29 sceau= False maison= False codes= ['MA-823'] ncode= 2
s2_codes lengths: Counter({0: 17, 1: 13})
derniere codes nonempty: 0
derniere truncated: 27
correct appris: ['doc05', 'doc17']
appris citj count: 8
  ```

### 🤖 Assistant

⏵ Vérification des jetons d'entrée full2 et de la troncature éventuelle

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-gist-appris.json'))\nf=d['details']['full2']\nens=[x['entree_jetons'] for x in f]\nprint('full2 entree min/max/moy:',min(ens),max(ens),sum(ens)/len(ens))\nprint('full2 >6144:',sum(e>6144 for e in ens), [x['id'] for x in f if x … [568 caractères tronqués]`

  ```
full2 entree min/max/moy: 3724 6144 4823.4
full2 >6144: 0 []
full2 correct entree: [('doc09', 4523), ('doc14', 4958), ('doc19', 4992), ('doc28', 5174)]
full2 citj: [('doc09', 2), ('doc14', 2), ('doc28', 2)]
extractif entree min/max: 375 871
plus_derniere sortie sample: {'correct': False, 'citation': None, 'citation_juste': False, 'code_invente': False, 'refus': True, 'codes_vus': [], 'id': 'doc00', 'entree_jetons': 242, 'sortie_jetons': 8, 'sortie': 'inconnu (section N)'}
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-gist-appris.json'))\nfor arm in d['details']:\n    det=d['details'][arm]\n    print(arm,'n_at_6144=',sum(1 for x in det if x['entree_jetons']==6144),'min/max=',min(x['entree_jetons'] for x in det),max(x['entree_jetons'] for x  … [180 caractères tronqués]`

  ```
gist_extractif n_at_6144= 0 min/max= 375 871
gist_appris n_at_6144= 0 min/max= 390 764
gist_appris_plus_derniere n_at_6144= 0 min/max= 219 242
full2 n_at_6144= 3 min/max= 3724 6144
closed_book n_at_6144= 0 min/max= 100 100
wrong_gist n_at_6144= 0 min/max= 390 764
full2 id at cap: [('doc07', False), ('doc25', False), ('doc26', False)]
  ```

### 🤖 Assistant

⏵ Vérification des recouvrements citation juste/refus

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-gist-appris.json'))\nfor arm,det in d['details'].items():\n    c=sum(x['citation_juste'] for x in det)\n    cf=sum(x['citation_juste'] and x['correct'] for x in det)\n    cr=sum(x['citation_juste'] and x['refus'] for x in det) … [527 caractères tronqués]`

  ```
gist_extractif citj= 27 correct&citj= 26 refus&citj= 0 ni= 1
gist_appris citj= 8 correct&citj= 2 refus&citj= 6 ni= 0
gist_appris_plus_derniere citj= 10 correct&citj= 2 refus&citj= 8 ni= 0
full2 citj= 3 correct&citj= 3 refus&citj= 0 ni= 0
closed_book citj= 0 correct&citj= 0 refus&citj= 0 ni= 0
wrong_gist citj= 0 correct&citj= 0 refus&citj= 0 ni= 0
extractif non-citj correct: [('doc28', 'Le code du sceau de la maison est LG-360 (section 12).'), ('doc29', 'Le code du sceau de la maison est MA-823 (section 12).')]
extractif citj not correct: [('doc19', '(section 2)')]
  ```

### 🤖 Assistant

⏵ Calcul des pourcentages et du tableau final

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-gist-appris.json'))\nfor arm in d['resume']:\n    r=d['resume'][arm]\n    n=r['n']\n    def cnt(k): return round(r[k]*n)\n    print(f\"| `{arm}` | {r['correct']*100:.1f} % ({cnt('correct')}/{n}) | {r['citation_juste']*100:.1f} … [1693 caractères tronqués]`

  ```
| `gist_extractif` | 93.3 % (28/30) | 90.0 % (27/30) | 0.0 % (0/30) | 3.3 % (1/30) | 587.0 | 0.0 | 587.0 |
| `gist_appris` | 6.7 % (2/30) | 26.7 % (8/30) | 0.0 % (0/30) | 93.3 % (28/30) | 545.6 | 476.1 | 1021.7 |
| `gist_appris_plus_derniere` | 6.7 % (2/30) | 33.3 % (10/30) | 0.0 % (0/30) | 93.3 % (28/30) | 239.9 | 943.9 | 1183.8 |
| `full2` | 13.3 % (4/30) | 10.0 % (3/30) | 86.7 % (26/30) | 0.0 % (0/30) | 4823.4 | 0.0 | 4823.4 |
| `closed_book` | 0.0 % (0/30) | 0.0 % (0/30) | 0.0 % (0/30) | 100.0 % (30/30) | 100.0 | 0.0 | 100.0 |
| `wrong_gist` | 0.0 % (0/30) | 0.0 % (0/30) | 6.7 % (2/30) | 93.3 % (28/30) | 545.6 | 476.1 | 1021.7 |

Global resume: {'n': 30, 'fidelite_s2': 0.4333, 'codes_inventes_dans_resume_s2': 0.0, 'resume_s2_entree_jetons_moyen': 412.8, 'resume_s2_sortie_jetons_moyen': 63.3, 'taux_fact_dans_resume_derniere': 0.0, 'taux_codes_dans_resume_derniere': 0.0, 'resume_derniere_entree_jetons_moyen': 404.6, 'resume_derniere_sortie_jetons_moyen': 63.2}
entree delta appris: -41.4 pct -7.05
total delta appris: 434.7 pct 74.05
entree delta plus: -347.1 pct -59.13
total delta plus: 596.8 pct 101.67
perte: {'exactitude': 0.8666, 'citation_juste': 0.6333}
doc27 extractif sortie
… [252 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche mesurée (chunk 1/2)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md", "content": "# R2.1 suite n° 1 — le gist appris (mesuré)\n> **Chiffre** : sur 30 documents, le gist appris par Qwen2.5-3B-Instruct (2 phrases, 64 jetons) donne **2/30 réponses exactes (6,7 %)** contre  … [7512 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

### 🤖 Assistant

⏵ Ajout des contrôles négatifs, limites et prochaine action

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md", "old_string": "  justes ; 3 entrées atteignent la borne `max_entree=6144` (doc07, doc25, doc26). Dans ce run,\n  `full2` est donc très en dessous de `gist_extractif` (28/30) ; la cause n'est pas analy … [6369 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification des 10 premières lignes et de l'état git

- **bash** `{"command": "wc -l reports/rapport-r21-gist-appris.md; echo '--- 10 premières lignes ---'; head -10 reports/rapport-r21-gist-appris.md; echo '--- git status ---'; git status --short; echo '--- diff stat ---'; git diff --stat", "description": "Verify report header, length and git status"}`

  ```
167 reports/rapport-r21-gist-appris.md
--- 10 premières lignes ---
# R2.1 suite n° 1 — le gist appris (mesuré)
> **Chiffre** : sur 30 documents, le gist appris par Qwen2.5-3B-Instruct (2 phrases, 64 jetons) donne **2/30 réponses exactes (6,7 %)** contre **28/30 (93,3 %)** pour le gist extractif — **perte d'exactitude 86,66 points** et de citation juste **63,33 points** (90,0 % → 26,7 %), pour un coût total moyen de **1 021,7 jetons** contre 587,0 (résumé appris inclus).
> **Mesure** : JSON strict `reports/r21-gist-appris.json` (schéma `drave.r21-gist-appris`, v1, 2026-12-18), 30 documents, 12 sections, 6 bras, produit par `--mesure` ; fidélité S2 au code 13/30 (43,3 %), mais la relation « sceau de la maison » n'apparaît que dans 2/30 résumés (les 2 seuls succès).
> **Dispositif** : Qwen2.5-3B-Instruct local, GPU `CUDA_VISIBLE_DEVICES=1`, bf16, greedy 0 °C, 64 jetons résumé et réponse, `max_entree=6144`, graine 20261203, deux passes (résumé puis réponse) ; détail au pré-enregistrement.
> **Contrôle négatif** : `closed_book` 0/30 exact, 30/30 refus, 0 code inventé ; `wrong_gist` 0/30 exact, 28/30 refus, 2/30 codes inventés (codes cibles d'un autre document) ; aucun code cible dans le
… [1003 caractères tronqués]
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Rapport R2.1 gist appris complété (seul fichier modifié : reports/rapport-r21-gist-appris.md ; JSON reports/r21-gist-appris.json préexistant non modifié, aucun git add/commit, en-cours/roadmap/AGENTS/journal intacts).\n\nChiffres mesur … [2642 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche R2.1 complétée et transmise au parent
1. **Fait — chiffre** : `gist_appris` 2/30 exact (6,7 %) contre `gist_extractif` 28/30 (93,3 %) ; perte 86,66 pts d'exactitude et 63,33 pts de citation juste ; coût total 1 021,7 contre 587,0 jetons ; fidélité S2 au code 13/30 (43,3 %), relation « sceau de la maison » dans 2/30 résumés seulement ; 27/30 résumés tronqués à 64 jetons.
2. **Fichiers** : modifié `reports/rapport-r21-gist-appris.md` uniquement ; lu `reports/r21-gist-appris.json` préexistant non modifié ; pré-enregistrement référencé.
3. **Mesure** : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_gist_appris.py --mesure --documents 30 --sections 12 --json reports/r21-gist-appris.json` → JSON `drave.r21-gist-appris` v1 du 2026-12-18, 30 docs, 6 bras, tous agrégats vérifiés par script CPU (aucun nouveau run GPU).
4. **Contrôle négatif** : `closed_book` 0/30 exact, 30/30 refus, 0 code inventé ; `wrong_gist` 0/30 exact, 28/30 refus, 2/30 codes inventés (codes cibles de l'autre document) ; contrôles valides, mais mode d'échec attendu (surtout codes inventés) non reproduit.
5. **Ce qui pourrait le rendre faux** : documents synthétiques à question unique, consigne « garde les codes exacts » guidant le résumé, auto-résumé par le même 3B, fidélité mesurée sans la relation, troncature à 64 jetons de 27/30 résumés S2 et 27/30 résumés dernière, gist extractif tronqué à 900 car. (doc27), `full2` à 4/30 exact, n = 30, un modèle, une graine, greedy, citation juste par motif comptant des refus.
6. **Limites — non testé** : aucun autre modèle/corpus/langue/question, pas de budget de résumé > 64 jetons, pas de fidélité relationnelle pré-enregistrée, pas de test de signification, cause du `full2` bas non isolée, ni préfill/R3 ni juge humain.
7. **Prochaine action** : relancer la passe résumé avec une limite > 64 jetons et mesurer la fidélité relationnelle (« sceau de la maison » + code), élucider `full2`, puis passer au gist d'entités si la perte persiste hors troncature.
8. **Diff d'état — ligne pour `en-cours`** : « R2.1 gist appris mesuré (30 docs, JSON) : exactitude 2/30 (6,7 %) contre 28/30 (93,3 %) pour le gist extractif, perte 86,66 pts ; fidélité S2 au code 43,3 % mais relation « sceau de la maison » dans 2/30 résumés seulement ; 27/30 résumés tronqués à 64 jetons ; contrôles négatifs 0/30 ; fiche complétée. »
9. **Commit** : aucun (pas de `git add`, aucun autre fichier touché).
10. **Blocage** : aucun.

