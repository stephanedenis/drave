# Plan — les quatre FPGA, le ring 40G et Hauru

> **Résumé —** Les quatre Storey Peak du rig sont **programmables** (**3/4 JTAG au 14/12** : `1-3.2` HS ; 4/4 le 10/12) mais **aucune n'est
> énumérée en PCIe** : le rig n'expose que le PEG0, occupé par sa NIC. Le **ring 40G est donc le seul
> chemin de données** vers les quatre cartes, et la **NIC 2 ports de Hauru** en est la porte. **La NIC
> est installée (10/12)** : Mellanox ConnectX-3 Pro **MCX314A-BCCT**, **x8 Gen3** (la carte est x8 par
> construction), **NUMA 1**, deux ports 40GBASE-CR4/SR4 — mais **aucun lien up** : la **PHY 40G
> émet depuis le 11/12** sans que le carrier monte (0/2 liens, refclk/calibration sans verrou, NIC sans CDR).
> Le câblage **B** (anneau à 5 nœuds, 3 DAC + 2 AOC, 2 × 40G) est **câblé**.
> Le plan : quatre rôles par étage (ring, workers K1/K2, modèle S3/S4, bus) ; **une image par
> fonction**, un ID de nœud par énumération ; les portes **G0–G10**, avec **G6 scindé** en G6a (NIC
> énumérée, fait le 10/12) et G6b (lien, echo, débit, après G3).
>
> **Ligne de roadmap** : A5.4 · **Statut** : NIC en place et câblée ; PHY 40G construite (11/12),
> carrier 0 ; `ring_phy` + DAC/CDR sont le prochain verrou ; **état au 14/12 : 3/4 JTAG** (`1-3.2` HS)
> · **Date** : 2026-12-10.
> **Glossaire** : [FPGA](../theorie/glossaire/entrees/fpga.md) · [QSFP+](../theorie/glossaire/entrees/qsfp.md) · [PE](../theorie/glossaire/entrees/pe.md).

## 1. Le point de départ

### 1.1 Ce qui est mesuré

| fait | valeur | source |
|---|---|---|
| Les quatre cartes | Stratix V GS D5, **172 600 ALM**, **1 963 M20K** (4,9 Mo), **4 Go DDR3** (9,66 Go/s lecture), 2 Hard IP PCIe x8, **2 × QSFP+ 40GbE**, FT232H, flash 256 Mbit | `FPGA-Stratix-V/docs/carte-storey-peak.md` |
| Programmation JTAG | **4/4**, 42,84–42,88 s par carte, 0 erreur, SVF `otma_bringup.svf` (**design 2 HIP x8** de référence, 53 874 245 o ; le dossier `work/x1` est un nom de log, pas un design x1) | [session 36134aff](../../journal/sessions/36134aff-e81f-4541-890f-1e7d15a7d59f/rapport.md) (05/12) |
| Énumération PCIe | **0/4** ; seul le PEG0 `00:01.0` est visible, occupé par la NIC Realtek en **x1** ; les root ports PCH `00:1c.*` sont absents | même session · `equipment-rig/docs/pcie-slots.md` · `bios-rig.md` |
| Hauru (T7910) | deux slots ×16 Gen3 sur le CPU2 (NUMA 1) ; **Slot1_CPU2 porte la NIC `a1:00.0`** (la Radeon retirée), les 4 NVMe `a2–a5` sur les root ports `a0:03.0–.3` ; **Slot2_CPU2 à vérifier** (s'il est libre, la carte labo y va sans riser) ; les GPU sont sur le CPU1 | `multicartes.md` · `lspci` du 10/12 |
| La NIC (10/12) | **Mellanox ConnectX-3 Pro MCX314A-BCCT**, `a1:00.0`, **x8 Gen3** (`max_link_width` 8 = la carte, root port x16), **NUMA 1** (CPU 10–19/30–39), 2 ports **40GBASE-CR4/SR4**, `mlx4_en` 4.0-0, firmware 2.43.7028 ; **2/2 liens down**, 0 octet | [fiche](../../reports/rapport-nic-40g-hauru.md) |
| Les câbles | **2 AOC QSFP+ 40G OM2 3 m** (câble actif, pas de modules séparés) ; branchés sur la boucle (B) le 10/12 | confirmation du 07/12 |
| Le 40G | 4 voies × 10,3125 Gbps par port, 64b/66b, **≈ 4,8 Go/s utiles** par lien, **full-duplex** | `carte-storey-peak.md` |
| Le 40G n'est pas apprivoisé | **aucun exemple public** sur cette carte ; le design de référence ne garde que l'**I2C** des QSFP, les broches XCVR sont commentées ; pas de MAC/PCS 40G dans le dépôt | `references/pp-sp-reference-design/project/otma_bringup.qsf` · `journal-bringup.md` |
| La licence | Quartus Prime **Standard 21.1** ; licence `~/.altera.quartus/license.dat` **validée le 07/12** : `safe_idle` compile **0 erreur** (24 Mo, 1:56) | `quartus_env.sh` · `safe_idle` (07/12) |
| Le fit du natif | **3,61 Mo** de poids mesurés pour le 11 M ; **M1 calculé** : **4,40 Mo** à fenêtre 256 (**89,7 %** M20K), **5,09 Mo** à 512 ; le 73 M ferait ~18 Mo à 2 bits | [stratégies](strategies-fpga.md) § 10 · `work/cout_fpga.py` · [listes 12 M](../../reports/listes-natif-12m.json) |
| Le débit dense | GPU **29,37 G év/s** contre **19,3 G** projetés pour quatre cartes : le FPGA ne gagne pas le débit | [rapport GPU scatter](../../reports/rapport-gpu-scatter.md) |
| La trace | **16,6 Mo** par passe de 128 jetons, soit **130 Ko/jeton** ; à 10–40 k tok/s, **1,3–5,2 Go/s** | [rapport flux A6.2](../../reports/rapport-flux-a6.2.md) |

### 1.2 Ce qui n'est pas établi

- Le **sens A/B** des deux AOC (certains câbles actifs sont directionnels) et la **présence** des
  modules : `ethtool -m` demande root ; `physical_state DISABLED` ne tranche pas. La **largeur PCIe**
  est close : la carte est **x8 native**, le root port x16 ne peut pas être exploité ; le pipeline
  (4,8 Go/s par sens) tient, l'agrégation des deux ports dans le même sens (9,6 Go/s) non.
- **Le premier lien 40G** : il ne peut pas être mesuré avant que la PHY des cartes n'émette (G3) ;
  la boucle d'un AOC entre les deux ports de la NIC n'est plus possible sans défaire B.
- Les **DAC de boucle** : 40GBASE-CR4 passif, longueurs, nombre (4 ?). Les deux AOC, eux, sont connus.
- L'**alimentation** des quatre cartes dans le rig : la carte est alimentée par le slot (pas
  d'auxiliaire dans le BOM), **75 W max** ; un slot x1 ne garantit que 25 W par spec. Les quatre
  cartes doivent être dans des slots/risers x16 correctement câblés en 12 V.
- La **tenue du lien 40G** (BER, deskew des 4 voies) et la **largeur PCIe** réelle du slot de la NIC
  sur Hauru (2 × 40G = 9,6 Go/s ; un slot x8 Gen3 plafonne à ~6,5 Go/s utiles).
- Le **fit M1** : **4,40 Mo** calculés à fenêtre 256 (89,7 % M20K), **à la limite** ; le **fit Quartus**
  reste à faire ; 5,09 Mo à 512. Le découpage S4 s'il échoue.

### 1.3 La conséquence

Les quatre cartes sont **au rig** (les quatre FT232H du rig les programment ; Hauru n'en voit
aucune). Le rig est un **plan de contrôle et une alimentation**, pas un hôte de calcul : Celeron
G1840, 8 Go, aucun disque, 1 GbE, et un seul port PCIe visible. En l'état, les quatre cartes n'y
sont **pas** un chemin PCIe de données. Le ring est le **bus** ; le JTAG est la **programmation** ;
le 1 GbE est le **contrôle**. Hauru apporte le calcul hôte et la porte 40G.

## 2. Huit ports, six câblages

### 2.1 La convention

Chaque carte a deux ports QSFP+, notés **P0** (ouest) et **P1** (est). Un **lien** relie un port de
chaque extrémité ; il est **full-duplex** (4 voies TX + 4 voies RX). L'ordre du ring est :

**Hauru → carte 0 → carte 1 → carte 2 → carte 3 → Hauru**.

Les quatre cartes offrent **8 ports** ; la NIC offre **2 ports**. Un anneau de 5 nœuds consomme
**5 liens × 2 extrémités = 10 ports** : 8 côté FPGA, 2 côté NIC. C'est le seul câblage qui utilise
**tous** les ports sans switch.

Les deux AOC sont des **câbles actifs** : le QSFP+ est serti, il n'y a **pas de module** à choisir ;
3 m d'OM2 est très en deçà de la portée 40GBASE-SR4. Vérifier le **sens A/B** s'il est marqué (un
câble actif directionnel ne se retourne pas).

### 2.2 Les options

| option | liens | câbles | ports FPGA | ports NIC | hôte | carte-à-carte | quand |
|---|---|---|---|---|---|---|---|
| **A — anneau fermé 4 cartes** | 4 | 4 DAC 40G | 8/8 | 0/2 | aucun (1 GbE/JTAG) | oui | **avant la NIC** : la PHY et le forwarding sans hôte ; remplacé par B depuis le 10/12 |
| **B — anneau 5 nœuds, Hauru au seam** | 5 | **3 DAC + 2 AOC QSFP+ 40G OM2 3 m** | 8/8 | **2/2** | oui, 2 × 40G | oui | **câblé le 10/12** : la NIC ferme la boucle |
| **C — chaîne, Hauru à un bout** | 4 | 3 DAC + 1 AOC | 7/8 | 1/2 | oui, 1 × 40G | oui (retour par la chaîne) | si un seul AOC est prêt ; 1 port FPGA de secours |
| **D — étoile 40G via switch** | 5+ | 4 DAC + 1 AOC + switch | 8/8 (switch 9+) ou 4/8 (switch 5) | 1/2 | oui, 1 × 40G | via le switch | repli si le ring ne tient pas ; switch ≥ 5 ports (12 idéal) |
| **E — étoile 4×10G (breakout)** | 8 | 2 breakout côté NIC + 8 liens 10G | 8/8 | 8/8 logiques | oui, 8 × 10G | non (tout passe par l'hôte) | repli si la PHY 40G résiste : le PCS 10G est un hard IP |
| **F — passerelle PCIe (1 carte dans Hauru)** | 4 | 2 DAC + 2 AOC | 8/8 | 0/2 | **PCIe x8 (6,5 Go/s)** | oui | **suspendu** : la carte labo n'a pas de slot ; la NIC occupe Slot1_CPU2 ; Slot2_CPU2 à vérifier |
| **G — F+ (labo + NIC)** | 5 | 3 DAC + 2 AOC | 8/8 | 2/2 | **PCIe x8 (NIC) + x8/x16 (labo)** | oui | **conditionnel** : la NIC occupe Slot1_CPU2 (x8) ; la labo irait dans **Slot2_CPU2** s'il est libre — sans riser ; le riser x8x4x4 ne sert que si Slot2 est occupé |

**Ce que coûte chaque option.**

- **A** ne donne **aucun** chemin vers Hauru : les cartes se parlent, l'hôte ne voit que le 1 GbE.
  C'est le bon banc pour la PHY, pas pour l'application.
- **B** est le seul montage **symétrique** : l'hôte est un nœud du ring, avec **deux** liens 40G
  (un à chaque bout de la chaîne). Il peut faire un **pipeline unidirectionnel** (TX port 1 → cartes →
  RX port 2) ou utiliser les deux sens pour **2 × 4,8 Go/s** et la **redondance** : un AOC coupé
  laisse une chaîne que l'hôte atteint encore par l'autre port. Le **4e DAC** devient le secours.
- **C** est B avec un seul AOC : l'hôte est à un bout, le retour se fait par la chaîne ; un port
  FPGA reste libre, mais une coupure isole le côté opposé.
- **D** troque le ring contre un switch : any-to-any, plus simple à router, mais un point de panne,
  du coût et de la latence. À garder si le protocole de ring s'enlise.
- **E** est le repli **le plus sûr** : le PCS 10G est un hard IP Stratix V, il n'y a **pas de deskew
  de 4 voies** à réussir. En revanche, chaque port QSFP+ doit être câblé en breakout (4×10G), un
  seul lane par lien est utilisé côté carte, et la carte ne parle plus directement à ses voisines :
  tout passe par l'hôte. Débit : **10G par lien**, pas 40G.
- **F** est **suspendu** : la NIC a pris Slot1_CPU2 (la Radeon est retirée, l'écran sur un Quadro)
  et les 4 NVMe restent sur leurs root ports ; il reste à savoir si **Slot2_CPU2** est libre. Le
  PCIe reste un bon canal d'instrumentation **en principe** ; la **NIC** est passée avant.

### 2.3 La recommandation

1. **B est en place (10/12)** : la NIC est dans Slot1_CPU2, les deux AOC vont aux extrémités de la
   boucle ; **aucun lien n'est up** tant que la PHY des cartes n'émet pas. La chaîne est :
   **NIC port 1 → AOC → SP-1 P0 ; SP-1 P1 → DAC → SP-2 P0 ; SP-2 P1 → DAC → SP-3 P0 ; SP-3 P1 → DAC
   → SP-4 P0 ; SP-4 P1 → AOC → NIC port 2**. Hauru est le nœud 0 et l'énumérateur.
2. **La boucle d'un AOC entre les deux ports de la NIC n'est plus possible** sans défaire B : le
   premier test qui prouve la NIC et les AOC ensemble est **G6b**, après **G3**. L'autotest et la
   lecture des modules demandent root ; ils n'ont pas été faits.
3. **A reste le banc de la PHY** : deux cartes + un DAC suffisent pour G3, sans refaire B (on
   débranche localement le lien voulu) ; le ring 4 cartes (G5) se fait sur A ou B.
4. **Replis** : **C** si un seul AOC est disponible ; **E** si la PHY 40G ne tient pas dans le
   budget ; **D** seulement si le ring ne peut pas être mis au point sans switch.
5. **F / F+** : à réactiver si **Slot2_CPU2** est libre (la carte labo y va **sans riser**) ou si un
   slot x8/x16 se libère ; la NIC passe **avant** la carte labo. Le runbook du § 10 reste écrit pour
   ce jour-là.
6. **F+ riser (07/12, historique)** : la **Radeon retirée**, le **riser 2×NVMe** en **x8x4x4**
   dans Slot1_CPU2 (NIC **x8** + 2 NVMe ×4), la carte labo dans Slot2_CPU2 (x8). **Le 10/12 rend le
   riser inutile si Slot2_CPU2 est libre** : la NIC occupe Slot1_CPU2 entière et les 4 NVMe sont
   restés sur leurs root ports `a0:03.x` ; CPU2 : **8 (NIC) + 16 (4 NVMe) = 24 voies**, 16 libres.
   La NIC est à **x8** : le pipeline 2 × 40G tient (4,8 Go/s par sens), pas le 9,6 Go/s
   bidirectionnel. À vérifier : Slot2_CPU2 libre, `LnkSta` de la labo.

### 2.4 Le schéma

![Trois panneaux de câblage — anneau fermé, anneau à cinq nœuds avec Hauru, étoile 4×10G — et les quatre rôles par étage ; la passerelle PCIe est conditionnelle (riser)](../schemas/fpga-ring-4-cartes.svg)

## 3. Le rôle des quatre cartes

### 3.1 Le principe

Les quatre cartes sont **identiques du point de vue logiciel** (même IDCODE, pas de numéro de série
USB, pas d'USERCODE distinct). Le rôle n'est **pas** une propriété de la carte : c'est une
**image** (le bitstream) plus un **ID de nœud** attribué à l'exécution par énumération. Les
étiquettes `SP-1`…`SP-4` ne servent qu'à la maintenance et à la cartographie des FT232H.

### 3.2 Les étages

| étage | SP-1 | SP-2 | SP-3 | SP-4 | hôte | porte |
|---|---|---|---|---|---|---|
| **0 — ring** | nœud 1 | nœud 2 | nœud 3 | nœud 4 | contrôle 1 GbE/JTAG | 4 hops, 0 CRC |
| **1 — workers** | worker K1/K2 | worker K1/K2 | worker K1/K2 | worker K1/K2 | dispatcher/collecteur | 16 300 documents, bit-exact |
| **2a — S3** | natif 11 M | réplique | réplique | réplique | requêtes | PPL au CPU |
| **2b — S4** | embedding + attention L0–Lk | attention Lk–Lm | attention Lm–Ln + FFN | sortie + sampling | source/puits | PPL au CPU, bit-exact |
| **3 — bus** | ingress + codec `liste-h` | K1 + identité RSN | K2 + dispersion | trace + rejeu + egress | source/puits, trace | 16,6 Mo/passe, rejeu |

**Étage 0 — le ring nu.** Même image `ring_node` sur les quatre cartes ; pas de rôles applicatifs.
Chaque carte émet un heartbeat avec un compteur de hops ; on lit les compteurs par le **registre de
debug JTAG** (pas par PCIe). C'est la porte de la PHY et du forwarding.

**Étage 1 — les workers (le premier usage utile).** Les quatre cartes prennent **le même** noyau
(K1 : distance L2 V14 ; K2 : Bellman-Ford §334 ; ou l'OCR) et se partagent les 16 300 documents.
L'hôte dispatche et collecte ; le ring sert d'étoile à travers lui, mais les trames traversent
réellement les cartes (un envoi vers la carte 2 passe par 0 et 1), donc le forwarding est exercé.
C'est le workload qui a le moins de dépendances : ni fit, ni pipeline ; le lien hôte ne sert qu'à
dispatcher et collecter.

**Étage 2 — le modèle.** La décision est **M1** :

- si le fit du 11 M est **≤ 4,4 Mo** (marge prudente 3,7 Mo), **S3** : le modèle tient sur **une**
  carte ; les trois autres sont des **répliques** (S5) pour le débit et le batch. Les quatre images
  sont identiques ; l'hôte équilibre.
- si le fit échoue, ou si la cible est le 34 M/73 M, **S4** : un pipeline de quatre étages. Le
  découpage se mesure en **octets et en événements**, pas en nombre de couches : l'attention pèse
  **84 %** de l'arithmétique et **42 %** des octets, le FFN creux **6 %** et **15 %**. Un découpage
  « une couche sur quatre » serait déséquilibré.

**Étage 3 — le bus matériel.** C'est l'usage le plus distinctif du ring : les quatre cartes sont les
nœuds du **bus d'événements**. `SP-1` décode `liste-h` et vérifie l'en-tête ; `SP-2` calcule
l'identité RSN (SHA-256 + produit de premiers) et K1 ; `SP-3` fait K2 et la dispersion ; `SP-4`
écrit la trace, la rejoue et sort vers Hauru. Le flux A6.2 est le banc : **16,6 Mo par passe de 128
jetons**. À 40 k tok/s, cela fait **5,2 Go/s**, au-dessus d'un lien 40G : il faut **compresser**
(`liste-h` est déjà **×2,10**) ou répartir sur les deux ports de l'hôte.

### 3.3 La décision

**Le GPU garde le débit dense** (29,37 contre 19,3 G év/s) ; les quatre cartes ne sont pas un
accélérateur de matrices. Leur valeur est ailleurs : **résidence** (16 Go de DDR3, 4 mémoires
indépendantes), **énergie** (~8,3 nJ/év projeté), **déterminisme**, **distribution** et **bus**.
L'ordre des étages suit la valeur et les dépendances : **1** (ingestion, sans fit) → **2** (modèle,
après M1) → **3** (bus, après la PHY et le protocole). L'étage 3 est la raison de garder le ring
même si le modèle reste au GPU.

## 4. La programmation

### 4.1 La chaîne

| pièce | état | remarque |
|---|---|---|
| Quartus Prime **Standard 21.1** | installé | seule édition qui compile Stratix V ; le device commercial le plus proche est `5SGSMD5K1F40C1` |
| Licence `.dat` | **validée (07/12)** | `safe_idle` compile 0 erreur ; 24 Mo ; 1:56 ; aucune image bloquée |
| JTAG FT232H | **4/4** (le 10/12) | OpenOCD 0.12, `interface/ftdi/um232h.cfg`, `ftdi_location` ; 2–6 MHz, ~43 s/carte ; `1-3.1`…`1-3.4` répondent (`0x029070dd`) ; le port `1-3.2` est revenu après rebranchement |
| `safe_idle` | en flash | aucun PCIe, aucun QSFP ; évite le blocage du POST ; image de secours |
| `otma_bringup.svf` | en SRAM | design **2 HIP x8** (référence) ; 52 Mo, md5 `a067f1ea…c4e490` ; le dossier `work/x1` est un nom de log |
| script `build_x8.sh` | disponible | design de référence 2 HIP x8 ; le hack 2-HIP n'est nécessaire que pour x8x8 |
| Flash 25Q256A | sauvegardée | **SP-4 a une image d'usine différente** : ne jamais restaurer le JIC d'une autre carte |

### 4.2 Les images

| image | contenu | cartes | média | porte |
|---|---|---|---|---|
| `safe_idle` | aucun PCIe, aucun QSFP, 2 LED | 4 | flash | POST |
| `pcie_x1` | squelette ; **aucun bitstream** | — | — | — |
| `pcie_x8` | 2 HIP x8 (référence) — **SVF + JIC prêts** | 1 (Hauru) | SRAM/flash | **G2** |
| `ring_phy` | XCVR 4 × 10,3125G, PRBS, compteurs | 2 | SRAM | **G3** |
| `ring_mac` | PCS + MAC simple + FCS + crédits + compteurs | 2 | SRAM | **G4** |
| `ring_node` | routeur de ring, énumération, forwarding, debug JTAG | 4 | SRAM → flash | **G5** |
| `ring_gateway` | `ring_node` + PCIe x8 + DMA + registres d'instrumentation | 1 (labo, Hauru) | SRAM → flash | **G2b/G5** |
| `worker` | `ring_node` + K1/K2 | 4 | flash | **G6** |
| `native` | `ring_node` + PE événementiel + lecteur DDR3 | 4 | flash | **G7** |
| `bus` | `ring_node` + codec, RSN, trace, rejeu | 4 | flash | **G8** |

### 4.3 La procédure

1. **Compiler sur Hauru**, jamais sur le rig (Celeron, 8 Go, pas de disque). Produire le `.sof`,
   puis le `.svf` (SRAM) et le `.jic` (flash).
2. **Copier** le SVF sur le rig (`/tmp`, tmpfs 3,9 Go), vérifier le **md5**.
3. **Cartographier** les FT232H (`1-3.1`…`1-3.4` le 05/12 ; le **10/12**, les quatre répondent —
   `1-3.2` après rebranchement ; les chemins changent après un rebranchement) vers les étiquettes
   `SP-1`…`SP-4`, et l'écrire dans `FPGA-Stratix-V/docs/inventaire-cartes.md`.
4. **Décharger `ftdi_sio`** si nécessaire ; programmer en **SRAM** d'abord, à 6 MHz ; vérifier
   l'IDCODE `0x029070dd`.
5. **Vérifier** : LEDs de largeur de lien, compteurs JTAG, `lspci -d 1414:` pour la carte visible.
6. **Écrire en flash** seulement après la porte SRAM ; garder `safe_idle` comme image dorée ;
   tester un cycle power ; garder la reprise JTAG.
7. **Ne jamais** programmer les quatre cartes avec une image qui pilote le PCIe/QSFP avant d'avoir
   vérifié le slot et l'alimentation. **Ne jamais** restaurer le JIC d'une autre carte.

La commande de programmation SRAM (celle du 05/12, 6 MHz, 43 s par carte) :

```bash
openocd -f interface/ftdi/um232h.cfg \
  -c "ftdi_location 1-3.1" -c "adapter speed 6000" -c "transport select jtag" \
  -c "jtag newtap auto0 tap -irlen 10 -expected-id 0x029070dd" \
  -c "init" -c "svf -quiet /tmp/otma_bringup.svf" -c "exit"
```

### 4.4 L'identité et le nœud

Pas de numéro de série exploitable : l'IDCODE est le même, le FT232H n'a pas de serial, l'USERCODE
n'est pas gravable par Quartus 21.1. Le ring résout le problème **à l'exécution** :

- l'hôte envoie une trame `discover` sur son port 1 ; chaque carte ajoute son **hop** et relaie ;
  l'hôte la reçoit sur son port 2 et connaît l'ordre ;
- l'hôte envoie `set_id` ; chaque carte adopte son ID ;
- **une seule image** pour les quatre cartes ; l'identité vient du **ring**, pas de la flash.

Repli si l'énumération n'est pas prête : un octet de nœud dans un secteur réservé de la flash, ou
l'UART du FT232H. À éviter : un bitstream par carte (quatre compilations, quatre images à gérer).

### 4.5 Le logiciel hôte

- NIC **dans Slot1_CPU2** (fait le 10/12) ; buffers et threads épinglés sur le **node 1**
  (`numactl --cpunodebind=1 --membind=1`) ; les GPU sont sur le node 0, donc le QPI se paie.
  La carte est **x8 Gen3 native** (`max_link_width` 8) : 8 GT/s × 8 × 128/130 ≈ **7,9 Go/s bruts**,
  **≈ 6,4 Go/s utiles**. Le **pipeline** (TX port 1 4,8 + RX port 2 4,8) tient à **4,8 Go/s par
  sens** ; les deux ports dans le **même sens** (9,6 Go/s) ne tiennent pas. Le x16 du slot est
  inutilisable : c'est la carte qui plafonne.
- **DPDK** (mlx4 PMD) ou **AF_XDP** ; trames Ethernet brutes avec un **EtherType dédié**, pas d'IP.
  `ethtool` est dans `/usr/sbin`, hors `PATH` ; l'autotest et `-m` demandent root.
  `testpmd`/`l2fwd` d'abord, puis un `ringctl` (enumerate, echo, stats, reset, loopback, PRBS).
- Le ring : en-tête (version, src, dst, type, seq, len), **CRC32**, **crédits par lien**,
  **store-and-forward**, heartbeat, compteurs. Le lien est full-duplex : les deux sens peuvent
  tourner, ce qui donne la redondance et les 2 × 4,8 Go/s de l'hôte.
- Le **registre de debug JTAG** est indispensable : les trois cartes sans PCIe ne se diagnostiquent
  que par là.

### 4.6 Ce qu'on ne fait pas

- Pas de **x8x8** sans preuve de bifurcation de la plateforme ; un seul HIP x8 suffit.
- Pas de **100G** sur le FPGA : la carte est 40G (4 × 10,3125).
- Pas de **PCIe** pour les trois cartes invisibles : le ring et le JTAG sont les chemins.
- Pas de **flash** avant la porte SRAM ; pas de JIC d'une autre carte.
- Pas de **S4** avant M1 ; pas de RTL du modèle avant le fit.

## 5. Les portes

| porte | mesure | seuil | contrôle négatif |
|---|---|---|---|
| **G0 — licence** | `safe_idle` compile | **fait le 07/12** : 0 erreur, 24 Mo, 1:56 | sans `.dat`, le compile échoue |
| **G1 — M1** | fit du 11 M | **calcul 4,40 Mo** (89,7 %) à 256 ; fit Quartus à faire | 5,09 Mo à 512 ; le 4,20 Mo de poids ne tient pas |
| **G2 — PCIe x8** | **conditionnel (F+ riser)** ; `lspci -d 1172:00a7` (référence) et `-d 1414:` (usine), `LnkSta` | x8 Gen3, DMA ~6,5 Go/s | l'image x1 n'existe pas ; une carte en PCH ne s'énumère pas |
| **G2b — opérateur PCIe** | **conditionnel (F+ riser)** ; `event_pe` + `event_reader` + DDR3 sur la carte labo, listes réelles | bit-exact vs CPU, DMA 6,5 Go/s | mauvaise liste/opcode refusé ; compteur faux |
| **G3 — PHY 40G** | PRBS sur 2 cartes, 4 voies | BER < 1e-12 sur 1e12 bits/voie | DAC débranché → lien down ; voies inversées → erreurs |
| **G4 — MAC** | trames entre 2 cartes | 0 CRC, débit ~4,8 Go/s | FCS corrompu rejeté ; mauvais dst rejeté |
| **G5 — ring 4 cartes** | F (lab + 3 rig) ou A (4 au rig) | 4 hops, 0 CRC, compteurs | lien coupé → détection ; doublon/reordre comptés |
| **G6a — NIC énumérée** | `lspci`, sysfs, `ibstat`, `rdma link` | **fait le 10/12** : x8 Gen3, 2 ports 40G, NUMA 1 | 2/2 liens down, 0 octet → le 40G n'est pas prouvé |
| **G6b — lien hôte** | B, 3 DAC + 2 AOC ; les ports montent quand les cartes émettent (après G3/G5) | 2 ports up, echo, 4,8 Go/s/port | un AOC coupé → l'autre côté reste atteignable ; AOC retourné → lien down |
| **G7 — workers** | 16 300 documents K1/K2 | bit-exact vs CPU | mauvaise table/opcode refusé |
| **G8 — modèle** | S3 ou S4 | PPL au CPU, bit-exact | étage retiré → divergence |
| **G9 — bus** | trace 16,6 Mo/passe | rejeu déterministe | liste corrompue → identité RSN refusée |
| **G10 — flash** | cycle power | l'image revient, `safe_idle` récupérable | JIC d'une autre carte refusé |

Les portes **G0–G5 et G2b** ne dépendent **pas** de la NIC ; **G6b** dépend de **G3** (PHY) et de
**G5** (ring). Le programme des prochaines semaines est donc **G3 d'abord** : la PHY 40G est le
chemin critique, et la NIC est déjà en place.

## 6. L'ordre (la NIC n'est pas sur le chemin critique)

| phase | moment | travail | porte |
|---|---|---|---|
| **P0** | fait, sauf G3 | **licence faite** ; **M1 calculé** ; JTAG 3/4 (14/12 ; 4/4 le 10/12) ; **PRBS 40G sur 2 cartes à faire** ; **G2/G2b conditionnels** | G0–G5 (hors G2) |
| **P1** | **en cours (10/12)** | **NIC installée** (G6a fait) et **B câblé** ; **G3** (PHY) d'abord, puis **G5** (ring), puis **G6b** (lien, echo, débit) | G3–G6 |
| **P2** | après P1 | quatre workers K1/K2 | G7 |
| **P3** | après M1 | S3 (4 répliques) ou S4 (4 étages) | G8 |
| **P4** | après P2/P3 | bus : codec, RSN, K1/K2, trace, rejeu | G9 |

**Pourquoi cet ordre.** La NIC ne sert qu'à **G6** et elle est **déjà en place** (10/12) ; elle ne
peut pas être prouvée seule tant que les cartes n'émettent pas. Le **chemin critique est la PHY
40G** (G3), puis le ring (G5), puis le lien (G6b). Le PCIe de Hauru n'est plus un préalable : la
carte labo attend un slot (Slot2_CPU2 à vérifier). Le rig n'a qu'un seul port visible, occupé par sa
NIC, et le déplacer ferait perdre le SSH/PXE : le PCIe du rig n'est pas une option.

## 7. Les risques

| risque | pourquoi | parade |
|---|---|---|
| **Licence** | aucune nouvelle image sans `.dat` | G0 d'abord ; sinon, le plan se limite au SVF x1 existant |
| **PHY 40G** | aucun exemple public ; le ref design n'a que l'I2C ; pas de MAC/PCS | PRBS 2 cartes ; PCS 10G hard IP ; repli **E** (4×10G) |
| **AOC / PCIe** | AOC directionnel (A/B) et module non lisible sans root ; 3 m impose le rig à côté de Hauru ; la carte est **x8 native** (pas de x16) : 6,4 Go/s utiles, donc le pipeline oui, les deux ports dans le même sens non | vérifier le sens A/B au **premier lien** (G6b) ; `ethtool -m` avec root ; `LnkSta` déjà lu (10/12) |
| **Alimentation** | 4 × 75 W ; un slot x1 ne garantit que 25 W | slots/risers x16 câblés 12 V ; mesurer les rails ; ventilation |
| **Slot Hauru** | la NIC occupe Slot1_CPU2 (x8) ; la carte labo n'a pas de slot ; F/F+ se disputent le second | vérifier **Slot2_CPU2** : s'il est libre, la labo y va **sans riser** (NIC x8 + labo x8/x16) ; sinon, riser 2×NVMe x8x4x4 |
| **PCIe du rig** | seul PEG0 visible ; PCH absents ; la NIC l'occupe | ne pas compter sur le PCIe ; x8 sur Hauru ; JTAG ; ring |
| **Identité** | pas de serial ; les FTDI changent de chemin | étiquettes + cartographie ; ID par énumération |
| **Débit de la trace** | 5,2 Go/s > 4,8 Go/s à 40 k tok/s | compresser (`liste-h` ×2,10) ou répartir sur 2 ports |
| **Fit M1** | 11,8 M/512 non quantifié | M1 avant le RTL ; S4 si échec |
| **73 M** | sa PPL ne reproduit pas | ne pas en faire la cible ; 11 M/34 M d'abord |
| **Logiciel hôte** | driver, DPDK, crédits, debug | `testpmd` d'abord ; `ringctl` ; compteurs JTAG |

## 8. Les questions à trancher

1. **Les AOC** : sont-ils marqués A/B (directionnels) ? Le sens NIC → carte est-il le bon ? Le
   driver est `mlx4_en` 4.0-0 ; **DPDK (mlx4 PMD) ou AF_XDP** ? (L'ancien DPDK supporte mlx4 ; le
   noyau expose XDP natif sur `mlx4_en` — à mesurer.)
2. **La largeur PCIe — close (10/12)** : x8 Gen3, et c'est la **carte** qui plafonne
   (`max_link_width` 8) ; le x16 du root port est inutilisable. Le pipeline tient.
3. **Les DAC de boucle** : 40GBASE-CR4 passif, longueurs, nombre (4 ?).
4. **Les cartes dans le rig** : quels slots/risers, alimentation 12 V, ventilation ?
5. **La licence Quartus** : **faite (07/12)** ; `safe_idle` compile.
6. **La priorité** : **G3 (PHY 40G)** d'abord ; puis G5 (ring) ; le bus et l'ingestion K1/K2 après.
7. **Le rig** : BIOS accessible (root ports PCH, USB 3.0), NIC USB de secours ?
8. **Un switch 40G** est-il disponible pour le repli D ?
9. **Le slot de Hauru** : **Slot2_CPU2 est-il libre ?** (le 10/12, l'écran est sur un Quadro, la
   Radeon est retirée, la NIC a pris Slot1_CPU2). Si oui, la carte labo y va **sans riser** ; sinon,
   le **riser 2×NVMe x8x4x4** reste la voie. Les 4 NVMe sont-ils le FlexBay ou un carrier ?
10. **La carte labo** : la **NIC est passée avant** ; F/F+ ne reviennent qu'après G3/G5.

## 9. Le PCIe comme canal d'E/S et d'instrumentation

**Oui, et ce n'est pas qu'une porte de bring-up.** Avant la NIC, c'est le **seul** chemin hôte↔FPGA à
haute bande passante : **6,5 Go/s** en x8 Gen3 (le débit du design de référence), contre **125 Mo/s**
pour le 1 GbE du rig et **4,8 Go/s** pour un lien 40G. Une carte dans Hauru changerait donc le
régime — mais **Hauru n'a pas de slot libre** (§ 9.5) : le canal est décrit pour le jour où un slot
se libère.

### 9.1 F — la passerelle PCIe (suspendue)

| lien | câble |
|---|---|
| Hauru ↔ carte labo (Slot2_CPU2) | **PCIe x8 Gen3, 6,5 Go/s** |
| carte labo P0 → R1 P0 | AOC 40G |
| R1 P1 → R2 P0 | DAC 40G |
| R2 P1 → R3 P0 | DAC 40G |
| R3 P1 → carte labo P1 | AOC 40G |

Quatre cartes : **une dans Hauru, trois dans le rig** ; l'anneau est fermé par la carte labo ; l'hôte
n'est **pas** un nœud du ring, il est derrière la carte labo par PCIe. Câbles : **2 DAC + 2 AOC** ; le
4e DAC et les 2 ports NIC restent libres. La carte labo est la **passerelle** : elle forwarde entre
le PCIe et le ring ; sa DDR3 (4 Go, 9,66 Go/s) absorbe l'écart 6,5 vs 4,8.

### 9.2 Ce que ça débloquerait (quand un slot est libre)

1. **Le premier opérateur complet** : l'hôte envoie des listes DRVF par DMA, la carte labo exécute
   `event_pe` + `event_reader` + la DDR3, l'hôte relit le résultat et le compare au CPU. C'est la
   porte d'A5.4 (« même résultat que le CPU, mesuré en événements et en temps ») **sans** ring.
2. **L'instrumentation** : compteurs du PE, du lecteur, de la DDR3, du ring ; trace A6.2 ; rejeu ;
   lecture des registres par BAR/DMA. La carte labo voit passer **toutes** les trames du ring
   (store-and-forward) : c'est une sonde.
3. **Le logiciel hôte** : le même `ringctl` avec un backend **PCIe** puis un backend **40G** ; le
   driver, les crédits, l'énumération, les compteurs se développent sur le PCIe, pas sur le ring. En
   F, le backend PCIe parle à la carte labo, qui **proxy** le ring (elle est le nœud 0).
4. **Le ring avec un hôte** : F est déjà un anneau 4 cartes avec un chemin hôte ; il valide le
   forwarding, l'ID de nœud, le CRC et les compteurs avant la NIC.
5. **Le 40G en parallèle** : les 3 cartes du rig suffisent pour le PRBS 40G sur 2 cartes et le MAC ;
   la carte labo n'est pas nécessaire pour G3/G4. La PHY 40G reste le chemin critique ; la campagne
   PCIe ne doit pas le retarder.

### 9.3 F+ — garder le PCIe après la NIC (suspendu : deux slots)

Si la **Radeon** de Slot1_CPU2 peut être retirée (l'écran passe sur un Quadro RTX 5000) **et** si
Slot2_CPU2 est libre, Hauru pourrait garder la carte labo **et** la NIC. Ce n'est pas le cas
aujourd'hui : il faudrait **deux** slots, et Hauru n'en a pas.

- Slot1_CPU2 : carte labo, PCIe x8 ; Slot2_CPU2 : NIC 2 × 40G.
- Ring à 5 nœuds : **NIC port 1 → DAC → lab P0 ; lab P1 → AOC → R1 P0 ; R1 P1 → DAC → R2 P0 ; R2 P1
  → DAC → R3 P0 ; R3 P1 → AOC → NIC port 2**.
- Câbles : **3 DAC + 2 AOC** ; le 4e DAC reste le secours.
- L'hôte a **deux** chemins : PCIe x8 vers la carte labo (6,5 Go/s, instrumentation, gros transferts)
  et 2 × 40G vers le ring (9,6 Go/s agrégés, données distribuées). La carte labo est un nœud du ring
  **et** une sonde PCIe.

**B ou F+ ?** B est plus simple (quatre cartes au rig, pas de Radeon à toucher) ; F+ garde le
side-channel et la carte labo comme sonde. La décision se prend **après** la campagne pré-NIC, avec
la mesure de ce que le PCIe a rapporté. Le plan par défaut reste B ; F+ est l'option riche.

### 9.4 Les limites

- **Une seule carte** : le PCIe est point-à-point ; les trois autres cartes restent au rig et ne sont
  joignables que par le ring (ou le JTAG). Le PCIe ne remplace pas le ring distribué.
- **La carte quitte le rig** : F a 3 cartes au rig, pas 4 ; le ring reste à 4 nœuds (lab + 3).
- **Le slot est celui de la NIC** : Slot2_CPU2 ; la campagne PCIe a une **échéance** : l'arrivée de
  la NIC. La carte labo retourne au rig (B) ou passe en Slot1_CPU2 (F+, Radeon retirée).
- **3 m d'AOC** : la carte labo dans Hauru doit être à moins de 3 m du rig (deux AOC) ; sinon, une
  longueur supérieure.
- **La PHY 40G reste le risque n° 1** : le PCIe est du connu (design de référence, 6,5 Go/s) ; il ne
  teste pas le QSFP+.

### 9.5 La contrainte de slot — et ce qu'il en reste le 10/12

**Le 07/12**, Hauru n'avait **pas** de slot libre : le CPU2 portait la Radeon (Slot1_CPU2) et les
4 NVMe (a2–a5) ; le riser 2×NVMe **x8x4x4** était la seule façon de caser NIC + NVMe + labo.
**Le 10/12, la Radeon est retirée et la NIC occupe Slot1_CPU2** (x8, sa largeur native) ; les
4 NVMe sont restés sur leurs root ports `a0:03.0–.3`. Le bilan des voies CPU2 devient
**8 (NIC) + 16 (4 NVMe) = 24**, soit **16 libres** : si **Slot2_CPU2** est libre, la carte labo y
va **sans riser** et F+ redevient possible (NIC x8 + labo). Le riser ne sert plus que si Slot2 est
occupé. Dans les deux cas la NIC est à **x8** : le pipeline 2 × 40G tient (4,8 Go/s par sens), pas
le 9,6 Go/s bidirectionnel.

## 10. G2 — conditionnel (F+ riser)

**Le runbook est prêt ; il devient conditionnel avec le riser.** Au 07/12 : licence validée
(`safe_idle` 0 erreur), SVF x8 prêt (52 Mo, md5 `a067f1ea…c4e490`), JIC x8 et `safe_idle` générés
(33 Mo chacun), driver présent (`references/pp-sp-linux-driver`), M1 calculé à 4,40 Mo (89,7 %).
Le déclencheur est le **riser 2×NVMe x8x4x4** : Radeon retirée, riser dans Slot1_CPU2 (NIC x8 +
2 NVMe), labo dans Slot2_CPU2 ou le slot NVMe libéré, 4 NVMe au CPU2. À vérifier : BIOS x8x4x4,
riser, déplacement du NVMe, `LnkSta`.

### 10.1 Les cinq gestes

1. **Couper** l'alimentation de Hauru et du rig.
2. **Retirer la Radeon**, installer le **riser 2×NVMe** dans Slot1_CPU2, y placer le NVMe CPU1
   (et un second si utile), puis la **NIC** sur le x8 du riser.
3. **Sortir SP-1 du rig**, l'insérer dans **Slot2_CPU2** (x8) ou dans le **slot NVMe libéré**.
4. **Brancher** le câble USB-B du FT232H de la carte sur un port USB 2.0 de Hauru.
5. **Rallumer**, vérifier le **BIOS x8x4x4**, les root ports, `lspci -d 1172:00a7` et le `LnkSta`.

### 10.2 Le carrefour du root port

Hauru n'énumère un root port de slot que si un endpoint est présent au POST. Avec `safe_idle` en
flash, il n'y en a pas : le root port de Slot2_CPU2 peut être **absent**, et un `rescan` ne le créera
pas (leçon du rig, 05/12).

- **A — SRAM, si le root port est visible** : `lspci -t` montre le pont du slot ; on programme le x8
  en SRAM, on rescanne.
- **B — flash, si le root port est absent** : on écrit le x8 dans la flash (endpoint au POST), on
  coupe l'alimentation, on rallume. C'est la voie **probable** : le T7910 a déjà énuméré la carte
  d'usine x8 dans Slot1_CPU2.

La flash de la carte est sauvegardée (`backups/storey-peak-factory-20261201-1521.jic` pour SP-1) ;
`safe_idle.jic` est généré ; le retour est possible. **Ne jamais** écrire le JIC d'une autre carte
(SP-4 a une image d'usine différente).

### 10.3 Les commandes

```bash
# 0. état
lspci -t
lsusb | grep -i 0403
lspci -d 1172:00a7 ; lspci -d 1414:          # référence Altera ; usine Microsoft

# A. SRAM (root port visible)
cd ~/GitHub/FPGA-Stratix-V && source tools/quartus_env.sh
FTDI_LOCATION=<bus>-<port> SPEED=6000 \
  bash tools/jtag_program_svf.sh work/x1/otma_bringup.svf
echo 1 | sudo tee /sys/bus/pci/rescan
lspci -d 1172:00a7
lspci -vv -s <bus>:00.0 | grep -E 'LnkCap|LnkSta'

# B. flash (root port absent)
SFL=$HOME/intelFPGA/21.1/quartus/common/devinfo/programmer/sfl_enhanced_01_029070dd.sof
bash tools/quartus_pgm_otma.sh -m jtag -o "p;$SFL"                       # ~4 min
bash tools/quartus_pgm_otma.sh -m jtag -o "pv;work/x1/otma_bringup.jic"  # ~24 min
# couper l'alimentation, rallumer, puis :
lspci -d 1172:00a7

# C. driver et DMA
cd references/pp-sp-linux-driver
make
sudo insmod pp_sp_pcie.ko
sudo ./pp_sp_test
dmesg | tail -20
```

**Ce qu'on lit** : la carte doit former **x8 Gen3** ; le driver doit *prober* `1172:00a7` (sous-device
`1a2:1` ou `1a2:2`) ; `pp_sp_test` doit générer et relire les échantillons DMA. Le `LnkSta` et le
débit DMA (attendu ~6,5 Go/s) sont les deux chiffres du jour.

### 10.4 Ce que le jour 1 ne fait pas

- **Pas l'opérateur** : `event_pe`/`event_reader` sont des RTL autonomes ; il faut l'image
  `ring_gateway` (wrapper Avalon/DMA) pour G2b. C'est le chantier suivant, quelques jours.
- **Pas le 40G** : la PHY se teste sur deux cartes du rig, en parallèle, avec un DAC.
- **Pas la flash des trois autres** : elles restent `safe_idle` au rig ; seule la carte labo est
  concernée.

## 11. Mise à jour du 2026-12-10 — la NIC est dans Hauru, la boucle est fermée par l'hôte

**Ce qui est mesuré** (fiche : [rapport-nic-40g-hauru](../../reports/rapport-nic-40g-hauru.md)).

| fait | valeur |
|---|---|
| La carte | **Mellanox ConnectX-3 Pro MCX314A-BCCT**, `0000:a1:00.0`, sous le root port `a0:02.0` |
| Le slot | **Slot1_CPU2** (celui de la Radeon, retirée) ; **NUMA 1**, CPU 10–19/30–39 ; les GPU restent sur le CPU1 |
| Le PCIe | **x8 Gen3** (`8,0 GT/s × 8`) ; `max_link_width` **8** = la carte, root port **x16** — le x16 est inutilisable |
| Les ports | `p6p1` et `p6p2`, **40GBASE-CR4/SR4** (+ 56G/10G/1G), `mlx4_en` 4.0-0, firmware 2.43.7028 |
| L'état | **2/2 liens down**, `carrier 0`, **0 octet**, **0 paquet** ; `physical_state DISABLED` |
| Le câblage | **B** : deux AOC aux extrémités de la boucle, la NIC au seam |

**Ce que ça change.**

1. **G6a est fait** : la NIC est énumérée, à sa largeur native, sur le bon nœud NUMA. **G6b** (lien,
   echo, débit) reste à faire et dépend de **G3** : la PHY 40G des cartes n'émet pas encore, donc
   aucun lien ne peut monter. La boucle d'un AOC entre les deux ports de la NIC — le test unitaire
   du plan — n'est plus possible sans défaire B ; le premier test qui prouve NIC + AOC ensemble est
   G6b.
2. **La question du x8 est close** : la carte est **x8 par construction**, le x16 du slot ne peut pas
   être exploité. Le pipeline `2 × 40G` tient à **4,8 Go/s par sens** (sous ≈ 6,4 Go/s utiles) ;
   les deux ports dans le **même sens** (9,6 Go/s) ne tiennent pas.
3. **Le slot de la carte labo se rouvre** : la Radeon est partie, les 4 NVMe sont restés sur
   `a0:03.x`, la NIC prend 8 voies ; si **Slot2_CPU2** est libre, F+ (labo + NIC) ne demande plus de
   riser. À vérifier.
4. **Le chemin critique ne bouge pas** : c'est la **PHY 40G** (G3). La NIC n'est plus un préalable,
   elle est un récepteur qui attend.

**Le prochain geste — le 40G (G3/G4).** Les entrées du design sont maintenant connues :

- **refclk 644,53125 MHz** (`CLK_QSFP_OSC`, `T7/T6`) — c'est la refclk du 10,3125 Gbps, donc du 40G ;
- **16 broches XCVR** dans le QSF de référence, commentées : QSFP0 TX `U4/R4/N4/L4`, RX `V2/T2/P2/M2` ;
  QSFP1 TX `J4/G4/E4/C4`, RX `K2/H2/F2/D2` (`1.5-V PCML`) ;
- **4 voies × 10,3125 Gbps** par port, **64b/66b**, **deskew** : le PCS 40G, pas un PRBS par lane.

**La voie du 40GBASE-R (10/12).** Quartus 21.1 Standard livre l'IP **`alt_eth_40g_100g/40gbe`**
avec des **exemples Stratix V** (`alt_e40_avalon_top_sv`) et un **JTAG-to-Avalon master**
(`common/alt_e40_jtag_avalon.qsys`) : le PCS/MAC 40G, le deskew des 4 voies et l'observabilité
sont fournis. C'est la voie de **G3/G4** : il reste à **remapper les broches QSFP** (le QSF de
référence) et à remplacer le **CFP** de l'exemple par les deux cages QSFP+. L'observabilité vient
du **JTAG Avalon** (compteurs PCS/MAC) **et de la NIC** (lien up, `rx_errors`), sans PRBS en
fabric. `altera_10gbaser_phy` (par lane) reste le repli si le PCS 40G ne passe pas.

**Le 11/12, le 40G est construit.** L'IP **`alt_e40_e100`** (MAC & PHY, 40GbE, **4 × 10,3125**,
refclk 644,53125) **tient** dans la D5 : **18 366 cellules**, fit **3:49**, **QSFP1/B2R**
(`T7/T6`) ; elle se programme sur **4/4** cartes. Le lien reste **down** (0/2 ports NIC,
`Disabled`) : l'**AOC côté NIC** est la première chose à vérifier
([fiche](../../reports/rapport-ring-40g-phy.md)). Le bitstream est en **évaluation limitée**
(l'IP 40G n'est pas dans la licence Quartus).

**L'opération.** Compiler sur Hauru (Quartus 21.1 Standard), copier le SVF sur le rig (`/tmp`),
programmer en SRAM par le FT232H. **Le 10/12, l'accès est opérationnel** : `ssh rig`
(`lab@10.42.0.21`) avec la clé dédiée `equipment-rig/secrets/id_ed25519_rig`, `sudo -n` autorisé ;
**4 cartes sur 4** répondent en JTAG (`1-3.1`…`1-3.4`, `0x029070dd`) ; le port `1-3.2` est
revenu après rebranchement ([fiche](../../reports/rapport-rig-acces-jtag.md)). G3 et G5 sont
possibles.

**À confirmer au premier lien** : le sens A/B des deux AOC, le taux réel du port 2 (`ibstat` affiche
40 pour le port 1 et 10 pour le port 2, le `rate` sysfs 40 pour les deux), et la correspondance
physique `NIC port 1 → SP-1 P0`, `SP-4 P1 → NIC port 2`.

## Voir aussi

- [Les stratégies FPGA](strategies-fpga.md) — P0/P1/P2, M0/M1, S1–S6, le fit et les coûts.
- [A5.4 — l'opérateur FPGA complet](../pilotage/backlog/A5.4-fpga.md) — la ligne, les pièces, les décisions.
- [Le format des flux](format-flux.md) · [le format `liste-h`](format-liste-h.md) · [le format RSN](format-rsn.md).
- [Le modèle natif](../theorie/modele-natif.md) · [l'architecture native](../theorie/architecture-native.md).
- [La roadmap](../pilotage/roadmap.md) · [les ressources](../methode/ressources.md) · [les résultats](../methode/resultats.md).
- [Le bilan multi-matériel](../../reports/bilan-multi-materiel.md) · [le rapport GPU scatter](../../reports/rapport-gpu-scatter.md) · [le flux A6.2](../../reports/rapport-flux-a6.2.md).
- `FPGA-Stratix-V/docs/carte-storey-peak.md` · `multicartes.md` · `inventaire-cartes.md` · `toolchain.md` (dépôt local).
- `equipment-rig/docs/pcie-slots.md` · `bios-rig.md` · `hardware.md` (dépôt local).
