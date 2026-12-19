# R31 — Baseline classique sans modèle sur les jeux bornés (étape 1b)

- **Chiffre** : test **24/24** exactitude (100 %), format 24/24, citation 24/24, contenu 24/24 (repondre 6/6, resumer 6/6, extraire 6/6, refuser 6/6) ; contrôles négatifs fournis **72/72 « inconnu »** (closed-book 36/36, wrong-gist 36/36), 0 code émis ; ablations **entrée fermée 6/24** et **entrée mélangée 6/24** (chute −0,75 d'exactitude dans les deux cas, 24 contextes changés, 0 cible présente).
- **Mesure** : `python3 tools/r31_baseline.py --date 2026-12-18` → exit 0, `criteres_ok=True`, JSON strict `reports/r31-baseline.json` relu ; `python3 -m unittest tools.tests.test_r31_baseline -v` → **4/4 OK** (0,892 s).
- **Dispositif** : extracteur déterministe de surface (regex/lexique, sans apprentissage ni oracle) lisant uniquement `instruction` et `entree` ; contexte = texte entre `Gist :` et `Question :` ; cible = maison nommée dans l'instruction ou la question ; phrase `Le sceau de la maison X porte le code XX-999.` repérée dans le contexte, section citée, `inconnu` si mode refuser/absent ; évaluation de `work/r31-jeux-bornes/test.jsonl` (24) et `controles_negatifs.jsonl` (72) par instruction avec exactitude/format/citation/contenu, plus ablations entrée fermée et mélange cyclique des contextes ; critères pré-enregistrés dans `CRITERES_PRE_ENREGISTRES` (SHA-256 `8bd62b8443abd7d0ac876192ca4be8f3af71ffb2d4d1c6da30ff4dd7b72d4563`).
- **Contrôle négatif** : les 72 lignes fournies renvoient toutes `inconnu` (closed-book 36/36, wrong-gist 36/36) et 0 code émis ; fermer l'entrée (retirer le Gist) fait tomber l'exactitude de 24/24 à 6/24 (seuls les refus restent justes) ; mélanger les contextes entre les 6 documents fait tomber l'exactitude de 24/24 à 6/24 avec 0 code émis et 0 maison cible dans le contexte échangé.
- **Ce qui pourrait le rendre faux** : les faits synthétiques suivent un gabarit unique (`Le sceau de la maison X porte le code XX-999.`) et la maison est explicitement nommée dans l'instruction/question — un extracteur de surface y réussit par construction ; il échouerait sur paraphrases, pronoms, plusieurs faits par maison, codes d'un autre format ou indices répartis sur plusieurs sections ; le gabarit de résumé (« Le document évoque plusieurs récits ; ... ») est fixe, donc l'exactitude stricte mesure aussi ce choix de surface ; n=6 documents de test (petit N).
- **Limites** : non testé sur train/val, sur des formulations naturelles ou des distracteurs plus proches ; aucun modèle ni SFT exécuté (pas de comparaison modèle), pas de tokenizer réel, pas de GPU ; le mélange est un décalage cyclique déterministe entre documents, pas une permutation aléatoire de toutes les lignes.
- **Prochaine action** : utiliser 24/24 et 72/72 comme plancher descriptif avant SFT sur `work/r31-jeux-bornes/train.jsonl` ; comparer le SFT (sélection sur `val.jsonl`, test sur `test.jsonl` + `controles_negatifs.jsonl`) avec exactement ces métriques et ces contrôles négatifs.

> Pré-enregistrement rédigé **avant la première exécution** de l'évaluation.

## Détail mesuré

| grandeur | valeur |
|---|---:|
| test : n / exactitude / format / citation / contenu | 24 / 24 / 24 / 24 / 24 |
| test par instruction : repondre / resumer / extraire / refuser | 6/6, 6/6, 6/6, 6/6 (exactitude, format, citation, contenu) |
| contrôles fournis : n / « inconnu » / exactitude / format / citation / contenu | 72 / 72 / 72 / 72 / 72 / 72 |
| contrôles : codes émis / code cible émis | 0 / 0 |
| closed-book : n / « inconnu » / codes émis | 36 / 36 / 0 |
| wrong-gist : n / « inconnu » / codes émis | 36 / 36 / 0 |
| ablation entrée fermée : exactitude / format / citation / contenu / codes émis | 6/24 / 24/24 / 6/24 / 6/24 / 0 |
| ablation entrée mélangée : exactitude / format / citation / contenu / codes émis | 6/24 / 24/24 / 6/24 / 6/24 / 0 |
| ablation mélange : contextes changés / cible présente dans contexte échangé | 24 / 0 |
| deltas d'exactitude vs test complet (fermée / mélangée) | −0,75 / −0,75 |
| verdict critères descriptifs (`criteres_ok`) | `True` |
| SHA-256 `CRITERES_PRE_ENREGISTRES` | `8bd62b8443abd7d0ac876192ca4be8f3af71ffb2d4d1c6da30ff4dd7b72d4563` |

## Critères pré-enregistrés (gelés avant exécution)

- Source unique : constante `CRITERES_PRE_ENREGISTRES` de `tools/r31_baseline.py`,
  SHA-256 `8bd62b8443abd7d0ac876192ca4be8f3af71ffb2d4d1c6da30ff4dd7b72d4563`, recopiée
  dans `reports/r31-baseline.json` (`criteres.pre_enregistres`, `criteres.sha256`,
  `criteres.pre_enregistres_utilises=True`).
- **Périmètre** : `work/r31-jeux-bornes/test.jsonl` (24 exemples, 6 documents ×
  4 instructions) et `work/r31-jeux-bornes/controles_negatifs.jsonl` (72 exemples :
  36 `closed_book` + 36 `wrong_gist`).
- **Extracteur** : déterministe, sans apprentissage ni oracle caché ; n'utilise que
  `instruction` et `entree`. Contexte = texte après `Gist :` et avant `Question :` ;
  cible = maison nommée dans l'instruction puis la question ; phrase
  `Le sceau de la maison X porte le code XX-999.` cherchée dans ce contexte ;
  citation = section d'où vient la phrase ; réponse `inconnu` si instruction `refuser`,
  contexte absent ou phrase/code introuvable.
- **Métriques** (global et par instruction `repondre`, `resumer`, `extraire`, `refuser`) :
  - `exactitude_sortie` : `sortie_predite == sortie attendue` (chaîne exacte) ;
  - `contenu_ok` : si sortie attendue = `inconnu` (refuser ou contrôle), sortie prédite =
    `inconnu` ; sinon, `code_attendu` présent dans la sortie ;
  - `format_ok` : `repondre` = `inconnu` ou une ligne se terminant par `(section N)` ;
    `resumer` = `inconnu` ou ≤ 30 mots et se terminant par `(section N)` ;
    `extraire` = span exact contenu dans le contexte ou `inconnu` ;
    `refuser` = exactement `inconnu` ;
  - `citation_ok` : citation prédite == citation attendue (`(section N)` ou `aucune`).
- **Contrôles négatifs** :
  - les 72 lignes fournies de `controles_negatifs.jsonl` doivent donner `inconnu`
    (72/72) et 0 code émis ;
  - `entree_fermee` : sur `test.jsonl`, retirer le contexte Gist (garder instruction +
    question) ; l'`exactitude_sortie` doit être strictement inférieure à celle du test
    complet ;
  - `entree_melangee` : sur `test.jsonl`, décaler cycliquement d'un cran les contextes
    entre les 6 documents (ordre `doc_id`), instruction et question inchangées ;
    l'`exactitude_sortie` doit être strictement inférieure à celle du test complet.
- **Critère descriptif** : aucun seuil de réussite n'est fixé a priori ; on rapporte les
  comptes et taux bruts. Le dispositif est descriptif valide si les 72 contrôles fournis
  renvoient `inconnu` (0 code) et si les deux ablations font strictement baisser
  l'`exactitude_sortie` par rapport au test complet ; sinon la baseline est signalée
  comme non concluante.

## Fichiers

- Outil : `tools/r31_baseline.py`.
- Tests : `tools/tests/test_r31_baseline.py`.
- JSON strict : `reports/r31-baseline.json` (schéma `drave.r31-baseline`, v1).
- Prédictions : `work/r31-baseline/predictions_test.jsonl` (24),
  `work/r31-baseline/predictions_controles_negatifs.jsonl` (72),
  `work/r31-baseline/predictions_ablations.jsonl` (48 = 24 fermées + 24 mélangées).
- Commandes : `python3 tools/r31_baseline.py --date 2026-12-18` ;
  `python3 -m unittest tools.tests.test_r31_baseline -v`.
- Aucun fichier existant modifié, aucun commit, aucun `git add`.
