# La MIF est activée (build OK) : lecture de l'adresse 0 → 0

> **Le chiffre.** Le wrapper local est édité (`enable_mif(1)`, ports MIF connectés), le QSF pointe
> le QIP local, le top contient un FSM de lecture MIF (adresse 0, `read`/`waitrequest`). Le build
> passe (**0 erreur**), la carte lit : statut `0xA5A50004`, **`mif_val = 0`**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`mif-active.json`](mif-active.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Le dispositif

- Wrapper local : `enable_mif(1)`, 4 ports MIF connectés (round 46).
- QSF : `QIP_FILE` → `~/fpga-work/e40/reco/alt_e40_e_reco.qip`.
- Top : FSM de lecture MIF (adresse 0, `reconfig_mif_read`, attente `waitrequest`), valeur exposée
  au VIR 1 du VJTAG.

## 2. La mesure

| lecture | valeur |
|---|---|
| statut (VIR 0) | `0xA5A50004` |
| **mif_val (VIR 1)** | **`0x00000000`** |

## 3. Le contrôle négatif

- **Le build passe** avec le wrapper édité et `enable_mif(1)` : le chemin est **synthétisé**.
- **Le statut est inchangé** (`tls=0`) : l'activation de la MIF ne change pas l'état du PMA.
- **La lecture rend 0** : soit l'adresse 0 ne contient pas de donnée lisible, soit le protocole
  `read`/`waitrequest` doit être affiné.

## 4. Ce qui pourrait le rendre faux

- **L'adresse 0** n'est peut-être pas un registre lisible (l'espace MIF est de 3 bits pour
  `sv_xcvr_reconfig_mif`).
- **Le protocole** : le `read` doit peut-être être maintenu, ou le `waitrequest` géré autrement.
- **Le flux MIF** attend peut-être une séquence (comme les MIF du round 37) plutôt qu'un accès
  registre.

## 5. La suite

1. **Tester les adresses 1 à 7** (les 3 bits de la MIF).
2. **Affiner le protocole** (`read` maintenu, `waitrequest`).
3. **Lire un registre PMA connu** si l'espace MIF le permet.
