# Découverte : la liste `[1,2,3,4,5]` au retour du n5

> **Le chiffre.** Test 4-5 du banc `tb_ring_5b.sv` : le paquet de découverte traverse les 5 nœuds
> (`n1 fwd=4, n2 fwd=3, n3 fwd=3, n4 fwd=2, n5 fwd=1`) et, **au retour du n5**, la liste contient
> **`b22=01, b23=02, b24=03, b25=04, b26=05`** — soit **`[1,2,3,4,5]`**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`decouverte-liste.json`](decouverte-liste.json) ·
> **Banc** : `FPGA-Stratix-V/tb/tb_ring_5b.sv` (hors dépôt).

## 1. Ce que cela dit

- **Chaque nœud a bien inscrit son ID** dans la liste de découverte.
- Les **4 contrôles** passent : forwarding, TTL, mauvaise destination, **découverte** (`[1,2,3,4,5]`).

## 2. La suite

1. **Boucler l'anneau complet** (n5 P1 → n1 P1) ;
2. **Tester le lien coupé**.
