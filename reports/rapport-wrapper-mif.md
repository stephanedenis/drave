# Le wrapper local est édité : `enable_mif(1)` et ports MIF connectés

> **Le chiffre.** La copie locale du contrôleur (`~/fpga-work/e40/reco/`) est **éditée** :
> `enable_mif` passe de **0 à 1**, quatre ports MIF sont ajoutés au wrapper
> (`reconfig_mif_address` 32 bits, `read`, `readdata` 16 bits, `waitrequest`) et **connectés** à
> l'instance `alt_xcvr_reconfig` (plus de terminaison). Dans le RTL, le bloc `arb_mif`
> (lignes ~770-790) tirait `reconfig_mif_read = 0` et `address = 0`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`wrapper-mif.json`](wrapper-mif.json) ·
> **Fichier** : `~/fpga-work/e40/reco/alt_e40_e_reco.v` (hors dépôt).

## 1. Les éditions

| élément | avant | après |
|---|---|---|
| `enable_mif` | 0 | **1** |
| ports MIF | absents | **4 ports** (address 32, read, readdata 16, waitrequest) |
| connexions MIF | terminées | **reliées** à l'instance |

## 2. Le contexte RTL

Dans `alt_xcvr_reconfig.sv`, le bloc `arb_mif` fait :
```
assign reconfig_mif_read    = 1'b0;
assign reconfig_mif_address = 32'd0;
```
quand la MIF n'est pas utilisée. Avec `enable_mif(1)`, le chemin réel doit remplacer ce bloc.

## 3. Les étapes restantes

1. **Pointer le QSF** vers le QIP local (au lieu de l'IP).
2. **Ajouter les ports MIF au top** (`u_rc`).
3. **Écrire le FSM** de lecture MIF (address/read/readdata/waitrequest).
4. **Builder et tester** la lecture (l'adresse 0 pour commencer).

## 4. Ce qui pourrait le rendre faux

- **Le bloc `arb_mif`** peut rester actif si la génération ne change pas avec `enable_mif`.
- **L'adresse MIF 32 bits** n'est pas documentée : le test devra partir d'une adresse simple.
- **Le flux MIF** peut exiger une séquence (comme les MIF du round 37).

## 5. La suite

Pointer le QSF, câbler le top, builder et tester la lecture MIF.
