# DÉCOUVERTE : le bus `status` du e40 est tiré à 0 (readdata non connecté)

> **Le chiffre.** Dans `ring_top.v` (lignes 112-118) : `.status_address(16'd0)`,
> `.status_read(1'b0)`, `.status_write(1'b0)`, `.status_writedata(32'd0)`,
> **`.status_readdata()` (non connecté)**, **`.status_readdatavalid()` (non connecté)**. Le **bus
> status** de l'IP e40 est **totalement inutilisé**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`status-bus.json`](status-bus.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Ce que cela dit

- Le **bus status** (registres **PMA/PCS**, adresses **0-7** et **32+** selon `mgmt_memory_map`) n'a
  **jamais été exploité**.
- C'est la **voie documentée** qui donne accès aux registres **PMA/PCS** (dont **PLL locked**,
  **signal detect**) **sans passer par le contrôleur de reconfiguration**.

## 2. La suite

1. **Implémenter la lecture du status bus** (adresse 32+ pour le PMA, par exemple **33 =
  calibration PDN**).
2. **Lire les registres PMA directement.**
