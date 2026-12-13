# Plan 40G / ring : ce qui est mesuré, les verrous, les étapes

> **Les mesures.** FPGA : `tx_stable = 1` sur 1-3.2/1-3.3/1-3.4 (`0` sur 1-3.1) ; **FPGA → NIC** :
> lumière sur **2/4** et **3/4** voies ; **NIC → FPGA** : **0/4** ; modules **`0x06`** (fibre attachée)
> côté FPGA vs **`0x0C`** (MPO/SR4) côté NIC ; **1-3.1 et 1-3.2** ont **2 modules**, **1-3.3 et 1-3.4**
> un seul.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`plan-40g-ring.json`](plan-40g-ring.json).

## 1. Les trois verrous

1. **Optique** : la fibre ne passe que **partiellement** dans un sens, **pas du tout** dans l'autre ;
2. **Topologie** : le ring exige **2 liens par carte** ; il en manque sur 1-3.3/1-3.4 ;
3. **Design** : **un seul `e40`** (QSFP1) alors qu'un nœud de ring en demande **deux**.

## 2. Le plan

1. **Réparer/nettoyer/remplacer la fibre MPO** → le lien 40G ;
2. **Câbler la boucle** : 2 liens par carte + les 2 ports de la NIC ;
3. **Ajouter un second `e40`** sur QSFP0 (bank B1R) ;
4. **Intégrer `ring_node`** entre les deux `e40` ;
5. **Mesurer** : lien, forwarding, découverte, TTL, mauvaise destination, lien coupé.

## 3. Les réserves

- La faisabilité du **second `e40`** dépend du **refclk de la bank B1R** (T7/T6 est B2R) ;
- le **ring 5 nœuds** est déjà **validé en simulation** (7/7).
