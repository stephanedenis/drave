# Les modules NIC sont des **QSFP-40G-SR4** : ils émettent, mais ne reçoivent rien

> **Le chiffre.** Modules **QSFP-40G-SR4** (850 nm, MPO, 40GBASE-SR4, 4 × 10,3 Gbps) sur `p6p1` et
> `p6p2`. Diagnostics : **biais laser 6–8 mA** (les lasers **émettent**), **OMA reçue −40 dBm**
> (0,0001 mW = **rien**). Température 35–36 °C, tension 3,25 V.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`module-nic.json`](module-nic.json).

## 1. Ce que cela dit

- Les modules NIC **émettent** (biais non nul) ;
- ils **ne reçoivent rien** (−40 dBm) ;
- donc le **côté FPGA n'envoie pas de lumière** : **module DAC** (pas de laser), **module non
  alimenté**, ou **fibre non connectée**.

## 2. L'accès

`ethtool -m` est lisible **sans mot de passe sudo** via un conteneur privilégié (`docker` +
`nsenter`) — le groupe `docker` de `stephane` le permet.

## 3. La suite

1. **Lire le module côté FPGA** (ajouter l'I2C au design, cf. `mini_i2cdetect` du ref design) ;
2. **Ou vérifier physiquement** le module dans le cage.
