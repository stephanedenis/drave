# Session DSH — relecture

- identifiant : `425aee4a-285a-40d5-b8f4-5cf6bdc334a7`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 11:24:11
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis jamais un fichier de plus de 100 lignes d'un coup ; utilise `sed -n 'a,bp'` et `grep -n 'def '` ; n'ouvre aucun gros JSON avec read. Écris l'outil tôt, puis itère.

OBJECTIF (pièce n°2 de N6.6f/v14) : écrire l'**adaptateur fins-de-mots natif → 14 degrés** manquant (voir `reports/rapport-rsn-preuve.md` §5, lignes ~139-180 via `sed -n '139,180p'`). Le natif est un modèle d'**octets** (`tools/ecart_natif_nipada.py`, classe `Natif` ~l.150-180 : `Natif(chemin)` et `.etats(ids)`), le décomposeur Panini tokenise en **mots** (`tools/rsn_atomes.py` fonction `surface`, ~l.76-125), et `tools/etats_mots.py` (~65 lignes, à lire) approxime les fins de mots par `SEPARATEURS`. Mesure le **désalignement** et fournis l'adaptateur : à partir d'un texte français, produire les bornes de mots en octets (spans) et les états natifs aux fins de mots, alignés sur les tokens du décomposeur ; mesurer sur 3 articles DUDH français (disponibles via le décomposeur ou `docs`/`data` ; vérifie leur localisation) : nombre de tokens des deux côtés, appariés, manquants/en trop, taux de désalignement, couverture des caractères ; comparer à l'approximation `SEPARATEURS`. Contrôles négatifs : texte mélangé/vide/UTF-8 multi-octets (les offsets doivent rester en octets, pas en caractères) ; refus nommé si décomposeur absent ; déterminisme. Mesure aussi si l'adaptateur permet de projeter les états natifs sur les 14 degrés V14 avec le lexique existant (`reports/lexique-v14-30k.npz`, `.meta.json` ; ne lis pas le npz avec read) ou indique honnêtement la pièce restante (checkpoint/calibration). Ne modifie PAS `rsn_atomes.py`, `etats_mots.py` ni `ecart_natif_nipada.py` ; ne commite pas, pas de git add.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/adaptateur_v14_mots.py`, `tools/tests/test_adaptateur_v14_mots.py`, `reports/rapport-adaptateur-v14-mots.md`, `reports/adaptateur-v14-mots.json`, `work/adaptateur-v14/`. Utilise `python3` (CPU) ou `~/gpu-env/bin/python` ; pas de GPU lourd. Si un modèle manque, écris le négatif/limite mesurée et le script rejouable.

LIVRABLE : outil + test(s) verts + fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict. Ne prétends pas que le chef bat le lexique ni que l'intégration est faite : cette pièce rend l'adaptateur **mesuré**.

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

⏵ Lecture du contexte ciblé (rapport, Natif, surface, etats_mots, DUDH)

- **bash** `{"command": "sed -n '139,180p' reports/rapport-rsn-preuve.md", "description": "Read section 5 of rsn preuve report"}`

  ```
## 5. Ce qui reste pour le chef `v14` (audit N6.3b3 / chef-v14*)

**Ce qui existe** : le lexique français consolidé (`reports/lexique-v14-30k.npz`, 0,86 Mo,
`meta.json`), la cible V14 française (`tools/v14_francais.py`, `reports/v14-lexique-fr.json`),
les corpus d'états du natif (`work/nuit-27-11/etats-mots.npz` : `X` mots×384, `offsets`, `Y` ;
`etats-2k.npz`, `paire-30k.json`) et du 3B (`work/sonde-3b/z_*`, `Y14_atomes.npy`), et les
scripts de banc (`tools/chef_v14.py`, `chef_v14_lectures.py`, `chef_v14_mlp.py`,
`chef_v14_mlp_torch.py`, `chef_v14_mots.py`, `chef_v14_3b.py`, `etats_mots.py`).

**Ce que les mesures disent (ne pas intégrer aujourd'hui)** :

| banc | résultat | conséquence |
|---|---|---|
| N6.3b3 (MLP numpy, lecture `mots`, 5 folds) | MRR 0,0193 ± 0,0037, corr **−0,006** ; nul 0,0175 | négatif, artefact de réglage |
| N6.3b3bis (MLP torch, dropout + arrêt précoce) | MRR 0,0209 ± 0,0029, corr **+0,088** ; nul 0,0168 | signal réel mais **sous le lexique** (0,0262, corr +0,162) |
| N6.3b4 (chef par mot + attention) | corr +0,078 / +0,068 ; nul MRR 0,0285 | la localité n'ajoute pas ; le MRR seul ment |
| N6.3 (chef 3B, FR→EN, 30 articles) | R² +0,390 / +0,293 (p 0,005) ;
… [3007 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'class \\|def ' tools/ecart_natif_nipada.py | head -60; echo '---'; wc -l tools/ecart_natif_nipada.py tools/rsn_atomes.py tools/etats_mots.py", "description": "List classes and functions in native tool"}`

  ```
56:def lire_articles(chemins, langues, n_articles):
73:def melange_mots(texte, graine):
79:def melange_caracteres(texte, graine):
86:def sans_ponctuation(texte):
90:def sans_diacritiques(texte):
95:def texte_de_meme_longueur(autres, n_octets):
114:def fenetre(texte, n_octets):
125:class Lecteur:
128:    def __init__(self, nom, vecteur, distance):
132:class PaniniV14:
135:    def __init__(self):
140:    def signature(self, texte, langue):
145:    def distance(a, b):
150:class Natif:
153:    def __init__(self, drvm):
159:    def etats(self, ids):
174:    def lectures(self, texte):
180:    def distance(a, b):
185:class PaniniDTP:
188:    def __init__(self, graphe):
193:    def restitue(self, texte):
202:def m1_profil(textes, lecteurs, graines, taille_fenetre=192):
250:def m2_restitution(dtp, articles, graine):
265:def m3_cout(chemin_drvm, chemin_graphe, lexicon_en):
279:def tableau_md(res):
300:def main():
---
  354 tools/ecart_natif_nipada.py
  264 tools/rsn_atomes.py
   67 tools/etats_mots.py
  685 total
  ```

- **bash** `{"command": "grep -n 'def ' tools/rsn_atomes.py; echo '---'; grep -n 'def ' tools/etats_mots.py", "description": "List functions in rsn_atomes and etats_mots"}`

  ```
56:def canonique(objet) -> str:
61:def sha(texte: str) -> str:
65:def charger_decomposeur():
76:def surface(decomp, texte: str) -> dict:
126:def corps(decomp, texte: str) -> dict:
161:def melange_mots(texte: str, graine: int) -> str:
167:def melange_caracteres(texte: str, graine: int) -> str:
173:def memes_degres(a: dict, b: dict, tolerance: float = 1e-5) -> bool:
179:def main():
---
29:def main():
  ```

- **bash** `{"command": "find . -iname '*dudh*' -o -iname '*droits*' 2>/dev/null | head -40; echo '---lexique---'; ls -la reports/lexique-v14-30k* 2>/dev/null; echo '---work---'; ls -la work/ 2>/dev/null | head -20", "description": "Locate DUDH files and lexicon artifacts"}`

  ```
./work/lot-100/docs/dudh-eng-0.rsn.json
./work/lot-100/docs/dudh-eng-1.rsn.json
./work/lot-100/docs/dudh-eng-2.rsn.json
./work/lot-100/docs/dudh-eng-3.rsn.json
./work/lot-100/docs/dudh-eng-4.rsn.json
./work/lot-100/docs/dudh-eng-5.rsn.json
./work/lot-100/docs/dudh-eng-6.rsn.json
./work/lot-100/docs/dudh-eng-7.rsn.json
./work/lot-100/docs/dudh-eng-8.rsn.json
./work/lot-100/docs/dudh-eng-9.rsn.json
./work/lot-100/docs/dudh-eng-10.rsn.json
./work/lot-100/docs/dudh-eng-11.rsn.json
./work/lot-100/docs/dudh-eng-12.rsn.json
./work/lot-100/docs/dudh-eng-13.rsn.json
./work/lot-100/docs/dudh-eng-14.rsn.json
./work/lot-100/docs/dudh-eng-15.rsn.json
./work/lot-100/docs/dudh-eng-16.rsn.json
./work/lot-100/docs/dudh-eng-17.rsn.json
./work/lot-100/docs/dudh-eng-18.rsn.json
./work/lot-100/docs/dudh-eng-19.rsn.json
./work/lot-100/docs/dudh-eng-20.rsn.json
./work/lot-100/docs/dudh-eng-21.rsn.json
./work/lot-100/docs/dudh-eng-22.rsn.json
./work/lot-100/docs/dudh-eng-23.rsn.json
./work/lot-100/docs/dudh-eng-24.rsn.json
./work/lot-100/docs/dudh-eng-25.rsn.json
./work/lot-100/docs/dudh-eng-26.rsn.json
./work/lot-100/docs/dudh-eng-27.rsn.json
./work/lot-100/docs/dudh-eng-28.rsn.json
./work/lot-100/docs/d
… [1913 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée du code natif, du décomposeur et des séparateurs

- **bash** `{"command": "sed -n '125,200p' tools/ecart_natif_nipada.py", "description": "Read Natif class implementation"}`

  ```
class Lecteur:
    """Une lecture du « sens » : un vecteur par texte et une distance entre vecteurs."""

    def __init__(self, nom, vecteur, distance):
        self.nom, self.vecteur, self.distance = nom, vecteur, distance


class PaniniV14:
    """La lecture « sens » de Panini : la signature V14 du projecteur v360 (EN/FR)."""

    def __init__(self):
        sys.path.insert(0, str(PANINI / "src"))
        from nipada.core.v14_projector_v360 import V14ProjectorV360
        self.p = V14ProjectorV360()

    def signature(self, texte, langue):
        s = self.p.project(texte, langue)
        return np.array([s.get(a, 0.0) for a in ATOMES], dtype=np.float64)

    @staticmethod
    def distance(a, b):
        """Variation totale (L1/2) entre deux signatures de masse 1."""
        return float(np.abs(a - b).sum() / 2.0)


class Natif:
    """La lecture « sens » de Drave : `z`, la moyenne des états cachés, et trois lectures."""

    def __init__(self, drvm):
        sys.path.insert(0, str(RACINE))
        from tools.drvm_infere import charger, _bloc, _linear
        self._bloc, self._linear = _bloc, _linear
        self.t, self.cfg, self.impls = charger(str(drvm))

    def etats(self, i
… [1813 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,130p' tools/rsn_atomes.py", "description": "Read rsn_atomes surface and helpers"}`

  ```
#!/usr/bin/env python3
"""rsn_atomes.py — le corps RSN à deux identités : le sac exact et l'ordre exact.

POURQUOI. La confrontation du natif et de Nipada a montré que les deux « sens » déclarés
manquent chacun la moitié de l'objet : la signature V14 est un **sac** (0,000 sur l'ordre),
et `z` ne sépare pas l'ordre du contenu. Ce banc construit le corps qui les réunit, et il
le teste :

  - **le sac** : les comptes d'atomes (entiers) → le **produit de premiers**
    `∏ p_a^{compte_a}` — exact, unique (théorème fondamental de l'arithmétique) ;
  - **l'ordre** : un atome (ou `·` pour un mot fonction) par token → le **hash** du corps —
    exact, et sensible à l'ordre ;
  - **l'annotation** : les degrés (14 flottants), la confiance, l'inconnu, la langue, la
    généalogie — **hors du hash** : c'est le chemin, pas l'invariant.

LES TESTS (contrôles négatifs compris).
  1. même texte **mélangé** : le produit est **identique** (le sac), le hash est
     **différent** (l'ordre), l'annotation est **identique** (les degrés sont un sac) ;
  2. **texte différent** : produit et hash différents ;
  3. **non-sens** (caractères mélangés) : taux d'`inconnu` élevé, produit vide ;
  4. **annotation h
… [4578 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,67p' tools/etats_mots.py", "description": "Read etats_mots full script"}`

  ```
#!/usr/bin/env python3
"""etats_mots.py — N6.3b4 : les états PAR MOT du natif (la lecture locale, pas la moyenne).

POURQUOI. Toutes les lectures testées (moyenne, dernière, max, fin de mot moyennée) sont des
**poolings** : elles écrasent les mots. Or un atome V14 est porté par un **mot** — la moyenne dilue.
Ce script sauve, pour chaque paire, l'état du natif à la **fin de chaque mot** (le dernier octet
avant un séparateur) : une matrice `(mots, 384)` par paire, aplatie avec des offsets. C'est l'entrée
du chef par token (N6.3b4) : un mot → 14 atomes, la paire = la somme des mots.

SORTIE. `work/nuit-27-11/etats-mots.npz` : `X` (mots × 384), `offsets` (paires + 1), `Y` (paires × 14),
et `etats-mots.docs.json` (les mots de chaque paire).

USAGE.
  python3 tools/etats_mots.py --paires 2000
"""
from __future__ import annotations

import argparse, json, pathlib, random, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.v14_francais import mots_fr
from tools.sonde_atomes import charger_decomposeur, signature_v14

SEPARATEURS = b" .,;:!?\n\t-'\"()"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
… [1660 caractères tronqués]
  ```

- **bash** `{"command": "grep -rln 'dudh-fra\\|Déclaration universelle\\|droits de l.homme' data docs --include='*.txt' --include='*.md' --include='*.json' 2>/dev/null | head -30; echo '---dirs---'; ls data/ 2>/dev/null | head; ls docs/ | head -30", "description": "Find French DUDH text corpus location"}`

  ```
[still running after 60000ms; moved to background job bash-2138]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **bash** `{"command": "cat reports/lexique-v14-30k.meta.json", "description": "Read lexicon metadata JSON"}`

  ```
{
 "format": "LEXVIE",
 "version": 0,
 "type": "lexique-v14",
 "npz": "lexique-v14-30k.npz",
 "sha256": "aaa505f70c333eceb41782d3cf6eae2f1a082b6a84d7ac720cd3e1cb79fc0dae",
 "mots": 22999,
 "atomes": 14,
 "quant": "float16",
 "provenance": "OpenSubtitles en-fr.tmx.gz → projections parallèles (N6.3a)",
 "ybar": [
  0.434549,
  0.025151,
  0.049861,
  0.003572,
  0.143049,
  0.055143,
  0.030144,
  0.018588,
  0.07613,
  0.082609,
  0.026937,
  0.037624,
  0.0002,
  0.002544
 ],
 "evaluation": {
  "note": "voir reports/rapport-lexique-consolide.md"
 }
}
  ```

### 🤖 Assistant

⏵ Recherche ciblée des articles DUDH et du modèle natif

- **job_kill** `{"job_id": "bash-2138", "reason": "Grep trop large, remplacé par glob"}`

  ```
requested cancellation of job bash-2138
  ```

- **glob** `{"pattern": "**/dudh*fra*"}`

  ```
work/lot-100/docs/dudh-fra-0.rsn.json
work/lot-100/docs/dudh-fra-1.rsn.json
work/lot-100/docs/dudh-fra-2.rsn.json
work/lot-100/docs/dudh-fra-3.rsn.json
work/lot-100/docs/dudh-fra-4.rsn.json
work/lot-100/docs/dudh-fra-5.rsn.json
work/lot-100/docs/dudh-fra-6.rsn.json
work/lot-100/docs/dudh-fra-7.rsn.json
work/lot-100/docs/dudh-fra-8.rsn.json
work/lot-100/docs/dudh-fra-9.rsn.json
work/lot-100/docs/dudh-fra-10.rsn.json
work/lot-100/docs/dudh-fra-11.rsn.json
work/lot-100/docs/dudh-fra-12.rsn.json
work/lot-100/docs/dudh-fra-13.rsn.json
work/lot-100/docs/dudh-fra-14.rsn.json
work/lot-100/docs/dudh-fra-15.rsn.json
work/lot-100/docs/dudh-fra-16.rsn.json
work/lot-100/docs/dudh-fra-17.rsn.json
work/lot-100/docs/dudh-fra-18.rsn.json
work/lot-100/docs/dudh-fra-19.rsn.json
work/lot-100/docs/dudh-fra-20.rsn.json
work/lot-100/docs/dudh-fra-21.rsn.json
work/lot-100/docs/dudh-fra-22.rsn.json
work/lot-100/docs/dudh-fra-23.rsn.json
work/lot-100/docs/dudh-fra-24.rsn.json
work/lot-100/docs/dudh-fra-25.rsn.json
work/lot-100/docs/dudh-fra-26.rsn.json
work/lot-100/docs/dudh-fra-27.rsn.json
work/lot-100/docs/dudh-fra-28.rsn.json
work/lot-100/docs/dudh-fra-29.rsn.json
work/lot-100/docs/dudh-fra-30.rsn.json
  ```

- **glob** `{"pattern": "data/**/*"}`

  ```
data/xnli/__MACOSX/XNLI-MT-1.0/multinli/._multinli.train.de.tsv
data/xnli/__MACOSX/XNLI-MT-1.0/multinli/._multinli.train.es.tsv
data/xnli/__MACOSX/XNLI-MT-1.0/multinli/._multinli.train.bg.tsv
data/xnli/__MACOSX/XNLI-MT-1.0/multinli/._multinli.train.ur.tsv
data/xnli/__MACOSX/XNLI-MT-1.0/multinli/._multinli.train.ar.tsv
data/xnli/__MACOSX/XNLI-MT-1.0/multinli/._multinli.train.tr.tsv
data/xnli/__MACOSX/XNLI-MT-1.0/multinli/._multinli.train.ru.tsv
data/xnli/__MACOSX/XNLI-MT-1.0/multinli/._multinli.train.fr.tsv
data/xnli/__MACOSX/XNLI-MT-1.0/multinli/._multinli.train.sw.tsv
data/xnli/__MACOSX/XNLI-MT-1.0/multinli/._multinli.train.el.tsv
data/xnli/__MACOSX/XNLI-MT-1.0/multinli/._multinli.train.hi.tsv
data/xnli/XNLI-MT-1.0/multinli/multinli.train.de.tsv
data/xnli/XNLI-MT-1.0/multinli/multinli.train.es.tsv
data/xnli/XNLI-MT-1.0/multinli/multinli.train.bg.tsv
data/xnli/XNLI-MT-1.0/multinli/multinli.train.ur.tsv
data/xnli/XNLI-MT-1.0/multinli/multinli.train.ar.tsv
data/xnli/XNLI-MT-1.0/multinli/multinli.train.tr.tsv
data/xnli/XNLI-MT-1.0/multinli/multinli.train.ru.tsv
data/xnli/XNLI-MT-1.0/multinli/multinli.train.fr.tsv
data/xnli/XNLI-MT-1.0/multinli/multinli.train.sw.tsv
data/xnli/XNLI-MT-1
… [2949 caractères tronqués]
  ```

- **bash** `{"command": "ls work/n2ac/ 2>/dev/null | head; echo '---nuit---'; ls work/nuit-27-11/ 2>/dev/null | head -20; echo '---panini---'; ls ../Panini-Research/src 2>/dev/null | head; ls ../Panini/research/src 2>/dev/null | head; ls ../Panini/src 2>/dev/null | head", "description": "Check model, corpus and … [15 caractères tronqués]`

  ```
absolu-pos1152.drvm
absolu-pos1152.log
absolu-pos1152.pt
absolu-pos1152.pt.json
agrege_fenetre.py
agrege_production.py
agrege_r11.py
cap-1147m-128.drvm
cap-1147m-128.log
cap-1147m-128.pt
---nuit---
campagne.done
chef-2k.log
chef-mots.log
chef-v14-2k.json
etats-2k.docs.json
etats-2k.npz
etats-mots.docs.json
etats-mots.log
etats-mots.npz
etats-mots-test.npz
folds-lex.log
folds.log
lectures.log
lexique-30k.log
lot100.log
mlp.log
nuit.log
ocr-campagne.log
ocr-install.log
paires-2k.json
---panini---
analysis
analyzers
api_server
cloud
collectors
core
corpus
dashboards
dhatu
documentation
analysis
analyzers
api_server
cloud
collectors
core
corpus
dashboards
dhatu
documentation
cloud
github_sync
__init__.py
modules
panini_engine
panini_engine.egg-info
__pycache__
  ```

- **bash** `{"command": "ls tools/tests/ | head -30; echo '---'; grep -n 'mots_fr\\|def ' tools/v14_francais.py | head -40", "description": "Inspect test directory and v14_francais functions"}`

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
test_a62_routage_appris.py
test_banc_palier1_v4.py
test_banc_performance.py
test_compteur_flux_hc.py
test_consignes_analogie.py
test_consignes_couverture.py
test_empaquetage.py
test_evaluer_strict.py
test_integrer_traductions_de.py
test_modele_natif_3_niveaux_holdout.py
test_modele_natif_3_niveaux.py
test_moteur.py
test_n1_decodage_roles.py
test_n1_neural_adapter.py
---
53:def mots_fr(texte: str) -> list[str]:
58:def charger():
64:def construire_lexique(docs, Y, vocab_index, train):
79:def predire(doc, Ybar, L, vocab_index):
93:def correlation_centree(P, Y):
104:def mrr(P, Y, bloc: int = 256) -> float:
117:def main():
139:        docs.append(mots_fr(fr))
195:        def matrice(indices):
  ```

### 🤖 Assistant

⏵ Vérification du corpus UDHR, du modèle natif et des conventions de test

- **bash** `{"command": "ls -la work/n2ac/mix1024-60k.drvm work/n2ac/*.drvm 2>/dev/null | head; echo '---udhr---'; ls -la data/udhr/; wc -l data/udhr/articles.jsonl data/udhr/articles_propres.jsonl data/udhr/udhr_fra_train.txt 2>/dev/null", "description": "Check drvm model and UDHR files"}`

  ```
-rw-r--r--. 1 stephane stephane 137224476  2 nov 17:31 work/n2ac/absolu-pos1152.drvm
-rw-r--r--. 1 stephane stephane  47283932  3 nov 04:04 work/n2ac/cap-1147m-128.drvm
-rw-r--r--. 1 stephane stephane  47283932  3 nov 03:33 work/n2ac/cap-1147m-512.drvm
-rw-r--r--. 1 stephane stephane  86612892  3 nov 03:55 work/n2ac/cap-2165m-128.drvm
-rw-r--r--. 1 stephane stephane  86612892  3 nov 03:26 work/n2ac/cap-2165m-512.drvm
-rw-r--r--. 1 stephane stephane 293486236 21 nov 22:50 work/n2ac/mix1024-100m-30k.drvm
-rw-r--r--. 1 stephane stephane 293485916 17 nov 09:57 work/n2ac/mix1024-100m.drvm
-rw-r--r--. 1 stephane stephane 293486236 22 nov 05:17 work/n2ac/mix1024-100m-palier1-3k.drvm
-rw-r--r--. 1 stephane stephane 293486236 22 nov 04:40 work/n2ac/mix1024-100m-palier1.drvm
-rw-r--r--. 1 stephane stephane 137224476  3 nov 02:45 work/n2ac/mix1024-30k.drvm
---udhr---
total 19588
drwxr-xr-x. 1 stephane stephane     502 25 oct 00:01 .
drwxr-xr-x. 1 stephane stephane    2784  1 déc 15:02 ..
-rw-r--r--. 1 stephane stephane 7661342 17 oct 23:14 articles.jsonl
-rw-r--r--. 1 stephane stephane 6481755 17 oct 23:14 articles_propres.jsonl
-rw-r--r--. 1 stephane stephane    8286 17 oct 23:49 _eng.txt
dr
… [1143 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '40,115p' tools/v14_francais.py; echo '---sonde---'; grep -n 'def charger_decomposeur\\|def signature_v14' tools/sonde_atomes.py; sed -n \"$(grep -n 'def charger_decomposeur' tools/sonde_atomes.py | cut -d: -f1),+25p\" tools/sonde_atomes.py", "description": "Read mots_fr, lexicon … [30 caractères tronqués]`

  ```
RACINE = pathlib.Path(__file__).resolve().parent.parent
ATOMES = ["∃", "∆", "∼", "↗", "⊙", "⧖", "◇", "№", "⊕", "⊗", "λ", "⊞", "≍", "≡"]
STOP = set("""le la les un une des du de d l et ou mais donc or ni car que qui quoi dont à a au aux
en dans par pour sur sous avec sans chez vers entre est sont était étaient être avoir ont a ai as
avons avez soit ce cet cette ces son sa ses leur leurs il elle ils elles on nous vous je tu se s ne n
pas plus moins très tout tous toute toutes autre autres même aussi comme y c c'est j j'ai qu qu'il
qu'elle n'y d'un d'une l'on peut doit faut va vas vais allons allez fait faire dit dire moi toi lui
eux mon ma mes ton ta tes notre votre nos vos leurs celui celle ceux celles ça cela ceci oui non
alors quand comment pourquoi où bien encore déjà toujours jamais rien personne quelque quelques
chaque plusieurs deux trois quatre cinq six sept huit neuf dix cent mille""".split())


def mots_fr(texte: str) -> list[str]:
    return [w for w in re.findall(r"[a-zàâäéèêëîïôöùûüç'-]+", texte.lower())
            if len(w) > 2 and w not in STOP]


def charger():
    sys.path.insert(0, str(RACINE))
    from tools.sonde_atomes import charger_decomposeur, signature_v14
 
… [2915 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\np='data/udhr/articles.jsonl'\nfor i,l in enumerate(open(p,encoding='utf-8')):\n    if i<3:\n        o=json.loads(l)\n        print(i, list(o.keys()))\n        for k,v in o.items():\n            s=str(v)\n            print(' ',k,repr(s[:150]))\n    else: br … [77 caractères tronqués]`

  ```
0 ['fichier', 'iso3', 'nom', 'script', 'art', 'titre', 'texte']
  fichier 'udhr_007.xml'
  iso3 'cri'
  nom 'Sãotomense'
  script 'Latn'
  art '0'
  titre 'Préambule'
  texte "Punda dignidade di tudo nguê di mundu e dirêtu d'inem igual e andeji cu a na pô bêndê fa sá stê di liberdade, di justiça e di paz ni mundu; Punda fata"
1 ['fichier', 'iso3', 'nom', 'script', 'art', 'titre', 'texte']
  fichier 'udhr_007.xml'
  iso3 'cri'
  nom 'Sãotomense'
  script 'Latn'
  art '1'
  titre ''
  texte 'Tudu nguê di mundu ca nancê livli e igual ni dignidade e ni dirêtu. Punda nen ca pensá e nen tê cunxensa, selá nen fé tudu cuá cu tençón de lumón.'
2 ['fichier', 'iso3', 'nom', 'script', 'art', 'titre', 'texte']
  fichier 'udhr_007.xml'
  iso3 'cri'
  nom 'Sãotomense'
  script 'Latn'
  art '2'
  titre ''
  texte 'Tudu nguê ca pô flá ni dirêtu cu liberdade cu sa ploclamadu ni Declaraçón sé, sê distinçón, mó fala di laça, di côlô, di sexo, di lungua, di religiôn,'
  ```

- **bash** `{"command": "sed -n '1,60p' tools/tests/test_n1_neural_adapter.py; echo '---pytest?---'; ls tools/tests/__init__.py pytest.ini pyproject.toml setup.cfg 2>/dev/null; grep -rn 'pytest\\|unittest' tools/tests/test_n1_neural_adapter.py | head", "description": "Inspect test conventions"}`

  ```
#!/usr/bin/env python3
"""test_n1_neural_adapter.py — tests de N1Neural : repli, parse RSN1, contexte, intégration.

Sans GPU ni torch : le checkpoint réel est simulé par un faux générateur ; les chemins absents
ou factices vérifient le repli classique. Le test réel court vit dans work/n1-adapter/.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools.modele_natif_3niveaux import (  # noqa: E402
    ModeleNatif3Niveaux, N1Surface, N2RSN, RefusSurface, empreinte,
)
from tools.n1_neural_adapter import (  # noqa: E402
    AucunePredicationValide, N1Neural, SortieNeuraleMalformee, SortieNeuraleVide,
    construire_modele, occurrences_depuis_compact,
)


class FauxNeural(N1Neural):
    """N1Neural sans torch : génération fixée ou par texte, chargement considéré réussi."""

    def __init__(self, sortie=None, erreurs=None, par_texte=None, charge=True):
        super().__init__(chemin_modele=None)
        self._sortie = sortie if sortie is not None else "RSN1|agent=le chat>dort"
        self._erreurs = erreurs
        self._par_texte =
… [998 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,30p' reports/rapport-lexique-consolide.md 2>/dev/null; echo '---v14 lexique json---'; python3 - <<'PY'\nimport json\np='reports/v14-lexique-fr.json'\ntry:\n    o=json.load(open(p,encoding='utf-8'))\n    print(type(o), list(o.keys())[:10] if isinstance(o,dict) else len(o))\n    … [193 caractères tronqués]`

  ```
# Le lexique V14 français consolidé — artefact, jeu caché, 5 folds, transfert

> **Ligne de roadmap** : **N6.3a** (les trois mondes) · **Date** : 2026-11-28
> **Verdict** : ✅ **le lexique est devenu un instrument.** Il a maintenant un **artefact** versionné
> et refusable (22 999 mots, **0,86 Mo**, float16, sha256, Ȳ), un **jeu de données caché** (30 000
> paires + cibles + mots, empreinté), une évaluation **5 folds** honnête (centroïde corr. **0,342** ;
> ridge λ=1 : corr. **0,340**, MRR **0,0141** — **84×** le hasard), un **transfert hors domaine**
> mesuré (Verne : corr. **0,220** contre **0,067** pour la constante, couverture **68 %**), et un
> **contrôle de quantification** exact (float16 = float32 au bit de la métrique près). ⚠️ **Une fuite
> a été trouvée et corrigée** : le JSON sauvegardé par `v14_francais.py` est le centroïde **plein**
> (le bloc « top mots » écrase le vocabulaire) — l'évaluer sur son propre test donne 0,665, un chiffre
> faux ; l'évaluation honnête est le **5 folds** (procédure) et le **transfert** (artefact sur un
> corpus jamais vu).
> **Dispositif** : `tools/preparer_lexique.py` (le cache), `tools/lexique_v14.py` (l'artefact),
> `tools/lexique_folds.py
… [1819 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du modèle 60k, des articles français UDHR et du format des tokens

- **bash** `{"command": "ls -la work/n2ac/ | grep -E '60k|mix1024' | head -20", "description": "Locate exact mix1024-60k drvm file"}`

  ```
-rwxr-xr-x. 1 stephane stephane       889  3 nov 18:22 chaine_kd_60k.sh
-rwxr-xr-x. 1 stephane stephane       737  3 nov 13:36 chaine_prod1024_60k.sh
-rw-r--r--. 1 stephane stephane       427  3 nov 02:51 eval-mix1024-30k.json
-rw-r--r--. 1 stephane stephane       426  3 nov 17:29 eval-mix1024-60k.json
-rw-r--r--. 1 stephane stephane       427  2 nov 21:56 eval-mix1024-7.5k.json
-rw-r--r--. 1 stephane stephane         0  3 nov 18:22 kd60k.out
-rw-r--r--. 1 stephane stephane       252  3 nov 18:38 miroir-mix1024-60k.json
-rw-r--r--. 1 stephane stephane 293486236 21 nov 22:50 mix1024-100m-30k.drvm
-rw-r--r--. 1 stephane stephane 293510446 21 nov 22:50 mix1024-100m-30k.pt
-rw-r--r--. 1 stephane stephane       731 21 nov 22:50 mix1024-100m-30k.pt.json
-rw-r--r--. 1 stephane stephane 293509850 22 nov 00:54 mix1024-100m-3k.pt
-rw-r--r--. 1 stephane stephane 293485916 17 nov 09:57 mix1024-100m.drvm
-rw-r--r--. 1 stephane stephane 293486236 22 nov 05:17 mix1024-100m-palier1-3k.drvm
-rw-r--r--. 1 stephane stephane 293511441 22 nov 05:17 mix1024-100m-palier1-3k.pt
-rw-r--r--. 1 stephane stephane       749 22 nov 05:17 mix1024-100m-palier1-3k.pt.json
-rw-r--r--. 1 stephane stephane 293486236 
… [348 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nn=0\nwith open('data/udhr/articles.jsonl',encoding='utf-8') as f:\n    for l in f:\n        o=json.loads(l)\n        if o.get('iso3')=='fra':\n            print(o['art'], repr(o['titre']), len(o['texte']), repr(o['texte'][:160]))\n            n+=1\n        … [232 caractères tronqués]`

  ```
0 'Préambule' 2212 'Considérant que la reconnaissance de la dignité inhérente à tous les membres de la famille humaine et de leurs droits égaux et inaliénables constitue le fondeme'
1 '' 186 'Tous les êtres humains naissent libres et égaux en dignité et en droits. Ils sont doués de raison et de conscience et doivent agir les uns envers les autres dan'
2 '' 623 'Chacun peut se prévaloir de tous les droits et de toutes les libertés proclamés dans la présente Déclaration, sans distinction aucune, notamment de race, de cou'
3 '' 75 'Tout individu a droit à la vie, à la liberté et à la sûreté de sa personne.'
4 '' 126 'Nul ne sera tenu en esclavage ni en servitude ; l’esclavage et la traite des esclaves sont interdits sous toutes leurs formes.'
5 '' 96 'Nul ne sera soumis à la torture, ni à des peines ou traitements cruels, inhumains ou dégradants.'
6 '' 81 'Chacun a le droit à la reconnaissance en tous lieux de sa personnalité juridique.'
7 '' 253 'Tous sont égaux devant la loi et ont droit sans distinction à une égale protection de la loi. Tous ont droit à une protection égale contre toute discrimination '
8 '' 197 'Toute personne a droit à un recours effectif devant les juridictions 
… [2036 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn 'class MultiLevelDecomposer\\|def decompose' ../Panini-Research/src/nipada/compute/multilevel_decomposer.py ../Panini/research/src/nipada/compute/multilevel_decomposer.py 2>/dev/null | head; echo '---'; grep -rn 'tokens' ../Panini-Research/src/nipada/compute/multilevel_decompos … [98 caractères tronqués]`

  ```
../Panini-Research/src/nipada/compute/multilevel_decomposer.py:673:class MultiLevelDecomposer:
../Panini-Research/src/nipada/compute/multilevel_decomposer.py:683:    def decompose(self, text: str) -> DecompositionResult:
../Panini/research/src/nipada/compute/multilevel_decomposer.py:673:class MultiLevelDecomposer:
../Panini/research/src/nipada/compute/multilevel_decomposer.py:683:    def decompose(self, text: str) -> DecompositionResult:
---
142:def morphology_layer(tokens: list[str]) -> list[dict]:
153:    for tok in tokens:
215:def syntax_layer(tokens: list[str], morph_results: list[dict]) -> list[dict]:
218:    n = len(tokens)
227:        elif m.get('is_function') and tokens[i].lower() in {'is','are','was','were','be','been','being','has','have','had','can','will','would','could','should','may','might','must','do','does','did'}:
233:    for i, tok in enumerate(tokens):
387:def pragmatics_layer(tokens: list[str], syntax_results: list[dict], full_text: str) -> list[dict]:
390:    n = len(tokens)
396:    starts_with_wh = tokens[0].lower() in {'what','why','how','when','where','who','which'} if tokens else False
398:    for i, tok in enumerate(tokens):
458:def context_layer(tokens: 
… [462 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport numpy as np\nz=np.load('reports/lexique-v14-30k.npz', allow_pickle=False)\nprint('keys', list(z.keys()))\nfor k in z.keys():\n    a=z[k]\n    print(k, a.shape, a.dtype, ('min %.4f max %.4f'%(float(a.min()), float(a.max()))) if a.size else '')\nPY", "description" … [60 caractères tronqués]`

  ```
keys ['poids', 'mots']
poids (22999, 14) float16 min -0.4348 max 0.7720
mots (212237,) uint8 min 10.0000 max 195.0000
  ```

- **bash** `{"command": "grep -rln 'dudh' reports/*.md reports/*.json 2>/dev/null | head -20; echo '---refs---'; grep -rn 'DUDH.*3\\|3 articles' reports/rapport-rsn-preuve.md | head -20", "description": "Find references to DUDH three articles"}`

  ```
reports/journee-17-12-autonomie.json
reports/lot-100.json
---refs---
20:> `tools/tests/cic/corpus_dor_cic_v1.json` ; DUDH anglaise articles 1–3 pour la composition.
29:> décomposeur Python, pas le chef `v14` du natif ; la composition testée porte sur 3 articles
82:**Composition `identite,flou,preuve` (DUDH anglaise, articles 1–3, preuve `eq(2,2)`)** :
164:| **tête de calibration** du port `v14` | aucun chef ne produit `degres` normalisés + `inconnu`/`couverture`/`confiance` ni `statut_l3` à τ_haut = 0,01 ; les bancs mesurent corr/MRR sur des paires, pas le contrat RSN | oui — définir la calibration sur 3 articles DUDH et mesurer l'écart au lexique |
167:| **test de non-régression du remplacement** | remplacer l'instrument changerait les degrés, donc les documents RSN et les hashes des 3 articles ; aucun golden v14 signé n'existe | oui — un golden + un `statut_l3` calibré et un test de refus si couverture incomplète |
190:5. **Composition** : une seule preuve (`eq(2,2)`) et 3 articles anglais ; pas de preuve
  ```

### 🤖 Assistant

⏵ Vérification de la présence du modèle natif et du tokenizer du décomposeur

- **bash** `{"command": "find work -maxdepth 3 -name '*.drvm' -printf '%s %p\\n' 2>/dev/null | sort -n | tail -20", "description": "List all drvm model files with sizes"}`

  ```
567761564 work/n4/wf3.drvm
567761628 work/n2-clean-nuit/142m_lr2_rope_8k.drvm
567761628 work/n2-clean-nuit/142m_random_rope_8k.drvm
567761628 work/n2-clean-nuit/142m_rope_8k.drvm
567761628 work/nuit-26-11/q11.drvm
567761628 work/nuit-26-11/q12.drvm
567761628 work/nuit-26-11/q13.drvm
567761628 work/nuit-26-11/q14.drvm
567761628 work/nuit-26-11/q15.drvm
567761628 work/nuit-26-11/q16.drvm
567761628 work/nuit-26-11/q17.drvm
567761628 work/nuit-26-11/q18.drvm
567761628 work/nuit-26-11/q21.drvm
567761628 work/nuit-26-11/q22.drvm
567761628 work/nuit-26-11/q23.drvm
567761628 work/nuit-26-11/q24.drvm
567761628 work/nuit-26-11/q25.drvm
567761628 work/nuit-26-11/q26.drvm
567761628 work/nuit-26-11/q27.drvm
567761628 work/nuit-26-11/q28.drvm
  ```

- **bash** `{"command": "grep -rn 'drvm' tools/etats_mots.py tools/chef_v14*.py tools/rsn_atomes.py tools/ecart_natif_nipada.py 2>/dev/null | head -30; echo '---meta eval---'; cat work/n2ac/eval-mix1024-60k.json; echo; cat work/n2ac/miroir-mix1024-60k.json", "description": "Check drvm references and 60k evaluat … [14 caractères tronqués]`

  ```
tools/etats_mots.py:33:    ap.add_argument("--drvm", default=str(RACINE / "work/n2ac/mix1024-60k.drvm"))
tools/etats_mots.py:38:    natif = Natif(pathlib.Path(a.drvm))
tools/chef_v14_folds.py:40:    ap.add_argument("--drvm", default=str(RACINE / "work/n2ac/mix1024-60k.drvm"))
tools/chef_v14_folds.py:56:        natif = Natif(pathlib.Path(a.drvm))
tools/chef_v14_lectures.py:61:    ap.add_argument("--drvm", default=str(RACINE / "work/n2ac/mix1024-60k.drvm"))
tools/chef_v14_lectures.py:67:    natif = Natif(pathlib.Path(a.drvm))
tools/chef_v14.py:102:    ap.add_argument("--drvm", default=str(RACINE / "work/n2ac/mix1024-60k.drvm"))
tools/chef_v14.py:108:    natif = Natif(pathlib.Path(a.drvm))
tools/ecart_natif_nipada.py:153:    def __init__(self, drvm):
tools/ecart_natif_nipada.py:155:        from tools.drvm_infere import charger, _bloc, _linear
tools/ecart_natif_nipada.py:157:        self.t, self.cfg, self.impls = charger(str(drvm))
tools/ecart_natif_nipada.py:160:        """Passe avant jusqu'à la cellule de pensée — miroir de `drvm_infere.logits`."""
tools/ecart_natif_nipada.py:265:def m3_cout(chemin_drvm, chemin_graphe, lexicon_en):
tools/ecart_natif_nipada.py:268:        "natif": {"p
… [1205 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '660,760p' ../Panini-Research/src/nipada/compute/multilevel_decomposer.py", "description": "Read decompose implementation tokenization"}`

  ```
l1_morphology: list[dict]
    l2_syntax: list[dict]
    l3_v14: list[dict]
    l3b_qualia: list[dict]
    l4_lf: list[dict]
    l5_pragmatics: list[dict]
    l6_context: list[dict]
    total_atoms: int = 0
    atoms_per_token: float = 0.0
    global_tradition: dict = field(default_factory=dict)
    dominant_speech_act: str = 'declarative'


class MultiLevelDecomposer:
    """Self-contained multi-level fuzzy decomposer.
    No WordNet, no spaCy, no NLTK at runtime.
    Graph is loaded once from JSON (pre-built from any source).
    """
    
    def __init__(self, graph_path: str):
        self.v14_projector = V14Projector(graph_path)
        self.lexicon_en = self.v14_projector.lexicon_en
    
    def decompose(self, text: str) -> DecompositionResult:
        """Full multi-level decomposition: L1→L6."""
        tokens = [t for t in text.lower().replace('.', '').replace(',', '').split() if t.isalpha()]
        
        # L1: Morphology (pure rules, no dictionary)
        l1 = morphology_layer(tokens)
        
        # L2: Syntax (word order, roles)
        l2 = syntax_layer(tokens, l1)
        
        # L3: V14 projection (graph-based)
        l3 = self.v14_projector.project(tokens
… [2504 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'tokenize\\|re.findall\\|split(' ../Panini-Research/src/nipada/compute/multilevel_decomposer.py | head -30", "description": "Find tokenizer regex in decomposer"}`

  ```
685:        tokens = [t for t in text.lower().replace('.', '').replace(',', '').split() if t.isalpha()]
  ```

- **bash** `{"command": "sed -n '1,100p' reports/rapport-rsn-preuve.md", "description": "Read header and first section of rsn preuve report"}`

  ```
# N6.6f — le bloc `preuve` dans le moteur Python, la parité 42/42 avec le bloc séparé, et le chef v14 audité

> **Ligne de roadmap** : **N6.6f** (les trois mondes) · **Date** : 2026-12-17
> **Verdict** : ✅ **le bloc `preuve` est exécuté de bout en bout par le moteur Python** —
> `tools/rsn_blocs.py` (`--preuve`, `executer_preuve`) et `tools/drvm_infere.py`
> (`--rsn-preuve`, `--preuve-fichier`, `--rsn-blocs identite,flou,preuve`) — avec **42/42**
> accords (verdict **et** code) avec `tools/bloc_preuve.py`, **36/36** preuves altérées
> rejetées, **42/42** rejeux identiques, les **6** codes de refus du contrat à parité, une clé
> inconnue refusée **`PREUVE_CLE`** (code 3), et la composition **`identite,flou,preuve`** qui
> laisse le document RSN **inchangé** (`4cfe5c19…`, `47651c6e…`, `c3b41454…`) tout en liant le
> verdict au `sha256` du document. **18/18 contrôles**. Coût moyen du bloc : **4,38 ms**.
> **Ce qui n'est pas livré** : le noyau CIC n'est **pas porté en Rust** — le kind `preuve` est
> déclarable par le manifeste et `--rsn-blocs`, mais le moteur Rust le refuse **nommément**
> (`RSN_PREUVE_RUST`, code 3) ; la parité octet pour octet Rust/Python sur `preuve` reste à
> faire
… [6116 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche du modèle 60k et de l'API du lexique V14

- **bash** `{"command": "find /home/stephane/Data13TB/stephane/GitHub -maxdepth 5 -name '*60k*.drvm' -o -name '*mix1024-60k*' 2>/dev/null | head -20; echo '---log---'; tail -20 work/nuit-27-11/etats-mots.log 2>/dev/null; echo '---docs sizes---'; ls -la work/n2ac/mix1024-30k.drvm work/n2ac/mix1024-100m.drvm work … [82 caractères tronqués]`

  ```
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2w/big-60k.drvm
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2w/fr-60k.drvm
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2w/mix-60k.drvm
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2ac/mix1024-60k.log
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2ac/mix1024-60k.pt
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2ac/mix1024-60k.drvm
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2ac/mix1024-60k.pt.json
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2ac/eval-mix1024-60k.json
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2ac/miroir-mix1024-60k.json
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2ac/queue-mix1024-60k.json
---log---
[V14Projector] Loaded 7542 EN words, 57 MWEs
[mots] 200 paires, 2171 mots
[mots] 400 paires, 4550 mots
[mots] 600 paires, 6804 mots
[mots] 800 paires, 9156 mots
[mots] 1000 paires, 11315 mots
1000 paires · 11315 mots · X(11315, 384) → /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-27-11/etats-mots.npz
---docs sizes---
-rw-r--r--. 1 stephane stephane 293485916 17 nov 09:57 work/n2ac/mix1024-100m.drvm
-rw-r--r--. 1 stephane s
… [137 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'def charger\\|def _bloc\\|def _linear' tools/drvm_infere.py; sed -n \"$(grep -n 'def charger' tools/drvm_infere.py | head -1 | cut -d: -f1),+45p\" tools/drvm_infere.py", "description": "Read drvm_infere charger implementation"}`

  ```
32:def charger(chemin: str) -> tuple[dict[str, np.ndarray], dict]:
83:def _linear(x: np.ndarray, w: np.ndarray, b: np.ndarray | None,
89:def _linear_tuile(x: np.ndarray, w: np.ndarray) -> np.ndarray:
131:def _bloc(x: np.ndarray, t: dict, cfg: dict, i: int,
def charger(chemin: str) -> tuple[dict[str, np.ndarray], dict]:
    """Les tenseurs du DRVM en numpy (f32, les formes du manifeste) + la config.

    REFUS EXPLICITE. Ce moteur n'implémente qu'un profil (`defaut`). Un manifeste
    qui demande `bloque` ou `flou` est REFUSÉ, pas exécuté autrement : un moteur
    qui ignore le profil demandé rendrait des logits qui ne sont ceux d'aucune
    implémentation déclarée.
    """
    with read_drvm(chemin) as d:
        impls = [b.get("impl", "defaut")
                 for b in d.manifest["graph"]["blocks"] if b["kind"] == "local_mixer"]
        routes = d.manifest["graph"].get("routes", [])
        if routes:
            raise NotImplementedError(
                f"routes non exécutées par le moteur numpy : {len(routes)} route(s) "
                "(le moteur Rust les exécute ; celui-ci refuse au lieu de les ignorer)")
        refusees = sorted({v for v in impls if v not in IMPLS_MOTEUR_
… [1541 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'def \\|class ' tools/lexique_v14.py | head -40; echo '---'; sed -n '1,100p' tools/lexique_v14.py", "description": "Inspect lexicon artifact loader API"}`

  ```
30:def sha(p: pathlib.Path) -> str:
34:def construire(lexique: dict, npz: pathlib.Path, meta: pathlib.Path, provenance: str = "", ybar=None) -> dict:
50:def verifier(meta: dict, dossier: pathlib.Path | None = None) -> list[str]:
72:def charger(meta_chemin: pathlib.Path, avec_ybar: bool = False):
84:def autotest() -> int:
106:def main():
---
#!/usr/bin/env python3
"""lexique_v14.py — l'artefact du lexique V14 français : compact, empreinté, refusable.

POURQUOI. Le lexique de 30 000 paires pesait 6 Mo de JSON (22 999 mots × 14 flottants) et vivait
dans `work/`, non versionné. Un lexique qui n'est ni **compact**, ni **empreinté**, ni **refusable**
n'est pas un instrument : c'est un fichier. Ce module le range :

  FORMAT  un `.npz` (la matrice `poids` en **float16**, les `mots`) + un `.meta.json`
          (format, version, sha256 du npz, provenance, évaluation).
  REFUS   format inconnu, version inconnue, sha256 faux, forme incohérente (mots × 14).
  CHARGE  `charger()` vérifie l'empreinte, puis rend `{mot: {atome: float}}`.

SORTIE de `--construire` : `reports/lexique-v14-30k.npz` + `.meta.json`.

USAGE.
  python3 tools/lexique_v14.py --construire --source work/nuit-27-11/v14-lexiqu
… [3689 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\n# compare _fra.txt lines 1-3 with articles.jsonl fra 1-3\nlines=[l.rstrip('\\n') for l in open('data/udhr/_fra.txt',encoding='utf-8') if l.strip()]\narts={}\nwith open('data/udhr/articles.jsonl',encoding='utf-8') as f:\n    for l in f:\n        o=json.load … [473 caractères tronqués]`

  ```
1 txt len 186 json len 186 equal True
2 txt len 623 json len 623 equal True
3 txt len 75 json len 75 equal True
  ```

### 🤖 Assistant

⏵ Test de chargement du natif 60k et de sa passe avant sur un texte court

- **bash** `{"command": "ls -la work/n2ac/mix1024-60k.drvm; python3 - <<'PY'\nimport sys, time, pathlib\nsys.path.insert(0,'.')\nfrom tools.ecart_natif_nipada import Natif\nt0=time.time()\nn=Natif(pathlib.Path('work/n2ac/mix1024-60k.drvm'))\nprint('load', round(time.time()-t0,2),'s cfg=', n.cfg)\nids=list('éà'. … [247 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 137224476  3 nov 17:22 work/n2ac/mix1024-60k.drvm
load 0.49 s cfg= {'d_model': 384, 'early_blocks': [1, 3, 5], 'expert_hidden': 512, 'kind': 'drave-n0', 'kwta': 0.25, 'n_blocks': 6, 'n_experts': 8, 'n_heads': 4, 'thought_steps': 2, 'top_k': 2, 'vocab': 256, 'window': 1024}
etats (4, 384) float64 time 0.124
finite True
  ```

- **bash** `{"command": "sed -n '1,80p' tools/lexique_transfert.py 2>/dev/null | head -80; echo '---'; grep -n 'def ' tools/lexique_transfert.py | head", "description": "Inspect lexicon transfer script for projection usage"}`

  ```
#!/usr/bin/env python3
"""lexique_transfert.py — le lexique des sous-titres appliqué à Verne (un autre domaine).

POURQUOI. Le lexique V14 français est appris sur des sous-titres ; sa valeur hors domaine n'est pas
mesurée. Verne est aligné (`data/alignement/verne_fr_en.json`, 3 397 paires) : on applique le
lexique des sous-titres aux phrases françaises de Verne, on compare la signature prédite à la
signature anglaise de Verne, et on met en face **trois références** : la constante (le Ȳ des
sous-titres, sans lexique — le contrôle du décalage de domaine), le lexique **entraîné sur Verne**
(le plafond en domaine), et le hasard du retrieval.

SORTIE. `reports/lexique-transfert.json` et un tableau.

USAGE.
  python3 tools/lexique_transfert.py
"""
from __future__ import annotations

import argparse, json, pathlib, random, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.chef_v14 import corr_centree, mrr
from tools.lexique_v14 import ATOMES, charger
from tools.sonde_atomes import charger_decomposeur, signature_v14
from tools.v14_francais import construire_lexique, mots_fr, predire


def main():
    ap = argparse.Arg
… [2846 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/n6-6f-preuve/ 2>/dev/null | head -20; find work -maxdepth 3 \\( -name 'chef-v14*' -o -name '*chef*14*.npz' -o -name '*scalp*' \\) 2>/dev/null | head -20; echo '---etats-mots meta---'; ls -la work/nuit-27-11/etats-mots.npz work/nuit-27-11/etats-2k.npz 2>/dev/null", "descripti … [54 caractères tronqués]`

  ```
total 72
drwxr-xr-x. 1 stephane stephane   400 17 déc 09:23 .
drwxr-xr-x. 1 stephane stephane  8070 18 déc 11:24 ..
-rw-r--r--. 1 stephane stephane   170 17 déc 09:23 art1.txt
-rw-r--r--. 1 stephane stephane  2376 17 déc 09:18 base.json
-rw-r--r--. 1 stephane stephane  2766 17 déc 09:18 compose.json
-rw-r--r--. 1 stephane stephane   110 17 déc 09:23 entree-rust.json
-rw-r--r--. 1 stephane stephane    47 17 déc 09:18 err2.txt
-rw-r--r--. 1 stephane stephane    62 17 déc 09:18 err.txt
-rw-r--r--. 1 stephane stephane 12557 17 déc 09:23 mesurer.py
-rw-r--r--. 1 stephane stephane   139 17 déc 09:17 preuve-alteree.json
-rw-r--r--. 1 stephane stephane   151 17 déc 09:23 preuve-cle.json
-rw-r--r--. 1 stephane stephane    53 17 déc 09:17 preuve-malforme.json
-rw-r--r--. 1 stephane stephane    53 17 déc 09:23 preuve-mal.json
-rw-r--r--. 1 stephane stephane   139 17 déc 09:23 preuve-ok.json
-rw-r--r--. 1 stephane stephane  1523 17 déc 09:23 preuve-rsn-fausse.json
-rw-r--r--. 1 stephane stephane  4752 17 déc 09:21 rsn-blocs-regression.json
work/nuit-27-11/chef-v14-2k.json
work/chef-v14
---etats-mots meta---
-rw-r--r--. 1 stephane stephane 24801244 27 nov 22:15 work/nuit-27-11/etats-2k.npz
-rw-
… [80 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor i in (1,2,3):\n    pass\nlines=[l.strip() for l in open('data/udhr/_fra.txt',encoding='utf-8') if l.strip()]\nfor i in (0,1,2):\n    t=lines[i]\n    print(i+1, len(t), len(t.encode('utf-8')), repr(t))\nPY", "description": "Print French UDHR articles 1- … [16 caractères tronqués]`

  ```
1 186 191 'Tous les êtres humains naissent libres et égaux en dignité et en droits. Ils sont doués de raison et de conscience et doivent agir les uns envers les autres dans un esprit de fraternité.'
2 623 636 'Chacun peut se prévaloir de tous les droits et de toutes les libertés proclamés dans la présente Déclaration, sans distinction aucune, notamment de race, de couleur, de sexe, de langue, de religion, d’opinion politique ou de toute autre opinion, d’origine nationale ou sociale, de fortune, de naissance ou de toute autre situation. De plus, il ne sera fait aucune distinction fondée sur le statut politique, juridique ou international du pays ou du territoire dont une personne est ressortissante, que ce pays ou territoire soit indépendant, sous tutelle, non autonome ou soumis à une limitation quelconque de souveraineté.'
3 75 81 'Tout individu a droit à la vie, à la liberté et à la sûreté de sa personne.'
  ```

### 🤖 Assistant

⏵ Mesure rapide des tokens du décomposeur sur les 3 articles français

- **bash** `{"command": "python3 - <<'PY'\nimport sys,time,re\nsys.path.insert(0,'.')\nfrom tools.rsn_atomes import charger_decomposeur, surface\nlines=[l.strip() for l in open('data/udhr/_fra.txt',encoding='utf-8') if l.strip()]\nt0=time.time(); d,g=charger_decomposeur(); print('decomp load',round(time.time()- … [586 caractères tronqués]`

  ```
[V14Projector] Loaded 7542 EN words, 57 MWEs
decomp load 0.94
art 1 chars 186 bytes 191 decomp tokens 34 raw split 34 dropped [] surface jetons 34 inconnus 33 contenus 34
  tokens sample: ['tous', 'les', 'êtres', 'humains', 'naissent', 'libres', 'et', 'égaux', 'en', 'dignité'] ... ['dans', 'un', 'esprit', 'de', 'fraternité']
art 2 chars 623 bytes 636 decomp tokens 95 raw split 97 dropped ['d’opinion', 'd’origine'] surface jetons 95 inconnus 80 contenus 95
  tokens sample: ['chacun', 'peut', 'se', 'prévaloir', 'de', 'tous', 'les', 'droits', 'et', 'de'] ... ['une', 'limitation', 'quelconque', 'de', 'souveraineté']
art 3 chars 75 bytes 81 decomp tokens 17 raw split 17 dropped [] surface jetons 17 inconnus 12 contenus 16
  tokens sample: ['tout', 'individu', 'a', 'droit', 'à', 'la', 'vie', 'à', 'la', 'liberté'] ... ['la', 'sûreté', 'de', 'sa', 'personne']
  ```

- **bash** `{"command": "grep -n 'def ' tools/chef_v14.py | head -30; echo '---lexique tests---'; ls tools/tests/test_*lexique* 2>/dev/null; grep -rn 'pytest' pyproject.toml | head", "description": "Inspect chef_v14 functions and test config"}`

  ```
41:def charger_outils():
48:def corr_centree(P, Y):
59:def mrr(P, Y, bloc: int = 256) -> float:
72:def chef_ridge(Z_train, Y_train, Z_test, k: int, lam: float):
93:def main():
---lexique tests---
  ```

- **bash** `{"command": "sed -n '1,80p' pyproject.toml", "description": "Read pyproject test configuration"}`

  ```
[build-system]
requires = ["setuptools>=61"]
build-backend = "setuptools.build_meta"

[project]
name = "drave"
version = "0.1.0"
description = "Le point d'entrée produit du bloc linguistique de Drave."
requires-python = ">=3.10"
dependencies = []

[project.scripts]
drave = "tools.drave:main"

[tool.setuptools]
# Le paquet est un **namespace** (`tools/` n'a pas d'`__init__.py`) : on déclare les
# sous-ensembles dont le CLI a besoin. `tools.tests` reste un namespace implicite
# (son répertoire existe par `tools.tests.linguistique`) : on n'embarque pas les
# scripts de test, seulement les modules et les gold de la mesure.
packages = ["tools", "tools.llm", "tools.interactions", "tools.interfaces", "tools.cas_usage", "tools.structures", "tools.jeux", "tools.jeux.codecs", "tools.jeux.regles", "tools.tests.linguistique"]

[tool.setuptools.package-data]
# Les gold et l'artefact de profils sont **dans la roue** : `drave evaluer` et
# `drave profils` doivent marcher hors du dépôt. Le contrôle négatif (une roue
# amputée de ces fichiers) est décrit dans reports/rapport-roue.md et
# reports/rapport-profils.md : la mesure et la détection échouent alors en code 4,
# sans trace et sans stdout.
"t
… [381 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du format des tests existants et du checkpoint absent

- **bash** `{"command": "grep -n '^def test_\\|unittest\\|pytest\\|__main__' tools/tests/test_rsn_preuve.py 2>/dev/null | head -20; ls -la work/chef-v14/; echo '---pytest---'; python3 -m pytest --version 2>&1 | head -2", "description": "Check test style, empty checkpoint dir, pytest availability"}`

  ```
23:import unittest
42:class TestPreuveMoteur(unittest.TestCase):
176:    @unittest.skipUnless(RUST_BIN.exists(), "binaire Rust absent")
315:if __name__ == "__main__":
316:    unittest.main(verbosity=2)
total 84
drwxr-xr-x. 1 stephane stephane    56 18 déc 11:27 .
drwxr-xr-x. 1 stephane stephane  8070 18 déc 11:24 ..
-rw-r--r--. 1 stephane stephane 84765 18 déc 11:28 predictions-entrainement.npz
---pytest---
pytest 9.1.1
  ```

- **bash** `{"command": "grep -rn 'def test_\\|unittest' tools/tests/test_modele_natif_3_niveaux.py | head -10; tail -20 tools/tests/test_n1_neural_adapter.py", "description": "Inspect test execution pattern in existing tests"}`

  ```
assert deg.compteurs["classique"] == 3 and deg.compteurs["neurale"] == 0
    for i, r in enumerate(res_deg):
        assert r["preds"] == N1Surface().encoder_texte(textes[i], "s0")
    print("OK lot : voies et replis par phrase, compteurs cohérents")


def main():
    test_import_sans_torch()
    test_fallback_checkpoint_inexistant()
    test_fallback_checkpoint_factice()
    test_parse_compact_valide()
    test_fallback_sorties_invalides()
    test_determinisme_et_api()
    test_integration_modele_natif_faux_n1()
    test_batch_lot()
    print("N1 neural adapter : 8/8 tests OK (sans GPU)")


if __name__ == "__main__":
    main()
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys\nsys.path.insert(0,'.')\nfrom tools.rsn_atomes import charger_decomposeur, surface\nlines=[l.strip() for l in open('data/udhr/_fra.txt',encoding='utf-8') if l.strip()]\nd,_=charger_decomposeur()\nfor t in ['', '   ', 'a', 'é', '😀', 'é a', 'l\\'homme', 'café. … [356 caractères tronqués]`

  ```
[V14Projector] Loaded 7542 EN words, 57 MWEs
'' tokens [] jetons 0 degres_sum 0.0
'   ' tokens [] jetons 0 degres_sum 0.0
'a' tokens ['a'] jetons 1 degres_sum 0.0
'é' tokens ['é'] jetons 1 degres_sum 1.0
'😀' tokens [] jetons 0 degres_sum 0.0
'é a' tokens ['é', 'a'] jetons 2 degres_sum 1.0
"l'homme" tokens [] jetons 0 degres_sum 0.0
'café.' tokens ['café'] jetons 1 degres_sum 1.0
  ```

### 🤖 Assistant

⏵ Écriture de l'adaptateur fins-de-mots et de sa mesure

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/adaptateur_v14_mots.py", "content": "#!/usr/bin/env python3\n\"\"\"adaptateur_v14_mots.py — N6.6f pièce n°2 : fins-de-mots natif → 14 degrés V14.\n\nPOURQUOI. Le décomposeur Panini tokenise en **mots** (`rsn_atomes.surface` →\n`Mul … [39278 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/adaptateur_v14_mots.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction des contrôles de déterminisme avant le premier essai

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/adaptateur_v14_mots.py')\ns=p.read_text(encoding='utf-8')\nold='''    memes_etats = bool(np.array_equal(r1[\"_etats\"], r2[\"_etats\"]))\n    det_ok = (r1[\"etats_natifs\"][\"sha256\"] == r2[\"etats_natifs\"][\"sha256\"] == r1[\" … [2933 caractères tronqués]`

  ```
patched
  ```

### 🤖 Assistant

⏵ Exécution de la mesure complète sur les 3 articles DUDH français

- **bash** `{"command": "time python3 tools/adaptateur_v14_mots.py --json reports/adaptateur-v14-mots.json --work work/adaptateur-v14", "description": "Run adapter measurement tool on French UDHR articles", "timeoutMs": 300000}`

  ```
[V14Projector] Loaded 7542 EN words, 57 MWEs
{"ok": true, "json": "reports/adaptateur-v14-mots.json", "npz": "work/adaptateur-v14/etats-fins-mots-dudh.npz", "sha256_json": "57666e9d439fb9027cb402d828de7337a39201e96de6598284412553b342c1a2"}
[stderr]

real	1m11,414s
user	1m9,653s
sys	0m1,657s
  ```

### 🤖 Assistant

⏵ Inspection des métriques produites et des contrôles

- **bash** `{"command": "python3 - <<'PY'\nimport json\nr=json.load(open('reports/adaptateur-v14-mots.json',encoding='utf-8'))\nprint('keys', list(r.keys()))\nfor a in r['articles']:\n    print('\\n===',a['id'],'chars',a['caracteres'],'bytes',a['octets'],'decomp',a['decomposeur'])\n    for m in ('adapter','sepa … [922 caractères tronqués]`

  ```
keys ['articles', 'controles_negatifs', 'date', 'determinisme', 'dispositif', 'ligne_roadmap', 'limites', 'non_integration', 'projection_natif_vers_14', 'reproduction', 'schema', 'sorties_work', 'statut', 'version']

=== DUDH_fr_art_1 chars 186 bytes 191 decomp {'surface_confiances_moyenne': 0.416176, 'surface_contenus': 34, 'surface_inconnus': 33, 'surface_jetons': 34, 'tokens': 34}
adapter {'n_natif': 34, 'n_decomp': 34, 'apparies': 34, 'manquants_decomp': 0, 'en_trop_natif': 0, 'taux_desalignement': 0.0, 'couverture_caracteres': 0.811828, 'couverture_lettres': 1.0, 'couverture_octets': 0.816754, 'spans_valides': True, 'spans_ordonnes': True}
separateurs {'n_natif': 34, 'n_decomp': 34, 'apparies': 34, 'manquants_decomp': 0, 'en_trop_natif': 0, 'taux_desalignement': 0.0, 'couverture_caracteres': 0.811828, 'couverture_lettres': 1.0, 'couverture_octets': 0.816754, 'spans_valides': True, 'spans_ordonnes': True}
comparaison {'delta_apparies': 0, 'delta_couverture_caracteres': 0.0, 'delta_en_trop_natif': 0, 'delta_manquants_decomp': 0, 'delta_taux_desalignement': 0.0, 'delta_tokens_natif': 0}
lexique {'apparies_natif_decomp': 34, 'apparies_natif_lexique': 16, 'couverture_caracteres_mot
… [6868 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Profilage rapide de la passe native sur l'article 3

- **bash** `{"command": "python3 - <<'PY'\nimport sys,time,pathlib\nsys.path.insert(0,'.')\nfrom tools.ecart_natif_nipada import Natif\nn=Natif(pathlib.Path('work/n2ac/mix1024-60k.drvm'))\nfor k,t in enumerate([l.strip() for l in open('data/udhr/_fra.txt',encoding='utf-8') if l.strip()][:3],1):\n    ids=list(t. … [216 caractères tronqués]`

  ```
art 1 bytes 191 time 5.8 s
art 2 bytes 636 time 20.52 s
art 3 bytes 81 time 2.29 s
  ```

### 🤖 Assistant

⏵ Allègement du rejeu de déterminisme (article court) et correction du contrôle

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/adaptateur_v14_mots.py')\ns=p.read_text(encoding='utf-8')\nold='''    # 5. déterminisme : rejeu complet de l'article 1, états comparés bit à bit\n    art1 = charger_articles_dudh(n=1)[0][\"texte\"]\n    r1 = mesurer_article(\"det … [4420 caractères tronqués]`

  ```
patched
  ```

### 🤖 Assistant

⏵ Écriture des tests unitaires et d'intégration de l'adaptateur

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_adaptateur_v14_mots.py", "content": "#!/usr/bin/env python3\n\"\"\"test_adaptateur_v14_mots.py — tests de l'adaptateur fins-de-mots natif → 14 degrés.\n\nCouvre : spans en octets (UTF-8 multi-octets), texte vide/mélangé, … [12090 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_adaptateur_v14_mots.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Nouvelle exécution de la mesure avec déterminisme corrigé

- **bash** `{"command": "time python3 tools/adaptateur_v14_mots.py --json reports/adaptateur-v14-mots.json --work work/adaptateur-v14", "description": "Re-run full adapter measurement after determinism fix", "timeoutMs": 300000}`

  ```
[V14Projector] Loaded 7542 EN words, 57 MWEs
{"ok": true, "json": "reports/adaptateur-v14-mots.json", "npz": "work/adaptateur-v14/etats-fins-mots-dudh.npz", "sha256_json": "bef5ddcf100f6b976387d4f708fb83cef08f1808b0fc10201b8b6d1c9d4e641e"}
[stderr]

real	0m33,601s
user	0m33,265s
sys	0m0,319s
  ```

### 🤖 Assistant

⏵ Vérification des contrôles et exécution des tests

- **bash** `{"command": "python3 - <<'PY'\nimport json\nr=json.load(open('reports/adaptateur-v14-mots.json',encoding='utf-8'))\nfor k,v in r['controles_negatifs'].items():\n    print(k, 'ok=', v.get('ok'), {kk:vv for kk,vv in v.items() if kk in ('refus','sha256_etats_run1','sha256_etats_run2','rejeu_identique', … [169 caractères tronqués]`

  ```
decomposeur_absent ok= True {'refus': 'DECOMPOSEUR_ABSENT'}
determinisme ok= True {'rejeu_identique': True, 'sha256_etats_run1': '3c509d56de1bde961e83cec6b99f67e614248be49d344e443fed7984f7eabdb4', 'sha256_etats_run2': '3c509d56de1bde961e83cec6b99f67e614248be49d344e443fed7984f7eabdb4'}
texte_melange ok= True {'taux_desalignement': 0.0}
texte_vide ok= True {'taux_desalignement': 0.0}
utf8_multi_octets ok= True {'indices_etats': [1, 4, 10], 'spans_octets': [[0, 2], [3, 5], [6, 11]]}
determinisme global {'articles_rejoues': ['DUDH_fr_art_3'], 'note': "rejeu de l'article 3 (81 octets) ; les 3 articles ne sont pas repassés deux fois (coût CPU)", 'ok': True, 'rejeu_identique': True, 'sha256_etats_run1': '2599bffc678978077fb546e4f5402e6bf3c924a08f39fcadf349015ece93557d', 'sha256_etats_run2': '2599bffc678978077fb546e4f5402e6bf3c924a08f39fcadf349015ece93557d'}
  ```

- **bash** `{"command": "time python3 -m unittest tools.tests.test_adaptateur_v14_mots -v 2>&1 | tail -40", "description": "Run adapter unit and integration tests", "timeoutMs": 300000}`

  ```
test_article3_avec_natif_et_json_strict (tools.tests.test_adaptateur_v14_mots.TestIntegration.test_article3_avec_natif_et_json_strict) ... ok
test_etats_fins_de_mots_utf8_et_determinisme (tools.tests.test_adaptateur_v14_mots.TestIntegration.test_etats_fins_de_mots_utf8_et_determinisme) ... ok
test_texte_trop_long_refuse (tools.tests.test_adaptateur_v14_mots.TestIntegration.test_texte_trop_long_refuse) ... ok
test_vide_et_melange_adaptateur (tools.tests.test_adaptateur_v14_mots.TestIntegration.test_vide_et_melange_adaptateur) ... ok
test_decomposeur_absent_cli (tools.tests.test_adaptateur_v14_mots.TestRefus.test_decomposeur_absent_cli) ... ok
test_decomposeur_absent_nomme (tools.tests.test_adaptateur_v14_mots.TestRefus.test_decomposeur_absent_nomme) ... ok
test_texte_invalide (tools.tests.test_adaptateur_v14_mots.TestRefus.test_texte_invalide) ... ok
test_clitiques_apostrophes_et_ligature (tools.tests.test_adaptateur_v14_mots.TestTokenisation.test_clitiques_apostrophes_et_ligature) ... ok
test_determinisme_tokenisation (tools.tests.test_adaptateur_v14_mots.TestTokenisation.test_determinisme_tokenisation) ... ok
test_emoji_nest_pas_un_mot_et_ne_casse_pas_les_offsets (tools.tests.test
… [1610 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction de l'attente d'octets du test « Été »

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/tests/test_adaptateur_v14_mots.py')\ns=p.read_text(encoding='utf-8')\ns=s.replace('self.assertEqual(toks[0][\"span_octets\"], [0, 4])','self.assertEqual(toks[0][\"span_octets\"], [0, 5])')\np.write_text(s,encoding='utf-8')\nprint … [169 caractères tronqués]`

  ```
fixed
test_determinisme_tokenisation (tools.tests.test_adaptateur_v14_mots.TestTokenisation.test_determinisme_tokenisation) ... ok
test_emoji_nest_pas_un_mot_et_ne_casse_pas_les_offsets (tools.tests.test_adaptateur_v14_mots.TestTokenisation.test_emoji_nest_pas_un_mot_et_ne_casse_pas_les_offsets) ... ok
test_normalisation_minuscule_sans_toucher_offsets (tools.tests.test_adaptateur_v14_mots.TestTokenisation.test_normalisation_minuscule_sans_toucher_offsets) ... ok
test_separateurs_regle_et_limites (tools.tests.test_adaptateur_v14_mots.TestTokenisation.test_separateurs_regle_et_limites) ... ok
test_utf8_offsets_en_octets_pas_en_caracteres (tools.tests.test_adaptateur_v14_mots.TestTokenisation.test_utf8_offsets_en_octets_pas_en_caracteres) ... ok
test_vide_et_separateurs_seuls (tools.tests.test_adaptateur_v14_mots.TestTokenisation.test_vide_et_separateurs_seuls) ... ok

----------------------------------------------------------------------
Ran 18 tests in 5.187s

OK
[V14Projector] Loaded 7542 EN words, 57 MWEs
  ```

### 🤖 Assistant

⏵ Calcul des agrégats et vérification de l'état Git

- **bash** `{"command": "python3 - <<'PY'\nimport json\nr=json.load(open('reports/adaptateur-v14-mots.json',encoding='utf-8'))\narts=r['articles']\nfor m in ('adapter','separateurs'):\n    n_nat=sum(a[m]['n_natif'] for a in arts)\n    n_dec=sum(a[m]['n_decomp'] for a in arts)\n    app=sum(a[m]['apparies'] for a … [1545 caractères tronqués]`

  ```
adapter n_natif 150 n_dec 146 app 146 man 0 trop 4 taux 0.013514 cov_chars 0.791855
separateurs n_natif 148 n_dec 146 app 146 man 0 trop 2 taux 0.006803 cov_chars 0.791855
adapter letters 700 / 716 0.977654
separateurs letters 700 / 716 0.977654
total chars 884 bytes 908
lex totals 150 55 53
date 2026-12-18
2026-12-18
---git status---
 M docs/README.md
 M docs/implantation/plan-4-fpga-40g.md
 M docs/methode/continuite.md
 M docs/methode/mission.md
 M docs/methode/organisation-du-depot.md
 M docs/pilotage/README.md
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/backlog/index.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/interlingua-6-chantiers.md
 M docs/pilotage/manques.md
 M docs/pilotage/natif-plan.md
 M docs/pilotage/plan-interactions.md
 M docs/pilotage/roadmap-a-moteur.md
 M docs/pilotage/roadmap-n-natif.md
 M docs/pilotage/roadmap.md
 M docs/produit/interactions.md
 M docs/theorie/glossaire.md
 M docs/theorie/interactions-modules.md
 M docs/theorie/lecture-rapide.md
 M docs/theorie/modele-natif.md
 M docs/theorie/parcours.md
 M docs/theorie/trois-mondes.md
 M journal/README.md
 M 
… [1508 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche verdict et validation du JSON strict

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-adaptateur-v14-mots.md", "content": "# N6.6f — Adaptateur fins-de-mots natif → 14 degrés (pièce n°2)\n> **Ligne de roadmap** : N6.6f (les trois mondes, pièce n°2 de l'audit chef v14) · **Date** : 2026-12-18\n> **Verdict** … [10136 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-adaptateur-v14-mots.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Validation finale du JSON strict, des fichiers créés et du test vert

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib\np=pathlib.Path('reports/adaptateur-v14-mots.json')\ndef refus(x): raise ValueError('non strict: '+x)\nr=json.loads(p.read_text(encoding='utf-8'), parse_constant=refus)\nassert r['version']==1 and r['schema']=='drave.adaptateur-v14-mots'\nassert al … [670 caractères tronqués]`

  ```
JSON strict OK 37381 octets
controles ['decomposeur_absent', 'determinisme', 'texte_melange', 'texte_vide', 'utf8_multi_octets']
work ['etats-fins-mots-dudh.npz', 'mesure-copie.json']
---fiche 10 premieres lignes---
     1	# N6.6f — Adaptateur fins-de-mots natif → 14 degrés (pièce n°2)
     2	> **Ligne de roadmap** : N6.6f (les trois mondes, pièce n°2 de l'audit chef v14) · **Date** : 2026-12-18
     3	> **Verdict** : ✅ l'adaptateur est **mesuré** (bornes de mots en octets, états natifs aux fins de mots, alignement sur les tokens du décomposeur) — **pas intégré** ; aucune prétention que le chef bat le lexique.
     4	> **Chiffre** : 3 articles DUDH français : **150** mots adaptateur pour **146** tokens décomposeur, **146 appariés, 0 manquant, 4 en trop** (désalignement symétrique **1,351 %**, couverture des lettres **97,77 %**, des caractères **79,19 %**) ; `SEPARATEURS` : 148 tokens, 146 appariés, 2 en trop (**0,680 %**), mêmes tokens appariés mais 2 fins de mots internes perdues.
     5	> **Mesure** : art. 1 34/34 appariés (0 %) · art. 2 99 vs 95, 95 appariés, 4 en trop (2,062 %, lettres 96,85 %) · art. 3 17/17 (0 %) ; couverture caractères 81,18 % / 78,97 % / 76,00 % ; `SEPARATE
… [2091 caractères tronqués]
  ```

- **bash** `{"command": "python3 -m unittest tools.tests.test_adaptateur_v14_mots 2>&1 | tail -5", "description": "Re-run test suite for final green confirmation", "timeoutMs": 120000}`

  ```
----------------------------------------------------------------------
Ran 18 tests in 5.125s

OK
[V14Projector] Loaded 7542 EN words, 57 MWEs
  ```

### 🤖 Assistant

⏵ Envoi du résultat autoporteur à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "⏵ 1. fait — adaptateur fins-de-mots natif → 14 degrés mesuré (spans octets + états natifs 384 d + alignement décomposeur) sur 3 articles DUDH français : 150 mots vs 146 tokens, 146 appariés, 0 manquant, 4 en trop, désalignement 1,351 % … [2337 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — adaptateur fins-de-mots natif → 14 degrés mesuré (spans octets + états natifs 384 d + alignement décomposeur) sur 3 articles DUDH français : 150 mots vs 146 tokens, 146 appariés, 0 manquant, 4 en trop, désalignement 1,351 %, couverture lettres 97,77 %, caractères 79,19 % ; non intégré, aucune prétention chef > lexique.
2. fichiers — tools/adaptateur_v14_mots.py, tools/tests/test_adaptateur_v14_mots.py, reports/rapport-adaptateur-v14-mots.md, reports/adaptateur-v14-mots.json, work/adaptateur-v14/etats-fins-mots-dudh.npz (+ mesure-copie.json).
3. mesure — python3 tools/adaptateur_v14_mots.py --json reports/adaptateur-v14-mots.json --work work/adaptateur-v14 → art1 34/34 (0 %), art2 99 vs 95, 95 appariés, 4 en trop (2,062 %), art3 17/17 (0 %) ; SEPARATEURS 148 tokens, 146 appariés, 2 en trop (0,680 %), art2 97 vs 95 ; 18/18 tests verts ; JSON strict 37 381 octets.
4. contrôle négatif — texte vide 0 token/état, texte mélangé spans valides + rejeu identique, UTF-8 multi-octets é à café spans [[0,2],[3,5],[6,11]] indices [1,4,10] en octets, refus nommé DECOMPOSEUR_ABSENT (CLI code 3, aucun fichier écrit), déterminisme bit à bit art3 + texte court (sha256 identiques).
5. ce qui pourrait le rendre faux — corpus 3 articles DUDH seulement ; décomposeur filtre isalpha() et perd d’opinion/d’origine (adaptateur retrouve 4 mots lexicaux, dont opinion/origine couverts) ; taux symétrique pénalise l'adaptateur vs SEPARATEURS sur ce corpus propre ; fenêtre 1024 non découpée ; un seul modèle ; déterminisme complet des 3 articles non rejoué (coût CPU).
6. limites — non testé : autres corpus/domaines, autres .drvm, textes >1024 octets, modèles multi-langues ; projection état natif → 14 degrés indisponible (CHECKPOINT_CALIBRATION_ABSENTS : pas de tête 384→14 ni calibration dans cette pièce ; 150 états, 55 mots lexique, 53 paires alignées fournies ; projection lexicale de référence par article).
7. prochaine action — brancher un checkpoint 384→14 sérialisé + calibration (inconnu/couverture/confiance/statut_l3), tester la parité avec le décomposeur et un golden avant toute intégration ; ne pas modifier l'instrument tant que le chef ne bat pas le lexique.
8. diff d'état — N6.6f/v14 pièce n°2 : adaptateur fins-de-mots natif→14 degrés écrit et mesuré sur 3 articles DUDH fr (150 mots, 146 appariés, 4 en trop, 1,351 %) ; 18 tests verts ; projection native→14 reste checkpoint/calibration.
9. commit — aucun (pas de git add).
10. blocage — aucun ; pièce restante nommée : checkpoint/calibration pour la projection état natif → 14 degrés.

