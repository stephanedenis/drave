# Session `e860c41f` — fermée le 2026-12-18 à 09 h 10

> **Id DSH** : `e860c41f-001c-405e-9c7f-5fa3ae4d492b`.
> **Rôle** : **Programme I** (formats, actions, interactions, socle sémantique neutre Panini-FS),
> puis **I13 Interlingua** (6 chantiers, vagues 1–10) et déblocage post-torch (A6.2, décodeur,
> DRVM natif).
> **Clôture** : demande humaine « peut-on clore cette session » du 2026-12-18 ; arbre propre,
> branche `s/v7` synchronisée avec `origin/s/v7` à `8aa382a3e`.

## Ce qui a été fait

- **Programme I (I01–I12)** : 6 formats, 12 actions/3 capacités, 3 surfaces, 34 commandes,
  socle I06/I08, adaptateurs I12 (comptes persistants/admin, verrou sessions, fichiers/OntoWave,
  **FUSE noyau réel**, file d'exécution durable + bail worker, mTLS/CRL, parcours intégral) ;
  I09 clos par le négatif (`drave-n0` MLP numpy, N1/N2 égalité 1,0, N3 0,1667 vs minimax 1,0).
- **A6.2 HC** : flux hyper-connexions V4.1 compté (1 638 400 val/jeton, 838,86 Mo/passe de 128,
  borne haute 3,36 Go, dérivé sans trace moteur ; 7 tests).
- **Interlingua — 6 chantiers, vagues 1–10** : interlingua typé C1, contrats C2 + exécutables,
  corpus/gold C3 + stratifié/bruité/60 traces + **corpus réel 90 docs/540 surfaces**, modèle
  natif C4 numpy puis **PyTorch CUDA**, Panini-FS hub C5 + **FUSE réel + flock**, boucle de
  vérification C6 + **audit JSONL chaîné/HMAC/ancre/Ed25519+rotation**, parcours intégral,
  **gold de référence non humain 1 014 items + protocole T15/B13** ; porte
  `porte-interlingua` **128 tests verts** ; I13 `mesurée`.
- **Post-torch (18/12)** : **A6.2 routage appris avec flux** (état+position top-1 0,993/top-2
  0,996 ; k=1 ÷2 vs top-2 et ÷8 vs dense, PPL 32,30 vs 35,99 ; ÷10 non atteint ; aucun run 30B) ;
  **décodeur hybride gabarit+COPY** exact 180/180 vs GRU libre 0/180 vs symbolique 180/180
  (ablation sans copie 0,0, hybride non full neural) ; **DRVM natif renforcé** (parité
  1,72e-05 ; NB 0,80 > hybride 0,6407 > moyen MLP 0,6296 > profond 0,5852 > top-5 0,3296,
  négatif écrit).
- **Documentation** : plan `docs/pilotage/interlingua-6-chantiers.md`, fiche
  `docs/pilotage/backlog/I13-interlingua-semantique.md` (mesurée), fiche A6.2, roadmap,
  synthèse `reports/rapport-interlingua-synthese.md` et rapports/JSON par vague.
- **Vérification finale** : **713 tests verts** (705 interaction + 8 A6.2, 178,0 s) ;
  porte `porte-interlingua` 128 tests ; revue documentaire, backlog, schémas, tableaux,
  journal et état verts ; budgets **T0 3994/4000** ; compteurs **1 143 fiches / 1 620 JSON /
  158 docs / 113 portes** ; push `76a1f3abd..8aa382a3e`.
- **Territoires** : aucun fichier de `5bfd42e1` modifié par cette session.

## Ce qui reste (hors session, nommé)

- **Gold humain T15/B13** : protocole et échantillon 30 items prêts (`gold_reference.py`) ;
  double annotation/adjudication humaines à faire.
- **A6.2** : porte « qualité égale, coût ÷10 » non atteinte (÷2) ; run 30B non relancé.
- **Décodeur** : hybride gabarit+COPY (pas full neural) ; structures inédites non inventables.
- **DRVM** : tête en aval, pas dans le binaire Rust ; A/B négatif vs NB ; corpus 90 docs.
- **Infrastructure** : ACME/certificats publics, HSM et révocation/CRL des clés d'audit.
- **Autre session** : `5bfd42e1` poursuit N/A/B/R (heartbeat périmé au moment de la clôture,
  non modifié par cette session).

## Journal

- [Synthèse Interlingua](../../../reports/rapport-interlingua-synthese.md)
- [Plan Interlingua](plan-interlingua-6-chantiers.md)
- [Rapport de session](rapport.md)
