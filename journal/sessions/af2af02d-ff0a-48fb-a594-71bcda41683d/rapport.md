# Session af2af02d — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `af2af02d-ff0a-48fb-a594-71bcda41683d` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 20:51 |
| Durée | 0.0 h |
| Tours | 1 |
| Messages | 14 |
| Appels d'outils | 13 |
| Fichiers touchés | 1 |
| Commandes | 9 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r21-entites.json` par un script python ciblé (pas en entier). CPU uniquement.  OBJECTIF : compléter la fiche de la mesure GPU R21 « table d'entités » : `reports/r21-entites.json` vient d'être produit ( … [2103 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2383 caractères tronqués]

*13 appels d'outils.* Actions notables :

- bash — Check R21 file sizes and existence
- bash — Inspect top-level JSON structure
- read
- bash — Extract dispositif and resume from JSON
- bash — Inspect detail record structure
- bash — Extract failure cases and stats per arm
- bash — Check table failures, ratios, git status
- bash — Check truncation and miscitation details
- bash — Check citation distribution for negative controls
- write `reports/rapport-r21-table-entites.md`
- bash — Verify report header, line count, and git status
- send_message

**Synthèse produite :**

⏵ Fiche R21 complétée et résultat transmis au parent

1. **Fait** — verdict mesuré ajouté à `reports/rapport-r21-table-entites.md` : bras `table` 100 % correct (30/30), 100 % citation juste, 0 % code inventé, 0 % refus, 226,7 jetons d'entrée ; `gist` 93,33 %/90 %/0 %/3,33 %/587,0 ; `full2` 13,33 %/10 %/86,67 %/0 %/4 823,4 ; ratio `table/full2` = 0,047.
2. **Fichiers** — modifié : `reports/rapport-r21-table-entites.md` uniquement (76 lignes) ; référencés : `reports/r21-entites.json`, `work/r21-entites/preregistrement.md` (non modifié).
3. **Mesure** — commande enregistrée : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure --documents 30 --sections 12 --json reports/r21-entites.json` ; vérification CPU ciblée : 6 bras × 30 doc, totaux conformes au `resume`, `full2` 3/30 au plafond 6144, jetons de sortie nommés manquants dans le JSON.
4. **Contrôle négatif** — `closed_book` : 0/30 correct, 100 % refus (citation section 4) ; `wrong_table` : 0/30 correct, 100 % codes inventés (codes de l'autre document), 0 refus, 30/30 citent section 2 ; `citation_juste=0/30` par convention de section attendue 0.
5. **Ce qui pourrait le rendre faux** — documents synthétiques, table extractive oracle, n=30 / 1 modèle / 1 graine / 1 question, codes saillants appariables en surface, `full2` tronqué 3/30 à 6144, format/consigne fragile (`table_plus_derniere` 3 échecs sans code), citation `wrong_table` notée section 0.
6. **Limites** — non testé : autres modèles/tailles/graines, autre corpus/question/position du fait, table bruitée ou non oracle, jetons de sortie, significativité statistique (n=30), quasi-appariements analysés par document.
7. **Prochaine action** — reporter le résultat dans l'état (ligne R2.1/`en-cours`) et le récit daté lors de la clôture par l'agent principal ; suite n° 3 (concurrents éloignés) ou test de robustesse de la table.
8. **Diff d'état** — « R2.1 suite n° 2 : table d'entités 30/30 correct (100 % citation juste, 226,7 j) vs gist 93,3 %/587 j, full2 13,3 %/4 823,4 j ; contrôles closed_book 100 % refus, wrong_table 100 % codes inventés ; fiche reports/rapport-r21-table-entites.md complétée. »
9. **Commit** — aucun (pas de `git add`, aucun autre fichier modifié).
10. **Blocage** — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `reports/rapport-r21-table-entites.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Check R21 file sizes and existence
- **T1** Inspect top-level JSON structure
- **T1** Extract dispositif and resume from JSON
- **T1** Inspect detail record structure
- **T1** Extract failure cases and stats per arm
- **T1** Check table failures, ratios, git status
- **T1** Check truncation and miscitation details
- **T1** Check citation distribution for negative controls
- **T1** Verify report header, line count, and git status

## 4. Mesures et résultats marquants

- **T1** `- **Chiffre** : bras `table` — **100 % correct (30/30)**, **100 % citation juste** (section 2), 0 % code inventé, 0 % refus, **226,7 jetons d'entrée en moyenne** ; contre `gist` 93,33 % / 90 % / 0 % /`
- **T1** `- **Mesure** : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure --documents 30 --sections 12 --json reports/r21-entites.json` (JSON `drave.r21-entites` v1, 2026-12-18, 6 bras × 30 documen`
- **T1** `- **Contrôle négatif** : `closed_book` (question seule) 0/30 correct, **100 % refus** (tous citent section 4), 0 % code inventé ; `wrong_table` (table d'un autre document) 0/30 correct, **100 % codes `
- **T1** `- **Critère de lecture pré-enregistré** : `table` ≥ `gist` en réponses exactes ET ratio `table/full2` ≪ 1 ET contrôles négatifs ~0 % → **critère satisfait** (100 % ≥ 93,33 % ; 0,047 ; 0/30 aux deux co`

