# Le câblage `reconfig_from_xcvr` est correct (IP ↔ contrôleur)

> **Le chiffre.** Dans `ring_top.v` : `u_e40.reconfig_to_reconfig_to_xcvr(rc_to)` /
> `reconfig_from_reconfig_from_xcvr(rc_from)` et `u_rc.reconfig_to_xcvr(rc_to)` /
> `reconfig_from_xcvr(rc_from)`. Le **bundle 560/368 bits** est **correctement connecté** entre l'IP et
> le contrôleur.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`wiring.json`](wiring.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Ce que cela dit

- Le **câblage n'est pas en cause** : `reconfig_to`/`reconfig_from` relient bien l'IP au contrôleur.
- `0x2840` est donc **la réponse du PMA lui-même** : **statut global**, **PLL non verrouillée**.

## 2. La suite

1. **Interpréter `0x2840`** (bits 6/11/13).
2. **La calibration matérielle.**
