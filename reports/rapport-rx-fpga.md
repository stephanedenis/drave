# La direction **NIC → FPGA** est morte : le module du FPGA ne reçoit rien

> **Le chiffre.** Lecture I2C des 8 octets de puissance reçue (offset `0x2A`) du module QSFP1 du
> FPGA : **`0x00000000`** — **aucune lumière sur les 4 voies**. En face, le module NIC reçoit sur
> **2/4** (`p6p1`) et **3/4** (`p6p2`) des voies.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`rx-fpga.json`](rx-fpga.json).

## 1. Ce que cela dit

- **FPGA → NIC** : fonctionne **partiellement** (2–3 voies sur 4) ;
- **NIC → FPGA** : **mort** (0 voie) ;
- la NIC rapporte un **TX power `-inf`** malgré un biais de 7 mA, et son port est
  **`phys_state: Disabled`**.

## 2. Les deux causes probables

1. **Le port NIC est désactivé** → il n'émet pas (lasers coupés) ;
2. **la fibre est cassée/unidirectionnelle** dans ce sens.

## 3. La suite

1. **Débloquer le port NIC** (`phys_state: Disabled`) ;
2. **Nettoyer/reconnecter** la fibre dans le sens NIC → FPGA.
