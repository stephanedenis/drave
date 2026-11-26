# Session dd47f605 — Tu es un NOUVEL UTILISATEUR

> **Journaux :** [le jour](../../2026-11-25/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `dd47f605-b2bc-4ea9-aa8c-c2ce44989180` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-25 21:32 |
| Durée | 0.0 h |
| Tours | 1 |
| Messages | 13 |
| Appels d'outils | 18 |
| Fichiers touchés | 0 |
| Commandes | 8 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un NOUVEL UTILISATEUR (aucune connaissance préalable de Drave). Un premier test à froid avait relevé 8 frictions dans la documentation ; elle a été corrigée depuis. Ta mission : **re-vérifier uniquement ces 8 points**, en 5 à 10 minutes, sans relire tout le dépôt, sans modifier aucun fichier. Répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet.  Méthode : lis d'abord `docs/pilotage/ … [2335 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un NOUVEL UTILISATEUR (aucune connaissance préalable de Drave). Un premier test à froid avait relevé 8 frictions d … [2615 caractères tronqués]

*18 appels d'outils.* Actions notables :

- bash — Check sizes of target docs
- bash — Locate identifiers section in roadmap
- read
- bash — Find homonym notes in glossary chapters
- bash — Locate Essayez section and version in root README
- bash — Run analyser JSON and inspect schema version
- bash — Search or-de-roles and DSH definitions
- bash — Check B13 descriptions and product schema version
- bash — Check gold glossary entry and palier 1 definitions

**Synthèse produite :**

⏵ Synthèse des 8 points vérifiés, sans modification de fichier

| # | point | verdict | preuve (fichier + citation) | ce qui manque encore |
|---|---|---|---|---|
| 1 | J4 / or de rôles | corrigé | `docs/pilotage/roadmap.md:33` : « J4 \| l'**or de rôles** (semaine 2) : la **référence annotée des rôles**, second annotateur 0,71, adjudication à faire » | « or » glosé seulement par « référence annotée » (aucune entrée glossaire) ; 0,71 sans métrique (F1) ; « adjudication » non défini |
| 2 | DSH | corrigé | `roadmap.md:39` : « DSH \| l'**agent** (**DeepSeek Harness**) ; le professeur et Copilot sont les deux autres usages » ; `AGENTS.md` r. 12 : « DSH (l'agent) est un **client API**, au plein tarif » | « Harness » reste opaque ; la distinction des coûts n'est pas dans le chemin de lecture Profil 6 |
| 3 | palier 1 | partiel | `roadmap.md:35` (tôt, avec critère) : « 100–150 M, 3–6 Go ; le critère est le **banc** […], **pas la PPL** ». `en-cours.md:53` : « le palier 1 **plafonne** à 7,03-7,05 de **PPL wikitext2** » | Métrique nommée, mais « plafonne » inverse le sens (PPL bas = mieux) et le chiffre contredit le « pas la PPL » |
| 4 | `liste-h` | corrigé | `roadmap.md:36` : « le format d'un **tenseur** rangé en **listes d'adresses** (hubs + queue Huffman) et valeurs quantifiées » | — |
| 5 | A6.2 / B13 / R0.7 | partiel | `roadmap.md:32` : « `programme + chantier` : A6.2 = le **sous-item 2** du chantier A6 ; B13 = le moteur de pensée ; R0.7 = la couche linguistique (**phase 0, item 7**) » | Règle générale « x.y = sous-item y » jamais énoncée ; R0.7 change de découpage (phase/item) ; **B13 = « moteur de pensée »** (roadmap) vs **« chaîne sémantique »** (`docs/theorie/carte.md:61`) |
| 6 | version du schéma | corrigé | `README.md:30` : « `schema: "drave.annotation"`, `version: 2` » ; exécution réelle : `"version": 2` (ex. 0) ; cohérent avec `docs/produit/README.md:16-17` et `tools/schemas/drave-annotation-v2.json` | — |
| 7 | densité d'`en-cours` | partiel | `en-cours.md:7` : « **Comment lire.** Identifiants […] : roadmap § « Lire les identifiants » » ; table « Les chiffres de l'état » avec colonne « contrôle » | C'est un **renvoi**, pas une aide : aucun sigle local (GV, F1, T0–T178, DRVM, `auto`) ; il faut sortir du document |
| 8 | homonymes | corrigé | `glossaire/01:15-16` : « **Ne pas confondre** : […] **A** et **B** désignent les **programmes** » ; `01:135-137` : « **Deux sens.** La **porte de décision** […] la **porte du dépôt** » ; `glossaire/10:503-505` : «
… [1200 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Check sizes of target docs
- **T1** Locate identifiers section in roadmap
- **T1** Find homonym notes in glossary chapters
- **T1** Locate Essayez section and version in root README
- **T1** Run analyser JSON and inspect schema version
- **T1** Search or-de-roles and DSH definitions
- **T1** Check B13 descriptions and product schema version
- **T1** Check gold glossary entry and palier 1 definitions

## 4. Mesures et résultats marquants

- **T1** `docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md:487:> la sortie du pont, elle porte le rapport de 1,93 à **6,96** — 64 % de celui du`
- **T1** `227:au hasard en anglais (5,8 %) ; un **pont** (une grille de conversion apprise) le remonte à 100 %`

