# Ring 5 nœuds : **PASS** (forwarding, TTL, mauvaise destination)

> **Le chiffre.** Le banc recalibré `tb_ring_5b.sv` (stimulation calquée sur `tb_ring_node` 9/9 :
> `build` + `send_frame`, 64 octets) donne **5/5** :
> **n1-n4 forwardent** (`fwd=1`), **n5 consomme** (`loc=1`), **TTL=0 jette** au n1 (`drop=1`),
> **dst=9 est jeté en chemin** (n1 et n4 `drop=1`). **PASS.**
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`ring5-pass.json`](ring5-pass.json) ·
> **Banc** : `FPGA-Stratix-V/tb/tb_ring_5b.sv` (hors dépôt).

## 1. La cause du premier échec

C'était la **stimulation** du premier banc (`send_beat` avec un `empty` incorrect), **pas la RTL** :
`ring_node` est **sain**.

## 2. Ce qui reste

1. **Le retour n5 → n1** (anneau complet) ;
2. **La découverte de nœuds** ;
3. **Le lien coupé.**
