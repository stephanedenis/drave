# Design 2 ports : la génération passe, le fit échoue (refclk B1R + reconfig)

> **Le chiffre.** QSys à **deux instances** `alt_e40_e100` (QSFP1 + QSFP0, broches `U4/V2`) :
> **génération OK** (23 ports `_b`), **fit en échec** sur **3 erreurs** :
> 1. `HSSI PMA TX/RX Buffer not properly connected` (`DATAOUT`/`DATAIN`) pour `u_e40b` ;
> 2. **`Input port REFIQCLK0 must be connected`** (`cdr_refclk_select = ref_iqclk0`).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`deux-ports.json`](deux-ports.json).

## 1. Les deux causes

1. **Le bundle `reconfig_to/from` est requis par la PMA** : le second `e40` a besoin d'un **vrai
   contrôleur** `alt_e40_e_reco` (le mien est resté non connecté) ;
2. **La bank B1R (QSFP0) n'a pas de refclk câblé** : le board ne documente que **T7/T6** (B2R), un
   seul 644 MHz.

## 2. Le verdict

- Le design **2 ports est infaisable en l'état** sans un **second refclk** et un **second contrôleur** ;
- le design **1 port est restauré et refit** (0 erreur).

## 3. La suite

1. **Trouver le refclk B1R** (schématique de la carte) ;
2. **Ou** utiliser **2 cartes par lien** (chaque carte un port, la boucle par paires).
