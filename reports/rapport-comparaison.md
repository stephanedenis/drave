# Comparaison `0x2840` (reconfig) vs `0x00E01400` (status) : ni ID ni verrou

> **Le chiffre.** Deux voies indépendantes :
> **reconfig** `0x2840` = bits **6/11/13** ; **status** `0x00E01400` = bits **10/12/21/22/23**.
> Les deux ont **`& 0x1F = 0`** (pas d'ID : TX/RX/ATT/PLL type nuls) et **bit 8 = 0** (pas de verrou) ;
> **aucune** ne contient `PLL_LOCKED` (bit 2) ni signal detect.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`comparaison.json`](comparaison.json).

## 1. Ce que cela dit

- Les **deux voies confirment** que le **PMA n'est pas prêt** : **pas d'ID de canal**, **pas de verrou**.
- Le blocage est **matériel** (calibration/refclk) ou l'IP n'est **pas correctement initialisée**.
- `0x2840` et `0x00E01400` ne correspondent à **aucun masque documenté**.

## 2. La suite

1. **Conclure** : les deux voies sont cohérentes, blocage matériel.
2. **Préparer la vérification physique du refclk.**
