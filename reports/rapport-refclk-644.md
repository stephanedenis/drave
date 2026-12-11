# Le refclk 644 MHz est vivant (LVDS) ; la 125 MHz meurt dans ce design (conflit VCCIO probable)

> **Le chiffre.** Compteurs libres sur les deux horloges : le compteur **644 MHz** (T7/T6, **LVDS**)
> donne `0x532205` puis `0x5F97DD` — il **s'incrémente** : le refclk 644,53125 MHz est **vivant**.
> Le compteur **125 MHz** (M23, SSTL-135) reste **`0`** — mais il vivait dans le design `e40ck2`
> (sans LVDS). Le banc T7/T6 + M23 a probablement un **conflit VCCIO**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`refclk-644.json`](refclk-644.json) ·
> **Design** : `FPGA-Stratix-V/work/clkq` (hors dépôt).

## 1. Le dispositif

- Design `clkq` : deux compteurs libres de 24 bits, l'un sur `CLK_QSFP` (T7/T6, **LVDS**,
  644,53125 MHz), l'autre sur `CLK_125M` (M23, **SSTL-135**), exposés dans un VJTAG (IR 3).
- La carte 1-3.1, les mêmes pins que le design e40 mais avec l'entrée 644 MHz en **LVDS** (le
  standard du design de référence), pas en 1.5-V PCML (le standard du e40).

## 2. La mesure

| VIR | horloge | valeur |
|---|---|---|
| 8 | statut | `0xA5000000` |
| 9 | **644 MHz** | **`0x00532205`** → **`0x005F97DD`** (il tourne) |
| 10 | 125 MHz | `0x00000000` → `0x00000000` (immobile) |

## 3. Le contrôle négatif

- **Le compteur 644 MHz tourne** : le refclk est **présent**. C'est un fait majeur — le `tls = 0`
  du e40 n'est donc **pas** un refclk absent.
- **Le compteur 125 MHz est immobile** alors qu'il tournait dans `e40ck2` : le même pin, le même
  design de compteur — la **différence** est l'ajout de l'entrée LVDS. Cela pointe un **conflit de
  bank VCCIO** (SSTL-135 1,35 V vs LVDS 2,5 V) plutôt qu'une horloge morte.
- **Le statut `0xA5000000`** est le marqueur attendu : la lecture VJTAG est bonne (première lecture).

## 4. Ce qui pourrait le rendre faux

- **Le conflit VCCIO** est une hypothèse : à vérifier dans le rapport de fit (`VCCIO` du banc).
- **Le 644 MHz en LVDS** : le niveau LVDS est vu par le fabric, mais le **PMA attend du PCML** :
  le refclk peut être « vivant » en LVDS et mal reçu par le PMA (le `tls = 0`).
- **La lecture VJTAG alterne** (round 28) : seule la première lecture est fiable, et les deux
  lectures du compteur 125 MHz sont immobiles — cohérent, mais à confirmer.
- **Le design `clkq`** ne contient pas l'IP 40G : le refclk vu par le fabric ne prouve pas le
  refclk vu par le PMA.

## 5. La suite

1. **Vérifier le VCCIO du banc** dans le fit, et refaire un design e40 avec `CLK_QSFP` en **LVDS**
   (au lieu de 1.5-V PCML) pour voir si `tls` passe à 1.
2. **Si `tls` reste 0** avec le bon standard : la configuration PLL/PCS est en cause.
3. **La 125 MHz** : confirmer qu'elle est vivante dans un design sans LVDS (e40ck2 le montre).
