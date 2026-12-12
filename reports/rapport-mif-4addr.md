# Les quatre premières adresses MIF rendent 0 — le protocole reste à inspecter

> **Le chiffre.** Le design lit les adresses MIF **0, 1, 2, 3** (FSM séquentiel) et expose les
> valeurs : **toutes à `0`**, avec le statut inchangé `0xA5A50004`. Le build passe et la MIF est
> activée.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`mif-4addr.json`](mif-4addr.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Le dispositif

- FSM : pour chaque adresse 0-3, `mif_addr = idx`, `mif_rd = 1`, attente `!waitrequest`, capture
  `readdata`.
- VJTAG : VIR 1-3 exposent les valeurs, VIR 0 le statut.

## 2. La mesure

| lecture | valeur |
|---|---|
| statut (VIR 0) | `0xA5A50004` |
| adresse MIF 0 | `0x00000000` |
| adresse MIF 1 | `0x00000000` |
| adresse MIF 2 | `0x00000000` |

## 3. Le contrôle négatif

- **Le build passe** avec la MIF activée : le chemin est synthétisé.
- **Le statut est inchangé** : la MIF n'affecte pas le PMA.
- **Les quatre adresses rendent 0** : ce n'est pas une adresse isolée qui serait vide.

## 4. Ce qui pourrait le rendre faux

- **L'espace MIF** peut être **vide/non initialisé** sans séquence préalable (le flux MIF est une
  machine à états, pas une mémoire de registres).
- **Le protocole** : le `read` doit peut-être être maintenu, ou le `waitrequest` géré autrement, ou
  le `readdata` n'est valide qu'à un moment précis.
- **Les adresses** : l'espace utile n'est peut-être pas 0-3.

## 5. La suite

1. **Inspecter `sv_xcvr_reconfig_mif.sv`** (le protocole `read`/`waitrequest`/`readdata`) et
   `sv_xcvr_reconfig_mif_avmm.sv`.
2. **Comparer** avec notre FSM (le `read` maintenu ? le waitrequest ?).
3. **Si le flux MIF est une séquence**, rejouer la séquence générée (rounds 37-38) plutôt que des
   lectures de registres.
