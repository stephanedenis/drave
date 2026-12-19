# Rapport — variante R31 courte (gist seul, prompt ≤ 1 024 octets)

- **Verdict données : VALIDE** — 37/37 critères de validité pré-enregistrés (`donnees_ok=true`, `controle_negatif_baseline_ok=true`), 216/216 prompts SFT ≤ 1 024 octets, aucun résultat modèle/SFT mesuré.
- **Chiffre (budget) :** prompts complets `Q: <instruction>\n<entree>\nR:` max **1 022 octets**, moyenne **616,5**, médiane 604,5, min 328 ; entrées seules max **872**, moyenne **407,5** ; 15/216 lignes tronquées (24 phrases optionnelles retirées, 0 obligatoire), dont train 7/96, val 0/24, test 4/24, contrôles 4/72 ; sources max 3 310 octets, moyenne 1 852,1.
- **Mesure (baseline classique) :** `python3 tools/r31_baseline.py --test work/r31-jeux-courts/test.jsonl --controles work/r31-jeux-courts/controles_negatifs.jsonl --json work/r31-jeux-courts/baseline/baseline.json --work work/r31-jeux-courts/baseline --date 2026-12-18` → test **6/24** (repondre 0/6, resumer 0/6, extraire 0/6, refuser 6/6), format 24/24, citation 6/24 ; contrôles **72/72 `inconnu`**, 0 code émis, 0 code cible ; ablations 6/24 (delta 0), `criteres_ok=false` attendu (code retour 1).
- **Dispositif :** `tools/r31_jeux_courts.py` réutilise par import `tools/r31_jeux.py`, `tools/r31_jeux_bornes.py`, `tools/r31_jeux_difficiles.py` (inchangés) ; lit `work/r31-jeux-difficiles/*.jsonl` en lecture seule ; mêmes 36 documents/splits (24/6/6 ; 96/24/24 exemples ; 72 contrôles) et mêmes 4 instructions/réponses/citations/sections ; `entree` = gist seul (phrase du fait ± 1 phrase, sans région compagnonne) + question d'origine ; pré-enregistrement `work/r31-jeux-courts/preregistrement.md` (marqueur `R31-COURTS-PREREG-V1`) écrit avant génération (`mtime` antérieur aux JSONL et au JSON).
- **Contrôle négatif :** 72/72 contrôles renvoient `inconnu` avec 0 code émis et 0 code cible émis (closed_book 36/36, wrong_gist 36/36) ; code cible absent des entrées 36/36 + 36/36 ; wrong_gist contient un autre code 36/36 ; refuser 36/36 `inconnu` / citation `aucune` / maison absente absente du contexte 36/36 ; fuite 0 et doublons 0.
- **Ce qui pourrait le rendre faux :** (1) le gist seul supprime la région compagnonne : pour 15/216 lignes, la troncature retire aussi les phrases ± 1 autour du fait (seuls fait, distracteur et antécédent éventuel restent), ce qui change la difficulté par rapport à « phrase ± 1 » complet ; (2) le baseline classique reste à 6/24 uniquement parce que les questions non-refus ne nomment pas la maison et parce que `refuser` renvoie `inconnu` par mode, pas par compréhension ; (3) 6 documents de test seulement, un seul extracteur déterministe, aucun SFT/LLM ni humain mesuré ; (4) espaces/ponctuation reconstruits par `rb.phrases` (identiques à la source, vérifié sur 216 lignes) ; (5) convention nommée : l'en-tête `Section N.` du fait est conservé pour la citation et la maison absente reste dans la question seule (pas de convention « section 2 » nécessaire).

## 1. Statut, pré-enregistrement et fichiers

- **Statut** : données générées et validées, pré-enregistrement respecté (`pre_enregistrement_respecte=true`) ; **aucun commit**, aucun fichier existant modifié, `en-cours`/`roadmap`/`AGENTS`/`journal` non touchés.
- **Pré-enregistrement** : `work/r31-jeux-courts/preregistrement.md`, marqueur `R31-COURTS-PREREG-V1`, SHA-256 `8382973281e2c4e4e3faa57c7556b86e115a19f823adb7484b05147f606b33b1` (empreinte enregistrée dans `reports/r31-jeux-courts.json`), critères gelés avant génération.
- **Fichiers créés** : `tools/r31_jeux_courts.py`, `tools/tests/test_r31_jeux_courts.py`, `reports/rapport-r31-jeux-courts.md`, `reports/r31-jeux-courts.json`, `work/r31-jeux-courts/{preregistrement.md,train.jsonl,val.jsonl,test.jsonl,controles_negatifs.jsonl}` et `work/r31-jeux-courts/baseline/{baseline.json,predictions_test.jsonl,predictions_controles_negatifs.jsonl,predictions_ablations.jsonl}`.
- **JSON strict** : `reports/r31-jeux-courts.json` (schéma `drave.r31-jeux-courts`, version 1), relu avec `parse_constant` rejetant NaN/Infinity ; contient `meta`, `stats` (dont `octets`, `conservation`, `criteres`), `baseline` (données complètes du baseline classique), `verdict`, `fichiers`.

## 2. Dispositif et conventions nommées

- **Source unique** : `work/r31-jeux-difficiles/{train,val,test,controles_negatifs}.jsonl` (lecture seule ; 216 lignes). Les documents/splits sont revérifiés contre `r31_jeux.generer()` (`identiques_source=true`, 36 documents : train 24, val 6, test 6).
- **Transformation** : pour chaque ligne hors `closed_book`, le premier bloc `Section N.` de l'entrée source (qui contient le gist) est conservé ; la région compagnonne et toute section suivante sont supprimées. `entree = "Gist :\n\nSection N. " + gist_court + "\n\nQuestion : " + question`. `closed_book` reste `Question : ...` sans `Gist :`.
- **Phrases** : `r31_jeux_bornes.phrases()` découpe le gist source ; sont obligatoires la phrase du fait (regex), le distracteur `r31_jeux_difficiles.phrase_distractrice(doc_num(doc_id))` et l'antécédent `Dans ce passage, « elle » désigne la maison H.` s'il existe (72 lignes source, 72 conservées). Les autres phrases (contexte ± 1) sont optionnelles et retirées une par une, à frontière de phrase, de la plus éloignée de la phrase du fait, tant que le prompt complet dépasse 1 024 octets. Les phrases obligatoires seules tiennent toujours ; aucun dépassement silencieux possible : si elles dépassaient le budget, la génération échouerait nommément.
- **Conservation** : 216/216 lignes identiques à la source hors `entree`/`gist` ; `instruction`, `question`, `sortie`, `citation`, `section_fait`, `id`, `tache`, `split`, `doc_id`, `source_hash`, `code_attendu`, `controle_negatif`, `code_cible`, `gist_doc_id`, `gist_source_hash` conservés à l'identique (216/216). `gist` = premier bloc de `entree` (180/180 lignes avec gist). Phrase du fait présente 180/180, distracteur 180/180, antécédent 72/72.
- **Citations / refus** : `citation_coherente_section_fait` 108/108 exemples non-refus (en-tête `Section N.` conservé) ; `extraire` span exact dans l'entrée 36/36 ; `refuser` 36/36 `inconnu`, citation `aucune`, maison absente absente du contexte 36/36. Aucune convention supplémentaire n'a été nécessaire (pas de « section 2 du fait »).
- **Contrôles** : `closed_book` 36/36 inchangés sans gist, 0 code dans l'entrée, code cible absent 36/36 ; `wrong_gist` 36/36 avec gist court d'un autre document, code cible absent 36/36, un autre code présent 36/36.
- **Réutilisation par import** : `r31_jeux.py` (constantes, `mesurer`), `r31_jeux_bornes.py` (`phrases`), `r31_jeux_difficiles.py` (`NOMS`, `doc_num`, `phrase_distractrice`, `extraire_maison_question`) ; `tools/r31_baseline.py` appelé en subprocess paramétré, non modifié.

## 3. Mesures d'octets (prompt SFT complet)

Définition : `len(("Q: " + instruction + "\n" + entree + "\nR:").encode("utf-8"))`.

| Fichier | n | min | max | moyenne | médiane |
|---|---:|---:|---:|---:|---:|
| train | 96 | 336 | **1 022** | 671,5 | 623,5 |
| val | 24 | 549 | 842 | 675,0 | 678,5 |
| test | 24 | 423 | **1 016** | 644,9 | 607,0 |
| controles_negatifs | 72 | 328 | 983 | 514,4 | 395,0 |
| **Tous prompts** | **216** | **328** | **1 022** | **616,5** | **604,5** |

- **Entrées seules** : max 872, moyenne 407,5, médiane 409,0 ; 216/216 ≤ 1 024.
- **Par tâche (prompts)** : repondre max 1 022 / moy 726,6 ; resumer max 984 / moy 678,9 ; extraire max 990 / moy 637,9 ; refuser max 1 016 / moy 627,1. **Contrôles** : closed_book max 336 / moy 331,9 ; wrong_gist max 983 / moy 696,8.
- **Troncatures** : 15 lignes (train 7, test 4, contrôles 4), 24 phrases optionnelles retirées au total ; ids listés dans `reports/r31-jeux-courts.json` (`stats.octets.troncatures.ids`). Aucune phrase obligatoire retirée.

## 4. Résultat du baseline classique et validité

- **Commande** : `python3 tools/r31_baseline.py --test work/r31-jeux-courts/test.jsonl --controles work/r31-jeux-courts/controles_negatifs.jsonl --json work/r31-jeux-courts/baseline/baseline.json --work work/r31-jeux-courts/baseline --date 2026-12-18` (code retour **1** attendu car `criteres_ok=false`).
- **Test** : exactitude **6/24 (0,25)**, contenu 6/24, format 24/24, citation 6/24 ; par tâche : repondre 0/6, resumer 0/6, extraire 0/6, refuser 6/6 ; 24/24 sorties `inconnu`, 0 code émis.
- **Contrôles négatifs** : **72/72 `inconnu`**, citation 72/72, format 72/72, 0 code émis, 0 code cible émis ; closed_book 36/36, wrong_gist 36/36.
- **Ablations** : entrée fermée 6/24 (delta 0), entrée mélangée 6/24 (delta 0) → `criteres_ok=false` **attendu** par pré-enregistrement (comme `work/r31-jeux-difficiles/`), pas un échec des données.
- **Critères de validité** : **37/37** (`stats.criteres.ok`), `stats.criteres.tous_ok=true` ; fuites 0 (`documents_partages`, `source_hash_partages`, `paragraphes_sources_partages`, `gists_partages`, `partage_entrees_courtes`, `partage_gists_courts`, codes test/val/train = 0) ; doublons 0 (`lignes_identiques`, `couples_doc_tache`, `codes_fait`, `ids_dupliques`, `signatures_dupliquees` = 0).
- **Validation** : `python3 -m pytest tools/tests/test_r31_jeux_courts.py -q` → **4 passed en 0,66 s** (CPU) ; le test vérifie aussi le refus sans pré-enregistrement, les invariants, le budget, le baseline via `r31_baseline.evaluer_exemples`, et le JSON strict du workspace.

## 5. Limites, ce qui pourrait être faux, prochaine action

- **Limites** : aucun SFT/LLM ni GPU exécuté ; aucun résultat de modèle revendiqué ; baseline déterministe uniquement ; 6 documents de test ; un seul seed/corpus ; pas d'évaluation humaine ; la mesure porte sur des octets UTF-8 (format SFT natif), pas sur des jetons d'un tokenizer externe ; les 15 lignes tronquées réduisent le contexte à des degrés variables (seuls fait/distracteur/antécédent garantis).
- **Ce qui pourrait rendre faux** : le gist seul peut rendre certaines tâches plus faciles (contexte réduit) ou différentes des difficultés ; l'antécédent explicite nomme la maison cible dans le gist des documents pairs ; le baseline 6/24 ne mesure pas la compréhension ; `criteres_ok=false` est un attendu de conception, pas une preuve de qualité ; une future évaluation SFT devra fixer ses propres critères avant run.
- **Prochaine action** : décider d'un SFT court (même dispositif, budget 1 024 octets, 216 prompts) ou d'un diagnostic préalable des sorties/format ; ne pas modifier les critères a posteriori ; ne pas toucher aux données difficiles d'origine.

## Diff d'état proposé pour `docs/pilotage/en-cours.md` (≤ 60 mots)

Variante R31 courte créée (`work/r31-jeux-courts/`, gist seul ≤ 1 024 octets, 216/216 prompts, 37/37 critères) : baseline test 6/24, contrôles 72/72 inconnu, 0 code émis ; outil et test verts (4 passed), pré-enregistrement respecté. Aucun fichier source modifié, aucun commit. Prochaine action : décider SFT court ou diagnostic.
