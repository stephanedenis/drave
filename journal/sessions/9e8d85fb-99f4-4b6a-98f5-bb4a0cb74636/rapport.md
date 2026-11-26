# Session 9e8d85fb — Tu es un NOUVEL AGENT

> **Journaux :** [le jour](../../2026-11-25/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `9e8d85fb-99f4-4b6a-98f5-bb4a0cb74636` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-25 22:04 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 25 |
| Appels d'outils | 25 |
| Fichiers touchés | 0 |
| Commandes | 18 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un NOUVEL AGENT IA qui démarre sur Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Un premier audit avait relevé 6 frictions ; les docs ont été corrigés. Vérifie UNIQUEMENT ces 6 points, en 5 à 8 minutes, sans modifier aucun fichier.  1. **T0 contradictoire.** `AGENTS.md` §3 disait qu'`en-cours` était « facultatif » alors que `docs/methode/contexte.md` en fait la règle  … [1706 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un NOUVEL AGENT IA qui démarre sur Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Un premie … [1986 caractères tronqués]

*25 appels d'outils.* Actions notables :

- bash — Lister les fichiers et tailles
- grep
- read
- bash — Chercher '1 ouvert' et 'facultatif'
- bash — Chercher compteur sessions et historique git
- bash — Lire verdict DRVM listes et natif-plan
- bash — Voir le diff non committé de roadmap
- bash — Historique des corrections d'en-cours
- bash — Lire la fin du rapport DRVM listes
- bash — Préciser la parité 1,4e-4
- bash — Vérifier compte ouvert et état de session
- bash — Vérifier AGENTS, compteurs de passe et audit_sessions
- bash — Lire R0.7 et R4.4 dans roadmap/programme-r
- bash — Lire portes.md et continuité
- … et 7 autres

**Synthèse produite :**

⏵ Audit terminé, 6 points vérifiés sans écrire

**1. T0 — CORRIGÉ.** `AGENTS.md` §3 : « **Chargement facultatif.** Sauf `en-cours` (toujours lu)… » et « Par défaut : `AGENTS.md` + `en-cours` + un document de tâche ». Identique à la « Règle d'or » de `docs/methode/contexte.md` : « `AGENTS.md` + `docs/pilotage/en-cours.md` + **un** document de tâche ». (Corrigé au commit e01af2b0b.)

**2. Détenteur / sessions — CORRIGÉ.** `docs/pilotage/en-cours.md` l.9 : « **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire. Les autres rendent un **diff** » (+ l.16-17). `a9775987` est « *(en pause)* » (l.21), confirmé par son `plan.md` (« État : en pause »). Le compte « (14 terminés, 1 ouvert) » a disparu de « sessions / mandats | **240** / **15** » ; il ne subsiste que dans un rapport daté (`reports/rapport-cloture-sessions.md`). Vérifié : `--status` donne 1fb7c4cb actif, a977 en pause.

**3. `liste-h` — PARTIEL.** Fait (l.42) : « codec `liste-h` (parité **1,4·10⁻⁴** ; décodeur **Rust** : même PPL que numpy) ». Prochaine action (l.45) : « **campagne de nuit** (`tools/nuit-listes.sh`), puis `quant: "liste-h"` dans DRVM + parité de logits ». La contradiction littérale a disparu (Fait ne dit plus « dans DRVM »), mais `reports/rapport-drvm-listes.md` documente déjà un DRVM `quant="liste-h"` et une « Parité de logits … 1,41·10⁻⁴ », et `natif-plan.md` #5 dit « `liste-h` dans DRVM ✅ fait ». Le nouveau périmètre (modèle de la nuit ? Rust vs numpy ?) n'est pas nommé.

**4. R0.7 — CORRIGÉ.** Table des chantiers (l.85) : « R — le lecteur | **J4** » ; R0.7 n'est plus la ligne ouverte. `roadmap.md` l.255 : R0.7 « — (livré ; la prochaine mesure est la **signature V14 multilingue**) ». Ligne ouverte = **J4**. Résidu : l.31 « B13 et R0.7 attendent J4 ».

**5. Passe 91/3 — CORRIGÉ.** en-cours l.3 « passe 94 portes, **91/3** » ; l.73 : `sessions` « **rouge de circonstance** (heartbeat rafraîchi, **rejouée verte après la passe**) ». `references-non-regression.md` l.7 : « **94 portes, 91 vertes, 3 rouges** — `indice` … `melange` structurelles ; `sessions` … rejouée verte après la passe ». Aucun « 91/2 ». Registre `work/portes-1125-05h00/registre.txt` : 94 lignes, 91 à 0, 3 non nulles (`indice`, `melange`, `sessions`).

**6. R4.4 — CORRIGÉ pour la double liste.** « non bloqué, à faire » (roadmap l.357) = A6.2, N, N4, A8.3b, S, L : R4.4 absent. Il ne reste que dans « Ce qui est bloqué » (l.373 : « pas de **vérité humaine** sur les scans réels »). 
… [538 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Lister les fichiers et tailles
- **T1** Chercher '1 ouvert' et 'facultatif'
- **T1** Chercher compteur sessions et historique git
- **T1** Lire verdict DRVM listes et natif-plan
- **T1** Voir le diff non committé de roadmap
- **T1** Historique des corrections d'en-cours
- **T1** Lire la fin du rapport DRVM listes
- **T1** Préciser la parité 1,4e-4
- **T1** Vérifier compte ouvert et état de session
- **T1** Vérifier AGENTS, compteurs de passe et audit_sessions
- **T1** Lire R0.7 et R4.4 dans roadmap/programme-r
- **T1** Lire portes.md et continuité
- **T1** Vérifier les modifications concurrentes
- **T1** Diffs des docs modifiés en direct
- **T1** Vérifier sessions.py --status en lecture seule
- **T1** Vérifier si sessions.py touche git ou l'index
- **T1** Vérifier le registre de la passe 91/3
- **T1** Dernière vérification des citations

## 4. Mesures et résultats marquants

- **T1** `61924ddc8 GROS MODÈLES SPIKE — LE NORD 1,088B TOURNE (PPL 458, ZONES 23,6 %, 33 Ko/JETON), LE 618M FAIT 266, LE 140M 415 ; LE SPIKEGPT 216M RESTE LE MEILLEUR (201) ET LE 7B N'A PAS DE POIDS`
- **T1** `# Moteur — le FFN natif entre dans DRVM en listes (fichier ÷ 4,05) ; le Rust refuse plutôt que de lire, et la compression après coup coûte +18,6 % de bpb là où la contrainte entraînée coûte +0,30 %`
- **T1** `> de banc entraîné dense, ranger le FFN en listes à 10 % divise le FFN par 21,3 (fichier`
- **T1** `> ×3,67) et coûte **+0,6735 bpb (+18,6 %)** — et **int8 ou ternaire donnent le même bpb** :`
- **T1** `> parcimonie **imposée à l'entraînement** coûte **+0,0054 bpb (+0,15 %)** en passant par le`
- **T1** `> format, et le fichier tombe à **0,618 Mo (÷3,72)** : le format n'a de sens qu'avec le modèle`
- **T1** `| `encoder_matrice` / `decoder_matrice` ([`codec_listes.py`](../tools/codec_listes.py)) | le tenseur `liste-h` v1 : magie, **version**, axe, mode de valeurs ; hubs (présents dans ≥ 95 % des listes) tr`
- **T1** `**Le banc (575 540 paramètres, validation épinglée, 6 lots de 16 × 192)** — le même modèle`
- **T1** `| f32 | 3,61833 | — | 2,302 Mo |`
- **T1** `| 1 | **le FFN des vrais natifs en listes** | le codec + les checkpoints | 1 min | **0,571 b/poids** à 10 % (×3,5 le ternaire dense), **0 hub** | ✅ [mesuré](../../reports/rapport-listes-modele-natif.m`
- **T1** `| 2 | **le 11,3 M avec préfixe imposé** | `tools/nuit-natif-listes.sh` | 67 min GPU | bpb contre dense à pas égaux | ✅ [fait](../../reports/rapport-natif-listes-12m.md) : **+10,8 %** à 10 %, le préfix`
- **T1** `| 4 | **quantifier le dense non-FFN** | un quantificateur 8 bits + la PPL | 1 nuit CPU | le fichier : ×4,4 → ×15 | ⏳ |`
- **T1** `| 6 | **le noyau creux** (2:4, tuilage) | un banc GEMV contre BLAS | 1 jour | le temps : aujourd'hui **×0,5** (les listes perdent) | ⏳ |`
- **T1** `- **le gain des listes est un gain d'octets, pas de temps** : à 10 % de densité, un GEMV`
- **T1** `[R0.5] lasts 2 days and is 100% complete and is colored in #6a1b9a`
- **T1** `[R4.4] lasts 1 day and is 60% complete and is colored in #b26a00`
- **T1** `[N0/N1] lasts 1 day and is 100% complete and is colored in #2e7d32`
- **T1** `-[N2] lasts 4 days and is 100% complete and is colored in #2e7d32`
- **T1** `+[N2] lasts 4 days and is 80% complete and is colored in #b26a00`
- **T1** `[N4] lasts 2 days and is 50% complete and is colored in #b26a00`
- **T1** `-- **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **`liste-h`** dans DRVM (parité **1,4·10⁻⁴** ; décodeur **Rust** : même PPL que numpy) ; non-FFN quantifié **3,61 `
- **T1** `+- **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **codec `liste-h`** (parité **1,4·10⁻⁴** ; décodeur **Rust** : même PPL que numpy) ; non-FFN quantifié **3,61 Mo**`
- **T1** `-| **B — l'intelligence** | **B13** | **B13 : 183/183, F1 0,7902, 238/239** ; le produit installable (roue, quickstart) ; le tagger 95,75 % ; D1–E2 ; le natif (le banc, la numpy) | **le palier 1** (le`
- **T1** `1:# Moteur — le FFN natif entre dans DRVM en listes (fichier ÷ 4,05) ; le Rust refuse plutôt que de lire, et la compression après coup coûte +18,6 % de bpb là où la contrainte entraînée coûte +0,30 %`
- **T1** `87:173 ms — il lit 2,6× moins d'octets), et le creux à 10 % reste à ~600 ms, soit **2× mieux**`
- **T1** `139:7. **Un hub à 95 % est refusé** : le décodeur réinsère le préfixe, donc une adresse présente`
- **T1** `151:- **Le fichier ne gagne que ×4** parce que le reste est en f32 ; le gain du format est`
- **T1** `dans 95 % des listes mais absente d'une seule produisait **102 adresses reconstruites`
- **T1** `- **Le point de contrôle du banc est petit et peu entraîné** (bpb 3,62) : les +18,6 % de la`
- **T1** `- **Le fichier ne gagne que ×4** parce que le reste est en f32 ; le gain du format est`
- **T1** `**Le conteneur sait porter des listes, et il le dit.** Le FFN d'un natif passe de ×24 (FFN) à`
- **T1** `×4 (fichier), le moteur numpy décode à la précision de la quantification près, et le moteur`
- **T1** `**+18,6 %** de bpb ; entraîner avec la contrainte coûte **+0,30 %**. Tant que le modèle n'est`
- **T1** `bpb du modèle *entraîné* en listes, le seul qui rende ×4 gratuit ;`
- **T1** `2. **quantifier le dense non-FFN** (8 bits) : sans elle, le fichier ne gagne que ×4 ;`
- **T1** `| **R0.2** | **[contrôleur de lecture](../theorie/glossaire/entrees/controleur-de-lecture.md)** : `survol`, `balayage`, `lecture`, `relecture`, `arrêt` ; budget en octets ; classique d'abord (TOC, tit`
- **T1** `| **R0.3** | **[banc de lecture rapide](../theorie/glossaire/entrees/banc-de-lecture-rapide.md)** : 30 documents, 5 types, 10 questions/spans gold, modes intégral/écrémage/balayage/sélectif, contrôles`
- **T1** `| **R0.7** | **la couche linguistique** : neuf niveaux (graphème → pragmatique), heuristique CPU + neuronal, substitution/parallèle/cascade, activation sémantique 51–76 % | ✅ **398 langues** à **0,968`
- **T1** `- **R4.4 — scans** : 100 scans simulés, 5 familles ; **4/5** familles ≥ **90 %** de parité`
- **T1** `(propre **96,7 %**, photocopie **93,3 %**, photo **90,0 %**, papier **90,0 %**), **fax 56,7 %**`
- **T1** `(limite 1 bit) ; colonnes **89,4 % → 0,5 %** ; tableaux **92,6 %** (propre) / **69,1 %**`
- **T1** `(photocopie) ; **vrai scan** Verne : **7,10 %** de WER, ordre des colonnes prouvé.`
- **T1** `- **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **codec `liste-h`** (parité **1,4·10⁻⁴** ; décodeur **Rust** : même PPL que numpy) ; non-FFN quantifié **3,61 Mo** `

