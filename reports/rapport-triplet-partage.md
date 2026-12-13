# 2 ports : **deux blocages fondamentaux** — refclk HSSI et triplet partagé

> **Les deux erreurs du fitter** :
> 1. **`Reference clock: CLK_QSFP0 ... is not a legal HSSI reference clock pin location`** — **N7 est
>    une `DIFFIO` ordinaire**, pas un **refclk HSSI** ;
> 2. **`Channel TX0[3](n) is assigned to PIN_L3, channel TX[0](n) is assigned to PIN_J3, however
>    channels with different reconfiguration controllers cannot be placed in the same channel
>    triplet`** — **les canaux QSFP0 et QSFP1 sont dans le MÊME triplet**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`triplet-partage.json`](triplet-partage.json).

## 1. Ce que cela dit

- **Les deux ports 40G de la carte partagent un triplet de transceiver** : l'IP `alt_e40` (un
  contrôleur par instance) **ne peut pas** les driver ;
- **N7 n'est pas un refclk HSSI** : le refclk de QSFP0 **n'est pas disponible** ;
- il faudrait une **IP unique à deux canaux** (ou un partage de reconfig que l'IP ne propose pas).

## 2. Le verdict

- Le **design 2 ports est infaisable** sur cette carte avec l'IP `alt_e40` ;
- **le ring à 2 ports par carte est bloqué par le silicium/la carte** ;
- le **design 1 port est restauré et refit** (0 erreur).

## 3. La suite

1. **Acter 1 port par carte** (le ring 5 nœuds reste **validé en simulation** 7/7) ;
2. **Ou étudier une IP unique multi-canaux** (le 100G a 10 voies et un seul contrôleur).
