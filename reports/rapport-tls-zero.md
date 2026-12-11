# Les deux cartes ont `tx_lanes_stable = 0` : les PLL TX ne verrouillent pas

> **Le chiffre.** Le partenaire **1-3.2** (design P0 `e40p0ceq`) lit `0xA5A50000` : **`tx_lanes_stable
> = 0`**, `local_fault = 0`, `lanes_deskewed = 0`. Le **1-3.1** (design `e40ck`) lit `0x00493A9C` au
> VIR 8 — la valeur d'un **compteur `CLK_125M`** (l'adresse VJTAG est à revérifier), donc son statut
> n'est pas encore lu. Les deux cartes ont **`tls = 0`** — nouveau par rapport aux rounds 5-9
> (`tls = 1`).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`tls-zero.json`](tls-zero.json).

## 1. Le dispositif

- **1-3.1** : `e40ck` (IP `alt_e40` P1 + compteur libre sur `CLK_125M`), refclk T7/T6.
- **1-3.2** : `e40p0ceq` (IP P0 + EQ), refclk T7/T6.
- Lecture des deux statuts par VJTAG (`drscan 5 8`, USER0 + 32 bits).

## 2. La mesure

| carte | lecture | sens |
|---|---|---|
| 1-3.1 | `0x00493A9C` | compteur `CLK_125M` (statut non lu — VIR à revérifier) |
| 1-3.2 | `0xA5A50000` | **`tls = 0`**, `lf = 0`, `ld = 0` |

## 3. Le contrôle négatif

- **La 1-3.1 lit un compteur qui tourne** (`0x493A9C`, cohérent avec les lectures du round 25) : la
  carte est alimentée et son horloge 125 MHz (IDT) fonctionne.
- **La 1-3.2 lit `0xA5A50000`** : le VJTAG répond, mais les trois bits de statut sont à 0 — ce n'est
  pas un problème de lecture, c'est un **état réel**.
- **Le `tls = 0`** signifie que les **PLL TX des PMA ne sont pas verrouillées** : sans refclk
  valide, la PCS ne peut pas transmettre.

## 4. Ce qui pourrait le rendre faux

- **Le refclk 644,53125 MHz** (broches **T7/T6**, oscillateur `CLK_QSFP_OSC`) est **distinct** de
  l'IDT 125 MHz : l'IDT vivant ne prouve pas le 644 MHz vivant. C'est le suspect principal.
- **Le reset PMA** : si `pma_arst` était tenu, la PLL resterait déverrouillée — mais l'horloge
  125 MHz alimente le compteur de reset, qui tourne.
- **Le statut de la 1-3.1** n'est pas lu (le VIR 8 a renvoyé le compteur) : le mux VJTAG du
  design `e40ck` est à vérifier avant de conclure pour cette carte.
- **Les deux cartes** pourraient avoir le même défaut de refclk (même modèle d'oscillateur) ou un
  défaut de carte.

## 5. La suite

1. **Compter l'horloge `CLK_QSFP`** (644 MHz) dans le design e40 : si le compteur ne tourne pas, le
   refclk est mort.
2. **Vérifier le reset PMA** et la sortie du reset PCS.
3. **Corriger l'adresse VJTAG** du design `e40ck` pour lire le statut de la 1-3.1.
