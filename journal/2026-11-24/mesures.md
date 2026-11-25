# 2026-11-24 — Campagnes et mesures

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (8)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 09:05 | `7b57626d` | SYNTHÈSE — L'AVANTAGE DU MASQUE EST UN ARTEFACT DE PAS : LE PLAN 2×2 (1,85 / 2,76 / 11,3 M × DEUX RECETTES) MONTRE QUE LE SIGNE SUIT LE lr (1e-3 : MASQUÉ −0,45 À −1,32 BPB ; 5e-4 : DENSE +0,28 À +0,38) ; LE MASQUE AMORTIT UN PAS TROP GRAND, AU PAS JUSTE LE DENSE GAGNE PARTOUT | `en-cours.md`, `README.md`, `distribue.md` (+13) |
| 09:29 | `bf59865f` | EXÉCUTION — LA DISTRIBUTION EST MESURÉE SUR LES ACTIVATIONS : LE K-WTA GARDE 25 %, LA LISTE COÛTE ×2,67 MOINS D'OCTETS QUE LA RANGÉE DENSE, IDENTIQUE SUR LES SIX BLOCS ; LE RAPPORT SUIT LA DENSITÉ | `en-cours.md`, `README.md`, `distribue.md` (+11) |
| 17:42 | `60b192c2` | BALAYAGE — LA BASCULE DENSE/MASQUÉ EST UNE BIFURCATION À lr ≈ 7e-4 : LE DENSE SE DÉGRADE AU-DELÀ (3,13 → 3,58 → 3,85) QUAND LE MASQUÉ RESTE STABLE (3,16 → 2,86 → 2,82) ; AU MEILLEUR PAS LE DENSE GAGNE DE 0,035 BPB — LE « GAIN DU MASQUE » EST UN GAIN DE STABILITÉ | `en-cours.md`, `README.md`, `distribue.md` (+22) |
| 18:03 | `26431ec7` | BISECTION — LA BASCULE EST ENTRE 5e-4 (+0,035) ET 6e-4 (−0,327), LE SEUIL EST ~5,5e-4 ET NON 7e-4 ; LE DENSE CASSE AU-DELÀ, LE MASQUÉ CONTINUE DE S'AMÉLIORER (2,82 À 2e-3) | `en-cours.md`, `README.md`, `distribue.md` (+20) |
| 18:49 | `3daef52c` | MIROIR AU PAS JUSTE — LE DENSE GAGNE À L'ENTRÉE (3,1280 CONTRE 3,1630) ET À LA SORTIE (0,951 CONTRE 0,868 DE MOTS VALIDES) : LE GAIN DU MASQUE À lr ÉLEVÉ ÉTAIT UN ARTEFACT DE STABILITÉ, LE MIROIR NE LE SAUVE PAS ; LA NUIT SAUVE SES POINTS DE CONTRÔLE | `en-cours.md`, `README.md`, `distribue.md` (+17) |
| 21:52 | `36844f0c` | NUIT PHASE B — À 34,3 M, lr 1e-3 FAIT DIVERGER LE DENSE (4,21 CONTRE 2,13 À SON OPTIMUM, +2,09) QUAND LE MASQUÉ TIENT (2,31) : L'ÉCART DU MASQUE GRANDIT AVEC LA TAILLE AU PAS INSTABLE (−1,25 → −1,91) ET RESTE PETIT AU PAS JUSTE — SIGNATURE D'UN PROBLÈME DE STABILITÉ | `en-cours.md`, `README.md`, `attention.md` (+20) |
| 22:19 | `feecaa12` | NUIT — LA LONGUEUR, 3 GRAINES : LE CREUX NE RATTRAPE PAS, L'ÉCART PASSE DE 0,2272 (3 000 PAS) À 0,2797 (6 000 PAS), SOIT +0,052 BPB À 7,8 σ ; LE DENSE EST À 1,8912 ± 0,0063, LE HUBS À 2,1709 ± 0,0176 | `en-cours.md`, `README.md`, `attention.md` (+17) |
| 22:43 | `9e28126e` | NUIT — LA LONGUEUR SE STABILISE : L'ÉCART DENSE/CREUX PASSE DE 0,227 (3 000) À 0,280 (6 000, 3 GRAINES) PUIS 0,268 (10 000) — UN COÛT FIXE D'ENVIRON +0,27 BPB, NI RETARD NI DIVERGENCE | `en-cours.md`, `README.md`, `attention.md` (+17) |

## Chiffres du jour

`0,227` · `0,280` · `0,268` · `0,2272` · `0,2797` · `0,052` · `1,8912` · `0,0063` · `2,1709` · `0,0176` · `3,1280` · `3,1630`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `2abacbb9-10cb-4862-923d-18bf7068bef9` — Optimisation Drave natif par adressage Huffman (début 2026-11-24 07:38, 0.0 h) → [rapport](../sessions/2abacbb9-10cb-4862-923d-18bf7068bef9/rapport.md) · [digest](../sessions/2abacbb9-10cb-4862-923d-18bf7068bef9/digest.md)
- `4586c3b7-b963-4483-8177-54150a075c38` — Stratégies DRave natif sur FPGA (début 2026-11-24 19:12, 0.7 h) → [rapport](../sessions/4586c3b7-b963-4483-8177-54150a075c38/rapport.md) · [digest](../sessions/4586c3b7-b963-4483-8177-54150a075c38/digest.md)
- `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Clôturer les sessions du workspace (début 2026-11-22 09:31, 47.5 h) → [rapport](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/rapport.md) · [digest](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/digest.md)
- `b241c85d-2496-429c-b70e-fb63308fca7c` — Tu es le sous-agent « (début 2026-11-24 08:25, 0.3 h) → [rapport](../sessions/b241c85d-2496-429c-b70e-fb63308fca7c/rapport.md) · [digest](../sessions/b241c85d-2496-429c-b70e-fb63308fca7c/digest.md)
- `f0a900f6-8039-4d1e-b9c5-c2526111472c` — Optimisation flux événements par coalescence (début 2026-11-24 20:10, 2.3 h) → [rapport](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md) · [digest](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/digest.md)
- `f782eaac-c67d-46c8-9e8b-9ba21be63d4f` — Optimisation Drave natif par adressage Huffman (début 2026-11-24 07:39, 16.3 h) → [rapport](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/rapport.md) · [digest](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/digest.md)

## Mesures et rapports touchés

- [reports/rapport-campagne-w2048.md](../../reports/rapport-campagne-w2048.md)
- [reports/rapport-execution-creuse.md](../../reports/rapport-execution-creuse.md)

<!-- notes -->

<!-- /notes -->
