# Session b046e3ea — FPGA branchée en USB et PCIe

> **Journaux :** [le jour](../../2026-12-21/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `b046e3ea-f5b2-45d2-b9d2-7f008f8131c6` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-21 13:40 |
| Durée | 1.8 h |
| Tours | 3 |
| Messages | 151 |
| Appels d'outils | 213 |
| Fichiers touchés | 0 |
| Commandes | 200 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — la carte fpga est branché dans ce pc. accessible via usb et pcie x8x8

**Tour 2** — la carte est directement sur slot1-cpu2. Vérifie qu'elle est bien programmée dans un mode compatible pour cet ordinateur. tu n'est pas obligé de faire fonctionner les 2 IP pcie x8, mais c'Est souhhaitable

**Tour 3** — peux-tu l'utiliser sans redémarrer, jaimerais qu'on fasse des tests de modules fpga de drave

## 2. Déroulé, étape par étape

### Tour 1 — la carte fpga est branché dans ce pc. accessible via usb et pcie x8x8

*104 appels d'outils.* Actions notables :

- bash — List USB and PCIe devices
- bash — Explore workspace and search FPGA references
- job_kill
- grep
- bash — List docs and pilotage files
- bash — Find FPGA backlog and report filenames
- read
- bash — Read FPGA session plan and journal listing
- bash — Check host identity, FPGA work dir, tools, git state
- bash — Inspect PCIe devices and USB topology
- bash — Check kernel logs, NICs and rig SSH config
- bash — List all non-Intel PCI devices and FTDI USB details
- bash — Read FPGA 40G plan and session digest
- bash — Find FPGA tooling and work artifacts
- … et 85 autres

**Synthèse produite :**

⏵ Bilan du branchement FPGA dans le PC et prochaine étape

**Côté USB : la carte est bien accessible.**
- FT232H local `3-14` : `IDCODE 0x029070dd`, `USERCODE 0x064370fb` = **`otma_bringup`** (et non `safe_idle`, qui est `0x0253038f`). Le flash boote donc bien le design x8x8.
- Console Nios opérationnelle (après rechargement SRAM) ; horloges lues : **125 MHz**, **644,53 MHz**, **`CLK_PCIE1` = 99,77 MHz**, **`CLK_PCIE2` = 99,77 MHz**.
- J'ai rechargé `otma_bringup` en SRAM à l'instant via OpenOCD (42 s, 0 erreur) : la carte est prête pour un reboot à chaud.

**Côté PCIe : le lien ne s'entraîne pas.**
- Les deux Hard IP lisent **LTSSM = 3 (`Polling.Compliance`), `lane_act = 0`, `DL up = 0`, `cur speed = 1`**, identique avant et après `pcie reset`.
- Sur Hauru : **aucun endpoint `1172:00a7`** (ni `1414`), et le **root port `a0:02.0` (Slot1_CPU2) est absent** de `lspci` ; les 4 NVMe restent `a1–a4`. Le FPGA émet bien, mais ne voit aucun partenaire en face : le port racine ne s'entraîne pas au POST. Deux causes possibles : le BIOS n'a pas vu la carte au POST (port masqué), ou la carte n'est pas électriquement sur les voies de ce root port (adaptateur/riser, mauvais groupe x8).

**I2C / QSFP :**
- Les bus I2C vivent (IDT `0x6e` ; moniteur `0x28/0x40/0x41/0x4c/0x51/0x6a`).
- **Cages QSFP0 et QSFP1 vides** (aucun ACK `0x50`, `eeprom` → erreur `-0x5`) : impossible de mesurer la Vcc QSFP pour l'instant. Pour le test A5.4, il faut insérer un AOC/DAC dans une cage.

**Ce qu'il me faut pour trancher :**
1. Confirmer le montage : carte **directement dans Slot1_CPU2** (l'ancien slot de la NIC, x16) ou via un **adaptateur/riser x8x8** ? Le T7910 A34 n'expose pas la bifurcation x8x8 (déjà constaté avec le PH4235) ; si c'est un adaptateur passif, la carte peut être sur les voies 8–15 et rester muette.
2. Un **reboot à chaud** (pas de coupure : la SRAM garde `otma_bringup`) permettrait au BIOS de voir l'endpoint déjà configuré. Au retour : `lspci -Dnn | grep -i 1172` et `lspci -t`. Si `1172:00a7` apparaît, c'était le timing/BIOS au démarrage à froid ; sinon on regarde le slot/adaptateur.

Note : j'ai retiré temporairement le serveur JTAG distant `10.42.0.21` de `~/.jtag.conf` (sauvegarde dans `~/.jtag.conf.bak-local`) car `jtagd` restait bloqué dessus ; `jtagd` est arrêté.

### Tour 2 — la carte est directement sur slot1-cpu2. Vérifie qu'elle est bien programmée dans un mode compatible pour cet ordinateur … [84 caractères tronqués]

*66 appels d'outils.* Actions notables :

- bash — Check whether otma_bringup was compiled with 2-HIP hack
- bash — Read PCIe x1 and auto-width project notes
- bash — Read Storey Peak PCIe and second-HIP documentation
- bash — List FPGA designs and inspect PCIe configuration
- bash — Review PCIe pin constraints and top-level ports
- bash — Compare prior build logs and check PCIe lane mapping
- bash — Review bringup journal and QSF PCIe section
- bash — Check compile duration and Qsys files
- bash — Enumerate pcie2-related elements in Qsys XML
- bash — Search for existing single-HIP or factory bitstreams
- bash — Inspect Qsys XML for pcie2 removal structure
- bash — Check Qsys program memory init and module instances
- bash — List Qsys modules and exported interfaces
- bash — Find Nios program hex integration and project sizes
- … et 51 autres

**Synthèse produite :**

⏵ Mode 1-HIP x8 chargé en SRAM ; reboot à chaud requis pour valider l'énumération

**Verdict sur la compatibilité du mode :**
- La carte était programmée avec `otma_bringup` **2 Hard IP x8 Gen2** (`USERCODE 0x064370fb`) ; les deux HIP restaient en `Polling.Compliance`, et le PC n'exposait pas le root port `a0:02.0`.
- Pour ce T7910 (BIOS A34, `Slot1_CPU2` en **x16 non bifurqué**), le mode compatible est **un seul Hard IP x8** : c'est d'ailleurs ce que faisait le firmware d'usine (`1414:b101`, x8). Les **2 × x8 ne peuvent pas être vus simultanément** sans bifurcation x8x8 côté BIOS — le BIOS A34 ne l'expose pas (déjà constaté sur le PH4235) ; il faudrait un mod BIOS ou une autre plateforme pour le souhaitable.
- J'ai donc construit un design **1-HIP : `pcie1` seul (Port #1, voies 0-7), x8 Gen2, `1172:00a7`, subsystem `01a2:0001`**, en retirant `pcie2` du Qsys/du top/du QSF, avec Nios + DDR3 + I2C + statut conservés. Compilation avec le hack `preload_me.so` car `pcie1` est le Hard IP caché du 5SGSMD5 ; fit OK : **20 406 ALM, 9 HSSI**, usercode **`0x05D03083`**.
- **Programmé en SRAM par USB** à 14:42 (SVF 42 s, 0 erreur, USERCODE relu `0x05d03083`) ; la console Nios répond ; les refclks 100 MHz sont présents (`clks`). Le HIP `pcie1` lit encore LTSSM=3 / `dlup=0` car le root port n'a pas encore refait son POST.
- Le **JIC 1-HIP est prêt** (`~/fpga-work/otma1hip/otma1hip.jic`, md5 `c37bc788…`) mais **la flash contient toujours l'ancien 2-HIP** : une coupure d'alimentation rechargerait l'ancien mode.

**À faire maintenant (test décisif) :**
1. **Reboot à chaud** (`sudo reboot`), **sans couper l'alimentation** — la SRAM garde le 1-HIP.
2. Au retour : `lspci -Dnn | grep -i 1172` doit montrer `1172:00a7` ; `lspci -t` doit montrer le root port `a0:02.0` avec le lien **x8 Gen2**. Si c'est bon, je grave le JIC 1-HIP en flash (~24 min) pour rendre le mode persistant. Si rien n'apparaît, on regarde le POST/BIOS (et pourquoi le 2-HIP puis le 1-HIP ne s'entraînent pas à froid).

Note technique : le mapping voies/HIP (« PCIE1 = lanes 0-7, Port #1 ») est cohérent avec les essais publiés sur cette carte ([part 8](https://j-marjanovic.io/stratix-v-accelerator-card-from-ebay-part-8.html)).

### Tour 3 — peux-tu l'utiliser sans redémarrer, jaimerais qu'on fasse des tests de modules fpga de drave

*43 appels d'outils.* Actions notables :

- bash — Read FPGA blocks plan and MLP/poids-fixe reports
- bash — Read FPGA repo overview and list RTL/designs
- bash — Locate Drave FPGA implementation docs and recent sessions
- bash — Check two newest sessions for FPGA Drave context
- bash — Find test wrappers and bitstreams for Drave modules
- bash — Check pending work and git state for FPGA module tests
- bash — Inspect current/history session reports and time
- bash — Inspect Drave FPGA module interfaces and existing builds
- bash — Inspect event_engine self-test configs and planned card tests
- bash — Inspect module ports and NIPADA pin setup
- bash — Check VJTAG examples and Nios toolchain availability
- bash — Inspect VJTAG RTL patterns and MLP test vectors
- bash — Extract known-good VJTAG OpenOCD commands from prior session
- bash — Locate MLP vectors, Nios tools, and VJTAG scripts
- … et 29 autres

**Synthèse produite :**

⏵ Oui : premier module Drave testé sur carte via USB/VJTAG sans reboot

Oui — **pas besoin de redémarrer** : la carte est entièrement pilotable par **USB JTAG** (OpenOCD) et **VJTAG**. Le root port PCIe reste absent tant qu'un POST ne l'a pas vu, mais cela ne bloque pas les tests de modules : on programme un bitstream en SRAM (42 s) et on lit/écrit par JTAG.

**Premier test matériel effectué : la tuile MLP dense `mlp_tile` (couche up, P=40, NIN=224).**
- Banc : `~/fpga-work/mlp_tile_test/` — ROMs de poids et d'entrée réelles (`sim/mlp_tile/up`), FSM d'autochargement + passage unique, résultats en VJTAG.
- Quartus 21.1, Stratix V : **2 210 ALM, 40 DSP, 14 M20K**, 3 588 registres, 1 broche (`CLK_125M/M23`), compilation **3 min 00 s**.
- Programmation USB : **42 s, 0 erreur**, `USERCODE 0x02b75fef`.
- Hub SLD trouvé : DR **5 bits**, nœud `0x10` ; VIR0 = statut, VIR1 = résultats (auto-incrément), VIR2 = cycles, VIR3 = `0xCAFEBABE`.
- **Résultat : statut `0xA55A0803` (DONE), 228 cycles, 40/40 accumulateurs int32 bit-exact à `expect.hex`, 0 divergence.** Premiers : `22024, -8894, 11433, -5381, 16915, 27729, -5842, 5416`.
- **Contrôle négatif** : `expect_negatif.hex` diffère sur 1/40 (index 0) ; le matériel correspond à `expect.hex` et diffère bien du négatif sur exactement 1 sortie. Le test n'est donc pas vacueux.
- Fiche locale : `~/fpga-work/mlp_tile_test/RESULT.md` et config de lecture `read_mlp_hw.cfg`.

La carte est actuellement laissée en SRAM sur ce banc de test (la flash contient toujours l'ancien `otma_bringup` 2 HIP ; le design 1-HIP `otma1hip` reste prêt dans `~/fpga-work/otma1hip/`).

**Suite possible, au choix :**
1. `mlp_tile` **down** (NIN=2304) avec le même banc ;
2. `mlp_block` (biais + ReLU + requantification M/S) puis chaîne complète **224→2304→224** ;
3. `event_engine` / `event_pe` (source LFSR interne, compteurs et réduction lus en VJTAG, golden à générer par simulation) ;
4. `ring_node` (forwarding de trames injectées par VJTAG, sans QSFP) ou les kernels v14.

Dis-moi lequel tu veux enchaîner — je peux aussi faire le `down` tout de suite avec le banc existant.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** List USB and PCIe devices
- **T1** Explore workspace and search FPGA references
- **T1** List docs and pilotage files
- **T1** Find FPGA backlog and report filenames
- **T1** Read FPGA session plan and journal listing
- **T1** Check host identity, FPGA work dir, tools, git state
- **T1** Inspect PCIe devices and USB topology
- **T1** Check kernel logs, NICs and rig SSH config
- **T1** List all non-Intel PCI devices and FTDI USB details
- **T1** Read FPGA 40G plan and session digest
- **T1** Find FPGA tooling and work artifacts
- **T1** Inspect FPGA work directories and scripts
- **T1** Find JTAG commands used in previous FPGA session
- **T1** Locate FPGA helper scripts and related repos
- **T1** Extract OpenOCD commands from session report
- **T1** List helper tools in repos and work dirs
- **T1** Search digest for VJTAG and programming commands
- **T1** Locate FTDI USB path and check kernel modules
- **T1** Read existing JTAG helper scripts
- **T1** Scan JTAG chain on local FT232H
- **T1** Search x8x8 references and check sudo access
- **T1** Read FPGA IDCODE/USERCODE and kernel PCIe logs
- **T1** Read Storey Peak card and multicard PCIe docs
- **T1** Read PCIe slot docs and search USERCODE
- **T1** Map CPU2 PCIe root ports and slots
- **T1** Search prior PCIe endpoint observations and flash state
- **T1** Find related repos and PCIe reports
- **T1** Check newest session journal and PCI slot addresses
- **T1** Check FPGA session report for PCIe/Hauru notes
- **T1** Check uptime, PCI enumeration, and flash logs
- **T1** Inspect end of previous session digest for flash result
- **T1** Find otma_bringup images and logs
- **T1** Find BIOS bifurcation notes for Hauru
- **T1** Extract PCIe topology findings from previous session
- **T1** Check /tmp state and Hauru equipment docs
- **T1** Read Hauru PCIe bifurcation and 4xM.2 journals
- **T1** Map CPU2 slots to root ports in Hauru docs
- **T1** Inspect PCIe link status of all root ports
- **T1** Look for PCIe kernel logs accessible without root
- **T1** Check boot log and sysfs link widths
- … et 160 autres

## 4. Mesures et résultats marquants

- **T1** `[still running after 60000ms; moved to background job bash-2]`
- **T1** `94c952a7a MODÈLE FR-RSN — LOGIQUE FLOUE CPU, DOCUMENTS COMPLETS fr→RSN→fr : RSN valide 4/4, COMPLET EXACT 4/4 (chrF 100), SANS STRUCTURE 85,93 (signature 0/4), SÉMANTIQUE 18,63 (atomes 1,000, lignes 4`
- **T1** `ee25e87eb T1 TRADUCTION RSN/INTERLINGUA — baseline NÉGATIVE : macro V1 chrF 15,87 contre plancher 23,33 (−7,46, 0/30 directions positives), interlingua fidèle 11 180/11 180, aucune réalisation en lang`
- **T1** `> Le câblage **B** (anneau à 5 nœuds, 3 DAC + 2 AOC, 2 × 40G) est **câblé**.`
- **T1** `| Les quatre cartes | Stratix V GS D5, **172 600 ALM**, **1 963 M20K** (4,9 Mo), **4 Go DDR3** (9,66 Go/s lecture), 2 Hard IP PCIe x8, **2 × QSFP+ 40GbE**, FT232H, flash 256 Mbit | `FPGA-Stratix-V/doc`
- **T1** `| Hauru (T7910) | deux slots ×16 Gen3 sur le CPU2 (NUMA 1) ; **Slot1_CPU2 porte la NIC `a1:00.0`** (la Radeon retirée), les 4 NVMe `a2–a5` sur les root ports `a0:03.0–.3` ; **Slot2_CPU2 à vérifier** (`
- **T1** `| Le 40G | 4 voies × 10,3125 Gbps par port, 64b/66b, **≈ 4,8 Go/s utiles** par lien, **full-duplex** | `carte-storey-peak.md` |`
- **T1** `| La licence | Quartus Prime **Standard 21.1** ; licence `~/.altera.quartus/license.dat` **validée le 07/12** : `safe_idle` compile **0 erreur** (24 Mo, 1:56) | `quartus_env.sh` · `safe_idle` (07/12) `
- **T1** `| Le fit du natif | **3,61 Mo** de poids mesurés pour le 11 M ; **M1 calculé** : **4,40 Mo** à fenêtre 256 (**89,7 %** M20K), **5,09 Mo** à 512 ; le 73 M ferait ~18 Mo à 2 bits | [stratégies](strategi`
- **T1** `| Le débit dense | GPU **29,37 G év/s** contre **19,3 G** projetés pour quatre cartes : le FPGA ne gagne pas le débit | [rapport GPU scatter](../../reports/rapport-gpu-scatter.md) |`
- **T1** `| La trace | **16,6 Mo** par passe de 128 jetons, soit **130 Ko/jeton** ; à 10–40 k tok/s, **1,3–5,2 Go/s** | [rapport flux A6.2](../../reports/rapport-flux-a6.2.md) |`
- **T1** `(4,8 Go/s par sens) tient, l'agrégation des deux ports dans le même sens (9,6 Go/s) non.`
- **T1** `sur Hauru (2 × 40G = 9,6 Go/s ; un slot x8 Gen3 plafonne à ~6,5 Go/s utiles).`
- **T1** `- Le **fit M1** : **4,40 Mo** calculés à fenêtre 256 (89,7 % M20K), **à la limite** ; le **fit Quartus**`
- **T1** `reste à faire ; 5,09 Mo à 512. Le découpage S4 s'il échoue.`
- **T1** `**5 liens × 2 extrémités = 10 ports** : 8 côté FPGA, 2 côté NIC. C'est le seul câblage qui utilise`
- **T1** `| **B — anneau 5 nœuds, Hauru au seam** | 5 | **3 DAC + 2 AOC QSFP+ 40G OM2 3 m** | 8/8 | **2/2** | oui, 2 × 40G | oui | **câblé le 10/12** : la NIC ferme la boucle |`
- **T1** `| **C — chaîne, Hauru à un bout** | 4 | 3 DAC + 1 AOC | 7/8 | 1/2 | oui, 1 × 40G | oui (retour par la chaîne) | si un seul AOC est prêt ; 1 port FPGA de secours |`
- **T1** `| **D — étoile 40G via switch** | 5+ | 4 DAC + 1 AOC + switch | 8/8 (switch 9+) ou 4/8 (switch 5) | 1/2 | oui, 1 × 40G | via le switch | repli si le ring ne tient pas ; switch ≥ 5 ports (12 idéal) |`
- **T1** `| **E — étoile 4×10G (breakout)** | 8 | 2 breakout côté NIC + 8 liens 10G | 8/8 | 8/8 logiques | oui, 8 × 10G | non (tout passe par l'hôte) | repli si la PHY 40G résiste : le PCS 10G est un hard IP |`
- **T1** `| **F — passerelle PCIe (1 carte dans Hauru)** | 4 | 2 DAC + 2 AOC | 8/8 | 0/2 | **PCIe x8 (6,5 Go/s)** | oui | **suspendu** : la carte labo n'a pas de slot ; la NIC occupe Slot1_CPU2 ; Slot2_CPU2 à v`
- **T1** `RX port 2) ou utiliser les deux sens pour **2 × 4,8 Go/s** et la **redondance** : un AOC coupé`
- **T1** `de 4 voies** à réussir. En revanche, chaque port QSFP+ doit être câblé en breakout (4×10G), un`
- **T1** `293:- **T1** `6516:reports/rapport-i2c-qsfp.md:21:- **Carte** : 1-3.1, programmée par le SVF (`ring_top.svf`, 53,9 Mo — la taille du device).``
- **T1** `294:- **T1** `6517:reports/rapport-ring-40g-phy.md:31:| Bitstream / SVF | **25,1 Mo** / **53,9 Mo** | `ring_top_time_limited.sof`, `ring_top.svf` |``
- **T1** `302:- **T1** `- **Carte** : 1-3.1, programmée par le SVF (`ring_top.svf`, 53,9 Mo — la taille du device).``
- **T1** `314:- **T1** `| Bitstream / SVF | **25,1 Mo** / **53,9 Mo** | `ring_top_time_limited.sof`, `ring_top.svf` |``
- **T1** `34465:grep -nE "PIN_(AW26|AV26|AA25|AB25)|I2C_MON|I2C_QSFP" i2cmon/ring_top.qsf; cd i2cmon; source /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/tools/quartus_env.sh >/dev/null 2>&1; timeout `
- **T1** `35396:- **bash** `{"command": "cd /home/stephane/fpga-work/tinyb3c && source /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/tools/quartus_env.sh >/dev/null 2>&1; timeout 300 quartus_cpf -c -q `
- **T1** `37482:  - SVF conversion: `cd <design>; source /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/tools/quartus_env.sh; quartus_cpf -c -q 6MHz -g 2.5 -n p output_files/ring_top_time_limited.sof ri`
- **T1** `docs/implantation/plan-4-fpga-40g.md:89:| **F — passerelle PCIe (1 carte dans Hauru)** | 4 | 2 DAC + 2 AOC | 8/8 | 0/2 | **PCIe x8 (6,5 Go/s)** | oui | **suspendu** : la carte labo n'a pas de slot ; l`
- **T1** `docs/implantation/plan-4-fpga-40g.md:137:![Trois panneaux de câblage — anneau fermé, anneau à cinq nœuds avec Hauru, étoile 4×10G — et les quatre rôles par étage ; la passerelle PCIe est conditionnell`
- **T1** `| Die de référence | `5SGSMD5` (D5), boîtier F40 (1517-FBGA, 40×40 mm), température industrielle |`
- **T1** `| Format | 111 mm × 168 mm, hauteur pleine, demi-longueur, **refroidissement actif obligatoire** |`
- **T1** `| Blocs M20K | **1 963** | 20 Kb chacun → **39,9 Mb ≈ 4,9 Mo** de RAM embarquée |`
- **T1** `| DSP 18×18 | **[à vérifier]** (ordre de 1 000+) | non utilisé par les kernels « zéro DSP » |`
- **T1** `> ⚠️ **Correction d'une erreur fréquente** : les chiffres « ~622 000 ALM / 2 567 M20K / 66`
- **T1** `> `device/5SGSKF40I3LNAC.md`) ne correspondent **pas** au D5. Le D5 = 172 600 ALM, 1 963 M20K.`
- **T1** `**Conséquence directe** : 4,9 Mo de RAM embarquée = ~19,6 M poids en 2 bits. Tout modèle ou`
- **T1** `| DDR3 | **4 Go**, DIMM 240 broches, **72 bits avec ECC**, 1600 MT/s | **9 662 Mo/s lecture / 7 816 Mo/s écriture** (mesuré, [blog part 6](https://j-marjanovic.io/stratix-v-accelerator-card-from-ebay-`
- **T1** `| PCIe | Connecteur x16, **2 Hard IP PCIe Gen3 x8 distincts** (pièce custom) | **6,5 Go/s par interface**, **11–12 Go/s** avec les deux ([blog part 8](https://j-marjanovic.io/stratix-v-accelerator-car`
- **T1** `| Réseau | **2 × QSFP+ 40GbE** (SFF-8436) | 40GBASE-CR4/SR4 = **4 voies × 10,3125 Gbps** par port, ≈ 5 Go/s brut, ≈ 4,8 Go/s utiles |`
- **T1** `| `CLK_125M` | `PIN_M23` | 125 MHz | horloge générale |`
- **T1** `| `CLK_PCIE1` | `PIN_AF6/AF5` | 100 MHz (période 10 ns) | refclk Hard IP PCIe n°1 |`
- **T1** `| `CLK_PCIE2` | `PIN_AF34/AF35` | 100 MHz | refclk Hard IP PCIe n°2 |`
- **T1** `| `CLK_QSFP_OSC` | `PIN_T7/T6` | **644,53125 MHz** (période 1,551 ns) | **refclk des transceivers 40G** |`
- **T1** `> Le 644,53125 MHz est la refclk standard du 10,3125 Gbps : la chaîne QSFP+ dispose donc`
- **T1** `- **Flash de configuration** : Micron **N25Q256A83E40**, 256 Mbit (32 Mo), SOIC-16,`
- **T1** `| BAR | Region 0 = **256 Mo**, Region 2 = 1 Ko |`
- **T1** `| Lien | **Gen3 8 GT/s, largeur ×8** ; le port amont du slot est **×16** → c'est l'endpoint d'usine qui ne présente qu'un x8 |`
- **T1** `**×16 Gen3**, sur le root complex du CPU2 → **une seconde carte est possible localement**`
- **T1** `- **CPU2** (bus `9f`–`ff`, NUMA node 1) : les 2 slots ×16 pour les cartes FPGA.`
- **T1** `- Les GPU sont sur le node 0 → tout échange GPU↔FPGA traverse le QPI (≈ 2×16 GT/s).`
- **T1** `- La carte consomme **x8** (un Hard IP) — le port amont du slot est ×16.`
- **T1** `- Sans bifurcation : **1 endpoint x8 par carte = 6,5 Go/s par carte** (mesuré).`
- **T1** `| 1 carte | Slot1_CPU2 | 6,5 Go/s | état actuel |`
- **T1** `| **2 cartes** | Slot1_CPU2 + Slot2_CPU2 | **13 Go/s** | recommandé, aucun compromis |`
- **T1** `| 3 cartes | + Slot3 (x4 Gen2) | 13 + 2 Go/s | la 3ᵉ carte est bridée à ×4 |`
- **T1** `| 4 cartes | riser PLX PEX8747 | 13 + partagé | l'upstream ×16 du riser (≈ 15,75 Go/s) devient le goulot |`
- **T1** `> slot ×16. Vérifier que ses slots aval sont **câblés ×16** (beaucoup ne le sont qu'en ×8),`
- **T1** `| NVLink (GPU0↔GPU1) | **25,781 Go/s par lien**, 1 lien par GPU | **mesuré** (`nvidia-smi nvlink -s`) |`
- **T1** `| PCIe Gen3 ×16 | ≈ 12–13 Go/s utiles | |`
- **T1** `| PCIe Gen3 ×8 (carte FPGA) | **6,5 Go/s** | mesuré par Jan Marjanovic |`
- **T1** `| QSFP+ 40GbE | ≈ 4,8 Go/s utiles | |`
- **T1** `**Hiérarchie réelle : NVLink > PCIe ×16 > QSFP+ 40G ≈ PCIe ×8.**`
- **T1** `débit (4,8 < 6,5 Go/s) — il n'a de sens que **pour des cartes déportées**, ou comme banc`
- **T1** `(13 Go/s agrégés) plutôt que le 40G.`
- **T1** `(BAR0 256 Mo) : dans un slot PCH x1, c'est ce qui bloque le POST. Le bitstream`
- **T1** `46:# → output_files/safe_idle.sof  (~25 Mo, ~1 min 50)`
- **T1** `60:bash ../tools/jtag_program_svf.sh safe_idle.svf     # ~4 min à 2 MHz`
- **T1** `327:- **T1** `| **M4** | le ring tient-il 4,8 Go/s ? | P0/P2 du rig : cartes visibles, JTAG, PCIe, I2C QSFP, deux cartes en ring | 4,8 Go/s mesurés, 4 cartes visibles, aucune erreur silencieuse | une `
- **T1** `338:- **T1** `> 256 — 5,09 Mo à 512. **Hauru n'a pas de slot libre**, mais le **riser 2×NVMe x8x4x4** rouvre``
- **T1** `341:- **T1** `Gen3 + 5 slots PCH ×1 Gen2 — le **plan de contrôle**, pas un hôte de calcul. Une carte **40GbE**``
- **T1** `342:- **T1** `va être ajoutée à Hauru (le T7910) pour relier la machine à la chaîne : le Slot2_CPU2 (×16, node``
- **T1** `344:- **T1** `ring QSFP+ (4,8 Go/s par lien) et le 40G vers Hauru : les **listes valuées** (le format RSN)``
- **T1** `353:- **T1** `PCIe ×8 (6,5 Go/s) : son rôle est le **ring externe** (les cartes déportées), le **banc``
- **T1** `356:- **T1** `(le risque QSFP+) ; (c) la **place du 40G** sur Hauru (Slot2_CPU2 ×16 vs Slot3 ×4 Gen2 ; NUMA :``
- **T1** `341:Line 654: va être ajoutée à Hauru (le T7910) pour relier la machine à la chaîne : le Slot2_CPU2 (×16, node`
- **T1** `342:Line 693: (le risque QSFP+) ; (c) la **place du 40G** sur Hauru (Slot2_CPU2 ×16 vs Slot3 ×4 Gen2 ; NUMA :`
- **T1** `> la carte AMD est retirée pour installer une **Mellanox CX314A** (2× 40 GbE),`
- **T1** `| CPU 1, slot 2 | Quadro RTX 5000 n° 0 | `03:00.0` | ×16 Gen3 |`
- **T1** `| CPU 1, slot 4 | Quadro RTX 5000 n° 1 | `04:00.0` | ×16 Gen3 |`
- **T1** `| CPU 2, slot 1 | Radeon HD 7750 (affichage) | `a1:00.0` | ×16 Gen3 |`
- **T1** `| CPU 2, slot 2 | Carte 4× M.2 des Patriot | `a2:00.0`…`a5:00.0` | ×4 chacun |`
- **T1** `- **deux emplacements M.2 NVMe** en ×4 chacun.`
- **T1** `a0:03.0 ── a2:00.0  NVMe Patriot ×4`
- **T1** `a0:03.1 ── a3:00.0  NVMe Patriot ×4`
- **T1** `a0:03.2 ── a4:00.0  NVMe Patriot ×4`
- **T1** `a0:03.3 ── a5:00.0  NVMe Patriot ×4`
- **T1** `voies 8-11   → M.2 n° 1 (×4)`
- **T1** `voies 12-15  → M.2 n° 2 (×4)`
- **T1** `- **Pas le SSD** : un NVMe seul apparaîtrait même en ×1 si son lien était`
- **T1** `Status: Cap+ 66MHz- UDF- FastB2B- ParErr- DEVSEL=fast >TAbort- <TAbort- <MAbort- >SERR- <PERR- INTx-`
- **T1** `Secondary status: 66MHz- FastB2B- ParErr- DEVSEL=fast >TAbort- <TAbort- <MAbort- <SERR- <PERR-`
- **T1** `1455:  <parameter name="pll_refclk_freq_hwtcl" value="100 MHz" />`
- **T1** `1698:  <parameter name="pll_refclk_freq_hwtcl" value="100 MHz" />`
- **T1** `25:- Port amont `a0:02.0` : `LnkCap Width x16`, `LnkSta Width x8` → **le ×8 vient de`
- **T1** `153:| PCIe x8 (un Hard IP) | **6,5 Go/s** | mesuré (blog part 8) |`
- **T1** `154:| PCIe x8 + x8 | 11–12 Go/s | mesuré |`
- **T1** `214:d'usine se configure en **endpoint PCIe x8** (BAR0 256 Mo) : ce n'est pas ce qu'un`
- **T1** `docs/journal-bringup.md:343:- **4/4 programmées** (SVF `work/x1/otma_bringup.svf`, 53 874 245 o, md5 `a067f1ea…c4e490`, OpenOCD 6 MHz,`
- **T1** `1817-  <parameter name="deviceFeatures">ADDRESS_STALL 1 ADVANCED_INFO 0 ALLOWS_COMPILING_OTHER_FAMILY_IP 1 ANY_QFP 0 CELL_LEVEL_BACK_ANNOTATION_DISABLED 0 COMPILER_SUPPORT 1 DSP 1 DSP_SHIFTER_BLOCK 0 `
- **T1** `[still running after 60000ms; moved to background job bash-68]`
- **T1** `Time used: 0m42s211ms`
- **T1** `1123-  <parameter name="deviceFeaturesSystemInfo">ADDRESS_STALL 1 ADVANCED_INFO 0 ALLOWS_COMPILING_OTHER_FAMILY_IP 1 ANY_QFP 0 CELL_LEVEL_BACK_ANNOTATION_DISABLED 0 COMPILER_SUPPORT 1 DSP 1 DSP_SHIFTE`
- **T1** `[still running after 60000ms; moved to background job bash-81]`
- **T1** `| OSC2 | DCpA3 | TXC | 125Mhz |`
- **T1** `| OSC3/U4 | IDT8N4Q001 | Renesas | programmable (644.53125 MHz default) |`
- **T1** `| Y1 | 12.000 623L | ?? | 12Mhz? |`
- **T2** `Logic utilization (in ALMs) : 23,352 / 172,600 ( 14 % )`
- **T2** `Total pins : 217 / 864 ( 25 % )`
- **T2** `Total block memory bits : 3,271,480 / 41,246,720 ( 8 % )`
- **T2** `Total RAM Blocks : 221 / 2,014 ( 11 % )`
- **T2** `Total DSP Blocks : 0 / 1,590 ( 0 % )`
- **T2** `Total HSSI STD RX PCSs : 18 / 36 ( 50 % )`
- **T2** `Total HSSI 10G RX PCSs : 0 / 36 ( 0 % )`
- **T2** `Total HSSI GEN3 RX PCSs : 0 / 36 ( 0 % )`
- **T2** `Total HSSI PMA RX Deserializers : 16 / 36 ( 44 % )`
- **T2** `Total HSSI STD TX PCSs : 18 / 36 ( 50 % )`
- **T2** `Total HSSI 10G TX PCSs : 0 / 36 ( 0 % )`
- … (tronqué)

## 5. Erreurs rencontrées

19 sorties en erreur ou divergentes. Les premières :

- **T1** : Bus 001 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub Bus 001 Device 002: ID 8087:800a Intel Corp. Hub Bus 002 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub Bus 002 Device 002: ID 80
- **T1** : 65:- **4/4 cartes reprogrammées** (`ring_top.svf`, md5 `3912e270…`, 20 commandes, 0 erreur, 43 s chacune) : toutes lisent **`0xA5A501E6`** (`tx_lanes_stable=1`, `local_fault=1`, `deskewed=0`). 251:- *
- **T1** : ⏵ Attente de la fin du chargement SFL (~4 min)  - **job_output** `{"job_id": "bash-49", "wait": true, "timeout_ms": 300000}`    ``` (no new output) [status: running]   ```  ### 🤖 Assistant  ⏵ Point d'
- **T1** : ls: cannot access '/home/stephane/.jtagd.conf': No such file or directory total 128 drwxr-xr-x. 1 stephane stephane     46  1 déc 14:48 . drwxr-xr-x. 1 stephane stephane    176 25 sep 12:19 .. -rwxr-x
- **T1** : > distance, VNC) — limitation connue d'Altera. > > ⚠️ Si la licence Standard ne couvre pas Stratix V, le message d'erreur à la première > compilation nommera la *feature* manquante : le noter dans ce 
- **T1** : -b | --bgp 	-c <cable name> | --cable=<cable name> 	-i | --initcfg 	-k | --non_volatile_key 	-l | --list 	-m <programming mode> | --mode=<programming mode> 	-o <programming operation> | --operation=<p
- **T1** : /home/stephane/.config/google-chrome/Default/File System/007/t/00/00000017 /home/stephane/.config/konsolesshconfig --- find jtagd conf --- /home/stephane/.jtag.conf /var/tmp/jtag-dummy.sock /var/tmp/j
- **T1** : # /home/stephane/.jtag.conf # # This file is written by the JTAG client when its configuration is changed. # If you edit this file directly then your changes will probably be lost.   Remote1 { 	Host =
- **T1** : === STARTUP === nios2-terminal: connected to hardware target using JTAG UART on cable nios2-terminal: "OTMA FT232H [bus-instance]", device 1, instance 0 nios2-terminal: (Use the IDE stop button or Ctr
- **T2** : === work/x1/compile-ref.log ===     Info: Processing started: Wed Dec  2 08:45:05 2026 Info: Command: quartus_sh --flow compile otma_bringup Error (178000): Design requires 2 PCI Express hard IP -- to
- **T2** : module blocks to remove [(12889, 13682), (71441, 86525), (87987, 88668), (99424, 99577)] [stderr] Traceback (most recent call last):   File "<stdin>", line 39, in <module> ValueError: not enough value
- **T2** : top pcie2 refs: [] qsf remaining PCIE2_ refs: [] qsf signaltap refs: [] [exit code: 3]
- **T2** : identical pcie1 block? True 3520:Info: Running Quartus Prime Fitter 3563:Error (14566): The Fitter cannot place 1 periphery component(s) due to conflicts with existing constraints (1 Receiver channel(
- **T2** : Info (119043): Atom "system:inst_system|alt_xcvr_reconfig:alt_xcvr_reconfig_0|alt_xcvr_reconfig_basic:basic|sv_xcvr_reconfig_basic:s5|sv_xrbasic_lif:lif[0].logical_if|sv_xrbasic_lif_csr:lif_csr|sv_xrb
- **T2** : PID     ELAPSED STAT %CPU CMD   42214       13:07 Rl    382 quartus_fit otma_bringup -c otma_bringup 1758:Info (334004): Delay annotation completed successfully 1760:Info (334004): Delay annotation co

