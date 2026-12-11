# Trois standards IO, même résultat : `tls = 0` — le refclk n'est pas le problème de niveau

> **Le chiffre.** Trois designs e40 identiques, seuls les **standards IO du refclk** changent :
> **1.5-V PCML**, **2.5-V PCML**, **LVDS** — et les trois lisent le **même statut
> `0xA5A50004`** (`tls = 0`, `lf = 1`, `ld = 0`). Le standard IO est **définitivement éliminé**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`refclk-standards.json`](refclk-standards.json) ·
> **Designs** : `FPGA-Stratix-V/work/e40{ck2,p25,lv}` (hors dépôt).

## 1. Le dispositif

- `e40ck2` : `CLK_QSFP` en **1.5-V PCML** ;
- `e40p25` : le même en **2.5-V PCML** ;
- `e40lv` : le même en **LVDS** (le standard du design de référence).
- Tous : IP `alt_e40` P1, `PHY_CONFIG = 1`, `PHY_REFCLK = 1` (le 40G 644,53125 MHz, vérifié dans
  le `fileset.tcl` : `phy_refclk == 1` → `10312.5`).

## 2. La mesure

| design | standard | statut |
|---|---|---|
| `e40ck2` | 1.5-V PCML | `0xA5A50004` |
| `e40p25` | 2.5-V PCML | `0xA5A50004` |
| `e40lv` | LVDS | `0xA5A50004` |

## 3. Le contrôle négatif

- **Le refclk est vivant** (compteur LVDS sur T7/T6 : `0x532205` → `0x5F97DD`) : ce n'est pas
  l'absence d'horloge.
- **La configuration du refclk est correcte** : `PHY_REFCLK = 1` correspond bien au 40G
  644,53125 MHz (le `fileset.tcl` le confirme).
- **Trois standards, un seul résultat** : ce n'est pas un problème de niveau électrique côté
  contrainte — le PMA ne verrouille pas pour une autre raison.

## 4. Ce qui pourrait le rendre faux

- **Le chemin du refclk vers le PMA** : même si le fabric le voit (LVDS), le PMA peut ne pas le
  recevoir (AC-coupling, VCCR, buffer dédié) — c'est la piste matérielle.
- **La calibration du PMA** : le `ADDR_CALIBRATION_PDN` et l'état de calibration du transceiver
  ne sont pas vérifiés.
- **La configuration PLL/PCS** du IP (diviseurs de refclk) : `PHY_REFCLK = 1` est cohérent, mais
  d'autres paramètres (data rate, PLL) pourraient être en cause.
- **Le matériel** : les deux cartes donnent `tls = 0` ; un défaut commun (oscillateur, REFCLK,
  alimentation) reste possible.

## 5. La suite

1. **Calibration PMA** via le reconfig (`ADDR_CALIBRATION_PDN`, l'état de calibration).
2. **Schéma de la carte** : AC-coupling du refclk, VCCR, niveau de l'oscillateur.
3. **Configuration PLL** du Qsys : les diviseurs du refclk, le data rate.
