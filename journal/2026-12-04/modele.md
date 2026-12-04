# 2026-12-04 — Modèles, entraînement, parcimonie, biologie

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (4)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 00:29 | `043c4f4d5` | Revue adverse — les cinq fiches corrigées : scala (deux échelles de gain, point 1,6 à 0,595), sonde (400 tirages, p 0,0025–0,055), r21 (~4 800 jetons, 8×, codes nus), horizon (−0,26/+0,59, z_r 1,9), pont (fréquences non sauvées) | `en-cours.md`, `README.md`, `memoire.md` (+46) |
| 00:32 | `cba896eb2` | Revue adverse (suite) — la scala porte les deux échelles de gain dans son § 4 (1,6 → 0,595 ; 2,4 → 0,663) et non le seul point 2,4 | `en-cours.md`, `README.md`, `modele.md` (+6) |
| 02:23 | `f2f60e3f1` | R2.1 (0,5B) — le petit modèle est moins trompé par les quasi-appariements : 0,533 contre 0,067 pour le 3B ; le gist gagne sur les deux (0,967 / 0,933) | `en-cours.md`, `README.md`, `docs.md` (+11) |
| 12:25 | `5fa053e2c` | R2.1/N5-contenu — le filtre est indépendant du modèle (1,000 au 0,5B, 88,3 % au 3B) mais le contexte long fait moins de mal au petit (0,533 contre 0,100) ; le tampon du 3B sur 3 graines vaut 0,510 | `en-cours.md`, `README.md`, `docs.md` (+16) |

## Chiffres du jour

`88,3 %` · `1,000` · `0,533` · `0,100` · `0,510` · `0,067` · `0,967` · `0,933` · `0,595` · `0,663` · `4800 jetons` · `0,0025`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `27b4637b-ffe3-4a94-a61c-a99716558c9d` — Chantier préféré en recherche fondamentale (début 2026-12-04 12:36, 0.1 h) → [rapport](../sessions/27b4637b-ffe3-4a94-a61c-a99716558c9d/rapport.md) · [digest](../sessions/27b4637b-ffe3-4a94-a61c-a99716558c9d/digest.md)
- `33313e24-442c-46d5-acef-7a5b38ba57cc` — Améliorer la police pour aller plus loin (début 2026-12-03 22:33, 14.3 h) → [rapport](../sessions/33313e24-442c-46d5-acef-7a5b38ba57cc/rapport.md) · [digest](../sessions/33313e24-442c-46d5-acef-7a5b38ba57cc/digest.md)
- `633dfc38-d48d-4cdb-8719-4d05b1441f30` — Chantier préféré en recherche fondamentale (début 2026-12-03 22:25, 14.4 h) → [rapport](../sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/rapport.md) · [digest](../sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/digest.md)
- `96ee5b99-240c-4029-b384-2af3e23e55f6` — Chantier préféré en recherche fondamentale (début 2026-12-04 00:07, 0.2 h) → [rapport](../sessions/96ee5b99-240c-4029-b384-2af3e23e55f6/rapport.md) · [digest](../sessions/96ee5b99-240c-4029-b384-2af3e23e55f6/digest.md)

## Mesures et rapports touchés

- [reports/README.md](../../reports/README.md)
- [reports/rapport-memoire-contenu.md](../../reports/rapport-memoire-contenu.md)
- [reports/rapport-memoire-horizon.md](../../reports/rapport-memoire-horizon.md)
- [reports/rapport-memoire-scala.md](../../reports/rapport-memoire-scala.md)
- [reports/rapport-pont-dhatu-v14-fr.md](../../reports/rapport-pont-dhatu-v14-fr.md)
- [reports/rapport-r21-gist.md](../../reports/rapport-r21-gist.md)
- [reports/rapport-sonde-atomes-3b.md](../../reports/rapport-sonde-atomes-3b.md)

<!-- notes -->

<!-- /notes -->
