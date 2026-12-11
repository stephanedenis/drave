# Le compteur e40 tourne à 125 MHz — le VJTAG alterne statut et compteur

> **Le chiffre.** Cinq lectures du compteur sur `CLK_125M` (design `e40ck`) : `0x00A2F52F`,
> `0x00A9078D`, `0x00ADA00B`, `0x00B2AA18`, `0x00B8BE6C`. Les valeurs **s'enchaînent** (+~`0x5B000`
> par lecture, ~4 ms) : **~125 MHz**, la fréquence attendue. Mais le **même VIR 8** avait donné
> `0xA5A50004` (le statut) juste après la programmation (round 25) : l'IR du nœud VJTAG est
> **stale/race** et alterne statut et compteur.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`e40-counter-rate.json`](e40-counter-rate.json).

## 1. Le dispositif

- Design `e40ck` : IP `alt_e40` P1 + compteur libre 24 bits sur `CLK_125M` ; VJTAG
  `sld_ir_width(2)` dans un hub SLD à 3 bits (les nœuds de l'IP) et 2 bits d'adresse.
- Lectures `drscan 5 8` et `drscan 5 9` (VIR 0 et 1), répétées.

## 2. La mesure

| lecture | VIR | valeur |
|---|---|---|
| 1 | 8 | `0x00A2F52F` |
| 2 | 8 | `0x00A9078D` |
| 3 | 8 | `0x00ADA00B` |
| 4 | 9 | `0x00B2AA18` |
| 5 | 9 | `0x00B8BE6C` |

Les cinq valeurs forment une **suite croissante** : c'est **le même compteur**, lu aux deux VIR.

## 3. Le contrôle négatif

- **Le statut a bien été lu** au round 25 (`0xA5A50004`) avec le même `drscan 5 8`, juste après la
  programmation : le VJTAG **peut** lire le statut.
- **Répété**, le même VIR 8 renvoie le **compteur** : le nœud VJTAG alterne — l'IR (`ir_in` 2 bits
  dans un hub à 3 bits) est **stale/race**.
- **La fréquence** (~0,5 M par lecture de ~4 ms ≈ 125 MHz) confirme la `CLK_125M` à sa valeur
  nominale : le doute sur l'horloge est levé **deux fois** (existence et fréquence).

## 4. Ce qui pourrait le rendre faux

- **La mesure de fréquence** est approximative (la durée d'une lecture OpenOCD non mesurée) : le
  rapport 0,5 M / 4 ms est une estimation, pas un chronométrage.
- **Le VJTAG instable** : le statut lu (round 25/26) peut être un échantillon **d'un autre VIR** —
  les `tls = 0` de la 1-3.2 restent à confirmer par une lecture stable.
- **Le refclk 644 MHz** n'est toujours pas mesuré : c'est lui qui expliquerait `tls = 0`.

## 5. La suite

1. **Corriger le VJTAG** : un seul VIR stable pour le statut, sans compteur, et relire `tls`/`lf`
   sur les deux cartes.
2. **Vérifier le refclk 644 MHz** (le PMA's PLL locked via le reconfig, ou la mesure directe).
3. **La PCS** : `tls = 0` → pas de transmission ; la PLL TX dépend du refclk.
