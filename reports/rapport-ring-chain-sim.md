# Trois nœuds en chaîne : découverte, routage par destination et lien coupé — 4/4

> **Le chiffre.** **4 cas sur 4** passent : la **découverte** (une trame diffuse dont chaque nœud
> inscrit l'ID) rend la liste **[1, 2, 3]**, le **routage par destination** consomme la trame au bon
> nœud (`dst=2` → n2, `dst=3` → n3), et le **lien coupé** entre n2 et n3 empêche la trame
> d'arriver. Compteurs : n1 fwd 4, n2 fwd 3 / local 1, n3 fwd 1 / local 1. Le banc 8/8 de
> `ring_node` **repasse 8/8** après l'ajout.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`ring-chain-sim.json`](ring-chain-sim.json) ·
> **RTL** : `FPGA-Stratix-V/rtl/ring_node.sv` · **banc** : `FPGA-Stratix-V/tb/tb_ring_chain.sv`.

## 1. Le dispositif

- Trois `ring_node` (**ID 1, 2, 3**) câblés en chaîne : l'hôte → n1 (P0), n1 (P1) → n2 (P0),
  n2 (P1) → **lien activable** → n3 (P0), n3 (P1) → observateur.
- **Découverte** : trame EtherType `0x88B5`, `dst=0xF`, type `1` (nibble bas de l'octet 14) ; chaque
  nœud inscrit son ID à l'octet **22 + hop**, puis `hop+1`, `ttl−1`, et forwarde. La liste tient
  dans le premier beat (octets 22..31) — **10 nœuds** au plus.
- **Routage** : `dst == NODE_ID` → consommée (compteur `local`), pas de transmission.
- **Lien coupé** : un `link_en` qui met à zéro le flux n2→n3.
- Simulateur Icarus Verilog 13.0, sans licence.

## 2. Les cas

| # | attendu | obtenu |
|---|---|---|
| 1 | découverte `dst=15, type=1, ttl=8` → liste **[1,2,3]**, `hop=3`, `ttl=5` | **PASS** |
| 2 | `dst=2` → n1 forward, **n2 consomme**, n3 ne voit rien | **PASS** |
| 3 | `dst=3` → n1, n2 forward, **n3 consomme** | **PASS** |
| 4 | **lien n2→n3 coupé** → la découverte n'arrive pas à n3 | **PASS** |

## 3. Le contrôle négatif

- **Lien coupé** : la trame est émise par n1 et n2, mais **rien n'arrive** à n3 (`m_done=0`) ; le
  compteur `n3_fwd` reste à 1 (la découverte du cas 1).
- **Consommation locale** : `dst=2` ne produit **aucune** trame sur la sortie n3 ; `n2_local=1`.
- **Le même octet de destination** est vérifié dans la trame reçue, pas seulement le compteur.
- **La non-régression** : le banc 8/8 (forward, TTL, diffusion, transparence, trame courte) repasse
  **8/8** après l'ajout de la découverte.

## 4. Ce qui pourrait le rendre faux

- **Simulation, pas matériel** : le RTL n'a pas encore tourné sur la Stratix V.
- **Liste limitée à 10 nœuds** (octets 22..31 du premier beat) : suffisant pour 5, insuffisant
  au-delà — l'ajout dans le deuxième beat n'est pas géré.
- **Chaîne logique** : les nœuds sont câblés directement, sans MAC/PHY ni FCS ; le vrai ring passe
  par les 40G.
- **Le format est le nôtre** : `0x88B5`, type 1, liste à l'octet 22 — des choix, pas une norme.

## 5. La suite

1. **Le lien 40G** (le verrou) : AOC côté NIC, carte des registres MAC/PCS.
2. **Le ring 5 nœuds** : 4 cartes + la NIC, la découverte réelle, le TTL, la destination.
3. **Le FIFO de sortie** (le buffer unique perd une trame si la sortie est occupée).
