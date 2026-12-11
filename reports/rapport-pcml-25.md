# Le 2.5-V PCML ne change rien : `tls = 0` persiste

> **Le chiffre.** Le design `e40p25` (refclk `CLK_QSFP` en **2.5-V PCML** au lieu de 1.5-V) lit le
> même statut **`0xA5A50004`** : `tx_lanes_stable = 0`, `local_fault = 1`, `lanes_deskewed = 0`.
> Le changement de standard IO ne débloque pas la PLL TX.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`pcml-25.json`](pcml-25.json) ·
> **Design** : `FPGA-Stratix-V/work/e40p25` (hors dépôt).

## 1. Le dispositif

- `e40p25` = `e40ck2` (IP `alt_e40` P1 + compteur + VJTAG IR 3) avec `CLK_QSFP` en **2.5-V PCML**.
- Lecture du statut (première lecture, VIR 8) et du compteur (VIR 9).

## 2. La mesure

| lecture | valeur |
|---|---|
| statut | **`0xA5A50004`** |
| compteur | `0xA5A50004` (alternance VJTAG, pas le compteur) |

## 3. Le contrôle négatif

- **Le statut est identique** au design 1.5-V PCML (`0xA5A50004`) : le standard IO n'est pas la
  variable qui débloque la PLL.
- **Le refclk est vivant** en LVDS (round 30, compteur `0x532205` → `0x5F97DD`) : le problème n'est
  pas l'absence d'horloge.
- **Le MIF confirme** `PLL locked = 0` (round 29) : deux chemins, le même verdict.

## 4. Ce qui pourrait le rendre faux

- **Le vrai standard** est peut-être **LVDS** (celui du design de référence), pas un PCML.
- **La carte** : l'oscillateur `CLK_QSFP_OSC` est peut-être AC-couplé vers un REFCLK qui attend un
  niveau précis ; le schéma n'est pas disponible.
- **La configuration PLL/PCS** du e40 (diviseur de refclk, data rate) peut être en cause.
- **Le reset PMA** : si `pma_arst` était mal libéré, la PLL ne verrouillerait pas — mais l'horloge
  125 MHz (compteur) tourne et le reset en dépend.

## 5. La suite

1. **Essayer `CLK_QSFP` en LVDS** sur le e40 (le standard du design de référence) — avec le risque
   de conflit VCCIO avec la 125 MHz.
2. **Le schéma de la carte** : AC-coupling du refclk, VCCR des REFCLK.
3. **La configuration PLL/PCS** du e40 : vérifier les paramètres de refclk (diviseur) dans le Qsys.
