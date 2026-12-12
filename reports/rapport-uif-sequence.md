# La séquence UIF est implémentée (build OK) — la lecture DATA rend 0

> **Le chiffre.** Le top pilote maintenant le `reconfig_mgmt` : **écrire `0x38` (LCH) = 0**,
> **écrire `0x3B` (OFFSET) = `0x22`**, **lire `0x3C` (DATA)**. Le build passe, la carte lit :
> statut `0xA5A50004`, **`mif_val = 0`**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`uif-sequence.json`](uif-sequence.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Le dispositif

- FSM (CLK_125M) : 6 états — LCH, attente, OFFSET, attente, DATA, capture.
- `u_rc.reconfig_mgmt_*` connecté au FSM (plus de tie).
- Valeur exposée au VIR 1 du VJTAG.

## 2. La mesure

| lecture | valeur |
|---|---|
| statut (VIR 0) | `0xA5A50004` |
| **mif_val (DATA)** | **`0x00000000`** |

## 3. Le contrôle négatif

- **Le build passe** : la séquence est synthétisée.
- **Le statut est inchangé** : la séquence n'a pas cassé le PMA.
- **La lecture rend 0** : soit l'offset/le canal/le mode n'est pas le bon, soit le `done` doit être
  attendu entre les étapes.

## 4. Ce qui pourrait le rendre faux

- **Le LCH 0** n'est peut-être pas le bon canal logique.
- **Le mode** (`READ_CH_ADD` = 0 vs `READ_PHY_CH` = 2) n'est pas encore fixé.
- **Le `done`** (statut `0x3A`) n'est pas vérifié entre les étapes.
- **L'offset `0x22`** vient du `mgmt_memory_map` (niveau Nios) et n'est peut-être pas l'offset UIF.

## 5. La suite

1. **Essayer `READ_PHY_CH`** (mode 2) et/ou le LCH 1.
2. **Vérifier le statut** (`0x3A`) entre les étapes.
3. **Balayer quelques offsets** PMA (0x00, 0x10, 0x22…) et voir si une lecture rend non-zéro.
