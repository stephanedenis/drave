# Câblage v2 : 3/4 voies des deux côtés, même voie 1 éteinte ; 2 JTAG débranchés

> **Le chiffre.** Après la correction du câblage (haut → bas de la suivante) :
>
> | port | ch1 | ch2 | ch3 | ch4 |
> |---|---|---|---|---|
> | **p6p1** | **−40,00** | −22,84 | −22,60 | −16,60 |
> | **p6p2** | **−40,00** | −22,52 | −22,60 | −18,36 |
>
> **La même voie 1 est éteinte sur les deux ports** — et la ch1 de `p6p2` était allumée (**−4,74 dBm**)
> avant la correction. `carrier 0` sur les deux.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`cablage-v2.json`](cablage-v2.json).

## 1. Les deux adaptateurs JTAG manquants

`lsusb` ne montre que **2 FTDI** : **`1-3.1`** et **`1-3.4`**. Les cartes **1-3.2** et **1-3.3** sont
**injoignables** (`no device found ... at bus location 1-3.2`). Les cartes lues donnent `0xA5A501E0`
(`tx_stable = 0`).

## 2. La suite

1. **Rebrancher les 2 adaptateurs JTAG** ;
2. **Relire les 4 cartes** ;
3. **Tester la voie 1** (point commun des deux ports).
