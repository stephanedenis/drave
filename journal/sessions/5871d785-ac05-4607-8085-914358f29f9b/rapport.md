# Session 5871d785 — Tu es un NOUVEL AGENT

> **Journaux :** [le jour](../../2026-11-25/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `5871d785-ac05-4607-8085-914358f29f9b` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-25 22:16 |
| Durée | 0.0 h |
| Tours | 1 |
| Messages | 11 |
| Appels d'outils | 11 |
| Fichiers touchés | 0 |
| Commandes | 7 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un NOUVEL AGENT IA qui démarre sur Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Dernier contrôle, 3 à 5 minutes, lecture seule, aucun fichier modifié. Vérifie 4 points et réponds **corrigé / partiel / non** avec fichier + citation courte :  1. **`liste-h`** : `docs/pilotage/en-cours.md` (session Listes, Fait, Prochaine action) et `docs/pilotage/roadmap.md` (programme … [1450 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un NOUVEL AGENT IA qui démarre sur Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Dernier c … [1730 caractères tronqués]

*11 appels d'outils.* Actions notables :

- bash — Mesure taille des fichiers cibles et statut git
- grep
- read
- bash — Chercher R4.4, sessions et blocages dans roadmap
- bash — Chercher R4.4 et Listes dans programme-r, en-cours, roadmap
- bash — Vérifier compte ouvert, sessions status et commande awk
- bash — Lire référentiel des portes et méthode portes
- bash — Chercher compteurs et mentions obsolètes dans contexte
- bash — Lire prochaines actions roadmap et fin programme-r
- send_message

**Synthèse produite :**

**1. `liste-h` — corrigé.** `en-cours.md:42` (session 1fb, « Fait ») : « **`liste-h` dans DRVM** (codec, décodeur **Rust** ; parité **1,4·10⁻⁴**) » ; `:45` « Prochaine action : **clore la session** » ; `:92` « Listes : clos ». `roadmap.md:72` : « **Listes** : clos — le pas décide, le format vit par le bus ». Aucune occurrence de `liste-h` en prochaine action ; la session porte « *(en clôture)* » (`:36`).

**2. R4.4 — non.** `programme-r.md:37` : « R4.4 **mesurée sur scans simulés, ouverte sur les scans réels** » — mais `:184` et `:288` : « R4.4 est **close avec ses limites** ». `roadmap.md:305` : « mesuré sur scans simulés ; **ouvert sur les scans réels** […] **non atteinte** » ; `:361` « **bloqué, nommé** […] R4.4 (vérité humaine des scans) » ; `:373` tableau idem. `en-cours.md` : **aucune mention de R4.4**. Trois statuts coexistent : ouverte, close, absente.

**3. Sessions — corrigé.** `en-cours.md:9` : « **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire » ; `:21` a977 « *(en pause)* » ; `:36` 1fb « *(en clôture)* ». « 1 ouvert » : **0 occurrence** dans `docs/` et `AGENTS.md`.

**4. Contradiction restante — oui.** Dans `roadmap.md:80`, la liste « **Bloqués, nommés** : A3.4 (Colab), A5.4 (rig/ring), B1.5 (corpus), B10.3 (encodeur) ; N5 gelé » **omet R4.4**, alors que `:361` le liste comme bloqué ; et le Gantt `:109` le dit « **60% complete** » (orange) quand `:305` le dit « ouvert […] non atteinte ». La commande de verdict est, elle, **conforme et identique** : `AGENTS.md:29`, `portes.md:34` et `references-non-regression.md:20` donnent tous `awk '$1 ~ /^porte-/ && $2'`.

**Note : 7/10** — état, sessions et clôture de `liste-h` sont propres ; le statut de R4.4 se contredit encore et manque dans `en-cours`.

**Point restant (un seul)** : trancher R4.4 en une seule formule (« mesurée sur scans simulés, ouverte sur les scans réels »), l’inscrire à l’identique dans `programme-r.md`, `roadmap.md` et `en-cours.md`, puis retirer « close avec limites » et « 60 % ».

*Contrôle en lecture seule : aucune écriture effectuée.*

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Mesure taille des fichiers cibles et statut git
- **T1** Chercher R4.4, sessions et blocages dans roadmap
- **T1** Chercher R4.4 et Listes dans programme-r, en-cours, roadmap
- **T1** Vérifier compte ouvert, sessions status et commande awk
- **T1** Lire référentiel des portes et méthode portes
- **T1** Chercher compteurs et mentions obsolètes dans contexte
- **T1** Lire prochaines actions roadmap et fin programme-r

## 4. Mesures et résultats marquants

- **T1** `50:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go l`
- **T1** `53:| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (négatifs)** ; **R1.2-1024`
- **T1** `109:[R4.4] lasts 1 day and is 60% complete and is colored in #b26a00`
- **T1** `305:| **R4.4** | **vision/OCR** : scans, figures, layout | 🔬 **mesuré sur scans simulés ; ouvert sur les scans réels** : 5 familles (photo **55,9 → 6,7 %** de WER, test **5,7 %**), **préservation 90–9`
- **T1** `179:- **R4.4 — scans** : 100 scans simulés, 5 familles ; **4/5** familles ≥ **90 %** de parité`
- **T1** `180-  (propre **96,7 %**, photocopie **93,3 %**, photo **90,0 %**, papier **90,0 %**), **fax 56,7 %**`
- **T1** `181-  (limite 1 bit) ; colonnes **89,4 % → 0,5 %** ; tableaux **92,6 %** (propre) / **69,1 %**`
- **T1** `182-  (photocopie) ; **vrai scan** Verne : **7,10 %** de WER, ordre des colonnes prouvé.`
- **T1** `206-| **le balayage** (R05) | rappel@10 **0,984**, **0,1 ms** | [`r05`](../../reports/rapport-r05-balayage.md) |`
- **T1** `208:| **les scans** (R4.4) | 4/5 ≥ 90 %, réel **7,10 %** | [`r44`](../../reports/rapport-r44-scans.md) |`
- **T1** `209-| **la tokenisation** (R13) | octets ; BPE +0,39/+4,09 % | [`r13`](../../reports/rapport-r13-decision.md) |`
- **T1** `216:| **le fax** (R4.4) | parité **56,7 %** | 120 dpi, 1 bit : l'information n'est plus là |`
- **T1** `234-- **la parité juge, pas le WER** : un WER de 6 % qui casse la réponse à une question n'est pas`
- **T1** `251-| R5 | R3, B10.3 | le `z` lit ~7 % du sens |`
- **T1** `| R5 | R3, B10.3 | le `z` lit ~7 % du sens |`
- **T1** `BM25, R0.5 (routeur) ne transfère pas, B10.3 ne lit que ~7 % du sens, et la typoglycémie montre`
- **T1** `que le modèle lit les **lettres**, pas les **formes** (×17,8 au mélange intérieur, ×62,7 tout`

