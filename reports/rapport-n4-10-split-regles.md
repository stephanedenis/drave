# N4.10 — split par règle : **0 transfert zéro-shot** — 2 règles vues → 20/20 et 98/98 sur elles, **0/20 et 0/98** sur les 2 règles tenues

> **Ligne de roadmap** : **N4** (l'usage : consigne courte) · **Date** : 2026-12-15
> **Verdict** : ❌ **négatif net pour le transfert de règle** — entraîné sur **2 règles vues**
> seulement (Répète, Écris deux fois ; 1 000 paires, 49 mots, termineur `\n`, 800 pas, lr 1e-4),
> le **142 M q28** est **exact 20/20** sur les règles vues × 10 mots tenus et **98/98** sur les
> règles vues × 49 mots vus, mais **0/20** (mots tenus) et **0/98** (mots vus) sur les **2 règles
> tenues** (Mets en majuscules, Mets en minuscules) — il recopie le mot (`désert` pour « Mets en
> majuscules : désert ») au lieu d'appliquer la transformation jamais vue. **Contrôles** : base
> q28 **0/0/0/0** partout ; le modèle **toutes règles** (N4.9 terminateur) fait **16/20**
> (mots tenus, règles tenues), **19/20** (mots tenus, règles vues), **98/98** et **98/98** (mots
> vus) — les exemples de chaque règle sont donc nécessaires, et suffisent.
> **Dispositif** : `work/n4-sft-142m/consignes_train_regles23.jsonl` (1 000 paires : 2 règles ×
> 50 mots × 10) ; `tools/sft_natif.py --terminateur` ; 4 jeux d'évaluation
> (`eval_regles_{tenues,vues}_mots_{tenus,vus}.jsonl`, 20/20/98/98 paires) ;
> `work/n4-sft-142m/eval_split.py` (greedy 32 o, arrêt sur `\n`, préfixe et exact).
> **Contrôles négatifs** : base q28 avant SFT (0 partout) ; règles vues exactes à 100 % (le
> format est appris) ; modèle toutes règles N4.9 (les règles tenues passent quand elles sont vues).
> **Ce qui pourrait le rendre faux** : **2 règles tenues** seulement (majuscules/minuscules), **2
> règles vues** triviales (recopier) ; **une graine**, un lr (1e-4), 800 pas, terminateur `\n` ;
> 49 mots vus (liste avec doublon `fleur`) et 10 mots tenus ; évaluation greedy 32 o.
> **JSON** : [`n4-10-split-regles.json`](n4-10-split-regles.json) · **Fiche précédente** :
> [`rapport-n4-9-terminateur.md`](rapport-n4-9-terminateur.md) (règles inédites zéro-shot 0/20) ·
> **Jeu** : [`../tools/jeu_consignes.py`](../tools/jeu_consignes.py).

## 1. La question

N4.9 a montré que le 142 M q28 apprend l'arrêt (exact 35/40 sur mots tenus avec terminateur) mais
que des **règles inédites** évaluées zéro-shot restent **0/20**. N4.10 teste le **split par
règle** : apprendre sur **2 règles** (Répète, Écris deux fois) et évaluer sur les **2 autres**
(Mets en majuscules, Mets en minuscules), sur des mots **tenus** et des mots **vus**.

## 2. Le dispositif

| élément | valeur |
|---|---|
| train | `work/n4-sft-142m/consignes_train_regles23.jsonl` — 1 000 paires, 2 règles vues × 50 mots × 10 |
| règles tenues | `Mets en majuscules`, `Mets en minuscules` (jamais vues dans ce bras) |
| jeux d'évaluation | `tenues_mots_tenus` 20 (10 mots × 2 règles) · `vues_mots_tenus` 20 · `tenues_mots_vus` 98 (49 mots × 2) · `vues_mots_vus` 98 |
| recette | `tools/sft_natif.py --terminateur`, init q28, 800 pas, lot 4, lr 1e-4, graine 1 |
| évaluation | greedy 32 o, arrêt sur `\n`, préfixe et **exact** |

## 3. Les résultats (exact ; préfixe identique partout)

| modèle | tenues / mots tenus | vues / mots tenus | tenues / mots vus | vues / mots vus |
|---|---:|---:|---:|---:|
| base q28 (avant SFT) | 0/20 | 0/20 | 0/98 | 0/98 |
| **q28 SFT règles 2+3** (2 règles vues) | **0/20** | **20/20** | **0/98** | **98/98** |
| q28 SFT toutes règles (N4.9, terminateur) | 16/20 | 19/20 | 98/98 | 98/98 |

**Les échecs** : sur « Mets en majuscules : désert » le modèle règles 2+3 rend `désert` (le mot
tel quel) ; sur « Mets en minuscules : DÉSERT » → `Députe`, « Mets en minuscules : ÎLE » → `ÎLE`.
Il a appris les **deux règles vues** (recopier, doubler) à 100 % sur mots vus et tenus, mais
**aucune** des deux règles jamais vues, même sur des mots présents à l'entraînement. Le modèle
toutes règles (N4.9) échoue sur les 4 mêmes mots accentués que dans N4.9 (`DÉSERT` → `mère`,
`ÎLE` → `Île`, `forêt` → `FORÊT`, `île` maj. → `ÈLE`).

## 4. Ce que ça change

1. **Le transfert zéro-shot de règle est nul** : 0/20 (tenus) et 0/98 (vus) pour les règles
   tenues. Le modèle n'abstrait pas « applique la transformation décrite » ; il apprend chaque
   **règle** comme une entrée distincte. C'est cohérent avec N4.9 (règles inédites 0/20) et
   l'explication est maintenant contrôlée : les règles vues sont exactes à 100 %.
2. **Les exemples par règle suffisent** : quand les 2 règles tenues sont vues (modèle N4.9),
   elles passent à 16/20 (mots tenus, 4 échecs accentués) et **98/98** (mots vus) — le format et
   la règle se mémorisent vite, la généralisation porte sur les **mots**.
3. **Pour N4/R31** : un protocole de « consigne courte » doit soit **couvrir chaque règle** à
   l'entraînement, soit viser une architecture qui sépare **règle** et **donnée** (le mot) — le
   natif 142 M ne le fait pas seul. La restitution depuis un document (R31) héritera de cette
   limite.

## 5. Ce qui pourrait rendre cette fiche fausse

1. **2 règles tenues, 2 règles vues triviales** : les règles vues sont « recopier » et
   « doubler » ; un autre découpage (tenir une règle proche d'une vue) pourrait donner un
   transfert partiel.
2. **Une graine, un lr** (1e-4), 800 pas ; un curriculum ou plus de pas pourraient changer.
3. **Liste des mots** : 49 mots vus (le doublon `fleur` de `jeu_consignes.py` dédupliqué),
   10 mots tenus.
4. **Évaluation greedy 32 o** et juge = égalité exacte ; les fautes d'accent comptent.
5. **Terminateur `\n`** appris dans chaque modèle (pas un jeton EOS séparé).

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../work/n4-sft-142m/chaine-split-regles.sh`](../work/n4-sft-142m/chaine-split-regles.sh) | la chaîne (train règles 2+3, 4 évaluations, modèle N4.9) — work, non suivi |
| [`../work/n4-sft-142m/eval_split.py`](../work/n4-sft-142m/eval_split.py) | l'évaluation par jeux nommés — work, non suivi |
| [`n4-10-split-regles.json`](n4-10-split-regles.json) | résultats par jeu, échecs, contrôles |
| [`../tools/sft_natif.py`](../tools/sft_natif.py) · [`../tools/jeu_consignes.py`](../tools/jeu_consignes.py) | SFT (`--terminateur`) et jeu |

```bash
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python tools/sft_natif.py \
  --init work/nuit-26-11/q28.pt --data work/n4-sft-142m/consignes_train_regles23.jsonl \
  --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur \
  --sortie work/n4-sft-142m/q28-sft-regles23.pt
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python work/n4-sft-142m/eval_split.py \
  --modele work/n4-sft-142m/q28-sft-regles23.pt --device cuda \
  --jeu tenues_mots_tenus=work/n4-sft-142m/eval_regles_tenues_mots_tenus.jsonl \
  --jeu vues_mots_tenus=work/n4-sft-142m/eval_regles_vues_mots_tenus.jsonl \
  --jeu tenues_mots_vus=work/n4-sft-142m/eval_regles_tenues_mots_vus.jsonl \
  --jeu vues_mots_vus=work/n4-sft-142m/eval_regles_vues_mots_vus.jsonl \
  --sortie work/n4-sft-142m/eval-split-regles23.json
```

## 7. Verdict

- **Négatif net** : 2 règles vues à 20/20 et 98/98 exact ; **2 règles tenues à 0/20 et 0/98**
  (zéro-shot) — aucun transfert de règle.
- **Contrôles** : base 0 partout ; modèle toutes règles 16/20, 19/20, 98/98, 98/98.
- **Conséquence** : chaque règle a besoin de ses exemples (ou d'une architecture qui factorise
  règle et donnée) ; prochaine action N4 : soit curriculums par règle, soit représentation
  séparée — et ne pas compter sur le zéro-shot.
