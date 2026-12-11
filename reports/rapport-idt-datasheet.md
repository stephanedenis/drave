# La séquence de programmation de l'IDT reste introuvable ; le compteur 125M ne tourne pas

> **Correction (round 24).** Ce résultat est **invalidé** : le compteur sur `CLK_125M` tourne en
> réalité — la lecture à 0 venait d'une **erreur d'adresse VJTAG** (`drscan 5` au lieu de
> `drscan 4 8+vir` sur un hub mono-nœud). Voir
> [`rapport-correction-vjtag.md`](rapport-correction-vjtag.md).

> **Le chiffre.** Trois sources de la datasheet IDT8N3Q001 échouent (**404** Renesas, **403**
> Cloudflare alldatasheet, hkey expiré) ; le design de référence ne fait qu'un **dump** (pas
> d'écriture). Sur la carte, après la séquence d'écriture (S_DONE), le compteur sur `CLK_125M`
> lit **`0x00000004`** après 2 s — **quatre fronts**, pas une horloge.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`idt-datasheet.json`](idt-datasheet.json).

## 1. Le dispositif

- Design `idtw2` : la config 125 MHz (24 octets) écrite par I2C, puis compteur libre sur
  `CLK_125M`, avec le **statut déplacé au VIR 1** (le VIR 0 est occupé par le hub SLD), le
  compteur au VIR 2, l'état au VIR 3.
- Lecture 2 s après la configuration.

## 2. La mesure

| lecture | VIR | valeur | sens |
|---|---|---|---|
| statut | 1 | `0x00000000` | marqueur `0xA5A5` absent — chemin VJTAG encore à corriger |
| **compteur `CLK_125M`** | 2 | **`0x00000004`** | **4 fronts en 2 s** — le témoin ne tourne pas |
| état du FSM | 3 | `0x00000000` | lecture incohérente (le FSM devrait être à 5) |

## 3. Le contrôle négatif

- **Le compteur est lu** (la valeur 4 n'est pas 0) : le chemin de lecture fonctionne, et la valeur
  **n'est pas** celle d'une horloge à 125 MHz (~250 millions de fronts en 2 s).
- **La valeur 4** est compatible avec quelques **fronts de bruit** au démarrage, pas avec un
  oscillateur : la `CLK_125M` ne tourne pas.
- **L'écriture a tourné** (S_DONE au round 21) mais les **registres n'ont pas bougé** (round 22) :
  la config n'a pas été acceptée.

## 4. Ce qui pourrait le rendre faux

- **Le chemin VJTAG** : le statut et l'état lisent 0 (le marqueur absent) — le mux/adressage du
  nœud unique reste fragile ; les valeurs 0/4 peuvent être mal lues.
- **Les sources de la datasheet** : toutes inaccessibles ; la séquence SRAM/EEPROM/EEWR reste une
  **hypothèse**.
- **La carte** : un pin **WP** (write protect) ou **SEL** (I2C/SPI) peut bloquer les écritures ou
  changer le protocole — le schéma n'est pas disponible.
- **Le M23** en SSTL-135 single-ended : si le 125M est différentiel, même un IDT configuré ne serait
  pas vu.

## 5. La suite

1. **Datasheet** par une autre source (Renesas « documentation », Octopart, un miroir).
2. **Schéma de la carte** : les pins WP/SEL de l'IDT et la source réelle de `CLK_125M`.
3. **Bitstream d'usine Microsoft** : il configure l'IDT au boot — une capture de sa séquence I2C
   donnerait la config exacte.
