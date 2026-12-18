# Rapport — proxy bout-en-bout v14 : états natifs fins-de-mots → chef MLP torch → calibration → lexique

> **Ligne de roadmap** : **N6.6f/v14 pièce 4** (proxy bout-en-bout, suite des pièces 1–3) · **Date** : 2026-12-18
> **Verdict (chiffre)** : ✅ **proxy mesuré sur 3 articles DUDH français (150 états × 5 folds moyennisés)** — calibration chef : couverture **0,8053**, inconnu **0,1947**, confiance **0,2340** (lexique **0,2193**), statut Ł3 **31 vrai / 11 inconnu / 0 faux** contre **33 / 9 / 0** pour le lexique (2 divergences `№`, art. 1 et 3) ; **53 paires** alignées couvertes (47 mots uniques) : corrélation de profil **0,9777** mais corrélation centrée **0,0745**, MRR **0,1262** (aléatoire uniforme **0,0944**, identité lexique **1,0000** triviale). **Le chef reste sous le lexique et n'est pas intégré.**
> **Mesure** : `python3 tools/proxy_v14.py --json reports/proxy-v14-chef.json --work work/proxy-v14` → `reports/proxy-v14-chef.json` strict relu, `work/proxy-v14/predictions-chef-dudh.npz` (5×150×14 + moyenne), 150 lignes, 3 articles `fra` de `data/udhr/_fra.txt` (lignes 1–3, identiques à `articles_propres.jsonl`), 76 mots de contenu dont 55 connus, 3×14 atomes.
> **Dispositif** : états natifs fins-de-mots `work/adaptateur-v14/etats-fins-mots-dudh.npz` (150×384, sha256 vérifié) → chef `reports/chef-v14-mlp-torch.npz` + `.meta.json` rechargé en numpy sans torch (sha256 `330c22d7…` vérifié, 5 folds appliqués à chacun des 150 états, prédictions normalisées moyennées puis renormalisées — **choix documenté**) → tête `tools/calibration_v14.py` (τ = 0,01, seuil couverture 0,90, degrés normalisés, couverture, inconnu, confiance `1 - H/log 14`, statut Ł3) sur les **mêmes 55 mots couverts** (doublons moyennés) → comparaison au lexique `reports/lexique-v14-30k.npz` (22 999 mots, sha256 vérifié) sur les 53 paires alignées état+lexique. CPU uniquement.
> **Contrôles négatifs** : poids permutés (atomes) et poids aléatoires (graine fixe) → prédictions **non triviales et divergentes** (normalisées, 10–13 atomes non nuls, écart max 0,546 / 0,515, corr. de profil −0,090 / +0,032, MRR 0,091 / 0,104) ; texte mélangé (graine 3, 140 jetons, 102 mots de contenu) → **couverture 0, inconnu 1,0, confiance 0,0, 14 inconnu** pour chef et lexique ; sha256 altéré **refusé** (`sha256_altere` chef, `CALIB_LEX_SHA256` lexique) ; déterminisme **identique** (`sha256_run1 = sha256_run2 = a9f4e82f…`) ; JSON strict `allow_nan=False`, relecture avec refus de `NaN/Infinity`.
> **Ce qui pourrait le rendre faux** : corpus minuscule (3 articles, 53 paires, 47 mots uniques) ; couverture/inconnu sont ceux du lexique sur les mêmes mots (identiques par construction, le chef n'a pas de vocabulaire propre) ; la corrélation de profil 0,9777 est portée par le profil moyen commun `∃≈0,40`, pas par la structure par mot (corr. centrée 0,0745) ; la confiance `1 - H/log 14` n'est pas validée empiriquement et le statut Ł3 dépend de τ=0,01 et du seuil 0,90 ; le MRR 53 paires/47 cibles n'est pas comparable au MRR 2000 paires du checkpoint (référence 0,0209 < 0,0262, écart 0,0053) ; moyenne des 5 folds = choix, pas une validation croisée sur DUDH ; texte mélangé testé sans états natifs précalculés (`degres_mots` vide).
> **Limites** : n = 53 paires alignées couvertes (47 mots uniques ; art. 1 : 16, art. 2 : 32, art. 3 : 5), 3 articles seulement ; pas de rôles, d'ordre, d'identité ni de golden des 3 articles ; pas de torch utilisé (rechargement numpy) ; poids de contrôle modifiés en mémoire sans réentraînement.
> **Non-intégration** : proxy mesuré hors moteur, aucune intégration dans Drave, aucun basculement du décomposeur Panini ; **aucune prétention que le chef bat le lexique** (il est sous).
> **JSON** : [`proxy-v14-chef.json`](proxy-v14-chef.json) · **Outil** : [`../tools/proxy_v14.py`](../tools/proxy_v14.py) · **Tests** : [`../tools/tests/test_proxy_v14.py`](../tools/tests/test_proxy_v14.py) · **Travail** : [`../work/proxy-v14/`](../work/proxy-v14/)

## 1. Ce qui est livré

Le proxy branche les trois pièces sans modifier aucun fichier existant :

1. **états natifs fins-de-mots** : `X` (150×384) déjà calculé par l'adaptateur (pièce 2), mots et drapeaux
   `apparie_decomp` / `lexique_couvert` ; 55 mots couverts par le lexique, 53 paires alignées ;
2. **chef MLP torch** : rechargement numpy par `chef_v14_serialiser.charger_checkpoint` (sha256, formes,
   scalers) puis `inferer_fold` sur les **5 folds** ; la prédiction publiée est la moyenne des 5 distributions
   normalisées, renormalisée (150×14, sommes 1,0, 10–13 atomes non nuls par mot) ;
3. **tête de calibration** : `calibration_v14.calibrer_texte` reçoit les degrés chef par mot (mots couverts
   uniquement, doublons moyennés, clés minuscules) et rend degrés, couverture, inconnu, confiance, statut Ł3 à
   τ = 0,01 ; le lexique est calibré sur les mêmes textes et les mêmes 55 mots ;
4. **comparaison paires** : sur les 53 paires où l'état fin-de-mot et le vecteur lexique existent, corrélations,
   cosinus, MAE, confiance, statut Ł3 par cellule et MRR de récupération parmi les 47 cibles uniques.

## 2. Résultats — le chef face au lexique

| article | couverture | inconnu | confiance chef | confiance lexique | statut Ł3 chef | statut Ł3 lexique | divergence |
|---|---:|---:|---:|---:|---|---|---|
| art. 1 | 0,9412 | 0,0588 | 0,2645 | 0,2451 | 10 vrai / 4 inconnu / 0 faux | 11 / 3 / 0 | `№` : inconnu vs vrai |
| art. 2 | 0,6415 | 0,3585 | 0,1808 | 0,1638 | 11 / 3 / 0 | 11 / 3 / 0 | aucune |
| art. 3 | 0,8333 | 0,1667 | 0,2567 | 0,2490 | 10 / 4 / 0 | 11 / 3 / 0 | `№` : inconnu vs vrai |
| **moyenne / total** | **0,8053** | **0,1947** | **0,2340** | **0,2193** | **31 / 11 / 0** | **33 / 9 / 0** | **2 atomes / 42** |

- La couverture et l'inconnu sont **identiques par construction** : la tête mesure l'appartenance au lexique
  sur les mêmes 76 mots de contenu (55 connus) ; le chef prédit aussi 14 degrés pour les 95 mots hors lexique,
  mais le contrat RSN ne les évalue pas.
- La confiance chef est légèrement **plus concentrée** (+0,0147) — ce n'est pas une qualité : le chef active
  10–13 atomes par mot et met 0 exact sur les autres, ce qui produit **162 cellules « faux »** au niveau paires
  contre **2** pour le lexique (accord cellules **539/742 = 0,7264**).
- **Écart nommé** : le statut Ł3 perd 2 atomes « vrai » (`№` passe sous τ=0,01 dans les art. 1 et 3) ; la
  corrélation centrée par paires est **0,0745** (structure par mot faible) alors que la corrélation de profil
  brute est 0,9777 (profil moyen partagé `∃≈0,40`) ; le MRR sur 53 paires / 47 cibles est **0,1262** contre
  0,0944 pour un classement aléatoire uniforme (gain +0,0318) et 1,0 pour l'identité lexique (triviale).
  À titre de référence, le checkpoint entraîné sur 2000 paires rapportait MRR 0,0209 < 0,0262 (écart 0,0053)
  et corrélation 0,0878 < 0,1617 : **même verdict, le chef reste sous le lexique**.

## 3. Contrôles négatifs

| contrôle | résultat |
|---|---|
| poids permutés (atomes, graine 0) | 150×14 normalisées, 10–13 atomes non nuls, 1 argmax distinct, confiance 0,2857, écart max vs référence 0,5460, corr. profil vs lexique −0,0905, MRR 0,0911 → **non trivial et divergent** |
| poids aléatoires (graine 1, σ=0,1) | 150×14 normalisées, 11–14 atomes non nuls, 13 argmax distincts, confiance 0,0777, écart max 0,5149, corr. profil +0,0325, MRR 0,1039 → **non trivial et divergent** |
| texte mélangé (caractères, graine 3) | chef (`degres_mots` vide) et lexique : couverture **0,0**, inconnu **1,0**, confiance **0,0**, statut **0 vrai / 14 inconnu / 0 faux**, `inconnu_declare` vrai |
| sha256 altéré | chef : refus nommé **`sha256_altere`** ; lexique : refus **`CALIB_LEX_SHA256`** |
| déterminisme | deux constructions indépendantes, JSON canonique identique (`sha256_run1 = sha256_run2 = a9f4e82f74ce7772d0305cb70729729f73690f41145eed7545ba58f923c87673`) ; prédictions bit à bit identiques |
| JSON strict | `allow_nan=False`, relecture stricte avec refus des constantes `NaN/Infinity`, aucun `NaN`/`Infinity` dans le fichier |

## 4. Limites et prochaine action

- **Non testé** : au-delà des 3 articles DUDH (n = 53 paires, 47 mots uniques) ; les rôles, l'ordre et
  l'identité du contrat RSN ; une intégration moteur ; un réentraînement du chef ; l'usage de torch (inutile ici).
- **Prochaine action** : soit accepter la pièce 4 comme mesure honnête du proxy (chef sous le lexique, non
  intégré) et documenter la ligne N6.6f, soit entraîner une tête 384→14 sur les paires DUDH pour combler
  l'écart de structure par mot — sans modifier les pièces 1–3 dans cette livraison.
