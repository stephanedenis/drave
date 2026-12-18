# Session c0ba5e11 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `c0ba5e11-7a78-494e-8a6d-53c85a3414f0` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 11:25 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 29 |
| Appels d'outils | 42 |
| Fichiers touchés | 2 |
| Commandes | 31 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis chaque fichier que par extraits ≤ 80 lignes (sed/grep) ; n'ouvre pas les .jsonl en entier ; pas de récit de tâtonnement.  OBJECTIF : robustesse de N4.11 (`reports/rapport-n4-11-couverture-regles.md`, 20 premières lignes seulement) — le split par donnée à 8 règles couvertes faisait **73/80 … [2635 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis chaque fi … [2915 caractères tronqués]

*42 appels d'outils.* Actions notables :

- bash — Lire 20 premières lignes rapport N4.11
- bash — Lire eval_split.py et lister dossiers work
- bash — Lire exemple chaîne 34M
- bash — Repérer outils tests et rapports N4 existants
- bash — Lire fin eval_split.py et JSON N4.11
- bash — Lister n4-couverture et échantillonner JSONL
- bash — Vérifier checkpoints, aide sft_natif et préenregistrement
- bash — Lire début test et structure règles
- bash — Aide et graines de sft_natif.py
- bash — Lire journaux d'entraînement et d'évaluation N4.11
- bash — État GPU, horodatage UTC et empreintes
- bash — Lire suite pré-enregistrement N4.11
- bash — Vérifier dossier robustesse, pytest et champs JSONL
- bash — Vérifier pytest système et conventions de tests
- … et 27 autres

**Synthèse produite :**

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

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_robustesse.py` | 1 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_robustesse.py` | 1 | 3 |

### Commandes exécutées (échantillon)

- **T1** Lire 20 premières lignes rapport N4.11
- **T1** Lire eval_split.py et lister dossiers work
- **T1** Lire exemple chaîne 34M
- **T1** Repérer outils tests et rapports N4 existants
- **T1** Lire fin eval_split.py et JSON N4.11
- **T1** Lister n4-couverture et échantillonner JSONL
- **T1** Vérifier checkpoints, aide sft_natif et préenregistrement
- **T1** Lire début test et structure règles
- **T1** Aide et graines de sft_natif.py
- **T1** Lire journaux d'entraînement et d'évaluation N4.11
- **T1** État GPU, horodatage UTC et empreintes
- **T1** Lire suite pré-enregistrement N4.11
- **T1** Vérifier dossier robustesse, pytest et champs JSONL
- **T1** Vérifier pytest système et conventions de tests
- **T1** Extraire résumés des évaluations N4.11 existantes
- **T1** Lire fonction verifier_fuite existante
- **T1** Exécuter les tests rapides N4.12 avant entraînement
- **T1** Relancer les tests rapides N4.12
- **T1** Relancer les tests rapides N4.12
- **T1** Générer le pré-enregistrement horodaté N4.12
- **T1** Entraîner et évaluer le bras A 34 M
- **T1** Entraîner et évaluer le bras B 142 M 1200 pas
- **T1** Évaluer bases q28 et 34M non entraînées
- **T1** Agréger les résultats N4.12
- **T1** Exécuter tests et relire fiche/table du rapport
- **T1** Vérifier JSON strict, résultats par règle et état git
- **T1** Repérer la section verdict dans l'orchestrateur
- **T1** Lire fin du générateur de rapport
- **T1** Lire zone de préparation du verdict
- **T1** Régénérer résultats et vérifier verdict et tests
- **T1** Confirmer fichiers créés et antériorité du pré-enregistrement

## 4. Mesures et résultats marquants

- **T1** `# N4.11 — split par donnée à règles couvertes : 73/80 exact (91,25 %) sur mots tenus`
- **T1** `> **Chiffre** : 73/80 exact = 91,25 % et préfixe 73/80 sur E80 (8 règles × 10 mots tenus) ; E160 138/160 (86,25 %) ; témoin mots vus 389/392 (99,23 %).`
- **T1** `> **Dispositif** : split par donnée — 49 mots vus × 8 règles × 2 casses = 784 paires (graine 0, 98/règle), 10 mots tenus exclus (fuite 0), générateur `tools/generer_consignes_couverture.py`, tests `to`
- **T1** `> **Contrôle négatif** : base q28 0/80 ; aléatoire 0/80 ; sans règle 0/70 hors identité (10/80, dont 10 `repete` recopiés) ; règle permutée 0/80 ; inversion maj/min 0/20 — contrôles pré-enregistrés ≤ `
- **T1** `> **Porte** : ✅ atteinte (91,25 % ≥ 80 % exact sur E80) ; seuils gelés avant entraînement (`work/n4-couverture/preregistrement.md`, sha256 `ac90f2991c220888b211de95cbe26ba7169c4a3ee05d27361b8a9a3caf7d`
- **T1** `"critere_porte": "exact >= 80 % sur E80 (8 règles × 10 mots tenus = 80 paires)",`
- **T1** `| corpus train | **784 paires** = 8 règles × 49 mots vus × 2 formes (minuscule et MAJUSCULE), 98 par règle, mélange `random.Random(0)` |`
- **T1** `0, Quadro RTX 5000, 1058 MiB, 16384 MiB, 4 %`
- **T1** `1, Quadro RTX 5000, 2 MiB, 16384 MiB, 0 %`
- **T1** `- **Jeu primaire `E80`** (`eval_tenus_canonique.jsonl`) : 8 règles × 10 mots tenus = **80 paires**,`
- **T1** `- **Jeu secondaire `E160`** (`eval_tenus_deux_casses.jsonl`) : 8 règles × 10 mots × 2 casses`
- **T1** `- **Témoin positif `V392`** (`eval_vus_canonique.jsonl`) : 8 règles × 49 mots vus = **392 paires**`
- **T1** `1. **Porte principale** : **exact ≥ 80 % sur `E80`** (soit ≥ 64/80), évaluation greedy 32 octets,`
- **T1** `- **base q28 non entraînée** (`work/nuit-26-11/q28.pt`) sur `E80` : exact **≤ 10 %** attendu`
- **T1** `après mélange `Random(0)`, aucun item ne garde son attendu), exact **≤ 10 %** attendu ;`
- **T1** `« Fais ceci », jamais vu ; exact **≤ 10 %** attendu sur les **70 items non identité**`
- **T1** `suivante du cycle des 8 règles, attendu d'origine inchangé ; exact **≤ 10 %** attendu ;`
- **T1** `échangés (20 items), attendu d'origine inchangé ; exact **≤ 10 %** attendu.`
- **T1** `.......F.                                                                [100%]`
- **T1** `"> **Dispositif** : split par donnée N4.11 (49 mots vus × 8 règles × 2 casses = 784 ; "`
- **T1** `"10 mots tenus × 8 règles = 80), graines `torch.manual_seed(1)` / `random.Random(0)`, "`
- **T1** `f"> **Porte (pré-enregistrée ≥ 80 % exact sur E80, ≥ 64/80)** : bras A {atteinte(a)} ; "`
- **T1** `.........                                                                [100%]`
- **T1** `graine 1 : **73/80 exact (91,25 %)** sur E80 ; porte pré-enregistrée **≥ 80 % exact (≥ 64/80)**.`
- **T1** `La porte N4.11 (≥ 80 % exact sur E80) est-elle robuste à **(A) une capacité réduite**`
- **T1** `bras A: exact 66/80 (82,50 %) · préfixe 66/80 · porte=True`
- **T1** `bras B: exact 70/80 (87,50 %) · préfixe 70/80 · porte=True`
- **T1** `> **Chiffre** : bras A (capacité 34 M, 800 pas) **66/80 exact (82,50 %)**, préfixe 66/80 ; bras B (stabilité 142 M, 1 200 pas) **70/80 exact (87,50 %)**, préfixe 70/80 ; sur E80 (80 paires) ; référenc`
- **T1** `> **Dispositif** : split par donnée N4.11 (49 mots vus × 8 règles × 2 casses = 784 ; 10 mots tenus × 8 règles = 80), graines `torch.manual_seed(1)` / `random.Random(0)`, pré-enregistrement horodaté av`
- **T1** `> **Porte (pré-enregistrée ≥ 80 % exact sur E80, ≥ 64/80)** : bras A ✅ atteinte ; bras B ✅ atteinte.`
- **T1** `> **Verdict honnête** : Les deux bras tiennent la porte pré-enregistrée (≥ 80 % exact sur E80) : capacité 34 M (800 pas) et 1 200 pas sur q28 142 M ne font pas retomber le score sous 80 % sur ce dispo`
- **T1** `Bras A: exact 66/80 (82.5 %) prefixe 66/80 porte=True`
- **T1** `Bras B: exact 70/80 (87.5 %) prefixe 70/80 porte=True`
- **T1** `verdict: Les deux bras tiennent la porte pré-enregistrée (≥ 80 % exact sur E80) : capacité 34 M (800 pas) et 1 200 pas sur q28 142 M ne font pas retomber le score sous 80 % sur ce dispositif.`
- **T1** `491:        + "- Les deux bras sont rapportés intégralement, sans déplacer le seuil de 80 % ; "`
- **T1** `+ "- Les deux bras sont rapportés intégralement, sans déplacer le seuil de 80 % ; "`
- **T1** `+ "un score proche de 80 % reste fragile.\n"`
- **T1** `121-Les deux bras tiennent la porte pré-enregistrée (≥ 80 % exact sur E80) : capacité 34 M (800 pas) et 1 200 pas sur q28 142 M ne font pas retomber le score sous 80 % sur ce dispositif.`
- **T1** `123-- **Bras A (capacité 34 M, 800 pas)** : 66/80 exact (82,50 %), préfixe 66/80 — porte atteinte.`
- **T1** `124-- **Bras B (stabilité 142 M, 1 200 pas)** : 70/80 exact (87,50 %), préfixe 70/80 — porte atteinte.`
- **T1** `125-- **Comparaison à la référence N4.11** (73/80, 91,25 %) : bras A 66/80 (écart -7 item(s), marge +2 au-dessus du seuil 64/80) ; bras B 70/80 (écart -3 item(s), marge +6 au-dessus du seuil 64/80). B`
- **T1** `126-- Les deux bras sont rapportés intégralement, sans déplacer le seuil de 80 % ; un bras sous la porte reste un négatif publié.`
- **T1** `131-- E80 = 80 paires / 10 mots tenus : la résolution est de 1,25 point par item ; un score proche de 80 % reste fragile.`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : .......F.                                                                [100%] =================================== FAILURES =================================== ________________ test_rapport_fiche_10_
- **T1** : .......F.                                                                [100%] =================================== FAILURES =================================== ________________ test_rapport_fiche_10_

