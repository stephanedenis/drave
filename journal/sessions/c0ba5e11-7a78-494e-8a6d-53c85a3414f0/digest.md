# Session DSH — relecture

- identifiant : `c0ba5e11-7a78-494e-8a6d-53c85a3414f0`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 11:25:31
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis chaque fichier que par extraits ≤ 80 lignes (sed/grep) ; n'ouvre pas les .jsonl en entier ; pas de récit de tâtonnement.

OBJECTIF : robustesse de N4.11 (`reports/rapport-n4-11-couverture-regles.md`, 20 premières lignes seulement) — le split par donnée à 8 règles couvertes faisait **73/80 exact (91,25 %)** au q28 142 M (800 pas, lr 1e-4, terminateur, graine 1). Tester deux contrôles pré-enregistrés avant exécution : (A) **capacité** : même corpus `work/n4-couverture/corpus_train_couverture.jsonl` (784 paires), init **34 M** `work/n2ac/mix1024-60k.pt` (800 pas, lot 4, lr 1e-4, terminateur) évalué sur **E80** (`work/n4-couverture/eval_tenus_canonique.jsonl`) ; (B) **stabilité d'entraînement** : q28 142 M même corpus avec **1 200 pas** (au lieu de 800) évalué sur E80. Regarde `work/n4-sft-142m/eval_split.py` (affiche de l'aide ou 40 lignes) pour l'appel exact (`--modele`, `--device`, `--jeu`, `--sortie`) et `work/n4-analogie/chaine_34m.sh` (extrait) pour l'exemple 34 M. Mesure exact/préfixe global E80 + par règle, et contrôle base non entraînée (0/80 déjà publié ; rejoue-le si simple), fuite 0. Écris le **pré-enregistrement** (question, deux bras, critère : porte ≥80 % exact sur E80 ; on regarde si A ou B retombe sous 80 %) dans le rapport AVANT de lancer les entraînements, avec horodatage.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/n4_robustesse.py` (orchestrateur reproductible des deux bras + éval), `tools/tests/test_n4_robustesse.py`, `reports/rapport-n4-12-robustesse.md`, `reports/resultats-n4-12-robustesse.json`, `work/n4-robustesse/`. Ne modifie aucun fichier existant, ne commite pas, pas de git add. Utilise `~/gpu-env/bin/python` avec `CUDA_VISIBLE_DEVICES=1` (GPU 1) ; pas de GPU 0.

LIVRABLE : fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux), JSON strict, test(s) rapides, résultats exacts/préfixe des deux bras par règle, verdict honnête (un bras qui retombe sous 80 % est un négatif nommé, pas caché). Ne touche à aucun checkpoint existant (sorties sous `work/n4-robustesse/`).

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

⏵ Lecture des extraits de contexte et repérage des scripts d'évaluation

- **bash** `{"command": "sed -n '1,20p' reports/rapport-n4-11-couverture-regles.md", "description": "Lire 20 premières lignes rapport N4.11"}`

  ```
# N4.11 — split par donnée à règles couvertes : 73/80 exact (91,25 %) sur mots tenus
> **Chiffre** : 73/80 exact = 91,25 % et préfixe 73/80 sur E80 (8 règles × 10 mots tenus) ; E160 138/160 (86,25 %) ; témoin mots vus 389/392 (99,23 %).
> **Mesure** : `tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur` puis `work/n4-sft-142m/eval_split.py` greedy 32 o (exact 73/80).
> **Dispositif** : split par donnée — 49 mots vus × 8 règles × 2 casses = 784 paires (graine 0, 98/règle), 10 mots tenus exclus (fuite 0), générateur `tools/generer_consignes_couverture.py`, tests `tools/tests/test_consignes_couverture.py` (8 verts).
> **Contrôle négatif** : base q28 0/80 ; aléatoire 0/80 ; sans règle 0/70 hors identité (10/80, dont 10 `repete` recopiés) ; règle permutée 0/80 ; inversion maj/min 0/20 — contrôles pré-enregistrés ≤ 10 %.
> **Ce qui pourrait le rendre faux** : un seul seed/lr/800 pas ; 80 paires seulement ; 10 mots tenus fixés ; 7/7 échecs sur mots accentués (forêt, désert, île) ; corpus train en deux casses (cas identité maj/min).
> **Porte** : ✅ atteinte (91,25 % ≥ 80 % exact su
… [1106 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,40p' work/n4-sft-142m/eval_split.py; echo \"---AIDE---\"; ls -la work/n4-sft-142m work/n4-couverture work/n2ac work/n4-analogie 2>&1 | head -80", "description": "Lire eval_split.py et lister dossiers work"}`

  ```
#!/usr/bin/env python3
"""eval_split.py — évalue un modèle sur des jeux JSONL nommés (préfixe + exact).
usage: eval_split.py --modele M.pt --device cuda --jeu nom=chemin.jsonl [...] --sortie out.json
"""
from __future__ import annotations
import argparse, json, pathlib, sys
RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))
import torch
from tools.generer_natif import charger

@torch.no_grad()
def generer(m, prompt, n=32):
    ids = list(prompt.encode("utf-8")) or [32]; debut = len(ids)
    dev = next(m.parameters()).device
    for _ in range(n):
        x = torch.tensor([ids[-m.cfg.max_pos:]], dtype=torch.long, device=dev)
        s = int(m(x)["logits"][0, -1].argmax()); ids.append(s)
        if s == 10: break
    return bytes(ids[debut:]).decode("utf-8", "replace")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modele", required=True)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--jeu", action="append", required=True)
    ap.add_argument("--sortie", required=True)
    a = ap.parse_args()
    m, cfg = charger(a.modele, a.device)
    res = {"modele": a.modele, "parametres": m.nb_parametres(), "jeux": 
… [6376 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' work/n4-analogie/chaine_34m.sh", "description": "Lire exemple chaîne 34M"}`

  ```
#!/bin/bash
# Contrôle capacité 34 M : même corpus analogie N4.9 (882 paires), 800 pas, GPU1.
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
export PYTHONPATH=. CUDA_VISIBLE_DEVICES=1
D=work/n4-sft-142m
OUT=work/n4-analogie
echo "=== train 34M $(date '+%F %T') ==="
~/gpu-env/bin/python tools/sft_natif.py --init work/n2ac/mix1024-60k.pt \
  --data "$OUT/consignes_train_analogie_regen.jsonl" \
  --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur \
  --sortie "$OUT/ref34m-analogie800.pt" > "$OUT/sft-ref34m-analogie800.log" 2>&1
echo "train code $? $(date '+%F %T')"
tail -14 "$OUT/sft-ref34m-analogie800.log"
~/gpu-env/bin/python "$D/eval_split.py" --modele "$OUT/ref34m-analogie800.pt" --device cuda \
  --jeu val40=data/consignes_val.jsonl \
  --jeu train40="$OUT/consignes_train_echantillon40.jsonl" \
  --jeu inedites="$D/consignes_inedites.jsonl" \
  --jeu vues_mots_tenus="$D/eval_regles_vues_mots_tenus.jsonl" \
  --jeu tenues_mots_tenus="$D/eval_regles_tenues_mots_tenus.jsonl" \
  --sortie "$OUT/eval-ref34m_analogie800.json" > "$OUT/eval-ref34m_analogie800.log" 2>&1
echo "eval code $? $(date '+%F %T')"
cat "$OUT/eval-ref34m_analogie800.log"
  ```

- **bash** `{"command": "ls tools/ | grep -i n4; echo \"---tests---\"; ls tools/tests/ | grep -i n4; echo \"---reports---\"; ls reports/ | grep -i n4", "description": "Repérer outils tests et rapports N4 existants"}`

  ```
n4_dessin_b.py
---tests---
---reports---
n4-10-split-regles.json
n4-9-terminateur.json
n4-consignes-142m.json
rapport-n4-10-split-regles.md
rapport-n4-11-couverture-regles.md
rapport-n4-9-regles-analogues.md
rapport-n4-9-terminateur.md
rapport-n4-consignes-142m.md
rapport-n4-dessin-b.md
rapport-n4-porte-execution.md
resultats-n4-11-couverture.json
resultats-n4-regles-analogues.json
  ```

### 🤖 Assistant

⏵ Inspection des formats de données et des interfaces d'entraînement

- **bash** `{"command": "sed -n '41,80p' work/n4-sft-142m/eval_split.py; echo \"===JSON===\"; cat reports/resultats-n4-11-couverture.json | head -c 2000", "description": "Lire fin eval_split.py et JSON N4.11"}`

  ```
res["jeux"][nom] = {"n": len(det), "prefixe": f"{pre}/{len(det)}", "exact": f"{ex}/{len(det)}",
                            "prefixe_n": pre, "exact_n": ex, "details": det}
        print(f"[{nom}] préfixe {pre}/{len(det)} · exact {ex}/{len(det)}", flush=True)
    p = pathlib.Path(a.sortie); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
===JSON===
{
  "tache": "N4.11 — couverture des règles à l'entraînement, split par donnée (mots tenus)",
  "ligne_roadmap": "N4",
  "date_utc": "2026-12-18",
  "pre_enregistrement": {
    "fichier": "work/n4-couverture/preregistrement.md",
    "sha256": "ac90f2991c220888b211de95cbe26ba7169c4a3ee05d27361b8a9a3caf7d0822",
    "gele_avant_entrainement": true,
    "horodatage_section_utc": "2026-12-18 16:15:22 UTC",
    "debut_entrainement_utc": "2026-12-18 16:15:50 UTC",
    "seuils_inchanges": true,
    "critere_porte": "exact >= 80 % sur E80 (8 règles × 10 mots tenus = 80 paires)",
    "seuil_porte_pct": 80.0
  },
  "split": {
    "type": "par_donnee (mots tenus à l'écart, toutes les règles couvertes à l'entraînement)",
    "da
… [1246 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/n4-couverture/ | head -40; echo \"===counts===\"; wc -l work/n4-couverture/corpus_train_couverture.jsonl work/n4-couverture/eval_tenus_canonique.jsonl; echo \"===samples===\"; head -2 work/n4-couverture/corpus_train_couverture.jsonl; head -2 work/n4-couverture/eval_tenus_can … [77 caractères tronqués]`

  ```
total 554844
drwxr-xr-x. 1 stephane stephane      1120 18 déc 11:18 .
drwxr-xr-x. 1 stephane stephane      8070 18 déc 11:24 ..
-rw-r--r--. 1 stephane stephane      7811 18 déc 11:14 controle_aleatoire.jsonl
-rw-r--r--. 1 stephane stephane      2716 18 déc 11:14 controle_inversion_casse.jsonl
-rw-r--r--. 1 stephane stephane     10731 18 déc 11:14 controle_permute.jsonl
-rw-r--r--. 1 stephane stephane      9691 18 déc 11:14 controle_sans_regle.jsonl
-rw-r--r--. 1 stephane stephane     57514 18 déc 11:14 corpus_train_couverture.jsonl
-rw-r--r--. 1 stephane stephane     14118 18 déc 11:18 eval_base_q28.json
-rw-r--r--. 1 stephane stephane       104 18 déc 11:18 eval_base_q28.log
-rw-r--r--. 1 stephane stephane    135050 18 déc 11:18 eval_q28-couverture.json
-rw-r--r--. 1 stephane stephane       724 18 déc 11:18 eval_q28-couverture.log
-rw-r--r--. 1 stephane stephane      7083 18 déc 11:14 eval_tenus_canonique.jsonl
-rw-r--r--. 1 stephane stephane       897 18 déc 11:14 eval_tenus_crochets.jsonl
-rw-r--r--. 1 stephane stephane     14166 18 déc 11:14 eval_tenus_deux_casses.jsonl
-rw-r--r--. 1 stephane stephane       866 18 déc 11:14 eval_tenus_deux.jsonl
-rw-r--r--. 1 stephane stephane 
… [1317 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/nuit-26-11/q28.pt work/n2ac/mix1024-60k.pt 2>&1; echo \"===sft help===\"; ~/gpu-env/bin/python tools/sft_natif.py --help 2>&1 | head -40; echo \"===prereg===\"; ls work/n4-couverture/preregistrement.md 2>&1; head -30 work/n4-couverture/preregistrement.md 2>/dev/null", "descr … [69 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 137248341  3 nov 17:22 work/n2ac/mix1024-60k.pt
-rw-r--r--. 1 stephane stephane 567776365 27 nov 06:39 work/nuit-26-11/q28.pt
===sft help===
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py", line 16, in <module>
    from tools.native_model import NativeConfig, NativeModel
ModuleNotFoundError: No module named 'tools'
===prereg===
work/n4-couverture/preregistrement.md
# N4.11 — couverture des règles à l'entraînement, split par donnée (mots tenus)

> **Statut de ce fichier au moment de l'écriture** : section de **pré-enregistrement** rédigée
> le **2026-12-18 16:15 UTC**, **avant tout entraînement**. Les résultats mesurés seront
> ajoutés **après** la section « Pré-enregistrement », sans modifier celle-ci ni ses seuils.

## 0. Pré-enregistrement (écrit avant entraînement, seuils gelés)

### Question

Clore la question de N4/R31 : « couvrir chaque règle à l'entraînement vs séparer règle/donnée ».
Le split **par règle** N4.10 a montré **0 transfert zéro-shot** (0/20, 0/98 sur les règles tenues).
Ce run teste le pendant **split par donnée** : toutes les **8 règles** sont couvertes à
l'entraîneme
… [1475 caractères tronqués]
  ```

- **bash** `{"command": "head -80 tools/tests/test_consignes_couverture.py 2>&1; echo \"===gen===\"; grep -n \"def \\|regle\\|rule\" tools/generer_consignes_couverture.py | head -40", "description": "Lire début test et structure règles"}`

  ```
#!/usr/bin/env python3
"""Tests du générateur N4.11 `tools/generer_consignes_couverture.py`."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import generer_consignes_couverture as g  # noqa: E402

DATA_TRAIN = RACINE / "data" / "consignes_train.jsonl"
DATA_VAL = RACINE / "data" / "consignes_val.jsonl"


def test_regles_et_comptes():
    assert [r[0] for r in g.REGLES] == [
        "repete", "maj", "min", "deux", "parentheses", "guillemets", "crochets", "trois_fois",
    ]
    train = g.generer_train(DATA_TRAIN, 0)
    assert len(train) == 784
    for regle in g.LIBELLES:
        assert sum(1 for e in train if e["regle"] == regle) == 98
    assert len({e["q"] for e in train}) == 784


def test_transformations():
    assert g.TRANSFOS["repete"]("forêt") == "forêt"
    assert g.TRANSFOS["maj"]("forêt") == "FORÊT"
    assert g.TRANSFOS["min"]("FORÊT") == "forêt"
    assert g.TRANSFOS["deux"]("tour") == "tour tour"
    assert g.TRANSFOS["parentheses"]("tour") == "(tour)"
    assert g.TRANSFOS["guillemets"]("tour") == "« tour »"
    assert g.TRANS
… [4253 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des options d'entraînement, graine et état du GPU 1

- **bash** `{"command": "PYTHONPATH=. ~/gpu-env/bin/python tools/sft_natif.py --help 2>&1 | head -40; echo \"===sft extrait===\"; grep -n \"seed\\|random\\|argparse\\|add_argument\\|torch.manual_seed\\|shuffle\\|--\" tools/sft_natif.py | head -60", "description": "Aide et graines de sft_natif.py"}`

  ```
usage: sft_natif.py [-h] [--init INIT] [--data DATA] [--pas PAS] [--lot LOT]
                    [--lr LR] [--device DEVICE] [--sortie SORTIE]
                    [--terminateur]

options:
  -h, --help       show this help message and exit
  --init INIT
  --data DATA
  --pas PAS
  --lot LOT
  --lr LR
  --device DEVICE
  --sortie SORTIE
  --terminateur    N4.9 : ajouter un \n à la fin de la réponse cible
                   (apprendre l'arrêt)
===sft extrait===
8:N4.9 : `--terminateur` ajoute un `\n` à la fin de la cible (apprendre l'arrêt ;
14:import argparse, json, pathlib, random, torch
33:    ap = argparse.ArgumentParser()
34:    ap.add_argument("--init", default="/tmp/drave-n0-prof20k-5.pt")
35:    ap.add_argument("--data", default="data/instructions_fr.jsonl")
36:    ap.add_argument("--pas", type=int, default=500)
37:    ap.add_argument("--lot", type=int, default=4)
38:    ap.add_argument("--lr", type=float, default=1e-4)
39:    ap.add_argument("--device", default="cuda")
40:    ap.add_argument("--sortie", default="/tmp/drave-n0-sft.pt")
41:    ap.add_argument("--terminateur", action="store_true",
44:    torch.manual_seed(1)
49:    data = paires(a.data); rng = random.Random(0)
  ```

- **bash** `{"command": "cat work/n4-couverture/train.log; echo \"===eval log===\"; cat work/n4-couverture/eval_q28-couverture.log; echo \"===base===\"; cat work/n4-couverture/eval_base_q28.log", "description": "Lire journaux d'entraînement et d'évaluation N4.11"}`

  ```
start 2026-12-18 16:15:50 UTC
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py:63: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:836.)
  print(f"pas {pas} · perte {float(perte):.4f}", flush=True)
pas 100 · perte 0.0713
pas 200 · perte 0.0470
pas 300 · perte 0.0031
pas 400 · perte 0.0029
pas 500 · perte 0.0112
pas 600 · perte 0.0006
pas 700 · perte 0.0030
pas 800 · perte 0.0003
{
 "sortie": "work/n4-couverture/q28-couverture.pt",
 "pas": 800,
 "paires": 784,
 "terminateur": true
}
end 2026-12-18 16:16:47 UTC
===eval log===
start 2026-12-18 16:16:55 UTC
[tenus_repete] préfixe 9/10 · exact 9/10
[tenus_maj] préfixe 7/10 · exact 7/10
[tenus_min] préfixe 8/10 · exact 8/10
[tenus_deux] préfixe 10/10 · exact 10/10
[tenus_parentheses] préfixe 10/10 · exact 10/10
[tenus_guillemets] préfixe 10/10 · exact 10/10
[tenus_crochets] préfixe 9/10 · exact 9/10
[tenus_trois_fois] préfixe 10/10 · exact 10/10
[tenus_deux_casses] préfixe 138/160 · exact 138/160
[vus_canonique] préfixe 389/392 · exact 389
… [340 caractères tronqués]
  ```

- **bash** `{"command": "nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv; echo \"===date===\"; date -u '+%Y-%m-%d %H:%M:%S UTC'; echo \"===sha===\"; sha256sum work/n4-couverture/corpus_train_couverture.jsonl work/n4-couverture/eval_tenus_canonique.jsonl tools/sft_natif.py … [97 caractères tronqués]`

  ```
index, name, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, Quadro RTX 5000, 1058 MiB, 16384 MiB, 4 %
1, Quadro RTX 5000, 2 MiB, 16384 MiB, 0 %
===date===
2026-12-18 16:26:06 UTC
===sha===
c92226303cb74df5968faae277f58ebcee489cc56160e90396f00ef3dca67aac  work/n4-couverture/corpus_train_couverture.jsonl
854e7b4bfcb7205c9a77d9b8b668319124c3bc5ea3d9f98df6d9427c12a126cb  work/n4-couverture/eval_tenus_canonique.jsonl
7ca167dd90fc3f93d6f185c248b0b07a7ca662ab08d8ce673f4837becc647473  tools/sft_natif.py
663f5bb938ed80c92250c73069d48ce0183b7a1107f7008b4ebb03e8af5d7629  tools/generer_consignes_couverture.py
  ```

- **bash** `{"command": "sed -n '31,80p' work/n4-couverture/preregistrement.md", "description": "Lire suite pré-enregistrement N4.11"}`

  ```
### Jeux d'évaluation (mots tenus, jamais vus à l'entraînement)

- **Jeu primaire `E80`** (`eval_tenus_canonique.jsonl`) : 8 règles × 10 mots tenus = **80 paires**,
  forme canonique alignée sur les jeux existants (`min` reçoit le mot en MAJUSCULES, `maj` le
  mot en minuscules, les 6 autres règles le mot en minuscules). Un fichier par règle
  (`eval_tenus_<regle>.jsonl`, 10 paires chacun) pour le détail par règle.
- **Jeu secondaire `E160`** (`eval_tenus_deux_casses.jsonl`) : 8 règles × 10 mots × 2 casses
  = **160 paires**, rapporté à titre de robustesse (hors porte).
- **Témoin positif `V392`** (`eval_vus_canonique.jsonl`) : 8 règles × 49 mots vus = **392 paires**
  (vérifie que les règles sont apprises sur les mots vus).

### Critère de succès pré-enregistré (porte)

1. **Porte principale** : **exact ≥ 80 % sur `E80`** (soit ≥ 64/80), évaluation greedy 32 octets,
   arrêt sur `\n`. Le préfixe est rapporté à côté, mais la porte porte sur l'**exact**.
2. **Couverture** : les 8 règles ont 98 paires chacune dans le train (vérifié par test), et les
   résultats sont rapportés **par règle et global** (exact et préfixe), y compris `maj`, `min`,
   `crochets`, `trois_fois`.
3. **Fuite*
… [2178 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l'espace de travail et de pytest avant écriture de l'orchestrateur

- **bash** `{"command": "ls -la work/n4-robustesse 2>&1; ~/gpu-env/bin/python -c \"import pytest, sys; print('pytest', pytest.__version__, 'python', sys.version.split()[0])\"; echo \"===sample eval fields===\"; ~/gpu-env/bin/python - <<'PY'\nimport json, pathlib\nfor name in [\"work/n4-couverture/corpus_train_c … [430 caractères tronqués]`

  ```
ls: cannot access 'work/n4-robustesse': No such file or directory
===sample eval fields===
work/n4-couverture/corpus_train_couverture.jsonl 784 ['q', 'r', 'regle']
  regles: {'repete': 98, 'crochets': 98, 'trois_fois': 98, 'guillemets': 98, 'min': 98, 'parentheses': 98, 'deux': 98, 'maj': 98}
work/n4-couverture/eval_tenus_canonique.jsonl 80 ['mot', 'q', 'r', 'regle']
  regles: {'repete': 10, 'maj': 10, 'min': 10, 'deux': 10, 'parentheses': 10, 'guillemets': 10, 'crochets': 10, 'trois_fois': 10}
[stderr]
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pytest, sys; print('pytest', pytest.__version__, 'python', sys.version.split()[0])
    ^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pytest'
  ```

### 🤖 Assistant

⏵ Recherche de l'interpréteur de tests disponible

- **bash** `{"command": "python3 -m pytest --version 2>&1; which pytest 2>&1; ls tools/tests | head -20; grep -n \"pytest\" tools/toutes-les-portes.sh 2>/dev/null | head -10", "description": "Vérifier pytest système et conventions de tests"}`

  ```
pytest 9.1.1
/home/stephane/.local/bin/pytest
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
  ```

### 🤖 Assistant

⏵ Inspection de la structure du JSON d'évaluation de référence N4.11

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib\np=pathlib.Path(\"work/n4-couverture/eval_q28-couverture.json\")\nd=json.loads(p.read_text())\nprint(sorted(d.keys()))\nfor k,v in d[\"jeux\"].items():\n    print(k, {kk: vv for kk, vv in v.items() if kk!=\"details\"})\nPY\necho \"===base q28 keys= … [301 caractères tronqués]`

  ```
['jeux', 'modele', 'parametres']
tenus_repete {'n': 10, 'prefixe': '9/10', 'exact': '9/10', 'prefixe_n': 9, 'exact_n': 9}
tenus_maj {'n': 10, 'prefixe': '7/10', 'exact': '7/10', 'prefixe_n': 7, 'exact_n': 7}
tenus_min {'n': 10, 'prefixe': '8/10', 'exact': '8/10', 'prefixe_n': 8, 'exact_n': 8}
tenus_deux {'n': 10, 'prefixe': '10/10', 'exact': '10/10', 'prefixe_n': 10, 'exact_n': 10}
tenus_parentheses {'n': 10, 'prefixe': '10/10', 'exact': '10/10', 'prefixe_n': 10, 'exact_n': 10}
tenus_guillemets {'n': 10, 'prefixe': '10/10', 'exact': '10/10', 'prefixe_n': 10, 'exact_n': 10}
tenus_crochets {'n': 10, 'prefixe': '9/10', 'exact': '9/10', 'prefixe_n': 9, 'exact_n': 9}
tenus_trois_fois {'n': 10, 'prefixe': '10/10', 'exact': '10/10', 'prefixe_n': 10, 'exact_n': 10}
tenus_deux_casses {'n': 160, 'prefixe': '138/160', 'exact': '138/160', 'prefixe_n': 138, 'exact_n': 138}
vus_canonique {'n': 392, 'prefixe': '389/392', 'exact': '389/392', 'prefixe_n': 389, 'exact_n': 389}
controle_aleatoire {'n': 80, 'prefixe': '0/80', 'exact': '0/80', 'prefixe_n': 0, 'exact_n': 0}
controle_sans_regle {'n': 80, 'prefixe': '10/80', 'exact': '10/80', 'prefixe_n': 10, 'exact_n': 10}
controle_permute {'n': 80, 'pre
… [274 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la définition existante de la fuite avant codage

- **bash** `{"command": "sed -n '235,256p' tools/generer_consignes_couverture.py", "description": "Lire fonction verifier_fuite existante"}`

  ```
def verifier_fuite(exemples_train: list[dict], mots_tenus: list[str]) -> dict:
    """Compte les occurrences (sous-chaîne insensible à la casse) des mots tenus dans le train."""
    par_mot = {m: 0 for m in mots_tenus}
    for e in exemples_train:
        texte = (e["q"] + " " + e["r"]).casefold()
        for mot in mots_tenus:
            if mot.casefold() in texte:
                par_mot[mot] += 1
    return {
        "mots_tenus": list(mots_tenus),
        "occurrences_train": sum(par_mot.values()),
        "occurrences_par_mot": {k: v for k, v in par_mot.items() if v},
        "fuite": sum(par_mot.values()) != 0,
    }


def ecrire_jsonl(exemples: list[dict], sortie: pathlib.Path) -> None:
    sortie.parent.mkdir(parents=True, exist_ok=True)
    contenu = "".join(json.dumps(e, ensure_ascii=False) + "\n" for e in exemples)
    sortie.write_text(contenu, encoding="utf-8")
  ```

### 🤖 Assistant

⏵ Écriture de l'orchestrateur reproductible N4.12 avec pré-enregistrement horodaté

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_robustesse.py", "content": "#!/usr/bin/env python3\n\"\"\"N4.12 — orchestrateur reproductible de robustesse de N4.11.\n\nDeux bras pré-enregistrés avant tout entraînement :\n  A. capacité  : init 34 M `work/n2ac/mix1024-60k.pt`, … [40821 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_robustesse.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Ajout de la garde temporelle et écriture des tests rapides

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_robustesse.py", "old_string": "import pathlib\nimport subprocess\nimport sys", "new_string": "import pathlib\nimport subprocess\nimport sys\nimport time"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_robustesse.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_robustesse.py", "old_string": "    debut = horodatage_utc()\n    if not ordre_temporel_strict(p[\"horodatage_utc\"], debut):\n        raise RuntimeError(\"l'entraînement ne commence pas strictement après le pré-enregistrement\") … [342 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_robustesse.py has been updated successfully.
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_robustesse.py", "content": "#!/usr/bin/env python3\n\"\"\"Tests rapides de l'orchestrateur N4.12 `tools/n4_robustesse.py`.\"\"\"\nfrom __future__ import annotations\n\nimport json\nimport pathlib\nimport sys\n\nimport … [9311 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_robustesse.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Nettoyage d'une assertion de test et exécution de la suite rapide

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_robustesse.py", "old_string": "    assert \"800\" in texte and \"1 200\" in texte\n    assert \"tensor\" not in texte  # placeholder\n    assert \"≥ 64/80\" in texte", "new_string": "    assert \"800\" in texte and \" … [51 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_robustesse.py has been updated successfully.
  ```

- **bash** `{"command": "python3 -m pytest tools/tests/test_n4_robustesse.py -q", "description": "Exécuter les tests rapides N4.12 avant entraînement"}`

  ```
.......F.                                                                [100%]
=================================== FAILURES ===================================
________________ test_rapport_fiche_10_lignes_et_negatif_nomme _________________

    def test_rapport_fiche_10_lignes_et_negatif_nomme():
        par_a = {
            "repete": 9, "maj": 7, "min": 8, "deux": 10,
            "parentheses": 10, "guillemets": 10, "crochets": 9, "trois_fois": 0,
        }
        par_b = {
            "repete": 9, "maj": 7, "min": 8, "deux": 10,
            "parentheses": 10, "guillemets": 10, "crochets": 9, "trois_fois": 10,
        }
        zero = _resume_synthetique({regle: 0 for regle in r.REGLES_ORDRE})
        res = {
            "bras": {
                "A": {
                    "titre": "Bras A — capacité 34 M, 800 pas",
                    "eval": _resume_synthetique(par_a), "porte": False,
                },
                "B": {
                    "titre": "Bras B — stabilité 142 M (q28), 1 200 pas",
                    "eval": _resume_synthetique(par_b), "porte": True,
                },
            },
            "controles": {
                "base_q28_non_entrainee": {"tit
… [4931 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction de l'accès aux scores des contrôles dans la fiche verdict

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_robustesse.py", "old_string": "        f\"> **Contrôle négatif** : base q28 non entraînée {ba['exact']} exact ; base 34 M \"\n        f\"`mix1024-60k.pt` non entraînée {bb['exact']} exact ; fuite mots tenus \"", "new_string": "  … [195 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_robustesse.py has been updated successfully.
  ```

- **bash** `{"command": "python3 -m pytest tools/tests/test_n4_robustesse.py -q", "description": "Relancer les tests rapides N4.12"}`

  ```
.......F.                                                                [100%]
=================================== FAILURES ===================================
________________ test_rapport_fiche_10_lignes_et_negatif_nomme _________________

    def test_rapport_fiche_10_lignes_et_negatif_nomme():
        par_a = {
            "repete": 9, "maj": 7, "min": 8, "deux": 10,
            "parentheses": 10, "guillemets": 10, "crochets": 9, "trois_fois": 0,
        }
        par_b = {
            "repete": 9, "maj": 7, "min": 8, "deux": 10,
            "parentheses": 10, "guillemets": 10, "crochets": 9, "trois_fois": 10,
        }
        zero = _resume_synthetique({regle: 0 for regle in r.REGLES_ORDRE})
        res = {
            "bras": {
                "A": {
                    "titre": "Bras A — capacité 34 M, 800 pas",
                    "eval": _resume_synthetique(par_a), "porte": False,
                },
                "B": {
                    "titre": "Bras B — stabilité 142 M (q28), 1 200 pas",
                    "eval": _resume_synthetique(par_b), "porte": True,
                },
            },
            "controles": {
                "base_q28_non_entrainee": {"tit
… [2278 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajustement de l'assertion sur le libellé du négatif nommé

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_robustesse.py", "old_string": "    assert \"négatif nommé\" in rapport\n    assert \"Bras A sous la porte\" in rapport", "new_string": "    assert \"négatif nommé\" in rapport\n    assert \"**négatif nommé** — bras A\ … [14 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_robustesse.py has been updated successfully.
  ```

- **bash** `{"command": "python3 -m pytest tools/tests/test_n4_robustesse.py -q", "description": "Relancer les tests rapides N4.12"}`

  ```
.........                                                                [100%]
9 passed in 0.19s
  ```

### 🤖 Assistant

⏵ Écriture du pré-enregistrement horodaté dans le rapport avant tout entraînement

- **bash** `{"command": "python3 tools/n4_robustesse.py pre-registrer && echo \"=== rapport tête ===\" && head -20 reports/rapport-n4-12-robustesse.md && echo \"=== sha256 ===\" && sha256sum work/n4-robustesse/preregistrement.md work/n4-robustesse/rapport-pre-enregistrement.md reports/rapport-n4-12-robustesse.m … [102 caractères tronqués]`

  ```
pré-enregistrement écrit 2026-12-18 16:30:44 UTC
sha256 preregistrement.md : fe29cb429278ea26ed1b2d840446994b4ea9e6d4a12591518267ae75420ec70b
sha256 rapport pré : 762030f20be44b5d1a3ea3207e56ea9d11d0cb115498ff708a96e91133ae1d8a
fuite : 0 occurrence(s) — OK
=== rapport tête ===
# N4.12 — Robustesse de N4.11 : capacité 34 M et stabilité 142 M à 1 200 pas

> **Statut** : pré-enregistrement écrit **avant** tout entraînement N4.12 (horodatage
> ci-dessous) ; les résultats mesurés seront ajoutés après cette section sans modifier
> le pré-enregistrement ni ses seuils. Instantané immuable :
> `work/n4-robustesse/rapport-pre-enregistrement.md`.

## 0. Pré-enregistrement (écrit avant tout entraînement N4.12, seuils gelés)

**Horodatage d'écriture (UTC)** : 2026-12-18 16:30:44 UTC — rédigé **avant** tout lancement
d'entraînement N4.12. Copie horodatée : `work/n4-robustesse/preregistrement.md`.

**Référence N4.11** : split par donnée, q28 142 M, 800 pas, lot 4, lr 1e-4, terminateur,
graine 1 : **73/80 exact (91,25 %)** sur E80 ; porte pré-enregistrée **≥ 80 % exact (≥ 64/80)**.

### Question

La porte N4.11 (≥ 80 % exact sur E80) est-elle robuste à **(A) une capacité réduite**
(34 M au lieu de
… [516 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lancement du bras A (34 M, 800 pas) puis évaluation E80

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_robustesse.py bras --bras A", "description": "Entraîner et évaluer le bras A 34 M", "timeoutMs": 300000}`

  ```
bras A: entraînement 2026-12-18 16:30:51 UTC → 2026-12-18 16:31:31 UTC ; éval 2026-12-18 16:31:31 UTC → 2026-12-18 16:31:41 UTC
  ```

### 🤖 Assistant

⏵ Lancement du bras B (142 M, 1 200 pas) puis évaluation E80

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_robustesse.py bras --bras B", "description": "Entraîner et évaluer le bras B 142 M 1200 pas", "timeoutMs": 300000}`

  ```
bras B: entraînement 2026-12-18 16:31:44 UTC → 2026-12-18 16:33:12 UTC ; éval 2026-12-18 16:33:12 UTC → 2026-12-18 16:33:23 UTC
  ```

### 🤖 Assistant

⏵ Évaluation des deux bases non entraînées sur E80

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_robustesse.py bases", "description": "Évaluer bases q28 et 34M non entraînées", "timeoutMs": 300000}`

  ```
base_q28_non_entrainee: éval 2026-12-18 16:33:26 UTC → 2026-12-18 16:33:51 UTC
base_34m_init: éval 2026-12-18 16:33:51 UTC → 2026-12-18 16:34:14 UTC
  ```

### 🤖 Assistant

⏵ Agrégation des résultats, écriture du JSON strict et du rapport final

- **bash** `{"command": "python3 tools/n4_robustesse.py agreger", "description": "Agréger les résultats N4.12"}`

  ```
JSON strict : reports/resultats-n4-12-robustesse.json
rapport     : reports/rapport-n4-12-robustesse.md
bras A: exact 66/80 (82,50 %) · préfixe 66/80 · porte=True
bras B: exact 70/80 (87,50 %) · préfixe 70/80 · porte=True
base_q28_non_entrainee: exact 0/80 · préfixe 0/80
base_34m_init: exact 0/80 · préfixe 0/80
fuite: 0 occurrence(s)
  ```

### 🤖 Assistant

⏵ Vérification des tests, du JSON strict et de la fiche verdict

- **bash** `{"command": "python3 -m pytest tools/tests/test_n4_robustesse.py -q; echo \"=== head report ===\"; sed -n '1,14p' reports/rapport-n4-12-robustesse.md; echo \"=== table par règle ===\"; grep -n -A 12 '^### 1.2' reports/rapport-n4-12-robustesse.md | head -20", "description": "Exécuter tests et relire  … [24 caractères tronqués]`

  ```
.........                                                                [100%]
9 passed in 0.14s
=== head report ===
# N4.12 — Robustesse de N4.11 : capacité 34 M et stabilité 142 M à 1 200 pas
> **Chiffre** : bras A (capacité 34 M, 800 pas) **66/80 exact (82,50 %)**, préfixe 66/80 ; bras B (stabilité 142 M, 1 200 pas) **70/80 exact (87,50 %)**, préfixe 70/80 ; sur E80 (80 paires) ; référence N4.11 73/80 exact (91,25 %).
> **Mesure** : `tools/sft_natif.py` (corpus 784 paires, lot 4, lr 1e-4, `--terminateur`, GPU 1) puis `work/n4-sft-142m/eval_split.py` greedy 32 o, arrêt sur `\n`, exact/préfixe globaux et par règle sur E80.
> **Dispositif** : split par donnée N4.11 (49 mots vus × 8 règles × 2 casses = 784 ; 10 mots tenus × 8 règles = 80), graines `torch.manual_seed(1)` / `random.Random(0)`, pré-enregistrement horodaté avant entraînement, sorties sous `work/n4-robustesse/`.
> **Contrôle négatif** : base q28 non entraînée 0/80 exact ; base 34 M `mix1024-60k.pt` non entraînée 0/80 exact ; fuite mots tenus 0 occurrence(s) dans le train (attendu 0).
> **Ce qui pourrait le rendre faux** : un seul seed par bras, un seul couple lot/lr, E80 limité à 80 paires / 10 mots tenus, évaluation gr
… [1607 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib\np=pathlib.Path(\"reports/resultats-n4-12-robustesse.json\")\nt=p.read_text(encoding=\"utf-8\")\ndef refuse(x): raise ValueError(x)\nd=json.loads(t, parse_constant=refuse)\nprint(\"JSON strict OK, clés:\", sorted(d.keys()))\nfor l in (\"A\",\"B\"): … [996 caractères tronqués]`

  ```
JSON strict OK, clés: ['bras', 'controles', 'date_utc', 'dispositif', 'ligne_roadmap', 'manifeste', 'pre_enregistrement', 'reference_n4_11', 'tache', 'verdict']
Bras A: exact 66/80 (82.5 %) prefixe 66/80 porte=True
   {'repete': ('9/10', '9/10'), 'maj': ('7/10', '7/10'), 'min': ('8/10', '8/10'), 'deux': ('9/10', '9/10'), 'parentheses': ('7/10', '7/10'), 'guillemets': ('8/10', '8/10'), 'crochets': ('9/10', '9/10'), 'trois_fois': ('9/10', '9/10')}
Bras B: exact 70/80 (87.5 %) prefixe 70/80 porte=True
   {'repete': ('9/10', '9/10'), 'maj': ('7/10', '7/10'), 'min': ('8/10', '8/10'), 'deux': ('10/10', '10/10'), 'parentheses': ('9/10', '9/10'), 'guillemets': ('9/10', '9/10'), 'crochets': ('9/10', '9/10'), 'trois_fois': ('9/10', '9/10')}
base_q28_non_entrainee 0/80 0/80
base_34m_init 0/80 0/80
fuite: 0 False
ref N4.11: 73/80 91.25
verdict: Les deux bras tiennent la porte pré-enregistrée (≥ 80 % exact sur E80) : capacité 34 M (800 pas) et 1 200 pas sur q28 142 M ne font pas retomber le score sous 80 % sur ce dispositif.
prereg ts: 2026-12-18 16:30:44 UTC
debut A/B: 2026-12-18 16:30:51 UTC / 2026-12-18 16:31:44 UTC
=== git status ===
 M docs/README.md
 M docs/implantation/plan-4-fpga-40g.md
… [1425 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout d'une comparaison explicite à la référence N4.11 dans le verdict du rapport

- **bash** `{"command": "grep -n \"Les deux bras sont rapportés\\|VerDD\\|## 2. Verdict\\|verdict_txt\" tools/n4_robustesse.py | head -20", "description": "Repérer la section verdict dans l'orchestrateur"}`

  ```
448:    verdict_txt = _verdict_honnete(resultats)
481:        + "## 2. Verdict honnête\n\n"
482:        + f"{verdict_txt}\n\n"
491:        + "- Les deux bras sont rapportés intégralement, sans déplacer le seuil de 80 % ; "
  ```

- **bash** `{"command": "sed -n '470,497p' tools/n4_robustesse.py", "description": "Lire fin du générateur de rapport"}`

  ```
+ f"({par_mot_txt}) ; `fuite={str(fuite['fuite']).lower()}` — attendu 0.\n"
        + "- **Contrôles de non-régression N4.11** (non rejoués ici, publiés) : règle permutée "
        + "0/80, inversion de casse 0/20, aléatoire 0/80, sans règle 10/80 (dont 10 recopies "
        + "`repete`), témoin mots vus 389/392.\n\n"
        + "### 1.4 Horodatage et preuve d'antériorité\n\n"
        + "\n".join(lignes_temps)
        + f"\n- Manifeste : `work/n4-robustesse/manifest.json` ; instantané du rapport avant "
        + f"entraînement : `work/n4-robustesse/rapport-pre-enregistrement.md` "
        + f"(sha256 `{p['sha256_rapport_pre_enregistrement']}`).\n"
        + f"- Empreinte du pré-enregistrement conservé dans ce rapport : "
        + f"`{p['sha256_preregistrement']}`.\n\n"
        + "## 2. Verdict honnête\n\n"
        + f"{verdict_txt}\n\n"
        + f"- **Bras A (capacité 34 M, 800 pas)** : {a['eval']['exact']} exact "
        + f"({fmt_pct(a['eval']['exact_pct'])}), préfixe {a['eval']['prefixe']} — "
        + ("porte atteinte." if a["porte"] else "**porte non atteinte, négatif nommé**.")
        + "\n"
        + f"- **Bras B (stabilité 142 M, 1 200 pas)** : {b['eval']['exact']} exa
… [727 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '440,455p' tools/n4_robustesse.py", "description": "Lire zone de préparation du verdict"}`

  ```
f"- Entraînement A : début **{ta['debut_entrainement_utc']}**, fin "
        f"{ta['fin_entrainement_utc']} ; évaluation fin {ta['fin_eval_utc']}.",
        f"- Entraînement B : début **{tb['debut_entrainement_utc']}**, fin "
        f"{tb['fin_entrainement_utc']} ; évaluation fin {tb['fin_eval_utc']}.",
    ]
    par_mot_txt = ", ".join(
        f"`{m}`={n}" for m, n in (fuite.get("occurrences_par_mot") or {}).items()
    ) or "aucun"
    verdict_txt = _verdict_honnete(resultats)

    return (
        "\n".join(fiche)
        + "\n\n---\n\n"
        + prereg
        + "\n---\n\n"
        + "## 1. Résultats mesurés\n\n"
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_robustesse.py", "old_string": "    verdict_txt = _verdict_honnete(resultats)\n\n    return (", "new_string": "    verdict_txt = _verdict_honnete(resultats)\n    if ref:\n        ecart_a = a[\"eval\"][\"exact_n\"] - ref[\"exact_n … [1013 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_robustesse.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_robustesse.py", "old_string": "        + (\"porte atteinte.\" if b[\"porte\"] else \"**porte non atteinte, négatif nommé**.\")\n        + \"\\n\"\n        + \"- Les deux bras sont rapportés intégralement, sans déplacer le seuil  … [268 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_robustesse.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_robustesse.py", "old_string": "    rapport = r.RAPPORT.read_text(encoding=\"utf-8\")\n    assert prereg in rapport\n    tete = \"\\n\".join(rapport.splitlines()[:10])", "new_string": "    rapport = r.RAPPORT.read_text … [206 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_robustesse.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Régénération du rapport avec la comparaison N4.11 et validation finale

- **bash** `{"command": "python3 tools/n4_robustesse.py agreger && python3 -m pytest tools/tests/test_n4_robustesse.py -q && echo \"=== verdict section ===\" && grep -n -A 12 '^## 2. Verdict' reports/rapport-n4-12-robustesse.md | head -20", "description": "Régénérer résultats et vérifier verdict et tests"}`

  ```
JSON strict : reports/resultats-n4-12-robustesse.json
rapport     : reports/rapport-n4-12-robustesse.md
bras A: exact 66/80 (82,50 %) · préfixe 66/80 · porte=True
bras B: exact 70/80 (87,50 %) · préfixe 70/80 · porte=True
base_q28_non_entrainee: exact 0/80 · préfixe 0/80
base_34m_init: exact 0/80 · préfixe 0/80
fuite: 0 occurrence(s)
.........                                                                [100%]
9 passed in 0.22s
=== verdict section ===
119:## 2. Verdict honnête
120-
121-Les deux bras tiennent la porte pré-enregistrée (≥ 80 % exact sur E80) : capacité 34 M (800 pas) et 1 200 pas sur q28 142 M ne font pas retomber le score sous 80 % sur ce dispositif.
122-
123-- **Bras A (capacité 34 M, 800 pas)** : 66/80 exact (82,50 %), préfixe 66/80 — porte atteinte.
124-- **Bras B (stabilité 142 M, 1 200 pas)** : 70/80 exact (87,50 %), préfixe 70/80 — porte atteinte.
125-- **Comparaison à la référence N4.11** (73/80, 91,25 %) : bras A 66/80 (écart -7 item(s), marge +2 au-dessus du seuil 64/80) ; bras B 70/80 (écart -3 item(s), marge +6 au-dessus du seuil 64/80). B reste sous la référence de 800 pas (-3 item(s)) sans retomber sous la porte.
126-- Les deux bras sont rapportés inté
… [421 caractères tronqués]
  ```

- **bash** `{"command": "git status --short -- tools/n4_robustesse.py tools/tests/test_n4_robustesse.py reports/rapport-n4-12-robustesse.md reports/resultats-n4-12-robustesse.json work/n4-robustesse; echo \"=== fichiers work ===\"; ls -la work/n4-robustesse/ | head -30; echo \"=== horodatages manifeste ===\"; p … [594 caractères tronqués]`

  ```
?? reports/rapport-n4-12-robustesse.md
?? reports/resultats-n4-12-robustesse.json
?? tools/n4_robustesse.py
?? tools/tests/test_n4_robustesse.py
=== fichiers work ===
total 688616
drwxr-xr-x. 1 stephane stephane       628 18 déc 11:34 .
drwxr-xr-x. 1 stephane stephane      8124 18 déc 11:34 ..
-rw-r--r--. 1 stephane stephane       345 18 déc 11:31 bras-a-34m-800-eval.log
-rw-r--r--. 1 stephane stephane 137248740 18 déc 11:31 bras-a-34m-800.pt
-rw-r--r--. 1 stephane stephane       988 18 déc 11:31 bras-a-34m-800-train.log
-rw-r--r--. 1 stephane stephane       349 18 déc 11:33 bras-b-142m-1200-eval.log
-rw-r--r--. 1 stephane stephane 567785774 18 déc 11:33 bras-b-142m-1200.pt
-rw-r--r--. 1 stephane stephane      1091 18 déc 11:33 bras-b-142m-1200-train.log
-rw-r--r--. 1 stephane stephane     14083 18 déc 11:34 eval-base-34m.json
-rw-r--r--. 1 stephane stephane       325 18 déc 11:34 eval-base-34m.log
-rw-r--r--. 1 stephane stephane     14106 18 déc 11:33 eval-base-q28.json
-rw-r--r--. 1 stephane stephane       323 18 déc 11:33 eval-base-q28.log
-rw-r--r--. 1 stephane stephane     12154 18 déc 11:31 eval-bras-a-34m-800.json
-rw-r--r--. 1 stephane stephane     12179 18 déc 11:33 eval-b
… [710 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat autoportant à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "N4.12 robustesse terminé (aucun fichier existant modifié, aucun commit).\n\nPré-enregistrement horodaté : 2026-12-18 16:30:44 UTC (work/n4-robustesse/preregistrement.md, sha256 fe29cb429278ea26ed1b2d840446994b4ea9e6d4a12591518267ae7542 … [2688 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — N4.12 : les deux bras tiennent la porte ≥80 % exact sur E80 ; A 34 M/800 pas = 66/80 (82,50 %), B 142 M/1 200 pas = 70/80 (87,50 %), réf. N4.11 800 pas = 73/80 (91,25 %) ; pré-enregistrement 16:30:44 UTC avant entraînements.
2. fichiers — tools/n4_robustesse.py, tools/tests/test_n4_robustesse.py, reports/rapport-n4-12-robustesse.md, reports/resultats-n4-12-robustesse.json, work/n4-robustesse/ (preregistrement.md, manifest.json, logs, checkpoints, évals).
3. mesure — CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_robustesse.py {pre-registrer, bras --bras A, bras --bras B, bases, agreger} via sft_natif.py (lot 4, lr 1e-4, --terminateur) puis eval_split.py --jeu E80=… ; par règle A [repete 9, maj 7, min 8, deux 9, parentheses 7, guillemets 8, crochets 9, trois_fois 9]/10, B [9,7,8,10,9,9,9,9]/10 (exact=préfixe) ; pytest 9 passed.
4. contrôle négatif — base q28 non entraînée 0/80 exact (0/80 préfixe), base 34 M mix1024-60k non entraînée 0/80 exact (0/80 préfixe), fuite mots tenus 0 occurrence (fuite=false).
5. ce qui pourrait le rendre faux — un seul seed/lr/lot, E80=80 paires (1,25 pt/item), marge A +2 items seulement, B sous la référence de 3 items (70 vs 73), greedy 32 o unique.
6. limites — non testé : multi-seed, autres lr/capacités/pas, E160/V392 et contrôles N4.11 sur les nouveaux checkpoints, règle inédite, génération libre.
7. prochaine action — rejouer ≥3 graines et balayer 600/1200 pas pour chiffrer la marge A et la baisse B, ou clore N4.12.
8. diff d'état — N4.12 robustesse : bras A 34 M 800 pas 66/80 exact (82,50 %), bras B q28 1 200 pas 70/80 (87,50 %), porte ≥80 % tenue des deux côtés (réf. N4.11 73/80) ; bases non entraînées 0/80, fuite 0 ; pré-enregistrement horodaté 16:30:44 UTC avant entraînement ; JSON strict + 9 tests verts.
9. commit — aucun.
10. blocage — aucun.

