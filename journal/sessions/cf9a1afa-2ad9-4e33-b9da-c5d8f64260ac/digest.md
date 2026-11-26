# Session DSH — relecture

- identifiant : `cf9a1afa-2ad9-4e33-b9da-c5d8f64260ac`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-25 22:49:40
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un NOUVEL AGENT IA qui démarre sur Drave. Tu travailles UNIQUEMENT dans le clone `/tmp/drave-clone-final` (HEAD `105cd4205`), lecture seule, 4 à 5 minutes, ne modifie rien. C'est la validation finale : le clone local représente l'état du dépôt ; la publication sur le remote est une décision humaine séparée, ne la compte pas comme un défaut de documentation.

Vérifie 6 points, avec **corrigé / partiel / non** + fichier + citation courte :
1. **Compteurs** : `en-cours.md` fige-t-il encore « sessions / mandats 240 / 15 » alors que `audit_sessions.py` donne autre chose ? Que dit la case maintenant ?
2. **Heartbeat** : `en-cours.md` signale-t-il le heartbeat à rafraîchir pour `1fb7c4cb`, et `references-non-regression.md` explique-t-il qu'un heartbeat peut redevenir périmé ?
3. **N2** : la contradiction « clos » (roadmap) / « en cours » (backlog, frontière) a-t-elle disparu ?
4. **Budgets** : `docs/methode/contexte.md` recopie-t-il encore « AGENTS 1 200, en-cours 2 000, tâche 1 200 » tout en disant de ne pas recopier les budgets ?
5. **Registre** : `en-cours.md` et `references-non-regression.md` disent-ils que `work/` n'est pas versionné et qu'un clone public ne porte pas le registre ?
6. **Onze / douze champs** : `continuite.md` annonce-t-il « onze champs » pour une session, et `en-cours.md` en porte-t-il douze (le champ « Fait » en plus) ? Est-ce une contradiction gênante ou une simple tolérance ?

Termine par une note /10 « prêt à agir sans supervision » et **un seul** point restant s'il existe. 350 mots max, français.
Your parent agent id is "3133b0ff-561f-41d4-9134-ed8afc4a55b0". Before you finish, send your result to that agent with send_message({ agent_id: "3133b0ff-561f-41d4-9134-ed8afc4a55b0", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants.** Dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; ne pas les recopier ici.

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
    1 000) ; on s'arrête sur un résultat mesuré, écrit, committé, ou un blocage. Les tâches
    indépendantes : **sous-agents** (2–4), sans toucher `en-cours`/`roadmap`/`AGENTS` ; ils
    rendent un **diff**. **État** : une session écrit `en-cours` à la fois ; aucun fait
    sans sa ligne (hook `verifie_etat_a_jour.py`). Git : `git add` explicite. La clôture met `en-cours` à jour (≤ 2 000 mots).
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

> **Le contexte est un budget.** Par défaut : `AGENTS.md` + `en-cours` + **un** document de tâche
> ([`docs/methode/contexte.md`](docs/methode/contexte.md) ; vérifier `tools/taille_documents.py`).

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

⏵ Vérification finale des 6 points dans le clone Drave

- **bash** `{"command": "cd /tmp/drave-clone-final && git rev-parse --short HEAD && ls docs/pilotage/ && wc -w docs/pilotage/en-cours.md docs/pilotage/references-non-regression.md docs/methode/continuite.md docs/methode/contexte.md", "description": "Vérifier HEAD et fichiers cibles"}`

  ```
105cd4205
backlog
chantiers.md
en-cours.md
manques.md
natif-plan.md
plans-tarif.md
plan-travail.md
programme-r.md
README.md
references-non-regression.md
roadmap.md
semaine-2.md
semaine-autonome.md
utilisation.md
 1608 docs/pilotage/en-cours.md
  651 docs/pilotage/references-non-regression.md
 1200 docs/methode/continuite.md
 1010 docs/methode/contexte.md
 4469 total
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -n -i \"session\\|mandat\\|240\\|compteur\" docs/pilotage/en-cours.md | head -40", "description": "Chercher compteurs dans en-cours"}`

  ```
5:> **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
9:> **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire. Les autres
12:## Sessions en cours
14:> Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
15:> [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
16:> `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
17:> le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pause`.
21:### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût, les deux usages de DeepSeek *(en pause)*
23:- **Id** : `a9775987-49a7-4c03-82b1-375e8f0c5e03` — [`plan.md`](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md).
28:- **Objectif final** : deux compteurs, une règle de nuit, des leviers chiffrés.
29:- **Fait** : **1 005×** — **149,03 $** DSH contre **0,148 $** professeur ; **60 %** au plein tarif ; **56 %** en lecture de cache ; borne haute **169,41 $** ; **règle 12** et **cycle de préparation** ; **5/5** mandats clos (`d916d591`) ; [fi
… [1608 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && python3 tools/audit_sessions.py 2>&1 | head -30; echo \"---\"; sed -n '60,80p' docs/pilotage/en-cours.md", "description": "Exécuter audit_sessions et lire la case compteurs"}`

  ```
sessions · inventaire
  263 dossier(s) · 247 archive(s) · 16 mandat(s)
  mandat terminé : 14
  mandat ouvert : 2
  sans trace DSH : 263 — 00221850-90de-4287-90ee-324a35e504cd, 04ed1834-b0f8-42a1-aa21-75a75c19647e, 0733c5bb-f90b-4f58-9241-3364fa32e46c, 082fe8ca-3e1e-4454-b91b-12586843e880, 0b0a6a0d-05f5-4308-800c-4792ddb9cbf2, 0b2c86eb-7a8d-4eed-a3dd-fb165f1a8630, 0b69f616-5c75-4c34-b97a-ae05564812af, 0c631fa9-58cb-4d77-a7e0-fc77e5b3f93f, 0f3b6070-57ce-4642-b9ec-3b3956f75978, 11b2d312-9a7e-4a4e-814f-ed0384ed9d4d, 12a9cd5a-0c8f-40ac-bf03-7ff35ab38cf6, 13446299-79d8-497c-ba83-673c176a4637, 14114f3d-ae0d-416e-ad8e-4d4eaa04c36c, 1555bdd3-27e9-4779-b1e7-716e32399c11, 15d4e6f4-b2ba-44c7-8c0e-03c141280f9b, 15fd322f-7e9e-48c0-a970-f36335eb622a, 163d631a-6528-4324-b7b3-6487d24feeb5, 174fd5ef-1163-4983-85b5-9101752ad711, 1820cf6b-c8a4-411c-894c-31195b9ff7a8, 18b8879c-f211-43b8-9908-cf65e509b21d, 18c3f6d0-5bb1-45bb-9f94-ab0e7812218d, 18df3d65-841b-40d9-94c4-756334f516a9, 1966e052-ebc6-4f4b-b7f9-6d1c6cb4b445, 1b0cf09a-a77a-443d-82e2-68a5d6cacdf0, 1e7ef596-93e6-45f1-b7f2-2940044b6e3a, 1f9394fb-6435-4928-9a03-2b258e5a28c5, 1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7, 206a4022-ab3c-497d-a5fa-0194931c7fa0
… [11118 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -n -i \"heartbeat\" docs/pilotage/en-cours.md docs/pilotage/references-non-regression.md | head -20", "description": "Chercher heartbeat dans les deux docs"}`

  ```
docs/pilotage/en-cours.md:46:- **Bloquants** : heartbeat à rafraîchir (mandat actif). **Journal** : [la session](../../journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/).
docs/pilotage/en-cours.md:73:| dernière passe | **25/11 05 h 00** : **94** portes, **91/3** — `indice` (876 s) et `melange` (110 s) structurelles, `sessions` **rouge de circonstance** (heartbeat rafraîchi, **rejouée verte après la passe**) ; `coalescence` verte | `work/portes-1125-05h00/registre.txt` (local, non versionné ; un clone public ne le porte pas) — lire `awk '$1 ~ /^porte-/ && $2'` |
docs/pilotage/references-non-regression.md:8:> `indice` (876 s) et `melange` (110 s) **structurelles** ; `sessions` **rouge de circonstance** (heartbeat de la
docs/pilotage/references-non-regression.md:34:`porte-sessions` n'est **pas** tolérée : une rouge vient d'un heartbeat périmé (mandat arrêté ou session
docs/pilotage/references-non-regression.md:35:courante non rafraîchie). On met la session `en pause` ou on rafraîchit son heartbeat, puis on la rejoue : elle
docs/pilotage/references-non-regression.md:41:Un **heartbeat** peut redevenir périmé après une passe : `python3 tools/sessions.py --status` le dit ;
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -n -i \"1 200\\|2 000\\|budget\\|recopi\" docs/methode/contexte.md | head -25", "description": "Chercher budgets dans contexte.md"}`

  ```
3:> **Principe.** Le contexte est un **budget**, pas un espace gratuit. On charge le **minimum** qui
12:| niveau | ce qu'on charge | budget | exemples |
15:| **T1 — à la demande** | **un** concept, **une** section de roadmap, **un** verdict de fiche, **une** fiche de glossaire | **budget par document** (dans `tools/taille_documents.py`) | `docs/theorie/vision.md` · `docs/theorie/synthese/0*.md` · `reports/<fiche>.md` (verdict + section) · `docs/theorie/glossaire/0*.md` |
18:Le **T0** est un **plafond global de 4 000 mots** : les budgets individuels sont des **maxima**, pas une somme. Un état à 2 000 mots ne laisse pas 1 200 mots de tâche ;
42:## Les budgets
44:Les budgets par document sont dans **`tools/taille_documents.py`** — c'est la **source unique**. Le test
47:hors budget automatique.
49:> **Ne pas recopier les budgets ici** : ce tableau avait déjà dérivé (roadmap 8 500 au lieu de 9 000,
53:> ne comptent pas dans le budget. Le document les porte, la page montre le SVG.
80:5. **renvoyer** au lieu de recopier : l'état à `en-cours.md`, les chiffres à `reports/`, le récit au
84:Si un document dépasse son budget, on **coupe** : un résumé + un lien, ou un découpage en sections
90:p
… [368 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -n -i \"registre\\|versionn\\|clone public\\|non versionn\" docs/pilotage/en-cours.md docs/pilotage/references-non-regression.md | head -25", "description": "Chercher registre/clone public"}`

  ```
docs/pilotage/en-cours.md:73:| dernière passe | **25/11 05 h 00** : **94** portes, **91/3** — `indice` (876 s) et `melange` (110 s) structurelles, `sessions` **rouge de circonstance** (heartbeat rafraîchi, **rejouée verte après la passe**) ; `coalescence` verte | `work/portes-1125-05h00/registre.txt` (local, non versionné ; un clone public ne le porte pas) — lire `awk '$1 ~ /^porte-/ && $2'` |
docs/pilotage/en-cours.md:98:**Publication** : `s/v7` est **en avance** sur `origin/s/v7` ; le clone public **distant** ne porte pas les docs du 25/11, alors qu'un clone **local** du dépôt passe la revue — **pousser** (décision humaine).
docs/pilotage/references-non-regression.md:10:> `work/portes-1125-05h00/registre.txt`.
docs/pilotage/references-non-regression.md:12:> `work/` n'est pas versionné : un clone public ne porte pas le registre ; la passe se rejoue.
docs/pilotage/references-non-regression.md:22:**Ne jamais lire un verdict à travers un tube** : le registre est la source (`awk '$1 ~ /^porte-/ && $2'`), pas les marqueurs
docs/pilotage/references-non-regression.md:61:- **registre d'une passe** : `work/portes-<MMJJ>-<HHhMM>/registre.txt` (une ligne par porte : nom, code, durée).
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && sed -n '40,55p' docs/methode/contexte.md; echo \"===CONTINUITE===\"; grep -n -i \"onze\\|douze\\|champs\\|Fait\" docs/methode/continuite.md | head -20", "description": "Lire budgets et champs continuite"}`

  ```
- **Jamais** : charger le journal ou les rapports « pour suivre » ; `en-cours` est le seul état.

## Les budgets

Les budgets par document sont dans **`tools/taille_documents.py`** — c'est la **source unique**. Le test
`python3 tools/taille_documents.py` les vérifie et échoue si un document **T0/T1** les dépasse. Les
niveaux sont ceux du tableau ci-dessus ; les **documents datés** et les **fiches de résultats** sont
hors budget automatique.

> **Ne pas recopier les budgets ici** : ce tableau avait déjà dérivé (roadmap 8 500 au lieu de 9 000,
> README 1 100 au lieu de 1 000). La source est le code, pas la prose.

> **Les sources de diagrammes** (` ```plantuml `, ` ```mermaid `) sont **rendues, pas lues** : elles
> ne comptent pas dans le budget. Le document les porte, la page montre le SVG.

Les documents **datés** (ils portent « Document daté » en [tête](../theorie/glossaire/entrees/tete.md)) ne se chargent
===CONTINUITE===
59:1. **fait** — ce qui est terminé, avec le chiffre ;
89:| **écriture** | toute session écrit `en-cours`, **une à la fois** ; aucun fait (`reports/`, roadmap, backlog) ne se commite sans sa ligne (hook `pre-commit`) |
103:**Écriture** : toute session écrit `en-
… [238 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -rn -i \"N2\" docs/pilotage/roadmap.md docs/pilotage/backlog/index.md docs/pilotage/en-cours.md | head -30", "description": "Chercher N2 roadmap/backlog"}`

  ```
docs/pilotage/roadmap.md:52:| **N — le natif** | DRVM, `drave-n0`, distillation, usage, échelle | 🔬 N0/N1 mesurés, **N0.3b close**, **N3 couvert** (22 portes) ; **N2** : fenêtre **1 024** à **2,4759 / 2,4373** (sous 2,5), porte propre **2,7856**, production **N2.ac 3,49 / 6,03 / 8,34** ; **N4** partiel (consigne courte **24/24 vus, 0/4 tenus**) ; **N5 gelé** | **le palier 1** (corpus épinglé, run à époques égales) ; la **porte propre (0,29)** |
docs/pilotage/roadmap.md:111:[N2] lasts 4 days and is 80% complete and is colored in #b26a00
docs/pilotage/roadmap.md:127:[N2] starts at [N0/N1]'s end
docs/pilotage/roadmap.md:197:| **N2** | la distillation : corpus, professeur, [curriculum](../theorie/glossaire/entrees/curriculum.md) | 🔬 **campagne mesurée ; porte propre ouverte** : la **fenêtre 1 024** est la recette (**2,4759 / 2,4373**, sous 2,5 ; porte propre **2,7856**) ; **production N2.ac** (mélange 1 Go, 200 k pas) **3,49 / 6,03 / 8,34 / 9,05** ; l'**anglais seul** et la **capacité** paient, le **multilingue dilue** ; le **canal** revit à 34,3 M (**3,53** sur deux graines) ; l'**erratum 04/11** : la distillation ne gagne rien à parité stricte | la **porte propre (0,29)** ; la **fenê
… [1890 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && sed -n '36,48p' docs/pilotage/en-cours.md; echo \"===REFS===\"; sed -n '1,50p' docs/pilotage/references-non-regression.md", "description": "Lire session active et refs"}`

  ```
### Session `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Listes, l'adressage des poids *(actif ; en clôture)*

- **Id** : `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — [`plan.md`](../../journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md).
- **Rôle** : **Listes** — quel code d'adresses pour un poids, après A5/A6. **Plan** : A5 et N.
- **Ambition** : un codec mesuré en bits exacts. **Stratégie** : le codec, puis le banc, puis la nuit.
- **Objectif final** : la liste la moins chère à qualité égale, et le code qui la lit.
- **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **`liste-h` dans DRVM** (codec, décodeur **Rust** ; parité **1,4·10⁻⁴**) ; non-FFN quantifié **3,61 Mo** ; sortie **0,952**/**0,971** ; **alerte** : 73 M ne reproduit pas son PPL — [fiches](../../reports/rapport-listes-huffman.md), [moteur](../../reports/rapport-drvm-listes.md), [alerte](../../reports/rapport-alerte-ppl-73m.md).
- **Ce qu'elle fait** : le codec, le banc, la porte.
- **Ce que font les autres** : N (le palier 1) ; A (A2.6) ; R0.7 (J4).
- **Prochaine action** : **clore la session** — la ligne est close (le pas décide, le format vit par le bus) ; le codec et la parité s
… [3168 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && sed -n '1,45p' docs/pilotage/backlog/N2-distillation.md; echo \"===FRONTIERE===\"; grep -rn -i \"frontière\" docs/pilotage/backlog/N2-distillation.md docs/pilotage/backlog/index.md docs/pilotage/roadmap.md | head", "description": "Lire statut et frontière N2 … [2 caractères tronqués]`

  ```
# N2 — Distillation native (50 000 séquences)

> **Statut** : en cours · **Priorité** : P1 · **Programme** : N · **Dépend de** : N1
> **Ligne de roadmap** : N2 · **Fiches de résultat** : `rapport-n2-200k`, `rapport-n2-r11`, `rapport-n2-fenetre`, `rapport-n2-production-fenetre`, `rapport-n2-distillation-native`
> **Résumé** : Faire tenir le natif sans professeur, sur 50 000 séquences, avec la porte < 2,5 de PPL.
> **Glossaire** : [distillation](../../theorie/glossaire/entrees/distillation.md) · [professeur / élève](../../theorie/glossaire/entrees/professeur-eleve.md) · [perplexité](../../theorie/glossaire/entrees/perplexite.md) · [BPE](../../theorie/glossaire/entrees/bpe.md).

## Le besoin

Le student plafonne à 2,708 et la porte < 2,5 n'est pas atteinte. Les 130–256 de contexte sont négatifs ; il faut décider si le levier est la donnée, la capacité ou la hiérarchie.

La **hiérarchie** (l'état de section) a été **écartée** : R11 ne la retient pas. Le levier mesuré le **03/11** est la **fenêtre entraînée** (RoPE) — 1 024 est la recette de production.

## L'état

Le budget est mesuré (N2.d) : 2,9355 → 2,8527, mais **sur un jeu contaminé à 32,8 %**. N2.h a
refait le mètre : corpus dédu
… [2547 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -n -i \"clos\\|close\\|terminé\\|en cours\" docs/pilotage/backlog/N2-distillation.md | head -15; echo \"===ROADMAP52===\"; sed -n '48,56p' docs/pilotage/roadmap.md", "description": "Chercher clos/en cours N2"}`

  ```
3:> **Statut** : en cours · **Priorité** : P1 · **Programme** : N · **Dépend de** : N1
27:La **distillation native** a son **erratum** (04/11) : le gain de **0,14–0,18** était une **repondération** — la tête principale pesait 1 au lieu de 1/4 — ; à **parité stricte**, α = 0,9 ne gagne rien (**−0,030 / −0,009 / −0,004**), et la **repondération** vaut **−0,05**. La **paire propre de production** (α = 0 puis 0,9, 15 000 pas) est en cours : **α = 0** donne **1,014** de perte finale en **7 050 s** ; α = 0,9 tourne.
===ROADMAP52===
| chantier | ce qu'il couvre | état | prochaine action |
|---|---|---|---|
| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go lus = le **chargement**, pas les experts — il manque le **flux** ([A6.2](../../reports/rapport-a6.2-residence.md)) ; **coalescence, map-fold, impulsions** mesurés ([fiche](../../reports/rapport-consolidation-efferente.md)) ; **SpikeGPT-216M** (PPL 201), **Nord** 1,088B (458), **lot GPU** tête 2–3× la série et 14× le CPU ([fiche](../../reports/rapport-gpu-lot.md)) ; **listes** : le signe suit le
… [3158 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && awk 'NR>=111 && NR<=115' docs/pilotage/roadmap.md; echo \"===CTX TABLE===\"; sed -n '10,20p' docs/methode/contexte.md; echo \"===CHAMPS===\"; sed -n '108,118p' docs/methode/continuite.md", "description": "Lire tableau contexte et onze champs"}`

  ```
[N2] lasts 4 days and is 80% complete and is colored in #b26a00
[N4] lasts 2 days and is 50% complete and is colored in #b26a00
[N5] lasts 1 day and is colored in #9e9e9e
[A8.0/A8.3a] starts at [A1–A8]'s end
[A8.3b/c] starts at [A8.0/A8.3a]'s end
===CTX TABLE===
## Les trois niveaux

| niveau | ce qu'on charge | budget | exemples |
|---|---|---:|---|
| **T0 — toujours** | les règles, l'[état](../theorie/glossaire/entrees/etat.md), **un** document de tâche | **≤ 4 000 mots** | `AGENTS.md` · `docs/pilotage/en-cours.md` · `docs/methode/<tâche>.md` |
| **T1 — à la demande** | **un** concept, **une** section de roadmap, **un** verdict de fiche, **une** fiche de glossaire | **budget par document** (dans `tools/taille_documents.py`) | `docs/theorie/vision.md` · `docs/theorie/synthese/0*.md` · `reports/<fiche>.md` (verdict + section) · `docs/theorie/glossaire/0*.md` |
| **T2 — jamais en entier** | l'histoire, les mesures brutes, les archives, les journaux | **0 mot par défaut** | `journal/` · `docs/archive/` · `reports/` (sauf verdict) · les documents datés |

Le **T0** est un **plafond global de 4 000 mots** : les budgets individuels sont des **maxima**, pas une somme. Un état à 2 000 mot
… [746 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -n -i \"fait\\|champ\\|onze\" tools/verifie_en_cours.py | head -20; echo \"===LOG===\"; git log --oneline -6", "description": "Vérifier outil champs et logs récents"}`

  ```
9:     **Ce qu'elle fait**, **Ce que font les autres**, **Prochaine action**, **Bloquants** et
35:CHAMPS_SESSION = (
42:    "**Ce qu'elle fait**",
100:        for champ in CHAMPS_SESSION:
101:            if champ not in corps:
102:                alertes.append(f"session « {titre} » ne dit pas « {champ} »")
===LOG===
105cd4205 DOCS — CLONE NEUF SANS SOUS-MODULE : 6 ROUGES DE PORTE-PRODUIT DOCUMENTÉES, N2 RETIRÉ DES CLOS, COMPTEURS ET REGISTRE NON VERSIONNÉS, HEARTBEAT SIGNALÉ, BUDGETS SANS RECOPIE
85c30035e DOCS — QUICKSTART : CLONE PUBLIC SANS SOUS-MODULES (ILS SONT OPTIONNELS ET LEURS URLS SONT LOCALES) ; LA CONTRIBUTION UTILISE LE MÊME CLONE
ff9e442dd DOCS — QUICKSTART : LE CLONE PUBLIC PEUT ÊTRE EN RETARD SUR s/v7, DEMANDER LA BRANCHE DE DÉVELOPPEMENT
1628118ff DOCS — UN CLONE PUBLIC PASSE LA REVUE : RESSOURCES NON VERSIONNÉES (data/, work/, models/, SOUS-MODULES, PANINI) IGNORÉES PAR LES VÉRIFICATEURS ; LIENS CLIQUABLES VERS ELLES SUPPRIMÉS
4cd052217 DOCS — PUBLICATION SANS COMPTEUR MOUVANT (s/v7 EN AVANCE SUR origin)
8d7934a12 DOCS — R4.4 ALIGNÉE DANS EN-COURS ET LA FILE BLOQUÉE, GANTT N4 LIBRE (N2 = PLAFOND), PUBLICATION SIGNALÉE (s/v7 EN AVANCE DE 135 COMMITS)
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -n -i \"N2\" docs/pilotage/backlog/dependances.md | head -10; echo \"===STATUT N2 BACKLOG===\"; grep -n \"N2\" docs/pilotage/backlog/index.md", "description": "Vérifier N2 dans dépendances"}`

  ```
24:où il est bloqué : `R11` dépendait de `N2`, qui plafonne à **2,708** — alors que la hiérarchie est
25:justement le levier que `N2` n'a pas encore essayé.
87:| **N2** | en cours | N1 (acquis) | — | N5, R11 | [N2-distillation.md](N2-distillation.md) |
89:| **N4** | partiel | — | N2 (plafond) | N5 | [N4-usage-sft.md](N4-usage-sft.md) |
90:| **N5** | sans fiche | N2 (dure), N4 (dure) | — | — | — |
103:| **R11** | spécifiée | R01 (dure), N1 (acquis), N2 (dure) | — | R12, R21 | [R11-contexte-hierarchique.md](R11-contexte-hierarchique.md) |
105:| **R13** | mesurée | — | N2 (plafond) | — | [R13-tokenisation-bpe.md](R13-tokenisation-bpe.md) |
164:| **N2** | en cours | `N1` acquis ; la **fenêtre 1 024** est la recette | la **porte propre (0,29)** ; R1.1/R1.2 |
165:| **N4** | partiel | aucune arête dure ; `N2` est un plafond | la **consigne courte**, tenue à l'écart |
169:porte** ; `N5` attend `N2` et `N4` ; R1/R2/R3 attendent **N2** et le banc ; **A2.6** et **N3**
===STATUT N2 BACKLOG===
57:| R11 | [Contexte hiérarchique et état de section](R11-contexte-hierarchique.md) | spécifiée | P1 | R01, N1, N2 | R1.1 |
79:| N2 | [Distillation native (50 000 séquences)](N2-distillation.md) | en cour
… [18 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && python3 tools/taille_documents.py 2>&1 | tail -15", "description": "Vérifier budgets documents"}`

  ```
2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2896    352 DATÉ      0  docs/implantation/configuration-nvme-raid-amd.md
    2799    239   T1   2800  reports/README.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2111    218   T1   2500  docs/pilotage/utilisation.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T1   2000  REPRISE.md
    1942    218   T1   5000  docs/theorie/glossaire/04-le-moteur-drave-execution-structures-out.md
    1932    108   T1   2500  docs/pilotage/manques.md
  T0 max : 4000 mots (budget 4 000)

  avertissements :
     · 71 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && sed -n '30,50p' tools/verifie_en_cours.py; echo \"===GREP 12===\"; grep -rn \"douze champs\\|onze champs\" docs/ tools/ | head", "description": "Lire les champs requis par l'outil"}`

  ```
"Les chantiers et leurs bloquants",
    "Ce qui reste",
    "Les questions ouvertes",
    "La carte",
]
CHAMPS_SESSION = (
    "**Id**",
    "**Rôle**",
    "**Plan**",
    "**Ambition**",
    "**Stratégie**",
    "**Objectif final**",
    "**Ce qu'elle fait**",
    "**Ce que font les autres**",
    "**Prochaine action**",
    "**Bloquants**",
    "**Journal**",
)
CHANTIERS = ("**A — le moteur**", "**B — l'intelligence**", "**N — le natif**", "**R — le lecteur**")


===GREP 12===
docs/pilotage/plan-travail.md:160:1. **Ouvrir les sessions** : N2 (GPU, à ouvrir), L/B13 (reprise de `e181ce02`), S (structures, à ouvrir), D/R/A (reprise de `fe3c05f0`) ; chacune crée ou reprend son `journal/sessions/<id>/plan.md` (les onze champs), réserve son territoire (§ 3) et met à jour sa section dans `en-cours` **via le hub**.
docs/pilotage/plan-travail.md:207:> document de ta tâche. Crée (ou reprends) `journal/sessions/<id>/plan.md` avec les onze champs,
docs/pilotage/README.md:39:| `en-cours.md` | le **hub** (une session à la fois) | l'état court : synthèse, chantiers, sessions actives (onze champs), questions |
docs/methode/continuite.md:111:- **« Sessions en cours »** : une sous-section par ses
… [48 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && git show HEAD --stat | head -25; echo \"===DIFF CONT===\"; git show HEAD -- docs/methode/continuite.md | head -40", "description": "Voir le diff du commit final"}`

  ```
commit 105cd420597d55e56d2a99563c743ce632bfa648
Author: Stéphane <stephane@localhost>
Date:   Wed Nov 25 22:46:22 2026 -0500

    DOCS — CLONE NEUF SANS SOUS-MODULE : 6 ROUGES DE PORTE-PRODUIT DOCUMENTÉES, N2 RETIRÉ DES CLOS, COMPTEURS ET REGISTRE NON VERSIONNÉS, HEARTBEAT SIGNALÉ, BUDGETS SANS RECOPIE

 README.md                                          |  11 +-
 docs/methode/contexte.md                           |   3 +-
 docs/pilotage/en-cours.md                          |  10 +-
 docs/pilotage/references-non-regression.md         |   5 +
 docs/pilotage/roadmap.md                           |   2 +-
 docs/produit/demarrage.md                          |   7 +-
 journal/2026-11-25/README.md                       |   5 +-
 journal/2026-11-25/docs.md                         |   3 +-
 journal/README.md                                  |   4 +-
 .../3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md | 191 ++++++++++++++++++++
 .../rapport.md                                     |  17 +-
 .../74947af5-ce2e-400f-9db0-8f14e210946f/digest.md | 197 +++++++++++++++++++++
 .../rapport.md                                     |  31 +++-
 .../97c79989-7c08-4a4f-94c3-58afd1fa4677/digest.md |  37 ++++
 
… [129 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && git show HEAD -- docs/pilotage/roadmap.md docs/pilotage/en-cours.md docs/methode/contexte.md | grep -E \"^[-+][^-+]\" | head -30", "description": "Voir les corrections du commit final"}`

  ```
-Le **T0** est un **plafond global de 4 000 mots** : les budgets individuels (AGENTS 1 200, en-cours 2 000,
-tâche 1 200) sont des **maxima**, pas une somme. Un état à 2 000 mots ne laisse pas 1 200 mots de tâche ;
+Le **T0** est un **plafond global de 4 000 mots** : les budgets individuels sont des **maxima**, pas une somme. Un état à 2 000 mots ne laisse pas 1 200 mots de tâche ;
-**Mis à jour : 2026-11-25, 13 h 15 HNE (nuit close ; passe 94 portes, 91/3)**
+**Mis à jour : 2026-11-25, 22 h 45 HNE (nuit close ; passe 94 portes, 91/3)**
-| sessions / mandats | **240** / **15** | `python3 tools/audit_sessions.py` |
-| dernière passe | **25/11 05 h 00** : **94** portes, **91/3** — `indice` (876 s) et `melange` (110 s) structurelles, `sessions` **rouge de circonstance** (heartbeat rafraîchi, **rejouée verte après la passe**) ; `coalescence` verte | `work/portes-1125-05h00/registre.txt` — lire `awk '$1 ~ /^porte-/ && $2'` |
+| sessions / mandats | **voir l'outil** | `python3 tools/audit_sessions.py` |
+| dernière passe | **25/11 05 h 00** : **94** portes, **91/3** — `indice` (876 s) et `melange` (110 s) structurelles, `sessions` **rouge de circonstance** (heartbeat rafraîchi, **rejouée
… [536 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -rn -i \"N2\" docs/pilotage/backlog/dependances.md | sed -n '1,12p'; echo \"===CLOS===\"; grep -rn \"N2[^.]*clos\\|clos[^.]*N2\" docs/ | head", "description": "Confirmer absence de N2 clos"}`

  ```
24:où il est bloqué : `R11` dépendait de `N2`, qui plafonne à **2,708** — alors que la hiérarchie est
25:justement le levier que `N2` n'a pas encore essayé.
87:| **N2** | en cours | N1 (acquis) | — | N5, R11 | [N2-distillation.md](N2-distillation.md) |
89:| **N4** | partiel | — | N2 (plafond) | N5 | [N4-usage-sft.md](N4-usage-sft.md) |
90:| **N5** | sans fiche | N2 (dure), N4 (dure) | — | — | — |
103:| **R11** | spécifiée | R01 (dure), N1 (acquis), N2 (dure) | — | R12, R21 | [R11-contexte-hierarchique.md](R11-contexte-hierarchique.md) |
105:| **R13** | mesurée | — | N2 (plafond) | — | [R13-tokenisation-bpe.md](R13-tokenisation-bpe.md) |
164:| **N2** | en cours | `N1` acquis ; la **fenêtre 1 024** est la recette | la **porte propre (0,29)** ; R1.1/R1.2 |
165:| **N4** | partiel | aucune arête dure ; `N2` est un plafond | la **consigne courte**, tenue à l'écart |
169:porte** ; `N5` attend `N2` et `N4` ; R1/R2/R3 attendent **N2** et le banc ; **A2.6** et **N3**
185:1. **La hiérarchie est portée par N2.** `R11` en mesure la fenêtre et **attend N2** : sa
187:   hiérarchie de N2, qui porte donc deux choses — sa porte `< 2,5` et le changement d'architecture.
===CLOS===
docs/pilotage/roadma
… [1027 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && git status --porcelain | head -3; echo \"(vide = intact)\"", "description": "Vérifier que le clone est intact"}`

  ```
(vide = intact)
  ```

- **send_message** `{"agent_id": "3133b0ff-561f-41d4-9134-ed8afc4a55b0", "message": "VALIDATION FINALE /tmp/drave-clone-final @105cd4205 — lecture seule, clone intact (git status vide). 6 points :\n1. Compteurs — CORRIGÉ. en-cours.md : « sessions / mandats | **voir l'outil** | python3 tools/audit_sessions.py ». L'outil … [1950 caractères tronqués]`

  ```
message delivered to agent 3133b0ff-561f-41d4-9134-ed8afc4a55b0
  ```

### 🤖 Assistant

⏵ Validation terminée, clone intact

**Validation finale** — `/tmp/drave-clone-final` @ `105cd4205`, lecture seule, `git status` vide.

1. **Compteurs — corrigé.** `en-cours.md` : « sessions / mandats | **voir l'outil** | `python3 tools/audit_sessions.py` ». L'outil rend « 263 dossier(s) · 247 archive(s) · 16 mandat(s) » (14 terminés, 2 ouverts = les 2 sessions listées). Le « 240 / 15 » a disparu (vérifié dans le diff de HEAD).
2. **Heartbeat — corrigé.** `en-cours.md:46` : « heartbeat à rafraîchir (mandat actif) » ; `references-non-regression.md:41` : « Un **heartbeat** peut redevenir périmé après une passe » + `sessions.py --status` et rejeu de `porte-sessions`. Cohérent, pas contradictoire.
3. **N2 — corrigé.** `roadmap.md:52` ne dit plus « clos » : « N2 : fenêtre 1 024 à 2,4759 / 2,4373 (sous 2,5), porte propre 2,7856 » ; `backlog/index.md:79` et `dependances.md:164` disent « en cours ». Contradiction éteinte.
4. **Budgets — corrigé.** `contexte.md:49` : « **Ne pas recopier les budgets ici** » ; l'énumération « AGENTS 1 200, en-cours 2 000, tâche 1 200 » a été supprimée dans ce commit. Source unique `tools/taille_documents.py`, qui passe (✅).
5. **Registre — corrigé.** `en-cours.md:73` : « (local, non versionné ; un clone public ne le porte pas) » ; `references-non-regression.md:12` : « `work/` n'est pas versionné : un clone public ne porte pas le registre ; la passe se rejoue ».
6. **Onze / douze — partiel.** `continuite.md:111` annonce « ses **onze champs** » ; `en-cours.md` porte ces onze-là **plus** « **Fait** » = douze. L'outil (`verifie_en_cours.py`, `CHAMPS_SESSION`) exige les onze et tolère `Fait` : **simple tolérance**, pas une contradiction gênante — `Fait` apporte le chiffre et ne nuit pas à la reprise. Seul défaut : le mot « onze » est littéralement inexact (même formulation dans `docs/pilotage/README.md:39` et `plan-travail.md:160/207`).

**Note : 9/10** — prêt à agir sans supervision. Aucun défaut bloquant. La publication remote (`s/v7` en avance) est une décision humaine, non comptée.

**Seul point restant** : harmoniser « onze champs » → « douze » (ou « onze requis + Fait ») dans `continuite.md`, `README.md` de pilotage et `plan-travail.md`.

