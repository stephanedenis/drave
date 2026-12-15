# N — critère palier 1 v3 : **q28 142 M PASSE (2/3 graines)**, 73 M et 34 M refusés (0/3), contrôles refusés

> **Ligne de roadmap** : **N** (le palier 1, le 142 M q28 candidat) · **Date** : 2026-12-15
> **Verdict** : ✅ **le critère palier 1 v3, pré-enregistré avant la mesure (commit `61b8a2c44`),
> est franchi par le 142 M q28 sur 2 graines sur 3** — graine 1 234 **PASSE** (V14 0,682,
> 0 boucle, ciment 0,601, 4/5 GV), graine 7 **PASSE** (V14 0,696, 0 boucle, ciment 0,535, 5/5 GV),
> graine 42 **échoue** d'une seule boucle (V14 0,665, ciment 0,563, 5/5 GV ; répétition
> « du Parlement du Royaume-Uni… » sur « Le gouvernement a décidé »). Le **palier 1 73 M** est
> **refusé sur les 3 graines** (2 boucles à chaque graine ; trigrammes 5, 5, 3) et la **référence
> 34 M** aussi (UTF-8 3/5 à la graine 1 234, V14 0,04–0,09, ciment 0,30–0,33). Les **contrôles
> négatifs** échouent : poids au hasard (UTF-8 0/5, V14 0,000) et unigramme (UTF-8 0/5, V14 0,014,
> ciment 0,394). La décision pré-enregistrée (**≥ 2 graines sur 3**) est donc **PASSE pour q28**,
> **refusé pour les autres**.
> **Dispositif** : [`tools/banc_palier1_critere_v3.py`](../tools/banc_palier1_critere_v3.py) ;
> critère pré-enregistré dans [`docs/pilotage/natif-plan.md`](../docs/pilotage/natif-plan.md)
> § 6 ter ; torch (`NativeModel`) sur GPU ; 5 prompts (« La France est », « Le chat », « Dans la
> ville », « Le gouvernement a décidé », « Paris est »), **3 graines** (1 234, 7, 42), top-40 /
> T = 0,5, **200 octets** ; modèles q28 (`work/nuit-26-11/q28.pt`, 141 935 400 params), palier 1
> 73 M (`work/n2ac/mix1024-100m-palier1.pt`), référence 34 M (`work/n2ac/mix1024-60k.pt`).
> **Contrôles** : aléatoire (architecture q28, graine 1 234) et unigramme d'octets refusés ;
> pré-enregistrement du critère commité avant la mesure ; durée de la mesure **192,5 s**.
> **Ce qui pourrait le rendre faux** : **3 graines** et **5 prompts** seulement ; le critère v3
> a été écrit **après** avoir vu la sensibilité de v2 aux graines (mais **avant** sa mesure) ;
> q28 échoue encore sur **une** graine par une boucle (2/3 n'est pas 3/3) ; les seuils (V14
> ≥ 0,50, ciment ≥ 0,40, boucle 12/16 o, trigrammes ≤ 3) sont des choix de critère ; le juge est
> l'analyseur **heuristique** ; q28 (100 k pas) et le 73 M (30 k pas) diffèrent par le budget
> de pré-entraînement, pas seulement la taille.
> **JSON** : [`palier1-critere-v3.json`](palier1-critere-v3.json) · **Critère v2** :
> [`rapport-palier1-critere.md`](rapport-palier1-critere.md) · **Banc v1** :
> [`rapport-palier1-banc.md`](rapport-palier1-banc.md).

## 1. La question

Le critère v2 (3 prompts, **une** graine 1 234, boucle ≥ 8 o) refusait q28 sur une seule
répétition immédiate de 8 o (` au rang au rang`) ; le contrôle 3 graines montrait que la graine
décidait (q28 **2/3**, 73 M **1/3**). v3 rend la décision **robuste au tirage** : 5 prompts,
3 graines, boucle ≥ 12 o (segment ≥ 16 o répété ≥ 3 fois), décision à la majorité (**≥ 2/3
graines**). Le critère a été **pré-enregistré** (commit `61b8a2c44`) avant toute mesure.

## 2. Le critère v3 (pré-enregistré)

Top-40 / T = 0,5, 200 octets, 5 prompts, 3 graines (1 234, 7, 42). Une **graine passe** ssi les
4 règles tiennent sur les 5 prompts :

| règle | condition |
|---|---|
| **UTF-8** | 5/5 sorties strictes, 0 octet invalide |
| **mots** | mots pleins V14 de la génération ≥ **0,50** en moyenne |
| **boucle** | aucun **cycle consécutif ≥ 12 o**, aucun **segment ≥ 16 o répété ≥ 3 fois** (non chevauchant) ; trigrammes de mots générés ≤ **3** |
| **syntaxe** | ≥ **4/5** sorties avec au moins une **GV**, **ciment** moyen ≥ **0,40** |

**Décision** : le modèle passe ssi **≥ 2 graines sur 3** passent. Le greedy est mesuré mais non
jugeant ; les 50 octets restent rapportés. Contrôles : poids au hasard (architecture q28) et
unigramme d'octets, graine 1 234 ; ils doivent échouer.

## 3. Les résultats

| modèle | graine 1 234 | graine 7 | graine 42 | **décision** |
|---|---|---|---|---|
| **q28 142 M** | **PASSE** (V14 0,682 ; 0 boucle ; ciment 0,601 ; 4/5 GV) | **PASSE** (V14 0,696 ; 0 boucle ; ciment 0,535 ; 5/5 GV) | refusé (**1 boucle** ; V14 0,665 ; ciment 0,563 ; 5/5 GV) | **PASSE (2/3)** |
| palier 1 73 M | refusé (2 boucles ; trigr. **5**) | refusé (2 boucles ; trigr. **5**) | refusé (2 boucles ; trigr. 3) | refusé (0/3) |
| référence 34 M | refusé (UTF-8 3/5 ; V14 0,044 ; ciment 0,315) | refusé (V14 0,089 ; ciment 0,304) | refusé (V14 0,059 ; ciment 0,335) | refusé (0/3) |

**Contrôles (graine 1 234)** : poids au hasard — **UTF-8 0/5** (octets invalides), V14 **0,000**,
ciment 0,821, 5/5 GV → **refusé** (règles UTF-8 et mots) ; unigramme — **UTF-8 0/5**, V14 **0,014**,
ciment 0,394, 5/5 GV → **refusé** (UTF-8, mots, syntaxe).

**Détail des boucles.** q28 graine 42 : « Le gouvernement a décidé » →
`… du gouvernement colombien de la Chambre des représentants du Parlement du Royaume-Uni au
Parlement du Royaume-Uni au Parlement du Royaume-Uni…` (segment ≥ 16 o répété ≥ 3 fois). Le
73 M boucle aux trois graines (dont « de la construction de la construction… »).

**Métriques par graine (q28)** : V14 généré **0,682 / 0,696 / 0,665** ; ciment **0,601 / 0,535 /
0,563** ; sorties avec GV **4/5, 5/5, 5/5** ; trigrammes max **3 / 3 / 3** ; UTF-8 **5/5** aux
trois. (Les 73 M : V14 0,654 / 0,629 / 0,588 ; ciment 0,634 / 0,563 / 0,564 ; 5/5 GV.)

## 4. Ce que ça change

1. **Le critère du palier 1 est franchi par q28** au sens de v3 : **2/3 graines**, avec un
   décodage et une longueur nommés, un juge et des contrôles qui échouent. Le 73 M et le 34 M
   restent nettement en dessous (0/3 ; boucles à toutes les graines pour le 73 M).
2. **La sensibilité au tirage est traitée** : v2 refusait q28 sur une seule boucle de 8 o à une
   seule graine ; v3 exige la majorité sur 3 graines et 5 prompts — q28 passe 2/3, échoue encore
   1/3 sur une boucle réelle.
3. **Le classement est stable** : q28 > 73 M > 34 M sur le V14 généré (0,68 contre 0,62 contre
   0,06) et sur les boucles ; les contrôles restent sous le plancher lexical.
4. **Pour la roadmap N** : le palier 1 a désormais un critère mesuré et un candidat qui le passe
   en majorité (**q28 142 M**), à confirmer sur plus de graines/prompts ; les questions ouvertes
   restent le **corpus** (N2 porte propre) et les **règles inédites** (N4.9).

## 5. Ce qui pourrait rendre cette fiche fausse

1. **3 graines, 5 prompts** : la majorité 2/3 est fragile (une graine de plus pourrait basculer) ;
   q28 échoue sur la graine 42 par une boucle réelle.
2. **Critère écrit après v2** : v3 a été pré-enregistré avant sa mesure, mais son seuil de boucle
   (12 o) et ses 3 graines répondent à la faiblesse observée en v2 — c'est une décision de
   méthode assumée, pas un ajustement post-hoc à v3.
3. **Seuils choisis** : V14 ≥ 0,50, ciment ≥ 0,40, 4/5 GV, trigrammes ≤ 3 ; d'autres seuils
   déplaceraient le verdict.
4. **Juge heuristique** (`bl.Heuristique`), pas le gold ; le ciment du contrôle aléatoire (0,821)
   montre que ce chiffre seul ne dit pas la langue.
5. **Taille/pré-entraînement confondus** : q28 (142 M, 100 k pas) vs 73 M (30 k pas) ; le critère
   juge le modèle, pas la taille.
6. **5 prompts** : « Le gouvernement a décidé » et « Paris est » sont nouveaux mais restent 2
   ajouts ; un autre prompt pourrait déclencher une autre boucle.

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/banc_palier1_critere_v3.py`](../tools/banc_palier1_critere_v3.py) | le banc v3 (5 prompts, 3 graines, boucle v3, contrôles) |
| [`../docs/pilotage/natif-plan.md`](../docs/pilotage/natif-plan.md) | le critère v3 pré-enregistré (§ 6 ter) |
| [`palier1-critere-v3.json`](palier1-critere-v3.json) | les 3 modèles × 3 graines, les contrôles, les jugements |
| [`rapport-palier1-critere.md`](rapport-palier1-critere.md) | le critère v2 et son contrôle 3 graines |

```bash
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python tools/banc_palier1_critere_v3.py \
    --device cuda --sortie reports/palier1-critere-v3.json
```

Durée mesurée : **192,5 s** sur GPU.

## 7. Verdict

- **q28 142 M passe le critère v3** : **2/3 graines** (1 234 et 7), 5/5 UTF-8, V14 0,665–0,696,
  ciment 0,535–0,601, 4–5/5 GV, 0 boucle sauf la graine 42 (1 boucle réelle).
- **73 M : refusé 0/3** (2 boucles à chaque graine, trigrammes 5/5/3) ; **34 M : refusé 0/3**
  (V14 0,04–0,09, ciment 0,30–0,33, UTF-8 3/5 à la graine 1 234).
- **Contrôles refusés** : aléatoire (UTF-8 0/5, V14 0) et unigramme (UTF-8 0/5, V14 0,014).
- **Prochaine action** : élargir graines/prompts pour confirmer le 2/3, et garder v3 comme
  critère de référence du palier 1.
