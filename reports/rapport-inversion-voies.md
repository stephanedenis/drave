# Inversion des voies : aucun changement ; le driver NIC est propre

> **Le chiffre.** Inversion de l'ordre des voies (TX0↔TX3, TX1↔TX2, RX0↔RX3, RX1↔RX2) :
> - **statut FPGA 1-3.3** : `0xA5A501E6` — **identique** (`tx_stable = 1`, `local_fault = 1`,
>   `deskewed = 0`) ;
> - **carrier NIC** : **0** sur les deux ports ;
> - **dmesg** : **aucune erreur** `mlx4` — le port passe en 40G, pas de lien, pas d'erreur de module.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`inversion-voies.json`](inversion-voies.json).

## 1. Ce que cela dit

- **L'ordre des voies n'est pas la cause** ;
- le **driver n'est pas en cause** ;
- la **NIC voit la lumière mais ne verrouille pas** : reste le **flux TX du FPGA** ou la
  **compatibilité des modules** (`No CDR in TX/RX`).

## 2. La suite

1. **Essayer un module SR4 avec CDR** ;
2. **Ou vérifier le flux TX** (PRBS) côté FPGA.
