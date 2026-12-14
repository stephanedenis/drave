# Retest des 4 USB et reprogrammation : 3/4 JTAG, 1-3.3 et 1-3.4 saines, lien toujours down

> **Le chiffre.** Sur le rig, **3 des 4 liaisons USB** sont présentes : **`1-3.1`**, **`1-3.3`**,
> **`1-3.4`** ; **`1-3.2`** échoue à l'énumération sur le **port 2 du hub** (`usb 1-3-port2:
> Cannot enable. Maybe the USB cable is bad?` → `unable to enumerate USB device`), y compris
> après un cycle `authorized 0 → 1` du hub. Les 3 cartes joignables ont été **reprogrammées**
> avec le design courant (`ring_top.svf`, md5 `3912e270…`) : **`1-3.3` et `1-3.4` = `0xA5A501E6`**
> (`tx_stable = 1`), **`1-3.1` = `0xA5A501E4`** (`tx_stable = 0`). Le **lien NIC reste down**
> (`carrier 0`, `Link detected: no` sur `p6p1` et `p6p2`).
>
> **Ligne de roadmap** : A5.4 · **Date** : 2026-12-14 · **JSON** : [`usb-4-liens.json`](usb-4-liens.json).

## 1. Les 4 liaisons USB

| bus | présent | preuve |
|---|---|---|
| **1-3.1** | ✅ | FT232H `0403:6014`, Device 058 ; lu et reprogrammé par OpenOCD |
| **1-3.2** | ❌ | `usb 1-3-port2: Cannot enable. Maybe the USB cable is bad?` (×4) ; `attempt power cycle` ; `unable to enumerate USB device` |
| **1-3.3** | ✅ | FT232H, Device 063 ; lu et reprogrammé |
| **1-3.4** | ✅ | FT232H, Device 064 ; lu et reprogrammé |

**Le contrôle** : le cycle `authorized 0 → 1` sur le hub `1-3` a **ré-énuméré les 3 cartes
présentes** (elles reviennent aux mêmes emplacements `1-3.1`, `1-3.3`, `1-3.4`) et **`1-3.2`
échoue au même endroit** : le port 2 du hub ne parvient pas à activer la liaison. Le message du
noyau désigne le **câble** (ou le port) de la carte `1-3.2` — ce n'est pas un problème de
logiciel, ni un problème de tension du hub (les 3 autres ports fonctionnent).

## 2. La reprogrammation des 3 cartes

SVF : `ring_top.svf` (53 874 157 o, md5 `3912e2703591b9a25a895db5eaf737ab`, identique local et
rig), **20 commandes, 0 erreur**, 42–43 s par carte. La lecture VJTAG est prise **après** la
programmation (la 1re lecture rend `0x00000000`, la valeur valide vient ensuite) :

| carte | avant | après | `tx_stable` | `local_fault` |
|---|---|---|---|---|
| **1-3.1** | `0xA5A501E0` | **`0xA5A501E4`** | **0** | 1 |
| **1-3.3** | `0xA5A501E0` | **`0xA5A501E6`** | **1** | 1 |
| **1-3.4** | `0xA5A501E0` | **`0xA5A501E6`** | **1** | 1 |

Avant la reprogrammation, les trois cartes étaient sur l'**ancien design** (`0xA5A501E0`) :
une lecture n'est valide qu'après programmation du design courant (leçon déjà consignée).

## 3. L'optique et la NIC

| | avant reprogrammation (cartes en `0xA5A501E0`) | après (design courant) |
|---|---|---|
| **p6p1** OMA (dBm) | **−24,20 · −24,69 · −22,29 · −16,46** (4/4) | **−40,00 · −40,00 · −23,01 · −19,43** (2/4) |
| **p6p2** OMA (dBm) | **−23,67 · −22,84 · −22,29 · −17,01** (4/4) | **−40,00 · −24,20 · −21,67 · −17,08** (3/4) |
| NIC `carrier` | 0 / 0 | **0 / 0** |
| `phys_state` | 3: Disabled | 3: Disabled |

**Le fait à retenir** : avec l'ancien design sur les cartes, le NIC voyait **4/4 voies sur les
deux ports** ; avec le design courant, **la voie 1 est éteinte** (et la voie 2 de `p6p1` aussi),
le motif déjà mesuré les nuits précédentes. Le trajet **FPGA → NIC peut donc porter 4/4** : le
motif 2–3/4 n'est pas un état fixe de la fibre, il dépend du **TX du design** (ou de la
configuration des voies de l'ancien). La `tx_stable = 0` de `1-3.1` n'explique pas à elle seule
la voie 1 éteinte : les deux ports et deux cartes saines sont concernés.

Le biais laser du NIC est normal sur les 4 voies des deux ports (6,4–7,6 mA) ; le module NIC ne
rapporte pas de puissance d'émission courante (`-inf` sur les seuils), et le port reste
`Disabled`.

## 4. Ce qui pourrait rendre cela faux, et la suite

- **L'ancien design `0xA5A501E0` n'est pas connu en détail** : on sait qu'il transmettait vers le
  NIC (4/4), pas ce que valait sa table de voies ; le contraste 4/4 → 2–3/4 est un fait de
  mesure, pas encore une explication du design courant.
- **La voie 1 du design courant** et la **voie 2 de p6p1** : à vérifier dans le QSF/la table de
  voies TX du `ring_top` (le test d'inversion des voies n'avait rien changé la nuit précédente).
- **Le sens NIC → FPGA** : le module du FPGA lisait **0/4** en I2C (test précédent) ; à
  re-mesurer avec le design `i2cq` maintenant que les cartes sont reprogrammées.
- **Le test qui tranche** reste le **DAC 40G passif** ou un **module SR4 avec CDR** entre une
  carte et la NIC : les modules actuels déclarent `No CDR in TX/RX`.

**Suite** : 1. rebrancher / échanger le **câble USB de `1-3.2`** (port 2 du hub) ; 2. la
**voie 1** du design courant ; 3. re-mesurer le **sens NIC → FPGA** ; 4. le **DAC/CDR**.

## 6. Deuxième retest (14 h 45) : 1-3.3 oscillante, optique mouvante

**USB** : toujours **3/4** (`1-3.1`, `1-3.3`, `1-3.4`). `1-3.2` reste absent (port 2 du hub,
`Cannot enable. Maybe the USB cable is bad?`). **`1-3.3` est devenue instable** : elle s'est
déconnectée et ré-énumérée deux fois en ~10 min (Device 087 → 092), et la programmation a
échoué sur `LIBUSB_ERROR_NO_DEVICE` — son FPGA est resté **non configuré (`0xFFFFFFFF`)**.
`1-3.1` (`0xA5A501E4`) et `1-3.4` (`0xA5A501E6`) sont stables et programmées.

**Optique** : elle bouge pendant les manipulations physiques — `p6p1` 3/4 puis 2/4, `p6p2`
3/4 puis **4/4** à 14 h 50 ; **la voie éteinte suit le câblage** (`ch1` puis `ch2`), ce n'est
donc pas une voie fixe du design, c'est le brin/connecteur. `carrier 0` sur les deux ports.

**À faire** : échanger/refixer le **câble de `1-3.2`** (port 2 du hub) et vérifier celui de
**`1-3.3`** (oscillante) ; puis reprogrammer `1-3.3` et relancer le lien.

## 7. Troisième retest (15 h 00) : 1-3.1 débloquée, les 3 cartes joignables sont saines

**USB** : toujours **3/4** (`1-3.1`, `1-3.3`, `1-3.4`) ; **`1-3.2` reste absente** (port 2 du hub,
`Cannot enable. Maybe the USB cable is bad?`). Cette fois **`1-3.3` est stable** et se
programme sans coupure ; `1-3.1` s'est ré-énumérée (Device 103) puis est restée stable.

**Statuts** : les **trois cartes joignables sont saines** — `1-3.1`, `1-3.3`, `1-3.4` =
**`0xA5A501E6`** (`tx_stable = 1`). **`1-3.1` a été débloquée** (elle lisait `0xA5A501E4`,
TX arrêté, aux passages précédents). Les trois reprogrammations ont réussi (20 commandes,
0 erreur, ~43 s).

**Optique et lien** : `p6p1` **2/4** (voies 1 et 2 à −40), `p6p2` **3/4** (voie 1 à −40) ;
après `down`/`up` des deux ports, **`carrier 0`**, `Link detected: no`, `dmesg` mlx4 propre ;
le **forçage 40G** (`ethtool -s speed 40000 autoneg off`) ne change rien non plus. La voie 1
reste éteinte des deux côtés (et la voie 2 de `p6p1`) — un 40GBASE-R a besoin des **4 voies**.

**Suite** : le lien ne verrouille toujours pas — reste le **sens NIC → FPGA** (dernier I2C :
0/4) et le **DAC/CDR** ; `1-3.2` manque toujours (câble/port 2 du hub).

## 5. Fichiers

- **Fiche** : `reports/rapport-usb-4-liens.md` · **JSON** : `reports/usb-4-liens.json`
- **Bruts** : `/tmp/prog_1-3.*.log` sur le rig ; les lectures `ethtool -m` de cette session.
