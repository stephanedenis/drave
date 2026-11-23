# Les plans de travail par fenêtre tarifaire — quatre usages, et le local

> **Le principe.** DeepSeek applique un **tarif réduit** pendant la fenêtre **UTC 16:30 → 00:30**
> (la Chine 00:30 → 08:30), et un tarif plein le reste du temps. Pour le Canada (EST, UTC−5),
> la fenêtre remisée tombe **11:30 → 19:30** — c'est-à-dire **l'après-midi de travail** ; la
> fenêtre pleine couvre **19:30 → 11:30** (la nuit et le matin).
>
> **Quatre usages, quatre coûts.** L'**agent local** (`llama.cpp` sur un GPU dédié) ne paie pas de
> tokens : il consomme le GPU et le kWh — c'est le mode de la nuit. L'**agent DSH**
> (`deepseek-flash`) et le **professeur** (`tools/llm/` : tagger, distillation, juges) paient
> l'API ; **Copilot** (BYOK) est le troisième usage DeepSeek. Ils se mesurent séparément (`tools/cout_api.py`) et s'optimisent séparément : l'agent
> par la **durée de session** et la **fenêtre**, le professeur par le **lot** et le **cache**.
> Les fiches [`rapport-cout-deux-usages`](../../reports/rapport-cout-deux-usages.md), [`rapport-deepseek-v41`](../../reports/rapport-deepseek-v41.md) et
> [`rapport-agent-local-qwen3`](../../reports/rapport-agent-local-qwen3.md) portent les chiffres.
>
> **La règle.** Le **travail API lourd** va dans la fenêtre remisée ; la fenêtre pleine garde
> **le local** (GPU, tests, docs, agent local) **et l'agent DSH au minimum** (scripts, décisions
> courtes) ; deux files par chantier, et **la nuit n'est jamais « zéro API » par convention**.
>
> | usage | qui | paie | fenêtre |
> |---|---|---|---|
> | **agent local** | `llama.cpp`, GPU0 | **kWh** | les deux, priorité basse |
> | **agent DSH** | `deepseek-flash` | tokens | remisée de préférence |
> | **professeur** | `tools/llm/` | tokens | remisée |
| **Copilot** | BYOK DeepSeek | tokens | remisée |

## 1. Les deux fenêtres (heure du Canada, EST)

| fenêtre | heures (EST) | heures (Chine) | tarif | ce qu'on y fait |
|---|---|---|---|---|
| **remisée** | **11:30 → 19:30** | 00:30 → 08:30 | **−50 %** (chat) / **−75 %** (raisonneur) | **tout le travail API** : l'agent DSH, le tagger, la distillation, les sorties |
| **pleine** | **19:30 → 11:30** | 08:30 → 00:30 | plein | **le local** : GPU/CPU, **agent local**, bancs, tests, docs ; l'agent DSH au minimum |

**Les week-ends** : DeepSeek applique le tarif réduit **toute la journée** les samedis et dimanches
(la mesure de la presse, à revérifier sur la page officielle). **La règle locale** : le samedi et
le dimanche, la fenêtre remisée couvre **toute la journée** — on y place les gros lots d'API.

## 2. Les plans par chantier

| chantier | la fenêtre remisée (l'API) | la fenêtre pleine (le local) |
|---|---|---|
| **B / B13 — le produit** | le **tagger** sur les textes réels (`--tagger`), les sorties du modèle pour la distillation, les exemples de la doc | les **tests**, le CLI, le schéma, la doc, la porte produit |
| **R — le lecteur** | le tagger sur le gold 612, les mesures de PPL par API | les mesures locales (le gold, le parseur), les conventions |
| **N — le natif** | la **distillation** (l'API → le natif), les données d'instruction, les paires | l'**entraînement GPU** (le 100 M, le 30 k), le banc de génération, le cache KV |
| **A — le moteur** | *(rien : local uniquement)* | les kernels GPU, le FPGA, la dispersion, les mesures |
| **S — les structures** | *(rien : local)* | le générateur, la page, les verdicts |
| **D — les données** | l'OCR ou l'étiquetage **si** l'API est le meilleur chemin (à mesurer) | le corpus, le nettoyage, le dédoublonnage |
| **L — le bloc langue** | *(rien : local)* | les règles, les tests, le lexique |

**Les trois chantiers qui gagnent le plus à la fenêtre remisée** : **N** (la distillation est
gourmande en tokens), **R** (le tagger), **B13** (les sorties de modèle). Les autres sont
**locaux par nature** — mais **l'agent qui les pilote ne l'est pas** : c'est lui qui paie la
fenêtre, et c'est lui qu'on déplace ou qu'on raccourcit.

## 3. Le cycle : préparer en remisée, exécuter en local

| quand | ce qu'on fait | ce que ça coûte |
|---|---|---|
| **11:30 → 19:30** (remisée) | **penser et écrire** : le plan de la nuit, les scripts, les commandes exactes, les résultats attendus, le contrôle négatif, le budget, l'heure d'arrêt ; les lots API (tagger, distillation) | des tokens, **moitié prix** |
| **19:30 → 11:30** (pleine) | **exécuter** : les runs GPU/CPU, **l'agent local**, les tests, l'OCR, les docs, par les scripts préparés ; l'agent **lance, vérifie, note** — il n'explore pas | le GPU/CPU local ; quelques tours d'agent |
| **11:30** (remisée) | **lire et décider** : les résultats de la nuit sont analysés au début de la remisée, pas à 08:00 | des tokens, moitié prix |

**La préparation est le contrat de la nuit.** Avant 19:30, il faut :

1. l'**objectif** et le résultat attendu, **chiffré** ;
2. les **scripts** et les **commandes exactes**, testés sur un échantillon (le *dry-run*) ;
3. ce qui peut **échouer**, le code de sortie et la conduite (relancer, arrêter, écrire) ;
4. le **contrôle négatif** ;
5. le **budget** de la nuit (`python3 tools/cout_api.py --seuil-nuit`) ;
6. l'**heure d'arrêt** et ce qui doit être écrit au réveil.

**Sans cette préparation, la nuit n'est pas un run : c'est une session d'agent au plein tarif.**

**La journée type** — les mêmes heures, vues comme une file :

| heure (EST) | fenêtre | la file |
|---|---|---|
| 08:00 → 11:30 | **pleine** | le local : le GPU (l'entraînement), les tests, les docs, les portes ; l'agent **déjà préparé** |
| **11:30 → 19:30** | **remisée** | **l'API et la préparation** : le tagger, la distillation, les scripts de la nuit ; le local en parallèle (le GPU) |
| 19:30 → 08:00 | **pleine** | le local : les longs runs GPU, les passes, le rangement ; **l'agent au minimum** (les scripts, pas l'exploration) |

**La file « jamais en attente »** : chaque chantier a **deux files** — une **API** (pour la
fenêtre remisée) et une **locale** (pour la pleine). Si la fenêtre bascule et que la file API est
vide, on prend la locale ; si la locale est vide, on prend l'API (mais seulement en remisée).

## 4. Ce qui est déjà en place

- Le **tagger** (`--tagger`) : il appelle l'API ; c'est la tâche API de référence.
- L'**entraînement GPU** (`entrainer_native --amp --device cuda`) : le local de référence.
- Les **bancs** (génération, grammaticalité, PPL) : locaux.
- Le **cache** du client DeepSeek (`data/deepseek/cache/`) : il évite de payer deux fois le même
  texte — un appel déjà fait en remisée reste gratuit en pleine.
- Le **compteur** `tools/cout_api.py` : il sépare **DSH**, le **professeur** et le **local**
  (0 $), prix chaque tour API à sa fenêtre, et sort le coût par jour, par nuit et par session
  (`--seuil` pour une garde).
- L'**agent local** ([`tools/agent-local/`](../../tools/agent-local/)) : `serve.sh` (modèles,
  `stop` pour la préemption), `banc.py`, `check.sh`, `cordis.local.yml` ; le garde-fou lit son
  allowlist.

## 5. Les limites

- **Les heures exactes** : la fenêtre remisée est celle de la **documentation officielle**
  DeepSeek ; elle peut changer — **la vérifier** avant un gros lot (la page `api-docs.deepseek.com`,
  la section « pricing »).
- **Le week-end** : la mesure de presse (le 17/11) est à confirmer sur la page officielle.
- **La qualité** : un lot d'API en remisée n'est pas plus mauvais ; c'est le **même** modèle.
- **Les tâches locales ne paient pas** : elles consomment le GPU/CPU de la machine — le vrai
  coût, c'est le temps (et l'électricité), pas les tokens. **Mais l'agent qui les pilote paie** :
  une nuit « locale » avec 2 000 messages d'agent n'est pas une nuit gratuite.
- **La remise du week-end** est une règle du dépôt, à confirmer sur la page officielle ; sans
  elle, la facture de l'agent est plus haute (la fiche donne les deux bornes).
- **L'agent local** ne paie pas de tokens mais consomme le GPU et le kWh (chauffage en hiver) ;
  la préemption d'un run Drave est **manuelle** (`serve.sh stop`) pour l'instant.
- **Une nuit non préparée paie le plein tarif** : l'agent qui cherche, teste et relance à 2 h du
  matin fait exactement ce que la préparation devait lui éviter. La checklist ci-dessus n'est pas
  une formalité, c'est le levier.
