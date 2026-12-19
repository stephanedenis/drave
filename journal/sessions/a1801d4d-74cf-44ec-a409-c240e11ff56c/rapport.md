# Session a1801d4d — Reprise des chantiers FPGA

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `a1801d4d-74cf-44ec-a409-c240e11ff56c` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 12:13 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 17 |
| Appels d'outils | 36 |
| Fichiers touchés | 0 |
| Commandes | 29 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — on reprends les chantiers fpga. les cartes ont été rapprochées du cpu et ul y a un nouveau hub usb et 4 fils neufs pour la programmation.

## 2. Déroulé, étape par étape

### Tour 1 — on reprends les chantiers fpga. les cartes ont été rapprochées du cpu et ul y a un nouveau hub usb et 4 fils neufs pour  … [17 caractères tronqués]

*36 appels d'outils.* Actions notables :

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
- … et 17 autres

**Synthèse produite :**

⏵ Attente de la fin de programmation des 4 cartes

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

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

