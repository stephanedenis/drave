# Banc 5 nœuds en anneau : 3/5 contrôles passent

> **Le chiffre.** Le nouveau banc `tb_ring_5.sv` (n1 → n2 → n3 → n4 → n5 → retour n1) : **n2-n5
> forwardent** (chacun `fwd=1`), mais **n1 compte 2**, **n5 ne consomme pas** (`loc=0`), et le **TTL
> ne jette pas** (`drop=0`). **3/5 contrôles passent.**
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`ring5-sim.json`](ring5-sim.json) ·
> **Banc** : `FPGA-Stratix-V/tb/tb_ring_5.sv` (hors dépôt).

## 1. Ce que cela dit

- Le **forwarding de bout en bout** est **bon** (`n2`-`n5` : `fwd=1`) ;
- mais le **retour n5→n1** fait **recompter n1** (`fwd=2`) et **n5 ne reconnaît pas sa destination**
  (`loc=0`) ;
- le **TTL** ne jette pas (`drop=0`).

## 2. La suite

1. **Corriger le banc** (séquence de beats, champ dst) et relancer ;
2. **Ou corriger `ring_node`** si le bug est réel.
