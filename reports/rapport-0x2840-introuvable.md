# `0x2840` introuvable dans le RTL (valeur interne du PMA)

> **Le chiffre.** `grep 0x2840` / `28_40` dans `~/fpga-work/e40/reco/alt_e40_e_reco/*.sv` :
> **aucune occurrence**. La valeur **`0x2840`** lue au DATA du PMA ne correspond à **aucun masque
> documenté localement**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`0x2840-introuvable.json`](0x2840-introuvable.json).

## 1. Ce que cela dit

- C'est une **valeur interne du PMA** (registre DPRIO ou statut non documenté) ;
- le **décodage local est terminé** ;
- le PMA est un **bloc hard IP** (RTL non disponible).

## 2. La suite

1. **Documenter via la doc DPRIO externe** ;
2. **Ou conclure** (blocage matériel).
