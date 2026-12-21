# Session ff6a465c — Échec connexion FPGA directe au PC

> **Journaux :** [le jour](../../2026-12-21/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `ff6a465c-a1c6-40c2-bbe3-b58174d85e38` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-21 12:09 |
| Durée | 1.2 h |
| Tours | 4 |
| Messages | 54 |
| Appels d'outils | 65 |
| Fichiers touchés | 0 |
| Commandes | 54 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — brancher le fpga directement dans ce pc n'a pas fonctionné. problème de bios? On peut configurer la carte en x8x8 sans qsfp elle est présentement accessible seulement par usb pour qu'on la programme. je réessaie une fois la config de la carte prête

**Tour 2** — peut-on insérer à chaud?

**Tour 3** — donc j'éteinds, mais tu voulais un reboot seulement

**Tour 4** — la carte n'est pas dans l'ordinateur, seulement sur un riser d'alimentation

## 2. Déroulé, étape par étape

### Tour 1 — brancher le fpga directement dans ce pc n'a pas fonctionné. problème de bios? On peut configurer la carte en x8x8 sans q … [128 caractères tronqués]

*34 appels d'outils.* Actions notables :

- bash — List repository root and pilotage docs
- grep
- bash — List GitHub repos and read current state doc
- bash — List hardware repo contents
- bash — List FPGA session journal and recent commits
- bash — Read FPGA session journal and new session files
- bash — List Hauru docs and BIOS/PCIe files
- bash — Read rig BIOS documentation
- bash — Inspect host PCIe and USB devices
- bash — Inspect FPGA-Stratix-V designs and build artifacts
- bash — Read PCIe x1 project doc and README
- bash — Inspect FPGA build tools, work dirs, and RTL
- bash — Read Hauru PCIe bifurcation journals
- bash — Read the new session report and digest
- … et 17 autres

**Synthèse produite :**

⏵ Bitstream x8x8 sans QSFP chargé en SRAM via USB

**Non, ce n'est pas le BIOS.** Avant ma programmation, la carte ne présentait **aucun endpoint PCIe** : la flash contient `safe_idle` (aucun Hard IP) et la SRAM un design de diagnostic (I2C/40G) qui ne parle que par le JTAG USB. Le FT232H répond bien (`3-14`, IDCODE `0x029070dd`). Sur Hauru, le root port `a0:02.0` (Slot1_CPU2, x16) est absent de `lspci` simplement parce que le BIOS A34 ne l'active pas quand aucun endpoint ne répond au POST. Preuve que le slot et le BIOS savent le faire : la Radeon était derrière `a0:02.0` → `a1:00.0` le 09/12, et la Storey Peak d'usine `1414:b101` (Gen3 x8) s'était énumérée sur Hauru le 25/09 dans ce même slot.

**C'est prêt et déjà programmé via l'USB :**

- Design de référence `otma_bringup` : **2 × Hard IP PCIe x8 Gen2** (`1172:00a7`), **sans transceiver ni 40G/QSFP** — les broches XCVR QSFP sont commentées dans le QSF ; seuls DDR3, Nios et I2C QSFP sont présents. **Aucun câble QSFP n'est requis.**
- SVF : `work/x1/otma_bringup.svf` (md5 `a067f1ea…c4e490`), programmé en SRAM par OpenOCD à 6 MHz : **42,1 s, 20 commandes, 0 erreur**. USERCODE passé de `0x0253038f` à `0x064370fb`.

**Pour réessayer :**

1. Fais un **reboot à chaud** (`sudo reboot`), **pas une coupure d'alimentation** : la flash contient toujours `safe_idle`, la config PCIe est en SRAM volatile et doit rester alimentée pendant que le BIOS ré-énumère le lien. Je n'ai pas redémarré Hauru moi-même pour ne pas couper la session.
2. Vérifie au retour :
   ```bash
   lspci -Dnn | grep -i 1172          # attendu : 1172:00a7
   lspci -vv -s <bus>:00.0 | grep -E 'LnkCap|LnkSta'
   ```
   Attendu : un endpoint **x8** Gen2 (5 GT/s), et le root port `a0:02.0` qui réapparaît.
3. Concernant le **x8x8** : le bitstream contient bien les deux HIP x8, mais le BIOS A34 du T7910 n'expose pas la bifurcation x8x8 ; on s'attend donc à **un seul endpoint x8** (le 2ᵉ HIP reste down), ce qui suffit déjà pour le test PCIe. Le second n'apparaîtra que si le slot est bifurqué x8x8.
4. Si une coupure d'alimentation survient entre-temps, la carte revient sur `safe_idle` : dis-le-moi, je reprogramme le SVF par USB.

### Tour 2 — peut-on insérer à chaud?

*4 appels d'outils.* Actions notables :

- grep
- bash — Check PCIe hotplug support in kernel and slot topology
- bash — Inspect kernel slot attributes and hotplug drivers

**Synthèse produite :**

⏵ Réponse sur l'insertion à chaud : non pour la carte, oui pour le JTAG + reboot à chaud

**Non — pas d'insertion à chaud de la carte dans le T7910.** Les slots CPU2 ne sont pas hot-plug : aucun contrôleur `pciehp`/`shpchp` chargé, aucun attribut `power`/`attention` sur les slots, pas de signal `MRL`/`PwrCtrl`. La Storey Peak est alimentée par le slot (pas de connecteur d'alimentation auxiliaire). L'insérer sous tension risque un court-circuit/arc sur le 12 V/3,3 V et d'endommager la carte. Il faut toujours éteindre la machine, couper l'alimentation, insérer, puis rallumer.

En revanche, ce qui se fait « à chaud » sans danger ici :

- **programmer le FPGA par le JTAG USB** pendant que la carte est déjà en place (c'est ce que je viens de faire : SVF x8x8 en SRAM, 42 s, 0 erreur) ;
- **redémarrer à chaud** (`sudo reboot`) ensuite : l'alimentation du slot reste présente, la SRAM garde le bitstream PCIe, et le BIOS ré-énumère le lien (`a0:02.0` → endpoint `1172:00a7`). Une coupure d'alimentation, elle, efface la SRAM et rechargerait la flash `safe_idle` (aucun PCIe).

Et pas de contournement par `rescan` : le root port `a0:02.0` n'est pas exposé dans Linux parce que le BIOS ne l'active que si un endpoint répond au POST ; un réveil à chaud (reboot) est nécessaire. La carte est prête pour ce reboot.

### Tour 3 — donc j'éteinds, mais tu voulais un reboot seulement

**Synthèse produite :**

⏵ Clarification : reboot à chaud sans coupure d'alimentation

Oui, désolé — c'est **reboot à chaud seulement**. L'arrêt complet n'était que pour insérer ou retirer physiquement la carte. Comme elle est **déjà en place et programmée en SRAM**, il ne faut pas couper l'alimentation :

- **À faire :** `sudo reboot` (redémarrage logiciel, l'alimentation du slot reste présente → la SRAM garde le bitstream PCIe).
- **À ne pas faire :** `poweroff`, `shutdown`, ou couper l'interrupteur → la SRAM est effacée et la carte redémarre sur la flash `safe_idle` (aucun PCIe).

Si jamais tu coupes quand même, ce n'est pas grave : dis-le-moi, je reprogramme le SVF par USB une fois Hauru rallumé, puis on refait le reboot à chaud.

### Tour 4 — la carte n'est pas dans l'ordinateur, seulement sur un riser d'alimentation

*27 appels d'outils.* Actions notables :

- bash — Verify JIC image and flash programming procedure
- bash — Read Quartus programmer helper and check FTDI
- bash — Validate flash JIC image and Quartus programmer setup
- ask_user_question
- bash — Regenerate EPCQ256 JIC and compare with existing
- bash — Flash load SFL then write otma_bringup JIC
- bash — Check initial flash log for immediate errors
- bash — Inspect Quartus cable detection and JTAG state
- bash — Test Quartus cable listing after clean OpenOCD init
- bash — Test whether early grep pipe breaks cable detection
- bash — Load SFL and write otma_bringup JIC to flash
- bash — Check flash job log for early errors
- bash — Inspect jtagd state and cable enumeration
- bash — Load SFL and write JIC with warm jtagd
- … et 10 autres

**Synthèse produite :**

⏵ Flash gravée avec succès : la carte exposera son endpoint PCIe au prochain boot

C'est fait — gravure flash terminée avec succès via USB, sans erreur :

- **SFL** chargé en SRAM : 4 min 21 s (`Configuration succeeded`, 0 erreur).
- **Effacement + programme + vérification CRC** de `otma_bringup.jic` : 23 min 25 s, **0 erreur / 0 warning**, `CRC verification` OK (checksum Quartus `0x6F04388A`, device `5SGSMD5K1`, silicon ID `0x19`).
- L'image gravée est bien celle de `otma_bringup.sof` : JIC régénéré et identique bit à bit (md5 `4b4cf94f…`). C'est le design **2 × Hard IP PCIe x8 Gen2** (`1172:00a7`), sans transceiver 40G ni QSFP ; une seule HIP liera en x8 sans bifurcation x8x8 (la 2ᵉ restera down).

**Tu peux maintenant :**

1. Couper l'alimentation du riser (la flash garde la config, ce n'est plus volatile).
2. Installer la carte dans le PC — idéalement `Slot1_CPU2` (le x16).
3. Rallumer : au POST, la carte se configure depuis la flash et doit s'énumérer (pas besoin de USB ni de reboot à chaud cette fois).
4. Vérifier :
   ```bash
   lspci -Dnn | grep -iE '1172|1414'          # attendu : 1172:00a7
   lspci -vv -s <bus>:00.0 | grep -E 'LnkCap|LnkSta'
   ```
   Attendu : `LnkSta` en **x8 Gen2 (5 GT/s)** et le root port `a0:02.0` qui réapparaît.

Si tu veux revenir en arrière plus tard : `safe_idle.jic` et les sauvegardes d'usine par carte sont dans le dépôt `FPGA-Stratix-V` (`safe_idle/`, `backups/`), rechargeables par la même procédure SFL. Dis-moi quand Hauru a démarré avec la carte dans le slot, je vérifie l'énumération et le lien.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** List repository root and pilotage docs
- **T1** List GitHub repos and read current state doc
- **T1** List hardware repo contents
- **T1** List FPGA session journal and recent commits
- **T1** Read FPGA session journal and new session files
- **T1** List Hauru docs and BIOS/PCIe files
- **T1** Read rig BIOS documentation
- **T1** Inspect host PCIe and USB devices
- **T1** Inspect FPGA-Stratix-V designs and build artifacts
- **T1** Read PCIe x1 project doc and README
- **T1** Inspect FPGA build tools, work dirs, and RTL
- **T1** Read Hauru PCIe bifurcation journals
- **T1** Read the new session report and digest
- **T1** Read second HIP and multi-card docs
- **T1** List all PCIe devices, root ports, and slots
- **T1** Inspect reference design outputs and work artifacts
- **T1** Read JTAG scripts and toolchain doc
- **T1** Map PCIe topology and check USB tree
- **T1** Scan JTAG chain and read FPGA IDCODE
- **T1** Inspect reference design Qsys PCIe configuration
- **T1** Check Quartus license and existing NIPADA QSF
- **T1** Search Hauru logs for past FPGA enumeration and root ports
- **T1** Inspect reference design fit report and compile logs
- **T1** Check PCIe HIP and QSFP pin settings in reference Qsys/QSF
- **T1** Read FPGA bring-up journal for past PCIe tests
- **T1** Verify SVF hash, both HIPs, and USB location
- **T1** Search prior otma_bringup enumeration tests and driver
- **T1** Read latest FPGA 40G report for context
- **T1** Program reference x8x8 SVF into FPGA SRAM over USB
- **T1** Verify JTAG state and check PCIe visibility
- **T2** Check PCIe hotplug support in kernel and slot topology
- **T2** Inspect kernel slot attributes and hotplug drivers
- **T4** Verify JIC image and flash programming procedure
- **T4** Read Quartus programmer helper and check FTDI
- **T4** Validate flash JIC image and Quartus programmer setup
- **T4** Regenerate EPCQ256 JIC and compare with existing
- **T4** Flash load SFL then write otma_bringup JIC
- **T4** Check initial flash log for immediate errors
- **T4** Inspect Quartus cable detection and JTAG state
- **T4** Test Quartus cable listing after clean OpenOCD init
- … et 14 autres

## 4. Mesures et résultats marquants

- **T1** `- **Ce qu'elle fait** : **F0 ✅** RSN valide 4/4, complet exact 4/4 (chrF 100), sans structure 85,93 (0/4), sémantique 18,63 (atomes 1,000), sonde style 81,25 % (p 0,005), portabilité EN ; 14 tests ([f`
- **T1** `- **Modèle fr-RSN (F0) — fait 21/12** : RSN valide 4/4, complet exact 4/4 (chrF 100), sans structure 85,93 (0/4), sémantique 18,63 (atomes 1,000) ; sonde style 81,25 % (p 0,005), portabilité EN ([fich`
- **T1** `| dernière passe complète | **21/12 04 h 10 → 06 h 16** : 115 portes, 112 vertes, 2 tolérées (`indice`, `melange`), 1 transitoire (`n3-court`, CV 25 %) corrigée/rejouée verte → 113/2 effectif | `work/`
- **T1** `| **N — le natif** | DRVM, N3, N6.6f, N6.7 clos, N4 règles couvertes ; N1 20× **8k 2 graines (16/61, 14/61) + 16k 2 graines (19/61 F1 0,5358 ; 18/61 F1 0,560 ; nature 48/45 ; externe 51/53 ; gabarits `
- **T1** `| **R — le lecteur** | R0.1–R0.3/R0.6/R0.7 ; R21/R22/R31 prototypes ; R4.1–R4.3 ; R31 ablation neg seule 2 graines : 8/24, 72/72, 0 code ; 112 o format 6/6 contenu 0/6 ; **+57 docs : 9/24+9/24, 0 code`
- **T1** `| **F — fr-RSN** | **F0 ✅** structure/style + pack FR, RSN v0 étendue, 4 modes ; complet exact 4/4 (chrF 100), sémantique 18,63 (atomes 1,000), sonde style 81,25 % (p 0,005), portabilité EN | **F1** g`
- **T1** `- **N1/N2** : N1 16k répliqué 2 graines (reel 18,5/61, F1 0,548 ; nature 48/45 ; externe 51/53 ; gabarits ≥95 %) ; 24k lr5e-6 positif partiel (reel 16,5/61) ; 50 % exact loin ; N2 large 40k val 2,7087`
- **T1** `- **T — traduction RSN** : T0/T1 faits (T1 négatif : 15,87 vs 23,33, 0/30 ; allemand 1,61 préd./par, 31,45 % vides) → restent : « simple », élargissement du corpus, Qwen local, modules T2 ([roadmap T]`
- **T1** `94c952a7a MODÈLE FR-RSN — LOGIQUE FLOUE CPU, DOCUMENTS COMPLETS fr→RSN→fr : RSN valide 4/4, COMPLET EXACT 4/4 (chrF 100), SANS STRUCTURE 85,93 (signature 0/4), SÉMANTIQUE 18,63 (atomes 1,000, lignes 4`
- **T1** `ee25e87eb T1 TRADUCTION RSN/INTERLINGUA — baseline NÉGATIVE : macro V1 chrF 15,87 contre plancher 23,33 (−7,46, 0/30 directions positives), interlingua fidèle 11 180/11 180, aucune réalisation en lang`
- **T1** `41c741d9c BILAN NUIT AUTONOME 20/12 19:45 → 21/12 08:00 — P0 natif/porte 115/modèle complet (9,5e-6) ; R31 curriculum 11/24+9/24 et copie 11/24+10/24 (72/72 sur 2 graines, 0 code cible, resumer 0/6) ;`
- **T1** `0113cfb9f PASSE 115 + FIX INTERLINGUA/N3-COURT — 115 portes : 111 vertes, 2 tolérées (indice 876 s, melange 108 s), 2 transitoires corrigées et rejouées vertes : interlingua (filtre blocs de code mark`
- **T1** `d45925fea R31 COPIE/LECTURE CIBLÉE — 508 exemples directs (127 docs × 4, train 1 389, 0 collision) : seed1 11/24, seed2 10/24, contrôles 72/72 sur les deux graines, 0 code cible, resumer contenu 0/6 →`
- **T1** `2bb3199a9 N1 24K LR 5E-6 — positif partiel : reel 16/61 F1 0,5394 stable, nature 57/300 (19 %, F1 0,4757) vs 48/45, externe 59/500 (parse 500/500), gabarits 199/192 sur 200 (niveau 16k rétabli) ; crit`
- **T1** `41f217729 N1 24K — plateau/négatif sur l'exact réel : reel 16/61 F1 0,5366 (vs 19/61 seed1 16k, moyenne 18,5), nature 48/300 F1 0,4673, externe 55/500 F1 0,4124 (parse 498/500), gabarits 196/192 sur 2`
- **T1** `- e40 clock fix PLL 125→312.5 MHz, refclk T7/T6 644.53125 MHz, VOD canonical default 50.`
- **T1** `- Major I2C subtlety: `i2c_qsfp.v` `wait_cnt` increments on `hs` ticks (~5 µs each); `134217727` ≈ 671 s refresh! e40vdef/e40q0vdef/e40mon/e40eq16/e40vod63/e40cm80/e40card etc are **slow/stale q_data*`
- **T1** `- SVF conversion: `cd <design>; source /home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/tools/quartus_env.sh; quartus_cpf -c -q 6MHz -g 2.5 -n p output_files/ring_top_time_limited.sof ring_top.s`
- **T1** `- Do not restore VOD10; canonical clock 312.5 MHz and QSFP standard pin mappings; keep passive/direct behavior.`
- **T1** `ct et identités vérifiés par rsn_codec, couches étendues dans l'annotation (hors hash). Réalisation RSN→fr en 4 modes : complet (exact 4/4), sans_style (chrF macro 99,37 ; indentation perdue sur 3 doc`
- **T1** `[still running after 60000ms; moved to background job bash-1088]`
- **T1** `+- **Plan** : A5.4 repris 21/12 — horloge 312,5 MHz,`
- **T1** `40 42 - **Plan** : A5.4 repris 21/12 — horloge 312,5 MHz, 4/4 loopback, 3 liens DAC, AOC NIC↔NIC 2/2 ; cause AOC carte : rail QSFP 2,68 V vs 3,25`
- **T1** `- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'EOF'\nimport pathlib\np=pathlib.Path('docs/pilotage/en-cours.md'); s=p.read_text()\nrepl={\n'- **Plan** : A5.4`
- **T1** `| JTAG | 4 FT232H sur le hub (ports `2-1.3.1..4`), IDCODE `0x029070dd` ×4 | `openocd` |`
- **T1** `(V4L2 + PNG en Python stdlib ; testé le 2026-12-04 : 1920×1080 YUYV, 3,9 Mo.)`
- **T1** `| [`captures/bios-main-800x600.png`](captures/bios-main-800x600.png) | Page **Main** de l'Aptio, 800×600, **noir sur gris** (palette réduite à 2 niveaux) |`
- **T1** `| [`captures/bios-main-2x.png`](captures/bios-main-2x.png) | Même image ×2 (nearest), pour la lisibilité en documentation |`
- **T1** `**Méthode.** Capture VGA-USB en **800×600 YUYV** (12 trames de chauffe, mmap correct), puis **median cut 4 couleurs sans dithering** et remappage : le boîtier décale le noir du BIOS vers un **bleu som`
- **T1** `- Ne pas chercher les performances x8 (le x1 plafonne autour de **500 Mo/s en Gen2** sur le PCH B85, ~1 Go/s en Gen3).`
- **T1** `lecture (`-o "e;fichier.jic;EPCQ256"`, 17 min pour 32 Mo) et l'écriture`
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
- **T1** `| Win-Raid, fil 35074 (2020) | **Dell T7910** | Déverrouillage des menus, dump SPI, mod BIOS (microcode) | BIOS **de type AMI Aptio**, **une seule** puce SPI de **16 Mo** (Winbond W25Q128FVSQ ou MXIC `
- **T1** `| Win-Raid, fil 106018 (2025) | **Dell T7910** | Récupération d'une puce corrompue | Confirme la puce **MX25L12873F 16 Mo** et la nécessité d'un dump **complet** (le dump de 8 Mo était tronqué). |`
- **T1** `- **une seule puce SPI de 16 Mo**, accessible avec une **pince SOIC-8** et un`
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
- **T1** `- Refclk disponible : `CLK_QSFP_OSC` = **644,53125 MHz** (période 1,551 ns, `PIN_T7/T6`).`
- **T1** `(une par carte), chacune en **Gen3 ×8**.`
- **T1** `≈ 6,5 Go/s chacun ; vérifier qu'il n'y a pas d'effondrement (QPI, IOMMU).`
- **T1** `- Dimensionnement indicatif du ring à 4 nœuds : 4,8 Go/s utiles par lien ; le trafic`
- **T1** `débit — **le ring n'est quasi jamais le goulot**, c'est la DDR3 (9,7 Go/s) qui l'est.`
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
- **T1** `1455:  <parameter name="pll_refclk_freq_hwtcl" value="100 MHz" />`
- **T1** `1698:  <parameter name="pll_refclk_freq_hwtcl" value="100 MHz" />`
- **T1** `| ALM | 238 / 172 600 (< 1 %) |`
- **T1** `| Pins | 548 / 864 (63 %) |`
- **T1** `| Bitstream | **`nipada_k1.sof` produit (25 Mo)** |`
- **T1** `| Setup slack | **−3,056 ns** sur `clk` (cible 200 MHz) → fmax ≈ **124 MHz** |`
- **T1** `annonce **2 014 M20K** et **1 590 DSP** pour ce part.`
- **T1** `3. **Le chemin critique ne tient pas 200 MHz** : il faut soit retravailler le pipeline`
- **T1** `du Kernel 1, soit acter ~124 MHz. C'est le premier vrai résultat de timing du projet.`
- **T1** `d'usine se configure en **endpoint PCIe x8** (BAR0 256 Mo) : ce n'est pas ce qu'un`
- **T1** `| Setup / hold | **+6,891 ns / +0,054 ns** (125 MHz) |`
- **T1** `| Images | `safe_idle.sof` (25 Mo), `safe_idle.jic` (32 Mo + en-tête, EPCQ256) |`
- **T1** `« Configuration succeeded — 1 device(s) configured », **3 min 52 s** (25 Mo à 2 MHz).`
- **T1** `**17 min** pour 32 Mo (`Device 1 silicon ID is 0x19`). Fichier obtenu :`
- **T1** `- Une programmation SRAM prend **~4 min** : le `.sof` est décompressé en 25 Mo et poussé`
- **T1** `à 2 MHz. Prévoir le temps, ne pas interrompre.`
- **T1** `- L'écriture flash (32 Mo) est plus longue encore : la lancer en arrière-plan et`
- **T1** `- **4/4 programmées** (SVF `work/x1/otma_bringup.svf`, 53 874 245 o, md5 `a067f1ea…c4e490`, OpenOCD 6 MHz,`
- **T1** `8:Logic utilization (in ALMs) : 23,352 / 172,600 ( 14 % )`
- **T1** `14:Total DSP Blocks : 0 / 1,590 ( 0 % )`
- **T1** `docs/journal-bringup.md:343:- **4/4 programmées** (SVF `work/x1/otma_bringup.svf`, 53 874 245 o, md5 `a067f1ea…c4e490`, OpenOCD 6 MHz,`
- **T1** `# Le lien 40G FPGA était bloqué par l'horloge MAC/PCS à 125 MHz — corrigé à 312,5 MHz`
- **T1** `> exige **≥ 312,5 MHz** (`MAC + PCS clock - at least 312.5Mhz` dans l'adaptateur, ~315 MHz dans`
- **T1** `> l'exemple Intel). Après PLL **125 → 312,5 MHz** : **4/4 cartes** en loopback PMA à `0xA5A503E3``
- **T1** `- Le **bug logiciel** qui maintenait le lien down est l'**horloge MAC/PCS à 125 MHz** au lieu de`
- **T1** `≥ 312,5 MHz ; le transceiver, la PCS 40GBASE-R et le MAC fonctionnent une fois l'horloge corrigée.`
- **T1** `- IP `alt_e40_e100` (Qsys `e40`), 4 × 10,3125 Gbps, QSFP1 (banque B2R, TX J4/G4/E4/C4, RX`
- **T1** ``clk_rxmac` ≥ 312,5 MHz ; `ring_top` les avait reliées à `CLK_125M`.`
- **T1** `- Copie `~/fpga-work/e40clk` : PLL Qsys `clkgen` **125 → 312,5 MHz** (`clk_312`), `rst` maintenu`
- **T1** ``NIC p6p1` est sur `1-3.1 QSFP0` ; le design actuel ne pilote que QSFP1) ; garder les PLL 312,5 MHz.`
- **T1** `Time used: 0m42s10ms`
- **T4** `docs/journal-bringup.md:233:| Images | `safe_idle.sof` (25 Mo), `safe_idle.jic` (32 Mo + en-tête, EPCQ256) |`
- **T4** `1. **Sauvegarde de la flash** (32 Mo, **~17 min** mesurées) :`
- **T4** `3. **Écriture** (32 Mo ; **24 min** mesurées, effacement + programme + CRC) :`
- … (tronqué)

## 5. Erreurs rencontrées

7 sorties en erreur ou divergentes. Les premières :

- **T1** : #!/usr/bin/env bash # ============================================================================= # jtag_scan.sh — scan de la chaîne JTAG de la carte Storey Peak # # Matériel : FTDI FT232H embarqué 
- **T1** : | ALM | 238 / 172 600 (< 1 %) | | Registres | 131 | | DSP | 13 / **1 590** | | M20K | 0 / **2 014** | | Pins | 548 / 864 (63 %) | | Bitstream | **`nipada_k1.sof` produit (25 Mo)** | | Avertissements |
- **T4** : === SFL load 2026-12-21T12:50:59-05:00 === Error (213013): Programming hardware cable not detected
- **T4** : === SFL load 2026-12-21T12:50:59-05:00 === Error (213013): Programming hardware cable not detected === state === Bus 003 Device 013: ID 0403:6014 Future Technology Devices International, Ltd FT232H Si
- **T4** : === START 2026-12-21T12:53:03-05:00 === Open On-Chip Debugger 0.12.0 Licensed under GNU GPL v2 For bug reports, read 	http://openocd.org/doc/doxygen/bugs.html adapter speed: 2000 kHz  jtag Info : cloc
- **T4** : === START 2026-12-21T12:53:59-05:00 === === SFL load 2026-12-21T12:53:59-05:00 === Error (213013): Programming hardware cable not detected
- **T4** : === -c 'OTMA FT232H' -a === Error (213013): Programming hardware cable not detected rc=3 === -c 'OTMA FT232H [bus-instance]' -a === 1) OTMA FT232H [bus-instance]   029070DD   5SGSMD5H(1|2|3)/5SGSMD5K1

