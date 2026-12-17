# Session DSH — relecture

- identifiant : `b7ecb8ae-d0d8-4b39-b34c-7659df03d154`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 17:35:14
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **A-10 — corriger les 3 anomalies de l'audit Interlingua** (≤15 min, écris directement, pas de longue exploration). Tu peux modifier UNIQUEMENT : `tools/interactions/modele_interlingua.py`, `tools/interactions/boucle_verification.py`, `tools/interactions/panini_hub.py`, `tools/tests/interactions/test_interlingua_proprietes.py`, `reports/rapport-interlingua-audit.md`, `reports/interlingua-audit.json`. Ne touche à AUCUN autre fichier ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1.
Lis ciblé : `reports/rapport-interlingua-audit.md` § Anomalies A1/A2/A3 et `tools/tests/interactions/test_interlingua_proprietes.py` (recherche `A1`/`A2`/`A3`/`label`/`confiance`/`role`).
Corrige :
- **A3** `panini_hub._normalise_ajouts` : refuser un rôle/valeur blanc (`strip()` vide) ou non encodable UTF-8 avec un refus nommé cohérent (ex. `ANNOTATION_INVALIDE`/`ROLE_INCOHERENT`/`REQUETE_INVALIDE` selon l'existant), sans accepter `"   "` ; conserver le reste du comportement.
- **A2** `boucle_verification` : toute modification après qualification de `confiance`, `capacite`, `permissions_fournies` (et tout champ de qualification) doit être refusée à l'exécution (`PROPOSITION_MODIFIEE`/`QUALIFICATION_INVALIDE` ou code existant cohérent), via empreinte/jeton couvrant ces champs ou comparaison aux valeurs stockées ; pas de contournement de permission ; tests existants à adapter/inverser en non-régression (au lieu de caractériser la faiblesse).
- **A1** `modele_interlingua` : `features_evenement` et `features_neutres` ne doivent JAMAIS produire de clé issue de `label`/`classe`/`type`/gold (hors surface) ni aplatir des métadonnées de gold ; filtrer/normaliser (ex. clés interdites ou préfixe réservé) tout en gardant les features utiles et les modèles/stats fonctionnels (relancer `test_modele_interlingua.py`).
Mets à jour `test_interlingua_proprietes.py` pour vérifier les corrections (non-régression : les 3 cas doivent être refusés/absents ; conserver les autres propriétés) et `reports/rapport-interlingua-audit.md`/`interlingua-audit.json` : anomalies A1–A3 **corrigées** avec preuve/test, ce qui reste limite. Vérifie qu'un run des tests ne modifie AUCUN autre rapport suivi (`git status --short`). Lance : `python3 -m unittest tools.tests.interactions.test_interlingua_proprietes tools.tests.interactions.test_modele_interlingua tools.tests.interactions.test_panini_hub tools.tests.interactions.test_boucle_verification tools.tests.interactions.test_parcours_interlingua tools.tests.interactions.test_contrats_modules` puis `bash tools/porte-interlingua.sh`. Compte rendu ≤7 lignes : corrections A1/A2/A3, tests/porte/temps, limites restantes, fichiers. Ne commit pas.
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

⏵ Lecture ciblée de l'audit et des fichiers concernés

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git branch --show-current && git status --short | head -20 && grep -n -i -E \"A1|A2|A3|anomalie\" reports/rapport-interlingua-audit.md | head -60", "description": "Check branch, status, and audit anomalies"}`

  ```
s/v7
M  docs/pilotage/en-cours.md
M  docs/pilotage/interlingua-6-chantiers.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/d4d213a4-163a-4389-ad3a-331cbb2c99c3/digest.md
 M journal/sessions/e00180d0-7a7e-4760-bc6a-d7679efb196e/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
M  journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-interlingua-6-chantiers.md
A  reports/interlingua-audit.json
A  reports/interlingua-parcours.json
M  reports/interlingua-porte.json
M  reports/interlingua-synthese.json
A  reports/rapport-interlingua-audit.md
A  reports/rapport-interlingua-parcours.md
M  reports/rapport-interlingua-porte.md
M  reports/rapport-interlingua-synthese.md
A  tools/interactions/parcours_interlingua.py
M  tools/porte-interlingua.sh
A  tools/tests/interactions/test_interlingua_proprietes.py
A  tools/tests/interactions/test_parcours_interlingua.py
28:## Anomalies (3 faiblesses, aucune correction appliquée)
30:1. **A1 — `modele_interlingua.features_evenement` / `features_neutres` (moyenne)** :
38:2. **A2 — `boucle_verification.BoucleVerification.executer` (faible)** : modifier après
43:3. **A3 — `panini_hub._normalise_ajouts` (faible)** : un r
… [224 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l tools/interactions/modele_interlingua.py tools/interactions/boucle_verification.py tools/interactions/panini_hub.py tools/tests/interactions/test_interlingua_proprietes.py reports/rapport-interlingua-audit.md reports/interlingu … [247 caractères tronqués]`

  ```
759 tools/interactions/modele_interlingua.py
  1015 tools/interactions/boucle_verification.py
   595 tools/interactions/panini_hub.py
   671 tools/tests/interactions/test_interlingua_proprietes.py
    54 reports/rapport-interlingua-audit.md
    65 reports/interlingua-audit.json
  3159 total
31:        "features_evenement aplatit tout le dict en repli (sans surface) et dans les "
32:        "candidats (clés label/type incluses) ; features_neutres aplatit le corps sans "
35:        "non scellés (confiance, seuil_confiance, capacite, permissions_fournies) ont "
37:        "panini_hub._normalise_ajouts accepte un rôle composé d'espaces (pas de strip) "
103:            {"role": "titre", "valeur": f"T{i}", "source": "src-a", "confiance": 0.9},
104:            {"role": "classe", "valeur": "classe-a", "source": "src-b", "confiance": 1},
105:            {"role": "note", "valeur": {"k": [1, 2]}, "source": "src-c", "confiance": 0.5},
182:        nouvelle = {"role": "note", "valeur": "ajout", "source": "src-d", "confiance": 1.0}
192:            {"role": "titre", "valeur": "T2", "source": "src-a", "confiance": 0.9},
193:            {"role": "titre", "valeur": "T2 bis", "source": "src-b", "confi
… [3696 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture détaillée des anomalies et du code ciblé

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-audit.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/interlingua-audit.json"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-audit.md</path>
<type>file</type>
<content>
1: # Audit I-9 — propriétés des modules Interlingua
2: 
3: **Périmètre** : `tools/interactions/` — `interlingua.py`, `corpus_interlingua.py`,
4: `contrats_modules.py`, `panini_hub.py`, `boucle_verification.py`, `modele_interlingua.py`.
5: **Dispositif** : `tools/tests/interactions/test_interlingua_proprietes.py` (propriétés +
6: fuzz déterministes, seed fixe, stdlib, sans réseau, aucun fichier existant modifié).
7: 
8: ## Résultats
9: 
10: - `python3 -m unittest tools.tests.interactions.test_interlingua_proprietes -v` : **16 tests, OK**.
11: - **693 cas** mesurés, **397 refus** nommés, **0 échec/erreur**, **≈0,41 s**.
12: - Interlingua : canonicalisation idempotente, équivalence réflexive/symétrique/transitive,
13:   altérations (corps/annotation/type/version/hash) refusées ou non équivalentes, annotations
14:   multiples conservées (y compris projection RSN et aller-retour socle), entrées non-dict,
15:   NaN/Inf, UTF-8 invalides refusées.
16: - Panini hub : index reconstruit identique, requêtes triées/idempotentes sur ids valides,
17:   export/import fidèle
… [2856 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/interlingua-audit.json</path>
<type>file</type>
<content>
1: {
2:   "schema": "drave.audit.interlingua",
3:   "version": 1,
4:   "mission": "I-9",
5:   "date": "2026-01-09",
6:   "perimetre": [
7:     "tools/interactions/interlingua.py",
8:     "tools/interactions/corpus_interlingua.py",
9:     "tools/interactions/contrats_modules.py",
10:     "tools/interactions/panini_hub.py",
11:     "tools/interactions/boucle_verification.py",
12:     "tools/interactions/modele_interlingua.py"
13:   ],
14:   "test": "tools/tests/interactions/test_interlingua_proprietes.py",
15:   "resultats": {
16:     "tests": 16,
17:     "cas_mesures": 693,
18:     "refus_mesures": 397,
19:     "echecs": 0,
20:     "erreurs": 0,
21:     "temps_s": 0.406,
22:     "ok": true
23:   },
24:   "anomalies": [
25:     {
26:       "id": "A1",
27:       "severite": "moyenne",
28:       "module": "modele_interlingua.py",
29:       "titre": "features_evenement / features_neutres aplatissent des métadonnées",
30:       "reproduction": "M.features_evenement({'type':'refus','label':'classe-a'}) et M.features_evenement({'candidats':[{'texte':'alpha','label':'class
… [3336 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n -E \"def _normalise_ajouts|def annoter|ANNOTATION_INVALIDE|ROLE_INCONNU|ROLE_INCOHERENT|REQUETE_INVALIDE\" tools/interactions/panini_hub.py | head -40 && echo --- && grep -n -E \"def features_evenement|def features_neutres|la … [152 caractères tronqués]`

  ```
170:        raise _refus("REQUETE_INVALIDE", "requête : objet attendu")
173:        raise _refus("REQUETE_INVALIDE", f"clé inconnue : {sorted(inconnus)}")
178:                raise _refus("REQUETE_INVALIDE", f"{k} : chaîne non vide attendue")
182:                raise _refus("REQUETE_INVALIDE", "texte : chaîne attendue")
186:                raise _refus("REQUETE_INVALIDE", "annotation : objet JSON attendu")
190:                raise _refus("REQUETE_INVALIDE", "valeur : JSON valide attendue")
194:                raise _refus("REQUETE_INVALIDE", f"{k} : chaîne attendue")
197:                raise _refus("REQUETE_INVALIDE", f"{k} : sha256 hex attendu")
205:                raise _refus("REQUETE_INVALIDE", "dictionnaire : nom ou objet {nom,version}")
281:def _normalise_ajouts(annotation: Any, source: str | None = None) -> list[dict]:
289:        raise _refus("ANNOTATION_INVALIDE", "annotation : rôle, objet ou liste attendue")
294:                raise _refus("ANNOTATION_INVALIDE", "rôle vide")
298:                raise _refus("ANNOTATION_INVALIDE", "annotation : clés fermées attendues")
301:                raise _refus("ANNOTATION_INVALIDE", "role non vide attendu")
303:                
… [5075 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n -E \"confiance|capacite|permissions_fournies|PROPOSITION_MODIFIEE|QUALIFICATION|executer|empreinte|jeton\" tools/interactions/boucle_verification.py | head -80", "description": "Locate A2 target code in boucle_verification"}`

  ```
5:n'est **jamais** exécutée sans qualification acceptée, scellée par un jeton/empreinte de
8:`PROPOSITION_MODIFIEE`, `ACTION_INCONNUE`, `PARAMS_INVALIDE`, `HORS_DOMAINE`,
66:def _empreinte_proposition(prop: dict) -> str:
67:    return _sha({k: v for k, v in prop.items() if k != "empreinte"})
119:    return {"ok": bool(p.get("ok")), "empreinte": p.get("empreinte"),
120:            "capacite": p.get("capacite"), "surface": p.get("surface"),
122:            "confiance": p.get("confiance"), "refus": _code_refus(p),
128:            "code": _code_refus(v), "jeton": v.get("jeton"),
129:            "proposition_empreinte": v.get("proposition_empreinte"),
130:            "capacite": v.get("capacite"), "domaine": v.get("domaine"),
131:            "confiance": v.get("confiance"),
132:            "seuil_confiance": v.get("seuil_confiance")}
138:            "capacite": r.get("capacite"),
139:            "action_empreinte": r.get("action_empreinte"),
156:                 seuil_confiance: float = 0.5,
159:            self._domaines = {c["domaine"] for c in A.charger_capacites()}
162:        self.seuil_confiance = float(seuil_confiance)
183:                    "action": r, "capacite": r.get("capac
… [4324 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/panini_hub.py", "offset": 270, "limit": 70}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "offset": 1, "limit": 60}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "offset": 180, "limit": 145}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py", "offset": 310, "limit": 240}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/panini_hub.py</path>
<type>file</type>
<content>
270:                 ids=[r["id"] for r in resultats], n=len(resultats),
271:                 compter=len(resultats))
272: 
273: 
274: def compter(socle: Any, requete: Any, index: Any = None) -> int:
275:     """Nombre de résultats d'une requête (mêmes refus qu'elle)."""
276:     return requeter(socle, requete, index=index)["compter"]
277: 
278: 
279: # --------------------------------------------------------------------------- transformations
280: 
281: def _normalise_ajouts(annotation: Any, source: str | None = None) -> list[dict]:
282:     if isinstance(annotation, str):
283:         bruts = [annotation]
284:     elif isinstance(annotation, dict):
285:         bruts = [annotation]
286:     elif isinstance(annotation, list) and annotation:
287:         bruts = annotation
288:     else:
289:         raise _refus("ANNOTATION_INVALIDE", "annotation : rôle, objet ou liste attendue")
290:     out = []
291:     for b in bruts:
292:         if isinstance(b, str):
293:             if not b:
294:                 raise _refus("ANNOTATION_INVALIDE", "rôle vide")
295:    
… [2031 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py</path>
<type>file</type>
<content>
1: """modele_interlingua.py — C4 : baseline modèle natif sur l'interlingua (numpy).
2: 
3: Quatre blocs mesurés, tous sur des features **neutres** (jamais de méta-format, jamais de label) :
4: 
5: 1. **Encodeur** surface/format -> classe sémantique : `formats.lire` (corps neutre) ->
6:    sac de mots `sondes.features_texte(aplatir(corps))` -> régression softmax numpy.
7:    Split 5 folds C3 disjoints (train/dev/test), 3 seeds, A/B honnête contre Naïve Bayes.
8: 2. **Décodeur** objet neutre -> surface : baseline **symbolique** déterministe
9:    `formats.rendre` sur le corps neutre de l'objet. Aucune prétention neuronale.
10: 3. **Interpréteur d'action** requête -> capacité : features neutres = sac de mots de la
11:    surface (sans le format), classifieur numpy, split C3 disjoint par action. A/B contre
12:    `actions.interpreter` (le classique gagne : négatif structurel écrit).
13: 4. **Politique d'interaction** premier événement -> acte de dialogue : features neutres du
14:    premier événement, split temporel 20/10, baseline majoritaire + Naïve Bayes 
… [1783 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py</path>
<type>file</type>
<content>
180:             "couverture": round(cov, 4)}
181: 
182: 
183: # --------------------------------------------------------------------------- 1. encodeur
184: 
185: def features_neutres(corps: dict) -> dict[str, int]:
186:     """Sac de mots du corps neutre seul : aucune méta-format, aucun label."""
187:     return features_texte(aplatir(corps))
188: 
189: 
190: def features_surface(surface: str, format_id: str | None = None) -> dict[str, int]:
191:     """Lit la surface via formats.lire puis extrait les features neutres du corps."""
192:     r = F.lire(surface, format_id, langue="fr")
193:     if not r["ok"]:
194:         code = (r.get("refus") or {}).get("code", "FORMAT_ILLISIBLE")
195:         raise Refus("HORS_DOMAINE", f"surface illisible ou corrompue ({code})")
196:     return features_neutres(r["corps"])
197: 
198: 
199: class EncodeurSemantique:
200:     def __init__(self, classes: tuple[str, ...] = CLASSES, seed: int = 0,
201:                  seuil_abstention: float = SEUIL_ABSTENTION,
202:                  couverture_min: float = COUVERTURE_MIN
… [6037 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py</path>
<type>file</type>
<content>
310:                 "refus": refus, "abstention": abstention}
311:         prop["empreinte"] = _empreinte_proposition(prop)
312:         self._enregistrer("proposition",
313:                           {"op": "proposer_depuis_neutre", "intention": intention,
314:                            "domaine": domaine, "surface": surface, "format_id": format_id},
315:                           _resume_proposition(prop))
316:         return prop
317: 
318:     # ------------------------------------------------------------------ qualifier
319:     def qualifier(self, proposition: Any, permissions: Any = None,
320:                   seuil_confiance: float | None = None,
321:                   domaine: str | None = None) -> dict:
322:         """Qualifie une proposition : verdict accepté/refusé nommé, jeton scellé."""
323:         trace: list[dict] = []
324:         if seuil_confiance is None:
325:             seuil_eff = self.seuil_confiance
326:         elif (isinstance(seuil_confiance, bool)
327:               or not isinstance(seuil_confiance, (int, float))):
328
… [14588 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py", "offset": 548, "limit": 180}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py</path>
<type>file</type>
<content>
548:         pq = proposition_qualifiee
549:         if not isinstance(pq, dict):
550:             return refuser("PROPOSITION_INVALIDE", "proposition qualifiée : objet attendu")
551:         verdict = None
552:         if isinstance(pq.get("qualification"), dict) and "jeton" in pq:
553:             verdict = pq["qualification"]
554:         elif "jeton" in pq or "acceptee" in pq:
555:             verdict = pq
556:         if verdict is None:
557:             return refuser("NON_QUALIFIEE", "proposition non qualifiée : refus par défaut")
558:         if verdict.get("ok") is not True or verdict.get("acceptee") is not True \
559:                 or verdict.get("refus"):
560:             code_in = _code_refus(verdict) or "NON_QUALIFIEE"
561:             return refuser("NON_QUALIFIEE",
562:                            f"qualification refusée ({code_in}) : exécution interdite")
563:         jeton = verdict.get("jeton")
564:         if not isinstance(jeton, str) or not jeton:
565:             return refuser("NON_QUALIFIEE", "jeton de qualification absent")
566
… [9279 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n -E \"def features_texte|def aplatir\" tools/interactions/sondes.py && sed -n '1,120p' tools/interactions/sondes.py", "description": "Inspect sondes features_texte and aplatir"}`

  ```
32:def features_texte(texte: str) -> dict[str, int]:
40:def aplatir(valeur) -> str:
"""sondes.py — les sondes déterministes du programme I (neutralité et informativité).

Une sonde est un **petit classifieur** sans dépendance : un Naïve Bayes multinomial à lissage
de Laplace sur des comptages de mots. Elle répond à deux questions distinctes :

- **sonde de format** : le corps permet-il de prédire le format de surface ? Elle doit
  **échouer** (taux de hasard) — sinon le format fuit dans le corps ;
- **sonde de classe** : le corps permet-il de prédire la classe du sens ? Elle doit
  **réussir** — sinon le corps a détruit le sens.

Le corpus est découpé **par document** : un document n'est jamais dans le train et dans le test,
et ses trois formats restent ensemble, pour que la sonde de format ne mesure pas la mémorisation
d'un document.
"""
from __future__ import annotations

import math
import re
import unicodedata
from typing import Callable, Iterable

_MOT = re.compile(r"[a-z0-9_]+")


def mots_texte(texte: str) -> list[str]:
    """Tonalise simplement : minuscules, accents retirés, mots alphanumériques."""
    t = unicodedata.normalize("NFKD", str(texte))
    t = "".join(c for c 
… [2842 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interlingua_proprietes.py", "offset": 1, "limit": 130}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interlingua_proprietes.py", "offset": 330, "limit": 345}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interlingua_proprietes.py</path>
<type>file</type>
<content>
1: """Tests de propriétés et fuzz déterministes — audit I-9 modules Interlingua.
2: 
3: Périmètre : interlingua, panini_hub, contrats_modules, boucle_verification,
4: modele_interlingua (et corpus_interlingua comme fournisseur de cas).
5: Aucun fichier existant n'est modifié ; les tests sont en lecture seule sauf
6: Socle/export en mémoire ou dossier temporaire.
7: """
8: from __future__ import annotations
9: 
10: import copy
11: import json
12: import random
13: import tempfile
14: import unittest
15: 
16: from tools.interactions import actions as A
17: from tools.interactions import boucle_verification as B
18: from tools.interactions import contrats_modules as CM
19: from tools.interactions import corpus_interlingua as CI
20: from tools.interactions import interlingua as IL
21: from tools.interactions import modele_interlingua as M
22: from tools.interactions import panini_hub as PH
23: from tools.interactions.commun import Refus
24: from tools.interactions.socle import Socle
25: 
26: # Compteurs de mesure consommés par le rapport d'aud
… [4724 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interlingua_proprietes.py</path>
<type>file</type>
<content>
330:         self.assertEqual(len(s.objets()), 3)
331:         oid = s.objets()[0]["id"]
332:         ann = {"role": "note", "valeur": "v", "source": "audit"}
333:         r1 = PH.annoter(s, oid, ann)
334:         r2 = PH.annoter(s, oid, ann)
335:         _cas(2)
336:         self.assertTrue(r1["ok"] and r2["ok"])
337:         self.assertEqual(len(r1["objet"]["annotation"]["annotations"]), 1)
338:         self.assertEqual(len(r2["objet"]["annotation"]["annotations"]), 1)
339:         snapshot = json.dumps(s.objets(), sort_keys=True)
340:         idx_hash = json.dumps(PH.construire_index(s), sort_keys=True)
341:         # entrées invalides : refus nommé, socle et index inchangés
342:         self.refus_nomme(lambda: PH.annoter(s, "sha256:absent", ann), "OBJET_INCONNU")
343:         self.refus_nomme(lambda: PH.annoter(s, 123, ann), "OBJET_INCONNU")
344:         for bad in ("", {"role": ""}, {"role": "note", "valeur": float("nan")},
345:                     {"role": "note", "valeur": {1, 2}}, {"role": "note", "x": 1},
346:                    
… [18476 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n -E \"annoter|valeur|role|annotation\" tools/tests/interactions/test_panini_hub.py | head -60 && echo --- && grep -rn \"annoter(\" tools/tests/interactions/test_panini_hub.py tools/tests/interactions/test_parcours_interlingua. … [77 caractères tronqués]`

  ```
37:        H.annoter(s, ids[0], {"role": "theme", "valeur": "chat"})
48:        self.assertIn(ids[0], i1["par_role"]["theme"])
57:            H.annoter(s2, ids[0], {"role": "theme", "valeur": "chat"})
88:        bad4["objets"][oid]["annotations"] = ["invente"]
89:        bad4["par_role"].setdefault("invente", []).append(oid)
107:        H.annoter(s, id_chat, {"role": "theme", "valeur": "chat"})
108:        H.annoter(s, id_chien, {"role": "theme", "valeur": "chien"})
109:        H.annoter(s, id_chien, {"role": "note", "valeur": 42})
114:            ({"role": "theme"}, 2),
115:            ({"role": "note"}, 1),
116:            ({"role": "absent"}, 0),
117:            ({"valeur": "chat"}, 1),
118:            ({"valeur": "inconnu"}, 0),
120:            ({"annotation": {"langue": "fr"}}, len(TEXTES)),
130:            ({"texte": "chat", "role": "theme"}, 1),
131:            ({"type": "representation", "role": "theme", "texte": "dragon"}, 0),
141:        self.assertEqual(H.requeter(s, {"role": "theme"}, index=idx)["n"], 2)
143:                    {"codec": []}, {"role": ""}, {"texte": 3}, {"annotation": []},
144:                    {"valeur": float("nan")}, {"sha256": "abc"},
151:    def 
… [3051 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n -E \"features_evenement|features_neutres|_normalise_ajouts|confiance.*capacite|permissions_fournies\" tools/tests/interactions/test_modele_interlingua.py tools/tests/interactions/test_boucle_verification.py tools/tests/intera … [157 caractères tronqués]`

  ```
tools/tests/interactions/test_modele_interlingua.py:111:            [M.features_evenement(t["evenements"][0]) for t in tr],
tools/tests/interactions/test_modele_interlingua.py:125:        self.assertEqual(M.features_neutres(self.doc["corps"]),
tools/tests/interactions/test_modele_interlingua.py:127:        self.assertFalse(set(M.features_neutres(self.doc["corps"])) & set(M.CLASSES))
tools/tests/interactions/test_modele_interlingua.py:134:        self.assertEqual(M.features_evenement(ev), features_texte(ev["surface"]))
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n -E \"features_neutres|features_evenement|aplatir|corps\" tools/tests/interactions/test_modele_interlingua.py | head -50 && echo --- && sed -n '1,120p' tools/porte-interlingua.sh", "description": "Inspect modele tests and port … [10 caractères tronqués]`

  ```
13:from tools.interactions.sondes import aplatir, features_texte
71:        obj = I.creer_objet("document", self.doc["corps"])
78:            self.assertEqual(relu["corps"], obj["corps"])
79:            self.assertTrue(I.equivalents(obj, I.creer_objet("document", relu["corps"])))
111:            [M.features_evenement(t["evenements"][0]) for t in tr],
125:        self.assertEqual(M.features_neutres(self.doc["corps"]),
126:                         features_texte(aplatir(self.doc["corps"])))
127:        self.assertFalse(set(M.features_neutres(self.doc["corps"])) & set(M.CLASSES))
134:        self.assertEqual(M.features_evenement(ev), features_texte(ev["surface"]))
---
#!/bin/bash
# porte-interlingua.sh — I-8 : porte de conformité Interlingua.
#
# Ce qu'elle verrouille (6 chantiers) :
#   1. tests unitaires des six modules Interlingua (interlingua, corpus, contrats,
#      panini_hub, boucle_verification, modele_interlingua) ;
#   2. modules importables, 6 formats au registre, 12 actions / 3 capacités,
#      1 interaction, équivalents + projection RSN, rapports JSON stricts ;
#   3. contrôle négatif : objet hash altéré et requête d'action invalide refusés ;
#   4. temps total et ligne
… [4263 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modele_interlingua.py", "offset": 1, "limit": 150}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modele_interlingua.py</path>
<type>file</type>
<content>
1: """Tests C4 — baseline modèle natif sur l'interlingua (rapides, sans réseau)."""
2: from __future__ import annotations
3: 
4: import json
5: import unittest
6: 
7: from tools.interactions import actions as A
8: from tools.interactions import corpus_interlingua as C
9: from tools.interactions import formats as F
10: from tools.interactions import interlingua as I
11: from tools.interactions import modele_interlingua as M
12: from tools.interactions.commun import Refus
13: from tools.interactions.sondes import aplatir, features_texte
14: 
15: 
16: class TestModeleInterlingua(unittest.TestCase):
17:     @classmethod
18:     def setUpClass(cls) -> None:
19:         cls.cs = C.corpus_semantique(60, 0)
20:         docs = cls.cs["documents"]
21:         cls.formats = list(F.formats_ids())
22:         cls.train = [d for d in docs if d["fold"] in (2, 3, 4)]
23:         cls.dev = [d for d in docs if d["fold"] == 1]
24:         cls.test = [d for d in docs if d["fold"] == 0]
25:         cls.doc = docs[0]
26: 
27:         def ex(sel, fid):
28:          
… [7357 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,100p' tools/tests/interactions/test_boucle_verification.py && echo === && grep -n -E \"executer|qualifier|permissions_fournies|seuil_confiance|capacite\" tools/tests/interactions/test_boucle_verification.py | head -80", "de … [48 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""test_boucle_verification.py — C6b : boucle proposer → qualifier → exécuter → auditer → rejouer.

Vérifie la barrière de sûreté (aucune exécution sans qualification scellée), les refus nommés,
l'exécution via `Executeur` sur les 12 actions / 3 surfaces / 3 capacités, l'audit empreinté,
le rejeu identique/altéré et le proposeur « neural » factice à confiance faible.
"""
from __future__ import annotations

import copy
import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import boucle_verification as BV  # noqa: E402
from tools.interactions import executeur as E  # noqa: E402

SURFACES = ("commande-console", "requete-http", "evenement-ui")
CAPACITES = {"morpion.jouer", "maths.calculer", "traduction.traduire"}


def _code(r: dict) -> str | None:
    refus = r.get("refus")
    return refus.get("code") if isinstance(refus, dict) else None


class TestBoucleVerification(unittest.TestCase):
    def setUp(self):
        self.specs = list(A._actions_mesure())

    def test_pro
… [4963 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,90p' tools/interactions/panini_hub.py && grep -n \"_json_ok\\|_refus\" tools/interactions/panini_hub.py | head -20", "description": "Inspect panini_hub helpers and refusal definitions"}`

  ```
#!/usr/bin/env python3
"""panini_hub.py — C5b : hub sémantique neutre Panini-FS au-dessus du Socle.

Index déterministe reconstructible, requêtes fermées, annotations/patches/promotion
conservateurs, projections fidèles vers les 6 formats, export/import via les
adaptateurs existants, vue OntoWave vérifiée. Aucune compression n'est prétendue :
hash/id/annotations/provenance sont conservés exactement ; un export peut être plus gros.
"""
from __future__ import annotations

import copy
import hashlib
import json
import os
import pathlib
import tempfile
import unicodedata
from typing import Any

from tools.interactions import adaptateur_fichiers as AF
from tools.interactions import adaptateur_ontowave as AO
from tools.interactions import formats as F
from tools.interactions import promotion as P
from tools.interactions.commun import Refus, canon_json, empreinte
from tools.interactions.socle import Socle, valide_dictionnaire

SCHEMA_INDEX = "drave.panini.index"
VERSION_INDEX = 1
CLES_INDEX = {"schema", "version", "objets", "par_type", "par_role", "par_hash"}
CLES_ENTREE = {"type", "codec", "sha256", "annotations", "provenance", "dictionnaire"}
CHAMPS_REQUETE = {"type", "codec", "role", "
… [3388 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '98,155p' tools/tests/interactions/test_boucle_verification.py && echo === && grep -n -E \"A1|A2|A3|qualification|modifi\" tools/tests/interactions/test_interlingua_proprietes.py", "description": "Inspect boucle tests and A2 p … [15 caractères tronqués]`

  ```
self.assertIsNone(v.get("jeton"))
            self.assertEqual(_code(v), "HORS_DOMAINE", v)

        # acceptée : jeton scellé, empreinte et capacité cohérentes
        b = BV.BoucleVerification()
        p = b.proposer("jouer case:0", "commande-console")
        v = b.qualifier(p, ["partie.jouer"])
        self.assertIs(v.get("acceptee"), True, v)
        self.assertIsInstance(v.get("jeton"), str)
        self.assertEqual(len(v["jeton"]), 64)
        self.assertEqual(v["capacite"], "morpion.jouer")
        self.assertEqual(v["proposition_empreinte"],
                         v["proposition"]["empreinte"])

    def test_barriere_non_qualifiee_et_alteree_jamais_executee(self):
        etat = {"jeu": "morpion", "nature": "etat",
                "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"}}
        ex = E.Executeur()
        b = BV.BoucleVerification(executeur=ex)
        p = b.proposer("jouer case:0", "commande-console")
        v_ok = b.qualifier(p, ["partie.jouer"])
        self.assertIs(v_ok["acceptee"], True)

        # proposition non qualifiée
        r = b.executer(p, etat)
        self.assertIs(r.get("ok"), False)
        self.assertEqual(_code(r), "NON_QUALIFIEE
… [1894 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import corpus_interlingua as C\ncs=C.corpus_semantique(5,0)\nprint('doc corps keys:', cs['documents'][0]['corps'])\nti=C.traces_interaction(5)\nprint('event:', ti['traces'][0]['evenements'][0 … [150 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py", line 101, in corpus_semantique
    docs = CI.documents_formats_robustes(n)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interactions.py", line 86, in documents_formats_robustes
    raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")
ValueError: n doit être un multiple de 3 classes × 5 folds (ex. 60)
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n -E \"def _contexte_pour|def _requalifier|tampon|confiance|capacite\" tools/interactions/boucle_verification.py | sed -n '1,60p' && grep -n -E \"class BoucleVerification|def __init__\" tools/interactions/boucle_verification.py … [152 caractères tronqués]`

  ```
120:            "capacite": p.get("capacite"), "surface": p.get("surface"),
122:            "confiance": p.get("confiance"), "refus": _code_refus(p),
130:            "capacite": v.get("capacite"), "domaine": v.get("domaine"),
131:            "confiance": v.get("confiance"),
132:            "seuil_confiance": v.get("seuil_confiance")}
138:            "capacite": r.get("capacite"),
156:                 seuil_confiance: float = 0.5,
159:            self._domaines = {c["domaine"] for c in A.charger_capacites()}
162:        self.seuil_confiance = float(seuil_confiance)
183:                    "action": r, "capacite": r.get("capacite"),
189:                    "confiance": 1.0, "refus": None, "abstention": False}
200:                    "action": None, "capacite": None, "surface": label, "format": fmt,
205:                    "confiance": 1.0, "refus": r.get("refus"), "abstention": False}
222:        capacite = None
226:        confiance: Any = 0.9
235:                capacite = r.get("capacite")
244:            confiance = int_.get("confiance", 0.9)
255:                    if any(k in int_ for k in ("schema", "ok", "capacite", "empreinte")):
260:                                  "capaci
… [5692 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import corpus_interlingua as C\ncs=C.corpus_semantique(60,0)\nprint('doc corps keys:', cs['documents'][0]['corps'])\nprint('all keys docs:', set(k for d in cs['documents'] for k in d['corps'] … [235 caractères tronqués]`

  ```
doc corps keys: {'type': 'document', 'titre': 'Document  0  ALPHA', 'paragraphes': ['ALPHA Beta gamma delta; epsilon; zeta', 'alpha beta gamma delta EPSILON'], 'liste': ['gamma']}
all keys docs: {'paragraphes', 'liste', 'titre', 'type'}
event: {'type': 'demande', 'surface': 'jouer case:0', 'format': 'commande-console'}
all event keys: {'format', 'type', 'candidats', 'confirme', 'choix', 'surface'}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn '\"qualification\"' tools/interactions tools/tests/interactions | head -30 && echo === && grep -rn \"permissions_fournies\\|seuil_confiance\" tools/tests/interactions tools/interactions/parcours_interlingua.py | head -40", " … [66 caractères tronqués]`

  ```
tools/interactions/boucle_verification.py:355:            self._enregistrer("qualification", payload_rejeu,
tools/interactions/boucle_verification.py:552:        if isinstance(pq.get("qualification"), dict) and "jeton" in pq:
tools/interactions/boucle_verification.py:553:            verdict = pq["qualification"]
tools/interactions/boucle_verification.py:598:        r["qualification"] = {"acceptee": True,
tools/interactions/boucle_verification.py:1007:                          "qualification": _resume_qualification(v),
===
tools/tests/interactions/test_interlingua_proprietes.py:35:        "non scellés (confiance, seuil_confiance, capacite, permissions_fournies) ont "
[stderr]
grep: tools/tests/interactions/__pycache__/test_interlingua_proprietes.cpython-313.pyc: binary file matches
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,145p' tools/interactions/boucle_verification.py", "description": "Read helvers and fingerprint helpers in boucle_verification"}`

  ```
#!/usr/bin/env python3
"""boucle_verification.py — Chantier 6 : proposer → qualifier → exécuter → auditer → rejouer.

Formalise la barrière de sûreté : une proposition (symbolique ou « modèle natif » factice)
n'est **jamais** exécutée sans qualification acceptée, scellée par un jeton/empreinte de
qualification. Toute modification après qualification, toute proposition non qualifiée ou
refusée est rejetée par un refus nommé (`NON_QUALIFIEE`, `JETON_INVALIDE`,
`PROPOSITION_MODIFIEE`, `ACTION_INCONNUE`, `PARAMS_INVALIDE`, `HORS_DOMAINE`,
`PERMISSION_REFUSEE`, `PROPOSITION_INVALIDE`, `CONFIANCE_INSUFFISANTE`). L'exécution passe
par `Executeur` (I04) ; l'audit est une liste d'événements rejouables et empreintée.

Usage :
  python3 -m tools.interactions.boucle_verification --porte
  python3 -m tools.interactions.boucle_verification --mesure reports/interlingua-verification.json
  python3 -m tools.interactions.boucle_verification --demo
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import pathlib
import sys
import time
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.i
… [4002 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn '\"jeton\"\\|\\[.jeton.\\]' tools/tests/interactions tools/interactions/parcours_interlingua.py | grep -v __pycache__ | head -60", "description": "Find manual qualification dict construction in tests"}`

  ```
tools/tests/interactions/test_ui_exemples.py:39:        self.assertIn('id="jeton"', self.html)
tools/tests/interactions/test_ui_exemples.py:71:            for bid in ("exemple-markdown", "exemple-socle", "exemple-session", "jeton", "statut"):
tools/tests/interactions/test_comptes_magasin.py:50:        self.assertIn("jeton", admin)
tools/tests/interactions/test_comptes_magasin.py:51:        self.assertTrue(admin["jeton"])
tools/tests/interactions/test_comptes_magasin.py:52:        self.assertTrue(op["jeton"])
tools/tests/interactions/test_comptes_magasin.py:53:        self.assertTrue(lecteur["jeton"])
tools/tests/interactions/test_comptes_magasin.py:58:            self.assertNotIn("jeton", public)
tools/tests/interactions/test_comptes_magasin.py:63:        self.assertEqual(st.authentifier(lecteur["jeton"])["nom"], "claire")
tools/tests/interactions/test_comptes_magasin.py:64:        self.assertTrue(st.verifier_jeton(op["jeton"]))
tools/tests/interactions/test_comptes_magasin.py:69:        self.assertNotEqual(tour["jeton"], op["jeton"])
tools/tests/interactions/test_comptes_magasin.py:70:        self.assertFalse(st.verifier_jeton(op["jeton"]))
tools/tests/interactions/test_comptes_ma
… [5450 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"jeton\" tools/tests/interactions/test_boucle_verification.py tools/tests/interactions/test_interlingua_proprietes.py tools/tests/interactions/test_parcours_interlingua.py tools/tests/interactions/test_contrats_modules.py t … [133 caractères tronqués]`

  ```
tools/tests/interactions/test_boucle_verification.py:88:                self.assertIsNone(v.get("jeton"))
tools/tests/interactions/test_boucle_verification.py:98:            self.assertIsNone(v.get("jeton"))
tools/tests/interactions/test_boucle_verification.py:101:        # acceptée : jeton scellé, empreinte et capacité cohérentes
tools/tests/interactions/test_boucle_verification.py:106:        self.assertIsInstance(v.get("jeton"), str)
tools/tests/interactions/test_boucle_verification.py:107:        self.assertEqual(len(v["jeton"]), 64)
tools/tests/interactions/test_boucle_verification.py:133:        # proposition altérée après qualification (jeton valide conservé)
tools/tests/interactions/test_boucle_verification.py:140:        # jeton invalide
tools/tests/interactions/test_boucle_verification.py:142:        v_jet["jeton"] = "0" * 64
tools/tests/interactions/test_interlingua_proprietes.py:412:            self.assertIsInstance(q.get("jeton"), str)
tools/tests/interactions/test_interlingua_proprietes.py:434:            q_bad_jeton = copy.deepcopy(q); q_bad_jeton["jeton"] = "0" * 64
tools/tests/interactions/test_interlingua_proprietes.py:435:            self.refus_dict(lambda q_bad_
… [176 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n -E \"strip\\(|blanc|vide|utf-8|encode\\(\" tools/interactions/interlingua.py | head -60 && sed -n '150,220p' tools/interactions/panini_hub.py && grep -n \"def annoter\\|def patcher\\|_normalise_ajouts\" tools/interactions/pan … [80 caractères tronqués]`

  ```
64:    if not isinstance(valeur, str) or not valeur.strip():
67:        valeur.encode("utf-8")
83:            valeur.encode("utf-8")
122:                        f"dictionnaire : {cle} doit être une liste non vide")
143:                            "provenance : source non vide attendue")}
146:                             "provenance : date textuelle non vide attendue")
158:                    "annotation : source non vide attendue")
218:        return hashlib.sha256(texte.encode("utf-8")).hexdigest()
516:    if not isinstance(source, str) or not source.strip():
518:    if not isinstance(source, str) or not source.strip():
521:    if isinstance(prov_socle.get("date"), str) and prov_socle["date"].strip():
        if not isinstance(e, dict) or set(e) != CLES_ENTREE:
            raise _refus("INDEX_INVALIDE", f"entrée invalide : {oid}")
        attendu = _entree(_valide_objet(actuels[oid], socle))
        if canon_json(e) != canon_json(attendu):
            raise _refus("INDEX_INVALIDE", f"entrée incohérente avec le socle : {oid}")
    frais = construire_index(socle)
    if len(objets) != len(frais["objets"]):
        raise _refus("INDEX_INVALIDE", "index incomplet")
    for cle in ("pa
… [3209 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/interlingua.py", "offset": 55, "limit": 125}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/interlingua.py</path>
<type>file</type>
<content>
55:     return {
56:         "schema": SCHEMA_DICTIONNAIRE,
57:         "version": VERSION_DICTIONNAIRE,
58:         "types": list(TYPES_SEMANTIQUES),
59:         "roles": list(ROLES_ANNOTATION),
60:     }
61: 
62: 
63: def _texte(valeur: Any, code: str, message: str) -> str:
64:     if not isinstance(valeur, str) or not valeur.strip():
65:         raise Refus(code, message)
66:     try:
67:         valeur.encode("utf-8")
68:     except UnicodeEncodeError as exc:
69:         raise Refus(code, message + " (UTF-8 invalide)") from exc
70:     return valeur
71: 
72: 
73: def _valeur_neutre(valeur: Any, chemin: str = "corps", code: str = "CORPS_INVALIDE") -> Any:
74:     """Canonicalise une valeur neutre : clés triées, flottants finis, JSON strict."""
75:     if valeur is None or isinstance(valeur, bool) or isinstance(valeur, int):
76:         return valeur
77:     if isinstance(valeur, float):
78:         if not math.isfinite(valeur):
79:             raise Refus(code, f"flottant non fini interdit dans {chemin}")
80:         return valeur
81:     if isinstance(valeu
… [5117 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '345,430p' tools/interactions/panini_hub.py", "description": "Read annoter and patcher functions"}`

  ```
def annoter(socle: Any, id_: Any, annotation: Any) -> dict:
    """Ajoute une annotation hors empreinte sans toucher corps/id/sha/provenance."""
    socle = _valide_socle(socle)
    orig = _objectif(socle, id_)
    ajouts = _normalise_ajouts(annotation, "panini_hub.annoter")
    obj = copy.deepcopy(orig)
    ann = copy.deepcopy(obj.get("annotation") or {})
    recs = copy.deepcopy(_records(ann))
    existants = {canon_json(r) for r in recs}
    for a in ajouts:
        if canon_json(a) not in existants:
            recs.append(a)
            existants.add(canon_json(a))
    ann["annotations"] = recs
    obj["annotation"] = ann
    if obj.get("sha256") != orig.get("sha256") or obj.get("id") != orig.get("id"):
        raise _refus("HASH_INVALIDE", "annoter ne doit pas changer id/sha")
    _valide_objet(obj, socle)
    _poser(socle, obj)
    return _env(True, operation="annoter", id=obj["id"], version=obj.get("version", 1),
                version_dictionnaire=socle.version, objet=copy.deepcopy(obj))


def patcher(socle: Any, id_: Any, patch: Any) -> dict:
    """Patch de métadonnées (annotations/provenance) tracé, sans changer id/sha."""
    socle = _valide_socle(socle)
    orig = _o
… [2942 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn -E \"annoter\\(|annotations.*valeur|valeur.*\\\"\\\"\" tools/tests/ tools/interactions/ --include=*.py | grep -v __pycache__ | grep -E \"valeur.*\\\"\\\"|annoter\" | head -60", "description": "Search annotations with empty s … [13 caractères tronqués]`

  ```
tools/tests/linguistique/evaluer_gold.py:65:    acte = next((e.valeur for e in a.etiquettes if e.niveau == "pragmatique" and e.type == "acte"), "")
tools/tests/test_tagger_api.py:717:        """`--tagger auto TEXTE` ne doit pas avaler le texte comme une valeur de `--tagger`."""
tools/tests/interactions/test_format_csv.py:305:            r["surface"].replace("type,valeur\n", ""),
tools/tests/interactions/test_integration_formats_cli.py:61:    """Vrai si aucune valeur flottante n'apparaît dans la structure."""
tools/tests/interactions/test_fuzz_formats_nouveaux.py:115:    lignes = [rng.choice(["type,valeur", "type, valeur", "TYPE,VALEUR", ""])]
tools/tests/interactions/test_fuzz_formats_nouveaux.py:120:            valeur = '"' + t.replace('"', '""') + '"'
tools/tests/interactions/test_fuzz_formats_nouveaux.py:231:        'type,valeur\r\nTITRE,T\r\nPARAGRAPHE,"a,b"\r\nITEM,"c""d"\r\n',
tools/tests/interactions/test_fuzz_formats_nouveaux.py:235:        'type,valeur\nTITRE,"a""b"\n',
tools/tests/interactions/test_fuzz_formats_nouveaux.py:236:        'type,valeur\nTITRE,""\n',
tools/tests/interactions/test_fuzz_formats_nouveaux.py:263:        'type,valeur\nTITRE,""""\n',
tools/tests/inte
… [3834 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"MESURES\\|anomalies\" tools/interactions reports/rapport-interlingua-audit.md reports/interlingua-audit.json --include=*.py --include=*.md --include=*.json | grep -v __pycache__ | head -30", "description": "Check MESURES c … [10 caractères tronqués]`

  ```
reports/interlingua-audit.json:24:  "anomalies": [
  ```

### 🤖 Assistant

⏵ Application des corrections A1, A2 et A3 dans les trois modules

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "old_string": "import argparse\nimport json\nimport pathlib\nimport random\nimport sys\nimport time\nfrom typing import Any", "new_string": "import argparse\nimport json\nimport pathlib\nimport  … [88 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "old_string": "# --------------------------------------------------------------------------- 1. encodeur\n\ndef features_neutres(corps: dict) -> dict[str, int]:\n    \"\"\"Sac de mots du corps n … [2178 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "old_string": "def features_evenement(evenement: dict) -> dict[str, int]:\n    \"\"\"Features neutres du premier événement (surface ou candidats), sans type/label.\"\"\"\n    if \"surface\" in e … [631 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/panini_hub.py", "old_string": "def _normalise_ajouts(annotation: Any, source: str | None = None) -> list[dict]:\n    if isinstance(annotation, str):\n        bruts = [annotation]\n    elif isinstance(annotation, dict): … [3996 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/panini_hub.py has been updated successfully.
  ```

### 👤 Utilisateur

Agent e860c41f-001c-405e-9c7f-5fa3ae4d492b sent a message: 
Merci de finaliser vite : applique les 3 corrections ciblées (A1 features excluent label/type ; A2 jeton/qualification couvre confiance/capacite/permissions_fournies ; A3 rôle blanc refusé), adapte les tests d'audit et le rapport/JSON, lance les tests + porte, puis rends compte ≤6 lignes. Ne relis pas tout le fichier de tests, cible les tests A1/A2/A3.

### 🤖 Assistant

⏵ Correction A2 puis adaptation ciblée des tests d'audit

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py", "old_string": "def _empreinte_proposition(prop: dict) -> str:\n    return _sha({k: v for k, v in prop.items() if k != \"empreinte\"})", "new_string": "def _empreinte_proposition(prop: dict) ->  … [512 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py", "old_string": "                \"permissions_fournies\": list(perms_fourn or []), \"seuil_confiance\": seuil_eff,\n                \"trace\": trace}\n            self._enregistrer(\"qualificati … [536 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py", "old_string": "        self._qualifications[jeton] = {\n            \"proposition\": copy.deepcopy(prop_norm),\n            \"proposition_empreinte\": prop_emp,\n            \"permissions\": li … [1010 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py", "old_string": "        if isinstance(verdict.get(\"proposition\"), dict) and \\\n                _empreinte_proposition(verdict[\"proposition\"]) != \\\n                enregistree[\"propositio … [1199 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interlingua_proprietes.py", "old_string": "    \"anomalies\": [\n        \"features_evenement aplatit tout le dict en repli (sans surface) et dans les \"\n        \"candidats (clés label/type incluses) ; fea … [1214 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interlingua_proprietes.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interlingua_proprietes.py", "old_string": "        # caractérisation de la faiblesse : un rôle en blanc est accepté\n        rb = PH.annoter(s, oid, \"   \")\n        _cas()\n        self.assertTrue(rb[\"ok\ … [1022 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interlingua_proprietes.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interlingua_proprietes.py", "old_string": "            # modification de champs de la qualification\n            q_ok_false = copy.deepcopy(q); q_ok_false[\"acceptee\"] = False", "new_string": "            # … [906 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interlingua_proprietes.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interlingua_proprietes.py", "old_string": "        # caractérisation de la faiblesse : sans filtrage, le repli (sans\n        # surface) et les candidats aplatissent tout dict → label/type inclus.\n        f … [1519 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interlingua_proprietes.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Lancement des tests ciblés pour valider les corrections

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m unittest tools.tests.interactions.test_interlingua_proprietes tools.tests.interactions.test_modele_interlingua tools.tests.interactions.test_panini_hub tools.tests.interactions.test_boucle_verification tools.tests.interact … [170 caractères tronqués]`

  ```
..............................................
----------------------------------------------------------------------
Ran 46 tests in 2.957s

OK
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport time, unittest\nfrom tools.tests.interactions import test_interlingua_proprietes as T\nt0=time.perf_counter()\nsuite=unittest.defaultTestLoader.loadTestsFromModule(T)\nres=unittest.TextTestRunner(verbosity=0) … [236 caractères tronqués]`

  ```
MESURES {'cas': 856, 'refus': 541, 'anomalies': ['A1 corrigée : features_evenement et features_neutres filtrent récursivement les métadonnées label/classe/gold (et les types non neutres) sans aplatir le gold ; le type neutre document reste admis pour le corpus', 'A2 corrigée : la qualification porte une empreinte scellée (confiance, capacite, permissions_fournies, seuil_confiance, domaine, etc.) ; toute modification après qualification est refusée QUALIFICATION_INVALIDE', 'A3 corrigée : panini_hub._normalise_ajouts refuse un rôle/valeur blanc ou non UTF-8 par ANNOTATION_INVALIDE, sans mutation du socle']} tests 16 ok True t 0.481
[stderr]
----------------------------------------------------------------------
Ran 16 tests in 0.481s

OK
  ```

### 🤖 Assistant

⏵ Mise à jour du rapport et du JSON d'audit

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-audit.md", "old_string": "- `python3 -m unittest tools.tests.interactions.test_interlingua_proprietes -v` : **16 tests, OK**.\n- **693 cas** mesurés, **397 refus** nommés, **0 échec/erreur**, **≈0,41 s**.", "n … [193 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-audit.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-audit.md", "old_string": "## Anomalies (3 faiblesses, aucune correction appliquée)\n\n1. **A1 — `modele_interlingua.features_evenement` / `features_neutres` (moyenne)** :\n   `features_evenement({\"type\":\"re … [4591 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-audit.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/interlingua-audit.json", "old_string": "  \"resultats\": {\n    \"tests\": 16,\n    \"cas_mesures\": 693,\n    \"refus_mesures\": 397,\n    \"echecs\": 0,\n    \"erreurs\": 0,\n    \"temps_s\": 0.406,\n    \"ok\": true\n  },\n  \ … [6212 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/interlingua-audit.json has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/interlingua-audit.json", "old_string": "    \"Les tests caractérisent les faiblesses A1-A3 (assertions sur le comportement observé) : ils devront être inversés en non-régression si les modules sont corrigés.\"\n  ],", "new_string … [175 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/interlingua-audit.json has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/interlingua-audit.json", "old_string": "    \"La non-fuite de label est vérifiée sur le corpus jouet et les surfaces/candidats, pas sur un corpus externe.\",\n    \"L'absence de contournement de la qualification A2 repose sur une … [477 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/interlingua-audit.json has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def test_\" tools/tests/interactions/test_interlingua_proprietes.py | sed -n '10,30p' && git status --short | head -30", "description": "Verify test method name and git status"}`

  ```
466:    def test_audit_rejeu_deterministes(self):
495:    def test_entrees_aleatoires_et_tronquees_refus_nommes(self):
535:    def test_contrats_descripteurs_invalides(self):
590:    def test_determinisme_deux_fits(self):
609:    def test_aucune_feature_ne_contient_le_label(self):
650:    def test_refus_non_entraine_hors_domaine_et_fit_invalide(self):
681:    def test_json_strict(self):
 M reports/interlingua-audit.json
 M reports/rapport-interlingua-audit.md
 M tools/interactions/boucle_verification.py
 M tools/interactions/modele_interlingua.py
 M tools/interactions/panini_hub.py
 M tools/tests/interactions/test_interlingua_proprietes.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def test_\" tools/tests/interactions/test_interlingua_proprietes.py | head -20", "description": "List test method names"}`

  ```
110:    def test_canonicalisation_idempotente(self):
131:    def test_equivalents_reflexif_symetrique_transitif(self):
156:    def test_alteations_refus_ou_non_equivalence(self):
189:    def test_annotations_multiples_conservees(self):
217:    def test_entrees_invalides_refusees_sans_crash(self):
264:    def test_index_reconstruit_et_requetes_stables(self):
298:    def test_export_import_fidele_annotations_provenance(self):
326:    def test_dedup_et_invalides_sans_mutation(self):
389:    def test_boucle_qualification_obligatoire_et_cycle(self):
466:    def test_audit_rejeu_deterministes(self):
495:    def test_entrees_aleatoires_et_tronquees_refus_nommes(self):
535:    def test_contrats_descripteurs_invalides(self):
590:    def test_determinisme_deux_fits(self):
609:    def test_aucune_feature_ne_contient_le_label(self):
650:    def test_refus_non_entraine_hors_domaine_et_fit_invalide(self):
681:    def test_json_strict(self):
  ```

### 🤖 Assistant

⏵ Correction de la référence de test dans le rapport et lancement de la porte

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\nfor p in (\"reports/rapport-interlingua-audit.md\", \"reports/interlingua-audit.json\"):\n    f=pathlib.Path(p)\n    t=f.read_text(encoding=\"utf-8\")\n    t=t.replace(\"test_annotation_invalide_sans … [299 caractères tronqués]`

  ```
=== PORTE INTERLINGUA — CONFORMITÉ I-8 ===
[1/3] tests Interlingua (6 chantiers)
  ✅ tests Ran 65 tests (OK)
[2/3] vérifications de fond
  ✅ modules importables (6), formats 6, actions 12, capacités 3, interaction 1, équivalents+projection ok, 10 rapports JSON stricts
[3/3] contrôle négatif de la porte
  ✅ refus attendus levés (HASH_INCOHERENT, TYPE_INCONNU, ACTION_INCONNUE, FORMAT_ILLISIBLE)
✅ porte interlingua verte (6 chantiers, 65 tests, 4.26 s)
=== GIT STATUS ===
 M reports/interlingua-audit.json
 M reports/rapport-interlingua-audit.md
 M tools/interactions/boucle_verification.py
 M tools/interactions/modele_interlingua.py
 M tools/interactions/panini_hub.py
 M tools/tests/interactions/test_interlingua_proprietes.py
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "A-10 terminé (sans commit). A1: modele_interlingua filtre récursivement label/classe/type/gold avant aplatissement (features_evenement/features_neutres) ; seule exception type=\"document\" du corpus conservée pour ne pas casser test_mo … [837 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Compte rendu final A-10

- **A1** : `features_evenement`/`features_neutres` filtrent récursivement `label`/`classe`/`type`/`gold` (exception `type="document"` du corpus conservée pour `test_modele_interlingua`).
- **A2** : qualification scellée par `qualification_empreinte` (confiance, capacité, permissions, seuil, domaine, trace…) ; toute altération est refusée `QUALIFICATION_INVALIDE`/`PROPOSITION_MODIFIEE`.
- **A3** : `_normalise_ajouts` refuse rôle/valeur blanc ou non UTF-8 par `ANNOTATION_INVALIDE`, sans mutation du socle.
- **Tests/porte/temps** : 46 tests OK (16 propriétés, 856 cas, 541 refus, ≈0,48 s) ; `porte-interlingua.sh` verte (65 tests, 4,26 s).
- **Limites** : clés arbitraires/gold en texte libre non couverts, pas de test de concurrence A2, pas de normalisation Unicode/casse des rôles.
- **Fichiers** : les 3 modules, test des propriétés, rapport `.md` et `interlingua-audit.json` uniquement ; aucun commit, aucun autre rapport modifié.

