# Plan de session — 9a4f27c3-962c-4b60-9791-7e76d8074ba6

> **Mandat vivant.** Écris ce fichier **avant** `en-cours`, mets-le à jour à chaque cycle,
> et passe `État : terminé` quand la session se retire.

- **Session** : `9a4f27c3-962c-4b60-9791-7e76d8074ba6`
- **Rôle** : **Mémoire & pont** — l'usage (N5 → R2.1) et la profondeur du pont dhātu (N6.7, N6.2)
- **Périmètre** : N5-k (campagne cerveau), R2.1 (tampon en entrée, gist), N6.7 (pont français), N6.2 (sonde sur un 3B)
- **Fichiers réservés** : `tools/memoire_travail.py`, `tools/memoire_*.py`, `tools/sonde_atomes*.py`,
  `tools/dhatu_v14*.py`, `reports/rapport-memoire-*.md`, `reports/rapport-pont-*.md`,
  `reports/rapport-sonde-3b*.md`, `reports/memoire-*.json`, `reports/pont-*.json`, `reports/sonde-3b*.json`,
  `work/memoire/`
- **Heartbeat** : 2026-12-13 23:48
- **Prochaine action** : **aucune — session close le 2026-12-13.** Les trois mesures sont
  écrites et committées ; la passe complète est passée (**95/97**, 2 rouges tolérées).
  contrôle à cibles mélangées ; puis les couches du LoRA ; puis le pont français et la sonde 3B.
- **État** : terminé
- **Clôture** : 2026-12-13 23 h 56 — N5-k (`rapport-memoire-horizon/scala/contenu`), N6.7-fr
  (`rapport-pont-dhatu-v14-fr`), N6.2-3B (`rapport-sonde-atomes-3b`) : trois fiches, trois JSON ;
  `porte-sessions` **verte**, passe `work/portes/nuit-1213` (95/97).

## Ambition

Écrire la premier résultat qui relie **ce que le réseau peut lire** et **ce qu'il utilise** : la courbe
en k de la mémoire de travail, et la profondeur du pont dhātu × V14 sur une langue que le décomposeur
ne couvre pas.

## Stratégie

1. **N5-k** (GPU0) : k ∈ {1,2,4,8,16}, gelé et entraîné, une graine ; k=2 et k=8 à deux graines ;
   puis LoRA sur les **premières** vs les **dernières** couches (k=8).
2. **N6.7-fr** (CPU) : le pont sur le français, avec l'artefact V14 français (`reports/lexique-v14-30k.npz`)
   comme « décomposeur » et les listes de dhātu françaises ; contrôles : table permutée, atomes mélangés,
   couverture déclarée.
3. **N6.2-3B** (GPU1) : les 14 atomes sont-ils dans l'état d'un Qwen2.5-3B ? ridge LOO sur ACP,
   1 000 permutations, par atome ; le contrôle : le même texte en anglais.
4. **R2.1** (GPU1, si le temps) : l'indice en section 2, la question après la section 5, avec citation ;
   gist contre closed-book contre lecture intégrale.

## Objectif final

Trois fiches (`reports/`), trois JSON, une ligne d'état par résultat, les portes vertes, un commit par
résultat. La session s'arrête quand les trois mesures sont écrites et committées — ou sur un blocage nommé.
