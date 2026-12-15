# Session DSH — relecture

- identifiant : `641a6ad0-bcc0-4224-9b35-7e5a50cbca3c`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-15 14:50:41
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu travailles dans le dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Tâche : rendre FONCTIONNELS les trois niveaux de la RSN (noyau formel, faits flous, affirmations avec contexte), pour le modèle natif à 3 niveaux. Respecte strictement AGENTS.md : ne touche PAS docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, backlog, reports/ ; ne commite pas. Périmètre autorisé : tools/rsn_interface.py, tools/rsn_noyau.py (nouveau), tools/rsn.py (seulement si nécessaire), tools/tests/test_rsn_noyau.py (nouveau). Timebox 50 min.

Contexte à lire d'abord : docs/theorie/rsn-3-niveaux.md (les 3 niveaux et l'état « à construire »), tools/rsn_interface.py (RSNBase, RSNFlou, RSNProvenance, conformite), tools/rsn.py (Candidate, State, depuis_annotation), tools/moteur_pensee.py (MoteurRSN), tools/tests/test_rsn.py, tools/tests/test_moteur.py.

Livrable minimal exigé :
1. Dans tools/rsn_interface.py (ou tools/rsn_noyau.py importé/ré-exporté par rsn_interface.py, sans import circulaire) :
   - RSNFormel(RSNBase) : noyau formel tri-état. assert_ idempotent sur le corps canonique (hash stable, sans contexte/degré) ; promote(id, preuve) n'accepte que des preuves VÉRIFIÉES par un petit vérificateur (règles : egalite_reflexive, egalite_symetrique, egalite_transitive, ordre_transitif, modus_ponens avec implication si/alors ; une preuve sans prémisse valide ou avec règle inconnue est refusée) ; query rend un statut STRICTEMENT tri-état prouve/refute/inconnu et degre=None (le noyau ne stocke jamais [0,1]) ; explain rend preuve+provenance ; context rend le contexte source ; refus nommé (retour "refuse") sans preuve. Fermeture égalité (symétrie/transitivité) et ordre (transitivité) calculée à la requête.
   - RSNNatif : composition des 3 niveaux (formel + flou + provenance) qui implémente les 5 verbes de l'interface. Un fait peut porter un champ « ce_qui_le_refuterait » (falsifiabilité) et un contexte structuré {texte, span, langue, version, source?} VALIDÉ (span dans les bornes de texte, langue non vide) ; l'id ne dépend QUE du corps canonique (pas du contexte, pas du degré) ; explain rend la chaîne complète (provenance, contexte, falsificateur) ; compose(regles, faits) applique min/max de Zadeh et ne promeut JAMAIS en prouve ; promotion uniquement par preuve formelle. RSNFlou et RSNProvenance existants restent compatibles (tu peux ajouter le stockage/retour du falsificateur et la validation de contexte sans casser conformite).
   - conformite(impl) doit passer pour RSNBase, RSNFlou, RSNProvenance, RSNFormel et RSNNatif (le script `python3 tools/rsn_interface.py` doit les afficher CONFORME).
2. tools/tests/test_rsn_noyau.py : au moins 10 assertions/cas couvrant : tri-état (prouve/refute/inconnu), égalité réflexive/symétrique/transitive, ordre transitif, modus ponens, preuve invalide refusée, promotion sans preuve refusée, degre=None dans le noyau, degrés flous min/max + jamais promus, falsificateur/contexte structurés + refus span hors bornes, id indépendant du contexte/degré, rejeu déterministe, contrôle négatif (règle inversée ou fait permuté ne prouve pas). Le test doit imprimer un résumé chiffré.
3. Commandes à exécuter et coller les sorties clés : python3 tools/rsn_interface.py ; python3 tools/tests/test_rsn_noyau.py ; python3 tools/tests/test_rsn.py ; python3 tools/tests/test_moteur.py. Tout doit passer (exit 0).

Contraintes : Python stdlib seulement (pas de dépendance), déterministe, pas de flottant dans un corps. Ne crée pas de rapport ni de JSON dans reports/ ; écris éventuellement tes résultats dans work/rsn_noyau/ (non suivi). Ne commite pas. Réponds en 10 lignes max : 1) fait+chiffres 2) fichiers touchés 3) commandes+preuves 4) contrôle négatif 5) ce qui pourrait le rendre faux 6) limites 7) prochaine action 8) diff d'état suggéré 9) commit (aucun) 10) blocage.
Your parent agent id is "5bfd42e1-b6cf-4c12-bd4c-3945f824f741". Before you finish, send your result to that agent with send_message({ agent_id: "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants** : [`en-cours`](docs/pilotage/en-cours.md).

> **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
> **routage** vers le document de chaque tâche. Le détail n'est pas ici : il est dans [`docs/methode/`](docs/methode/)
> (tableau § 3). L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
> [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).

## 1. La vision (l'essentiel)

**Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. Construire le moteur et modèle optimisé qui rend cette structure observable, décomposable, répartissable et rejouable permet d'atteindre de nouveaux sommets. L'approche par **bus d'événements** rend chaque bloc fonctionnel optimisable, comparable et substituable (neuronal là où l'intuition aide, computationnel là où la fiabilité prime).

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

⏵ Lecture du contexte RSN et de l'interface existante.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/rsn-3-niveaux.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_interface.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_rsn.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_moteur.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/moteur_pensee.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/rsn-3-niveaux.md</path>
<type>file</type>
<content>
1: # La RSN à trois niveaux — le noyau, les faits, les affirmations
2: 
3: > **Ce que ce document est.** La **structure de la RSN** que la base doit adopter, alignée sur
4: > l'architecture de **Nipada** (le projet parent **Panini-Research**, document de contexte v3.0, hors dépôt)
5: > — un **noyau formel** qui ne décrit jamais, une **couche descriptive** qui porte le contingent, et
6: > des **instantiations candidates** qui gardent leur contexte source. Le code :
7: > [`tools/rsn.py`](../../tools/rsn.py) ; la mesure : [`rapport-rsn.md`](../../reports/rapport-rsn.md).
8: 
9: ## Le principe de séparation (la phrase de référence de Nipada)
10: 
11: > *Le noyau ne décrit jamais — il infère. NIPADA décrit ce que le noyau ne peut inférer. Les deux ne
12: > se mélangent pas : ce qui est démontré entre dans le noyau avec sa preuve ; ce qui ne l'est pas
13: > reste une hypothèse de la couche descriptive, avec son degré et son statut.*
14: 
15: C'est exactement la distinction que la RSN doit porter : **un fait démontré** n'est pas **une
16: affirmation candidate**. Le premi
… [6606 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_interface.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """rsn_interface.py — l'interface de la RSN : cinq verbes, la substitution des paradigmes.
3: 
4: LE CONTRAT (voir `docs/theorie/rsn-interface.md`) : un paradigme (formel, flou, probabiliste,
5: provenance, TMS, Dung) est **substituable** s'il accepte les cinq verbes et rend les mêmes
6: structures :
7: 
8:   - `assert(affirmation)` → un id stable (idempotent) ;
9:   - `query(terme)` → {statut, degre, preuve, contexte} — le statut est toujours tri-état
10:     (`prouve`, `refute`, `inconnu`) — jamais « refusé par défaut » ;
11:   - `promote(id, preuve)` → le nouveau statut — **sans** preuve, `refuse` ;
12:   - `explain(id)` → {justification, provenance} — la trace jusqu'à la source ;
13:   - `context(id)` → {texte, span, version, langue} — le contexte source ne se perd jamais.
14: 
15: DEUX ADAPTATEURS ICI : `RSNFlou` (les degrés [0,1], la composition) et `RSNProvenance` (le
16: contexte, l'explain). Ils se **composent** : `RSNFlou(RSNProvenance(base))` donne une RSN floue
17: traçable. Les adaptateurs lourds (PSL, ProbLog, Dung) sont **à écri
… [8808 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """rsn.py — la représentation sémantique neutre : les candidats, l'état, l'empreinte.
3: 
4: LA FONDATION. Le produit lit un texte et rend une `Annotation` (le POS, les syntagmes, les
5: attachements). Ce module en tire la **RSN** : un **état** fait de **candidats**, chacun avec un
6: **corps canonique**, une **annotation** (confiance, provenance), un **statut**, un **coût** et un
7: **score**. C'est le matériau que le moteur de pensée manipule (`moteur-de-pensee.md`) : sans RSN, il
8: n'a rien à faire tourner.
9: 
10: LE CONTRAT (repris de `docs/implantation/moteur-de-pensee.md`) :
11:   - `corps` : un dict canonique — clés triées, pas de flottants, UTF-8. `H(corps)` est stable.
12:   - `empreinte` : le Merkle des empreintes des candidats, **triées** — deux états identiques ont la
13:     même empreinte quel que soit l'ordre d'insertion.
14:   - `statut` : `hypothese` · `retenu` · `refute` · `ouvert`.
15:   - `confiance` : la confiance **déclarée** du candidat (celle de l'étiquette source), pas une
16:     précision mesurée.
17: 
18: LA SURFACE → LA RS
… [8368 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_rsn.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_rsn.py — les invariants de la RSN (la fondation de la pensée).
3: 
4: Ce que le test verrouille :
5:   1. la **canonicalisation** : clés triées, aucun flottant dans le corps ;
6:   2. l'**empreinte Merkle** : l'ordre des candidats ne change pas l'empreinte ;
7:   3. le **déterminisme** : deux analyses du même texte → la même empreinte ;
8:   4. la **surface → RSN** : un syntagme à rôle et cible devient une prédication ;
9:   5. le **contrôle négatif** : un texte vide ne produit aucun candidat (refus).
10: """
11: import json
12: import pathlib
13: import sys
14: 
15: sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
16: 
17: import tools.bloc_linguistique as bl  # noqa: E402
18: from tools.rsn import (Candidate, State, canonicaliser, depuis_annotation,  # noqa: E402
19:                        empreinte, h)
20: 
21: 
22: def test_canonicalisation():
23:     a = canonicaliser({"b": 1, "a": [3, 2]})
24:     b = canonicaliser({"a": [3, 2], "b": 1})
25:     assert a == b, "l'ordre des clés change le canonique"
26:     tr
… [1876 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_moteur.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_moteur.py — l'anti-boucle du moteur de pensée : 5 invariants mesurés.
3: 
4: Ce que le test verrouille :
5:   1. **la boucle pure** (l'opérateur identité) : les répétitions sont **comptées**, la boucle
6:      s'arrête au fixpoint — pas de re-exploration infinie ;
7:   2. **le progrès** (n → n+1) : le taux de nouveauté est à 1,0, la terminaison est le budget ;
8:   3. **la mémoire des échecs** : un état `refute` est **exclu** et compté (`echecs_evites`) ;
9:   4. **la contradiction** : `p` et `non-p` explorés → terminaison `contradiction` ;
10:   5. **la trace** : chaque pas est écrit (nouveau / déjà vu / échec), rejouable.
11: """
12: import hashlib
13: import json
14: import pathlib
15: import sys
16: 
17: sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
18: 
19: from tools.moteur_pensee import Etat, Moteur  # noqa: E402
20: 
21: 
22: def h(corps):
23:     return hashlib.sha256(json.dumps(corps, sort_keys=True).encode()).hexdigest()
24: 
25: 
26: def test_boucle_pure():
27:     m = Moteur(budget_max=20)
28:   
… [4787 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/moteur_pensee.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """moteur_pensee.py — la boucle anytime avec l'ANTI-BOUCLE mesurée.
3: 
4: LE PROBLÈME. Une boucle d'exploration sans garde-fou **tourne en rond par construction** : elle
5: re-pousse les mêmes états, elle re-explore ce qu'elle a déjà vu, et elle ne sait pas le dire.
6: Le contrat du moteur (`docs/implantation/moteur-de-pensee.md`) décrit la **structure** (le store,
7: l'arbre, la frontière, les stratégies) — pas la **garde**.
8: 
9: CE QUE CE MODULE AJOUTE (les cinq gardes) :
10:   1. **le `visited` explicite** : l'ensemble des empreintes **explorées** (et pas seulement
11:      stockées) — un état déjà vu n'est jamais ré-empilé ;
12:   2. **la nouveauté comptée** : `nouveaux / (nouveaux + répétitions)` — si elle tombe sous le
13:      seuil, le moteur s'arrête (la boucle ne produit plus de neuf) ;
14:   3. **la mémoire des échecs** : les états `refute` sont exclus, jamais ré-explorés ;
15:   4. **trois terminaisons** : le **budget** (le nombre de pas), le **fixpoint** (plus rien de
16:      nouveau dans la frontière), la **contradiction** (u
… [13337 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Repérage des usages existants de l'interface RSN.

- **bash** `{"command": "git status --short --branch && git log -1 --oneline", "description": "Show git status and last commit", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
## s/v7...origin/s/v7
 M journal/README.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
 M reports/composition-sens.json
62f7f5cce Portes — passe complète 15/12 : 98 portes, 95 vertes, 3 rouges (indice/melange tolérées ; tableaux corrigé et rejoué vert) ; références et lignes L/B13 rafraîchies
  ```

- **grep** `{"pattern": "rsn_interface|RSNFlou|RSNProvenance|RSNBase|assert_\\(", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools"}`

  ```
Found 22 matches

tools/tests/test_moteur.py
Line 105:     from tools.rsn_interface import RSNFlou, RSNProvenance
Line 112:     for impl in (RSNFlou(), RSNProvenance()):

tools/moteur_pensee.py
Line 270:     (`RSNBase`, `RSNFlou`, `RSNProvenance`, un paradigme substitué) et un **opérateur** qui, pour
Line 281:         id_racine = self.rsn.assert_(racine)
Line 288:                 id_ = self.rsn.assert_({"corps": corps,

tools/rsn_interface.py
Line 2: """rsn_interface.py — l'interface de la RSN : cinq verbes, la substitution des paradigmes.
Line 15: DEUX ADAPTATEURS ICI : `RSNFlou` (les degrés [0,1], la composition) et `RSNProvenance` (le
Line 16: contexte, l'explain). Ils se **composent** : `RSNFlou(RSNProvenance(base))` donne une RSN floue
Line 30:     def assert_(self, affirmation: dict) -> str: ...
Line 37: class RSNBase:
Line 44:     def assert_(self, affirmation: dict) -> str:
Line 99: class RSNFlou(RSNBase):
Line 122:             id_ = self.assert_({"corps": r["alors"], "degre": round(d, 4),
Line 128: class RSNProvenance(RSNBase):
Line 150:     i1 = base.assert_(aff)
Line 151:     i2 = base.assert_(aff)
Line 164:     for nom, impl in (("RSNBase", RSNBase()), ("RSNFlou", RSNFl
… [344 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work 2>/dev/null || true; ls tools/tests | head -50", "description": "List work directory and test files", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
total 7104
drwxr-xr-x. 1 stephane stephane    7504 14 déc 17:52 .
drwxr-xr-x. 1 stephane stephane     786 11 déc 09:52 ..
drwxr-xr-x. 1 stephane stephane     242 23 nov 11:35 agent-local
-rw-r--r--. 1 stephane stephane    1040 15 nov 03:23 atomes_cohortes.py
-rwxr-xr-x. 1 stephane stephane    2133  2 nov 16:46 attente_portes.sh
-rw-r--r--. 1 stephane stephane    2748  1 déc 15:31 banc-contenu-run1.log
-rw-r--r--. 1 stephane stephane    2736  1 déc 15:35 banc-contenu-run3b.log
-rw-r--r--. 1 stephane stephane    2815  1 déc 15:41 banc-contenu-run3c.log
-rw-r--r--. 1 stephane stephane    2797  1 déc 15:33 banc-contenu-run3.log
-rw-r--r--. 1 stephane stephane   46857  1 déc 15:25 banc-contenu-verif.json
drwxr-xr-x. 1 stephane stephane     562 15 déc 11:31 banc-performance
-rw-r--r--. 1 stephane stephane 1949730 30 nov 12:54 bge-m3-build.log
-rw-r--r--. 1 stephane stephane  132235 30 nov 12:52 bge-m3.log
-rw-r--r--. 1 stephane stephane    1399 30 nov 12:56 bge-test.log
-rw-------. 1 stephane stephane    4179 14 déc 03:03 bilan-nuit-1213.md
drwxr-xr-x. 1 stephane stephane     362 16 nov 03:27 chantier
drwxr-xr-x. 1 stephane stephane    1198 14 déc 04:50 chrono-couches
drwxr-xr-x. 1 steph
… [16712 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des conventions de preuve et du contrat d'interface.

- **bash** `{"command": "rg -n \"egalite_reflexive|egalite_symetrique|egalite_transitive|ordre_transitif|modus_ponens|ce_qui_le_refuterait|RSNFormel|RSNNatif|rsn_noyau|noyau formel\" docs tools --glob '!docs/pilotage/en-cours.md' --glob '!docs/pilotage/roadmap.md' | head -80", "description": "Search proof and 3 … [82 caractères tronqués]`

  ```
docs/pilotage/semaine-autonome.md:87:| le **noyau formel** (ce qui est prouvé) | le **moteur d'exécution** (flots, AER) | un **schéma** partagé (JSON) validé des deux côtés |
docs/theorie/rsn-interface.md:4:> couvrent tous les paradigmes (le noyau formel, le flou, le probabiliste, la provenance, le TMS,
docs/theorie/rsn-interface.md:63:| **`RSNFormel`** | Lean/Coq, Prolog, Ł3 | `query` (tri-état + preuve), `promote` (la dérivation) | le flou, la composition |
docs/theorie/rsn-interface.md:95:adaptateurs sont des **squelettes** : le `RSNFormel` et le `RSNFlou` sont les premiers à écrire).
docs/theorie/rsn-interface.md:105:| `RSNFormel` (le tri-état, la preuve) | **à écrire** — le noyau minimal |
docs/theorie/rsn-interface.md:108:**`RSNFlou` + `RSNProvenance`** (la RSN de Drave), puis `RSNFormel` (le noyau), et enfin les
docs/theorie/rsn-3-niveaux.md:5:> — un **noyau formel** qui ne décrit jamais, une **couche descriptive** qui porte le contingent, et
  ```

- **bash** `{"command": "sed -n '1,220p' docs/theorie/rsn-interface.md 2>/dev/null || true", "description": "Read RSN interface documentation", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# L'interface de la RSN — cinq verbes, six paradigmes, la substitution

> **Ce que ce document est.** Le **contrat** qui rend la RSN **substituable** : cinq verbes qui
> couvrent tous les paradigmes (le noyau formel, le flou, le probabiliste, la provenance, le TMS,
> l'argumentation), un **transport JSON** qui ne dépend d'aucun cadre, et des **adaptateurs** qui
> branchent chaque paradigme **derrière** l'interface. La théorie : [`rsn-3-niveaux.md`](rsn-3-niveaux.md) ;
> les comparables : [`rapport-rsn-comparables.md`](../../reports/rapport-rsn-comparables.md) ; le code :
> [`tools/rsn_interface.py`](../../tools/rsn_interface.py).

## Le principe : les verbes, pas les modèles

Un **paradigme** (Lean, PSL, ProbLog, RDF-star, un TMS, Dung) est une **implémentation** de la même
chose : quelqu'un qui **affirme**, **interroge**, **promeut**, **explique** et **contextualise**.
Si l'interface expose ces **cinq verbes**, n'importe quel paradigme peut se brancher **derrière**
elle — et le moteur de pensée n'a jamais besoin de savoir lequel il utilise.

**La règle de substitution** : un bloc est substituable s'il **accepte les cinq verbes** et **rend
les mêmes structures** (les mêmes champs, 
… [4832 caractères tronqués]
  ```


## Tour 2

### 👤 Utilisateur

Agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741 sent a message: 
Précision utile pour l'intégration du modèle à 3 niveaux : le contexte structuré de nos faits portera aussi une clé `source_id` (identifiant neutre de phrase, ex. "s0") en plus de `texte`, `span`, `langue`, `version`. Merci d'accepter/conserver les clés supplémentaires du contexte dans la validation, `context()` et `explain()` (ne pas les refuser ni les perdre). Le falsificateur s'appellera `ce_qui_le_refuterait` (chaîne) et doit être conservé/retourné par `explain()` pour les faits. Continue comme prévu.

### 🤖 Assistant

⏵ Écriture du noyau formel et de RSNNatif dans l'interface.

