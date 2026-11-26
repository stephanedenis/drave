# Session 3ed98d2f — Tu es un NOUVEL UTILISATEUR

> **Journaux :** [le jour](../../2026-11-25/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `3ed98d2f-d84a-4fd4-a28b-cba95482c1c9` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-25 15:56 |
| Durée | 0.3 h |
| Tours | 2 |
| Messages | 25 |
| Appels d'outils | 33 |
| Fichiers touchés | 0 |
| Commandes | 15 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un NOUVEL UTILISATEUR qui découvre le dépôt Drave (répertoire de travail : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Tu n'as AUCUNE connaissance préalable du projet, de son jargon, de ses chantiers. Tu ne dois PAS utiliser tes connaissances générales sur les LLM pour combler les trous : si un terme n'est pas défini dans la documentation, tu le signales comme un bloquant.  Protocole s … [2311 caractères tronqués]

**Tour 2** — Agent 3133b0ff-561f-41d4-9134-ed8afc4a55b0 sent a message:  Merci, ton rapport a servi de contrôle négatif : les documents ont été corrigés depuis. Peux-tu faire une **re-vérification ciblée des 8 points de friction** (5 à 10 min, sans relire tout le dépôt, sans modifier aucun fichier) ? Pour chacun, réponds « corrigé / partiel / non » avec le fichier et la citation courte qui le prouve. Les chang … [668 caractères tronqués]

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

### Tour 2 — Agent 3133b0ff-561f-41d4-9134-ed8afc4a55b0 sent a message:  Merci, ton rapport a servi de contrôle négatif : les documen … [948 caractères tronqués]

*10 appels d'outils.* Actions notables :

- bash — Lire l'en-tête et la légende de la roadmap
- bash — Lire l'encadré Nouveau et le profil 6
- bash — Vérifier README racine et en-cours
- bash — Vérifier fiches chantier et notes deux sens
- bash — Chercher notes deux sens et compte des fiches
- bash — Lire le profil 6
- bash — Vérifier les notes A/B, porte et frontière
- bash — Relire les passages denses d'en-cours
- bash — Lire la note A/B et les corrections du README
- bash — Obtenir les lignes exactes des ajouts

**Synthèse produite :**

⏵ Relevé des numéros de ligne exacts des corrections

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
- **T2** Lire l'en-tête et la légende de la roadmap
- **T2** Lire l'encadré Nouveau et le profil 6
- **T2** Vérifier README racine et en-cours
- **T2** Vérifier fiches chantier et notes deux sens
- **T2** Chercher notes deux sens et compte des fiches
- **T2** Lire le profil 6
- **T2** Vérifier les notes A/B, porte et frontière
- **T2** Relire les passages denses d'en-cours
- **T2** Lire la note A/B et les corrections du README
- **T2** Obtenir les lignes exactes des ajouts

## 4. Mesures et résultats marquants

- **T2** `| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go lus `
- **T2** `| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (négatifs)** ; **R1.2-1024** `
- **T2** `| **L — le bloc langue** | surface, heuristique CPU + neuronal, contrat, cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 langues à 0,9687**, script 1,0 ; **contrat écrit** ; quatre modes **0,9309`
- **T2** `| **D — les données** | inventaire, corpus 10 langues, texte intégral, PDF/[OCR](../theorie/glossaire/entrees/ocr.md), documents, genres | ✅ inventaire ; **10 corpus texte intégral** (20,53 M art., 81`
- **T2** `37:syntagmes F1 **0,7902**, attachement **238/239** (couverture **99,58 %**), 183/183 portes B13.`
- **T2** `39:- **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **`liste-h`** dans DRVM (parité **1,4·10⁻⁴** ; décodeur **Rust** : même PPL que numpy) ; non-FFN quantifié **3,6`
- **T2** `> **TL;DR — Porte (de décision).** Un chiffre, mesuré sur cette machine, qui décide de continuer ou d'abandonner une branche ; « une porte non franchie arrête la branche — pas de poursuite par inertie`
- **T2** `docs/theorie/glossaire/entrees/cdc.md:4:> **TL;DR — CDC.** Dans le corpus, **deux sens** : 1. **cahier des charges** : le document d'origine du projet, `Qtrinet-bootstrap.md`, qui imposait l'inférence`
- **T2** `docs/theorie/glossaire/index.json:34:      "resume": "Dans le corpus, **deux sens** : 1. **cahier des charges** : le document d'origine du projet, `Qtrinet-bootstrap.md`, qui imposait l'inférence tern`
- **T2** ``:210`). Exemples : *Porte A* (une variante bat le modèle de base de ≥1 % de`
- **T2** `- **Fait** : **1 005×** — **149,03 $** DSH contre **0,148 $** professeur ; **60 %** au plein tarif ; **56 %** en lecture de cache ; borne haute **169,41 $** ; **règle 12** et **cycle de préparation** `
- **T2** `- **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **`liste-h`** dans DRVM (parité **1,4·10⁻⁴** ; décodeur **Rust** : même PPL que numpy) ; non-FFN quantifié **3,61 M`
- **T2** `- **N2 — 100 M mesuré** : greedy **0,882** vs **0,884** (34 M), répétition **6** vs **9** ([banc](../../reports/rapport-banc-generation-100m.md)) ; **val épinglé 4,6792** contre **4,0139** (**+16,57 %`
- **T2** `- **A2.6** (24/11) : bande **7,0 Go/s** ; **branchée** sous opt-in (**1,10 Go/jeton · 157 ms → VRAM**), **15/15** tests ; clusters **comptés**, **décision branchée** ; **clos** ; [fiche](../../reports`
- **T2** `- **A5/A6** : ternaire **plancher** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; **bascule ~5,5e-4** (à 1e-3 **−1,25/−1,91**) ; longueur **+0,32/+`
- **T2** `**Mesuré au 20/11** : POS **86,25 %** en français (**95,75 %** avec l'option `--tagger`),`
- **T2** `syntagmes F1 **0,7902**, attachement **238/239** (couverture **99,58 %**), 183/183 portes B13.`
- **T2** `Sur les **452 phrases réelles** (hors synthétique) : POS 88,91 %, F1 79,06 %, attachement`
- **T2** `99,46 %. Les limites sont dites : **1 span inatteignable** (`g017`), la génération du modèle`

