# Consommation au n1 : `loc=1` — PASS

> **Le chiffre.** Test 7 du banc `tb_ring_5b.sv` : une découverte **`dst=1`** (type 1) envoyée par
> l'hôte au n1 → **`n1_local = 1`**, `n1_fwd = 4`. **PASS.**
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`consommation-n1.json`](consommation-n1.json) ·
> **Banc** : `FPGA-Stratix-V/tb/tb_ring_5b.sv` (hors dépôt).

## 1. Ce que cela dit

- Le paquet **`dst=1`** est **consommé** par le n1 (`loc=1`) — **pas forwardé**.
- La **consommation locale** fonctionne, dernier contrôle de la spécification.

## 2. La suite

1. **Ring 5 complet** : les 7 tests passent ;
2. **Passer au matériel**.
