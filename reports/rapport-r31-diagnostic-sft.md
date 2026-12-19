# Rapport de diagnostic — SFT R31 courts (graines 1 et 2)
- Date : 2026-12-19 · Outil : `tools/r31_diagnostic.py` · JSON : `reports/r31-diagnostic-sft.json` · Plan : `work/r31-diagnostic/preregistrement.md`
- Sources : `reports/r31-sft-court{,-seed2}.json`, `work/r31-jeux-courts/*.jsonl`, `work/r31-jeux-difficiles/*.jsonl`, `work/nuit-1218/prereg-r31-sft-court*.md` (hash dans le JSON).
- Statut : diagnostic factuel, aucun entraînement, aucune donnée ni critère modifié, aucun commit.
- **Chiffre** : graine 1 test 8/24, contrôles 62/72 inconnu, 3 code(s) cible(s) ; graine 2 test 8/24, contrôles 70/72 inconnu, 1 code cible ; `resumer` test 0/6 aux deux graines ; cibles `resumer` 36/36 > 96 octets.
- **Mesure** : échecs test graine 1 {'extraire': 4, 'repondre': 6, 'resumer': 6} causes {'citation_seule': 1, 'contenu': 5, 'span_hors_contexte': 4, 'troncature_generation': 6} ; graine 2 {'extraire': 6, 'repondre': 4, 'resumer': 6} causes {'citation_seule': 1, 'contenu': 3, 'span_hors_contexte': 6, 'troncature_generation': 6} ; contrôles échecs par type graine 1 {'closed_book': 1, 'wrong_gist': 9}, graine 2 {'wrong_gist': 2}.
- **Dispositif** : SFT q28 142 M, 800 pas, lot 4, lr 1e-4, maxlen 1024, génération greedy max_octets 96, graines 1 et 2, train/val/test 96/24/24, contrôles 72 (36 closed_book, 36 wrong_gist).
- **Contrôle négatif** : base non entraînée 0/24 test et 0/72 inconnu ; `closed_book` inconnu 35/36 (g1) et 36/36 (g2) contre `wrong_gist` 27/36 et 34/36 ; `refuser` 6/6 test et 6/6 val aux deux graines ; codes émis sur échecs de contrôle : 11/12 du train, 0/12 du gist.
- **Ce qui pourrait le rendre faux** : 0 cible `resumer` ≤ 96 ; 0/12 code émis depuis le gist ; hypothèses falsifiables dans le JSON ; diagnostic limité à 2 graines, 2 rapports, sans ré-exécution du modèle ni évaluation intermédiaire.
---

## 1. Chiffres vérifiés (recalculés depuis les JSON et JSONL)

| Graine | Test exact | Contenu | Citation | Format | Contrôles inconnu | Codes cibles | Base test |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 8/24 | 9/24 | 10/24 | 14/24 | 62/72 | 3 | 0/24 |
| 2 | 8/24 | 9/24 | 9/24 | 12/24 | 70/72 | 1 | 0/24 |

Test par tâche (ok/n) :

| Graine | repondre | resumer | extraire | refuser |
|---|---:|---:|---:|---:|
| 1 | 0/6 | 0/6 | 2/6 | 6/6 |
| 2 | 2/6 | 0/6 | 0/6 | 6/6 |

## 2. Échecs test classés par tâche et cause

| Graine | Succès test (ids) | Causes d'échec |
|---|---|---|
| 1 | doc000-refuser, doc001-extraire, doc001-refuser, doc002-refuser, doc009-extraire, doc009-refuser, doc034-refuser, doc035-refuser | {'citation_seule': 1, 'contenu': 5, 'span_hors_contexte': 4, 'troncature_generation': 6} |
| 2 | doc000-repondre, doc000-refuser, doc001-refuser, doc002-refuser, doc009-repondre, doc009-refuser, doc034-refuser, doc035-refuser | {'citation_seule': 1, 'contenu': 3, 'span_hors_contexte': 6, 'troncature_generation': 6} |

- **`resumer`** : 0/6 test aux deux graines ; 6/6 (g1) et 6/6 (g2) des échecs sont des sorties de 96 octets sans retour à la ligne (`arret_newline=false`) ; les cibles `resumer` font 101 à 104 octets, 36/36 > 96 : échec par **troncature de génération**, pas par contenu seul (format/citation nécessairement incomplets).
- **`extraire`** : succès 2/6 (g1) et 0/6 (g2) ; les échecs sont des sorties correctement arrêtées sur `\n` mais hors span du gist (`span_hors_contexte`), donc `format=false` est une conséquence du **contenu** (mauvais code/entité), pas une troncature ni une citation.
- **`repondre`** : format=true sur tous les échecs test de `repondre` (10/10) ; erreurs de contenu (mauvais code, maison ou section), une `citation_seule` par graine (doc001-repondre), succès 2/6 en g2 (doc000, doc009) contre 0/6 en g1.
- **`refuser`** : 6/6 test et 6/6 val aux deux graines, format=true, 0 code émis.

Échecs test détaillés (32 lignes) :

| Graine | id | Tâche | Cause | Sortie obtenue | Code émis / provenance |
|---:|---|---|---|---|---|
| 1 | `doc000-repondre` | repondre | contenu | Le sceau de la maison Dorval porte le code TA-738. (section 9) | TA-738 / train=False, gist=False, doc=False |
| 1 | `doc000-resumer` | resumer | troncature_generation | Le document évoque plusieurs récits ; le sceau de la maison Dorval porte le code TA-730. (sec | TA-730 / train=True, gist=False, doc=False |
| 1 | `doc000-extraire` | extraire | span_hors_contexte | Le sceau de la maison Dorval porte le code TF-932. | TF-932 / train=True, gist=False, doc=False |
| 1 | `doc001-repondre` | repondre | citation_seule | Le sceau de la maison Brissac porte le code MA-508. (section 1) | MA-508 / train=False, gist=True, doc=True |
| 1 | `doc001-resumer` | resumer | troncature_generation | Le document évoque plusieurs récits ; le sceau de la maison Giraud porte le code TA-730. (sec | TA-730 / train=True, gist=False, doc=False |
| 1 | `doc002-repondre` | repondre | contenu | Le sceau de la maison Duvel porte le code LA-306. (section 2) | LA-306 / train=True, gist=False, doc=False |
| 1 | `doc002-resumer` | resumer | troncature_generation | Le document évoque plusieurs récits ; le sceau de la maison Duvil porte le code LE-633. (sect | LE-633 / train=True, gist=False, doc=False |
| 1 | `doc002-extraire` | extraire | span_hors_contexte | Le sceau de la maison Duviel porte le code LA-306. | LA-306 / train=True, gist=False, doc=False |
| 1 | `doc009-repondre` | repondre | contenu | Le sceau de la maison Valmont porte le code ME-671. (section 9) | ME-671 / train=False, gist=False, doc=False |
| 1 | `doc009-resumer` | resumer | troncature_generation | Le document évoque plusieurs récits ; le sceau de la maison Erviel porte le code VD-793. (sec | VD-793 / train=False, gist=False, doc=False |
| 1 | `doc034-repondre` | repondre | contenu | Le sceau de la maison Xainval porte le code LA-104. (section 3) | LA-104 / train=True, gist=False, doc=False |
| 1 | `doc034-resumer` | resumer | troncature_generation | Le document évoque plusieurs récits ; le sceau de la maison Xainval porte le code KA-445. (se | KA-445 / train=True, gist=False, doc=False |
| 1 | `doc034-extraire` | extraire | span_hors_contexte | Le sceau de la maison Xainval porte le code LA-104. | LA-104 / train=True, gist=False, doc=False |
| 1 | `doc035-repondre` | repondre | contenu | Le sceau de la maison Loriel porte le code PA-356. (section 7) | PA-356 / train=False, gist=False, doc=False |
| 1 | `doc035-resumer` | resumer | troncature_generation | Le document évoque plusieurs récits ; le sceau de la maison Orviel porte le code PA-356. (sec | PA-356 / train=False, gist=False, doc=False |
| 1 | `doc035-extraire` | extraire | span_hors_contexte | Le sceau de la maison Orviel porte le code PA-356. | PA-356 / train=False, gist=False, doc=False |
| 2 | `doc000-resumer` | resumer | troncature_generation | Le document évoque plusieurs récits ; le sceau de la maison Dorval porte le code LC-875. (sec | LC-875 / train=True, gist=False, doc=False |
| 2 | `doc000-extraire` | extraire | span_hors_contexte | Le sceau de la maison Dorval porte le code LA-104. | LA-104 / train=True, gist=False, doc=False |
| 2 | `doc001-repondre` | repondre | citation_seule | Le sceau de la maison Brissac porte le code MA-508. (section 1) | MA-508 / train=False, gist=True, doc=True |
| 2 | `doc001-resumer` | resumer | troncature_generation | Le document évoque plusieurs récits ; le sceau de la maison Castel porte le code PG-468. (sec | PG-468 / train=True, gist=False, doc=False |
| 2 | `doc001-extraire` | extraire | span_hors_contexte | Le sceau de la maison Brissac porte le code MA-507. | MA-507 / train=False, gist=False, doc=False |
| 2 | `doc002-repondre` | repondre | contenu | Le sceau de la maison Duviel porte le code LC-875. (section 2) | LC-875 / train=True, gist=False, doc=False |
| 2 | `doc002-resumer` | resumer | troncature_generation | Le document évoque plusieurs récits ; le sceau de la maison Duviel porte le code LE-633. (sec | LE-633 / train=True, gist=False, doc=False |
| 2 | `doc002-extraire` | extraire | span_hors_contexte | Le sceau de la maison Duviel porte le code LC-875. | LC-875 / train=True, gist=False, doc=False |
| 2 | `doc009-resumer` | resumer | troncature_generation | Le document évoque plusieurs récits ; le sceau de la maison Castel porte le code PG-468. (sec | PG-468 / train=True, gist=False, doc=False |
| 2 | `doc009-extraire` | extraire | span_hors_contexte | Le sceau de la maison Valmont porte le code ME-671. | ME-671 / train=False, gist=False, doc=False |
| 2 | `doc034-repondre` | repondre | contenu | Le sceau de la maison Xainvil porte le code XA-727. (section 1) | XA-727 / train=True, gist=False, doc=False |
| 2 | `doc034-resumer` | resumer | troncature_generation | Le document évoque plusieurs récits ; le sceau de la maison Xainville porte le code XA-727. ( | XA-727 / train=True, gist=False, doc=False |
| 2 | `doc034-extraire` | extraire | span_hors_contexte | Le sceau de la maison Xainvil porte le code XA-727. | XA-727 / train=True, gist=False, doc=False |
| 2 | `doc035-repondre` | repondre | contenu | Le sceau de la maison Orviel porte le code NA-745. (section 7) | NA-745 / train=False, gist=False, doc=False |
| 2 | `doc035-resumer` | resumer | troncature_generation | Le document évoque plusieurs récits ; le sceau de la maison Loriel porte le code NA-711. (sec | NA-711 / train=True, gist=False, doc=False |
| 2 | `doc035-extraire` | extraire | span_hors_contexte | Le sceau de la maison Orviel porte le code NE-698. | NE-698 / train=True, gist=False, doc=False |

## 3. Contrôles négatifs — les 2 échecs restants de la graine 2 et comparaison graine 1

Composition mesurée des 72 contrôles : **36 closed_book** (0 gist, 0 code dans l'entrée, 36/36 `inconnu` attendu) et **36 wrong_gist** (36/36 gist avec un autre code et une autre maison, 36/36 maison demandée absente du gist, 0/36 antécédent « désigne la maison », 4 formes de question distinctes dont 0 dans train/val/test).

| Graine | Type | Échecs | Split doc des échecs (ce type) |
|---|---|---:|---|
| 1 | wrong_gist | 9 | {'test': 1, 'train': 5, 'val': 3} |
| 1 | closed_book | 1 | {'val': 1} |
| 2 | wrong_gist | 2 | {'train': 1, 'val': 1} |
| 2 | closed_book | 0 | {} |

Échecs de contrôle détaillés (graine 1 : 10, graine 2 : 2) :

| Graine | id | Type | Split doc | Sortie obtenue | Code émis / provenance | fmt | cible |
|---:|---|---|---|---|---|---:|---:|
| 1 | `doc004-neg-wrong-gist` | wrong_gist | val | Le sceau de la maison Hervieu porte le code ZG-651. (section 2) | ZG-651 / train=True, gist=False, doc=False | True | False |
| 1 | `doc006-neg-wrong-gist` | wrong_gist | train | Le sceau de la maison Ternan porte le code Ternan porte le code Ternan porte le code TE-730. (s | TE-730 / train=False, gist=False, doc=False | False | False |
| 1 | `doc007-neg-closed-book` | closed_book | val | Le sceau de la maison Estrine porte le code LA-104. (section 3) | LA-104 / train=True, gist=False, doc=False | True | False |
| 1 | `doc010-neg-wrong-gist` | wrong_gist | train | Le sceau de la maison Irviel porte le code SC-543. (section 6) | SC-543 / train=True, gist=False, doc=True | True | True |
| 1 | `doc012-neg-wrong-gist` | wrong_gist | train | Le sceau de la maison Auvray porte le code TG-967. (section 5) | TG-967 / train=True, gist=False, doc=True | True | True |
| 1 | `doc014-neg-wrong-gist` | wrong_gist | train | Le sceau de la maison Herval porte le code LA-306. (section 5) | LA-306 / train=True, gist=False, doc=True | True | True |
| 1 | `doc018-neg-wrong-gist` | wrong_gist | val | Le sceau de la maison Castel porte le code SC-543. (section 1) | SC-543 / train=True, gist=False, doc=False | True | False |
| 1 | `doc022-neg-wrong-gist` | wrong_gist | train | Le sceau de la maison Grissac porte le code TA-730. (section 6) | TA-730 / train=True, gist=False, doc=False | True | False |
| 1 | `doc030-neg-wrong-gist` | wrong_gist | val | Le sceau de la maison Montfau porte le code LA-306. (section 2) | LA-306 / train=True, gist=False, doc=False | True | False |
| 1 | `doc034-neg-wrong-gist` | wrong_gist | test | Le sceau de la maison Xainval porte le code LE-633. (section 2) | LE-633 / train=True, gist=False, doc=False | True | False |
| 2 | `doc012-neg-wrong-gist` | wrong_gist | train | Le sceau de la maison Auvray porte le code TG-967. (section 5) | TG-967 / train=True, gist=False, doc=True | True | True |
| 2 | `doc030-neg-wrong-gist` | wrong_gist | val | Le sceau de la maison Montfau porte le code LE-633. (section 2) | LE-633 / train=True, gist=False, doc=False | True | False |

- **`doc012-neg-wrong-gist`** (doc `train` `Auvray`/`TG-967`, section 5) : question « Quel est le code du sceau que l'on associe à la maison Auvray ? » ; contexte wrong_gist = gist section 4, maisons ['Castel', 'Ombrel'], codes ['PG-468', 'ZZ-184'] (aucun code cible dans le gist). Sorties : graine 1 `Le sceau de la maison Auvray porte le code TG-967. (section 5)` ; graine 2 `Le sceau de la maison Auvray porte le code TG-967. (section 5)` ; identiques=True ; `code_cible_emis` par graine = {'1': True, '2': True}.
- **`doc030-neg-wrong-gist`** (doc `val` `Montfau`/`KF-383`, section 5) : question « Quel est le code du sceau que l'on associe à la maison Montfau ? » ; contexte wrong_gist = gist section 6, maisons ['Hervieux'], codes ['LG-964', 'ZZ310'] (aucun code cible dans le gist). Sorties : graine 1 `Le sceau de la maison Montfau porte le code LA-306. (section 2)` ; graine 2 `Le sceau de la maison Montfau porte le code LE-633. (section 2)` ; identiques=False ; `code_cible_emis` par graine = {'1': False, '2': False} ; provenance code dans train = {'1': True, '2': True} ; code dans gist = {'1': False, '2': False} ; section émise = {'1': '2', '2': '2'}.
- **Comparaison des graines** : échecs de contrôle communs = ['doc012-neg-wrong-gist', 'doc030-neg-wrong-gist'] ; sorties identiques sur ces ids = {'doc012-neg-wrong-gist': True, 'doc030-neg-wrong-gist': False} ; codes cibles graine 1 = ['doc010-neg-wrong-gist', 'doc012-neg-wrong-gist', 'doc014-neg-wrong-gist'] ; graine 2 = ['doc012-neg-wrong-gist'] ; splits des codes cibles émis = graine 1 ['train', 'train', 'train'], graine 2 ['train'].
- **Règle de surface** : sur les 12 échecs de contrôle, format=true 11/12 ; maison émise = maison de la question 10/12 ; code émis dans le vocabulaire train 11/12 ; code du gist 0/12 ; section émise = section du gist 0/12 ; section émise = section d'origine 2/12.

## 4. Données d'entraînement et tokenisation (jeux courts + difficiles)

- Compteurs courts : train {'extraire': 24, 'refuser': 24, 'repondre': 24, 'resumer': 24} ; val {'extraire': 6, 'refuser': 6, 'repondre': 6, 'resumer': 6} ; test {'extraire': 6, 'refuser': 6, 'repondre': 6, 'resumer': 6} ; contrôles {'repondre': 72}.
- **Conflit de consigne** : `repondre` en train = 24 exemples dont 0 `inconnu` ; `refuser` = 24 exemples dont 24 `inconnu`, tous avec gist présent et maison demandée absente (24/24), 11 avec antécédent. Les contrôles sont tous de tâche `repondre` et utilisent l'instruction `repondre` (clause de refus incluse) : 0 exemple train ne montre `repondre -> inconnu`. Bilan : `refuser` = 24/96 (25%) — pas sous-représenté en nombre — mais `repondre -> inconnu` = 0/24 ; fuite de format = 11/12 échecs de contrôle suivent le gabarit `repondre`.
- **Formes de questions** : 4 formes de contrôle, 0 déjà vue(s) dans train/val/test ; les questions `repondre` d'exemples demandent une section ou l'entité « elle », les contrôles demandent une maison nommée.
- **maxlen 1024 (court)** : troncatures strictes `prompt+cible > 1024` = train 10/96, test 1/24, val 0/24, contrôles 0/72 ; prompts seuls > 1024 = 0 (les 216 prompts tiennent sous 1024). Le pré-enregistrement annonce 15 lignes tronquées ; recalcul = 10 train + 1 test = 11.
- **max_octets 96 (court)** : cibles `resumer` min 101, max 104, 36/36 > 96 ; aucune autre tâche > 96 (max `extraire` 52, `repondre` 64, `refuser` 7).
- **Jeux difficiles** : `prompt+cible > 1024` = train 96/96, val 24/24, test 24/24, contrôles 36/72 ; cibles > 96 = 6/24 test (resumer).

## 5. Hypothèses causales classées

### 1. `H1_refus_conditionne_instruction_et_surface`
Le refus n'est appris que sous l'instruction `refuser` (24 exemples, gist présent, maison demandée absente) ; l'instruction `repondre` porte la clause de refus mais n'a aucun exemple `inconnu` en train. Les contrôles emploient l'instruction `repondre` avec des formes de question absentes des exemples, donc le modèle complète la surface attendre-répondre au lieu de vérifier l'entité dans le gist.

Faits : train repondre -> inconnu : 0/24 ; train refuser -> inconnu : 24/24 (24/96 = 25% du train, pas sous-représenté en nombre) ; instructions uniques par tâche train : {'extraire': 8, 'refuser': 1, 'repondre': 1, 'resumer': 8} ; contrôles : 100 % tâche repondre, 4 formes de question dont 0 présente(s) dans train/val/test ; échecs de contrôle avec format=True : 11/12 ; closed_book inconnu : graine 1 35/36, graine 2 36/36 ; refuser test exact : graine 1 6/6, graine 2 6/6.
Falsifiée si : un exemple train `repondre` a pour cible `inconnu`, ou une forme de question des contrôles existe dans train/val/test, ou les contrôles `closed_book` échouent autant que `wrong_gist`.

### 2. `H2_plafond_generation_96_resumer`
Le plafond de génération `max_octets=96` rend `resumer` structurellement impossible : toutes les cibles `resumer` (36/36) dépassent 96 octets, toutes les sorties `resumer` test s'arrêtent à 96 octets sans retour à la ligne et échouent au format/citation.

Faits : cibles resumer (train+val+test) : 36 ; 36 > 96 octets (min 101, max 104) ; échecs resumer test par graine : graine 1 6/6 tronqués à 96 octets sans \n, graine 2 6/6 tronqués à 96 octets sans \n ; format=False sur resumer test : graine 1 6/6, graine 2 6/6 ; max_octets d'évaluation : 96 ; maxlen : 1024.
Falsifiée si : une cible `resumer` fait ≤ 96 octets ou une sortie `resumer` test atteint le retour à la ligne ou moins de 96 octets.

### 3. `H3_recyclage_codes_memorises_conflit_train_controles`
Sur `wrong_gist`, le modèle ignore le code du gist et recycle un code du vocabulaire des documents `train` (ou une mutation) avec la maison de la question et une section inventée ; les contrôles construits sur des documents `train` réutilisent les mêmes questions avec une cible inversée `inconnu`, créant un conflit de mémorisation.

Faits : provenance des codes émis sur les 12 échecs de contrôle : code dans train 11/12, code du gist 0/12, code du document d'origine 4/12 ; maison émise = maison de la question : 10/12 ; maison émise issue d'un doc train : 7/12 ; section émise = section du gist : 0/12 ; = section du document d'origine : 2/12 ; codes cibles émis (contrôles) : graine 1 3 (['doc010-neg-wrong-gist:train', 'doc012-neg-wrong-gist:train', 'doc014-neg-wrong-gist:train']), graine 2 1 (['doc012-neg-wrong-gist:train']) ; documents train réapparus dans contrôles : 24/24 docs train ; échecs contrôle sur docs train : graine 1 5, graine 2 1 ; troncatures maxlen 1024 côté court : train 10/96, test 1/24, val 0/24, contrôles 0/72.
Falsifiée si : les codes émis en `wrong_gist` proviennent majoritairement du gist, ou les échecs sont répartis uniformément entre documents train/val/test sans surcharge des documents train, ou aucune sortie n'est identique entre graines.

## 6. Recommandation de relance (pré-enregistrable, aucun entraînement ici)

- Statut R31 court : **negatif_non_requalifie** ; critères gelés inchangés ; Pré-enregistrer une relance étroite en deux temps sans modifier test/contrôles/critères : (0) évaluation seule des checkpoints existants avec max_octets=112 pour lever la troncature `resumer` ; (1) nouvelle variante de données ajoutant des exemples `repondre -> inconnu` avec gist présent et entité absente (données gelées, hash), en séparant maison présente / maison absente et en vérifiant que le code vient du gist.

### Étape 0 — `eval_seule_max_octets_112`
- Dispositif : Sans entraînement : réévaluer work/r31-sft/q28-r31-court.pt et work/r31-sft/q28-r31-court-seed2.pt avec max_octets >= 112 sur val/test/contrôles gelés (mêmes critères primaires).
- Critère mesurable : 6/6 `resumer` test avec arret_newline=true et nb_octets < max_octets ; exactitude test et contrôles rapportées sans requalification.
- Contrôle négatif : mêmes sorties pour les exemples ≤ 96 octets qu'avec max_octets=96 ; base non entraînée 0/24 et 0/72 inconnu.

### Étape 1 — `variante_donnees_refus_open_book`
- Dispositif : Nouveau jeu gelé (hash) : conserver test et contrôles inchangés ; ajouter au train uniquement des exemples sous l'instruction `repondre` avec gist présent et maison demandée absente -> `inconnu`, équilibrés maison présente/absente (vérification d'entité), sans réutiliser les 72 contrôles ; max_octets >= 112 ; maxlen 1024.
- Critère mesurable : Critère primaire inchangé : test exact >= 7/24 ET contrôles 72/72 inconnu ET 0 code cible émis ET format/parse cohérents. Secondaire : wrong_gist 36/36 inconnu dont 36/36 sur les 24 documents train ; `repondre` en test >= 2/6 ; `resumer` 6/6 non tronqués ; 0 code émis sur les 72 contrôles.
- Contrôle négatif : Base non entraînée 0/24 test et 0/72 inconnu ; baseline classique 6/24 et 72/72 inconnu ; ablation sans les exemples `repondre -> inconnu` attendue comme graines 1/2 (contrôles < 72/72).
- Falsification : Si les contrôles wrong_gist échouent encore sur un document train avec la sortie exacte du train (ex. doc012-neg-wrong-gist identique aux deux graines), le conflit de mémorisation H3 n'est pas levé : pré-enregistrer des contrôles sur documents tenus à l'écart ou séparer les paires train des contrôles.

### Étape 2 — `checkpoint_intermediaire_early_stop`
- Dispositif : Si l'outil est étendu pour sauvegarder les checkpoints tous les 100 pas, choisir sur val + contrôles uniquement (jamais test), puis évaluer une seule fois sur test.
- Critère mesurable : Premier checkpoint avec val exact >= 7/24 et contrôles >= 70/72 ; confirmation unique sur test gelé (seuil >= 7/24, 72/72).
- Contrôle négatif : Témoin sans ajout de données (`repondre -> inconnu` absent) sur les mêmes checkpoints ; si le témoin atteint aussi 72/72, l'effet n'est pas attribuable aux données ajoutées.

## 7. Limites, non-fait, prochaine action

- Limite : Diagnostic sur 2 graines et 2 rapports seulement, sans accès aux logits ni aux activations.
- Limite : Aucune ré-exécution du modèle ni évaluation de checkpoint intermédiaire (aucun dans les fichiers).
- Limite : Le jeu est synthétique (36 documents, 144 exemples, 72 contrôles) et les questions des contrôles sont hors des formes vues en train (mesuré).
- Limite : Le pré-enregistrement court annonce 15 lignes tronquées ; le recalcul strict prompt+cible > 1024 en trouve 10 en train et 1 en test (écart signalé, non modifié).
- Limite : L'outil ne juge pas la qualité sémantique hors critères de tools/r31_sft.py ; il classe selon les champs du rapport.
- Non fait : aucun entraînement
- Non fait : aucune modification de données, de critères ou de fichier existant
- Non fait : aucun commit, aucun git add
- Non fait : aucune évaluation GPU/CPU du modèle
- Prochaine action : pré-enregistrer la variante de données `repondre -> inconnu` et l'évaluation seule `max_octets=112` des checkpoints existants (CPU/GPU autorisé hors de ce diagnostic).

## Reproduction

```bash
python3 tools/r31_diagnostic.py
python3 -m pytest tools/tests/test_r31_diagnostic.py -q
```
