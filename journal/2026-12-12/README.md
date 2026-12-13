# 2026-12-12

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-12-12/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**103 commits** · **1 session(s)** · **6 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| distribue | 22 | [distribue.md](distribue.md) |
| docs | 12 | [docs.md](docs.md) |
| memoire | 3 | [memoire.md](memoire.md) |
| mesures | 64 | [mesures.md](mesures.md) |
| outils | 1 | [outils.md](outils.md) |
| portes | 1 | [portes.md](portes.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `7a735ad3-cc0e-41e1-b91f-478c2ac09952` | Ajout carte 2x 40Gbps boucle FPGA | 2026-12-10 12:35 | 58.8 h | [rapport](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/rapport.md) · [digest](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 09:16 | `50545e4ca` | A5.4 — bases PMA et table L2P : l'offset 0x22 est une adresse valide du canal 0 |
| 09:29 | `d67382f6b` | A5.4 — quatre registres PMA (0x22, 0x61, 0x63, 0x64) rendent tous 0 |
| 09:53 | `cac41ddbe` | A5.4 — DEBLOCAGE : uif_ctrl=1 (GO 0x3A=0x6) debloque la lecture PMA (0x104) |
| 10:06 | `dc573a9d8` | A5.4 — offsets distincts (0x00, 0x10, 0x100) rendent la meme valeur 0x104 |
| 10:10 | `7c84db746` | A5.4 — carte du basic decodee : mutex/LCH/PCH/status-control/offset/data |
| 10:17 | `f7ce2c6f8` | A5.4 — uif_mif_mode : 00 auto-stream, 01 manual, 1x raw ; notre correctif = 01 (bon mode) |
| 10:24 | `9c2f639a2` | A5.4 — l'offset est transmis : uif_addr_offset -> uif_addr -> ctrl_addr |
| 10:28 | `1b2259080` | A5.4 — readdata_for_user = master_readdata : le 0x104 est la reponse du basic |
| 10:33 | `a682100ff` | A5.4 — hierarchie du basic : readdata = DPRIO natif 16 bits/interface |
| 10:48 | `b4378099b` | A5.4 — les bases des canaux physiques (0x258, 0x300, 0x4B0) rendent aussi 0x104 |
| 10:52 | `a161ba1d9` | A5.4 — sequence du direct/basic : verrou (arbitre + canal) avant offset/data |
| 10:55 | `e1e393c19` | A5.4 — la machine d'etats du basic_acq : 16 etats (verrou, LCH, offset, data) |
| 11:08 | `e3c3f0c98` | A5.4 — le verrou est confirme par master_readdata & PHYS_LOCK_GRANTED (bit 8 de 0x104) |
| 11:11 | `9bb4648d5` | A5.4 — la capture de la donnee se fait dans ST_CHECK_CTRLLOCK, le chemin est correct |
| 11:24 | `ec9cb4143` | A5.4 — le native_readdata vient du bundle reconfig_from_xcvr (PMA) |
| 11:31 | `01294dda8` | A5.4 — SV_XR_STATUS_PLL_LOCKED_OFST = 2 : le bit 2 de 0x104 est le PLL locked |
| 11:53 | `291daf5b3` | A5.4 — STATUS = DATA = 0x104 : la valeur vient du chemin, pas du registre DPRIO |
| 11:57 | `5e5c5a763` | A5.4 — le STATUS renvoie uif_ctrl_rd : 0x104 reflete notre controle, pas le PMA |
| 12:00 | `bff0d8449` | A5.4 — le PCH (0x39) = READ_PHY_CH renvoie le mapping {pif, pch}, pas la donnee PMA |
| 12:04 | `a61d34d9f` | A5.4 — RECONFIG_USER_OFFSET_WIDTH = 5 : l'offset UIF est sur 5 bits, les offsets testes etaient tronques |
| 12:16 | `e0f4f91a0` | A5.4 — les offsets 5 bits valides (0x00, 0x08, 0x10) rendent aussi 0x104 |
| 12:23 | `34a998995` | A5.4 — la DATA n'est rendue que si !busy et mode READ : le 0x104 est le statut qui persiste |
| 12:27 | `1a1562376` | A5.4 — reg_rwdata capture reco_rdata seulement au compte RECO_READ_CAPTURE_COUNT |
| 12:33 | `ec17f0aab` | A5.4 — RECO_READ_CAPTURE_COUNT = 3'd2 : la capture native se fait au compte 2 |
| 12:37 | `0d81e22fc` | A5.4 — chaine de capture complete : compteur 6 -> capture a 2, waitrequest DATA |
| 12:40 | `82db51494` | A5.4 — le bundle confirme : native_reconfig_readdata = reconfig_from_xcvr[16 bits] |
| 12:47 | `c181d560b` | A5.4 — le controleur du 100G est identique : 0x104 n'est pas un bug du 40G |
| 13:00 | `3bd2874ae` | A5.4 — le mode raw donne 0x108 (pas 0x104) : la valeur suit uif_ctrl |
| 13:16 | `e9ab02b12` | A5.4 — DEBLOCAGE TOTAL : le busy est le bit 8, le PMA rend 0x2840 |
| 13:20 | `4a17a6a94` | A5.4 — 0x2840 decode : bits 6/11/13, la PLL n'est pas verrouillee (tls=0 confirme) |
| 13:32 | `d34906fbe` | A5.4 — les offsets 0x00/0x04/0x08 rendent la meme valeur 0x2840 |
| 13:48 | `88fc68459` | A5.4 — le canal logique 1 rend aussi 0x2840 : ni offset ni canal ne changent la valeur |
| 13:51 | `df1751f37` | A5.4 — 0x2840 est global : 6 lectures identiques (2 canaux x 3 offsets) |
| 13:56 | `668d0a339` | A5.4 — carte mgmt_memory_map : 0-7 PHY, 32+ PMA, calibration PDN = 33 |
| 14:00 | `bea900443` | A5.4 — traduction mgmt -> UIF confirmee : ADDR_XR_MIF_BASE = 0x38 |
| 14:03 | `d4f7995af` | A5.4 — le cablage reconfig_from_xcvr est correct (IP <-> controleur) |
| 14:10 | `1ddb3bd17` | A5.4 — ILLEGAL_PHYSICAL_CHNL = 7 : 0x2840 & 7 = 0, pas de canal illegal |
| 14:14 | `60fd27fa4` | A5.4 — 0x2840 & 0x1F = 0 : ce n'est pas un registre ID |
| 14:17 | `e9da71300` | A5.4 — synthese 40G : logiciel valide de bout en bout, verrou materiel identifie |
| 14:22 | `986264b9f` | A5.4 — carte 1-3.2 : meme 0x2840 (statut 0xA5A50006, rf=1) |
| 14:26 | `2f629b8cd` | A5.4 — PHY_REFCLK=1 confirme dans le Qsys (644,53125 MHz) |
| 14:29 | `b0fec8072` | A5.4 — 0x2840 : bit 8 = 0 (lecture valide), bits 2/3 = 0 (PLL non verrouillee) |
| 14:33 | `f33ccdbe8` | A5.4 — DECOUVERTE : le bus status du e40 est tire a 0 (readdata non connecte) |
| 14:49 | `89d6f9dfa` | A5.4 — le bus status repond : 0x00E01400 (adresses 0, 6, 7) |
| 14:52 | `ad5a06eb5` | A5.4 — 0x00E01400 decode : bits 10/12/21/22/23 (octets E0 14 00) |
| 15:05 | `7111180a0` | A5.4 — adresse 33 (calibration PDN) : aussi 0x00E01400, le status bus ignore l'adresse |
| 15:08 | `bc2d3a496` | A5.4 — le RTL du bus status est introuvable (IP chiffree) |
| 15:12 | `967fb6d22` | A5.4 — l'exemple Intel utilise le status bus (status_addr/read/readdata_valid) |
| 15:24 | `243a32284` | A5.4 — timing du status corrige (read maintenu) : meme 0x00E01400 |
| 15:33 | `cbef23025` | A5.4 — synthese 40G mise a jour : le bus status confirme le diagnostic |
| 15:37 | `05a82ad3d` | A5.4 — comparaison 0x2840 (reconfig) et 0x00E01400 (status) : ni ID ni verrou |
| 15:41 | `55c62d032` | A5.4 — le refclk est correctement cable et contraint (clk_ref_clk = CLK_QSFP, 1,551 ns) |
| 15:44 | `d5de5ca6c` | A5.4 — roadmap : diagnostic logiciel complet, blocage materiel |
| 15:52 | `b6d802456` | A5.4 — synthese mise a jour (113 rounds) apres la consolidation du diagnostic |
| 15:55 | `40d55534e` | A5.4 — 0x2840 introuvable dans le RTL local (valeur interne du PMA) |
| 15:59 | `0b8734e70` | A5.4 — doc externe reperee : page TX PHY Address Map (Intel 732147) |
| 16:02 | `46c3c6329` | A5.4 — la page TX PHY Address Map (732147) redirige vers corpredirect (anti-bot) |
| 16:06 | `7896bbf77` | A5.4 — l'archive web renvoie 429 : la doc externe est bloquee partout |
| 16:09 | `d672e4010` | A5.4 — correction du markdown de l'etat (A5.4 et basic colles) |
| 16:12 | `bc35919a1` | A5.4 — correction des compteurs de l'en-tete de l'etat (959/1443 -> 1012/1496) |
| 16:16 | `4572df803` | A5.4 — etat du depot : propre hors fichiers pre-modifies |
| 16:26 | `9ec10e4e0` | A5.4 — backlog : l'acces direct 0x20 est perime, prochaine action = calibration/refclk |
| 16:29 | `e7bc28c4a` | A5.4 — ligne d'etat corrigee : STATUS/DATA 0x104 -> DATA 0x2840 |
| 16:34 | `bd0794792` | A5.4 — aucun outil local pour le generateur d'horloge IDT8NxQ001 |
| 16:39 | `ba3b0bfe9` | A5.4 — banc ring 5 noeuds en anneau : 3/5 controles passent |
| 16:45 | `eec23c5e5` | A5.4 — logique de decision de ring_node : champs et priorites |
| 16:55 | `fb5cc0830` | A5.4 — ring 5 noeuds : PASS (forwarding, TTL, mauvaise destination) |
| 17:02 | `cee795bf2` | A5.4 — decouverte : le paquet de type 1 traverse les 5 noeuds |
| 17:06 | `3e13e4f27` | A5.4 — decouverte : liste [1,2,3,4,5] au retour du n5 |
| 17:10 | `178cb87f3` | A5.4 — controle negatif lien coupe : PASS |
| 17:14 | `d3f9f8ea1` | A5.4 — bilan ring 5 noeuds : les 5 controles passent en simulation |
| 17:17 | `c8af1420e` | A5.4 — l'anneau est boucle : n5 P1 -> n1 P1, la liste [1,2,3,4,5] revient |
| 17:21 | `d2284391e` | A5.4 — roadmap mise a jour : ring 5 noeuds 5/5 en simulation, lien 40G bloque |
| 17:37 | `1a2238ec3` | A5.4 — ring 5 noeuds : 5/5 reproductible (re-execution) |
| 17:40 | `be3ee614c` | A5.4 — coherence de l'etat : les trois sources disent la meme chose |
| 17:44 | `33eec4e18` | A5.4 — synthese 40G mise a jour : 137 rounds et ring 5 noeuds |
| 17:47 | `42161338e` | A5.4 — etat final : ring 5 valide, lien 40G bloque, documentation a jour |
| 17:51 | `d059ee5e8` | A5.4 — reports/README.md depasse son budget (4201 / 2800) |
| 17:54 | `fac19edee` | A5.4 — consommation au n1 : loc=1, le paquet dst=1 est consomme |
| 18:01 | `4bdf7718d` | A5.4 — synthese : le ring 5 passe de 5 a 7 tests (consommation n1) |
| 18:04 | `4cec29647` | A5.4 — roadmap : le ring 5 passe de 5/5 a 7/7 |
| 18:12 | `9ca626045` | A5.4 — cartes 1-3.3 et 1-3.4 : 0x00E01400 (et non 0xA5A5) |
| 18:16 | `19bd87d63` | A5.4 — le SVF programme sur 1-3.3/1-3.4 est identique au bitstream local |
| 18:20 | `0829e3210` | A5.4 — les trois cartes repondent le meme IDCODE (0x029070dd) |
| 18:24 | `848fd8948` | A5.4 — le hub VJTAG est identique sur 1-3.3 et 1-3.1 (VIR 0-3) |
| 18:28 | `34099cace` | A5.4 — hypothese : 0x00E01400 sur 1-3.3/1-3.4 = la valeur du bus status |
| 18:32 | `db07b0c90` | A5.4 — PHY_REFCLK fixe a 1 (644,53125 MHz), fileset.tcl introuvable |
| 19:37 | `9118c5e3d` | A5.4 — 0x2840 hors statut documente ; refclk route ; tx_lanes_stable differe |
| 19:45 | `053cae0b2` | A5.4 — 1-3.2 : tx_lanes_stable=1 (contre 0 sur 1-3.1) |
| 20:08 | `fc09e0331` | A5.4 — statut fiable : 1-3.2 et 1-3.3 saines, 1-3.1 TX mort |
| 20:16 | `494772961` | A5.4 — surveillance : 1-3.2 et 1-3.3 stables a 0xA5A50002 sur ~100 s |
| 20:20 | `9d6a9a4c5` | A5.4 — je suis sur Hauru : NIC locale, phys_state Disabled sur les 2 ports |
| 20:26 | `d307e65bb` | A5.4 — les modules NIC sont des QSFP-40G-SR4 : ils emettent, ne recoivent rien |
| 21:02 | `397f5b8b3` | A5.4 — cage QSFP1 du FPGA : un module present, mais pas un module 40G optique |
| 21:16 | `fe10cda51` | A5.4 — connecteurs : FPGA 0x06 (fibre attachee) vs NIC 0x0C (MPO/SR4) |
| 21:24 | `4f337da35` | A5.4 — la fibre est branchee : la NIC recoit de la lumiere sur 2-3 voies sur 4 |
| 21:48 | `42994c5e7` | A5.4 — la direction NIC->FPGA est morte : le module du FPGA ne recoit rien |
| 22:01 | `c0b6d0f53` | A5.4 — diagnostic physique consolide : la fibre passe dans un sens, pas dans l'autre |
| 22:17 | `b587e34f0` | A5.4 — base de mesure : statut + modules par cage sur les quatre cartes |
| 22:21 | `8332bbb4b` | A5.4 — plan 40G/ring : mesures, trois verrous, cinq etapes |
| 22:39 | `a45de0263` | A5.4 — design 2 ports : generation OK, fit echoue (refclk B1R + reconfig) |
| 22:43 | `1217b50f4` | A5.4 — le refclk de QSFP0 existe : REFCLK2R sur R5/R6 (bank GXB_R1) |
| 22:59 | `e8e7f1fed` | A5.4 — 2 ports essai 2 : le refclk R5/R6 fonctionne, il manque le controleur de reconfig |

## Le récit de la journée (écrit à la main)

<!-- notes -->

<!-- /notes -->
