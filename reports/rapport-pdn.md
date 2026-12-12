# Adresse 33 (calibration PDN) : aussi `0x00E01400` — le status bus ignore l'adresse

> **Le chiffre.** L'adresse **33** (`ADDR_CALIBRATION_PDN`) rend **`0x00E01400`** — la même valeur que
> les adresses **0**, **6** et **7**. Le status bus **ignore l'adresse**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`pdn.json`](pdn.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Ce que cela dit

- Soit le **`status_read`** n'est pas capturé au bon moment (**`readdatavalid`**),
- soit l'IP renvoie un **registre fixe** tant qu'un accès valide n'est pas fait,
- soit le **bus status** n'est pas celui attendu.

## 2. La suite

1. **Vérifier le protocole status** (`readdatavalid`, latence) dans le RTL de l'IP.
2. **La doc du bus status.**
