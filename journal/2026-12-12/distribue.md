# 2026-12-12 — Régions, flux, protocoles, budgets, pannes

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (22)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 09:29 | `d67382f6b` | A5.4 — quatre registres PMA (0x22, 0x61, 0x63, 0x64) rendent tous 0 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 11:53 | `291daf5b3` | A5.4 — STATUS = DATA = 0x104 : la valeur vient du chemin, pas du registre DPRIO | `en-cours.md`, `README.md`, `distribue.md` (+9) |
| 12:23 | `34a998995` | A5.4 — la DATA n'est rendue que si !busy et mode READ : le 0x104 est le statut qui persiste | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 13:16 | `e9ab02b12` | A5.4 — DEBLOCAGE TOTAL : le busy est le bit 8, le PMA rend 0x2840 | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 14:14 | `60fd27fa4` | A5.4 — 0x2840 & 0x1F = 0 : ce n'est pas un registre ID | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 14:33 | `f33ccdbe8` | A5.4 — DECOUVERTE : le bus status du e40 est tire a 0 (readdata non connecte) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 14:49 | `89d6f9dfa` | A5.4 — le bus status repond : 0x00E01400 (adresses 0, 6, 7) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 15:05 | `7111180a0` | A5.4 — adresse 33 (calibration PDN) : aussi 0x00E01400, le status bus ignore l'adresse | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 15:08 | `bc2d3a496` | A5.4 — le RTL du bus status est introuvable (IP chiffree) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 15:12 | `967fb6d22` | A5.4 — l'exemple Intel utilise le status bus (status_addr/read/readdata_valid) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+10) |
| 15:33 | `cbef23025` | A5.4 — synthese 40G mise a jour : le bus status confirme le diagnostic | `en-cours.md`, `README.md`, `distribue.md` (+8) |
| 16:39 | `ba3b0bfe9` | A5.4 — banc ring 5 noeuds en anneau : 3/5 controles passent | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |
| 16:55 | `fb5cc0830` | A5.4 — ring 5 noeuds : PASS (forwarding, TTL, mauvaise destination) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 17:02 | `cee795bf2` | A5.4 — decouverte : le paquet de type 1 traverse les 5 noeuds | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 17:10 | `178cb87f3` | A5.4 — controle negatif lien coupe : PASS | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 17:14 | `d3f9f8ea1` | A5.4 — bilan ring 5 noeuds : les 5 controles passent en simulation | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 17:21 | `d2284391e` | A5.4 — roadmap mise a jour : ring 5 noeuds 5/5 en simulation, lien 40G bloque | `en-cours.md`, `roadmap.md`, `README.md` (+9) |
| 17:37 | `1a2238ec3` | A5.4 — ring 5 noeuds : 5/5 reproductible (re-execution) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 17:44 | `33eec4e18` | A5.4 — synthese 40G mise a jour : 137 rounds et ring 5 noeuds | `en-cours.md`, `README.md`, `docs.md` (+5) |
| 17:47 | `42161338e` | A5.4 — etat final : ring 5 valide, lien 40G bloque, documentation a jour | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 17:51 | `d059ee5e8` | A5.4 — reports/README.md depasse son budget (4201 / 2800) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 18:28 | `34099cace` | A5.4 — hypothese : 0x00E01400 sur 1-3.3/1-3.4 = la valeur du bus status | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |

## Sessions actives ce jour

- `7a735ad3-cc0e-41e1-b91f-478c2ac09952` — Ajout carte 2x 40Gbps boucle FPGA (début 2026-12-10 12:35, 55.1 h) → [rapport](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/rapport.md) · [digest](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/rapport-busy-fix.md](../../reports/rapport-busy-fix.md)
- [reports/rapport-data-condition.md](../../reports/rapport-data-condition.md)
- [reports/rapport-etat-final.md](../../reports/rapport-etat-final.md)
- [reports/rapport-hypothese-e01400.md](../../reports/rapport-hypothese-e01400.md)
- [reports/rapport-id-registre.md](../../reports/rapport-id-registre.md)
- [reports/rapport-lien-coupe.md](../../reports/rapport-lien-coupe.md)
- [reports/rapport-pdn.md](../../reports/rapport-pdn.md)
- [reports/rapport-pma-4reg.md](../../reports/rapport-pma-4reg.md)
- [reports/rapport-readme-budget.md](../../reports/rapport-readme-budget.md)
- [reports/rapport-ring5-bilan.md](../../reports/rapport-ring5-bilan.md)
- [reports/rapport-ring5-decouverte.md](../../reports/rapport-ring5-decouverte.md)
- [reports/rapport-ring5-pass.md](../../reports/rapport-ring5-pass.md)
- [reports/rapport-ring5-run2.md](../../reports/rapport-ring5-run2.md)
- [reports/rapport-ring5-sim.md](../../reports/rapport-ring5-sim.md)
- [reports/rapport-status-bus.md](../../reports/rapport-status-bus.md)
- [reports/rapport-status-data.md](../../reports/rapport-status-data.md)
- [reports/rapport-status-exemple.md](../../reports/rapport-status-exemple.md)
- [reports/rapport-status-read.md](../../reports/rapport-status-read.md)
- [reports/rapport-status-rtl.md](../../reports/rapport-status-rtl.md)
- [reports/rapport-synthese-40g.md](../../reports/rapport-synthese-40g.md)

<!-- notes -->

<!-- /notes -->
