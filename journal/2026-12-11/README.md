# 2026-12-11

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-12-11/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**64 commits** · **1 session(s)** · **5 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| distribue | 23 | [distribue.md](distribue.md) |
| docs | 1 | [docs.md](docs.md) |
| mesures | 37 | [mesures.md](mesures.md) |
| modele | 2 | [modele.md](modele.md) |
| portes | 1 | [portes.md](portes.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `7a735ad3-cc0e-41e1-b91f-478c2ac09952` | Ajout carte 2x 40Gbps boucle FPGA | 2026-12-10 12:35 | 34.1 h | [rapport](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/rapport.md) · [digest](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 08:18 | `dce793b20` | A5.4 — le MAC/PCS 40G tient dans la Stratix V (18 366 cellules, fit 3:49) et se programme sur 4/4 cartes ; le lien reste down (0/2), l'AOC côté NIC est à vérifier |
| 08:54 | `092f26e89` | A5.4 — trois bitstreams 40G (un port, deux ports, reconfig) programmés sur 4/4 cartes, toujours 0/2 liens : la NIC reste Disabled, l'AOC est à vérifier |
| 09:25 | `dbc43bc02` | A5.4 — le registre d'état VJTAG est en place (marqueur 0xA5A5) mais le protocole du hub n'est pas lu ; la liaison 40G reste down (0/2) |
| 10:45 | `6dce53093` | A5.4 — le VJTAG se lit (USER1 + VIR) et la PHY 40G émet sur les deux ports (tx_lanes_stable=1, refclk T7/T6) ; le RX ne deskewe pas encore |
| 11:03 | `a9ce1d6e8` | A5.4 — polarité RX inversée : négatif, la polarité d'origine était la bonne ; le RX ne deskewe toujours pas |
| 11:42 | `d7051dbfa` | A5.4 — loopback série : la PCS ne s'aligne pas même avec son propre TX ; c'est l'initialisation par le bus `status` qui manque |
| 12:16 | `43d481537` | A5.4 — un lecteur de registres `status` (VJTAG IR=3) : 0x000 = 0x00E01400, écriture sans effet ; le mux VIR=7 reste à corriger |
| 12:19 | `2505476e9` | Revue — le loopback PMA du round 5 n'était pas engagé (fit : Serializer Loopback Off) : le test est invalide, l'init de la PCS reste une hypothèse |
| 12:33 | `97aba36bc` | A5.4 — statut direct lu (VIR 0, 0xA5A50002) et version à 0x004 = 0x00E01400 ; loopback toujours ld=0, engagement non prouvé |
| 13:00 | `a3a6439aa` | A5.4 — écritures `status` (0x3 sur 8 adresses, 0x00E01403) : aucun lien ; la faute locale s'explique par l'absence de partenaire RX |
| 13:26 | `392c00e9f` | A5.4 — pré-emphase TX + CTLE RX : toujours ld=0 ; le RTL des CSR de l'IP est chiffré |
| 13:31 | `4b57a518d` | A5.4 — la carte des registres est introuvable des sources locales (sopcinfo, CSR chiffrés, exemples, guide 403) ; bascule vers le forwarding simulé |
| 13:37 | `d4f5840d5` | A5.4 — le nœud de ring (forwarding, TTL, destination) est écrit et compile ; la simulation est bloquée par la licence Questa host-locked |
| 13:43 | `476331cdc` | A5.4 — le nœud de ring passe 8/8 en simulation (Icarus 13) : forwarding, TTL, destination, diffusion, transparence, trame courte ; un bug de nibble trouvé et corrigé |
| 13:47 | `c3e192ffc` | A5.4 — trois nœuds en chaîne : découverte [1,2,3], routage par destination et lien coupé, 4/4 en simulation |
| 13:52 | `cc8bbcb7e` | A5.4 — FIFO et congestion : le nœud de ring passe 9/9 en simulation |
| 14:06 | `1f07762cd` | A5.4 — les deux modules QSFP répondent en I2C (ACK 0xA0) : les AOC sont présents au bout FPGA, le NIC reste down |
| 14:19 | `b65c5509f` | A5.4 — les AOC sont des QSFP28 (0x0D) qui déclarent le 40GBASE-CR4 (octet 131 = 0x08) ; le « décalage VJTAG » était une concaténation de 30 bits |
| 14:22 | `bcdbbc5aa` | A5.4 — le NIC ne voit pas le lien : ports admin UP, sans carrier, phys_state Disabled |
| 14:50 | `e9b14a7dd` | A5.4 — la carte des registres 40G est retrouvée (mgmt_memory_map) ; les lectures MIF via le status et via le reco rendent 0 |
| 15:31 | `b02752065` | A5.4 — l'horloge 125 MHz est morte : la PCS/MAC tenue en reset, cause racine du lien |
| 15:42 | `56a2ebff7` | A5.4 — l'IDT8NxQ001 lit quasi nul (non configuré), cohérent avec l'horloge 125 MHz morte |
| 15:51 | `1869f1490` | A5.4 — écriture de la config 125 MHz dans l'IDT : la séquence passe (état 5), l'horloge reste morte |
| 16:02 | `bc72fcbe1` | A5.4 — après écriture, les registres de l'IDT n'ont pas bougé : NVM vide (MINT=0), config non prise |
| 16:10 | `4a6b91e61` | A5.4 — datasheet IDT inaccessible, compteur CLK_125M a 4 fronts : l'horloge ne tourne pas |
| 16:16 | `4839e5646` | A5.4 — CORRECTION : l'horloge 125 MHz est vivante, le « compteur mort » était une erreur d'adresse VJTAG |
| 16:19 | `52b266234` | Correction — les fiches 19-24 (horloge « morte », IDT) portent la note d'invalidation |
| 16:33 | `a2af3406e` | A5.4 — le compteur du e40 tourne : horloge 125 MHz confirmee vivante dans l'IP ; le dbg du round 19 etait inatteignable |
| 16:40 | `9a71894b9` | A5.4 — tls=0 sur les deux cartes : les PLL TX ne verrouillent pas, le refclk 644 MHz suspect |
| 16:45 | `1f778707e` | A5.4 — compteur e40 à 125 MHz confirmé ; le VJTAG alterne statut et compteur (IR stale) |
| 17:03 | `3e50dbdbd` | A5.4 — statut e40 lu (0xA5A50004, tls=0, lf=1) : les deux cartes sans PLL TX ; le VJTAG alterne les registres |
| 17:08 | `bb2daeb25` | A5.4 — MIF du controleur : PLL locked 0 et signal detect 0, le PMA ne verrouille pas |
| 17:16 | `add901a84` | A5.4 — le refclk 644 MHz est vivant (compteur LVDS) ; la 125 MHz meurt avec l'entree LVDS |
| 17:32 | `b4de11578` | A5.4 — le 2.5-V PCML ne change rien : tls=0 persiste, le standard IO n'est pas la cause |
| 17:44 | `1046bfda2` | A5.4 — trois standards IO du refclk (1.5-V/2.5-V PCML, LVDS) : meme tls=0, le standard est elimine |
| 18:00 | `c9ded5653` | A5.4 — recalibration PMA via le reconfig : le FSM tourne, tls=0 inchange |
| 18:17 | `8084d1a0b` | A5.4 — le chemin MIF est mort : l'ecriture du loopback 0x61 n'est pas relue, les 0 du MIF sont invalides |
| 18:21 | `1ec6b6d68` | A5.4 — le user_reconfig_access est un passe-plat + arbitre, pas un traducteur d'adresses |
| 18:37 | `f0b4f8ded` | A5.4 — user_reconfig_access integre : la lecture retour du loopback est 0 aussi, le MIF est mort au controleur |
| 18:41 | `125ade9a7` | A5.4 — les MIF de reconfiguration du Qsys : sequences d'opcodes, pas registres adressables |
| 18:48 | `1108b4e9a` | A5.4 — sections du MIF canal : PMA et PCS (dont PCS10G), une sequence complete pas des registres |
| 18:52 | `d5a89c7e6` | A5.4 — la carte de reconfiguration : groupes de 4 mots {opcode, masque, donnee, 0} |
| 18:58 | `e062ebe32` | A5.4 — carte de reconfiguration complete : 32 groupes, dont 24 x 0x3F (canal global) |
| 19:02 | `e940a38c0` | A5.4 — les guides du controleur de reconfiguration restent inaccessibles (403/Cloudflare) |
| 19:10 | `582a940bb` | A5.4 — le RTL du controleur de reconfiguration est en clair : reconfig_mgmt 7 bits, MIF 3 bits |
| 19:16 | `d3da37ab3` | A5.4 — TROUVE : enable_mif = 0 dans le RTL du controleur, la MIF est desactivee par defaut |
| 19:20 | `16c6fd81c` | A5.4 — le wrapper du reco confirme enable_mif(0) et des ports MIF termines |
| 19:24 | `caded342c` | A5.4 — MIF inhibee : reconfig_mif_read tire a 0 (ligne 781), copie locale prete pour l'edition |
| 19:28 | `99d1f6897` | A5.4 — wrapper local edite : enable_mif(1) et ports MIF connectes |
| 19:50 | `ea2c5414c` | A5.4 — MIF activee (build OK) : la lecture de l'adresse 0 rend 0 |
| 20:03 | `774370eaf` | A5.4 — les quatre premieres adresses MIF rendent 0 : protocole a inspecter |
| 20:06 | `59029ccc5` | A5.4 — la MIF est un flux d'enregistrements (SOM/type/data/EOM), pas un espace de registres |
| 20:13 | `54e99e7ce` | A5.4 — le chemin MIF reel est l'UIF (offset 12 bits + mode), pas le stream (tire a 0) |
| 20:17 | `4af491c8e` | A5.4 — protocole UIF decode : 5 registres (LCH/PCH/STATUS/OFFSET/DATA), sequence d'acces |
| 20:21 | `d2324293d` | A5.4 — la MIF est en lecture seule : deux interfaces distinctes (MIF et UIF) |
| 20:28 | `f17d7d46b` | A5.4 — l'UIF est pilote par reconfig_mgmt[2:0] (slot arb_mif), reconfig_mif_* est le stream |
| 20:34 | `5b4d2d552` | A5.4 — carte d'adresses : le MIF est le slot 7 (0x38), sequence 0x38/0x3B/0x3C |
| 20:50 | `2199e193c` | A5.4 — sequence UIF implementee (build OK), lecture DATA 0x3C rend 0 |
| 21:03 | `706add624` | A5.4 — le canal physique (PCH) ne debloque pas la lecture UIF : toujours 0 |
| 21:16 | `7373b17fa` | A5.4 — trois offsets UIF balayes (0x00, 0x01, 0x08) rendent tous 0 |
| 21:22 | `d81c7bf70` | A5.4 — PROTOCOLE COMPLET : le STATUS (0x3A) est le GO, jamais ecrit jusqu'ici |
| 21:35 | `aaa964071` | A5.4 — le GO (0x3A=0x2) est en place, la lecture DATA rend toujours 0 |
| 21:48 | `5d8b3dbfd` | A5.4 — statut UIF 0 (done) apres le GO, mais DATA toujours 0 |
| 22:40 | `2ffd2b1aa` | A5.4 — lecture UIF : statut bit6=busy/bit7=erreur, DATA=uif_readdata si !busy et mode READ |

## Le récit de la journée (écrit à la main)

<!-- notes -->

<!-- /notes -->
