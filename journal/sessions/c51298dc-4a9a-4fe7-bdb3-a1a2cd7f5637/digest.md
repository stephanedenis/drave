# Session DSH — relecture

- identifiant : `c51298dc-4a9a-4fe7-bdb3-a1a2cd7f5637`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-01 15:03:51
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du projet Drave. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Français, ton sobre, chiffres mesurés, négatifs écrits. Ne committe pas ; ne touche pas docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/. Écris uniquement dans reports/ et work/.

MISSION : **décider, avec les données, le seuil des textes courts de la campagne OCR** — et mesurer ce que le seuil coûte ou rapporte.

CONTEXTE : la campagne OCR (`reports/rapport-ocr-campagne.md`, `reports/ocr-campagne-etat.json`, `tools/etat_ocr.py`) a fini **1 232/1 232** : **285 succès** (23,1 %), **947 erreurs** nommées — **646** « pages au texte < 50 caractères », **210** « sans pages », **91** « pages minuscules ». Les 285 RSN sont dans `work/dossier-vivant/rsn-ocr/`, l'index `work/dossier-vivant/ocr-index.jsonl`. La question ouverte (en-cours, « Campagne OCR — FINIE ») : **décider le seuil des textes courts** (les pages au texte < 50 car. sont-elles des scans utiles ou du bruit ?).

À FAIRE :
1. Analyse `ocr-campagne-etat.json` et `ocr-index.jsonl` : la distribution des succès par nombre de pages/texte extrait ; pour les 646 « < 50 car. », combien de pages, quel texte, quelle langue, quel type de document (titre/chemin) ? Y a-t-il des documents **utiles** dans ce lot (des pages de garde, des planches, des tableaux) ?
2. Propose **2 ou 3 seuils** (par ex. 50, 100, 200 caractères) avec, pour chacun, le **nombre de documents récupérés**, le **coût** (temps OCR estimé à partir du débit mesuré de la campagne) et la **valeur** (ces textes sont-ils cherchables/signables ?). Choisis **un** seuil recommandé et dis pourquoi.
3. Mesure un **échantillon** : pour 10 documents du lot « < 50 car. » (si les sources existent encore dans la bibliothèque), regarde le texte réel (re-OCR ou l'index) et classe-les (utile / page de garde / bruit). Si les sources manquent, dis-le.
4. Écris `reports/rapport-ocr-seuil.md` + `reports/ocr-seuil.json` : les distributions, les seuils, le choix, l'échantillon, ce qui pourrait être faux, la prochaine action (re-télécharger les 210 sans pages ?).
5. Time-box 50 min.

Rends : le seuil recommandé, les chiffres (documents/coût/valeur), les fichiers, ce qui manque.
Your parent agent id is "868aa6c8-7570-437a-a51a-c50d37c2e49c". Before you finish, send your result to that agent with send_message({ agent_id: "868aa6c8-7570-437a-a51a-c50d37c2e49c", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Cadrage de la mission et lecture des données OCR

Je commence par explorer les fichiers de la campagne OCR pour comprendre la structure des données.

- **bash** `{"command": "ls -la reports/ 2>/dev/null | head -50; echo \"---\"; ls -la work/dossier-vivant/ 2>/dev/null | head -30; echo \"---\"; ls -la reports/ocr-campagne-etat.json reports/rapport-ocr-campagne.md 2>/dev/null", "description": "List reports and work directories", "workdir": "/home/stephane/Data … [30 caractères tronqués]`

  ```
total 40460
drwxr-xr-x. 1 stephane stephane  110970  1 déc 15:02 .
drwxr-xr-x. 1 stephane stephane     774 26 nov 18:06 ..
drwxr-xr-x. 1 stephane stephane     102 24 oct 15:52 07
-rw-r--r--. 1 stephane stephane    4447 28 oct 09:17 07-mesures-couche-commune.md
-rw-r--r--. 1 stephane stephane     629 18 nov 09:34 a2.6-bande-experts.json
-rw-r--r--. 1 stephane stephane     907 29 oct 16:25 a26-bilan.json
-rw-r--r--. 1 stephane stephane    1163  1 nov 20:40 a26-lot-disque.json
-rw-r--r--. 1 stephane stephane    2766 25 nov 00:05 a6.2-residence.json
-rw-r--r--. 1 stephane stephane    1121 30 oct 08:57 a80-audit-final.json
-rw-r--r--. 1 stephane stephane     560 30 oct 00:04 a80-indice-qualifie.json
-rw-r--r--. 1 stephane stephane     672 29 oct 23:42 a80-melange-qualifie.json
-rw-r--r--. 1 stephane stephane     430 30 oct 08:57 a80-pannes-ppl.json
-rw-r--r--. 1 stephane stephane     630 29 oct 17:07 a80-porte-adaptateur.json
-rw-r--r--. 1 stephane stephane     521 29 oct 16:40 a80-porte-budget.json
-rw-r--r--. 1 stephane stephane     625 29 oct 22:07 a80-porte-bus.json
-rw-r--r--. 1 stephane stephane     654 29 oct 22:19 a80-porte-bus-socket.json
-rw-r--r--. 1 stephane stephane     677
… [3812 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/dossier-vivant/rsn-ocr/ 2>/dev/null | head -20; echo \"=== COUNT ===\"; ls work/dossier-vivant/rsn-ocr/ 2>/dev/null | wc -l; echo \"=== INDEX ===\"; wc -l work/dossier-vivant/ocr-index.jsonl 2>/dev/null; head -3 work/dossier-vivant/ocr-index.jsonl 2>/dev/null", "description" … [102 caractères tronqués]`

  ```
total 6936
drwxr-xr-x. 1 stephane stephane 14250 29 nov 16:37 .
drwxr-xr-x. 1 stephane stephane   406 29 nov 23:03 ..
-rw-r--r--. 1 stephane stephane  1460 29 nov 13:26 00ef43742237f5ce.rsn.json
-rw-r--r--. 1 stephane stephane  4345 29 nov 14:32 01ddd1cb88a1ef00.rsn.json
-rw-r--r--. 1 stephane stephane 19202 29 nov 12:31 02aa29c0d3a47a26.rsn.json
-rw-r--r--. 1 stephane stephane  9626 29 nov 14:48 045fff6a8cfbf10d.rsn.json
-rw-r--r--. 1 stephane stephane   987 29 nov 15:53 059f5a65f460e372.rsn.json
-rw-r--r--. 1 stephane stephane 16874 29 nov 12:46 0776657a70f275eb.rsn.json
-rw-r--r--. 1 stephane stephane 57190 29 nov 15:40 08e8a573893d24b8.rsn.json
-rw-r--r--. 1 stephane stephane 54568 29 nov 14:35 0927d16256b85daf.rsn.json
-rw-r--r--. 1 stephane stephane 18493 29 nov 12:58 0a4f14f93e8d03a8.rsn.json
-rw-r--r--. 1 stephane stephane 55193 29 nov 14:36 0abc396cfae5059b.rsn.json
-rw-r--r--. 1 stephane stephane  9755 29 nov 16:36 0afdc6466cc7351e.rsn.json
-rw-r--r--. 1 stephane stephane 60700 29 nov 14:26 0b809d251f281732.rsn.json
-rw-r--r--. 1 stephane stephane 17658 29 nov 15:48 0c76358e7f7eef93.rsn.json
-rw-r--r--. 1 stephane stephane 55193 29 nov 13:37 0cf68324f3ce5b7e.rsn.json
-rw-
… [1032 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de l'état de campagne et du rapport existant

- **bash** `{"command": "cat reports/ocr-campagne-etat.json; echo \"=== RAPPORT ===\"; cat reports/rapport-ocr-campagne.md", "description": "Read campaign state and report", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
{
 "heure": "2026-11-29 16:41:02",
 "attendus": 1232,
 "faits": 1232,
 "succes": 285,
 "erreurs": 947,
 "restants": 0,
 "lignes": 1232,
 "distincts": 1232,
 "doublons": 0,
 "par_source": {
  "Bibliotheque": {
   "succes": 49,
   "erreurs": 17
  },
  "pdf": {
   "succes": 42,
   "erreurs": 838
  },
  "Biblio": {
   "succes": 194,
   "erreurs": 92
  }
 },
 "langues": {
  "fra": 186,
  "eng": 99
 },
 "erreurs_par_type": {
  "OCR vide": 947
 },
 "erreurs_classees": {
  "pages présentes, texte < 50 car.": 646,
  "sans pages (pdfinfo)": 210,
  "page minuscule (< 1 pouce)": 91
 },
 "couverture_moyenne": 0.4584,
 "couverture_mediane": 0.4343,
 "jetons_total": 402952,
 "pages_total": 6546,
 "ms_mediane": 458.0,
 "ms_p90": 61404,
 "ms_median_recent": 64033.0,
 "reste_estime_h": null,
 "processus": null,
 "tesseract": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr/root/usr/bin/tesseract"
}
=== RAPPORT ===
# La campagne OCR du dossier vivant — 285 textes sur 1 232 « sans texte » (fini)

> **Statut** : ✅ **finie le 2026-11-29 à 16 h 40 min 50 s** : **1 232/1 232** documents
> traités, **285 succès** (23,1 %), **947 erreurs** (76,9 %), **4 h 37** au script
> (**4 h 40 min 57 s** de te
… [7367 caractères tronqués]
  ```

- **bash** `{"command": "cat work/dossier-vivant/etat.json; echo \"=== ERREURS ===\"; head -20 work/dossier-vivant/erreurs.jsonl; echo \"=== TOOL ===\"; ls -la tools/etat_ocr.py 2>/dev/null; wc -l tools/etat_ocr.py 2>/dev/null", "description": "Read state, errors, tool", "workdir": "/home/stephane/Data13TB/step … [21 caractères tronqués]`

  ```
{
 "debut": 1795960999.6112382,
 "maj": 1795969730.4547265,
 "traites": 17537,
 "documents": 17537,
 "non_supportes": 4738,
 "casses": 1136,
 "doublons": 0,
 "erreurs": 1237,
 "langues": {
  "eng": 13191,
  "fra": 2956,
  "?": 151
 },
 "ms_moyen": 330.65,
 "reste_s": 0
}=== ERREURS ===
{"id": "5ed8bf62c18e6cd8", "source": "Bibliotheque", "relpath": "Dewey/000_Informatique_et_Généralités/f314172880_Application_Security_in_NET_Succinctly.pdf", "path": "/home/stephane/Data13TB/stephane/Documents/Bibliotheque/Dewey/000_Informatique_et_Généralités/f314172880_Application_Security_in_NET_Succinctly.pdf", "ext": ".pdf", "taille": 644861933, "erreur": "texte vide (scan ?)"}
{"id": "c580efd1b16d593d", "source": "Bibliotheque", "relpath": "Dewey/000_Informatique_et_Généralités/Dennis_Furey_-_Delay_Insensitive_Circuits_--_Structures,_Semantics,_and_Strageties.pdf", "path": "/home/stephane/Data13TB/stephane/Documents/Bibliotheque/Dewey/000_Informatique_et_Généralités/Dennis_Furey_-_Delay_Insensitive_Circuits_--_Structures,_Semantics,_and_Strageties.pdf", "ext": ".pdf", "taille": 671270991, "erreur": "Command '['pdftotext', '-q', '-enc', 'UTF-8', '/home/stephane/Data13TB/stephane/Documents/Bibli
… [7645 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse de la structure de l'index et de l'outil de classification

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections\nrows=[json.loads(l) for l in open('work/dossier-vivant/ocr-index.jsonl')]\nprint(\"lignes\", len(rows))\nkeys=collections.Counter()\nfor r in rows: keys.update(r.keys())\nprint(\"champs:\", dict(keys))\nok=[r for r in rows if r.get('valide')] … [1059 caractères tronqués]`

  ```
lignes 1232
champs: {'id': 1232, 'source': 1232, 'relpath': 1232, 'erreur': 947, 'ms': 1232, 'langue': 285, 'pages': 285, 'jetons': 285, 'couverture': 285, 'hash': 285, 'valide': 285}
ok 285 err 947
exemple ok: {"id": "c7fbabc5cdef3ccc", "source": "Bibliotheque", "relpath": "Divers/Biblio/Dictionnaire étymologique de la langue grecque  Histoire des mots (Pierre Chantraine) (z-lib.org).pdf", "langue": "fra", "pages": 40, "jetons": 1590, "couverture": 0.6189, "hash": "deeaafa809ddb293e984de127ba79216a870cc5011565b3e5d6fd59d427f693b", "ms": 432170, "valide": true}
exemple err: {"id": "5ed8bf62c18e6cd8", "source": "Bibliotheque", "relpath": "Dewey/000_Informatique_et_Généralités/f314172880_Application_Security_in_NET_Succinctly.pdf", "erreur": "OCR vide", "ms": 4122}
Counter({'OCR vide': 947})
pages sum 6546 min 1 med 40 max 40
jetons sum 402952 min 3 med 1542 max 3307
ms sum 15885208 med 48526 max 432170
couverture min/med/max 0.0 0.4343 0.8333
couverture=0: 5
  ```

- **bash** `{"command": "sed -n 1,200p tools/etat_ocr.py", "description": "Read etat_ocr.py", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/usr/bin/env python3
"""etat_ocr.py — l'état de la campagne OCR, à tout moment.

POURQUOI. La campagne `ocr_scans.py` écrit une ligne par document dans
`work/dossier-vivant/ocr-index.jsonl` mais ne dit pas, à la demande, où elle en est : combien de
documents, lesquels ont échoué et pourquoi, quelles langues, quelle couverture, quel débit. Ce
script lit l'index, le confronte à la file des scans attendus et rend l'état — pour le suivi
humain et pour la fiche finale.

LE DISPOSITIF. `work/dossier-vivant/ocr-index.jsonl` (les lignes) ; `work/dossier-vivant/index.jsonl`
(la file des « texte vide », dédupliquée) ; `ps` (le processus vivant, son démarrage) ;
`reports/ocr-campagne-etat.json` (l'artefact).

USAGE.
  python3 tools/etat_ocr.py            # l'état, en clair
  python3 tools/etat_ocr.py --json     # l'artefact complet
"""

import json
import pathlib
import subprocess
import sys
import time
from collections import Counter

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.ocr_scans import scans  # noqa: E402

VIVANT = RACINE / "work/dossier-vivant"
INDEX = VIVANT / "ocr-index.jsonl"
SORTIE = RACINE / "reports/ocr-campagne-etat.j
… [5773 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du script OCR pour comprendre le seuil et les logs

- **bash** `{"command": "wc -l tools/ocr_scans.py; sed -n 1,160p tools/ocr_scans.py", "description": "Read ocr_scans.py first part", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
149 tools/ocr_scans.py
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
sys.path
… [5209 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/ocr/ 2>/dev/null | head; echo \"=== logs campagne ===\"; ls -la work/ocr/*.log work/*.log work/dossier-vivant/*.log 2>/dev/null; echo \"=== recherche journal ocr ===\"; ls -lat work/ 2>/dev/null | head -25", "description": "Find campaign logs", "workdir": "/home/stephane/Dat … [31 caractères tronqués]`

  ```
total 1532
drwxr-xr-x. 1 stephane stephane    606 29 nov 12:33 .
drwxr-xr-x. 1 stephane stephane   6296  1 déc 15:02 ..
-rw-------. 1 stephane stephane   2530  2 nov 18:01 ajoute_micro.py
drwxr-xr-x. 1 stephane stephane    402  4 nov 16:06 cegep64
-rw-r--r--. 1 stephane stephane 769005  2 nov 16:22 census-cegep.json
-rw-------. 1 stephane stephane   3227  2 nov 16:21 census_cegep.py
-rw-------. 1 stephane stephane   3386  2 nov 16:23 detecte_cegep.py
-rw-r--r--. 1 stephane stephane 663645  2 nov 16:26 detection-cegep.json
-rw-------. 1 stephane stephane   2605  2 nov 17:41 fait_fiche.py
=== logs campagne ===
-rw-r--r--. 1 stephane stephane 1949730 30 nov 12:54 work/bge-m3-build.log
-rw-r--r--. 1 stephane stephane  132235 30 nov 12:52 work/bge-m3.log
-rw-r--r--. 1 stephane stephane    1399 30 nov 12:56 work/bge-test.log
-rw-r--r--. 1 stephane stephane    6879  1 nov 12:49 work/corpus-wiki-langues.log
-rw-r--r--. 1 stephane stephane    1004  1 nov 11:14 work/corpus-wiki.log
-rw-r--r--. 1 stephane stephane    3985  1 nov 12:49 work/corpus-wiki-reste.log
-rw-r--r--. 1 stephane stephane   14950 29 nov 21:50 work/dossier-vivant/index-texte.log
-rw-r--r--. 1 stephane stephane 2366349 29 n
… [3615 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des travaux d'échantillon déjà présents (ocr-echantillon)

- **bash** `{"command": "echo \"=== ocr_echantillon.py ===\"; cat work/ocr_echantillon.py; echo \"=== log ===\"; cat work/ocr-echantillon.log; echo \"=== ocr-eng ===\"; ls -la work/ocr-eng/ | head; echo \"=== ocr-tmp ===\"; ls work/ocr-tmp/ | head", "description": "Read prior echantillon script and log", "workd … [55 caractères tronqués]`

  ```
=== ocr_echantillon.py ===
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path('.').resolve()))
from tools.ocr_scans import ocr_pdf

# les succès anglais de la campagne, et leur chemin depuis index.jsonl
succ = []
for l in open("work/dossier-vivant/ocr-index.jsonl", encoding="utf-8"):
    d = json.loads(l)
    if d.get("hash") and d.get("langue") == "eng":
        succ.append(d["id"])
chemins = {}
for l in open("work/dossier-vivant/index.jsonl", encoding="utf-8"):
    d = json.loads(l)
    if d.get("id") in set(succ):
        chemins[d["id"]] = d.get("path")
print(f"succès anglais : {len(succ)} · chemins trouvés : {len(chemins)}", flush=True)
sortie = pathlib.Path("work/ocr-eng"); sortie.mkdir(exist_ok=True)
faits = 0
for i, ident in enumerate(succ[:20], 1):
    p = chemins.get(ident)
    if not p or not pathlib.Path(p).exists():
        print(f"[{i}] {ident} : chemin absent", flush=True); continue
    try:
        texte, n = ocr_pdf(p, 40)
    except Exception as e:
        print(f"[{i}] {ident} : {e}", flush=True); continue
    if len(texte) < 200:
        print(f"[{i}] {ident} : trop court ({len(texte)})", flush=True); continue
    (sortie / f"{ident}.txt").write_text(
… [1326 caractères tronqués]
  ```

- **bash** `{"command": "ls -la reports/ | grep -i -E \"ocr|seuil\"; echo \"=== JSON echantillon ===\"; ls -la reports/ocr-*.json 2>/dev/null; echo \"=== git status ===\"; git status --porcelain | head -30", "description": "Check reports for OCR artifacts and git status", "workdir": "/home/stephane/Data13TB/ste … [22 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane    1383 24 nov 20:37 coalescence-join-seuils.json
-rw-r--r--. 1 stephane stephane     451 27 oct 23:23 kv-cache-seuils.json
-rw-r--r--. 1 stephane stephane     896 29 oct 20:43 n3.2b1-seuil.json
-rw-r--r--. 1 stephane stephane     904 29 nov 16:46 ocr-campagne-etat.json
-rw-------. 1 stephane stephane    5220  4 nov 16:11 ocr-cegep-64.json
-rw-r--r--. 1 stephane stephane     904  2 nov 18:33 ocr-pdf-cegep-contamination.json
-rw-r--r--. 1 stephane stephane   30894  2 nov 16:38 ocr-pdf-cegep-detection.json
-rw-r--r--. 1 stephane stephane    2784  2 nov 18:33 ocr-pdf-cegep.json
-rw-r--r--. 1 stephane stephane     904  2 nov 05:09 ocr-pdf-contamination.json
-rw-r--r--. 1 stephane stephane    2606  2 nov 05:08 ocr-pdf.json
-rw-r--r--. 1 stephane stephane    2555  4 nov 15:26 ocr-pdf-restants.json
-rw-r--r--. 1 stephane stephane    3192 29 nov 13:09 ocr-verification-19-27.json
-rw-r--r--. 1 stephane stephane    2219 29 nov 17:28 ocr-verification-echantillon.json
-rw-r--r--. 1 stephane stephane     410  2 nov 01:56 pensee-seuil-bas.json
-rw-r--r--. 1 stephane stephane     400  2 nov 01:49 pensee-seuil-bord.json
-rw-r--r--. 1 stephane stephane    1120  2 nov
… [4180 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des traces du ré-échantillon de 20 documents (seuil)

- **bash** `{"command": "cat work/echantillon-seuil.log; echo \"=== autres scripts seuil ===\"; ls -la work/*seuil* tools/*seuil* 2>/dev/null; echo; grep -rl \"seuil\" work/*.py 2>/dev/null | head", "description": "Read seuil sample log", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
Traceback (most recent call last):
  File "<stdin>", line 11, in <module>
  File "/usr/lib64/python3.13/subprocess.py", line 557, in run
    stdout, stderr = process.communicate(input, timeout=timeout)
                     ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.13/subprocess.py", line 1223, in communicate
    stdout, stderr = self._communicate(input, endtime, timeout)
                     ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.13/subprocess.py", line 2156, in _communicate
    self._check_timeout(endtime, orig_timeout, stdout, stderr)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.13/subprocess.py", line 1270, in _check_timeout
    raise TimeoutExpired(
    ...<2 lines>...
            stderr=b''.join(stderr_seq) if stderr_seq else None)
subprocess.TimeoutExpired: Command '['pdfinfo', '/home/stephane/Data13TB/stephane/Documents/pdf/f25264176_pdfoutlinetext.pdf']' timed out after 20 seconds
=== autres scripts seuil ===
-rwxr-xr-x. 1 stephane stephane 3512 29 oct 20:42 tools/porte-n3-seuil.sh
-rw-------. 1 stephane stephane 9409 19 oct 14:54 tools/seuil_bruit.py
-rw-r--r--. 1 steph
… [205 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, os, collections\n# chemins des 947 erreurs depuis index.jsonl\nchem={}\nfor l in open('work/dossier-vivant/index.jsonl', encoding='utf-8'):\n    d=json.loads(l)\n    chem[d['id']]=d\nrows=[json.loads(l) for l in open('work/dossier-vivant/ocr-index.jsonl') … [625 caractères tronqués]`

  ```
erreurs 947 chemins trouvés 947
fichiers encore présents 947 / 947
taille médiane Mo 0.15 max 2.02 Go
  ```

### 🤖 Assistant

⏵ Le log d'échantillon contient une trace — je vérifie le script et l'erreur

- **bash** `{"command": "echo \"=== echantillon_seuil.py ===\"; cat work/echantillon_seuil.py; echo \"=== log (wc) ===\"; wc -l work/echantillon-seuil.log", "description": "Read echantillon_seuil script", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
=== echantillon_seuil.py ===
import json, subprocess, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path('.').resolve()))
import tools.ocr_scans as O

def info(p):
    try:
        r = subprocess.run(["pdfinfo", p], capture_output=True, text=True, timeout=8)
    except Exception:
        return 0, 0.0
    n, taille = 0, 0.0
    for x in r.stdout.splitlines():
        if x.startswith("Pages:"):
            try: n = int(x.split()[1])
            except Exception: n = 0
        elif x.startswith("Page size:"):
            try:
                a, b = x.split(":", 1)[1].split("pts")[0].split("x"); taille = max(float(a), float(b))
            except Exception: pass
    return n, taille

idx = {}
for l in open("work/dossier-vivant/index.jsonl", encoding="utf-8"):
    d = json.loads(l); idx[d["id"]] = d
errs = []
for l in open("work/dossier-vivant/ocr-index.jsonl", encoding="utf-8"):
    d = json.loads(l)
    if d.get("erreur") != "OCR vide": continue
    p = idx.get(d["id"], {}).get("path")
    if not p: continue
    n, taille = info(p)
    if n >= 1 and taille >= 72:
        errs.append((d["id"], p, n))
random.seed(7)
ech = random.sample(errs, min(20, len(errs)))
print("candidats p
… [567 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,40p work/echantillon-seuil.log", "description": "Read first lines of sample log", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
Traceback (most recent call last):
  File "<stdin>", line 11, in <module>
  File "/usr/lib64/python3.13/subprocess.py", line 557, in run
    stdout, stderr = process.communicate(input, timeout=timeout)
                     ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.13/subprocess.py", line 1223, in communicate
    stdout, stderr = self._communicate(input, endtime, timeout)
                     ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.13/subprocess.py", line 2156, in _communicate
    self._check_timeout(endtime, orig_timeout, stdout, stderr)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.13/subprocess.py", line 1270, in _check_timeout
    raise TimeoutExpired(
    ...<2 lines>...
            stderr=b''.join(stderr_seq) if stderr_seq else None)
subprocess.TimeoutExpired: Command '['pdfinfo', '/home/stephane/Data13TB/stephane/Documents/pdf/f25264176_pdfoutlinetext.pdf']' timed out after 20 seconds
  ```

### 🤖 Assistant

⏵ Écriture du script de classification des 947 échecs (pdfinfo parallèle)

- **bash** `{"command": "which pdfinfo pdftoppm pdfimages pdffonts qpdf mutool gs 2>/dev/null; echo \"---\"; python3 -c \"import PIL; print('PIL', PIL.__version__)\" 2>&1 | head -2; echo \"---\"; nproc; free -g | head -2", "description": "Check PDF tools and PIL availability", "workdir": "/home/stephane/Data13T … [27 caractères tronqués]`

  ```
/usr/bin/pdfinfo
/usr/bin/pdftoppm
/usr/bin/pdfimages
/usr/bin/pdffonts
/usr/bin/gs
---
PIL 13.0.0
---
40
               total        used        free      shared  buff/cache   available
Mem:             125          52           2          31         104          73
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections, statistics\nrows=[json.loads(l) for l in open('work/dossier-vivant/ocr-index.jsonl')]\nok=[r for r in rows if r.get('valide')]\nok.sort(key=lambda r: r['jetons'])\nprint(\"== 15 plus petits jetons ==\")\nfor r in ok[:15]:\n    print(r['jetons … [755 caractères tronqués]`

  ```
== 15 plus petits jetons ==
3 j · 1 p · couv 0.0 · 1479 ms · Linux/004.0 CS General/004.0 Inconnu(e) 2025, CarreMaison template.pdf
3 j · 1 p · couv 0.0 · 1579 ms · ate (1046)/004.0 Inconnu(e) 2025, CarreMaison templat - Inconnu(e).pdf
3 j · 1 p · couv 0.0 · 1452 ms · ate (5837)/004.0 Inconnu(e) 2025, CarreMaison templat - Inconnu(e).pdf
4 j · 1 p · couv 0.25 · 2460 ms · Divers/Biblio/My Kindle Content/4586-2.pdf
4 j · 40 p · couv 0.5 · 8523 ms · formatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf
4 j · 1 p · couv 0.25 · 2651 ms · ormatique/001 Connaissance/001.0 Import General/001.0 User, 4586-2.pdf
4 j · 40 p · couv 0.5 · 8699 ms · OLD_20260419/Inconnu(e)/f1556658616 (350)/f1556658616 - Inconnu(e).pdf
4 j · 1 p · couv 0.25 · 2472 ms · _2000_XP User/No Title (427)/No Title - Windows 9x_NT_2000_XP User.pdf
4 j · 1 p · couv 0.25 · 2537 ms · catalogue/Inconnu(e)/4586-2 (169)/4586-2 - Inconnu(e).pdf
4 j · 40 p · couv 0.5 · 8497 ms · catalogue/Inconnu(e)/f1556658616 (4448)/f1556658616 - Inconnu(e).pdf
4 j · 40 p · couv 0.5 · 8420 ms · Inconnu(e)/001.0 f1556658616 (5348)/001.0 f1556658616 - Inconnu(e).pdf
4 j · 40 p · couv 0.5 · 8285 ms · gue/Document sans titre 2/202
… [818 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la charge machine et du binaire tesseract avant ré-OCR

- **bash** `{"command": "uptime; echo \"---\"; ps -eo pid,etime,pcpu,cmd --sort=-pcpu | head -12; echo \"---\"; ls -la work/ocr/root/usr/bin/tesseract 2>/dev/null; work/ocr/root/usr/bin/tesseract --version 2>&1 | head -2; echo \"--- tessdata ---\"; ls work/ocr/root/usr/share/tesseract-ocr/5/tessdata/ 2>/dev/nul … [123 caractères tronqués]`

  ```
15:09:15  up 9 days  6:08,  2 users,  load average: 7,22, 8,92, 7,49
---
    PID     ELAPSED %CPU CMD
 280792       00:00  315 java -Djava.awt.headless=true -jar /home/stephane/.local/share/docwatch/tools/plantuml.jar -tsvg -pipe
 280813       00:00  102 /home/stephane/gpu-env/bin/python work/n2ac/eval_longueurs.py /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2ac/propre512-8k.pt --longueurs 1024 --rope --val data/corpus_propre --sortie /tmp/porte-n2-82n0jmla/val-bis.json
 226130       09:57 99.6 python3 work/palier1-banc/banc.py --modeles palier1_73m,reference_34m --controles --sortie work/palier1-banc/mesures.json
 280823       00:00 85.7 bash -c uptime; echo "---"; ps -eo pid,etime,pcpu,cmd --sort=-pcpu | head -12; echo "---"; ls -la work/ocr/root/usr/bin/tesseract 2>/dev/null; work/ocr/root/usr/bin/tesseract --version 2>&1 | head -2; echo "--- tessdata ---"; ls work/ocr/root/usr/share/tesseract-ocr/5/tessdata/ 2>/dev/null | head
 131265    02:54:08 78.7 /home/stephane/.local/share/pipx/venvs/docwatch/bin/python -E /home/stephane/.local/bin/docwatch --config /home/stephane/.config/docwatch/config.toml --no-browser
 263321       05:59 77.8 jtagd --user-start --config /hom
… [644 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Classification parallèle des 947 échecs par pdfinfo (pages, taille, timeouts)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-seuil/classer.py", "content": "#!/usr/bin/env python3\n\"\"\"classer.py — la classe de chaque échec OCR, refaite et horodatée.\n\nSortie : work/ocr-seuil/classification.jsonl (une ligne par échec : id, source, relpath,\npages, t … [3186 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-seuil/classer.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "work/ocr/root/usr/bin/tesseract --list-langs 2>&1 | head; echo \"---\"; echo \"TESSDATA_PREFIX=$TESSDATA_PREFIX\"; ls /usr/share/tesseract-ocr/5/tessdata/ 2>/dev/null | head", "description": "List tesseract languages", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
List of available languages in "/usr/share/tessdata/" (2):
eng
fra
---
TESSDATA_PREFIX=
  ```

- **bash** `{"command": "mkdir -p work/ocr-seuil && python3 work/ocr-seuil/classer.py", "description": "Run classification of 947 failures", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet", "run_in_background": true}`

  ```
started background job bash-1454
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections, re, statistics\nrows=[json.loads(l) for l in open('work/dossier-vivant/ocr-index.jsonl')]\nerr=[r for r in rows if r.get('erreur')]\n# sources des échecs\nprint(\"sources échecs:\", collections.Counter(r['source'] for r in rows if r.get('erre … [616 caractères tronqués]`

  ```
sources échecs: Counter({'pdf': 838, 'Biblio': 92, 'Bibliotheque': 17})
extensions échecs: [('pdf', 939), ('md', 4), ('txt', 3), ('epub', 1)]
dossiers (2 premiers niveaux), top 25:
    34  catalogue/Inconnu(e)
    26  catalogue_OLD_20260419/Inconnu(e)
    24  collection/000 Informatique
    13  Divers/Biblio
     3  collection/600 Technologies
     2  Dewey/000_Informatique_et_Généralités
     1  Biblio_Large_From_Calibre_20260320/Inconnu(e)
     1  Biblio_Large_From_Calibre_20260320/Offloaded_From_Biblio
     1  f159459848_This_is_a_very_broad_header.pdf
     1  f217689344_Bulletins.pdf
     1  f159643472_the_toksE.pdf
     1  f192573712.pdf
     1  f222142664.pdf
     1  f229047472.pdf
     1  f229131776.pdf
     1  f303861656.pdf
     1  f630577048.pdf
     1  f723894488.pdf
     1  f723940752.pdf
     1  f723738736.pdf
     1  f645883088.pdf
     1  f303900480_foo.pdf
     1  f229047320_foo.pdf
     1  f724873672_foo.pdf
     1  f930802552_foo.pdf
  ```

### 🤖 Assistant

⏵ Écriture du ré-OCR mesurant les caractères par page sur tout le lot (2 shards)

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"reocr.py — re-OCR du lot « pages présentes, texte < 50 car. » pour mesurer le texte réel.\n\nPOURQUOI. L'index de campagne ne garde que le verdict (« OCR vide ») : il ne dit pas COMBIEN de\ncaractères chaque document a rendus. Or la décision du seuil dépend … [4809 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-seuil/reocr.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **job_output** `{"job_id": "bash-1454"}`

  ```
échecs : 947
écrit /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-seuil/classification.jsonl
Counter({'pages_sans_texte': 645, 'sans_pages': 211, 'page_minuscule': 91})
timeouts: 14
[status: completed, exit code: 0]
  ```

### 👤 Utilisateur

background job bash-1454 (bash: mkdir -p work/ocr-seuil && python3 work/ocr-seuil/classer.py) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Classification faite (645/211/91, 14 timeouts) — lancement du ré-OCR en 2 shards

- **bash** `{"command": "python3 work/ocr-seuil/reocr.py --shard 0/2 --budget 780", "description": "Re-OCR shard 0", "run_in_background": true, "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
started background job bash-1470
  ```

- **bash** `{"command": "python3 work/ocr-seuil/reocr.py --shard 1/2 --budget 780", "description": "Re-OCR shard 1", "run_in_background": true, "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
started background job bash-1471
  ```

### 🤖 Assistant

⏵ Analyse du classement, des 211 sans pages et des textes courts déjà acceptés

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections, statistics\nrows=[json.loads(l) for l in open('work/ocr-seuil/classification.jsonl')]\nprint(\"classes:\", collections.Counter(r['classe'] for r in rows))\nps=[r for r in rows if r['classe']=='pages_sans_texte']\nprint(\"\\n== 645 pages_sans_ … [1267 caractères tronqués]`

  ```
classes: Counter({'pages_sans_texte': 645, 'sans_pages': 211, 'page_minuscule': 91})

== 645 pages_sans_texte ==
sources: Counter({'pdf': 605, 'Biblio': 37, 'Bibliotheque': 3})
pages: min 1 med 1 moy 2.0 max 96 somme 1266
pages histo: [(1, 628), (96, 5), (31, 3), (3, 2), (6, 2), (4, 2), (8, 1), (2, 1), (29, 1)]
taille page pts: min 0.0 med 432.0 max 1576.5
pages>40: 5 · pages==40: 0
octets: med 74.1 ko · max 128.44 Mo

top dossiers:
   605 (racine)
    14 catalogue/Inconnu(e)
    11 catalogue_OLD_20260419/Inconnu(e)
    10 collection/000 Informatique
     3 Divers/Biblio
     1 collection/500 Sciences
     1 collection/600 Technologies

source pdf: 605 · exemples:
    1 p 397.0 pts · f159459848_This_is_a_very_broad_header.pdf
    1 p 644.0 pts · f159643472_the_toksE.pdf
    1 p 333.0 pts · f192573712.pdf
    1 p 380.0 pts · f222142664.pdf
    1 p 380.0 pts · f229047472.pdf
    1 p 333.0 pts · f229131776.pdf
    1 p 1034.0 pts · f303861656.pdf
    1 p 1034.0 pts · f630577048.pdf
    1 p 1034.0 pts · f723894488.pdf
    1 p 333.0 pts · f723940752.pdf
    1 p 380.0 pts · f723738736.pdf
    1 p 380.0 pts · f645883088.pdf
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections, statistics\nrows=[json.loads(l) for l in open('work/ocr-seuil/classification.jsonl')]\nsp=[r for r in rows if r['classe']=='sans_pages']\nprint(\"== 211 sans_pages ==\")\nprint(\"timeouts:\", sum(1 for r in sp if r['timeout']))\nprint(\"sourc … [1042 caractères tronqués]`

  ```
== 211 sans_pages ==
timeouts: 14
sources: Counter({'pdf': 148, 'Biblio': 49, 'Bibliotheque': 14})
octets: 0: 0 · <1ko: 7 · med 2236257 · max Mo 2018.81

exemples timeouts:
   5ed8bf62c18e6cd8 644.0 Mo e_et_Généralités/f314172880_Application_Security_in_NET_Succinctly.pdf
   9412db21dff2ae7d 1319.0 Mo Informatique_et_Généralités/Ian_Sommerville_-_Software_Engineering.pdf
   82d76515d11b94f3 1319.0 Mo Ian_Sommerville_-_Software_Engineering.pdf
   72eb7137a66fa98b 644.0 Mo f314172880_Application_Security_in_NET_Succinctly.pdf
   144bd1e938197f37 220.0 Mo f726053912_Communication_lectronique.pdf
   295da89cd9c715ce 307.0 Mo f862557184_Evernote.pdf
   7ef15282c1abc2bb 192.0 Mo f25264176_pdfoutlinetext.pdf
   e16e5d7484a052e9 20.0 Mo f476011088_Íå_î÷åíü_êðàòêîå.pdf
   ca8b0d970fec873d 170.0 Mo f477118168_Valgrind_Documentation.pdf
   453d41d070917d10 234.0 Mo f338519000_y¤·–_U_ÓÒ__MZ[QWV.pdf
   6bc1dac9fa54a7f3 296.0 Mo f392711592_Release_Notes_for_the_DocBook_XSL_Stylesheets.pdf
   c602d40ab23e8d79 258.0 Mo _t_r_o_d_u_c_t_i_o_n_-_n_e_u_t_r_a_l_-_s_h_a_r_i_n_g_f_o_r_p_a_r_t.pdf
   41c00313f1cad09a 304.0 Mo f305637664.pdf
   cb48c1b408315b19 2018.0 Mo f1419804984.pdf

exem
… [437 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la fiche des PDF `f*.pdf` et point d'avancement du ré-OCR

- **bash** `{"command": "sed -n 1,60p reports/rapport-ocr-pdf.md 2>/dev/null; echo \"=== CEgep? ===\"; sed -n 1,30p reports/rapport-ocr-pdf-restants.md 2>/dev/null", "description": "Read prior OCR pdf report", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# Le corpus OCR — les livres scannés, 20 livres, 15,4 M caractères

**Date** : 2026-11-01 (run de nuit ; 20e livre clos le 2/11 à 05 h 08) · **Ligne** : Données · **Session** : fe3c05f0
**Statut** : **clos** — 20 livres océrisés, manifeste `reports/ocr-pdf.json` ; les 159 scans restent la suite nommée.

## 1. Ce que c'est

Le corpus des **livres scannés** : les PDF sans couche texte, océrisés page à page par `tesseract`. C'est le complément des documents natifs : là où `pdftotext` ne trouve rien, l'OCR lit l'image.

## 2. Le chiffre

| grandeur | valeur |
|---|---:|
| livres océrisés | **20** |
| PDF examinés / scannés | 22 / 22 |
| pages | **7 381** |
| caractères | **15 356 972** |
| mots estimés (car. / 6,2) | **2 476 930** |
| train / val / test | **14 596 847 o** / **934 044 o** / 0 |
| documents (train / val / test) | 19 / 1 / 0 |
| pages / livre | 86 à 1 264 |
| langues | fra+eng |
| tronçons 8 Ko (manifeste) | 1 885 |
| fenêtres 8 Ko (contrôle) | **1 784** train (113 060 lignes) · **115** val · 0 test |
| doublons entre splits (8 Ko) | **0** (val) · **0** (test) |
| recouvrement éval | `fr-xnli.txt` **0/40**, `fr-udhr.txt` **0/24**, `en-xnli.txt` **0/40** |
| temps mur | 8.
… [3725 caractères tronqués]
  ```

- **bash** `{"command": "wc -l work/ocr-seuil/reocr-0.jsonl work/ocr-seuil/reocr-1.jsonl 2>/dev/null; tail -2 work/ocr-seuil/reocr-0.jsonl 2>/dev/null; tail -2 work/ocr-seuil/reocr-1.jsonl 2>/dev/null", "description": "Check re-OCR progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
84 work/ocr-seuil/reocr-0.jsonl
   59 work/ocr-seuil/reocr-1.jsonl
  143 total
{"id": "f1fb3495c7f6828a", "pages_ocr": 1, "car_total": 0, "car_par_page": [0], "texte": "", "ms": 884}
{"id": "2cf2961c8186684f", "pages_ocr": 1, "car_total": 0, "car_par_page": [0], "texte": "", "ms": 917}
{"id": "24f3e96ea44fcddf", "pages_ocr": 1, "car_total": 0, "car_par_page": [0], "texte": "", "ms": 625}
{"id": "a9bc166bfa25a633", "pages_ocr": 1, "car_total": 28, "car_par_page": [28], "texte": "Exchange & study away part 2", "ms": 450}
  ```

### 🤖 Assistant

⏵ Inventaire des 40 vrais documents de bibliothèque dans le lot, et des 63 livres « sans pages »

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections\nrows=[json.loads(l) for l in open('work/ocr-seuil/classification.jsonl')]\nps=[r for r in rows if r['classe']=='pages_sans_texte']\nreels=[r for r in ps if r['source']!='pdf']\nprint(\"== 40 documents de bibliothèque (pages_sans_texte) ==\")\ … [579 caractères tronqués]`

  ```
== 40 documents de bibliothèque (pages_sans_texte) ==
  1p  791pts     5.4Mo · Divers/Biblio/My Kindle Content/Taxonomie de Bloom_cmap.pdf
  1p  791pts     5.4Mo · nformatique/001 Connaissance/001.0 Import General/001.0 Inconnu(e), Taxonomie de Bloom cmap.pdf
  1p  791pts     5.4Mo · nu(e), Taxonomie de Bloom cmap (687)/001.0 Inconnu(e), Taxonomie de Bloom cmap - Inconnu(e).pdf
  1p  791pts     5.4Mo · catalogue/Inconnu(e)/Taxonomie de Bloom cmap (1260)/Taxonomie de Bloom cmap - Inconnu(e).pdf
  1p  791pts     5.4Mo · u(e), Taxonomie de Bloom cmap (4863)/001.0 Inconnu(e), Taxonomie de Bloom cmap - Inconnu(e).pdf
 96p  612pts     2.1Mo · Divers/Biblio/My Kindle Content/Make a Mind-Controlled Arduino Robot.pdf
 96p  612pts     2.1Mo · ique/621.381 Karvinen 2012, Make a Mind-Controlled Arduino Robot Use Your Brain as a Remote.pdf
 96p  612pts     2.1Mo · ind-Controlled Arduino Robot (2627)/621.381 Inconnu(e), Make a Mind-Controlled - Inconnu(e).pdf
 96p  612pts     2.1Mo · ake a Mind-Controlled Arduino Robot (979)/Make a Mind-Controlled Arduino Robot - Inconnu(e).pdf
 96p  612pts     2.1Mo · t Use Your Brain as a Remote (6869)/621.381 Karvinen 2012, Make a Mind-Control - Inconnu(e).pd
… [4510 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections\nrows=[json.loads(l) for l in open('work/ocr-seuil/classification.jsonl')]\nsp=[r for r in rows if r['classe']=='sans_pages' and r['source']!='pdf']\nprint(\"== 63 livres sans pages (hors corpus pdf) ==\")\nfor r in sorted(sp, key=lambda x:-(x … [452 caractères tronqués]`

  ```
== 63 livres sans pages (hors corpus pdf) ==
  1319Mo TIMEOUT · Dewey/000_Informatique_et_Généralités/Ian_Sommerville_-_Software_Engineering.pdf
   645Mo TIMEOUT · ewey/000_Informatique_et_Généralités/f314172880_Application_Security_in_NET_Succinctly.pdf
   107Mo         · ffloaded_From_Biblio/005.3_Software_Architecture_UML/Homer2014 - Cloud Design Patterns.pdf
    36Mo         · ibre_20260320/Inconnu(e)/TDD on Android, mini (1264)/TDD on Android, mini - Inconnu(e).pdf
    11Mo         · ontent/OReilly.Resource-Oriented.Computing.with.NetKernel.May.2012.RETAIL.eBook-ELOHiM.pdf
     6Mo         · Content/Addison-Wesley - Software Engineering with Microsoft Visual Studio Team System.pdf
     6Mo         ·  Architecture/005.3 Software Engineering & Microsoft Visual Studio Tea, Addison-Wesley.pdf
     6Mo         · dio Tea] Addison-Wesley (2007)/[Software Engineering & Microsoft Visual S - Inconnu(e).pdf
     6Mo         · dio Tea, Addison-Wesley (6416)/005.3 Software Engineering & Microsoft Vis - Inconnu(e).pdf
     6Mo         · alogue/Software Engineering/Addison-Wesley (243)/Addison-Wesley - Software Engineering.pdf
     5Mo         · Divers/Biblio/My Kindle Content/Raspberry Pi C
… [3025 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du banc de recherche avant/après OCR et avancement du ré-OCR

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfor f in ['reports/recherche-banc-ocr-avant.json','reports/recherche-banc-ocr-apres.json','reports/recherche-banc-ocr-dedup.json']:\n    d=json.load(open(f))\n    print(\"==\",f,\"==\")\n    print(json.dumps(d, ensure_ascii=False)[:1200])\n    print()\nEO … [111 caractères tronqués]`

  ```
== reports/recherche-banc-ocr-avant.json ==
{"n": 5, "mrr@10": 0.0, "p@5": 0.0, "ms_moyen": 0.2, "ms_median": 0.3, "requetes": [{"requete": "Mandarin Chinese grammar essentials", "attendu": "Mandarin Grammar", "rang": null, "top": ["catalogue/Inconnu(e)/B00E9IUNXI EBOK (2573)/B00E9IUNXI EBOK - Inconnu(e).epub", "Divers/Biblio/Mandarin Chinese Picture Dictionary by Yi Ren (z-lib.org).epub", "catalogue/Inconnu(e)/B015FLZAKI EBOK (1638)/B015FLZAKI EBOK - Inconnu(e).epub", "catalogue/Alison Matthews/Tuttle Learning Chinese Characters (7363)/Tuttle Learning Chinese Characters - Alison Matthews.pdf", "collection/300 Sciences Sociales/370 Education/371.3 Formation/371.3 Learning Chinese Characters A Revolutionary New Way to Learn and Remember the 800 Most.pdf"], "ms": 0.4}, {"requete": "dictionnaire étymologique de la langue grecque", "attendu": "Dictionnaire étymologique", "rang": null, "top": ["catalogue/Boulanger, Jean-Claude (aut.), Courbon, Bruno (dir.)/De la conception du lexique a sa dictionnarisation (4757)/De la conception du lexique a sa dictionna - Boulanger, Jean-Claude (aut.), Courbon, Br.pdf", "catalogue_OLD_20260419/Boulanger, Jean-Claude (aut.), Courbon, Bruno (dir.)/De la
… [2536 caractères tronqués]
  ```

- **bash** `{"command": "wc -l work/ocr-seuil/reocr-0.jsonl work/ocr-seuil/reocr-1.jsonl; echo \"---\"; python3 - <<'EOF'\nimport json, collections\nrows=[]\nfor k in (0,1):\n    try:\n        rows += [json.loads(l) for l in open(f'work/ocr-seuil/reocr-{k}.jsonl')]\n    except FileNotFoundError: pass\nprint(\"m … [657 caractères tronqués]`

  ```
216 work/ocr-seuil/reocr-0.jsonl
  196 work/ocr-seuil/reocr-1.jsonl
  412 total
---
mesurés: 412
erreurs: Counter()
0 car: 356 · 1-9: 29 · 10-49: 27 · >=50: 0
max: 48
48 car · Full Color 08 06 04 02 00 Converted to grayscale
45 car · Android Continuous Integration And Deployment
39 car ·                                        
34 car · Pie Sam 21:02 | Pyramide proximite
32 car · Ntm 09:40 | Darwin 09:44 | Views
31 car · \ » f € PAR DUNKERQUE. ~ “ENER®
29 car · curveb-hyperbola-construction
28 car · Exchange & study away part 2
27 car · Joël et la crise. De samedi
22 car · HALTE Gaz» GENDARMERIE
22 car · HALTE Gaz» GENDARMERIE
21 car · Exchange & study away
  ```

### 🤖 Assistant

⏵ Vérification des 96 p. Arduino / 31 p. Mathematica et lancement du ré-OCR des succès courts

- **bash** `{"command": "python3 - <<'EOF'\nimport json\n# ids des docs réels multi-pages\nrows=[json.loads(l) for l in open('work/ocr-seuil/classification.jsonl')]\nps=[r for r in rows if r['classe']=='pages_sans_texte' and r['pages']>1]\nmes={}\nfor k in (0,1):\n    for l in open(f'work/ocr-seuil/reocr-{k}.js … [453 caractères tronqués]`

  ```
96p   39 car   12694 ms · Divers/Biblio/My Kindle Content/Make a Mind-Controlled Arduino Robot.pdf
 96p   (pas encore) · n 2012, Make a Mind-Controlled Arduino Robot Use Your Brain as a Remote.pdf
 96p   (pas encore) · no Robot (2627)/621.381 Inconnu(e), Make a Mind-Controlled - Inconnu(e).pdf
 96p   (pas encore) · d Arduino Robot (979)/Make a Mind-Controlled Arduino Robot - Inconnu(e).pdf
 96p   (pas encore) · a Remote (6869)/621.381 Karvinen 2012, Make a Mind-Control - Inconnu(e).pdf
 31p   (pas encore) · ciences/510 Mathematiques/510 Inconnu(e) 2026, Mathematica David Bessis.pdf
 31p   (pas encore) · d Bessis (2557)/510 Inconnu(e) 2026, Mathematica David Bes - Inconnu(e).pdf
 31p   (pas encore) · d Bessis (6785)/510 Inconnu(e) 2026, Mathematica David Bes - Inconnu(e).pdf
 29p   (pas encore) · f393610040.pdf
  8p    7 car    3506 ms · f192555760.pdf
  6p    5 car    2671 ms · f193272728.pdf
  6p    5 car    2737 ms · f220565584.pdf
  4p    3 car    1185 ms · f159755768_basem3-1.eps.pdf
  4p    3 car    1761 ms · f804502136.pdf
  3p    2 car    1405 ms · f305525896_EEtitleEEtitleend.pdf
  3p    2 car    1921 ms · f228386504.pdf
  2p    1 car     921 ms · f193129520_testps_fig1_dvi
… [4 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nrows=[json.loads(l) for l in open('work/ocr-seuil/classification.jsonl')]\nps=[r for r in rows if r['classe']=='pages_sans_texte']\nprint(\"octets total lot 645:\", round(sum((r['taille_octets'] or 0) for r in ps)/1e9,2), \"Go\")\nEOF", "description": "To … [84 caractères tronqués]`

  ```
octets total lot 645: 0.96 Go
  ```

### 🤖 Assistant

⏵ Recherche de l'usage de termes-ocr dans la recherche, puis ré-OCR des succès courts

- **bash** `{"command": "grep -rln \"termes-ocr\\|termes_ocr\" tools/ docs/ reports/ 2>/dev/null | head; echo \"---\"; grep -rn \"termes-ocr\" tools/*.py | head -5", "description": "Find search code using OCR terms", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
tools/__pycache__/recherche.cpython-313.pyc
tools/recherche.py
tools/ocr_termes.py
---
tools/ocr_termes.py:7:`work/dossier-vivant/termes-ocr.jsonl` — que `recherche.py --construire` ajoute à l'index BM25.
tools/ocr_termes.py:39:SORTIE = VIVANT / "termes-ocr.jsonl"
tools/recherche.py:43:TERMES_OCR = VIVANT / "termes-ocr.jsonl"
tools/recherche.py:109:    termes_ocr_f = vivant / "termes-ocr.jsonl"
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections\nrows=[json.loads(l) for l in open('work/dossier-vivant/ocr-index.jsonl')]\nok=[r for r in rows if r.get('valide')]\nbas=[r for r in ok if r['jetons']<=20]\nprint(\"succès jetons<=20:\", len(bas))\nfor r in bas: print(r['jetons'],'j',r['pages' … [258 caractères tronqués]`

  ```
succès jetons<=20: 28
15 j 1 p 530 ms · Software for Automation - Architecture, Integration, and Security/78986_dedi.pdf
17 j 1 p 844 ms · Divers/Biblio/My Kindle Content/Romeo_Layout_v100.pdf
16 j 1 p 742 ms · Divers/Biblio/My Kindle Content/MMA7361 Module Schematic .pdf
4 j 1 p 2460 ms · Divers/Biblio/My Kindle Content/4586-2.pdf
10 j 1 p 480 ms · f159621112_spectrum_eps.pdf
12 j 1 p 482 ms · f159571240_gamuts_eps.pdf
9 j 1 p 1379 ms · f167417136.pdf
7 j 1 p 806 ms · f168781728.pdf
17 j 1 p 947 ms · ue/001 Connaissance/001.0 Import General/001.0 WXX@DFROBOT-WXX, New Printout.pdf
4 j 40 p 8523 ms · ion/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf
4 j 1 p 2651 ms · on/000 Informatique/001 Connaissance/001.0 Import General/001.0 User, 4586-2.pdf
16 j 1 p 660 ms · Connaissance/001.0 Import General/001.0 Inconnu(e), MMA7361 Breakout v11.sch.pdf
6 j 1 p 1846 ms · nformatique/004 CS Linux/004.0 CS General/004.0 Inconnu(e) 2025, CarreMaison.pdf
3 j 1 p 1479 ms · ue/004 CS Linux/004.0 CS General/004.0 Inconnu(e) 2025, CarreMaison template.pdf
4 j 40 p 8699 ms · catalogue_OLD_20260419/Inconnu(e)/f1556658616 (350)/f1556658616 - Inconnu(e).pdf
16 j 1 p 784 ms 
… [1234 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ré-OCR des 28 succès courts et empreintes MD5 du lot (doublons exacts)

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"reocr_succes.py — le texte exact des 285 succès déjà acceptés mais très courts.\n\nPOURQUOI. Le seuil de 50 caractères a laissé entrer des documents à 50–200 caractères (quelques\njetons seulement). Pour chiffrer ce qu'un seuil plus HAUT (100, 200) exclurai … [1699 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-seuil/reocr_succes.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cat > work/ocr-seuil/dedup.py <<'EOF'\n#!/usr/bin/env python3\n\"\"\"dedup.py — les doublons exacts du lot « pages présentes, texte < 50 car. » (MD5).\"\"\"\nimport hashlib, json, pathlib\nfrom concurrent.futures import ThreadPoolExecutor\n\nRACINE = pathlib.Path(__file__).resolve().par … [1174 caractères tronqués]`

  ```
started background job bash-1509
  ```

- **bash** `{"command": "python3 work/ocr-seuil/reocr_succes.py", "description": "Re-OCR short accepted successes", "run_in_background": true, "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
started background job bash-1510
  ```

- **bash** `{"command": "sed -n 90,150p tools/recherche.py", "description": "Read search index construction", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
Un nom générique (`f254410784_New_PDF_Document.pdf`) porte le texte mais pas son titre : le
    garder perd le mot qui rend le document trouvable (mesuré sur le scan Mandarin)."""
    r = (relpath or "").lower()
    base = pathlib.Path(r).name
    generique = 1 if (re.match(r"f\d+", base) or "new_pdf_document" in base
                      or "document sans titre" in base or "inconnu" in base) else 0
    vieux = 1 if "catalogue_old" in r else 0
    return (generique, vieux, -len(r))


def construire(vivant=None, dedup=True):
    """Lit termes.jsonl et écrit l'index inversé (vocab, indptr, indices, tf, longueurs).

    Dédoublonnage par le **hash** (l'identité RSN) : les copies du même texte ne sont indexées
    qu'une fois, mais leurs **titres sont fusionnés** (le bonus de titre ×3) et le **meilleur
    chemin** est gardé — sinon on perd le titre qui porte la requête (mesuré : 0,8267 → 0,7083).
    """
    vivant = pathlib.Path(vivant) if vivant else VIVANT
    termes_f = vivant / "termes.jsonl"
    termes_ocr_f = vivant / "termes-ocr.jsonl"
    npz_f = vivant / "bm25.npz"
    meta_f = vivant / "bm25-meta.json"
    hashes = charger_hashes(vivant)
    lignes = list(open(termes_f, en
… [1487 caractères tronqués]
  ```

### 👤 Utilisateur

background job bash-1509 (bash: cat > work/ocr-seuil/dedup.py <<'EOF'
#!/usr/bin/env python3
"""dedup.py — les doublons exacts du lot « pages présentes, texte < 50 car. » (MD5)."""
import hashlib, json, pathlib
from concurrent.futures import ThreadPoolExecutor

RACINE = pathlib.Path(__file__).resolve().parent.parent.parent
rows = [json.loads(l) for l in open(RACINE/"work/ocr-seuil/classification.jsonl", encoding="utf-8")]
ps = [r for r in rows if r["classe"] == "pages_sans_texte"]

def md5(r):
    h = hashlib.md5()
    try:
        with open(r["path"], "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""):
                h.update(b)
        return r["id"], h.hexdigest()
    except Exception as e:
        return r["id"], "ERR:" + str(e)[:40]

with ThreadPoolExecutor(max_workers=6) as ex:
    sig = dict(ex.map(md5, ps))
out = [{**r, "md5": sig.get(r["id"])} for r in ps]
(RACINE/"work/ocr-seuil/dedup.json").write_text(json.dumps(out, ensure_ascii=False))
from collections import Counter
c = Counter(x["md5"] for x in out)
print("lignes:", len(out), "· empreintes distinctes:", len(c), "· doublons:", len(out)-len(c))
print("groupes >1:", sum(1 for v in c.values() if v > 1), "· plus gros:", c.most_common(1)[0][1])
EOF
python3 work/ocr-seuil/dedup.py) finished [status: completed, exit code: 0]. Read its output with job_output.

### 👤 Utilisateur

background job bash-1470 (bash: python3 work/ocr-seuil/reocr.py --shard 0/2 --budget 780) finished [status: completed, exit code: 0]. Read its output with job_output.

### 👤 Utilisateur

background job bash-1510 (bash: python3 work/ocr-seuil/reocr_succes.py) finished [status: completed, exit code: 1]. Read its output with job_output.

### 🤖 Assistant

⏵ Collecte des résultats: doublons, shard 0, et l'erreur du ré-OCR des succès

- **job_output** `{"job_id": "bash-1509"}`

  ```
lignes: 645 · empreintes distinctes: 617 · doublons: 28
groupes >1: 11 · plus gros: 5
[status: completed, exit code: 0]
  ```

- **job_output** `{"job_id": "bash-1470"}`

  ```
shard 0/2 : 323 documents à ré-OCRer
[10/323] 10 ok · 6 s
[20/323] 20 ok · 13 s
[30/323] 30 ok · 17 s
[40/323] 40 ok · 23 s
[50/323] 50 ok · 30 s
[60/323] 60 ok · 36 s
[70/323] 70 ok · 41 s
[80/323] 80 ok · 46 s
[90/323] 90 ok · 53 s
[100/323] 100 ok · 57 s
[110/323] 110 ok · 61 s
[120/323] 120 ok · 66 s
[130/323] 130 ok · 71 s
[140/323] 140 ok · 76 s
[150/323] 150 ok · 80 s
[160/323] 160 ok · 85 s
[170/323] 170 ok · 89 s
[180/323] 180 ok · 94 s
[190/323] 190 ok · 98 s
[200/323] 200 ok · 103 s
[210/323] 210 ok · 107 s
[220/323] 220 ok · 113 s
[230/323] 230 ok · 117 s
[240/323] 240 ok · 122 s
[250/323] 250 ok · 126 s
[260/323] 260 ok · 130 s
[270/323] 270 ok · 134 s
[280/323] 280 ok · 140 s
[290/323] 290 ok · 144 s
[300/323] 300 ok · 149 s
[310/323] 310 ok · 173 s
[320/323] 320 ok · 204 s
fin shard 0/2 : 323 mesurés · 220 s
[stderr]
Syntax Error: Invalid XRef entry 3924
Internal Error: xref num 3924 not found but needed, try to reconstruct
Syntax Error: Invalid XRef entry 3924
Syntax Error: Weird page contents
Syntax Error: Invalid XRef entry 27
Internal Error: xref num 27 not found but needed, try to reconstruct
Syntax Error: Invalid XRef entry 27
Syntax Error: XObject 'Fm1' is wro
… [48733 caractères tronqués]
  ```

- **job_output** `{"job_id": "bash-1510"}`

  ```
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-seuil/reocr_succes.py", line 16, in <module>
    from work.ocr_seuil.reocr import ocr_pages  # noqa: E402
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'work.ocr_seuil'
[status: completed, exit code: 1]
  ```

- **job_output** `{"job_id": "bash-1471"}`

  ```
shard 1/2 : 322 documents à ré-OCRer
[10/322] 10 ok · 16 s
[20/322] 20 ok · 21 s
[30/322] 30 ok · 30 s
[40/322] 40 ok · 35 s
[50/322] 50 ok · 45 s
[60/322] 60 ok · 50 s
[70/322] 70 ok · 55 s
[80/322] 80 ok · 60 s
[90/322] 90 ok · 65 s
[100/322] 100 ok · 69 s
[110/322] 110 ok · 74 s
[120/322] 120 ok · 79 s
[130/322] 130 ok · 83 s
[140/322] 140 ok · 88 s
[150/322] 150 ok · 93 s
[160/322] 160 ok · 97 s
[170/322] 170 ok · 101 s
[180/322] 180 ok · 105 s
[190/322] 190 ok · 109 s
[200/322] 200 ok · 113 s
[210/322] 210 ok · 118 s
[220/322] 220 ok · 122 s
[230/322] 230 ok · 128 s
[240/322] 240 ok · 133 s
[250/322] 250 ok · 137 s
[260/322] 260 ok · 141 s
[270/322] 270 ok · 146 s
[280/322] 280 ok · 165 s
[290/322] 290 ok · 170 s
[300/322] 300 ok · 174 s
[310/322] 310 ok · 192 s
[320/322] 320 ok · 218 s
[stderr]
Syntax Error: Invalid XRef entry 0
Syntax Error: Missing 'endstream' or incorrect stream length
Internal Error: xref num 1457 not found but needed, try to reconstruct
Syntax Error: Invalid XRef entry 0
Syntax Error: Missing 'endstream' or incorrect stream length
Syntax Error: Weird page contents
Syntax Error: Weird page contents
Syntax Error: Weird page contents
Syntax Error: Weird pag
… [48730 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction de l'import et relance du ré-OCR des succès courts; analyse du lot complet

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -i \"s|from work.ocr_seuil.reocr import ocr_pages|sys.path.insert(0, str(RACINE / 'work/ocr-seuil'))\\nfrom reocr import ocr_pages|\" work/ocr-seuil/reocr_succes.py && python3 work/ocr-seuil/reocr_succes.py 2>/dev/null", "descrip … [138 caractères tronqués]`

  ```
started background job bash-1512
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections, statistics\nrows=[]\nfor k in (0,1):\n    for l in open(f'work/ocr-seuil/reocr-{k}.jsonl'):\n        rows.append(json.loads(l))\nids=set(r['id'] for r in rows)\nprint(\"mesurés:\", len(rows), \"· ids distincts:\", len(ids))\nerr=[r for r in r … [1133 caractères tronqués]`

  ```
mesurés: 645 · ids distincts: 645
erreurs: Counter()
n: 645
0 car: 520 (80.6%)
1-9: 44 (6.8%)
10-19: 55
20-29: 7
30-49: 19
>=50: 0
max: 48 · médiane: 0 · moyenne: 3.0
car total cumulé: 1909
ms total: 457 s

== textes non vides, par longueur ==
 48 car · 7837c7f04affe684 · Full Color 08 06 04 02 00 Converted to grayscale
 45 car · 528bf0782af67efc · Android Continuous Integration And Deployment
 45 car · 6ae26b4c918c4db8 · Android Continuous Integration And Deployment
 45 car · d43e06ceea8fd97a · Android Continuous Integration And Deployment
 45 car · e3b2c019c4d6e54d · Android Continuous Integration And Deployment
 45 car · 0769f1629172b32e · Android Continuous Integration And Deployment
 39 car · 11a41bbca7438f67 ·                                        
 39 car · 8686a66cee356e5c ·                                        
 39 car · c4bbad80af5c607b ·                                        
 39 car · 91defcbe6f4a2bad ·                                        
 39 car · 2988907eec5bf077 ·                                        
 38 car · b6ad293475b5fcc2 · Printer Test Page UNIX PRINTING SYSTEM
 34 car · 421bda46ac2fc80f · Pie Sam 21:02 | Pyramide proximite
 34 car · 2752e023596d82c5
… [912 caractères tronqués]
  ```

### 👤 Utilisateur

background job bash-1471 (bash: python3 work/ocr-seuil/reocr.py --shard 1/2 --budget 780) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Vérification des 14 pdfinfo en délai (sont-ils vraiment sans pages ?)

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"verifier_delais.py — les 14 pdfinfo en délai : vraiment sans pages, ou seulement lents ?\n\nPOURQUOI. `etat_ocr.py` classe « sans pages » tout PDF dont `pdfinfo` échoue (délai 20 s). Un\nPDF de 1,3 Go peut dépasser le délai sans être corrompu. On refait pdf … [2204 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-seuil/verifier_delais.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "python3 work/ocr-seuil/verifier_delais.py 2>/dev/null", "description": "Verify timeout docs with long pdfinfo and gs", "run_in_background": true, "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
started background job bash-1526
  ```

### 👤 Utilisateur

background job bash-1512 (bash: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -i "s|from work.ocr_seuil.reocr import ocr_pages|sys.path.insert(0, str(RACINE / 'work/ocr-seuil'))\nfrom reocr import ocr_pages|" work/ocr-seuil/reocr_succes.py && python3 work/ocr-seuil/reocr_succes.py 2>/dev/null) finished [status: completed, exit code: 0]. Read its output with job_output.

- **job_output** `{"job_id": "bash-1512"}`

  ```
succès courts : 28 · chemins : 28
[1/28] 113 car · 601 ms
[2/28] 131 car · 896 ms
[3/28] 148 car · 687 ms
[4/28] 51 car · 2655 ms
[5/28] 99 car · 483 ms
[6/28] 71 car · 400 ms
[7/28] 101 car · 1407 ms
[8/28] 56 car · 743 ms
[9/28] 131 car · 895 ms
[10/28] 53 car · 8589 ms
[11/28] 51 car · 2572 ms
[12/28] 148 car · 758 ms
[13/28] 88 car · 1964 ms
[14/28] 69 car · 1477 ms
[15/28] 53 car · 8467 ms
[16/28] 148 car · 747 ms
[17/28] 69 car · 1488 ms
[18/28] 88 car · 1925 ms
[19/28] 51 car · 2681 ms
[20/28] 131 car · 962 ms
[21/28] 51 car · 2586 ms
[22/28] 148 car · 685 ms
[23/28] 53 car · 8766 ms
[24/28] 53 car · 8584 ms
[25/28] 88 car · 1920 ms
[26/28] 69 car · 1544 ms
[27/28] 131 car · 934 ms
[28/28] 53 car · 8609 ms
fin : 74 s
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Calcul de la redondance texte OCR / nom de fichier et des cumuls par seuil

- **bash** `{"command": "python3 - <<'EOF'\nimport json, re, collections, statistics\n# textes mesurés\nmes={}\nfor k in (0,1):\n    for l in open(f'work/ocr-seuil/reocr-{k}.jsonl'):\n        d=json.loads(l); mes[d['id']]=d\ncls={json.loads(l)['id']: json.loads(l) for l in open('work/ocr-seuil/classification.js … [1959 caractères tronqués]`

  ```
total lignes: 645

== cumuls par seuil (lignes / uniques md5 / caractères / car par doc) ==
seuil   1 : 125 lignes · 109 uniques ·  1909 car ·  15.3 car/doc ·  83 mots hors chemin
seuil   5 : 109 lignes ·  93 uniques ·  1869 car ·  17.1 car/doc ·  77 mots hors chemin
seuil  10 :  81 lignes ·  67 uniques ·  1658 car ·  20.5 car/doc ·  74 mots hors chemin
seuil  20 :  26 lignes ·  16 uniques ·   898 car ·  34.5 car/doc ·  51 mots hors chemin
seuil  30 :  19 lignes ·   9 uniques ·   727 car ·  38.3 car/doc ·  40 mots hors chemin
seuil  50 :   0 lignes ·   0 uniques ·     0 car ·   0.0 car/doc ·   0 mots hors chemin
seuil 100 :   0 lignes ·   0 uniques ·     0 car ·   0.0 car/doc ·   0 mots hors chemin
seuil 200 :   0 lignes ·   0 uniques ·     0 car ·   0.0 car/doc ·   0 mots hors chemin

== non vides: mots du texte déjà dans le chemin ==
125 textes non vides · 51 n'ajoutent AUCUN mot au chemin
mots nouveaux: médiane 0 · somme 83

== 10 plus riches : chemin + texte + mots nouveaux ==
 48 car · 4 nouveaux ['color', 'converted', 'full', 'grayscale'] · 'Full Color 08 06 04 02 00 Converted to grayscale'
        f159485104_Color2Gray_eps.pdf
 45 car · 5 nouveaux ['and', 'android', 'continu
… [1993 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Examen des 28 succès courts (51–148 car.) pour juger le seuil haut

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nidx={json.loads(l)['id']: json.loads(l) for l in open('work/dossier-vivant/ocr-index.jsonl')}\nrows=[json.loads(l) for l in open('work/ocr-seuil/reocr-succes.jsonl')]\nprint(\"n:\", len(rows), \"· erreurs:\", sum(1 for r in rows if r.get('erreur')))\nfor  … [580 caractères tronqués]`

  ```
n: 28 · erreurs: 0
  51 car · 4j · '2 22 | | 8MHzZ ATMEGA328P K103603BS = HOT 2578AY-AT'
        Divers/Biblio/My Kindle Content/4586-2.pdf
  51 car · 4j · '2 22 | | 8MHzZ ATMEGA328P K103603BS = HOT 2578AY-AT'
        collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 User, 4586-2.pdf
  51 car · 4j · '2 22 | | 8MHzZ ATMEGA328P K103603BS = HOT 2578AY-AT'
        LD_20260419/Windows 9x_NT_2000_XP User/No Title (427)/No Title - Windows 9x_NT_2000_XP User.pdf
  51 car · 4j · '2 22 | | 8MHzZ ATMEGA328P K103603BS = HOT 2578AY-AT'
        catalogue/Inconnu(e)/4586-2 (169)/4586-2 - Inconnu(e).pdf
  53 car · 4j · 'COOL FREE  NEW   sos'
        collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf
  53 car · 4j · 'COOL FREE  NEW   sos'
        catalogue_OLD_20260419/Inconnu(e)/f1556658616 (350)/f1556658616 - Inconnu(e).pdf
  53 car · 4j · 'COOL FREE  NEW   sos'
        catalogue/Inconnu(e)/f1556658616 (4448)/f1556658616 - Inconnu(e).pdf
  53 car · 4j · 'COOL FREE  NEW   sos'
        catalogue/Inconnu(e)/001.0 f1556658616 (5348)/001.0 f1556658616 - Inconnu(e).pdf
  53 car · 4j · 'COOL FREE  NEW   sos'
        catalogue/Document sans titre
… [3197 caractères tronqués]
  ```

- **job_output** `{"job_id": "bash-1526"}`

  ```
14 délais à vérifier
5ed8bf62c18e6cd8 · pdfinfo None p en 4.0 s · gs None p · alités/f314172880_Application_Security_in_NET_Succinctly.pdf
9412db21dff2ae7d · pdfinfo None p en 15.3 s · gs None p · ue_et_Généralités/Ian_Sommerville_-_Software_Engineering.pdf
82d76515d11b94f3 · pdfinfo None p en 15.5 s · gs None p · Ian_Sommerville_-_Software_Engineering.pdf
72eb7137a66fa98b · pdfinfo None p en 4.1 s · gs None p · f314172880_Application_Security_in_NET_Succinctly.pdf
144bd1e938197f37 · pdfinfo None p en 5.9 s · gs None p · f726053912_Communication_lectronique.pdf
295da89cd9c715ce · pdfinfo None p en 7.8 s · gs None p · f862557184_Evernote.pdf
[status: running]
  ```

### 🤖 Assistant

⏵ Synthèse chiffrée: écriture du JSON de résultats avec seuils, échantillon et coûts

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"analyser.py — la synthèse chiffrée de la décision de seuil (reports/ocr-seuil.json).\n\nLit : work/dossier-vivant/ocr-index.jsonl, work/ocr-seuil/classification.jsonl,\nwork/ocr-seuil/reocr-{0,1}.jsonl, work/ocr-seuil/reocr-succes.jsonl,\nwork/ocr-seuil/ded … [8110 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-seuil/analyser.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **job_output** `{"job_id": "bash-1526"}`

  ```
7ef15282c1abc2bb · pdfinfo None p en 120.0 s · gs None p · f25264176_pdfoutlinetext.pdf
e16e5d7484a052e9 · pdfinfo None p en 38.1 s · gs None p · f476011088_Íå_î÷åíü_êðàòêîå.pdf
ca8b0d970fec873d · pdfinfo None p en 10.6 s · gs None p · f477118168_Valgrind_Documentation.pdf
[status: running]
  ```

### 🤖 Assistant

⏵ Génération du JSON de résultats, puis rédaction de la fiche

- **bash** `{"command": "python3 work/ocr-seuil/analyser.py 2>&1 | tail -60", "description": "Run analysis and write JSON", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
"car_par_doc": 17.1,
  "mots_hors_chemin": 77,
  "dont_nombre_ajoute_au_corpus_actuel": 0
 },
 {
  "seuil": 10,
  "lignes": 81,
  "uniques_md5": 67,
  "car_total": 1658,
  "car_par_doc": 20.5,
  "mots_hors_chemin": 74,
  "dont_nombre_ajoute_au_corpus_actuel": 0
 },
 {
  "seuil": 20,
  "lignes": 26,
  "uniques_md5": 16,
  "car_total": 898,
  "car_par_doc": 34.5,
  "mots_hors_chemin": 51,
  "dont_nombre_ajoute_au_corpus_actuel": 0
 },
 {
  "seuil": 30,
  "lignes": 19,
  "uniques_md5": 9,
  "car_total": 727,
  "car_par_doc": 38.3,
  "mots_hors_chemin": 40,
  "dont_nombre_ajoute_au_corpus_actuel": 0
 },
 {
  "seuil": 50,
  "lignes": 0,
  "uniques_md5": 0,
  "car_total": 0,
  "car_par_doc": 0,
  "mots_hors_chemin": 0,
  "dont_nombre_ajoute_au_corpus_actuel": 0
 },
 {
  "seuil": 100,
  "lignes": 0,
  "uniques_md5": 0,
  "car_total": 0,
  "car_par_doc": 0,
  "mots_hors_chemin": 0,
  "dont_nombre_ajoute_au_corpus_actuel": 0
 },
 {
  "seuil": 200,
  "lignes": 0,
  "uniques_md5": 0,
  "car_total": 0,
  "car_par_doc": 0,
  "mots_hors_chemin": 0,
  "dont_nombre_ajoute_au_corpus_actuel": 0
 }
]
écrit reports/ocr-seuil.json
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/ocr-seuil.json'))\nprint(\"campagne:\", d['campagne'])\nprint(\"cout:\", d['cout'])\nprint(\"classes:\", {k:{kk:vv for kk,vv in v.items() if kk!='sources'} for k,v in d['classification']['classes'].items()})\nprint(\"lot:\", {k:v … [547 caractères tronqués]`

  ```
campagne: {'attendus': 1232, 'succes': 285, 'erreurs': 947, 'ms_echecs_s': 791.4, 'ms_succes_s': 15885.2}
cout: {'reocr_645_s': 457.4, 'reocr_645_s_par_doc': 0.71, 'campagne_echecs_s': 791.4, 'campagne_echecs_s_par_doc': 0.84, 'campagne_succes_s': 15885.2, 'pages_du_lot': 1266, 's_par_page_lot': 0.36}
classes: {'pages_sans_texte': {'lignes': 645, 'pages': {'somme': 1266, 'mediane': 1, 'max': 96, 'une_page': 628}, 'octets_somme': 961525018, 'timeouts_pdfinfo': 0}, 'sans_pages': {'lignes': 211, 'pages': {'somme': 0, 'mediane': 0, 'max': 0, 'une_page': 0}, 'octets_somme': 11536940225, 'timeouts_pdfinfo': 14}, 'page_minuscule': {'lignes': 91, 'pages': {'somme': 91, 'mediane': 1, 'max': 1, 'une_page': 91}, 'octets_somme': 269919647, 'timeouts_pdfinfo': 0}}
lot: {'n': 645, 'car_total': 1909, 'distribution': {'0': 520, '1-9': 44, '10-19': 55, '20-29': 7, '30-49': 19, '>=50': 0}, 'uniques_md5': 617, 'doublons_md5': 28, 'mots_texte': 198, 'mots_hors_chemin': 83, 'textes_non_vides_sans_mot_nouveau': 51}
succes_courts: {'n': 28, 'car': {'min': 51, 'mediane': 79.5, 'max': 148, 'somme': 2496, '<=100': 18, '<=150': 28}, 'part_jetons': 0.00062}
delais: []
hasard10: [(0, ''), (0, ''), (0, ''), (0,
… [109 caractères tronqués]
  ```

- **job_output** `{"job_id": "bash-1526"}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Contrôle négatif : ré-OCR à 300 dpi de 3 documents « prometteurs »

- **bash** `{"command": "cat > work/ocr-seuil/controle_300dpi.py <<'EOF'\n#!/usr/bin/env python3\n\"\"\"Contrôle négatif : les 3 documents les plus « prometteurs » du lot, à 300 dpi.\n\nSi le texte apparaît à 300 dpi alors qu'il est absent à 150, le verdict « bruit » est faux :\nc'est le DPI qui manquait, pas l … [1527 caractères tronqués]`

  ```
started background job bash-1570
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/ocr-seuil.json'))\nprint(\"plus riches:\")\nfor x in d['lot_pages_sans_texte']['plus_riches_10']:\n    print(f\"  {x['car']:3d} {x['texte'][:55]!r} · {x['relpath'][-55:]}\")\nprint(\"\\nsucces courts textes (échantillon):\")\nfor … [219 caractères tronqués]`

  ```
plus riches:
   48 'Full Color 08 06 04 02 00 Converted to grayscale' · f159485104_Color2Gray_eps.pdf
   45 'Android Continuous Integration And Deployment' · Divers/Biblio/My Kindle Content/CI.pdf
   45 'Android Continuous Integration And Deployment' · giciels/005.276 Tests DevOps/005.276 Inconnu(e), CI.pdf
   45 'Android Continuous Integration And Deployment' · [Inconnu(e)] CI (1827)/[Inconnu(e)] CI - Inconnu(e).pdf
   45 'Android Continuous Integration And Deployment' · catalogue/Inconnu(e)/CI (336)/CI - Inconnu(e).pdf
   45 'Android Continuous Integration And Deployment' · u(e), CI (6299)/005.276 Inconnu(e), CI - Inconnu(e).pdf
   39 '' · Kindle Content/Make a Mind-Controlled Arduino Robot.pdf
   39 '' · Controlled Arduino Robot Use Your Brain as a Remote.pdf
   39 '' · 381 Inconnu(e), Make a Mind-Controlled - Inconnu(e).pdf
   39 '' · )/Make a Mind-Controlled Arduino Robot - Inconnu(e).pdf

succes courts textes (échantillon):
  113 'Copyrighted Materials Copyright © 2005 ISA Retrieved from ww'
  131 'i i LEROBOT uuu. DF Robot. com rs nt x cree secs LON Sorry a'
  148 '8 ii ü XOUT YOUT ZOUT uss UDD SLEEP ac GSELECT st TITLE: MMA'
   51 '2 22 | | 8MHzZ ATMEGA328P K103603BS = HOT 
… [148 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Collecte du contrôle 300 dpi et des délais, puis rédaction finale

- **job_output** `{"job_id": "bash-1570"}`

  ```
Arduino Robot 96 p (39 car à 150 dpi) · 3 pages à 300 dpi · 0 car
Mathematica Bessis 31 p · 3 pages à 300 dpi · 0 car
[status: completed, exit code: 0]
  ```

- **job_output** `{"job_id": "bash-1526"}`

  ```
453d41d070917d10 · pdfinfo None p en 120.0 s · gs None p · f338519000_y¤·–_U_ÓÒ__MZ[QWV.pdf
6bc1dac9fa54a7f3 · pdfinfo None p en 32.3 s · gs None p · f392711592_Release_Notes_for_the_DocBook_XSL_Stylesheets.pdf
c602d40ab23e8d79 · pdfinfo None p en 24.3 s · gs None p · _c_t_i_o_n_-_n_e_u_t_r_a_l_-_s_h_a_r_i_n_g_f_o_r_p_a_r_t.pdf
41c00313f1cad09a · pdfinfo 1 p en 6.0 s · gs None p · f305637664.pdf
[status: running]
  ```

### 👤 Utilisateur

background job bash-1570 (bash: cat > work/ocr-seuil/controle_300dpi.py <<'EOF'
#!/usr/bin/env python3
"""Contrôle négatif : les 3 documents les plus « prometteurs » du lot, à 300 dpi.

Si le texte apparaît à 300 dpi alors qu'il est absent à 150, le verdict « bruit » est faux :
c'est le DPI qui manquait, pas le texte. Page 1 seulement (et 3 pages pour le livre Arduino).
"""
import json, pathlib, subprocess, sys, tempfile
R = pathlib.Path(__file__).resolve().parent.parent.parent
OCR = R/"work/ocr/root/usr/bin/tesseract"
cible = [
 ("11a41bbca7438f67", "Arduino Robot 96 p (39 car à 150 dpi)", 3),
 ("1e0bb7f9d4bde5d3", "Mathematica Bessis 31 p", 3),
]
# retrouver les ids par mot du chemin
cls = {json.loads(l)["id"]: json.loads(l) for l in open(R/"work/ocr-seuil/classification.jsonl")}
for ident, quoi, n in cible:
    p = cls.get(ident, {}).get("path")
    if not p:
        for i, c in cls.items():
            if quoi.split()[0].lower() in c["relpath"].lower():
                p, ident = c["path"], i
                break
    if not p:
        print(quoi, ": chemin introuvable"); continue
    tmp = pathlib.Path(tempfile.mkdtemp())
    subprocess.run(["pdftoppm","-f","1","-l",str(n),"-r","300","-png",p,str(tmp/"p")], timeout=300)
    total = 0
    for img in sorted(tmp.glob("p-*.png")):
        r = subprocess.run([str(OCR),str(img),"-","-l","fra+eng"], capture_output=True, text=True, timeout=240)
        total += len(" ".join(r.stdout.split()))
    print(f"{quoi} · {len(list(tmp.glob('p-*.png')))} pages à 300 dpi · {total} car", flush=True)
EOF
python3 work/ocr-seuil/controle_300dpi.py 2>/dev/null) finished [status: completed, exit code: 0]. Read its output with job_output.

- **write** `{"content": "# Le seuil des textes courts — 645 documents, 1 909 caractères, aucun au-delà de 48 : garder 50\n\n> **Ligne** : **R4.4** (vision/OCR, scans réels) · **D** (données du dossier vivant) · **Date** :\n> 2026-12-01 · **Statut** : ✅ **décision mesurée** — le seuil de la campagne reste **50\n … [12949 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 👤 Utilisateur

background job bash-1526 (bash: python3 work/ocr-seuil/verifier_delais.py 2>/dev/null) finished [status: completed, exit code: 0]. Read its output with job_output.

- **job_output** `{"job_id": "bash-1526"}`

  ```
cb48c1b408315b19 · pdfinfo None p en 23.3 s · gs None p · f1419804984.pdf
écrit work/ocr-seuil/delais.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nd=json.load(open('work/ocr-seuil/delais.json'))\nprint(\"n:\", len(d))\nfor x in d: print(x['pdfinfo_pages'], x['pdfinfo_s'], x['gs_pages'], '·', x['relpath'][-55:])\nEOF", "description": "Read final d … [77 caractères tronqués]`

  ```
n: 14
None 4.0 None · s/f314172880_Application_Security_in_NET_Succinctly.pdf
None 15.3 None · _Généralités/Ian_Sommerville_-_Software_Engineering.pdf
None 15.5 None · Ian_Sommerville_-_Software_Engineering.pdf
None 4.1 None · f314172880_Application_Security_in_NET_Succinctly.pdf
None 5.9 None · f726053912_Communication_lectronique.pdf
None 7.8 None · f862557184_Evernote.pdf
None 120.0 None · f25264176_pdfoutlinetext.pdf
None 38.1 None · f476011088_Íå_î÷åíü_êðàòêîå.pdf
None 10.6 None · f477118168_Valgrind_Documentation.pdf
None 120.0 None · f338519000_y¤·–_U_ÓÒ__MZ[QWV.pdf
None 32.3 None · 11592_Release_Notes_for_the_DocBook_XSL_Stylesheets.pdf
None 24.3 None · i_o_n_-_n_e_u_t_r_a_l_-_s_h_a_r_i_n_g_f_o_r_p_a_r_t.pdf
1 6.0 None · f305637664.pdf
None 23.3 None · f1419804984.pdf
  ```

### 🤖 Assistant

⏵ Vérification des volumes « sans pages » et mise à jour du JSON avec les 14 délais

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections, re\nrows=[json.loads(l) for l in open('work/ocr-seuil/classification.jsonl')]\nsp=[r for r in rows if r['classe']=='sans_pages']\nfor src in ('pdf','Biblio','Bibliotheque'):\n    xs=[r for r in sp if r['source']==src]\n    print(src, len(xs), … [700 caractères tronqués]`

  ```
pdf 148 lignes · 9.32 Go
Biblio 49 lignes · 0.09 Go
Bibliotheque 14 lignes · 2.13 Go
bibliothèque: 63 lignes · 51 noms de base distincts
[('will.blyth.-.paper.magic - inconnu(e)', 2), ('index', 2), ('f167315992 - inconnu(e)', 2), ('f167319384 - inconnu(e)', 2), ('f167322840 - inconnu(e)', 2), ('f167326744 - inconnu(e)', 2), ('f167331712 - inconnu(e)', 2), ('f167338008 - inconnu(e)', 2), ('f167343608 - inconnu(e)', 2), ('f800267832 - inconnu(e)', 2), ('inconnu(e), raspberry pi cookbook f - inconnu(e)', 2), ('inconnu(e), raspberry pi cookbook - inconnu(e)', 2)]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nded={d['id']:d for d in json.load(open('work/ocr-seuil/dedup.json'))}\ncls=[json.loads(l) for l in open('work/ocr-seuil/classification.jsonl')]\nps=[r for r in cls if r['classe']=='pages_sans_texte' and r['source']!='pdf']\nprint(\"lignes biblio:\", len(p … [507 caractères tronqués]`

  ```
lignes biblio: 40 · md5 uniques: 12
multi-pages: 17 Counter({'pdf': 9, 'Biblio': 7, 'Bibliotheque': 1})
96 Bibliotheque o/My Kindle Content/Make a Mind-Controlled Arduino Robot.pdf
96 Biblio Mind-Controlled Arduino Robot Use Your Brain as a Remote.pdf
96 Biblio /621.381 Inconnu(e), Make a Mind-Controlled - Inconnu(e).pdf
96 Biblio  (979)/Make a Mind-Controlled Arduino Robot - Inconnu(e).pdf
96 Biblio /621.381 Karvinen 2012, Make a Mind-Control - Inconnu(e).pdf
31 Biblio hematiques/510 Inconnu(e) 2026, Mathematica David Bessis.pdf
31 Biblio /510 Inconnu(e) 2026, Mathematica David Bes - Inconnu(e).pdf
31 Biblio /510 Inconnu(e) 2026, Mathematica David Bes - Inconnu(e).pdf
29 pdf f393610040.pdf
8 pdf f192555760.pdf
6 pdf f193272728.pdf
6 pdf f220565584.pdf
4 pdf f159755768_basem3-1.eps.pdf
4 pdf f804502136.pdf
3 pdf f305525896_EEtitleEEtitleend.pdf
3 pdf f228386504.pdf
2 pdf f193129520_testps_fig1_dvi.pdf
  ```

### 🤖 Assistant

⏵ Correction des chiffres vérifiés dans la fiche (12 uniques, 14/14 délais, 9,3 Go)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "old_string": "**Les 40 lignes de bibliothèque se réduisent à 8 documents uniques** : *Taxonomie de Bloom*\n(×5 copies, 1 p), *Make a Mind-Controlled Arduino Robot* (×5, 96 p), *CI* (×5, 1 p),\n*Mathematica … [515 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "old_string": "`f159755768_basem3-1.eps.pdf`, `f25264176_pdfoutlinetext.pdf`. Un seul document du lot est\nmulti-page et réel : `f393610040.pdf` (29 p) ; encore rend-il 34 caractères (« CCI TT »).", "new_st … [286 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "new_string": "| **50 (actuel)** | **0** | **0** | **0** | — | **0** | **0** | **0** |\n| **100** | 0 | 0 | 0 | — | 0 | 0 | 0 (+18 mesurés) |\n| **200** | 0 | 0 | 0 | — | 0 | 0 | 0 (+28 mesurés) |\n\n*Les d … [376 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "new_string": "**Les 211 « sans pages »** : 14 étaient des délais `pdfinfo`. Vérifiés à 120 s + `gs` :\n**13/14 sans pages, 1 avec 1 page** (`f305637664.pdf`). Donc la classe est solide, mais « sans\npages  … [336 caractères tronqués]`

  ```
Error: old_string was not found in "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md"
  ```

- **bash** `{"command": "grep -n \"12/13\\|13/14\\|sans pages » \\|2,5 Go\\|une vingtaine\\|0,08 %\" reports/rapport-ocr-seuil.md", "description": "Locate remaining corrections", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
157:   **12/13 sans pages, 1 avec 1 page**. Donc la classe est solide, mais « sans pages » n'est
168:  documents pour 0,08 % de texte, et un risque de faux positifs BM25 sur des mots génériques
184:**Re-télécharger les 211 « sans pages » ? Oui, mais pas tous.** 148 sont des `f*.pdf` (corpus
185:d'épreuves, 2,5 Go de fichiers cassés) : les re-télécharger n'a pas de sens. **63 lignes sont
186:des livres de bibliothèque** (une vingtaine de titres : *Software Engineering* de Sommerville
199:- **Le dernier délai** (`f1419804984.pdf`, 2 Go) n'était pas vérifié à l'écriture : 13/14.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "offset": 152, "limit": 55}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md</path>
<type>file</type>
<content>
152:    présent dans le chemin peut manquer à l'index (le chemin est tokenisé, pas le contenu).
153: 5. **Le banc de recherche est n = 5** (MRR@10 0,0 → 0,75 après OCR → 0,9 après dédoublonnage).
154:    Il ne permet **pas** de mesurer l'effet marginal de 50 mots sur 17 537 documents : ce chiffre
155:    n'existe pas, et je ne l'invente pas.
156: 6. **Les 211 « sans pages »** : 14 étaient des délais `pdfinfo`. Vérifiés à 120 s + `gs` :
157:    **12/13 sans pages, 1 avec 1 page**. Donc la classe est solide, mais « sans pages » n'est
158:    pas synonyme de « corrompu » — un PDF peut être lisible et lent.
159: 7. **Le corpus `f*.pdf` est jugé « épreuves » sur ses noms** (`foo`, `EEtitleEEtitleend`,
160:    `testps_fig1_dvi`) : c'est une inférence forte, pas une preuve d'origine.
161: 
162: ## 7. Décision : garder 50 — et deux actions qui ne sont pas des seuils
163: 
164: **Seuil recommandé : 50 caractères, inchangé.** Pourquoi :
165: - **Descendre ne rapporte presque rien** : à 10, 81 documents (67 uniques) pour **1 658
166:   caractères** (20,5 par document) et **~50
… [2853 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nsucc=[json.loads(l) for l in open('work/ocr-seuil/reocr-succes.jsonl')]\n# md5 des fichiers des 28 succès courts\nimport hashlib, pathlib\nidx={json.loads(l)['id']: json.loads(l) for l in open('work/dossier-vivant/index.jsonl')}\nsigs=set()\nfor r in succ … [666 caractères tronqués]`

  ```
28 lignes · md5 uniques: 11
18 lignes <=100 · md5 uniques: 7
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "new_string": "6. **Les 211 « sans pages »** : 14 étaient des délais `pdfinfo`. Vérifiés à 120 s + `gs` :\n   **13/14 sans pages, 1 avec 1 page** (`f305637664.pdf`). Donc la classe est solide, mais « sans\n … [354 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "new_string": "- **Descendre ne rapporte presque rien** : à 10, 81 documents (67 uniques) pour **1 658\n  caractères** (20,5 par document) et **~50 mots nouveaux** utiles ; 51 des 125 textes non vides\n  n' … [636 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "new_string": "**Re-télécharger les 211 « sans pages » ? Oui, mais pas tous.** 148 sont des `f*.pdf` (corpus\nd'épreuves, **9,3 Go** de fichiers cassés) : les re-télécharger n'a pas de sens. **63 lignes son … [843 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "new_string": "- **Les 5 documents de 96 p** ne sont pas lus au-delà de 40 pages ; leur vide à 300 dpi sur\n  3 pages suffit à les classer, pas à prouver que les 96 pages sont vides.", "old_string": "- **Le … [255 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Régénération du JSON avec les 14 délais vérifiés et contrôle final

- **bash** `{"command": "python3 work/ocr-seuil/analyser.py >/dev/null 2>&1; python3 - <<'EOF'\nimport json\nd=json.load(open('reports/ocr-seuil.json'))\nprint(\"clés:\", list(d))\nprint(\"classes:\", {k:v['lignes'] for k,v in d['classification']['classes'].items()})\nprint(\"delais:\", len(d['classification'][ … [626 caractères tronqués]`

  ```
clés: ['date', 'campagne', 'classification', 'lot_pages_sans_texte', 'succes', 'succes_courts', 'cout']
classes: {'pages_sans_texte': 645, 'sans_pages': 211, 'page_minuscule': 91}
delais: 14
lot: 645 1909 {'0': 520, '1-9': 44, '10-19': 55, '20-29': 7, '30-49': 19, '>=50': 0}
seuils: [(1, 125, 109, 1909), (5, 109, 93, 1869), (10, 81, 67, 1658), (20, 26, 16, 898), (30, 19, 9, 727), (50, 0, 0, 0), (100, 0, 0, 0), (200, 0, 0, 0)]
succes courts: 28 {'min': 51, 'mediane': 79.5, 'max': 148, 'somme': 2496, '<=100': 18, '<=150': 28}
cout: {'reocr_645_s': 457.4, 'reocr_645_s_par_doc': 0.71, 'campagne_echecs_s': 791.4, 'campagne_echecs_s_par_doc': 0.84, 'campagne_succes_s': 15885.2, 'pages_du_lot': 1266, 's_par_page_lot': 0.36}
=== taille MD ===
  209  2379 reports/rapport-ocr-seuil.md
-rw-r--r--. 1 stephane stephane 16926  1 déc 15:27 reports/ocr-seuil.json
-rw-------. 1 stephane stephane 13514  1 déc 15:27 reports/rapport-ocr-seuil.md
  ```

### 🤖 Assistant

⏵ Correction de l'échantillon : textes distincts (les 10 plus riches sont 3 textes répétés)

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections\nrows=[json.loads(l) for l in open('work/ocr-seuil/classification.jsonl')]\nmes={}\nfor k in (0,1):\n    for l in open(f'work/ocr-seuil/reocr-{k}.jsonl'):\n        d=json.loads(l); mes[d['id']]=d\nps=[r for r in rows if r['classe']=='pages_san … [539 caractères tronqués]`

  ```
textes distincts non vides: 47
 48 car · ×1 · 'Full Color 08 06 04 02 00 Converted to grayscale' · f159485104_Color2Gray_eps.pdf
 45 car · ×5 · 'Android Continuous Integration And Deployment' · Divers/Biblio/My Kindle Content/CI.pdf
 38 car · ×1 · 'Printer Test Page UNIX PRINTING SYSTEM' · f10274688_Printer_Test_Page.pdf
 34 car · ×1 · 'Pie Sam 21:02 | Pyramide proximite' · f160872672_Pyramide_proximite.pdf
 32 car · ×1 · 'Ntm 09:40 | Darwin 09:44 | Views' · f160292280_Darwin.pdf
 31 car · ×1 · '\\ » f € PAR DUNKERQUE. ~ “ENER®' · f167557800__logoiut.eps.pdf
 29 car · ×1 · 'curveb-hyperbola-construction' · f159425072_curves-hyperbola-construction.pdf
 28 car · ×1 · 'Exchange & study away part 2' · f159454232_Exchange_&_study_away_part_2.pdf
 27 car · ×1 · 'Joël et la crise. De samedi' · f159454760_Joël_et_la_crise._De_samedi.pdf
 22 car · ×3 · 'HALTE Gaz» GENDARMERIE' · f159692736.pdf
 21 car · ×1 · 'Exchange & study away' · f159450744_Exchange_&_study_away.pdf
 19 car · ×1 · 'E-settlement update' · f159448208_E-settlement_update.pdf
  ```

### 🤖 Assistant

⏵ Mesure des « mots nouveaux » qui sont des variantes OCR du nom de fichier

- **bash** `{"command": "python3 - <<'EOF'\nimport json, re, difflib\ndef mots(s): return set(re.findall(r\"[a-zàâäéèêëîïôöùûüç0-9]{3,}\", (s or '').lower()))\nmes={}\nfor k in (0,1):\n    for l in open(f'work/ocr-seuil/reocr-{k}.jsonl'):\n        d=json.loads(l); mes[d['id']]=d\ncls=[json.loads(l) for l in ope … [755 caractères tronqués]`

  ```
mots 'nouveaux' (occurrences): 83 · variantes OCR d'un mot du chemin: 3 (4%)
mots réellement absents du chemin (types): 37
['150m', '63430877', 'amma', 'and', 'android', 'cci', 'color', 'continuous', 'converted', 'deployment', 'dunkerque', 'ener', 'full', 'gaz', 'gendarmerie', 'gray', 'grayscale', 'gulenberg', 'halte', 'hypotheses', 'hypothèses', 'integration', 'joël', 'laval', 'ntm', 'par', 'pie', 'printing', 'qoc', 'sam', 'ser', 'system', 'toni', 'université', 'unix', 'venant', 'views']
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "new_string": "**La valeur est plus faible que les caractères ne le suggèrent.** Sur les 125 textes non vides,\n**51 n'ajoutent aucun mot** au nom de fichier (le titre est déjà dans le chemin, que l'index\n … [1184 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md has been updated successfully.
  ```

- **bash** `{"command": "grep -n \"5 anglais, 2 français\" reports/rapport-ocr-seuil.md", "description": "Locate language sentence", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
72:**5 anglais, 2 français, 3 indéterminés** (blancs ou sigles). Rien ne permet de dire que le lot
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "limit": 45, "offset": 67}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md</path>
<type>file</type>
<content>
67: électroniques (« MMA7361 Breakout v11.sch »), planches de gamut. **Une seule page de garde
68: utile** : `CI.pdf`, « Android Continuous Integration And Deployment » (45 car.).
69: 
70: **Langue** : non mesurable document par document (l'index ne porte la langue que pour les
71: succès, et 50 caractères ne suffisent pas à un détecteur). Sur les 10 textes les plus longs :
72: **5 anglais, 2 français, 3 indéterminés** (blancs ou sigles). Rien ne permet de dire que le lot
73: est « français » ou « anglais » : il est trop vide.
74: 
75: ## 3. Les seuils, chiffrés
76: 
77: Coût mesuré : le ré-OCR complet des 645 a pris **457,4 s** (0,71 s/document ; **3,7 min de mur**
78: à 2 processus), contre **791,4 s** pour les 947 échecs de la campagne (0,84 s/doc) et
79: **15 885 s** pour les 285 succès. Le coût d'un seuil bas est donc **déjà payé** : il ne s'agit
80: que de décider ce qu'on **garde**.
81: 
82: | seuil | documents repris (lignes) | uniques (MD5) | caractères | car./doc | mots **hors nom de fichier** | RSN à signer | coût OCR |
83: |---|---:|---:|---:|---:|---:|-
… [2000 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "limit": 30, "offset": 111}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md</path>
<type>file</type>
<content>
111: ## 4. L'échantillon de 10 (le meilleur cas, pas un tirage au hasard)
112: 
113: Les 10 documents les plus riches du lot — si le meilleur est du bruit, le reste l'est aussi.
114: (Un tirage aléatoire, graine 7, donne 8 documents à 0 caractère, 1 à 5, 1 à 38.)
115: 
116: | # | car. | texte | document | classe |
117: |---:|---:|---|---|---|
118: | 1 | 48 | `Full Color 08 06 04 02 00 Converted to grayscale` | `f159485104_Color2Gray_eps.pdf` | **bruit** (mire ; le chemin dit déjà Color2Gray) |
119: | 2–6 | 45 | `Android Continuous Integration And Deployment` | `CI.pdf` **×5 copies** | **page de garde** (seul titre utile ; chemin « CI » muet) |
120: | 7 | 39 | *(blancs)* | `Make a Mind-Controlled Arduino Robot` (96 p) | **bruit** (PDF dégénéré, pas un scan) |
121: | 8 | 38 | `Printer Test Page UNIX PRINTING SYSTEM` | `f10274688_Printer_Test_Page.pdf` | **bruit** (mire) |
122: | 9 | 34 | `Pie Sam 21:02 \| Pyramide proximite` | `f160872672_Pyramide_proximite.pdf` | **bruit** (capture TV) |
123: | 10 | 34 | `CCI TT` | `f393610040.pdf` (29 p) | **bruit** (sigle) |
124: 

… [1297 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "new_string": "**Langue** : non mesurable document par document (l'index ne porte la langue que pour les\nsuccès, et 50 caractères ne suffisent pas à un détecteur). Sur les textes distincts : surtout de\nl' … [585 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "new_string": "## 4. L'échantillon de 10 (le meilleur cas, pas un tirage au hasard)\n\nLes 10 lignes les plus riches ne sont que **3 textes distincts** (5 copies de `CI.pdf`, 5 de\nl'Arduino blanc, 1 mire). … [3154 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md has been updated successfully.
  ```

- **bash** `{"command": "grep -n \"50 mots nouveaux\\|~50 mots\" reports/rapport-ocr-seuil.md", "description": "Locate the 50-words claim", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
180:  caractères** (20,5 par document) et **~50 mots nouveaux** utiles ; 51 des 125 textes non vides
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "new_string": "- **Descendre ne rapporte presque rien** : à 10, 81 documents (67 uniques) pour **1 658\n  caractères** (20,5 par document) et **37 mots-types** hors chemin, dont **5 seulement** portent\n  u … [667 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\n# patch analyser.py : échantillon de textes distincts + mots réels\np='work/ocr-seuil/analyser.py'\ns=open(p).read()\ns=s.replace('''        \"hasard_10\": [{\"car\": c[\"car_total\"], \"texte\": (c[\"texte\"] or \ … [1310 caractères tronqués]`

  ```
patch ok
48 × 1 'Full Color 08 06 04 02 00 Converted to graysc'
45 × 5 'Android Continuous Integration And Deployment'
38 × 1 'Printer Test Page UNIX PRINTING SYSTEM'
34 × 1 'Pie Sam 21:02 | Pyramide proximite'
32 × 1 'Ntm 09:40 | Darwin 09:44 | Views'
31 × 1 '\\ » f € PAR DUNKERQUE. ~ “ENER®'
29 × 1 'curveb-hyperbola-construction'
28 × 1 'Exchange & study away part 2'
27 × 1 'Joël et la crise. De samedi'
22 × 3 'HALTE Gaz» GENDARMERIE'
delais: 14
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md", "new_string": "| # | car. | texte | document | classe |\n|---:|---:|---|---|---|\n| 1 | 48 | `Full Color 08 06 04 02 00 Converted to grayscale` | `f159485104_Color2Gray_eps.pdf` | **bruit** (mire ; le chemi … [3436 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Relecture complète de la fiche et validation des tableaux

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md</path>
<type>file</type>
<content>
1: # Le seuil des textes courts — 645 documents, 1 909 caractères, aucun au-delà de 48 : garder 50
2: 
3: > **Ligne** : **R4.4** (vision/OCR, scans réels) · **D** (données du dossier vivant) · **Date** :
4: > 2026-12-01 · **Statut** : ✅ **décision mesurée** — le seuil de la campagne reste **50
5: > caractères** ; le lot « pages présentes, texte < 50 car. » est **du bruit à 80,6 %**, pas des
6: > textes courts.
7: > **Dispositif** : l'index de campagne `work/dossier-vivant/ocr-index.jsonl` (1 232 lignes) ;
8: > `pdfinfo` (pages, taille de page) ; la **même** fonction d'OCR que la campagne
9: > (`tools.ocr_scans.ocr_pdf`, 150 dpi, `fra+eng`, plafond 40 pages) ré-exécutée sur **645/645**
10: > documents du lot ; les empreintes **MD5** (doublons exacts) ; le contrôle à **300 dpi** ; le
11: > banc de recherche `recherche-banc-ocr-*` (n = 5). **Travaux** :
12: > `work/ocr-seuil/` (scripts et sorties). **JSON** : [`ocr-seuil.json`](ocr-seuil.json).
13: > **Temps** : ~60 min de calcul, 3,7 min de mur pour le ré-OCR (2 processus).
14: 
15: ## 1. Le seuil de 50 n'est pas un s
… [14721 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout du bloc « décision » au JSON et corrections de forme de la fiche

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\np='work/ocr-seuil/analyser.py'\ns=open(p).read()\ns=s.replace('''    \"cout\": {''','''    \"decision\": {\n        \"seuil_recommande_caracteres\": 50,\n        \"statut\": \"inchange\",\n        \"pourquoi\": [\n … [2244 caractères tronqués]`

  ```
patch decision ok
['date', 'campagne', 'classification', 'lot_pages_sans_texte', 'succes', 'succes_courts', 'decision', 'cout']
50 4
  ```

- **bash** `{"command": "ls tools/porte-tableaux.sh 2>/dev/null; sed -n 1,25p tools/porte-tableaux.sh 2>/dev/null", "description": "Check table gate script", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
tools/porte-tableaux.sh
#!/bin/bash
# porte-tableaux.sh — un tableau Markdown qui ne rend pas est un tableau qui n'existe PAS.
#
# POURQUOI CETTE PORTE EXISTE. Le 13/10, le premier tableau de `docs/etat-cerveau.md` s'affichait
# comme du TEXTE dans docwatch : une seule ligne (`| **C2 (cycle 2 régions)** | … |`) avait
# **4 cellules pour 5 colonnes** — un lien qui avait glissé d'une colonne. Le rendu (mistune,
# puis markdown_it, puis markdown) refuse alors le tableau ENTIER, sans rien dire : les 13 lignes
# disparaissent de la page et personne ne le voit, parce que le texte est toujours là, en gris.
#
# CE QU'ELLE VÉRIFIE (trois conditions, toutes nécessaires au rendu) :
#   1. l'en-tête et le séparateur d'un tableau ont le MÊME nombre de cellules ;
#   2. chaque ligne du corps a ce nombre de cellules ;
#   3. aucun `\|` ne subsiste : mistune ne le déséchappe NI dans un espace de code NI dans la
#      prose (il s'affiche alors littéralement). Pour une barre de valeur absolue dans du code,
#      on écrit `∣` (U+2223), qui rend partout et ne casse pas la lecture.
# Les tableaux DANS une citation (`> | … |`) sont valides et vérifiés aussi.
#
# CE QU'ELLE NE VÉRIFIE PAS : les tableau
… [475 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction des barres verticales interdites par la porte-tableaux (∣ au lieu de \|)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\np='reports/rapport-ocr-seuil.md'\ns=open(p).read()\ns=s.replace('Pie Sam 21:02 \\\\| Pyramide proximite','Pie Sam 21:02 ∣ Pyramide proximite')\ns=s.replace('Ntm 09:40 \\\\| Darwin 09:44 \\\\| Views','Ntm 09:40 ∣ Da … [203 caractères tronqués]`

  ```
reste \| : 0
  ✅ 1064 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 5720 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 51 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-01)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\np='reports/rapport-ocr-seuil.md'\ns=open(p).read()\ns=s.replace(\"94 % de corpus d'épreuves, 8 documents de bibliothèque\",\"94 % de corpus d'épreuves, 12 documents de bibliothèque\")\ns=s.replace(\"**Temps** : ~60 … [721 caractères tronqués]`

  ```
ok
json valide
?? reports/ocr-seuil.json
?? reports/rapport-ocr-seuil.md
--- fichiers livrés ---
-rw-r--r--. 1 stephane stephane 20132  1 déc 15:31 reports/ocr-seuil.json
-rw-------. 1 stephane stephane 15228  1 déc 15:31 reports/rapport-ocr-seuil.md
656K	work/ocr-seuil
  ```

### 🤖 Assistant

⏵ Accentuation du bloc décision du JSON et contrôle de cohérence final

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\np='work/ocr-seuil/analyser.py'\ns=open(p).read()\ns=s.replace('\"aucun des 645 documents n\\'atteint 50 car. (max 48) : 100 et 200 ne recuperent rien\",',\n            '\"aucun des 645 documents n\\'atteint 50 car. … [3781 caractères tronqués]`

  ```
ok
{
 "seuil_recommande_caracteres": 50,
 "statut": "inchange",
 "pourquoi": [
  "aucun des 645 documents n'atteint 50 car. (max 48) : 100 et 200 ne récupèrent rien",
  "à 10 car., 81 documents (67 uniques) pour 1 658 car. (20,5 par document) et 37 mots-types hors chemin, dont 5 pour un seul titre",
  "51 des 125 textes non vides n'ajoutent aucun mot au nom de fichier",
  "le coût du ré-OCR est déjà payé (457 s) : la décision porte sur ce qu'on garde, pas sur le temps"
 ],
 "actions_separees": [
  "sauver nommément CI.pdf (45 car., « Android Continuous Integration And Deployment ») si le hub veut ce titre",
  "porter car_total dans l'index OCR puis, si la pureté prime, filtrer l'index à 150 car. (retire les 28 artefacts mesurés, 11 uniques)",
  "re-télécharger les 63 lignes de bibliothèque (51 noms distincts) du lot sans pages, pas les 148 f*.pdf"
 ],
 "risques": [
  "classement pdfinfo par
  ```

### 🤖 Assistant

⏵ Contrôle de cohérence fiche/JSON et dernière passe de la porte-tableaux

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json, re\nmd=open('reports/rapport-ocr-seuil.md').read()\nd=json.load(open('reports/ocr-seuil.json'))\nL=d['lot_pages_sans_texte']\nchecks={\n '645 documents': '645' in md,\n '1 909 caractères': '1 909' in m … [884 caractères tronqués]`

  ```
OK  645 documents
OK  1 909 caractères
OK  520 zéro
OK  >50 = 0
OK  seuil 10 = 81
OK  seuil 20 = 26
OK  28 succès courts
OK  457 s
OK  617 uniques
OK  12 docs biblio
OK  14 délais
OK  pas de \|
OK  pas de 8 documents
longueur MD mots: 2643
  ✅ 1064 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 5720 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 51 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-01)
  ```

### 🤖 Assistant

⏵ Ajout des deux réponses manquantes : sources présentes, signabilité à couverture nulle

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\np='reports/rapport-ocr-seuil.md'\ns=open(p).read()\ns=s.replace('''Coût mesuré : le ré-OCR complet des 645 a pris **457,4 s**''','''Les **sources existent encore** : 947/947 fichiers présents (0,96 Go pour le lot), … [719 caractères tronqués]`

  ```
ok
  ✅ 5720 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 51 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-01)
2735 reports/rapport-ocr-seuil.md
  ```

### 🤖 Assistant

⏵ Vérification finale du périmètre git, puis envoi du résultat au parent

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== mes fichiers ===\"; git status --porcelain -- reports/ocr-seuil.json reports/rapport-ocr-seuil.md docs/ journal/ AGENTS.md; echo \"=== work ignoré ? ===\"; git check-ignore -v work/ocr-seuil/analyser.py 2>/dev/null || echo … [125 caractères tronqués]`

  ```
=== mes fichiers ===
 M journal/README.md
 M journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md
 M journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/rapport.md
 M journal/sessions/MANIFEST.md
?? journal/sessions/0057eac2-1cb9-42bc-8450-d668f60ead8e/
?? journal/sessions/778e50a5-7bcc-4195-99e0-a16ec3d59c2f/
?? journal/sessions/b459ee3f-4cc5-4589-a1a8-acffbf87f872/
?? journal/sessions/c51298dc-4a9a-4fe7-bdb3-a1a2cd7f5637/
?? journal/sessions/e93eca51-064c-46a4-a1bd-f819b574a421/
?? journal/sessions/edda3594-0c98-4a93-b187-b3e6bb7ecf18/
?? reports/ocr-seuil.json
?? reports/rapport-ocr-seuil.md
=== work ignoré ? ===
.gitignore:27:work/	work/ocr-seuil/analyser.py
=== date ===
2026-12-01 15:32
  ```

- **send_message** `{"agent_id": "868aa6c8-7570-437a-a51a-c50d37c2e49c", "message": "RÉSULTAT — Seuil des textes courts OCR (R4.4/D). Fichiers : `reports/rapport-ocr-seuil.md` + `reports/ocr-seuil.json` (+ `work/ocr-seuil/*`, gitignoré). Rien commité, rien touché hors reports/ et work/.\n\nSEUIL RECOMMANDÉ : **50 carac … [3631 caractères tronqués]`

  ```
message delivered to agent 868aa6c8-7570-437a-a51a-c50d37c2e49c
  ```

### 🤖 Assistant

⏵ Mission terminée — synthèse et fichiers livrés

## Seuil recommandé : **50 caractères, inchangé**

Le lot « pages au texte < 50 car. » n'est pas un lot de textes courts : c'est un lot **vide**. La campagne rejette sur le texte **total du document** (jusqu'à 40 pages), et **aucun des 645 documents n'atteint 50 caractères** — maximum 48, 80,6 % à 0. Baisser le seuil ne récupère que des miettes ; le monter ne récupère rien.

### Les chiffres

| mesure | valeur |
|---|---:|
| documents ré-OCRés (même pipeline que la campagne) | **645** |
| 0 caractère / ≥ 50 caractères | **520 (80,6 %)** / **0** |
| caractères totaux du lot | **1 909** (moyenne 3,0 ; max 48) |
| doublons exacts (MD5) | 28 → **617 uniques** |
| pages / documents à 1 page | 1 266 / **628** |
| composition | **605/645 = `f*.pdf`** (corpus d'épreuves) ; 40 lignes de bibliothèque = **12 documents uniques** |
| coût du ré-OCR | **457 s** (0,71 s/doc ; 3,7 min de mur à 2 processus) |

**Seuils** (documents repris / uniques / caractères) : 1 → 125/109/1 909 · 10 → 81/67/1 658 (20,5 car./doc, **37 mots-types hors chemin, 51/125 textes sans aucun mot nouveau**) · 20 → 26/16/898 · 50 → 0 · 100 et 200 → 0 récupéré, ≥ 18 et ≥ 28 artefacts déjà acceptés exclus (0,06 % des jetons). Signables techniquement, mais à **couverture 0,0**.

**Échantillon** (10 textes distincts les plus longs, le meilleur cas) : **1 page de garde, 9 bruit, 0 utile**. Seul cas : `CI.pdf` « Android Continuous Integration And Deployment » (45 car.). Trois textes recopient littéralement le nom de fichier. **Contrôle négatif 300 dpi** : 0 caractère sur l'Arduino 96 p et Mathematica 31 p — le vide est dans le PDF.

### Actions séparées (pas des seuils)
1. Sauver nommément `CI.pdf` (1 doc) si utile.
2. Porter `car_total` dans l'index OCR et, si la pureté prime, filtrer l'**index** à 150 car. (retire 28 artefacts, coût nul).
3. **Re-télécharger ?** Oui, mais **les 63 lignes de bibliothèque (51 noms distincts)**, pas les 148 `f*.pdf` (9,3 Go de corpus d'épreuves). Les 14 délais `pdfinfo` vérifiés à 120 s + `gs` : 13/14 sans pages, 1 avec 1 page.

### Fichiers
- `reports/rapport-ocr-seuil.md` — la fiche (distribution, seuils, échantillon, risques, suite)
- `reports/ocr-seuil.json` — les mêmes chiffres + le bloc `decision`
- `work/ocr-seuil/` — scripts et sorties brutes (gitignoré)

**Ce qui manque** : WER non mesuré (R4.4) ; banc de recherche n = 5, trop petit pour mesurer l'apport de 37 mots ; 96 pages des Arduino non lues au-delà de 40 ; 1 document (sur 646) non mesuré à cause d'un faux « sans pages » de mon `pdfinfo` parallèle.

