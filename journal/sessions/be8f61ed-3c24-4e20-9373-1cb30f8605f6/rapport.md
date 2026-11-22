# Session be8f61ed — Ternary-Bonsai-2-27B comme candidat pour Drave

> **Journaux :** [le jour](../../2026-11-22/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `be8f61ed-3c24-4e20-9373-1cb30f8605f6` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-22 09:43 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 31 |
| Appels d'outils | 38 |
| Fichiers touchés | 0 |
| Commandes | 29 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf est-il un bon candidat à utiliser pour Drave sur cette machine

## 2. Déroulé, étape par étape

### Tour 1 — https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf est-il un bon candidat à utiliser pour Drave sur cette machine

*38 appels d'outils.* Actions notables :

- bash — Inspecter les ressources matérielles
- web_fetch
- bash — Lister le dépôt et les outils LLM
- read
- bash — Inspecter le garde-fou GPU et les binaires llama
- bash — Chercher les mentions de modèles locaux
- bash — Lister modèles locaux et lire la porte ressources
- bash — Lire le lecteur GGUF maison
- bash — Vérifier version llama.cpp et chaîne CUDA
- bash — Télécharger l'en-tête du GGUF Q2_0
- bash — Parser l'en-tête GGUF avec le lecteur Drave
- bash — Vérifier les périphériques CUDA et le support Hadamard
- bash — Lire les rapports 30B et débits mesurés
- bash — Sonder le support d'architectures du binaire
- … et 19 autres

**Synthèse produite :**

⏵ Vérification que la VRAM est libérée

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Inspecter les ressources matérielles
- **T1** Lister le dépôt et les outils LLM
- **T1** Inspecter le garde-fou GPU et les binaires llama
- **T1** Chercher les mentions de modèles locaux
- **T1** Lister modèles locaux et lire la porte ressources
- **T1** Lire le lecteur GGUF maison
- **T1** Vérifier version llama.cpp et chaîne CUDA
- **T1** Télécharger l'en-tête du GGUF Q2_0
- **T1** Parser l'en-tête GGUF avec le lecteur Drave
- **T1** Vérifier les périphériques CUDA et le support Hadamard
- **T1** Lire les rapports 30B et débits mesurés
- **T1** Sonder le support d'architectures du binaire
- **T1** Localiser les bibliothèques llama/ggml
- **T1** Vérifier version et support du code source llama.cpp local
- **T1** Dater l'arrivée du support hadamard/Q2_0
- **T1** Télécharger le GGUF Q2_0 en fond
- **T1** Lire le réglage local mesuré
- **T1** Chercher le noyau Hadamard CUDA
- **T1** Tracer le hint Hadamard dans les backends
- **T1** Lire le noyau FWHT CUDA
- **T1** Lire le repli quand FWHT n'est pas disponible
- **T1** Vérifier le support 1024 côté CPU et le graphe
- **T1** Lire la construction du graphe Hadamard
- **T1** Confirmer le repli dense et le support qwen35 du binaire
- **T1** Vérifier la taille téléchargée
- **T1** Générer 48 jetons pour vérifier la cohérence
- **T1** Voir l'occupation GPU et CPU du processus
- **T1** Arrêter le processus et libérer la VRAM
- **T1** Vérifier la libération de la VRAM

## 4. Mesures et résultats marquants

- **T1** `CPU(s) scaling MHz:                      51%`
- **T1** `| 33%   28C    P8             16W /  180W |       1MiB /  16384MiB |      0%      Default |`
- **T1** `| 33%   26C    P8              8W /  230W |       1MiB /  16384MiB |      0%      Default |`
- **T1** `/dev/nvme1n1p2  828G  123G  705G  15% /home`
- **T1** `7690c5f9 README — LE PALIER 1 DANS LA VITRINE : LE 34 M ÉCRIT 67 % DE MOTS RÉELS, LE 100 M 75 %, LE 100 M SUR 3,4 Go 85 % — LA DONNÉE EST LE LEVIER, PAS LA TAILLE (30× MOINS DE JETONS VUS)`
- **T1** `quantifié Q8_0 (507 Mo, 494 M de poids) tourne en **mode listes d'événements** sur le`
- **T1** `généré  : 38 tokens en 3.86 s  (9.85 tok/s)`
- **T1** `18:généré  : 38 tokens en 3.86 s  (9.85 tok/s)`
- **T1** `81:| **Débit de génération** | **10,5 tok/s** (int16) · 10,6 (int8) · **11,4 en dense** |`
- **T1** `97:soit 7,6 tok/s. **Le moteur d'événements est 38 % plus rapide que numpy+BLAS** — sans`
- **T1** `116:(8,5 tok/s) parce que sa boucle de produit scalaire était limitée par une chaîne`
- **T1** `118:11,4 tok/s. La comparaison ci-dessus est celle de deux implémentations soignées.*`
- **T1** `234:14,8 tok/s le moteur d'événements est maintenant **plus rapide que le noyau dense`
- **T1** `235:int8** (11,4 tok/s) sur la même machine.`
- **T1** `250:| Débit | 10,33 tok/s | 11,78 tok/s | +14 % |`
- **T1** `> 180,7 G événements — les trois modes empruntent donc bien des chemins`
- **T1** `126:3. Le gain de bout en bout est **×1,39** (28,3 → 39,2 tok/s) pour **+26 % de`
- **T1** `this NVLink pair (+54% on the 14B, +61% on Muse Glimmer), MoE wants -sm layer`
- **T1** `(+74% on Qwen3-30B-A3B), because expert routing already crosses the GPUs and`
- **T1** `cost about 18 % of prompt processing in tensor mode. It is now installed`
- **T1** `only. `-fa on` is still worth about 8 % prompt and 4 % generation over `-fa off`.`
- **T1** `| Codestral-22B | 5.2953 | kvarn4 | **0.001350** | 1.114 % | 98.41 % |`
- **T1** `| | | kvarn4 + tail 1024 | **0.001023** | 0.999 % | 98.62 % |`
- **T1** `| | | kvarn3 | 0.003439 | 1.762 % | 97.66 % |`
- **T1** `| | | kvarn3 + tail 1024 | 0.001611 | 1.283 % | 98.21 % |`
- **T1** `| | | kvarn2 | 0.016730 | 3.932 % | 94.81 % |`
- **T1** `| | | kvarn2 + tail 1024 | 0.007574 | 2.821 % | 96.63 % |`
- **T1** `| Qwen2.5-Coder-32B | 6.8171 | kvarn4 | 0.008304 | 2.699 % | 96.34 % |`
- **T1** `| | | kvarn4 + tail 1024 | 0.001203 | 1.082 % | 98.61 % |`
- **T1** `| | | kvarn3 | 0.011541 | 2.945 % | 95.87 % |`
- **T1** `| | | kvarn3 + tail 1024 | 0.001713 | 1.209 % | 98.41 % |`
- **T1** `| DeepSeek-R1-Distill-14B | 6.1787 | kvarn4 | 0.004297 | 1.947 % | 97.08 % |`
- **T1** `| | | kvarn4 + tail 1024 | 0.003533 | 1.783 % | 97.52 % |`
- **T1** `| | | kvarn3 | 0.008306 | 2.735 % | 96.34 % |`
- **T1** `| | | kvarn3 + tail 1024 | 0.005086 | 2.161 % | 96.98 % |`
- **T1** `| | | kvarn2 | 0.048065 | 6.503 % | 90.89 % |`
- **T1** `| Qwen2.5-VL-7B | 8.0991 | kvarn4 | 0.005571 | 1.937 % | 96.96 % |`
- **T1** `| | | kvarn4 + tail 1024 | 0.003981 | 1.730 % | 96.86 % |`
- **T1** `| | | kvarn3 | 0.011422 | 2.972 % | 95.29 % |`
- **T1** `| | | kvarn3 + tail 1024 | 0.005645 | 2.213 % | 96.67 % |`
- **T1** `| | | kvarn2 | 0.167363 | 11.773 % | 84.01 % |`
- **T1** `| | | kvarn2 + tail 1024 | 0.051440 | 6.597 % | 91.40 % |`
- **T1** `port 8000: a mean KLD of 0.00135 with 98.4 % top-p agreement is well inside`
- **T1** `- **kvarn2 is where it breaks.** On Qwen2.5-VL-7B a mean KLD of 0.167 and 16 %`
- **T1** `at 64-69 ms, with probabilities from 0.87 to 1.00. The endpoint also fills`
- **T1** `Decode loses 22 % by 16K, prefill loses 47 %. Prefill is what agentic turns`
- **T1** `Drafting is a repair for CPU offload, not a general speedup: ×3.2 when the`
- **T1** `weights do not fit, −18 % when they do. Check the pairing before trusting it —`
- **T1** `| `-cmoe --no-mmap` | 10.4 | **34** | prefill +42 % |`
- **T1** `| `-cmoe --no-mmap` + EAGLE3 | **12.9** | 33 | draft accepted 594/915 = 65 % |`
- **T1** `EAGLE3 is genuinely useful here (65 % acceptance, +24 % over the no-mmap`
- **T1** `DDR4-2133 at roughly 76 % efficiency.`
- **T1** `79 % of DDR4-2133's theoretical rate, which is what a healthy STREAM-style read`
- **T1** `**+47 % decode for one wrapper command**, and the single-socket row confirms why:`
- **T1** `The interleave gain itself reproduces (+42 %, 18.5 against 13.0), so the`
- **T1** `| `llama-server` small model + `/v1/decision` | 48-90 ms |`
- **T1** `| `/v1/decision`, first call | 279 ms (pays the prefill of instructions and field catalogue) |`
- **T1** `| `/v1/decision`, warm | **46-50 ms**, correct tool at p = 0.99-1.00 |`
- **T1** ``agent-kit/README-routage.md`), where it measured 95.8 % sensitivity on a 7B`
- **T1** `against 62.5 % on a 1.5B, so the larger model is the one to keep resident;`
- **T1** `| Qwen2.5-14B | dense | 38.6 | **59.6** | tensor, +54 % |`
- **T1** `| Qwen3-30B-A3B | MoE | **108.1** | 62.2 | layer, +74 % |`
- **T1** `| Muse Glimmer 30B | dense | 19.1 | **30.8** | tensor, +61 % |`
- **T1** `[still running after 60000ms; moved to background job bash-26]`
- **T1** `0, 7614 MiB, 0 %`
- **T1** `1, 122 MiB, 0 %`

