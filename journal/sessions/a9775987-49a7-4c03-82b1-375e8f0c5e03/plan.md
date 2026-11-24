# Plan de session — le coût des deux usages de DeepSeek

> **Mandat du 2026-11-22 10 h 15 HNE**, après la clôture des cinq mandats (commit `d916d591`) :
> l'humain demande d'optimiser la consommation de **nuit à plein tarif** et de séparer deux
> usages confondus — **DeepSeek dans DSH** (l'agent) et **DeepSeek comme professeur** (les
> scripts de `tools/llm/`).

- **Session** : `a9775987-49a7-4c03-82b1-375e8f0c5e03`
- **Rôle** : **Coût** — mesurer les deux usages de l'API, nommer la confusion, poser la règle
  de la fenêtre pleine et les leviers chiffrés.
- **Périmètre** : `tools/cout_api.py`, `reports/rapport-cout-deux-usages.md`,
  `reports/cout-api.json`, `docs/pilotage/plans-tarif.md`, `AGENTS.md` (règle 12),
  `docs/methode/ressources.md`, `docs/pilotage/en-cours.md`.
- **Fichiers réservés** : les mêmes ; aucun autre mandat n'écrit.
- **Heartbeat** : 2026-11-24 08:55 EST
- **Prochaine action** : **Windows** (test, ufw, BYOK 4.1 natif) ; **session longue**,
  **routeur**, **préemption**.
- **État** : en pause
- **Fait — clôture** : les cinq mandats ouverts sont clos (`d916d591`) ; S, Pensée, D et les deux
  hubs ont leur preuve ; il ne reste que des décisions humaines (J4, `auto`, T132/T133).
- **Fait — Inkling 2 Mini** : la note de veille (249 lignes) + 3 expériences (boucle du milieu
  + porte 0, comptabilité des passes, transitif natif) ; vérifiée (flags/chiffres) ; pas committée
  avant revue.
- **Fait — DeepSeek V4.1** : `deepseek-flash` partout ; le Pro retiré des configs (VS Code,
  extension désinstallée, Continue, professeur, profils DSH) ; **20 tests** verts.
- **Fait — Windows** : le TUI MIT (Node/Ink, `pwsh` natif) + le profil `local-win` +
  l'installateur/launcher ; le serveur LAN `0.0.0.0` + clé (`/v1/chat` 401/200) ; le test
  Windows reste.
- **Fait — politique** : la **règle 11** autorise l'agent local (GPU0, priorité basse) ; le
  garde-fou est **allowlisté** (principal laissé, second tué) ; le profil `local` est écrit ;
  la préemption est `serve.sh stop`.
- **Fait — coût** : `tools/cout_api.py` sépare **local (0 $)** et **API** ; **Qwen3-30B-A3B**
  local fait **5/5** outils, **0,42 s** contre **1,34 s** (frontière), et **DSH tourne dessus**.
- **Ambition** : que le prix d'une tâche se lise en deux lignes — l'agent et le professeur — et
  que la nuit ne soit plus « gratuite » par convention.
- **Stratégie** : mesurer d'abord (fenêtres, tokens, sessions), puis corriger la règle et le plan ;
  contrôle négatif = l'autotest des prix et la borne haute sans remise du week-end (**169,41 $**).
- **Objectif final** : deux compteurs séparés, une règle de nuit explicite, une fiche avec le
  chiffre, le contrôle et les leviers chiffrés.
