# 2026-12-12 — Campagnes et mesures

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (64)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 09:16 | `50545e4ca` | A5.4 — bases PMA et table L2P : l'offset 0x22 est une adresse valide du canal 0 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+7) |
| 09:53 | `cac41ddbe` | A5.4 — DEBLOCAGE : uif_ctrl=1 (GO 0x3A=0x6) debloque la lecture PMA (0x104) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+9) |
| 10:06 | `dc573a9d8` | A5.4 — offsets distincts (0x00, 0x10, 0x100) rendent la meme valeur 0x104 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+9) |
| 10:10 | `7c84db746` | A5.4 — carte du basic decodee : mutex/LCH/PCH/status-control/offset/data | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+9) |
| 10:17 | `f7ce2c6f8` | A5.4 — uif_mif_mode : 00 auto-stream, 01 manual, 1x raw ; notre correctif = 01 (bon mode) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+9) |
| 10:24 | `9c2f639a2` | A5.4 — l'offset est transmis : uif_addr_offset -> uif_addr -> ctrl_addr | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 10:28 | `1b2259080` | A5.4 — readdata_for_user = master_readdata : le 0x104 est la reponse du basic | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+9) |
| 10:33 | `a682100ff` | A5.4 — hierarchie du basic : readdata = DPRIO natif 16 bits/interface | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+9) |
| 10:48 | `b4378099b` | A5.4 — les bases des canaux physiques (0x258, 0x300, 0x4B0) rendent aussi 0x104 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+9) |
| 10:52 | `a161ba1d9` | A5.4 — sequence du direct/basic : verrou (arbitre + canal) avant offset/data | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+9) |
| 11:08 | `e3c3f0c98` | A5.4 — le verrou est confirme par master_readdata & PHYS_LOCK_GRANTED (bit 8 de 0x104) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 11:11 | `9bb4648d5` | A5.4 — la capture de la donnee se fait dans ST_CHECK_CTRLLOCK, le chemin est correct | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 11:24 | `ec9cb4143` | A5.4 — le native_readdata vient du bundle reconfig_from_xcvr (PMA) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 11:31 | `01294dda8` | A5.4 — SV_XR_STATUS_PLL_LOCKED_OFST = 2 : le bit 2 de 0x104 est le PLL locked | `en-cours.md`, `README.md`, `distribue.md` (+9) |
| 11:57 | `5e5c5a763` | A5.4 — le STATUS renvoie uif_ctrl_rd : 0x104 reflete notre controle, pas le PMA | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 12:00 | `bff0d8449` | A5.4 — le PCH (0x39) = READ_PHY_CH renvoie le mapping {pif, pch}, pas la donnee PMA | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 12:04 | `a61d34d9f` | A5.4 — RECONFIG_USER_OFFSET_WIDTH = 5 : l'offset UIF est sur 5 bits, les offsets testes etaient tronques | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 12:16 | `e0f4f91a0` | A5.4 — les offsets 5 bits valides (0x00, 0x08, 0x10) rendent aussi 0x104 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 12:27 | `1a1562376` | A5.4 — reg_rwdata capture reco_rdata seulement au compte RECO_READ_CAPTURE_COUNT | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 12:33 | `ec17f0aab` | A5.4 — RECO_READ_CAPTURE_COUNT = 3'd2 : la capture native se fait au compte 2 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 12:37 | `0d81e22fc` | A5.4 — chaine de capture complete : compteur 6 -> capture a 2, waitrequest DATA | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 12:40 | `82db51494` | A5.4 — le bundle confirme : native_reconfig_readdata = reconfig_from_xcvr[16 bits] | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 12:47 | `c181d560b` | A5.4 — le controleur du 100G est identique : 0x104 n'est pas un bug du 40G | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 13:00 | `3bd2874ae` | A5.4 — le mode raw donne 0x108 (pas 0x104) : la valeur suit uif_ctrl | `en-cours.md`, `README.md`, `distribue.md` (+9) |
| 13:20 | `4a17a6a94` | A5.4 — 0x2840 decode : bits 6/11/13, la PLL n'est pas verrouillee (tls=0 confirme) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 13:32 | `d34906fbe` | A5.4 — les offsets 0x00/0x04/0x08 rendent la meme valeur 0x2840 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 13:48 | `88fc68459` | A5.4 — le canal logique 1 rend aussi 0x2840 : ni offset ni canal ne changent la valeur | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 13:51 | `df1751f37` | A5.4 — 0x2840 est global : 6 lectures identiques (2 canaux x 3 offsets) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 13:56 | `668d0a339` | A5.4 — carte mgmt_memory_map : 0-7 PHY, 32+ PMA, calibration PDN = 33 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 14:00 | `bea900443` | A5.4 — traduction mgmt -> UIF confirmee : ADDR_XR_MIF_BASE = 0x38 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 14:03 | `d4f7995af` | A5.4 — le cablage reconfig_from_xcvr est correct (IP <-> controleur) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 14:10 | `1ddb3bd17` | A5.4 — ILLEGAL_PHYSICAL_CHNL = 7 : 0x2840 & 7 = 0, pas de canal illegal | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 14:17 | `e9da71300` | A5.4 — synthese 40G : logiciel valide de bout en bout, verrou materiel identifie | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 14:22 | `986264b9f` | A5.4 — carte 1-3.2 : meme 0x2840 (statut 0xA5A50006, rf=1) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 14:26 | `2f629b8cd` | A5.4 — PHY_REFCLK=1 confirme dans le Qsys (644,53125 MHz) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 14:29 | `b0fec8072` | A5.4 — 0x2840 : bit 8 = 0 (lecture valide), bits 2/3 = 0 (PLL non verrouillee) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 14:52 | `ad5a06eb5` | A5.4 — 0x00E01400 decode : bits 10/12/21/22/23 (octets E0 14 00) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 15:24 | `243a32284` | A5.4 — timing du status corrige (read maintenu) : meme 0x00E01400 | `en-cours.md`, `README.md`, `distribue.md` (+9) |
| 15:37 | `05a82ad3d` | A5.4 — comparaison 0x2840 (reconfig) et 0x00E01400 (status) : ni ID ni verrou | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 15:41 | `55c62d032` | A5.4 — le refclk est correctement cable et contraint (clk_ref_clk = CLK_QSFP, 1,551 ns) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 15:55 | `40d55534e` | A5.4 — 0x2840 introuvable dans le RTL local (valeur interne du PMA) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+9) |
| 16:02 | `46c3c6329` | A5.4 — la page TX PHY Address Map (732147) redirige vers corpredirect (anti-bot) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+11) |
| 16:45 | `eec23c5e5` | A5.4 — logique de decision de ring_node : champs et priorites | `en-cours.md`, `README.md`, `distribue.md` (+11) |
| 17:06 | `3e13e4f27` | A5.4 — decouverte : liste [1,2,3,4,5] au retour du n5 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 17:54 | `fac19edee` | A5.4 — consommation au n1 : loc=1, le paquet dst=1 est consomme | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 18:12 | `9ca626045` | A5.4 — cartes 1-3.3 et 1-3.4 : 0x00E01400 (et non 0xA5A5) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |
| 18:16 | `19bd87d63` | A5.4 — le SVF programme sur 1-3.3/1-3.4 est identique au bitstream local | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |
| 18:20 | `0829e3210` | A5.4 — les trois cartes repondent le meme IDCODE (0x029070dd) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 18:24 | `848fd8948` | A5.4 — le hub VJTAG est identique sur 1-3.3 et 1-3.1 (VIR 0-3) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |
| 18:32 | `db07b0c90` | A5.4 — PHY_REFCLK fixe a 1 (644,53125 MHz), fileset.tcl introuvable | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |
| 19:45 | `053cae0b2` | A5.4 — 1-3.2 : tx_lanes_stable=1 (contre 0 sur 1-3.1) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |
| 20:08 | `fc09e0331` | A5.4 — statut fiable : 1-3.2 et 1-3.3 saines, 1-3.1 TX mort | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |
| 20:16 | `494772961` | A5.4 — surveillance : 1-3.2 et 1-3.3 stables a 0xA5A50002 sur ~100 s | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |
| 20:20 | `9d6a9a4c5` | A5.4 — je suis sur Hauru : NIC locale, phys_state Disabled sur les 2 ports | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+14) |
| 20:26 | `d307e65bb` | A5.4 — les modules NIC sont des QSFP-40G-SR4 : ils emettent, ne recoivent rien | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 21:02 | `397f5b8b3` | A5.4 — cage QSFP1 du FPGA : un module present, mais pas un module 40G optique | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |
| 21:16 | `fe10cda51` | A5.4 — connecteurs : FPGA 0x06 (fibre attachee) vs NIC 0x0C (MPO/SR4) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |
| 21:24 | `4f337da35` | A5.4 — la fibre est branchee : la NIC recoit de la lumiere sur 2-3 voies sur 4 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |
| 21:48 | `42994c5e7` | A5.4 — la direction NIC->FPGA est morte : le module du FPGA ne recoit rien | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |
| 22:17 | `b587e34f0` | A5.4 — base de mesure : statut + modules par cage sur les quatre cartes | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |
| 22:21 | `8332bbb4b` | A5.4 — plan 40G/ring : mesures, trois verrous, cinq etapes | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |
| 22:39 | `a45de0263` | A5.4 — design 2 ports : generation OK, fit echoue (refclk B1R + reconfig) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |
| 22:43 | `1217b50f4` | A5.4 — le refclk de QSFP0 existe : REFCLK2R sur R5/R6 (bank GXB_R1) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 22:59 | `e8e7f1fed` | A5.4 — 2 ports essai 2 : le refclk R5/R6 fonctionne, il manque le controleur de reconfig | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |

## Chiffres du jour

`100 s` · `1,551 ns` · `1,551`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `7a735ad3-cc0e-41e1-b91f-478c2ac09952` — Ajout carte 2x 40Gbps boucle FPGA (début 2026-12-10 12:35, 58.8 h) → [rapport](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/rapport.md) · [digest](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/rapport-0x2840-global.md](../../reports/rapport-0x2840-global.md)
- [reports/rapport-0x2840-introuvable.md](../../reports/rapport-0x2840-introuvable.md)
- [reports/rapport-0x2840.md](../../reports/rapport-0x2840.md)
- [reports/rapport-100g.md](../../reports/rapport-100g.md)
- [reports/rapport-732147.md](../../reports/rapport-732147.md)
- [reports/rapport-base-mesure.md](../../reports/rapport-base-mesure.md)
- [reports/rapport-basic-map.md](../../reports/rapport-basic-map.md)
- [reports/rapport-basic-readdata.md](../../reports/rapport-basic-readdata.md)
- [reports/rapport-bundle-rdata.md](../../reports/rapport-bundle-rdata.md)
- [reports/rapport-canaux.md](../../reports/rapport-canaux.md)
- [reports/rapport-carte132.md](../../reports/rapport-carte132.md)
- [reports/rapport-cartes-133-134.md](../../reports/rapport-cartes-133-134.md)
- [reports/rapport-comparaison.md](../../reports/rapport-comparaison.md)
- [reports/rapport-connecteur-fpga.md](../../reports/rapport-connecteur-fpga.md)
- [reports/rapport-consommation-n1.md](../../reports/rapport-consommation-n1.md)
- [reports/rapport-decouverte-liste.md](../../reports/rapport-decouverte-liste.md)
- [reports/rapport-deux-ports-2.md](../../reports/rapport-deux-ports-2.md)
- [reports/rapport-deux-ports.md](../../reports/rapport-deux-ports.md)
- [reports/rapport-hauru-local.md](../../reports/rapport-hauru-local.md)
- [reports/rapport-hub-vjtag.md](../../reports/rapport-hub-vjtag.md)
- [reports/rapport-idcode-cartes.md](../../reports/rapport-idcode-cartes.md)
- [reports/rapport-illegal.md](../../reports/rapport-illegal.md)
- [reports/rapport-l2p.md](../../reports/rapport-l2p.md)
- [reports/rapport-lanes-nic.md](../../reports/rapport-lanes-nic.md)
- [reports/rapport-lch1.md](../../reports/rapport-lch1.md)
- [reports/rapport-lock-bits.md](../../reports/rapport-lock-bits.md)
- [reports/rapport-lock-confirm.md](../../reports/rapport-lock-confirm.md)
- [reports/rapport-lock.md](../../reports/rapport-lock.md)
- [reports/rapport-mgmt-map.md](../../reports/rapport-mgmt-map.md)
- [reports/rapport-module-fpga.md](../../reports/rapport-module-fpga.md)
- [reports/rapport-module-nic.md](../../reports/rapport-module-nic.md)
- [reports/rapport-native-readdata.md](../../reports/rapport-native-readdata.md)
- [reports/rapport-offset-transmis.md](../../reports/rapport-offset-transmis.md)
- [reports/rapport-offset-width.md](../../reports/rapport-offset-width.md)
- [reports/rapport-offsets-0x2840.md](../../reports/rapport-offsets-0x2840.md)
- [reports/rapport-offsets-5bits.md](../../reports/rapport-offsets-5bits.md)
- [reports/rapport-offsets-same.md](../../reports/rapport-offsets-same.md)
- [reports/rapport-phy-ch.md](../../reports/rapport-phy-ch.md)
- [reports/rapport-plan-40g-ring.md](../../reports/rapport-plan-40g-ring.md)
- [reports/rapport-qsys-refclk.md](../../reports/rapport-qsys-refclk.md)
- [reports/rapport-raw-mode.md](../../reports/rapport-raw-mode.md)
- [reports/rapport-re-test-132.md](../../reports/rapport-re-test-132.md)
- [reports/rapport-read-capture.md](../../reports/rapport-read-capture.md)
- [reports/rapport-readdata-user.md](../../reports/rapport-readdata-user.md)
- [reports/rapport-reco-capture.md](../../reports/rapport-reco-capture.md)
- [reports/rapport-reco-count.md](../../reports/rapport-reco-count.md)
- [reports/rapport-reco-full.md](../../reports/rapport-reco-full.md)
- [reports/rapport-refclk-param.md](../../reports/rapport-refclk-param.md)
- [reports/rapport-refclk-qsfp0.md](../../reports/rapport-refclk-qsfp0.md)
- [reports/rapport-refclk-wiring.md](../../reports/rapport-refclk-wiring.md)
- [reports/rapport-ring-node-dec.md](../../reports/rapport-ring-node-dec.md)
- [reports/rapport-rx-fpga.md](../../reports/rapport-rx-fpga.md)
- [reports/rapport-status-0xE01400.md](../../reports/rapport-status-0xE01400.md)
- [reports/rapport-status-bits.md](../../reports/rapport-status-bits.md)
- [reports/rapport-status-timing.md](../../reports/rapport-status-timing.md)
- [reports/rapport-statut-fiable.md](../../reports/rapport-statut-fiable.md)
- [reports/rapport-surveillance-cartes.md](../../reports/rapport-surveillance-cartes.md)
- [reports/rapport-svf-identique.md](../../reports/rapport-svf-identique.md)
- [reports/rapport-synthese-40g.md](../../reports/rapport-synthese-40g.md)
- [reports/rapport-translation.md](../../reports/rapport-translation.md)
- [reports/rapport-uif-ctrl-rd.md](../../reports/rapport-uif-ctrl-rd.md)
- [reports/rapport-uif-ctrl.md](../../reports/rapport-uif-ctrl.md)
- [reports/rapport-uif-modes.md](../../reports/rapport-uif-modes.md)
- [reports/rapport-wiring.md](../../reports/rapport-wiring.md)

<!-- notes -->

<!-- /notes -->
