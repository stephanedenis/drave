# Cage QSFP1 du FPGA : un module présent, mais pas un module 40G optique

> **Le chiffre.** I2C ajouté au design (broches `AB24/AC24/AA25/AB25`, banque **3C**, 2,5 V) :
> - **QSFP0** : **aucun module** ;
> - **QSFP1** : **module présent** (identifiant **0x0D = QSFP+**), mais l'**octet de conformité
>   0x03 = 0x00** — ni **0x04** (SR4) ni **0x08** (CR4).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`module-fpga.json`](module-fpga.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Ce que cela dit

- Un **module est présent** dans QSFP1, et l'**I2C fonctionne** (`done = 1` des deux côtés) ;
- mais son **octet de conformité n'est pas un code 40G** : ce n'est **pas un module optique SR4** ;
- il **n'émet donc pas de lumière** — ce qui explique l'**OMA −40 dBm** mesurée au NIC.

## 2. La comparaison

Les modules **NIC** sont des **QSFP-40G-SR4** avec l'octet `0x03 = 0x04` (40G Ethernet). Le module du
FPGA **ne porte pas ce code**.

## 3. La suite

1. **Lire les 16 premiers octets** du module FPGA (confirmer le type) ;
2. **Ou vérifier physiquement** le module dans le cage.
