# N4 — Usage : SFT, service, sûreté

> **Statut** : partiel · **Priorité** : P1 · **Programme** : N · **Dépend de** : — · **Plafonné par** : N2 (la qualité du student)
> **Ligne de roadmap** : N4 · **Fiches de résultat** : [`N4.9`](../../../reports/rapport-n4-9-regles-analogues.md) · [`N4.10`](../../../reports/rapport-n4-10-split-regles.md) · [`N4.11`](../../../reports/rapport-n4-11-couverture-regles.md) · [`N4.12`](../../../reports/rapport-n4-12-robustesse.md) · [`N4.13`](../../../reports/rapport-n4-13-diacritiques.md) · [`N4.14`](../../../reports/rapport-n4-14-seed2.md) · [`N4.15`](../../../reports/rapport-n4-15-multiseed.md)
> **Résumé** : Rendre le natif utilisable : répondre, s'arrêter, suivre une consigne, servir sur une API.
> **Glossaire** : [SFT](../../theorie/glossaire/entrees/sft.md) · [perplexité](../../theorie/glossaire/entrees/perplexite.md) · [jeton](../../theorie/glossaire/entrees/jeton.md).

## Le besoin

Le service tourne (69 octets, 611 ms) mais le SFT mémorise : 24/24 vus, 0/4 tenus. Sans tenue à l'écart, il n'y a pas d'assistant.

**Périmètre arrêté le 2026-10-29** : la **consigne courte, sans document** (format, arrêt, refus). La restitution depuis un document lu est **R31** ; les deux partagent le même protocole de partage par document, écrit une fois.

## L'état

Génération greedy 160 octets (12 cohérents), service Python/Rust, jeton 401/200, pas d'alignement SFT.

**N4.9 (14/12)** : les consignes courtes généralisent aux **mots tenus** — **142 M q28 : 35/40** en préfixe ; **34 M pré-entraîné (`mix1024-60k`) : 27/40 (lr 1e-4) et 31/40 (lr 2e-4)** ; base 0/40 ; **40/40** sur l'échantillon vu ; **0 overlap** ; **exact 0/40** : l'arrêt n'est pas appris (pas de jeton de fin dans la cible). N4.8 (34 M `prof20k`, 0/40) : init absente, non rejouée. Les 5 échecs du 142 M sont accentués (`île` 1/4) ([fiche](../../../reports/rapport-n4-consignes-142m.md)).

**N4.11 (18/12)** : split **par donnée** (8 règles couvertes au train, 10 mots tenus exclus) : **73/80 exact (91,25 %)** sur E80, E160 138/160 (86,25 %), témoin vus 389/392 (99,23 %) ; contrôles négatifs : base 0/80, aléatoire 0/80, sans règle 0/70 hors identité (10/80 = 10 `repete` recopiés), règle permutée 0/80, inversion casse 0/20 ; **porte ≥80 % exact atteinte sur ce split** ; limites : 1 seed/lr/800 pas, 80 paires, 7/7 échecs sur mots accentués, **règle inédite zéro-shot 0/98** (N4.10) ([fiche](../../../reports/rapport-n4-11-couverture-regles.md)). **N4.12 (18/12) — robustesse** : contrôle capacité **34 M** 800 pas **66/80 exact (82,50 %)** ; stabilité **142 M à 1 200 pas** **70/80 exact (87,50 %)** ; base q28 et base 34 M **0/80** ; les deux bras tiennent la porte ≥80 % ([fiche](../../../reports/rapport-n4-12-robustesse.md)). **N4.13 (18/12) — diacritiques** : ajout de 30 mots accentués (hors vus/tenus, fuite 0) au corpus N4.11 : **78/80 exact (97,50 %)** sur E80 (vs 73/80), E160 153/160 ; base 0/80 ; restent 2 échecs sur `île` (`î` absent des 30 mots) ([fiche](../../../reports/rapport-n4-13-diacritiques.md)). **N4.14 (18/12) — second seed** : seed=2 sur le corpus N4.13 : **73/80 exact (91,25 %)** sur E80, E160 146/160 ; porte ≥80 % tenue (écart 5 items vs seed 1 : 78/80) ([fiche](../../../reports/rapport-n4-14-seed2.md)). **N4.15 (18/12) — multi-seed 5 seeds** : E80 moyenne **75,00/80 (93,75 %)** ± 2,55 (min 72, max 78) ; E160 146,60/160 ± 4,22 ; base 0/80, fuite 0, déterminisme OK ([fiche](../../../reports/rapport-n4-15-multiseed.md)).

## La porte

≥ 80 % des instructions tenues sur des **consignes courtes non vues, sans document** ; refus explicite ; pas de fuite.

## Contrôles négatifs

- vus/non vus ; consigne impossible ; réponse sans document
- même budget de calcul

## Prochaine action

Prochaine action : **R31** (restitution) ou autre corpus ; N4.11–15 ont mesuré la couverture par donnée (**73/80**), la robustesse (34 M 66/80, 1 200 pas 70/80, 5 seeds 75,00 ± 2,55) et les diacritiques (**78/80**, `î` en échec) ; **N4.16** (30 mots accentués incluant `î`) : **76/80** (E160 154/160), **négatif nommé** vs 78/80 (baisse de 2, pré-enregistré) ; **N4.17 multi-seed N4.16** : 5 seeds 76 / 60 / 73 / 75 / 77 → moyenne **72,20/80 ± 6,98** (min 60), **négatif nommé** (seed 2 < 64/80), E160 148,00 ± 11,94, base 0/80, fuite 0 ([fiche](../../../reports/rapport-n4-17-multiseed.md)) ; **N4.18 variante 1354 paires** (+3 formes/mot) : **72/80** E80, 152/160 E160, **négatif nommé** vs N4.16 (76/80) et N4.13 (78/80), base 0/80, fuite 0 ([fiche](../../../reports/rapport-n4-18-variante-1354.md)) ; ne pas lire comme un transfert de règle inédite (zéro-shot 0/98).

## Voir aussi

- [Programme N](../roadmap-n-natif.md#programme-n--le-natif-drvm-drave-n0-distillation)
- [Programme R, R3](../roadmap-r-lecteur.md#r3--la-restitution)
