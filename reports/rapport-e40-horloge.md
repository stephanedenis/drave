# Le compteur du e40 tourne : l'horloge 125 MHz est confirmée vivante dans l'IP

> **Le chiffre.** Dans le design `e40ck` (IP `alt_e40` P1 + compteur libre de 24 bits sur
> `CLK_125M`), le compteur donne **`0x5558E4` → `0x5A73B0` → `0x5F3B38` → `0x661812`** : il
> **s'incrémente**. L'horloge 125 MHz (M23) est **vivante**, y compris dans le design 40G.
> Le statut e40 lit `0xA5A50004` (`local_fault=1`, `tx_lanes_stable=0`).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`e40-horloge.json`](e40-horloge.json) ·
> **Design** : `FPGA-Stratix-V/work/e40ck` (hors dépôt).

## 1. Le dispositif

- Design `e40ck` : l'IP `alt_e40_e100` (P1, QSFP1/B2R, refclk T7/T6), le contrôleur de
  reconfiguration, et un **compteur libre de 24 bits sur `CLK_125M`** exposé dans le VJTAG.
- VJTAG : VIR 0 = le statut direct (`0xA5A5…`), VIR 1 = le compteur (`drscan 5 9`).
- Partenaire : la carte 1-3.2 en P0 (`p0_eq`).

## 2. La mesure

| lecture | valeur |
|---|---|
| compteur 1 | `0x005558E4` |
| compteur 2 | `0x005A73B0` |
| compteur 3 | `0x005F3B38` |
| compteur 4 | `0x00661812` |
| statut (VIR 0) | `0xA5A50004` |

Le compteur **augmente** à chaque lecture : la `CLK_125M` tourne dans le design e40.

## 3. Le contrôle négatif et l'explication du round 19

- **Le compteur s'incrémente** alors que le statut e40 (`0xA5A50004`) est lu correctement : deux
  chemins indépendants confirment que le VJTAG et l'horloge fonctionnent.
- **Le dbg du round 19** (`e40rg`) était au **`vj_ir` 7**, mais le VJTAG du e40 a
  `sld_ir_width(2)` : `vj_ir` fait **2 bits** (0-3), la valeur 7 est **inatteignable**. La lecture
  `drscan 5 15` tombait sur `rc_rd[2]` = **0** — d'où le « compteur mort ».
- **Corroboration** : la correction du round 24 (compteur de l'`idtw2` qui tourne) est confirmée
  dans le design 40G lui-même.

## 4. Ce que le statut dit (et ce qu'il ne dit pas)

- `local_fault = 1` : la PCS signale une faute locale ; `tx_lanes_stable = 0` : les lanes TX ne
  sont pas stables. C'est **nouveau** par rapport aux rounds 5-9 (`tx_lanes_stable = 1`).
- Cela peut venir du **partenaire** (la 1-3.2 en P0 `p0_eq`), du **refclk** ou de la PCS — à
  investiguer.
- Le statut ne dit rien du NIC (côté Hauru) ni de la configuration MAC/PCS (la carte des registres
  130 reste hors de portée du pont 7 bits).

## 5. La suite

1. **Relancer le lien** avec le partenaire P0 et relire le statut (tls, lf, ld).
2. **Investiquer `tx_lanes_stable = 0`** : le P0 partenaire émet-il ? le refclk T7/T6 est-il
   verrouillé ? la PCS sort-elle de reset ?
3. **Le NIC** : `phys_state Disabled` — les lectures root (`ethtool -m`, `dmesg`) restent la
   seule vérification possible.
