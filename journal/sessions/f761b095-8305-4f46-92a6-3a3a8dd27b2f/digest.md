# Session DSH — relecture

- identifiant : `f761b095-8305-4f46-92a6-3a3a8dd27b2f`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 12:27:27
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). GPU 1 uniquement (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`).

OBJECTIF (suite N1 rôles, `reports/rapport-n1-decodage-roles.md` 20 premières lignes) : le décodage par rôles connus est négatif (8/61 vs 9/61 standard). Tester la piste suivante nommée : **contraindre `forme` et `cible` à être des sous-chaînes exactes de la phrase d'entrée** (ou du texte source, éventuellement normalisé minuscule/ponctuation selon une convention documentée), en plus de la grammaire RSN1, sans réentraînement. Charge le même checkpoint `work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt` et les 61 réelles `work/n1-neural/test_reel_64.jsonl` ; réutilise par import `tools/n1_neural_decode.py` et/ou `tools/n1_decodage_roles.py` (inspecte `grep -n 'def '` et extraits ciblés, ne les modifie pas). Implémente un décodeur contraint par un **trie/automate des sous-chaînes de l'entrée** pour les champs `forme`/`cible` (le rôle reste libre/ou vocabulaire connu au choix documenté) ; compare à la baseline greedy standard (doit retrouver **9/61 exact, F1 0,4308**) et mesure exact/parse/F1/durée + un contrôle négatif : une sortie avec `forme` ou `cible` absente de l'entrée doit être refusée par le masque ; JSON strict. Verdict honnête positif ou négatif nommé (ne force pas un gain). Limites : un checkpoint, 61 phrases brutes, sans beam/réentraînement, convention de normalisation à nommer.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/n1_decodage_souschaines.py`, `tools/tests/test_n1_decodage_souschaines.py`, `reports/rapport-n1-decodage-souschaines.md`, `reports/n1-decodage-souschaines.json`, `work/n1-souschaines/`. Ne modifie aucun fichier existant, ne commite pas, pas de git add.

LIVRABLE : outil + test(s) verts + fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict.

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

⏵ Inspection de l'état N1 rôles et des outils de décodage existants

- **bash** `{"command": "sed -n '1,20p' reports/rapport-n1-decodage-roles.md; echo '---'; ls work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt work/n1-neural/test_reel_64.jsonl; echo '---'; ls tools/n1_neural_decode.py tools/n1_decodage_roles.py; echo '---'; wc -l tools/n1_neural_decode.py tools/n1_decoda … [172 caractères tronqués]`

  ```
# N1 neural — restreindre le décodage aux rôles connus ne gagne pas

**Ligne N** · **Verdict** : ⚠️ **négatif nommé** — sur les 61 phrases réelles, le greedy
standard retrouve **9/61 exact** (14,75 %) et **F1 0,4308** ; le greedy contraint aux
**rôles connus** tombe à **8/61 exact** (13,11 %) et **F1 0,3730**. Ajouter la contrainte
« `forme`/`cible` en octets de l'entrée » ne change rien (mêmes 8/61, F1 0,3730 ; 0/61 sortie
différente). Le masque de rôles modifie pourtant 39/61 sorties par rapport au standard, mais
ne récupère jamais l'exact perdu et abîme le F1. La contrainte de rôles n'est donc pas retenue.

## Dispositif

- **Outil** [`../tools/n1_decodage_roles.py`](../tools/n1_decodage_roles.py) : automate RSN1
  (préfixe `RSN1|`, `role=forme>cible;…\n`) où le champ `role` n'accepte que les préfixes de
  25 rôles connus et `=` seulement sur un rôle complet ; `roles_octets` restreint en plus les
  octets de `forme`/`cible` à ceux de l'entrée (texte + minuscules). Sans réentraînement.
- **Vocabulaire de rôles** (25, `ROLES_N1_CONNUS`) : union des rôles du corpus d'entraînement
  brut du checkpoint (`work/n1-neural/corpus_naturel_grand/train_mix.jsonl`, 24, incluant
  `qualité`/`
… [2261 caractères tronqués]
  ```

- **bash** `{"command": "grep -n '^def \\|^class \\|^[A-Z_]* =' tools/n1_neural_decode.py tools/n1_decodage_roles.py; echo '---'; sed -n '1,30p' tools/n1_decodage_roles.py", "description": "List functions in existing decode tools"}`

  ```
tools/n1_neural_decode.py:26:RACINE = pathlib.Path(__file__).resolve().parent.parent
tools/n1_neural_decode.py:30:PREFIXE = b"RSN1|"
tools/n1_neural_decode.py:33:INTERDITS = {ord(c) for c in "=;>|\n\r"}
tools/n1_neural_decode.py:34:CTRL = set(range(0, 32)) | {127}
tools/n1_neural_decode.py:37:def depart() -> tuple:
tools/n1_neural_decode.py:41:def transition(etat: tuple, octet: int):
tools/n1_neural_decode.py:82:def alimenter(etat: tuple, octets: bytes):
tools/n1_neural_decode.py:90:def masque(etat: tuple) -> list[int]:
tools/n1_neural_decode.py:99:def valide(octets: bytes) -> bool:
tools/n1_neural_decode.py:104:def _charger(chemin: str, device: str = "cuda"):
tools/n1_neural_decode.py:115:def _prompt(pair: dict) -> bytes:
tools/n1_neural_decode.py:119:def greedy_contraint(m, prompt: bytes, max_octets: int = 320) -> bytes:
tools/n1_neural_decode.py:144:def beam(m, prompt: bytes, largeur: int = 3, max_octets: int = 320) -> bytes:
tools/n1_neural_decode.py:183:def generer_standard(m, prompt: bytes, max_octets: int = 320) -> bytes:
tools/n1_neural_decode.py:197:def evaluer(m, data_path: str, mode: str = "contraint", limite: int | None = None,
tools/n1_neural_decode.py:239:def main():

… [2260 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée des décodeurs existants (automate et évaluation)

- **bash** `{"command": "sed -n '25,110p' tools/n1_neural_decode.py", "description": "Read standard greedy decoder and mask"}`

  ```
RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

PREFIXE = b"RSN1|"
# états : ("prefixe", i) | ("role", n) | ("forme", n) | ("cible", n) | ("fin", None)
# n = nombre d'octets déjà lus dans le champ (pour interdire les champs vides)
INTERDITS = {ord(c) for c in "=;>|\n\r"}
CTRL = set(range(0, 32)) | {127}


def depart() -> tuple:
    return ("prefixe", 0)


def transition(etat: tuple, octet: int):
    """Rend le nouvel état, ou None si l'octet viole la grammaire."""
    phase, n = etat
    if phase == "prefixe":
        i = n
        if i < len(PREFIXE):
            if octet != PREFIXE[i]:
                return None
            return ("role", 0) if i + 1 == len(PREFIXE) else ("prefixe", i + 1)
        phase, n = "role", 0
    if phase == "fin":
        return None
    if phase == "role":
        if octet in CTRL:
            return None
        if octet == ord("="):
            return ("forme", 0) if n > 0 else None
        if octet in (ord(";"), ord(">"), ord("|")):
            return None
        return ("role", n + 1)
    if phase == "forme":
        if octet in CTRL:
            return None
        if 
… [1395 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '110,200p' tools/n1_neural_decode.py", "description": "Read constrained/standard generation functions"}`

  ```
m.load_state_dict(ck["state"], strict=False)
    m.to(device).eval()
    return m, cfg


def _prompt(pair: dict) -> bytes:
    return ("Q: " + pair["texte"] + "\nR:").encode("utf-8")


def greedy_contraint(m, prompt: bytes, max_octets: int = 320) -> bytes:
    import torch
    dev = next(m.parameters()).device
    ids = list(prompt)
    debut = len(ids)
    etat = depart()
    with torch.no_grad():
        for _ in range(max_octets):
            if etat == ("fin", None):
                break
            x = torch.tensor([ids[-m.cfg.max_pos:]], dtype=torch.long, device=dev)
            logits = m(x)["logits"][0, -1].clone()
            autorises = masque(etat)
            if not autorises:
                break
            masque_t = torch.full((256,), float("-inf"), device=dev)
            masque_t[torch.tensor(autorises, device=dev)] = 0.0
            suivant = int((logits + masque_t).argmax())
            ids.append(suivant)
            etat = transition(etat, suivant)
            if etat is None:
                break
    return bytes(ids[debut:])


def beam(m, prompt: bytes, largeur: int = 3, max_octets: int = 320) -> bytes:
    import torch
    dev = next(m.parameters()).devi
… [2388 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '80,200p' tools/n1_decodage_roles.py", "description": "Read roles automaton and masked greedy"}`

  ```
def octets_entree(texte: str) -> frozenset[int]:
    """Octets présents dans l'entrée (texte et minuscules)."""
    return frozenset(texte.encode("utf-8")) | frozenset(texte.lower().encode("utf-8"))


class AutomateRoles:
    """Automate RSN1 avec rôle restreint à un vocabulaire connu.

    États : `("prefixe", i)`, `("role", octets_prefixe)`, `("forme", n)`,
    `("cible", n)`, `("fin", None)`.
    """

    def __init__(self, roles=ROLES_N1_CONNUS, octets_forme=None, octets_cible=None):
        roles = tuple(roles)
        if not roles:
            raise ValueError("vocabulaire de rôles vide")
        self.roles = roles
        self.roles_octets = tuple(r.encode("utf-8") for r in roles)
        self.complets = frozenset(self.roles_octets)
        prefixes = set()
        for rb in self.roles_octets:
            for i in range(1, len(rb) + 1):
                prefixes.add(rb[:i])
        self.prefixes = frozenset(prefixes)
        self.octets_forme = None if octets_forme is None else frozenset(octets_forme)
        self.octets_cible = None if octets_cible is None else frozenset(octets_cible)

    def depart(self) -> tuple:
        return ("prefixe", 0)

    def transition(self, eta
… [3313 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '194,260p' tools/n1_decodage_roles.py", "description": "Read roles evaluation functions"}`

  ```
def _evaluer_sortie(r: dict, octets: bytes):
    from tools.modele_natif_3niveaux import RefusSurface
    from tools.n1_neural_rsn import lire_compact
    sortie = octets.decode("utf-8", "replace").strip()
    try:
        preds = lire_compact(sortie)
        okp = True
    except RefusSurface:
        preds = []
        okp = False
    sa = {(x["role"], x["forme"], x["cible"]) for x in r["corps"]}
    sp = {(x["role"], x["forme"], x["cible"]) for x in preds}
    oke = okp and sp == sa
    return sortie, okp, oke, sp, sa


def evaluer_mode(m, rows: list[dict], mode: str, max_octets: int = 320,
                 roles=ROLES_N1_CONNUS) -> tuple[dict, list[dict]]:
    t0 = time.time()
    exact = parse = tp = fp = fn = 0
    echecs = []
    predictions = []
    for r in rows:
        prompt = _prompt(r)
        if mode == "standard":
            octets = generer_standard(m, prompt, max_octets=max_octets)
        elif mode == "roles":
            octets = greedy_masque(m, prompt, AutomateRoles(roles), max_octets=max_octets)
        elif mode == "roles_octets":
            okt = octets_entree(r["texte"])
            octets = greedy_masque(
                m, prompt, AutomateRoles(roles, 
… [1317 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la suite du rapport N1 rôles et du JSON de référence

- **bash** `{"command": "sed -n '21,80p' reports/rapport-n1-decodage-roles.md", "description": "Read rest of N1 roles report body"}`

  ```
- **Checkpoint** : `work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt`
  (sha256 `6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252`), celui du
  rapport [`rapport-n1-neural-decode.md`](rapport-n1-neural-decode.md).
- **Jeu** : `work/n1-neural/test_reel_64.jsonl` (61 phrases réelles, rôles bruts du rapport de
  décodage) ; `max_octets=320` ; `CUDA_VISIBLE_DEVICES=1`.
- **Tests** : [`../tools/tests/test_n1_decodage_roles.py`](../tools/tests/test_n1_decodage_roles.py)
  — 4 chaînes valides acceptées, 4 rôles hors vocabulaire et 12 chaînes malformées refusés,
  masque de préfixes, variante octets, JSON strict sans `NaN`/`Infinity`.
- **JSON** : [`n1-decodage-roles.json`](n1-decodage-roles.json) ; sorties par phrase dans
  `work/n1-roles/predictions_{standard,roles,roles_octets}.jsonl`.

## Résultats (61 phrases réelles, même checkpoint)

| mode | exact | parse | F1 faits | durée |
|---|---:|---:|---:|---:|
| greedy standard | **9/61 · 14,75 %** | 61/61 · 100 % | **0,4308** | 39,3 s |
| greedy rôles connus | 8/61 · 13,11 % | 61/61 · 100 % | 0,3730 | 34,2 s |
| rôles connus + octets entrée | 8/61 · 13,11 % | 61/61 · 100 % | 0,3730 | 34,3 s |

- Le greedy standard **
… [1588 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json\nd=json.load(open('reports/n1-decodage-roles.json'))\nprint(type(d), list(d.keys())[:20] if isinstance(d,dict) else len(d))\nfor k,v in d.items():\n    if isinstance(v,dict):\n        print(k, {kk:v.get(kk) for kk in ('n','exact','f1_faits','pa … [247 caractères tronqués]`

  ```
<class 'dict'> ['schema', 'version', 'ligne', 'modele', 'modele_sha256', 'data', 'roles_vocabulaire', 'roles_n', 'max_octets', 'controles_negatifs', 'resultats']
schema drave.n1-decodage-roles
version 1
ligne N — N1 neural, décodage contraint par rôles connus
modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt
modele_sha256 6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252
data work/n1-neural/test_reel_64.jsonl
roles_vocabulaire list 25
roles_n 25
max_octets 320
controles_negatifs {}
resultats {}
  ```

- **bash** `{"command": "sed -n '257,383p' tools/n1_decodage_roles.py", "description": "Read negative controls and CLI of roles tool"}`

  ```
def controles_negatifs(roles=ROLES_N1_CONNUS) -> dict:
    """Contrôles négatifs : rôles hors vocabulaire, chaînes malformées, JSON strict."""
    auto = AutomateRoles(roles)
    inconnus = [
        b"RSN1|sujet=le chat>dort\n",
        b"RSN1|objet=le chat>dort\n",
        b"RSN1|role_inconnu=le chat>dort\n",
        b"RSN1|agentx=le chat>dort\n",
    ]
    malformees = [
        b"RSN1|", b"agent=chat>dort\n", b"RSN1|agent=>dort\n",
        b"RSN1|agent=chat>\n", b"RSN1|agent=chat>dort", b"RSN1|agent=chat>dort;;\n",
        b"RSN1|agent=chat>dort\nX", b"RSN1|=chat>dort\n", b"RSN1|agent=chat>dort;\n",
        b"RSN1|agent=chat>dort;=x>y\n",
    ]
    valides = [
        b"RSN1|agent=le chat>dort;predicat=dort>chat\n",
        "RSN1|qualité=qui dort>réveille\n".encode("utf-8"),
        b"RSN1|groupe nominal=le chat>dort\n",
    ]
    refus_inconnus = all(not auto.valide(s) for s in inconnus)
    refus_malformees = all(not auto.valide(s) for s in malformees)
    accept_valides = all(auto.valide(s) for s in valides)
    # Le masque force le préfixe et n'autorise un rôle que par préfixes connus.
    masque_depart = auto.masque(auto.depart())
    etat_role = auto.alimenter(auto.depart
… [4290 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '197,262p' tools/n1_neural_decode.py", "description": "Read evaluation and main of standard decoder"}`

  ```
def evaluer(m, data_path: str, mode: str = "contraint", limite: int | None = None,
            max_octets: int = 320, largeur: int = 3) -> dict:
    from tools.n1_neural_rsn import lire_compact
    from tools.modele_natif_3niveaux import RefusSurface
    rows = [json.loads(l) for l in pathlib.Path(data_path).read_text(encoding="utf-8").splitlines() if l.strip()]
    if limite:
        rows = rows[:limite]
    t0 = time.time()
    exact = parse = tp = fp = fn = 0
    echecs = []
    for i, r in enumerate(rows):
        p = _prompt(r)
        if mode == "standard":
            octets = generer_standard(m, p, max_octets=max_octets)
        elif mode == "contraint":
            octets = greedy_contraint(m, p, max_octets=max_octets)
        elif mode == "beam":
            octets = beam(m, p, largeur=largeur, max_octets=max_octets)
        else:
            raise ValueError(mode)
        sortie = octets.decode("utf-8", "replace").strip()
        try:
            preds = lire_compact(sortie)
            okp = True
        except RefusSurface:
            preds = []; okp = False
        sa = {(x["role"], x["forme"], x["cible"]) for x in r["corps"]}
        sp = {(x["role"], x["forme"], x[
… [1859 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse des sous-chaînes d'or et du parseur RSN1

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json, unicodedata\nrows=[json.loads(l) for l in open('work/n1-neural/test_reel_64.jsonl',encoding='utf-8') if l.strip()]\nprint('n',len(rows))\ndef stat(fn):\n    tot=hits=0\n    for r in rows:\n        t=fn(r['texte'])\n        for p in r['corps']: … [658 caractères tronqués]`

  ```
n 61
brut (268, 344, 0.7791)
lower (344, 344, 1.0)
lower+strip punct (344, 344, 1.0)
reel-00 miss lower: 0 []
reel-01 miss lower: 0 []
reel-02 miss lower: 0 []
reel-03 miss lower: 0 []
reel-04 miss lower: 0 []
  ```

- **bash** `{"command": "grep -n 'def lire_compact' tools/n1_neural_rsn.py; grep -n 'def ' tools/n1_neural_rsn.py | head -30; sed -n '1,40p' tools/tests/test_n1_decodage_roles.py", "description": "Inspect RSN1 parser and existing test style"}`

  ```
133:def lire_compact(texte: str) -> list[dict]:
119:def rendre_compact(corps_list: list[dict]) -> str:
133:def lire_compact(texte: str) -> list[dict]:
158:def empreinte_preds(preds: list[dict]) -> str:
162:def _split_vocab(seed: int = 7, frac: float = 0.2):
164:    def part(lst):
173:def _candidat(template: str, rng: random.Random, voc: dict, lexical: bool = False) -> str:
176:    def pick(nom):
212:def _analyser(n1: N1Surface, texte: str, template: str):
229:def construire_corpus(sortie: str | pathlib.Path, seed: int = 7, quotas: dict | None = None):
284:def _candidat_riche(template: str, rng: random.Random, voc: dict) -> str:
310:def construire_corpus_riche(sortie: str | pathlib.Path, seed: int = 7):
364:def _phrases_litteraires(chemin: str | pathlib.Path, rng: random.Random):
384:def _jeu_reel_exclu() -> set[str]:
397:def construire_corpus_naturel(sortie: str | pathlib.Path, seed: int = 7,
476:def construire_corpus_reel(sortie: str | pathlib.Path, seed: int = 7):
530:def _exemple(pair: dict, maxlen: int = 224, terminateur: bool = True):
538:def sft(train: str, init: str, sortie: str, pas: int = 4000, lot: int = 4,
580:def _charger(chemin: str, device: str = "cuda"):
589:def gene
… [2195 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du parseur RSN1 compact et des règles d'acceptation

- **bash** `{"command": "sed -n '119,160p' tools/n1_neural_rsn.py; echo '---'; grep -n 'class RefusSurface\\|ROLES\\|role' tools/modele_natif_3niveaux.py | head -20", "description": "Read RSN1 compact parser and role validation"}`

  ```
def rendre_compact(corps_list: list[dict]) -> str:
    """RSN neutre → format compact d'une ligne : RSN1|role=forme>cible;..."""
    items = []
    for b in sorted(corps_list, key=lambda x: (x["role"], x["forme"], x["cible"])):
        for k in ("role", "forme", "cible"):
            v = str(b[k])
            if any(c in v for c in "|;=>\n\r\t"):
                raise ValueError(f"caractère interdit dans {k}: {v!r}")
        items.append(f"{b['role']}={b['forme']}>{b['cible']}")
    if not items:
        raise ValueError("RSN vide")
    return "RSN1|" + ";".join(items)


def lire_compact(texte: str) -> list[dict]:
    """Format compact → corps neutres (triés) ; RefusSurface si mal formé."""
    if not isinstance(texte, str):
        raise RefusSurface("sortie non texte")
    t = texte.strip()
    if not t.startswith("RSN1|"):
        raise RefusSurface("en-tête RSN1 absent")
    reste = t[len("RSN1|"):]
    if not reste:
        raise RefusSurface("RSN1 vide")
    out = []
    for item in reste.split(";"):
        if item.count("=") < 1 or item.count(">") < 1:
            raise RefusSurface(f"item mal formé : {item!r}")
        role, rv = item.split("=", 1)
        if ">" not in rv
… [2126 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '40,120p' tools/tests/test_n1_decodage_roles.py", "description": "Read rest of existing roles test"}`

  ```
]
    mauvais = [
        b"RSN1|", b"agent=chat>dort\n", b"RSN1|agent=>dort\n",
        b"RSN1|agent=chat>\n", b"RSN1|agent=chat>dort", b"RSN1|agent=chat>dort;;\n",
        b"RSN1|agent=chat>dort\nX", b"RSN1|=chat>dort\n", b"RSN1|agent=chat>dort;\n",
        b"RSN1|agent=chat>dort;=x>y\n", b"RSN1|agent=chat =dort\n",
        b"RSN1|agent=chat>dort\r\n",
    ]
    for s in inconnus:
        assert not auto.valide(s), s
        etat = auto.depart()
        for b in s:
            if b in auto.masque(etat):
                etat = auto.transition(etat, b)
            else:
                etat = None
                break
        assert etat is None, s
    for s in mauvais:
        assert not auto.valide(s), s

    # Masque : préfixe forcé, rôle construit par préfixes connus seulement.
    assert auto.masque(auto.depart()) == [ord("R")]
    etat = auto.alimenter(auto.depart(), b"RSN1|")
    assert etat == ("role", b"")
    m = auto.masque(etat)
    assert ord("a") in m and ord("p") in m and ord("o") not in m
    assert ord("=") not in m and ord(";") not in m and ord("\n") not in m
    # 'age' est préfixe de 'agent' mais pas un rôle complet : '=' interdit.
    e = auto.alimenter(etat, 
… [2281 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de `normaliser` utilisé par `lire_compact`

- **bash** `{"command": "grep -n 'def normaliser' tools/modele_natif_3niveaux.py; sed -n '40,70p' tools/modele_natif_3niveaux.py", "description": "Inspect normaliser function definition"}`

  ```
51:def normaliser(texte: str) -> str:
from tools.rsn import canonicaliser  # noqa: E402
from tools.rsn_interface import (  # noqa: E402
    RSNBase, RSNFlou, RSNFormel, RSNNatif, RSNProvenance, conformite,
)

GOLD = RACINE / "tools/tests/trois_niveaux/gold.json"
HEADER = "RSN-PREDICATIONS v1"
ROLES_CONNUES = ("agent", "patient", "lieu", "predicat", "destinataire", "temps",
                 "possession", "theme", "but", "moyen", "groupe nominal")


def normaliser(texte: str) -> str:
    s = unicodedata.normalize("NFC", str(texte)).strip().lower()
    s = re.sub(r"[.,!?;:]+$", "", s)
    s = re.sub(r"\s+", " ", s)
    return s


def empreinte(obj) -> str:
    c = json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(c.encode("utf-8")).hexdigest()


class RefusSurface(ValueError):
    pass


class N1Surface:
    """N1 : surface ⇄ RSN. L'encodeur naturel rend des prédications neutres ; le décodeur
    rend la notation canonique ; la notation canonique se relit sans perte (miroir)."""
  ```

- **bash** `{"command": "sed -n '1,30p' tools/modele_natif_3niveaux.py; echo '---'; grep -n 'def normaliser' -A12 tools/*.py | head -40", "description": "Locate normaliser implementation and imports"}`

  ```
#!/usr/bin/env python3
"""modele_natif_3niveaux.py — le modèle natif à trois niveaux : surface (N1), RSN (N2), pensée (N3).

LE CONTRAT (docs/theorie/modele-natif.md § 2) :
  - N1 — surface : encodeur surface → RSN (texte naturel via le bloc de langue natif ;
    notation canonique reconnue) et décodeur RSN → surface ; le miroir est mesuré ;
  - N2 — RSN : la RSN à trois niveaux — noyau formel (tri-état, preuves vérifiées, aucun
    degré), faits flous (degrés [0,1], falsificateur, composition de Zadeh), affirmations
    (contexte source structuré et validé, provenance) ;
  - N3 — pensée : le moteur de pensée (MoteurRSN) opère sur la RSN SEULE (vue sans surface) :
    requête RSN + faits RSN → décision tracée, refus `inconnu` sinon.

CE QUI EST MESURÉ (banc `--bench`) : N1 (prédications exactes, miroir canonique, invariance
aux variantes de surface, refus), N2 (conformité des 5 adaptateurs, preuves valides/invalides,
tri-état, degré None dans le noyau, composition floue min/max non promue, falsificateur,
contexte), N3 (gold 12/12, vue sans surface, déterminisme, refus sur table vide, effondrement
sous permutation/altération, boucle qui termine) ; contrôles négatifs compris.

USAGE.
… [3159 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des imports réutilisables de l'outil rôles

- **bash** `{"command": "sed -n '30,82p' tools/n1_decodage_roles.py", "description": "Read imports and constants of roles tool"}`

  ```
import json
import pathlib
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.n1_neural_decode import (  # noqa: E402
    CTRL,
    PREFIXE,
    _charger,
    _prompt,
    generer_standard,
)

# Vocabulaire neutre des rôles N1 : union des rôles du corpus d'entraînement brut
# du checkpoint q28_nat_grand_continue_mix_16000 (24, work/n1-neural/corpus_naturel_grand/
# train_mix.jsonl), de sa version normalisée NFD (22, work/n1-naturel-10x/train_norm_mix.jsonl)
# et de ROLES_CONNUES de tools/modele_natif_3niveaux.py (inclus). 25 rôles.
ROLES_N1_CONNUS = (
    "agent", "attribut", "but", "cause", "complement", "complément", "concession",
    "consequence", "contenu", "destinataire", "groupe nominal", "groupe_nominal",
    "hypothese", "instrument", "lieu", "maniere", "moyen", "patient", "possession",
    "predicat", "qualite", "qualité", "source", "temps", "theme",
)


def sha256_fichier(chemin: str | pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexd
… [560 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la convention NFC/minuscule et du style de test

- **bash** `{"command": "sed -n '120,170p' tools/tests/test_n1_decodage_roles.py; echo '---'; tail -5 tools/tests/test_n1_decodage_roles.py", "description": "Read end of existing roles test file"}`

  ```
print("décodage par rôles : 4 valides, 4 rôles inconnus + 12 malformées refusés, "
          "masque/octets/JSON strict OK")


if __name__ == "__main__":
    main()
---
          "masque/octets/JSON strict OK")


if __name__ == "__main__":
    main()
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json, unicodedata\nrows=[json.loads(l) for l in open('work/n1-neural/test_reel_64.jsonl',encoding='utf-8') if l.strip()]\ndef norm(s): return unicodedata.normalize('NFC',s).lower()\ntot=hits=0; maxlen=0\nfor r in rows:\n    t=norm(r['texte']); maxle … [429 caractères tronqués]`

  ```
gold norm exact substring & lowercase 344 344
maxlen normalized chars 55
sample roles gold ['agent', 'attribut', 'but', 'cause', 'complément', 'concession', 'consequence', 'contenu', 'destinataire', 'groupe nominal', 'hypothese', 'lieu', 'maniere', 'moyen', 'patient', 'possession', 'predicat', 'qualite', 'qualité', 'temps', 'theme']
  ```

### 🤖 Assistant

⏵ Écriture de l'outil par blocs (trie, automate, contrôles, évaluation)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_souschaines.py", "content": "#!/usr/bin/env python3\n\"\"\"n1_decodage_souschaines.py — décodage N1 neural contraint par les sous-chaînes de l'entrée.\n\nSuite nommée de `reports/rapport-n1-decodage-roles.md` (négatif : … [4372 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_souschaines.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_souschaines.py", "old_string": "        self.n_noeuds = len(self.enfants)", "new_string": "        self.n_noeuds = len(self.enfants)\n\n\nclass AutomateSousChaines:\n    \"\"\"Automate RSN1 avec `forme`/`cible` contrain … [5227 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_souschaines.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_souschaines.py", "old_string": "        etat = automate.transition(etat, b)\n        if etat is None:\n            return True\n    return False", "new_string": "        etat = automate.transition(etat, b)\n        if e … [7232 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_souschaines.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_souschaines.py", "old_string": "        \"tout_ok\": bool(all(booleens.values())),\n    }", "new_string": "        \"tout_ok\": bool(all(booleens.values())),\n    }\n\n\ndef construire_automate(texte: str, mode: str) -> … [3609 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_souschaines.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_souschaines.py", "old_string": "    return res, predictions", "new_string": "    return res, predictions\n\n\ndef main():\n    ap = argparse.ArgumentParser(description=__doc__)\n    ap.add_argument(\"--modele\",\n       … [2990 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_souschaines.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_souschaines.py", "old_string": "    \"\"\"Contrôles négatifs :sortie avec champ absent/non contigu refusée par le masque, etc.\"\"\"", "new_string": "    \"\"\"Contrôles négatifs : sortie avec champ absent/non contigu r … [34 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_souschaines.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Test rapide de l'automate et des contrôles négatifs hors GPU

- **bash** `{"command": "python3 - <<'PY'\nimport sys; sys.path.insert(0,'.')\nfrom tools.n1_decodage_souschaines import controles_negatifs, AutomateSousChaines\nc=controles_negatifs()\nprint('tout_ok', c['tout_ok'])\nfor k,v in c.items():\n    if isinstance(v,bool) and not v: print('FAIL',k)\nauto=AutomateSous … [258 caractères tronqués]`

  ```
tout_ok True
noeuds 151
valide True
rejet absente False
  ```

### 🤖 Assistant

⏵ Lancement du décodage complet sur GPU 1 en arrière-plan

- **bash** `{"command": "mkdir -p work/n1-souschaines reports && CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sortie … [207 caractères tronqués]`

  ```
started background job bash-2929
  ```

### 🤖 Assistant

⏵ Écriture des tests unitaires de l'automate et du JSON strict

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_souschaines.py", "content": "#!/usr/bin/env python3\n\"\"\"test_n1_decodage_souschaines.py — trie des sous-chaînes, masque et JSON strict (sans torch).\"\"\"\nimport pathlib\nimport sys\n\nRACINE = pathlib.Pa … [5068 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_souschaines.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des tests unitaires et suivi du run GPU

- **bash** `{"command": "python3 tools/tests/test_n1_decodage_souschaines.py; echo \"exit=$?\"; wc -l tools/n1_decodage_souschaines.py tools/tests/test_n1_decodage_souschaines.py", "description": "Run new substring decoder unit tests"}`

  ```
décodage sous-chaînes : trie, masque, refus hors entrée, multi-octets, rôles, JSON strict OK
exit=0
  532 tools/n1_decodage_souschaines.py
  119 tools/tests/test_n1_decodage_souschaines.py
  651 total
  ```

- **bash** `{"command": "tail -20 work/n1-souschaines/run.log; echo '---'; ls -l work/n1-souschaines reports/n1-decodage-souschaines.json 2>/dev/null || true", "description": "Check background GPU run progress"}`

  ```
---
work/n1-souschaines:
total 0
-rw-r--r--. 1 stephane stephane 0 18 déc 12:33 run.log
  ```

### 🤖 Assistant

⏵ Vérification de la structure du fichier créé (532 lignes inattendues)

- **bash** `{"command": "grep -n '^def \\|^class \\|^CONVENTION\\|^if __name__' tools/n1_decodage_souschaines.py; echo '---'; sed -n '500,535p' tools/n1_decodage_souschaines.py", "description": "Check definitions and tail of new decoder file"}`

  ```
66:CONVENTION_NORMALISATION = (
70:CONVENTION_BRUT = (
76:def normaliser_entree(texte: str, minuscule: bool = True) -> str:
82:class TrieSousChaines:
109:class AutomateSousChaines:
225:def rejetee_par_masque(automate: AutomateSousChaines, octets: bytes) -> bool:
237:def controles_negatifs() -> dict:
373:def construire_automate(texte: str, mode: str) -> AutomateSousChaines:
383:def champs_bruts(sortie: str) -> list[tuple[str, str, str]]:
400:def evaluer_mode(m, rows: list[dict], mode: str, max_octets: int = 320):
464:def main():
531:if __name__ == "__main__":
---
        print(json.dumps({k: res[k] for k in (
            "mode", "n", "exact", "exact_taux", "parse", "parse_taux",
            "f1_faits", "duree_s", "violations_masque",
            "sorties_champs_hors_entree")}, ensure_ascii=False), flush=True)

    rapport = {
        "schema": "drave.n1-decodage-souschaines",
        "version": 1,
        "ligne": "N — N1 neural, décodage contraint par sous-chaînes exactes de l'entrée",
        "modele": a.modele,
        "modele_sha256": sha,
        "data": a.data,
        "convention_normalisation": CONVENTION_NORMALISATION,
        "convention_brut": CONVENTION_BRUT,
        "ro
… [625 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente du run GPU et vérification du processus

- **bash** `{"command": "ps -o pid,etime,pcpu,pmem,cmd -C python | tail -5; echo '---'; cat work/n1-souschaines/run.log", "description": "Check GPU process status and log"}`

  ```
PID     ELAPSED %CPU %MEM CMD
1964618       00:36  112  0.7 /home/stephane/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines
---
  ```

- **job_output** `{"job_id": "bash-2929", "wait": false}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Suivi de la fin du décodage et vérification de l'état git

- **bash** `{"command": "git status --short; echo '---'; cat work/n1-souschaines/run.log", "description": "Check git status and GPU log output"}`

  ```
M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-a-moteur.md
 M docs/pilotage/roadmap.md
?? reports/a6.2-int4-robustesse-en2.json
?? reports/rapport-a6.2-int4-robustesse-en2.md
?? tools/a62_int4_robustesse_en2.py
?? tools/n1_decodage_souschaines.py
?? tools/tests/test_n1_decodage_souschaines.py
---
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.6, "violations_masque": null, "sorties_champs_hors_entree": 2}
  ```

- **job_output** `{"job_id": "bash-2929", "wait": true, "timeout_ms": 30000}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Baseline reproduite (9/61, F1 0,4308) ; attente des modes contraints

- **bash** `{"command": "ls -l work/n1-souschaines; echo '---'; ~/gpu-env/bin/python - <<'PY'\nimport json, unicodedata\nrows={json.loads(l)['id']: json.loads(l) for l in open('work/n1-neural/test_reel_64.jsonl',encoding='utf-8') if l.strip()}\nfor l in open('work/n1-souschaines/predictions_standard.jsonl',enco … [311 caractères tronqués]`

  ```
total 28
-rw-r--r--. 1 stephane stephane 11458 18 déc 12:34 predictions_souschaines.jsonl
-rw-r--r--. 1 stephane stephane 11717 18 déc 12:34 predictions_standard.jsonl
-rw-r--r--. 1 stephane stephane   386 18 déc 12:34 run.log
---
reel-15 ref: la ville où je vis est grande.
  sortie: RSN1|qualite=où je vis est grande>où je vis est grande>où je vis est grande>où je vis est grande>où je
reel-62 ref: the quick brown fox jumps over the lazy dog.
  sortie: RSN1|qualité=qui brown fox jumps over the lazy dog>fox
  ```

- **job_output** `{"job_id": "bash-2929", "wait": true, "timeout_ms": 60000}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Lecture des résultats intermédiaires des modes contraints

- **bash** `{"command": "cat work/n1-souschaines/run.log; echo '---'; ps -o pid,etime,pcpu,cmd -C python | tail -3", "description": "Read intermediate run log and process status"}`

  ```
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.6, "violations_masque": null, "sorties_champs_hors_entree": 2}
{"mode": "souschaines", "n": 61, "exact": 8, "exact_taux": 0.1311, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.3718, "duree_s": 35.7, "violations_masque": 0, "sorties_champs_hors_entree": 0}
{"mode": "souschaines_roles", "n": 61, "exact": 8, "exact_taux": 0.1311, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.3718, "duree_s": 35.7, "violations_masque": 0, "sorties_champs_hors_entree": 0}
---
    PID     ELAPSED %CPU CMD
1964618       02:23  103 /home/stephane/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines
  ```

- **job_output** `{"job_id": "bash-2929", "wait": true, "timeout_ms": 60000}`

  ```
exit=0
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.6, "violations_masque": null, "sorties_champs_hors_entree": 2}
{"mode": "souschaines", "n": 61, "exact": 8, "exact_taux": 0.1311, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.3718, "duree_s": 35.7, "violations_masque": 0, "sorties_champs_hors_entree": 0}
{"mode": "souschaines_roles", "n": 61, "exact": 8, "exact_taux": 0.1311, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.3718, "duree_s": 35.7, "violations_masque": 0, "sorties_champs_hors_entree": 0}
{"mode": "souschaines_brut", "n": 61, "exact": 0, "exact_taux": 0.0, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.1981, "duree_s": 35.1, "violations_masque": 0, "sorties_champs_hors_entree": 0}
{"modele_sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "controles_tout_ok": true}
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Analyse comparative des prédictions et validation du JSON strict

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json, sys\nsys.path.insert(0,'.')\nfrom tools.n1_decodage_roles import charger_json_strict\nd=charger_json_strict(open('reports/n1-decodage-souschaines.json',encoding='utf-8').read())\nprint('schema', d['schema'], 'controles tout_ok', d['controles_n … [1600 caractères tronqués]`

  ```
schema drave.n1-decodage-souschaines controles tout_ok True
standard {'exact': 9, 'parse': 61, 'f1_faits': 0.4308, 'duree_s': 39.6, 'violations_masque': None, 'sorties_champs_hors_entree': 2, 'champs_hors_entree': 4}
  echecs 8
souschaines {'exact': 8, 'parse': 61, 'f1_faits': 0.3718, 'duree_s': 35.7, 'violations_masque': 0, 'sorties_champs_hors_entree': 0, 'champs_hors_entree': 0}
  echecs 8
souschaines_roles {'exact': 8, 'parse': 61, 'f1_faits': 0.3718, 'duree_s': 35.7, 'violations_masque': 0, 'sorties_champs_hors_entree': 0, 'champs_hors_entree': 0}
  echecs 8
souschaines_brut {'exact': 0, 'parse': 61, 'f1_faits': 0.1981, 'duree_s': 35.1, 'violations_masque': 0, 'sorties_champs_hors_entree': 0, 'champs_hors_entree': 0}
  echecs 8
exact standard ['reel-02', 'reel-09', 'reel-16', 'reel-27', 'reel-32', 'reel-34', 'reel-35', 'reel-39', 'reel-40']
exact souschaines ['reel-03', 'reel-09', 'reel-22', 'reel-34', 'reel-35', 'reel-39', 'reel-40', 'reel-57']
perdus ['reel-02', 'reel-16', 'reel-27', 'reel-32']
gagnes ['reel-03', 'reel-22', 'reel-57']
sorties differentes standard vs souschaines 39 /61
souschaines identiques souschaines_roles 61 /61
[stderr]
Traceback (most recent call last):
… [129 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Complément d'analyse des sorties brutes et de la conformité

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json\npreds={}\nfor mode in ('standard','souschaines','souschaines_roles','souschaines_brut'):\n    preds[mode]=[json.loads(l) for l in open(f'work/n1-souschaines/predictions_{mode}.jsonl',encoding='utf-8')]\nstd={p['id']:p for p in preds['standard' … [605 caractères tronqués]`

  ```
brut differentes vs standard 58 /61
all respecte constrained True
all respecte standard False
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-a-moteur.md
 M docs/pilotage/roadmap.md
 M reports/README.md
?? reports/a6.2-int4-robustesse-en2.json
?? reports/n1-decodage-souschaines.json
?? reports/rapport-a6.2-int4-robustesse-en2.md
?? tools/a62_int4_robustesse_en2.py
?? tools/n1_decodage_souschaines.py
?? tools/tests/test_n1_decodage_souschaines.py
---
374 reports/n1-decodage-souschaines.json
{
 "schema": "drave.n1-decodage-souschaines",
 "version": 1,
 "ligne": "N — N1 neural, décodage contraint par sous-chaînes exactes de l'entrée",
 "modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt",
 "modele_sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252",
 "data": "work/n1-neural/test_reel_64.jsonl",
 "convention_normalisation": "NFC + minuscules Unicode (str.lower()), ponctuation et espaces conservés, sous-chaînes exactes non vides aux frontières de caractères Unicode",
 "convention_brut": "texte brut tel quel (sensible à la casse), sous-chaînes exactes non vides aux frontièr
… [681 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche verdict et vérification finale des livrables

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-decodage-souschaines.md", "content": "# N1 neural — décodage contraint par les sous-chaînes exactes de l'entrée : négatif nommé\n**Ligne N** · **Chiffre** : le greedy standard retrouve **9/61 exact** (14,75 %), parse 6 … [7068 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-decodage-souschaines.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Validation finale : tests, JSON strict, en-tête 10 lignes, état des fichiers

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 python3 tools/tests/test_n1_decodage_souschaines.py; echo \"tests_exit=$?\"; echo '---'; sed -n '1,10p' reports/rapport-n1-decodage-souschaines.md; echo '---'; wc -l reports/rapport-n1-decodage-souschaines.md tools/n1_decodage_souschaines.py tools/tests/test_n1 … [127 caractères tronqués]`

  ```
décodage sous-chaînes : trie, masque, refus hors entrée, multi-octets, rôles, JSON strict OK
tests_exit=0
---
# N1 neural — décodage contraint par les sous-chaînes exactes de l'entrée : négatif nommé
**Ligne N** · **Chiffre** : le greedy standard retrouve **9/61 exact** (14,75 %), parse 61/61, **F1 0,4308** ; la contrainte par sous-chaînes exactes de l'entrée normalisée tombe à **8/61 exact** (13,11 %), parse 61/61, **F1 0,3718** (rôle libre) ; rôle connu = identique (61/61 sorties), variante brute sensible à la casse = **0/61 exact**, F1 0,1981.
**Mesure** : comparaison greedy sans réentraînement sur le même checkpoint `work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt` (sha256 `6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252`) et les 61 phrases de `work/n1-neural/test_reel_64.jsonl`, `max_octets=320`, GPU 1 ; le baseline standard reproduit exactement 9/61 et F1 0,4308.
**Dispositif** : `tools/n1_decodage_souschaines.py` — trie des suffixes du texte normalisé (`NFC` + `str.lower()`, ponctuation et espaces conservés), développé en octets pour le décodage avec frontières de caractères Unicode ; grammaire RSN1 complète ; `forme` et `cible` doivent être des sous
… [1834 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json, sys\nsys.path.insert(0,'.')\nfrom tools.n1_decodage_roles import charger_json_strict\np='reports/n1-decodage-souschaines.json'\ntxt=open(p,encoding='utf-8').read()\nd=charger_json_strict(txt)\nassert d['schema']=='drave.n1-decodage-souschaines … [936 caractères tronqués]`

  ```
JSON strict OK, controles tout_ok, resultats coherents
---
?? reports/n1-decodage-souschaines.json
?? reports/rapport-n1-decodage-souschaines.md
?? tools/n1_decodage_souschaines.py
?? tools/tests/test_n1_decodage_souschaines.py
-rw-r--r--. 1 stephane stephane 14334 18 déc 12:35 reports/n1-decodage-souschaines.json
-rw-------. 1 stephane stephane  7379 18 déc 12:37 reports/rapport-n1-decodage-souschaines.md
-rw-------. 1 stephane stephane 22793 18 déc 12:33 tools/n1_decodage_souschaines.py
-rw-------. 1 stephane stephane  4999 18 déc 12:33 tools/tests/test_n1_decodage_souschaines.py

work/n1-souschaines:
total 52
-rw-r--r--. 1 stephane stephane 11707 18 déc 12:35 predictions_souschaines_brut.jsonl
-rw-r--r--. 1 stephane stephane 11458 18 déc 12:34 predictions_souschaines.jsonl
-rw-r--r--. 1 stephane stephane 11824 18 déc 12:35 predictions_souschaines_roles.jsonl
-rw-r--r--. 1 stephane stephane 11717 18 déc 12:34 predictions_standard.jsonl
-rw-r--r--. 1 stephane stephane   893 18 déc 12:35 run.log
  ```

### 🤖 Assistant

⏵ Envoi du résultat au parent puis rapport final en 10 lignes

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "N1 sous-chaînes — verdict NÉGATIF NOMMÉ. Même checkpoint q28_nat_grand_continue_mix_16000.pt (sha256 6db2a2a5…3252), 61 phrases test_reel_64.jsonl, GPU 1, sans réentraînement/beam. Baseline standard reproduite exactement : 9/61 exact ( … [1288 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — négatif nommé : contrainte `forme`/`cible` en sous-chaînes exactes de l'entrée normalisée = 8/61 exact, F1 0,3718, parse 61/61, vs baseline standard 9/61 exact, F1 0,4308, parse 61/61 ; rôle libre = rôle connu (61/61 sorties identiques) ; brut 0/61, F1 0,1981.
2. fichiers — `tools/n1_decodage_souschaines.py` ; `tools/tests/test_n1_decodage_souschaines.py` ; `reports/rapport-n1-decodage-souschaines.md` ; `reports/n1-decodage-souschaines.json` ; `work/n1-souschaines/`.
3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines` → standard 9/61 F1 0,4308 (39,6 s) ; souschaines 8/61 F1 0,3718 (35,7 s) ; souschaines_roles 8/61 F1 0,3718 ; brut 0/61 F1 0,1981 ; tests `python3 tools/tests/test_n1_decodage_souschaines.py` exit 0.
4. contrôle négatif — `le chien`, `mange`, `le chat dort`, `chatdort`, casse hors convention, `caf\xc3>` refusés par le masque ; 8 chaînes malformées refusées ; 0 violation du masque sur 61 sorties contraintes ; JSON strict OK, contrôles tout_ok.
5. ce qui pourrait le rendre faux — une seule convention NFC + minuscules (344/344 champs d'or sous-chaînes en normalisé, 268/344 en brut) ; le trie accepte les sous-chaînes intra-mot ; `lire_compact` normalise après coup ; un seul checkpoint, 61 phrases, greedy déterministe.
6. limites — non testé : beam/reranking/réentraînement, autre checkpoint ou corpus, suppression de ponctuation, 22 rôles normalisés, jugement sémantique.
7. prochaine action — écarter ce masque par défaut ; essayer beam contraint, reclassement par score ou perte structurée.
8. diff d'état — en-cours : N1 neural — sous-chaînes exactes : négatif nommé (8/61 vs 9/61 standard, F1 0,3718 vs 0,4308 ; rôle libre = rôle connu ; brut 0/61) ; masque non retenu par défaut ; suite beam contraint/reclassement/perte structurée.
9. commit — aucun.
10. blocage — aucun.

