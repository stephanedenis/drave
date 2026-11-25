# 2026-11-24 — Régions, flux, protocoles, budgets, pannes

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (11)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 08:06 | `87a86ead` | MOTEUR — LE DÉCODEUR RUST DE LISTE-H EST LÀ : MÊME PERPLEXITÉ QUE NUMPY (3,5843 SUR 180 OCTETS, 284,1022 SUR LE PETIT MODÈLE) ET REFUS D'UNE QUANT INCONNUE (CODE 3) ; DIAGNOSTIC — QUATRE HYPOTHÈSES TOMBENT (ROUTAGE, PAS, INIT, BUDGET), LE MASQUE CHANGE LA DYNAMIQUE ET PERSONNE NE LA REPRODUIT | `en-cours.md`, `liste_h.rs`, `main.rs` (+18) |
| 08:52 | `f8c49c95` | ÉTAT — LA PUCE RESPECTE LE BUDGET (3 999 MOTS) ET LE COMPTEUR DES JSON EST À JOUR | `en-cours.md`, `README.md`, `distribue.md` (+9) |
| 09:19 | `5b379db1` | EXÉCUTION — LE CREUX NE GAGNE QUE 10 % SUR GPU (×1,09 AU LOT 1, ×1,32 AU LOT 64) ET PERD AU-DELÀ (×0,52 À 25 %, ×0,32 À 40 %), SUR CPU IL PERD ×2 ; LE GAIN ROBUSTE EST LA DISTRIBUTION (BUS ÷5 À ÷6,7) — LE FORMAT SE JUSTIFIE PAR LE BUS, PAS PAR LA QUALITÉ | `en-cours.md`, `README.md`, `distribue.md` (+12) |
| 09:22 | `d5e8c16f` | ÉTAT — LE BUDGET REPASSE SOUS 4 000 MOTS | `en-cours.md`, `README.md`, `distribue.md` (+5) |
| 12:18 | `d3e9258d` | A2.6 — LA DÉCISION EST BRANCHÉE : LA RÈGLE DIT LE SUPPORT ET LE CACHE SUIT (VRAM 1,10 Go/JETON → CACHE 29 Go ; BUDGET 0,05 s → REFUS NOMMÉ), VÉRIFIÉ SUR LE VRAI 30 B ; A2.6 EST CLOS (VOIT, COMPTE LES CLUSTERS, NOMME, DÉCIDE) | `en-cours.md`, `model.rs`, `README.md` (+13) |
| 16:10 | `622869fc` | ÉTAT — A6.2 ET A5 FUSIONNENT EN UNE PUCE (DIX PUÇES, BUDGET TENU) | `en-cours.md`, `README.md`, `modele.md` (+5) |
| 16:42 | `94c4949a` | A6.2 — CORRECTION : LES 17,3 Go SONT LE CHARGEMENT, PAS LES LECTURES D'EXPERTS ; LE LOT (1/8/192), LA LONGUEUR (192/1 024 JETONS), LE CACHE RAM (0/4/16 GO) ET MÊME DRAVE_PRELIRE=0 NE CHANGENT RIEN — LA MESURE D'ACTIVITÉ DEMANDE UN CHARGEMENT EN FLUX, QUI EST LE VRAI BLOCAGE DE LA RÉSIDENCE | `en-cours.md`, `README.md`, `distribue.md` (+12) |
| 16:49 | `ab814c36` | A6.2 — LE CONTRÔLE D'UNE COUCHE : 1,96 Go LUS POUR 1 COUCHE CONTRE 17,3 POUR 48 (1/8,8, PAS 1/48) — LA LECTURE EST DU CHARGEMENT ; L'ÉTAT DÉSIGNE LA NUIT ET LE FLUX | `en-cours.md`, `README.md`, `distribue.md` (+12) |
| 16:59 | `55ce8895` | ROADMAP — A6.2 N'EST PLUS « LIBRE » MAIS « MESURÉ » : LES 17,3 GO SONT LE CHARGEMENT, LE FLUX EST LA PROCHAINE PIÈCE ; L'EN-TÊTE PASSE À 17 H 05 | `en-cours.md`, `roadmap.md`, `README.md` (+11) |
| 20:46 | `ca135a6e` | COALESCENCE — L'ADDITION AVANT SORTIE NE PAIE QUE SI LES ADRESSES SONT LES MÊMES : LE JOINT EXACT DIVISE LE FLUX PAR 2 SANS PERTE (PPL 27,5080 CONTRE 27,5087), LES ADRESSES VOISINES COÛTENT ×5,73 À ÷2 (ET SANS ADDITION FAIT MIEUX : ×2,64) | `en-cours.md`, `roadmap.md`, `README.md` (+22) |
| 22:47 | `cc923a68` | ROADMAP — LES LISTES : LE SIGNE SUIT LE PAS, L'ÉCART EST UN COÛT FIXE (+0,27), LE FORMAT VIT PAR LE BUS ; LA LIGNE A PASSE AU 24-25/11 | `en-cours.md`, `roadmap.md`, `README.md` (+13) |

## Chiffres du jour

`×5,73` · `÷2` · `×2,64` · `27,5080` · `27,5087` · `1,96 Go` · `17,3 Go` · `0,05 s` · `1,10 Go` · `29 Go` · `10 %` · `25 %`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `2abacbb9-10cb-4862-923d-18bf7068bef9` — Optimisation Drave natif par adressage Huffman (début 2026-11-24 07:38, 0.0 h) → [rapport](../sessions/2abacbb9-10cb-4862-923d-18bf7068bef9/rapport.md) · [digest](../sessions/2abacbb9-10cb-4862-923d-18bf7068bef9/digest.md)
- `4586c3b7-b963-4483-8177-54150a075c38` — Stratégies DRave natif sur FPGA (début 2026-11-24 19:12, 0.7 h) → [rapport](../sessions/4586c3b7-b963-4483-8177-54150a075c38/rapport.md) · [digest](../sessions/4586c3b7-b963-4483-8177-54150a075c38/digest.md)
- `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Clôturer les sessions du workspace (début 2026-11-22 09:31, 47.5 h) → [rapport](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/rapport.md) · [digest](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/digest.md)
- `b241c85d-2496-429c-b70e-fb63308fca7c` — Tu es le sous-agent « (début 2026-11-24 08:25, 0.3 h) → [rapport](../sessions/b241c85d-2496-429c-b70e-fb63308fca7c/rapport.md) · [digest](../sessions/b241c85d-2496-429c-b70e-fb63308fca7c/digest.md)
- `f0a900f6-8039-4d1e-b9c5-c2526111472c` — Optimisation flux événements par coalescence (début 2026-11-24 20:10, 2.3 h) → [rapport](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md) · [digest](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/digest.md)
- `f782eaac-c67d-46c8-9e8b-9ba21be63d4f` — Optimisation Drave natif par adressage Huffman (début 2026-11-24 07:39, 16.2 h) → [rapport](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/rapport.md) · [digest](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/rapport-a2.6-branchement.md](../../reports/rapport-a2.6-branchement.md)
- [reports/rapport-a6.2-residence.md](../../reports/rapport-a6.2-residence.md)
- [reports/rapport-campagne-w2048.md](../../reports/rapport-campagne-w2048.md)
- [reports/rapport-coalescence-flux.md](../../reports/rapport-coalescence-flux.md)
- [reports/rapport-drvm-listes.md](../../reports/rapport-drvm-listes.md)
- [reports/rapport-execution-creuse.md](../../reports/rapport-execution-creuse.md)

<!-- notes -->

<!-- /notes -->
