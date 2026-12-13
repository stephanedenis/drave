# Design 2 ports : **bloqué par l'horloge** — R5/R6 illégaux comme entrée fabric

> **Le chiffre.** 2 ports complets (deux instances `e40`, une seule instanciation `u_e40` avec les
> ports `_b`, second contrôleur `alt_e40_e_reco`, refclk `R5/R6` puis `R6/R5`) :
> - **map OK** (0 erreur) ;
> - **fit en échec** : **`Can't place node "CLK_QSFP0" -- illegal location assignment PIN_R6`**
>   (puis `PIN_R5`), et l'erreur en cascade `Can't fit design in device`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`deux-ports-3.json`](deux-ports-3.json).

## 1. Ce que cela dit

- Les broches **`R5/R6`** (`REFCLK2R` de `GXB_R1`) sont dans la base de broches du **die** mais **ne
  peuvent pas être assignées** comme **entrée d'horloge fabric** ;
- le **refclk `T7/T6`** (B2R) ne peut **pas** alimenter la bank R1 (`REFIQCLK0`) ;
- donc le **refclk de QSFP0 n'est pas utilisable** sur ce package.

## 2. Le verdict

- Le **design 2 ports est infaisable** avec le refclk disponible ;
- **le ring à 2 ports par carte est bloqué par l'horloge** ;
- le **design 1 port est restauré et refit** (0 erreur).

## 3. La suite

1. **Trouver une horloge utilisable** pour QSFP0 (schéma, IDT8NxQ001) ;
2. **Ou accepter 1 port par carte** (le ring 5 nœuds reste validé en simulation).
