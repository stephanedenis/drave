# Protocole UIF décodé : 5 registres, une séquence d'accès

> **Le chiffre.** Dans `alt_xreconf_uif.sv`, l'UIF expose **5 registres** : `LADDR_XR_LCH=0`
> (canal logique), `LADDR_XR_PCH=1` (canal physique), `LADDR_XR_STATUS=2` (statut),
> `LADDR_XR_OFFSET=3` (offset), `LADDR_XR_DATA=4` (donnée). Les modes : `READ_CH_ADD`,
> `WRITE_CH_ADD`, `READ_PHY_CH`. `user_reconfig_done = !uif_busy`. L'accès est une **séquence**
> (LCH → OFFSET → DATA), pas une lecture d'adresse.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`uif-protocole.json`](uif-protocole.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xreconf_uif.sv`.

## 1. Les registres UIF

| adresse | registre | rôle |
|---|---|---|
| **0** | `LADDR_XR_LCH` | **canal logique** (`writedata[9:0]`) |
| 1 | `LADDR_XR_PCH` | canal physique |
| 2 | `LADDR_XR_STATUS` | statut (busy/erreurs) |
| **3** | `LADDR_XR_OFFSET` | **offset du registre** |
| **4** | `LADDR_XR_DATA` | **donnée** (lecture/écriture) |

## 2. La séquence d'accès

1. **écrire LCH** (0) = le canal logique ;
2. **écrire OFFSET** (3) = l'offset du registre ;
3. **lire DATA** (4) = la donnée (ou écrire) ;
4. **attendre `done = !busy`**.

## 3. Ce que cela explique

- Nos lectures d'adresses 0-3 tombaient sur **LCH/PCH/STATUS/OFFSET** — des **registres de
  contrôle** — et rendaient 0 : ce n'était pas le chemin des données.
- L'accès MIF est une **séquence** de 3-4 opérations, pas une lecture d'adresse.

## 4. Ce qui pourrait le rendre faux

- **L'offset 12 bits** et le canal logique (10 bits) restent à choisir (le PMA/PCS du canal 0 ?).
- **Le mode** (`READ_CH_ADD` vs `READ_PHY_CH`) dépend de l'espace visé.
- **Le `done`** doit être attendu entre chaque opération.

## 5. La suite

1. **Implémenter la séquence** (LCH, OFFSET, DATA) dans le FSM.
2. **Lire un registre PMA connu** (par exemple `0x22` PLL locked, ou `0x61` loopback).
3. **Tester** et comparer avec l'état attendu.
