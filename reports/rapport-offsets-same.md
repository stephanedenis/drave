# Offsets distincts (0x00, 0x10, 0x100) → même valeur `0x104`

> **Le chiffre.** Avec `uif_ctrl = 1` (GO `0x3A = 0x6`), les offsets **`0x00`**, **`0x10`** et
> **`0x100`** rendent **exactement `0x00000104`**. La valeur lue **ne dépend pas** de l'offset.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`offsets-same.json`](offsets-same.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. La mesure

| offset | valeur |
|---|---|
| `0x00` | `0x00000104` |
| `0x10` | `0x00000104` |
| `0x100` | `0x00000104` |

## 2. Les hypothèses

- **L'offset n'est pas transmis** au contrôle (`uif_addr_offset` perdu dans le chemin).
- **Le contrôle renvoie un statut constant** (`0x104`) au lieu de la donnée du registre.
- **Le registre lu est le même** (adresse non décodée) : le PMA renvoie un registre par défaut.

## 3. Le contrôle négatif

- **Trois offsets très différents** → même valeur : ce n'est pas un registre à 0 par hasard, c'est
  un **chemin d'adresse** ou un **statut**.
- **La valeur est non nulle** (`0x104`) : le PMA répond, contrairement aux rounds précédents.
- **`0x104`** = bits 8 et 2 : peut-être un **statut** (bit 8) et un **code** (bit 2).

## 4. La suite

1. **Vérifier `uif_addr_offset`** (l'écriture `0x3B`) dans le RTL.
2. **Essayer `READ_PHY_CH`** (lire `0x39`).
3. **Décoder `0x104`**.
