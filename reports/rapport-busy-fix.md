# DÉBLOCAGE TOTAL : le bit busy est le **bit 8** — le PMA rend enfin `0x2840` !

> **Le chiffre.** En corrigeant l'attente du **busy** (bit **8** du STATUS, et non le bit 6), la lecture
> DATA passe de **`0x104`** à **`0x00002840`** pour les offsets `0x00`, `0x08`, `0x10`. **C'est la
> vraie donnée du PMA !**
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`busy-fix.json`](busy-fix.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. La cause

Dans `user_reconfig_readdata <= {{22{1'b0}}, status_reg, {4{1'b0}}, uif_ctrl_rd, {2{1'b0}}}`, le
`status_reg` est aux **bits 9:8** : le **bit 8 = `uif_busy`**. Mon FSM testait le **bit 6** (mauvais) :
il lisait DATA alors que `uif_busy = 1`, donc la condition `!uif_busy` était fausse et `readdata`
gardait le **statut `0x104`**.

## 2. La mesure

| offset | avant (busy bit 6) | après (busy bit 8) |
|---|---|---|
| `0x00` | `0x104` | **`0x2840`** |
| `0x08` | `0x104` | **`0x2840`** |
| `0x10` | `0x104` | **`0x2840`** |

## 3. Ce que cela dit

- **La vraie donnée du PMA est enfin lue** : `0x2840` (bits 13, 11, 6 — à décoder).
- Les **3 offsets rendent la même valeur** : l'offset n'est peut-être pas encore pris en compte.
- Le **4e offset** n'est pas exposé.

## 4. La suite

1. **Décoder `0x2840`**.
2. **Faire varier l'offset** pour vérifier que la valeur change.
