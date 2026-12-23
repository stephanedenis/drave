# 2026-12-21 — Modèles, entraînement, parcimonie, biologie

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (4)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 06:19 | `41c741d9c` | BILAN NUIT AUTONOME 20/12 19:45 → 21/12 08:00 — P0 natif/porte 115/modèle complet (9,5e-6) ; R31 curriculum 11/24+9/24 et copie 11/24+10/24 (72/72 sur 2 graines, 0 code cible, resumer 0/6) ; N2 48k val 2,6898/test 2,6904 (test>val, réf. 10 à 0,0063, porte 2,5 manque 0,19) ; N1 lr5e-6 2 graines positif partiel répliqué (nature 57/47, externe 59/58, reel 16/17) ; 2 passes 115 corrigées → 113/2 effectif ; n3-court CV 25 % ; 1 246 fiches / 1 723 JSON | `en-cours.md`, `references-non-regression.md`, `README.md` (+14) |
| 09:32 | `c4b315450` | PRIORITÉ T — TRADUCTION RSN/GUTENBERG : audit NON mature (format RSN/preuves 42/42, projection 300/300, 128 tests ; décodeur chrF 5,3–7,8 vs plancher 39,6 ; pas de banc Gutenberg) ; nouvelle priorité T, fiche R53 P0, roadmap T ; session DSH 85de8da3 prête (T0 inventaire/alignement/banc) ; 1 247 fiches / 1 724 JSON / 168 docs | `README.md`, `R52-multilingue-decodeur.md`, `R53-traduction-rsn-paragraphe.md` (+27) |
| 10:48 | `94c952a7a` | MODÈLE FR-RSN — LOGIQUE FLOUE CPU, DOCUMENTS COMPLETS fr→RSN→fr : RSN valide 4/4, COMPLET EXACT 4/4 (chrF 100), SANS STRUCTURE 85,93 (signature 0/4), SÉMANTIQUE 18,63 (atomes 1,000, lignes 4/4), SONDE STYLE 81,25 % (p 0,005), PORTABILITÉ EN ; 14 TESTS ; 1 250 FICHES / 1 727 JSON / 170 DOCS | `fr-rsn.md`, `capacites.md`, `en-cours.md` (+25) |
| 16:04 | `7942ebb6e` | FR-RSN F5 — GOLD DE STYLE ÉLARGI MULTI-LABELS : 28 EXTRAITS, 7 DIMENSIONS, STRICT 78,57 %, ACCEPTABLE 100 %, TOP-2 100 %, p 0,001 ; 6 ERREURS STRICTES = CO-ACTIVATIONS ; MODÈLE INCHANGÉ ; 28 TESTS ; 1 263 FICHES / 1 753 JSON | `capacites.md`, `en-cours.md`, `roadmap-fr-rsn.md` (+21) |

## Chiffres du jour

`78,57 %` · `100 %` · `-2100 %` · `0,001` · `81,25 %` · `1,000` · `0,005` · `25 %` · `2,6898` · `2,6904` · `0,0063`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `2f12a41b-3b0a-4a66-9db7-d69d5f780dff` — Continue the task (début 2026-12-21 09:44, 1.0 h) → [rapport](../sessions/2f12a41b-3b0a-4a66-9db7-d69d5f780dff/rapport.md) · [digest](../sessions/2f12a41b-3b0a-4a66-9db7-d69d5f780dff/digest.md)
- `3e90c861-2b12-456d-9251-4f26ed24fa46` — Clôture de l'objectif fr-RSN (début 2026-12-21 10:18, 28.0 h) → [rapport](../sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/rapport.md) · [digest](../sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/digest.md)
- `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Vérification état projet vision roadmap (début 2026-12-18 09:23, 101.0 h) → [rapport](../sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md) · [digest](../sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md)
- `647cb6ea-c9a0-492b-8384-1a463604f968` — — (début 2026-12-21 23:18, 0.0 h) → [rapport](../sessions/647cb6ea-c9a0-492b-8384-1a463604f968/rapport.md) · [digest](../sessions/647cb6ea-c9a0-492b-8384-1a463604f968/digest.md)
- `a1801d4d-74cf-44ec-a409-c240e11ff56c` — Reprise des chantiers FPGA (début 2026-12-19 12:13, 46.7 h) → [rapport](../sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/rapport.md) · [digest](../sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/digest.md)
- `a88d9124-5036-4493-a0e8-417f79e4d75c` — Lancer une instance Drave autonome sans internet (début 2026-12-21 14:10, 2.8 h) → [rapport](../sessions/a88d9124-5036-4493-a0e8-417f79e4d75c/rapport.md) · [digest](../sessions/a88d9124-5036-4493-a0e8-417f79e4d75c/digest.md)
- `b046e3ea-f5b2-45d2-b9d2-7f008f8131c6` — FPGA branchée en USB et PCIe (début 2026-12-21 13:40, 1.8 h) → [rapport](../sessions/b046e3ea-f5b2-45d2-b9d2-7f008f8131c6/rapport.md) · [digest](../sessions/b046e3ea-f5b2-45d2-b9d2-7f008f8131c6/digest.md)
- `e1eabf79-aa01-49c7-9ae4-45ca1596b28a` — Le FPGA fonctionne-t-il maintenant ? (début 2026-12-21 18:19, 40.0 h) → [rapport](../sessions/e1eabf79-aa01-49c7-9ae4-45ca1596b28a/rapport.md) · [digest](../sessions/e1eabf79-aa01-49c7-9ae4-45ca1596b28a/digest.md)
- `ff6a465c-a1c6-40c2-bbe3-b58174d85e38` — Échec connexion FPGA directe au PC (début 2026-12-21 12:09, 1.2 h) → [rapport](../sessions/ff6a465c-a1c6-40c2-bbe3-b58174d85e38/rapport.md) · [digest](../sessions/ff6a465c-a1c6-40c2-bbe3-b58174d85e38/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/README.md](../../reports/README.md)
- [reports/rapport-fr-rsn-gold-style.md](../../reports/rapport-fr-rsn-gold-style.md)
- [reports/rapport-modele-fr-rsn.md](../../reports/rapport-modele-fr-rsn.md)
- [reports/rapport-nuit-autonome-1221.md](../../reports/rapport-nuit-autonome-1221.md)
- [reports/rapport-rsn-traduction-gutenberg.md](../../reports/rapport-rsn-traduction-gutenberg.md)

<!-- notes -->

<!-- /notes -->
