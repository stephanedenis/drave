# Session DSH — relecture

- identifiant : `e17851a3-aa3e-4b2d-ba57-a61aa8c506ac`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 11:20:17
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 60 min. **CONSIGNE DE CONTEXTE STRICT** : ne lis JAMAIS un fichier de plus de 120 lignes d'un coup ; utilise `grep -n`, `sed -n 'a,bp'` ou `python3 -c` pour inspecter les signatures ; pas de récit de tâtonnement. Écris ton outil tôt, puis itère.

OBJECTIF : A6.2 — mesurer si le payload d'experts quantifié (f16 ou int8 symétrique par tenseur/bloc) permet d'atteindre la porte « qualité égale, coût ÷10 » sur le petit MoE local `work/n2h/base-propre.drvm`, ou écrire le négatif. Outil existant à RÉUTILISER par import (ne pas le modifier) : `tools/a62_routage_appris.py` — points d'entrée repérés : `ModeleDRVM.charger` (classe ligne 184), `collecter` (l.333), `decouper_slices` (l.356), `entrainer_jeu` (l.621), `politique_apprise` (l.500), `politique_oracle` (l.493), `eval_perplexite` (l.570 : argument région bytes + seq + politique), `octets_experts_par_bloc` (l.91), `flux_par_jeton` (l.141). Référence à retrouver (mêmes split 0/2048, 10000/512, 20000/1024 ; seq 128) : `appris_etat_top1` k=1 PPL test **32,30**, flux **4 658 688 o/jeton** = ÷2 vs top-2, ÷8 vs dense ; baseline `oracle_top2` PPL 35,99. Vérifie `reports/rapport-a6.2-routage-appris.md` seulement via `sed -n '1,35p'`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/a62_flux_quant.py`, `tools/tests/test_a62_flux_quant.py`, `reports/rapport-a6.2-flux-quant.md`, `reports/a6.2-flux-quant.json`, `work/a62-flux-quant/`. Ne modifie aucun fichier existant, ne commite pas, ne fais pas `git add`. Utilise `~/gpu-env/bin/python` avec `CUDA_VISIBLE_DEVICES=0` (GPU 0) ou CPU.

MÉTHODE SUGGÉRÉE : dans ton script, importe `a62_routage_appris as a62`, charge `ModeleDRVM.charger(MODELE_DEFAUT)`, collecte les features sur les tranches train/dev/test (comme `mesurer`), entraîne la politique `etat` top-1 (tu peux appeler les fonctions existantes ou reproduire leur boucle en lisant `entrainer_jeu`), puis : (a) reproduis PPL/flux non quantifiés (contrôle de référence) ; (b) évalue une copie du modèle dont les tenseurs d'experts (gate/up/down par bloc) sont quantifiés f16 (cast puis retour f32 éventuellement) et/ou int8 symétrique avec échelle par tenseur, en mesurant la PPL test en boucle fermée avec la politique apprise top-1 ; (c) calcule le coût en octets/jeton avec le format quantifié (ex. f16 = 2 o/paramètre, int8 = 1 o + échelle) et compare à dense/top-2 : **dis clairement si ÷10 est atteint et contre quelle référence** (le rapport A6.2 définit ÷10 vs routeur existant top-2, et rapporte aussi vs dense) ; (d) contrôles négatifs : poids aléatoires dégradés ou quantification grossière (int2) qui doit chuter, référence non quantifiée exacte, refus nommé/JSON strict ; (e) tests unitaires rapides (formule d'octets quantifiés, déterminisme, cast/échelle). Ne touche pas aux checkpoints existants.

LIVRABLE : fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict + tests verts. Honnêteté : petit modèle 11,8 M, un corpus, 1 024 jetons de test, pas de run 30B.

RENDS EXACTEMENT CE RAPPORT DE 10 LIGNES (précédé de ⏵ sur la première) :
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

⏵ Inspection des signatures de l'outil A6.2 et des références

- **bash** `{"command": "ls -la tools/a62_routage_appris.py work/n2h/base-propre.drvm reports/rapport-a6.2-routage-appris.md 2>&1; echo \"---\"; wc -l tools/a62_routage_appris.py", "description": "Vérifier présence des fichiers clés et taille outil", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
-rw-------. 1 stephane stephane    12389 18 déc 08:48 reports/rapport-a6.2-routage-appris.md
-rw-------. 1 stephane stephane    58942 18 déc 08:42 tools/a62_routage_appris.py
-rw-r--r--. 1 stephane stephane 47278428 31 oct 22:35 work/n2h/base-propre.drvm
---
1222 tools/a62_routage_appris.py
  ```

- **bash** `{"command": "sed -n '1,35p' reports/rapport-a6.2-routage-appris.md", "description": "Lire les 35 premières lignes du rapport A6.2", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# A6.2 — routage appris avec le coût de flux : ÷2 d'experts routés au mieux sur le petit MoE local, pas de run 30B

> **En une ligne** : sur `work/n2h/base-propre.drvm` (6 blocs, 8 experts, top-2,
> 47,28 Mo), une politique linéaire apprise par bloc à partir de l'**état d'entrée
> du routeur + position** retrouve le routage oracle à **99,3 % (top-1)** et
> **99,6 % (recouvrement top-2)** ; au budget **k = 1 expert/jeton/bloc**, elle
> divise le flux d'experts routés par **2** face au top-2 existant et par **8**
> face au dense (**4 658 688 o/jeton** contre **9 317 376** et **37 269 504**),
> avec une perplexité de test **32,30** contre **32,39** pour l'oracle top-1 et
> **35,99** pour l'oracle top-2. **La porte « qualité égale, coût ÷10 » n'est pas
> atteinte** (÷2 vs le routeur existant), et **aucun run 30B n'a été relancé** :
> le 30B reste dérivé des fiches A6.2.
>
> **Ligne de roadmap** : A6.2 · **Date** : 2026-12-18 · **JSON** :
> [`a6.2-routage-appris.json`](a6.2-routage-appris.json) · **Outil** :
> [`tools/a62_routage_appris.py`](../tools/a62_routage_appris.py) · **Tests** :
> [`tools/tests/test_a62_routage_appris.py`](../tools/tests/test_a62_routage_appris.py).

## 1. Le di
… [847 caractères tronqués]
  ```

- **bash** `{"command": "grep -nE '^(class |def |MODELE_DEFAUT|[A-Z_]+ *=)' tools/a62_routage_appris.py | head -60", "description": "Repérer classes, fonctions et constantes de l'outil", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
58:RACINE = pathlib.Path(__file__).resolve().parent.parent
72:MODELE_DEFAUT = RACINE / "work/n2h/base-propre.drvm"
73:CORPUS_DEFAUT = RACINE / "data/corpus_en_val.txt"
74:CORPUS_FR_DEFAUT = RACINE / "data/corpus_fr_val.txt"
76:SCHEMA = "drave.a6.2-routage-appris"
77:VERSION = 1
80:class RefusRouteur(Exception):
91:def octets_experts_par_bloc(manifest: dict[str, Any], cfg: dict[str, Any]) -> list[int]:
126:def octets_partages_par_bloc(manifest: dict[str, Any], cfg: dict[str, Any]) -> list[int]:
141:def flux_par_jeton(octets_bloc: list[int], k: int) -> int:
148:def verifier_budget(k: int, budget: int) -> dict[str, Any]:
159:def _verifie_fini(v: Any, chemin: str = "racine") -> None:
171:def json_strict(donnees: dict[str, Any]) -> str:
177:def ecrire_json_strict(chemin: pathlib.Path, donnees: dict[str, Any]) -> None:
184:class ModeleDRVM:
333:def collecter(modele: ModeleDRVM, region: bytes, seq: int) -> dict[str, np.ndarray]:
356:def decouper_slices(corpus: bytes, n_train: int, n_dev: int, n_test: int,
388:def features_etat(h: torch.Tensor, pos_norm: torch.Tensor) -> torch.Tensor:
392:def features_surface(ids: torch.Tensor, pos_norm: torch.Tensor,
398:def entrainer_lineaire(X: torch.Te
… [1202 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '80,160p' tools/a62_routage_appris.py", "description": "Lire fonctions d'octets et flux", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
class RefusRouteur(Exception):
    """Refus nommé d'une entrée hors domaine / invalide."""

    def __init__(self, code: str, message: str = "") -> None:
        super().__init__(f"{code}{(': ' + message) if message else ''}")
        self.code = code
        self.message = message


# --------------------------------------------------------------------------- flux

def octets_experts_par_bloc(manifest: dict[str, Any], cfg: dict[str, Any]) -> list[int]:
    """Octets propres à UN expert, par bloc, dérivés du manifeste (formes + nbytes).

    Formule paramétrée (rien en dur) :
      E_bloc = (Σ des nbytes de gate.weight, gate.bias, up.weight, up.bias
                et down.weight) / n_experts.
    Les tranches propres à un expert sont les lignes/colonnes de ces tenseurs :
    gate/up produisent n_experts × expert_hidden canaux, down en consomme autant.
    Le routeur, down.bias (partagé) et les autres blocs ne sont pas comptés ici ;
    ils sont rapportés à part (`octets_partages_par_jeton`).
    """
    ne = int(cfg["n_experts"])
    nb = int(cfg["n_blocks"])
    if ne <= 0:
        raise ValueError("n_experts doit être > 0")
    par_nom = {t["name"]: int(t["nbytes"]) for t in man
… [2014 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '184,332p' tools/a62_routage_appris.py", "description": "Lire la classe ModeleDRVM", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
class ModeleDRVM:
    """Petit DRVM `drave-n0` en torch f32, avec manifeste conservé pour le flux."""

    def __init__(self, manifest: dict[str, Any], tenseurs: dict[str, np.ndarray],
                 device: str = "cpu") -> None:
        self.manifest = manifest
        self.cfg = dict(manifest["model"]["architecture"])
        self.device = torch.device(device)
        self.t = {k: torch.from_numpy(np.ascontiguousarray(v)).to(
                      device=self.device, dtype=torch.float32)
                  for k, v in tenseurs.items()}
        self.octets_experts_bloc = octets_experts_par_bloc(manifest, self.cfg)
        self.octets_partages_bloc = octets_partages_par_bloc(manifest, self.cfg)
        self.ne = int(self.cfg["n_experts"])
        self.nb = int(self.cfg["n_blocks"])
        self.k_oracle = int(self.cfg["top_k"])
        self.d_model = int(self.cfg["d_model"])
        self.expert_hidden = int(self.cfg["expert_hidden"])
        if int(self.t["blocks.0.ffn.router.weight"].shape[0]) != self.ne:
            raise RefusRouteur("CONFIG_INCOHERENTE", "router.weight ne correspond pas à n_experts")

    @classmethod
    def charger(cls, chemin: str | pathlib.Path = MODELE_DE
… [6224 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '333,420p' tools/a62_routage_appris.py", "description": "Lire collecter, decouper_slices et features", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
def collecter(modele: ModeleDRVM, region: bytes, seq: int) -> dict[str, np.ndarray]:
    """Collecte états/logits/oracle pour des fenêtres contiguës disjointes."""
    if len(region) < seq or len(region) % seq != 0:
        raise ValueError(f"région de {len(region)} octets non multiple de seq={seq}")
    Hs, Ls, Os, Bs, Ps = [], [], [], [], []
    pos = np.arange(seq, dtype=np.float32) / max(1, seq - 1)
    for s in range(0, len(region), seq):
        ids = list(region[s:s + seq])
        _, H, L, O = modele.forward(ids, politique=None, collecter=True)
        Hs.append(H)
        Ls.append(L)
        Os.append(O)
        Bs.append(np.asarray(ids, dtype=np.int64))
        Ps.append(pos)
    return {
        "H": np.concatenate(Hs, axis=0).astype(np.float32),
        "L": np.concatenate(Ls, axis=0).astype(np.float32),
        "O": np.concatenate(Os, axis=0).astype(np.int64),
        "B": np.concatenate(Bs, axis=0).astype(np.int64),
        "P": np.concatenate(Ps, axis=0).astype(np.float32),
    }


def decouper_slices(corpus: bytes, n_train: int, n_dev: int, n_test: int,
                    offsets: tuple[int, int, int] = (0, 10_000, 20_000)) -> dict[str, Any]:
    """Découpe trois 
… [2581 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '490,620p' tools/a62_routage_appris.py", "description": "Lire politiques et eval_perplexite", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
return torch.topk(lg, int(k), dim=-1).indices


def politique_oracle(k: int):
    def f(bloc, h, ids, router):
        del bloc, h, ids
        return torch.topk(router, int(k), dim=-1).indices
    return f


def politique_apprise(pol: PolitiqueApprise, k: int):
    def f(bloc, h, ids, router):
        return pol.choisir(bloc, h, ids, router, k)
    return f


def politique_random(k: int, seed: int, ne: int):
    def f(bloc, h, ids, router):
        del router
        n = int(h.shape[0])
        g = torch.Generator(device="cpu").manual_seed(int(seed) + 1000 * int(bloc))
        scores = torch.rand((n, int(ne)), generator=g).to(h.device)
        return torch.topk(scores, int(k), dim=-1).indices
    return f


def politique_constante(indices_par_bloc: list[list[int]], k: int):
    def f(bloc, h, ids, router):
        del ids, router
        n = int(h.shape[0])
        arr = list(indices_par_bloc[int(bloc)])[:int(k)]
        if len(arr) < int(k):
            arr = arr + [j for j in range(256) if j not in arr][:int(k) - len(arr)]
        return torch.tensor(arr, dtype=torch.long, device=h.device).unsqueeze(0).repeat(n, 1)
    return f


def politique_dense(ne: int):
    def f(bloc, h, 
… [3894 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '422,492p' tools/a62_routage_appris.py", "description": "Lire PolitiqueApprise", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
class PolitiqueApprise:
    """Politique linéaire apprise par bloc + garde de domaine + refus nommés."""

    def __init__(self, type_features: str, Ws: list[torch.Tensor], Bs: list[torch.Tensor],
                 seq: int, ne: int, d_model: int, octets_train: set[int],
                 norme_max_train: float, marge_norme: float = 3.0) -> None:
        self.type_features = type_features
        self.Ws = Ws
        self.Bs = Bs
        self.seq = int(seq)
        self.ne = int(ne)
        self.d_model = int(d_model)
        self.octets_train = set(octets_train)
        self.norme_max_train = float(norme_max_train)
        self.marge_norme = float(marge_norme)
        self.seuil_norme = float(self.norme_max_train * self.marge_norme)

    def _features(self, h: torch.Tensor, ids: torch.Tensor,
                  pos_norm: torch.Tensor) -> torch.Tensor:
        if self.type_features == "etat":
            return features_etat(h, pos_norm)
        if self.type_features == "surface":
            return features_surface(ids, pos_norm)
        raise RefusRouteur("REFUS_FEATURE_INVALIDE", f"jeu de features inconnu : {self.type_features}")

    def verifier_numerique(self, feat: torch.Tensor
… [2438 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '621,705p' tools/a62_routage_appris.py", "description": "Lire entrainer_jeu et début mesurer", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
def entrainer_jeu(modele: ModeleDRVM, donnees: dict[str, Any],
                  type_features: str, k_selection: int = 2,
                  epochs: int = 250, lr: float = 0.05,
                  l2_candidats: tuple[float, ...] = (1e-4, 1e-2),
                  seed: int = 20261218) -> dict[str, Any]:
    """Entraîne une politique linéaire par bloc sur un jeu de features.

    Sélection de la régularisation L2 sur le dev ; le test n'est jamais lu ici.
    """
    ne = modele.ne
    Htr, Ltr = donnees["Htr"], donnees["Ltr"]
    Hdv, Ldv = donnees["Hdv"], donnees["Ldv"]
    Btr, Ptr = donnees["Btr"], donnees["Ptr"]
    Bdv, Pdv = donnees["Bdv"], donnees["Pdv"]
    Odv = donnees["Odv"]
    meilleur: dict[str, Any] = {"l2": None, "score_dev": -1.0, "Ws": None, "Bs": None}
    for l2 in l2_candidats:
        Ws, Bs = [], []
        for b in range(modele.nb):
            h = torch.from_numpy(Htr[:, b, :])
            if type_features == "etat":
                X = features_etat(h, torch.from_numpy(Ptr))
            else:
                X = features_surface(torch.from_numpy(Btr), torch.from_numpy(Ptr))
            cibles = torch.softmax(torch.from_numpy(Ltr[:, b, :]), dim=-1)
           
… [2778 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '700,820p' tools/a62_routage_appris.py", "description": "Lire mesurer première partie", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
def mesurer(modele_chemin: pathlib.Path = MODELE_DEFAUT,
            corpus_chemin: pathlib.Path = CORPUS_DEFAUT,
            corpus_fr_chemin: pathlib.Path = CORPUS_FR_DEFAUT,
            trace30_chemin: pathlib.Path = TRACE_30B_DEFAUT,
            n_train: int = 2048, n_dev: int = 512, n_test: int = 1024,
            seq: int = 128, epochs: int = 250, lr: float = 0.05,
            l2_candidats: tuple[float, ...] = (1e-4, 1e-2),
            device: str = "cpu", seed: int = 20261218,
            offsets: tuple[int, int, int] = (0, 10_000, 20_000),
            n_boot: int = 1000) -> dict[str, Any]:
    """Dispositif complet : collecte, entraînement, A/B qualité+flux, contrôles."""
    t0 = time.perf_counter()
    try:
        torch.set_num_threads(1)
    except Exception:
        pass
    if not modele_chemin.exists():
        raise RefusRouteur("MODELE_ABSENT", str(modele_chemin))
    if not corpus_chemin.exists():
        raise RefusRouteur("CORPUS_ABSENT", str(corpus_chemin))
    if n_train % seq or n_dev % seq or n_test % seq:
        raise ValueError("n_train, n_dev et n_test doivent être multiples de seq")
    modele = ModeleDRVM.charger(modele_chemin, device=device, verifier=
… [6120 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport sys, pathlib\nsys.path.insert(0, 'tools')\nimport a62_routage_appris as a62\nm = a62.ModeleDRVM.charger(a62.MODELE_DEFAUT)\nprint('cfg:', m.cfg)\nfor name, w in m.t.items():\n    if '.ffn.' in name:\n        print(name, tuple(w.shape), w.numel())\np … [236 caractères tronqués]`

  ```
cfg: {'d_model': 224, 'early_blocks': [1, 3, 5], 'expert_hidden': 288, 'kind': 'drave-n0', 'kwta': 0.25, 'n_blocks': 6, 'n_experts': 8, 'n_heads': 4, 'thought_steps': 2, 'top_k': 2, 'vocab': 256, 'window': 256}
blocks.0.ffn.down.bias (224,) 224
blocks.0.ffn.down.weight (224, 2304) 516096
blocks.0.ffn.gate.bias (2304,) 2304
blocks.0.ffn.gate.weight (2304, 224) 516096
blocks.0.ffn.router.bias (8,) 8
blocks.0.ffn.router.weight (8, 224) 1792
blocks.0.ffn.up.bias (2304,) 2304
blocks.0.ffn.up.weight (2304, 224) 516096
blocks.1.ffn.down.bias (224,) 224
blocks.1.ffn.down.weight (224, 2304) 516096
blocks.1.ffn.gate.bias (2304,) 2304
blocks.1.ffn.gate.weight (2304, 224) 516096
blocks.1.ffn.router.bias (8,) 8
blocks.1.ffn.router.weight (8, 224) 1792
blocks.1.ffn.up.bias (2304,) 2304
blocks.1.ffn.up.weight (2304, 224) 516096
blocks.2.ffn.down.bias (224,) 224
blocks.2.ffn.down.weight (224, 2304) 516096
blocks.2.ffn.gate.bias (2304,) 2304
blocks.2.ffn.gate.weight (2304, 224) 516096
blocks.2.ffn.router.bias (8,) 8
blocks.2.ffn.router.weight (8, 224) 1792
blocks.2.ffn.up.bias (2304,) 2304
blocks.2.ffn.up.weight (2304, 224) 516096
blocks.3.ffn.down.bias (224,) 224
blocks.3.ffn.down.weight (224, 230
… [981 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '159,184p' tools/a62_routage_appris.py; echo ---; sed -n '1145,1222p' tools/a62_routage_appris.py", "description": "Lire JSON strict et fin de l'outil", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
def _verifie_fini(v: Any, chemin: str = "racine") -> None:
    if isinstance(v, float):
        if not math.isfinite(v):
            raise ValueError(f"valeur non finie interdite dans le JSON strict : {chemin}={v!r}")
    elif isinstance(v, dict):
        for k, x in v.items():
            _verifie_fini(x, f"{chemin}.{k}")
    elif isinstance(v, (list, tuple)):
        for i, x in enumerate(v):
            _verifie_fini(x, f"{chemin}[{i}]")


def json_strict(donnees: dict[str, Any]) -> str:
    """Sérialise en JSON strict : aucun NaN/Inf, erreur explicite sinon."""
    _verifie_fini(donnees)
    return json.dumps(donnees, ensure_ascii=False, indent=1, allow_nan=False)


def ecrire_json_strict(chemin: pathlib.Path, donnees: dict[str, Any]) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(json_strict(donnees) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------- modèle DRVM

class ModeleDRVM:
---
def _resume_texte(r: dict[str, Any]) -> str:
    lignes = [
        "=== A6.2 — ROUTAGE APPRIS AVEC LE COÛT DE FLUX ===",
        f"  modèle : {r['dispositif']['modele']['chemin']} "
        f"({r['disposi
… [3638 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/tests/ | grep -i a62; echo ---; sed -n '1,100p' tools/tests/test_a62_routage_appris.py", "description": "Lister et lire début tests A6.2 existants", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
test_a62_routage_appris.py
---
"""Tests rapides (<20 s) de A6.2 — routage appris avec le coût de flux.

Tout est borné :
  * fixtures synthétiques pour la formule de flux (aucune constante en dur),
    l'apprentissage linéaire, la permutation des étiquettes, le déterminisme,
    les splits disjoints, les refus nommés et le JSON strict ;
  * un seul appel CLI borné sur le petit modèle local `work/n2h/base-propre.drvm`
    (47 Mo, échantillon 256/128/128 jetons, seq 64, 60 époques, JSON en tmpdir)
    — jamais de lecture des gros GGUF de 137 Go, jamais d'écriture dans reports/.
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

import a62_routage_appris as a62  # noqa: E402


def _manifest_synthetique(ne: int, eh: int, d: int, nb: int) -> tuple[dict, dict]:
    """Manifeste minimal avec les seuls tenseurs FFN lus par la formule de flux."""
    tenseurs = []
    for b in range(nb):
        specs = {
            f"blocks.{b}.ffn.gate.wei
… [3433 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,75p' tools/a62_routage_appris.py", "description": "Lire imports et constantes de l'outil", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/usr/bin/env python3
"""a62_routage_appris.py — A6.2 : mesurer un routage appris AVEC le coût de flux.

POURQUOI CE FICHIER. Le flux d'experts est le joint dominant d'un MoE (A6.2 :
1,097 Go/jeton sur le 30B, dérivé puis compté ; 210,6 Go par passe de 192 jetons).
La question de ce chantier n'est pas « le routeur existant est-il bon ? » mais
« une politique de routage APPRISE, à partir de features d'entrée, réduit-elle
le flux (experts routés par jeton) tout en gardant la qualité ? ».

DISPOSITIF LOCAL RÉALISTE (aucun 137 Go lu) :
  * modèle `work/n2h/base-propre.drvm` (DRVM v0 `drave-n0`, 11,8 M paramètres,
    47,28 Mo, 6 blocs, d_model 224, 8 experts, top-2, fenêtre 256, bytes) ;
  * corpus réel `data/corpus_en_val.txt` (2 032 162 o), fenêtres de 128 octets,
    trois tranches DISJOINTES train / dev / test (offsets 0 / 10 000 / 20 000) ;
  * pour chaque jeton et chaque bloc, on collecte l'état d'entrée du routeur
    (sortie de LayerNorm avant FFN, 224 dims), les logits du routeur existant,
    son top-2 (oracle), l'octet courant et la position ;
  * politiques linéaires par bloc (softmax 8 classes, distillation des logits
    du routeur existant), deux jeux de features :
    
… [2232 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '820,940p' tools/a62_routage_appris.py", "description": "Lire fin de mesurer pour structure", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
choix = np.concatenate(choix_blocs, axis=0)
        oracle_concat = np.concatenate([te["O"][:, b, :] for b in range(modele.nb)], axis=0)
        fideles[nom] = fidelite(choix, oracle_concat, k, modele.ne)

    # --- perplexité en boucle fermée sur test (8 séquences × 128) ---
    region_test = slices["region"]["test"]
    ppls: dict[str, dict[str, Any]] = {}
    for nom, pol, k, _desc in regimes_spec:
        r = eval_perplexite(modele, region_test, seq, pol)
        ppls[nom] = r
    ref = ppls["oracle_top2"]["nll"]
    flux_dense = flux_par_jeton(modele.octets_experts_bloc, modele.ne)
    flux_top2 = flux_par_jeton(modele.octets_experts_bloc, 2)
    octets_partages = int(sum(modele.octets_partages_bloc))
    resultats_regimes: dict[str, Any] = {}
    for nom, _pol, k, desc in regimes_spec:
        flux = flux_par_jeton(modele.octets_experts_bloc, k)
        r = ppls[nom]
        d = r["nll"] - ref
        if len(d):
            graine_nom = sum((i + 1) * ord(c) for i, c in enumerate(nom))
            ic = bootstrap_ic(d, n_boot=n_boot, seed=seed + graine_nom % 10_000)
        else:
            ic = {"delta_moyen": 0.0, "ic95_bas": 0.0, "ic95_haut": 0.0}
        resultats_regimes[
… [4560 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json\nd=json.load(open('reports/a6.2-routage-appris.json'))\nprint('keys', list(d.keys()))\nprint('duree', d.get('duree_mesure_s'))\nfor k in ('appris_etat_top1','oracle_top2','oracle_top1'):\n    r=d['resultats'][k]\n    print(k, r['perplexite_test … [341 caractères tronqués]`

  ```
keys ['schema', 'version', 'date', 'ligne', 'titre', 'dispositif', 'resultats', 'controles', 'limites', 'prochaine_action', 'duree_mesure_s', 'fichiers']
duree 22.459
appris_etat_top1 32.2952 4658688 {'exactitude_top1': 0.993, 'recouvrement_top2': 0.4998, 'exactitude_ensemble_top2': None}
oracle_top2 35.987 9317376 {'exactitude_top1': 1.0, 'recouvrement_top2': 1.0, 'exactitude_ensemble_top2': 1.0}
oracle_top1 32.3924 4658688 {'exactitude_top1': 1.0, 'recouvrement_top2': 0.5, 'exactitude_ensemble_top2': None}
flux {'formule': 'flux(k) = k * somme_blocs( octets_propres_expert(bloc) ) ; octets_propres_expert(bloc) = (gate.weight + gate.bias + up.weight + up.bias + down.weight) / n_experts (dérivé du manifeste DRVM)', 'octets_experts_par_bloc': [776448, 776448, 776448, 776448, 776448, 776448], 'octets_propres_expert_total': 4658688, 'octets_partages_par_jeton': 48576, 'flux_dense_par_jeton': 37269504, 'flux_top2_par_jeton': 9317376, 'flux_top1_par_jeton': 4658688, 'note': 'octets experts routés uniquement ; routeur, down.bias et activations sont hors flux routé'}
cfg modele {'chemin': 'work/n2h/base-propre.drvm', 'octets_fichier': 47278428, 'n_blocks': 6, 'n_experts': 8, 'top_k_oracle'
… [98 caractères tronqués]
  ```

- **bash** `{"command": "nvidia-smi --query-gpu=name,memory.used,memory.total --format=csv,noheader 2>&1 | head -2; ls work/ | head; echo ---; ls tools/tests/ | head -20", "description": "Vérifier GPU et répertoires work/tests", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
Quadro RTX 5000, 1057 MiB, 16384 MiB
Quadro RTX 5000, 2 MiB, 16384 MiB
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
---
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
test_a62_routage_appris.py
test_banc_palier1_v4.py
test_banc_performance.py
test_compteur_flux_hc.py
  ```

- **bash** `{"command": "sed -n '100,220p' tools/tests/test_a62_routage_appris.py", "description": "Lire suite tests A6.2 existants", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
self.assertLess(accp, 0.45)
        self.assertGreater(acc - accp, 0.25)

    def test_fidelite_top2(self) -> None:
        oracle = np.array([[0, 1], [2, 3], [4, 5], [6, 7]])
        choix = np.array([[0, 1], [3, 2], [4, 0], [7, 6]])
        f = a62.fidelite(choix, oracle, 2, 8)
        # top-1 : lignes 0 et 2 justes (0->0, 4->4) = 2/4
        self.assertEqual(f["exactitude_top1"], 0.5)
        # recouvrement : 1, 1, 0.5, 1 -> 0.875
        self.assertEqual(f["recouvrement_top2"], 0.875)
        # égalité d'ensemble top-2 : lignes 0, 1 et 3 = 3/4
        self.assertEqual(f["exactitude_ensemble_top2"], 0.75)
        f1 = a62.fidelite(choix[:, :1], oracle, 1, 8)
        self.assertIsNone(f1["exactitude_ensemble_top2"])
        self.assertEqual(f1["exactitude_top1"], 0.5)
        # un seul expert, toujours dans le top-2 oracle -> 1/2 de recouvrement
        self.assertEqual(f1["recouvrement_top2"], 0.5)


class TestSplitsEtRefus(unittest.TestCase):
    def test_splits_disjoints_et_fuite(self) -> None:
        corpus = bytes((i * 37) % 256 for i in range(30_000))
        slices = a62.decouper_slices(corpus, 512, 256, 256, offsets=(0, 10_000, 20_000))
        self.assertEqual(slices["f
… [4975 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture de l'outil de quantification et de flux quantifié

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_flux_quant.py", "content": "#!/usr/bin/env python3\n\"\"\"a62_flux_quant.py — A6.2 : payload d'experts quantifié (f16 / int8 / int2).\n\nQuestion : sur le petit MoE local `work/n2h/base-propre.drvm` (11,8 M paramètres,\n6 blocs … [46511 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_flux_quant.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "~/gpu-env/bin/python -c \"import sys; print(sys.version)\"; ~/gpu-env/bin/python -m py_compile tools/a62_flux_quant.py 2>&1; echo \"rc=$?\"", "description": "Compiler le nouvel outil et vérifier version Python", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
3.13.18 (main, Nov 23 2026, 21:57:18) [GCC]
rc=0
  ```

- **bash** `{"command": "grep -n \"statut\" tools/a62_flux_quant.py | tail -10", "description": "Repérer la f-string imbriquée", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
615:        refus["tenseur_nan"] = {"statut": e.code}
618:        refus["tenseur_inf"] = {"statut": "ACCEPTE"}
620:        refus["tenseur_inf"] = {"statut": e.code}
623:        refus["divisibilite_expert"] = {"statut": "ACCEPTE"}
625:        refus["divisibilite_expert"] = {"statut": e.code}
630:        refus["politique_nan"] = {"statut": "ACCEPTE"}
632:        refus["politique_nan"] = {"statut": e.code}
635:        refus["politique_dimension"] = {"statut": "ACCEPTE"}
637:        refus["politique_dimension"] = {"statut": e.code}
896:        f"  refus : {', '.join(f'{k}={v_['statut']}' for k, v_ in c['refus'].items())} · "
  ```

### 🤖 Assistant

⏵ Lancement de la mesure complète A6.2 flux quantifié

- **bash** `{"command": "mkdir -p work/a62-flux-quant && ~/gpu-env/bin/python tools/a62_flux_quant.py --mesure --json reports/a6.2-flux-quant.json 2>&1 | tee work/a62-flux-quant/mesure.log", "description": "Exécuter la mesure complète quantification/flux", "timeoutMs": 300000, "workdir": "/home/stephane/Data13T … [27 caractères tronqués]`

  ```
=== A6.2 — FLUX D'EXPERTS QUANTIFIÉ (f16 / int8 / int2) ===
  modèle : work/n2h/base-propre.drvm (6 blocs, 8 experts, top-2)
  corpus : data/corpus_en_val.txt · train/dev/test = 2048 / 512 / 1024 jetons · seq=128 · fuite=0 o
  flux f32 : top1 4658688 · top2 9317376 · dense 37269504 o/jeton

  régime                           schéma            k  flux o/jet   ÷top2  ÷dense       PPL   ΔPPL% qual. ÷10/top2 ÷10/dense
  controle_f32_appris_top1         f32               1     4658688    2.00    8.00   32.2952    0.00   oui      non       non
  controle_f32_oracle_top1         f32               1     4658688    2.00    8.00   32.3924    0.30   oui      non       non
  controle_f32_oracle_top2         f32               2     9317376    1.00    4.00    35.987   11.43   non      non       non
  f16_appris_top1                  f16               1     2329344    4.00   16.00   32.2533   -0.13   oui      non       OUI
  int8_par_tenseur_appris_top1     int8_par_tenseur  1     1164792    8.00   32.00   32.0441   -0.78   oui      non       OUI
  int8_par_expert_appris_top1      int8_par_expert   1     1164792    8.00   32.00   32.3426    0.15   oui      non       OUI
  f16_appris_top2         
… [1069 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture des tests unitaires rapides A6.2 flux quantifié

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_a62_flux_quant.py", "content": "\"\"\"Tests rapides (<20 s) de A6.2 — flux d'experts quantifié (f16/int8/int2).\n\nCouvre :\n  * formule d'octets quantifiés (f16, int8 par tenseur/expert, int2, échelles),\n    sur un mod … [18877 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_a62_flux_quant.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nfrom pathlib import Path\np = Path('tools/tests/test_a62_flux_quant.py')\ns = p.read_text(encoding='utf-8')\ns = s.replace('''            if schema == \"f16\":\n                self.assertEqual(stats[\"erreur_rel_max\"], 0.0)  # valeurs ≠ f16 exactes ?\n   … [1213 caractères tronqués]`

  ```
/home/stephane/gpu-env/bin/python: No module named pytest
  ```

- **bash** `{"command": "~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_quant -v 2>&1 | tail -40", "description": "Exécuter les tests avec unittest", "timeoutMs": 180000, "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
test_flux_modele_reel (tools.tests.test_a62_flux_quant.TestFormuleOctets.test_flux_modele_reel) ... ok
test_flux_quantifie_synthetique (tools.tests.test_a62_flux_quant.TestFormuleOctets.test_flux_quantifie_synthetique) ... FAIL
test_octets_tenseur_par_schema (tools.tests.test_a62_flux_quant.TestFormuleOctets.test_octets_tenseur_par_schema) ... ok
test_copie_quantifiee_original_intact (tools.tests.test_a62_flux_quant.TestModeleCopieDeterminismeJson.test_copie_quantifiee_original_intact) ... ok
test_determinisme_entrainement_lineaire (tools.tests.test_a62_flux_quant.TestModeleCopieDeterminismeJson.test_determinisme_entrainement_lineaire) ... ok
test_json_strict_et_refus (tools.tests.test_a62_flux_quant.TestModeleCopieDeterminismeJson.test_json_strict_et_refus) ... ok
test_f16_cast_borne_et_deterministe (tools.tests.test_a62_flux_quant.TestQuantificationTenseur.test_f16_cast_borne_et_deterministe) ... ok
test_int2_grossier_et_refus (tools.tests.test_a62_flux_quant.TestQuantificationTenseur.test_int2_grossier_et_refus) ... ok
test_int8_par_expert_axes_et_erreur (tools.tests.test_a62_flux_quant.TestQuantificationTenseur.test_int8_par_expert_axes_et_erreur) ... FAIL
test_int8_sym_par_ten
… [1503 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nfrom pathlib import Path\np = Path('tools/tests/test_a62_flux_quant.py')\ns = p.read_text(encoding='utf-8')\ns = s.replace('''        params_bloc = m.octets_experts_bloc[0] // 4\n        self.assertEqual(fq.parametres_experts_par_bloc(m), [params_bloc] * n … [1028 caractères tronqués]`

  ```
test_cli_mesure_bornee_tmpdir (tools.tests.test_a62_flux_quant.TestCliMesure.test_cli_mesure_bornee_tmpdir) ... ok
test_flux_modele_reel (tools.tests.test_a62_flux_quant.TestFormuleOctets.test_flux_modele_reel) ... ok
test_flux_quantifie_synthetique (tools.tests.test_a62_flux_quant.TestFormuleOctets.test_flux_quantifie_synthetique) ... ok
test_octets_tenseur_par_schema (tools.tests.test_a62_flux_quant.TestFormuleOctets.test_octets_tenseur_par_schema) ... ok
test_copie_quantifiee_original_intact (tools.tests.test_a62_flux_quant.TestModeleCopieDeterminismeJson.test_copie_quantifiee_original_intact) ... ok
test_determinisme_entrainement_lineaire (tools.tests.test_a62_flux_quant.TestModeleCopieDeterminismeJson.test_determinisme_entrainement_lineaire) ... ok
test_json_strict_et_refus (tools.tests.test_a62_flux_quant.TestModeleCopieDeterminismeJson.test_json_strict_et_refus) ... ok
test_f16_cast_borne_et_deterministe (tools.tests.test_a62_flux_quant.TestQuantificationTenseur.test_f16_cast_borne_et_deterministe) ... ok
test_int2_grossier_et_refus (tools.tests.test_a62_flux_quant.TestQuantificationTenseur.test_int2_grossier_et_refus) ... ok
test_int8_par_expert_axes_et_erreur (tools.tests.
… [307 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json, pathlib\np = pathlib.Path('reports/a6.2-flux-quant.json')\nt = p.read_text(encoding='utf-8')\nprint('octets', len(t), 'NaN' in t, 'Infinity' in t)\nd = json.loads(t)\nprint('keys', list(d.keys()))\nprint('titre', d['titre'])\nv = d['verdict']\ … [854 caractères tronqués]`

  ```
octets 29402 False False
keys ['schema', 'version', 'date', 'ligne', 'titre', 'dispositif', 'resultats', 'verdict', 'controles', 'limites', 'prochaine_action', 'duree_mesure_s', 'fichiers']
titre A6.2 — payload d'experts quantifié (f16/int8/int2) sur le petit MoE local : porte ÷10 vs top-2 NON ATTEINTE
V reference_qualite = controle_f32_appris_top1
V perplexite_reference_f32 = 32.2952
V seuil_qualite_ecart_relatif_ppl = 0.01
V seuil_reduction_div10 = 10.0
V reference_cout_top2_f32_par_jeton = 9317376
V reference_cout_dense_f32_par_jeton = 37269504
V meilleur_regime_qualite_egale = int8_par_tenseur_appris_top1
V meilleur_schema = int8_par_tenseur
V meilleur_k = 1
V meilleur_ppl_test = 32.0441
V meilleur_flux_par_jeton = 1164792
V meilleur_reduction_vs_top2_f32 = 7.9992
V meilleur_reduction_vs_dense_f32 = 31.9967
V porte_div10_atteinte_vs_top2_f32 = False
V porte_div10_atteinte_vs_dense_f32 = True
V bits_max_pour_div10_vs_top2_a_k1 = 6.4
V note = ÷10 vs routeur existant top-2 f32 : NON ATTEINT ; ÷10 vs dense f32 : ATTEINT. À k=1, diviser le flux top-2 f32 par 10 exige <= 6.4 bits/paramètre (hors échelles) ; int8 donne ~÷8, f16 ~÷4.
--- resultats
controle_f32_appris_top1 PPL 32.2952 f
… [3914 caractères tronqués]
  ```

- **bash** `{"command": "git status --short -- tools/a62_flux_quant.py tools/tests/test_a62_flux_quant.py reports/rapport-a6.2-flux-quant.md reports/a6.2-flux-quant.json work/a62-flux-quant 2>&1; echo \"---\"; wc -l tools/a62_flux_quant.py tools/tests/test_a62_flux_quant.py reports/a6.2-flux-quant.json", "descr … [109 caractères tronqués]`

  ```
?? reports/a6.2-flux-quant.json
?? tools/a62_flux_quant.py
?? tools/tests/test_a62_flux_quant.py
---
  939 tools/a62_flux_quant.py
  347 tools/tests/test_a62_flux_quant.py
  931 reports/a6.2-flux-quant.json
 2217 total
  ```

### 🤖 Assistant

⏵ Rédaction du rapport A6.2 flux quantifié

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-flux-quant.md", "content": "# A6.2 — flux d'experts quantifié (f16/int8/int2) : ÷8 vs top-2 (non ÷10), ÷32 vs dense (÷10 atteint)\n- **Chiffre** : int8 symétrique par tenseur à k=1, PPL test **32,0441** (référence f3 … [10797 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-flux-quant.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nfrom pathlib import Path\np = Path('reports/rapport-a6.2-flux-quant.md')\ns = p.read_text(encoding='utf-8')\ns = s.replace(\"- Le gain théorique maximal vs top-2 à k=1 avec b bits/paramètre est 8/b × 8 = 64/b (soit 8\\n  pour b=8, 4 pour b=16) ; les échell … [620 caractères tronqués]`

  ```
# A6.2 — flux d'experts quantifié (f16/int8/int2) : ÷8 vs top-2 (non ÷10), ÷32 vs dense (÷10 atteint)
- **Chiffre** : int8 symétrique par tenseur à k=1, PPL test **32,0441** (référence f32 apprise top-1 **32,2952**, ΔNLL −0,00781 [IC95 −0,01947 ; +0,00283]), flux **1 164 792 o/jeton** = **÷7,9992** vs top-2 f32 (**9 317 376**) et **÷31,9967** vs dense f32 (**37 269 504**). **La porte « qualité égale, coût ÷10 » vs le routeur existant top-2 n'est PAS atteinte** ; elle l'est vs dense.
- **Chiffre (f16)** : k=1, PPL test **32,2533** (ΔNLL −0,00130 [−0,00535 ; +0,00209]), flux **2 329 344 o/jeton** = **÷4** vs top-2, **÷16** vs dense.
- **Mesure** : `~/gpu-env/bin/python tools/a62_flux_quant.py --mesure --json reports/a6.2-flux-quant.json` → 15,281 s, JSON strict sans NaN/Inf ; 11 tests verts : `~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_quant -v` (7,019 s).
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M paramètres, 6 blocs, 8 experts, top-2), corpus `data/corpus_en_val.txt`, tranches disjointes 0/2048, 10000/512, 20000/1024, seq 128, politique `etat` apprise top-1, PPL test en boucle fermée sur copie du modèle (30 tenseurs d'experts quantifiés ; routeur et `dow
… [3370 caractères tronqués]
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "A6.2 flux quantifié terminé (outil créé, mesuré, testé, rapport + JSON écrits, aucun commit, aucun fichier existant modifié).\n\nVerdict : la porte « qualité égale, coût ÷10 » n'est PAS atteinte contre le routeur existant top-2 f32 ; e … [1663 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — porte « qualité égale, coût ÷10 » NON atteinte vs routeur top-2 f32 ; ATTEINTE vs dense f32 ; int8/tenseur k=1 PPL 32,0441 (réf. 32,2952), flux 1 164 792 o/jeton = ÷7,9992 vs top-2 (9 317 376) et ÷31,9967 vs dense (37 269 504) ; f16 k=1 PPL 32,2533, flux 2 329 344 = ÷4 vs top-2, ÷16 vs dense.
2. fichiers — tools/a62_flux_quant.py, tools/tests/test_a62_flux_quant.py, reports/rapport-a6.2-flux-quant.md, reports/a6.2-flux-quant.json, work/a62-flux-quant/mesure.log.
3. mesure — `~/gpu-env/bin/python tools/a62_flux_quant.py --mesure --json reports/a6.2-flux-quant.json` → 15,281 s ; référence f32 exacte (PPL 32,2952, oracle top-2 35,987, flux 4 658 688/9 317 376/37 269 504, fidélité 0,9930) ; tests `~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_quant -v` → 11/11 OK en 7,0 s.
4. contrôle négatif — int2 k=1 PPL 57,8537 (÷31,99 vs top-2 mais qualité effondrée), poids aléatoires dégradés PPL 62,6681, déterminisme écart 0, modèle original intact bit-à-bit, refus nommés SCHEME_INCONNU/VALEUR_NON_FINIE/DIVISIBILITE_EXPERT/REFUS_NAN/REFUS_DIMENSION, JSON strict rejette NaN/Inf.
5. ce qui pourrait le rendre faux — un seul corpus, une seule graine, 1 024 jetons de test ; politique entraînée sur f32 évaluée en boucle fermée sur modèle quantifié ; quantification post-entraînement sans calibration ni réentraînement ; flux = compte d'octets sans mesure matérielle ; format ≤6,4 bits/paramètre ou routage k<1 par bloc changerait le verdict coût.
6. limites — non testé : modèle 11,8 M seulement, un corpus, 1 024 jetons de test, pas de run 30B, pas de latence/bande passante réelle, int2 contrôle seulement, une graine, échelles comptées 4 o/échelle.
7. prochaine action — mesurer int6/int4 groupés avec calibration ou réentraînement, ou réduire k par bloc/partager le payload, pour viser ÷10 vs top-2 f32 ; sinon acter que la quantification f16/int8 seule ne l'atteint pas.
8. diff d'état — A6.2 flux quantifié : f16 k=1 PPL 32,2533 ÷4 vs top-2 ; int8 k=1 PPL 32,0441 flux 1 164 792 o/jeton ÷8 vs top-2, ÷32 vs dense ; porte ÷10 non atteinte vs top-2, atteinte vs dense ; contrôles et tests verts.
9. commit — aucun
10. blocage — aucun

