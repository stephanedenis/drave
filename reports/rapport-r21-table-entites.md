# R2.1 suite n° 2 — table d'entités et de faits (fiche de pré-enregistrement et de préparation)

- **Question** : sur les 30 documents synthétiques de `r21_gist.py` (fait en section 2, trois codes lointains du registre, deux quasi-appariements « sceau de la maison voisine » et « ancien sceau de la maison »), une table d'entités et de faits compacte (fragments entité / attribut / valeur / section, sans phrases) permet-elle au modèle 3B de retrouver le code du sceau de la maison et de citer la section 2, à coût d'entrée réduit ?
- **Mesure prévue** : réponse exacte (code cible), citation juste (section 2), code inventé, refus, jetons d'entrée moyens pour 6 bras sur 30 documents, via `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure --documents 30 --sections 12 --json reports/r21-entites.json` (mesure non lancée ici ; JSON final à venir, aucun chiffre modèle inventé).
- **Dispositif** : Qwen2.5-3B-Instruct local (même snapshot que `r21_gist.py`), bf16, greedy 0 °C, 64 jetons de sortie, `max_entree=6144`, 30 documents, 12 sections, graine 20261203, corpus `data/corpus_fr_litterature.txt` ; bras `table` (table + question), `table_plus_derniere` (table + dernière section + question), `gist`, `full2`, `closed_book`, `wrong_table` (table d'un autre document + question).
- **Contrôle négatif** : `closed_book` (question seule) et `wrong_table` (table d'un autre document) ; le code cible doit être ABSENT des deux prompts (vérifié en `--unite` sur 30/30). Attendu : quasi 0 % de bonnes réponses, `wrong_table` produisant surtout des codes inventés (ceux de l'autre document).
- **Ce qui pourrait le rendre faux** : documents synthétiques et table extraite par motif (oracle de l'emplacement du fait) ; format de table inconnu du modèle ou consigne de citation `(section N)` mal suivie ; n = 30, un seul modèle 3B, une seule graine, codes saillants résolubles par surface ; les quasi-appariements peuvent échouer pour la raison « entité » et non « format » ; jetons estimés en `--unite` (caractères/4, sans tokenizer) différents des jetons réels.
- **Pré-enregistrement complet** : `work/r21-entites/preregistrement.md` (copie : `work/r21-entites/pre-registration.md`), rédigé AVANT tout run GPU.
- **Outils** : `tools/r21_entites.py` (importe `r21_gist.py` sans le modifier) et `tools/tests/test_r21_entites.py`.
- **Statut** : préparation CPU verte ; mesure GPU **non exécutée** ici (GPU1 occupé par un job de fond, `torch`/`transformers` non importés en `--unite`).

## La table

Extraction par motif du texte : une ligne par fait « <entité> porte le code <code> », bornée au séparateur précédent (corpus aux phrases parfois sans point final, donc coupes `. ! ? " « » : ; ] )` et retours ligne). Aucune phrase complète.

```
Entité | Attribut | Valeur | Section
registre | code | PE-416 | section 1
sceau de la maison | code | MA-279 | section 2
registre | code | LF-233 | section 3
registre | code | LG-551 | section 4
sceau de la maison voisine | code | ZC-867 | section 5
ancien sceau de la maison | code | SE-279 | section 7
```

(Exemple doc00, graine 20261203 ; les codes varient par document.)

## Ce qui a été vérifié en CPU (`--unite`)

- 30/30 documents : 6 lignes par table, entités attendues présentes, fait attribué à `sceau de la maison` en section 2, aucun `". "` ni point final dans la table.
- 30/30 : code cible présent dans les prompts `table` et `table_plus_derniere` ; ABSENT de `closed_book` et `wrong_table` ; `wrong_table` ≠ `table`.
- Bras `gist` et `full2` strictement identiques à ceux de `r21_gist.py` (test dédié).
- Tailles moyennes CPU (mots / jetons estimés ≈ caractères/4, sans tokenizer — pas des jetons réels) : `table` 83,0 / 96,0 ; `table_plus_derniere` 297,0 / 414,6 ; `gist` 291,3 / 425,9 ; `full2` 2785,9 / 4149,1 ; `closed_book` 12,0 / 13,0 ; `wrong_table` 83,0 / 96,0 ; ratio estimé `table/full2` ≈ 0,023.
- Tests : `python3 -m unittest tools.tests.test_r21_entites -v` — 7 tests verts (< 1 s) ; sortie JSON stricte (`allow_nan=False`, contrôle `parse_constant`).

## Commandes

```bash
python3 tools/r21_entites.py --unite
python3 -m unittest tools.tests.test_r21_entites -v
# GPU (à lancer par le principal, pas ici) :
CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure \
    --documents 30 --sections 12 --json reports/r21-entites.json
```

## Limites (non testé)

- Aucun run GPU ni chargement de modèle effectué dans cette préparation.
- Un seul corpus, une seule question, un seul modèle (3B) prévu ; table extractive oracle.
- La citation de `wrong_table` est notée avec section attendue 0 (donc toujours fausse), comme `wrong_gist` dans `r21_gist.py` ; les codes inventés sont vérifiés séparément.

## Prochaine action

1. Lancer la commande GPU ci-dessus quand GPU1 est libre ; lire `reports/r21-entites.json` et comparer `table`, `table_plus_derniere` à `gist`/`full2` et les contrôles négatifs.
2. Rédiger le résultat chiffré (fiche + JSON) et mettre à jour la ligne R2.1 / la suite n° 3 (concurrents éloignés).
