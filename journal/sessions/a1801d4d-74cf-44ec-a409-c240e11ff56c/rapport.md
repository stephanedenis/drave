# Session a1801d4d — Reprise des chantiers FPGA

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `a1801d4d-74cf-44ec-a409-c240e11ff56c` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 12:13 |
| Durée | 46.7 h |
| Tours | 5 |
| Messages | 1201 |
| Appels d'outils | 1476 |
| Fichiers touchés | 10 |
| Commandes | 1100 |
| Sous-agents | 3 |
| Commits | 8 |
| Compactages de contexte | 4 |

## Objectifs déclarés

- **create** — Résoudre complètement le lien 40G A5.4 : diagnostiquer et corriger le lien NIC/AOC, obtenir les liens 40G mesurés (NIC 2/2 et/ou ring 4 cartes), consigner fiche/JSON/journal, mettre à jour en-cours/roadmap/backlog, passer les portes et pousser les commits.
- **pause** — Résoudre complètement le lien 40G A5.4 : diagnostiquer et corriger le lien NIC/AOC, obtenir les liens 40G mesurés (NIC 2/2 et/ou ring 4 cartes), consigner fiche/JSON/journal, mettre à jour en-cours/roadmap/backlog, passer les portes et pousser les commits.

## 1. Ce qui a été demandé

**Tour 1** — on reprends les chantiers fpga. les cartes ont été rapprochées du cpu et ul y a un nouveau hub usb et 4 fils neufs pour la programmation.

**Tour 2** — les lumières des connecteurs optiques clignotent bien à chaque bout. il faut trouver le problème ailleurs que dans la liaison physique

**Tour 3** — continue jusqu'à résolution complète

**Tour 4** — <goal_round> Objective: "Résoudre complètement le lien 40G A5.4 : diagnostiquer et corriger le lien NIC/AOC, obtenir les liens 40G mesurés (NIC 2/2 et/ou ring 4 cartes), consigner fiche/JSON/journal, mettre à jour en-cours/roadmap/backlog, passer les portes et pousser les commits." Round: 1/1000  Continue working toward the objective in this same session. Treat the current workspace, tool results, … [426 caractères tronqués]

**Tour 5** — je viens de faire changement matériel. la ccarte est maintenant alimenté par un riser qui a son propre 12v avec ses dc-dc pour les autres voltages. le rig a été redémarré. tu peux tester

## 2. Déroulé, étape par étape

### Tour 1 — on reprends les chantiers fpga. les cartes ont été rapprochées du cpu et ul y a un nouveau hub usb et 4 fils neufs pour  … [17 caractères tronqués]

*181 appels d'outils.* Actions notables :

- read
- glob
- bash — Show git status and recent commits
- bash — List sibling repos and recent FPGA journal files
- bash — Check SSH config and FPGA repo paths
- bash — Locate local FPGA and rig repos
- bash — Find last FPGA session report and commit stats
- bash — Test SSH access to the FPGA rig
- bash — Inspect equipment-rig and FPGA-Stratix-V repos
- bash — Read last FPGA session report
- bash — Check local host, network, and USB devices
- bash — Ping and verbose SSH to the rig
- bash — Show USB topology tree and recent kernel logs
- bash — Check rig SSH key and hardware docs
- … et 152 autres

**Synthèse produite :**

⏵ Bilan du retest FPGA (4/4 JTAG, lien toujours down)

**Fait**
- **4/4 JTAG** : le nouveau hub USB (Genesys Logic `05e3:0610`) et les 4 câbles neufs règlent `1-3.2` — `1-3.1`…`1-3.4` sont présents et stables.
- **4/4 cartes reprogrammées** (`ring_top.svf`, md5 `3912e270…`, 20 commandes, 0 erreur, 43 s chacune) : toutes lisent **`0xA5A501E6`** (`tx_lanes_stable=1`, `local_fault=1`, `deskewed=0`).
- **Point d'attention** : `1-3.1` retombe seule à `0xA5A501E0` (`tx_stable=0`) après ~10 min ; reprogrammée, elle revient à `0xA5A501E6` (3 lectures et instantané final). TX instable à surveiller.
- **VJTAG corrigé** : USER1 DR = **7 bits** = `(adresse << 5) | VIR` (nœud 1 → `0x20 | VIR`). VIR 1 = statut, VIR 2/3 = `q0_data`/`q1_data`. Les 4 cartes détectent un module `0x0D` dans **les deux cages** (`8/8`).
- **Lien NIC toujours 0/2** : `carrier 0`, `Link detected: no`, `Disabled`. L'OMA **fluctue** (2/4 → 3/4 → 4/4) ; à 12 h 38 elle vaut **4/4 sur les deux ports** (`p6p1` ch4 faible −36,99 dBm). Ce n'est plus une voie fixe du design : connectique optique ou TX `1-3.1` à fiabiliser.
- **I2C** : le FSM force toujours l'offset `0x00` (ID/état, pas la puissance RX) ; le sens NIC → FPGA n'est donc pas re-mesuré.

**Commit / état** : `f13a27a98`, poussé sur `origin/s/v7` ; fiche [`rapport-fpga-jtag-4-sur-4.md`](reports/rapport-fpga-jtag-4-sur-4.md) · JSON [`fpga-jtag-4-sur-4.json`](reports/fpga-jtag-4-sur-4.json) ; `en-cours`/roadmap/backlog à jour ; portes état, doc, tableaux, budget, sessions, registre vertes.

**Prochain geste** : réenfoncer/nettoyer les connecteurs optiques (QSFP et MPO) et surveiller `1-3.1` ; dès que 4/4 tient plusieurs minutes, je recompile l'I2C à l'offset `0x2A` (sens NIC → FPGA), puis DAC/CDR et branchement `ring_node`/`l4`.

### Tour 2 — les lumières des connecteurs optiques clignotent bien à chaque bout. il faut trouver le problème ailleurs que dans la li … [14 caractères tronqués]

*310 appels d'outils.* Actions notables :

- bash — Read 40G synthesis and refclk reports
- bash — Inspect constraints, QSF, and Qsys clocks
- bash — Look for IP evaluation and time-limit warnings
- bash — Find required MAC clock frequencies in IP files
- bash — Inspect generated e40 wrapper clock ports
- bash — Search generated RTL for MAC clock expectations
- bash — Read e40 IP HTML configuration summary
- bash — Inspect e40 XML clock interface definitions
- bash — Find alt_e40_top wrapper clock usage
- bash — Search e40 IP files for MAC clock frequency info
- bash — Locate alt_e40 top module source
- bash — Check fit report for clock and PLL details
- bash — Read Intel 40G example top-level clocking
- bash — Read Stratix IV 40G example clock setup
- … et 256 autres

**Synthèse produite :**

⏵ Rédaction de la synthèse finale des mesures FPGA et du commit poussé

⏵ Synthèse : bug d'horloge MAC/PCS trouvé et corrigé, liens DAC 40G validés, NIC encore à isoler

Oui — le problème n’était pas la liaison physique : **l’horloge MAC/PCS de l’IP 40G était à 125 MHz au lieu de ≥ 312,5 MHz**.

**Corrigé et mesuré :**
- PLL `clkgen` **125 → 312,5 MHz** (`clk_txmac`/`clk_rxmac`), reset tenu jusqu’à `pll_locked`.
- **4/4 cartes** en loopback PMA : statut `0xA5A503E3` (`lanes_deskewed=1`, `local_fault=0`, `rx_is_lockedtodata=0xF`) — la chaîne MAC/PCS/PMA 40G fonctionne.
- **3 liens DAC externes carte↔carte** montent à `0xA5A503E3` : `1-3.1 QSFP1 ↔ 1-3.2 QSFP0`, `1-3.2 QSFP1 ↔ 1-3.4 QSFP0`, `1-3.4 QSFP1 ↔ 1-3.3 QSFP0`. Les broches, polarités et la PCS sont donc bonnes.
- **Ring B identifié** : `NIC p6p1 ↔ 1-3.1 QSFP0`, puis `1-3.1↔1-3.2↔1-3.4↔1-3.3`, et `1-3.3 QSFP1 ↔ NIC p6p2`.

**Ce qui reste :**
- NIC **0/2** (`phys_state Disabled`), mais lumière présente **dans les deux sens** (OMA NIC 4/4 ; puissance reçue côté FPGA non nulle sur les cages NIC).
- Le design actuel ne pilote que QSFP1 : `NIC p6p1` est sur **QSFP0** de `1-3.1` → il faut un design **deux ports QSFP0+QSFP1**.
- `p6p2` (1-3.3 QSFP1) ne monte pas malgré le signal ; test d’inversion des voies négatif. Piste restante : compatibilité réelle AOC/NIC 40G ou configuration/état du port NIC.
- Correction I2C au passage : `0x22` = puissance reçue, `0x2A` = bias TX (l’ancienne lecture « RX » était en fait le bias).

Les 4 cartes sont restaurées sur le design propre corrigé (`0xA5A503E6`). Fiche : [`reports/rapport-fpga-40g-horloge-loopback.md`](reports/rapport-fpga-40g-horloge-loopback.md). Portes/revue documentaire vertes, commit `2e8f720af` poussé sur `s/v7`.

### Tour 3 — continue jusqu'à résolution complète

*643 appels d'outils.* Actions notables :

- bash — Search reports for optical cabling topology details
- bash — List FPGA work directories and existing designs
- get_goal
- create_goal
- bash — Inspect lightweight I2C design for EEPROM reads
- bash — Review NIC module and optical link reports
- bash — Read connector and cabling reports
- bash — Check recent journal notes about optical hardware
- bash — Build lightweight I2C EEPROM reader for page 0
- web_search
- job_output
- bash — Program page-0 EEPROM reader on all cards and read modules
- bash — Find i2cr build outputs
- bash — Program compact i2cr and read page 0 bytes of all cages
- … et 461 autres

**Synthèse produite :**

Oui, je travaille **en harmonie avec l’OS**, pas en accédant directement à la NIC :

- j’utilise uniquement les interfaces Linux standards dans le namespace de l’hôte : `ethtool`, `ip link`, `sysfs`, `dmesg`, et le pilote noyau `mlx4_en`/`mlx4_core` (via `nsenter` depuis un conteneur, mais c’est bien le noyau et les outils de l’hôte) ;
- les notifications « wired connection » que tu vois viennent de NetworkManager qui réagit aux **changements de carrier** de `p6p1`/`p6p2`. Son état actuel est `disconnected` sans profil actif : il n’écrase pas mes réglages `ethtool` ;
- le carrier 40G vu sur `p6p1` et `p6p2` correspond au loopback optique AOC que tu as branché entre les deux ports Hauru. Donc NIC + câble AOC fonctionnent bien à 40G 2/2 ;
- je n’ai pas programmé la NIC en direct hors noyau : les seules écritures sont des commandes `ethtool`/`ip` standard, plus les messages de debug du pilote.

Le problème restant est bien côté **FPGA ↔ extrémités AOC des cartes** : les liens DAC passifs carte↔carte fonctionnent, et la boucle AOC NIC↔NIC fonctionne, mais les AOC branchés sur les cages FPGA restent avec `Tx LOS` et sans verrouillage PCS. Je poursuis le diagnostic dans cette direction.

### Tour 4 — <goal_round> Objective: "Résoudre complètement le lien 40G A5.4 : diagnostiquer et corriger le lien NIC/AOC, obtenir les … [706 caractères tronqués]

*288 appels d'outils.* Actions notables :

- job_output
- bash — Build tiny I2C writer for AOC control byte 93
- bash — Read tiny I2C writer top to restrict bus
- bash — Write low-power override byte to AOC card ends and retest link
- bash — Search x930613 docs for QSFP electrical/AC-coupling observations
- bash — Inspect common mode settings and assignment options
- bash — Search downloaded Intel assignment docs for common mode options
- bash — Search transceiver manual pages for common mode settings
- bash — Find transmitter common mode options in Stratix V manual pages
- bash — Read AOC host interface figure and AC coupling requirements
- bash — Compare historical functional e40 design parameters and QSF with ours
- bash — Show e40 IP parameters in historical and current designs
- bash — Read our current e40 wrapper/top parameters
- bash — Read our e40.v generated wrapper parameters
- … et 192 autres

**Synthèse produite :**

⏵ Attente test biais après TxDisable

### Tour 5 — je viens de faire changement matériel. la ccarte est maintenant alimenté par un riser qui a son propre 12v avec ses dc-d … [66 caractères tronqués]

*54 appels d'outils.* Actions notables :

- bash — Inspect rig USB/JTAG state after hardware/riser change
- bash — Wait for rig boot and check USB JTAG devices
- bash — Read AOC module Vcc after riser power hardware change
- job_output
- bash — Program e40fast QSF1 after riser change and test AOC link
- bash — Find VJTAG hub selector values for e40fast design
- bash — Read e40fast virtual JTAG width
- bash — Find extra SLD nodes in e40fast design
- bash — Read e40fast status with correct 7-bit hub selector
- bash — Inspect package table header and pin bank mapping
- bash — Map LED/monitor pins to bank resource files
- bash — Locate Stratix V D5 F40 device pin/bank files
- bash — Inspect IBIS file pin/bank format
- bash — Extract all user I/O pins by bank from IBIS model
- … et 33 autres

**Synthèse produite :**

⏵ Bilan test AOC après riser et préparation de la carte en direct

Test fait après ton changement de riser + reboot :

- **Vcc du module AOC côté carte : toujours 2,68 V** (`0x68b4` / `0x68b5` = 2,680–2,681 V), contre **3,25 V** côté NIC (`0x7f00`).
- Le lien AOC reste donc **E6 / Tx LOS `0xF0`**, carrier NIC 0. Le changement de riser n’a pas corrigé la tension d’alimentation des cages.
- J’ai consigné le diagnostic, le JSON, le backlog A5.4, la roadmap et `en-cours`, puis commité et poussé : `9c9039693` sur `s/v7`.
- Portes rapides passées : revue documentation, tableaux/liens, état, journal, tailles, schémas.

Conclusion : soit le riser fournit encore du 3,3 V bas, soit la carte elle-même chute à 2,68 V avant les cages. Le test « carte directement dans un slot PCIe du PC, hors rig » tranchera : si Vcc remonte vers 3,25 V, on reteste l’AOC et on saura que le problème était l’alimentation du rig/riser. Dis-moi quand la carte est installée dans le PC ; je pourrai relire Vcc et adapter la suite de l’implémentation sans rig.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-fpga-jtag-4-sur-4.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/fpga-jtag-4-sur-4.json` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/plan.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A5.4-fpga.md` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap-a-moteur.md` | 0 | 4 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/2026-12-19/README.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md` | 0 | 20 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-fpga-40g-horloge-loopback.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/fpga-40g-horloge-loopback.json` | 1 | 0 |

### Sous-agents lancés

- tour 4 — Inspecter photo carte Pikes Peak
- tour 4 — Localiser cages QSFP photo
- tour 4 — Test provider vision

### Commandes exécutées (échantillon)

- **T1** Show git status and recent commits
- **T1** List sibling repos and recent FPGA journal files
- **T1** Check SSH config and FPGA repo paths
- **T1** Locate local FPGA and rig repos
- **T1** Find last FPGA session report and commit stats
- **T1** Test SSH access to the FPGA rig
- **T1** Inspect equipment-rig and FPGA-Stratix-V repos
- **T1** Read last FPGA session report
- **T1** Check local host, network, and USB devices
- **T1** Ping and verbose SSH to the rig
- **T1** Show USB topology tree and recent kernel logs
- **T1** Check rig SSH key and hardware docs
- **T1** Inspect USB topology and PCIe devices on rig
- **T1** Check rig kernel logs and work files
- **T1** Locate SVF files and OpenOCD on rig
- **T1** Extract programming and status commands from digest
- **T1** Find local SVF bitstreams
- **T1** Check rig uptime, tmp files, sudo
- **T1** Extract read3.cfg VJTAG script from digest
- **T1** Check SVF hash and read config references
- **T1** Read exact JTAG programming commands
- **T1** Check ftdi_sio module state on rig
- **T1** Check NIC link status on Hauru
- **T1** Read VJTAG status of all four FPGA cards
- **T1** Copy ring_top SVF to rig and verify hash
- **T1** Extract full programming loop command from session log
- **T1** Program all four FPGA cards via JTAG
- **T1** Measure NIC optical power before programming
- **T1** Check programming progress on rig
- **T1** Check latest session reports and git status
- **T1** Inspect programming log and running openocd
- **T1** Read VJTAG status from all four cards
- **T1** Check NIC link and optical power after programming
- **T1** Read recent reports on cabling and physical diagnosis
- **T1** Read card inventory and FPGA repo log
- **T1** Inspect current ring_top QSF and top-level RTL
- **T1** Find VJTAG VIR mapping and I2C read scripts
- **T1** Look for I2C QSFP measurements in digest
- **T1** Read I2C QSFP and VJTAG reports
- **T1** Read VJTAG protocol details
- … et 1060 autres

## 4. Mesures et résultats marquants

- **T1** `eb329ecd7 Matin 19/12 vague 18 — réplications : R31 court s2 8/24 (70/72), R21 table s2 30/30, R22 store s2 96,7 % ; 1 201 fiches / 1 678 JSON`
- **T1** `90c6cdd69 Nuit 19/12 vague 16 — N1 40k seed3 16/61 (3 graines 14,33 ± 1,53), filtre 16 s seed2 83,3 % ; 1 197 fiches / 1 674 JSON`
- **T1** `5a8025695 Nuit 19/12 vague 15 — N1 48k s2 (12/61, litt. 47/300), N2 3mo négatif 3,5783, R22 relecture 100 % (122 j), filtre 12 s reconstitué ; 1 195 fiches / 1 673 JSON`
- **T1** `822e39cc9 Nuit 19/12 vague 12 — diagnostic N2 large (split + sous-corpus 3,24 Mo), prépa R21 table bruitée et R22 store ; 1 186 fiches / 1 662 JSON`
- **T1** `db07b0c90 A5.4 — PHY_REFCLK fixe a 1 (644,53125 MHz), fileset.tcl introuvable`
- **T1** `| **Listes** `1fb7c4cb` | 13/12 22 h 10 | Huffman **×2,10**, préfixe **−38/−45 %**, DRVM `liste-h` + décodeur Rust, parité **1,4·10⁻⁴** ; portes `codec-listes` et `drvm-listes` vertes |`
- **T1** `| **Mémoire & pont** `9a4f27c3` | 13/12 23 h 56 | **N5-k** (0,891 → 0,593 → 0,125), **pont FR** (0,4671 contre 0,1557, p 0,0012), **sonde 3B** (R² +0,239, p 0,001) — trois fiches, trois JSON ; rapport`
- **T1** `1. **Chronomètre par couche** (`--chrono-couches`) : dense **plat et reproductible** — 0,5B : r 0,97, 23/24 à ±2 % de **1,096 ms/jeton**, L0 +15,5 %, **MLP 84,6 %** ; Qwen3-0.6B : 27/28, MLP **61,4 %*`
- **T1** `2. **Compteur d'octets des experts** (`--compte-experts`) : **1,097 Go/jeton mesuré** (1 536 lectures × 2,857 Mo) — le dérivé était exact ; 0,895 au lot 2, **0,773 au lot 4** (−29,5 %) ; **indépendant`
- **T1** `3. **La frontière** : 12+12 = 24 à **+0,36 %**, moitiés à 2,4 %, frontière **3 584 o/jeton** (mesurée), 6,75·10⁻⁶ du flux de poids ; Qwen3-0.6B : 14+14 = 28 à **+2,45 %**, frontière **4 096 o**. → `ra`
- **T1** `4. **Trace v3** : **2,12 %** du fichier au lieu de **3,12 %** (**−32,0 %**), pour **+0,12 %** de PPL au rejeu (22,7586 contre 22,7321 ; v2 rejoue au chiffre près). → `rapport-trace-v3.md`.`
- **T1** `| **1-3.2** | ❌ **absente** | le port 2 du hub échoue : `usb 1-3-port2: Cannot enable. Maybe the USB cable is bad?` (×4) → `attempt power cycle` → `unable to enumerate USB device` |`
- **T1** `64 bytes from 10.42.0.21: icmp_seq=1 ttl=64 time=0.306 ms`
- **T1** `64 bytes from 10.42.0.21: icmp_seq=2 ttl=64 time=0.290 ms`
- **T1** `2 packets transmitted, 2 received, 0% packet loss, time 1009ms`
- **T1** `rtt min/avg/max/mdev = 0.290/0.298/0.306/0.008 ms`
- **T1** `| Fréquence | 2,8 GHz max, 800 MHz min |`
- **T1** `| Cache | L1 2×32 Kio data + 2×32 Kio instruction, L2 2×256 Kio, L3 2 Mio |`
- **T1** `[    9.490956] RAPL PMU: API unit is 2^-32 Joules, 4 fixed counters, 655360 ms ovfl timer`
- **T1** `6516:reports/rapport-i2c-qsfp.md:21:- **Carte** : 1-3.1, programmée par le SVF (`ring_top.svf`, 53,9 Mo — la taille du device).`
- **T1** `6517:reports/rapport-ring-40g-phy.md:31:| Bitstream / SVF | **25,1 Mo** / **53,9 Mo** | `ring_top_time_limited.sof`, `ring_top.svf` |`
- **T1** `Time used: 0m42s973ms`
- **T1** `-rw-------. 1 stephane stephane  8737 19 déc 02:37 reports/rapport-n2-3mo.md`
- **T1** `2abf17f I2C — ecriture de la config 125 MHz dans l'IDT8NxQ001 + compteur CLK_125M`
- **T1** `771b599 docs — renvois croisés rig, valeurs SVF testées (6 MHz/2,5 V), hack 2e HIP documenté — 11 fichiers`
- **T1** `11:# Refclk 40G : REFCLK1B2R (T7/T6), 644,53125 MHz`
- **T1** `input  wire       CLK_QSFP,   // 644,53125 MHz, REFCLK1B2R (T7/T6)`
- **T1** `input  wire       CLK_125M,   // 125 MHz, statut / MAC client`
- **T1** `- **Carte** : 1-3.1, programmée par le SVF (`ring_top.svf`, 53,9 Mo — la taille du device).`
- **T1** `644,53125 MHz fonctionnent. Les broches Y7/Y6 et AB6/AB5 ne sont **pas** alimentées par`
- **T1** `# Correction : l'horloge 125 MHz est vivante — le « compteur mort » était une erreur de lecture VJTAG`
- **T1** `> 125 MHz est **vivante**. Le « compteur mort » du round 19 était une **erreur d'adresse VJTAG**`
- **T1** `- « l'horloge 125 MHz est morte » (round 19) ;`
- **T1** `**configuré** (le NVM ou la SRAM d'usine), c'est lui qui fournit la 125 MHz ;`
- **T1** `- la chaîne « IDT vide → 125 MHz morte → PCS/MAC en reset → aucun lien ».`
- **T1** `> **18 366 cellules**, 12 999 registres, **fit en 3 min 49**, 0 erreur. Le bitstream (25,1 Mo,`
- **T1** ``PHY_CONFIG=1`, `PHY_REFCLK=1` : **4 voies × 10,3125 Gbps**, 64b/66b, refclk **644,53125 MHz**.`
- **T1** `644,53125 MHz → **5156,25 MHz** (×2 dans le CGB) → 10,3125 Gbps ; SDC : 1,551 ns / 8 ns.`
- **T1** `- **Programmation** : OpenOCD 0.12.0, 6 MHz, `1-3.1`…`1-3.4`, SVF de **53 874 157 o**`
- **T1** `| Broches | **27** / 864 (3 %) | `ring_top.fit.rpt` |`
- **T1** `| Bitstream / SVF | **25,1 Mo** / **53,9 Mo** | `ring_top_time_limited.sof`, `ring_top.svf` |`
- **T1** `| Cartes programmées | **4/4**, 0 erreur, 20 commandes SVF | OpenOCD 6 MHz |`
- **T1** `| PLL | ATX, refclk **644,53125 MHz**, VCO **5156,25 MHz**, mode 40 | fit report |`
- **T1** `**Le point qui compte.** Le 40G **n'est pas un mur de fit** : le MAC/PCS complet occupe **10,6 %**`
- **T1** `- **Le `status`/reconfig** : l'horloge `status` est désormais pilotée (125 MHz) mais l'Avalon-MM`
- **T1** `- **L'horloge client 125 MHz** : suffisante pour le lien (aucun trafic) mais **pas** pour 40 Gbps`
- **T1** `(256 bits × 125 MHz = 32 Gbps) ; le ring à pleine vitesse demandera 156,25 MHz.`
- **T1** `# Refclk 40G : REFCLK1B2R (T7/T6), 644,53125 MHz`
- **T1** `# Horloge de statut / MAC client : 125 MHz (M23)`
- **T1** `- **Le compteur s'incrémente** (0x50F9E4 → 0x56588B) : la `CLK_125M` vit à 125 MHz (round 27).`
- **T1** `- **Le `tls = 0`** : il peut venir du refclk 644 MHz (T7/T6), du reset PMA, ou d'un défaut de`
- **T1** `2. **Refclk 644 MHz** : lire le `PLL locked` via le MIF du contrôleur (avec la première lecture).`
- **T1** `| **M3** | 100–200 PE tiennent-ils en fréquence ? | synthèse d'un tableau de 64 tuiles avec bancs M20K ; extrapolation | fmax ≥ 150 MHz ; ≤ 203 ALM/PE ; pas de congestion | un tableau source-majeur éq`
- **T1** `| **M4** | le ring tient-il 4,8 Go/s ? | P0/P2 du rig : cartes visibles, JTAG, PCIe, I2C QSFP, deux cartes en ring | 4,8 Go/s mesurés, 4 cartes visibles, aucune erreur silencieuse | une seule carte en`
- **T1** `| l'attention domine | le FFN est plus dense que 10 %, ou l'early exit saute des blocs | M0/M1 |`
- **T1** `| le modèle tient en 3,61 Mo | le point 11,8 M quantifié fait > 4,2 Mo ; la M20K utile < 90 % | M1/M3 |`
- **T1** `| S3 fait 10–40 k tok/s | le DSP ne tient pas 25 % d'utilisation ; fmax < 110 MHz ; congestion | M2/M3 |`
- **T1** `| le ring à 4,8 Go/s | pas de bring-up 40G ; la synchronisation coûte plus que le gain | M4 |`
- **T1** `hors dépôt) — 176 ALM, 0 DSP, 112,5 MHz ; 1 202 ALM, 0,86 évt/cycle.`
- **T1** `- [`rapport-gpu-scatter.md`](../../reports/rapport-gpu-scatter.md) — 29,37 G évt/s.`
- **T1** `[`listes-natif-12m.json`](../../reports/listes-natif-12m.json) — 3,61 Mo, 10 %, bpb, Pareto.`
- **T1** `depuis les dimensions et le support mesuré (0,900174). Le point **3,61 Mo** est mesuré dans`
- **T1** ``reports/listes-natif-12m.json` (`pareto_6000.hubs_10_liste`) ; le point **11,65 Mo** est le`
- **T1** `> référence** est prêt (SVF + JIC), le **fit M1** est calculé à **4,40 Mo** (89,7 % M20K) à fenêtre`
- **T1** `> 256 — 5,09 Mo à 512. **Hauru n'a pas de slot libre**, mais le **riser 2×NVMe x8x4x4** rouvre`
- **T1** ``safe_idle` évite le blocage du POST, et les noyaux **K1** (distance L2 V14, 14 DSP, 2 cycles) et`
- **T1** `Celeron G1840 (2 cœurs), **8 Go DDR3 single-channel**, **aucun disque**, 1 GbE, 3 ports PEG ×16`
- **T1** `Gen3 + 5 slots PCH ×1 Gen2 — le **plan de contrôle**, pas un hôte de calcul. Une carte **40GbE**`
- **T1** `va être ajoutée à Hauru (le T7910) pour relier la machine à la chaîne : le Slot2_CPU2 (×16, node`
- **T1** `NUMA 1) est libre si les 4 cartes restent au rig ; le Slot3 est ×4 Gen2 (2 Go/s, **sous** le 40G).`
- **T1** `ring QSFP+ (4,8 Go/s par lien) et le 40G vers Hauru : les **listes valuées** (le format RSN)`
- **T1** `sont **validées à la ligne** — le codec **`liste-h`** (×2,10 et −38 % en logiciel), les`
- **T1** `**trace** (le flux A6.2 : **16,6 Mo par passe de 128 jetons**, soit 130 Ko/token) et le`
- **T1** `**rejeu déterministe**. Débit : 10–40 k tok/s × 130 Ko = **1,3–5,2 Go/s** ; le ring à 4,8 Go/s`
- **T1** `2. **Le natif 11 M en S3, puis le 34 M/73 M en S4.** **M1** (le fit ; **calcul 4,40 Mo à 256**,`
- **T1** `5,09 Mo à 512) reste la première`
- **T1** `exécutables. Le 73 M (293 Mo de DRVM, ~18 Mo à 2 bits) ne tient **pas** en M20K → DDR3 et S4.`
- **T1** `4. **Le bord / le quotidien.** Le natif 11 M (3,61 Mo) résident : latence **déterministe**,`
- **T1** `énergie ; le 3B Q4 (2,1 Go) tient en DDR3 mais à **~4,6 tok/s** (9,7 Go/s) — le GPU garde la`
- **T1** `PCIe ×8 (6,5 Go/s) : son rôle est le **ring externe** (les cartes déportées), le **banc`
- **T1** `**Ce que les 4 cartes ne changent pas.** Le GPU garde le **débit dense** (29,37 G év/s contre`
- **T1** `9,7 Go/s contre la HBM), l'entraînement, et la capacité au-delà de la DDR3. Le FPGA reste un`
- **T1** `(le risque QSFP+) ; (c) la **place du 40G** sur Hauru (Slot2_CPU2 ×16 vs Slot3 ×4 Gen2 ; NUMA :`
- **T1** `hPnPPTAdtwsoGfklmz7LffGcmsNHmpKnN/dZDTyUwPaaEMiDL7LvHGG4xeuTMDVMUkiRXXy939F8b4xXz7vHiSW7iQG5LNpvslVPBan5f8L66tmkUKDUdcQx7/+cmPcFBBGjvHsBlxG63mjUa/UEIODUA9qrajHsp9MsPHj1m784t3mrq9Jt/fwcsIEf721U9sT67JnY`
- **T1** `8PNk+U7KOq4tXeOc9s3DgYNeSqqLZ0eKttgce5j5/o+Dpy7Xt2yNCCL3umrJ8VZX+mSpZGW3ALn0H/c56Qwu7mnQ59BN8u0FrMydT+qtysDE4goZyOf6lKabCm/Bmeas1Y+96wwGhVbg0RKCBOfXJNqGkYaoaDWjd06GFygLJJM+1YtgCeW/riiKZuML2tN2Hs3b5S/u`
- **T1** `| 00:12 | `822e39cc9` | Nuit 19/12 vague 12 — diagnostic N2 large (split + sous-corpus 3,24 Mo), prépa R21 table bruitée et R22 store ; 1 186 fiches / 1 662 JSON |`
- **T1** `| 03:03 | `5a8025695` | Nuit 19/12 vague 15 — N1 48k s2 (12/61, litt. 47/300), N2 3mo négatif 3,5783, R22 relecture 100 % (122 j), filtre 12 s reconstitué ; 1 195 fiches / 1 673 JSON |`
- **T1** `| 03:35 | `90c6cdd69` | Nuit 19/12 vague 16 — N1 40k seed3 16/61 (3 graines 14,33 ± 1,53), filtre 16 s seed2 83,3 % ; 1 197 fiches / 1 674 JSON |`
- **T1** `| 09:13 | `eb329ecd7` | Matin 19/12 vague 18 — réplications : R31 court s2 8/24 (70/72), R21 table s2 30/30, R22 store s2 96,7 % ; 1 201 fiches / 1 678 JSON |`
- **T1** `docs/pilotage/roadmap-a-moteur.md:20:| **A5** | formats, matériels, énergie : SIMD, PTX, FPGA, KV | ✅ / 🧱 | **A5.4** : M0/M1 faits ; **NIC 2 × 40G** installée (10/12, x8 Gen3, NUMA 1, 2/2 liens down) `
- **T1** `| **A2** | placer sur une machine : [KV](../theorie/glossaire/entrees/kv.md) paginé, [GPU](../theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md), [top-k](../theorie/glossaire/entrees`
- **T1** `| **A5** | formats, matériels, énergie : SIMD, PTX, FPGA, KV | ✅ / 🧱 | **A5.4** : M0/M1 faits ; **NIC 2 × 40G** installée (10/12, x8 Gen3, NUMA 1, 2/2 liens down) ; câblage B ; **PHY 40G émet** (`tx_l`
- **T1** `| **A6** | apprendre des flux : capteur hebbien, routage MoE, [élagage](../theorie/glossaire/entrees/elagage.md) | ✅ / ⏳ | **A6.2** : flux **16,6 Mo = 3,12 %** du fichier, **5 400 o/bloc/jeton** ; exp`
- **T1** `| **A8** | l'ordonnanceur place **et** perte : `choisir_avec_perte` | ✅ **opt-in** ; 6 portes épinglées ; **A8.3e** : lot aligné sur le jeton (**0,00 %**, 61,9920 unique, 47,3769 Q4_0) | **A8.3e fait*`
- **T1** `s.  The RX power's at bytes 0x2A-0x31 (raw). Hmm — I need the calibrated values? The raw ADC: 0 = dark.  Hmm — the raw RX power for a lane: 2 bytes. If all 4 are ~0 → dark.  Let me read **bytes 0x2A-0`
- **T1** `ed values? The raw ADC: 0 = dark.  Hmm — the raw RX power for a lane: 2 bytes. If all 4 are ~0 → dark.  Let me read **bytes 0x2A-0x31** (8 bytes = RX1-4). Expose the **high bytes** of each (bytes 0x2A`
- **T1** `bytes. If all 4 are ~0 → dark.  Let me read **bytes 0x2A-0x31** (8 bytes = RX1-4). Expose the **high bytes** of each (bytes 0x2A, 0x2C, 0x2E, 0x30) in the status: `{4×8}`.  The status = `{q1_data[0x2A`
- **T1** ``{4×8}`.  The status = `{q1_data[0x2A], q1_data[0x2C], q1_data[0x2E], q1_data[0x30]}`. Hmm, the addressing.  Hmm. My I2C reads 4 bytes from offset 0x00. Let me change: read **4 bytes from offset 0x2A*`
- **T1** `⏵ **La config IDT est là** : 125 MHz = MINT 25 / N 20 (entrée 100 MHz) — je cherche la séquence d'écriture`
- **T1** `⏵ **Config 125 MHz calculée** (MINT 25 / N 20, octets 0x32/0x14/0x80) : je construis l'écrivain IDT + compteur 125M`
- **T1** `- **bash** `{"command": "mkdir -p ~/fpga-work/idtw && cd ~/fpga-work/idtw && cat > ring_top.v <<'EOF'\n// idt_write — ecrit la config 125 MHz (MINT=25, N=20, entree 100 MHz) dans\n// l'IDT8NxQ001 (0x6`
- **T1** `- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np = pathlib.Path(\"docs/pilotage/en-cours.md\"); t = p.read_text()\nold = \"\"\"**A5.4`
- **T1** `⏵ **CORRECTION MAJEURE** : le compteur tourne (0x140BC8 → 0x1B7E8C → 0x2359FB) — l'horloge 125 MHz est **vivante** ; le « compteur mort » était une erreur de lecture VJTAG !`
- **T1** `- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np = pathlib.Path(\"docs/pilotage/en-cours.md\"); t = p.read_text()\nt = t.replace(\"\"`
- **T1** `[s/v7 4839e5646] A5.4 — CORRECTION : l'horloge 125 MHz est vivante, le « compteur mort » était une erreur d'adresse VJTAG`
- **T1** `* instruction is 0 × 0.`
- **T1** `�w��Wz�O�!�`�(i3%Ah�%4`
- **T1** `�z��r9�3\��ه~F) }��x�y!�`�(i3%Ah�%4`
- **T1** `;�������kفA-TX�Rj�+s�!���r�mj�1����iRl�CĂ�טx�Kl!Zh��1�4��}خ���3u��d��[Ya�<!�`�(i3%Ah�%4`
- **T1** `�[����I[ �!�`�(i3�Q�^�y�N��B�)Yo2��C�������m�!�`�(i3 ���3�Һ�j_ R�ϼ��/Et%�{[���G��!�`�(i3%Ah�%4`
- **T1** `- **17/12** — `preuve` Python 42/42 et CIC Rust parité 42/42 : [`rapport-rsn-preuve.md`](rapport-rsn-preuve.md) · [`rapport-rsn-preuve-rust.md`](rapport-rsn-preuve-rust.md) ; N1 [`rapport-n1-neural-ad`
- **T1** `[still running after 60000ms; moved to background job bash-123]`
- **T1** `[still running after 60000ms; moved to background job bash-127]`
- **T2** `1. **Vérifier physiquement le refclk 644 MHz** vers le PMA (AC-coupling, VCCR).`
- **T2** `> 3. Le **reset** (`rst = ~rst_cnt[19]`) est relâché après **4,19 ms** ; et **`tx_lanes_stable``
- **T2** `# `PHY_REFCLK = 1` confirmé dans le Qsys (644,53125 MHz)`
- **T2** `> soit, d'après `fileset.tcl`, le **644,53125 MHz** (40G, `phy_refclk == 1` → `10312.5`). La`
- **T2** `e40/e40.html:141:        <td class="parametervalue">644.53125 MHz</td>`
- **T2** `e40/e40.xml:272:   parameterizationKey="e40:1.0:AUTO_DEVICE=5SGSMD5K1F40C1,AUTO_DEVICE_FAMILY=Stratix V,AUTO_DEVICE_SPEEDGRADE=1_H1,AUTO_GENERATION_ID=1797171681,AUTO_UNIQUE_ID=(alt_e40_e100:21.1:AN_1`
- **T2** `e40/e40.xml:1181:   parameterizationKey="alt_e40_e100:21.1:AN_100G=0,AN_40GBP=1,AN_40GCR=0,AN_BASER=0,AN_CHAN=1,AN_FEC=0,AN_GIGE=0,AN_PAUSE=3,AN_PAUSE_C0=1,AN_PAUSE_C1=1,AN_SELECTOR=1,AN_TECH=8,AN_XAU`
- … (tronqué)

## 5. Erreurs rencontrées

35 sorties en erreur ou divergentes. Les premières :

- **T1** : -rw-rw-r-- 1 lab lab 735 Dec 19 12:18 /tmp/prog_1-3.1.log 1-3.1: 	FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF); 1-3.2: 1-3.3: 1-3.4:  [exit code: 1]
- **T1** : === VIR 1 -> 667050 ml-pdf/1104115/IDT/IDT8N3Q001/209/3/IDT8N3Q001.html"}`    ``` Fetched https://www.alldatasheetru.com/html-pdf/1104115/IDT/IDT8N3Q001/209/3/IDT8N3Q001.html (HTTP 403)  External web 
- **T2** : build_x8.sh fetch_reference_design.sh gen_events.py host_check.sh install_license.sh jtag_program_svf.sh jtag_read_id.sh jtag_scan.sh pack_lists.py preload_me.c quartus_env.sh quartus_pgm_otma.sh setu
- **T2** : Info: Processing started: Sat Dec 19 13:18:54 2026 Info: Command: quartus_cpf -c output_files/ring_top_time_limited.sof ring_top.svf Error (213031): Programming option to create Serial Vector Format F
- **T2** : Info: ******************************************************************* Info: Running Quartus Prime Convert_programming_file     Info: Version 21.1.1 Build 850 06/23/2022 SJ Standard Edition     Inf
- **T2** : === VIR 1 -> 667050 ml-pdf/1104115/IDT/IDT8N3Q001/209/3/IDT8N3Q001.html"}`    ``` Fetched https://www.alldatasheetru.com/html-pdf/1104115/IDT/IDT8N3Q001/209/3/IDT8N3Q001.html (HTTP 403)  External web 
- **T2** : wire   [31:0] pma_bridge_phy_mgmt_writedata;      // pma_bridge:phy_mgmt_writedata -> gx:phy_mgmt_writedata 	wire    [8:0] pma_bridge_phy_mgmt_address;        // pma_bridge:phy_mgmt_address -> gx:phy_
- **T2** : Info (332111):    6.369 u_e40|e40|GEN_PHY.phy|GEN_40BIT_PMA_SV.pma|BLD_PMA_SV_FULLDUP.sv_pma_full|alt_e40_e4x10|sv_xcvr_low_latency_phy_nr_inst|sv_xcvr_10g_custom_native_inst|sv_xcvr_native_insts[3].g
- **T2** : Info (332111):    1.551 u_e40|e40|GEN_PHY.phy|GEN_40BIT_PMA_SV.pma|BLD_PMA_SV_FULLDUP.sv_pma_full|alt_e40_e4x10|sv_xcvr_low_latency_phy_nr_inst|sv_xcvr_10g_custom_native_inst|sv_xcvr_native_insts[3].g
- **T2** : --- pcs10g_rx_rx_polarity_inv ' --include='*.v' | head -12", "description": "Look for transceiver polarity controls in the generated IP"}`    ``` e40/synthesis/submodules/sv_xcvr_10g_custom_native.sv:
- **T2** : Error: Quartus Prime Analysis & Synthesis was unsuccessful. 3 errors, 0 warnings     Error: Peak virtual memory: 421 megabytes     Error: Processing ended: Sat Dec 19 13:50:41 2026     Error: Elapsed 
- **T2** : 29:Error (10170): Verilog HDL syntax error at ring_top.v(180) near text: ")"; mismatched closing parenthesis . Check for and fix any syntax errors that appear immediately before or at the specified ke
- **T2** : wire   [31:0] pma_bridge_phy_mgmt_writedata;      // pma_bridge:phy_mgmt_writedata -> gx:phy_mgmt_writedata 	wire    [8:0] pma_bridge_phy_mgmt_address;        // pma_bridge:phy_mgmt_address -> gx:phy_
- **T2** : #!/bin/bash # toutes-les-portes.sh — LA PASSE COMPLÈTE, et l'instrument qui manquait. # # POURQUOI CETTE PORTE EXISTE. Le 12 octobre, `tools/porte-gain.sh` §9 exigeait un REFUS # (`--attn-window` en r
- **T3** : 3:set_global_assignment -name TOP_LEVEL_ENTITY ring_top 4:set_global_assignment -name VERILOG_FILE ring_top.v 8:set_location_assignment PIN_M23 -to CLK_125M 9:set_instance_assignment -name IO_STANDARD

## 6. Commits

- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; git status --short; echo ---; git add docs/pilotage/en-cours.md docs/pilotage/roadmap-a-moteur.md docs/pilot
- ps aux | grep -E "archive_sessions|session_report|journal_auto|git commit" | grep -v grep | head -20; echo ---; cd /home/stephane/Data13TB/stephane/GitHub/Qtrin
- A5.4 — horloge MAC/PCS 312,5 MHz : loopback 4/4 (0xA5A503E3), 3 liens DAC, NIC 0/2" 2>&1 | tail -20; echo "=== status"; git status --short | head -20; echo "===
- ps -eo pid,etime,cmd | grep -E "git commit|journal_auto|session_report|archive_sessions|python3 tools" | grep -v grep; echo ---; cd /home/stephane/Data13TB/step
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'EOF' import pathlib p=pathlib.Path('journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/plan.
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; sed -i 's/2026-12-19, 15 h 10 HNE/2026-12-19, 15 h 20 HNE/' docs/pilotage/en-cours.md; git add docs/pilotage
- sleep 10; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; git log --oneline -3; git status --short | head -30; ps -ef | grep -E "session_report|git commit|j
- A5.4 AOC — CAUSE ISOLÉE : rail QSFP 2,68 V côté cartes vs 3,25 V NIC (hors spec 3,135–3,465 V) ; boucle AOC NIC↔NIC 40G 2/2, 3 DAC E3, AOC carte E6/TxLOS ; proc

