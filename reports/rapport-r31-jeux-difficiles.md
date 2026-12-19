# Rapport — variante difficile des jeux R31 bornés (reprise bornée)
- Chiffre : baseline classique **6/24 (0,25)** d'exactitude sur `test.jsonl` difficile, contre **24/24 (1,0)** sur `work/r31-jeux-bornes/test.jsonl` ; par tâche : repondre 0/6, resumer 0/6, extraire 0/6, refuser 6/6.
- Mesure : `python3 tools/r31_baseline.py --test work/r31-jeux-difficiles/test.jsonl --controles work/r31-jeux-difficiles/controles_negatifs.jsonl --json reports/r31-jeux-difficiles.json --work work/r31-jeux-difficiles/baseline --date 2026-12-18` → exactitude 6/24, format 24/24, citation 6/24 ; sortie 1 attendue (`criteres_ok=false`, ablations à 6/24, delta 0).
- Dispositif : `tools/r31_jeux_difficiles.py` lit en streaming les 4 JSONL source et écrit `work/r31-jeux-difficiles/{train,val,test,controles_negatifs}.jsonl` selon le pré-enregistrement `work/r31-jeux-difficiles/preregistrement.md` ; sans nommer la maison dans les questions/instructions non-refus (section `N` ou pronom « elle » avec antécédent), ajout d'un distracteur de code dans la première section, formats de code variés dans les distracteurs ; réponse, citation et partition par document conservées.
- Contrôle négatif : **72/72 « inconnu » et 0 code émis** (closed_book 36/36, wrong_gist 36/36) malgré paraphrase et distracteur ; les maisons demandées restent absentes du contexte wrong_gist, la question de contrôle garde la maison absente afin de préserver le refus.
- Ce qui pourrait le rendre faux : (1) la baisse mesure surtout l'extracteur regex `maison X` du baseline, pas la compréhension ; (2) la phrase du fait cible reste verbatim (span exact d'`extraire` et réponse/citation conservés), seuls question/instruction et distracteurs changent ; (3) l'antécédent « « elle » désigne la maison X » est inséré dans la même section, ce qui aide un lecteur sémantique ; (4) `refuser` reste 6/6 uniquement parce que le baseline renvoie « inconnu » dès que l'instruction contient « inconnu » ; (5) distracteur d'objet différent (clé, coffret, billet), donc peu ambigu ; (6) 6 documents seulement dans le test.
- Limites : aucun modèle sémantique ni LLM mesuré ; pas de test de format de code sur la phrase cible ; pas de contrôle humain ; `criteres_ok=false` est attendu (les ablations ne peuvent plus baisser sous 6/24).
- Pré-enregistrement : `work/r31-jeux-difficiles/preregistrement.md`, écrit avant génération ; aucun fichier existant modifié, aucun commit.
- Validation : `python3 -m pytest tools/tests/test_r31_jeux_difficiles.py -q` → 3 passed en 0,34 s ; invariants 216 lignes, 216 ids uniques, 0 doublon d'exemple, 0 chevauchement train/val/test, JSON strict.
- Fichiers : `tools/r31_jeux_difficiles.py`, `tools/tests/test_r31_jeux_difficiles.py`, `reports/rapport-r31-jeux-difficiles.md`, `reports/r31-jeux-difficiles.json`, `work/r31-jeux-difficiles/`.

## Détail des transformations appliquées

- Style par document (`doc_num = int(doc_id[3:])`) : pair → pronom « elle » avec antécédent
  `Dans ce passage, « elle » désigne la maison H.` dans la première section ; impair → renvoi à
  `section N` (`N = section_fait`).
- Contexte : ajout à la fin de la première section d'une phrase distractrice à code varié
  (`ZZ-100`, `zz 107`, `ZZ114`, `zz-121` selon `doc_num % 4`), maisons synthétiques `Ombrel`,
  `Riveline`, `Sylvane` absentes du corpus ; `gist` reçoit la même addition.
- Questions/instructions non-refus : suppression de `maison X` et du mot `maison`, conservation des
  marqueurs de mode (`termine ta réponse par`, `Résume le document`, `extrais le span exact`).
- `refuser` et contrôles : maison absente nommée conservée dans la question (paraphrase seulement),
  pour que `inconnu`/`aucune` restent la bonne réponse ; les contrôles `wrong_gist` reçoivent le
  distracteur, `closed_book` reste sans contexte.
- Invariants : `sortie`, `citation`, `code_attendu`, `split`, `doc_id` identiques à la source ;
  phrase du fait cible et span `extraire` présents verbatim ; 0 doublon `(instruction, question,
  entree, sortie)` ; effectifs 96/24/24/72.

## Lecture et suite

- Le score résiduel 6/24 est entièrement dû aux 6 exemples `refuser` (6/24), qui ne testent pas la
  résolution de la maison cible dans le contexte ; l'exactitude sur les 18 exemples non-refus est 0/18.
- Les contrôles négatifs restent valides à 72/72 et n'émettent aucun code, ce qui montre que la
  variante difficile n'a pas rendu les contrôles positifs ni fuité de code cible.
- Prochaine action : mesurer un lecteur sémantique ou un baseline qui résout la section/le pronom
  dans le contexte, puis envisager des variantes de format de code sur la phrase cible pour
  `repondre`/`resumer` (en adaptant le span attendu d'`extraire`).

## Diff d'état proposé pour `docs/pilotage/en-cours.md` (≤ 60 mots)

Variante difficile R31 créée (`work/r31-jeux-difficiles/`, pré-enregistrement, outil et test verts) :
baseline classique 24/24 → 6/24 sur le test (0/18 hors refuser), contrôles 72/72 inconnu, 0 code émis.
Aucun fichier source modifié, aucun commit. Prochaine action : mesurer un lecteur sémantique ou un
baseline résolvant section/pronom.
