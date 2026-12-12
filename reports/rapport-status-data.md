# STATUS et DATA rendent la même valeur `0x104`

> **Le chiffre.** Le FSM lit le **STATUS** (`0x3A`) puis le **DATA** (`0x3C`) du même canal/offset :
> les deux rendent **`0x00000104`**. Statut IP `0xA5A50004`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`status-data.json`](status-data.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. La mesure

| registre | valeur |
|---|---|
| STATUS (`0x3A`) | `0x00000104` |
| DATA (`0x3C`) | `0x00000104` |

## 2. Ce que cela dit

- Les **deux registres renvoient la même valeur** : `0x104`.
- La valeur ne vient donc **pas du registre de donnée** mais du **chemin** : le STATUS du basic
  (`plock_granted`, `reg_plock`, `reg_is_phys_addr`, `reg_write_incr`) et le DATA renvoient `0x104`.
- Cela suggère que la **lecture n'atteint pas le registre DPRIO** et renvoie un **statut constant**.

## 3. Ce qui pourrait le rendre faux

- Le **STATUS et le DATA passent par la même capture** `uif_rdata`.
- `0x104` = **bit 8 + bit 2** : le bit 2 = `PLL_LOCKED` (piste), le bit 8 = un statut.
- Le FSM peut **lire trop tôt** (le DPRIO pas fini).

## 4. La suite

1. **Vérifier le timing** (attendre la fin complète).
2. **Lire le registre de statut PMA** (`0x22`) séparément.
