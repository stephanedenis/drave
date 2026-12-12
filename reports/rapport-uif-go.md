# PROTOCOLE COMPLET : le STATUS (0x3A) est le GO — on ne l'a jamais écrit

> **Le chiffre.** Dans `alt_xreconf_uif.sv`, le registre **STATUS (`0x3A`)** est le **registre de
> contrôle** : écrire `writedata[0] = 1` arme **`uif_go`** en mode `WRITE_CH_ADD` ; écrire
> `writedata[1] = 1` arme **`uif_go`** en mode `READ_CH_ADD`. Le `PCH` (`0x39`) lu arme
> `READ_PHY_CH`. **Notre FSM n'a jamais écrit ce GO** — l'opération n'était donc jamais lancée.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`uif-go.json`](uif-go.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xreconf_uif.sv`.

## 1. Le protocole complet

| adresse | registre | action |
|---|---|---|
| `0x38` | LCH | écrire le canal logique |
| `0x3B` | OFFSET | écrire l'offset |
| `0x3C` | DATA | écrire la donnée (pour un write) |
| **`0x3A`** | **STATUS/CONTROL** | **`writedata[0]=1` → GO write ; `writedata[1]=1` → GO read** |
| `0x39` | PCH (lu) | GO `READ_PHY_CH` |

## 2. Ce que cela explique

- Nos lectures LCH → OFFSET → DATA **n'ont jamais lancé l'opération** : le `uif_go` n'était jamais
  armé, donc le contrôleur ne lisait rien et rendait **0**.
- C'est la pièce manquante après l'activation de la MIF, l'UIF et la carte d'adresses.

## 3. La séquence correcte

1. **écrire `0x38`** (LCH) = canal ;
2. **écrire `0x3B`** (OFFSET) = offset ;
3. **écrire `0x3A` = `0x2`** (GO lecture) ;
4. **attendre `done = !busy`** ;
5. **lire `0x3C`** (DATA).

## 4. Ce qui pourrait le rendre faux

- **Le `done`** doit être attendu (statut `0x3A` bit 8).
- **Le canal/offset** restent à choisir correctement.
- **Le mode `READ_PHY_CH`** (PCH) est une alternative au `READ_CH_ADD`.

## 5. La suite

Corriger le FSM (ajouter le GO `0x3A = 0x2`) et tester la lecture.
