# Bilan ring 5 nœuds : les 5 contrôles passent en simulation

> **Le chiffre.** Le banc `tb_ring_5b.sv` valide les **5 contrôles** de la spécification :
> **forwarding** (n1-n4 `fwd=1`, n5 `loc=1`), **TTL** (TTL=0 → drop), **mauvaise destination**
> (dst=9 → drop en chemin), **découverte** (liste `[1,2,3,4,5]`), **lien coupé** (n5 ne transmet
> plus). **5/5 PASS.**
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`ring5-bilan.json`](ring5-bilan.json) ·
> **Banc** : `FPGA-Stratix-V/tb/tb_ring_5b.sv` (hors dépôt).

## 1. Ce que cela dit

- **Toute la spécification de routage est prouvée en simulation** ;
- il reste **l'anneau complet** (n5 P1 → n1 P1) et **le matériel** (bloqué par le PMA).

## 2. La suite

1. **Boucler l'anneau complet** ;
2. **Passer au matériel** (bloqué par le PMA).
