# Le mode raw donne `0x108` (pas `0x104`) — la valeur suit `uif_ctrl`

> **Le chiffre.** Avec `uif_ctrl = 1` (GO `0x3A = 0x6`) la lecture donne **`0x104`** ; avec
> `uif_ctrl = 2` (raw access, GO `0x3A = 0xA`) elle donne **`0x108`**. La valeur **suit donc
> `uif_ctrl`** : c'est le **mot de statut de l'UIF**, pas la donnée PMA.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`raw-mode.json`](raw-mode.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. La mesure

| `uif_ctrl` | GO | valeur lue |
|---|---|---|
| 1 (manual) | `0x6` | `0x104` |
| **2 (raw)** | **`0xA`** | **`0x108`** |

## 2. Ce que cela dit

- **La valeur change avec `uif_ctrl`** (`0x104` → `0x108`) : elle **reflète le registre de contrôle**,
  pas la donnée PMA.
- `0x104`/`0x108` = `0x100` (`status_reg`, bit 8) + `uif_ctrl` décalé.
- **La lecture DATA ne renvoie jamais `uif_readdata`** dans nos tests : soit le mode n'est pas READ au
  moment de la lecture, soit `uif_readdata` est saturé par le statut.

## 3. La suite

1. **Corriger la position de `uif_ctrl_rd`** dans le STATUT.
2. **Lire le DATA dans un cycle où le mode est READ et `busy = 0`.**
