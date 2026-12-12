# Séquence du direct/basic : verrou (arbitre + canal) avant offset/data

> **Le chiffre.** `alt_xcvr_reconfig_h.sv` (lignes 223-236) décrit la séquence du **direct/basic** :
> **1** acquérir le verrou d'arbitre, **2** écrire le canal logique, **3a** demander le verrou de
> canal (`XR_DIRECT_CONTROL_PHYS_LOCK_SET`), **3b** le **confirmer**
> (`XR_DIRECT_STATUS_BITMASK_PHYS_LOCK_GRANTED`), **4** écrire l'offset, **5a** demander la lecture,
> **5b** lire la donnée, **6** relâcher.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`lock.json`](lock.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xcvr_reconfig_h.sv`.

## 1. La séquence

| étape | action |
|---|---|
| 1 | verrou d'arbitre (`ARB_ACQ`) |
| 2 | canal logique (`LCH`) |
| 3a | demande de verrou (`PHYS_LOCK_SET`) |
| 3b | **confirmation** (`PHYS_LOCK_GRANTED`) |
| 4 | offset |
| 5a | demande de lecture (`RECONF_READ`) |
| 5b | **lecture** de la donnée |
| 6 | relâchement |

## 2. Ce que cela dit

- L'accès direct/basic exige une **séquence de verrouillage** (arbitre + canal) **avant** toute
  lecture/écriture.
- **`0x104`** = `0x0104` : le **bit 8** est probablement `PHYS_LOCK_GRANTED` — la valeur lue serait
  l'**état du verrou** plutôt que la donnée, ou le verrou n'est pas acquis.

## 3. La suite

1. **Vérifier le bit 8** (verrou accordé).
2. **Exécuter la séquence complète**.
3. **Ou utiliser l'opcode direct.**
