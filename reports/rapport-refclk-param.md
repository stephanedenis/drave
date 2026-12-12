# `PHY_REFCLK` est fixé à `1` (644,53125 MHz) ; `fileset.tcl` introuvable

> **Le chiffre.** `build_qsys.tcl` (ligne 10) : `PHY_REFCLK 1` — **seule valeur présente**. Le
> `fileset.tcl` qui documentait les valeurs (`phy_refclk == 1` → 644,53125 MHz) n'est **pas trouvé**
> dans l'installation IP locale.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`refclk-param.json`](refclk-param.json).

## 1. Ce que cela dit

- Le paramètre est **fixé** à `1` (644,53125 MHz) — la **valeur correcte** pour le 40G ;
- l'**alternative 0** n'est **pas documentée localement** ;
- le **refclk physique** reste à vérifier.

## 2. La suite

1. **Conclure** : la config est correcte, le blocage est **physique** (refclk/calibration).
