# Bases PMA et table L2P : l'offset `0x22` est une adresse valide du canal 0

> **Le chiffre.** `sv_xcvr_h.sv` : **`RECONFIG_PMA_CH0_BASE = 0x000`**, **`CH1 = 0x258`**,
> **`CH2 = 0x4B0`**. `sv_xrbasic_l2p_rom.sv` : `w_lch=5`, `w_pif=5`, `w_pch=3`, `w_word=2`,
> `l2p_bits=8`. Sans mapping explicite (`""`), chaque canal logique mappe vers le canal physique
> `i/4` (interface 0), les autres valant `-1`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`l2p.json`](l2p.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/`.

## 1. Les bases

| canal physique | base |
|---|---|
| 0 | `0x000` |
| 1 | `0x258` |
| 2 | `0x4B0` |

## 2. Ce que cela dit

- Le **canal logique 0** mappe vers le **canal physique 0** (base `0x000`) → l'offset `0x22` est une
  **adresse physique valide** du PMA (`0x000 + 0x22 = 0x22`).
- Si la lecture rend **0**, ce n'est donc **pas** un problème d'adresse : c'est que le **registre PMA
  `0x22` vaut 0** ou que le **PMA ne répond pas encore** (calibration/refclk).

## 3. Le contrôle négatif

- **Les bases sont explicites** dans `sv_xcvr_h.sv` : la cartographie n'est pas supposée.
- **Le mapping par défaut** est dans le RTL : le canal logique 0 → le canal physique 0.
- **L'offset `0x22`** tombe bien dans la plage `0x000`-`0x257` du canal 0.

## 4. Ce qui pourrait le rendre faux

- **Le registre PMA `0x22`** peut légitimement valoir 0.
- **La calibration** peut ne pas être terminée.
- **Le mapping explicite** (si le Qsys en fournit un) peut différer du défaut.

## 5. La suite

1. **Lire un registre PMA** dont la valeur est connue non nulle.
2. **Lire le bit d'erreur** (7) juste après le GO.
3. **Vérifier la calibration** (le statut du contrôleur).
