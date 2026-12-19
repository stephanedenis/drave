# N2 — Distillation native (50 000 séquences)

> **Statut** : en cours · **Priorité** : P1 · **Programme** : N · **Dépend de** : N1
> **Ligne de roadmap** : N2 · **Fiches de résultat** : `rapport-n2-200k`, `rapport-n2-r11`, `rapport-n2-fenetre`, `rapport-n2-production-fenetre`, `rapport-n2-distillation-native`
> **Résumé** : Faire tenir le natif sans professeur, sur 50 000 séquences, avec la porte < 2,5 de PPL.
> **Glossaire** : [distillation](../../theorie/glossaire/entrees/distillation.md) · [professeur / élève](../../theorie/glossaire/entrees/professeur-eleve.md) · [perplexité](../../theorie/glossaire/entrees/perplexite.md) · [BPE](../../theorie/glossaire/entrees/bpe.md).

## Le besoin

Le student plafonne à 2,708 et la porte < 2,5 n'est pas atteinte. Les 130–256 de contexte sont négatifs ; il faut décider si le levier est la donnée, la capacité ou la hiérarchie.

La **hiérarchie** (l'état de section) a été **écartée** : R11 ne la retient pas. Le levier mesuré le **03/11** est la **fenêtre entraînée** (RoPE) — 1 024 est la recette de production.

## L'état

Le budget est mesuré (N2.d) : 2,9355 → 2,8527, mais **sur un jeu contaminé à 32,8 %**. N2.h a
refait le mètre : corpus dédupliqué (−22,2 % de texte), split par chunks, **0 % de fuite** ; la
chaîne propre vaut **3,09** en domaine et **16,7** sur de la littérature jamais vue — le modèle de
N2 est un **spécialiste du dépôt**. La diversité française (moitié dépôt, moitié littérature)
ramène la littérature à **3,86** pour **+0,17** en domaine.

Depuis, deux mesures : le run de **200 000 pas** (1,02 Go) donne **3,1591 / 5,6056 / 7,2770 /
8,0018** (val_fr / littérature / anglais / wikitext2) ; la **fenêtre entraînée 1 024** donne
**2,4759 / 2,4373** au **grand corpus** — **sous 2,5** — et **2,7856** sur le **corpus propre**.
512 paie hors domaine, **2 048 ne paie pas** ; le compute ne remplace pas la fenêtre.

La **distillation native** a son **erratum** (04/11) : le gain de **0,14–0,18** était une **repondération** — la tête principale pesait 1 au lieu de 1/4 — ; à **parité stricte**, α = 0,9 ne gagne rien (**−0,030 / −0,009 / −0,004**), et la **repondération** vaut **−0,05**. La **paire propre de production** (α = 0 puis 0,9, 15 000 pas) est en cours : **α = 0** donne **1,014** de perte finale en **7 050 s** ; α = 0,9 tourne.

## La porte

PPL < 2,5 sur le **corpus propre**, tenu à l'écart par construction, avec le contrôle par
permutation et le même budget de calcul. L'élève honnête est passé de **3,09** à **2,7856** sur le
corpus propre (**0,29** de la porte) et **2,4759 / 2,4373** au grand corpus — **sous 2,5**.

## Contrôles négatifs

- jeu tenu à l'écart ; contrôle par permutation
- même budget de calcul entre tailles
- les négatifs 130–256 sont rejoués dans le même tableau

## Prochaine action

**La fenêtre est la recette ; la porte propre est à 0,1835.** **15/12** : le **142 M q28**
(init `work/nuit-26-11/q28.pt`, RoPE 512, 8 000 pas, lr 1e-4) donne **2,6835** val / **2,7368**
test (référence 2,7856 ; **−0,1021**, 36 % de l'écart comblé) ; contrôles : **142 M aléatoire
2,9612**, **142 M lr 2e-4 2,8170**, 34 M lr 1e-4 2,7551, 73 M aléatoire 2,8533, 73 M init palier 1
2,9303 — le **prior q28 + lr 1e-4** porte le gain, pas la taille seule ([fiche](../../../reports/rapport-n2-porte-propre-142m.md)).
Corpus propre plus large : **construit le 18/12** (`data/corpus_propre_large/train.txt` 29,06 Mo, 297 715 passages, canal, **contamination 0/2 814 val et 0/2 814 test**, doublons lignes 0 ; outil `tools/corpus_propre_large.py`, [fiche](../../../reports/rapport-corpus-propre-large.md)). **Run 18/12 sur le corpus large** : 142 M q28, 8 000 pas, lr 1e-4 = **négatif nommé** — val **3,0255**, test **3,0011** (+0,3420 val vs 2,6835 ; test ≤ val : alerte split) ; ~1,13 époque contre ~10,1 pour la référence, domaines mêlés (52,8 % littérature / 36,1 % wiki / 11,2 % dépôt) → volume, époques et domaines confondus ([fiche](../../../reports/rapport-n2-large.md)). Diagnostic 18/12 ([fiche](../../../reports/rapport-n2-large-diagnostic.md)) : split val/test **0 contamination ≥96 o** (172 shingles 64 o, 94 o LCS max), métriques hors modèle mixtes → pas de preuve robuste que test soit plus facile ; **sous-corpus apparié 3,24 Mo** (32 461 passages, canal, 0/2 814 val/test) prêt pour le run 8k. **Graines 1–5** ([fiche](../../../reports/rapport-n2-seeds-n5.md)) : val **2,6864 ± 0,0039**, test **2,7346 ± 0,0092**, 0/5 sous 2,5 (manque 0,1834) ; variabilité faible (24–48× plus petite que le manque). **Sous-corpus apparié 3,24 Mo** en cours de run 8k. **Sous-corpus apparié 3,24 Mo (10,1 époques)** : **négatif 3,5783 val / 3,5716 test** (+0,8948 vs référence, +0,5528 vs large) ; anomalie : sur-apprentissage après ~2 050 pas, 11,16 % de dépôt répété 10,1× alors que val/test sont du dépôt ; à investiguer ([fiche](../../../reports/rapport-n2-3mo.md)). Prochaine action : val appariée littérature/wiki, canal/fenêtres, second seed, puis **R1.2 à 1 024** et **N4**.

## Voir aussi

- [Programme N](../roadmap-n-natif.md#programme-n--le-natif-drvm-drave-n0-distillation)
- [Programme R, R1](../roadmap-r-lecteur.md#r1--la-fenêtre-native)
