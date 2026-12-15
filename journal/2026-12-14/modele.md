# 2026-12-14 — Modèles, entraînement, parcimonie, biologie

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (5)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 02:25 | `d26cfbf56` | A6.2 — le chrono sur un second modèle dense : 27/28 à ±2 % ; la part du MLP suit la FFN (84,6 % → 61,4 %) | `en-cours.md`, `README.md`, `distribue.md` (+9) |
| 02:49 | `591b0816e` | A6.2 — la frontière sur un second modèle : Qwen3-0.6B 14+14 = 28 à +2,45 %, frontière 4 096 o (1024 × 4) | `en-cours.md`, `README.md`, `distribue.md` (+10) |
| 17:37 | `4b6242b09` | N6.6f — le moteur exécute les blocs identite et flou : document RSN valide, hash du codec (4cfe5c19), 11/11 contrôles, porte-rsn 8 cas | `format-rsn.md`, `en-cours.md`, `roadmap.md` (+25) |
| 18:05 | `faa5df791` | N4.9 — correction du contrôle : 35/40 au 142 M, 27–31/40 au 34 M pré-entraîné ; le 0/40 de N4.8 venait de l'init (absente) ; exact 0/40 | `N4-usage-sft.md`, `en-cours.md`, `roadmap.md` (+10) |
| 21:43 | `5fc0c91d5` | journal + structures — régénération après la session non-FPGA ; sous-module au modèle deepseek-flash | `README.md`, `distribue.md`, `docs.md` (+10) |

## Chiffres du jour

`+2,45 %` · `× 4` · `2 %` · `84,6 %` · `61,4 %`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — Avancement des travaux sans FPGA (début 2026-12-14 17:27, 4.3 h) → [rapport](../sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md) · [digest](../sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md)
- `c6ec667f-0ebb-46fc-bd50-1cc931237ffc` — Compléter sessions régime de nuit (début 2026-12-13 21:40, 17.5 h) → [rapport](../sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/rapport.md) · [digest](../sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/README.md](../../reports/README.md)
- [reports/rapport-chrono-couches.md](../../reports/rapport-chrono-couches.md)
- [reports/rapport-frontiere-coupe.md](../../reports/rapport-frontiere-coupe.md)
- [reports/rapport-n4-consignes-142m.md](../../reports/rapport-n4-consignes-142m.md)
- [reports/rapport-rsn-blocs.md](../../reports/rapport-rsn-blocs.md)

<!-- notes -->

<!-- /notes -->
