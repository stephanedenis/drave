# La NIC 2×40G est en place — x8 Gen3, deux ports 40G, aucun lien

> **Le chiffre.** La carte est une **Mellanox ConnectX-3 Pro MCX314A-BCCT** à `0000:a1:00.0`,
> **x8 Gen3** (`8,0 GT/s × 8`), **NUMA 1**, deux ports **40GBASE-CR4/SR4** ; elle est dans le slot
> de l'ancienne Radeon (**Slot1_CPU2**). Les deux liens sont **down** (`carrier 0`, **0 octet**,
> **0 paquet**) : le 40G n'est **pas** prouvé — la PHY 40G des cartes FPGA n'émet pas encore.
>
> **Ligne de roadmap** : A5.4 · **Porte** : **G6a** (NIC énumérée et caractérisée) — **G6b** (lien,
> echo, débit) attend **G3** (PHY 40G). **JSON** : [`nic-40g-hauru.json`](nic-40g-hauru.json) ·
> **Plan** : [`plan-4-fpga-40g.md`](../docs/implantation/plan-4-fpga-40g.md).

## 1. Le dispositif

- **Hôte** : Hauru, noyau 7.3.0-1 (SUSE), le 2026-12-10 à 12 h 47 HNE.
- **Lecture** : `lspci -s a1:00.0`, `/sys/bus/pci/devices/0000:a1:00.0/*`, `/sys/class/infiniband/mlx4_0/*`,
  `rdma link show`, `/usr/sbin/ethtool` (hors `PATH`), `/usr/sbin/ibstat`, `/proc/net/dev`.
- **Ce que la mesure ne fait pas** : aucun test de bande passante, aucun autotest, aucune lecture
  du module optique — les trois demandent **root**, refusé sans mot de passe (`ethtool -t` :
  « Operation not permitted »).
- **Contexte** : les quatre cartes FPGA sont dans le rig, joignables en **1 GbE** à `10.42.0.21`
  (`ssh rig`, clé dédiée ; **3 FT232H sur 4** répondent en JTAG — [fiche
  d'accès](rapport-rig-acces-jtag.md)) ; les deux AOC sont branchés entre la NIC et les extrémités
  de la boucle (**câblage B**, un AOC par port).

## 2. Les chiffres

| fait | valeur | source |
|---|---|---|
| Modèle | ConnectX-3 Pro **MCX314A-BCCT**, sous-système `15b3:0006`, HCA **MT4103** | `lspci` |
| PCIe | **x8 Gen3** : `current_link_speed` 8,0 GT/s, `current_link_width` 8 ; `max_link_width` **8** (la carte) contre **16** (le root port) | sysfs |
| Slot et NUMA | root port `a0:02.0` (**Slot1_CPU2**), **node 1**, CPU 10–19 et 30–39 | sysfs |
| Débit PCIe | **7,88 Go/s bruts** (8 GT/s × 8 × 128/130), **≈ 6,4 Go/s utiles** | calcul |
| Driver / firmware | `mlx4_en` **4.0-0** ; firmware **2.43.7028** | `ethtool -i`, `ibstat` |
| Ports | `p6p1` (`mlx4_0/1`) et `p6p2` (`mlx4_0/2`), Ethernet, `rate` 40 Gb/s | sysfs, `rdma link` |
| Modes annoncés | **40000baseCR4/SR4** (+ 56G, 10G, 1G) | `ethtool` |
| État des liens | **DOWN / physical_state DISABLED** pour les deux ; `carrier 0` ; **0 octet**, **0 paquet** | sysfs, `/proc/net/dev` |
| Budget du ring | le pipeline `2 × 40G` tient : **4,8 Go/s par sens** sous les 6,4 Go/s du x8 ; l'agrégation des deux ports dans le **même sens** (9,6 Go/s) ne tient pas | calcul |

**Ce que le x8 ferme.** La question ouverte du plan — « x8 ou x16 ? » — est **close** : la carte est
**x8 par construction** (`max_link_width` 8), le x16 du slot ne peut pas être exploité. Le montage
`B` reste viable en **pipeline** : l'hôte émet sur le port 1 et reçoit sur le port 2, soit
**4,8 Go/s dans chaque sens PCIe**. Il ne peut pas émettre 4,8 Go/s sur les deux ports à la fois.

## 3. Le contrôle négatif

- **Aucun octet.** `rx_bytes = tx_bytes = 0` et `carrier 0` sur les deux ports : le chemin 40G n'a
  **rien** transporté. Le « 40G » de cette fiche est une **capacité**, pas un débit.
- **Témoin positif.** Le 1 GbE de contrôle fonctionne (le rig répond à `10.42.0.21`) : la pile
  réseau de l'hôte et le câble de contrôle ne sont pas en cause.
- **Le x8 n'est pas une dégradation du slot.** Le root port offre **x16** ; c'est l'endpoint qui
  plafonne à **x8**. Sans cette comparaison, on aurait pu lire le x8 comme un problème de slot.
- **Non mesuré, donc non conclu** : l'autotest de la NIC (refusé sans root), la présence des
  modules AOC (`ethtool -m` refusé), le débit réel (aucun lien).

## 4. Ce qui pourrait le rendre faux

- **La présence des AOC n'est pas prouvée par le logiciel.** `physical_state DISABLED` est
  cohérent avec une cage vide **ou** avec un lien non établi ; la lecture du module demande root.
  La fiche s'appuie sur le branchement constaté, pas sur une lecture de l'EEPROM.
- **La cause du `down` n'est pas isolée.** Elle peut être l'absence de PHY 40G côté FPGA (attendue),
  un AOC **retourné** (les câbles actifs sont directionnels), ou un connecteur mal enfoncé. Le
  premier lien (G6b) départagera.
- **Le débit utile de 6,4 Go/s** est une estimation (en-têtes de TLP, ACK) ; le **6,5 Go/s** du plan
  est le DMA mesuré du design de référence FPGA, pas une mesure de cette NIC.
- **Le taux du port 2 est ambigu.** `ibstat` affiche `Rate: 40` pour le port 1 et **`10`** pour le
  port 2, alors que le `rate` sysfs vaut **40** pour les deux et que les deux annoncent les mêmes
  modes. À relire au premier lien ; si le port 2 reste à 10G, le ring est asymétrique.
- **Le slot est déduit.** `a1:00.0` était la Radeon dans le plan ; la Radeon n'est plus énumérée, la
  NIC occupe le même bus. Aucun `dmidecode` (root) n'a confirmé le numéro physique du slot.

## 5. La suite

1. **G3 — la PHY 40G** : `ring_phy` (PRBS, 4 × 10,3125 Gbps par port) sur deux cartes, DAC de
   boucle, BER < 1e-12 sur 1e12 bits/voie. Les entrées du design sont connues : refclk
   **644,53125 MHz** (`CLK_QSFP_OSC`, `T7/T6`) et les 16 broches XCVR des deux QSFP (QSF de
   référence, commentées) ; 64b/66b.
2. **G6b — le lien hôte** : quand les cartes émettent, les deux ports doivent monter en 40G ; echo,
   puis débit. C'est le premier moment où la NIC et les AOC sont prouvés ensemble.
3. **À vérifier au premier lien** : le sens A/B des deux AOC, le taux réel du port 2, et la
   correspondance physique `NIC port 1 → SP-1 P0`, `SP-4 P1 → NIC port 2`.
