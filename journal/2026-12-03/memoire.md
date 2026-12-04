# 2026-12-03 — Mémoire épisodique, consolidation, greffe

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (1)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 23:13 | `188db8612` | N6.7 — le pont dhātu × V14 tient en français sans décomposeur anglais : 0,4671 contre 0,1557 (p 0,0012, 319 observables) ; clés réparées 0,3539 (p 0,0175) | `en-cours.md`, `README.md`, `mesures.md` (+10) |

## Chiffres du jour

`0,4671` · `0,1557` · `0,0012` · `0,3539` · `0,0175`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `33313e24-442c-46d5-acef-7a5b38ba57cc` — Améliorer la police pour aller plus loin (début 2026-12-03 22:33, 1.0 h) → [rapport](../sessions/33313e24-442c-46d5-acef-7a5b38ba57cc/rapport.md) · [digest](../sessions/33313e24-442c-46d5-acef-7a5b38ba57cc/digest.md)
- `556cdd10-8f6d-4462-acaf-636864046e67` — Tu es un contrôleur visuel. (début 2026-12-03 08:42, 0.0 h) → [rapport](../sessions/556cdd10-8f6d-4462-acaf-636864046e67/rapport.md) · [digest](../sessions/556cdd10-8f6d-4462-acaf-636864046e67/digest.md)
- `56e3daab-7c1d-4a2e-81a7-65f59bdc194d` — Repo Git pour police web française (début 2026-12-03 08:34, 13.8 h) → [rapport](../sessions/56e3daab-7c1d-4a2e-81a7-65f59bdc194d/rapport.md) · [digest](../sessions/56e3daab-7c1d-4a2e-81a7-65f59bdc194d/digest.md)
- `633dfc38-d48d-4cdb-8719-4d05b1441f30` — Chantier préféré en recherche fondamentale (début 2026-12-03 22:25, 1.1 h) → [rapport](../sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/rapport.md) · [digest](../sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/digest.md)
- `70c1ec42-3f16-4436-9627-831c2b0f8225` — Tu travailles dans /home/stephane/Data13 (début 2026-12-03 22:36, 0.2 h) → [rapport](../sessions/70c1ec42-3f16-4436-9627-831c2b0f8225/rapport.md) · [digest](../sessions/70c1ec42-3f16-4436-9627-831c2b0f8225/digest.md)
- `868aa6c8-7570-437a-a51a-c50d37c2e49c` — Comparaison Drave natif et Panini-nipada (début 2026-11-27 08:10, 151.3 h) → [rapport](../sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/rapport.md) · [digest](../sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md)
- `8f4c45a0-1222-4f24-88a9-bbb32ccbe6c9` — Tu travailles dans /home/stephane/Data13 (début 2026-12-03 22:36, 0.4 h) → [rapport](../sessions/8f4c45a0-1222-4f24-88a9-bbb32ccbe6c9/rapport.md) · [digest](../sessions/8f4c45a0-1222-4f24-88a9-bbb32ccbe6c9/digest.md)

## Mesures et rapports touchés

- [reports/rapport-pont-dhatu-v14-fr.md](../../reports/rapport-pont-dhatu-v14-fr.md)

<!-- notes -->

## La nuit du 03 au 04/12 — quatre mesures, un erratum

**N5-k (→ R2.1).** Le R² de la fiche N5 n'était pas la mémoire : c'était l'échelle d'une sonde
ajustée sur du bruit. Relue au **r**, la courbe est nette — 0,891 (k=1), 0,593 (k=2), 0,125 (k=4),
0,084 (k=8) — et le LoRA rachète une partie du prix d'un pas (0,791 à k=2), surtout dans les
**premières** couches (0,714) plutôt que les dernières (0,634). Le **tampon** lit k=8 à 0,945 : la
structure, pas l'entraînement — le troisième résultat du dépôt qui le dit.

**N6.7 (FR).** Le pont dhātu × V14 tient **sans décomposeur anglais** : 0,4671 contre 0,1557
(p 0,0012, 319 observables), avec la réserve des clés sales (0,3539). Le pont n'était donc pas un
effet du lexique anglais.

**R2.1.** Le gist retrouve le fait en section 2 à 93,3 % (citation 90 %) avec 587 jetons, contre
13,3 % (citation 10 %) pour le document entier de 4 823 : la **position** commande, la compression
aide. Le 0,5 B fait 53,3 % mais ne cite **jamais** — deux échecs différents, pas un classement.

<!-- /notes -->
