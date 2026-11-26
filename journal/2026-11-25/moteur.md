# 2026-11-25 — Moteur : chargement, calcul, listes, quantification

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (6)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 03:34 | `7ca10d6fa` | ÉTAT — LA PUCE LISTES SE CLOS, COMPTEURS À JOUR (3 999 MOTS) | `en-cours.md`, `README.md`, `distribue.md` (+5) |
| 12:07 | `5adfbeb29` | GPU — LE LOT Q8 : LA TÊTE 2–3× LE NOYAU WARP ET 14× LE CPU ; LE NOYAU RESTE BORNÉ PAR LE CALCUL (170 GMAC/s) | `en-cours.md`, `roadmap.md`, `drave_gpu.cu` (+18) |
| 12:10 | `da63abd08` | JOURNAL — LE LOT Q8 : LA TÊTE 2–3× LA SÉRIE, 14× LE CPU ; LE NOYAU RESTE BORNÉ PAR LE CALCUL (170 GMAC/s) | `README.md`, `moteur.md`, `README.md` (+3) |
| 16:07 | `6754fe20b` | DOCS — UN NOUVEAU LECTEUR COMPREND LES CHANTIERS : LÉGENDE DES IDENTIFIANTS (A6.2, B13, J4, PALIER 1, LISTE-H, DSH, PORTE, FRONTIÈRE) DANS LA ROADMAP, PROFIL 6 « NOUVEAU LECTEUR », ENTRÉE « CHANTIER » (336 FICHES), SCHÉMA v2 DANS LE README ; T0 3 999/4 000 | `README.md`, `README.md`, `en-cours.md` (+25) |
| 22:13 | `de7b8b11c` | DOCS — RE-TESTS 8/10 ET 7,5/10 : DÉPENDANCES §2 ALIGNÉES (A2.6 MESURÉE, A6.2 PARTIEL), R4.4 OUVERTE SUR LES SCANS RÉELS, LISTES EN CLÔTURE (LISTE-H FAIT), PREMIÈRE CONTRIBUTION EXÉCUTABLE (CLONE DEV + A6.2) | `dependances.md`, `en-cours.md`, `programme-r.md` (+18) |
| 22:18 | `74b00982a` | DOCS — N2 « CAMPAGNE MESURÉE, PORTE PROPRE OUVERTE », LISTES « ACTIF ; EN CLÔTURE », R4.4 ALIGNÉE (MESURÉE SUR SCANS SIMULÉS, OUVERTE SUR LES RÉELS) | `en-cours.md`, `programme-r.md`, `roadmap.md` (+17) |

## Sessions actives ce jour

- `18df3d65-841b-40d9-94c4-756334f516a9` — — (début 2026-11-25 15:57, 0.0 h) → [rapport](../sessions/18df3d65-841b-40d9-94c4-756334f516a9/rapport.md) · [digest](../sessions/18df3d65-841b-40d9-94c4-756334f516a9/digest.md)
- `21961e36-5f63-404d-ad2b-b3a08f3fa7c1` — Tu es un DÉVELOPPEUR QUI (début 2026-11-25 21:43, 0.2 h) → [rapport](../sessions/21961e36-5f63-404d-ad2b-b3a08f3fa7c1/rapport.md) · [digest](../sessions/21961e36-5f63-404d-ad2b-b3a08f3fa7c1/digest.md)
- `3133b0ff-561f-41d4-9134-ed8afc4a55b0` — Clarifier le dossier docs pour efficacité (début 2026-11-25 13:01, 10.0 h) → [rapport](../sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/rapport.md) · [digest](../sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md)
- `3b84c6f5-5ac2-4bc4-864a-0da6d0da6237` — Tu es un DÉVELOPPEUR qui (début 2026-11-25 22:49, 0.1 h) → [rapport](../sessions/3b84c6f5-5ac2-4bc4-864a-0da6d0da6237/rapport.md) · [digest](../sessions/3b84c6f5-5ac2-4bc4-864a-0da6d0da6237/digest.md)
- `3ed98d2f-d84a-4fd4-a28b-cba95482c1c9` — Tu es un NOUVEL UTILISATEUR (début 2026-11-25 15:56, 0.3 h) → [rapport](../sessions/3ed98d2f-d84a-4fd4-a28b-cba95482c1c9/rapport.md) · [digest](../sessions/3ed98d2f-d84a-4fd4-a28b-cba95482c1c9/digest.md)
- `4236535e-fe2f-43ad-be59-54958e93c96e` — Tu es un DÉVELOPPEUR qui (début 2026-11-25 22:16, 0.1 h) → [rapport](../sessions/4236535e-fe2f-43ad-be59-54958e93c96e/rapport.md) · [digest](../sessions/4236535e-fe2f-43ad-be59-54958e93c96e/digest.md)
- `5871d785-ac05-4607-8085-914358f29f9b` — Tu es un NOUVEL AGENT (début 2026-11-25 22:16, 0.0 h) → [rapport](../sessions/5871d785-ac05-4607-8085-914358f29f9b/rapport.md) · [digest](../sessions/5871d785-ac05-4607-8085-914358f29f9b/digest.md)
- `74947af5-ce2e-400f-9db0-8f14e210946f` — Tu es un DÉVELOPPEUR qui (début 2026-11-25 22:36, 0.1 h) → [rapport](../sessions/74947af5-ce2e-400f-9db0-8f14e210946f/rapport.md) · [digest](../sessions/74947af5-ce2e-400f-9db0-8f14e210946f/digest.md)
- `97c79989-7c08-4a4f-94c3-58afd1fa4677` — Tu es un NOUVEL AGENT (début 2026-11-25 22:36, 0.1 h) → [rapport](../sessions/97c79989-7c08-4a4f-94c3-58afd1fa4677/rapport.md) · [digest](../sessions/97c79989-7c08-4a4f-94c3-58afd1fa4677/digest.md)
- `9e8d85fb-99f4-4b6a-98f5-bb4a0cb74636` — Tu es un NOUVEL AGENT (début 2026-11-25 22:04, 0.1 h) → [rapport](../sessions/9e8d85fb-99f4-4b6a-98f5-bb4a0cb74636/rapport.md) · [digest](../sessions/9e8d85fb-99f4-4b6a-98f5-bb4a0cb74636/digest.md)
- `b9797bf8-0bc2-4c99-95d5-5d407c52838b` — Tu es un DÉVELOPPEUR qui (début 2026-11-25 22:04, 0.1 h) → [rapport](../sessions/b9797bf8-0bc2-4c99-95d5-5d407c52838b/rapport.md) · [digest](../sessions/b9797bf8-0bc2-4c99-95d5-5d407c52838b/digest.md)
- `cf9a1afa-2ad9-4e33-b9da-c5d8f64260ac` — Tu es un NOUVEL AGENT (début 2026-11-25 22:49, 0.0 h) → [rapport](../sessions/cf9a1afa-2ad9-4e33-b9da-c5d8f64260ac/rapport.md) · [digest](../sessions/cf9a1afa-2ad9-4e33-b9da-c5d8f64260ac/digest.md)
- `dd47f605-b2bc-4ea9-aa8c-c2ce44989180` — Tu es un NOUVEL UTILISATEUR (début 2026-11-25 21:32, 0.0 h) → [rapport](../sessions/dd47f605-b2bc-4ea9-aa8c-c2ce44989180/rapport.md) · [digest](../sessions/dd47f605-b2bc-4ea9-aa8c-c2ce44989180/digest.md)
- `f0a900f6-8039-4d1e-b9c5-c2526111472c` — Optimisation flux événements par coalescence (début 2026-11-24 20:10, 26.6 h) → [rapport](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md) · [digest](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/digest.md)
- `f782eaac-c67d-46c8-9e8b-9ba21be63d4f` — Optimisation Drave natif par adressage Huffman (début 2026-11-24 07:39, 24.2 h) → [rapport](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/rapport.md) · [digest](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/digest.md)
- `fbce4013-0ca6-4a82-ab48-91ccd75dd454` — Tu es un NOUVEL AGENT (début 2026-11-25 21:43, 0.3 h) → [rapport](../sessions/fbce4013-0ca6-4a82-ab48-91ccd75dd454/rapport.md) · [digest](../sessions/fbce4013-0ca6-4a82-ab48-91ccd75dd454/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/rapport-gpu-lot.md](../../reports/rapport-gpu-lot.md)

<!-- notes -->
**Lot GPU (12 h).** La tête Q8 en **lot** (`tete_q8_lot`, 32 lignes en mémoire partagée, B
jetons) : **2,0–3,1×** le noyau warp série, **14×** le CPU (51,3 ms pour 64 jetons contre 704) ;
écart **2–3·10⁻⁷** (l'ordre de la somme). Le gain reste **30×** sous le plafond mémoire : le
noyau est **borné par le calcul** (170 GMAC/s, sans `__dp4a`) ; la suite le `__dp4a`/les
tenseurs INT8 (exacts pour les binaires spike) et le lot du modèle complet.
[Fiche](../reports/rapport-gpu-lot.md).
<!-- /notes -->
