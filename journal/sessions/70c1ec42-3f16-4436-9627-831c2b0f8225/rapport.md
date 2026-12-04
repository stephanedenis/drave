# Session 70c1ec42 — Tu travailles dans /home/stephane/Data13

> **Journaux :** [le jour](../../2026-12-03/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `70c1ec42-3f16-4436-9627-831c2b0f8225` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-03 22:36 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 62 |
| Appels d'outils | 65 |
| Fichiers touchés | 3 |
| Commandes | 43 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu travailles dans /home/stephane/Data13TB/stephane/GitHub/Qtrinet (dépôt Drave, tout en français). Date : 2026-12-03. Règles absolues : ne commite pas ; ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/ ; n'écris que les fichiers listés ci-dessous ; ne modifie pas tools/sonde_atomes.py (importe-le, il est en lecture seule). Le GPU 0 est occupé par un autre  … [4463 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu travailles dans /home/stephane/Data13TB/stephane/GitHub/Qtrinet (dépôt Drave, tout en français). Date : 2026-12-03. R … [4743 caractères tronqués]

*65 appels d'outils.* Actions notables :

- bash — Vérifier l'état du dépôt et les fichiers concernés
- bash — Compter les lignes et vérifier GPU
- read
- bash — Localiser MAPPING dans dhatu_v14.py
- bash — Inspecter format articles et versions python
- bash — Inspecter rsn_atomes et le chemin Panini
- bash — Tester les imports et la signature V14
- bash — Vérifier les articles FR/EN et le snapshot du modèle
- bash — Tester la décomposition d'un article
- bash — Tester le chargement du modèle et les états cachés sur GPU 1
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py`
- bash — Lancer l'autotest de la sonde Qwen
- bash — Mesure complète de la sonde sur Qwen2.5-3B
- … et 45 autres

**Synthèse produite :**

1. **Fait** — les 7 dhātu V14 sont décodables linéairement de `z` de Qwen2.5-3B-Instruct : meilleur R² **+0,239** (couche 30, FR→EN, nul −0,118, p **0,001**, 1 000 permutations) ; les 14 atomes ne le sont que partiellement (meilleur **+0,110**, couche 0, EN→EN) → verdict **positif au grain grossier, partiel au grain fin**.
2. **Fichiers** — `tools/sonde_atomes_qwen.py`, `reports/sonde-atomes-3b.json` (69 Ko), `reports/rapport-sonde-atomes-3b.md` (95 lignes) ; états réanalysables dans `work/sonde-3b/` (30 `.npy`, 30×2048).
3. **Mesure** — `CUDA_VISIBLE_DEVICES=1 /home/stephane/Data13TB/stephane/gpu-env/bin/python tools/sonde_atomes_qwen.py --modele /home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1 --articles 30 --fenetre 192 --couches 0 6 12 18 24 30 36 --permutations 1000 --json reports/sonde-atomes-3b.json --sauver-etats work/sonde-3b/` → 56 enregistrements couche×lecture×cible×sonde, 47,0 s, exit 0.
4. **Contrôle négatif** — autotest importé : signal R² **+0,907** (p 0,001), bruit **−0,107** (p 0,355) ; permutation des cibles p = 0,001 ; décalage i+1 à L30 : A **−0,266** (p 0,990), B **−0,205** (p 0,906) pour les 7 dhātu, −0,179 (p 0,913) / −0,133 (p 0,619) pour les 14 atomes → au niveau du nul.
5. **Ce qui pourrait le rendre faux** — n = 30 et k = 6 ACP, 56 tests non corrigés (p plancher 0,001) ; sonde seulement linéaire ; fenêtre 192 octets coupée au dernier espace ; cible = sac lexical (contrôle de paraphrase manquant) ; Qwen Instruct n'est pas le natif.
6. **Limites** — un modèle, un corpus, un instrument (MWE désactivés), une lecture agrégée (`z`), aucune mesure de sortie ; présence linéaire ≠ usage.
7. **Prochaine action** — N6.2b : sonde non linéaire (PLS/forêt) et par token sur `work/sonde-3b/`, puis contrôle de paraphrase.
8. **Diff d'état** — ligne exacte pour `en-cours` : `- **N6.2 (3B)** : les **7 dhātu** V14 sont dans z de Qwen2.5-3B (R² +0,239, nul −0,118, p 0,001, couche 30, FR→EN) mais les **14 atomes** ne le sont que partiellement (+0,110 au mieux, couche 0) — reports/rapport-sonde-atomes-3b.md, reports/sonde-atomes-3b.json.`
9. **Commit** — aucun.
10. **Blocage** — aucun (GPU 0 non touché, `CUDA_VISIBLE_DEVICES=1` uniquement ; 30 articles, pas de repli à 24).

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py` | 1 | 7 |
| `/home/stephane/Data13TB/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-sonde-atomes-3b.md` | 3 | 2 |

### Commandes exécutées (échantillon)

- **T1** Vérifier l'état du dépôt et les fichiers concernés
- **T1** Compter les lignes et vérifier GPU
- **T1** Localiser MAPPING dans dhatu_v14.py
- **T1** Inspecter format articles et versions python
- **T1** Inspecter rsn_atomes et le chemin Panini
- **T1** Tester les imports et la signature V14
- **T1** Vérifier les articles FR/EN et le snapshot du modèle
- **T1** Tester la décomposition d'un article
- **T1** Tester le chargement du modèle et les états cachés sur GPU 1
- **T1** Lancer l'autotest de la sonde Qwen
- **T1** Mesure complète de la sonde sur Qwen2.5-3B
- **T1** Inspecter le JSON : résumé, cibles et R² par composante
- **T1** Vérifier les états sauvegardés
- **T1** Examiner les R² par atome et la variance des cibles
- **T1** Contrôle de longueur : prédit-on la cible par le seul nombre de tokens ?
- **T1** Contrôle de longueur sur les cibles et les états
- **T1** Sensibilité au nombre de composantes et à lambda
- **T1** Vérifier la variance exacte des 14 cibles
- **T1** Vérifier la syntaxe et relancer l'autotest
- **T1** Relancer la mesure complète avec la médiane et la sensibilité
- **T1** Vérifier le JSON régénéré
- **T1** Extraire les valeurs exactes pour la fiche
- **T1** Vérifier le noyau d'atomes positifs par couche
- **T1** Extraire les derniers chiffres pour la fiche
- **T1** Compter les lignes et vérifier les liens
- **T1** Compter les lignes de la fiche
- **T1** Compter et vérifier le début de la fiche
- **T1** Vérifier le signe des 4 atomes du noyau à toutes les couches
- **T1** Vérifier date, lignes et état git
- **T1** Vérifier les champs du JSON et les liens du rapport
- **T1** Corriger deux affirmations trop générales du rapport
- **T1** Vérifier les plages du nul et de la sensibilité
- **T1** Plages du nul par lecture
- **T1** Corriger les plages du nul et de la sensibilité
- **T1** Régénérer le JSON final et vérifier la sortie
- **T1** Vérification finale du JSON
- **T1** Vérifier qu'aucun fichier interdit n'a été écrit
- **T1** Vérifier les horodatages et le fichier table voisin
- **T1** Retirer le cache pyc créé par py_compile
- **T1** Corriger la borne de p du décalage et le temps final
- … et 3 autres

## 4. Mesures et résultats marquants

- **T1** `Loading weights:   0%|          | 0/434 [00:00<?, ?it/s]`
- **T1** `Loading weights:   3%|▎         | 14/434 [00:00<00:03, 139.75it/s]`
- **T1** `Loading weights:   9%|▉         | 39/434 [00:00<00:01, 202.87it/s]`
- **T1** `Loading weights:  15%|█▍        | 64/434 [00:00<00:01, 216.96it/s]`
- **T1** `Loading weights:  20%|██        | 88/434 [00:00<00:01, 217.92it/s]`
- **T1** `Loading weights:  26%|██▋       | 115/434 [00:00<00:01, 235.39it/s]`
- **T1** `Loading weights:  33%|███▎      | 143/434 [00:00<00:01, 250.01it/s]`
- **T1** `Loading weights:  39%|███▉      | 169/434 [00:00<00:01, 250.57it/s]`
- **T1** `Loading weights:  45%|████▍     | 195/434 [00:00<00:00, 246.33it/s]`
- **T1** `Loading weights:  51%|█████     | 220/434 [00:00<00:00, 240.08it/s]`
- **T1** `Loading weights:  56%|█████▋    | 245/434 [00:01<00:00, 235.97it/s]`
- **T1** `Loading weights:  64%|██████▍   | 279/434 [00:01<00:00, 259.11it/s]`
- **T1** `Loading weights:  70%|███████   | 305/434 [00:01<00:00, 242.89it/s]`
- **T1** `Loading weights:  76%|███████▌  | 330/434 [00:01<00:00, 241.58it/s]`
- **T1** `Loading weights:  82%|████████▏ | 355/434 [00:01<00:00, 238.30it/s]`
- **T1** `Loading weights:  87%|████████▋ | 379/434 [00:01<00:00, 237.37it/s]`
- **T1** `Loading weights:  93%|█████████▎| 403/434 [00:01<00:00, 237.40it/s]`
- **T1** `Loading weights:  99%|█████████▉| 429/434 [00:01<00:00, 242.58it/s]`
- **T1** `Loading weights: 100%|██████████| 434/434 [00:01<00:00, 239.92it/s]`
- **T1** `autotest · signal : R² +0.907, p 0.001 | bruit : R² -0.107, p 0.355 → ✅`
- **T1** `[sonde-3b] 14_atomes dernier_token couche 30 · A R² -0.068 p 0.177 | B R² -0.124 p 0.709`
- **T1** `[sonde-3b] 14_atomes dernier_token couche 36 · A R² -0.137 p 0.634 | B R² -0.073 p 0.166`
- **T1** `[sonde-3b] 7_dhatu   moyenne       couche  0 · A R² +0.169 p 0.001 | B R² +0.011 p 0.034`
- **T1** `[sonde-3b] 7_dhatu   moyenne       couche  6 · A R² +0.132 p 0.001 | B R² +0.151 p 0.001`
- **T1** `[sonde-3b] 7_dhatu   moyenne       couche 12 · A R² +0.207 p 0.001 | B R² +0.162 p 0.001`
- **T1** `[sonde-3b] 7_dhatu   moyenne       couche 18 · A R² +0.112 p 0.002 | B R² +0.130 p 0.002`
- **T1** `[sonde-3b] 7_dhatu   moyenne       couche 24 · A R² +0.077 p 0.006 | B R² +0.161 p 0.001`
- **T1** `[sonde-3b] 7_dhatu   moyenne       couche 30 · A R² +0.216 p 0.001 | B R² +0.239 p 0.001`
- **T1** `[sonde-3b] 7_dhatu   moyenne       couche 36 · A R² +0.142 p 0.001 | B R² +0.164 p 0.001`
- **T1** `[sonde-3b] 7_dhatu   dernier_token couche  0 · A R² -0.136 p 0.710 | B R² -0.075 p 0.416`
- **T1** `[sonde-3b] 7_dhatu   dernier_token couche  6 · A R² -0.162 p 0.858 | B R² -0.050 p 0.462`
- **T1** `[sonde-3b] 7_dhatu   dernier_token couche 12 · A R² -0.091 p 0.470 | B R² -0.091 p 0.652`
- **T1** `[sonde-3b] 7_dhatu   dernier_token couche 18 · A R² -0.146 p 0.749 | B R² -0.121 p 0.576`
- **T1** `[sonde-3b] 7_dhatu   dernier_token couche 24 · A R² -0.137 p 0.733 | B R² -0.104 p 0.413`
- **T1** `[sonde-3b] 7_dhatu   dernier_token couche 30 · A R² -0.010 p 0.076 | B R² -0.103 p 0.515`
- **T1** `[sonde-3b] 7_dhatu   dernier_token couche 36 · A R² -0.127 p 0.554 | B R² -0.095 p 0.344`
- **T1** `Autotest du banc : autotest · signal : R² +0.907, p 0.001 | bruit : R² -0.107, p 0.355 → ✅`
- **T1** `autotest ok True autotest · signal : R² +0.907, p 0.001 | bruit : R² -0.107, p 0.355 → ✅`
- **T1** `autotest True autotest · signal : R² +0.907, p 0.001 | bruit : R² -0.107, p 0.355 → ✅`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] bash: line 1: cd: too many arguments [exit code: 2]

