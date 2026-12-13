# Reprogrammation des 2 cartes joignables : 1-3.4 saine, 1-3.1 TX arrêté

> **Le chiffre.** Seuls **2 adaptateurs JTAG** sur 4 sont présents (`1-3.1`, `1-3.4`) ; après
> **reprogrammation** avec le design courant :
> - **1-3.4** : `0xA5A501E6` → `tx_stable = 1`, `local_fault = 1`, **module dans les deux cages** ✅ ;
> - **1-3.1** : `0xA5A501E4` → **`tx_stable = 0`**, `local_fault = 1`, deux modules.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`reprogrammation-jtag.json`](reprogrammation-jtag.json).

## 1. Une lecture n'est valide qu'après programmation

La lecture précédente **`0xA5A501E0`** sur ces deux cartes était celle de **l'ancien design** (cartes non
reprogrammées) : une lecture n'est **valide qu'après programmation** du design courant.

## 2. Ce que cela dit

- **1-3.4 est saine** : bon candidat pour le lien ;
- **1-3.1 a le TX arrêté** (`tx_stable = 0`), de façon **reproductible** ;
- **1-3.2 et 1-3.3** restent **injoignables** (JTAG débranchés).

## 3. La suite

1. **Rebrancher les JTAG 1-3.2/1-3.3** ;
2. **Tester le lien avec 1-3.4**.
