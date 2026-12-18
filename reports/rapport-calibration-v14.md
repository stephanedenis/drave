# La tête de calibration V14 — le lexique rend le contrat RSN (degrés, couverture, inconnu, confiance, statut Ł3)

> **Ligne de roadmap** : **N6.6f** (pièce n°3, tête de calibration) · **Date** : 2026-12-18
> **Verdict (chiffre)** : ✅ **la tête rend le contrat RSN sur 3 articles DUDH français** : couverture moyenne **0,8053** (art 1 **0,9412**, art 2 **0,6415**, art 3 **0,8333**), `inconnu` moyen **0,1947**, `inconnu_declare` **3/3**, confiance moyenne par article **0,2193** (moyenne poolée **0,1887**, médiane poolée **0,2384**), `statut_l3` **33 vrai / 9 inconnu / 0 faux** sur 42 atomes.
> **Mesure** : `python3 tools/calibration_v14.py --mesurer --json reports/calibration-v14.json --travail work/calibration-v14` → 3 articles `fra` (1, 2, 3) de `data/udhr/articles_propres.jsonl`, 76 mots de contenu dont 55 connus et tous dotés d'un degré, JSON strict relu.
> **Dispositif** : lexique consolidé `reports/lexique-v14-30k.npz` (22 999 mots, 14 atomes, sha256 `aaa505f70c333eceb41782d3cf6eae2f1a082b6a84d7ac720cd3e1cb79fc0dae` vérifié) chargé par `tools/lexique_v14.charger` ; degrés par mot = `clip(Ȳ + ligne, 0)` normalisés ; moyenne sur les mots de contenu ; `TAU_VRAI = 0,01` importé de `tools/rsn_atomes.py` ; `seuil_couverture = 0,90` (garde documentée, paramétrable).
> **Contrôles négatifs** : mots hors lexique → couverture **0,0**, `inconnu` **1,0**, confiance **0,0**, **0 vrai / 14 inconnu** ; caractères mélangés (graines 0/1) → couverture **0,0476 / 0,0**, `inconnu` **0,9524 / 1,0**, **0 vrai** à la graine 1 ; mélange de mots → annotation **identique** (sac) ; NaN/±∞ refusés nommés (`CALIB_NAN`, `CALIB_INF`) ; sha256 du lexique altéré refusé (`CALIB_LEX_SHA256`) ; JSON strict `allow_nan=False` ; déterminisme **identique**.
> **Ce qui pourrait le rendre faux** : calibration sur le lexique/proxy, pas sur le chef ; tokenisation regex et `STOPWORDS_FR` comme proxy des mots de contenu (pas les rôles du décomposeur) ; la confiance est une concentration normalisée non validée empiriquement ; le seuil de couverture 0,90 est un choix de garde non mesuré ; les vecteurs du lexique sont centrés (float16) et dépendent de Ȳ ; corpus DUDH minuscule (3 articles, 76 mots de contenu).
> **Limites** : pas de rôles ni d'ordre (`identite` non couvert), pas d'intégration dans le moteur ni de golden des 3 articles, pas de comparaison au chef ici ; le checkpoint `reports/chef-v14-mlp-torch.npz` est présent mais non consommé ; **on ne prétend pas battre le lexique**.
> **JSON** : [`calibration-v14.json`](calibration-v14.json) · **Outil** : [`../tools/calibration_v14.py`](../tools/calibration_v14.py) · **Tests** : [`../tools/tests/test_calibration_v14.py`](../tools/tests/test_calibration_v14.py) · **Travail** : [`../work/calibration-v14/`](../work/calibration-v14/)

## 1. Ce qui est livré

`tools/calibration_v14.py` est la **tête de calibration** du port `v14` : à partir de degrés V14
par mot (entrée `{mot: {atome: float}}` ou `matrice=(N, 14)` + `mots`), elle rend les champs du
contrat d'annotation RSN (`docs/implantation/format-rsn.md` § 5) :

| champ | sens rendu |
|---|---|
| `degres` | moyenne des distributions par mot des mots de contenu avec degré, normalisée (14 atomes, somme 1, arrondi 6 avec ajustement du plus grand atome) ; **0 partout** si aucun mot n'a de degré |
| `couverture` / `inconnu` | fraction des mots de contenu (proxy) connus / absents du lexique ; `couverture + inconnu = 1` |
| `inconnu_declare` | vrai si `couverture < seuil_couverture` (0,90 par défaut), ou mot hors lexique, ou mot sans degré, ou aucun mot de contenu |
| `confiance` | moyenne sur les mots de contenu de `1 - H(p)/log(14)` par mot ; 0 pour un mot inconnu/sans degré, `null` sans mot de contenu |
| `statut_l3` | par atome : `vrai` si degré non arrondi ≥ `TAU_VRAI`, sinon `inconnu` si degré > 0 ou `inconnu_declare`, sinon `faux` |
| `langue`, `tau_vrai`, `seuil_couverture` | `fra` (paramétrable), 0,01 importé de `tools/rsn_atomes.py`, 0,90 |

La sortie inclut aussi les diagnostics de couverture et de confiance : `jetons`, `mots_contenu`,
`mots_connus`, `mots_hors_lexique`, `mots_sans_degres`, `hors_lexique` (types triés),
`couverture_tous_jetons` (sensibilité sans filtre), `degres_somme`, `confiance_distribution`
(quantiles sur tous les mots de contenu et sur ceux avec degré), `statut_l3_compte`,
`sha256_texte`. Le JSON est écrit avec `allow_nan=False` et relu avec un `parse_constant`
qui refuse NaN/Infinity.

**Refus nommés** (`RefusCalibration.code`) : `CALIB_NAN`, `CALIB_INF`, `CALIB_NEGATIF`,
`CALIB_ATOME`, `CALIB_VALEUR`, `CALIB_FORME`, `CALIB_MOTS_DOUBLONS`, `CALIB_ENTREE`,
`CALIB_MOT`, `CALIB_INSTRUMENT`, `CALIB_SEUIL`, `CALIB_CORPUS`, `CALIB_LEX_SHA256`,
`CALIB_LEX_FICHIER`, `CALIB_LEXIQUE`.

## 2. Mesure sur les 3 articles DUDH français

Corpus : `data/udhr/articles_propres.jsonl`, `iso3 == "fra"`, articles 1, 2, 3 ; source
sha256 `7ccac9c3c641a72ac3aaa726c743ada8369d2419fbcb334c1da0a4833d2d7a6d`.
Instrument : `reports/lexique-v14-30k.npz` (sha256
`aaa505f70c333eceb41782d3cf6eae2f1a082b6a84d7ac720cd3e1cb79fc0dae`, vérifié avant calcul),
22 999 mots, 14 atomes, `ybar` somme 0,986101. Les mots de contenu sont les jetons de
longueur ≥ 2 hors `STOPWORDS_FR` (liste de `tools/dhatu_v14_fr.py` reprise comme proxy) ; les
élisions sont coupées. `inconnu_declare` vaut vrai dès qu'il reste un mot hors lexique, même si
la couverture dépasse 0,90 (cas de l'article 1).

| art | jetons | contenu | connus | hors | couverture | inconnu | inconnu_déclaré | sous seuil 0,90 | confiance | médiane/mot | statut vrai/inconnu/faux | mots avec degré | couv. tous jetons |
|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|---:|
| 1 | 34 | 17 | 16 | 1 | 0,9412 | 0,0588 | oui | non | 0,2451 | 0,2378 | 11 / 3 / 0 | 16 | 0,4706 |
| 2 | 99 | 53 | 34 | 19 | 0,6415 | 0,3585 | oui | oui | 0,1638 | 0,2260 | 11 / 3 / 0 | 34 | 0,3434 |
| 3 | 17 | 6 | 5 | 1 | 0,8333 | 0,1667 | oui | oui | 0,2490 | 0,2844 | 11 / 3 / 0 | 5 | 0,2941 |

Agrégat : couverture moyenne **0,8053**, `inconnu` moyen **0,1947**, confiance moyenne par
article **0,2193** (poolée **0,1887**), `statut_l3` total **33 vrai / 9 inconnu / 0 faux**,
`inconnu_declare` **3/3**. Mots hors lexique : art 1 `autres` ; art 3 `personne` ; art 2, 19
occurrences / 18 types (`autonome`, `autre`, `fait`, `libertés`, `limitation`, `non`,
`notamment`, `personne`, `peut`, `proclamés`, `prévaloir`, `ressortissante`, `sans`,
`sociale`, `soit`, `sous`, `souveraineté`, `tutelle`).

Distribution de la confiance par mot (tous les mots de contenu, inconnus comptés 0) :
pool 76 mots — min **0,0**, p25 **0,0**, médiane **0,2384**, p75 **0,2662**, max **0,5262**,
moyenne **0,1887**. Par article : art 1 p25 0,2273 / médiane 0,2378 / max 0,5262 ; art 2 p25
0,0 / médiane 0,2260 / max 0,3651 ; art 3 p25 0,2570 / médiane 0,2844 / max 0,3586. Sur les
seuls mots avec degré, la moyenne monte à 0,2604 / 0,2554 / 0,2988 (art 1 / 2 / 3).

Statut Ł3 (τ_haut = 0,01, degré non arrondi) : les 3 articles donnent le même profil —
**11 atomes `vrai`** (`∃`, `∆`, `∼`, `⊙`, `⧖`, `◇`, `№`, `⊕`, `⊗`, `λ`, `⊞`), **3 atomes
`inconnu`** (`↗`, `≍`, `≡`, degrés 0,000012–0,006066), **0 `faux`** : aucun article n'a une
couverture complète, donc l'absence n'est pas certifiée.

Degrés normalisés (somme 1, 14 atomes) :

| atome | art 1 | art 2 | art 3 |
|---|---:|---:|---:|
| ∃ | 0,402441 | 0,395276 | 0,449972 |
| ∆ | 0,033775 | 0,027254 | 0,019594 |
| ∼ | 0,060591 | 0,065742 | 0,055979 |
| ↗ | 0,005270 | 0,006066 | 0,002829 |
| ⊙ | 0,139706 | 0,144566 | 0,145686 |
| ⧖ | 0,061813 | 0,057060 | 0,052811 |
| ◇ | 0,044517 | 0,037860 | 0,037862 |
| № | 0,027900 | 0,027264 | 0,018429 |
| ⊕ | 0,067538 | 0,071331 | 0,074186 |
| ⊗ | 0,088654 | 0,090724 | 0,076887 |
| λ | 0,020849 | 0,024686 | 0,023698 |
| ⊞ | 0,044723 | 0,049856 | 0,040323 |
| ≍ | 0,000012 | 0,000032 | 0,000168 |
| ≡ | 0,002211 | 0,002283 | 0,001576 |

## 3. Contrôles négatifs et déterminisme

| contrôle | résultat |
|---|---|
| déterminisme (2 passes, 3 articles) | identique ; empreintes `b5dec487…` (art 1), `ec6c6751…` (art 2), `8949b750…` (art 3) |
| mélange de mots (graine 0) | annotation **identique** sur les 3 articles (degrés, couverture, inconnu, confiance, statut) |
| mots hors lexique (`zorglub xanadu qwerty blorft zzzzz qqqqq xxxxx`) | couverture **0,0**, `inconnu` **1,0**, `inconnu_declare` vrai, confiance **0,0**, degrés somme **0,0**, statut **0 vrai / 14 inconnu / 0 faux** |
| caractères mélangés (art 1, graines 0 et 1) | couverture **0,0476** / **0,0**, `inconnu` **0,9524** / **1,0**, confiance 0,0188 / 0,0, statut 10 vrai+4 inconnu / 0 vrai+14 inconnu |
| entrée NaN (`droits/∃`) | refus **`CALIB_NAN`** |
| entrée ±∞ (`droits/∃`) | refus **`CALIB_INF`** |
| sha256 du lexique altéré (copie temporaire, 1 octet du npz changé) | refus **`CALIB_LEX_SHA256`** avec `LEX_SHA256` attendu/calculé |
| JSON strict | `allow_nan=False`, relecture `parse_constant` sans constante non standard ; fichier `reports/calibration-v14.json` relu strictement |
| mapping vs matrice + mots | résultats canoniques identiques ; `∃ = 0,35`, `∼ = 0,40`, `⊙ = 0,25` sur le cas de test |
| seuil τ (couverture complète) | 0,009 → `inconnu` ; 0,0105 → `vrai` ; 0 avec couverture complète → `faux` |

Rejeu : `python3 tools/calibration_v14.py --mesurer` ; tests :
`python3 tools/tests/test_calibration_v14.py -v` (11 tests verts, ~1 s).
Les fichiers de travail (`articles/fra-art{1,2,3}.json`, `controles.json`,
`instrument.json`, `empreintes.json`, `sortie.txt`) sont dans `work/calibration-v14/`.

## 4. Limites honnêtes

1. **Calibration sur le lexique/proxy, pas sur le chef.** Les degrés viennent du lexique
   consolidé ; aucun chef `v14` n'est évalué ici. La tête accepte `matrice=..., mots=...`
   pour le faire plus tard, sans dépendre du checkpoint.
2. **Pas de rôles ni de tokenisation du décomposeur.** La tokenisation est une regex de
   lettres Unicode (NFC, minuscules, élisions coupées) et les « mots de contenu » sont un
   proxy par liste d'arrêt (`STOPWORDS_FR`). La couverture tête de contrat (0,8053) et la
   couverture sans filtre (`couverture_tous_jetons`, 0,2941–0,4706) diffèrent : la seconde
   compte les mots fonctionnels absents du lexique, la première non. Le corps `identite`
   (rôles, ordre) n'est pas produit.
3. **Confiance non calibrée empiriquement.** `1 - H(p)/log(14)` mesure la concentration de
   la distribution par mot ; ce n'est pas une probabilité d'erreur validée. La valeur dépend
   de Ȳ (la composante `∃` est structurellement forte) et du float16 du lexique.
4. **Seuil de couverture 0,90 non mesuré.** C'est un seuil de garde documenté et
   paramétrable, pas une constante mesurée comme `τ_haut = 0,01`. Le drapeau
   `inconnu_declare` est vrai dès qu'un mot hors lexique subsiste, même au-dessus de 0,90.
5. **Corpus minuscule.** 3 articles DUDH français, 76 mots de contenu, 55 avec degré ; les
   chiffres sont descriptifs et ne généralisent pas (article 2 concentre 19 mots hors
   lexique sur 53).
6. **Pas d'intégration dans le moteur, pas de golden.** Aucun fichier existant modifié,
   aucun commit ; aucun golden des 3 articles n'est signé. Le checkpoint
   `reports/chef-v14-mlp-torch.npz` est présent (509 505 o) mais n'est ni lu ni consommé.
   Le lexique reste l'instrument de référence ; **on ne prétend pas le battre**.

## 5. Prochaine action

Évaluer un chef (`reports/chef-v14-mlp-torch.npz`, ou un ridge) **avec la même tête** sur
les 3 articles via `matrice=..., mots=...`, comparer couverture/confiance/statut et le signal
au lexique sous le même protocole ; puis seulement ensuite envisager un golden et une intégration.
Mesurer empiriquement si un seuil de couverture (ou une confiance calibrée) sépare les
erreurs, et étendre le corpus au-delà de 3 articles.
