# R31 — Jeux de restitution SFT bornés (étape 1b)

- **Chiffre** : 36 documents (24 train / 6 val / 6 test), 144 exemples bornés (4 tâches × 36), 72 contrôles négatifs (36 closed-book + 36 wrong-gist), 0 fuite, 0 doublon, 0 partage ; entrées bornées : max **877** jetons estimés, moyenne **569,2** (médiane 535, min 332) contre document entier R31 moyenne **4 533,8** (max 7 390), soit **−87,44 %** (×7,97).
- **Mesure** : `python3 tools/r31_jeux_bornes.py --documents 36 --val 6 --test 6 --date 2026-12-18` → exit 0, critères pré-enregistrés **24/24** (SHA-256 `0b1a00472dadddc495915874ac0edccb55170d590cecbea99f7cce0d1eecc43b`), JSON strict relu ; `python3 -m unittest tools.tests.test_r31_jeux_bornes -v` → **6/6 OK** (1,215 s) ; `python3 -m unittest tools.tests.test_r31_jeux -v` → 5/5 OK (0,113 s, non-régression).
- **Dispositif** : mêmes 36 documents et splits que R31, régénérés à l'identique par import de `r31_jeux.generer` (graine 20261218 ; `doc_id`/`source_hash`/split identiques à `work/r31-jeux/`), mêmes 4 instructions (`repondre`, `resumer`, `extraire`, `refuser`), mêmes sorties et citations ; `entree` = gist extractif de la section du fait (phrase du fait ± 1 phrase) + région compagnonne (dernière section, ou section 1 si le fait est dans la dernière) tronquée à la frontière de phrase pour tenir sous 900 jetons, puis question d'origine ; critères gelés dans `CRITERES_PRE_ENREGISTRES` avant l'exécution.
- **Contrôle négatif** : closed-book 36/36 « inconnu », code cible absent 36/36, 0 code dans l'entrée (17 jetons) ; wrong-gist (entrée bornée d'un autre document du même split) 36/36 « inconnu », code cible absent 36/36, un autre code présent 36/36 (max 865 jetons, moyenne 563,8) ; `refuser` 36/36 « inconnu », nom absent du contexte 36/36 ; `partage_entrees_bornes=0`, `codes_test_dans_train_entrees=0`, `gist_present=144/144`, `phrase_fait_presente=144/144`, `citation_coherente=108/108`, `entree_plus_courte_que_document=144/144`.
- **Ce qui pourrait le rendre faux** : le décompte de jetons est un proxy déterministe (mots/ponctuation, blocs de 4 caractères), pas le tokenizer Qwen de R21 (ratio ~1,2× sur le document entier : ~5 500 jetons réels pour 4 534 estimés) — une entrée estimée à 877 pourrait donc dépasser 900 jetons réels ; les documents sont synthétiques et le gist/région est construit par positions connues (tâche résoluble par appariement de surface) ; la région compagnonne unique ne teste pas la lecture multi-sections ; n=6 documents de test (petit N) ; le partage disjoint des paragraphes ne garantit pas l'absence de style commun.
- **Limites** : aucun entraînement ni évaluation de modèle (étape 1b seulement) ; pas de tokenizer réel exécuté (proxy seul, CPU sans `transformers`/`tiktoken`) ; pas de format chat templatisé ; non testé sur GPU.
- **Prochaine action** : entraîner le SFT sur `work/r31-jeux-bornes/train.jsonl`, sélectionner sur `val.jsonl`, évaluer sur `test.jsonl` + `controles_negatifs.jsonl`, et comparer à la variante R31 document entier à budget de jetons comparable.

## Détail mesuré

| grandeur | valeur |
|---|---:|
| documents train / val / test | 24 / 6 / 6 |
| exemples par tâche (total) | repondre 36, resumer 36, extraire 36, refuser 36 |
| exemples par split | train 96, val 24, test 24 |
| jetons estimés exemples : min / médiane / moyenne / max | 332 / 535 / 569,2 / 877 |
| jetons estimés par tâche (max) | repondre 865, resumer 877, extraire 875, refuser 865 |
| jetons estimés par split (moyenne / max) | train 549,6 / 861, val 604,3 / 877, test 612,7 / 789 |
| jetons document entier R31 (moyenne / max) | 4 533,8 / 7 390 |
| réduction moyenne vs document entier | 87,44 % (×7,97) |
| contrôles négatifs : closed-book / wrong-gist (jetons max) | 17 / 865 |
| doublons (lignes, couples doc×tâche, codes de fait) | 0 / 0 / 0 |
| partages documents / `source_hash` / paragraphes sources / gists / entrées bornées | 0 / 0 / 0 / 0 / 0 |
| codes de test dans les entrées train | 0 |
| closed-book : code cible dans l'entrée / codes dans l'entrée / sortie « inconnu » | 0 / 0 / 36 |
| wrong-gist : code cible dans l'entrée / un autre code présent / sortie « inconnu » | 0 / 36 / 36 |
| refuser : nom absent du contexte / sortie « inconnu » | 0 / 36 |
| gist présent / phrase du fait présente / citation cohérente (hors refus) | 144 / 144 / 108 |
| entrée bornée strictement plus courte que le document | 144 / 144 |
| champs hors `entree` identiques à R31 / instructions identiques / sorties identiques | 144 / 144 / 144 |

## Critères pré-enregistrés (gelés avant exécution)

- Constante `CRITERES_PRE_ENREGISTRES` dans `tools/r31_jeux_bornes.py`, SHA-256
  `0b1a00472dadddc495915874ac0edccb55170d590cecbea99f7cce0d1eecc43b`, recopiée dans le JSON
  (`stats.criteres.pre_enregistres`, `sha256`, `pre_enregistres_utilises=True`).
- Seuils : budget max 900 jetons (exemples **et** contrôles négatifs), moyenne exemples ≤ 650,
  réduction moyenne vs document ≥ 80 %, 36 documents (6/6 en val/test), 144 exemples
  (36 par tâche), 72 négatifs (36 + 36), 0 partage / 0 fuite / 0 doublon, closed-book et
  wrong-gist impossibles par construction, refus 36/36, citation 144 présentes / 108 cohérentes,
  gist 144/144, entrée plus courte que le document 144/144, identité R31 des documents/splits,
  des champs hors entrée et des instructions 144/144.
- Verdict : **24/24 OK** (`stats.criteres.ok`). Note d'exécution : un premier lancement a échoué
  21/24 sur deux bugs d'implémentation de l'outil (question dupliquée dans l'entrée ; comptage
  citation/refus), corrigés **sans modifier aucune valeur ni aucun seuil** des critères ; le
  critère « nom absent » du refus porte sur le contexte documentaire, la question du refus
  nommant l'entité absente par construction (même sémantique que `nom_absent_dans_document` de R31).

## Fichiers

- Outil : `tools/r31_jeux_bornes.py` (réutilise par import `tools/r31_jeux.py` sans le modifier).
- Test : `tools/tests/test_r31_jeux_bornes.py` (structure, budget, contrôles négatifs, refus,
  identité R31, déterminisme, CLI, JSON strict, intégrité des livrables).
- Jeux : `work/r31-jeux-bornes/train.jsonl` (96), `val.jsonl` (24), `test.jsonl` (24),
  `controles_negatifs.jsonl` (72).
- Stats : `reports/r31-jeux-bornes.json` (schéma `drave.r31-jeux-bornes`, v1, JSON strict).
- Commandes : `python3 tools/r31_jeux_bornes.py --documents 36 --val 6 --test 6 --date 2026-12-18` ;
  `python3 -m unittest tools.tests.test_r31_jeux_bornes -v`.
