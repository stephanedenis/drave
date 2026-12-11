# Écriture de la config 125 MHz dans l'IDT8NxQ001 : la séquence passe, l'horloge reste morte

> **Correction (round 24).** Ce résultat est **invalidé** : le compteur sur `CLK_125M` tourne en
> réalité — la lecture à 0 venait d'une **erreur d'adresse VJTAG** (`drscan 5` au lieu de
> `drscan 4 8+vir` sur un hub mono-nœud). Voir
> [`rapport-correction-vjtag.md`](rapport-correction-vjtag.md).

> **Le chiffre.** Les **24 octets** de la config 125 MHz (MINT 25, N 20, entrée 100 MHz) sont
> écrits par I2C dans l'IDT8NxQ001 (0x6E) : le FSM atteint l'état **5 (S_DONE)** — la séquence est
> allée au bout. Mais le **compteur sur `CLK_125M` reste à 0** : l'horloge n'est pas repartie.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`idt-write.json`](idt-write.json) ·
> **Design** : `FPGA-Stratix-V/work/idtw` (hors dépôt).

## 1. Le dispositif

- Design `idtw` : maître I2C sur `CLK_QSFP` (644,53125 MHz, ~50 kHz), écriture de
  `0xDC` + offset `0x00` + **24 octets** dans l'IDT8NxQ001 (0x6E, bus N7/P7), puis STOP.
- Compteur libre de 24 bits sur `CLK_125M` (M23), exposé dans le VJTAG.
- Les 24 octets : `0x32 ×4` (MINT=25, CP=0), `0x00 ×8` (MFRAC=0), `0x14 ×4` (N=20),
  `0x00,0x00,0x80,0x00` (ADC_ENA=1), `0x00 ×4`.

## 2. La mesure

| lecture | valeur | sens |
|---|---|---|
| état du FSM (VIR 4/2) | **`0x5`** | S_DONE : la séquence d'écriture est allée au bout |
| compteur `CLK_125M` (VIR 1) | **`0`** (deux lectures) | l'horloge ne repart pas |
| statut (VIR 0) | `0x4` | le marqueur `0xA5A5` n'est pas lu — mux/VR à corriger |

## 3. Le contrôle négatif

- **L'état 5** prouve que le FSM a **exécuté** l'écriture (start, adresse, 24 octets, stop) : ce
  n'est pas une séquence avortée.
- **Le compteur était déjà à 0** avant l'écriture (round 19) et **le reste** : la config n'a pas
  changé l'horloge. Le test est donc **négatif** pour cette configuration.
- **Le statut n'est pas lisible** : l'ACK de l'IDT et le bit `done` ne sont pas confirmés — l'écriture
  a pu être ignorée par le composant.

## 4. Ce qui pourrait le rendre faux

- **L'ACK de l'IDT** n'est pas vérifié (le statut lit `0x4`) : si l'IDT n'a pas acquitté, rien n'a
  été écrit.
- **L'entrée de l'IDT** est **supposée** à 100 MHz (déduite du ratio 125/100 = 25/20) ; si l'entrée
  est autre, la config est fausse.
- **Le canal** de `CLK_125M` est inconnu : les quatre sont configurés en 125 MHz, mais si l'horloge
  ne vient pas de l'IDT, rien ne changera.
- **Les FSEL/CP** laissés à 0 peuvent être insuffisants pour verrouiller la PLL ; la datasheet
  IDT8N3Q001 donne les valeurs recommandées par fréquence.
- **`CLK_125M` (M23)** est en SSTL-135 single-ended : si le signal est différentiel, l'entrée ne le
  voit pas.

## 5. La suite

1. **Relire les 24 registres** après l'écriture (design `idtr`) : la config a-t-elle pris ?
2. **Corriger l'adresse VJTAG** (le statut lit `0x4` au lieu du marqueur) pour lire l'ACK.
3. **Vérifier l'entrée et le canal** de l'IDT (schéma de la carte), puis ajuster MINT/N/FSEL/CP.
