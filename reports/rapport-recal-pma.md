# Recalibration PMA via le reconfig : le FSM tourne, `tls = 0` inchangé

> **Le chiffre.** Le design `e40cal` écrit le registre **PDN de calibration** (`0x21`) à 1, attend
> ~0,5 ms, puis le remet à 0 pour relancer la calibration. Le FSM **tourne** (compteur
> `0x6932`), mais le statut reste **`0xA5A50004`** : `tx_lanes_stable = 0`, `local_fault = 1`,
> `lanes_deskewed = 0`. La recalibration ne verrouille pas la PLL TX.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`recal-pma.json`](recal-pma.json) ·
> **Design** : `FPGA-Stratix-V/work/e40cal` (hors dépôt).

## 1. Le dispositif

- `e40cal` : IP `alt_e40` P1 + FSM d'**écriture** MIF (`reconfig_mgmt_write`) — PDN `0x21` à 1,
  attente ~0,5 ms (compteur 16 bits), puis `0x21` à 0.
- Statut lu en première lecture (VIR 8), compteur de calibration au VIR 9.

## 2. La mesure

| lecture | valeur |
|---|---|
| statut (1er) | **`0xA5A50004`** |
| cal_cnt | `0x00000000` puis **`0x6932`** (le FSM tourne) |
| statut (2e via VIR 8) | `0x006932` (alternance VJTAG) |

## 3. Le contrôle négatif

- **Le FSM tourne** : le compteur atteint `0x6932`, la séquence d'écriture est exécutée.
- **Le statut est inchangé** : `tls = 0` avant et après la recalibration — le PDN n'a pas relancé
  une calibration qui verrouille.
- **Le chemin d'écriture MIF est douteux** : les **lectures** MIF rendaient déjà 0 (rounds 18-19,
  29) ; l'écriture peut être ignorée de la même façon.

## 4. Ce qui pourrait le rendre faux

- **Le chemin MIF** : le protocole `reconfig_mgmt` (waitrequest/readdata/write) n'est pas validé ;
  l'écriture a peut-être été ignorée.
- **La durée du PDN** (~0,5 ms) peut être insuffisante pour le composant.
- **Le VJTAG alterne** : la lecture du statut est un échantillon unique.
- **Le matériel** : si le refclk ne parvient pas au PMA (AC-coupling, VCCR, niveau), aucune
  recalibration ne peut verrouiller la PLL.

## 5. La suite

1. **Schéma de la carte** : AC-coupling et VCCR du REFCLK, niveau de l'oscillateur.
2. **Valider le chemin MIF** : écrire un registre connu puis le relire.
3. **L'état matériel des cartes** : les deux donnent `tls = 0` — vérifier physiquement (oscillateur,
   alimentation) ou essayer une autre carte.
