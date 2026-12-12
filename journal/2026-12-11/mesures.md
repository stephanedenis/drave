# 2026-12-11 — Campagnes et mesures

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (37)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 10:45 | `6dce53093` | A5.4 — le VJTAG se lit (USER1 + VIR) et la PHY 40G émet sur les deux ports (tx_lanes_stable=1, refclk T7/T6) ; le RX ne deskewe pas encore | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+8) |
| 11:03 | `a9ce1d6e8` | A5.4 — polarité RX inversée : négatif, la polarité d'origine était la bonne ; le RX ne deskewe toujours pas | `en-cours.md`, `README.md`, `distribue.md` (+7) |
| 12:19 | `2505476e9` | Revue — le loopback PMA du round 5 n'était pas engagé (fit : Serializer Loopback Off) : le test est invalide, l'init de la PCS reste une hypothèse | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+6) |
| 12:33 | `97aba36bc` | A5.4 — statut direct lu (VIR 0, 0xA5A50002) et version à 0x004 = 0x00E01400 ; loopback toujours ld=0, engagement non prouvé | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+9) |
| 13:26 | `392c00e9f` | A5.4 — pré-emphase TX + CTLE RX : toujours ld=0 ; le RTL des CSR de l'IP est chiffré | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+9) |
| 14:06 | `1f07762cd` | A5.4 — les deux modules QSFP répondent en I2C (ACK 0xA0) : les AOC sont présents au bout FPGA, le NIC reste down | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+10) |
| 14:19 | `b65c5509f` | A5.4 — les AOC sont des QSFP28 (0x0D) qui déclarent le 40GBASE-CR4 (octet 131 = 0x08) ; le « décalage VJTAG » était une concaténation de 30 bits | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+11) |
| 15:42 | `56a2ebff7` | A5.4 — l'IDT8NxQ001 lit quasi nul (non configuré), cohérent avec l'horloge 125 MHz morte | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+10) |
| 16:10 | `4a6b91e61` | A5.4 — datasheet IDT inaccessible, compteur CLK_125M a 4 fronts : l'horloge ne tourne pas | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+11) |
| 16:16 | `4839e5646` | A5.4 — CORRECTION : l'horloge 125 MHz est vivante, le « compteur mort » était une erreur d'adresse VJTAG | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+11) |
| 16:40 | `9a71894b9` | A5.4 — tls=0 sur les deux cartes : les PLL TX ne verrouillent pas, le refclk 644 MHz suspect | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+13) |
| 17:08 | `bb2daeb25` | A5.4 — MIF du controleur : PLL locked 0 et signal detect 0, le PMA ne verrouille pas | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+9) |
| 17:16 | `add901a84` | A5.4 — le refclk 644 MHz est vivant (compteur LVDS) ; la 125 MHz meurt avec l'entree LVDS | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+13) |
| 17:32 | `b4de11578` | A5.4 — le 2.5-V PCML ne change rien : tls=0 persiste, le standard IO n'est pas la cause | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+13) |
| 17:44 | `1046bfda2` | A5.4 — trois standards IO du refclk (1.5-V/2.5-V PCML, LVDS) : meme tls=0, le standard est elimine | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+13) |
| 18:00 | `c9ded5653` | A5.4 — recalibration PMA via le reconfig : le FSM tourne, tls=0 inchange | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+13) |
| 18:17 | `8084d1a0b` | A5.4 — le chemin MIF est mort : l'ecriture du loopback 0x61 n'est pas relue, les 0 du MIF sont invalides | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+14) |
| 18:21 | `1ec6b6d68` | A5.4 — le user_reconfig_access est un passe-plat + arbitre, pas un traducteur d'adresses | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+13) |
| 18:37 | `f0b4f8ded` | A5.4 — user_reconfig_access integre : la lecture retour du loopback est 0 aussi, le MIF est mort au controleur | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+13) |
| 18:52 | `d5a89c7e6` | A5.4 — la carte de reconfiguration : groupes de 4 mots {opcode, masque, donnee, 0} | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+13) |
| 18:58 | `e062ebe32` | A5.4 — carte de reconfiguration complete : 32 groupes, dont 24 x 0x3F (canal global) | `en-cours.md`, `README.md`, `distribue.md` (+10) |
| 19:02 | `e940a38c0` | A5.4 — les guides du controleur de reconfiguration restent inaccessibles (403/Cloudflare) | `en-cours.md`, `README.md`, `distribue.md` (+11) |
| 19:10 | `582a940bb` | A5.4 — le RTL du controleur de reconfiguration est en clair : reconfig_mgmt 7 bits, MIF 3 bits | `en-cours.md`, `README.md`, `distribue.md` (+11) |
| 19:16 | `d3da37ab3` | A5.4 — TROUVE : enable_mif = 0 dans le RTL du controleur, la MIF est desactivee par defaut | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 19:20 | `16c6fd81c` | A5.4 — le wrapper du reco confirme enable_mif(0) et des ports MIF termines | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 19:24 | `caded342c` | A5.4 — MIF inhibee : reconfig_mif_read tire a 0 (ligne 781), copie locale prete pour l'edition | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 19:28 | `99d1f6897` | A5.4 — wrapper local edite : enable_mif(1) et ports MIF connectes | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 19:50 | `ea2c5414c` | A5.4 — MIF activee (build OK) : la lecture de l'adresse 0 rend 0 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 20:13 | `54e99e7ce` | A5.4 — le chemin MIF reel est l'UIF (offset 12 bits + mode), pas le stream (tire a 0) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 20:21 | `d2324293d` | A5.4 — la MIF est en lecture seule : deux interfaces distinctes (MIF et UIF) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 20:28 | `f17d7d46b` | A5.4 — l'UIF est pilote par reconfig_mgmt[2:0] (slot arb_mif), reconfig_mif_* est le stream | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 20:34 | `5b4d2d552` | A5.4 — carte d'adresses : le MIF est le slot 7 (0x38), sequence 0x38/0x3B/0x3C | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 20:50 | `2199e193c` | A5.4 — sequence UIF implementee (build OK), lecture DATA 0x3C rend 0 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 21:03 | `706add624` | A5.4 — le canal physique (PCH) ne debloque pas la lecture UIF : toujours 0 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 21:16 | `7373b17fa` | A5.4 — trois offsets UIF balayes (0x00, 0x01, 0x08) rendent tous 0 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 21:35 | `aaa964071` | A5.4 — le GO (0x3A=0x2) est en place, la lecture DATA rend toujours 0 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 21:48 | `5d8b3dbfd` | A5.4 — statut UIF 0 (done) apres le GO, mais DATA toujours 0 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |

## Sessions actives ce jour

- `7a735ad3-cc0e-41e1-b91f-478c2ac09952` — Ajout carte 2x 40Gbps boucle FPGA (début 2026-12-10 12:35, 34.1 h) → [rapport](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/rapport.md) · [digest](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/rapport-adresse-mif.md](../../reports/rapport-adresse-mif.md)
- [reports/rapport-correction-vjtag.md](../../reports/rapport-correction-vjtag.md)
- [reports/rapport-i2c-qsfp.md](../../reports/rapport-i2c-qsfp.md)
- [reports/rapport-idt-config.md](../../reports/rapport-idt-config.md)
- [reports/rapport-idt-datasheet.md](../../reports/rapport-idt-datasheet.md)
- [reports/rapport-map-reconfig.md](../../reports/rapport-map-reconfig.md)
- [reports/rapport-mif-active.md](../../reports/rapport-mif-active.md)
- [reports/rapport-mif-disabled.md](../../reports/rapport-mif-disabled.md)
- [reports/rapport-mif-interne.md](../../reports/rapport-mif-interne.md)
- [reports/rapport-mif-path.md](../../reports/rapport-mif-path.md)
- [reports/rapport-mif-readonly.md](../../reports/rapport-mif-readonly.md)
- [reports/rapport-mif-tie.md](../../reports/rapport-mif-tie.md)
- [reports/rapport-mif-uif.md](../../reports/rapport-mif-uif.md)
- [reports/rapport-mif-wrapper.md](../../reports/rapport-mif-wrapper.md)
- [reports/rapport-mif-zero.md](../../reports/rapport-mif-zero.md)
- [reports/rapport-pcml-25.md](../../reports/rapport-pcml-25.md)
- [reports/rapport-qsfp-id.md](../../reports/rapport-qsfp-id.md)
- [reports/rapport-recal-pma.md](../../reports/rapport-recal-pma.md)
- [reports/rapport-reco-rtl.md](../../reports/rapport-reco-rtl.md)
- [reports/rapport-reconfig-chemin.md](../../reports/rapport-reconfig-chemin.md)
- [reports/rapport-reconfig-doc.md](../../reports/rapport-reconfig-doc.md)
- [reports/rapport-refclk-644.md](../../reports/rapport-refclk-644.md)
- [reports/rapport-refclk-standards.md](../../reports/rapport-refclk-standards.md)
- [reports/rapport-ring-40g-phy.md](../../reports/rapport-ring-40g-phy.md)
- [reports/rapport-tls-zero.md](../../reports/rapport-tls-zero.md)
- [reports/rapport-uif-done.md](../../reports/rapport-uif-done.md)
- [reports/rapport-uif-go-test.md](../../reports/rapport-uif-go-test.md)
- [reports/rapport-uif-pch.md](../../reports/rapport-uif-pch.md)
- [reports/rapport-uif-scan.md](../../reports/rapport-uif-scan.md)
- [reports/rapport-uif-sequence.md](../../reports/rapport-uif-sequence.md)
- [reports/rapport-ura.md](../../reports/rapport-ura.md)
- [reports/rapport-wrapper-mif.md](../../reports/rapport-wrapper-mif.md)

<!-- notes -->

<!-- /notes -->
