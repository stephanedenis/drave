# Statut UIF 0 (done) après le GO — mais DATA toujours 0

> **Le chiffre.** Séquence complète : LCH=0 → OFFSET=`0x22` → **GO (`0x3A=0x2`)** → lecture du
> statut (`0x3A`) → attente `done` (bit 8 = 0) → lecture DATA (`0x3C`). Le **statut UIF lu est 0**
> (`uif_busy` = 0, done), mais **`mif_val = 0`**. Statut IP `0xA5A50004`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`uif-done.json`](uif-done.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. La mesure

| lecture | valeur |
|---|---|
| statut IP | `0xA5A50004` |
| statut UIF (`0x3A`) | `0x00000000` (busy=0, done) |
| DATA (`0x3C`) | `0x00000000` |

## 2. Ce que cela dit

- L'**opération se termine** (busy = 0) **sans erreur visible**, mais **ne rend pas de donnée**.
- L'**offset `0x22`** est probablement **hors de l'espace du canal** (ou le canal 0 n'est pas le PMA).
- Le PMA peut **ne rien fournir** tant que la calibration/le refclk n'est pas prêt.

## 3. Les pistes restantes

- **`READ_PHY_CH`** : lire `0x39` pour le canal physique.
- **D'autres canaux/offsets** : balayer.
- **La table des offsets PMA** dans le RTL (`sv_xcvr_reconfig_basic`, `sv_xrbasic_l2p_addr`).
- **L'erreur** `uif_illegal_offset_error` n'est pas lue (le statut 0 peut la masquer).

## 4. La suite

1. **Lire l'erreur** (les bits d'erreur du statut).
2. **Essayer `READ_PHY_CH`**.
3. **Chercher la table des offsets** dans le RTL.
