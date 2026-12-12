# Timing corrigé : `status_read` maintenu → même `0x00E01400`

> **Le chiffre.** En **maintenant `status_read`** jusqu'à `readdata_valid` (capture corrigée), la
> lecture rend **toujours `0x00E01400`** pour les adresses 0, 6, **33**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`status-timing.json`](status-timing.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Ce que cela dit

- La valeur **ne dépend ni de l'adresse ni du timing** : c'est soit une **valeur globale** du bus
  status, soit la **valeur par défaut** quand l'IP n'est pas prête (calibration/refclk).

## 2. La suite

1. **Conclure la piste status** (valeur globale) et documenter l'état.
2. **La suite est matérielle.**
