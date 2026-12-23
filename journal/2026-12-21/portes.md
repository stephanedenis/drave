# 2026-12-21 — Portes et vérifications

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (13)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 00:56 | `d45925fea` | R31 COPIE/LECTURE CIBLÉE — 508 exemples directs (127 docs × 4, train 1 389, 0 collision) : seed1 11/24, seed2 10/24, contrôles 72/72 sur les deux graines, 0 code cible, resumer contenu 0/6 → léger +1 test, pas de gain de contenu ; générateur + 2 tests CPU ; 1 243 fiches / 1 720 JSON | `capacites.md`, `en-cours.md`, `manques.md` (+15) |
| 01:48 | `a1d26e3bc` | N2 48K + N1 LR 5E-6 SEED2 — N2 48k val 2,6898 / test 2,6904 (test>val rétabli, réf. 10 époques val à 0,0063, porte 2,5 manque ~0,19, wiki appariée dégradée) ; N1 lr5e-6 seed2 reel 17/61 F1 0,5671, nature 47/300, externe 58/500, gabarits 199/193 → positif partiel répliqué nature/externe/gabarits/F1 (reel moyen 2 graines 16,5/61 sous 16k 18,5) ; 1 245 fiches / 1 722 JSON | `en-cours.md`, `roadmap-n-natif.md`, `README.md` (+14) |
| 14:09 | `bc18bf4e4` | FR-RSN/1 F1b — PONCTUATION + MORPHOSYNTAXE FERMÉE : SÉMANTIQUE 40,82 vs 18,63 (ABLATION NU), 4/4 COMPLETS EXACTS, 4/4 RSN VALIDES, 4/4 LIGNES, ATOMES 1,000, HASH CORPS INCHANGÉ ; 14 TESTS ; 1 251 FICHES / 1 728 JSON | `fr-rsn.md`, `capacites.md`, `en-cours.md` (+27) |
| 14:15 | `314410324` | FR-RSN F1c — CODEC COMPACT FRRSNC1 : JSON 10,90 Mo → 651,6 ko (1,46× SOURCE, ÷16,73), DÉCODAGE EXACT 4/4, DÉTERMINISTE 4/4, REFUS NOMMÉS ; 15 TESTS ; 1 252 FICHES / 1 729 JSON | `fr-rsn.md`, `capacites.md`, `en-cours.md` (+24) |
| 14:30 | `e68f56359` | FR-RSN F3 — PORTE porte-fr-rsn VERTE : 8 CAS, 17 TESTS, 7,3 s CPU SEUL, FR+PACK EN, RÉALISATION EXACTE, SÉMANTIQUE, CODEC COMPACT, REFUS NOMMÉS ; 116 PORTES ; 1 254 FICHES / 1 731 JSON | `capacites.md`, `en-cours.md`, `references-non-regression.md` (+22) |
| 15:03 | `a094cb625` | FR-RSN F1a-ter — STRUCTURE : GOLDS 98,86 / 100 / 97,78 / 97,22 %, GOLD5 AVEUGLE 96,88 % (MACRO F1 0,9761, p 0,001), 6 TYPES HORS TITRE/PARAGRAPHE À 100 %, STYLE 93,75 %, SONDES FR 93,75 % / EN 100 % ; CODEC 652 092 o ; 17+4 TESTS ; 1 257 FICHES / 1 744 JSON | `capacites.md`, `en-cours.md`, `roadmap-fr-rsn.md` (+35) |
| 15:26 | `75bfa45d5` | FR-RSN F4-bis — MORPHOLOGIE ANGLAISE PAR DÉFAUT : F2 SÉMANTIQUE 48,75 → 49,73 (+0,98), NU 25,03 → 26,11, COUVERTURE 38,76 → 46,84 %, HASH 3/3, TABLE 174 ENTRÉES ; RIDGE NON RETENU ; 24 TESTS ; 1 259 FICHES / 1 746 JSON | `fr-rsn.md`, `capacites.md`, `en-cours.md` (+28) |
| 15:56 | `21ab62471` | FR-RSN F6 — DÉRIVATION MORPHOLOGIQUE ANGLAISE POS-GATÉE : F2 COUVERTURE 46,84 → 47,99 %, SÉMANTIQUE 49,73 → 49,82, NU 26,24, HASH 3/3 ; T2 EN COUVERTURE 43,14 → 43,58 %, SÉMANTIQUE 49,11 → 49,14 ; CONTRÔLE SANS POS REJETÉ ; 27 TESTS ; 1 262 FICHES / 1 751 JSON | `fr-rsn.md`, `modules-langue-fr-rsn.md`, `capacites.md` (+28) |
| 16:15 | `d365e079a` | FR-RSN F7 — MORPHOLOGIE FRANÇAISE OPT-IN : T2 FR COUVERTURE 57,28 → 58,68 %, SÉMANTIQUE 44,09 → 44,14 ; F1b SÉMANTIQUE 40,82 → 40,67 ET HASH UDHR PERDU (1/4 → 0/4) → NON ACTIVÉE PAR DÉFAUT ; 2 TESTS ; 1 264 FICHES / 1 754 JSON | `fr-rsn.md`, `capacites.md`, `en-cours.md` (+22) |
| 16:27 | `eadbda59a` | FR-RSN F8 — MOTS FERMÉS EXCLUS DU CONTENU FRANÇAIS : F1b SÉMANTIQUE 40,82 → 41,31, COUVERTURE UDHR 71,85 → 75,13 %, T2 FR COUVERTURE 57,28 → 67,74 %, NU 17,52, CODEC 647 100 o ; EN INCHANGÉ ; 30 TESTS ; 1 265 FICHES / 1 755 JSON | `modules-langue-fr-rsn.md`, `capacites.md`, `en-cours.md` (+28) |
| 16:56 | `9a5eb655e` | FR-RSN F9-bis — CACHE DISQUE DES TABLES : 3,1–4,2 Ko, LECTURE < 1 ms, TABLES ÉQUIVALENTES ; TOTAL À CHAUD 4,12 s POUR 10 460 PARAGRAPHES (×22,5 vs 92,8 s SÉQUENTIEL FROID, ×7,9 vs 32,4 s PARALLÈLE FROID), ÉGALITÉ STRICTE T2 ; 2 TESTS ; 1 268 FICHES / 1 758 JSON | `modules-langue-fr-rsn.md`, `capacites.md`, `en-cours.md` (+22) |
| 17:14 | `d69c85d5b` | FR-RSN F7-ter — MORPHOLOGIE FRANÇAISE ACTIVÉE DANS T2 FR SEULEMENT : T2 FR COUVERTURE 67,74 → 69,48 %, SÉMANTIQUE 44,09 → 44,14, TABLE 120 ; F1b 41,31 ET T2 EN INCHANGÉS ; 2 TESTS ; 1 269 FICHES / 1 759 JSON | `modules-langue-fr-rsn.md`, `capacites.md`, `en-cours.md` (+24) |
| 17:21 | `cb4e27694` | FR-RSN F9-ter — CACHE TABLES V2 FIABLE : INVALIDATION AUTOMATIQUE PAR SHA-256 DU CODE, ÉCRITURE ATOMIQUE, TOTAL À CHAUD 4,11 s POUR 10 460 PARAGRAPHES (×22,3 vs 91,6 s FROID), ÉGALITÉ STRICTE T2 F7-TER ; 2 TESTS ; 1 270 FICHES / 1 760 JSON | `modules-langue-fr-rsn.md`, `capacites.md`, `en-cours.md` (+22) |

## Chiffres du jour

`×22,3` · `4,11 s` · `91,6 s` · `69,48 %` · `×22,5` · `×7,9` · `1 ms` · `4,12 s` · `92,8 s` · `32,4 s` · `4,2 Ko` · `75,13 %`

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
- [reports/rapport-fr-rsn-fermes-fr.md](../../reports/rapport-fr-rsn-fermes-fr.md)
- [reports/rapport-fr-rsn-gold-bis.md](../../reports/rapport-fr-rsn-gold-bis.md)
- [reports/rapport-fr-rsn-gold-ter.md](../../reports/rapport-fr-rsn-gold-ter.md)
- [reports/rapport-fr-rsn-gold.md](../../reports/rapport-fr-rsn-gold.md)
- [reports/rapport-fr-rsn-lex-en-bis.md](../../reports/rapport-fr-rsn-lex-en-bis.md)
- [reports/rapport-fr-rsn-lex-en-derivation.md](../../reports/rapport-fr-rsn-lex-en-derivation.md)
- [reports/rapport-fr-rsn-lex-en.md](../../reports/rapport-fr-rsn-lex-en.md)
- [reports/rapport-fr-rsn-lex-fr-bis.md](../../reports/rapport-fr-rsn-lex-fr-bis.md)
- [reports/rapport-fr-rsn-lex-fr-ter.md](../../reports/rapport-fr-rsn-lex-fr-ter.md)
- [reports/rapport-fr-rsn-lex-fr.md](../../reports/rapport-fr-rsn-lex-fr.md)
- [reports/rapport-fr-rsn-rendement-bis.md](../../reports/rapport-fr-rsn-rendement-bis.md)
- [reports/rapport-fr-rsn-rendement-ter.md](../../reports/rapport-fr-rsn-rendement-ter.md)
- [reports/rapport-fr-rsn-rendement.md](../../reports/rapport-fr-rsn-rendement.md)
- [reports/rapport-modele-fr-rsn-en.md](../../reports/rapport-modele-fr-rsn-en.md)
- [reports/rapport-modele-fr-rsn-v1.md](../../reports/rapport-modele-fr-rsn-v1.md)
- [reports/rapport-n1-40k-20x-24k-lr5e6-seed2.md](../../reports/rapport-n1-40k-20x-24k-lr5e6-seed2.md)
- [reports/rapport-n2-large-48k.md](../../reports/rapport-n2-large-48k.md)
- [reports/rapport-porte-fr-rsn.md](../../reports/rapport-porte-fr-rsn.md)
- [reports/rapport-r31-copie.md](../../reports/rapport-r31-copie.md)
- [reports/rapport-rsn-compact.md](../../reports/rapport-rsn-compact.md)
- [reports/rapport-traduction-rsn-t2-fr-rsn.md](../../reports/rapport-traduction-rsn-t2-fr-rsn.md)

<!-- notes -->

<!-- /notes -->
