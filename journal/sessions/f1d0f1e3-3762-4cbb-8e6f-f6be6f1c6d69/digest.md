# Session DSH — relecture

- identifiant : `f1d0f1e3-3762-4cbb-8e6f-f6be6f1c6d69`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 12:11:39
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON avec read. CPU uniquement.

OBJECTIF (suite N6.7) : les **75 textes OCR bruts** de la campagne sont maintenant stockés dans `work/n6-7-ocr-brut-campagne/*.txt` (rapport `reports/rapport-n6-7-ocr-brut-campagne.md` 15 premières lignes) ; jusqu'ici le pont dhātu×V14 français était mesuré sur les **termes top-600** de la campagne (0,4770 vs 0,1529) et sur 5 docs CEGEP bruts (0,5481), faute de texte brut de campagne. Mesurer maintenant le **pont sur les 75 textes bruts** de la campagne avec le **protocole exact** du pont FR (tokenisation, mots de contenu, lexique V14 30k, listes FRANÇAIS, plafond 40 000 car.) en réutilisant par import les fonctions de `tools/dhatu_v14_fr.py` et `tools/mesurer_pont_ocr_fr.py` (inspecte `grep -n 'def '` et extraits ciblés ; ne modifie aucun fichier existant). Dispositif : population principale = les 75 `.txt` (ou ceux non vides ; liste/exclusions nommées), par document et pool ; contrôle négatif : table permutée (mêmes tirages/graine que le pont FR, ex. 1 000 ou 10 000 tirages — borne le temps), atomes/listes mélangés ou constante selon fonctions existantes ; comparer au chiffre termes 0,4770/0,1529 et au pool CEGEP 0,5481 ; doc de 1 refus OCR_VIDE n'a pas de `.txt` (le nommer). Rapport fiche (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict + test léger (p. ex. sur 2 textes/fonction). Ne prétends pas que le pont « valide le sens » : limites nommées (projection apprise, listes petites, sac de mots, ré-OCR ≠ original). Ne modifie aucun fichier existant, ne commite pas, pas de git add.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/mesurer_pont_ocr_campagne_brut.py`, `tools/tests/test_pont_ocr_campagne_brut.py`, `reports/rapport-n6-7-pont-campagne-brut.md`, `reports/n6-7-pont-campagne-brut.json`, `work/n6-7-pont-brut/` (cache éventuel). Utilise `python3` (CPU ; `~/gpu-env/bin/python` si numpy requis).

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

⏵ Inspection des outils et textes OCR de campagne

- **bash** `{"command": "ls work/n6-7-ocr-brut-campagne | head -5; ls work/n6-7-ocr-brut-campagne/*.txt | wc -l; ls reports/rapport-n6-7-ocr-brut-campagne.md; grep -n 'def ' tools/dhatu_v14_fr.py | head -40; echo ---; grep -n 'def ' tools/mesurer_pont_ocr_fr.py | head -40", "description": "Inspect OCR texts and … [17 caractères tronqués]`

  ```
00ef43742237f5ce.txt
01ddd1cb88a1ef00.txt
02aa29c0d3a47a26.txt
045fff6a8cfbf10d.txt
059f5a65f460e372.txt
75
reports/rapport-n6-7-ocr-brut-campagne.md
108:def sha256_fichier(chemin: pathlib.Path) -> str | None:
112:def sha256_texte(texte: str) -> str:
119:def tokeniser(texte: str) -> list[str]:
129:def est_contenu(mot: str) -> bool:
133:def charger_udhr(chemin: pathlib.Path, n: int = 30) -> tuple[str, dict]:
158:def charger_fichier(chemin: pathlib.Path, limite: int = LIMITE) -> tuple[str, dict]:
168:def charger_textes() -> tuple[dict, dict]:
192:def dhatau_fr(mot: str, listes: dict | None = None, cache: dict | None = None) -> set:
202:def masque(mot: str, listes: dict, cache: dict) -> int:
214:def p_valeur(observe: float, nuls: list[float]) -> float:
219:def _stats_nul(nuls: list[float], observe: float) -> dict:
232:def mesurer(
323:def mesurer_texte(texte: str, lex: dict, **kw) -> tuple[dict, list[tuple[str, str]]]:
364:def controle_constante(populations: dict[str, list[tuple[str, str]]]) -> dict:
408:def lexique_normalise(lex: dict) -> dict:
425:def mesurer_cles_normalisees(lex2: dict, textes: dict, n_perm: int, graine: int,
455:def sensibilites(observables: list[tuple[str, str]],
… [922 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,15p' reports/rapport-n6-7-ocr-brut-campagne.md; echo ---; ls tools/tests | head; echo ---; grep -rn \"0,4770\\|0.4770\\|0,1529\\|0.1529\\|0,5481\\|0.5481\" reports/ tools/ --include='*.md' --include='*.json' --include='*.py' | head -20", "description": "Read report header and  … [20 caractères tronqués]`

  ```
# Campagne OCR brut N6.7 — 76 contenus uniques `fra` : 75/76 ok, 1 refus nommé `OCR_VIDE`

> **Statut** : ✅ **campagne lancée et mesurée le 2026-12-18** — les **76/76** contenus uniques tentés en 13 min 19 s ; **75 succès, 1 refus nommé** (`OCR_VIDE`, id `4167db004ad76d13`, `001.0 f1556658616.pdf`, 40 pages déclarées) ; **75 `.txt` stockés** dans `work/n6-7-ocr-brut-campagne/`, aucun `.txt` fantôme ; aucun contenu laissé non tenté par manque de temps.
> **Chiffre** : **75/76 succès** (98,68 %), **1 refus** `OCR_VIDE`, **1 230 pages**, **2 650 025 caractères**, **2 753 315 octets**, **799,343 s** de temps mural ; somme des durées documents **3 949,981 s** ; durée par worker (0→7) : 452,655 ; 797,695 ; 414,421 ; 431,306 ; 414,927 ; 570,435 ; 427,406 ; 441,502 s ; rejeu **3/3 identiques** (1,643 s).
> **Mesure** : `python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3` → `termine_avec_refus: 75 ok, 1 refus / 76 ; pages=1230 caracteres=2650025 octets=2753315 duree_totale_s=799.343` ; `rejeu: 3/3 identiques duree_totale_s=1.643` ; vérification indépendante des 75 `.txt` (sha256/octets/caractères/pages recalculés) : **0 écart**, 75 fichiers = 75 entrées ok, aucun extra.
> **Dispositif
… [4446 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée des fonctions du pont FR existant

- **bash** `{"command": "wc -l tools/dhatu_v14_fr.py tools/mesurer_pont_ocr_fr.py; sed -n '1,60p' tools/mesurer_pont_ocr_fr.py", "description": "Read header of mesurer_pont_ocr_fr.py"}`

  ```
773 tools/dhatu_v14_fr.py
  609 tools/mesurer_pont_ocr_fr.py
 1382 total
#!/usr/bin/env python3
"""mesurer_pont_ocr_fr.py — le pont dhātu × V14 sur les textes OCR FRANÇAIS (N6.7).

POURQUOI. Le pont français natif ([`rapport-pont-dhatu-v14-fr.md`]) est mesuré sur trois
textes propres ; le pont OCR n'a été mesuré qu'en anglais ([`rapport-pont-dhatu-v14.md`],
8 textes de `work/ocr-eng/`, décomposeur Panini). Les textes OCR français de la campagne
(`work/dossier-vivant/ocr-index.jsonl`, 186 `fra`) n'ont pas de texte brut stocké : ils ont
une RSN (`rsn-ocr/`, signée par `signer_fr` + le lexique V14) et un index de termes
(`termes-ocr.jsonl`, 600 termes/doc avec comptes, sur les 40 000 premiers caractères
ré-OCRés). Ce script mesure le pont sur les deux populations disponibles et nomme les limites.

DEUX DISPOSITIFS.
  1. CAMPAGNE OCR (`termes-ocr.jsonl`, 186 docs `fra`, dont 76 contenus uniques) : sac de
     mots à comptes, tokenisé avec la règle du pont FR (`tokeniser` de `dhatu_v14_fr.py`,
     qui coupe les élisions), filtré par `est_contenu`, restreint aux mots de l'artefact
     `lexique-v14-30k.npz` qui déclenchent une liste `FRANCAIS`. L'atome dominant vient du
     même lexiqu
… [2290 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '108,170p' tools/dhatu_v14_fr.py; echo ...; sed -n '190,235p' tools/dhatu_v14_fr.py", "description": "Read core functions in dhatu_v14_fr.py"}`

  ```
def sha256_fichier(chemin: pathlib.Path) -> str | None:
    return hashlib.sha256(chemin.read_bytes()).hexdigest() if chemin.exists() else None


def sha256_texte(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


# --------------------------------------------------------------------------- textes


def tokeniser(texte: str) -> list[str]:
    """Lettres Unicode, minuscule, sans ponctuation, NFC."""
    out = []
    for brut in RE_MOT.findall(unicodedata.normalize("NFC", texte)):
        mot = normaliser(brut)
        if mot:
            out.append(mot)
    return out


def est_contenu(mot: str) -> bool:
    return len(mot) >= 2 and mot not in STOPWORDS


def charger_udhr(chemin: pathlib.Path, n: int = 30) -> tuple[str, dict]:
    """Les n premiers articles français : le préambule (art 0) n'est pas un article."""
    articles = []
    with open(chemin, encoding="utf-8", errors="replace") as f:
        for ligne in f:
            ligne = ligne.strip()
            if not ligne:
                continue
            try:
                o = json.loads(ligne)
            except json.JSONDecodeError:
                continue
            if o.get("iso3") == 
… [2296 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '86,186p' tools/mesurer_pont_ocr_fr.py", "description": "Read observables and mesure in pont FR"}`

  ```
def sha256_texte(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


# --------------------------------------------------------------------------- construction


def termes_vers_jetons(termes: dict) -> collections.Counter:
    """Applique la tokenisation FR du pont (élisions coupées) aux termes indexés, comptes gardés."""
    c: collections.Counter = collections.Counter()
    for terme, n in (termes or {}).items():
        try:
            n = int(n)
        except (TypeError, ValueError):
            continue
        for tok in tokeniser(str(terme)):
            if tok:
                c[tok] += n
    return c


def observables_depuis_termes(termes: dict, lex: dict, listes: dict | None = None) -> tuple[list, dict]:
    """[(mot, atome dominant)] au niveau jeton + méta, règles du pont FR."""
    listes = FRANCAIS if listes is None else listes
    c = termes_vers_jetons(termes)
    cache: dict = {}
    contenu = 0
    obs: list[tuple[str, str]] = []
    for mot, n in c.items():
        if not est_contenu(mot):
            continue
        contenu += n
        v = lex.get(mot)
        if not v or not dhatau_fr(mot, listes, cache):
            continue
 
… [2424 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '357,480p' tools/mesurer_pont_ocr_fr.py", "description": "Read mesurer_ocr_brut and reference"}`

  ```
def mesurer_ocr_brut(lex: dict, lex_y: tuple, n_perm: int, graine: int) -> dict:
    t0 = time.time()
    # 1) les documents uniques de work/ocr/cegep64/par-doc (dédup par sha256)
    docs = []
    vus = {}
    for p in sorted(PAR_DOC.glob("*.txt")):
        h = sha256_fichier(p)
        if h in vus:
            continue
        vus[h] = p.name
        texte = p.read_text(encoding="utf-8", errors="replace")[:LIMITE]
        docs.append({"nom": "pardoc_" + p.stem, "chemin": str(p.relative_to(RACINE)),
                     "sha256_fichier": h, "sha256_texte": sha256_texte(texte), "famille": "par-doc",
                     "texte": texte})
    # 2) corpus CEGEP propre
    for nom, p, famille in (("cegep_train_40k", CEGEP_TRAIN, "cegep"),
                            ("cegep_val", CEGEP_VAL, "cegep"),
                            ("cegep_test", CEGEP_TEST, "cegep")):
        if not p.exists():
            continue
        texte = p.read_text(encoding="utf-8", errors="replace")[:LIMITE]
        docs.append({"nom": nom, "chemin": str(p.relative_to(RACINE)),
                     "sha256_fichier": sha256_fichier(p), "sha256_texte": sha256_texte(texte),
                     "famille": famille
… [5179 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des constantes et du protocole exact du pont FR

- **bash** `{"command": "sed -n '1,107p' tools/dhatu_v14_fr.py", "description": "Read constants and imports of dhatu_v14_fr.py"}`

  ```
#!/usr/bin/env python3
"""dhatu_v14_fr.py — le pont dhātu × V14 mesuré sur le FRANÇAIS, sans décomposeur anglais.

POURQUOI. Le pont des vocabulaires ([`rapport-pont-dhatu-v14.md`]) a été mesuré en anglais :
le décomposeur de Panini donne à chaque mot son atome V14 dominant, la table déclarée 14 → 7
prédit un dhātu, et le mot est un succès si ce dhātu est dans ceux que le mot déclenche dans les
listes. Le français n'était pas testable : le décomposeur est anglais et ne rend que des atomes
de repli, écartés. L'artefact [`lexique-v14-30k.npz`] change cela : 22 999 mots français, chacun
porteur d'un vecteur V14 de 14 dimensions appris par ridge sur des paires parallèles. Ce script
s'en sert comme source d'atomes et rejoue le protocole **sur des textes français**.

LE DISPOSITIF. Pour chaque mot de contenu (non-stopword, longueur ≥ 2) :
  - l'artefact donne son atome dominant (argmax des 14 dimensions) — seulement si le mot y est ;
  - les listes FRANCAIS de `tools/dhatu_v14.py` donnent les dhātu que le mot déclenche ;
  - le mot est un SUCCÈS si `MAPPING[atome dominant]` appartient à ces dhātu.
La statistique est le taux de succès sur les mots observables, par texte et réunis. La couv
… [4021 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '232,330p' tools/dhatu_v14_fr.py", "description": "Read mesurer() in dhatu_v14_fr.py"}`

  ```
def mesurer(
    observables: list[tuple[str, str]],
    n_perm: int = N_PERM,
    graine: int = GRAINE,
    mapping: dict | None = None,
    listes: dict | None = None,
    controles: tuple[str, ...] = ("table", "atomes", "listes", "listes_echangees"),
) -> dict:
    """Le banc : taux observé et contrôles négatifs sur une liste de (mot, atome dominant)."""
    mapping = MAPPING if mapping is None else mapping
    listes = FRANCAIS if listes is None else listes
    n = len(observables)
    if n == 0:
        return {"observables": 0, "succes": 0, "taux": None, "controles": {},
                "par_dhatu_predit": {}, "par_atome": {}}

    cache: dict = {}
    # (indice d'atome, indice du dhātu prédit, masque des dhātu du mot)
    O = [(AIDX[a], IDX[mapping[a]], masque(mot, listes, cache)) for mot, a in observables]
    succes = sum(1 for _, cible, m in O if (m >> cible) & 1)
    taux = succes / n

    out = {"observables": n, "succes": succes, "taux": round(taux, 4), "controles": {}}

    if "table" in controles:
        rng = random.Random(graine)
        nuls = []
        for _ in range(n_perm):
            mp = permuter(mapping, rng)
            nouvelle = [IDX[mp[a]] for a in AT
… [2975 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '448,540p' tools/mesurer_pont_ocr_fr.py; echo ---; grep -n \"def charger_lex\\|def principal\\|lexique-v14-30k\\|charger_lexique\\|np\\.load\\|LEXIQUE\" tools/dhatu_v14_fr.py tools/mesurer_pont_ocr_fr.py | head -30", "description": "Read main and lexique loading"}`

  ```
return {"disponible": False, "blocage": "reports/pont-dhatu-v14-ocr.json ou pool absent"}
    d = json.loads(ANGLAIS_JSON.read_text(encoding="utf-8"))
    p = json.loads(ANGLAIS_POOL.read_text(encoding="utf-8"))
    docs = {}
    for k, v in d.get("resultats", {}).items():
        f = RACINE / "work/ocr-eng" / f"{k}.txt"
        docs[k] = {
            "observables": v.get("observables"), "taux": v.get("taux"),
            "nul_table": v.get("nul_table"), "p_table": v.get("p_table"),
            "nul_melange": v.get("nul_melange"), "p_melange": v.get("p_melange"),
            "cosinus": v.get("cosinus"), "p_cosinus": v.get("p_cosinus"),
            "caracteres": v.get("caracteres"),
            "texte_work_ocr_eng_present": f.exists(),
            "sha256_texte_work_ocr_eng": sha256_fichier(f),
            "n_perm": v.get("n_perm"), "graine": v.get("graine"),
        }
    return {
        "disponible": True,
        "note": "artefact existant repris tel quel (8 textes OCR anglais, décomposeur Panini) ; non recalculé ici",
        "graphe": d.get("graphe"), "table": d.get("table"),
        "sha256_json": sha256_fichier(ANGLAIS_JSON),
        "sha256_pool": sha256_fichier(ANGLAIS_PO
… [5281 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des tailles et du JSON de référence du pont OCR FR

- **bash** `{"command": "ls -l work/n6-7-ocr-brut-campagne/*.txt | awk '{print $5}' | sort -n | awk 'NR==1{min=$1} {s+=$1; max=$1} END{print \"n=\"NR,\"min=\"min,\"max=\"max,\"sum=\"s}'; find work/n6-7-ocr-brut-campagne -name '*.txt' -size 0 | wc -l; ls reports/n6-7-ocr-fr.json 2>/dev/null; python3 - <<'EOF'\ni … [480 caractères tronqués]`

  ```
n=75 min=51 max=443241 sum=2753315
0
reports/n6-7-ocr-fr.json
keys ['outil', 'date', 'objet', 'graine', 'n_perm', 'formule_p', 'population', 'tokenisation', 'table', 'entrees', 'campagne_ocr_fr', 'textes_ocr_bruts', 'anglais_reference', 'limites', 'blocages', 'duree_s']
n_perm 10000 graine 20261203 duree 211.77
  ```

- **bash** `{"command": "ls tools/tests | grep -i \"pont\\|dhatu\\|ocr\"; sed -n '1,80p' tools/tests/test_ocr_brut_campagne.py 2>/dev/null; echo ---; sed -n '1,45p' reports/rapport-n6-7-ocr-fr.md 2>/dev/null || ls reports | grep 'n6-7'", "description": "Check existing test style and OCR FR report"}`

  ```
test_ocr_brut_campagne.py
test_ocr_brut.py
test_pont_ocr_fr.py
#!/usr/bin/env python3
"""test_ocr_brut_campagne.py — tests rapides de tools/ocr_brut_campagne.py (N6.7).

Sans lancer l'OCR complet : sélection 76 ids uniques / déduplication par hash /
représentant = plus petit id ; manifeste agrégé strict (documents + refus + workers) via
un runner factice ; refus sans `.txt` fantôme ; contrôle négatif réel (id absent, PDF
inexistant) ; bornes workers ≤ 8.

    python3 tools/tests/test_ocr_brut_campagne.py
    python3 -m pytest tools/tests/test_ocr_brut_campagne.py
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import ocr_brut as ob  # noqa: E402
from tools import ocr_brut_campagne as oc  # noqa: E402


def _fake_runner(cmd, timeout, env):
    """Simule ocr_brut.py --id : succès déterministe, refus, ou sha256 incohérent."""
    xid = cmd[cmd.index("--id") + 1]
    sortie = pathlib.Path(cmd[cmd.index("--sortie") + 1])
    if xid.startswith("refus"):
        r
… [6434 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Préparation du script de mesure sur les 75 textes bruts

- **bash** `{"command": "sed -n '364,425p' tools/dhatu_v14_fr.py; echo ---; sed -n '60,85p' tools/mesurer_pont_ocr_fr.py; echo ---; python3 - <<'EOF'\nimport json\nd=json.load(open('work/n6-7-ocr-brut-campagne/manifeste.json'))\nprint(type(d), list(d)[:10] if isinstance(d,dict) else len(d))\nif isinstance(d,dic … [314 caractères tronqués]`

  ```
def controle_constante(populations: dict[str, list[tuple[str, str]]]) -> dict:
    """Rejoue le protocole avec un atome constant : le plus fréquent des observables réunies."""
    pool = [o for obs in populations.values() for o in obs]
    compte = Counter(a for _, a in pool)
    a0 = max(ATOMES, key=lambda a: compte[a])  # max garde le premier en cas d'égalité
    d0 = MAPPING[a0]
    cache: dict = {}
    out = {
        "atome": a0,
        "dhatu": d0,
        "choix": "atome dominant le plus fréquent des observables réunies",
        "frequence_atome_pool": compte[a0],
        "observables_pool": len(pool),
        "taux": {},
        "marge_dhatu": {},
        "coherent": {},
    }
    toutes = dict(populations)
    toutes["_pool"] = pool
    for nom, obs in toutes.items():
        n = len(obs)
        s = sum(1 for mot, _ in obs if d0 in dhatau_fr(mot, FRANCAIS, cache))
        out["taux"][nom] = round(s / n, 4) if n else None
        # l'atome constant prédit toujours d0 : son taux EST la marge de d0 (égalité par
        # construction, on la reporte pour la rendre vérifiable, pas pour la supposer)
        out["marge_dhatu"][nom] = round(s / n, 4) if n else None
        out[
… [3645 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,60p' tools/mesurer_pont_ocr_fr.py | tail -15; sed -n '1,60p' tools/tests/test_pont_ocr_fr.py", "description": "Check test conventions for pont OCR FR"}`

  ```
import argparse
import collections
import hashlib
import json
import pathlib
import sys
import time
import unicodedata

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.dhatu_v14 import DHATUS, FRANCAIS, LEXIQUE as LEXIQUE_EN, MAPPING  # noqa: E402
from tools.dhatu_v14_fr import (  # noqa: E402  (importé, jamais modifié)
    ATOMES, GRAINE, IDX, N_PERM, STOPWORDS, controle_constante, dhatau_fr,
#!/usr/bin/env python3
"""test_pont_ocr_fr.py — le pont OCR français : table 14 → 7, observables, contrôles (CPU)."""
import hashlib
import json
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools.dhatu_v14 import FRANCAIS, LEXIQUE  # noqa: E402
from tools.dhatu_v14_fr import (  # noqa: E402
    ATOMES, DHATUS, GRAINE, MAPPING, est_contenu, mesurer, p_valeur, tokeniser, STOPWORDS,
)
from tools.mesurer_pont_ocr_fr import (  # noqa: E402
    observables_depuis_termes, observables_depuis_texte, termes_vers_jetons,
)


def test_table_14_7_et_fichier_gele():
    assert set(MAPPING) == set(ATOMES) and len(ATOMES) == 14
    assert sorted(set(MAPPING.values())) == sorted(DHATUS)
… [2552 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Sonde rapide : chargement du lexique et observables sur les 75 textes

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, time, pathlib\nsys.path.insert(0, '.')\nt0=time.time()\nfrom tools.lexique_v14 import charger\nfrom tools.mesurer_pont_ocr_fr import observables_depuis_texte, mesure\nfrom tools.dhatu_v14_fr import LIMITE, GRAINE, sha256_fichier, sha256_texte, controle_con … [800 caractères tronqués]`

  ```
lex 22999 load 0.24
docs 75 obs_total 4355 extract_s 0.47
top5 [('715c16c291760223.txt', 332, 40000, 4105), ('68cb800c9f00d39d.txt', 251, 40000, 4416), ('86bd3f1f7eca4d90.txt', 239, 40000, 3760), ('5d1fb08e6584896d.txt', 233, 40000, 3828), ('85bd5c4d6e7942d6.txt', 219, 40000, 3675)]
bottom5 [('00ef43742237f5ce.txt', 0, 352, 37), ('059f5a65f460e372.txt', 0, 69, 10), ('121a73e298ec947a.txt', 0, 248, 28), ('1c3e6ec58ae332c5.txt', 0, 369, 34), ('37c5164f1f454af4.txt', 0, 56, 7)]
docs_with_obs 59 min_obs_small [('01ddd1cb88a1ef00.txt', 3, 3403, 430), ('02aa29c0d3a47a26.txt', 96, 40000, 3426)]
  ```

### 🤖 Assistant

⏵ Test de durée des contrôles sur le pool (1 000 tirages)

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, time, pathlib\nsys.path.insert(0, '.')\nfrom tools.lexique_v14 import charger\nfrom tools.mesurer_pont_ocr_fr import observables_depuis_texte, mesure\nfrom tools.dhatu_v14_fr import LIMITE, GRAINE\nlex=charger(pathlib.Path('reports/lexique-v14-30k.meta.jso … [535 caractères tronqués]`

  ```
('table',) 0.35 s 0.4753 0.1509
('atomes',) 3.57 s 0.4753 0.1674
('listes',) 0.36 s 0.4753 0.1531
('listes_echangees',) 0.34 s 0.4753 0.1558
  ```

### 🤖 Assistant

⏵ Calibrage du coût par document (10 000 tirages)

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, time, pathlib\nsys.path.insert(0, '.')\nfrom tools.lexique_v14 import charger\nfrom tools.mesurer_pont_ocr_fr import observables_depuis_texte, mesure\nfrom tools.dhatu_v14_fr import LIMITE, GRAINE\nlex=charger(pathlib.Path('reports/lexique-v14-30k.meta.jso … [650 caractères tronqués]`

  ```
715c16c291760223.txt 332 0.34 s 0.6205 0.1499
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 12, in <module>
KeyError: 'table_permutee'
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Extraction des chiffres de référence du pont FR

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/n6-7-ocr-fr.json'))\nc=d['campagne_ocr_fr']; t=d['textes_ocr_bruts']\nprint('campagne keys', list(c)[:12])\nfor k in ('pool_186','pool_76_uniques'):\n    v=c.get(k)\n    if v: print(k, {x:v.get(x) for x in ('observables','succes' … [593 caractères tronqués]`

  ```
campagne keys ['source', 'sha256_termes_ocr', 'sha256_ocr_index', 'documents_fra_indexes', 'contenus_uniques', 'copies_en_double', 'documents_avec_observables_186', 'documents_avec_observables_76', 'rsn_fra', 'documents_suspects_langue', 'pool_186', 'pool_76_uniques']
pool_186 {'observables': 11690, 'succes': 5576, 'taux': 0.477, 'documentens': None, 'documents': 186} {'nul': 0.1529, 'p': 0.0001, 'min': 0.0012, 'max': 0.447, 'ecart_type': 0.0704, 'tirages': 10000}
pool_76_uniques {'observables': 3894, 'succes': 1888, 'taux': 0.4848, 'documentens': None, 'documents': 76} {'nul': 0.1512, 'p': 0.0001, 'min': 0.001, 'max': 0.4389, 'ecart_type': 0.0705, 'tirages': 10000}
brut keys ['source', 'protocole', 'textes', 'pool_ocr_brut_francais', 'pool_ocr_brut_tous_sauf_test', 'pool_ocr_brut_sans_doc1_doc2', 'pool_ocr_brut_francais_cles_normalisees', 'test_cegep_non_francais', 'duree_s']
pool_ocr_brut_francais 374 205 0.5481 6 87435 8222 0.0455 {'nul': 0.1649, 'p': 0.0001, 'min': 0.0027, 'max': 0.508, 'ecart_type': 0.081, 'tirages': 10000}
pool_ocr_brut_tous_sauf_test 464 232 0.5 7 106536 10064 0.0461 {'nul': 0.1552, 'p': 0.0006, 'min': 0.0022, 'max': 0.5172, 'ecart_type': 0.0828, 'tirages': 
… [1173 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture du script de mesure (bloc 1/4)

- **bash** `{"command": "date -I; python3 - <<'EOF'\nimport json\nm=json.load(open('reports/lexique-v14-30k.meta.json'))\nprint({k:(str(v)[:120]) for k,v in m.items() if k in ('sha256','date','mots','npz','source')})\nt=json.load(open('reports/table-pont-dhatu-v14.meta.json'))\nprint(t)\nEOF", "description": "G … [31 caractères tronqués]`

  ```
2026-12-18
{'npz': 'lexique-v14-30k.npz', 'sha256': 'aaa505f70c333eceb41782d3cf6eae2f1a082b6a84d7ac720cd3e1cb79fc0dae', 'mots': '22999'}
{'format': 'TABLE-PONT-DHATU-V14', 'version': 1, 'date': '2026-12-01 11:52 -0500', 'auteur': "session DSH (l'auteur de la table du code)", 'objet': 'la table 14 atomes → 7 dhātu, gelée AVANT la mesure de réplication', 'sha256': '737a72d66ecb6f9b7aeaeb25af58b56352d066b7117ca9a0e755b96ed8ed699c', 'atomes': 14, 'dhatus': 7, 'note': 'pré-enregistrement : le fichier est committé avant le run ; la déclaration par un TIERS (idéal de la fiche) reste à faire', 'source': 'tools/dhatu_v14.py, MAPPING'}
  ```

### 🤖 Assistant

⏵ Écriture du script de mesure (bloc 1/4)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_campagne_brut.py", "content": "#!/usr/bin/env python3\n\"\"\"mesurer_pont_ocr_campagne_brut.py — le pont dhātu × V14 sur les 75 textes OCR bruts de la campagne (N6.7).\n\nPOURQUOI. Jusqu'ici le pont français était  … [5145 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_campagne_brut.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('work/n6-7-ocr-brut-campagne/manifeste.json'))\nprint({k:v for k,v in d['refus'][0].items() if k not in ('source',)})\nEOF", "description": "Inspect manifest refusal record fields"}`

  ```
{'id': '4167db004ad76d13', 'relpath': 'collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf', 'source_collection': 'Biblio', 'langue': 'fra', 'pages_declarees': 40, 'worker': 7, 'ok': False, 'statut': 'refus', 'code': 'OCR_VIDE', 'message': '53 caractère(s) OCR (< 50) : /home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf', 'sha256': None, 'octets': 0, 'caracteres': 0, 'pages': None, 'fichier': None, 'duree_s': None, 'rc': 1, 'duree_wall_s': 8.395, 'txt_ecrit': False, 'txt_fantome_worker': False, 'txt_final_preexistant': False}
  ```

### 🤖 Assistant

⏵ Écriture du script de mesure (bloc 2/4)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_campagne_brut.py", "old_string": "# --- SUITE ---", "new_string": "def mesurer_document(chemin: pathlib.Path, lex: dict, n_perm_doc: int,\n                     graine: int) -> tuple[dict, list[tuple[str, str]]]:\n  … [3964 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_campagne_brut.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Écriture du script de mesure (bloc 3/4)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_campagne_brut.py", "old_string": "# --- SUITE ---", "new_string": "def executer_mesure(dossier: pathlib.Path = DOSSIER_TXT,\n                    manifeste: pathlib.Path = MANIFESTE,\n                    n_perm: int … [5990 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_campagne_brut.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Nettoyage et ajout du point d'entrée CLI (bloc 4/4)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_campagne_brut.py", "old_string": "def mesurer_document(chemin: pathlib.Path, lex: dict, n_perm_doc: int,\n                     graine: int) -> tuple[dict, list[tuple[str, str]]]:\n    \"\"\"Protocole exact du pont  … [452 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_campagne_brut.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_campagne_brut.py", "old_string": "    if lex is None:\n        lex = charger(LEX_META)\n    fichiers = [dossier / n for n in (inv.get(\"_noms_retenus\") or [])] if inv.get(\"_noms_retenus\") else []\n    if not fic … [1289 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_campagne_brut.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_campagne_brut.py", "old_string": "# --- SUITE ---", "new_string": "def resume(r: dict) -> str:\n    \"\"\"Résumé court, lisible, du résultat complet.\"\"\"\n    p = r[\"pool_75\"]\n    ctrl = p.get(\"controles\") o … [2835 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_campagne_brut.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Test fumée du script avant la mesure complète

- **bash** `{"command": "python3 -m py_compile tools/mesurer_pont_ocr_campagne_brut.py && python3 tools/mesurer_pont_ocr_campagne_brut.py --n-perm 20 --n-perm-doc 20 --essai", "description": "Run smoke test of measurement script"}`

  ```
[population] 75 textes .txt non vides ; 59 avec observables ; refus sans .txt : ['4167db004ad76d13']
[pool 75] 4355 observables, 2070 succes, taux 0.4753 · caracteres 1247458 · mots contenu 119588 · couverture 0.0364
[controle table_permutee] nul 0.1358 p 0.047619 tirages 20
[controle atomes_melanges] nul 0.1675 p 0.047619 tirages 20
[controle listes_melangees] nul 0.1663 p 0.047619 tirages 20
[controle listes_echangees] nul 0.144 p 0.047619 tirages 20
[controle constante] atome ∃ -> LOCATE taux 0.1871 meilleur dhatu constant {'dhatu': 'COMM', 'taux': 0.2512, 'note': "borne haute d'un prédicteur constant : toujours en dessous du taux observé"}
[ecart termes_campagne_186] ref 0.477 vs brut 0.4753 (-0.17 pts)
[ecart termes_campagne_76_uniques] ref 0.4848 vs brut 0.4753 (-0.95 pts)
[ecart cegep_ocr_brut_francais] ref 0.5481 vs brut 0.4753 (-7.28 pts)
[duree] 0.78 s
  ```

### 🤖 Assistant

⏵ Lancement de la mesure complète (10 000 tirages) en arrière-plan

- **bash** `{"command": "python3 tools/mesurer_pont_ocr_campagne_brut.py --json reports/n6-7-pont-campagne-brut.json", "description": "Run full measurement writing JSON", "run_in_background": true}`

  ```
started background job bash-2813
  ```

### 🤖 Assistant

⏵ Écriture du test léger (bloc 1/2) pendant la mesure

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_pont_ocr_campagne_brut.py", "content": "#!/usr/bin/env python3\n\"\"\"test_pont_ocr_campagne_brut.py — tests légers du pont sur les 75 textes OCR bruts (N6.7).\n\nNe relance pas les 10 000 tirages : protocole, borne 40 0 … [4333 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_pont_ocr_campagne_brut.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Écriture du test léger (bloc 2/2)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_pont_ocr_campagne_brut.py", "old_string": "from tools.mesurer_pont_ocr_campagne_brut import (  # noqa: E402\n    CONTROLES_POOL, DOSSIER_TXT, MANIFESTE, construire_pool, executer_mesure,\n    inventaire_population, lire_ … [619 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_pont_ocr_campagne_brut.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_pont_ocr_campagne_brut.py", "old_string": "# --- SUITE ---", "new_string": "class TestDeuxTextesEtPool(unittest.TestCase):\n    def test_deux_textes_reels_et_pool(self):\n        lex = charger(LEX_META)\n        # petit  … [2364 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_pont_ocr_campagne_brut.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Correction d'une assertion et lancement du test léger

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_pont_ocr_campagne_brut.py", "old_string": "        self.assertIn(d1[\"controle_constante\"][\"taux\"], (0.0, 1.0))", "new_string": "        self.assertGreaterEqual(d1[\"controle_constante\"][\"taux\"], 0.0)\n        self … [61 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_pont_ocr_campagne_brut.py has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/tests/test_pont_ocr_campagne_brut.py", "description": "Run light unit tests"}`

  ```
[stderr]
test_deux_textes_reels_et_pool (__main__.TestDeuxTextesEtPool.test_deux_textes_reels_et_pool) ... /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/lexique_v14.py:73: ResourceWarning: unclosed file <_io.TextIOWrapper name='/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/lexique-v14-30k.meta.json' mode='r' encoding='utf-8'>
  meta = json.load(open(meta_chemin, encoding="utf-8"))
ResourceWarning: Enable tracemalloc to get the object allocation traceback
ok
test_inventaire_75_et_refus_nomme (__main__.TestProtocoleEtPopulation.test_inventaire_75_et_refus_nomme) ... ok
test_protocole_constantes_et_borne (__main__.TestProtocoleEtPopulation.test_protocole_constantes_et_borne) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.146s

OK
  ```

- **job_output** `{"job_id": "bash-2813", "wait": false}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Attente de la fin de la mesure complète

- **job_output** `{"job_id": "bash-2813", "wait": true, "timeout_ms": 90000}`

  ```
[population] 75 textes .txt non vides ; 59 avec observables ; refus sans .txt : ['4167db004ad76d13']
[pool 75] 4355 observables, 2070 succes, taux 0.4753 · caracteres 1247458 · mots contenu 119588 · couverture 0.0364
[controle table_permutee] nul 0.152 p 0.0001 tirages 10000
[controle atomes_melanges] nul 0.1676 p 0.0001 tirages 10000
[controle listes_melangees] nul 0.1553 p 0.0001 tirages 10000
[controle listes_echangees] nul 0.1543 p 0.0005 tirages 10000
[controle constante] atome ∃ -> LOCATE taux 0.1871 meilleur dhatu constant {'dhatu': 'COMM', 'taux': 0.2512, 'note': "borne haute d'un prédicteur constant : toujours en dessous du taux observé"}
[ecart termes_campagne_186] ref 0.477 vs brut 0.4753 (-0.17 pts)
[ecart termes_campagne_76_uniques] ref 0.4848 vs brut 0.4753 (-0.95 pts)
[ecart cegep_ocr_brut_francais] ref 0.5481 vs brut 0.4753 (-7.28 pts)
[duree] 53.04 s
JSON strict écrit : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n6-7-pont-campagne-brut.json (100117 octets)
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Extraction des statistiques par document et vérification d'état

- **bash** `{"command": "python3 - <<'EOF'\nimport json, statistics, pathlib\nd=json.load(open('reports/n6-7-pont-campagne-brut.json'))\njson.loads(json.dumps(d, allow_nan=False))\npop=d['population']; docs=d['documents']; p=d['pool_75']\nprint('entries', d['entrees']['artefact'], d['entrees']['table']['egale_a … [1484 caractères tronqués]`

  ```
entries {'meta': 'reports/lexique-v14-30k.meta.json', 'npz': 'reports/lexique-v14-30k.npz', 'mots': 22999, 'sha256_npz': 'aaa505f70c333eceb41782d3cf6eae2f1a082b6a84d7ac720cd3e1cb79fc0dae', 'sha256_meta': '3416c8010a12173a70153c142dbaf62414ddb64b89784e8534dd7fbb19ffc53e'} True {'dhatus': 7, 'mots_total': 132}
pop tronques 25 docs avec obs 59 sans 16
tronques noms sample ['02aa29c0d3a47a26.txt', '0776657a70f275eb.txt', '0a4f14f93e8d03a8.txt'] ...
sans obs ['00ef43742237f5ce.txt', '059f5a65f460e372.txt', '121a73e298ec947a.txt', '1c3e6ec58ae332c5.txt', '37c5164f1f454af4.txt', '4023af686a2331f8.txt', '4b29bcf8ab6b94b1.txt', '4d39e951f210e470.txt', '5d464305ecf61f8c.txt', '7743c6c93bc30284.txt', '7bbc5f6d909221d1.txt', '8ef50095bb005c25.txt', 'b21be3bd6dfa4535.txt', 'b3b8c11248dfb2b9.txt', 'c7aaf6bd4f2c6614.txt', 'd3fbb7489aed9813.txt']
char total fichiers 2650025 utilises 1247458
obs min/med/max 0 7 332
docs obs>0 59 taux min/med/max 0.0 0.3918 1.0
p<=0.05 31 p<=0.0001 2 p vals sample [0.0001, 0.0001, 0.0002, 0.0002, 0.0003] [1.0, 1.0, 1.0, 1.0, 1.0]
constant per doc values [0.0, 0.062, 0.0746, 0.0833, 0.0938, 0.1111, 0.1135, 0.1176, 0.1259, 0.1345, 0.1377, 0.1423, 0.1462, 0.15, 0.1524,
… [869 caractères tronqués]
  ```

- **bash** `{"command": "git status --short; echo ---; find tools -name '*mesurer_pont_ocr_campagne_brut*' -o -name 'test_pont_ocr_campagne_brut*.pyc' 2>/dev/null; ls work/n6-7-pont-brut 2>/dev/null || echo no-work-dir", "description": "Check git status and stray files"}`

  ```
M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/manques.md
 M reports/rapport-a6.2-int4-robustesse.md
 M tools/a62_flux_int6.py
?? journal/sessions/201e7664-6c13-43ee-a2d1-664215684df7/
?? reports/n6-7-pont-campagne-brut.json
?? tools/mesurer_pont_ocr_campagne_brut.py
?? tools/n4_multiseed.py
?? tools/tests/test_n4_multiseed.py
?? tools/tests/test_pont_ocr_campagne_brut.py
---
tools/__pycache__/mesurer_pont_ocr_campagne_brut.cpython-313.pyc
tools/mesurer_pont_ocr_campagne_brut.py
no-work-dir
  ```

### 🤖 Assistant

⏵ Vérification des listes FR et nettoyage du cache pyc

- **bash** `{"command": "python3 - <<'EOF'\nimport sys\nsys.path.insert(0,'.')\nfrom tools.dhatu_v14 import FRANCAIS, DHATUS\nprint('entrees', sum(len(FRANCAIS[d]) for d in DHATUS), 'uniques', len(set().union(*[FRANCAIS[d] for d in DHATUS])))\nEOF\nrm -f /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/__p … [398 caractères tronqués]`

  ```
entrees 132 uniques 128
pyc-removed
no-test-pyc
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche de rapport (première partie)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-pont-campagne-brut.md", "content": "# Pont dhātu × V14 sur les 75 textes OCR bruts de la campagne — 0,4753 contre 0,1520 (N6.7)\n\n> **Statut** : ✅ **mesuré le 2026-12-18** — mesure inédite sur les **75 textes OCR br … [9075 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-pont-campagne-brut.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction d'une coquille et validation finale

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-pont-campagne-brut.md", "old_string": "`tools/dhatu_v14.py` : `D HATUS`, `FRANCAIS`, `MAPPING`", "new_string": "`tools/dhatu_v14.py` : `DHATUS`, `FRANCAIS`, `MAPPING`"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-pont-campagne-brut.md has been updated successfully.
  ```

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 python3 tools/tests/test_pont_ocr_campagne_brut.py 2>&1 | tail -8; echo ---; python3 - <<'EOF'\nimport json\nd=json.load(open('reports/n6-7-pont-campagne-brut.json'))\ns=open('reports/n6-7-pont-campagne-brut.json',encoding='utf-8').read()\njson.loads(s)\nprint( … [481 caractères tronqués]`

  ```
ok
test_inventaire_75_et_refus_nomme (__main__.TestProtocoleEtPopulation.test_inventaire_75_et_refus_nomme) ... ok
test_protocole_constantes_et_borne (__main__.TestProtocoleEtPopulation.test_protocole_constantes_et_borne) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.146s

OK
---
json_ok 100117 octets docs 75 obs 4355 taux 0.4753 nul 0.152
---
10
---
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/manques.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
 M reports/rapport-a6.2-int4-robustesse.md
 M tools/a62_flux_int6.py
?? journal/sessions/201e7664-6c13-43ee-a2d1-664215684df7/
?? journal/sessions/a1627dff-05ac-4792-9bb8-06ede2e6c098/
?? journal/sessions/f1d0f1e3-3762-4cbb-8e6f-f6be6f1c6d69/
?? reports/n6-7-pont-campagne-brut.json
?? reports/rapport-n6-7-pont-campagne-brut.md
?? tools/mesurer_pont_ocr_campagne_brut.py
?? tools/n4_multiseed.py
?? tools/ocr_brut_diagnostic.py
?? tools/tests/test_n4_multiseed.py
?? tools/tests/test_pont_ocr_campagne_brut.py
  ```

### 🤖 Assistant

⏵ Envoi du résultat complet à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "N6.7 — pont dhātu×V14 mesuré sur les 75 textes OCR bruts de la campagne (work/n6-7-ocr-brut-campagne/*.txt) avec le protocole exact du pont FR, par import de tools/dhatu_v14_fr.py et tools/mesurer_pont_ocr_fr.py, sans modifier aucun fi … [2119 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — 75 textes OCR bruts de campagne : 4 355 observables, 2 070 succès, taux 0,4753 (pool) ; 59/75 textes avec ≥1 observable, 16 sans, 25 tronqués à 40 000 car. ; comparaisons : −0,17 pt vs termes top-600 (0,4770), −0,95 pt vs 76 uniques (0,4848), −7,28 pts vs CEGEP brut (0,5481).
2. fichiers — tools/mesurer_pont_ocr_campagne_brut.py ; tools/tests/test_pont_ocr_campagne_brut.py ; reports/rapport-n6-7-pont-campagne-brut.md ; reports/n6-7-pont-campagne-brut.json (100 117 o) ; aucun fichier existant modifié.
3. mesure — `python3 tools/mesurer_pont_ocr_campagne_brut.py --json reports/n6-7-pont-campagne-brut.json` → 4 355 obs, 2 070 succès, taux 0,4753, couverture 0,0364, 53,04 s ; `python3 tools/tests/test_pont_ocr_campagne_brut.py` → 3 tests, 0,15 s, OK.
4. contrôle négatif — 10 000 tirages, graine 20261203 : table permutée 0,1520 (p 0,0001), atomes mélangés 0,1676 (p 0,0001), listes mélangées 0,1553 (p 0,0001), listes échangées 0,1543 (p 0,0005), atome constant 0,1871, meilleur dhātu constant 0,2512 : tous échouent sous 0,4753.
5. ce qui pourrait le rendre faux — projection apprise (ridge), listes FRANÇAIS petites (128 mots uniques), sac de mots (le pont ne valide pas le sens), ré-OCR ≠ original sans WER, troncature 25/75 docs (47 % des caractères), 16/75 sans observable et langue `fra` héritée non revérifiée, p par document non corrigées, p conditionnel à la table déclarée.
6. limites — non testés : cosinus/vecteur global 7 dims, direction inverse, ordre/syntaxe/sens, fidélité OCR/WER, sensibilité clés normalisées sur ces 75 textes, comparaison anglaise recalculée ; refus `OCR_VIDE` id 4167db004ad76d13 (`001.0 f1556658616.pdf`, 40 p.) sans `.txt`.
7. prochaine action — intégrer 0,4753 comme référence brute N6.7, statuer sur le refus `OCR_VIDE` 4167db004ad76d13 puis clore N6.7.
8. diff d'état — en-cours : « N6.7 — Pont dhātu×V14 sur les 75 textes OCR bruts de campagne (tools/mesurer_pont_ocr_campagne_brut.py) : 4 355 observables, taux 0,4753 vs nul table 0,1520 (p 0,0001, 10 000 tirages) ; comparé à 0,4770 termes top-600 et 0,5481 CEGEP ; refus OCR_VIDE 4167db004ad76d13 nommé ; test 3/3 OK. »
9. commit — aucun (aucun git add).
10. blocage — aucun (refus nommé `OCR_VIDE`, id 4167db004ad76d13).

