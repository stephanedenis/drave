# Les connecteurs de la carte : **J5 = JTAG**, **J3/CN1 = USB interne/externe**, **U75 = aiguillage**

> **Le chiffre.** Relevé du [BOM communautaire](https://raw.githubusercontent.com/ruurdk/storey-peak/main/BOM.md)
> et de la [fiche X930613 du projet ND-120](https://retrocorelabs.github.io/nd-120/Verilog/fpga/azure-x930613/index.html) :
>
> | repère | fonction |
> |---|---|
> | **J5** | **JTAG** (header) |
> | **J3** | **USB interne** |
> | **CN1** | **USB externe** |
> | **J4** | PCIe x16 (2 × x8 bifurqués) |
> | **JP1** | jumpers (usage non documenté) |
> | **XCVR1/XCVR2** | cages QSFP+ 40G (I2C `0x50`) |
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`connecteurs-carte.json`](connecteurs-carte.json).

## 1. L'aiguillage USB — la piste pour les 2 cartes muettes

Le **FT232H (U3)** n'est pas directement sur le USB-B : il passe par un **TI TS3USB221 (U75)**,
**mux/demux USB 2.0 1:2** qui **choisit entre `J3` (interne) et `CN1` (externe)**.

**Conséquence** : si l'aiguillage est positionné sur **`CN1`**, le FT232H **n'apparaît pas** sur le
`J3` interne — la carte est **invisible sur le bus USB du rig**, donc **aucun TAP JTAG**. C'est
exactement le symptôme des cartes **1-3.2** et **1-3.3**.

## 2. Le header J5

La carte a bien un **header JTAG `J5`** — donc un **programmateur JTAG externe** peut y être branché,
**sans passer par l'USB**. C'est l'échappatoire si le FT232H ou le USB-B est défaillant.

## 3. La suite

1. **Vérifier `JP1`** et la position de l'**aiguillage `U75`** sur les 2 cartes muettes ;
2. **Ou** brancher un **programmateur JTAG externe sur `J5`**.
