# Plan de session — 40e0ebff-e131-4bc9-8561-8c483e28d8b8

> **Mandat vivant.** Écris ce fichier **avant** `en-cours`, mets-le à jour à chaque cycle,
> et passe `État : terminé` quand la session se retire.

- **Session** : `40e0ebff-e131-4bc9-8561-8c483e28d8b8`
- **Rôle** : pilotage local (GPU/CPU, sous-agents), intégration, simplification documentaire, suites immédiates et harnais hors-ligne
- **Périmètre** : docs/pilotage (en-cours, capacites, manques, roadmap et pages A/B/N/R), docs/produit/hors-ligne.md, docs/README.md, tools de porte hors-ligne + harnais local + banc, reports des suites ; A5.4 reporté (décision humaine 19/12) et suivi à distance
- **Fichiers réservés** : `docs/pilotage/`, `docs/produit/hors-ligne.md`, `docs/README.md`, `drave-core/src/bloc_fonctionnel.rs`, `tools/bloc_fonctionnel_exec.py`, `tools/porte_hors_ligne.py`, `tools/harnais_local.py`, `tools/banc_harnais_local.py`, `tools/porte-hors-ligne.sh`, `tools/tests/test_*hors*`, `tools/tests/test_harnais_local.py`, `tools/tests/test_banc_harnais_local.py`, `tools/tests/test_bloc_fonctionnel_executable.py`, `journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/`, `work/hors-ligne-8h/`
- **Heartbeat** : 2026-12-21 06:30 EST
- **Prochaine action** : P0 intégration `Native::open` modèle complet livrée (variante b0 FFN dense, logits 9,5e-6, GGUF refusé) ; R31 supervision mitigé (seed1 10/24 72/72, seed2 8/24 71/72 typo, resumer 0/6) → prochains checkpoints/curriculum + copie ciblée ; N2 40k livré (val 2,7087/test 2,7068) ; N1 24k livré (reel 16/61 plateau/négatif) ; R31 curriculum en cours GPU0 ; suite : R31 checkpoints/curriculum, A/B corpus/GPU, 40k/N1 résultats, passe 115 portes ; A5.4 reporté/en pause
- **État** : actif
