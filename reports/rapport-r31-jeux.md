# R31 — Jeux de restitution SFT (étape 1)

- **Chiffre** : 36 documents (24 train / 6 val / 6 test), 144 exemples (4 tâches × 36), 72 contrôles négatifs (36 closed-book + 36 wrong-gist), 0 fuite, 0 doublon.
- **Mesure** : `python3 tools/r31_jeux.py --documents 36 --val 6 --test 6 --date 2026-12-18` → exit 0 ; `python3 -m unittest tools.tests.test_r31_jeux -v` → 5/5 OK (0,117 s) ; JSON strict relu.
- **Dispositif** : 36 documents français synthétiques de 8–12 sections (3 paragraphes réels de `data/corpus_fr_litterature.txt`), un fait planté (code unique) et 4 distracteurs (dont voisin/ancien sceau), section du fait variable ; instructions `repondre`, `resumer`, `extraire`, `refuser` ; partage par document (`doc_id`, `source_hash`, paragraphes sources et gists disjoints) ; JSONL dans `work/r31-jeux/`, stats dans `reports/r31-jeux.json`.
- **Contrôle négatif** : closed-book (question seule, aucun code dans l'entrée → « inconnu », 36/36) et wrong-gist (gist d'un autre document du même split, code cible absent → « inconnu », 36/36 ; un autre code présent 36/36) ; `refuser` (entité absente du document → « inconnu », 36/36) ; `controles_ok` tous vrais.
- **Ce qui pourrait le rendre faux** : documents synthétiques et gist extractif construit (pas appris) ; codes saillants et motifs répétés (tâche résoluble par appariement de surface) ; n=6 documents tenus à l'écart (petit N) ; entrée = document entier (~5 500 jetons) alors que le gist ne teste pas la lecture multi-sections ; le partage disjoint des paragraphes ne garantit pas l'absence de style ou de références communes.
- **Limites** : aucun entraînement ni évaluation de modèle (étape 1 seulement) ; pas de contrôle linguistique des juxtapositions ; pas de format chat templatisé ; non testé sur GPU.
- **Prochaine action** : entraîner le SFT (N4/natif) sur `work/r31-jeux/train.jsonl`, sélectionner sur `val.jsonl`, évaluer sur `test.jsonl` + `controles_negatifs.jsonl`, puis écrire la fiche de résultat.

## Détail mesuré

| grandeur | valeur |
|---|---:|
| documents train / val / test | 24 / 6 / 6 |
| exemples par tâche (total) | repondre 36, resumer 36, extraire 36, refuser 36 |
| exemples par split | train 96, val 24, test 24 |
| doublons (lignes, couples doc×tâche, codes de fait) | 0 / 0 / 0 |
| documents partagés, `source_hash` partagés, paragraphes sources partagés, gists partagés | 0 / 0 / 0 / 0 |
| codes de test dans train (tous / faits / fichier train) | 0 / 0 / 0 |
| closed-book : code cible dans l'entrée / sortie « inconnu » | 0 / 36 |
| wrong-gist : code cible dans l'entrée / un autre code présent / sortie « inconnu » | 0 / 36 / 36 |
| refuser : nom absent du document / sortie « inconnu » | 0 / 36 |

## Fichiers

- Outil : `tools/r31_jeux.py` (réutilise par import `tools/r21_gist.py` : `paragraphes`, `code`, `inserer_au_milieu`).
- Test : `tools/tests/test_r31_jeux.py` (partage, clés, sorties, déterminisme, contrôles négatifs, JSON strict, CLI, livrables).
- Jeux : `work/r31-jeux/train.jsonl`, `val.jsonl`, `test.jsonl`, `controles_negatifs.jsonl`.
- Stats : `reports/r31-jeux.json` (schéma `drave.r31-jeux`, JSON strict sans NaN).
- Commandes : `python3 tools/r31_jeux.py --documents 36 --val 6 --test 6 --date 2026-12-18` ; `python3 -m unittest tools.tests.test_r31_jeux -v`.
