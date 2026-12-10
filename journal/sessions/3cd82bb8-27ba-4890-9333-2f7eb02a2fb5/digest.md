# Session DSH — relecture

- identifiant : `3cd82bb8-27ba-4890-9333-2f7eb02a2fb5`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-05 10:44:13
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu travailles sur deux dépôts locaux : `/home/stephane/Data13TB/stephane/GitHub/equipment-rig` (le banc FPGA « rig ») et `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V` (les cartes FPGA Stratix V Storey Peak). Ta tâche : vérifier et compléter les renvois croisés entre les deux, pour qu'un lecteur puisse reproduire les expériences sans doublon ni référence manquante. Tu ne commites rien ; tu modifies uniquement des fichiers Markdown, de façon concise. Rends la liste exacte des modifications.

CONTEXTE. Le rig (GW-B856D, Celeron G1840, 8 Go, sans disque, PXE/NFS, 4 cartes FPGA dans des slots PCIe x1, un PEG x16 occupé par la NIC) est documenté dans `equipment-rig/docs/` : `hardware.md`, `network.md`, `boot-flow.md`, `bios-rig.md`, `bios/README.md`, `pcie-slots.md`, `stratix-pcie.md`, `fpga-workflow.md`, `runbook.md`, `troubleshooting.md`, `adr/`, `INCIDENT-*`. Le dépôt FPGA contient : `README.md`, `docs/projet-pcie-auto.md`, `docs/leds-lien.md`, `docs/toolchain.md`, `docs/inventaire-cartes.md`, `docs/multicartes.md`, `docs/carte-storey-peak.md`, `rtl/link_led.sv`, `tools/build_x8.sh`, `tools/quartus_pgm_otma.sh`, `tools/jtag_*.sh`, `safe_idle/`.

TÂCHES.
1. Lis les README et les documents listés ci-dessus des deux dépôts.
2. Identifie les **manques de renvoi** : par exemple le rig décrit-il où se trouvent les designs/builds FPGA et la procédure de programmation (SVF via `quartus_cpf -c -n p --frequency=…MHz --voltage=…`, OpenOCD par `ftdi_location`, hack 2ᵉ HIP `preload_me.so`) ? Le dépôt FPGA renvoie-t-il au rig pour les slots PCIe, le BIOS, la NIC sur le PEG, les captures BIOS, l'inventaire des cartes ? Les deux renvoient-ils au dépôt public `bios-menu-capture` (outil de capture VGA-USB + OCR) ?
3. Corrige les **doublons** : si une procédure détaillée est dupliquée, garde-la dans le dépôt qui la possède (design/programmation → FPGA ; matériel/réseau/BIOS/slots → rig) et remplace l'autre par un lien.
4. Ajoute des sections « Voir aussi » courtes là où il en manque, avec les URL GitHub : `equipment-rig` → https://github.com/stephanedenis/equipment-rig, `FPGA-Stratix-V` (pas de remote public pour l'instant : lien relatif ou mention « dépôt local »), `Qtrinet` (Drave) → https://github.com/stephanedenis/drave, `bios-menu-capture` → https://github.com/stephanedenis/bios-menu-capture.
5. Vérifie que les chemins/liens relatifs cités existent réellement (fichiers présents) et corrige les liens cassés.

CONTRAINTES. Pas de commit, pas de push. Modifications minimales et factuelles. Français sobre. Ne réécris pas les documents existants : ajoute ou corrige les renvois uniquement.

RENDS COMPTE : la liste des fichiers modifiés, pour chacun ce qui a été ajouté/corrigé (1 ligne), les liens cassés trouvés, et ce qui reste à décider (ex. publier ou non le dépôt FPGA).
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

⏵ Exploration des deux dépôts pour cartographier les documents et renvois existants

Je commence par inventorier les fichiers des deux dépôts.

- **bash** `{"command": "ls -la /home/stephane/Data13TB/stephane/GitHub/equipment-rig && echo \"---\" && ls -la /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V", "description": "Liste racine des deux dépôts"}`

  ```
total 52
drwxr-xr-x. 1 stephane stephane   426  4 déc 16:16 .
drwxr-xr-x. 1 stephane stephane  2710  5 déc 08:54 ..
drwxr-xr-x. 1 stephane stephane    88 28 nov 11:33 ansible
-rw-------. 1 stephane stephane    83 28 nov 11:32 .ansible-lint
drwxr-xr-x. 1 stephane stephane    62 30 nov 22:38 build
drwxr-xr-x. 1 stephane stephane    40 30 nov 13:53 config
-rw-------. 1 stephane stephane  2644 28 nov 11:39 CONTRIBUTING.md
-rw-------. 1 stephane stephane    90 28 nov 11:29 .dockerignore
drwxr-xr-x. 1 stephane stephane   480  4 déc 17:33 docs
-rw-------. 1 stephane stephane   256 28 nov 11:32 .editorconfig
drwxr-xr-x. 1 stephane stephane    34 28 nov 11:54 experiments
drwxr-xr-x. 1 stephane stephane   146  5 déc 10:41 .git
-rw-------. 1 stephane stephane    96 28 nov 11:32 .gitattributes
drwxr-xr-x. 1 stephane stephane    46 28 nov 11:39 .github
-rw-------. 1 stephane stephane   304 28 nov 11:32 .gitignore
drwxr-xr-x. 1 stephane stephane    66 28 nov 11:42 image
drwxr-xr-x. 1 stephane stephane    48  1 déc 12:24 inventory
drwxr-xr-x. 1 stephane stephane     0 28 nov 11:24 keys
-rw-------. 1 stephane stephane  1072 28 nov 11:32 LICENSE
-rw-------. 1 stephane stephane  3734  2 déc 20:02 Ma
… [1503 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && git status --short && echo \"--- log ---\" && git log --oneline -3 2>/dev/null | cat", "description": "Statut git du dépôt rig"}`

  ```
--- log ---
1e18395 docs — carte des dépôts et renvois croisés (rig/FPGA/Drave/bios-menu-capture)
9b6bc91 rig — captures BIOS complètes (repo du rig) : index des écrans, méthode, réglages PCIe ; images et OCR déplacés depuis bios-menu-capture
f02f044 rig — visionneuse : palette VGA 16 couleurs (EGA) + OCR sur image d'origine agrandie x2
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && git status --short 2>&1 | head -20 && echo \"--- log ---\" && git log --oneline -3 2>/dev/null | cat", "description": "Statut git du dépôt FPGA"}`

  ```
--- log ---
cf3e422 docs — carte des dépôts et renvois croisés (rig/FPGA/Drave/bios-menu-capture)
db2574a LEDs du lien — le bloc link_led (largeur négociée x1/x2/x4/x8, clignotement si down) et les 8 broches vérifiées
df3dbe2 PCIe multi-largeur — le LTSSM négocie x8→x1, le x8x8 exige la bifurcation, le repli inerte ; build_x8.sh (Qsys+compile+SVF)
  ```

### 🤖 Assistant

⏵ Lecture des README et de la carte de renvois déjà existante

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs && ls -la && echo \"=== bios ===\" && ls -la bios 2>/dev/null && echo \"=== adr ===\" && ls -la adr 2>/dev/null", "description": "Liste docs du rig"}`

  ```
total 148
drwxr-xr-x. 1 stephane stephane   480  4 déc 17:33 .
drwxr-xr-x. 1 stephane stephane   426  4 déc 16:16 ..
drwxr-xr-x. 1 stephane stephane   202 28 nov 11:39 adr
-rw-------. 1 stephane stephane  8131  2 déc 19:54 architecture.md
drwxr-xr-x. 1 stephane stephane    34  5 déc 10:31 bios
-rw-r--r--. 1 stephane stephane 12172  4 déc 17:20 bios-rig.md
-rw-------. 1 stephane stephane  7152  2 déc 19:54 boot-flow.md
drwxr-xr-x. 1 stephane stephane    74  4 déc 17:19 captures
-rw-------. 1 stephane stephane  6194  2 déc 19:54 fpga-workflow.md
-rw-------. 1 stephane stephane 24658  3 déc 09:07 hardware.md
-rw-------. 1 stephane stephane  7101  2 déc 19:55 image-validation.md
-rw-r--r--. 1 stephane stephane  3153  2 déc 19:58 INCIDENT-2026-12-01-overlayroot.md
-rw-------. 1 stephane stephane 11255  2 déc 19:58 network-baseline-2026-12-01.md
-rw-------. 1 stephane stephane  6735  1 déc 16:17 network.md
-rw-r--r--. 1 stephane stephane  3476  2 déc 20:00 pcie-slots.md
-rw-------. 1 stephane stephane  8253  2 déc 20:00 runbook.md
-rw-------. 1 stephane stephane  4727 28 nov 12:01 security.md
-rw-------. 1 stephane stephane 15498  2 déc 19:54 stratix-pcie.md
-rw-------. 1 stephane stepha
… [721 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs && ls -la && echo \"=== tools ===\" && ls -la ../tools && echo \"=== rtl ===\" && ls -la ../rtl && echo \"=== safe_idle ===\" && ls -la ../safe_idle", "description": "Liste docs du dépôt FPGA"}`

  ```
total 144
drwxr-xr-x. 1 stephane stephane   470  2 déc 10:34 .
drwxr-xr-x. 1 stephane stephane   178  2 déc 08:38 ..
-rw-r--r--. 1 stephane stephane  3512 28 mai  2026 bellman_ford_rtl.md
-rw-------. 1 stephane stephane  9706  1 déc 15:03 carte-storey-peak.md
-rw-r--r--. 1 stephane stephane  3252  1 déc 23:09 inventaire-cartes.md
-rw-------. 1 stephane stephane 17039  1 déc 23:10 journal-bringup.md
-rw-------. 1 stephane stephane  1291  1 déc 13:38 journal-pcie-x1.md
-rw-r--r--. 1 stephane stephane  1996  2 déc 10:34 leds-lien.md
-rw-------. 1 stephane stephane  6282 25 sep 12:20 multicartes.md
-rw-r--r--. 1 stephane stephane  2950  2 déc 08:58 projet-pcie-auto.md
-rw-------. 1 stephane stephane 15530  1 déc 15:23 projet-pcie-x1.md
-rw-------. 1 stephane stephane  6342 26 sep 09:43 rapport-lecteur-ddr3.md
-rw-------. 1 stephane stephane  7517 26 sep 08:10 rapport-pe-evenementiel.md
-rw-------. 1 stephane stephane 34627  2 oct 08:55 resume-8-pages.md
-rw-------. 1 stephane stephane 15451  1 déc 15:26 toolchain.md
=== tools ===
total 60
drwxr-xr-x. 1 stephane stephane  384  2 déc 08:58 .
drwxr-xr-x. 1 stephane stephane  178  2 déc 08:38 ..
-rwxr-xr-x. 1 stephane stephane 1693  2 déc 
… [2091 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/README.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/README.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/equipment-rig/README.md</path>
<type>file</type>
<content>
1: # equipment-rig — banc FPGA sans disque (GW-B856D)
2: 
3: Ancien *rig* de minage reconverti en nœud d'expérimentation **FPGA et cartes
4: d'accélération**. La machine n'a pas de disque : elle démarre en PXE depuis
5: **Hauru**, qui sert également de serveur de contrôle, de build et de stockage
6: persistant.
7: 
8: > **État déployé au 2026-12-01** : le rig tourne sur l'image stable en racine
9: > NFS **lecture seule**, sans overlayroot actif. `/var/lib` n'est donc pas
10: > inscriptible, `systemd-logind` échoue et chaque session SSH paie ~25 s.
11: > La description ci-dessous est la **cible** ; l'état réel et la reprise sont
12: > suivis dans [l'incident overlayroot](docs/INCIDENT-2026-12-01-overlayroot.md)
13: > et la [baseline réseau](docs/network-baseline-2026-12-01.md).
14: 
15: ```
16:         Internet / box 192.168.1.1
17:                     │
18:              enp0s25 │ 192.168.1.101
19:               ┌─────┴────────────── Hauru (openSUSE Tumbleweed) ──────────────┐
20:               │  dnsmasq : DHCP + TFTP (10.42.0.1)                            │
21:               │ 
… [10132 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/README.md</path>
<type>file</type>
<content>
1: # FPGA-Stratix-V
2: 
3: Kernels RTL NIPADA pour la carte **Microsoft Storey Peak** (Stratix V GS `5SGSKF40I3LNAC`).
4: 
5: Ce repo est la couche hardware du projet [Panini-Research](https://github.com/stephanedenis/Panini-Research). Il contient le code RTL, les testbenches, les fichiers de projet Quartus, et depuis le 2026-09-25 la **base de connaissances et l'outillage de la carte**.
6: 
7: ---
8: 
9: ## Structure
10: 
11: ```
12: rtl/
13:   v14_l2_distance.sv        Kernel 1 — Distance L2 V14 (Q0.16, 14 DSP, 2 cycles)
14:   v14_graph_dijkstra.sv     Kernel 2 — Bellman-Ford graphe §334 (Q4.12, FSM COO)
15: 
16: tb/
17:   Makefile                  Flow Questa FSE + cocotb 2.0 (qisqrun)
18:   tb_v14_l2_distance.py     Testbench K1 — 16836 paires oracle §334
19:   tb_v14_graph_dijkstra.py  Testbench K2 — 10 sources, oracle Dijkstra Python
20: 
21: qsf/
22:   nipada_k1.qsf.template    Projet Quartus K1
23:   nipada_k2.qsf.template    Projet Quartus K2
24:   nipada_k1.sdc             Contraintes timing 200 MHz
25:   nipada_k2.sdc             Contraintes timing 200 MHz
26: 
27: p
… [9388 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/fpga-workflow.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/pcie-slots.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/fpga-workflow.md</path>
<type>file</type>
<content>
1: # Workflow FPGA et accélérateurs
2: 
3: ## Toolchain embarquée
4: 
5: | Outil | Usage | Paquet |
6: |---|---|---|
7: | `yosys` | synthèse Verilog | `yosys` |
8: | `nextpnr-ice40` | placement/routage iCE40 | `nextpnr-ice40` |
9: | `nextpnr-ecp5` | placement/routage ECP5 | `nextpnr-ecp5`, `fpga-trellis` |
10: | `nextpnr-gowin` | placement/routage Gowin | `nextpnr-gowin`, `python3-apycula` |
11: | `icepack` | bitstream iCE40 | `fpga-icestorm` |
12: | `ecppack` | bitstream ECP5 | `fpga-trellis` |
13: | `gowin_pack` | bitstream Gowin | `python3-apycula` |
14: | `openFPGALoader` | programmation JTAG/DFU | `openfpgaloader` |
15: | `iverilog` | simulation Verilog | `iverilog` |
16: | `verilator` | lint + simulation C++ | `verilator` |
17: | `ghdl` | simulation VHDL | `ghdl` |
18: | `gtkwave` | visualisation VCD | `gtkwave` |
19: | `openocd` | debug JTAG | `openocd` |
20: | `picocom`, `minicom` | consoles série | idem |
21: | `clinfo`, `pocl` | OpenCL CPU | `clinfo`, `pocl-opencl-icd` |
22: 
23: Versions installées :
24: 
25: ```sh
26: yosys -V
27: nextpnr-ice40 --version

… [5903 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/pcie-slots.md</path>
<type>file</type>
<content>
1: # Les slots PCIe du rig — inventaire et largeur négociée
2: 
3: > **Relevé du 2026-12-02** (rig `gw-b856d`, image stable). Outil : [`scripts/slots_pcie.sh`](../scripts/slots_pcie.sh).
4: > Ce document est la référence pour placer les cartes FPGA et interpréter le lien.
5: 
6: ## 1. Le relevé
7: 
8: | Slot | Type | Bus | Largeur max (LnkCap) | Lien formé | Occupation |
9: |---|---|---|---|---|---|
10: | **J6B2** | PEG CPU | `00:01.0` | **x16 Gen3 (8 GT/s)** | **x1 2,5 GT/s** | **la NIC Realtek** (`01:00.0`) |
11: | J6B1 | PCH | `00:1c.3` | x1 | — | slot x1 |
12: | J6D1 | PCH | `00:1c.4` | x1 | — | slot x1 |
13: | J7B1 | PCH | `00:1c.5` | x1 | — | slot x1 |
14: | J8B4 | PCH | `00:1c.6` | x1 | — | slot x1 |
15: 
16: **Deux constats décisifs.**
17: 
18: 1. **Le seul slot > x1 est le J6B2 (PEG CPU x16)** — et il est occupé par la **NIC
19:    Realtek**, qui n'y forme qu'un lien **x1** ! Pour tester une carte FPGA en x8, il
20:    faut **déplacer la NIC** vers un slot x1 (ou le garder en x1 sur un PCH) et mettre
21:    la carte dans le J6B2. Le LnkCap du slot est x16 : une
… [2596 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/stratix-pcie.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/stratix-pcie.md</path>
<type>file</type>
<content>
1: # Carte Stratix dans le rig — réglages BIOS et diagnostic
2: 
3: > **Carte identifiée** : Microsoft **Storey Peak** `X930613-001` (Catapult v2),
4: > FPGA Stratix V GS `5SGSKF40I3LNAC`, connecteur PCIe x16, **2 Hard IP Gen3 x8**
5: > (voies 0-7 et 8-15), 4 Go DDR3 ECC, 2× QSFP+ 40G, refroidissement actif.
6: > Un seul endpoint x8 est visible sans bifurcation x8x8 ; la carte est
7: > **alimentée par le slot** (pas de connecteur auxiliaire dans le BOM).
8: > Références locales : `~/GitHub/FPGA-Stratix-V/docs/carte-storey-peak.md`
9: > et [ruurdk/storey-peak](https://github.com/ruurdk/storey-peak).
10: >
11: > **État** : 4 cartes avaient été installées dans les **4 derniers slots** (les
12: > 5 slots PCH x1, loin du CPU) → pas de démarrage. Ces cartes ont besoin de
13: > ports **CPU PEG x8**, pas de PCH x1.
14: >
15: > Le PCB montre **3 slots CPU** près du socket (beaucoup de pistes) et **5 slots
16: > PCH x1** plus éloignés. Les 3 slots CPU partagent les **16 lanes du CPU** :
17: > ils ne peuvent pas être x16 tous les trois. Le BIOS choisit la répartition
18: > (`x16
… [15820 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/safe_idle/README.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/toolchain.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/safe_idle/README.md</path>
<type>file</type>
<content>
1: # safe_idle — bitstream « inerte » pour Storey Peak
2: 
3: > **But : pouvoir laisser une carte Storey Peak dans un slot PCIe du rig sans
4: > que le POST soit bloqué.** Le FPGA est configuré, mais il ne présente **aucun
5: > endpoint PCIe** et ne pilote **aucune broche** du connecteur.
6: 
7: ## Pourquoi
8: 
9: Constat du 2026-12-01 : 4 Storey Peak dans les 4 slots **PCH x1** du rig
10: GW-B856D → **pas de démarrage**. Une Storey Peak d'usine expose un endpoint
11: PCIe Gen3 **x8** (BAR0 de 256 Mo) qui n'est pas prévu pour un slot x1, et le
12: BIOS de la carte B85 n'a aucune raison de savoir le gérer.
13: 
14: Le bitstream d'usine est dans la flash de configuration : à chaque mise sous
15: tension, le FPGA se configure en endpoint x8. Programmer `safe_idle` **dans la
16: flash** rend la carte inoffensive au démarrage, quel que soit le slot.
17: 
18: ## Ce que fait le design
19: 
20: | Élément | État |
21: |---|---|
22: | Hard IP PCIe | **aucun** (0 HSSI, 0 PLL, 0 BAR, pas d'option ROM) |
23: | Transceivers | **aucun** — 0/36 PCS et PMA dans le rapport de fit |
24:
… [7631 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/toolchain.md</path>
<type>file</type>
<content>
1: # Chaîne d'outils — état réel et procédures (2026-09-25)
2: 
3: > Machine : `Hauru` — Dell Precision Tower 7910, 2× Xeon E5-2687W v3, openSUSE Tumbleweed.
4: > Tout ce qui suit a été **constaté sur la machine**, pas déduit de la documentation.
5: 
6: ## 1. Quelle édition de Quartus pour cette carte ?
7: 
8: **Stratix V n'est supporté que par Quartus Prime *Standard*.** Les éditions Lite et Pro ne
9: connaissent pas cette famille (confirmé par [devops.lol](https://www.devops.lol/azure-fpga/)).
10: Inventaire des installations présentes :
11: 
12: | Chemin | Version | Édition réelle | Famille `stratixv` | Verdict |
13: |--------|---------|----------------|--------------------|---------|
14: | `~/altera_pro/26.1` | 26.1 | Pro | absente | ❌ inutilisable pour Stratix V |
15: | `~/intelFPGA_std/23.1` | 23.1std.0.991 | **Lite** | absente | ❌ Lite ≠ Stratix V |
16: | `~/intelFPGA/21.1` | **21.1.1.850** | **Standard** | ✅ **présente** | ✅ **la bonne** |
17: | `~/intelFPGA/18.1` | 18.1.0.625 | Standard | absente | ❌ famille non installée |
18: 
19: > ⚠️ Le README du dépôt indi
… [15447 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && echo \"=== renvois FPGA-Stratix-V dans rig ===\" && grep -rn \"FPGA-Stratix-V\\|FPGA Stratix\\|storey-peak\\|Storey Peak\\|safe_idle\\|bios-menu-capture\\|drave\\|Qtrinet\" equipment-rig --include=*.md | sed 's/:.*\\(FPGA-Stratix-V\\|storey- … [168 caractères tronqués]`

  ```
=== renvois FPGA-Stratix-V dans rig ===
      8 equipment-rig/docs/stratix-pcie.md: safe_idle
      7 equipment-rig/docs/stratix-pcie.md: Storey Peak
      2 equipment-rig/README.md: FPGA-Stratix-V
      2 equipment-rig/README.md: bios-menu-capture
      2 equipment-rig/docs/stratix-pcie.md: storey-peak
      2 equipment-rig/docs/bios-rig.md: safe_idle
      1 equipment-rig/README.md: Qtrinet
      1 equipment-rig/README.md: drave
      1 equipment-rig/docs/stratix-pcie.md: FPGA-Stratix-V
      1 equipment-rig/docs/stratix-pcie.md:4:> FPGA Stratix V GS `5SGSKF40I3LNAC`, connecteur PCIe x16, **2 Hard IP Gen3 x8**
      1 equipment-rig/docs/pcie-slots.md: safe_idle
      1 equipment-rig/docs/hardware.md: Storey Peak
      1 equipment-rig/docs/bios/README.md: bios-menu-capture
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && echo \"=== renvois equipment-rig / bios-menu-capture dans FPGA ===\" && grep -rn \"equipment-rig\\|GW-B856D\\|gw-b856d\\|bios-menu-capture\\|bios-rig\\|rig\" FPGA-Stratix-V --include=*.md | grep -vi \"origin\\|orig\\b\" | head -60", "descrip … [54 caractères tronqués]`

  ```
=== renvois equipment-rig / bios-menu-capture dans FPGA ===
FPGA-Stratix-V/docs/bellman_ford_rtl.md:92:- Arêtes non-orientées → 2 entrées COO (src→dst et dst→src) pour graphe non-dirigé.
FPGA-Stratix-V/docs/multicartes.md:51:## 3. Topologie GPU (corrigée)
FPGA-Stratix-V/docs/rapport-pe-evenementiel.md:53:Tous invisibles à la lecture, tous corrigés :
FPGA-Stratix-V/docs/rapport-pe-evenementiel.md:60:   recevait jamais rien. Corrigé par un troisième étage d'adresse et un résultat
FPGA-Stratix-V/docs/rapport-lecteur-ddr3.md:51:## 3. Le dimensionnement, et ce qu'il a fallu corriger
FPGA-Stratix-V/docs/rapport-lecteur-ddr3.md:89:## 5. Roofline corrigée d'une carte
FPGA-Stratix-V/docs/resume-8-pages.md:227:| `tb/tb_event_pe.sv` | Échappement dirigé (saut de 299 → `acc[299]`), `n_escapes`, puis **données réelles** : 64 sources, 4 864 destinations, comparaison de **tous** les accumulateurs au calcul logiciel | `clear`/`busy` en trafic ; *backpressure* (`s_valid` toujours haut) ; `USE_DSP=1` ; `ACC_AW=12` (le banc utilise 13) ; `x_load` pendant un état d'échappement | `tb/tb_event_pe.sv` |
FPGA-Stratix-V/docs/resume-8-pages.md:439:   un `results.xml` pour les kernels cocotb, corriger le che
… [5691 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && echo \"=== quartus_cpf / svf ===\" && grep -rn \"quartus_cpf\\|preload_me\\|ftdi_location\\|--frequency\\|--voltage\" equipment-rig FPGA-Stratix-V --include=*.md | head -80", "description": "Cherche les procédures SVF et hack 2e HIP"}`

  ```
=== quartus_cpf / svf ===
equipment-rig/docs/stratix-pcie.md:45:quartus_cpf -c -d EPCQ256 -s 5SGSMD5K1F40C1 output_files/safe_idle.sof safe_idle.jic
FPGA-Stratix-V/docs/resume-8-pages.md:297:- Programmation prévue par **SVF** (`quartus_cpf -c design.sof design.svf` puis
FPGA-Stratix-V/docs/projet-pcie-x1.md:169:`quartus_cpf -c design.sof design.svf` puis
FPGA-Stratix-V/docs/projet-pcie-x1.md:340:quartus_cpf -c output_files/pcie_x1.sof pcie_x1.svf
FPGA-Stratix-V/docs/toolchain.md:163:  (`quartus_cpf -c design.sof design.svf`) puis `bash tools/jtag_program_svf.sh design.svf`.
FPGA-Stratix-V/docs/toolchain.md:256:| Binaires | `quartus_map`, `quartus_fit`, `quartus_asm`, `quartus_sta`, `quartus_cpf`, `quartus_pgm`, `quartus_sh`, `quartus_cdb`, `jtagconfig` → **tous démarrent** |
FPGA-Stratix-V/docs/inventaire-cartes.md:39:| **USERCODE distinct par carte** | lecture validée ; **écriture non exposée** par Quartus 21.1 : l'assignation QSF `USERCODE` est refusée, et `quartus_cpf -o jtag_usercode=…` produit un `.jic` **identique au bit près**. Il faudrait patcher le `.rbf` (fragile) ou passer par l'IHM. |
FPGA-Stratix-V/device/5SGSKF40I3LNAC.md:59:- Programmation : `quartus_cpf -c design.so
… [801 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/tools/jtag_program_svf.sh"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/references/storey-peak/sv_second_pcie_hip/README.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/tools/quartus_pgm_otma.sh"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/tools/jtag_program_svf.sh</path>
<type>file</type>
<content>
1: #!/usr/bin/env bash
2: # =============================================================================
3: # jtag_program_svf.sh — programme le FPGA via OpenOCD à partir d'un fichier SVF
4: #
5: # Intérêt : évite complètement le driver JTAG maison pour Quartus
6: # (jtag-quartus-ft232h) et le serveur jtagd — OpenOCD suffit.
7: #
8: # ⚠️ Non testé à ce jour (nécessite un bitstream, donc une licence Quartus).
9: #
10: # Préparation du SVF depuis Quartus :
11: #   quartus_cpf -c mon_design.sof mon_design.svf     # ou quartus_asm produit un .svf
12: #
13: # ⚠️ La programmation SVF écrit dans la SRAM de configuration du FPGA : elle est
14: #    volatile. Le bitstream d'usine reste intact dans la flash de configuration.
15: #    Pour écrire dans la flash, utiliser un .jic (SFL) et une sauvegarde préalable.
16: #
17: # Usage :  bash tools/jtag_program_svf.sh mon_design.svf
18: # =============================================================================
19: set -euo pipefail
20: 
21: SVF="${1:?usage: $0 <fichier.svf>}"
22: [ -f "$SVF" ] || { echo "fichier introuvab
… [520 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/references/storey-peak/sv_second_pcie_hip/README.md</path>
<type>file</type>
<content>
1: # Short walkthrough on how to enable second, hidden PCIe HIP on 5SGSMD5K1F40C1 (5SGSKF40I3LNAC)
2: 
3: 1. Create a file named `preload_me.c` with following content:
4: 
5: ```c
6: #include <stdio.h>
7: #include <dlfcn.h>
8: #include <stdlib.h>
9: #include <string.h>
10: #include <stdbool.h>
11: 
12: void *lib_ptr = NULL;
13: bool (*is_global_id_enabled_next)(void *db, unsigned id);
14: 
15: void do_init() {
16: 	if (lib_ptr != NULL)
17: 		return;
18: 	lib_ptr = dlopen("libddb_dev.so", RTLD_LOCAL | RTLD_LAZY);
19: 	if (lib_ptr == NULL) {
20: 		fprintf(stderr, "failed to open libddb_dev.so\n");
21: 		exit(1);
22: 	}
23: 	is_global_id_enabled_next = dlsym(lib_ptr, "_ZNK12DEV_DIE_INFO20is_global_id_enabledEj");
24: 	if (is_global_id_enabled_next == NULL) {
25: 		fprintf(stderr, "failed to dlsym _ZNK12DEV_DIE_INFO20is_global_id_enabledEj\n");
26: 		exit(1);
27: 	}
28: }
29: 
30: bool _ZNK12DEV_DIE_INFO20is_global_id_enabledEj(void *db, unsigned id) {
31: 	do_init();
32: 	if (id == 1174964) // global id of forbidden PCIe block
33: 		return
… [695 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/tools/quartus_pgm_otma.sh</path>
<type>file</type>
<content>
1: #!/usr/bin/env bash
2: # =============================================================================
3: # quartus_pgm_otma.sh — quartus_pgm avec le câble JTAG embarqué (FT232H)
4: #
5: # Le câble « OTMA FT232H » n'est visible par Quartus que si :
6: #   1. le démon jtagd est arrêté (il garde le FT232H ouvert) ;
7: #   2. OpenOCD a initialisé le MPSSE du FT232H juste avant ;
8: #   3. le greffon libjtag_hw_otma.so est chargé avec un libstdc++ récent
9: #      (il exige GLIBCXX_3.4.32, absent du libstdc++ livré avec Quartus 21.1).
10: #
11: # Ce script enchaîne les trois et passe les arguments à quartus_pgm.
12: #
13: # Usage :
14: #   bash tools/quartus_pgm_otma.sh -l
15: #   bash tools/quartus_pgm_otma.sh -m jtag -o "p;output_files/safe_idle.sof"
16: #   bash tools/quartus_pgm_otma.sh -m jtag -o "e;/tmp/factory.jic;EPCQ256"
17: # =============================================================================
18: set -euo pipefail
19: 
20: HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
21: # shellcheck source=/dev/null
22: source "$HERE/quartus_env.sh" >
… [1416 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && grep -rn -- \"-n p\\|frequency=\\|voltage=\\|ftdi_location\" equipment-rig FPGA-Stratix-V 2>/dev/null | grep -v \"\\.git/\" | head -40", "description": "Cherche options SVF précises et ftdi_location"}`

  ```
(no output)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && ls -la docs/captures docs/bios/captures | head -40 && echo \"=== inventory ===\" && ls -la inventory inventory/raw 2>/dev/null", "description": "Liste captures et inventaire du rig"}`

  ```
docs/bios/captures:
total 3472
drwxr-xr-x. 1 stephane stephane 45044  5 déc 10:31 .
drwxr-xr-x. 1 stephane stephane    34  5 déc 10:31 ..
-rw-r--r--. 1 stephane stephane 17114  5 déc 10:31 0220ea9c64d026104cfd84e56a6bb42a3927ed4b887f1345376c00573a71d561.png
-rw-r--r--. 1 stephane stephane  1498  5 déc 10:31 0220ea9c64d026104cfd84e56a6bb42a3927ed4b887f1345376c00573a71d561.txt
-rw-r--r--. 1 stephane stephane 18708  5 déc 10:31 02f271b3b9d9c7d30ac4ef2f38d86dc443c57992d8e4bbacee73f99f9d1e4477.png
-rw-r--r--. 1 stephane stephane  1646  5 déc 10:31 02f271b3b9d9c7d30ac4ef2f38d86dc443c57992d8e4bbacee73f99f9d1e4477.txt
-rw-r--r--. 1 stephane stephane 18362  5 déc 10:31 03e8a5ab1f79611ba3b3d5a318617633dc51158cfb263a540ce0e82ed0dcfe8a.png
-rw-r--r--. 1 stephane stephane  1647  5 déc 10:31 03e8a5ab1f79611ba3b3d5a318617633dc51158cfb263a540ce0e82ed0dcfe8a.txt
-rw-r--r--. 1 stephane stephane 12552  5 déc 10:31 045ae5701b38f8ef4f37f0c4d620a1327e9bcce1cacce0f2d30c5896fa988b99.png
-rw-r--r--. 1 stephane stephane   939  5 déc 10:31 045ae5701b38f8ef4f37f0c4d620a1327e9bcce1cacce0f2d30c5896fa988b99.txt
-rw-r--r--. 1 stephane stephane 12512  5 déc 10:31 06765520c7fdca833ea14cc27f760c41f173d6d63c9e38fd669
… [3828 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && grep -rn -- \"quartus_cpf -c -n\\|ftdi_location\" Qtrinet 2>/dev/null | grep -v \"\\.git/\" | head -20", "description": "Cherche options SVF dans Qtrinet"}`

  ```
[still running after 60000ms; moved to background job bash-2074]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && ls docs/captures 2>&1; echo \"=== bios/captures count ===\"; ls docs/bios/captures | wc -l; ls docs/bios/captures/*.json 2>/dev/null | head", "description": "Vérifie dossiers de captures"}`

  ```
bios-main-2x.png
bios-main-800x600.png
=== bios/captures count ===
332
docs/bios/captures/13d2caaadd6bab39b0bd9399d16165770ec41883af02a1a41b20be155067f1ba.json
docs/bios/captures/manifest.json
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios/README.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios/README.md</path>
<type>file</type>
<content>
1: # BIOS du rig — captures et menus
2: 
3: **165 écrans** capturés automatiquement (convertisseur VGA-USB, `/dev/video5`, 800×600),
4: archivés par empreinte perceptuelle : `captures/<sha256>.png` (palette VGA 16), `.txt` (OCR trié),
5: `.json` (blocs avec coordonnées), `manifest.json`.
6: 
7: ## Méthode
8: 
9: - Visionneuse/capture web (`bios-menu-capture`, repo public) : image live + OCR + archivage.
10: - Palette VGA/EGA 16 couleurs (couleurs d'origine du BIOS) ; `--mono` pour noir sur gris.
11: - Navigation libre au clavier ; chaque écran stable et nouveau est capturé une seule fois.
12: - L'OCR (RapidOCR) fournit les **coordonnées** des blocs, ce qui permet de reconstituer la
13:   grille de caractères, les régions (en-tête, onglets, contenu, aide, pied), la barre de
14:   défilement et de fusionner les vues d'une même page prises à des défilements différents.
15: 
16: ## Index des écrans
17: 
18: | Hash | Blocs | Titre / première ligne | Fichiers |
19: |---|---|---|---|
20: | `0220ea9c64d02610` | 56 | Chipset | `.png` `.txt` `.json` |
21: | `02f271b3b9d9c7d3` | 
… [13400 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios-rig.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios-rig.md</path>
<type>file</type>
<content>
1: # BIOS du rig — configuration PCIe pour le projet Drave
2: 
3: > **But.** Exposer les slots PCIe utiles (les 4 × x1 du PCH), préparer le x8/x8x8 du PEG et le BAR0 des cartes — **sans perdre la NIC** (le seul lien SSH du rig).
4: >
5: > **Règle de ce document.** Les faits « mesurés » sont datés et reproductibles ; les **maquettes d'écran** et les **noms de menus** sont des hypothèses (BIOS AMI Aptio de carte minière) à **confirmer à l'écran**. On ne note « fait » que ce qui a été lu.
6: 
7: ## 1. État mesuré (2026-12-03)
8: 
9: | Élément | Valeur mesurée | Commande |
10: |---|---|---|
11: | BIOS | **5.6.5**, 2021-01-25 | `dmidecode -t bios` |
12: | Slots DMI | **5** : `J6B2` (PEG `00:01.0`) + `J6B1` (`00:1c.3`), `J6D1` (`00:1c.4`), `J7B1` (`00:1c.5`), `J8B4` (`00:1c.6`) | `dmidecode -t slot` |
13: | Connecteurs physiques | **8 × x16** (relevé utilisateur) — 3 n'ont ni DMI ni upstream mesuré | — |
14: | Arbre PCIe | **11 devices** ; `00:01.0` → bus 01 → NIC Realtek `01:00.0` | `lspci -Dnn` / `lspci -t` |
15: | Root ports PCH | **absents** (`00:1c.*` inexistants dans l'es
… [10440 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && ls docs/jtag-rig.md 2>&1; git log --oneline --all -- docs/jtag-rig.md | cat; echo \"=== tous les liens md internes ===\"; grep -rno \"\\]([^)]*\\.md[^)]*)\" docs README.md CONTRIBUTING.md inventory 2>/dev/null | wc -l", "descri … [40 caractères tronqués]`

  ```
ls: cannot access 'docs/jtag-rig.md': No such file or directory
=== tous les liens md internes ===
77
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/hardware.md", "limit": 120}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/hardware.md</path>
<type>file</type>
<content>
1: # Inventaire matériel — GW-B856D
2: 
3: > **Collecte du 2026-12-01**, en SSH depuis Hauru, sur l'image stable
4: > (racine NFS en lecture seule). Données brutes complètes :
5: > [`inventory/raw/gw-b856d-2026-12-01.txt`](../inventory/raw/gw-b856d-2026-12-01.txt).
6: > Données structurées : [`inventory/gw-b856d.yml`](../inventory/gw-b856d.yml).
7: >
8: > `GW-B856D` est le **nom de projet** de la machine. Le firmware ne l'expose
9: > pas : le DMI renvoie `Default string` / `INTEL B85` / `V5.51`. Cette carte est
10: > une plateforme B85 LGA1150 générique, de type carte de minage revendue sous
11: > plusieurs noms. **Aucun support constructeur fiable n'a été identifié.**
12: 
13: ## 1. Synthèse
14: 
15: | Élément | Valeur observée | Source |
16: |---|---|---|
17: | Hôte | `gw-b856d`, `10.42.0.21/24`, MAC `20:12:21:68:00:39` | `ip`, `lspci` |
18: | Carte mère | `INTEL B85`, révision `V5.51`, n° `MB-202101252021` | DMI type 2 |
19: | Chipset | Intel B85 Express (Lynx Point) | `lspci` |
20: | BIOS | AMI `5.6.5`, `2021-01-25`, ROM 4 Mio, UEFI capable | DMI type 0 |
21: | CPU | 
… [4862 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && grep -n \"^#\\|^##\\|^###\\|Voir\\|Référence\\|FPGA\" docs/hardware.md | head -80", "description": "Structure de hardware.md"}`

  ```
1:# Inventaire matériel — GW-B856D
13:## 1. Synthèse
34:## 2. Identification SMBIOS
55:## 3. Processeur
73:Il suffit pour piloter le PXE/NFS, `openFPGALoader`, `yosys`/`nextpnr` sur de
74:petits designs, mais pas pour de la compilation FPGA lourde ou de la simulation
77:## 4. Mémoire
96:## 5. Carte mère, chipset et BIOS
110:### 5.1 Contrôleurs SATA et USB 3.0 désactivés
129:# attendu : 00:1f.2 SATA, 00:14.0 xHCI
133:câbles JTAG/USB des FPGA fonctionnent en USB 2.0. Pour un SSD, il faut activer
136:## 6. PCIe : topologie logique
138:### 6.1 Budget de lanes
149:### 6.2 Ports racine déclarés par l'ACPI
171:### 6.3 Slots décrits par le SMBIOS
191:### 6.4 Les 8 slots : 3 CPU PEG + 5 PCH x1
219:#### Largeurs CPU : 16 lanes à partager
236:#### Les 5 slots PCH
240:petit FPGA, pas à un accélérateur mémoire. Le PCH B85 a 8 lanes ; 5 sont
252:### 6.5 Le NIC occupe PEG0
284:### 6.6 Cartes présentes et cartes cibles
286:Au moment de la collecte : **aucune carte FPGA, GPU ou accélérateur** n'est
301:**PLX PEX8747** ou un second hôte. Voir
304:### 6.7 Procédure pour cartographier les 8 slots
331:## 7. Stockage, USB et audio
333:### Stockage
341:### USB
348:### Audio et affichage
355:## 8. Réseau

… [814 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && grep -n \"^#\\|^##\\|Voir\\|Référence\" docs/network.md docs/boot-flow.md docs/runbook.md docs/troubleshooting.md docs/architecture.md docs/security.md docs/INCIDENT-2026-12-01-overlayroot.md docs/adr/*.md | head -100", "descri … [43 caractères tronqués]`

  ```
docs/network.md:1:# Réseau et firewall
docs/network.md:6:## Plan d'adressage
docs/network.md:21:## Pourquoi une NIC dédiée
docs/network.md:32:Voir [ADR 0002](adr/0002-dedicated-lab-nic.md).
docs/network.md:34:## Configuration de l'interface
docs/network.md:53:## dnsmasq
docs/network.md:86:### Diagnostic
docs/network.md:95:## NFS
docs/network.md:119:## Firewall (firewalld)
docs/network.md:143:## IPv6
docs/network.md:149:## MTU
docs/network.md:154:## Variante sans NIC dédiée (proxy-DHCP)
docs/network.md:170:## Ajouter un second nœud
docs/boot-flow.md:1:# Séquence de démarrage
docs/boot-flow.md:6:> menu iPXE 15 s ; boot estimé **29–37 s**, pas 15 s. Voir la
docs/boot-flow.md:10:## Vue chronologique
docs/boot-flow.md:30:## Étape 1 — PXE du firmware
docs/boot-flow.md:52:## Étape 2 — iPXE
docs/boot-flow.md:76:## Étape 3 — Noyau et initramfs
docs/boot-flow.md:107:## Étape 4 — Racine NFS + overlay
docs/boot-flow.md:130:## Étape 5 — systemd
docs/boot-flow.md:153:## Étape 6 — Persistance
docs/boot-flow.md:172:## Ce qui se passe au reboot
docs/boot-flow.md:188:## Journal du boot
docs/runbook.md:1:# Runbook
docs/runbook.md:9:## 0. Prérequis
docs/runbook.md:27:## 1. Première installation
docs/r
… [3996 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification automatique de tous les liens relatifs des deux dépôts

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && cat > /tmp/check_links.py <<'EOF'\nimport os, re, sys\n\ndef check(root):\n    bad = []\n    for dirpath, dirnames, filenames in os.walk(root):\n        if '/.git' in dirpath or '/build' in dirpath or '/output_files' in dirpath or '/db' in d … [1178 caractères tronqués]`

  ```
### equipment-rig
### FPGA-Stratix-V
references/storey-peak/README.md:10: eBay-storey-peak.png?raw=true
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && ls references/storey-peak/ | head -20 && echo \"---\" && sed -n '1,20p' references/storey-peak/README.md", "description": "Inspecte lien image eBay"}`

  ```
block_diagram.png
BOM.md
catapult_v2_pikes_peak
eBay-storey-peak.png
firmware
jtag-quartus-ft232h
jtag-quartus-ft323h-windows
otma-pin-re
pp-sp-reference-design
README.md
sv_second_pcie_hip
sv_second_pcie_hip_windows
---
# storey-peak
Collected resources and getting started with Azure PCIe FPGA device

## Introduction

Getting started with production grade high-end FPGA devices is usually either extremely expensive (with official dev kits) or daunting (using refurbished hardware). This makes it prohibitive to start as a hobbyist.

There is a body of knowledge around the MSFT Azure Storey Peak boards which can be bought online for $80, and is an excellent all-round high-end FPGA board (PCIe, SDRAM, QSFP+, etc.) albeit from around 2015 or so.

![eBay ad for board](eBay-storey-peak.png?raw=true)

In this repo, I collect the different sources available online and add some of my own code that makes this all work on Windows.

There is a blog to support this repo on getting started quickly [here](https://devops.lol/azure-fpga).

## Architecture and features

The main components of the board (note that in this version the 2 PCIe x8 links go to a single x16 PCIe slot connector):
![block dia
… [24 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && grep -rn \"jtag-rig\\|docs/jtag\" equipment-rig --include=*.md; echo \"=== bios-menu-capture local ? ===\"; ls -d bios-menu-capture 2>&1; ls -d Qtrinet 2>&1", "description": "Cherche références jtag-rig et dépôts voisins"}`

  ```
equipment-rig/docs/bios-rig.md:102:9. Programmer la carte 1 en SRAM (SVF + OpenOCD, cf. `docs/jtag-rig.md`) puis `echo 1 > /sys/bus/pci/rescan` ; `lspci -Dnn | grep -i 1414` doit montrer l'endpoint.
=== bios-menu-capture local ? ===
bios-menu-capture
Qtrinet
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/bios-menu-capture && ls -la && sed -n '1,80p' README.md", "description": "Lit README bios-menu-capture"}`

  ```
total 44
drwxr-xr-x. 1 stephane stephane   202  5 déc 09:48 .
drwxr-xr-x. 1 stephane stephane  2710  5 déc 08:54 ..
-rwxr-xr-x. 1 stephane stephane  8887  5 déc 09:44 bios_capture.py
-rwxr-xr-x. 1 stephane stephane  4617  5 déc 09:50 bios_view.py
drwxr-xr-x. 1 stephane stephane 45044  5 déc 10:28 captures
drwxr-xr-x. 1 stephane stephane   128  5 déc 10:41 .git
-rw-r--r--. 1 stephane stephane    36  5 déc 08:54 .gitignore
-rw-r--r--. 1 stephane stephane  1072  5 déc 08:54 LICENSE
drwxr-xr-x. 1 stephane stephane    56  5 déc 09:48 __pycache__
-rw-r--r--. 1 stephane stephane  4797  5 déc 10:41 README.md
-rw-r--r--. 1 stephane stephane    49  5 déc 08:54 requirements.txt
-rw-r--r--. 1 stephane stephane   792  5 déc 09:48 view.html
# bios-menu-capture

**Capture automatique et sans doublon des écrans d'un BIOS** (ou de tout menu texte) via un
convertisseur **VGA-USB**, avec OCR et noms de fichiers **hashés**. Conçu pour reconstituer des
menus complets — y compris les parties cachées par le défilement — sans être limité par la
résolution de l'écran.

## Pourquoi

Les BIOS/UEFI n'exposent leurs réglages que page par page, avec des listes **scrollables** :
une capture d'écran classique ne 
… [2644 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/inventaire-cartes.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/inventaire-cartes.md</path>
<type>file</type>
<content>
1: # Inventaire des cartes Storey Peak
2: 
3: > Les quatre cartes sont **identiques du point de vue logiciel**. Ce registre
4: > est la seule façon fiable de savoir laquelle est laquelle : il s'appuie sur
5: > une **étiquette physique**, à poser sur le support métallique de chaque carte.
6: 
7: ## Cartes
8: 
9: | Carte | Étiquette | Sauvegarde d'usine | Flash `safe_idle` | Emplacement |
10: |---|---|---|---|---|
11: | 1 | `SP-1` | `backups/storey-peak-factory-20261201-1521.jic` | 2026-12-01 15:45 | **rig**, slot à noter |
12: | 2 | `SP-2` | `backups/storey-peak-factory-carte2-20261201-1826.jic` | 2026-12-01 19:11 | banc Hauru |
13: | 3 | `SP-3` | `backups/storey-peak-factory-carte3-20261201-1956.jic` | 2026-12-01 20:41 | banc Hauru |
14: | 4 | `SP-4` | `backups/storey-peak-factory-carte4-20261201-2224.jic` | 2026-12-01 23:09 | banc Hauru |
15: 
16: Les sauvegardes d'usine des cartes 1, 2 et 3 sont **identiques** (sha256
17: `d309759d9acecf8a91ff49bcf4e5a04605aa42d196968b58422fd04a0b3cca9d`).
18: **La carte 4 est différente** : sha256
19: `327f099e207399ff1299d6e
… [2359 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-auto.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/leds-lien.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-auto.md</path>
<type>file</type>
<content>
1: # PCIe multi-largeur : x8 → x4/x2/x1, x8x8, et le repli « inerte »
2: 
3: > **Décision du 2026-12-02.** La carte n'a pas besoin d'un bitstream par largeur : le
4: > **LTSSM** du Hard IP négocie la largeur à l'entraînement. Le design de référence
5: > (2 Hard IP x8, 40G QSFP, DDR3) sert de base ; le **x1 forcé** (`pcie_x1/`) devient le
6: > repli si un BIOS refuse le x8 dans un slot x1.
7: 
8: ## 1. Ce que la carte et le slot négocient
9: 
10: | Niveau | Qui décide | Ce qu'on obtient |
11: |---|---|---|
12: | **Largeur du lien** | le **LTSSM** (PCIe) : le max du design × le max du slot | **x8** en PEG x16, **x4/x2/x1** selon le slot/le riser, **down** si aucune voie |
13: | **x8x8** | la **plateforme** (BIOS/plan de voies) + les **2 Hard IP** | 2 liens x8 **seulement** si le x16 est bifurqué ; sinon le 2ᵉ HIP reste down |
14: | **Rien** | le **design** (lien down propre) | HIP en reset, aucun BAR prêt, le BIOS ignore le device → **le POST passe** |
15: 
16: **Conséquence** : un design **x8** (les 8 voies, `lane_mask = 0xFF`) est le bon
17: bitstream par défaut 
… [2054 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/leds-lien.md</path>
<type>file</type>
<content>
1: # Les 8 LEDs vertes = la largeur de lien (auto-détection)
2: 
3: > **Décision du 2026-12-02.** Le même bitstream pour toutes les cartes ; les LEDs
4: > montrent ce que le slot a réellement accordé. La carte est la source de vérité.
5: 
6: ## Les broches (vérifiées au qsf de référence)
7: 
8: | LED | Broche | LED | Broche |
9: |---|---|---|---|
10: | `LEDS[0]` | `PIN_A11` | `LEDS[4]` | `PIN_C9` |
11: | `LEDS[1]` | `PIN_A10` | `LEDS[5]` | `PIN_C8` |
12: | `LEDS[2]` | `PIN_B10` | `LEDS[6]` | `PIN_B8` |
13: | `LEDS[3]` | `PIN_C10` | `LEDS[7]` | `PIN_A8` |
14: 
15: ## Le comportement
16: 
17: | État | LEDs |
18: |---|---|
19: | lien **x1** en L0 | 1 LED (LED0) |
20: | lien **x2** | LEDs 0–1 |
21: | lien **x4** | LEDs 0–3 |
22: | lien **x8** | LEDs 0–7 |
23: | lien **down** (slot sans voie, riser) | **clignotement lent** (toutes ensemble) |
24: | x8x8 (2 HIP) | la barre du HIP1 (8 LEDs) + un témoin du HIP2 (à définir, cf. § suite) |
25: 
26: ## Le RTL
27: 
28: [`rtl/link_led.sv`](../rtl/link_led.sv) : `ltssmstate` (L0 = `5'h10`), `link_width`
29: (la largeur **négociée**, 
… [1086 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && grep -n \"^#\\|^##\\|Voir\\|equipment-rig\\|rig\\|BIOS\\|slot\" docs/multicartes.md docs/carte-storey-peak.md docs/projet-pcie-x1.md pcie_x1/README.md | head -120", "description": "Repère renvois et structure docs FPGA"}`

  ```
docs/multicartes.md:1:# Multi-cartes : mise à l'échelle locale et externe
docs/multicartes.md:4:> déportées dans une autre machine. Ce document fixe les contraintes réelles (slots,
docs/multicartes.md:7:## 1. Inventaire des slots du T7910 (relevé `dmidecode -t slot`, 2026-09-25)
docs/multicartes.md:21:- **CPU2** (bus `9f`–`ff`, NUMA node 1) : les 2 slots ×16 pour les cartes FPGA.
docs/multicartes.md:23:### Conséquences NUMA
docs/multicartes.md:29:## 2. Voies PCIe disponibles
docs/multicartes.md:32:- La carte consomme **x8** (un Hard IP) — le port amont du slot est ×16.
docs/multicartes.md:38:### Capacité locale réaliste
docs/multicartes.md:48:> slot ×16. Vérifier que ses slots aval sont **câblés ×16** (beaucoup ne le sont qu'en ×8),
docs/multicartes.md:51:## 3. Topologie GPU (corrigée)
docs/multicartes.md:65:## 4. Architectures de distribution de charge
docs/multicartes.md:67:### A. Data-parallel (le plus simple, à faire en premier)
docs/multicartes.md:74:### B. Tensor-parallel / modèle partitionné (nécessite l'interconnexion)
docs/multicartes.md:82:### C. Ring 40G (préparation)
docs/multicartes.md:91:## 5. Tests à faire lors de l'ajout de la 2ᵉ carte
docs/multicartes.md:104:## 6. 
… [7430 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && sed -n '130,340p' docs/hardware.md", "description": "Lit section PCIe de hardware.md"}`

  ```
```

Conséquence actuelle : aucun disque SATA, aucun port USB 3.0 utilisable ; les
câbles JTAG/USB des FPGA fonctionnent en USB 2.0. Pour un SSD, il faut activer
le SATA et vérifier le câblage.

## 6. PCIe : topologie logique

### 6.1 Budget de lanes

| Origine | Lanes | Génération | Ports racine |
|---|---:|---|---|
| CPU Haswell (Celeron G1840) | 16 | PCIe 3.0 | `PEG0`, `PEG1`, `PEG2` (partagent les 16 lanes) |
| PCH B85 | 8 | PCIe 2.0 | `RP01` à `RP08` |

Les trois ports PEG sont des **fonctions du même contrôleur CPU** : ils ne
s'ajoutent pas aux 16 lanes. Le firmware actuel n'expose que `PEG0` en x16 ; une
bifurcation x8/x8 ou x8/x4/x4 n'est pas visible.

### 6.2 Ports racine déclarés par l'ACPI

L'ACPI décrit 3 ports PEG et 8 ports PCH, même si la plupart ne sont pas
énumérés quand les slots sont vides :

| Nom ACPI | Adresse PCI | Origine | État observé |
|---|---|---|---|
| `PEG0` | `00:01.0` | CPU | **énuméré**, x16 capable, NIC derrière |
| `PEG1` | `00:01.1` | CPU | déclaré ACPI, non énuméré |
| `PEG2` | `00:01.2` | CPU | déclaré ACPI, non énuméré |
| `RP01` | `00:1c.0` | PCH | déclaré ACPI, non énuméré |
| `RP02` | `00:1c.1` | PCH | déclaré ACPI, non énuméré |
| `RP03` 
… [7463 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/carte-storey-peak.md", "offset": 75, "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/carte-storey-peak.md</path>
<type>file</type>
<content>
75:    **Inutile si un seul endpoint x8 suffit** — ce qui est le cas du flux NIPADA actuel.
76: 4. ⚠️ **Bifurcation** : la carte apparaît comme **deux fonctions PCIe x8** sur les voies 0-7
77:    et 8-15. Le slot hôte **doit supporter la bifurcation x8x8** pour voir les deux.
78:    Sans elle, un seul endpoint est visible (constaté sur T3600, sur PowerEdge R720, et sur
79:    le T7910 — voir §6).
80: 
81: ## 5. JTAG / configuration
82: 
83: - **Pas de USB-Blaster** : la carte utilise son **FT232H embarqué** sur USB-B.
84: - Deux voies d'accès :
85:   - **OpenOCD** : `openocd -f interface/ftdi/um232h.cfg -c "adapter speed 2000; transport select jtag; jtag newtap auto0 tap -irlen 10 -expected-id 0x029070dd; init; exit;"`
86:     (IDCODE attendu **`0x029070dd`**, IRLEN 10).
87:   - **Quartus Programmer** : nécessite le driver JTAG maison
88:     ([jtag-quartus-ft232h](https://github.com/j-marjanovic/jtag-quartus-ft232h), version
89:     Windows [ici](https://github.com/ruurdk/jtag-quartus-ft323h-windows)) — il doit être
90:     compilé et copié dans `quartus/linux6
… [4029 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && sed -n '80,110p' pcie_x1/README.md && echo \"=== projet-pcie-x1 refs ===\" && sed -n '327,385p' docs/projet-pcie-x1.md", "description": "Lit références pcie_x1 et projet"}`

  ```
sudo lspci -vv -s <bus>:00.0 | grep -E 'LnkCap|LnkSta|Region'
```

## Matériel de test

| Hôte | Slot | Usage |
|---|---|---|
| Hauru | Slot2_CPU2 x16 Gen3 (libre) | itération rapide x8/x1 |
| Rig GW-B856D | un des 5 slots PCH x1 | cible finale |
| Rig GW-B856D | PEG0 x16 (NIC déplacé) | si test x16 nécessaire |

La carte Storey Peak est **alimentée par le slot** ; un slot x1 est spécifié
25 W. Pour 4 cartes, vérifier le 12 V/Molex des slots et la puissance de la
PSU avant de conclure.

## Références

- [`../docs/projet-pcie-x1.md`](../docs/projet-pcie-x1.md) — plan complet, phases,
  risques, critères d'acceptation.
- [`../docs/carte-storey-peak.md`](../docs/carte-storey-peak.md) — matériel.
- [`../docs/toolchain.md`](../docs/toolchain.md) — Quartus/JTAG/licence.
- [`../docs/journal-bringup.md`](../docs/journal-bringup.md) — constats.
=== projet-pcie-x1 refs ===
## 10. Commandes de référence

```bash
cd ~/GitHub/FPGA-Stratix-V
bash tools/fetch_reference_design.sh
source tools/quartus_env.sh
bash tools/jtag_scan.sh

# Compilation du projet x1 (une fois créé)
cd pcie_x1
quartus_sh --flow compile pcie_x1

# SVF et programmation SRAM
quartus_cpf -c output_files/pcie_x1.sof pcie_x1.svf
… [1589 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && echo \"--- rig remotes ---\" && git remote -v && cd ../FPGA-Stratix-V && echo \"--- fpga remotes ---\" && git remote -v; echo \"--- bios-menu-capture ---\"; cd ../bios-menu-capture && git remote -v; echo \"--- Qtrinet ---\"; cd … [82 caractères tronqués]`

  ```
--- rig remotes ---
origin	git@github.com:stephanedenis/equipment-rig.git (fetch)
origin	git@github.com:stephanedenis/equipment-rig.git (push)
--- fpga remotes ---
--- bios-menu-capture ---
origin	git@github.com:stephanedenis/bios-menu-capture.git (fetch)
origin	git@github.com:stephanedenis/bios-menu-capture.git (push)
--- Qtrinet ---
origin	git@github.com:stephanedenis/drave.git (fetch)
origin	git@github.com:stephanedenis/drave.git (push)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && sed -n '1,60p' docs/fpga-workflow.md >/dev/null; sed -n '150,175p' docs/troubleshooting.md; echo \"=== runbook 7 ===\"; sed -n '170,200p' docs/runbook.md", "description": "Lit sections FPGA du runbook et troubleshooting"}`

  ```
- politique `rig-lab-forward` : `firewall-cmd --get-policies` ;
- DNS : `dig @10.42.0.1 deb.debian.org` depuis le nœud ;
- si `ENABLE_NAT=0`, c'est normal : l'image contient déjà les paquets.

## FPGA non détecté

```sh
lsusb
dmesg | tail -30
openFPGALoader --list-cables
ls -l /dev/bus/usb/*/*
```

- câble JTAG mal alimenté (VREF) ;
- udev : `sudo udevadm control --reload-rules && sudo udevadm trigger` ;
- l'utilisateur doit être dans `plugdev`/`dialout` (session SSH : se
  reconnecter après modification) ;
- certains câbles clone FTDI nécessitent `-c ft2232` explicite.

## L'heure est fausse

Normal sans RTC fiable et sans NAT. `timedatectl` sur le nœud ; si le NAT est
actif, `systemctl status systemd-timesyncd`. Sinon, l'heure n'a pas d'importance
pour un build local, mais peut invalider TLS : dans ce cas, synchroniser à la
main (`sudo date -s ...`) ou activer le NAT.

=== runbook 7 ===
réservées, répertoire d'état propre, entrée d'inventaire. Le même menu et la
même image servent tous les nœuds.

## 7. Ajouter une carte PCIe

1. couper l'alimentation (prise + PSU) ;
2. installer la carte, vérifier le riser et l'alimentation auxiliaire ;
3. redémarrer, `make ssh CMD='lspci -Dnn'`
… [754 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && echo \"=== build_x8.sh ===\" && cat tools/build_x8.sh && echo \"=== jtag_scan.sh ===\" && cat tools/jtag_scan.sh && echo \"=== jtag_read_id.sh ===\" && cat tools/jtag_read_id.sh", "description": "Lit scripts build et JTAG"}`

  ```
=== build_x8.sh ===
#!/usr/bin/env bash
# =============================================================================
# build_x8.sh — construit le design de référence (2 HIP x8) pour la Storey Peak :
# Qsys → compilation Quartus → SVF (SRAM). Réutilisable ; les logs dans work/.
#
# USAGE.  bash tools/build_x8.sh [--svf]
#   --svf : génère aussi le .svf (quartus_cpf) pour tools/jtag_program_svf.sh
#
# PRÉREQUIS. Quartus Standard 21.1 (licence), le design de référence cloné
# (tools/fetch_reference_design.sh), qsys-generate (sopc_builder/bin).
# =============================================================================
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REF="$HERE/references/pp-sp-reference-design"
LOG="$HERE/work/x1"; mkdir -p "$LOG"
source "$HERE/tools/quartus_env.sh"
QSYS="$HOME/intelFPGA/21.1/quartus/sopc_builder/bin/qsys-generate"

[ -d "$REF" ] || { echo "design de référence absent : bash tools/fetch_reference_design.sh" >&2; exit 1; }
echo "== Qsys =="
( cd "$REF" && "$QSYS" qsys/system.qsys --synthesis=VERILOG --output-directory=qsys \
    --family="Stratix V" --part=5SGSMD5K1F40C1 > "$LOG/qsys-gen.log" 2>&1 )
mkdir -p "$REF/qsys/sy
… [3146 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && git ls-files references | head -5; echo \"count: $(git ls-files references | wc -l)\"; cat .gitignore", "description": "Vérifie si references est versionné"}`

  ```
count: 0
sim_build_k1/
sim_build_k2/
__pycache__/
results.xml
*.wlf
transcript
vsim.wlf
output_files/
db/
incremental_db/
*.rpt
*.smsg
*.summary
*.qws
nipada_k1.qsf
nipada_k2.qsf
references/
greybox_tmp/
*.qdb
*.sof
*.svf
*.pof
*.jic
*.rbf
*.sopcinfo
qwave.db
design.bin
qrun.log
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && sed -n '1,40p' docs/journal-bringup.md && echo \"...\" && sed -n '200,230p' docs/journal-bringup.md && echo \"=== fin ===\" && sed -n '315,340p' docs/journal-bringup.md", "description": "Lit journal-bringup extraits"}`

  ```
# Journal de bring-up — 2026-09-25 → 2026-12-01

> Trace datée des constats faits sur `Hauru` (Dell Precision Tower 7910, openSUSE
> Tumbleweed, 2× Xeon E5-2687W v3, 2× Quadro RTX 5000, 1 carte Stratix V installée).
> Sert de mémoire de dépannage : chaque entrée dit **ce qui a été observé**, pas ce qui
> est supposé.

## 1. Carte présente et fonctionnelle côté PCIe

```
a1:00.0 Unassigned class [ff00]: Microsoft Corporation Device [1414:b101] (rev 01)
  Region 0: Memory at e0000000 (32-bit, non-prefetchable) [disabled] [size=256M]
  Region 2: Memory at f0000000 (32-bit, non-prefetchable) [disabled] [size=1K]
  Capabilities: [50] MSI: Enable- Count=1/4 Maskable- 64bit+
  LnkCap: Port #1, Speed 8GT/s, Width x8
  LnkSta: Speed 8GT/s, Width x8
  DevSta: CorrErr+ NonFatalErr- FatalErr- UnsupReq+ ...
  NUMA node: 1
```

- **Firmware d'usine Microsoft** (vendor `1414`), pas le design communautaire (qui
  présenterait `1172:...` avec le subsystem `01a2`).
- **Aucun driver lié** → BAR désactivés, MSI désactivé, IRQ 255. C'est normal.
- `CorrErr+` / `UnsupReq+` : bits collants à acquitter lors du bind d'un driver.
- Port amont `a0:02.0` : `LnkCap Width x16`, `LnkSta Width x8` → **le ×8 vient
… [3435 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && cat tools/fetch_reference_design.sh && echo \"=== gitignore complet ===\" && grep -n \"references\" .gitignore", "description": "Lit fetch_reference_design.sh"}`

  ```
#!/usr/bin/env bash
# =============================================================================
# fetch_reference_design.sh — récupère les designs communautaires de référence
#                             pour la carte Storey Peak dans references/
#
# Rien n'est versionné (references/ est dans .gitignore) : ce script permet de
# retrouver l'état exact des dépôts tiers sans les copier dans ce repo.
#
# Usage :  bash tools/fetch_reference_design.sh [--update]
# =============================================================================
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="$ROOT/references"
mkdir -p "$DEST"

repos=(
  "https://github.com/j-marjanovic/pp-sp-reference-design.git"
  "https://github.com/j-marjanovic/pp-sp-linux-driver.git"
  "https://github.com/ruurdk/storey-peak.git"
)

for url in "${repos[@]}"; do
    name="$(basename "$url" .git)"
    if [ -d "$DEST/$name/.git" ]; then
        if [ "${1:-}" = "--update" ]; then
            echo "==> mise à jour $name"
            git -C "$DEST/$name" pull --ff-only
        else
            echo "==> $name déjà présent (utiliser --update pour rafraîchir)"
        fi
    else
        echo
… [657 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && python3 - <<'EOF'\nimport os, re\nfor root in ['equipment-rig','FPGA-Stratix-V']:\n    print('###', root)\n    for dp, dn, fns in os.walk(root):\n        if '/.git' in dp or '/build' in dp or '/references' in dp: continue\n        for fn in  … [668 caractères tronqués]`

  ```
### equipment-rig
equipment-rig/README.md:174: `INCIDENT-2026-12-01-overlayroot.md` (introuvable)
equipment-rig/docs/stratix-pcie.md:8: `~/GitHub/FPGA-Stratix-V/docs/carte-storey-peak.md` (introuvable)
equipment-rig/docs/stratix-pcie.md:52: `FPGA-Stratix-V/safe_idle/README.md` (introuvable)
equipment-rig/docs/network-baseline-2026-12-01.md:176: `docs/boot-flow.md` (introuvable)
equipment-rig/docs/network-baseline-2026-12-01.md:221: `docs/boot-flow.md` (introuvable)
equipment-rig/docs/bios-rig.md:102: `docs/jtag-rig.md` (introuvable)
equipment-rig/docs/adr/0002-dedicated-lab-nic.md:5: `docs/network.md` (introuvable)
equipment-rig/docs/adr/0002-dedicated-lab-nic.md:51: `docs/network.md` (introuvable)
equipment-rig/docs/adr/0003-ipxe-unified-menu.md:5: `docs/boot-flow.md` (introuvable)
equipment-rig/docs/adr/0004-docker-export-image.md:5: `docs/architecture.md` (introuvable)
equipment-rig/docs/adr/0001-nfs-root-overlay.md:5: `docs/architecture.md` (introuvable)
equipment-rig/docs/adr/0001-nfs-root-overlay.md:55: `docs/boot-flow.md` (introuvable)
equipment-rig/experiments/template/README.md:50: `docs/fpga-workflow.md` (introuvable)
equipment-rig/inventory/README.md:18: `docs/hardware.m
… [3841 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && ls -la scripts/ | head -30; echo \"=== capture_vga ===\"; ls -l scripts/capture_vga.py 2>&1; echo \"=== docs/captures ===\"; ls -la docs/captures", "description": "Vérifie script capture et dossier captures"}`

  ```
total 80
drwxr-xr-x. 1 stephane stephane   320  5 déc 10:41 .
drwxr-xr-x. 1 stephane stephane   426  4 déc 16:16 ..
-rwx--x--x. 1 stephane stephane  3687 28 nov 11:29 build-image.sh
-rwxr-xr-x. 1 stephane stephane  4446  4 déc 15:48 capture_vga.py
-rwxr-xr-x. 1 stephane stephane  3583  1 déc 16:19 collect-inventory.sh
-rwx--x--x. 1 stephane stephane  9503  2 déc 19:58 doctor.sh
-rwx--x--x. 1 stephane stephane   975 28 nov 11:28 keys.sh
-rwx--x--x. 1 stephane stephane  1395 28 nov 11:31 leases.sh
drwxr-xr-x. 1 stephane stephane    18 28 nov 11:28 lib
-rwx--x--x. 1 stephane stephane  2517 28 nov 12:00 lint.sh
-rwx--x--x. 1 stephane stephane   905  2 déc 19:57 new-experiment.sh
-rwx--x--x. 1 stephane stephane  6380 30 nov 22:31 publish-image.sh
-rwx--x--x. 1 stephane stephane  2679 28 nov 11:53 render.sh
-rwxr-xr-x. 1 stephane stephane  3747  2 déc 20:02 rigctl.sh
-rwx--x--x. 1 stephane stephane 13636  2 déc 19:57 setup-host.sh
-rwxr-xr-x. 1 stephane stephane  2787  2 déc 20:00 slots_pcie.sh
=== capture_vga ===
-rwxr-xr-x. 1 stephane stephane 4446  4 déc 15:48 scripts/capture_vga.py
=== docs/captures ===
total 40
drwxr-xr-x. 1 stephane stephane    74  4 déc 17:19 .
drwxr-xr-x. 1 steph
… [175 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && cat docs/adr/0002-dedicated-lab-nic.md", "description": "Lit ADR 0002"}`

  ```
# ADR 0002 — NIC et segment réseau dédiés au lab

- Statut : accepté
- Date : 2026-11-28
- Contexte : [`docs/network.md`](../network.md)

## Contexte

Hauru a deux NIC **intégrées** : `enp0s25` (I217-LM, « Integrated NIC », LAN maison) et `enp6s0` (I210, « Integrated NIC 2 », segment lab).
La box `192.168.1.1` fait déjà du DHCP sur le LAN. Le rig doit démarrer en PXE
et consommer du TFTP/NFS, sans perturber la maison.

Options :

1. **Tout sur le LAN** avec proxy-DHCP dnsmasq — pas de câble supplémentaire,
   mais dépend du firmware PXE, du filtrage de la box, et expose NFS/TFTP au
   LAN.
2. **VLAN dédié** — propre, mais impose un switch managé et une configuration
   VLAN sur Hauru.
3. **NIC dédiée + segment isolé** — un câble, aucun DHCP concurrent, exports
   limités au /24.

## Décision

Dédier `enp6s0` à `10.42.0.1/24`, sans route par défaut. dnsmasq, TFTP, NFS et
le nœud vivent uniquement sur ce segment. Le NAT vers la box est optionnel
(`ENABLE_NAT`), via firewalld.

## Conséquences

- Aucun risque de bail DHCP pour un appareil de la maison.
- NFS/TFTP ne sont pas exposés au LAN.
- Un câble direct suffit (auto-MDIX) ; un switch non managé permet d'ajouter des
  nœuds.
- `su
… [604 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && sed -n '160,200p' docs/network.md; echo \"=== fin boot-flow ===\"; sed -n '180,220p' docs/boot-flow.md; echo \"=== fin troubleshooting ===\"; sed -n '200,230p' docs/troubleshooting.md", "description": "Lit fins de network, boot … [24 caractères tronqués]`

  ```
port=0                      # pas de DNS local
dhcp-range=192.168.1.0,proxy
pxe-service=x86PC,"PXE",undionly.kpxe
```

Limites : la box doit laisser passer le DHCP ; le rig partage le segment
maison ; les exports NFS doivent viser `192.168.1.0/24` ; le NAT n'a plus de
sens. Cette variante n'est pas générée par ce dépôt — c'est un dépannage, pas
la cible.

## Ajouter un second nœud

1. Choisir une IP dans `10.42.0.0/24` (hors pool), par ex. `10.42.0.22`.
2. Ajouter une réservation MAC dans un fichier local de dnsmasq (ou étendre le
   template).
3. Créer `/srv/rig/state/<nom>` avec l'uid 1100.
4. Dupliquer l'hôte dans l'inventaire Ansible (`ansible/inventory/hosts.yml.in`).
5. Le même menu iPXE et la même image servent les deux nœuds ; l'état est
   séparé par répertoire.

Un vrai multi-nœuds demandera de rendre l'inventaire et les réservations
paramétrables par une liste (`NODES`), plutôt qu'un seul `RIG_*`. C'est une
évolution naturelle du dépôt, pas encore implémentée.
=== fin boot-flow ===
| `/var/lib/rig/**` | conservé |
| image NFS | inchangée (rebuild explicite) |
| bail DHCP | conservé côté dnsmasq (12 h) |

C'est volontaire : le nœud est un **banc jetable**. Pour rendre une
… [935 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && git branch --show-current; cd ../FPGA-Stratix-V && git branch --show-current; cd ../bios-menu-capture && git branch --show-current", "description": "Vérifie les branches par défaut"}`

  ```
main
main
master
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && sed -n '500,592p' docs/hardware.md", "description": "Lit fin de hardware.md"}`

  ```
### 10.5 Synthèse des mises à jour

| Composant | Version actuelle | Mise à jour disponible | Action |
|---|---|---|---|
| BIOS AMI | 5.6.5 (2021-01-25) | non identifiée | ne pas flasher sans image constructeur validée |
| Intel ME | 9.1.40.1000 (recovery 9.1.41.3024) | via BIOS uniquement | attendre une image BIOS vérifiée |
| Microcode CPU | 0x28 | non (dernière révision) | reconstruire l'image si paquet Debian mis à jour |
| NIC Realtek | r8169 / RTL8168evl | non | driver noyau uniquement |
| iGPU Intel | i915 | non | firmware noyau |
| FPGA / accélérateurs | aucune carte détectée | — | outils constructeur, bitstreams |
| `fwupd` | absent | — | pas de capsule UEFI ; mises à jour manuelles |

## 11. Checklist BIOS

À vérifier une fois, écran et clavier branchés :

- [ ] **Boot réseau** activé pour la NIC Realtek, en **Legacy/CSM** (PXE
      `undionly.kpxe`). L'UEFI est supporté mais non utilisé.
- [ ] **Ordre de boot** : Network en premier, USB ensuite, pas de disque.
- [ ] **Secure Boot désactivé** si passage en UEFI/iPXE EFI.
- [ ] **Above 4G Decoding** activé pour une carte FPGA à BAR > 4 Go ;
      désactiver en cas d'instabilité.
- [ ] **Primary Display / Init Display First
… [3029 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && cat docs/journal-pcie-x1.md; echo \"=== fin multicartes ===\"; sed -n '100,140p' docs/multicartes.md", "description": "Lit journal-pcie-x1 et fin multicartes"}`

  ```
# Journal — chantier PCIe x1

> Journal versionné des sessions de développement du bitstream x1.
> Plan : [`projet-pcie-x1.md`](projet-pcie-x1.md) · Projet :
> [`../pcie_x1/`](../pcie_x1/README.md).

## Modèle de session

Copier ce bloc pour chaque session :

```text
## AAAA-MM-JJ — titre

- Carte : n° série / emplacement
- Hôte : Hauru | rig GW-B856D
- Slot : PEG0 | PCH x1 n°
- Design : commit / version Quartus
- Objectif :
- Commandes :
- Résultat :
- `lspci` / `LnkSta` / BAR :
- Mesures (W, °C, débit) :
- Échecs / retour arrière :
- Prochaine étape :
```

## 2026-12-01 — cadrage du chantier

- Aucune compilation ni programmation effectuée.
- Création du plan [`projet-pcie-x1.md`](projet-pcie-x1.md) et du squelette
  [`../pcie_x1/`](../pcie_x1/README.md).
- Constat matériel : 4 Storey Peak dans les 4 derniers slots PCH x1 du rig →
  pas de démarrage. Les cartes sont des endpoints x8 ; le rig a 3 slots CPU
  PEG + 5 slots PCH x1.
- Décision : commencer par un bitstream **x1 SRAM** (volatile), testé sur Hauru
  puis sur un slot PCH x1 du rig, avant toute écriture de la flash d'usine.
- Prérequis : licence Quartus valide jusqu'au 2026-12-24, sauvegarde SFL/EEPROM
  de la flash de co
… [943 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && sed -n '40,70p' docs/projet-pcie-x1.md; sed -n '160,180p' docs/projet-pcie-x1.md", "description": "Lit sections programmation projet x1"}`

  ```
| JTAG | FT232H embarqué (USB-B), OpenOCD validé (`0x029070dd`) |
| Flash config | Micron 25Q256A, 256 Mbit |
| Rig | 3 slots CPU PEG + 5 slots PCH x1 ; PCH B85 Gen2 |
| Hot-plug | **non** : `HotPlug-`, `PwrCtrl-`, `MRL-`, pas de `pciehp` |
| Alimentation slots PCH | spec x1 = 25 W ; la carte est alimentée par le slot |

Références : [`carte-storey-peak.md`](carte-storey-peak.md),
[`../device/5SGSKF40I3LNAC.md`](../device/5SGSKF40I3LNAC.md),
[`multicartes.md`](multicartes.md), et le BOM de
[ruurdk/storey-peak](https://github.com/ruurdk/storey-peak).

### 3.1 Pourquoi le x1 n'est pas un strap

La largeur PCIe est un paramètre du **Hard IP dans le bitstream**. Le bitstream
d'usine configure 2 HIP x8. Pour faire du x1 il faut :

1. un design Qsys/Quartus avec **un seul HIP en x1** ;
2. la logique d'endpoint (BAR, PIO/DMA) qui va avec ;
3. une compilation et une programmation (SRAM d'abord, flash ensuite).

Le Hard IP Stratix V est paramétrable en x1/x2/x4/x8, mais il faut vérifier que
le wrapper Microsoft et le ref design acceptent la lane 0 seule. C'est le
premier risque du projet.

## 4. Base de départ : le design de référence

Le socle est le design communautaire
[`pp-sp-reference-
… [1087 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/references/storey-peak 2>/dev/null && git remote -v && git branch --show-current", "description": "Vérifie remote du clone storey-peak"}`

  ```
origin	git@github.com:ruurdk/storey-peak.git (fetch)
origin	git@github.com:ruurdk/storey-peak.git (push)
main
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/network.md", "offset": 140}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/boot-flow.md", "offset": 180}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/network.md</path>
<type>file</type>
<content>
140: nœud peut vivre hors ligne. Il sert à `apt`, `pip`, `git` et NTP. Pour le
141: désactiver : `ENABLE_NAT="0"`, puis `sudo make setup`.
142: 
143: ## IPv6
144: 
145: Désactivé sur `enp6s0` (`ENABLE_IPV6_LAB="0"`) pour éviter les route
146: advertisements surprises et simplifier le DHCP. Le LAN de Hauru garde son
147: IPv6 éventuel.
148: 
149: ## MTU
150: 
151: 1500 partout. Pas de jumbo frames : le trafic NFS root et TFTP n'en a pas
152: besoin, et un mauvais réglage casserait le boot.
153: 
154: ## Variante sans NIC dédiée (proxy-DHCP)
155: 
156: Si Hauru ne peut pas consacrer une interface au lab, dnsmasq peut répondre en
157: proxy sur le LAN existant, sans distribuer d'adresses :
158: 
159: ```conf
160: port=0                      # pas de DNS local
161: dhcp-range=192.168.1.0,proxy
162: pxe-service=x86PC,"PXE",undionly.kpxe
163: ```
164: 
165: Limites : la box doit laisser passer le DHCP ; le rig partage le segment
166: maison ; les exports NFS doivent viser `192.168.1.0/24` ; le NAT n'a plus de
167: sens. Cette variante n'est pas générée par ce dépôt — c'est un dé
… [770 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/boot-flow.md</path>
<type>file</type>
<content>
180: | `/var/lib/rig/**` | conservé |
181: | image NFS | inchangée (rebuild explicite) |
182: | bail DHCP | conservé côté dnsmasq (12 h) |
183: 
184: C'est volontaire : le nœud est un **banc jetable**. Pour rendre une modification
185: permanente, il faut la mettre dans `image/overlay/` (ou dans le Dockerfile),
186: rebuilder et republier.
187: 
188: ## Journal du boot
189: 
190: Depuis Hauru :
191: 
192: ```sh
193: make logs                 # journal du boot courant
194: make ssh CMD='journalctl -b -u ssh'
195: ```
196: 
197: En cas d'échec avant SSH, brancher un écran ou un câble série (115200 8N1) :
198: le menu iPXE et l'initramfs s'affichent sur les deux consoles.

(End of file - total 198 lines)
</content>
  ```

### 🤖 Assistant

⏵ Correction du README du rig : lien FPGA local et index BIOS

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/README.md", "old_string": "| **Cartes FPGA** (Stratix V Storey Peak, designs, build, programmation) | [`FPGA-Stratix-V`](https://github.com/stephanedenis/FPGA-Stratix-V) | RTL, Qsys, `build_*.sh`, 2ᵉ HIP, SVF, LED de lien |", "new_ … [267 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/README.md", "old_string": "- [Matériel et BIOS](docs/hardware.md)\n- [Slots PCIe et largeur négociée](docs/pcie-slots.md)", "new_string": "- [Matériel et BIOS](docs/hardware.md)\n- [BIOS du rig — configuration PCIe](docs/bios-rig.m … [110 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/README.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout des renvois « Voir aussi » dans hardware et pcie-slots

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/hardware.md", "new_string": "> Configuration BIOS PCIe : voir [`bios-rig.md`](bios-rig.md).\n\n## Voir aussi\n\n- [`pcie-slots.md`](pcie-slots.md) — placement des cartes et largeur négociée.\n- [`stratix-pcie.md`](stratix-pcie … [441 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/hardware.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/pcie-slots.md", "new_string": "`scripts/slots_pcie.sh` peut aussi être copié sur le rig ou exécuté via\n`ssh lab@gw-b856d.lab.rig 'bash -s' < scripts/slots_pcie.sh`.\n\n## Voir aussi\n\n- [`stratix-pcie.md`](stratix-pcie.md) — … [667 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/pcie-slots.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Dédoublonnage de la procédure safe_idle dans stratix-pcie.md

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/stratix-pcie.md", "new_string": "La compilation, la programmation SRAM/flash (SFL, `.jic`) et le retour usine\nsont décrits, avec les commandes à jour, dans\n[`safe_idle/README.md`](../../FPGA-Stratix-V/safe_idle/README.md) (d … [585 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/stratix-pcie.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/stratix-pcie.md", "new_string": "- [`hardware.md`](hardware.md) — inventaire complet, topologie PCIe.\n- [`pcie-slots.md`](pcie-slots.md) — slots, NIC dans PEG0, largeur négociée.\n- [`runbook.md`](runbook.md) — exploitation d … [1043 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/stratix-pcie.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout de la section Stratix V et des renvois dans fpga-workflow.md

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/fpga-workflow.md", "new_string": "La licence (fichier `.lic`) doit être placée dans l'environnement\n`XILINXD_LICENSE_FILE`, par exemple via `/var/lib/rig/tools/xilinx/license.env`\nsourcé par le wrapper. Ne jamais committer d … [1525 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/fpga-workflow.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/fpga-workflow.md", "new_string": "- Utiliser un bracelet antistatique et un plan de travail relié à la terre.\n- Les risers x1 USB sont fragiles : ne pas les déplacer sous tension.\n\n## Voir aussi\n\n- [`pcie-slots.md`](pcie- … [547 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/fpga-workflow.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Correction du lien fantôme et des renvois BIOS dans bios-rig.md

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios-rig.md", "new_string": "9. Programmer la carte 1 en SRAM (SVF + OpenOCD, cf. [`stratix-pcie.md`](stratix-pcie.md) et [`../FPGA-Stratix-V/docs/toolchain.md`](../FPGA-Stratix-V/docs/toolchain.md) §4) puis `echo 1 > /sys/bus … [250 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios-rig.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios-rig.md", "new_string": "Si le convertisseur est branché sur le **rig**, capturer localement puis `scp` l'image sur hauru.\n\nPour la capture **en série** (navigation clavier, OCR, déduplication par empreinte),\nutiliser l … [255 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios-rig.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios-rig.md", "new_string": "**Méthode.** Capture VGA-USB en **800×600 YUYV** (12 trames de chauffe, mmap correct), puis **median cut 4 couleurs sans dithering** et remappage : le boîtier décale le noir du BIOS vers un **bleu  … [1018 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios-rig.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios/README.md", "new_string": "- Visionneuse/capture web ([`bios-menu-capture`](https://github.com/stephanedenis/bios-menu-capture), repo public) : image live + OCR + archivage.", "old_string": "- Visionneuse/capture web (`bi … [64 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios/README.md", "new_string": "- **Above 4G Decoding** (PCI Subsystem) → *Enabled*.\n- Ne jamais désactiver le PEG (la NIC = seul lien réseau).\n\n## Voir aussi\n\n- [`../bios-rig.md`](../bios-rig.md) — configuration PCIe et  … [464 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/runbook.md", "new_string": "1. couper l'alimentation (prise + PSU) ;\n2. lire [`pcie-slots.md`](pcie-slots.md) : slot, largeur attendue, NIC sur `PEG0` ;\n3. pour une **Storey Peak**, vérifier que la flash porte `safe_idle` av … [880 caractères tronqués]`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/runbook.md": file has not been read — read the file, then retry
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && tail -n 20 docs/runbook.md", "description": "Vérifie fin du runbook"}`

  ```
2. cloner le dépôt et restaurer `secrets/` ;
3. `make image` (ou réutiliser un tar) ;
4. `sudo make setup && sudo make publish` ;
5. rebrancher le câble lab sur la nouvelle NIC.

Le nœud ne stocke rien d'essentiel : il suffit que l'IP du serveur reste
`10.42.0.1` (ou que le menu soit régénéré).

## 12. Urgences

| Symptôme | Première action |
|---|---|
| le rig ne démarre plus | écran/série, vérifier menu iPXE ; `make doctor` |
| SSH refuse la clé | la clé d'hôte a changé : `rm build/known_hosts`, réessayer |
| NFS bloqué | `sudo systemctl restart nfs-server`, `exportfs -ra` |
| disque plein dans l'overlay | `df -h /`, nettoyer `/tmp`, rebooter |
| DNS du lab muet | `sudo systemctl restart dnsmasq`, `dig @10.42.0.1 ...` |
| plus de NAT | `sysctl net.ipv4.ip_forward`, `firewall-cmd --query-masquerade` |

Détail : [`troubleshooting.md`](troubleshooting.md).
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/runbook.md", "offset": 160, "limit": 40}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/runbook.md</path>
<type>file</type>
<content>
160: sudo systemctl restart nfs-server
161: ```
162: 
163: La version précédente de la racine est conservée jusqu'à la publication
164: suivante. Les noyau/initrd ne sont pas rotationnés automatiquement : les
165: sauvegarder avant publication (voir [`image-validation.md`](image-validation.md)).
166: 
167: ## 6. Ajouter un nœud
168: 
169: Voir [`network.md`](network.md#ajouter-un-second-nœud). En résumé : MAC/IP
170: réservées, répertoire d'état propre, entrée d'inventaire. Le même menu et la
171: même image servent tous les nœuds.
172: 
173: ## 7. Ajouter une carte PCIe
174: 
175: 1. couper l'alimentation (prise + PSU) ;
176: 2. installer la carte, vérifier le riser et l'alimentation auxiliaire ;
177: 3. redémarrer, `make ssh CMD='lspci -Dnn'` ;
178: 4. vérifier la largeur négociée : `sudo lspci -vv -s <slot> | grep LnkSta` ;
179: 5. tester la stabilité (`stress-ng`, charge de la carte) avant de l'intégrer.
180: 
181: Pas de passthrough PCIe : le Celeron G1840 n'a pas de VT-d. La carte est
182: utilisée par l'hôte.
183: 
184: ## 8. Sauvegarde
185: 
186: À sauvegarder :
18
… [555 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/runbook.md", "new_string": "1. couper l'alimentation (prise + PSU) ;\n2. lire [`pcie-slots.md`](pcie-slots.md) : slot, largeur attendue, NIC sur `PEG0` ;\n3. pour une **Storey Peak**, vérifier que la flash porte `safe_idle` av … [880 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/runbook.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/troubleshooting.md", "limit": 30, "offset": 150}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/troubleshooting.md</path>
<type>file</type>
<content>
150: - politique `rig-lab-forward` : `firewall-cmd --get-policies` ;
151: - DNS : `dig @10.42.0.1 deb.debian.org` depuis le nœud ;
152: - si `ENABLE_NAT=0`, c'est normal : l'image contient déjà les paquets.
153: 
154: ## FPGA non détecté
155: 
156: ```sh
157: lsusb
158: dmesg | tail -30
159: openFPGALoader --list-cables
160: ls -l /dev/bus/usb/*/*
161: ```
162: 
163: - câble JTAG mal alimenté (VREF) ;
164: - udev : `sudo udevadm control --reload-rules && sudo udevadm trigger` ;
165: - l'utilisateur doit être dans `plugdev`/`dialout` (session SSH : se
166:   reconnecter après modification) ;
167: - certains câbles clone FTDI nécessitent `-c ft2232` explicite.
168: 
169: ## L'heure est fausse
170: 
171: Normal sans RTC fiable et sans NAT. `timedatectl` sur le nœud ; si le NAT est
172: actif, `systemctl status systemd-timesyncd`. Sinon, l'heure n'a pas d'importance
173: pour un build local, mais peut invalider TLS : dans ce cas, synchroniser à la
174: main (`sudo date -s ...`) ou activer le NAT.
175: 
176: ## Le build Docker échoue
177: 
178: - `docker info` : le daem
… [163 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/troubleshooting.md", "new_string": "- certains câbles clone FTDI nécessitent `-c ft2232` explicite.\n\nPour une **Storey Peak** (Stratix V), la chaîne est celle du dépôt\n`FPGA-Stratix-V` (dépôt local) : FT232H embarqué, `jtag … [452 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/troubleshooting.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/boot-flow.md", "limit": 25, "offset": 185}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/boot-flow.md</path>
<type>file</type>
<content>
185: permanente, il faut la mettre dans `image/overlay/` (ou dans le Dockerfile),
186: rebuilder et republier.
187: 
188: ## Journal du boot
189: 
190: Depuis Hauru :
191: 
192: ```sh
193: make logs                 # journal du boot courant
194: make ssh CMD='journalctl -b -u ssh'
195: ```
196: 
197: En cas d'échec avant SSH, brancher un écran ou un câble série (115200 8N1) :
198: le menu iPXE et l'initramfs s'affichent sur les deux consoles.

(End of file - total 198 lines)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/boot-flow.md", "new_string": "En cas d'échec avant SSH, brancher un écran ou un câble série (115200 8N1) :\nle menu iPXE et l'initramfs s'affichent sur les deux consoles.\n\n## Voir aussi\n\n- [`bios-rig.md`](bios-rig.md) — CS … [419 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/boot-flow.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/network.md", "limit": 20, "offset": 168}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/network.md</path>
<type>file</type>
<content>
168: la cible.
169: 
170: ## Ajouter un second nœud
171: 
172: 1. Choisir une IP dans `10.42.0.0/24` (hors pool), par ex. `10.42.0.22`.
173: 2. Ajouter une réservation MAC dans un fichier local de dnsmasq (ou étendre le
174:    template).
175: 3. Créer `/srv/rig/state/<nom>` avec l'uid 1100.
176: 4. Dupliquer l'hôte dans l'inventaire Ansible (`ansible/inventory/hosts.yml.in`).
177: 5. Le même menu iPXE et la même image servent les deux nœuds ; l'état est
178:    séparé par répertoire.
179: 
180: Un vrai multi-nœuds demandera de rendre l'inventaire et les réservations
181: paramétrables par une liste (`NODES`), plutôt qu'un seul `RIG_*`. C'est une
182: évolution naturelle du dépôt, pas encore implémentée.

(End of file - total 182 lines)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/network.md", "new_string": "Un vrai multi-nœuds demandera de rendre l'inventaire et les réservations\nparamétrables par une liste (`NODES`), plutôt qu'un seul `RIG_*`. C'est une\névolution naturelle du dépôt, pas encore implém … [541 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/network.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/adr/0002-dedicated-lab-nic.md", "offset": 48}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/adr/0002-dedicated-lab-nic.md</path>
<type>file</type>
<content>
48: 
49: ## Références
50: 
51: - [`docs/network.md`](../network.md)
52: - `scripts/setup-host.sh`

(End of file - total 52 lines)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/adr/0002-dedicated-lab-nic.md", "new_string": "- [`docs/network.md`](../network.md)\n- [`pcie-slots.md`](../pcie-slots.md) — la NIC est sur `PEG0`/`J6B2`, en x1.\n- [`stratix-pcie.md`](../stratix-pcie.md) — déplacer la NIC pou … [127 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/adr/0002-dedicated-lab-nic.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && git diff --stat && git diff -- README.md | cat", "description": "Vérifie le diff du rig"}`

  ```
README.md                          |  4 +++-
 docs/adr/0002-dedicated-lab-nic.md |  2 ++
 docs/bios-rig.md                   | 13 ++++++++++++-
 docs/bios/README.md                |  9 ++++++++-
 docs/boot-flow.md                  |  7 +++++++
 docs/fpga-workflow.md              | 29 +++++++++++++++++++++++++++++
 docs/hardware.md                   |  7 +++++++
 docs/network.md                    |  6 ++++++
 docs/pcie-slots.md                 |  7 +++++++
 docs/runbook.md                    | 14 ++++++++++----
 docs/stratix-pcie.md               | 19 +++++++++----------
 docs/troubleshooting.md            |  8 ++++++++
 12 files changed, 108 insertions(+), 17 deletions(-)
diff --git a/README.md b/README.md
index 74c4859..4c0d851 100644
--- a/README.md
+++ b/README.md
@@ -177,6 +177,8 @@ uniquement dans ce contexte. Détails et limites :
 
 - [Architecture](docs/architecture.md)
 - [Matériel et BIOS](docs/hardware.md)
+- [BIOS du rig — configuration PCIe](docs/bios-rig.md)
+- [Captures des menus BIOS](docs/bios/README.md)
 - [Slots PCIe et largeur négociée](docs/pcie-slots.md)
 - [Carte Stratix / PEG / Above 4G](docs/stratix-pcie.md)
 - [Inventaire structuré](inventory/gw-b856d.yml)
… [1043 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && git diff -- docs/stratix-pcie.md docs/fpga-workflow.md docs/bios-rig.md | cat", "description": "Relit les diffs principaux du rig"}`

  ```
diff --git a/docs/bios-rig.md b/docs/bios-rig.md
index 8a365da..8009533 100644
--- a/docs/bios-rig.md
+++ b/docs/bios-rig.md
@@ -99,7 +99,7 @@
 **Après.**
 7. `lspci -Dnn | grep -c 00:1c` doit être **> 0** (les root ports apparaissent).
 8. `dmidecode -t slot` : vérifier la cohérence.
-9. Programmer la carte 1 en SRAM (SVF + OpenOCD, cf. `docs/jtag-rig.md`) puis `echo 1 > /sys/bus/pci/rescan` ; `lspci -Dnn | grep -i 1414` doit montrer l'endpoint.
+9. Programmer la carte 1 en SRAM (SVF + OpenOCD, cf. [`stratix-pcie.md`](stratix-pcie.md) et [`../FPGA-Stratix-V/docs/toolchain.md`](../FPGA-Stratix-V/docs/toolchain.md) §4) puis `echo 1 > /sys/bus/pci/rescan` ; `lspci -Dnn | grep -i 1414` doit montrer l'endpoint.
 10. Lire le **LnkSta** : `lspci -vv -s <bus>:00.0 | grep -E "LnkCap|LnkSta"` → largeur **x1** dans un slot x1, **x8** dans le PEG.
 
 **Rollback.** `Restore Defaults` (ou remettre les valeurs notées) ; si le POST bloque après un changement, couper l'alimentation, retirer la carte du slot concerné, redémarrer, puis rétablir.
@@ -147,6 +147,10 @@ Le BIOS n'est visible qu'au POST/à l'écran de setup. Avec un convertisseur **V
 
 Si le convertisseur est branché sur le **rig**, captu
… [6046 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du README FPGA : programmation ici, slots côté rig

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/README.md", "new_string": "Les procédures de **programmation** (SVF, OpenOCD, hack 2ᵉ HIP) sont décrites **ici**\n([`safe_idle/README.md`](safe_idle/README.md), [`docs/toolchain.md`](docs/toolchain.md) §4) ;\nce dépôt porte les de … [370 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/README.md", "new_string": "- **Banc matériel, réseau, BIOS, JTAG** : [`equipment-rig`](https://github.com/stephanedenis/equipment-rig) —\n  le rig GW-B856D, les slots PCIe, le BIOS, les captures.\n- **Registre des cartes** : [`doc … [1010 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/README.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Complétion de toolchain.md : options SVF, ftdi_location, hack 2ᵉ HIP

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/toolchain.md", "new_string": "- **Programmation sans driver Quartus** : générer un SVF\n  (`quartus_cpf -c design.sof design.svf`) puis `bash tools/jtag_program_svf.sh design.svf`.\n  Options utiles pour OpenOCD : `quartus_cp … [864 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/toolchain.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/toolchain.md", "new_string": "- ⚠️ **Sauvegarder la flash de configuration d'usine** avant toute programmation *de la\n  flash* (nécessite un design SFL ou un programmateur EEPROM externe, cf. `docs/journal-bringup.md`).\n\n# … [1260 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/toolchain.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/toolchain.md", "new_string": "> ⚠️ `QuestaSetup-21.1.1.850-linux.run` **n'est pas installé** — la simulation utilise\n> Questa FSE 2025.3 fourni avec l'installation Pro 26.1 (`~/altera_pro/26.1/questa_fse`).\n> Seule la famil … [874 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/toolchain.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-auto.md", "offset": 42}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-auto.md</path>
<type>file</type>
<content>
42: 4. **x8x8** : seulement si `lspci -t` montre 2 bus distincts après bifurcation.
43: 
44: ## 4. Fichiers et conventions
45: 
46: - **Réutilisable FPGA** : ce document, `pcie_x1/` (le repli forcé), `tools/build_x8.sh`
47:   (Qsys + compile + SVF), `tools/jtag_*.sh`.
48: - **Réutilisable rig** : `equipment-rig/scripts/slots_pcie.sh` (l'inventaire DMI/LnkCap/
49:   LnkSta) et `equipment-rig/docs/pcie-slots.md`.
50: - **Scratch** : `work/` (logs, bitstreams intermédiaires), non versionné.

(End of file - total 50 lines)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-auto.md", "new_string": "- **Réutilisable rig** : [`scripts/slots_pcie.sh`](https://github.com/stephanedenis/equipment-rig/blob/main/scripts/slots_pcie.sh)\n  (l'inventaire DMI/LnkCap/LnkSta) et [`docs/pcie-slots. … [871 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-auto.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/leds-lien.md", "offset": 40}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/leds-lien.md</path>
<type>file</type>
<content>
40:   expose déjà l'état au logiciel.
41: 
42: ## La suite
43: 
44: 1. Exposer `ltssmstate`/`link_width`/`dl_up` du `pcie1` au top (le Qsys).
45: 2. Instancier `link_led` et retirer les `assign` LEDS du design de référence.
46: 3. Le **1-HIP** d'abord (le `pcie2` désactivé) ; le **2-HIP** (x8x8) ensuite.
47: 4. Le test : J6B2 → 8 LEDs ; slot x1 → 1 LED ; riser sans voie → clignotement.

(End of file - total 47 lines)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/leds-lien.md", "new_string": "4. Le test : J6B2 → 8 LEDs ; slot x1 → 1 LED ; riser sans voie → clignotement.\n\n## Voir aussi\n\n- [`projet-pcie-auto.md`](projet-pcie-auto.md) — négociation de largeur et repli inerte.\n- [`eq … [318 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/leds-lien.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/inventaire-cartes.md", "offset": 43}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/inventaire-cartes.md</path>
<type>file</type>
<content>
43: 
44: ## Vérifier une carte sur le banc
45: 
46: ```bash
47: bash tools/jtag_read_id.sh      # IDCODE + USERCODE, en 2 s
48: bash tools/jtag_scan.sh         # présence de la chaîne JTAG
49: ```
50: 
51: Pour identifier *quel bitstream* tourne, le USERCODE serait l'outil idéal — il
52: suffirait de le graver différemment par carte. En attendant, c'est la flash de
53: configuration qui porte l'identité : `backups/*.jic` + étiquette.

(End of file - total 53 lines)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/inventaire-cartes.md", "new_string": "Pour identifier *quel bitstream* tourne, le USERCODE serait l'outil idéal — il\nsuffirait de le graver différemment par carte. En attendant, c'est la flash de\nconfiguration qui porte l'i … [782 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/inventaire-cartes.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/carte-storey-peak.md", "offset": 144}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/carte-storey-peak.md</path>
<type>file</type>
<content>
144: Diagnostic : `tools/host_check.sh` + surveillance `journalctl -k -f` pendant un
145: débranchement/rebranchement. Essayer un **autre câble** et un **port USB 2.0 arrière**.
146: 
147: ## 8. Ressources communautaires
148: 
149: | Ressource | Contenu |
150: |-----------|---------|
151: | [pp-sp-reference-design](https://github.com/j-marjanovic/pp-sp-reference-design) | Design de référence complet : pins, DDR3 UniPHY, 2 PCIe HIP, I2C, Nios II, SignalTap |
152: | [pp-sp-linux-driver](https://github.com/j-marjanovic/pp-sp-linux-driver) | Driver Linux (char device, mmap BAR, ioctl DMA, IRQ) + TUI |
153: | [chisel-stuff / pcie-endpoint](https://github.com/j-marjanovic/chisel-stuff/tree/master/example-14-pcie-endpoint) | Endpoint PCIe + DMA écrit en Chisel (6,5 Go/s par x8) |
154: | [storey-peak](https://github.com/ruurdk/storey-peak) | Ressources et bring-up (Windows), pinouts |
155: | [devops.lol/azure-fpga](https://www.devops.lol/azure-fpga/) | Bring-up Quartus, JTAG FT232H, Nios, LiteX |
156: | [série de blogs part 1→8](https://j-marjanovic.io/stratix-v-acceler
… [126 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/carte-storey-peak.md", "new_string": "| [série de blogs part 1→8](https://j-marjanovic.io/stratix-v-accelerator-card-from-ebay-part-8.html) | Rétro-ingénierie complète : flash, DDR3, PCIe |\n\n## Voir aussi\n\n- [`../safe_idl … [735 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/carte-storey-peak.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/multicartes.md", "offset": 100}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/multicartes.md</path>
<type>file</type>
<content>
100: 4. Épingler la mémoire/threads sur le **node 1** et refaire la mesure.
101: 5. Brancher un **DAC QSFP+ entre les deux cartes** et valider un lien (test de lien
102:    transceiver, puis compteur incrémental de bout en bout).
103: 
104: ## 6. Mise à l'échelle externe
105: 
106: - Une carte dans une **autre machine** = un nœud de plus dans l'anneau (QSFP+).
107: - Prévoir un **protocole de trame** minimal : en-tête (nœud source, destination, type),
108:   CRC, crédits par lien, et un mécanisme de *store-and-forward* vs *cut-through*.
109: - Le ring impose un **ID de nœud** par carte (strapping en flash ou registre écrit par le
110:   driver).
111: - Dimensionnement indicatif du ring à 4 nœuds : 4,8 Go/s utiles par lien ; le trafic
112:   d'activations typique (quelques centaines de Ko par itération) reste très en dessous du
113:   débit — **le ring n'est quasi jamais le goulot**, c'est la DDR3 (9,7 Go/s) qui l'est.

(End of file - total 113 lines)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/multicartes.md", "new_string": "- Dimensionnement indicatif du ring à 4 nœuds : 4,8 Go/s utiles par lien ; le trafic\n  d'activations typique (quelques centaines de Ko par itération) reste très en dessous du\n  débit — **le r … [845 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/multicartes.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-x1.md", "offset": 369}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-x1.md</path>
<type>file</type>
<content>
369: Le journal est la preuve du bring-up ; il doit être versionné.
370: 
371: ## 12. Références
372: 
373: - [`carte-storey-peak.md`](carte-storey-peak.md) — matériel, PCIe, JTAG, bifurcation.
374: - [`../device/5SGSKF40I3LNAC.md`](../device/5SGSKF40I3LNAC.md) — device et bringup.
375: - [`multicartes.md`](multicartes.md) — slots, PLX, bande passante.
376: - [`toolchain.md`](toolchain.md) — Quartus, licence, JTAG.
377: - [`journal-bringup.md`](journal-bringup.md) — constats du 2026-09-25.
378: - [pp-sp-reference-design](https://github.com/j-marjanovic/pp-sp-reference-design) — Qsys et contraintes.
379: - [ruurdk/storey-peak](https://github.com/ruurdk/storey-peak) — BOM, ressources, bifurcation.
380: - [`../../equipment-rig/docs/stratix-pcie.md`](../../equipment-rig/docs/stratix-pcie.md) — BIOS et test sur le rig.

(End of file - total 380 lines)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-x1.md", "new_string": "`quartus_cpf -c design.sof design.svf` puis\n`tools/jtag_program_svf.sh design.svf` écrivent dans la **SRAM de\nconfiguration**, volatile. Le bitstream d'usine reste dans la flash.\nOptions  … [317 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-x1.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-x1.md", "new_string": "- [`../../equipment-rig/docs/stratix-pcie.md`](../../equipment-rig/docs/stratix-pcie.md) — BIOS et test sur le rig.\n- [`equipment-rig/docs/pcie-slots.md`](https://github.com/stephanedenis/e … [352 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-x1.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-x1.md", "new_string": "- [`equipment-rig/docs/stratix-pcie.md`](https://github.com/stephanedenis/equipment-rig/blob/main/docs/stratix-pcie.md) — BIOS et test sur le rig.", "old_string": "- [`../../equipment-rig/do … [91 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-x1.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && grep -n \"equipment-rig\" docs/journal-bringup.md", "description": "Repère les liens rig dans le journal"}`

  ```
213:empêchent le démarrage (cf. `../../equipment-rig/docs/stratix-pcie.md`). Une carte
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/journal-bringup.md", "limit": 8, "offset": 210}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/journal-bringup.md</path>
<type>file</type>
<content>
210: ## 8. 2026-12-01 — bitstream inerte `safe_idle` : la carte ne bloque plus le POST
211: 
212: **Contexte.** Les 4 Storey Peak installées dans les 4 slots PCH x1 du rig GW-B856D
213: empêchent le démarrage (cf. `../../equipment-rig/docs/stratix-pcie.md`). Une carte
214: d'usine se configure en **endpoint PCIe x8** (BAR0 256 Mo) : ce n'est pas ce qu'un
215: slot x1 attend, et le BIOS B85 n'a pas de repli. Objectif : une image qui ne présente
216: **rien** au bus, persistante d'un démarrage à l'autre.
217: 

(Showing lines 210-217 of 339. Use offset=218 to continue.)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/journal-bringup.md", "new_string": "empêchent le démarrage (cf. [`equipment-rig/docs/stratix-pcie.md`](https://github.com/stephanedenis/equipment-rig/blob/main/docs/stratix-pcie.md)). Une carte", "old_string": "empêchent le d … [70 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/journal-bringup.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/pcie_x1/README.md", "offset": 92}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/pcie_x1/README.md</path>
<type>file</type>
<content>
92: 25 W. Pour 4 cartes, vérifier le 12 V/Molex des slots et la puissance de la
93: PSU avant de conclure.
94: 
95: ## Références
96: 
97: - [`../docs/projet-pcie-x1.md`](../docs/projet-pcie-x1.md) — plan complet, phases,
98:   risques, critères d'acceptation.
99: - [`../docs/carte-storey-peak.md`](../docs/carte-storey-peak.md) — matériel.
100: - [`../docs/toolchain.md`](../docs/toolchain.md) — Quartus/JTAG/licence.
101: - [`../docs/journal-bringup.md`](../docs/journal-bringup.md) — constats.

(End of file - total 101 lines)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/pcie_x1/README.md", "new_string": "- [`../docs/toolchain.md`](../docs/toolchain.md) — Quartus/JTAG/licence.\n- [`../docs/journal-bringup.md`](../docs/journal-bringup.md) — constats.\n- [`equipment-rig/docs/pcie-slots.md`](https:// … [660 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/pcie_x1/README.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/safe_idle/README.md", "limit": 30, "offset": 150}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/safe_idle/README.md</path>
<type>file</type>
<content>
150: ## Préparer plusieurs cartes
151: 
152: Procédure validée sur **4 cartes** le 2026-12-01 (les quatre flashes sont
153: écrites et vérifiées par CRC). Carte sur le banc (riser + USB), puis dans
154: l'ordre :
155: 
156: | Étape | Commande | Durée |
157: |---|---|---|
158: | 0. *flash loader* | `-o "p;$SFL"` | ~4 min |
159: | 1. sauvegarde d'usine | `-o "e;backups/storey-peak-factory-<carte>.jic;EPCQ256"` | ~17 min |
160: | 2. écriture `safe_idle` | `-o "pv;safe_idle.jic"` | ~24 min |
161: | 3. vérification | **coupure d'alimentation** → LED7 fixe + LED0 clignote | — |
162: 
163: Les étapes 0 à 2 s'enchaînent sans recharger le SFL (il reste en SRAM tant que
164: le FPGA n'est pas reconfiguré). Ne jamais lancer deux `quartus_pgm` en
165: parallèle : le script pose un verrou `flock`, mais un `openocd` manuel peut
166: aussi entrer en conflit.
167: 
168: Sur les quatre cartes du 2026-12-01, **trois avaient la même image d'usine**
169: (sha256 `d309759d…`) et **la quatrième une révision différente**
170: (`327f099e…`, même structure de flash mais bitstream différent). 
… [508 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/safe_idle/README.md", "new_string": "Les étapes 0 à 2 s'enchaînent sans recharger le SFL (il reste en SRAM tant que\nle FPGA n'est pas reconfiguré). Ne jamais lancer deux `quartus_pgm` en\nparallèle : le script pose un verrou `flo … [573 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/safe_idle/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/safe_idle/README.md", "new_string": "- [`../docs/carte-storey-peak.md`](../docs/carte-storey-peak.md) — matériel, JTAG, flash.\n- [`../docs/toolchain.md`](../docs/toolchain.md) §4 — chaîne JTAG Quartus.\n- [`../docs/projet-pcie-x1 … [755 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/safe_idle/README.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification des liens relatifs après modifications

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && python3 /tmp/check_links.py equipment-rig FPGA-Stratix-V", "description": "Contrôle des liens Markdown après édition"}`

  ```
### equipment-rig
docs/hardware.md:598: ../FPGA-Stratix-V/docs/inventaire-cartes.md
docs/pcie-slots.md:70: ../FPGA-Stratix-V/docs/projet-pcie-auto.md
docs/pcie-slots.md:71: ../FPGA-Stratix-V/docs/inventaire-cartes.md
docs/pcie-slots.md:72: ../FPGA-Stratix-V/safe_idle/README.md
docs/stratix-pcie.md:334: ../FPGA-Stratix-V/README.md
docs/stratix-pcie.md:335: ../FPGA-Stratix-V/docs/toolchain.md
docs/stratix-pcie.md:336: ../FPGA-Stratix-V/docs/inventaire-cartes.md
docs/fpga-workflow.md:143: ../FPGA-Stratix-V/docs/toolchain.md
docs/fpga-workflow.md:145: ../FPGA-Stratix-V/tools/build_x8.sh
docs/fpga-workflow.md:147: ../FPGA-Stratix-V/tools/jtag_program_svf.sh
docs/fpga-workflow.md:148: ../FPGA-Stratix-V/tools/quartus_pgm_otma.sh
docs/fpga-workflow.md:150: ../FPGA-Stratix-V/safe_idle/README.md
docs/fpga-workflow.md:156: ../FPGA-Stratix-V/docs/inventaire-cartes.md
docs/fpga-workflow.md:218: ../FPGA-Stratix-V/docs/inventaire-cartes.md
docs/bios-rig.md:102: ../FPGA-Stratix-V/docs/toolchain.md
docs/bios-rig.md:173: ../FPGA-Stratix-V/docs/inventaire-cartes.md
docs/runbook.md:179: ../FPGA-Stratix-V/safe_idle/README.md
docs/runbook.md:184: ../FPGA-Stratix-V/docs/inventaire-cartes.md
docs/troubles
… [137 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && git status --short; echo \"=== FPGA ===\"; cd ../FPGA-Stratix-V && git status --short", "description": "Liste les fichiers modifiés"}`

  ```
M README.md
 M docs/adr/0002-dedicated-lab-nic.md
 M docs/bios-rig.md
 M docs/bios/README.md
 M docs/boot-flow.md
 M docs/fpga-workflow.md
 M docs/hardware.md
 M docs/network.md
 M docs/pcie-slots.md
 M docs/runbook.md
 M docs/stratix-pcie.md
 M docs/troubleshooting.md
=== FPGA ===
 M README.md
 M docs/carte-storey-peak.md
 M docs/inventaire-cartes.md
 M docs/journal-bringup.md
 M docs/leds-lien.md
 M docs/multicartes.md
 M docs/projet-pcie-auto.md
 M docs/projet-pcie-x1.md
 M docs/toolchain.md
 M pcie_x1/README.md
 M safe_idle/README.md
  ```

### 🤖 Assistant

⏵ Correction des chemins relatifs vers le dépôt FPGA (un niveau manquait)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && grep -rn \"\\.\\./FPGA-Stratix-V\" docs | sed 's/:.*//' | sort | uniq -c; echo \"=== backticks ===\"; grep -rn '`\\.\\./FPGA-Stratix-V`' docs", "description": "Compte les chemins à corriger"}`

  ```
1 docs/bios/README.md
      2 docs/bios-rig.md
      8 docs/fpga-workflow.md
      1 docs/hardware.md
      3 docs/pcie-slots.md
      2 docs/runbook.md
      6 docs/stratix-pcie.md
      1 docs/troubleshooting.md
=== backticks ===
docs/fpga-workflow.md:140:(dépôt local `../FPGA-Stratix-V`, pas de remote public). Il porte les designs,
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && grep -n \"FPGA-Stratix-V\" docs/stratix-pcie.md docs/fpga-workflow.md docs/bios-rig.md docs/runbook.md docs/hardware.md docs/pcie-slots.md docs/troubleshooting.md", "description": "Affiche les lignes concernées"}`

  ```
docs/stratix-pcie.md:8:> Références locales : `~/GitHub/FPGA-Stratix-V/docs/carte-storey-peak.md`
docs/stratix-pcie.md:31:[`safe_idle`](../../FPGA-Stratix-V/safe_idle/README.md) supprime tout le PCIe :
docs/stratix-pcie.md:40:[`safe_idle/README.md`](../../FPGA-Stratix-V/safe_idle/README.md) (dépôt local
docs/stratix-pcie.md:41:`FPGA-Stratix-V`) : cette procédure appartient au dépôt FPGA, elle n'est pas
docs/stratix-pcie.md:47:(procédure et image publique dans `FPGA-Stratix-V/safe_idle/README.md`).
docs/stratix-pcie.md:327:`../../FPGA-Stratix-V/docs/projet-pcie-x1.md` (projet `pcie_x1/`).
docs/stratix-pcie.md:334:- [`../FPGA-Stratix-V/README.md`](../FPGA-Stratix-V/README.md) — designs, builds et programmation (SVF, OpenOCD, 2ᵉ HIP) ; dépôt local, pas de remote public.
docs/stratix-pcie.md:335:- [`../FPGA-Stratix-V/docs/toolchain.md`](../FPGA-Stratix-V/docs/toolchain.md) — Quartus 21.1, licence, chaîne JTAG FT232H.
docs/stratix-pcie.md:336:- [`../FPGA-Stratix-V/docs/inventaire-cartes.md`](../FPGA-Stratix-V/docs/inventaire-cartes.md) — registre des quatre cartes.
docs/fpga-workflow.md:139:Microsoft **Storey Peak** (Stratix V GS) a son propre dépôt : `FPGA-Stratix-V`
docs/fpga-workflow
… [2460 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/stratix-pcie.md", "old_string": "](../FPGA-Stratix-V/", "new_string": "](../../FPGA-Stratix-V/", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/stratix-pcie.md has been updated. All occurrences were successfully replaced.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/fpga-workflow.md", "old_string": "](../FPGA-Stratix-V/", "new_string": "](../../FPGA-Stratix-V/", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/fpga-workflow.md has been updated. All occurrences were successfully replaced.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios-rig.md", "old_string": "](../FPGA-Stratix-V/", "new_string": "](../../FPGA-Stratix-V/", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios-rig.md has been updated. All occurrences were successfully replaced.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/runbook.md", "old_string": "](../FPGA-Stratix-V/", "new_string": "](../../FPGA-Stratix-V/", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/runbook.md has been updated. All occurrences were successfully replaced.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/hardware.md", "old_string": "](../FPGA-Stratix-V/", "new_string": "](../../FPGA-Stratix-V/", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/hardware.md has been updated. All occurrences were successfully replaced.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/pcie-slots.md", "old_string": "](../FPGA-Stratix-V/", "new_string": "](../../FPGA-Stratix-V/", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/pcie-slots.md has been updated. All occurrences were successfully replaced.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/troubleshooting.md", "old_string": "](../FPGA-Stratix-V/", "new_string": "](../../FPGA-Stratix-V/", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/troubleshooting.md has been updated. All occurrences were successfully replaced.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/fpga-workflow.md", "new_string": "(dépôt local `../../FPGA-Stratix-V`, pas de remote public). Il porte les designs,", "old_string": "(dépôt local `../FPGA-Stratix-V`, pas de remote public). Il porte les designs,"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/fpga-workflow.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && python3 /tmp/check_links.py equipment-rig FPGA-Stratix-V 2>&1 | head -30", "description": "Recontrôle des liens cassés"}`

  ```
### equipment-rig
### FPGA-Stratix-V
references/storey-peak/README.md:10: eBay-storey-peak.png?raw=true
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && echo \"=== URLs FPGA-Stratix-V (ne doit plus y en avoir) ===\"; grep -rn \"github.com/stephanedenis/FPGA-Stratix-V\" equipment-rig FPGA-Stratix-V --include=*.md || echo \"aucune\"; echo; echo \"=== URLs equipment-rig ===\"; grep -rhn \"https … [243 caractères tronqués]`

  ```
=== URLs FPGA-Stratix-V (ne doit plus y en avoir) ===
aucune

=== URLs equipment-rig ===
https://github.com/stephanedenis/equipment-rig
https://github.com/stephanedenis/equipment-rig/blob/main/docs/bios-rig.md
https://github.com/stephanedenis/equipment-rig/blob/main/docs/pcie-slots.md
https://github.com/stephanedenis/equipment-rig/blob/main/docs/stratix-pcie.md
https://github.com/stephanedenis/equipment-rig/blob/main/scripts/slots_pcie.sh
https://github.com/stephanedenis/equipment-rig/tree/main/docs
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && grep -rn \"\\.\\./\\.\\./equipment-rig\\|equipment-rig/\" --include=*.md . | grep -v \"github.com\" | grep -v \"\\.git/\"", "description": "Cherche les chemins locaux restants vers le rig"}`

  ```
(no output)
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && git diff -- README.md docs/toolchain.md docs/projet-pcie-auto.md | cat", "description": "Relit les diffs FPGA principaux"}`

  ```
diff --git a/README.md b/README.md
index 82f282d..72377d3 100644
--- a/README.md
+++ b/README.md
@@ -202,9 +202,16 @@ quartus_sh --flow compile nipada_k1
 ## Voir aussi
 
 - **Banc matériel, réseau, BIOS, JTAG** : [`equipment-rig`](https://github.com/stephanedenis/equipment-rig) —
-  le rig GW-B856D, les slots PCIe, le BIOS, la programmation JTAG (SVF/OpenOCD), les captures.
+  le rig GW-B856D, les slots PCIe, le BIOS, les captures.
+- **Registre des cartes** : [`docs/inventaire-cartes.md`](docs/inventaire-cartes.md) — étiquettes,
+  sauvegardes d'usine, emplacement (dont le slot dans le rig).
+- **Hack 2ᵉ HIP** : `preload_me.so` — source et mode d'emploi dans
+  [`references/storey-peak/sv_second_pcie_hip/`](https://github.com/ruurdk/storey-peak/tree/main/sv_second_pcie_hip)
+  (récupéré par `tools/fetch_reference_design.sh`, non versionné ici).
 - **Modèle Drave** : [`Qtrinet`](https://github.com/stephanedenis/drave).
 - **Capture de menus BIOS** (outil générique) : [`bios-menu-capture`](https://github.com/stephanedenis/bios-menu-capture).
 
-Les procédures de **programmation** (SVF, OpenOCD, 2ᵉ HIP) et l'**inventaire des slots** sont
-décrites dans `equipment-rig/docs/` ; ce dép
… [5030 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/toolchain.md", "new_string": "La carte a **2 Hard IP Gen3 x8**, mais Quartus 21.1 n'en expose qu'un pour\n`5SGSMD5K1F40C1` : le second est désactivé par la base device, et le bitstream\nd'usine n'en présente qu'un. Le hack co … [494 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/toolchain.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && git diff -- safe_idle/README.md docs/inventaire-cartes.md docs/leds-lien.md docs/multicartes.md docs/carte-storey-peak.md pcie_x1/README.md docs/journal-bringup.md | cat", "description": "Relit les autres diffs FPGA"}`

  ```
diff --git a/docs/carte-storey-peak.md b/docs/carte-storey-peak.md
index 4f93c01..74c309e 100644
--- a/docs/carte-storey-peak.md
+++ b/docs/carte-storey-peak.md
@@ -154,3 +154,11 @@ débranchement/rebranchement. Essayer un **autre câble** et un **port USB 2.0 a
 | [storey-peak](https://github.com/ruurdk/storey-peak) | Ressources et bring-up (Windows), pinouts |
 | [devops.lol/azure-fpga](https://www.devops.lol/azure-fpga/) | Bring-up Quartus, JTAG FT232H, Nios, LiteX |
 | [série de blogs part 1→8](https://j-marjanovic.io/stratix-v-accelerator-card-from-ebay-part-8.html) | Rétro-ingénierie complète : flash, DDR3, PCIe |
+
+## Voir aussi
+
+- [`../safe_idle/README.md`](../safe_idle/README.md) — bitstream inerte et programmation flash.
+- [`inventaire-cartes.md`](inventaire-cartes.md) — registre des quatre cartes.
+- [`equipment-rig/docs/pcie-slots.md`](https://github.com/stephanedenis/equipment-rig/blob/main/docs/pcie-slots.md) — slots du rig, NIC sur `PEG0`.
+- [`equipment-rig/docs/stratix-pcie.md`](https://github.com/stephanedenis/equipment-rig/blob/main/docs/stratix-pcie.md) — réglages BIOS et diagnostic.
+- [`bios-menu-capture`](https://github.com/stephanedenis/bios-menu-capture) 
… [6013 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && git diff -- docs/bios/README.md docs/hardware.md docs/pcie-slots.md docs/runbook.md docs/troubleshooting.md docs/network.md docs/boot-flow.md docs/adr/0002-dedicated-lab-nic.md | cat", "description": "Relit les diffs secondaire … [10 caractères tronqués]`

  ```
diff --git a/docs/adr/0002-dedicated-lab-nic.md b/docs/adr/0002-dedicated-lab-nic.md
index 58cef95..4671055 100644
--- a/docs/adr/0002-dedicated-lab-nic.md
+++ b/docs/adr/0002-dedicated-lab-nic.md
@@ -49,4 +49,6 @@ le nœud vivent uniquement sur ce segment. Le NAT vers la box est optionnel
 ## Références
 
 - [`docs/network.md`](../network.md)
+- [`pcie-slots.md`](../pcie-slots.md) — la NIC est sur `PEG0`/`J6B2`, en x1.
+- [`stratix-pcie.md`](../stratix-pcie.md) — déplacer la NIC pour libérer `PEG0`.
 - `scripts/setup-host.sh`
diff --git a/docs/bios/README.md b/docs/bios/README.md
index 6a87805..d10144c 100644
--- a/docs/bios/README.md
+++ b/docs/bios/README.md
@@ -6,7 +6,7 @@ archivés par empreinte perceptuelle : `captures/<sha256>.png` (palette VGA 16),
 
 ## Méthode
 
-- Visionneuse/capture web (`bios-menu-capture`, repo public) : image live + OCR + archivage.
+- Visionneuse/capture web ([`bios-menu-capture`](https://github.com/stephanedenis/bios-menu-capture), repo public) : image live + OCR + archivage.
 - Palette VGA/EGA 16 couleurs (couleurs d'origine du BIOS) ; `--mono` pour noir sur gris.
 - Navigation libre au clavier ; chaque écran stable et nouveau est capturé une seule 
… [6014 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Alignement des libellés de liens sur les chemins corrigés

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/hardware.md", "new_string": "[`../../FPGA-Stratix-V/", "old_string": "[`../FPGA-Stratix-V/", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/hardware.md has been updated. All occurrences were successfully replaced.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/pcie-slots.md", "new_string": "[`../../FPGA-Stratix-V/", "old_string": "[`../FPGA-Stratix-V/", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/pcie-slots.md has been updated. All occurrences were successfully replaced.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/stratix-pcie.md", "new_string": "[`../../FPGA-Stratix-V/", "old_string": "[`../FPGA-Stratix-V/", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/stratix-pcie.md has been updated. All occurrences were successfully replaced.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/fpga-workflow.md", "new_string": "[`../../FPGA-Stratix-V/", "old_string": "[`../FPGA-Stratix-V/", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/fpga-workflow.md has been updated. All occurrences were successfully replaced.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios-rig.md", "new_string": "[`../../FPGA-Stratix-V/", "old_string": "[`../FPGA-Stratix-V/", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios-rig.md has been updated. All occurrences were successfully replaced.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/runbook.md", "new_string": "[`../../FPGA-Stratix-V/", "old_string": "[`../FPGA-Stratix-V/", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/runbook.md has been updated. All occurrences were successfully replaced.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/troubleshooting.md", "new_string": "[`../../FPGA-Stratix-V/", "old_string": "[`../FPGA-Stratix-V/", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/troubleshooting.md has been updated. All occurrences were successfully replaced.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && python3 /tmp/check_links.py equipment-rig FPGA-Stratix-V; echo \"=== libellés FPGA ===\"; grep -rn \"\\[.*FPGA-Stratix-V\" equipment-rig/docs --include=*.md | head -20", "description": "Recontrôle liens et libellés"}`

  ```
### equipment-rig
### FPGA-Stratix-V
references/storey-peak/README.md:10: eBay-storey-peak.png?raw=true
=== libellés FPGA ===
equipment-rig/docs/bios/README.md:199:- [`../../../FPGA-Stratix-V/docs/inventaire-cartes.md`](../../../FPGA-Stratix-V/docs/inventaire-cartes.md) — registre des cartes.
equipment-rig/docs/hardware.md:598:- [`../../FPGA-Stratix-V/docs/inventaire-cartes.md`](../../FPGA-Stratix-V/docs/inventaire-cartes.md) — registre des cartes Storey Peak (étiquettes, sauvegardes, emplacement) ; dépôt local.
equipment-rig/docs/pcie-slots.md:70:- [`../../FPGA-Stratix-V/docs/projet-pcie-auto.md`](../../FPGA-Stratix-V/docs/projet-pcie-auto.md) — négociation de largeur par le LTSSM, x8x8, repli inerte (dépôt local).
equipment-rig/docs/pcie-slots.md:71:- [`../../FPGA-Stratix-V/docs/inventaire-cartes.md`](../../FPGA-Stratix-V/docs/inventaire-cartes.md) — quelle carte (SP-1…SP-4) est dans quel slot.
equipment-rig/docs/pcie-slots.md:72:- [`../../FPGA-Stratix-V/safe_idle/README.md`](../../FPGA-Stratix-V/safe_idle/README.md) — bitstream inerte à programmer avant d'insérer une carte.
equipment-rig/docs/stratix-pcie.md:31:[`safe_idle`](../../FPGA-Stratix-V/safe_idle/README.md) supprime tou
… [2188 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && git diff --check && echo \"rig: diff check OK\"; cd ../FPGA-Stratix-V && git diff --check && echo \"fpga: diff check OK\"", "description": "Vérifie les erreurs de whitespace"}`

  ```
rig: diff check OK
fpga: diff check OK
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && grep -rn \"^## Voir aussi\" equipment-rig FPGA-Stratix-V --include=*.md | sort", "description": "Liste les sections Voir aussi"}`

  ```
equipment-rig/docs/bios/README.md:195:## Voir aussi
equipment-rig/docs/bios-rig.md:169:## Voir aussi
equipment-rig/docs/boot-flow.md:200:## Voir aussi
equipment-rig/docs/fpga-workflow.md:214:## Voir aussi
equipment-rig/docs/hardware.md:594:## Voir aussi
equipment-rig/docs/network.md:184:## Voir aussi
equipment-rig/docs/pcie-slots.md:67:## Voir aussi
FPGA-Stratix-V/docs/carte-storey-peak.md:158:## Voir aussi
FPGA-Stratix-V/docs/inventaire-cartes.md:55:## Voir aussi
FPGA-Stratix-V/docs/leds-lien.md:49:## Voir aussi
FPGA-Stratix-V/docs/multicartes.md:115:## Voir aussi
FPGA-Stratix-V/docs/projet-pcie-auto.md:52:## Voir aussi
FPGA-Stratix-V/docs/toolchain.md:333:## Voir aussi
FPGA-Stratix-V/README.md:202:## Voir aussi
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && git branch -a && git symbolic-ref refs/remotes/origin/HEAD 2>&1; echo \"---\"; cd ../bios-menu-capture && git branch -a | head", "description": "Vérifie la branche par défaut des dépôts publics"}`

  ```
* main
  test/overlayroot-9p
  wip/overlayroot-tmpfs
  wip/overlayroot-v2
  remotes/origin/main
  remotes/origin/wip/overlayroot-tmpfs
  remotes/origin/wip/overlayroot-v2
fatal: ref refs/remotes/origin/HEAD is not a symbolic ref
---
* master
  remotes/origin/master
  ```

### 🤖 Assistant

⏵ Conversion du dernier chemin x1 en lien cliquable

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/stratix-pcie.md", "new_string": "Le plan de développement du bitstream x1 est dans le dépôt voisin :\n[`projet-pcie-x1.md`](../../FPGA-Stratix-V/docs/projet-pcie-x1.md) (projet `pcie_x1/`).", "old_string": "Le plan de développ … [118 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/stratix-pcie.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && python3 /tmp/check_links.py equipment-rig FPGA-Stratix-V; echo \"=== stats ===\"; cd equipment-rig && git diff --stat | tail -3; cd ../FPGA-Stratix-V && git diff --stat | tail -3", "description": "Contrôle final des liens et statistiques"}`

  ```
### equipment-rig
### FPGA-Stratix-V
references/storey-peak/README.md:10: eBay-storey-peak.png?raw=true
=== stats ===
 docs/stratix-pcie.md               | 21 ++++++++++-----------
 docs/troubleshooting.md            |  8 ++++++++
 12 files changed, 109 insertions(+), 18 deletions(-)
 pcie_x1/README.md         |  4 ++++
 safe_idle/README.md       |  8 ++++++++
 11 files changed, 96 insertions(+), 7 deletions(-)
  ```

### 🤖 Assistant

⏵ Relecture finale des passages ajoutés

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/equipment-rig && echo \"=== stratix-pcie §0 ===\"; sed -n '26,55p' docs/stratix-pcie.md; echo \"=== fpga-workflow section ===\"; sed -n '136,160p' docs/fpga-workflow.md", "description": "Relit les passages clés du rig"}`

  ```
=== stratix-pcie §0 ===
## 0. Rendre la carte inoffensive au démarrage (`safe_idle`)

**À faire avant toute insertion dans un slot**, tant que la carte est encore sur
le banc de Hauru. Une Storey Peak d'usine se configure en **endpoint PCIe x8**
(BAR0 256 Mo) : dans un slot PCH x1, c'est ce qui bloque le POST. Le bitstream
[`safe_idle`](../../FPGA-Stratix-V/safe_idle/README.md) supprime tout le PCIe :

- aucun Hard IP PCIe, aucun transceiver, aucune BAR, aucune option ROM ;
- toutes les broches du connecteur laissées en **tri-state** (aucune sortie pilotée,
  seulement le pull-up faible du FPGA) ;
- seules deux LED de la carte sont pilotées (LED7 fixe = mode sûr, LED0 clignote).

La compilation, la programmation SRAM/flash (SFL, `.jic`) et le retour usine
sont décrits, avec les commandes à jour, dans
[`safe_idle/README.md`](../../FPGA-Stratix-V/safe_idle/README.md) (dépôt local
`FPGA-Stratix-V`) : cette procédure appartient au dépôt FPGA, elle n'est pas
dupliquée ici.

Une fois la carte dans un slot du rig : `lspci -Dnn | grep -i 1414` doit **ne
rien renvoyer**. Le slot est occupé mécaniquement, mais muet sur le bus — le
BIOS passe outre. Sauvegarder l'image d'usine avant la premiè
… [1781 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && echo \"=== README fin ===\"; sed -n '200,216p' README.md; echo \"=== toolchain 4.1 ===\"; sed -n '205,232p' docs/toolchain.md", "description": "Relit les passages clés FPGA"}`

  ```
=== README fin ===
```

## Voir aussi

- **Banc matériel, réseau, BIOS, JTAG** : [`equipment-rig`](https://github.com/stephanedenis/equipment-rig) —
  le rig GW-B856D, les slots PCIe, le BIOS, les captures.
- **Registre des cartes** : [`docs/inventaire-cartes.md`](docs/inventaire-cartes.md) — étiquettes,
  sauvegardes d'usine, emplacement (dont le slot dans le rig).
- **Hack 2ᵉ HIP** : `preload_me.so` — source et mode d'emploi dans
  [`references/storey-peak/sv_second_pcie_hip/`](https://github.com/ruurdk/storey-peak/tree/main/sv_second_pcie_hip)
  (récupéré par `tools/fetch_reference_design.sh`, non versionné ici).
- **Modèle Drave** : [`Qtrinet`](https://github.com/stephanedenis/drave).
- **Capture de menus BIOS** (outil générique) : [`bios-menu-capture`](https://github.com/stephanedenis/bios-menu-capture).

Les procédures de **programmation** (SVF, OpenOCD, hack 2ᵉ HIP) sont décrites **ici**
([`safe_idle/README.md`](safe_idle/README.md), [`docs/toolchain.md`](docs/toolchain.md) §4) ;
ce dépôt porte les designs et les builds. L'**inventaire des slots**, le BIOS et la NIC sur
=== toolchain 4.1 ===
### 4.1 Deuxième Hard IP PCIe (hack `preload_me.so`)

La carte a **2 Hard IP Gen3 x8
… [1237 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V && tail -n 12 README.md; echo \"=== rig README fin ===\"; cd ../equipment-rig && tail -n 18 README.md", "description": "Vérifie les fins de README"}`

  ```
- **Registre des cartes** : [`docs/inventaire-cartes.md`](docs/inventaire-cartes.md) — étiquettes,
  sauvegardes d'usine, emplacement (dont le slot dans le rig).
- **Hack 2ᵉ HIP** : `preload_me.so` — source et mode d'emploi dans
  [`references/storey-peak/sv_second_pcie_hip/`](https://github.com/ruurdk/storey-peak/tree/main/sv_second_pcie_hip)
  (récupéré par `tools/fetch_reference_design.sh`, non versionné ici).
- **Modèle Drave** : [`Qtrinet`](https://github.com/stephanedenis/drave).
- **Capture de menus BIOS** (outil générique) : [`bios-menu-capture`](https://github.com/stephanedenis/bios-menu-capture).

Les procédures de **programmation** (SVF, OpenOCD, hack 2ᵉ HIP) sont décrites **ici**
([`safe_idle/README.md`](safe_idle/README.md), [`docs/toolchain.md`](docs/toolchain.md) §4) ;
ce dépôt porte les designs et les builds. L'**inventaire des slots**, le BIOS et la NIC sur
`PEG0` sont dans [`equipment-rig/docs/`](https://github.com/stephanedenis/equipment-rig/tree/main/docs).
=== rig README fin ===

MIT — voir [LICENSE](LICENSE).

## Carte des dépôts

Ce dépôt ne contient que ce qui est **spécifique au banc** (matériel, réseau, BIOS, JTAG, images,
PXE/NFS). Les autres sujets viven
… [1043 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/stratix-pcie.md", "new_string": "BIOS passe outre. Sauvegarder l'image d'usine avant la première écriture flash\n(procédure et image publique dans le même\n[`safe_idle/README.md`](../../FPGA-Stratix-V/safe_idle/README.md)).",  … [169 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/stratix-pcie.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && python3 /tmp/check_links.py equipment-rig FPGA-Stratix-V; echo \"=== status rig ===\"; cd equipment-rig && git status --short; echo \"=== status fpga ===\"; cd ../FPGA-Stratix-V && git status --short", "description": "Contrôle final complet" … [1 caractères tronqués]`

  ```
### equipment-rig
### FPGA-Stratix-V
references/storey-peak/README.md:10: eBay-storey-peak.png?raw=true
=== status rig ===
 M README.md
 M docs/adr/0002-dedicated-lab-nic.md
 M docs/bios-rig.md
 M docs/bios/README.md
 M docs/boot-flow.md
 M docs/fpga-workflow.md
 M docs/hardware.md
 M docs/network.md
 M docs/pcie-slots.md
 M docs/runbook.md
 M docs/stratix-pcie.md
 M docs/troubleshooting.md
=== status fpga ===
 M README.md
 M docs/carte-storey-peak.md
 M docs/inventaire-cartes.md
 M docs/journal-bringup.md
 M docs/leds-lien.md
 M docs/multicartes.md
 M docs/projet-pcie-auto.md
 M docs/projet-pcie-x1.md
 M docs/toolchain.md
 M pcie_x1/README.md
 M safe_idle/README.md
  ```

### 🤖 Assistant

⏵ Envoi du bilan au parent

- **send_message** `{"agent_id": "868aa6c8-7570-437a-a51a-c50d37c2e49c", "message": "Bilan — renvois croisés equipment-rig ↔ FPGA-Stratix-V. Aucun commit, aucune modification hors Markdown (23 fichiers : 12 dans le rig, 11 dans FPGA-Stratix-V). Contrôle automatique des liens relatifs : 0 cassé (seul faux positif `refer … [5777 caractères tronqués]`

  ```
message delivered to agent 868aa6c8-7570-437a-a51a-c50d37c2e49c
  ```

### 🤖 Assistant

⏵ Bilan final des renvois croisés

## Périmètre

Deux dépôts, **aucun commit** : 23 fichiers Markdown modifiés (12 dans `equipment-rig`, 11 dans `FPGA-Stratix-V`). Contrôle automatique des liens relatifs : **0 cassé** ; le seul signal restant (`references/storey-peak/README.md` → `eBay-storey-peak.png?raw=true`) est un faux positif, la query `?raw=true` étant valide sur GitHub.

## Fichiers modifiés — `equipment-rig`

1. **`README.md`** — URL `github.com/stephanedenis/FPGA-Stratix-V` (dépôt sans remote) remplacée par lien local + mention « pas de remote public » ; ajout de `bios-rig.md` et `docs/bios/README.md` à l'index.
2. **`docs/adr/0002-dedicated-lab-nic.md`** — références vers `pcie-slots.md` (NIC sur `PEG0`/`J6B2`, en x1) et `stratix-pcie.md` (libérer `PEG0`).
3. **`docs/bios-rig.md`** — lien fantôme `docs/jtag-rig.md` remplacé par `stratix-pcie.md` + `FPGA-Stratix-V/docs/toolchain.md` §4 ; renvoi à `bios-menu-capture` ; section « Voir aussi ».
4. **`docs/bios/README.md`** — URL de `bios-menu-capture` ; « Voir aussi » (bios-rig, pcie-slots, inventaire des cartes).
5. **`docs/boot-flow.md`** — « Voir aussi » (bios-rig, captures BIOS, `bios-menu-capture`, troubleshooting).
6. **`docs/fpga-workflow.md`** — nouvelle section « Carte Stratix V (Storey Peak) » : où sont designs/builds, build Quartus sur Hauru (pas sur le rig), scripts de programmation, `safe_idle`, hack 2ᵉ HIP ; « Voir aussi ».
7. **`docs/hardware.md`** — « Voir aussi » (inventaire des cartes, stratix-pcie, pcie-slots, `bios-menu-capture`).
8. **`docs/network.md`** — « Voir aussi » (NIC sur `PEG0`, déplacement vers PCH x1 pour libérer `PEG0`).
9. **`docs/pcie-slots.md`** — « Voir aussi » (projet-pcie-auto, inventaire-cartes, safe_idle) et renvoi à la négociation LTSSM.
10. **`docs/runbook.md`** — §7 « Ajouter une carte PCIe » : renvois pcie-slots, safe_idle/stratix-pcie, registre des cartes.
11. **`docs/stratix-pcie.md`** — procédure `safe_idle` dupliquée (compilation + SRAM + flash) remplacée par un lien vers `safe_idle/README.md` ; références FPGA + `bios-menu-capture` ; lien `projet-pcie-x1.md` rendu cliquable.
12. **`docs/troubleshooting.md`** — § « FPGA non détecté » : chaîne Stratix V (FT232H, `jtag_scan.sh`, `jtag_read_id.sh`, `jtag_program_svf.sh`, `quartus_pgm_otma.sh`) + renvois.

## Fichiers modifiés — `FPGA-Stratix-V`

13. **`README.md`** — phrase fausse corrigée : les procédures de programmation (SVF, OpenOCD, 2ᵉ HIP) sont ici, pas dans `equipment-rig` ; l'inventaire des slots/BIOS/NIC reste côté rig ; ajout registre des cartes + hack 2ᵉ HIP.
14. **`docs/carte-storey-peak.md`** — « Voir aussi » (safe_idle, registre, slots/BIOS/NIC du rig, `bios-menu-capture`).
15. **`docs/inventaire-cartes.md`** — « Voir aussi » (safe_idle, slots du rig, BIOS du rig, carte-storey-peak).
16. **`docs/journal-bringup.md`** — lien relatif `../../equipment-rig/docs/stratix-pcie.md` converti en URL GitHub.
17. **`docs/leds-lien.md`** — « Voir aussi » (projet-pcie-auto, largeur attendue par slot du rig, carte-storey-peak).
18. **`docs/multicartes.md`** — « Voir aussi » (projet-pcie-auto, projet-pcie-x1, 3 PEG + 5 PCH du rig, stratix-pcie).
19. **`docs/projet-pcie-auto.md`** — chemins `equipment-rig/...` convertis en URLs GitHub ; « Voir aussi ».
20. **`docs/projet-pcie-x1.md`** — références rig en URLs GitHub (+ pcie-slots, bios-rig) ; renvoi aux options SVF/`ftdi_location` de `toolchain.md` §4.
21. **`docs/toolchain.md`** — §4 : `quartus_cpf -c -n p --frequency=<MHz> --voltage=<V>` et sélection du FT232H par `-c "ftdi_location <bus>-<port>"` ; nouveau §4.1 « Deuxième Hard IP PCIe (hack `preload_me.so`) » ; « Voir aussi ».
22. **`pcie_x1/README.md`** — références rig (pcie-slots, bios-rig, stratix-pcie) + `bios-menu-capture`.
23. **`safe_idle/README.md`** — `ftdi_location` pour choisir une carte parmi plusieurs FT232H ; références registre + rig.

## Liens cassés trouvés

- `equipment-rig/docs/bios-rig.md:102` → `docs/jtag-rig.md` : **fichier inexistant** (jamais dans l'historique). Corrigé vers `stratix-pcie.md` + `FPGA-Stratix-V/docs/toolchain.md` §4.
- `equipment-rig/README.md` → `https://github.com/stephanedenis/FPGA-Stratix-V` : le dépôt n'a **aucun remote** (vérifié `git remote -v`). Remplacé par `../FPGA-Stratix-V/README.md` + mention « dépôt local, pas de remote public ».
- `FPGA-Stratix-V/docs/projet-pcie-x1.md` et `docs/journal-bringup.md` → liens `../../equipment-rig/...` : valides localement (dépôts voisins) mais non résolvables sur GitHub ; convertis en URLs `blob/main`.
- `FPGA-Stratix-V/docs/projet-pcie-auto.md` → chemins `equipment-rig/...` sans `../` (non cliquables) ; convertis en URLs.
- Aucun autre lien relatif cassé (script de contrôle sur les deux arbres).

## Reste à décider

1. **Publier ou non `FPGA-Stratix-V`** (pas de remote) : ensuite remplacer les liens relatifs du rig par des URLs. Avant publication, vérifier que `references/`, `backups/*.jic`, `output_files/` et `work/` restent ignorés, et qu'aucune licence ni image d'usine ne part.
2. **Source de vérité des captures BIOS** : le rig en contient une copie complète (`docs/bios/captures/`, 332 fichiers) et `bios-menu-capture` aussi ; décider laquelle est canonique.
3. **`ftdi_location`** est documenté mais non exposé par `tools/jtag_scan.sh` / `jtag_program_svf.sh` ; décider d'ajouter une variable `FTDI_LOCATION` aux scripts (hors périmètre Markdown).
4. **Valeurs `--frequency` / `--voltage`** du SVF non mesurées sur la carte ; à confirmer avant de les figer.
5. **Hack 2ᵉ HIP** : la source est dans `references/` (non versionné) ; décider de versionner un patch `preload_me.c` ou de garder le renvoi amont.

Non touchés car sans rapport FPGA : `INCIDENT-2026-12-01-overlayroot.md`, `security.md`, `image-validation.md`, `network-baseline-2026-12-01.md`.

