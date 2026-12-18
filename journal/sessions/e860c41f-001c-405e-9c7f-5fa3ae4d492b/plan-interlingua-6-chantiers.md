# Plan de session — Interlingua 6 chantiers (17/12 après 16 h 40)

Goal : `goal-74fb00cd-589e-4282-a4b9-9f6bcbc8dac7` (rounds 1 000). Plan public :
[`docs/pilotage/interlingua-6-chantiers.md`](../../../docs/pilotage/interlingua-6-chantiers.md).

## Vague 1 (lancée 16 h 42)
- **C1** interlingua typé — sous-agent `2abe3db5-0bee-4017-8f7b-7981b1ab0211` → `tools/interactions/interlingua.py`, test, `reports/rapport-interlingua-modele.md`, `reports/interlingua-modele.json`.
- **C3** corpus/gold — sous-agent `e5c70c44-de6b-4436-95af-2f42441f632b` → `tools/interactions/corpus_interlingua.py`, test, `reports/rapport-interlingua-corpus.md`, `reports/interlingua-corpus.json`.
- **C5** Panini hub — sous-agent `68a9186c-1421-4e5b-abcf-3967c270dcb1` → `tools/interactions/panini_hub.py`, test, `reports/rapport-interlingua-panini-hub.md`, `reports/interlingua-panini-hub.json`.
- **C6** boucle vérification — sous-agent `bba172e1-f867-48e4-913c-1bbc396ee3a3` → `tools/interactions/boucle_verification.py`, test, `reports/rapport-interlingua-verification.md`, `reports/interlingua-verification.json`.

## Vague 2 (à lancer après intégration vague 1)
- **C2** contrats de modules surface/action/interaction + registre unique (dépend de C1/C3/C5/C6).
- **C4** baseline native numpy : encodeur sémantique, décodeur/projecteur, interpréteur d'action, politique d'interaction ; A/B honnête.

## Vague 3+
- C4 étendu (multi-seed, tête DRVM si `torch`/B13-T15), corpus enrichi, conformité/porte, docs/roadmap, audits.

## Règles
- Sous-agents : nouveaux fichiers seulement, pas de commit, pas de docs/journal/en-cours/roadmap/AGENTS, pas de fichiers 5bfd42e1.
- Principal : intégrer, tester, passer portes/budgets, mettre à jour état/roadmap/fiches, commiter, pousser.

## Bilan vague 1–2 (17/12 17 h 25)

- ✅ C1 interlingua (12 tests), C3 corpus/gold (7 tests), C5 Panini hub (7 tests), C6 boucle vérification (6 tests), C2 contrats modules (6 tests), C4 baseline native (8 tests) — 46 tests, tous verts.
- Commits : `9add9cfb7` C1, `0f1901379` C3, `2844a42db` C6, `f54e6d72a` C5+C2, `f607a1706` C4.
- Synthèse : `reports/rapport-interlingua-synthese.md` / `interlingua-synthese.json` ; plan docs mis à jour.
- Vague 3 lancée : I-7 parcours intégral, I-8 porte `porte-interlingua`, I-9 audit de propriétés.

## Vague 3 livrée (17/12 17 h 35)

- I-7 parcours intégral (3 tests, 6 étapes, 13/13 refus), I-8 porte 113 (65 tests, 4,31 s), I-9 audit propriétés (16 tests, 693 cas/397 refus).
- Anomalies A1–A3 documentées ; vague 4 : corrections + non-régression, puis enrichissement C3/C4.

## Vague 4 livrée (17/12 17 h 45)

- A-10 : A1 features filtrées, A2 qualification scellée, A3 rôle/valeur blanc refusé ; tests inversés en non-régression (16 tests, 856 cas, 541 refus) ; porte 65 tests verte.
- Suite : vague 5 enrichissement C3/C4 (split action stratifié, politique, multi-seeds), validation complète, push.

## Vague 5 livrée (17/12 18 h 05)

- C3c : exemples_actions_stratifies 84 (28/28/28), corpus bruité 1080/72, traces n=60 (11 tests).
- C5c : FUSE réel 102,1 ms 4/4 objets, flock `<socle>.panini.lock` 0600 2×3 annotations sans perte (9 tests).
- C6c : journal JSONL 0600 chaîné genesis, 8/8 tampering détectés, redémarrage/rejeu (10 tests).
- Porte 75 tests, 6,08 s. Vague 6 : C4c enrichissement modèle natif.

## Vague 6 livrée (17/12 18 h 25)

- C4c : encodeur bruité 1,0=1,0 ; interpréteur stratifié capacité 1,0=1,0, action sem 0,7857, action 12 0,6071 (négatif) ; politique famille 0,65 vs NB 0,70, acte final 0,70 vs 0,55 ; 12 tests 5,2 s.
- Porte 79 tests, 9,51 s. Prochaine vague : backlog I13 + corpus réel/générateur sémantique/Audit HMAC externe.

## Vague 7 livrée (17/12 18 h 50)

- C6d audit HMAC/ancre externe (13 tests, 8/8 tampering + 12/12 HMAC/ancre), C2d contrats exécutables (211 contrôles, 12/12 actions, 52/52 refus, 10 tests), C3d corpus réel 90 docs/540 surfaces/1519 vocab (7 tests).
- Fiche backlog I13 + phase I5 ; porte 93 tests, 14,33 s. Reste optionnel : décodeur appris/gold humain/tête DRVM si torch/B13-T15.

## Vague 8 — post-torch (17/12 21 h 05)

- torch 2.16.0+cu132 installé (CUDA OK, 2× RTX 5000 16 Go).
- Sous-agents : T-1 baseline PyTorch GPU C4 (`modele_torch_interlingua.py`), T-2 tête DRVM torch (`tete_drvm_torch.py`, DRVM 46 Mo work/n2h/base-propre.drvm), T-3 décodeur sémantique appris (`decodeur_appris_torch.py`), T-4 signature asymétrique + rotation clé audit (`boucle_verification.py`).
- Suite : intégrer, documenter, passer porte/tests complets, push ; gold de référence T15/B13 et limites nommées.

## Vague 8 livrée — post-torch (17/12 21 h 30)

- T-1 PyTorch C4 CUDA (8 tests) : C3d torch 0,80 vs NB 0,863 ; action 0,7619 vs 1,0 ; politique 0,65 vs 0,70 ; décodeur symbolique 360/360.
- T-2 DRVM torch (6 tests) : parité 1,7e-5 ; NB 0,80 > tête DRVM 0,5852 > top-5 0,3296 (négatif).
- T-3 décodeur appris (6 tests) : exact 0/180 vs symbolique 180/180 ; char 11,15 %. T-4 signature Ed25519+rotation (15 tests).
- Porte 115 tests, 41,97 s. Prochaine : gold de référence T15/B13 non humain, clôture I13/limites.

## Vague 9 livrée (17/12 21 h 45)

- T-5 gold de référence non humain (1 014 items, split 444/285/285, humain=false, protocole T15/B13, 9 tests).
- I13 mesurée ; porte 124 tests ; 701 tests interaction ; limites restantes : gold humain T15/B13, ACME, HSM/CRL, tête native dans binaire DRVM, qualité décodeur appris.

## Vague 10 — 18/12 08 h 20 (goal-7fc04c27-1ac2-49cc-9ba9-974e0c56b0d9)

- 3 sous-agents : A6.2 routage appris avec flux (`tools/a62_routage_appris.py`), décodeur appris copie/hybride (`decodeur_appris_torch.py`), DRVM natif renforcé (`tete_drvm_torch.py`).
- Intégration : docs/rapports/JSON, tests/porte/budgets, commits, push.

## Vague 10 livrée (18/12 08 h 50)

- A6.2 : routage appris état+position top-1 0,993/top-2 0,996 ; k=1 flux ÷2 vs top-2, ÷8 vs dense, PPL 32,30 vs 35,99 ; ÷10 non atteint, 30B non relancé ; 8 tests.
- Décodeur hybride gabarit+COPY : exact 180/180 vs libre 0/180 vs symbolique 180/180 ; ablation sans copie 0,0 ; 8 466 params, 6,35 s ; 7 tests.
- DRVM natif : NB 0,80 > hybride 0,6407 > moyen MLP 0,6296 > profond 0,5852 > ft 0,5778 > top-5 0,3296 ; négatif ; 9 tests, 14,24 s.
- Porte 128 tests ; suite complète 705 + 8 A6.2 ; docs/roadmap/fiche A6.2/I13 mises à jour.
