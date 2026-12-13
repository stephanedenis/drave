# 2 ports, essai 2 : le refclk R5/R6 **fonctionne** ; il manque le contrôleur de reconfig

> **Le chiffre.** Deux instances `e40`, refclk du second sur **R5/R6** (`REFCLK2R`, bank **GXB_R1**),
> broches QSFP0 `U4/V2` :
> - **l'erreur `Input port REFIQCLK0 must be connected` a disparu** → **R5/R6 est un refclk valide**
>   pour la bank R1 ;
> - **fit en échec restant** : `HSSI PMA TX/RX Buffer DATAOUT/DATAIN not properly connected` pour
>   `u_e40b`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`deux-ports-2.json`](deux-ports-2.json).

## 1. La cause restante

Le bundle **`reconfig_to/from`** doit être connecté à un **vrai contrôleur** `alt_e40_e_reco` : la PMA
l'utilise pour **connecter ses buffers**. Le second était laissé à `560'd0`.

## 2. Le verdict

- Le **refclk de QSFP0 fonctionne** (`R5/R6`) ;
- il manque un **second contrôleur de reconfig** ;
- le design **1 port est restauré et refit** (0 erreur).

## 3. La suite

1. **Instancier un second `alt_e40_e_reco`** pour `u_e40b` (mgmt en tie-off) ;
2. **Rebuild** et mesurer le verrouillage de la PLL du second port.
