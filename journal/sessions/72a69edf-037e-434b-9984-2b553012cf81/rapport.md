# Session 72a69edf — Planification rôles et programmation FPGA

> **Journaux :** [le jour](../../2026-12-07/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `72a69edf-037e-434b-9984-2b553012cf81` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-07 09:25 |
| Durée | 5.9 h |
| Tours | 6 |
| Messages | 157 |
| Appels d'outils | 226 |
| Fichiers touchés | 7 |
| Commandes | 83 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — planifie le rôle des 4 fpga et leur programmation. plusieurs options de configuration des ports 40gbps sont possible. j'ai des cables pour faire une boucle des 4 cartes. Dans quelques semaines une carte réseau Akozony2x94zhv7r sera ajouté à hauru et j'ai les cables fibre optique pour tout relier

**Tour 2** — la carte sera 2 × 40G, les fibres sont 40G QSFP+ AOC OM2, 3m

**Tour 3** — on avait aussi parlé d'utilisé le pcie comme canal d'entrée-sortie et instrumentation. Est-encore utile, surtout qu'on n'a pas encore la NIC pour hauru (quelques semaines encore)

**Tour 4** — go

**Tour 5** — Hauru n'a pas de slot de disponible et pas assez de voies libres pour un raiser, il me semble

**Tour 6** — sur le cpu1, il y a une carte nvme qui pourrait aller sur un module raiser pcie 2xnvme compatible avec les modes x4x4x4x4,x8x4x4,x8x8,x16

## 2. Déroulé, étape par étape

### Tour 1 — planifie le rôle des 4 fpga et leur programmation. plusieurs options de configuration des ports 40gbps sont possible. j' … [176 caractères tronqués]

*84 appels d'outils.* Actions notables :

- bash — List repository root and docs
- grep
- bash — Check dates, doc sizes, adjacent hardware repos
- read
- bash — List rig docs, FPGA work artifacts, doc sizes
- bash — Grep rig docs for FPGA slot placement
- bash — Grep for K1/K2 and hardware bus references
- web_search
- bash — Inspect live PCIe, FTDI, network on hauru
- bash — Check git status, schema dir and doc tools
- bash — List FPGA repo and find 40G/QSFP sources
- bash — Show FPGA repo tree and RTL files
- bash — Inspect 40G chain in reference design
- bash — Grep QSFP mentions in safe_idle and bringup journal
- … et 54 autres

**Synthèse produite :**

⏵ Plan 4 FPGA prêt : câblage, rôles, programmation et portes

**1. Le câblage : ne ferme pas la boucle avec les 4 DAC.**

Les 4 cartes offrent **8 ports QSFP+**, la NIC en offre **2**. Le seul montage qui utilise tout sans switch est un **anneau à 5 nœuds** : `Hauru → SP-1 → SP-2 → SP-3 → SP-4 → Hauru`. Il consomme **3 DAC + 2 fibres** ; le 4e DAC reste le secours.

| option | câbles | ports | ce que ça donne |
|---|---|---|---|
| **A — anneau fermé 4 cartes** | 4 DAC | 8/8 FPGA, 0/2 NIC | phase 0 : valide la PHY et le ring **sans** la NIC ; Hauru ne voit rien |
| **B — anneau 5 nœuds, Hauru au seam** | **3 DAC + 2 fibres** | 8/8 FPGA, 2/2 NIC | **cible** : Hauru est un nœud, 2 × 40G, redondance, le 4e DAC = secours |
| **C — chaîne, Hauru à un bout** | 3 DAC + 1 fibre | 7/8 FPGA, 1/2 NIC | si une seule fibre est prête ; 1 port FPGA libre, pas de boucle |
| **E — étoile 4×10G (breakout)** | 2 breakout + 8 liens 10G | 8/8 FPGA, 8/8 logiques | repli si la PHY 40G résiste : PCS 10G en dur, mais 10G par lien et tout passe par l'hôte |
| **D — étoile 40G via switch** | 4 DAC + switch + 1 fibre | 8/8 (switch 9+) ou 4/8 | any-to-any, mais un point de panne et du coût |

**Pourquoi B.** L'hôte a **deux** liens 40G, un à chaque extrémité de la chaîne : il peut faire un **pipeline unidirectionnel** (TX port 1 → cartes → RX port 2) ou utiliser les deux sens pour **2 × 4,8 Go/s** et la redondance. Une fibre coupée laisse une chaîne que Hauru atteint encore par l'autre port. Le quatrième DAC, que tu as, devient le secours — il ne sert qu'en cas de remplacement.

**Avant la NIC, fais A** : quatre DAC, anneau fermé, on valide la PHY, l'énumération et le forwarding sans dépendre de la carte réseau. **Si la PHY 40G ne tient pas**, E est le repli le plus sûr : le PCS 10G est un hard IP Stratix V, il n'y a pas de deskew de 4 voies à réussir.

**2. Les rôles : par étage, pas par carte.**

Les quatre cartes sont interchangeables (même IDCODE, pas de serial, pas d'USERCODE distinct). Le rôle = **une image + un ID de nœud** attribué à l'exécution par énumération du ring ; les étiquettes `SP-1`…`SP-4` ne servent qu'à la maintenance.

| étage | SP-1 | SP-2 | SP-3 | SP-4 | Hauru | porte |
|---|---|---|---|---|---|---|
| **0 — ring** | nœud 1 | nœud 2 | nœud 3 | nœud 4 | contrôle JTAG | 4 hops, 0 CRC |
| **1 — workers** | worker K1/K2 | worker K1/K2 | worker K1/K2 | worker K1/K2 | dispatcher | 16 300 documents, bit-exact |
| **2a — S3** | natif 11 M | réplique | réplique | réplique 
… [3659 caractères tronqués]

### Tour 2 — la carte sera 2 × 40G, les fibres sont 40G QSFP+ AOC OM2, 3m

*19 appels d'outils.* Actions notables :

- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A5.4-fpga.md`
- bash — Regenerate SVG with AOC labels
- … et 5 autres

**Synthèse produite :**

⏵ Câblage B figé : 3 DAC + 2 AOC, NIC 2×40G sur Hauru

**Le câblage exact.**

| lien | câble |
|---|---|
| Hauru NIC port 1 → SP-1 P0 | **AOC QSFP+ 40G OM2 3 m** |
| SP-1 P1 → SP-2 P0 | DAC 40G |
| SP-2 P1 → SP-3 P0 | DAC 40G |
| SP-3 P1 → SP-4 P0 | DAC 40G |
| SP-4 P1 → Hauru NIC port 2 | **AOC QSFP+ 40G OM2 3 m** |

Le 4e DAC reste le secours. L'ordre du ring est `Hauru → SP-1 → SP-2 → SP-3 → SP-4 → Hauru` ; Hauru est le nœud 0 et l'énumérateur.

**Ce que ça confirme.** Les AOC sont des **câbles actifs** : pas de modules QSFP+ à acheter, le connecteur est serti, et 3 m d'OM2 est très en deçà de la portée 40GBASE-SR4. La NIC 2×40G est compatible avec les cages QSFP+ des cartes. Le câblage **B** n'est plus une hypothèse : c'est la cible.

**Deux points à vérifier, pas bloquants.**

1. **Le sens A/B des AOC.** Certains câbles actifs sont directionnels ; s'ils sont marqués `A`/`B`, ne les retourne pas. Un AOC inversé ne casse rien : le lien ne monte pas.
2. **La largeur PCIe du slot de la NIC.** 2 × 40G = 80 Gbps. Un **x16 Gen3** porte les deux ports à pleine vitesse ; un **x8** suffit pour le pipeline unidirectionnel du modèle (4,8 Go/s dans chaque sens), mais plafonne le bidirectionnel à ~6,5 Go/s utiles. À lire dans `LnkSta` après installation.

**Le premier test NIC, avant de toucher au ring.** Branche **un seul AOC en boucle entre les deux ports de la NIC** (port 1 ↔ port 2), vérifie que les deux liens montent en 40G et fais un `testpmd`/`ethtool` ; ensuite seulement, mets les deux AOC vers SP-1 et SP-4. Ça sépare un problème de NIC d'un problème de PHY FPGA.

**La séquence ne change pas ; elle se précise.**

`G0` licence → `G1` M1 → `G2` x8 sur Hauru → `G3` PRBS 40G sur 2 cartes (DAC) → `G4` MAC → `G5` ring fermé 4 cartes (A) → `G6` boucle NIC + câblage B → `G7` workers → `G8` modèle → `G9` bus.

La NIC n'intervient qu'à **G6**. Les prochaines semaines sont donc **G0–G5** : licence, M1, x8 sur Hauru (une carte dans le Slot2_CPU2 **avant** la NIC, puis retour au rig), PRBS 40G sur deux cartes, ring fermé. Le x8 sur Hauru évite de déplacer la NIC du rig et de perdre le SSH.

**Mis à jour dans le dépôt.** Le plan [`docs/implantation/plan-4-fpga-40g.md`](docs/implantation/plan-4-fpga-40g.md) (statut « câblage B confirmé », § 1, 2, 4, 5, 6, 7, 8), le schéma [`docs/schemas/fpga-ring-4-cartes.svg`](docs/schemas/fpga-ring-4-cartes.svg) (libellés AOC), et la fiche [`A5.4`](docs/pilotage/backlog/A5.4-fpga.md). `revue_documentation.py` et `verifier_schemas.py` pa
… [486 caractères tronqués]

### Tour 3 — on avait aussi parlé d'utilisé le pcie comme canal d'entrée-sortie et instrumentation. Est-encore utile, surtout qu'on n … [58 caractères tronqués]

*35 appels d'outils.* Actions notables :

- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A5.4-fpga.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A5.4-fpga.md`
- edit `/tmp/gen_svg.py`
- … et 19 autres

**Synthèse produite :**

⏵ PCIe conservé : passerelle F avant la NIC, side-channel F+ après

**Oui, et c'est probablement le meilleur usage des quelques semaines qui restent.** Le PCIe n'est pas qu'une porte de bring-up : avec une carte dans Hauru, il donne **6,5 Go/s** hôte↔FPGA, soit **plus qu'un lien 40G** (4,8 Go/s), et il ouvre le premier opérateur complet **sans** attendre la NIC.

**F — la passerelle PCIe (phase 0).** Une carte dans Hauru, trois au rig, l'anneau fermé par la carte labo :

| lien | câble |
|---|---|
| Hauru ↔ carte labo (Slot2_CPU2) | **PCIe x8, 6,5 Go/s** |
| labo P0 → R1 P0 | AOC 40G |
| R1 P1 → R2 P0 | DAC 40G |
| R2 P1 → R3 P0 | DAC 40G |
| R3 P1 → labo P1 | AOC 40G |

Câbles : **2 DAC + 2 AOC** ; le 4e DAC et les **2 ports NIC restent libres**. L'hôte n'est pas un nœud du ring : il est derrière la carte labo, qui est la **passerelle** et le **nœud 0**. Sa DDR3 (4 Go, 9,66 Go/s) absorbe l'écart 6,5 vs 4,8.

**Ce que ça débloque avant la NIC.**

1. **Le premier opérateur complet** : l'hôte envoie des listes DRVF par DMA, la carte labo exécute `event_pe` + `event_reader` + la DDR3, l'hôte relit et compare au CPU. C'est la porte d'A5.4 (« même résultat que le CPU, mesuré en événements et en temps ») sans ring.
2. **L'instrumentation** : compteurs du PE, du lecteur, de la DDR3, du ring ; trace A6.2 ; rejeu ; BAR/DMA. La carte labo voit passer **toutes** les trames (store-and-forward) : c'est une sonde.
3. **Le logiciel hôte** : le même `ringctl` avec un backend **PCIe** puis un backend **40G** ; le driver, les crédits, l'énumération se développent sur le PCIe. En F, le backend PCIe parle à la carte labo, qui proxy le ring.
4. **Le ring avec un hôte** : F est déjà un anneau 4 cartes avec un chemin hôte ; il valide le forwarding, l'ID de nœud, le CRC et les compteurs avant la NIC.
5. **Le 40G en parallèle** : les 3 cartes du rig suffisent pour le PRBS 40G sur 2 cartes et le MAC. La PHY 40G reste le chemin critique ; la campagne PCIe ne doit pas le retarder.

**Ce que ça ne remplace pas.** Le PCIe est **point-à-point, une carte** ; les trois autres ne sont joignables que par le ring (ou le JTAG). Il ne teste pas le QSFP+, qui reste le risque n° 1. Le ring distribué reste la cible, pas le PCIe.

**Après la NIC : B ou F+.**

- **B** (par défaut) : les quatre cartes au rig, **3 DAC + 2 AOC**, la NIC en 2 × 40G ; Hauru est un nœud du ring. Simple, pas de Radeon à toucher.
- **F+** (option riche) : la carte labo reste dans Hauru, la **Radeon libère Slot1_CPU2**, la 
… [1624 caractères tronqués]

### Tour 4 — go

*37 appels d'outils.* Actions notables :

- bash — Inspect Quartus env and licence files
- bash — Check Hauru cards and rig reachability
- bash — Check Quartus licence presence and diagnostic
- bash — Check rig FTDI, PCIe and tools over SSH
- bash — Read safe_idle build and x8 script
- bash — Test rig SSH and debug silent output
- bash — Compile safe_idle to test Quartus licence
- bash — Check host driver, event_pe and x1 skeleton
- bash — Inspect Storey Peak host driver
- bash — Check SVF and programming scripts
- bash — Check M1 cost/fit script availability
- bash — Read driver build and test usage
- bash — Run M0/M1 cost script
- bash — Check kernel headers and reference PCI IDs
- … et 23 autres

**Synthèse produite :**

⏵ G0 validé, x8/JIC prêts, M1 calculé : il reste 5 gestes physiques

**Le « go » a produit trois résultats concrets.**

1. **G0 — licence : validée.** `safe_idle` compile en **0 erreur** (24 Mo, 1:56) avec `~/.altera.quartus/license.dat`. La fiche A5.4 « bloquée par la licence » était périmée : ce n'est plus le blocage.
2. **G2 — le x8 est prêt.** Le SVF `work/x1/otma_bringup.svf` (52 Mo, md5 `a067f1ea…c4e490`) est le design **2 HIP x8 de référence**, pas un x1 : le dossier `work/x1` est un nom de log, et `pcie_x1/` n'a **aucun bitstream**. J'ai généré le **JIC x8** et le **JIC `safe_idle`** (33 Mo chacun) pour le repli flash. Le design de référence énumère en **`1172:00a7`** (Altera, sous-device `1a2:1/2`), pas en `1414` : c'est l'ID que le driver attend.
3. **G1 — M1 calculé.** `work/cout_fpga.py` donne **1,681 M événements/token** et un fit de **4,40 Mo à fenêtre 256 (89,7 % M20K)**, **5,09 Mo à 512**. Le 11 M ne tient donc qu'à **la limite**, avec la fenêtre 256 ; le point 512 et la variante 4,20 Mo (4,99 Mo) ne tiennent pas. Le **fit Quartus réel** reste à faire, mais la marge « 3,7 Mo » n'est pas là : S3 est **conditionnel**, S4 reste le repli.

**Ce qui manque : cinq gestes que je ne peux pas faire à ta place.**

1. Couper Hauru et le rig.
2. Sortir **SP-1** du rig (noter le slot et le `ftdi_location`), l'insérer dans **Slot2_CPU2** de Hauru (×16, NUMA 1).
3. Brancher le **USB-B du FT232H** de la carte sur Hauru.
4. Rallumer : le POST passe (la flash est `safe_idle`).
5. Me dire que c'est fait (ou me donner le `ftdi_location` et le root port).

**Le carrefour du root port.** Avec `safe_idle` en flash, aucun endpoint n'est présent au POST : le root port de Slot2_CPU2 peut être **absent**, et un `rescan` ne le créera pas (c'est la leçon du rig du 05/12). Deux voies, détaillées au §10 du plan :

- **A — SRAM** si `lspci -t` montre le pont du slot : programmer le x8, rescanner, `lspci -d 1172:00a7`.
- **B — flash** si le pont est absent : charger le SFL (~4 min), écrire le JIC x8 (~24 min), couper/rallumer ; l'endpoint est présent au POST et le root port s'énumère. C'est la voie probable — le T7910 a déjà énuméré la carte d'usine x8 dans Slot1_CPU2. La flash de SP-1 est sauvegardée (`storey-peak-factory-20261201-1521.jic`), `safe_idle.jic` est généré ; le retour est possible. **Jamais** le JIC d'une autre carte (SP-4 diffère).

Ensuite : `lspci -vv` → **x8 Gen3** ; `references/pp-sp-linux-driver` (`make`, `insmod`, `pp_sp_test`) → DMA attendu ~6,5 Go/s.
… [973 caractères tronqués]

### Tour 5 — Hauru n'a pas de slot de disponible et pas assez de voies libres pour un raiser, il me semble

*29 appels d'outils.* Actions notables :

- bash — Locate plan sections to suspend F/F+
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- bash — Read PCIe section start for suspension notes
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- … et 15 autres

**Synthèse produite :**

⏵ PCIe suspendu : pas de slot Hauru, le ring A et la PHY 40G reprennent

Tu as raison, et je corrige le plan : **Hauru n'a pas de slot PCIe libre**. Le CPU2 porte la Radeon (`a1:00.0`) et les 4 NVMe (`a2–a5`) ; il reste **8 voies au plus**, pas assez pour un riser, et les deux slots ×16 sont pris. Donc :

- **F et F+ sont suspendus.** F (une carte labo dans Hauru) et F+ (carte labo + NIC) demandent **deux** slots ; Hauru n'en a pas.
- **G2 et G2b sont suspendus.** Le x8 sur Hauru n'est pas possible ; le SVF, le JIC et le driver restent prêts pour le jour où un slot se libère (ou sur une autre machine).
- **La phase 0 redevient A** : anneau fermé 4 cartes, **4 DAC**, sans hôte. Le ring, la PHY et le forwarding se testent au **JTAG + LEDs + compteurs**. C'est exactement ce que tu as comme câbles.

**La réponse à ta question PCIe.** Il restait utile **en principe** — 6,5 Go/s, l'opérateur et l'instrumentation sans le ring — mais il n'est **pas disponible** : le slot est la ressource rare, et la **NIC le mérite plus que la carte labo**. Le PCIe n'est donc pas le chemin maintenant ; le chemin est le **ring 40G**, qui n'a besoin ni de Hauru ni de la NIC. Le JTAG reste l'instrument bas débit ; les compteurs du ring seront lisibles par le registre de debug JTAG.

**Le nouveau point critique : la NIC a-t-elle un slot ?** C'est la même contrainte, et elle menace l'installation prévue :

- la **Radeon HD 7750** est la candidate au retrait : l'écran peut passer sur un des deux **Quadro RTX 5000**, ce qui libère un ×16 et 16 voies. La NIC irait là, en x16, NUMA 1.
- les **4 NVMe** sont des données : à ne pas déplacer.
- le **Slot2_CPU2** est peut-être libre si les 4 NVMe sont le FlexBay et non un carrier ; à vérifier physiquement (`dmidecode -t slot`, et le manuel du T7910).
- **x8 ou x16 ?** Une NIC 2×40G en x8 Gen3 tient le **pipeline unidirectionnel** (4,8 Go/s dans chaque sens) mais pas les 9,6 Go/s bidirectionnels ; en x16, les deux ports sont pleins. Le `LnkSta` le dira.

Donc la question à trancher est : **Radeon retirée pour la NIC, ou Slot2_CPU2 libre ?** Si ni l'un ni l'autre, la NIC ne peut pas être installée sur Hauru, et il faudra un autre hôte 40G (ou attendre). Le plan le dit maintenant explicitement.

**L'ordre corrigé.**

`G0` licence **faite** → `G1` M1 **calculé (4,40 Mo, 89,7 %)** → **`G3` PRBS 40G sur 2 cartes du rig** → `G4` MAC → `G5` ring 4 cartes (A) → `G6` NIC (B, **quand elle aura un slot**) → `G7` workers → `G8` modèle → `G9` bus. **G2/G2b s
… [951 caractères tronqués]

### Tour 6 — sur le cpu1, il y a une carte nvme qui pourrait aller sur un module raiser pcie 2xnvme compatible avec les modes x4x4x4x … [17 caractères tronqués]

*22 appels d'outils.* Actions notables :

- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- bash — Locate slot suspension strings to update
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- bash — Read 9.5 and 10 for riser update
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md`
- bash — Locate suspension strings in A5.4, strategies, en-cours
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A5.4-fpga.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A5.4-fpga.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A5.4-fpga.md`
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A5.4-fpga.md`
- … et 8 autres

**Synthèse produite :**

⏵ Le riser x8x4x4 rouvre F+ : NIC x8 + labo x8, 40 voies exactes

**Oui, c'est la pièce qui manquait — et elle rouvre F+, mais à x8, pas x16.** Le montage tient dans le budget de voies du CPU2 :

| élément | voies |
|---|---|
| riser 2×NVMe en **x8x4x4** dans Slot1_CPU2 (Radeon retirée) | **16** (NIC x8 + 2 NVMe ×4) |
| carte labo dans **Slot2_CPU2** (x8) ou dans le **slot NVMe CPU1 libéré** | **8** |
| les 4 NVMe restent au CPU2 | **16** |
| **total CPU2** | **40** |

Côté CPU1 : les 2 Quadro RTX 5000 prennent 32 voies, et le slot NVMe libéré en donne 8 → **40**. La carte NVMe du CPU1 déménage sur le riser ; son slot devient celui de la carte labo (x8 si le slot l'est, x4 sinon — le `LnkSta` tranchera). Le CPU1 reste à 40, le CPU2 à 40 : **les deux tiennent exactement**.

**Le ring F+ redevient possible** : `NIC1 → DAC → lab → AOC → R1 → DAC → R2 → DAC → R3 → AOC → NIC2`. Cinq nœuds, **3 DAC + 2 AOC**, le 4e DAC en secours. La carte labo est dans Hauru, la NIC aussi ; les 2 AOC vont au rig ; les 3m suffisent si le rig est à côté.

**La limite, à assumer : la NIC est à x8.** 2 × 40G = 80 Gbps, mais x8 Gen3 ≈ 6,5 Go/s utiles. Le **pipeline unidirectionnel** (4,8 Go/s dans chaque sens) tient ; le **9,6 Go/s bidirectionnel** ne tient pas. Pour le modèle et le premier opérateur, c'est suffisant ; pour le bus en duplex intégral, non. Le F+ riser est donc un **banc PCIe + NIC à x8**, pas la version x16.

**Les vérifications avant de démonter quoi que ce soit.**

1. **Le BIOS fait-il x8x4x4 sur Slot1_CPU2 ?** C'est la condition du montage. x8x8 peut aussi marcher si le riser mappe les 2 NVMe sur un x8 et la NIC sur l'autre ; x4x4 ne donne pas de x8 à la NIC.
2. **Le riser** est bien un x8x4x4 (pas seulement x4x4), et il expose un **x8 pour la NIC**.
3. **La Radeon** peut être retirée : l'écran passe sur un Quadro, et le POST du T7910 accepte le riser + la NIC + les 2 NVMe (Above 4G, BAR).
4. **Le slot de la carte labo** : Slot2_CPU2 s'il est libre ; sinon le slot NVMe CPU1 libéré, avec son `LnkSta` (x8 ou x4). Le root port peut être masqué avec `safe_idle` : le JIC x8 est prêt pour le fallback flash.
5. **Les 4 NVMe** restent sur le CPU2 ; les 2 NVMe du riser sont le NVMe CPU1 + un second. Aucun données perdues.
6. **La NIC à x8** : `lspci -d 1172:00a7`, `LnkSta`, boucle AOC, `pp_sp_test` — les mêmes portes G2/G2b.

**Le plan mis à jour.** `G2/G2b` passent de « suspendus » à **conditionnels (F+ riser x8x4x4)** ; `A` (anneau fermé 4 DAC) reste la phase 0 immédiate
… [1085 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md` | 1 | 76 |
| `/tmp/gen_svg.py` | 1 | 7 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/README.md` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/schemas/README.md` | 0 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A5.4-fpga.md` | 0 | 18 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md` | 0 | 4 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md` | 0 | 6 |

### Commandes exécutées (échantillon)

- **T1** List repository root and docs
- **T1** Check dates, doc sizes, adjacent hardware repos
- **T1** List rig docs, FPGA work artifacts, doc sizes
- **T1** Grep rig docs for FPGA slot placement
- **T1** Grep for K1/K2 and hardware bus references
- **T1** Inspect live PCIe, FTDI, network on hauru
- **T1** Check git status, schema dir and doc tools
- **T1** List FPGA repo and find 40G/QSFP sources
- **T1** Show FPGA repo tree and RTL files
- **T1** Inspect 40G chain in reference design
- **T1** Grep QSFP mentions in safe_idle and bringup journal
- **T1** Read rig BIOS doc first part
- **T1** Read rig slots, PSU, USB and control script
- **T1** Check December journal and recent commits
- **T1** Check FPGA power requirements and PSU
- **T1** Search docs/reports for NIC and 40G planning
- **T1** Find x8 build scripts and FPGA README
- **T1** Read SVG rules, example and verifier
- **T1** Check git hooks and doc review usage
- **T1** Inspect doc review counters and state check
- **T1** Check doc size budget and count
- **T1** Read schema directory conventions
- **T1** Inspect doc counter logic
- **T1** Determine docs counter exclusions
- **T1** Check strategies doc size budget
- **T1** Inspect freshness and dated docs checks
- **T1** Find map insertion points and counter line
- **T1** Identify CPU2 slot devices on hauru
- **T1** Check hauru slot usage and link width
- **T1** Locate doc counter line exactly
- **T1** Check referenced files exist
- **T1** Locate flux report links
- **T1** Read section 1.3
- **T1** Locate section 1.3
- **T1** Read lines 40-48
- **T1** Generate SVG and run schema verifier
- **T1** Render SVG to PNG for visual check
- **T1** Export SVG to PNG with Inkscape
- **T1** Run doc review and schema verifier
- **T1** Re-run doc review and size check
- … et 43 autres

## 4. Mesures et résultats marquants

- **T1** `docs/implantation/strategies-fpga.md:642:`safe_idle` évite le blocage du POST, et les noyaux **K1** (distance L2 V14, 14 DSP, 2 cycles) et`
- **T1** `docs/pilotage/roadmap.md:371:| A5.4 FPGA | l'accès au rig (4 cartes + ring 40G + Ethernet, à bringup) et le programme RTL | **P1 tranché** (GPU 29,37 G > 19,3 G projetés : le débit ne justifie pas le `
- **T1** `docs/journal-bringup.md:155:| QSFP+ 40GbE | ~4,8 Go/s utiles | théorique (jamais démontré publiquement) |`
- **T1** `| JTAG | 4 FT232H sur le hub (ports `2-1.3.1..4`), IDCODE `0x029070dd` ×4 | `openocd` |`
- **T1** `(V4L2 + PNG en Python stdlib ; testé le 2026-12-04 : 1920×1080 YUYV, 3,9 Mo.)`
- **T1** `Les 5 slots éloignés du CPU sont des **x1 Gen2** (une lane PCH chacun, ~500 Mo/s`
- **T1** `5fa053e2c R2.1/N5-contenu — le filtre est indépendant du modèle (1,000 au 0,5B, 88,3 % au 3B) mais le contexte long fait moins de mal au petit (0,533 contre 0,100) ; le tampon du 3B sur 3 graines vaut`
- **T1** `f22fb19b4 R2.1 (réplication du filtre) — 60 documents : filtre 88,3 %, bm25_top3 98,3 %, document entier 10,0 % ; instrument 30/30 sur les deux graines`
- **T1** `2c50496be R2.1 — la désambiguïsation se joue sur la séparation des concurrents : adjacents 100 %, absents 94,4 %, séparés 4,4 % ; un filtre d'entités classique fait 93,3 % à 118 jetons sans oracle (do`
- **T1** `6d9f2375a N6.3 — le chef v14 à 7 dhātu transfère : entraîné sur les états anglais d'un 3B, il prédit la signature V14 depuis les états français (R² +0,390, p 0,005 ; 14 atomes +0,357) ; l'appariement `
- **T1** `docs/pilotage/backlog/A5.4-fpga.md:64:- **P2 — le ring tenu ?** : 4,8 Go/s par lien, mesurés sur deux cartes (DAC 40GBASE-CR4), avant`
- **T1** `docs/pilotage/backlog/A5.4-fpga.md:88:- **La 40GbE sur Hauru** : le lien **hôte ↔ ring** ; le Slot2_CPU2 (×16, NUMA 1) est libre si les`
- **T1** `docs/pilotage/backlog/A5.4-fpga.md:89:  4 cartes restent au rig ; le Slot3 est ×4 Gen2 (2 Go/s, sous le 40G).`
- **T1** `docs/implantation/strategies-fpga.md:106:| QSFP+ | **4,8 Go/s** utiles par lien 40GbE | idem |`
- **T1** `docs/implantation/strategies-fpga.md:382:**pas apprivoisé** (aucun exemple 40G publié sur cette carte ; P2 doit mesurer 4,8 Go/s), la`
- **T1** `docs/implantation/strategies-fpga.md:593:| le ring à 4,8 Go/s | pas de bring-up 40G ; la synchronisation coûte plus que le gain | M4 |`
- **T1** `docs/implantation/strategies-fpga.md:646:Gen3 + 5 slots PCH ×1 Gen2 — le **plan de contrôle**, pas un hôte de calcul. Une carte **40GbE**`
- **T1** `docs/implantation/strategies-fpga.md:648:NUMA 1) est libre si les 4 cartes restent au rig ; le Slot3 est ×4 Gen2 (2 Go/s, **sous** le 40G).`
- **T1** `docs/implantation/strategies-fpga.md:653:   ring QSFP+ (4,8 Go/s par lien) et le 40G vers Hauru : les **listes valuées** (le format RSN)`
- **T1** `docs/implantation/strategies-fpga.md:685:(le risque QSFP+) ; (c) la **place du 40G** sur Hauru (Slot2_CPU2 ×16 vs Slot3 ×4 Gen2 ; NUMA :`
- **T1** `./docs/journal-bringup.md:343:- **4/4 programmées** (SVF `work/x1/otma_bringup.svf`, 53 874 245 o, md5 `a067f1ea…c4e490`, OpenOCD 6 MHz,`
- **T1** `v14_l2_distance.sv        Kernel 1 — Distance L2 V14 (Q0.16, 14 DSP, 2 cycles)`
- **T1** `nipada_k1.sdc             Contraintes timing 200 MHz`
- **T1** `nipada_k2.sdc             Contraintes timing 200 MHz`
- **T1** `<rect x="48" y="198" width="92" height="58" rx="7" fill="#2b6cb0" stroke="#2b6cb0" stroke-width="1"/><text x="94.0" y="225.0" font-family="DejaVu Sans, Segoe UI, sans-serif" font-size="13" font-weight`
- **T1** `<rect x="160" y="198" width="140" height="58" rx="7" fill="#c05621" stroke="#c05621" stroke-width="1"/><text x="230.0" y="225.0" font-family="DejaVu Sans, Segoe UI, sans-serif" font-size="13" font-wei`
- **T1** `<text x="48" y="406" font-family="DejaVu Sans, Segoe UI, sans-serif" font-size="11" font-weight="normal" text-anchor="start" fill="#5b6673">35 % ALM · 35 % M20K · 0 DSP · 1 carte</text>`
- **T1** `<text x="48" y="430" font-family="DejaVu Sans, Segoe UI, sans-serif" font-size="10.5" font-weight="normal" text-anchor="start" fill="#5b6673">DDR3 = 4,83 G évt/s ; le KV ajoute 1,38 Mo/token.</text>`
- **T1** `<rect x="433" y="198" width="100" height="58" rx="7" fill="#2f855a" stroke="#2f855a" stroke-width="1"/><text x="483.0" y="225.0" font-family="DejaVu Sans, Segoe UI, sans-serif" font-size="13" font-wei`
- **T1** `<rect x="553" y="198" width="126" height="58" rx="7" fill="#c05621" stroke="#c05621" stroke-width="1"/><text x="616.0" y="225.0" font-family="DejaVu Sans, Segoe UI, sans-serif" font-size="13" font-wei`
- **T1** `<text x="433" y="406" font-family="DejaVu Sans, Segoe UI, sans-serif" font-size="11" font-weight="normal" text-anchor="start" fill="#5b6673">90–104 % M20K · 1 carte</text>`
- **T1** `<rect x="818" y="258" width="158" height="52" rx="7" fill="#2b6cb0" stroke="#2b6cb0" stroke-width="1"/><text x="897.0" y="282.0" font-family="DejaVu Sans, Segoe UI, sans-serif" font-size="12.5" font-w`
- **T1** `| [diehl-cook-temps.svg](diehl-cook-temps.svg) | du spike au fait DRVF : 0,5 ms, 1 000 pas, une trace | [le bloc D&C](../implantation/diehl-cook.md) |`
- **T1** `28:| La trace | **16,6 Mo** par passe de 128 jetons, soit **130 Ko/jeton** ; à 10–40 k tok/s, **1,3–5,2 Go/s** | [rapport flux A6.2](../../reports/rapport-flux-a6.2.md) |`
- **T1** `**5 liens × 2 extrémités = 10 ports** : 8 côté FPGA, 2 côté NIC. C'est le seul câblage qui utilise`
- **T1** `- Le **fit M1** (≤ 4,4 Mo, marge prudente 3,7 Mo) et le **découpage S4** s'il échoue.`
- **T1** `- **P1 inchangé** : le GPU garde le débit (**29,37 > 19,3 G év/s**) ; le FPGA est le`
- **T1** `+  pour la cible ; **E** (étoile 4×10G) en repli ; **C** si une seule fibre.`
- **T2** `6:> confirmée **2 × 40G** et les deux fibres sont des **AOC QSFP+ 40G OM2 3 m** : le câblage **B** est`
- **T2** `25:| La NIC et les fibres | **2 × 40G** ; **2 AOC QSFP+ 40G OM2 3 m** (câble actif, pas de modules séparés) | confirmation du 07/12 |`
- **T2** `76:| **B — anneau 5 nœuds, Hauru au seam** | 5 | **3 DAC + 2 AOC QSFP+ 40G OM2 3 m** | 8/8 | **2/2** | oui, 2 × 40G | oui | **cible** : la NIC ferme la boucle |`
- **T2** `77:| **C — chaîne, Hauru à un bout** | 4 | 3 DAC + 1 AOC | 7/8 | 1/2 | oui, 1 × 40G | oui (retour par la chaîne) | si un seul AOC est prêt ; 1 port FPGA de secours |`
- **T2** `78:| **D — étoile 40G via switch** | 5+ | 4 DAC + 1 AOC + switch | 8/8 (switch 9+) ou 4/8 (switch 5) | 1/2 | oui, 1 × 40G | via le switch | repli si le ring ne tient pas ; switch ≥ 5 ports (12 idéal) `
- **T2** `80:| **F — 1 carte dans Hauru (PCIe x8)** | 4 | 2 DAC + 2 AOC | 8/8 | 0/2 | PCIe x8 (6,5 Go/s) | oui | variante « carte-passerelle » : utilise le slot libre, mais **pas** la NIC |`
- **T2** `88:  RX port 2) ou utiliser les deux sens pour **2 × 4,8 Go/s** et la **redondance** : un AOC coupé`
- **T2** `273:| **G6 — lien hôte** | B, 3 DAC + 2 AOC ; boucle NIC port 1 ↔ port 2 avec un AOC, puis les deux AOC | 2 ports up, echo, 4,8 Go/s/port | un AOC coupé → l'autre côté reste atteignable ; AOC retourné`
- **T2** `303:| **AOC / PCIe** | AOC directionnel (A/B) ; 3 m impose le rig à côté de Hauru ; 2 × 40G = 80 Gbps, un slot x8 plafonne le bidirectionnel | vérifier le sens A/B et `LnkSta` ; un AOC en boucle NIC d`
- **T3** `8:> à 6,5 Go/s**), puis **B** (anneau à 5 nœuds, 3 DAC + 2 AOC, 2 × 40G) ou **F+** (B avec le`
- **T3** `22:| Les quatre cartes | Stratix V GS D5, **172 600 ALM**, **1 963 M20K** (4,9 Mo), **4 Go DDR3** (9,66 Go/s lecture), 2 Hard IP PCIe x8, **2 × QSFP+ 40GbE**, FT232H, flash 256 Mbit | `FPGA-Stratix-V/`
- **T3** `81:| **F — passerelle PCIe (1 carte dans Hauru)** | 4 | 2 DAC + 2 AOC | 8/8 | 0/2 | **PCIe x8 (6,5 Go/s)** | oui | **phase 0** : l'hôte a un chemin 6,5 Go/s sans la NIC ; 1 carte dans Hauru, 3 au rig `
- **T3** `107:   anneau 4 cartes (lab + 3 rig) ; **2 DAC + 2 AOC** ; l'hôte a **6,5 Go/s** par PCIe ; le 4e DAC et`
- **T3** `112:   3 DAC + 2 AOC, PCIe x8 + 2 × 40G). B est plus simple ; F+ garde le side-channel PCIe. La chaîne B`
- **T3** `274:| **G2 — PCIe x8** | `lspci -d 1414:`, `LnkSta` | x8 Gen3, DMA ~6,5 Go/s | l'image x1 montre x1 ; une carte en PCH ne s'énumère pas |`
- **T3** `275:| **G2b — opérateur PCIe** | `event_pe` + `event_reader` + DDR3 sur la carte labo, listes réelles | bit-exact vs CPU, DMA 6,5 Go/s | mauvaise liste/opcode refusé ; compteur faux |`
- **T3** `309:| **AOC / PCIe** | AOC directionnel (A/B) ; 3 m impose le rig à côté de Hauru ; 2 × 40G = 80 Gbps, un slot x8 plafonne le bidirectionnel | vérifier le sens A/B et `LnkSta` ; un AOC en boucle NIC d`
- **T3** `323:2. **La largeur PCIe** du slot de la NIC : x16 ou x8 ? (2 × 40G à pleine vitesse exige x16 Gen3.)`
- **T3** `346:| Hauru ↔ carte labo (Slot2_CPU2) | **PCIe x8 Gen3, 6,5 Go/s** |`
- **T3** `355:le PCIe et le ring ; sa DDR3 (4 Go, 9,66 Go/s) absorbe l'écart 6,5 vs 4,8.`
- **T3** `> confirmée **2 × 40G** et les deux câbles sont des **AOC QSFP+ 40G OM2 3 m** : le câblage **B** est`
- **T3** `> à 6,5 Go/s**), puis **B** (anneau à 5 nœuds, 3 DAC + 2 AOC, 2 × 40G) ou **F+** (B avec le`
- **T3** `![Trois câblages du ring 40G — anneau fermé, anneau à cinq nœuds avec Hauru, étoile 4×10G — et les quatre rôles par étage](../schemas/fpga-ring-4-cartes.svg)`
- **T3** `haute bande passante : **6,5 Go/s** en x8 Gen3 (le débit du design de référence), contre **125 Mo/s**`
- **T3** `pour le 1 GbE du rig et **4,8 Go/s** pour un lien 40G. Une carte dans Hauru change donc le régime :`
- **T3** `| Hauru ↔ carte labo (Slot2_CPU2) | **PCIe x8 Gen3, 6,5 Go/s** |`
- **T3** `le PCIe et le ring ; sa DDR3 (4 Go, 9,66 Go/s) absorbe l'écart 6,5 vs 4,8.`
- **T3** `- Slot1_CPU2 : carte labo, PCIe x8 ; Slot2_CPU2 : NIC 2 × 40G.`
- **T3** `- L'hôte a **deux** chemins : PCIe x8 vers la carte labo (6,5 Go/s, instrumentation, gros transferts)`
- **T3** `et 2 × 40G vers le ring (9,6 Go/s agrégés, données distribuées). La carte labo est un nœud du ring`
- **T3** `- **La PHY 40G reste le risque n° 1** : le PCIe est du connu (design de référence, 6,5 Go/s) ; il ne`
- **T3** `- **Câblage** : **F** (phase 0 : 1 carte dans Hauru + 3 au rig, PCIe x8 **6,5 Go/s**, 2 DAC + 2 AOC) ;`
- **T3** `**B** (3 DAC + 2 AOC, 2 × 40G) ou **F+** (B + side-channel PCIe) à l'arrivée de la NIC ; **A** (ring`
- **T3** `nu, 4 DAC) ; **E** (étoile 4×10G) en repli ; **C** si un seul AOC.`
- **T4** `PCIe Gen3 **x8** (BAR0 de 256 Mo) qui n'est pas prévu pour un slot x1, et le`
- **T4** `# → output_files/safe_idle.sof  (~25 Mo, ~1 min 50)`
- **T4** `bash ../tools/jtag_program_svf.sh safe_idle.svf     # ~4 min à 2 MHz`
- **T4** `ev['ffn gate+up (top-2, 10%)'] = L * TOP * 2 * D * EH * DENS`
- **T4** `ev['ffn down (top-2, k-WTA 25%, 10%)'] = L * TOP * (KWTA*EH) * D * DENS`
- **T4** `embed           0.235 Mo    2.0%`
- **T4** `bridge          0.202 Mo    1.7%`
- **T4** `norms           0.022 Mo    0.2%`
- **T4** `total          11.655 Mo`
- **T4** `ffn gate+up (top-2, 10%)                  154,828`
- **T4** `ffn down (top-2, k-WTA 25%, 10%)           19,353`
- **T4** `KV fenêtre 512, 8 bits : 1.376 Mo/token`
- **T4** `événements 2 o + KV : 4.74 Mo/token → DDR3 9,66 Go/s : 2,039 tok/s`
- **T4** `événements 3 o + KV : 6.42 Mo/token → DDR3 9,66 Go/s : 1,505 tok/s`
- **T4** `KV fenêtre 512, 16 bits : 2.753 Mo/token`
- **T4** `événements 2 o + KV : 6.12 Mo/token → DDR3 9,66 Go/s : 1,580 tok/s`
- **T4** `événements 3 o + KV : 7.80 Mo/token → DDR3 9,66 Go/s : 1,239 tok/s`
- **T4** `44 PE à 110 MHz :   4.8 G év/s →    2,879 tok/s (E=1.68 M)`
- **T4** `44 PE à 177 MHz :   7.8 G év/s →    4,632 tok/s (E=1.68 M)`
- **T4** `100 PE à 110 MHz :  11.0 G év/s →    6,543 tok/s (E=1.68 M)`
- **T4** `100 PE à 177 MHz :  17.7 G év/s →   10,528 tok/s (E=1.68 M)`
- **T4** `200 PE à 110 MHz :  22.0 G év/s →   13,085 tok/s (E=1.68 M)`
- **T4** `200 PE à 177 MHz :  35.4 G év/s →   21,056 tok/s (E=1.68 M)`
- **T4** `400 PE à 110 MHz :  44.0 G év/s →   26,171 tok/s (E=1.68 M)`
- **T4** `400 PE à 177 MHz :  70.8 G év/s →   42,111 tok/s (E=1.68 M)`
- **T4** `M20K total : 4.907 Mo`
- **T4** `poids 3.61 + KV 0.69 + acc 0,10 = 4.40 Mo (89.7% M20K)`
- **T4** `poids 3.61 + KV 1.38 + acc 0,10 = 5.09 Mo (103.7% M20K)`
- **T4** `poids 4.20 + KV 0.69 + acc 0,10 = 4.99 Mo (101.7% M20K)`
- **T4** `poids 4.20 + KV 1.38 + acc 0,10 = 5.68 Mo (115.7% M20K)`
- **T4** `1. **Sauvegarde de la flash** (32 Mo, **~17 min** mesurées) :`
- **T4** `3. **Écriture** (32 Mo ; **24 min** mesurées, effacement + programme + CRC) :`
- **T4** `95:- **Les priorités** : la licence ; **M1** (le fit du 11 M ≤ 3,7 Mo) ; **M4** (le ring : 2 cartes,`
- **T4** ``safe_idle` évite le blocage du POST, et les noyaux **K1** (distance L2 V14, 14 DSP, 2 cycles) et`
- **T4** `Celeron G1840 (2 cœurs), **8 Go DDR3 single-channel**, **aucun disque**, 1 GbE, 3 ports PEG ×16`
- **T4** `Gen3 + 5 slots PCH ×1 Gen2 — le **plan de contrôle**, pas un hôte de calcul. Une carte **40GbE**`
- **T4** `va être ajoutée à Hauru (le T7910) pour relier la machine à la chaîne : le Slot2_CPU2 (×16, node`
- **T4** `NUMA 1) est libre si les 4 cartes restent au rig ; le Slot3 est ×4 Gen2 (2 Go/s, **sous** le 40G).`
- **T4** `ring QSFP+ (4,8 Go/s par lien) et le 40G vers Hauru : les **listes valuées** (le format RSN)`
- **T4** `sont **validées à la ligne** — le codec **`liste-h`** (×2,10 et −38 % en logiciel), les`
- **T4** `**trace** (le flux A6.2 : **16,6 Mo par passe de 128 jetons**, soit 130 Ko/token) et le`
- **T4** `**rejeu déterministe**. Débit : 10–40 k tok/s × 130 Ko = **1,3–5,2 Go/s** ; le ring à 4,8 Go/s`
- **T4** `2. **Le natif 11 M en S3, puis le 34 M/73 M en S4.** **M1** (le fit ≤ 3,7 Mo) reste la première`
- **T4** `exécutables. Le 73 M (293 Mo de DRVM, ~18 Mo à 2 bits) ne tient **pas** en M20K → DDR3 et S4.`
- **T4** `4. **Le bord / le quotidien.** Le natif 11 M (3,61 Mo) résident : latence **déterministe**,`
- **T4** `énergie ; le 3B Q4 (2,1 Go) tient en DDR3 mais à **~4,6 tok/s** (9,7 Go/s) — le GPU garde la`
- **T4** `PCIe ×8 (6,5 Go/s) : son rôle est le **ring externe** (les cartes déportées), le **banc`
- **T4** `**Ce que les 4 cartes ne changent pas.** Le GPU garde le **débit dense** (29,37 G év/s contre`
- … (tronqué)

## 5. Erreurs rencontrées

4 sorties en erreur ou divergentes. Les premières :

- **T1** : 77:| [`implantation/format-flux.md`](implantation/format-flux.md) | la spécification [DRVF](theorie/glossaire/entrees/drvf.md) : [trace](theorie/glossaire/entrees/trace.md), [rejeu](theorie/glossaire/
- **T1** : === a1 link === 	Physical Slot: 8191 === slots DMI === === a0 root ports === [exit code: 1]
- **T4** : #!/usr/bin/env bash # ============================================================================= # quartus_env.sh — environnement Quartus Prime Standard 21.1 pour la carte #                  Storey
- **T4** : # safe_idle — bitstream « inerte » pour Storey Peak  > **But : pouvoir laisser une carte Storey Peak dans un slot PCIe du rig sans > que le POST soit bloqué.** Le FPGA est configuré, mais il ne présen

