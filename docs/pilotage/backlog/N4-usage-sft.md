# N4 — Usage : SFT, service, sûreté

> **Statut** : partiel · **Priorité** : P1 · **Programme** : N · **Dépend de** : — · **Plafonné par** : N2 (la qualité du student)
> **Ligne de roadmap** : N4 · **Fiche de résultat attendue** : rapport-n4-usage.md (à créer dans `reports/`)
> **Résumé** : Rendre le natif utilisable : répondre, s'arrêter, suivre une consigne, servir sur une API.
> **Glossaire** : [SFT](../../theorie/glossaire/entrees/sft.md) · [perplexité](../../theorie/glossaire/entrees/perplexite.md) · [jeton](../../theorie/glossaire/entrees/jeton.md).

## Le besoin

Le service tourne (69 octets, 611 ms) mais le SFT mémorise : 24/24 vus, 0/4 tenus. Sans tenue à l'écart, il n'y a pas d'assistant.

**Périmètre arrêté le 2026-10-29** : la **consigne courte, sans document** (format, arrêt, refus). La restitution depuis un document lu est **R31** ; les deux partagent le même protocole de partage par document, écrit une fois.

## L'état

Génération greedy 160 octets (12 cohérents), service Python/Rust, jeton 401/200, pas d'alignement SFT.

**N4.9 (14/12)** : les consignes courtes généralisent aux **mots tenus** — **142 M q28 : 35/40** en préfixe ; **34 M pré-entraîné (`mix1024-60k`) : 27/40 (lr 1e-4) et 31/40 (lr 2e-4)** ; base 0/40 ; **40/40** sur l'échantillon vu ; **0 overlap** ; **exact 0/40** : l'arrêt n'est pas appris (pas de jeton de fin dans la cible). N4.8 (34 M `prof20k`, 0/40) : init absente, non rejouée. Les 5 échecs du 142 M sont accentués (`île` 1/4) ([fiche](../../../reports/rapport-n4-consignes-142m.md)).

## La porte

≥ 80 % des instructions tenues sur des **consignes courtes non vues, sans document** ; refus explicite ; pas de fuite.

## Contrôles négatifs

- vus/non vus ; consigne impossible ; réponse sans document
- même budget de calcul

## Prochaine action

**15/12** : terminateur `\n` — **exact 35/40** au 142 M q28 (0/40 sans), **28/40** au 34 M pré-entraîné, 40/40 vus, rejeu identique ; **règles inédites 0/20** (négatif zéro-shot) ([fiche](../../../reports/rapport-n4-9-terminateur.md)). **N4.10** (15/12) : **split par règle** — 2 règles vues (1 000 paires) → 20/20 et 98/98 exacts sur elles ; **2 règles tenues → 0/20 et 0/98** (zéro-shot) ; toutes règles 16/20, 19/20, 98/98 ([fiche](../../../reports/rapport-n4-10-split-regles.md)). Prochaine action : couvrir chaque règle à l'entraînement ou séparer règle/donnée ; puis R31.

## Voir aussi

- [Programme N](../roadmap-n-natif.md#programme-n--le-natif-drvm-drave-n0-distillation)
- [Programme R, R3](../roadmap-r-lecteur.md#r3--la-restitution)
