# Le NIC ne voit pas le lien : ports admin UP, sans carrier, `phys_state Disabled`

> **Le chiffre.** Sur Hauru, sans root : les deux ports sont en **Ethernet** (`link_layer`), **admin
> UP** (`flags = 0x1003`, le drapeau `IFF_UP` est là), **sans carrier** (`<NO-CARRIER>`,
> `carrier = 0`) et leur **`phys_state` mlx4 est `3: Disabled`**. Le débit annoncé est **40 Gb/sec
> (4X QDR)**. `nmcli` les voit **unavailable**. L'hypothèse d'un port **admin down** est donc
> **fausse**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`nic-etat-ports.json`](nic-etat-ports.json).

## 1. Le dispositif

- Lectures **sans root** : `/sys/class/infiniband/mlx4_0/ports/{1,2}/{link_layer,state,phys_state,rate}`,
  `/sys/class/net/p6p{1,2}/{flags,carrier}`, `ip -d link`, `nmcli device status`.
- Aucune écriture, aucun privilège : uniquement les fichiers sysfs et les outils réseau en lecture.

## 2. La mesure

| lecture | port 1 | port 2 |
|---|---|---|
| `link_layer` | Ethernet | Ethernet |
| `state` | 1: DOWN | 1: DOWN |
| `phys_state` | **3: Disabled** | **3: Disabled** |
| `rate` | 40 Gb/sec (4X QDR) | 40 Gb/sec (4X QDR) |
| `flags` (p6p1/p6p2) | **0x1003** (IFF_UP) | **0x1003** (IFF_UP) |
| `carrier` | 0 | 0 |
| `ip -d link` | `<NO-CARRIER,…,UP>` | idem |
| `nmcli` | unavailable | unavailable |

## 3. Le contrôle négatif

- **Admin UP** : le drapeau `IFF_UP` (0x1) est présent dans `flags = 0x1003` et `ip -d link` montre
  `UP` — ce n'est donc **pas** une interface laissée down. L'hypothèse précédente tombe.
- **Pas de carrier** : `carrier = 0` et `NO-CARRIER` — le lien physique n'est pas établi.
- **`phys_state` = Disabled** : le port mlx4 ne voit **ni module ni lien** ; c'est le point à
  confirmer côté NIC.
- **L'asymétrie** : côté FPGA, l'AOC **répond** (ACK) et **déclare le 40GBASE-CR4** ; côté NIC, le
  port ne voit rien. Le problème est donc **au bout NIC** (module mal enfiché, absent, ou port
  désactivé par le firmware), pas au bout FPGA.

## 4. Ce qui pourrait le rendre faux

- **La sémantique de `phys_state`** : « Disabled » peut signifier « module absent » ou « port
  désactivé par le firmware » ; sans `dmesg` (root) ni `ethtool -m`, on ne tranche pas.
- **Les lectures root manquent** : `ethtool -m` (le module vu par le NIC), `dmesg` (les messages
  mlx4 au chargement), `ethtool -S` (les compteurs), `ip link set` (l'admin).
- **L'AOC côté NIC n'est pas vérifié physiquement** : c'est la seule lecture qui manque, et elle
  demande des yeux (ou root).
- **Le débit « 4X QDR »** est la chaîne IB du mlx4 même en mode Ethernet ; il ne prouve pas le 40G
  Ethernet, seulement la capacité du port.

## 5. La suite

1. **Côté NIC (root)** : `ethtool -m p6p1` (le module), `dmesg | grep mlx4`, `ethtool -S p6p1`.
2. **Physique** : vérifier que l'AOC est bien enfiché dans le port du NIC (et non seulement côté
   FPGA).
3. **PCS** : si le NIC voit le module et que le lien reste down, la configuration PCS/MAC de la
   carte.
