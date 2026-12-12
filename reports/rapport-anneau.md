# L'anneau est bouclé : n5 P1 → n1 P1

> **Le chiffre.** Le banc `tb_ring_5b.sv` relie déjà le retour **n5 P1 → n1 P1** (via `r5` puis
> `link_en`) : le paquet de découverte traverse les 5 nœuds et sa liste `[1,2,3,4,5]` revient au n1.
> **L'anneau est complet** (5 nœuds, retour fermé).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`anneau.json`](anneau.json) ·
> **Banc** : `FPGA-Stratix-V/tb/tb_ring_5b.sv` (hors dépôt).

## 1. Ce que cela dit

- Le retour **n5 → n1** est **câblé** dans le banc (`r5` → `lk` → n1 `p1_rx`) ;
- la liste `[1,2,3,4,5]` **revient** au n1 : l'**anneau est fonctionnel**.

## 2. La suite

1. **Passer au matériel** (bloqué par le PMA).
