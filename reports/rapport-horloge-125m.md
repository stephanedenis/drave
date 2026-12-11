# L'horloge 125 MHz est morte : la PCS/MAC est tenue en reset

> **Correction (round 24).** Ce résultat est **invalidé** : le compteur sur `CLK_125M` tourne en
> réalité — la lecture à 0 venait d'une **erreur d'adresse VJTAG** (`drscan 5` au lieu de
> `drscan 4 8+vir` sur un hub mono-nœud). Voir
> [`rapport-correction-vjtag.md`](rapport-correction-vjtag.md).

> **Le chiffre.** Un compteur libre sur **`CLK_125M`** (M23), exposé dans le VJTAG, lit **`0`**
> après 2 s. Aucun front d'horloge : la **125 MHz est morte**. Conséquence : `rst = ~rst_cnt[19]`
> reste à **1**, donc les resets **mac_rx, mac_tx, pcs_rx, pcs_tx, pma** de l'IP `alt_e40` sont
> **tenus à 1** — la PCS/MAC ne sort **jamais** de reset, et le lien ne peut pas monter.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`horloge-125m.json`](horloge-125m.json) ·
> **Design** : `FPGA-Stratix-V/work/e40rg` (hors dépôt).

## 1. Le dispositif

- Design `e40rg` : l'IP `alt_e40_e100` (P1), le contrôleur de reconfiguration, et un **compteur
  libre de 20 bits sur `CLK_125M`** (`rst_cnt`), dont `[15:0]` est exposé dans le VJTAG (VIR 7).
- Le compteur est **avant** le FSM de lecture MIF et n'est pas tenu par un reset (à part le bit 19
  qui l'arrête une fois plein).
- Lecture : `REG 7 = 0x00000000` après 2 s ; le statut direct lit `0xA5A50006`.

## 2. La mesure

| lecture | valeur | sens |
|---|---|---|
| `rst_cnt[15:0]` (VIR 7) | **0** | aucun front sur `CLK_125M` depuis la configuration |
| statut direct (VIR 0) | `0xA5A50006` | le VJTAG et la PHY répondent |

Attendu si l'horloge vivait : le compteur de 20 bits tourne à 125 MHz et `[15:0]` change à chaque
lecture (~0,5 ms de période). Le **zéro stable** est la signature d'une horloge absente.

## 3. Le contrôle négatif

- **Le VJTAG lit** : `0xA5A50006` (marqueur + fautes) — le scan fonctionne, le zéro du compteur
  n'est pas un problème de lecture.
- **Le compteur est libre** : placé avant le FSM et non tenu par un reset (seul le bit 19 l'arrête
  une fois plein) ; s'il restait à 0, c'est l'horloge.
- **Cohérence avec le reste** : un `rst` à 1 permanent explique **tous** les échecs précédents —
  une PCS en reset ne s'aligne jamais, quel que soit le câble, l'AOC ou l'égalisation.

## 4. Ce qui pourrait le rendre faux

- **Le pin M23** est assigné en **SSTL-135** single-ended ; si le 125 MHz de la carte est
  différentiel (LVDS/HCSL), l'entrée single-ended peut ne rien voir — c'est une piste, pas une
  preuve d'absence.
- **L'IDT8NxQ001** (générateur programmable en I2C, broches N7/P7) : la carte tire ses horloges de
  ce composant ; la configuration d'usine vient du **bitstream Microsoft**. Un design nu comme le
  nôtre ne le configure pas — l'IDT peut sortir du 125 MHz par défaut NVM, ou rien.
- **La mesure date d'un design** (e40rg) ; les autres designs e40 partagent le même `CLK_125M` et
  le même reset, donc la conclusion vaut pour eux.
- **Le compteur pourrait être optimisé** si le synthétiseur jugeait `rst_cnt[15:0]` inutile — mais
  il est lu par le VJTAG, donc conservé.

## 5. La suite

1. **Configurer l'IDT8NxQ001 par I2C** (N7/P7) et relire le compteur — s'il tourne, la PCS sort de
   reset.
2. **Vérifier le pin M23** (single-ended vs différentiel) dans la documentation de la carte.
3. **Relancer le lien** : avec une horloge vivante, la PCS peut se configurer et `lanes_deskewed`
   peut enfin passer à 1.
