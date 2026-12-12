# L'exemple Intel `alt_e40_top_siv` utilise le status bus (`status_addr`/`read`/`readdata_valid`)

> **Le chiffre.** `alt_e40_top_siv.v` (lignes 92-160) : `status_addr` (16 bits), `status_read`,
> `status_write`, `status_writedata` (32), **`status_readdata_e40`** (32), **`status_readdata_valid_e40`**.
> C'est **le modèle** d'utilisation du status bus.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`status-exemple.json`](status-exemple.json) ·
> **Source** : `alt_e40_top_siv.v`.

## 1. Le modèle

| signal | largeur |
|---|---|
| `status_addr` | 16 bits |
| `status_read` | 1 |
| `status_readdata` | 32 |
| **`status_readdata_valid`** | **1** (handshake) |

## 2. Ce que cela dit

- L'exemple Intel **utilise** le status bus avec un **`status_readdata_valid`** : la lecture n'est
  valide que quand ce signal est haut.
- Notre design capture `st_rdata` sur `status_readdatavalid` — mais le **nom exact** du port diffère
  (`status_readdata_valid` vs `status_readdatavalid`).
- La valeur fixe **`0x00E01400`** suggère que la capture se fait **avant la validité**.

## 3. La suite

1. **Vérifier la durée de `status_read`** et la capture sur `readdata_valid`.
2. **Chercher un FSM de lecture** dans l'exemple.
