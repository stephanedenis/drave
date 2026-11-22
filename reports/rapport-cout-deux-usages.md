# Le coût des deux usages de DeepSeek — l'agent coûte 1 005× le professeur

> **Le chiffre.** Sur **54 jours** de traces : **DSH (l'agent) 149,03 $** ; **professeur 0,148 $** —
> **1 005×**. **60 %** du coût de l'agent est au **plein tarif** (**89,35 $**) et **74 %** tombent
> dans la fenêtre pleine (**19:30 → 11:30**). **56 %** de la facture est de la **lecture de cache** :
> ce sont les **sessions longues** qui coûtent, pas les tokens de sortie. Borne haute, sans la
> remise du week-end : **169,41 $**.

> **Ligne de roadmap** : **N** (la distillation) et **R** (le tagger) — le coût qui contraint les
> tâches est celui de **l'agent qui les pilote**, pas celui du professeur qu'elles appellent.

## 1. La confusion

Le récit de la nuit du 21 au 22/11 conclut :

> « **Aucun appel API** : tout a été local (GPU + CPU), conformément au mode nuit. »
> — [`rapport-nuit-21-22.md`](rapport-nuit-21-22.md), ligne 61

C'est vrai pour le **professeur**, faux pour **DSH**. La mesure de cette nuit-là : **0,512 $** et
**335 messages d'agent** — peu, parce que c'était un week-end remisé, mais pas zéro. La confusion
est dans le mot « API » : le dépôt n'en comptait qu'un usage.

| usage | ce qui est facturé | où on le lit |
|---|---|---|
| **DSH (l'agent)** | chaque `assistant/message` de la session, modèle `deepseek-flash` | `journal/sessions/*/session*.jsonl.zstd` |
| **professeur** | chaque appel de `tools/llm/` (tagger, distillation, juges) | `data/deepseek/enseignant*.jsonl` ; fiches des lots |

Le plan tarifaire ([`plans-tarif.md`](../docs/pilotage/plans-tarif.md)) ne parlait que du second.
Le premier est **1 000× plus gros** : optimiser le professeur, c'est régler la monnaie pendant que
la maison brûle.

## 2. Le dispositif

- **Source** : **240 traces** de session (`journal/sessions/`), arrêtées au 22/11 09:52 —
  **58 153 messages** d'agent, **19 511 709 305 tokens** (19,38 Md de cache hit, 70,5 M de miss,
  59,4 M de sortie).
- **Prix** : `deepseek-flash` du **2026-11-13**, en $ par million de tokens, remisé / plein :
  **cache hit 0,003 / 0,006 · miss 0,15 / 0,30 · sortie 0,60 / 1,20** ([tarifs](https://api-docs.deepseek.com/quick_start/pricing), repris de [`rapport-tagger-lot`](rapport-tagger-lot.md) § 6).
- **Fenêtre** : remisée **11:30 → 19:30 America/Toronto**, pleine le reste ; **week-end remisé
  toute la journée** (la règle du dépôt, à confirmer). Chaque message est pricé à **son** heure,
  heure d'été comprise.
- **Professeur** : **1 890 appels**, **403 823 tokens** dans les journaux ; ils n'ont pas d'heure,
  donc pricés **remisé** (les runs documentés le sont). Les lots du tagger ne sont pas dans ces
  journaux : **+0,0405 $** documentés ([612](rapport-tagger-612.md), [X3](rapport-tagger-lot.md)).
- **Outil** : [`tools/cout_api.py`](../tools/cout_api.py) — `--json`, `--depuis`, `--nuit`,
  `--seuil`, `--sans-weekend-remise`, `--autotest`. Inventaire : [`cout-api.json`](cout-api.json).

## 3. Les chiffres

| | DSH (l'agent) | professeur | total |
|---|---:|---:|---:|
| messages / appels | **58 153** | **1 890** | — |
| tokens | **19 511 709 305** | **403 823** | — |
| coût | **149,03 $** | **0,148 $** | **149,18 $** |
| part | **99,9 %** | **0,1 %** | 100 % |

**La décomposition du coût de l'agent** (prix par type, fenêtre réelle) :

| type de token | tokens | coût | part |
|---|---:|---:|---:|
| lecture de cache (hit) | 19 381 820 287 | **83,73 $** | **56,2 %** |
| sortie | 59 386 181 | **50,26 $** | **33,7 %** |
| entrée miss | 70 502 837 | **15,03 $** | **10,1 %** |

**La fenêtre** : remisé **59,68 $** (40,0 %) · plein **89,35 $** (60,0 %) · nuit **109,73 $**
(73,6 %, dont **89,35 $** de plein). Le plein et la nuit se recouvrent : **tout le plein est dans
la fenêtre 19:30 → 11:30**.

**Les sessions** : les **5 plus coûteuses** font **64,86 $ (43,5 %)** — toutes de **plus de 3 000
messages** :

| session | coût | messages | durée |
|---|---:|---:|---|
| [`bbd6969f`](../journal/sessions/bbd6969f-0f70-42b2-8951-64d1f2f36d2e/rapport.md) — « Continue avec REPRISE.md » | 24,41 $ | 9 161 | 28/09 → 07/10 |
| [`e181ce02`](../journal/sessions/e181ce02-cd50-488a-a6be-e84b79d40dcc/rapport.md) — documentation et Pensée | 12,13 $ | 4 340 | 31/10 → 22/11 |
| [`d629d7d7`](../journal/sessions/d629d7d7-e122-4596-8757-f4264a2b15cf/rapport.md) — « Continue the work » | 10,25 $ | 3 473 | 19/10 → 25/10 |
| [`f0969e87`](../journal/sessions/f0969e87-af0c-43b1-93cf-f278d9c90846/rapport.md) — jeux symboliques | 10,21 $ | 3 223 | 25/10 → 29/10 |
| [`d31b3d9b`](../journal/sessions/d31b3d9b-58e4-4d34-85fa-381b6f6a6a76/rapport.md) — « Où en est-on » | 7,86 $ | 3 226 | 08/10 → 11/10 |

**Les jours** : 02/11 **16,40 $** (4 620 messages), 02/10 8,69 $, 27/10 8,09 $, 29/10 7,21 $,
05/11 6,61 $. **La semaine du 15 au 22/11** : **14,39 $**, dont **7,52 $** au plein tarif (52 %)
et **11,86 $** dans la fenêtre pleine (82 %).

**Les nuits** (19:30 → 11:30, étiquetées par le matin) :

| nuit | coût | dont plein | messages |
|---|---:|---:|---:|
| 15 → 16/11 | **4,066 $** | **3,164 $** | 2 345 |
| 16 → 17/11 | 0,300 $ | 0,300 $ | 93 |
| 17 → 18/11 | **2,124 $** | **2,124 $** | 586 |
| 18 → 19/11 | 0,718 $ | 0,718 $ | 221 |
| 19 → 20/11 | 0,973 $ | 0,973 $ | 248 |
| 20 → 21/11 | 0,508 $ | 0,239 $ | 242 |
| 21 → 22/11 | 0,512 $ | 0,000 $ | 335 |

Les nuits chères sont les **nuits de semaine** (15→16, 17→18) ; les nuits du week-end sont
remisées. Les heures les plus chères : **09 h 11,06 $**, **22 h 10,57 $**, **10 h 10,37 $**,
**21 h 9,94 $**, **23 h 8,96 $** — les deux bords de la fenêtre pleine.

**Le coût unitaire** : un message d'agent coûte en moyenne **0,00256 $** ; un appel de professeur
**0,0000784 $** — **33× moins par appel**, et **1 005× moins au total**.

## 4. Le contrôle négatif

1. **L'autotest des prix** (`--autotest`) : 1 M de chaque type = **0,753 $** remisé et **1,506 $**
   plein ; les bornes **11:30** (remisée) et **19:30** (pleine) ; le **samedi 22 h** remisé ; zéro
   token = zéro dollar.
2. **Le recalcul indépendant** : la session `00221850` (450 messages, 257 208 miss, 417 078
   sortie, 147 096 576 hit, **tous entre 11:35 et 16:29**, donc remisés) donne **0,730118 $** à la
   main et **0,730118 $** par l'outil — identiques au micro-dollar.
3. **La borne haute** : `--sans-weekend-remise` donne **169,41 $** au lieu de 149,03 $ — le
   résultat est encadré, pas ponctuel.
4. **Ce qui aurait dû échouer** : un total à zéro pour le professeur rendrait le ratio infini ;
   c'est le ratio mesuré (1 005×) qui est le résultat, pas une affirmation.

## 5. Ce qui pourrait le rendre faux

- **Le prix change.** Les dollars sont ceux du `deepseek-flash` au **2026-11-13** ; les **tokens**
  sont l'invariant (19,51 Md). Un changement de tarif déplace la facture, pas la structure.
- **La remise du week-end** est une règle du dépôt, non revérifiée sur la page officielle : sans
  elle, **169,41 $** (et non 149,03 $).
- **Les traces s'arrêtent au 22/11 09:52** : les derniers tours de la session en cours et tout
  travail non archivé manquent — c'est une borne basse, pas un total de fin de mois.
- **Le professeur est sous-compté** : les journaux n'ont pas d'heure, les lots du tagger n'y sont
  pas, et un prompt rejoué peut y apparaître deux fois. Son ordre de grandeur (0,15-0,19 $) est
  robuste ; son chiffre exact ne l'est pas.
- **L'`usage` du harnais** est pris tel quel : `inputTokens` = miss, `cacheReadTokens` = hit,
  `totalTokens` = la somme (vérifié sur les 58 153 messages). Si le harnais changeait de
  convention, les dollars changeraient.
- **Un coût n'est pas une facture** : c'est une **estimation** au tarif public, pas le relevé du
  compte.

## 6. L'optimisation

Les leviers sont dans l'ordre du poids mesuré :

1. **Déplacer le travail lourd de l'agent vers 11:30 → 19:30.** Le plein coûte **89,35 $** ;
   le déplacer à la remisée le divise par deux : **−44,67 $ (−30 %)**. Les heures à viser sont
   **19-23 h** (≈44,9 $) et **08-11 h** (≈36,1 $). Le travail **local** (GPU, tests, docs) reste
   en pleine : il ne paie pas de tokens.
2. **Raccourcir les sessions.** La lecture de cache est **56,2 %** de la facture et les 5 sessions
   les plus longues **43,5 %**. Une session neuve repart de `en-cours` (1 350 mots) au lieu de
   relire un contexte de 3 000 à 9 000 messages. **Projection** (à vérifier) : diviser le contexte
   moyen par deux économiserait ≈**41,9 $ (−28 %)**. La clôture des cinq mandats (`d916d591`) est
   déjà ce levier : elle a fermé les sessions longues, pas seulement des plans.
3. **La nuit = scripts locaux, agent au minimum.** La nuit 15 → 16 a consommé **2 345 messages**
   pour **4,07 $** ; une nuit de scripts (≈100 messages) coûterait ≈**0,17 $**. Cible : **< 1 $**
   de plein par nuit active (les nuits de semaine sont à 0,2-3,2 $, moyenne **1,07 $**).
4. **Le professeur** : **0,15 $**, soit **0,1 %**. On garde le lot en remisée et le cache ; on
   n'y investit **pas** d'ingénierie. C'était pourtant le seul usage que le plan tarifaire
   optimisait.

**La règle qui en sort** : deux compteurs, deux budgets. Avant une tâche :
`python3 tools/cout_api.py --depuis AAAA-MM-JJ --seuil N` ; après, le même avec le coût réel. La
nuit, le seuil est petit et l'agent lance des scripts, il n'explore pas.

## 7. Prochaine action

**Appliquer la règle sur les 7 prochaines nuits** : mesurer `--seuil-nuit 1`, viser **< 1 $ de plein par
nuit active** et **< 30 %** de la facture au plein tarif (contre 60 %), puis re-mesurer. Si la
cible tient, la règle entre dans le plan et la passe ; sinon, le levier est la **longueur des
sessions**, pas le prix.

## 8. Rejouer

```bash
python3 tools/cout_api.py                      # le tableau complet
python3 tools/cout_api.py --autotest           # les prix et les bornes
python3 tools/cout_api.py --depuis 2026-11-15  # la semaine
python3 tools/cout_api.py --seuil-nuit 1       # la garde de la dernière nuit
python3 tools/cout_api.py --json reports/cout-api.json
```
