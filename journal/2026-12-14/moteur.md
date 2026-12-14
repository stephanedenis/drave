# 2026-12-14 — Moteur : chargement, calcul, listes, quantification

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (4)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 00:10 | `b9897a50e` | A6.2 — chronomètre par couche : 23/24 à ±2 %, MLP 84,6 % ; 30B MoE, le cache avant le routage (1117 → 232 ms/jeton) | `en-cours.md`, `roadmap.md`, `main.rs` (+11) |
| 00:17 | `3c9f1c845` | A6.2 — compteur d'octets des experts : 1,097 Go/jeton mesuré (dérivé exact), 0,773 au lot 4 (−29,5 %), indépendant du cache | `en-cours.md`, `roadmap.md`, `main.rs` (+11) |
| 02:34 | `00c9d131d` | A6.2 — le chrono du MoE à 32 jetons : profil reproductible (r 0,84), le MLP le porte (r 0,96) ; le négatif de 4 jetons était un effet d'échantillon | `en-cours.md`, `roadmap.md`, `README.md` (+12) |
| 10:31 | `8ccd0643a` | A6.2 — le chrono à Q4_0 : profil plat (23/24, MLP 85,1 %) mais 20 % plus lent que Q8_0 (31,8 contre 26,5 ms/jeton) | `en-cours.md`, `README.md`, `distribue.md` (+9) |

## Chiffres du jour

`85,1 %` · `20 %` · `26,5 ms` · `32 jetons` · `4 jetons` · `−29,5 %` · `1,097 Go` · `1,097` · `0,773` · `2 %` · `84,6 %` · `232 ms`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — Avancement des travaux sans FPGA (début 2026-12-14 17:27, 0.3 h) → [rapport](../sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md) · [digest](../sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md)
- `c6ec667f-0ebb-46fc-bd50-1cc931237ffc` — Compléter sessions régime de nuit (début 2026-12-13 21:40, 17.5 h) → [rapport](../sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/rapport.md) · [digest](../sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/rapport-chrono-couches.md](../../reports/rapport-chrono-couches.md)
- [reports/rapport-compteur-experts.md](../../reports/rapport-compteur-experts.md)

<!-- notes -->

<!-- /notes -->
