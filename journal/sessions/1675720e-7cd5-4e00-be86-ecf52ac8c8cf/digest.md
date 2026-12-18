# Session DSH — relecture

- identifiant : `1675720e-7cd5-4e00-be86-ecf52ac8c8cf`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 11:36:43
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis chaque fichier que par extraits ≤ 90 lignes (`sed -n 'a,bp'`, `grep -n`) ; n'ouvre pas les gros JSONL avec read (inspecte par python en flux). CPU uniquement, pas de GPU.

OBJECTIF : répondre à la limite nommée de N6.7 — « le texte brut des 186 documents OCR de la campagne n'est pas stocké » (lis `reports/rapport-n6-7-ocr-fr.md` 18 premières lignes seulement, et `tools/ocr_scans.py` les ~90 premières lignes ou fonctions `ocr_pdf`, `pages`, `scans` via grep/sed). Écris un outil **non intrusif** `tools/ocr_brut.py` qui, à partir d'une ligne de `work/dossier-vivant/termes-ocr.jsonl` (champ `path`, `pages`, `langue`, `id`), ré-OCRise le PDF en texte brut (réutilise par import `tools/ocr_scans.py` : `ocr_pdf(pdf, max_pages)` ou tesseract via le même chemin) et **écrit le texte brut** dans `work/n6-7-ocr-brut/<id>.txt` avec un manifeste JSON (sha256, octets, pages, durée, source), en mode échantillon déterministe (ex. `--echantillon 3` : 3 documents uniques `fra` de ≤ 5 pages, sélection stable par `id` ; documente exactement la sélection) et un mode `--campagne` (prêt pour les 76 contenus uniques, NON lancé ici si trop long). Mesure sur l'échantillon : durée, caractères, stabilité (rejeu identique sha256 si on rejoue un document), refus nommés (PDF absent, document non `fra`, pages 0), et contrôle négatif (un fichier non-PDF/texte vide ne produit pas un succès silencieux). Rapport fiche (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict + test(s) rapides. Sois honnête : c'est un **échantillon** + l'outil pour la campagne, pas la campagne complète ; ne prétends pas avoir stocké les 76 contenus.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/ocr_brut.py`, `tools/tests/test_ocr_brut.py`, `reports/rapport-n6-7-ocr-brut.md`, `reports/n6-7-ocr-brut.json`, `work/n6-7-ocr-brut/`. Ne modifie aucun fichier existant (surtout pas `tools/ocr_scans.py`, `reports/rapport-n6-7-ocr-fr.md`), ne commite pas, pas de git add.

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

⏵ Inspection ciblée du contexte OCR N6.7 et des sources autorisées

- **bash** `{"command": "sed -n '1,18p' reports/rapport-n6-7-ocr-fr.md", "description": "Lire les 18 premières lignes du rapport N6.7"}`

  ```
# Le pont dhātu × V14 sur les textes OCR français — mesuré sur les termes de la campagne et sur les OCR bruts CEGEP (N6.7)

> **Statut** : ✅ **mesuré le 2026-12-17** — **campagne OCR française** (186 documents `fra` indexés, **76 contenus uniques**) :
> **11 690 observables, 5 576 succès, taux 0,4770** contre un nul de table de **0,1529**, **p 0,0001** (10 000 permutations,
> graine 20261203) ; sur les **76 contenus uniques** : **3 894 observables, 0,4848** contre **0,1512** (**p 0,0001**).
> **OCR bruts** (protocole exact du pont FR, 6 textes CEGEP/par-doc) : **374 observables, 0,5481** contre **0,1649**
> (**p 0,0001**). Contrôles négatifs : atomes mélangés **0,1680** (p 0,0001), listes mélangées **0,1532** (p 0,0001),
> listes échangées **0,1540** (p 0,0005) sur la campagne ; tous significatifs aussi sur les OCR bruts. Comparaison
> **anglais OCR** reprise de l'artefact existant : **1 552 observables, 0,511** contre 0,1499 (p 0,0005).
> ⚠️ **Réserve** : le texte brut des 186 documents OCR de la campagne n'est **pas stocké** (seuls `rsn-ocr/` et
> `termes-ocr.jsonl` top-600 le sont) ; les observables campagne sont donc un **plancher** et la couverture une
> approximation. Artéfac
… [678 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,90p' tools/ocr_scans.py", "description": "Lire les 90 premières lignes de ocr_scans.py"}`

  ```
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
sys.path.insert(0, str(RACINE))
… [2404 caractères tronqués]
  ```

- **bash** `{"command": "grep -nE '^\\s*(def |class )' tools/ocr_scans.py", "description": "Lister les fonctions de ocr_scans.py"}`

  ```
35:def scans():
49:def pages(pdf):
58:def ocr_pdf(pdf, max_pages):
73:def fmt(s):
79:def main():
  ```

- **bash** `{"command": "wc -l tools/ocr_scans.py; python3 - <<'PY'\nimport json\np='work/dossier-vivant/termes-ocr.jsonl'\nn=0\nkeys=None\nfirst=None\nfra=0\nfra_le5=0\nids=set()\npaths=set()\nfor line in open(p,encoding='utf-8'):\n    line=line.strip()\n    if not line: continue\n    n+=1\n    o=json.loads(li … [548 caractères tronqués]`

  ```
149 tools/ocr_scans.py
lignes 285
cles ['couverture', 'ext', 'extrait', 'id', 'langue', 'n', 'ocr', 'pages', 'path', 'relpath', 'source', 'termes']
fra 186 fra<=5pages 92 ids_uniques_fra<=5 92 paths_uniques_fra<=5 92
exemple {"id": "d1808a8e53eddc8b", "source": "Bibliotheque", "relpath": "Divers/Biblio/How to Calculate Quickly Full Course in Speed Arithmetic (Henry Sticker) (z-lib.org).pdf", "path": "/home/stephane/Data13TB/stephane/Documents/Bibliotheque/Divers/Biblio/How to Calculate Quickly Full Course in Speed Arithmetic (Henry Sticker) (z-lib.org).pdf", "ext": ".pdf", "langue": "eng", "couverture": 0.3972, "n": 2697, "termes": {"you": 82, "add": 74, "numbers": 54, "exercise": 51, "this": 44, "addition": 44, "subtraction": 33, "general": 30, "left": 30, "right": 29, "calculation": 28, "pairs": 27, "art": 25, "
  ```

### 🤖 Assistant

⏵ Vérification de l'outillage OCR, des PDF échantillons et des conventions de test

- **bash** `{"command": "ls -l work/ocr/root/usr/bin/tesseract 2>&1; command -v pdfinfo pdftoppm tesseract 2>&1; ls tools/tests | head -30", "description": "Vérifier tesseract, pdfinfo, pdftoppm et tests existants"}`

  ```
-rwxr-xr-x. 1 stephane stephane 55672 16 oct 07:05 work/ocr/root/usr/bin/tesseract
/usr/bin/pdfinfo
/usr/bin/pdftoppm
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
test_adaptateur_v14_mots.py
test_banc_palier1_v4.py
test_banc_performance.py
test_chef_v14_serialiser.py
test_compteur_flux_hc.py
test_consignes_analogie.py
test_consignes_couverture.py
test_empaquetage.py
test_evaluer_strict.py
test_integrer_traductions_de.py
test_modele_natif_3_niveaux_holdout.py
test_modele_natif_3_niveaux.py
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, os\np='work/dossier-vivant/termes-ocr.jsonl'\nseen=set(); rows=[]\nfor line in open(p,encoding='utf-8'):\n    if not line.strip(): continue\n    o=json.loads(line)\n    if o.get('langue')!='fra': continue\n    pg=o.get('pages')\n    if not isinstance(pg,in … [379 caractères tronqués]`

  ```
uniques fra 1..5 pages: 92
00ef43742237f5ce pages= 1 exists= True /home/stephane/Data13TB/stephane/Documents/pdf/f202028024_Radar_de_positionnement_facilitation_visuelle.png.pdf
01ddd1cb88a1ef00 pages= 4 exists= True /home/stephane/Data13TB/stephane/GitHub/Biblio/catalogue_OLD_20260419/Inconnu(e)/001.0 Plans annotes (418)/001.0 Plans annotes - Inconnu(e).pdf
045fff6a8cfbf10d pages= 4 exists= True /home/stephane/Data13TB/stephane/GitHub/Biblio/catalogue_OLD_20260419/Inconnu(e)/004.0 Inconnu(e) 2022, DiagSamCD Douglas (959)/004.0 Inconnu(e) 2022, DiagSamCD Douglas - Inconnu(e).pdf
059f5a65f460e372 pages= 1 exists= True /home/stephane/Data13TB/stephane/GitHub/Biblio/catalogue/Inconnu(e)/004.0 Inconnu(e) 2025, CarreMaison template (5837)/004.0 Inconnu(e) 2025, CarreMaison templat - Inconnu(e).pdf
121a73e298ec947a pages= 1 exists= True /home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 Inconnu(e), w3classdia.pdf
14a1cfc3f157bbeb pages= 2 exists= True /home/stephane/Data13TB/stephane/GitHub/Biblio/catalogue/Inconnu(e)/555567217-site (171)/555567217-site - Inconnu(e).pdf
1aa9aab0588a988b pages= 1 exists= True /home/stepha
… [471 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\np='work/dossier-vivant/termes-ocr.jsonl'\nlangues={}; pages0=0; fra_pages0=0; total=0\nfor line in open(p,encoding='utf-8'):\n    if not line.strip(): continue\n    o=json.loads(line); total+=1\n    l=o.get('langue'); langues[l]=langues.get(l,0)+1\n    if  … [221 caractères tronqués]`

  ```
total 285 langues {'eng': 99, 'fra': 186} pages0 0 fra_pages0 0
  ```

- **bash** `{"command": "sed -n '91,149p' tools/ocr_scans.py", "description": "Lire la fin de ocr_scans.py"}`

  ```
from tools.rsn_atomes import charger_decomposeur
    lex, ybar = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
    decomp, _ = charger_decomposeur()
    # La reprise saute TOUT document déjà vu, erreur comprise : sinon un relancement
    # re-tenterait des centaines d'échecs structurels (pages minuscules, vectorielles) et
    # dupliquerait leurs lignes. --retenter rend l'ancien comportement.
    traites = set()
    if OCR_INDEX.exists():
        for l in open(OCR_INDEX, encoding="utf-8"):
            try:
                x = json.loads(l)
                if a.retenter and x.get("erreur"):
                    continue
                traites.add(x["id"])
            except Exception:
                pass
    a_faire = [s for s in scans() if s.get("id") not in traites]
    if a.limite:
        a_faire = a_faire[:a.limite]
    N = len(a_faire)
    print(f"scans à OCR : {N} (déjà : {len(traites)})", flush=True)
    debut = time.time()
    ok = err = 0
    for i, x in enumerate(a_faire, 1):
        t = time.perf_counter()
        e = None
        c = None
        n = 0
        try:
            texte, n = ocr_pdf(x["path"], a.pages_max)
            if len(texte) 
… [1577 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche de la définition des 76 contenus uniques et test du moteur OCR

- **bash** `{"command": "grep -nE 'unique|contenu|echantillon|terme|id|sha' tools/mesurer_pont_ocr_fr.py | head -60", "description": "Repérer la logique contenus uniques dans le script N6.7"}`

  ```
8:une RSN (`rsn-ocr/`, signée par `signer_fr` + le lexique V14) et un index de termes
9:(`termes-ocr.jsonl`, 600 termes/doc avec comptes, sur les 40 000 premiers caractères
13:  1. CAMPAGNE OCR (`termes-ocr.jsonl`, 186 docs `fra`, dont 76 contenus uniques) : sac de
15:     qui coupe les élisions), filtré par `est_contenu`, restreint aux mots de l'artefact
18:     contrôle de non-indépendance = 76 contenus uniques (hash OCR) ; sensibilités =
20:  2. TEXTES OCR BRUTS (pour le protocole EXACT du pont FR : tokenisation, mots de contenu,
21:     `lexique`, `FRANCAIS`, plafond 40 000 car.) : les 5 documents uniques de
34:observables de la campagne sont un plancher (termes top-600 seulement, tokens de longueur
35:>= 3 avant tokenisation FR, stopwords de `ocr_termes.py`). Le libellé de langue `fra` vient
61:    est_contenu, lexique_normalise, mesurer, mesurer_texte, normaliser, tokeniser,
64:from tools.drave_quotidien import signer_fr  # noqa: E402
68:TERMES_OCR = VIVANT / "termes-ocr.jsonl"
83:def sha256_fichier(chemin: pathlib.Path) -> str | None:
84:    return hashlib.sha256(chemin.read_bytes()).hexdigest() if chemin.exists() else None
87:def sha256_texte(texte: str) -> str:
88:    retu
… [2672 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\np='work/dossier-vivant/termes-ocr.jsonl'\nrows=[]\nfor line in open(p,encoding='utf-8'):\n    if not line.strip(): continue\n    o=json.loads(line)\n    if o.get('langue')=='fra': rows.append(o)\nprint('fra rows',len(rows))\nfor k in ('id','path','relpath' … [387 caractères tronqués]`

  ```
fra rows 186
id 186
path 186
relpath 186
source 3
dup path 0 []
dup relpath 0 []
dup id 0 []
ext Counter({'.pdf': 186})
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\np='work/dossier-vivant/ocr-index.jsonl'\nn=0; keys=None; ex=None; fra=0; err=0\nfor line in open(p,encoding='utf-8'):\n    if not line.strip(): continue\n    n+=1; o=json.loads(line)\n    if keys is None: keys=sorted(o.keys()); ex=o\n    if o.get('langue') … [236 caractères tronqués]`

  ```
lignes 1232 fra 186 err 947 cles ['erreur', 'id', 'ms', 'relpath', 'source']
{"id": "5ed8bf62c18e6cd8", "source": "Bibliotheque", "relpath": "Dewey/000_Informatique_et_Généralités/f314172880_Application_Security_in_NET_Succinctly.pdf", "erreur": "OCR vide", "ms": "4122"}
  ```

- **bash** `{"command": "work/ocr/root/usr/bin/tesseract --version 2>&1 | head -3; work/ocr/root/usr/bin/tesseract --list-langs 2>&1 | head -10; for f in \"/home/stephane/Data13TB/stephane/Documents/pdf/f202028024_Radar_de_positionnement_facilitation_visuelle.png.pdf\" \"/home/stephane/Data13TB/stephane/GitHub/ … [443 caractères tronqués]`

  ```
tesseract 5.5.4
 leptonica-1.87.0
  libgif 5.2.2 : libjpeg 8d (libjpeg-turbo 3.1.4.1) : libpng 1.6.59 : libtiff 4.7.2 : zlib 1.3.1 : libwebp 1.6.0 : libopenjp2 2.5.4
List of available languages in "/usr/share/tessdata/" (2):
eng
fra
-rw-r--r--. 1 stephane stephane 202230  5 fév  2026 /home/stephane/Data13TB/stephane/Documents/pdf/f202028024_Radar_de_positionnement_facilitation_visuelle.png.pdf
Pages:           1
Page size:       595 x 842 pts (A4)
-rw-r--r--. 1 stephane stephane 1504694 18 avr  2026 /home/stephane/Data13TB/stephane/GitHub/Biblio/catalogue_OLD_20260419/Inconnu(e)/001.0 Plans annotes (418)/001.0 Plans annotes - Inconnu(e).pdf
Pages:           4
Page size:       1224 x 792 pts
-rw-r--r--. 1 stephane stephane 2333587 18 avr  2026 /home/stephane/Data13TB/stephane/GitHub/Biblio/catalogue_OLD_20260419/Inconnu(e)/004.0 Inconnu(e) 2022, DiagSamCD Douglas (959)/004.0 Inconnu(e) 2022, DiagSamCD Douglas - Inconnu(e).pdf
Pages:           4
Page size:       1361 x 1765 pts
  ```

- **bash** `{"command": "ls tools/tests/test_*.py | head -5 | while read f; do echo \"== $f\"; sed -n '1,25p' \"$f\"; done", "description": "Observer le style des tests existants"}`

  ```
== tools/tests/test_a62_flux_quant.py
"""Tests rapides (<20 s) de A6.2 — flux d'experts quantifié (f16/int8/int2).

Couvre :
  * formule d'octets quantifiés (f16, int8 par tenseur/expert, int2, échelles),
    sur un modèle synthétique paramétré et sur le petit modèle local ;
  * cast f16 et quantification int8/int2 : échelles, erreurs, déterminisme ;
  * copie de modèle : l'original n'est jamais modifié ;
  * refus nommés (schéma, NaN/Inf, divisibilité, axe) et JSON strict ;
  * CLI borné sur le petit modèle local (échantillon réduit, tmpdir).
Aucun gros GGUF n'est lu, rien n'est écrit dans reports/.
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
== tools/tests/test_a62_routage_appris.py
"""Tests rapides (<20 s) de A6.2 — routage appris avec le coût de flux.

Tout est borné :
  * fixtures synthétiques pour la formule de flux (aucune constante en dur),
    l'apprentissage linéaire, la permutation des étiquettes, le déterminisme,
    les splits disjoints, les refus nommés et le
… [3164 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du hash OCR et de la déduplication des 76 contenus uniques

- **bash** `{"command": "sed -n '185,265p' tools/mesurer_pont_ocr_fr.py", "description": "Lire la construction des contenus uniques dans le script N6.7"}`

  ```
def mesurer_campagne(lex: dict, n_perm: int, graine: int, avec_par_doc: bool = True) -> dict:
    t0 = time.time()
    index = {}
    for ligne in open(OCR_INDEX, encoding="utf-8"):
        try:
            x = json.loads(ligne)
        except json.JSONDecodeError:
            continue
        index[x.get("id")] = x
    rows = []
    for ligne in open(TERMES_OCR, encoding="utf-8"):
        try:
            x = json.loads(ligne)
        except json.JSONDecodeError:
            continue
        if x.get("langue") == "fra":
            rows.append(x)
    # RSN française de la campagne : vérifiées par le codec
    rows_by_id = {x["id"]: x for x in rows}
    rsn_ok = rsn_bad = rsn_absent = 0
    for x in rows:
        p = RSN_OCR / f"{x['id']}.rsn.json"
        if not p.exists():
            rsn_absent += 1
            continue
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            refus = verifier_rsn(d)
        except Exception:
            refus = ["illisible"]
        if refus:
            rsn_bad += 1
        else:
            rsn_ok += 1
    # langue des extraits (heuristique sur 400 caractères)
    from tools.v14_francais import STOP as STOP_V14
    en
… [2055 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib\np='work/dossier-vivant/ocr-index.jsonl'\nid_lang={}\nfra_ids=set()\nfor line in open('work/dossier-vivant/termes-ocr.jsonl',encoding='utf-8'):\n    if line.strip():\n        o=json.loads(line)\n        if o.get('langue')=='fra': fra_ids.add(o['id' … [603 caractères tronqués]`

  ```
fra success rows in index: 186 hors erreur; hash uniques: 76 sans hash: 0
exemple: {"id": "c7fbabc5cdef3ccc", "source": "Bibliotheque", "relpath": "Divers/Biblio/Dictionnaire étymologique de la langue grecque  Histoire des mots (Pierre Chantraine) ", "langue": "fra", "pages": "40", "jetons": "1590", "couverture": "0.6189", "hash": "deeaafa809ddb293e984de127ba79216a870cc5011565b3e5d6fd59d427f693b", "ms": "432170", "valide": "True"}
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib\np='work/dossier-vivant/rsn-ocr'\nn=len(list(pathlib.Path(p).glob('*.rsn.json')))\nprint('rsn-ocr files',n)\n# inspect one small excerpt via json keys\nf=next(pathlib.Path(p).glob('*.rsn.json'))\no=json.loads(f.read_text(encoding='utf-8'))\nprint(' … [147 caractères tronqués]`

  ```
rsn-ocr files 285
keys ['annotation', 'corps', 'format', 'identites', 'sha256', 'version']
format RSN
version 0
corps {'atomes': {'∃': 250, '∆': 56, '∼': 72, '⊙': 73, '⧖': 107, '◇': 52, '№': 46, '⊕': 17, '⊗': 161, 'λ':
annotation {'degres': {'∃': -1.102081, '∆': 0.09773, '∼': 0.587882, '↗': -0.029958, '⊙': -0.3479, '⧖': 0.285041
identites {'produit': '287827174428503667540395102071175003284625447172418211848071163472275339232077681736129
sha256 af6a5afe18b5a9934cad9888b48bc1ff74d94f68dae1027d67c64a6bd3674553
  ```

- **bash** `{"command": "ls -la work/dossier-vivant | head -30; ls -la work/ | head -30", "description": "Lister work et dossier-vivant"}`

  ```
total 186588
drwxr-xr-x. 1 stephane stephane       406 29 nov 23:03 .
drwxr-xr-x. 1 stephane stephane      8154 18 déc 11:37 ..
-rw-r--r--. 1 stephane stephane   7595439 29 nov 22:56 bm25-meta.json
-rw-r--r--. 1 stephane stephane  29697977 29 nov 22:56 bm25.npz
-rw-r--r--. 1 stephane stephane    146700 29 nov 23:03 degres-ids.json
-rw-r--r--. 1 stephane stephane    411026 29 nov 23:03 degres.npz
-rw-r--r--. 1 stephane stephane    350779 29 nov 11:28 erreurs.jsonl
-rw-r--r--. 1 stephane stephane       271 29 nov 11:28 etat.json
-rw-r--r--. 1 stephane stephane  10594628 29 nov 11:28 index.jsonl
-rw-r--r--. 1 stephane stephane     14950 29 nov 21:50 index-texte.log
drwxr-xr-x. 1 stephane stephane        42 29 nov 08:58 liens
-rw-r--r--. 1 stephane stephane   2366349 29 nov 11:28 observateur.log
-rw-r--r--. 1 stephane stephane    212738 29 nov 16:37 ocr-index.jsonl
-rw-r--r--. 1 stephane stephane     15150 29 nov 22:44 ocr-termes.log
drwxr-xr-x. 1 stephane stephane    815000 29 nov 11:28 rsn
drwxr-xr-x. 1 stephane stephane     14250 29 nov 16:37 rsn-ocr
-rw-r--r--. 1 stephane stephane 137765537 29 nov 21:50 termes.jsonl
-rw-r--r--. 1 stephane stephane   1865855 29 nov 22:44 termes-ocr.
… [2120 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Estimation du coût OCR sur l'échantillon et contrôle des pages déclarées

- **bash** `{"command": "python3 - <<'PY'\nimport json, subprocess\nrows=[]\nseen=set()\nfor line in open('work/dossier-vivant/termes-ocr.jsonl',encoding='utf-8'):\n    if not line.strip(): continue\n    o=json.loads(line)\n    if o.get('langue')!='fra': continue\n    pg=o.get('pages')\n    if not isinstance(pg … [918 caractères tronqués]`

  ```
total eligibles 92
00ef43742237f5ce declare 1 pdfinfo Pages:           1 chars_extrait 352 n_termes 30
01ddd1cb88a1ef00 declare 4 pdfinfo Pages:           4 chars_extrait 400 n_termes 245
045fff6a8cfbf10d declare 4 pdfinfo Pages:           4 chars_extrait 400 n_termes 557
max pages fra 40 min 1
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport tempfile, pathlib, time, json, sys\nsys.path.insert(0,'.')\nfrom tools import ocr_scans\nrows=[]\nseen=set()\nfor line in open('work/dossier-vivant/termes-ocr.jsonl',encoding='utf-8'):\n    if not line.strip(): continue\n    o=json.loads(line)\n    if o.get('lan … [600 caractères tronqués]`

  ```
00ef43742237f5ce pages_ocr 1 duree_s 1.21 chars 352 premiers "Radar de Positionnement Je développe une culture visuelle riche et variée J'utilise régulièrement des outils visuels Je "
  ```

### 🤖 Assistant

⏵ Vérification de l'état du dépôt et de la date avant création

- **bash** `{"command": "date -u +%Y-%m-%dT%H:%M:%SZ; ls -ld work/n6-7-ocr-brut reports/rapport-n6-7-ocr-brut.md reports/n6-7-ocr-brut.json tools/ocr_brut.py tools/tests/test_ocr_brut.py 2>&1; git status --porcelain | head -20", "description": "Vérifier date, cibles absentes et état git"}`

  ```
2026-12-18T16:39:34Z
ls: cannot access 'work/n6-7-ocr-brut': No such file or directory
ls: cannot access 'reports/rapport-n6-7-ocr-brut.md': No such file or directory
ls: cannot access 'reports/n6-7-ocr-brut.json': No such file or directory
ls: cannot access 'tools/ocr_brut.py': No such file or directory
ls: cannot access 'tools/tests/test_ocr_brut.py': No such file or directory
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
  ```

- **bash** `{"command": "ls -ld work/ocr-tmp 2>&1; find work/ocr-tmp -maxdepth 2 -type f 2>/dev/null | head -5; ls tools/__init__.py 2>&1", "description": "Vérifier work/ocr-tmp et tools/__init__.py"}`

  ```
drwxr-xr-x. 1 stephane stephane 1056  1 déc 15:15 work/ocr-tmp
work/ocr-tmp/p25726/page-1.png
work/ocr-tmp/p25726/page-2.png
work/ocr-tmp/p25726/page-3.png
work/ocr-tmp/p25726/page-4.png
work/ocr-tmp/p25726/page-5.png
ls: cannot access 'tools/__init__.py': No such file or directory
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Création de l'outil tools/ocr_brut.py avec sélection déterministe et refus nommés

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py", "content": "#!/usr/bin/env python3\n\"\"\"ocr_brut.py — ré-OCRise les PDF de la campagne OCR N6.7 en texte brut stocké.\n\nLIMITE N6.7 VISÉE. Le rapport N6.7 signale que « le texte brut des 186 documents OCR de la\nca … [15664 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Création des tests rapides couvrant sélection, refus, contrôle négatif et rejeu

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_ocr_brut.py", "content": "#!/usr/bin/env python3\n\"\"\"test_ocr_brut.py — tests rapides de tools/ocr_brut.py (limite N6.7).\n\nCouvre :\n  * sélection échantillon déterministe (fra, 1..5 pages, unique par id, tri par id … [13127 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_ocr_brut.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des tests rapides de l'outil OCR brut

- **bash** `{"command": "python3 -m py_compile tools/ocr_brut.py tools/tests/test_ocr_brut.py && python3 tools/tests/test_ocr_brut.py -v", "description": "Compiler et exécuter les tests OCR brut", "timeoutMs": 120000}`

  ```
[stderr]
test_manifeste_champs_et_rejeu_identique (__main__.TestEcritureEtStabilite.test_manifeste_champs_et_rejeu_identique) ... ok
test_ocr_reel_echantillon_et_rejeu (__main__.TestEcritureEtStabilite.test_ocr_reel_echantillon_et_rejeu) ... ok
test_cli_non_pdf_echec_non_silencieux (__main__.TestRefusEtControleNegatif.test_cli_non_pdf_echec_non_silencieux) ... ok
test_controle_negatif_non_pdf_vide_et_ocr_vide (__main__.TestRefusEtControleNegatif.test_controle_negatif_non_pdf_vide_et_ocr_vide) ... ok
test_refus_nommes (__main__.TestRefusEtControleNegatif.test_refus_nommes) ... ok
test_campagne_76_contenus_uniques (__main__.TestSelection.test_campagne_76_contenus_uniques) ... ok
test_echantillon_deterministe_synthetique (__main__.TestSelection.test_echantillon_deterministe_synthetique) ... ok
test_echantillon_reel_3_documents (__main__.TestSelection.test_echantillon_reel_3_documents) ... ok

----------------------------------------------------------------------
Ran 8 tests in 2.893s

OK
  ```

### 🤖 Assistant

⏵ Lancement de l'échantillon réel de 3 documents et capture des mesures

- **bash** `{"command": "python3 tools/ocr_brut.py --echantillon 3", "description": "Exécuter l'échantillon déterministe de 3 documents", "timeoutMs": 300000}`

  ```
OK 00ef43742237f5ce pages=1 octets=363 caracteres=352 duree_s=1.214 sha256=98250e358c862fb38d6df9660940bce453877523d5bccf1629a993669545b630
OK 01ddd1cb88a1ef00 pages=4 octets=3502 caracteres=3403 duree_s=11.099 sha256=742032a752e53f9e4b53bf184cc4b5f4356b87f4f410a7edb7fbe276d1247c7c
OK 045fff6a8cfbf10d pages=4 octets=9593 caracteres=9255 duree_s=75.55 sha256=14a11ba39aa953511fd600c938b83165587aa842af29a31dfaaa5c7bf3968529
termine: 3 ok, 0 refus, duree_totale_s=87.865 · sortie=/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n6-7-ocr-brut
  ```

### 🤖 Assistant

⏵ Mesure du rejeu, des refus nommés et du contrôle négatif via CLI

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, subprocess, sys, tempfile, hashlib\nRACINE=pathlib.Path('.').resolve()\noutil=RACINE/'tools/ocr_brut.py'\nsortie=RACINE/'work/n6-7-ocr-brut'\nman=json.loads((sortie/'manifeste.json').read_text(encoding='utf-8'))\n# verifier integrite des 3 fichier … [3218 caractères tronqués]`

  ```
MANIFESTE {"mode": "echantillon", "statut": "termine", "duree_totale_s": 87.865, "selection": {"critere": "langue == 'fra', 1 <= pages <= 5, uniques par id, tri croissant par id, N premiers", "n_demandes": 3, "n_selectionnes": 3, "pages_max_selection": 5, "ids": ["00ef43742237f5ce", "01ddd1cb88a1ef00", "045fff6a8cfbf10d"], "sources": ["/home/stephane/Data13TB/stephane/Documents/pdf/f202028024_Radar_de_positionnement_facilitation_visuelle.png.pdf", "/home/stephane/Data13TB/stephane/GitHub/Biblio/catalogue_OLD_20260419/Inconnu(e)/001.0 Plans annotes (418)/001.0 Plans annotes - Inconnu(e).pdf", "/home/stephane/Data13TB/stephane/GitHub/Biblio/catalogue_OLD_20260419/Inconnu(e)/004.0 Inconnu(e) 2022, DiagSamCD Douglas (959)/004.0 Inconnu(e) 2022, DiagSamCD Douglas - Inconnu(e).pdf"]}, "refus": []}
DOCS [{"id": "00ef43742237f5ce", "source": "/home/stephane/Data13TB/stephane/Documents/pdf/f202028024_Radar_de_positionnement_facilitation_visuelle.png.pdf", "relpath": "f202028024_Radar_de_positionnement_facilitation_visuelle.png.pdf", "source_collection": "pdf", "langue": "fra", "pages": 1, "pages_declarees": 1, "octets": 363, "caracteres": 352, "sha256": "98250e358c862fb38d6df9660940bce45387
… [3448 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction du JSON strict et de la fiche de 10 lignes

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n6-7-ocr-brut.json", "content": "{\n  \"tache\": \"N6.7\",\n  \"statut\": \"echantillon\",\n  \"date\": \"2026-12-18\",\n  \"chiffre\": {\n    \"documents\": 3,\n    \"documents_ok\": 3,\n    \"refus\": 0,\n    \"pages\": 9,\n    … [6447 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n6-7-ocr-brut.json</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-ocr-brut.md", "content": "# OCR brut de l'échantillon N6.7 — 3 documents fra, 9 pages (limite « texte brut non stocké »)\n\n> **Statut** : ✅ **mesuré le 2026-12-18** — **échantillon** de 3 documents `fra` ≤ 5 pages ( … [2583 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-ocr-brut.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Validation finale du JSON, de la fiche, du manifeste et nettoyage des caches

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, hashlib\np=pathlib.Path('reports/n6-7-ocr-brut.json')\no=json.loads(p.read_text(encoding='utf-8'))\njson.dumps(o, allow_nan=False)\nprint('JSON strict OK, cles:', sorted(o.keys()))\nrep=pathlib.Path('reports/rapport-n6-7-ocr-brut.md').read_text(en … [800 caractères tronqués]`

  ```
JSON strict OK, cles: ['campagne', 'chiffre', 'controle_negatif', 'date', 'dispositif', 'documents', 'limites', 'refus_nommes', 'selection', 'stabilite', 'statut', 'tache']
lignes rapport: 10
1 # OCR brut de l'échantillon N6.7 — 3 documents fra, 9 pages (limite « texte brut non stocké »)
2 
3 > **Statut** : ✅ **mesuré le 2026-12-18** — **échantillon** de 3 documents `fra` ≤ 5 pages (9 pages OCRisées) 
4 > **Chiffre** : 3/3 succès, 0 refus, **13 010 caractères**, **13 458 octets**, **9 pages**, **87,865 s** au to
5 > **Mesure** : `python3 tools/ocr_brut.py --echantillon 3` → `termine: 3 ok, 0 refus, duree_totale_s=87.865` ;
6 > **Dispositif** : [`../tools/ocr_brut.py`](../tools/ocr_brut.py) ré-utilise par import `tools/ocr_scans.py:oc
7 > **Contrôle négatif** : un fichier texte/non-PDF (`faux.pdf`) ou vide → `REFUS ... PDF_SANS_PAGES`, code de s
8 > **Ce qui pourrait le rendre faux** : (1) la ré-OCRisation n'est pas le texte d'origine — tesseract peut être
9 > **Sélection campagne** : 186 lignes `fra`, 76 contenus uniques par `hash` de `ocr-index.jsonl` (représentant
10 > **Limites** : seulement 3 documents ré-OCRisés et stockés ; campagne 76 non lancée ; pas de comparaison au t
coh
… [434 caractères tronqués]
  ```

- **glob** `{"pattern": "**/*ocr_brut*.pyc", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools"}`

  ```
tools/__pycache__/ocr_brut.cpython-313.pyc
tools/tests/__pycache__/test_ocr_brut.cpython-313.pyc
  ```

- **bash** `{"command": "git status --porcelain --untracked-files=all | grep -E 'ocr_brut|ocr-brut|rapport-n6-7-ocr-brut' || true; git diff --stat -- tools/ocr_scans.py reports/rapport-n6-7-ocr-fr.md", "description": "Vérifier les nouveaux fichiers et l'absence de modification interdite"}`

  ```
?? reports/n6-7-ocr-brut.json
?? reports/rapport-n6-7-ocr-brut.md
?? tools/ocr_brut.py
?? tools/tests/test_ocr_brut.py
  ```

### 🤖 Assistant

⏵ Nettoyage des caches créés et dernière passe de tests sans écriture

- **bash** `{"command": "rm -f /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/__pycache__/ocr_brut.cpython-313.pyc /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/__pycache__/test_ocr_brut.cpython-313.pyc\nPYTHONDONTWRITEBYTECODE=1 python3 tools/tests/test_ocr_brut.py 2>&1 | tail -5\nls tools … [175 caractères tronqués]`

  ```
........
----------------------------------------------------------------------
Ran 8 tests in 2.853s

OK
ls: cannot access 'tools/__pycache__/ocr_brut*': No such file or directory
ls: cannot access 'tools/tests/__pycache__/test_ocr_brut*': No such file or directory
  ```

### 🤖 Assistant

⏵ Transmission du résultat autoporteur à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "N6.7 OCR brut — échantillon mesuré (2026-12-18), fichiers autorisés créés uniquement, aucun commit.\n\nFAIT : outil non intrusif tools/ocr_brut.py ré-OCRise via import tools/ocr_scans.py:ocr_pdf (tesseract 5.5.4, pdftoppm 150 dpi, TMP  … [2146 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — échantillon N6.7 ré-OCRisé et stocké : 3 docs fra (00ef43742237f5ce, 01ddd1cb88a1ef00, 045fff6a8cfbf10d), 9 pages, 13 010 car., 13 458 octets, 87,865 s, rejeu sha256 identique ; 76 contenus uniques prêts mais campagne NON lancée.
2. fichiers — tools/ocr_brut.py ; tools/tests/test_ocr_brut.py ; reports/rapport-n6-7-ocr-brut.md ; reports/n6-7-ocr-brut.json ; work/n6-7-ocr-brut/ (3 .txt + manifeste.json).
3. mesure — python3 tools/ocr_brut.py --echantillon 3 → 3 ok, 0 refus, 87,865 s ; python3 tools/tests/test_ocr_brut.py → 8 tests OK (2,9 s) ; rejeu --id 00ef43742237f5ce → sha256 identique 98250e35… (1,209 s).
4. contrôle négatif — fichier texte non-PDF ou vide → REFUS PDF_SANS_PAGES, rc 1, aucun .txt, manifeste termine_avec_refus ; refus mesurés PDF_ABSENT, LANGUE_NON_FRA, PAGES_ZERO, PDF_SANS_PAGES (OCR_VIDE en test).
5. ce qui pourrait le rendre faux — ré-OCR ≠ texte d'origine non stocké ; échantillon 3/186 non représentatif ; coût hétérogène 1,2–75,6 s ; plafond --pages-max 40 et normalisation ocr_pdf ; rejeu mesuré sur 1 doc seulement.
6. limites — non testé : campagne des 76 contenus (non lancée, 0 stocké), comparaison au texte original, rejeu multi-page/multi-processus, OCR réel au-delà d'1 page.
7. prochaine action — lancer python3 tools/ocr_brut.py --campagne (76 contenus uniques) en fenêtre CPU puis rapprocher du N6.7.
8. diff d'état — en-cours (≤60 mots) : N6.7 OCR brut : échantillon 3 docs fra (00ef…, 01dd…, 045f…) ré-OCRisés avec tools/ocr_brut.py → work/n6-7-ocr-brut/ (13 010 car., 13 458 o., 9 p., 87,9 s ; rejeu identique ; refus et contrôle négatif OK ; JSON/fiche) ; campagne 76 contenus prête via --campagne, non lancée.
9. commit — aucun.
10. blocage — aucun (campagne non lancée volontairement : coût hétérogène observé).

