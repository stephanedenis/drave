# 2026-12-12 — Documentation, état, conventions

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (12)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 10:55 | `e1e393c19` | A5.4 — la machine d'etats du basic_acq : 16 etats (verrou, LCH, offset, data) | `en-cours.md`, `README.md`, `distribue.md` (+10) |
| 15:44 | `d5de5ca6c` | A5.4 — roadmap : diagnostic logiciel complet, blocage materiel | `en-cours.md`, `roadmap.md`, `README.md` (+8) |
| 15:59 | `0b8734e70` | A5.4 — doc externe reperee : page TX PHY Address Map (Intel 732147) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+11) |
| 16:06 | `7896bbf77` | A5.4 — l'archive web renvoie 429 : la doc externe est bloquee partout | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+8) |
| 16:09 | `d672e4010` | A5.4 — correction du markdown de l'etat (A5.4 et basic colles) | `en-cours.md`, `README.md`, `distribue.md` (+7) |
| 16:12 | `bc35919a1` | A5.4 — correction des compteurs de l'en-tete de l'etat (959/1443 -> 1012/1496) | `en-cours.md`, `README.md`, `docs.md` (+4) |
| 16:16 | `4572df803` | A5.4 — etat du depot : propre hors fichiers pre-modifies | `en-cours.md`, `README.md`, `distribue.md` (+10) |
| 16:26 | `9ec10e4e0` | A5.4 — backlog : l'acces direct 0x20 est perime, prochaine action = calibration/refclk | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+5) |
| 16:29 | `e7bc28c4a` | A5.4 — ligne d'etat corrigee : STATUS/DATA 0x104 -> DATA 0x2840 | `en-cours.md`, `README.md`, `distribue.md` (+7) |
| 17:40 | `be3ee614c` | A5.4 — coherence de l'etat : les trois sources disent la meme chose | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 18:04 | `4cec29647` | A5.4 — roadmap : le ring 5 passe de 5/5 a 7/7 | `en-cours.md`, `roadmap.md`, `README.md` (+11) |
| 19:37 | `9118c5e3d` | A5.4 — 0x2840 hors statut documente ; refclk route ; tx_lanes_stable differe | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+13) |

## Sessions actives ce jour

- `7a735ad3-cc0e-41e1-b91f-478c2ac09952` — Ajout carte 2x 40Gbps boucle FPGA (début 2026-12-10 12:35, 58.8 h) → [rapport](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/rapport.md) · [digest](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/rapport-address-map-doc.md](../../reports/rapport-address-map-doc.md)
- [reports/rapport-archive.md](../../reports/rapport-archive.md)
- [reports/rapport-basic-fsm.md](../../reports/rapport-basic-fsm.md)
- [reports/rapport-coherence.md](../../reports/rapport-coherence.md)
- [reports/rapport-etat-repo.md](../../reports/rapport-etat-repo.md)
- [reports/rapport-refclk-fitter.md](../../reports/rapport-refclk-fitter.md)

<!-- notes -->

<!-- /notes -->
