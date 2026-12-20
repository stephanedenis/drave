# 2026-12-19 — Campagnes et mesures

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (10)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 00:12 | `822e39cc9` | Nuit 19/12 vague 12 — diagnostic N2 large (split + sous-corpus 3,24 Mo), prépa R21 table bruitée et R22 store ; 1 186 fiches / 1 662 JSON | `N2-distillation.md`, `R21-memoire-travail-gist.md`, `R22-memoire-episodique.md` (+26) |
| 01:27 | `3762a5566` | Nuit 19/12 vague 13 — N2 n=5 (2,6864 ± 0,0039), R21 16 s/filtre/bruitée/gist160 ; 1 190 fiches / 1 667 JSON | `N2-distillation.md`, `R21-memoire-travail-gist.md`, `en-cours.md` (+32) |
| 01:43 | `f8cfb2538` | Nuit 19/12 vague 14 — SFT R31 court 8/24 (>6/24) mais contrôles 62/72 (3 codes cibles) → négatif partiel ; 1 191 fiches / 1 668 JSON | `R31-restitution-sft.md`, `en-cours.md`, `README.md` (+13) |
| 03:03 | `5a8025695` | Nuit 19/12 vague 15 — N1 48k s2 (12/61, litt. 47/300), N2 3mo négatif 3,5783, R22 relecture 100 % (122 j), filtre 12 s reconstitué ; 1 195 fiches / 1 673 JSON | `N2-distillation.md`, `R22-memoire-episodique.md`, `index.md` (+33) |
| 03:35 | `90c6cdd69` | Nuit 19/12 vague 16 — N1 40k seed3 16/61 (3 graines 14,33 ± 1,53), filtre 16 s seed2 83,3 % ; 1 197 fiches / 1 674 JSON | `R21-memoire-travail-gist.md`, `en-cours.md`, `manques.md` (+20) |
| 09:13 | `eb329ecd7` | Matin 19/12 vague 18 — réplications : R31 court s2 8/24 (70/72), R21 table s2 30/30, R22 store s2 96,7 % ; 1 201 fiches / 1 678 JSON | `R21-memoire-travail-gist.md`, `R22-memoire-episodique.md`, `R31-restitution-sft.md` (+27) |
| 16:35 | `f1e6c3e3f` | TUILE MLP FPGA M2/M3 — bit-exact up 224 / down 2304 ; Quartus 1 115/1 119 ALM, 40 DSP, 9/66 M20K, cœur 224/221 MHz | `en-cours.md`, `README.md`, `distribue.md` (+18) |
| 17:23 | `e27a60d4c` | MLP FPGA M2b/M3b — chaîne complète 224→2304→224 bit-exacte (2 560 comparaisons, 0 divergence) ; bloc post 1 469 ALM, 41 DSP, 10 M20K, cœur 214 MHz | `en-cours.md`, `README.md`, `distribue.md` (+17) |
| 17:44 | `88a395b90` | R31 VARIANTE — 48 exemples house-name présents/absents : négatif net (contrôles 19/72 et 31/72, codes 48/39 ; test 8/24 et 4/24) ; jeu contrastif apparié en prochaine action ; 1 216 fiches / 1 693 JSON | `en-cours.md`, `manques.md`, `roadmap-r-lecteur.md` (+23) |
| 18:09 | `6fbd16e56` | R31 CONTRASTE — jeu apparié même question/gist présent vs absent lr 5e-5 : mitigé (test 6/24 et 10/24 ; contrôles 56/72 et 46/72 ; codes 16/26), toujours sous l'ablation → ablation + lr/early-stop ; 1 217 fiches / 1 694 JSON | `en-cours.md`, `manques.md`, `roadmap-r-lecteur.md` (+21) |

## Chiffres du jour

`96,7 %` · `83,3 %` · `16 s` · `100 %` · `12 s` · `3,5783` · `2,6864` · `0,0039` · `3,24 Mo`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `0a0f7091-241a-4183-9178-98363e9eba5f` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 23:09, 0.1 h) → [rapport](../sessions/0a0f7091-241a-4183-9178-98363e9eba5f/rapport.md) · [digest](../sessions/0a0f7091-241a-4183-9178-98363e9eba5f/digest.md)
- `0ae8bd82-4596-49b8-97a6-0acbfe4959d4` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 11:50, 0.4 h) → [rapport](../sessions/0ae8bd82-4596-49b8-97a6-0acbfe4959d4/rapport.md) · [digest](../sessions/0ae8bd82-4596-49b8-97a6-0acbfe4959d4/digest.md)
- `0bc13247-f398-4cf4-be8d-c661ce4a2480` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 02:32, 0.1 h) → [rapport](../sessions/0bc13247-f398-4cf4-be8d-c661ce4a2480/rapport.md) · [digest](../sessions/0bc13247-f398-4cf4-be8d-c661ce4a2480/digest.md)
- `2bd92eed-4661-42be-bb08-323586deef1c` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 11:50, 0.3 h) → [rapport](../sessions/2bd92eed-4661-42be-bb08-323586deef1c/rapport.md) · [digest](../sessions/2bd92eed-4661-42be-bb08-323586deef1c/digest.md)
- `346583c5-dae2-454e-89a1-4a8382710b86` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 15:25, 0.4 h) → [rapport](../sessions/346583c5-dae2-454e-89a1-4a8382710b86/rapport.md) · [digest](../sessions/346583c5-dae2-454e-89a1-4a8382710b86/digest.md)
- `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Vérification état projet vision roadmap (début 2026-12-18 09:23, 38.0 h) → [rapport](../sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md) · [digest](../sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md)
- `49e6f4de-1550-499a-80b3-87b764f4979c` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 09:09, 0.1 h) → [rapport](../sessions/49e6f4de-1550-499a-80b3-87b764f4979c/rapport.md) · [digest](../sessions/49e6f4de-1550-499a-80b3-87b764f4979c/digest.md)
- `5c71fcf0-c2fd-4bd8-ae47-20da0a49dce1` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 04:17, 0.1 h) → [rapport](../sessions/5c71fcf0-c2fd-4bd8-ae47-20da0a49dce1/rapport.md) · [digest](../sessions/5c71fcf0-c2fd-4bd8-ae47-20da0a49dce1/digest.md)
- `62a94fc5-79cc-4706-8e2c-f3f26ca0c46d` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 00:48, 0.1 h) → [rapport](../sessions/62a94fc5-79cc-4706-8e2c-f3f26ca0c46d/rapport.md) · [digest](../sessions/62a94fc5-79cc-4706-8e2c-f3f26ca0c46d/digest.md)
- `74cd6664-694b-4447-a079-0a2995824089` — Modèle neuronal multicouche sur FPGA (début 2026-12-19 15:52, 1.6 h) → [rapport](../sessions/74cd6664-694b-4447-a079-0a2995824089/rapport.md) · [digest](../sessions/74cd6664-694b-4447-a079-0a2995824089/digest.md)
- `74d2f4c9-098e-4f99-876c-250380a7557e` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 01:15, 0.2 h) → [rapport](../sessions/74d2f4c9-098e-4f99-876c-250380a7557e/rapport.md) · [digest](../sessions/74d2f4c9-098e-4f99-876c-250380a7557e/digest.md)
- `970d00a0-eeb5-47e7-b147-8a89ff8f0e44` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-18 23:45, 0.4 h) → [rapport](../sessions/970d00a0-eeb5-47e7-b147-8a89ff8f0e44/rapport.md) · [digest](../sessions/970d00a0-eeb5-47e7-b147-8a89ff8f0e44/digest.md)
- `9dabfeb5-a2dc-435c-b9b5-bd987d8b1139` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 01:51, 0.2 h) → [rapport](../sessions/9dabfeb5-a2dc-435c-b9b5-bd987d8b1139/rapport.md) · [digest](../sessions/9dabfeb5-a2dc-435c-b9b5-bd987d8b1139/digest.md)
- `a1801d4d-74cf-44ec-a409-c240e11ff56c` — Reprise des chantiers FPGA (début 2026-12-19 12:13, 8.6 h) → [rapport](../sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/rapport.md) · [digest](../sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/digest.md)
- `a775a276-1288-4e57-9256-393065942bf8` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 02:36, 0.4 h) → [rapport](../sessions/a775a276-1288-4e57-9256-393065942bf8/rapport.md) · [digest](../sessions/a775a276-1288-4e57-9256-393065942bf8/digest.md)
- `ad4243ca-52a5-41fc-824b-a55e519353e0` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-18 23:43, 0.4 h) → [rapport](../sessions/ad4243ca-52a5-41fc-824b-a55e519353e0/rapport.md) · [digest](../sessions/ad4243ca-52a5-41fc-824b-a55e519353e0/digest.md)
- `be4f5049-d0cc-4381-8b27-4a7bbca84179` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 01:36, 0.1 h) → [rapport](../sessions/be4f5049-d0cc-4381-8b27-4a7bbca84179/rapport.md) · [digest](../sessions/be4f5049-d0cc-4381-8b27-4a7bbca84179/digest.md)
- `c0004aeb-eda4-4faf-aa41-3cebddb49b4f` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 01:15, 0.1 h) → [rapport](../sessions/c0004aeb-eda4-4faf-aa41-3cebddb49b4f/rapport.md) · [digest](../sessions/c0004aeb-eda4-4faf-aa41-3cebddb49b4f/digest.md)
- `c1163036-a2e4-4f3c-b7c6-a24c57c2dd53` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 03:25, 0.1 h) → [rapport](../sessions/c1163036-a2e4-4f3c-b7c6-a24c57c2dd53/rapport.md) · [digest](../sessions/c1163036-a2e4-4f3c-b7c6-a24c57c2dd53/digest.md)
- `cf5c637f-c9fc-40f7-87a6-1699d5df8707` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 01:04, 0.2 h) → [rapport](../sessions/cf5c637f-c9fc-40f7-87a6-1699d5df8707/rapport.md) · [digest](../sessions/cf5c637f-c9fc-40f7-87a6-1699d5df8707/digest.md)
- `d2779b1b-8a52-46c1-8072-7c0d4a4f75d5` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 01:04, 0.1 h) → [rapport](../sessions/d2779b1b-8a52-46c1-8072-7c0d4a4f75d5/rapport.md) · [digest](../sessions/d2779b1b-8a52-46c1-8072-7c0d4a4f75d5/digest.md)
- `db342bb9-4a93-4d80-91a7-a6208551df3e` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 15:29, 0.4 h) → [rapport](../sessions/db342bb9-4a93-4d80-91a7-a6208551df3e/rapport.md) · [digest](../sessions/db342bb9-4a93-4d80-91a7-a6208551df3e/digest.md)
- `dea081cc-f7c4-4e4b-84d0-bc993bc50109` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 15:29, 0.5 h) → [rapport](../sessions/dea081cc-f7c4-4e4b-84d0-bc993bc50109/rapport.md) · [digest](../sessions/dea081cc-f7c4-4e4b-84d0-bc993bc50109/digest.md)
- `deb3259c-0de3-410f-a4d9-adea66d925cb` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 02:56, 0.2 h) → [rapport](../sessions/deb3259c-0de3-410f-a4d9-adea66d925cb/rapport.md) · [digest](../sessions/deb3259c-0de3-410f-a4d9-adea66d925cb/digest.md)
- `f1939b93-5b65-442c-b542-afcc119486a7` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 08:49, 0.1 h) → [rapport](../sessions/f1939b93-5b65-442c-b542-afcc119486a7/rapport.md) · [digest](../sessions/f1939b93-5b65-442c-b542-afcc119486a7/digest.md)
- `f32c69db-9d54-49f2-b0e7-89b8e2168470` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 02:48, 0.2 h) → [rapport](../sessions/f32c69db-9d54-49f2-b0e7-89b8e2168470/rapport.md) · [digest](../sessions/f32c69db-9d54-49f2-b0e7-89b8e2168470/digest.md)
- `f78871c0-c742-4c41-9d6c-75b380e7e763` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 08:54, 0.1 h) → [rapport](../sessions/f78871c0-c742-4c41-9d6c-75b380e7e763/rapport.md) · [digest](../sessions/f78871c0-c742-4c41-9d6c-75b380e7e763/digest.md)
- `f9efb50d-fe70-453e-866f-0e6a0bb8ada8` — Dépôt : /home/stephane/Data13TB/stepha (début 2026-12-19 15:25, 0.3 h) → [rapport](../sessions/f9efb50d-fe70-453e-866f-0e6a0bb8ada8/rapport.md) · [digest](../sessions/f9efb50d-fe70-453e-866f-0e6a0bb8ada8/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/README.md](../../reports/README.md)
- [reports/rapport-modele-poids-fixe-fpga.md](../../reports/rapport-modele-poids-fixe-fpga.md)
- [reports/rapport-n1-40k-seed3.md](../../reports/rapport-n1-40k-seed3.md)
- [reports/rapport-n1-48k-seed2.md](../../reports/rapport-n1-48k-seed2.md)
- [reports/rapport-n2-3mo.md](../../reports/rapport-n2-3mo.md)
- [reports/rapport-n2-large-diagnostic.md](../../reports/rapport-n2-large-diagnostic.md)
- [reports/rapport-n2-seeds-n5.md](../../reports/rapport-n2-seeds-n5.md)
- [reports/rapport-r21-entites-bruitees.md](../../reports/rapport-r21-entites-bruitees.md)
- [reports/rapport-r21-filtre-16sections-seed2.md](../../reports/rapport-r21-filtre-16sections-seed2.md)
- [reports/rapport-r21-filtre-16sections.md](../../reports/rapport-r21-filtre-16sections.md)
- [reports/rapport-r21-filtre.md](../../reports/rapport-r21-filtre.md)
- [reports/rapport-r21-gist-16sections.md](../../reports/rapport-r21-gist-16sections.md)
- [reports/rapport-r21-gist-appris-160.md](../../reports/rapport-r21-gist-appris-160.md)
- [reports/rapport-r21-table-entites-seed2.md](../../reports/rapport-r21-table-entites-seed2.md)
- [reports/rapport-r22-memoire-episodique.md](../../reports/rapport-r22-memoire-episodique.md)
- [reports/rapport-r22-store-seed2.md](../../reports/rapport-r22-store-seed2.md)
- [reports/rapport-r22-store.md](../../reports/rapport-r22-store.md)
- [reports/rapport-r31-contraste.md](../../reports/rapport-r31-contraste.md)
- [reports/rapport-r31-sft-court-seed2.md](../../reports/rapport-r31-sft-court-seed2.md)
- [reports/rapport-r31-sft-court.md](../../reports/rapport-r31-sft-court.md)
- [reports/rapport-r31-variante.md](../../reports/rapport-r31-variante.md)
- [reports/rapport-tuile-mlp-fpga.md](../../reports/rapport-tuile-mlp-fpga.md)

<!-- notes -->

<!-- /notes -->
