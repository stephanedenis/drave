# 27 h dans deux pas de raisonnement — la boucle se paie en délai, pas en jetons

> **Ligne de roadmap** : — (méthode DSH) · **Date** : 2026-11-26 ·
> **Verdict** : ✅ **27,09 h** et **43 434 jetons** de raisonnement perdus dans **2 pas longs sur 266** (8,79 h et
> 18,30 h ; un troisième, **50 min 53 s**, est signalé par l'outil) ; ✅ la même signature dans les deux —
> répétition `**the` de **89,0 %** puis **97,4 %**, délai moyen de **1 739** puis **2 610 ms**, **81 570 ms** au
> pire — et un **contrôle négatif** net : **263** pas sur 266 ne sont pas signalés, **242** durent moins d'une
> minute ; ⚠️ la cause est la **porte** `maxTokens` 256 000 + `reasoningEffort: max` **sans échéance** — ni outil
> bloqué (**368** appels, **368** résultats) ni réseau (les jetons arrivent, de plus en plus espacés).
>
> **Dispositif** : session DSH `f0a900f6-…`, modèle `deepseek-flash`, `reasoningEffort: max`, `maxTokens`
> 256 000, aucune échéance murale ; délai d'inactivité du flux **300 s**, jamais atteint puisque le flux n'est
> jamais inactif ; une seule trace (`session.v4.jsonl.zstd`), relue par [`tools/garde_boucle.py`](../tools/garde_boucle.py)
> avec les seuils durée > 300 s, répétition > 30 %, délai moyen > 2 000 ms ; délais `dt` du flux
> `reasoning-chunks`, mesurés **côté client** ; un modèle, une configuration, une session.
> **Données** : [`boucle-raisonnement.json`](boucle-raisonnement.json).

## Ce qui est mesuré

| tour · pas | début → fin | durée | jetons | jet/s | répétition | délai moyen | délai max |
|---|---|---:|---:|---:|---:|---:|---:|
| 11 · 5 | 25/11 13:05 → 21:52 | **8,79 h** | 18 189 | **0,6** | **89,0 %** | **1 739 ms** | 57 238 ms |
| 12 · 3 | 25/11 21:58 → 22:49 | 50 min 53 s | 10 494 | 3,4 | 71,5 % | 291 ms | 11 314 ms |
| 12 · 4 | 25/11 22:49 → 26/11 17:07 | **18,30 h** | 25 245 | **0,4** | **97,4 %** | **2 610 ms** | 81 570 ms |

La **répétition** est celle de l'outil : occurrences du 4-gramme le plus fréquent **sans chevauchement** × 4 /
mots. Le texte est `**the **the **the **the` : **8 099** mots `**the` sur **8 993** (90,1 %) et **8 008**
occurrences **chevauchantes** du 4-gramme (2 002 sans chevauchement) pour le pas de 13:05 ; **12 315** sur
**12 591** (97,8 %) et **12 237** occurrences chevauchantes (3 065) pour celui de 22:49. Le pas de 21:58 **sort**
de la boucle — il porte du texte et son appel d'outil, le seul des trois à produire quelque chose.

## La progression du délai

Délai moyen par dixième de jetons, dans l'ordre du flux (ms) :

| pas | 1er | 2e | 3e | 4e | 5e | 6e | 7e | 8e | 9e | 10e |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **13:05** | 11,3 | 37,3 | 201,6 | 507,3 | 949,1 | 1 455,3 | 2 334,8 | 3 238,6 | 3 566,6 | **5 080,8** |
| **22:49** | 34,6 | 185,3 | 513,7 | 961,0 | 1 589,6 | 2 351,2 | 3 087,3 | 4 435,6 | 5 724,8 | **7 217,7** |

Le délai monte de **×450** (11 ms → 5 081 ms) et **×209** (35 ms → 7 218 ms) sans se stabiliser : la boucle ne
converge pas vers un régime, elle ralentit. Le **dernier dixième** du pas de 21:58 — celui où le modèle sort de la
boucle et émet son appel d'outil — retombe à **7,3 ms** : **la lenteur suit la boucle, pas la machine**.

## Le contrôle négatif

Sur les **266** pas de raisonnement de la session, **263 ne sont pas signalés** ; **242 durent moins d'une
minute**, et les **21** qui durent plus ont une répétition de **0,3 à 6,6 %** (médiane **0,6 %**) — contre 71,5 à
97,4 % pour les trois signalés. La répétition la plus haute d'un pas propre est **14,8 %**, sur un pas de
**1,6 s** : le seuil de 30 % laisse passer le texte court et répétitif ; il n'attrape que celle qui **dure**.

L'outil applique les trois seuils à la même trace et signale **exactement** les trois pas de la table (`rc=1`) ;
les **263** autres sortent `ok` — `rc=0` quand aucun pas ne dépasse les seuils, `rc=1` ici. C'est ce contrôle qui
dit que le phénomène est **local** : trois pas, pas le régime du modèle.

## La cause de porte

`maxTokens` **256 000** (le défaut du greffon) + `reasoningEffort: max`, **sans échéance murale** : à 0,6 jeton/s,
le seul plafond de sortie vaut **~5 jours**. Ce n'était **ni un outil bloqué** — 368 appels, 368 résultats, aucun
appel sans réponse — **ni le réseau** : les jetons continuaient d'arriver, de plus en plus espacés, et un délai
d'inactivité de 300 s ne se déclenche jamais sur un flux jamais inactif. La porte n'était pas fermée : elle était
**sans fond**.

Le déclencheur immédiat est visible : le pas précédent (11 · 3) se termine sur un `tool/result` qui porte
`CUDA_ERROR_INVALID_PTX` (13:04) ; la bascule dans `**the` suit à 13:05. La trace ne permet pas d'aller plus loin
dans la cause — seulement de constater que le modèle n'en sort plus pendant 8,79 h ; il en sort au bout de
50 min 53 s (dernier dixième à 7,3 ms) et émet son appel d'outil, puis le pas suivant replonge à 22:49 pour
18,30 h.

## Ce que ça change

- **La règle des 30 min** de [`AGENTS.md`](../AGENTS.md) § 10 — « un pas de plus de 30 min sans résultat : Échap,
  `tools/garde_boucle.py`, relance étroite » — a maintenant sa mesure : **27,09 h** dans deux pas, **54 fois** le
  seuil. La règle existait ; la session ne l'a pas appliquée ; le coût de l'inaction est chiffré.
- **`tools/garde_boucle.py`** la rend exécutable : une trace se relit en une commande, `rc=1` dès qu'un pas dépasse
  300 s, 30 % de répétition ou 2 000 ms de délai moyen. C'est le signal qui manquait — mais il est **post-hoc** :
  il constate la boucle, il ne la coupe pas.
- **Le plafond `maxTokens` 32 768** du profil DSH (`~/.dsh/profiles/dsh-tui/cordis.patch.yml`) ramène le défaut du
  greffon de 256 000 à 32 768 (÷8). Il **borne le coût, pas la durée** : à 0,4–0,6 jeton/s, 32 768 jetons valent
  encore **16 à 24 h** ; la règle des 30 min et une **échéance murale** dans le brief restent les gardes.

## Ce qui pourrait la rendre fausse

- **La répétition est une heuristique de 4-grammes** : un texte légitimement répétitif — un tableau recopié, une
  liste — serait signalé ; le seuil de 30 % est haut, mais c'est un seuil (un pas propre monte à 14,8 %).
- **Les `dt` sont mesurés côté client** : un client bloqué ressemblerait à un modèle lent. **55,6 %** et **57,2 %**
  des `dt` valent 0 ms (des rafales horodatées dans la même milliseconde), et les fragments font **2,97** et
  **2,99** caractères : le « jeton » du tableau est un comptage de **fragments de texte**, pas de jetons du
  tokenizer. La **durée murale** (8,79 h, 18,30 h) ne dépend pas de ce découpage ; le débit par jeton réel est plus
  bas que 0,6/s.
- **Une seule session, un seul modèle, une seule configuration** : rien ici ne dit ce que ferait `deepseek-flash`
  avec `reasoningEffort: high`, ni un autre modèle ; le contrôle porte sur 266 pas d'une session.
- **Les deux longs messages sont tronqués par l'abandon de l'humain** (`interrupted: true`) : le débit mesuré est
  celui du **flux reçu**, pas celui du serveur ; les 8,79 h et 18,30 h sont du temps d'attente, pas une mesure du
  débit maximal du modèle.
- **Rien n'isole la cause de la lenteur** : la répétition et le délai montent ensemble, et la sortie de boucle
  ramène 7,3 ms ; c'est une corrélation forte, pas une expérience — un client qui ralentit pour d'autres raisons
  produirait la même trace.
