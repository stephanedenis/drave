# Câblage corrigé : `p6p2` reçoit maintenant **4 voies sur 4**

> **Le chiffre.** Après la correction du câblage optique :
> - **`p6p2`** : **4/4 voies** allumées — ch1 **−4,74 dBm** (fort), ch2 −22,84, ch3 −22,60, ch4 −18,76 ;
> - **`p6p1`** : 3/4 — ch2 éteinte (−40 dBm) ;
> - **FPGA 1-3.3** : `0xA5A501E6` → `tx_stable = 1`, `local_fault = 1`, **`deskewed = 0`** ;
> - **NIC** : `carrier 0` sur les deux ports, `Link detected: no`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`cablage-corrige.json`](cablage-corrige.json).

## 1. Ce que cela dit

- **La lumière passe maintenant dans les deux sens** (au moins sur `p6p2`) ;
- mais le **PCS ne s'aligne pas** (`deskewed = 0`) et la NIC n'a pas de carrier ;
- reste à vérifier **l'ordre des voies** et la **validité du flux TX**.

## 2. La suite

1. **Tester l'ordre des voies** (reversal) ;
2. **Vérifier le flux TX** 40GBASE-R.
