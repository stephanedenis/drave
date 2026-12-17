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
