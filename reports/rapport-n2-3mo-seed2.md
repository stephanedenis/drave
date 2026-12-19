# N2 3mo graine 2 + validation appariée — le négatif se reproduit, le split n'explique pas tout

**Ligne N2** · **Verdict** : ❌ **négatif confirmé** — le run 3mo graine 2 donne **val 3,6374 / test 3,6001** (graine 1 : 3,5783 / 3,5716), **0/2 < 2,5** et pire que large (3,0255 / 3,0011) ; test ≤ val aux deux graines. Sur validation appariée littérature/wiki/mix (L1024), 3mo seed1 = **3,8841 / 3,6316 / 3,8818**, seed2 = **3,9273 / 3,6914 / 3,9727** — pires que large (**3,1746 / 2,6982 / 3,0026**) et très loin de la porte ; le sur-apprentissage du sous-corpus n'est ni une graine ni un pur artefact du split dépôt.
- **Chiffre** : seed2 val **3,6374**, test **3,6001**, permutation **1 424,9383** (seuil 100), déterminisme vrai ; seed1 val 3,5783 / test 3,5716 / permutation 1 353,4991 ; val appariée L1024 : 3mo seed2 **3,9273 / 3,6914 / 3,9727** vs large **3,1746 / 2,6982 / 3,0026** vs référence dépôt **30,686 / 9,2688 / 18,5614**.
- **Mesure** : `work/nuit-1218/lancer_n2_3mo_seed2.sh` — `entrainer_rope.py` 142 M q28 RoPE, corpus `data/corpus_propre_large_3mo/` 3,24 Mo, seq/window 512, lot 8, lr 1e-4, **graine 2**, 8 000 pas (5 891,9 s), init `work/nuit-26-11/q28.pt` ; `porte-n2.sh --mode mesure` ; `eval_longueurs.py --rope --val data/corpus_propre` ; évals appariées `work/nuit-1218/n2-3mo/{val-litt,val-wiki,val-mix}` (180 224 o chacune + canal).
- **Dispositif** : même recette que la graine 1, seul changement la graine ; validations appariées construites à partir des val littérature et wiki indépendantes (mélange 50/50 pour mix), évaluées avec le même mètre pour seed1/seed2/large/référence ; JSON strict [`n2-3mo-seed2.json`](n2-3mo-seed2.json).
- **Contrôle négatif** : déterminisme vrai (2 passes), permutation 1 424,9 ≫ 100, test ≤ val signalé par `porte-n2` aux deux graines (val/test = dépôt, sous-corpus = 11,16 % dépôt, littérature 52,77 %, wiki 36,07 %) ; comparaison au modèle large de même recette (3,0255/3,0011, val appariée 3,1746/2,6982/3,0026) ;
- **Ce qui pourrait le rendre faux** : la val appariée est un échantillon de 180 ko par domaine (pas un gold de domaine) ; deux graines seulement ; PPL ≠ lecture ; pas de nouveau mélange/architecture testé.
- **Limites** : sous-corpus 3,24 Mo, 10,1 époques ; val/test dépôt ; le run ne teste pas « 29 Mo × 10 époques » ; pas de gold humain.
- **Prochaine action** : payer la dette de domaine (mélange réel, sous-corpus plus grand ou curriculum) avant de re-tester la porte propre < 2,5 ; **ne pas relancer 3mo** ; palier 1 v4 non validé (reste 0,1835 sur la porte propre).
- **Fichiers** : [`rapport-n2-3mo-seed2.md`](rapport-n2-3mo-seed2.md) · [`n2-3mo-seed2.json`](n2-3mo-seed2.json) · pré-enregistrement `work/nuit-1218/prereg-n2-3mo-seed2.md` ; rapports amont [`rapport-n2-3mo.md`](rapport-n2-3mo.md), [`rapport-n2-large.md`](rapport-n2-large.md), [`rapport-n2-seeds-n5.md`](rapport-n2-seeds-n5.md).

## Tableau comparatif (porte-n2 et validations appariées)

| modèle | val (dépôt) | test (dépôt) | val-litt L1024 | val-wiki L1024 | val-mix L1024 |
|---|---:|---:|---:|---:|---:|
| référence active (dépôt) | 2,6835 | 2,7368 | 30,686 | 9,2688 | 18,5614 |
| large (29 Mo mixte) | 3,0255 | 3,0011 | 3,1746 | 2,6982 | 3,0026 |
| 3mo seed1 | 3,5783 | 3,5716 | 3,8841 | 3,6316 | 3,8818 |
| **3mo seed2** | **3,6374** | **3,6001** | **3,9273** | **3,6914** | **3,9727** |

**Lecture.** Le mélange mixte du modèle large améliore massivement les domaines tenus à l'écart par rapport à la référence dépôt (30,7 → 3,17 sur littérature ; 9,27 → 2,70 sur wiki) ; le sous-corpus 3mo, lui, sur-apprend : il reste bien meilleur que la référence dépôt sur litt/wiki mais **nettement pire que large** sur les trois validations appariées et que la porte 2,5. Les deux graines donnent le même ordre, avec un léger dégradé seed2 (+0,04 à +0,09 sur les validations appariées). La piste « 3mo apparié » est **épuisée** : le problème est la diversité/volume du corpus ou l'objectif, pas le split seul.
