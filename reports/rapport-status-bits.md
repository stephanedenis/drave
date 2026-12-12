# `SV_XR_STATUS_PLL_LOCKED_OFST = 2` — le bit 2 de `0x104` est le **PLL locked** !

> **Le chiffre.** Deux sources se recoupent : `sv_xrbasic_lif_csr.sv` (lignes 266-276) définit le
> **status word** du basic (`plock_granted`, `reg_plock`, `reg_is_phys_addr`, `reg_write_incr`) et la
> **DATA** = `reg_rwdata` ; `sv_xcvr_h.sv` (lignes 364-374) définit les bits du **statut PMA** :
> `TX_DIGITAL_RESET = 0`, `RX_DIGITAL_RESET = 1`, **`PLL_LOCKED = 2`**, `PLL_LOCKED_FLAG = 3`,
> `UNUSED = 4`. **`0x104` = bit 8 + bit 2** : le **bit 2 = PLL locked** !
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`status-bits.json`](status-bits.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/sv_xrbasic_lif_csr.sv` + `sv_xcvr_h.sv`.

## 1. Les deux mots

| mot | contenu |
|---|---|
| **STATUS** (`control`) | `plock_granted`, `reg_plock`, `reg_is_phys_addr`, `reg_write_incr` |
| **DATA** | `reg_rwdata` (registre indirect) |

## 2. Les bits du statut PMA

| bit | sens |
|---|---|
| 0 | TX_DIGITAL_RESET |
| 1 | RX_DIGITAL_RESET |
| **2** | **PLL_LOCKED** |
| 3 | PLL_LOCKED_FLAG |
| 4 | UNUSED |

## 3. Ce que cela pourrait dire

- **`0x104` = `0x0104`** : **bit 8** + **bit 2**.
- Si `0x104` est un **mot de statut PMA**, le **bit 2 = PLL locked = 1** : la PLL serait
  **verrouillée** ! Cela **contredirait `tls=0`** et serait une **piste majeure**.
- Sinon, le **bit 8 = `plock_granted`**.

## 4. Ce qui pourrait le rendre faux

- `0x104` est lu au **DATA** (`reg_rwdata`), pas au STATUS : la correspondance n'est pas directe.
- Le bit 2 pourrait être une **donnée arbitraire** du registre DPRIO.
- Il faut **relire le STATUS (control) séparément** du DATA.

## 5. La suite

1. **Lire séparément** le STATUS (`0x3A`) et le DATA (`0x3C`) et comparer.
2. **Chercher si le bit 2 = PLL locked** (registre de statut PMA).
