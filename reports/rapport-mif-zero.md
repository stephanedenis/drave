# MIF du contrôleur : PLL locked 0, signal detect 0 — le PMA ne verrouille pas

> **Le chiffre.** Le design `e40rg` (MIF lu via le contrôleur de reconfiguration) donne : statut
> `0xA5A50004` (`tls = 0`, `lf = 1`, `ld = 0`) et **tous les registres MIF à 0** — dont
> **`PLL locked` (0x22) = 0** et **`signal detect` (0x63) = 0**. C'est cohérent avec `tls = 0` :
> la PLL TX du PMA ne verrouille pas, et le RX ne voit pas de signal.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`mif-zero.json`](mif-zero.json) ·
> **Design** : `FPGA-Stratix-V/work/e40rg` (hors dépôt).

> **Correction (round 34).** Voir [`rapport-mif-path.md`](rapport-mif-path.md) : le chemin MIF
> est **mort** (écriture du loopback non relue). Les zéros ci-dessous ne sont **pas** des valeurs —
> ils sont invalidés.

## 1. Le dispositif

- Design `e40rg` : IP `alt_e40` P1 + FSM qui lit le `reconfig_mgmt` du contrôleur
  (`alt_e40_e_reco`) sur 8 adresses MIF (`0x61`, `0x63`, `0x22`, `0x21`, `0x64`, `0x66`, `0x67`,
  `0x65`), avec une attente fixe de 16 cycles.
- VJTAG : VIR 0 = statut, VIR 1-7 = les valeurs MIF, lues avec la discipline « première lecture ».

## 2. La mesure

| VIR | registre | valeur |
|---|---|---|
| 0 | statut | `0xA5A50004` |
| 1 | `0x61` loopback | `0x00000000` |
| 2 | `0x63` signal detect | **`0x00000000`** |
| 3 | `0x22` PLL locked | **`0x00000000`** |
| 4 | `0x21` calibration | `0x00000000` |
| 5-7 | lock to data/ref | `0x00000000` |

## 3. Le contrôle négatif

- **Deux chemins indépendants** disent la même chose : `tls = 0` (sortie directe de l'IP) et
  `PLL locked = 0` (MIF du contrôleur). Ils ne partagent pas le même chemin de lecture.
- **Le loopback = 0** est **attendu** (désactivé) : la lecture n'est pas bloquée à une valeur
  arbitraire — elle rend le zéro correct pour ce registre.
- **Le signal detect = 0** est cohérent avec l'absence de lien : le RX ne reçoit rien.

## 4. Ce qui pourrait le rendre faux

- **Le chemin MIF** : le contrôleur peut renvoyer 0 si le protocole `readdata`/`waitrequest` n'est
  pas respecté — le zéro serait alors un artefact, pas une valeur.
- **Les adresses** : `0x61`/`0x63`/`0x22` viennent du `mgmt_memory_map` (niveau utilisateur) ; le
  MIF brut peut différer.
- **Le refclk** n'est toujours pas mesuré directement : c'est l'hypothèse la plus cohérente, pas
  une preuve.
- **Les deux cartes** ont `tls = 0` : un défaut commun (oscillateur, alimentation, schéma) reste
  possible.

## 5. La suite

1. **Vérifier le refclk 644 MHz** : schéma de la carte (oscillateur `CLK_QSFP_OSC`, pin d'enable),
   ou mesure directe.
2. **Valider le chemin MIF** sur un registre connu (par exemple écrire puis relire un registre).
3. **La PCS** : si le refclk est présent et `tls` reste 0, la configuration PMA/PCS est en cause.
