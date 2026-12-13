# Je suis sur Hauru : la NIC est locale, `phys_state: Disabled` sur les deux ports

> **Le chiffre.** `hostname` = **Hauru** : la machine de travail **est** celle qui porte la NIC 2×40G.
> Lecture directe :
> - **`p6p1`** : `carrier 0`, `operstate down`, `speed -1`, **`phys_state: 3 Disabled`**, `Link detected: no` ;
> - **`p6p2`** : `carrier 0`, `phys_state: 3 Disabled` ;
> - **0 octet / 0 paquet** dans les deux sens.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`hauru-local.json`](hauru-local.json).

## 1. Ce que cela dit

- Les **deux ports NIC sont physiquement `Disabled`** (même pas en `Polling`) ;
- le **FPGA 1-3.2/1-3.3 émet** (`tx_lanes_stable = 1`) ;
- donc le NIC **ne détecte pas le module** ou son port est **désactivé** : sans module, il ne peut pas
  établir le lien même si la carte émet.

## 2. Les limites d'accès

- **pas de root** (`sudo` demande un mot de passe) → `ethtool -m` (module), `dmesg`, `journalctl`
  indisponibles ;
- on lit `phys_state`, `carrier`, `speed`, `ethtool` (non privilégié).

## 3. La suite

1. **Vérifier physiquement** les modules côté NIC ;
2. **Ou obtenir root** pour `ethtool -m p6p1`.
