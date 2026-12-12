# Quatre registres PMA (0x22, 0x61, 0x63, 0x64) rendent tous 0

> **Le chiffre.** Le FSM exécute la séquence complète (LCH 0, OFFSET, GO `0x3A=0x2`, lecture du
> statut, attente `done`, lecture DATA) pour **`0x22`** (PLL locked), **`0x61`** (loopback),
> **`0x63`** (signal detect) et **`0x64`** (lock to data) : **tous rendent `0`**. Statut IP
> `0xA5A50004`. Build OK.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`pma-4reg.json`](pma-4reg.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. La mesure

| registre | valeur |
|---|---|
| `0x22` (PLL locked) | `0x00000000` |
| `0x61` (loopback) | `0x00000000` |
| `0x63` (signal detect) | `0x00000000` |
| `0x64` (lock to data) | `0x00000000` |

## 2. Ce que cela dit

- L'**UIF termine** (`busy` = 0, pas d'erreur) mais **`uif_readdata` reste 0** pour **tous** les
  offsets : ce n'est ni l'adresse ni le protocole (GO/done), c'est le **chemin de données**.
- Trois hypothèses : le contrôle **ne renvoie pas la donnée lue** ; le **PMA ne répond pas**
  (calibration/refclk) ; le chemin `uif_readdata` (`ctrl_rdata`/`basic_readdata`) n'est pas celui
  attendu.

## 3. Le contrôle négatif

- **Quatre offsets différents** (PMA variés) → tous 0 : ce n'est pas un registre à 0 par hasard.
- **Le statut est sans erreur** : l'opération est acceptée, mais sans donnée.
- **Le build passe** : le chemin est synthétisé.

## 4. Ce qui pourrait le rendre faux

- **Le 4e registre** (`0x64`) n'est pas exposé au VJTAG.
- **Le bit d'erreur** (7) n'est pas lu en continu.
- **Le mode** `READ_CH_ADD` est peut-être insuffisant.
- **`uif_readdata`** vient du contrôle (`ctrl_rdata`/`basic_readdata`) : le chemin n'est pas tracé.

## 5. La suite

1. **Tracer `uif_readdata`** (contrôle → mif_ctrl → uif).
2. **Lire le bit d'erreur** juste après le GO.
3. **Vérifier la calibration** du PMA.
