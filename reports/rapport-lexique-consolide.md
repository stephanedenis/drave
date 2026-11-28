# Le lexique V14 français consolidé — artefact, jeu caché, 5 folds, transfert

> **Ligne de roadmap** : **N6.3a** (les trois mondes) · **Date** : 2026-11-28
> **Verdict** : ✅ **le lexique est devenu un instrument.** Il a maintenant un **artefact** versionné
> et refusable (22 999 mots, **0,86 Mo**, float16, sha256, Ȳ), un **jeu de données caché** (30 000
> paires + cibles + mots, empreinté), une évaluation **5 folds** honnête (centroïde corr. **0,342** ;
> ridge λ=1 : corr. **0,340**, MRR **0,0141** — **84×** le hasard), un **transfert hors domaine**
> mesuré (Verne : corr. **0,220** contre **0,067** pour la constante, couverture **68 %**), et un
> **contrôle de quantification** exact (float16 = float32 au bit de la métrique près). ⚠️ **Une fuite
> a été trouvée et corrigée** : le JSON sauvegardé par `v14_francais.py` est le centroïde **plein**
> (le bloc « top mots » écrase le vocabulaire) — l'évaluer sur son propre test donne 0,665, un chiffre
> faux ; l'évaluation honnête est le **5 folds** (procédure) et le **transfert** (artefact sur un
> corpus jamais vu).
> **Dispositif** : `tools/preparer_lexique.py` (le cache), `tools/lexique_v14.py` (l'artefact),
> `tools/lexique_folds.py` (les 5 folds et λ), `tools/lexique_transfert.py` (Verne) ; le jeu
> `work/lexique-v14/` (30 000 paires, `cibles.npy`, `docs.json`, `meta.json` avec les sha256).
> **Contrôles** : le sha256 de l'artefact et des fichiers du cache ; les refus de l'artefact
> (`LEX_FORMAT`, `LEX_VERSION`, `LEX_SHA256`, `LEX_FORME`) ; la quantification (train seul, float16
> contre float32) ; la constante Ȳ sur Verne ; le hasard du retrieval.
> **Ce qui pourrait le rendre faux** : le corpus est parlé (sous-titres) ; le transfert Verne est sur
> **1 000** paires ; le lexique « en domaine » de Verne n'a que **700** paires d'entraînement ; le
> ridge est linéaire ; et l'artefact de déploiement est entraîné sur **tout** le 30 k (son éval est le
> 5 folds, pas une éval sur son propre test).
> **JSON** : [`lexique-folds.json`](lexique-folds.json) · [`lexique-transfert.json`](lexique-transfert.json)
> · **Artefact** : [`lexique-v14-30k.npz`](lexique-v14-30k.npz) + [`.meta.json`](lexique-v14-30k.meta.json).

## 1. L'artefact

| propriété | valeur |
|---|---|
| mots | **22 999** |
| taille | **856 713 o** (contre 6,0 Mo en JSON) |
| quantification | **float16** — le contrôle montre la même corr et le même MRR que le float32 (écart max des prédictions **1·10⁻⁴**) |
| sha256 | `aaa505f7…` (vérifié par `verifier`) |
| Ȳ | la moyenne globale des cibles (stockée : la prédiction = Ȳ + moyenne des vecteurs du mot) |
| refus | `LEX_FORMAT`, `LEX_VERSION`, `LEX_SHA256`, `LEX_FORME` (autotest **4/4**) |
| chargeur | `charger(meta, avec_ybar=True)` → `(lexique, Ȳ)` |

```bash
python3 tools/lexique_v14.py --verifier reports/lexique-v14-30k.meta.json   # VALIDE
python3 tools/lexique_v14.py --autotest                                      # 4/4
```

## 2. Le jeu de données caché

`work/lexique-v14/` : **30 000** paires (`paires.json`), les **cibles** V14 anglaises
(`cibles.npy`, 30 000 × 14), les **mots** français (`docs.json`), et `meta.json` avec les **sha256**
des trois fichiers et la provenance. La reproduction du lexique ne recalcule plus les cibles
(7 min → 0).

## 3. Les 5 folds et λ

| méthode | MRR moyen | écart-type | corr. moyenne |
|---|---:|---:|---:|
| centroïde | 0,00420 | 0,00048 | **+0,342** |
| ridge λ = 0,1 | 0,01338 | 0,00094 | +0,263 |
| **ridge λ = 1** | **0,01409** | 0,00062 | **+0,340** |
| ridge λ = 10 | 0,00405 | 0,00050 | +0,343 |

**Lecture** : le **retrieval** du ridge est **3,4×** celui du centroïde (0,0141 contre 0,0042) à
profil égal (corr 0,340 contre 0,342) ; λ = 1 est le meilleur ; λ = 10 écrase le retrieval. Le hasard
(1/6 000) vaut 0,00017 : le ridge est **84×** le hasard, le centroïde **25×**.

**Le contrôle par permutation sur le 30 k** ([fiche dédiée](rapport-ridge-permutation-30k.md)) : le
ridge λ=1 observé fait **0,01486** ; le nul (30 permutations de l'appariement d'entraînement) vaut
**0,00136 ± 0,00016** (max 0,00171) ; l'observé est **8,7× le maximum du nul**, **p = 0,032**. Le
signal vient de l'appariement, pas de la structure des comptes.

## 4. Le transfert hors domaine (Verne)

| lecture | corr. centrée | MRR |
|---|---:|---:|
| **sous-titres → Verne** | **+0,220** | 0,01123 |
| constante (Ȳ, sans lexique) | +0,067 | 0,00749 |
| **Verne en domaine** (700 paires) | +0,157 | **0,03063** (sur 300, hasard 0,0033) |
| hasard | 0 | 0,001 |

**Trois lectures.**

1. **Le lexique transfère** : corr 0,220 contre 0,067 pour la constante — il porte du signal sur un
   corpus (Verne, littéraire, 1872) qu'il n'a jamais vu (des sous-titres contemporains).
2. **La taille bat le domaine** : le lexique entraîné sur **700** paires de Verne fait **moins bien**
   (corr 0,157) que le lexique de **30 000** paires de sous-titres (0,220). À cette échelle, c'est la
   **quantité** qui compte, pas l'appariement du domaine.
3. **La couverture** : **68 %** des mots de Verne sont dans le lexique des sous-titres — le
   vocabulaire de Verne est plus riche ; les 32 % manquants sont la limite.

## 5. La fuite corrigée

Le JSON `v14-lexique-fr-30k.json` (le lexique sauvegardé) a été produit par le bloc « top mots » de
`v14_francais.py`, qui **réécrit** le vocabulaire et le centroïde sur **tout** le corpus : l'évaluer
sur le test de 2 000 paires donne **0,665** de corrélation — un chiffre **gonflé par la fuite** (les
vecteurs des mots du test ont vu le test). L'évaluation honnête du **procédé** est le 5 folds
(0,342) ; celle de l'**artefact** sur un corpus jamais vu est le transfert Verne (0,220). L'artefact
de déploiement reste entraîné sur tout le 30 k — c'est licite, à condition de ne pas l'évaluer sur son
propre test.

## 6. Ce qui pourrait rendre cette fiche fausse

1. **Le corpus est parlé** : le lexique est valide pour les sous-titres et transfère à Verne, mais son
   profil sémantique est celui d'un corpus de dialogue.
2. **Le transfert est sur 1 000 paires** (3 397 disponibles) : un test complet doublerait la
   puissance ; le `--test 1000` est un choix de temps.
3. **Le Verne en domaine n'a que 700 paires** : le « la taille bat le domaine » est conditionnel à ce
   déséquilibre (30 000 contre 700).
4. **λ = 1** est le meilleur sur ce découpage ; un autre corpus pourrait préférer 0,1.
5. **L'artefact de déploiement est plein** : sa qualité réelle est celle du transfert (0,220), pas
   celle du 5 folds (0,342) — le 5 folds mesure le procédé.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/preparer_lexique.py`](../tools/preparer_lexique.py) | le cache (paires, cibles, mots, sha256) |
| [`../tools/lexique_v14.py`](../tools/lexique_v14.py) | l'artefact (format, refus, chargeur) |
| [`../tools/lexique_folds.py`](../tools/lexique_folds.py) | les 5 folds et λ |
| [`../tools/lexique_transfert.py`](../tools/lexique_transfert.py) | le transfert Verne |
| [`lexique-v14-30k.npz`](lexique-v14-30k.npz) · [`.meta.json`](lexique-v14-30k.meta.json) | l'artefact et ses métadonnées |
| [`lexique-folds.json`](lexique-folds.json) · [`lexique-transfert.json`](lexique-transfert.json) · [`ridge-permutation-30k.json`](ridge-permutation-30k.json) | les mesures |

Reproduction :

```bash
python3 tools/preparer_lexique.py --paires 30000
python3 tools/lexique_v14.py --construire --cibles work/lexique-v14/cibles.npy
python3 tools/lexique_folds.py --folds 5
python3 tools/lexique_transfert.py --test 1000
```

## 8. Verdict

- **L'artefact est compact, empreinté, refusable** (0,86 Mo, float16 lossless pour les métriques).
- **Le jeu 30 k est caché** : la reproduction ne recalcule plus les cibles.
- **Le 5 folds donne le chiffre honnête** : corr 0,342 (centroïde), 0,340 (ridge λ=1, MRR 84× le
  hasard) ; et son **contrôle par permutation sur le 30 k** est significatif (0,0149 contre 0,00136,
  p 0,032).
- **Le transfert Verne est réel** (0,220 contre 0,067) et **la taille bat le domaine** (700 paires
  en domaine font moins bien que 30 000 hors domaine).
- **La fuite du JSON est corrigée** : l'éval du procédé (5 folds) et celle de l'artefact (Verne) sont
  séparées.
