# Surveillance : 1-3.2 et 1-3.3 stables à `0xA5A50002` sur ~100 s

> **Le chiffre.** **5 échantillons** sur ~100 s, cartes **1-3.2** et **1-3.3** : **`0xA5A50002`**
> constant, soit **`tx_lanes_stable = 1`**, **`local_fault = 0`**, **`lanes_deskewed = 0`**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`surveillance-cartes.json`](surveillance-cartes.json).

## 1. Ce que cela dit

- Les **cartes sont prêtes à émettre** (TX stable, aucun défaut) ;
- **rien n'est reçu** (`lanes_deskewed = 0`) : l'absence de réception vient du **far end** (NIC) ou du
  **câble**, **pas des cartes**.

## 2. La suite

1. **Mettre le câble** sur 1-3.2 ou 1-3.3, cage **QSFP1** ;
2. **Ressayer le module** côté NIC.
