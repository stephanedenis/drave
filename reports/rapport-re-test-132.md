# 1-3.2 : `tx_lanes_stable = 1` (contre 0 sur 1-3.1)

> **Le chiffre.** Avec le **design courant**, la carte **1-3.2** donne **`0xA5A50006`** (VIR 8), soit
> **`tx_lanes_stable = 1`**, `local_fault = 1` ; **1-3.1** donne `0xA5A50004`, soit
> **`tx_lanes_stable = 0`**. VIR 9 (`0x00E01400`) est la valeur du **bus status**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`re-test-132.json`](re-test-132.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Ce que cela dit

- Le **TX démarre sur 1-3.2** mais **pas sur 1-3.1** : c'est le **premier signe matériel** qui
  distingue les deux cartes ;
- la **carte 1-3.1** (ou son horloge) est **suspecte**.

## 2. La suite

1. **Mettre le câble sur 1-3.2** (TX stable) et mesurer le lien NIC ;
2. **Ou échanger les cartes**.
