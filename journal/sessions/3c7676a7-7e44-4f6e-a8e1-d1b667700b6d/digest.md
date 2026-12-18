# Session DSH — relecture

- identifiant : `3c7676a7-7e44-4f6e-a8e1-d1b667700b6d`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 11:28:35
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis chaque fichier que par extraits ≤ 80 lignes ; jamais de gros JSON/npz avec read (inspecte par `python3 -c`). Écris l'outil tôt.

OBJECTIF (pièce n°3 de N6.6f/v14) : écrire la **tête de calibration** manquante du port `v14` (voir `reports/rapport-rsn-preuve.md` §5, `sed -n '139,180p'` seulement, et `reports/rapport-flou-calibration.md` 25 premières lignes via `sed -n '1,25p'`). Aujourd'hui aucun chef ne produit `degres` normalisés + `inconnu`/`couverture`/`confiance` ni `statut_l3` à τ_haut = 0,01. Implémente `tools/calibration_v14.py` qui, à partir de degrés V14 par mot (entrée `{mot: {atome: float}}` ou matrice + mots), rend : `degres` normalisés (somme 1, 14 atomes), `couverture` (fraction des mots connus du lexique), `inconnu` (si couverture sous un seuil documenté ou mot hors lexique), `confiance`, et `statut_l3` au seuil `TAU_VRAI = 0,01` de `tools/rsn_atomes.py` (lis `grep -n 'TAU_VRAI\\|ATOMES\\|def ' tools/rsn_atomes.py` et `sed -n '76,126p'` pour le format d'annotation existant). Utilise le lexique consolidé existant `reports/lexique-v14-30k.npz` + `.meta.json` (charge-le via `tools/lexique_v14.py` / `charger`, vérifie le sha256) comme instrument ; mesure la calibration sur **3 articles DUDH français** (extrait de `data/udhr/articles_propres.jsonl` : iso3 `fra`, articles 1, 2, 3 — inspecte 1 ligne via python) : couverture, taux d'`inconnu`, distribution de `confiance`, statut L3, déterminisme ; contrôle négatif : texte mélangé / mots hors lexique → couverture 0 / `inconnu` élevé, entrée NaN/∞ refusée nommée, sha256 du lexique altéré refusé, JSON strict. Si le chef checkpoint `reports/chef-v14-mlp-torch.npz` existe déjà (un autre sous-agent le sérialise), tu peux le mentionner en limite/next, mais ne dépends pas de lui : la calibration doit marcher avec le lexique. Ne modifie aucun fichier existant ; ne commite pas, pas de git add ; CPU seulement.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/calibration_v14.py`, `tools/tests/test_calibration_v14.py`, `reports/rapport-calibration-v14.md`, `reports/calibration-v14.json`, `work/calibration-v14/`. Utilise `python3` ou `~/gpu-env/bin/python`.

LIVRABLE : outil + test(s) verts + fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict ; limites honnêtes (calibration sur lexique/proxy, pas de rôles/tokenisation, pas d'intégration dans le moteur). Ne prétends pas battre le lexique.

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

⏵ Inspection des prérequis (rapports, atomes, lexique, DUDH) par extraits ≤80 lignes

- **bash** `{"command": "sed -n '139,180p' reports/rapport-rsn-preuve.md", "description": "Read report excerpt lines 139-180"}`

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

- **bash** `{"command": "sed -n '1,25p' reports/rapport-flou-calibration.md", "description": "Read calibration report first 25 lines"}`

  ```
# La calibration floue — le degré est une confiance pour la présence, pas pour l'absence

> **Ligne de roadmap** : **N6.2c** (les trois mondes) · **Date** : 2026-11-27
> **Verdict** : ✅ **le degré est calibré pour la présence** : au-dessus de **0,02**, une perturbation
> d'un mot de contenu ne fait **jamais** basculer la présence d'un atome (**0/2 922**) ; en dessous de
> **0,005**, elle bascule **5,8 %** du temps. Le seuil Ł3 `vrai` se **mesure** : **τ_haut = 0,01**
> (la première tranche où le basculement passe sous 5 %). ⚠️ **L'absence ne se certifie pas** : aucune
> tranche n'atteint 50 % de basculements, donc un degré nul ne prouve pas `faux` — il faut la
> **couverture** pour trancher, et c'est exactement la règle `inconnu` du corps. ❌ **L'`inconnu` ne
> prédit pas l'instabilité** de l'article (ρ = **+0,19**, p = **0,29**, n = 30) : la corrélation
> `inconnu` → WER observée sur 5 articles ne se généralise pas à cette mesure.
> **Dispositif** : 30 articles de la DUDH anglaise ; 10 perturbations par article (un mot de contenu
> remplacé par un autre mot du corpus) ; le décomposeur à graphe (7 542 mots, MWE désactivés — voir
> [la fiche du format](rapport-format-rsn.md) § 6) ; l
… [802 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'TAU_VRAI\\|ATOMES\\|def ' tools/rsn_atomes.py; echo ---; sed -n '76,126p' tools/rsn_atomes.py", "description": "Inspect rsn_atomes constants and annotation format"}`

  ```
47:ATOMES = [("∃", 2), ("∆", 3), ("∼", 5), ("↗", 7), ("⊙", 11), ("⧖", 13), ("◇", 17),
49:PREMIER = dict(ATOMES)
50:SYMBOLE = {p: s for s, p in ATOMES}
52:TAU_VRAI = 0.01    # seuil Ł3 **mesuré** (flou-calibration, N6.2c) : 0/2 922 basculements au-dessus de 0,02 ;
56:def canonique(objet) -> str:
61:def sha(texte: str) -> str:
65:def charger_decomposeur():
76:def surface(decomp, texte: str) -> dict:
86:    comptes = {s: 0 for s, _ in ATOMES}
87:    degres = {s: 0.0 for s, _ in ATOMES}
126:def corps(decomp, texte: str) -> dict:
145:        "statut_l3": {a: ("vrai" if v >= TAU_VRAI else
161:def melange_mots(texte: str, graine: int) -> str:
167:def melange_caracteres(texte: str, graine: int) -> str:
173:def memes_degres(a: dict, b: dict, tolerance: float = 1e-5) -> bool:
179:def main():
235:        "primes": {s: p for s, p in ATOMES},
236:        "regles": {"glu": GLU, "tau_vrai": TAU_VRAI,
---
def surface(decomp, texte: str) -> dict:
    """L'INSTRUMENT : ce que la surface rend, avant les mondes M et F (N6.6f).

    Séparer la lecture de la surface de ses deux lectures garanties permet aux blocs
    `identite` (M : le corps exact, le produit, le hash) et `flou` (F : les degrés,
    l'i
… [1934 caractères tronqués]
  ```

- **bash** `{"command": "ls -la reports/lexique-v14-30k.npz reports/lexique-v14-30k.meta.json tools/lexique_v14.py reports/chef-v14-mlp-torch.npz 2>&1; echo ---; grep -n 'def \\|class \\|sha256\\|SHA256' tools/lexique_v14.py | head -60", "description": "Check lexique files and lexique_v14 API"}`

  ```
-rw-r--r--. 1 stephane stephane 509505 18 déc 11:28 reports/chef-v14-mlp-torch.npz
-rw-r--r--. 1 stephane stephane    559 28 nov 13:07 reports/lexique-v14-30k.meta.json
-rw-r--r--. 1 stephane stephane 856713 28 nov 13:07 reports/lexique-v14-30k.npz
-rw-r--r--. 1 stephane stephane   6251 28 nov 13:03 tools/lexique_v14.py
---
9:          (format, version, sha256 du npz, provenance, évaluation).
10:  REFUS   format inconnu, version inconnue, sha256 faux, forme incohérente (mots × 14).
30:def sha(p: pathlib.Path) -> str:
31:    return hashlib.sha256(p.read_bytes()).hexdigest()
34:def construire(lexique: dict, npz: pathlib.Path, meta: pathlib.Path, provenance: str = "", ybar=None) -> dict:
41:          "npz": npz.name, "sha256": sha(npz), "mots": len(mots), "atomes": len(ATOMES),
50:def verifier(meta: dict, dossier: pathlib.Path | None = None) -> list[str]:
61:    elif sha(npz) != meta.get("sha256"):
62:        e.append("LEX_SHA256")
72:def charger(meta_chemin: pathlib.Path, avec_ybar: bool = False):
84:def autotest() -> int:
96:        faux = {**m, "sha256": "0" * 64}
97:        r2 = "LEX_SHA256" in verifier(faux, t)
100:        faux = {**m, "npz": "court.npz", "sha256": sha(t / "court
… [222 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nwith open('data/udhr/articles_propres.jsonl') as f:\n    line=f.readline()\nprint(line[:1000])\n\"", "description": "Inspect one UDHR JSONL line"}`

  ```
{"fichier": "udhr_007.xml", "iso3": "cri", "nom": "Sãotomense", "script": "Latn", "art": 1, "texte": "Tudu nguê di mundu ca nancê livli e igual ni dignidade e ni dirêtu. Punda nen ca pensá e nen tê cunxensa, selá nen fé tudu cuá cu tençón de lumón.", "variante": "007"}
  ```

### 🤖 Assistant

⏵ Inspection du lexique, des articles fra et du format de statut_l3

- **bash** `{"command": "sed -n '1,75p' tools/rsn_atomes.py", "description": "Read rsn_atomes header and constants"}`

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
… [2101 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '126,170p' tools/rsn_atomes.py", "description": "Read rsn_atomes corps and statut_l3"}`

  ```
def corps(decomp, texte: str) -> dict:
    """Le corps exact + l'annotation floue d'un texte."""
    s = surface(decomp, texte)
    comptes, sequence, roles = s["comptes"], s["sequence"], s["roles"]
    inconnus, contenus, confiances = s["inconnus"], s["contenus"], s["confiances"]
    degres = s["degres"]
    produit = 1
    for a, n in comptes.items():
        if n:
            produit *= PREMIER[a] ** n
    body = {"version": 0, "atomes": {a: n for a, n in comptes.items() if n},
            "ordre": "".join(sequence), "niveaux": roles}
    annotation = {
        "degres": {a: round(v, 6) for a, v in degres.items()},
        "confiance": round(sum(confiances) / len(confiances), 4) if confiances else None,
        "inconnu": round(inconnus / max(contenus, 1), 4),
        "couverture": round(1.0 - inconnus / max(contenus, 1), 4),
        "fonction": round((s["jetons"] - contenus) / max(s["jetons"], 1), 4),
        "langue": "eng",
        "statut_l3": {a: ("vrai" if v >= TAU_VRAI else
                               ("inconnu" if inconnus else "faux"))
                      for a, v in degres.items()},
    }
    return {
        "jetons": s["jetons"], "contenus": contenus,
        "a
… [560 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' tools/lexique_v14.py; echo ---; sed -n '81,140p' tools/lexique_v14.py", "description": "Read lexique_v14 in two chunks"}`

  ```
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
  python3 tools/lexique_v14.py --construire --source work/nuit-27-11/v14-lexique-fr-30k.json
  python3 tools/lexique_v14.py --verifier reports/lexique-v14-30k.meta.json
  python3 tools/lexique_v14.py --autotest
"""
from __future__ import annotations

import argparse, base64, hashlib, json, pathlib, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
ATOMES = ["∃", "∆", "∼", "↗", "⊙", "⧖", "◇
… [4992 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nmeta=json.load(open('reports/lexique-v14-30k.meta.json'))\nprint('META:', json.dumps(meta, ensure_ascii=False, indent=1)[:1200])\nimport numpy as np, hashlib\nprint('sha file:', hashlib.sha256(open('reports/lexique-v14-30k.npz','rb').read()).hexdigest())\nz=n … [208 caractères tronqués]`

  ```
META: {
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
sha file: aaa505f70c333eceb41782d3cf6eae2f1a082b6a84d7ac720cd3e1cb79fc0dae
keys: ['poids', 'mots']
poids (22999, 14) float16
mots (212237,) uint8
  ```

- **bash** `{"command": "python3 -c \"\nimport json\narts=[]\nwith open('data/udhr/articles_propres.jsonl') as f:\n    for line in f:\n        o=json.loads(line)\n        if o.get('iso3')=='fra' and o.get('art') in (1,2,3):\n            arts.append(o)\nprint('count', len(arts))\nfor o in arts:\n    print(o['iso … [138 caractères tronqués]`

  ```
count 3
fra 1 Tous les êtres humains naissent libres et égaux en dignité et en droits. Ils sont doués de raison et de conscience et doivent agir les uns envers les autres dans un esprit de fraternité.
fra 2 Chacun peut se prévaloir de tous les droits et de toutes les libertés proclamés dans la présente Déclaration, sans distinction aucune, notamment de race, de couleur, de sexe, de langue, de religion, d’opinion politique ou de toute autre opinion, d’origine nationale ou sociale, de fortune, de naissance ou de toute autre situation. De plus, il ne sera fait aucune distinction fondée sur le statut politique, juridique ou international du pays ou du territoire dont une personne est ressortissante, qu
fra 3 Tout individu a droit à la vie, à la liberté et à la sûreté de sa personne.
keys dict_keys(['fichier', 'iso3', 'nom', 'script', 'art', 'texte', 'variante'])
  ```

### 🤖 Assistant

⏵ Repérage des conventions de tests et du format JSON existant

- **bash** `{"command": "ls tools/tests | head -30; echo ---; ls tools/tests | grep -i 'rsn\\|lexique\\|flou\\|calib'", "description": "List test files and related ones"}`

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
test_a62_flux_quant.py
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
---
test_n1_neural_rsn.py
test_rsn_noyau.py
test_rsn_preuve.py
test_rsn.py
  ```

- **bash** `{"command": "sed -n '179,258p' tools/rsn_atomes.py", "description": "Read rsn_atomes main output format"}`

  ```
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--articles", type=int, default=8)
    ap.add_argument("--graines", type=int, default=3)
    ap.add_argument("--json", default=str(RACINE / "reports/rsn-atomes.json"))
    a = ap.parse_args()

    decomp, graphe = charger_decomposeur()
    articles = {}
    for ligne in open(RACINE / "data/udhr/articles.jsonl", encoding="utf-8"):
        d = json.loads(ligne)
        if d.get("iso3") == "eng" and isinstance(d.get("art"), int) and 1 <= d["art"] <= a.articles:
            articles[d["art"]] = d["texte"]
    articles = dict(sorted(articles.items()))

    lignes = []
    for art, texte in articles.items():
        c0 = corps(decomp, texte)
        melanges = [corps(decomp, melange_mots(texte, g)) for g in range(a.graines)]
        non_sens = corps(decomp, melange_caracteres(texte, 0))
        # un autre article, comme contrôle de contenu
        autre_art = next((k for k in articles if k != art), None)
        autre = corps(decomp, articles[autre_art]) if autre_art else None
        # l'annotation hors du hash : perturber les degrés ne doit pas bouger le hash
        body_perturbe = json.loads(json.dumps(c0["body"]))
  
… [3659 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,60p' tools/tests/test_lexique_v14.py 2>/dev/null || true", "description": "Read lexique test style if present"}`

  ```
(no output)
  ```

- **bash** `{"command": "ls -la work/ | grep -i 'calib\\|n6-6f' ; ls -la work/calibration-v14 2>/dev/null || true; ls -la reports/ | grep -i 'calib\\|v14' | head -20", "description": "Check existing work dirs and reports"}`

  ```
drwxr-xr-x. 1 stephane stephane     400 17 déc 09:23 n6-6f-preuve
drwxr-xr-x. 1 stephane stephane      20 17 déc 10:01 n6-6f-preuve-rust
-rw-r--r--. 1 stephane stephane   24376 18 nov 21:56 banc-generation-v14.json
-rw-r--r--. 1 stephane stephane    1039 18 nov 21:56 banc-grammaticalite-v14.json
-rw-r--r--. 1 stephane stephane     742 27 nov 17:55 chef-v14-2k.json
-rw-r--r--. 1 stephane stephane    1724  4 déc 11:55 chef-v14-3b.json
-rw-r--r--. 1 stephane stephane    6455 18 déc 11:28 chef-v14-checkpoint.json
-rw-r--r--. 1 stephane stephane    3186 27 nov 22:18 chef-v14-folds.json
-rw-r--r--. 1 stephane stephane    1279 27 nov 18:58 chef-v14-lectures.json
-rw-r--r--. 1 stephane stephane    1242 28 nov 11:06 chef-v14-mlp.json
-rw-r--r--. 1 stephane stephane    1070 28 nov 11:25 chef-v14-mlp-torch.json
-rw-r--r--. 1 stephane stephane  122593 18 déc 11:28 chef-v14-mlp-torch.meta.json
-rw-r--r--. 1 stephane stephane  509505 18 déc 11:28 chef-v14-mlp-torch.npz
-rw-r--r--. 1 stephane stephane    1288 28 nov 12:08 chef-v14-mots.json
-rw-r--r--. 1 stephane stephane    5149 27 nov 15:59 flou-calibration.json
-rw-r--r--. 1 stephane stephane   66555 17 déc 10:18 inventaire-panini-v14.json
-rw
… [452 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Exploration de la couverture lexicale des articles fra avec tokenisation simple

- **bash** `{"command": "python3 -c \"\nimport importlib.util, pathlib, json, re\nspec = importlib.util.spec_from_file_location('lexique_v14','tools/lexique_v14.py')\nmod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)\nlex = mod.charger(pathlib.Path('reports/lexique-v14-30k.meta.json'))\n … [348 caractères tronqués]`

  ```
n mots 22999
exemples ["'club", "'directeur'", "'elegant", "'femme'", "'feuilles", "'forêt", "'groupe'", "'je", "'l'anneau", "'le", "'les", "'mamie", "'non'", "'p'", "'revanche'", "'sainte", "'sculpté", "'speedy'", "'toi", "'top"]
accents? ["'forêt", "'sculpté", "-j'espère", '-lumière', '-lâche-moi', '-peut-être', "-t'étais", '-ça', 'abandonné', 'abandonnée']
apostrophe? ["'club", "'directeur'", "'elegant", "'femme'", "'feuilles", "'forêt", "'groupe'", "'je", "'l'anneau", "'le"]
majuscules? []
  ```

- **bash** `{"command": "python3 -c \"\nimport json, re, pathlib, importlib.util, unicodedata\nspec = importlib.util.spec_from_file_location('lexique_v14','tools/lexique_v14.py')\nmod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)\nlex = mod.charger(pathlib.Path('reports/lexique-v14-30k.m … [688 caractères tronqués]`

  ```
art 1 tokens 34 connus 16 cov 0.471 types inconnus ['autres', 'dans', 'de', 'en', 'et', 'ils', 'les', 'sont', 'tous', 'un']
  sample tokens: ['tous', 'les', 'êtres', 'humains', 'naissent', 'libres', 'et', 'égaux', 'en', 'dignité', 'et', 'en', 'droits', 'ils', 'sont', 'doués', 'de', 'raison', 'et', 'de', 'conscience', 'et', 'doivent', 'agir', 'les']
art 2 tokens 97 connus 32 cov 0.33 types inconnus ['autonome', 'autre', 'ce', 'dans', 'de', 'dont', 'du', 'd’opinion', 'd’origine', 'est', 'et', 'fait', 'il', 'la', 'le', 'les', 'libertés', 'limitation', 'ne', 'non', 'notamment', 'ou', 'personne', 'peut', 'plus', 'proclamés', 'prévaloir', 'que', 'ressortissante', 'sans']
  sample tokens: ['chacun', 'peut', 'se', 'prévaloir', 'de', 'tous', 'les', 'droits', 'et', 'de', 'toutes', 'les', 'libertés', 'proclamés', 'dans', 'la', 'présente', 'déclaration', 'sans', 'distinction', 'aucune', 'notamment', 'de', 'race', 'de']
art 3 tokens 17 connus 5 cov 0.294 types inconnus ['a', 'de', 'et', 'la', 'personne', 'sa', 'tout', 'à']
  sample tokens: ['tout', 'individu', 'a', 'droit', 'à', 'la', 'vie', 'à', 'la', 'liberté', 'et', 'à', 'la', 'sûreté', 'de', 'sa', 'personne']
  ```

- **bash** `{"command": "python3 -c \"\nimport numpy as np, json\nz=np.load('reports/chef-v14-mlp-torch.npz', allow_pickle=False)\nprint('checkpoint keys:', list(z.keys()))\nfor k in z.keys():\n    print(k, z[k].shape, z[k].dtype)\n\" 2>&1 | head -20; echo ---; python3 -c \"\nimport json\nm=json.load(open('repo … [214 caractères tronqués]`

  ```
checkpoint keys: ['f0_w1', 'f0_b1', 'f0_w2', 'f0_b2', 'f0_x_mean', 'f0_x_std', 'f1_w1', 'f1_b1', 'f1_w2', 'f1_b2', 'f1_x_mean', 'f1_x_std', 'f2_w1', 'f2_b1', 'f2_w2', 'f2_b2', 'f2_x_mean', 'f2_x_std', 'f3_w1', 'f3_b1', 'f3_w2', 'f3_b2', 'f3_x_mean', 'f3_x_std', 'f4_w1', 'f4_b1', 'f4_w2', 'f4_b2', 'f4_x_mean', 'f4_x_std']
f0_w1 (64, 384) float32
f0_b1 (64,) float32
f0_w2 (14, 64) float32
f0_b2 (14,) float32
f0_x_mean (384,) float64
f0_x_std (384,) float64
f1_w1 (64, 384) float32
f1_b1 (64,) float32
f1_w2 (14, 64) float32
f1_b2 (14,) float32
f1_x_mean (384,) float64
f1_x_std (384,) float64
f2_w1 (64, 384) float32
f2_b1 (64,) float32
f2_w2 (14, 64) float32
f2_b2 (14,) float32
f2_x_mean (384,) float64
f2_x_std (384,) float64
f3_w1 (64, 384) float32
---
<class 'dict'> ['schema', 'version', 'date', 'chef', 'statut', 'sous_lexique', 'integre', 'fichier_npz', 'sha256', 'npz_taille_octets', 'dispositif', 'hyperparametres', 'scalers', 'par_fold', 'metriques', 'comparaison', 'reference_json', 'reference_json_identique', 'predictions_entrainement', 'tolerance_rechargement']
{"schema": "drave.chef-v14-mlp-torch.meta", "version": 1, "date": "2026-12-18", "chef": "v14-mlp-torch", "statut": "sous_
… [479 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des mots fonctionnels et de la nature du lexique

- **bash** `{"command": "python3 -c \"\nimport pathlib, importlib.util\nspec = importlib.util.spec_from_file_location('lexique_v14','tools/lexique_v14.py')\nmod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)\nlex = mod.charger(pathlib.Path('reports/lexique-v14-30k.meta.json'))\nfor w in [ … [384 caractères tronqués]`

  ```
le False
la False
les False
de False
des False
du False
un False
une False
et False
à False
a False
est False
sont False
dans False
que False
qui False
il False
ils False
elle False
elles False
se False
sa False
son False
ses False
tout False
tous False
droit True
droits True
homme True
êtres True
humains True
liberté True
libertés False
vie True
dignité True
raison True
conscience True
fraternité True
personne False
peuple True
nations True
  ```

- **bash** `{"command": "sed -n '1,25p' reports/rapport-lexique-consolide.md 2>/dev/null || ls reports | grep -i lexique", "description": "Read lexicon report opening lines"}`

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
… [994 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"lexique_v14\\|lexique-v14-30k\" tools/*.py reports/*.md 2>/dev/null | head -25", "description": "Find existing lexicon usages"}`

  ```
tools/banc_palier1_critere.py:98:    z = np.load(RACINE / "reports/lexique-v14-30k.npz", allow_pickle=True)
tools/banc_semantique.py:160:    from tools.lexique_v14 import charger
tools/banc_semantique.py:162:    lex, ybar = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
tools/dhatu_v14_fr.py:8:de repli, écartés. L'artefact [`lexique-v14-30k.npz`] change cela : 22 999 mots français, chacun
tools/dhatu_v14_fr.py:69:from tools.lexique_v14 import charger  # noqa: E402
tools/dhatu_v14_fr.py:80:META = RACINE_REPORTS / "lexique-v14-30k.meta.json"
tools/dhatu_v14_fr.py:81:NPZ = RACINE_REPORTS / "lexique-v14-30k.npz"
tools/dhatu_v14_fr.py:680:                "meta": "reports/lexique-v14-30k.meta.json",
tools/dhatu_v14_fr.py:682:                "npz": "reports/lexique-v14-30k.npz",
tools/dhatu_v14_fr.py:708:                "tools/lexique_v14.py": sha256_fichier(RACINE / "tools/lexique_v14.py"),
tools/drave_lot.py:24:from tools.lexique_v14 import charger
tools/drave_lot.py:54:    lex, ybar = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
tools/drave_quotidien.py:56:    from tools.lexique_v14 import ATOMES as SYM, charger
tools/drave_quotidien.py:5
… [1236 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche du contrat existant (statut_l3, couverture, confiance) dans le dépôt

- **bash** `{"command": "grep -rn \"TAU_VRAI\\|statut_l3\\|couverture\\|inconnu\" tools/rsn_atomes.py tools/rsn_preuve.py 2>/dev/null | head -40", "description": "Search RSN status contract references"}`

  ```
tools/rsn_atomes.py:13:  - **l'annotation** : les degrés (14 flottants), la confiance, l'inconnu, la langue, la
tools/rsn_atomes.py:20:  3. **non-sens** (caractères mélangés) : taux d'`inconnu` élevé, produit vide ;
tools/rsn_atomes.py:52:TAU_VRAI = 0.01    # seuil Ł3 **mesuré** (flou-calibration, N6.2c) : 0/2 922 basculements au-dessus de 0,02 ;
tools/rsn_atomes.py:81:    l'inconnu, le statut Ł3) de consommer la **même** entrée — celle que le moteur
tools/rsn_atomes.py:88:    inconnus = 0
tools/rsn_atomes.py:101:                inconnus += 1   # un mot de contenu non couvert : l'instrument a deviné
tools/rsn_atomes.py:106:        # n'est pas une certitude — c'est le cas « inconnu » de Ł3.
tools/rsn_atomes.py:108:            inconnus += 1
tools/rsn_atomes.py:122:        "degres": degres, "inconnus": inconnus, "confiances": confiances,
tools/rsn_atomes.py:130:    inconnus, contenus, confiances = s["inconnus"], s["contenus"], s["confiances"]
tools/rsn_atomes.py:141:        "inconnu": round(inconnus / max(contenus, 1), 4),
tools/rsn_atomes.py:142:        "couverture": round(1.0 - inconnus / max(contenus, 1), 4),
tools/rsn_atomes.py:145:        "statut_l3": {a: ("vrai" if v >= TAU_VRAI
… [836 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"statut_l3\\|tête de calibration\\|calibration.*v14\\|TAU_VRAI\" tools/*.py reports/*.md 2>/dev/null | head -40", "description": "Search calibration contract across repo"}`

  ```
tools/banc_trois_mondes.py:98:                        "flou-calibration.json", "v14-francais-30k.json", "rsn-atomes.json",
tools/drave_lot.py:69:        st = c["annotation"]["statut_l3"]
tools/drave_quotidien.py:87:                  "statut_l3": statut}
tools/drave_quotidien.py:100:    n = c["annotation"]["statut_l3"]
tools/drave_quotidien.py:154:                                    "inconnu": r["inconnu"], "statut_l3": r["statuts"]}}, a.fichier))
tools/drvm_infere.py:296:                          "statut_l3": doc["annotation"]["statut_l3"],
tools/observateur.py:188:            st = c["annotation"]["statut_l3"]
tools/rsn_atomes.py:52:TAU_VRAI = 0.01    # seuil Ł3 **mesuré** (flou-calibration, N6.2c) : 0/2 922 basculements au-dessus de 0,02 ;
tools/rsn_atomes.py:145:        "statut_l3": {a: ("vrai" if v >= TAU_VRAI else
tools/rsn_atomes.py:225:            "statut_l3": c0["annotation"]["statut_l3"],
tools/rsn_atomes.py:236:        "regles": {"glu": GLU, "tau_vrai": TAU_VRAI,
tools/rsn_blocs.py:12:    `statut_l3` (τ_haut mesuré, 0,01), `inconnu`, `couverture` — l'absence n'est certifiée
tools/rsn_blocs.py:236:    statut_l3 = {
tools/rsn_blocs.py:252:        "statut_l3": statut_l3, "inc
… [1910 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,70p' tools/tests/test_rsn_atomes.py 2>/dev/null || sed -n '1,60p' tools/tests/test_rsn_preuve.py", "description": "Inspect related RSN test conventions"}`

  ```
#!/usr/bin/env python3
"""test_rsn_preuve.py — N6.6f : le bloc `preuve` exécuté par le moteur, parité avec le bloc séparé.

Verrouille :
  1. les 42 entrées du corpus d'or CIC via le moteur = 42/42 accords avec
     `tools/bloc_preuve.py` (verdict ET code), 36 acceptés / 6 rejetés ;
  2. les 36 preuves altérées d'un octet sont rejetées (36/36) ;
  3. rejeu identique (verdict, code, trace) ; refus nommés PREUVE_ENTREE,
     PREUVE_DECODE, PREUVE_EMPREINTE, PREUVE_TYPE_OUVERT ;
  4. clé inconnue → PREUVE_CLE ; document RSN invalide → RSN_HASH ; document RSN valide lié ;
  5. composition `identite,flou,preuve` : document inchangé et verdict tracé ;
  6. la section `rsn` du manifeste déclare `preuve` (Python) ; le Rust exécute le noyau
     CIC porté (`--rsn-preuve`, `--rsn-entree --rsn-blocs identite,flou,preuve`) avec
     parité verdict/code/trace/document (42 cas, 36 altérées, 6 refus, composition 3 art.).
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools.bloc_preuve import charger, juger  # noqa: E402
from t
… [1088 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du bloc flou existant pour aligner le contrat de sortie

- **bash** `{"command": "sed -n '215,265p' tools/rsn_blocs.py", "description": "Read flou block output contract"}`

  ```
}


def bloc_identite(entree: dict) -> dict:
    """M — le corps exact, le produit de premiers, le hash du corps canonique."""
    corps = {
        "atomes": {a: int(n) for a, n in entree["comptes"].items() if int(n) > 0},
        "ordre": str(entree["sequence"]),
        "niveaux": list(entree["roles"]),
    }
    p = produit_codec(corps["atomes"])
    h = sha(canonique(corps))
    return {"corps": corps, "identites": {"produit": str(p), "hash": h}, "sha256": h}


def bloc_flou(entree: dict, tau: float = TAU_HAUT) -> dict:
    """F — les degrés, l'inconnu, la couverture et le statut Ł3 (règle mesurée, N6.2c)."""
    inconnus, contenus = int(entree["inconnus"]), int(entree["contenus"])
    inconnu = round(inconnus / max(contenus, 1), 4)
    couverture = round(1.0 - inconnus / max(contenus, 1), 4)
    # le seuil compare le degré de l'instrument (non arrondi) ; l'annotation est arrondie à 6.
    statut_l3 = {
        a: ("vrai" if v >= tau else ("inconnu" if v > 0 or inconnus else "faux"))
        for a, v in entree["degres"].items()
    }
    if "confiance" in entree:
        confiance = entree["confiance"]
    else:  # appel direct avec l'ancienne entrée interne
        confiances
… [966 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,35p' tools/rsn_blocs.py", "description": "Read rsn_blocs header"}`

  ```
#!/usr/bin/env python3
"""rsn_blocs.py — N6.6f : le moteur exécute les blocs `identite` et `flou` sur un texte.

POURQUOI. La composition des trois mondes (N6.6e) était **outillée** par `compose_sens.py`,
pas **exécutée par le moteur** : un script lisait la surface, calculait le corps et les
degrés, et le moteur ne connaissait que le refus d'un `rsn` invalide (`--rsn`, N6.6c).
Ce module porte les deux blocs classiques du contrat (`docs/implantation/format-rsn.md` § 7) :

  - **`identite`** (M, mathématique, déterministe) : `atomes`, `ordre`, `niveaux` → le corps
    exact, le produit de premiers (`produit`) et le hash (`SHA-256` du corps canonique) ;
  - **`flou`** (F, degrés, déterministe) : les degrés V14 et la couverture du lexique →
    `statut_l3` (τ_haut mesuré, 0,01), `inconnu`, `couverture` — l'absence n'est certifiée
    que si la couverture est complète.

L'entrée des deux blocs est **la même** : ce que l'instrument rend de la surface
(`rsn_atomes.surface`). Le moteur (`tools/drvm_infere.py --rsn-texte/--rsn-fichier`)
exécute la configuration de blocs demandée, assemble le document RSN, le **vérifie** avec le
codec et **trace** l'identité dans le rejeu. Un `kind` inconnu,
… [567 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def \\|RefusBloc\\|REFUS\\|flou\" tools/rsn_blocs.py | head -50", "description": "List rsn_blocs functions and refusals"}`

  ```
2:"""rsn_blocs.py — N6.6f : le moteur exécute les blocs `identite` et `flou` sur un texte.
11:  - **`flou`** (F, degrés, déterministe) : les degrés V14 et la couverture du lexique →
50:TAU_HAUT = 0.01          # seuil Ł3 mesuré (flou-calibration, N6.2c)
51:BLOCS_CONNUS = ("identite", "flou", "preuve")
52:BLOCS_REQUIS = ("identite", "flou")
59:# ou produit par identite/flou) est vérifié et son identité est liée au verdict.
64:class RefusBloc(ValueError):
67:    def __init__(self, code: str, message: str = ""):
73:def charger_instrument():
79:def instrumenter(decomp, texte: str) -> dict:
83:    flou ne relit pas l'ordre.
96:def normaliser_blocs(blocs=None, requis=BLOCS_REQUIS) -> list[dict]:
97:    """Accepte `"identite,flou"`, `["identite", "flou"]` ou `[{"id","kind"}, ...]`."""
103:        raise RefusBloc("RSN_BLOC", "aucun bloc à exécuter")
111:                raise RefusBloc("RSN_BLOC", f"bloc mal formé : {b!r}")
113:            raise RefusBloc("RSN_BLOC", f"bloc mal formé : {b!r}")
115:            raise RefusBloc("RSN_BLOC", f"identifiant de bloc invalide : {id_!r}")
117:            raise RefusBloc("RSN_BLOC", f"kind de bloc inconnu : {kind}")
121:        raise RefusBloc("RSN_BL
… [2537 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Consultation de l'usage existant du lexique sur du texte (tokenisation, confiance)

- **bash** `{"command": "sed -n '45,100p' tools/drave_quotidien.py", "description": "Read drave_quotidien lexicon usage"}`

  ```
def signer_en(texte: str, decomp=None) -> dict:
    from tools.rsn_atomes import charger_decomposeur, corps
    if decomp is None:
        decomp, _ = charger_decomposeur()
    return corps(decomp, texte)


def signer_fr(texte: str, lex=None, ybar=None, langue: str = "fra") -> dict:
    """Le corps français par le lexique consolidé : les atomes, les degrés ; les rôles manquent."""
    from tools.lexique_v14 import ATOMES as SYM, charger
    from tools.v14_francais import mots_fr
    if lex is None:
        lex, ybar = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
    mots = [m for m in mots_fr(texte) if m]
    comptes = {s: 0 for s in SYM}
    degres = {s: 0.0 for s in SYM}
    ordre, niveaux = [], []
    inconnus = 0
    for w in mots:
        v = lex.get(w)
        niveaux.append("?")
        if not v:
            inconnus += 1
            ordre.append(GLU)
            continue
        for s, x in v.items():
            degres[s] += x
        dom = max(v, key=v.get)
        ordre.append(dom if dom in PREMIER else GLU)
        comptes[dom] += 1
    total = sum(degres.values())
    degres = {s: round(x / total, 6) if total else 0.0 for s, x in degres.items()
… [1128 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '40,95p' tools/drave_lot.py", "description": "Read drave_lot lexicon usage"}`

  ```
en = [d for d in docs if d["langue"] == "en"][:50]
    fr = [d for d in docs if d["langue"] == "fr"][:50]
    return (en + fr)[:n]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", type=int, default=100)
    ap.add_argument("--sortie", default=str(RACINE / "work/lot-100"))
    ap.add_argument("--json", default=str(RACINE / "reports/lot-100.json"))
    a = ap.parse_args()
    out = pathlib.Path(a.sortie); (out / "docs").mkdir(parents=True, exist_ok=True)
    docs = corpus(a.docs)
    decomp, _ = charger_decomposeur()
    lex, ybar = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
    rust = RACINE / "drave-core/target/release/drave"
    lignes, corrompus = [], 0
    for d in docs:
        t0 = time.perf_counter()
        c = signer_en(d["texte"], decomp) if d["langue"] == "en" else signer_fr(d["texte"], lex, ybar)
        doc = encoder(c["body"], c["annotation"])
        ms = round((time.perf_counter() - t0) * 1000)
        refus = verifier(doc)
        chemin = out / "docs" / (d["id"] + ".rsn.json")
        chemin.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
        valide_rust = None
        if rust.
… [2247 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def \\|MOT\\|token\\|re\\.\\|confiance\\|confidence\\|inconnu\" tools/dhatu_v14_fr.py | head -50", "description": "Inspect dhatu_v14_fr lexicon text handling"}`

  ```
86:RE_MOT = re.compile(r"[^\W\d_]+", re.UNICODE)
90:# l'artefact livré aucun stopword n'est observable, donc le taux est le même avec ou sans filtre.
101:    ("corpus_fr_litterature", "data/corpus_fr_litterature.txt", "40 000 premiers caractères"),
108:def sha256_fichier(chemin: pathlib.Path) -> str | None:
112:def sha256_texte(texte: str) -> str:
119:def tokeniser(texte: str) -> list[str]:
122:    for brut in RE_MOT.findall(unicodedata.normalize("NFC", texte)):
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
325:    jetons = tokeniser(texte)
364:def controle_constante(populations: dict[str, list[tuple[str
… [624 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du tokenizer français existant (v14_francais / dhatu_v14_fr)

- **bash** `{"command": "grep -n \"def mots_fr\\|RE_MOT\\|def \" tools/v14_francais.py | head -30; echo ---; sed -n '1,80p' tools/v14_francais.py", "description": "Read v14_francais tokenizer"}`

  ```
53:def mots_fr(texte: str) -> list[str]:
58:def charger():
64:def construire_lexique(docs, Y, vocab_index, train):
79:def predire(doc, Ybar, L, vocab_index):
93:def correlation_centree(P, Y):
104:def mrr(P, Y, bloc: int = 256) -> float:
117:def main():
195:        def matrice(indices):
---
#!/usr/bin/env python3
"""v14_francais.py — une signature V14 française par projection parallèle.

POURQUOI. Le chef `v14` du natif a besoin d'une cible **dans la langue du modèle**. Les trois
voies essayées jusqu'ici sont mortes : le pipeline de signature français de Panini est dominé
par le template (tous les mots rendent la même signature), le lexique français de base fait
391 mots, et la projection sur 30 articles de la DUDH est au hasard (un mot qui n'apparaît que
dans l'article tenu à l'écart n'a pas de centroïde). Il reste la voie qui marche pour un
lexique : un **corpus parallèle** de phrases.

LE DISPOSITIF. Sur des paires FR/EN alignées :
  - la **cible** est la signature V14 du texte anglais (décomposeur à graphe, 7 542 mots) ;
  - les **traits** sont les mots de contenu français de la paire ;
  - le **lexique** est le centroïde **centré** des signatures des paires où le mot apparaît :
… [2767 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '80,135p' tools/dhatu_v14_fr.py", "description": "Read dhatu_v14_fr tokenizer and content test"}`

  ```
META = RACINE_REPORTS / "lexique-v14-30k.meta.json"
NPZ = RACINE_REPORTS / "lexique-v14-30k.npz"

# Tokenisation : lettres Unicode (accents compris), chiffres et ponctuation exclus. Une élision
# (« l'homme », « d'abord ») est donc coupée en deux mots — c'est la lecture « sans ponctuation »
# du protocole, et elle rend « ordre » observable dans « d'ordre ».
RE_MOT = re.compile(r"[^\W\d_]+", re.UNICODE)

# Stopwords : la liste française de `tools/lecteur_controleur.py`, complétée des élisions et des
# formes accentuées. Elle ne sert qu'au DÉNOMINATEUR de couverture (mots de contenu) ; sur
# l'artefact livré aucun stopword n'est observable, donc le taux est le même avec ou sans filtre.
STOPWORDS = set("""
    le la les de des du un une et en a à au aux que qui quoi dont ou où pour par sur dans avec
    est sont ce cet cette ces il elle ils elles on se sa son ses leur leurs ne pas plus moins
    comme mais si tout tous toute toutes quel quelle quels quelles combien quand comment pourquoi
    l d c j m n s t y qu
""".split())

TEXTES = [
    ("udhr_fra", "data/udhr/articles.jsonl", "les 30 articles français (iso3 == fra, art ≥ 1)"),
    ("corpus_fr", "data/corpus_fr.txt", "40 000 premi
… [1081 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des tokeniseurs et de la couverture selon filtre stopwords

- **bash** `{"command": "sed -n '36,80p' tools/dhatu_v14_fr.py; echo ---; sed -n '323,365p' tools/dhatu_v14_fr.py", "description": "Read dhatu token normalization and text measure"}`

  ```
portent parfois une ponctuation de bord (« dit- », « peut- ») : la mesure principale les ignore,
une variante les répare et donne un taux plus bas — c'est déclaré, pas caché.

USAGE.
  python3 tools/dhatu_v14_fr.py --autotest
  python3 tools/dhatu_v14_fr.py --json reports/pont-dhatu-v14-fr.json
  python3 tools/dhatu_v14_fr.py --sans-reproduction --n-perm 1000   # essai rapide
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.dhatu_v14 import (  # noqa: E402  (le banc anglais, importé, jamais modifié)
    MAPPING,
    DHATUS,
    FRANCAIS,
    LEXIQUE,
    permuter,
    melanger_atomes,
    normaliser,
)
from tools.lexique_v14 import charger  # noqa: E402
from tools.rsn_atomes import ATOMES as ATOMES_PREMIERS  # noqa: E402

ATOMES = [a for a, _ in ATOMES_PREMIERS]
IDX = {d: i for i, d in enumerate(DHATUS)}
AIDX = {a: i for i, a in enumerate(ATOMES)}
GRAINE = 20261203
N_PERM = 10000
LIMITE = 40000
JOUR = "2026-12-03"
RACINE_REPORTS = RACIN
… [1945 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"\nimport json, re, pathlib, importlib.util, unicodedata\nspec = importlib.util.spec_from_file_location('lexique_v14','tools/lexique_v14.py')\nmod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)\nlex = mod.charger(pathlib.Path('reports/lexique-v14-30k.m … [1045 caractères tronqués]`

  ```
art 1 raw 34 0.4706 contenu 17 0.9412 inconnus cont ['autres']
art 2 raw 99 0.3434 contenu 53 0.6415 inconnus cont ['autonome', 'autre', 'fait', 'libertés', 'limitation', 'non', 'notamment', 'personne', 'peut', 'proclamés', 'prévaloir', 'ressortissante', 'sans', 'sociale', 'soit', 'sous', 'souveraineté', 'tutelle']
art 3 raw 17 0.2941 contenu 6 0.8333 inconnus cont ['personne']
  ```

### 🤖 Assistant

⏵ Analyse des valeurs du lexique (signes, sommes, entropie) pour définir confiance

- **bash** `{"command": "python3 -c \"\nimport numpy as np, json\nz=np.load('reports/lexique-v14-30k.npz', allow_pickle=False)\np=z['poids'].astype(np.float32)\nprint('shape', p.shape)\nprint('min max mean', float(p.min()), float(p.max()), float(p.mean()))\nprint('negatives frac', float((p<0).mean()), 'nan', in … [509 caractères tronqués]`

  ```
shape (22999, 14)
min max mean -0.434814453125 0.77197265625 0.0007178182131610811
negatives frac 0.602473399464573 nan 0 inf 0
row sum min p50 max -0.9863790273666382 0.01360619068145752 0.013844132423400879
nonzero frac 0.9999875770996255
0 "'club" sum 0.014 max 0.262 nz 14 vals [ 0.262 -0.025 -0.05  -0.004  0.039 -0.055 -0.03  -0.019  0.045 -0.083
 -0.027 -0.038 -0.    -0.003]
100 'abdelkader' sum 0.014 max 0.013 nz 14 vals [-0.022 -0.002  0.007 -0.002  0.004  0.013  0.    -0.002 -0.     0.011
  0.002  0.007 -0.    -0.002]
1000 'arabes' sum -0.009 max 0.04 nz 14 vals [-0.035 -0.005  0.019  0.    -0.026  0.016 -0.001  0.001 -0.015  0.04
 -0.003 -0.001 -0.    -0.   ]
5000 "d'excuses" sum 0.014 max 0.124 nz 14 vals [-0.074  0.056 -0.05   0.034 -0.083  0.061  0.124 -0.019  0.028 -0.083
 -0.027  0.048 -0.    -0.003]
10000 'injurier' sum 0.014 max 0.097 nz 14 vals [ 0.097 -0.023 -0.018 -0.002 -0.006 -0.027 -0.026 -0.016  0.008 -0.026
  0.039  0.017 -0.    -0.003]
20000 'splendeur' sum 0.014 max 0.027 nz 14 vals [-0.039  0.023  0.001 -0.002  0.012  0.005  0.027  0.019 -0.022 -0.023
 -0.008  0.023 -0.    -0.003]
  ```

- **bash** `{"command": "python3 -c \"\nimport numpy as np, pathlib, importlib.util, json\nspec = importlib.util.spec_from_file_location('lexique_v14','tools/lexique_v14.py')\nmod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)\nlex = mod.charger(pathlib.Path('reports/lexique-v14-30k.meta. … [288 caractères tronqués]`

  ```
droits {'∃': -0.0557, '∆': 0.0096, '∼': 0.0149, '↗': -0.0001, '⊙': -0.0076, '⧖': -0.0203, '◇': -0.0019, '№': 0.0261, '⊕': 0.0147, '⊗': -0.0051, 'λ': 0.0001, '⊞': 0.0412, '≍': -0.0002, '≡': -0.0022} sum 0.0136
liberté {'∃': -0.0259, '∆': -0.007, '∼': 0.018, '↗': -0.0012, '⊙': -0.0079, '⧖': 0.0271, '◇': 0.0133, '№': 0.0045, '⊕': -0.0072, '⊗': 0.0084, 'λ': -0.0083, '⊞': -0.0008, '≍': 0.0006, '≡': 0.0001} sum 0.0136
dignité {'∃': -0.0154, '∆': 0.0273, '∼': 0.0052, '↗': -0.0028, '⊙': 0.0011, '⧖': 0.0001, '◇': 0.0114, '№': 0.0297, '⊕': -0.0166, '⊗': -0.0244, 'λ': -0.0114, '⊞': 0.012, '≍': -0.0002, '≡': -0.0025} sum 0.0136
homme {'∃': 0.0276, '∆': 0.0023, '∼': -0.0085, '↗': -0.0003, '⊙': 0.0112, '⧖': -0.0077, '◇': 0.0033, '№': -0.0007, '⊕': 0.0046, '⊗': -0.0153, 'λ': -0.0036, '⊞': -0.0055, '≍': -0.0001, '≡': 0.0002} sum 0.0077
êtres {'∃': -0.0315, '∆': 0.0097, '∼': 0.0077, '↗': -0.0009, '⊙': -0.0205, '⧖': 0.0142, '◇': 0.0236, '№': 0.0093, '⊕': 0.0073, '⊗': -0.0103, 'λ': -0.011, '⊞': 0.0169, '≍': -0.0001, '≡': -0.001} sum 0.0136
naissance {'∃': -0.0523, '∆': -0.002, '∼': 0.0067, '↗': 0.0025, '⊙': -0.0039, '⧖': 0.0113, '◇': 0.0143, '№': -0.0028, '⊕': 0.008, '⊗': 0.0188, 'λ': 0.0059, '⊞': 0.
… [461 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de la prédiction normalisée V14 existante (Ybar + vecteurs)

- **bash** `{"command": "sed -n '79,116p' tools/v14_francais.py", "description": "Read v14_francais prediction normalization"}`

  ```
def predire(doc, Ybar, L, vocab_index):
    p = np.zeros(14)
    n = 0
    for w in doc:
        j = vocab_index.get(w)
        if j is not None and np.any(L[j]):
            p += L[j]
            n += 1
    p = Ybar + (p / n if n else 0.0)
    p = np.clip(p, 0, None)
    s = p.sum()
    return p / s if s > 0 else p


def correlation_centree(P, Y):
    Pc, Yc = P - P.mean(0), Y - Y.mean(0)
    c = []
    for i in range(len(P)):
        if Pc[i].std() == 0 or Yc[i].std() == 0:
            c.append(np.nan)
        else:
            c.append(float(np.corrcoef(Pc[i], Yc[i])[0, 1]))
    return float(np.nanmean(c)), c


def mrr(P, Y, bloc: int = 256) -> float:
    """MRR vectorisé par blocs : la version O(n²) avec 2 000 tests × 100 permutations
    était infaisable (400 M appels de distance)."""
    n = len(P)
    rangs = np.empty(n, dtype=np.int64)
    for d in range(0, n, bloc):
        f = min(d + bloc, n)
        D = np.abs(P[d:f, None, :] - Y[None, :, :]).sum(2) / 2
        idx = np.arange(d, f)
        rangs[d:f] = (D < D[np.arange(f - d), idx][:, None]).sum(1) + 1
    return float(np.mean(1.0 / rangs))
  ```

- **bash** `{"command": "python3 -c \"\nimport numpy as np, json\nm=json.load(open('reports/lexique-v14-30k.meta.json'))\nyb=np.array(m['ybar'])\nprint('ybar sum', yb.sum())\nz=np.load('reports/lexique-v14-30k.npz', allow_pickle=False)\np=z['poids'].astype(np.float32)\nprint('mean row sum', p.mean(1).mean(), 'm … [185 caractères tronqués]`

  ```
ybar sum 0.986101
mean row sum 0.00071781815 median 0.0009718708
norm stats [0.1244 0.0728]
  ```

### 🤖 Assistant

⏵ Comparaison des schémas d’agrégation des vecteurs lexicaux sur les 3 articles

- **bash** `{"command": "python3 -c \"\nimport numpy as np, json, re, pathlib, unicodedata\nz=np.load('reports/lexique-v14-30k.npz', allow_pickle=False)\nmots=bytes(z['mots']).decode().split('\\n')\npoids=z['poids'].astype(np.float32)\nidx={m:i for i,m in enumerate(mots)}\nmeta=json.load(open('reports/lexique-v … [1552 caractères tronqués]`

  ```
art 1 A_sum_clip sum>0 True max 0.2228 deg [0.    0.134 0.166 0.026 0.    0.103 0.223 0.144 0.    0.093 0.    0.11
 0.    0.   ]
art 1 B_ybar_mean_clip sum>0 True max 0.4024 deg [0.402 0.034 0.061 0.005 0.14  0.062 0.045 0.028 0.068 0.089 0.021 0.045
 0.    0.002]
art 1 D_sum_noclip sum 0.2177 min -0.5156
  rows 16 mean abs 0.0149
art 2 A_sum_clip sum>0 True max 0.2624 deg [0.    0.035 0.262 0.041 0.024 0.031 0.127 0.143 0.    0.134 0.    0.202
 0.    0.   ]
art 2 B_ybar_mean_clip sum>0 True max 0.3953 deg [0.395 0.027 0.066 0.006 0.145 0.057 0.038 0.027 0.071 0.091 0.025 0.05
 0.    0.002]
art 2 D_sum_noclip sum 0.4561 min -1.342
  rows 34 mean abs 0.0139
art 3 A_sum_clip sum>0 True max 0.4336 deg [0.434 0.    0.185 0.    0.066 0.    0.236 0.    0.    0.    0.    0.08
 0.    0.   ]
art 3 B_ybar_mean_clip sum>0 True max 0.4499 deg [0.45  0.02  0.056 0.003 0.146 0.053 0.038 0.018 0.074 0.077 0.024 0.04
 0.    0.002]
art 3 D_sum_noclip sum 0.054 min -0.0296
  rows 5 mean abs 0.0098
  ```

### 🤖 Assistant

⏵ Test du schéma par mot normalisé (Ȳ + vecteur, borné) pour définir l’instrument

- **bash** `{"command": "python3 -c \"\nimport numpy as np, json, re, unicodedata\nz=np.load('reports/lexique-v14-30k.npz', allow_pickle=False)\nmots=bytes(z['mots']).decode().split('\\n')\npoids=z['poids'].astype(np.float32)\nidx={m:i for i,m in enumerate(mots)}\nmeta=json.load(open('reports/lexique-v14-30k.me … [1476 caractères tronqués]`

  ```
art 1
 E per-word ybar [0.402 0.034 0.061 0.005 0.14  0.062 0.045 0.028 0.068 0.089 0.021 0.045
 0.    0.002]
 B doc ybar      [0.402 0.034 0.061 0.005 0.14  0.062 0.045 0.028 0.068 0.089 0.021 0.045
 0.    0.002]
 F per-word raw  [0.091 0.105 0.12  0.039 0.056 0.074 0.165 0.106 0.017 0.089 0.029 0.102
 0.    0.007]
art 2
 E per-word ybar [0.395 0.027 0.066 0.006 0.145 0.057 0.038 0.027 0.071 0.091 0.025 0.05
 0.    0.002]
 B doc ybar      [0.395 0.027 0.066 0.006 0.145 0.057 0.038 0.027 0.071 0.091 0.025 0.05
 0.    0.002]
 F per-word raw  [0.054 0.047 0.159 0.031 0.089 0.087 0.107 0.092 0.048 0.117 0.029 0.13
 0.    0.01 ]
art 3
 E per-word ybar [0.45  0.02  0.056 0.003 0.146 0.053 0.038 0.018 0.074 0.077 0.024 0.04
 0.    0.002]
 B doc ybar      [0.45  0.02  0.056 0.003 0.146 0.053 0.038 0.018 0.074 0.077 0.024 0.04
 0.    0.002]
 F per-word raw  [0.3   0.021 0.084 0.001 0.106 0.109 0.171 0.04  0.042 0.041 0.023 0.059
 0.002 0.002]
  ```

### 🤖 Assistant

⏵ Recherche de la définition existante de `confidence` dans l’instrument

- **bash** `{"command": "grep -rn \"confidence\" tools/*.py reports/rapport-format-rsn.md 2>/dev/null | head -30", "description": "Find confidence definition in repo tools"}`

  ```
tools/rsn_atomes.py:109:        confiances.append(float(l3.get("confidence") or 0.0))
  ```

- **bash** `{"command": "grep -rn \"confidence\" ../Panini/research/src/nipada/compute/multilevel_decomposer.py ../Panini/research/src/nipada/compute/v14_projector.py 2>/dev/null | head -30", "description": "Find confidence computation in Panini decomp"}`

  ```
../Panini/research/src/nipada/compute/multilevel_decomposer.py:6:Fuzzy logic throughout: [0,1] confidence, never binary.
../Panini/research/src/nipada/compute/multilevel_decomposer.py:10:  L1: MORPHOLOGY → [(token, POS, features, confidence)]
../Panini/research/src/nipada/compute/multilevel_decomposer.py:11:  L2: SYNTAX → [(token, syntactic_role, confidence)]
../Panini/research/src/nipada/compute/multilevel_decomposer.py:12:  L3: V14 ATOMS → [(token, V14_vector, confidence)]
../Panini/research/src/nipada/compute/multilevel_decomposer.py:13:  L3b: QUALIA → [(token, qualia_4facet, confidence)]  ← Pustejovsky
../Panini/research/src/nipada/compute/multilevel_decomposer.py:14:  L4: LEXICAL FUNCTIONS → [(token, LF_activation, confidence)]  ← Mel'čuk (49 LF)
../Panini/research/src/nipada/compute/multilevel_decomposer.py:15:  L5: PRAGMATICS → [(token, pragmatic_marker, confidence)]
../Panini/research/src/nipada/compute/multilevel_decomposer.py:16:  L6: CONTEXT → [(token, context_delta, confidence)]
../Panini/research/src/nipada/compute/multilevel_decomposer.py:146:      - pos: best POS guess with confidence
../Panini/research/src/nipada/compute/multilevel_decomposer.py:163:                
… [2235 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport numpy as np, json\nz=np.load('reports/lexique-v14-30k.npz', allow_pickle=False)\npoids=z['poids'].astype(np.float32)\nmots=bytes(z['mots']).decode().split('\\n')\nmeta=json.load(open('reports/lexique-v14-30k.meta.json'))\nyb=np.array(meta['ybar'], dtype=np.float … [833 caractères tronqués]`

  ```
concentration min 0.0767 p25 0.2529 med 0.3004 p75 0.3639 max 0.9989 mean 0.3188
max min 0.1417 p25 0.3756 med 0.4322 p75 0.4895 max 0.9997 mean 0.434
margin min 0.0001 p25 0.2209 med 0.288 p75 0.3466 max 0.9996 mean 0.2819
clip triggered frac 0.020718292099656508
  ```

### 🤖 Assistant

⏵ Vérification du contexte N6.6f/pièce n°3 et de la confiance du décomposeur

- **bash** `{"command": "sed -n '320,340p' ../Panini/research/src/nipada/compute/multilevel_decomposer.py 2>/dev/null || true", "description": "Read decomp V14 confidence rule"}`

  ```
'FORMAL':       {'∃':0.35,'⊙':0.25,'⊞':0.20},
            'CONSTITUTIVE': {'⊕':0.30,'∃':0.25,'⊞':0.20},
            'TELIC':        {'⊗':0.30,'↗':0.25,'⊙':0.20},
            'AGENTIVE':     {'⊙':0.30,'⊗':0.25,'∃':0.20},
        }
        qualia = {}
        for role, pat in default_qualia.items():
            t = sum(pat.values()) or 1.0
            qualia[role] = {a: round(v/t, 4) for a, v in pat.items()}

        results.append({
            'token': tok,
            'dominant_qualia': best_role,
            'qualia': qualia,
            'confidence': 0.65 if source == 'lexicon' else 0.40,
        })
    return results


# ═══════════════════════════════════════════════════════════════════
# LAYER 4: LEXICAL FUNCTIONS (Mel'čuk — 49 LF remplaçant 9 Dhātus)
  ```

- **bash** `{"command": "grep -rln \"pièce n°3\\|tête de calibration\\|calibration_v14\\|calibration-v14\" reports/ docs/ tools/ work/n6-6f-preuve/ work/n6-6f-preuve-rust/ 2>/dev/null | head -20", "description": "Find files mentioning calibration piece"}`

  ```
reports/rapport-rsn-preuve.md
docs/implantation/format-rsn.md
  ```

- **bash** `{"command": "ls -la work/n6-6f-preuve/ work/n6-6f-preuve-rust/ 2>/dev/null | head -40", "description": "List N6.6f proof directories"}`

  ```
work/n6-6f-preuve/:
total 72
drwxr-xr-x. 1 stephane stephane   400 17 déc 09:23 .
drwxr-xr-x. 1 stephane stephane  8096 18 déc 11:30 ..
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

work/n6-6f-preuve-rust/:
total 24
drwxr-xr-x. 1 stephane stephane    20 17 déc 10:01 .
drwxr-xr-x. 1 stephane stephane  8096 18 déc 11:
… [67 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée du contrat de format RSN (flou, statut_l3, inconnu)

- **bash** `{"command": "grep -n \"inconnu\\|couverture\\|confiance\\|statut_l3\\|τ\\|tau\\|calibration\" docs/implantation/format-rsn.md | head -40", "description": "Locate flou contract lines in format-rsn doc"}`

  ```
5:> (degrés, confiance, inconnu, langue), et **deux identités** (le produit de premiers du sac, le hash
33:2. **le refus est explicite** : un corps inconnu, une version inconnue, un flottant dans le corps, un
47:  "annotation": {"degres": {"∃": 0.19}, "confiance": 0.85, "inconnu": 0.0, "couverture": 1.0,
48:                 "langue": "eng", "statut_l3": {"∃": "vrai"}},
66:**Ce que le corps ne contient jamais** : un flottant, une langue, une date, une confiance, un degré.
68:corps ; deux textes qui diffèrent par la langue, l'époque ou la confiance ont le même corps **si**
90:| `confiance` | flottant ou `null` | la confiance moyenne de l'instrument |
91:| `inconnu` | flottant [0,1] | la fraction de mots de contenu **non couverts** par le lexique |
92:| `couverture` | flottant [0,1] | `1 - inconnu` |
94:| `statut_l3` | objet `symbole → "vrai" \| "faux" \| "inconnu"` | le pont vers le noyau |
97:annotations (deux langues, deux confiances) : c'est la même identité de sens, deux chemins.
105:| format inconnu | `format != "RSN"` | `RSN_FORMAT` |
106:| version inconnue | `version` absente ou `!= 0` | `RSN_VERSION` |
107:| clé inconnue | une clé hors des six | `RSN_CLE` |
108:| atome inconn
… [1716 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des lignes 82-100 du contrat d’annotation RSN

- **bash** `{"command": "sed -n '82,100p' docs/implantation/format-rsn.md", "description": "Read annotation schema lines in format-rsn"}`

  ```
Un texte et son mélange de mots : **même `produit`**, **deux `hash`**. C'est la réconciliation de
Nipada (le sac) et de Drave (l'ordre), et c'est **mesuré** ([fiche](../../reports/rapport-rsn-atomes.md)).

## 5. L'annotation

| champ | type | sens |
|---|---|---|
| `degres` | objet `symbole → flottant [0,1]` | la distribution V14 du texte (somme 1) — le monde flou |
| `confiance` | flottant ou `null` | la confiance moyenne de l'instrument |
| `inconnu` | flottant [0,1] | la fraction de mots de contenu **non couverts** par le lexique |
| `couverture` | flottant [0,1] | `1 - inconnu` |
| `langue` | code ISO ou `null` | la langue de la surface (jamais dans le corps) |
| `statut_l3` | objet `symbole → "vrai" \| "faux" \| "inconnu"` | le pont vers le noyau |

**L'annotation n'entre jamais dans le hash.** Deux textes de même corps peuvent avoir deux
annotations (deux langues, deux confiances) : c'est la même identité de sens, deux chemins.

## 6. Les refus
  ```

### 🤖 Assistant

⏵ Choix des textes de contrôle négatif et vérification de leur couverture nulle

- **bash** `{"command": "date -I; python3 - <<'PY'\nimport pathlib, importlib.util, random, re, unicodedata\nspec = importlib.util.spec_from_file_location('lexique_v14','tools/lexique_v14.py')\nmod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)\nlex = mod.charger(pathlib.Path('reports/lex … [1082 caractères tronqués]`

  ```
2026-12-18
nonce tokens ['zorglub', 'xanadu', 'qwerty', 'blorft', 'zzzzz', 'qqqqq', 'xxxxx'] [False, False, False, False, False, False, False]
mix tokens 29 known lex ['eun'] sample ['e', 'ndlnannoei', 'tedicsmnn', 'eun', 'r', 'eesésldx', 'esodgtposd', 'aêee', 'res', 'lteoabu', 'ne', 'uné', 'lgcgesto', 't', 'issi', 'tiso', 'dilrtitne', 'rufsvtrstdcéie', 's', 's']
en tokens ['all', 'human', 'beings', 'are', 'born', 'free', 'and', 'equal', 'in', 'dignity', 'and', 'rights', 'they', 'are', 'endowed', 'with', 'reason', 'and', 'conscience', 'and', 'should', 'act', 'towards', 'one', 'another', 'in', 'a', 'spirit', 'of', 'brotherhood'] known lex ['and', 'and', 'and', 'conscience', 'and', 'one']
  ```

### 🤖 Assistant

⏵ Recherche d’une graine de mélange de caractères à couverture nulle

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib, importlib.util, random, re, unicodedata, json\nspec = importlib.util.spec_from_file_location('lexique_v14','tools/lexique_v14.py')\nmod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)\nlex = mod.charger(pathlib.Path('reports/lexiqu … [1041 caractères tronqués]`

  ```
seed 1 content 21 cov 0.0 known []
  ```

### 🤖 Assistant

⏵ Écriture de l’outil `tools/calibration_v14.py` (tête de calibration, refus nommés, CLI)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/calibration_v14.py", "content": "#!/usr/bin/env python3\n\"\"\"calibration_v14.py — la tête de calibration du port V14 (pièce n°3 de N6.6f/v14).\n\nPOURQUOI. Le lexique V14 français consolidé (`reports/lexique-v14-30k.npz`) produit … [40410 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/calibration_v14.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Test rapide de l’outil sur un texte et mesure des 3 articles

- **bash** `{"command": "python3 -m py_compile tools/calibration_v14.py && python3 tools/calibration_v14.py --texte \"Tous les êtres humains naissent libres et égaux en dignité et en droits.\" --json work/calibration-v14/_test_texte.json && echo OK", "description": "Compile and smoke-test calibration tool"}`

  ```
jetons=13 contenu=7 connus=7 couverture=1.0000 inconnu=0.0000 inconnu_declare=False confiance=0.2287 statut_l3=11v/3i/0f
degres: ∃=0.3683, ∆=0.0368, ∼=0.0670, ↗=0.0021, ⊙=0.1358, ⧖=0.0703, ◇=0.0445, №=0.0377, ⊕=0.0665, ⊗=0.0897, λ=0.0230, ⊞=0.0556, ≍=0.0000, ≡=0.0026
OK
  ```

- **bash** `{"command": "python3 tools/calibration_v14.py --mesurer --json reports/calibration-v14.json --travail work/calibration-v14", "description": "Run calibration measurement on French UDHR articles"}`

  ```
[art 1] jetons=34 contenu=17 connus=16 couverture=0.9412 inconnu=0.0588 inconnu_declare=True confiance=0.2451 statut_l3=11v/3i/0f
degres: ∃=0.4024, ∆=0.0338, ∼=0.0606, ↗=0.0053, ⊙=0.1397, ⧖=0.0618, ◇=0.0445, №=0.0279, ⊕=0.0675, ⊗=0.0887, λ=0.0208, ⊞=0.0447, ≍=0.0000, ≡=0.0022
[art 2] jetons=99 contenu=53 connus=34 couverture=0.6415 inconnu=0.3585 inconnu_declare=True confiance=0.1638 statut_l3=11v/3i/0f
degres: ∃=0.3953, ∆=0.0273, ∼=0.0657, ↗=0.0061, ⊙=0.1446, ⧖=0.0571, ◇=0.0379, №=0.0273, ⊕=0.0713, ⊗=0.0907, λ=0.0247, ⊞=0.0499, ≍=0.0000, ≡=0.0023
[art 3] jetons=17 contenu=6 connus=5 couverture=0.8333 inconnu=0.1667 inconnu_declare=True confiance=0.249 statut_l3=11v/3i/0f
degres: ∃=0.4500, ∆=0.0196, ∼=0.0560, ↗=0.0028, ⊙=0.1457, ⧖=0.0528, ◇=0.0379, №=0.0184, ⊕=0.0742, ⊗=0.0769, λ=0.0237, ⊞=0.0403, ≍=0.0002, ≡=0.0016
[agregat] couverture_moyenne=0.8053 inconnu_moyen=0.1947 confiance_moyenne=0.2193 statut_l3_total={'vrai': 33, 'inconnu': 9, 'faux': 0} articles_inconnu_declare=3/3
[controles] determinisme=True melange_mots=True hors_lexique_cov=0.0 melange_caracteres_cov_zero=True refus_nan=CALIB_NAN refus_inf=CALIB_INF refus_sha256=CALIB_LEX_SHA256 json_strict=True
  ```

### 🤖 Assistant

⏵ Inspection du JSON produit et vérification des contrôles négatifs détaillés

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib\np=pathlib.Path('reports/calibration-v14.json')\nprint('size', p.stat().st_size)\nd=json.loads(p.read_text())\nprint('keys', list(d))\nprint('article keys', list(d['articles'][0]))\nprint('agregat', json.dumps(d['agregat'], ensure_ascii=False))\npr … [865 caractères tronqués]`

  ```
size 12036
keys ['schema', 'version', 'date', 'ligne_roadmap', 'statut', 'instrument', 'parametres', 'corpus', 'articles', 'agregat', 'controles', 'limites']
article keys ['degres', 'confiance', 'inconnu', 'couverture', 'statut_l3', 'langue', 'tau_vrai', 'seuil_couverture', 'inconnu_declare', 'couverture_sous_seuil', 'jetons', 'mots_contenu', 'mots_connus', 'mots_hors_lexique', 'mots_sans_degres', 'hors_lexique', 'couverture_tous_jetons', 'inconnu_tous_jetons', 'degres_somme', 'confiance_moyenne_avec_degres', 'n_mots_avec_degres', 'confiance_distribution', 'statut_l3_compte', 'sha256_texte', 'confiances_par_mot', 'art', 'source']
agregat {"couverture_moyenne": 0.8053, "inconnu_moyen": 0.1947, "confiance_moyenne": 0.2193, "statut_l3_total": {"vrai": 33, "inconnu": 9, "faux": 0}, "articles_inconnu_declare": 3, "confiance_distribution_pool": {"n": 76, "min": 0.0, "p25": 0.0, "mediane": 0.2384, "p75": 0.2662, "max": 0.5262, "moyenne": 0.1887}}
controles {
 "determinisme": {
  "repetitions": 2,
  "identique": true,
  "par_article": {
   "1": {
    "identique": true,
    "sha256": "b5dec487f01f866a0c621702340359ec24287019007a2f2f8ce21f6f7b850e4b"
   },
   "2": {
    "identique": true,
  
… [2622 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.loads(open('reports/calibration-v14.json').read())\nfor a in d['articles']:\n    print('art', a['art'], 'inconnu_declare', a['inconnu_declare'], 'sous_seuil', a['couverture_sous_seuil'], 'dec', a['statut_l3'])\nPY", "description": "Inspect article s … [15 caractères tronqués]`

  ```
art 1 inconnu_declare True sous_seuil False dec {'∃': 'vrai', '∆': 'vrai', '∼': 'vrai', '↗': 'inconnu', '⊙': 'vrai', '⧖': 'vrai', '◇': 'vrai', '№': 'vrai', '⊕': 'vrai', '⊗': 'vrai', 'λ': 'vrai', '⊞': 'vrai', '≍': 'inconnu', '≡': 'inconnu'}
art 2 inconnu_declare True sous_seuil True dec {'∃': 'vrai', '∆': 'vrai', '∼': 'vrai', '↗': 'inconnu', '⊙': 'vrai', '⧖': 'vrai', '◇': 'vrai', '№': 'vrai', '⊕': 'vrai', '⊗': 'vrai', 'λ': 'vrai', '⊞': 'vrai', '≍': 'inconnu', '≡': 'inconnu'}
art 3 inconnu_declare True sous_seuil True dec {'∃': 'vrai', '∆': 'vrai', '∼': 'vrai', '↗': 'inconnu', '⊙': 'vrai', '⧖': 'vrai', '◇': 'vrai', '№': 'vrai', '⊕': 'vrai', '⊗': 'vrai', 'λ': 'vrai', '⊞': 'vrai', '≍': 'inconnu', '≡': 'inconnu'}
  ```

### 🤖 Assistant

⏵ Nettoyage de la sortie publique et correction d’un commentaire

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/calibration_v14.py", "old_string": "        # résultat publié (sans la liste interne des confiances par mot)\n        public = dict(r1)\n        detail = dict(r1)\n        detail[\"source\"] = {k: o.get(k) for k in (\"fichier\", \" … [627 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/calibration_v14.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/calibration_v14.py", "old_string": "    - matrice `(N, 14)` + `mots` (liste de N chaînes) : même reprèsentation en sortie.", "new_string": "    - matrice `(N, 14)` + `mots` (liste de N chaînes) : même représentation en sortie."}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/calibration_v14.py has been updated successfully.
  ```

- **bash** `{"command": "rm -f work/calibration-v14/_test_texte.json && ls -la work/calibration-v14", "description": "Remove temporary smoke-test output"}`

  ```
total 12
drwxr-xr-x. 1 stephane stephane  104 18 déc 11:37 .
drwxr-xr-x. 1 stephane stephane 8154 18 déc 11:37 ..
drwxr-xr-x. 1 stephane stephane   78 18 déc 11:37 articles
-rw-r--r--. 1 stephane stephane 2273 18 déc 11:37 controles.json
-rw-r--r--. 1 stephane stephane 1107 18 déc 11:37 empreintes.json
-rw-r--r--. 1 stephane stephane  397 18 déc 11:37 instrument.json
  ```

### 🤖 Assistant

⏵ Écriture des tests unitaires `tools/tests/test_calibration_v14.py`

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_calibration_v14.py", "content": "#!/usr/bin/env python3\n\"\"\"test_calibration_v14.py — N6.6f pièce n°3 : la tête de calibration V14 sur le lexique.\n\nVerrouille :\n  1. le lexique consolidé est chargé par `lexique_v14 … [13829 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_calibration_v14.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction d’une ligne de test et import explicite de `rsn_atomes`

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_calibration_v14.py", "old_string": "from tools import calibration_v14 as calib  # noqa: E402", "new_string": "from tools import calibration_v14 as calib  # noqa: E402\nfrom tools.rsn_atomes import ATOMES as ATOMES_PRIMES … [16 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_calibration_v14.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_calibration_v14.py", "old_string": "        self.assertEqual(calib.ATOMES, [a for a, _ in __import__(\"tools.rsn_atomes\", fromlist=[\"ATOMES\"]).ATOMES])", "new_string": "        self.assertEqual(calib.ATOMES, [a for a, … [23 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_calibration_v14.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_calibration_v14.py", "old_string": "        self.assertEqual(by[2][\"mots_ssans_degres\"] if False else by[2][\"mots_sans_degres\"], 0)", "new_string": "        self.assertEqual(by[2][\"mots_sans_degres\"], 0)"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_calibration_v14.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution des tests unitaires de la tête de calibration

- **bash** `{"command": "python3 tools/tests/test_calibration_v14.py -v 2>&1 | tail -40", "description": "Run calibration test suite verbosely"}`

  ```
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/lexique_v14.py:73: ResourceWarning: unclosed file <_io.TextIOWrapper name='/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/lexique-v14-30k.meta.json' mode='r' encoding='utf-8'>
  meta = json.load(open(meta_chemin, encoding="utf-8"))
ResourceWarning: Enable tracemalloc to get the object allocation traceback
test_articles_fra_et_champs_contrat (__main__.TestCalibrationV14.test_articles_fra_et_champs_contrat) ... ok
test_cli_texte (__main__.TestCalibrationV14.test_cli_texte) ... ok
test_determinisme_et_melange_mots (__main__.TestCalibrationV14.test_determinisme_et_melange_mots) ... ok
test_json_strict (__main__.TestCalibrationV14.test_json_strict) ... ok
test_lexique_sha256_et_forme (__main__.TestCalibrationV14.test_lexique_sha256_et_forme) ... ok
test_mapping_et_matrice_equivalents (__main__.TestCalibrationV14.test_mapping_et_matrice_equivalents) ... ok
test_mesure_3_articles_attendue (__main__.TestCalibrationV14.test_mesure_3_articles_attendue) ... ok
test_non_sens_et_hors_lexique (__main__.TestCalibrationV14.test_non_sens_et_hors_lexique) ... ok
test_refus_nan_inf_forme_atome_negatif (__main__.TestCalibrationV14.test_ref
… [608 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Régénération de la mesure après nettoyage de la sortie publique

- **bash** `{"command": "python3 tools/calibration_v14.py --mesurer --json reports/calibration-v14.json --travail work/calibration-v14 > work/calibration-v14/sortie.txt && cat work/calibration-v14/sortie.txt | head -20 && python3 - <<'PY'\nimport json, pathlib\np=pathlib.Path('reports/calibration-v14.json')\nd= … [1015 caractères tronqués]`

  ```
[art 1] jetons=34 contenu=17 connus=16 couverture=0.9412 inconnu=0.0588 inconnu_declare=True confiance=0.2451 statut_l3=11v/3i/0f
degres: ∃=0.4024, ∆=0.0338, ∼=0.0606, ↗=0.0053, ⊙=0.1397, ⧖=0.0618, ◇=0.0445, №=0.0279, ⊕=0.0675, ⊗=0.0887, λ=0.0208, ⊞=0.0447, ≍=0.0000, ≡=0.0022
[art 2] jetons=99 contenu=53 connus=34 couverture=0.6415 inconnu=0.3585 inconnu_declare=True confiance=0.1638 statut_l3=11v/3i/0f
degres: ∃=0.3953, ∆=0.0273, ∼=0.0657, ↗=0.0061, ⊙=0.1446, ⧖=0.0571, ◇=0.0379, №=0.0273, ⊕=0.0713, ⊗=0.0907, λ=0.0247, ⊞=0.0499, ≍=0.0000, ≡=0.0023
[art 3] jetons=17 contenu=6 connus=5 couverture=0.8333 inconnu=0.1667 inconnu_declare=True confiance=0.249 statut_l3=11v/3i/0f
degres: ∃=0.4500, ∆=0.0196, ∼=0.0560, ↗=0.0028, ⊙=0.1457, ⧖=0.0528, ◇=0.0379, №=0.0184, ⊕=0.0742, ⊗=0.0769, λ=0.0237, ⊞=0.0403, ≍=0.0002, ≡=0.0016
[agregat] couverture_moyenne=0.8053 inconnu_moyen=0.1947 confiance_moyenne=0.2193 statut_l3_total={'vrai': 33, 'inconnu': 9, 'faux': 0} articles_inconnu_declare=3/3
[controles] determinisme=True melange_mots=True hors_lexique_cov=0.0 melange_caracteres_cov_zero=True refus_nan=CALIB_NAN refus_inf=CALIB_INF refus_sha256=CALIB_LEX_SHA256 json_strict=True
report size 10988 
… [3366 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extraction des chiffres exacts pour rédiger la fiche de verdict

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.loads(open('reports/calibration-v14.json').read())\nfor r in d['articles']:\n    st=r['statut_l3_compte']\n    print(f\"| {r['art']} | {r['jetons']} | {r['mots_contenu']} | {r['mots_connus']} | {r['mots_hors_lexique']} | {r['couverture']} | {r['inco … [847 caractères tronqués]`

  ```
| 1 | 34 | 17 | 16 | 1 | 0.9412 | 0.0588 | true | false | 0.2451 | 0.2378 | 11/3/0 | 16 | 0.4706 |
| 2 | 99 | 53 | 34 | 19 | 0.6415 | 0.3585 | true | true | 0.1638 | 0.226 | 11/3/0 | 34 | 0.3434 |
| 3 | 17 | 6 | 5 | 1 | 0.8333 | 0.1667 | true | true | 0.249 | 0.2844 | 11/3/0 | 5 | 0.2941 |

art 1 dist {'n': 17, 'min': 0.0, 'p25': 0.2273, 'mediane': 0.2378, 'p75': 0.2661, 'max': 0.5262, 'moyenne': 0.2451}
art 2 dist {'n': 53, 'min': 0.0, 'p25': 0.0, 'mediane': 0.226, 'p75': 0.2621, 'max': 0.3651, 'moyenne': 0.1638}
art 3 dist {'n': 6, 'min': 0.0, 'p25': 0.257, 'mediane': 0.2844, 'p75': 0.3103, 'max': 0.3586, 'moyenne': 0.249}
pool {'n': 76, 'min': 0.0, 'p25': 0.0, 'mediane': 0.2384, 'p75': 0.2662, 'max': 0.5262, 'moyenne': 0.1887}
degres table:
| ∃ | 0.402441 | 0.395276 | 0.449972 |
| ∆ | 0.033775 | 0.027254 | 0.019594 |
| ∼ | 0.060591 | 0.065742 | 0.055979 |
| ↗ | 0.005270 | 0.006066 | 0.002829 |
| ⊙ | 0.139706 | 0.144566 | 0.145686 |
| ⧖ | 0.061813 | 0.057060 | 0.052811 |
| ◇ | 0.044517 | 0.037860 | 0.037862 |
| № | 0.027900 | 0.027264 | 0.018429 |
| ⊕ | 0.067538 | 0.071331 | 0.074186 |
| ⊗ | 0.088654 | 0.090724 | 0.076887 |
| λ | 0.020849 | 0.024686 | 0.023698 |
| ⊞ | 0.044723 | 
… [725 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche de verdict `reports/rapport-calibration-v14.md`

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-calibration-v14.md", "content": "# La tête de calibration V14 — le lexique rend le contrat RSN (degrés, couverture, inconnu, confiance, statut Ł3)\n\n> **Ligne de roadmap** : **N6.6f** (pièce n°3, tête de calibration) · * … [11750 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-calibration-v14.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction d’une coquille et vérification des 10 premières lignes, des empreintes et des tests

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-calibration-v14.md", "old_string": "au lexique sous le même protocole ; only ensuite envisager un golden et une intégration.", "new_string": "au lexique sous le même protocole ; puis seulement ensuite envisager un golden  … [21 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-calibration-v14.md has been updated successfully.
  ```

- **bash** `{"command": "sed -n '1,10p' reports/rapport-calibration-v14.md | nl -ba", "description": "Verify first 10 lines of report"}`

  ```
1	# La tête de calibration V14 — le lexique rend le contrat RSN (degrés, couverture, inconnu, confiance, statut Ł3)
     2	
     3	> **Ligne de roadmap** : **N6.6f** (pièce n°3, tête de calibration) · **Date** : 2026-12-18
     4	> **Verdict (chiffre)** : ✅ **la tête rend le contrat RSN sur 3 articles DUDH français** : couverture moyenne **0,8053** (art 1 **0,9412**, art 2 **0,6415**, art 3 **0,8333**), `inconnu` moyen **0,1947**, `inconnu_declare` **3/3**, confiance moyenne par article **0,2193** (moyenne poolée **0,1887**, médiane poolée **0,2384**), `statut_l3` **33 vrai / 9 inconnu / 0 faux** sur 42 atomes.
     5	> **Mesure** : `python3 tools/calibration_v14.py --mesurer --json reports/calibration-v14.json --travail work/calibration-v14` → 3 articles `fra` (1, 2, 3) de `data/udhr/articles_propres.jsonl`, 76 mots de contenu dont 55 connus et tous dotés d'un degré, JSON strict relu.
     6	> **Dispositif** : lexique consolidé `reports/lexique-v14-30k.npz` (22 999 mots, 14 atomes, sha256 `aaa505f70c333eceb41782d3cf6eae2f1a082b6a84d7ac720cd3e1cb79fc0dae` vérifié) chargé par `tools/lexique_v14.charger` ; degrés par mot = `clip(Ȳ + ligne, 0)` normalisés ; moyenne sur les mots de con
… [1652 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, hashlib, pathlib\ne=json.loads(pathlib.Path('work/calibration-v14/empreintes.json').read_text())\nr=pathlib.Path('reports/calibration-v14.json')\nsha=hashlib.sha256(r.read_bytes()).hexdigest()\nprint('report sha actuel', sha)\nprint('report sha empreintes' … [568 caractères tronqués]`

  ```
report sha actuel 84c97b6b3e98d7f7e51fb0d8cdf2ab445e4392d4ecbb22c1158a114837e9ea27
report sha empreintes 84c97b6b3e98d7f7e51fb0d8cdf2ab445e4392d4ecbb22c1158a114837e9ea27
match True
reports/calibration-v14.json ok
reports/calibration-v14.json_octets 10988 actuel 10988
tools/calibration_v14.py ok
reports/lexique-v14-30k.npz ok
reports/lexique-v14-30k.meta.json ok
data/udhr/articles_propres.jsonl ok
files dans work/calibration-v14:
  work/calibration-v14/articles/fra-art1.json
  work/calibration-v14/articles/fra-art2.json
  work/calibration-v14/articles/fra-art3.json
  work/calibration-v14/controles.json
  work/calibration-v14/empreintes.json
  work/calibration-v14/instrument.json
  work/calibration-v14/sortie.txt
  ```

- **bash** `{"command": "python3 tools/tests/test_calibration_v14.py 2>&1 | tail -8", "description": "Re-run final test suite"}`

  ```
ResourceWarning: Enable tracemalloc to get the object allocation traceback
...........
----------------------------------------------------------------------
Ran 11 tests in 1.028s

OK
jetons=6 contenu=4 connus=4 couverture=1.0000 inconnu=0.0000 inconnu_declare=False confiance=0.2174 statut_l3=11v/3i/0f
degres: ∃=0.3519, ∆=0.0339, ∼=0.0692, ↗=0.0024, ⊙=0.1323, ⧖=0.0841, ◇=0.0499, №=0.0351, ⊕=0.0653, ⊗=0.0939, λ=0.0249, ⊞=0.0526, ≍=0.0000, ≡=0.0045
  ```

### 🤖 Assistant

⏵ Vérification de l’état git et nettoyage éventuel des caches Python créés

- **bash** `{"command": "git status --short --untracked-files=all | head -40; echo ---; ls -la tools/__pycache__ 2>/dev/null | grep -i calibration || true; ls -la tools/tests/__pycache__ 2>/dev/null | grep -i calibration || true", "description": "Check git status and calibration pycache files"}`

  ```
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
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
 M reports/INDEX.md
 M reports/README.md
 M reports/rapport-a2.6-branchement.md
 M reports/rapport-r0.7-decision.md
?? journal/sessions/0eeb6148-b5c7-4dcb-b086-9a823a153109/d
… [501 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Nettoyage ciblé du cache pyc et contrôle des fichiers autorisés

- **bash** `{"command": "ls -l /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/__pycache__/calibration_v14.cpython-313.pyc 2>/dev/null; ls -l /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/__pycache__/*calibration_v14* 2>/dev/null || echo \"pas de pyc test\"; git status --short --untracked-fi … [124 caractères tronqués]`

  ```
-rw-------. 1 stephane stephane 51848 18 déc 11:38 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/__pycache__/calibration_v14.cpython-313.pyc
pas de pyc test
?? reports/calibration-v14.json
?? reports/rapport-calibration-v14.md
?? tools/calibration_v14.py
?? tools/tests/test_calibration_v14.py
  ```

- **bash** `{"command": "f=/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/__pycache__/calibration_v14.cpython-313.pyc; readlink -f \"$f\"; rm -f \"$f\"; test ! -e \"$f\" && echo \"pyc supprimé\"", "description": "Remove generated calibration pyc file"}`

  ```
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/__pycache__/calibration_v14.cpython-313.pyc
pyc supprimé
  ```

### 🤖 Assistant

⏵ Envoi du résultat autoporteur à l’agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "⏵ 1. fait — tête de calibration V14 livrée : 3 articles DUDH fra, couverture moyenne 0,8053 (0,9412/0,6415/0,8333), inconnu moyen 0,1947, inconnu_déclaré 3/3, confiance moyenne par article 0,2193 (poolée 0,1887, médiane 0,2384), statut … [2031 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — tête de calibration V14 livrée : 3 articles DUDH fra, couverture moyenne 0,8053 (0,9412/0,6415/0,8333), inconnu moyen 0,1947, inconnu_déclaré 3/3, confiance moyenne par article 0,2193 (poolée 0,1887, médiane 0,2384), statut_l3 33 vrai / 9 inconnu / 0 faux à τ=0,01 ; 11 tests verts.
2. fichiers — tools/calibration_v14.py ; tools/tests/test_calibration_v14.py ; reports/rapport-calibration-v14.md ; reports/calibration-v14.json ; work/calibration-v14/ (articles/*, controles.json, instrument.json, empreintes.json, sortie.txt).
3. mesure — python3 tools/calibration_v14.py --mesurer --json reports/calibration-v14.json --travail work/calibration-v14 → 3 articles fra lus, JSON strict relu, sha256 lexique aaa505f7…0dae vérifié, degrés somme 1 (14 atomes), déterminisme identique ; python3 tools/tests/test_calibration_v14.py → 11 tests OK (~1 s).
4. contrôle négatif — mots hors lexique : couverture 0,0, inconnu 1,0, confiance 0,0, 0 vrai/14 inconnu ; caractères mélangés graines 0/1 : couverture 0,0476/0,0, inconnu 0,9524/1,0 ; NaN/±∞ refusés CALIB_NAN/CALIB_INF ; sha256 lexique altéré refusé CALIB_LEX_SHA256 ; JSON strict allow_nan=False ; mélange de mots invariant (sac).
5. ce qui pourrait le rendre faux — calibration sur lexique/proxy (pas chef), tokenisation regex + STOPWORDS_FR proxy sans rôles du décomposeur, confiance = concentration normalisée non validée, seuil couverture 0,90 de garde non mesuré, vecteurs centrés float16 dépendants de Ȳ, corpus 3 articles/76 mots de contenu.
6. limites — non testé : rôles/ordre (identite), intégration moteur, golden des 3 articles, comparaison au chef (checkpoint reports/chef-v14-mlp-torch.npz présent mais non consommé) ; on ne prétend pas battre le lexique.
7. prochaine action — évaluer le chef (matrice+mots) avec la même tête sur les 3 articles et comparer au lexique sous protocole identique ; puis mesurer le seuil de couverture et étendre le corpus.
8. diff d'état — N6.6f pièce n°3 : tête de calibration livrée (calibration_v14.py, 11 tests verts, JSON strict) ; mesure DUDH fra 3 articles : couverture 0,8053, inconnu 0,1947, statut 33 vrai/9 inconnu/0 faux ; non intégrée, aucun golden.
9. commit — aucun (aucun git add, aucun fichier existant modifié).
10. blocage — aucun.

