# 2026-11-24 — Modèles, entraînement, parcimonie, biologie

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (8)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 08:37 | `355498e3` | CAMPAGNE — LE 34 M TRANCHE (DENSE 2,0924, MASQUÉ 2,2207 : +0,128, LA PARCIMONIE PERD AU-DESSUS DE ~11 M) ; LA LOCALISATION MONTRE QUE L'ENTRÉE DU FFN PORTE L'EFFET (GATE+UP SEULS : 2,7726, MIEUX QUE LES TROIS) ET LE MIROIR À 6 000 PAS S'INVERSE (0,994 CONTRE 0,982 DE MOTS VALIDES) | `en-cours.md`, `README.md`, `distribue.md` (+17) |
| 08:49 | `dc6270eb` | CORRECTION — LE BASCULEMENT N'EST PAS LA TAILLE, C'EST LA RECETTE : LE MÊME MODÈLE DE 2,76 M DONNE −0,754 (192/16/1e-3) ET +0,304 (256/32/5e-4), SOIT 1,06 BPB DE BASCULE ; LA COURBE DE CAPACITÉ ÉTAIT CONFONDUE, LE CODE D'ADRESSES N'EST PAS AFFECTÉ | `en-cours.md`, `README.md`, `distribue.md` (+13) |
| 09:11 | `329fc727` | SYNTHÈSE — LE CHANTIER LISTES SE CLOS SUR LA QUALITÉ : LA PARCIMONIE N'APPREND RIEN (LE SIGNE SUIT LE lr), CE QUI SURVIT EST LE CODE D'ADRESSES (−1,35 À −1,41), LE FORMAT (÷3,7 À ÷12,5, QUASI SANS PERTE) ET LES DEUX DÉCODEURS ; LA QUESTION PASSE À L'EXÉCUTION ET À LA DISTRIBUTION | `en-cours.md`, `README.md`, `distribue.md` (+10) |
| 09:39 | `44ca0bb6` | EXÉCUTION — LA MESURE EST REFAITE AU REPOS : LE CREUX GAGNE ×2,12 AU LOT 1 (ET NON ×1,09, PRIS PENDANT DEUX ENTRAÎNEMENTS) ET ×1,29 AU LOT 64 À 10 % ; LE BSR TRITON EST PIRE QUE LE DENSE (×0,5) | `en-cours.md`, `README.md`, `distribue.md` (+13) |
| 16:06 | `e415b479` | A6.2 — LE MOE LIT SON MODÈLE ENTIER PAR PASSE : 17,3 Go À LOT 1 COMME À LOT 192, LE LOT ACCÉLÈRE LE CALCUL (+31 %) MAIS NE DIVISE PAS LES LECTURES, ET UN CACHE RAM DE 4 Go NE CHANGE RIEN ; LA LOI D'ACTIVITÉ, TELLE QUELLE | `en-cours.md`, `README.md`, `distribue.md` (+13) |
| 18:27 | `7c1e3567` | A6.2 — LE CONTRÔLE À CHAUD : UNE SECONDE EXÉCUTION RELIT 16,1 Go (31 510 888 BLOCS) — CHAQUE DÉMARRAGE RELIT LE MODÈLE, C'EST BIEN LE CHARGEMENT | `en-cours.md`, `README.md`, `distribue.md` (+12) |
| 20:15 | `50867348` | NUIT PHASE A — LE SIGNE SUIT LE PAS À 11,3 M AUSSI, 3 GRAINES : −1,25 BPB À 1e-3 (25 ÉCARTS-TYPES), +0,008 À 5e-4 (ÉGALITÉ) ; LA BIFURCATION N'EST PAS UNE AFFAIRE DE PETIT MODÈLE | `en-cours.md`, `README.md`, `attention.md` (+21) |
| 23:43 | `9cf0f7ff` | NUIT PHASE E — LE COÛT DE LA PARCIMONIE DÉCROÎT AVEC LA TAILLE : À 10 000 PAS, LE 34,3 M PAIE +0,118 BPB QUAND LE 11,3 M PAIE +0,268 ; LE « COÛT FIXE » EST FIXE À 11,3 M, PAS EN GÉNÉRAL — À L'INVERSE DE L'INSTABILITÉ DU PAS | `en-cours.md`, `README.md`, `attention.md` (+15) |

## Chiffres du jour

`0,118` · `0,268` · `0,008` · `16,1 Go` · `+31 %` · `17,3 Go` · `4 Go` · `10 %` · `×2,12` · `×1,09` · `×1,29` · `×0,5`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `2abacbb9-10cb-4862-923d-18bf7068bef9` — Optimisation Drave natif par adressage Huffman (début 2026-11-24 07:38, 0.0 h) → [rapport](../sessions/2abacbb9-10cb-4862-923d-18bf7068bef9/rapport.md) · [digest](../sessions/2abacbb9-10cb-4862-923d-18bf7068bef9/digest.md)
- `4586c3b7-b963-4483-8177-54150a075c38` — Stratégies DRave natif sur FPGA (début 2026-11-24 19:12, 0.7 h) → [rapport](../sessions/4586c3b7-b963-4483-8177-54150a075c38/rapport.md) · [digest](../sessions/4586c3b7-b963-4483-8177-54150a075c38/digest.md)
- `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Clôturer les sessions du workspace (début 2026-11-22 09:31, 47.5 h) → [rapport](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/rapport.md) · [digest](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/digest.md)
- `b241c85d-2496-429c-b70e-fb63308fca7c` — Tu es le sous-agent « (début 2026-11-24 08:25, 0.3 h) → [rapport](../sessions/b241c85d-2496-429c-b70e-fb63308fca7c/rapport.md) · [digest](../sessions/b241c85d-2496-429c-b70e-fb63308fca7c/digest.md)
- `f0a900f6-8039-4d1e-b9c5-c2526111472c` — Optimisation flux événements par coalescence (début 2026-11-24 20:10, 2.3 h) → [rapport](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md) · [digest](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/digest.md)
- `f782eaac-c67d-46c8-9e8b-9ba21be63d4f` — Optimisation Drave natif par adressage Huffman (début 2026-11-24 07:39, 16.2 h) → [rapport](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/rapport.md) · [digest](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/digest.md)

## Mesures et rapports touchés

- [reports/rapport-a6.2-residence.md](../../reports/rapport-a6.2-residence.md)
- [reports/rapport-campagne-w2048.md](../../reports/rapport-campagne-w2048.md)
- [reports/rapport-execution-creuse.md](../../reports/rapport-execution-creuse.md)
- [reports/rapport-natif-listes-12m.md](../../reports/rapport-natif-listes-12m.md)

<!-- notes -->

<!-- /notes -->
