# DÉCOUVERTE : `RECONFIG_USER_OFFSET_WIDTH = 5` — l'offset UIF est sur 5 bits !

> **Le chiffre.** `alt_xreconf_uif.sv` (lignes 24-27) : **`RECONFIG_USER_CTRL_WIDTH = 2`**,
> `RECONFIG_USER_MODE_WIDTH = 3`, **`RECONFIG_USER_OFFSET_WIDTH = 5`**. L'offset
> `uif_addr_offset` est donc sur **5 bits (0-31)** — les offsets `0x22` (34), `0x258`, `0x300`,
> `0x4B0` sont **tronqués** (0x02, 0x18, 0x00, 0x10).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`offset-width.json`](offset-width.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xreconf_uif.sv`.

## 1. Les paramètres

| paramètre | largeur |
|---|---|
| `RECONFIG_USER_CTRL_WIDTH` | 2 |
| `RECONFIG_USER_MODE_WIDTH` | 3 |
| **`RECONFIG_USER_OFFSET_WIDTH`** | **5** |

## 2. La conséquence

- L'offset UIF est sur **5 bits (0-31)** : le PMA ne reçoit **jamais** l'offset `0x22` complet.
- Les offsets testés (`0x22`, `0x258`, `0x300`, `0x4B0`) étaient **tronqués**.
- **Voilà pourquoi `0x104` ne changeait pas** : les offsets testés ne correspondaient pas aux
  5 bits réels.

## 3. La suite

1. **Tester des offsets `0x00`, `0x08`, `0x10`, `0x1F`** (5 bits).
2. **Vérifier si la valeur change.**
