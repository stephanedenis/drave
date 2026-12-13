# Le module du FPGA est de type **fibre attachée** (0x06) ; la NIC a des **SR4 à port MPO**

> **Le chiffre.** Lecture des octets 0x02/0x03 du module QSFP1 du FPGA : **`0xA5A50600`** →
> **connecteur `0x06` = fibre/câble optique attaché (pigtail/AOC)**, spec `0x00` (aucun code 40G
> déclaré). En face, les modules NIC : **connecteur `0x0C` = MPO**, spec `0x04` = **40GBASE-SR4**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`connecteur-fpga.json`](connecteur-fpga.json).

## 1. Ce que cela dit

- Le module du FPGA est de type **fibre attachée** (AOC/pigtail) ;
- celui de la NIC est un **module SR4 à port MPO** (fibre séparée) ;
- **un AOC à connecteur QSFP fixe ne peut pas se connecter au port MPO d'un module SR4** : les deux
  bouts ne sont **pas du même type**, donc la **chaîne optique ne peut pas être établie** telle quelle.

## 2. La suite

1. **Vérifier physiquement** ce qui est branché dans chaque cage (FPGA et NIC) : AOC **ou** module
   SR4 + fibre MPO ;
2. **Aligner les deux bouts** sur le même type.
