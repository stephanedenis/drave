# Statut e40 lu (1-3.1) : `0xA5A50004`, `tls = 0`, `lf = 1` — les deux cartes sans PLL TX

> **Le chiffre.** Avec un VJTAG à `sld_ir_width(3)` (accordé au hub), la **première** lecture après
> chaque changement d'IR donne le **statut réel** : la 1-3.1 lit **`0xA5A50004`** — `tx_lanes_stable
> = 0`, `local_fault = 1`, `lanes_deskewed = 0`. Avec la 1-3.2 (`0xA5A50000`), les **deux cartes**
> sont en `tls = 0`. Les lectures répétées alternent statut et compteur : seul le **premier** read
> est fiable.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`statut-stable.json`](statut-stable.json) ·
> **Design** : `FPGA-Stratix-V/work/e40ck2` (hors dépôt).

## 1. Le dispositif

- Design `e40ck2` : IP `alt_e40` P1 + compteur libre sur `CLK_125M` ; VJTAG **`sld_ir_width(3)`**
  (3 bits, accordé au hub SLD de l'IP), mux VIR 0 = statut, VIR 1 = compteur.
- Lectures : `drscan 5 8` (statut) répété trois fois, puis `drscan 5 9` (compteur).

## 2. La mesure

| lecture | valeur | sens |
|---|---|---|
| statut (1er) | **`0xA5A50004`** | `tls = 0`, `lf = 1`, `ld = 0` |
| statut (2e) | `0x0050F9E4` | compteur |
| statut (3e) | `0x0056588B` | compteur |
| compteur (VIR 9) | `0xA5A50004` | statut |

## 3. Le contrôle négatif

- **La première lecture est cohérente** avec la 1-3.2 (`0xA5A50000` : `tls = 0`) : deux cartes
  indépendantes, le même `tls = 0`.
- **Les lectures suivantes changent** (le compteur) : ce n'est pas le statut, c'est l'**alternance**
  du VJTAG — un artefact identifié, pas une valeur.
- **Le compteur s'incrémente** (0x50F9E4 → 0x56588B) : la `CLK_125M` vit à 125 MHz (round 27).

## 4. Ce qui pourrait le rendre faux

- **L'alternance VJTAG** : les lectures répétées ne sont pas fiables ; le statut est un
  **échantillon unique** (le premier read), à confirmer par une conception VJTAG corrigée.
- **Le `tls = 0`** : il peut venir du refclk 644 MHz (T7/T6), du reset PMA, ou d'un défaut de
  configuration — pas encore tranché.
- **La 1-3.2** n'a été lue qu'une fois (`0xA5A50000`), sans la vérification « première lecture ».

## 5. La suite

1. **VJTAG corrigé** (un seul registre, pas de compteur) et statut relu sur les deux cartes.
2. **Refclk 644 MHz** : lire le `PLL locked` via le MIF du contrôleur (avec la première lecture).
3. **La PCS** : si le refclk est bon et `tls` reste 0, la configuration PMA/PCS est en cause.
