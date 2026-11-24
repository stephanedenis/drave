# 2026-11-23 — Moteur : chargement, calcul, listes, quantification

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (7)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 13:17 | `c50c719e` | RÈGLE 11 — L'AGENT LOCAL ENTRE DANS LA POLITIQUE : GPU0 EN PRIORITÉ BASSE, PRÉEMPTION (serve.sh stop), ALLOWLIST DU GARDE-FOU TESTÉE (PRINCIPAL LAISSÉ, SECOND TUÉ) ; PROFESSEURS À L'API, PROFIL local PERSISTANT | `AGENTS.md`, `ressources.md`, `en-cours.md` (+19) |
| 13:21 | `c1618277` | ÉTAT — HEARTBEAT À 13 H 20 ; LA POLITIQUE EST COMMITÉE (RÈGLE 11, GARDE-FOU ALLOWLISTÉ, PROFIL local), LA PRÉEMPTION EST serve.sh stop | `en-cours.md`, `README.md`, `distribue.md` (+13) |
| 14:16 | `15fc7526` | LISTES — L'ADRESSAGE HUFFMAN EST DOMINÉ (×2,10) ; LE PRÉFIXE PARTAGÉ IMPOSÉ DIVISE LE SUPPORT PAR 1,62 À 1,83 À QUALITÉ ÉGALE | `en-cours.md`, `roadmap.md`, `README.md` (+19) |
| 17:49 | `a8dba2c1` | PORTES — LA PASSE DU 23/11 EST CONSIGNÉE (93 PORTES, 87/5) : TABLEAUX ET RESSOURCES RÉPARÉES, REFLEXE NOMMÉE CONDITIONNELLE (LE GPU EST À L'AGENT DÉSIGNÉ), LES DEUX PORTES DES LISTES ENTRENT AU TABLEAU | `references-non-regression.md`, `README.md`, `distribue.md` (+12) |
| 18:39 | `85632970` | MOTEUR — LE DÉCODEUR À TABLE REND LE FORMAT PLUS RAPIDE QUE LE F32 EN DENSE (149 MS CONTRE 173 POUR 2,6× MOINS D'OCTETS) ET DEUX FOIS PLUS RAPIDE EN CREUX (605 MS CONTRE 1287) | `en-cours.md`, `README.md`, `distribue.md` (+17) |
| 18:48 | `dd106831` | ALERTE — LE 73 M NE REPRODUIT PAS SON PPL_VAL : 2,9406 ANNONCÉ, 38,72 REMESURÉ PAR LA MÊME FONCTION, 45,25 PAR LE MOTEUR RUST ; FICHIER ET CORPUS VÉRIFIÉS, TÊTES PRÉCOCES AU HASARD COMME LE DIT LE JSON — TROIS CORRECTIONS AU TRAINER | `en-cours.md`, `README.md`, `distribue.md` (+16) |
| 21:02 | `43202062` | NATIF — 6 000 PAS NE REFERMENT PAS L'ÉCART (2,1645 CONTRE 1,8948, +14,2 % AU LIEU DE +10,8 %) ; QUANTIFIER LE DENSE NON-FFN DONNE 3,61 Mo À BPB ÉGAL (×12,51) ET ÉLARGIT LA NICHE DU FORMAT SOUS ~6 Mo, OÙ IL BAT LE DENSE 2 BITS DE 0,69 BPB | `en-cours.md`, `README.md`, `distribue.md` (+17) |

## Chiffres du jour

`+14,2 %` · `+10,8 %` · `×12,51` · `3,61 Mo` · `6 Mo` · `2,1645` · `1,8948` · `2,9406` · `×2,10`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `12a9cd5a-0c8f-40ac-bf03-7ff35ab38cf6` — Combien font 17 × 23 (début 2026-11-23 11:35, 0.0 h) → [rapport](../sessions/12a9cd5a-0c8f-40ac-bf03-7ff35ab38cf6/rapport.md) · [digest](../sessions/12a9cd5a-0c8f-40ac-bf03-7ff35ab38cf6/digest.md)
- `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Optimisation Drave natif par adressage Huffman (début 2026-11-23 13:17, 10.0 h) → [rapport](../sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/rapport.md) · [digest](../sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/digest.md)
- `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Clôturer les sessions du workspace (début 2026-11-22 09:31, 33.5 h) → [rapport](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/rapport.md) · [digest](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/digest.md)
- `be8f61ed-3c24-4e20-9373-1cb30f8605f6` — Ternary-Bonsai-2-27B comme candidat pour Drave (début 2026-11-22 09:43, 27.6 h) → [rapport](../sessions/be8f61ed-3c24-4e20-9373-1cb30f8605f6/rapport.md) · [digest](../sessions/be8f61ed-3c24-4e20-9373-1cb30f8605f6/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/rapport-agent-local-qwen3.md](../../reports/rapport-agent-local-qwen3.md)
- [reports/rapport-alerte-ppl-73m.md](../../reports/rapport-alerte-ppl-73m.md)
- [reports/rapport-drvm-listes.md](../../reports/rapport-drvm-listes.md)
- [reports/rapport-listes-huffman.md](../../reports/rapport-listes-huffman.md)
- [reports/rapport-natif-listes-12m.md](../../reports/rapport-natif-listes-12m.md)

<!-- notes -->

<!-- /notes -->
