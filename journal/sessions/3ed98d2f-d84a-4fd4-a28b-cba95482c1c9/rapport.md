# Session 3ed98d2f — Tu es un NOUVEL UTILISATEUR

> **Journaux :** [le jour](../../2026-11-25/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `3ed98d2f-d84a-4fd4-a28b-cba95482c1c9` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-25 15:56 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 17 |
| Appels d'outils | 23 |
| Fichiers touchés | 0 |
| Commandes | 5 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un NOUVEL UTILISATEUR qui découvre le dépôt Drave (répertoire de travail : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Tu n'as AUCUNE connaissance préalable du projet, de son jargon, de ses chantiers. Tu ne dois PAS utiliser tes connaissances générales sur les LLM pour combler les trous : si un terme n'est pas défini dans la documentation, tu le signales comme un bloquant.  Protocole s … [2311 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un NOUVEL UTILISATEUR qui découvre le dépôt Drave (répertoire de travail : /home/stephane/Data13TB/stephane/GitHub … [2591 caractères tronqués]

*23 appels d'outils.* Actions notables :

- read
- bash — Liste des fiches du glossaire
- grep
- bash — Chercher fiches DSH, PPL et or
- bash — Vérifier version du schéma produit
- bash — Chercher définitions gold/or
- bash — Chercher une définition de DSH
- send_message

**Synthèse produite :**

⏵ Livraison du rapport final

\# Rapport — lecture de Drave par un nouvel utilisateur

**Parcours (~18 min)** : `README.md` → `docs/README.md` → `docs/pilotage/en-cours.md` → `docs/pilotage/roadmap.md` → `docs/theorie/glossaire.md` (+ fiches `porte`, `frontiere`, `a-b`) → `docs/pilotage/natif-plan.md` → `docs/implantation/format-liste-h.md` → `docs/theorie/vision.md` → `docs/theorie/parcours.md` → `docs/produit/demarrage.md`. `AGENTS.md` fourni en contexte. Aucun fichier de `reports/` ni code source lu ; aucun fichier modifié.

**Q1.** Drave est une vision de l'IA centrée sur les flots de données : les activations sont des faits en listes valuées poussées vers leurs lecteurs, donc le coût suit l'activité, pas la taille du modèle (`README.md` §« Le cœur » ; `vision.md` §« La raison d'être »). Le but : un modèle observable, décomposable, répartissable et rejouable, pour des modèles hétérogènes sur du matériel limité (`README.md` §« L'origine »). C'est aussi un produit : `drave analyser` annote hors ligne, de façon déterministe, français et anglais (`README.md` §« Essayez »).

**Q2.** Quatre programmes actifs — **A** moteur, **B** intelligence, **N** natif, **R** lecteur — et trois lignes — **S** structures, **L** bloc langue, **D** données (`roadmap.md:3-4`). Deux sessions actives : « Coût » et « Listes » (`en-cours.md:16-41`). Têtes de front : A6.2/A5.4, palier 1 (N), B13, J4/R0.7 (`roadmap.md` §« L'ordre du jour »).

**Q3.**
- **A6.2** = sous-item de A6 « apprendre des flux » : 17,3 Go lus = le chargement, pas les experts ; il manque « le flux » (`roadmap.md:131` ; `en-cours.md:53`).
- **B13** = « moteur de pensée » (RSN plurielle, arbre d'états, anytime), 183/183 portes ; prochaine action : gold B13 et politique DRVM/native (`roadmap.md:160`).
- **J4** = « l'or de rôles », référence annotée des rôles (second annotateur 0,71, adjudication) (`en-cours.md:90` ; `semaine-2.md:54`).
- **R0.7** = couche linguistique à neuf niveaux, heuristique CPU + neuronal ; 398 langues à 0,9687 (`roadmap.md:235`).
- **Palier 1** = modèle 100–150 M, 3–6 Go, critère « 50 octets cohérents sur 3 prompts », répétition ≤ 3 (`natif-plan.md:16-19`).
- **liste-h** = payload DRVM : listes d'adresses (hubs + queue Huffman) et valeurs quantifiées (`format-liste-h.md:1-12`).
- **Porte** = trois sens : décision (`porte.md:4`), test automatisé (`AGENTS.md` règle 3), entrée documentaire ; d'où « 94 portes » vs « 183/183 portes ».
- **Frontière** = deux sens : items disponibles du graphe (`ro
… [3318 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Liste des fiches du glossaire
- **T1** Chercher fiches DSH, PPL et or
- **T1** Vérifier version du schéma produit
- **T1** Chercher définitions gold/or
- **T1** Chercher une définition de DSH

