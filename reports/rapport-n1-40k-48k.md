# N1 neural nat10 — continuation 40k/48k : 14/61 exact réel à 40k, 45/300 littérature à 48k

**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** — 40k atteint l'exact réel (14/61 = 22,95 %) et la littérature (42/300 > 32/300) ; 48k atteint la littérature (45/300) mais perd l'exact réel (11/61) ; aucun n'atteint l'externe > 33/500 ni le F1 réel > 0,5046.

- **Chiffre** : 40k — réel 14/61 exact (22,95 %, F1 0,4909, parse 61/61), littérature 42/300 (14,00 %, F1 0,4267, parse 300/300), externe 32/500 (6,40 %, F1 0,3620, parse 499/500), gabarits 200/200 (100,0 %) et 192/200 (96,0 %) ; 48k — réel 11/61 (18,03 %, F1 0,4724, parse 61/61), littérature 45/300 (15,00 %, F1 0,4336, parse 299/300), externe 27/500 (5,40 %, F1 0,3632, parse 498/500), gabarits 199/200 (99,5 %) et 195/200 (97,5 %).
- **Mesure** : évaluations greedy 0-shot (`--max-octets 320`) par `tools/n1_neural_rsn.py eval` sur les 5 jeux du rapport 10× (10 JSON complets `work/nuit-1218/n1/q28_nat10_{40k,48k}_*.json`, n = 61/300/500/200/200) ; référence 32k reprise sans réévaluation : `work/n1-neural/evals/q28_nat10_32k_*.json` (réel 11/61, F1 0,5046, parse 61/61 ; littérature 32/300, F1 0,3796 ; externe 33/500, F1 0,3544 ; gabarits 198/200 = 99,0 % et 193/200 = 96,5 %).
- **Dispositif** : q28 142 M ; 40k = init 32k, 8 000 pas, lot 4, maxlen 300, seed 1, lr 1e-5, `work/n1-naturel-10x/train_mix10.jsonl` (44 000 paires), 1 606,7 s ; 48k = init 40k, mêmes réglages sauf lr 5e-6, 1 209,9 s ; pré-enregistrement [`prereg-n1-40k-48k.md`](../work/nuit-1218/prereg-n1-40k-48k.md) (2026-12-18 18:55 EST, avant lancement).
- **Contrôle négatif** : gabarits ≥ 90 % exigés — obtenus 100,0/96,0 % (40k) et 99,5/97,5 % (48k), aucun oubli ; parse réel 61/61 pour les deux ; base 32k réutilisée (11/61, F1 0,5046) ; 0/61 phrase réelle retrouvée dans `train_mix10.jsonl` (normalisation NFC/minuscules/espaces, égalité et sous-chaîne > 25 car.) ; q28 sans SFT 0/61 (référence 10×, non rejoué) ; déterminisme non mesuré.
- **Ce qui pourrait le rendre faux** : effectifs faibles (écarts de 2–3/61 ou 3–13/300 possiblement du bruit), une seule graine, exact réel à 40k atteint par égalité au seuil (14/61) ; cibles = sorties du N1 classique (pas de gold humain), exact/F1 sensibles à la forme ; déterminisme non vérifié ; lr non balayé et même mélange continué.

## Résultats comparatifs (0-shot, sans réglage sur les tests)

| jeu | modèle | n | exact | taux exact | parse | taux parse | F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| 61 réelles | 32k (réf.) | 61 | 11 | 18,03 % | 61 | 100,0 % | 0,5046 |
| 61 réelles | 40k | 61 | **14** | **22,95 %** | 61 | 100,0 % | 0,4909 |
| 61 réelles | 48k | 61 | 11 | 18,03 % | 61 | 100,0 % | 0,4724 |
| littérature | 32k (réf.) | 300 | 32 | 10,67 % | 300 | 100,0 % | 0,3796 |
| littérature | 40k | 300 | 42 | 14,00 % | 300 | 100,0 % | 0,4267 |
| littérature | 48k | 300 | **45** | **15,00 %** | 299 | 99,67 % | **0,4336** |
| externe | 32k (réf.) | 500 | 33 | 6,60 % | 498 | 99,6 % | 0,3544 |
| externe | 40k | 500 | 32 | 6,40 % | 499 | 99,8 % | 0,3620 |
| externe | 48k | 500 | 27 | 5,40 % | 498 | 99,6 % | 0,3632 |
| gabarits random | 32k (réf.) | 200 | 198 | 99,0 % | 200 | 100,0 % | 0,9973 |
| gabarits random | 40k | 200 | 200 | 100,0 % | 200 | 100,0 % | 1,0000 |
| gabarits random | 48k | 200 | 199 | 99,5 % | 200 | 100,0 % | 0,9991 |
| gabarits lexical | 32k (réf.) | 200 | 193 | 96,5 % | 200 | 100,0 % | 0,9790 |
| gabarits lexical | 40k | 200 | 192 | 96,0 % | 200 | 100,0 % | 0,9720 |
| gabarits lexical | 48k | 200 | 195 | 97,5 % | 200 | 100,0 % | 0,9843 |

- **40k vs 32k** : +3/61 exact réel (11 → 14), F1 réel −0,0137 (0,5046 → 0,4909) ; littérature +10/300 (32 → 42), F1 +0,0471 ; externe −1/500 (33 → 32), F1 +0,0076 ; gabarits random +1,0 pt, lexical −0,5 pt.
- **48k vs 32k** : exact réel inchangé (11/61), F1 réel −0,0322 (0,5046 → 0,4724) ; littérature +13/300 (32 → 45), F1 +0,0540 ; externe −6/500 (33 → 27), F1 +0,0088 ; gabarits random +0,5 pt, lexical +1,0 pt.
- **48k vs 40k** : −3/61 exact réel (14 → 11), F1 réel −0,0185 ; littérature +3/300 (42 → 45), F1 +0,0069 ; externe −5/500 (32 → 27), F1 +0,0012 ; gabarits random −0,5 pt, lexical +1,5 pt.

## Verdict pré-enregistré (critères fixés avant les runs)

| critère | 40k | 48k |
|---|---|---|
| exact réel ≥ 14/61 | ✅ **14/61** (seuil atteint par égalité) | ❌ 11/61 |
| F1 réel > 0,5046 (parse 61/61) | ❌ 0,4909 (parse 61/61 ✅) | ❌ 0,4724 (parse 61/61 ✅) |
| littérature > 32/300 | ✅ **42/300** | ✅ **45/300** |
| externe > 33/500 | ❌ 32/500 | ❌ 27/500 |
| **verdict par modèle** | **positif** (exact réel + littérature) | **positif** (littérature seule) |

**Verdict global** : **positif** au sens du pré-enregistrement (« positif si un des modèles 40k/48k atteint un des seuils ; sinon négatif nommé plateau »). **40k** atteint l'exact réel et la littérature, échoue au F1 réel et à l'externe. **48k** atteint la littérature seule, échoue à l'exact réel, au F1 réel et à l'externe. Il ne s'agit donc pas d'un plateau, mais d'un progrès partiel et non uniforme : **48k perd l'exact réel mais gagne la littérature**.

## Contrôles

- **Gabarits ≥ 90 %** : 40k random 200/200 (100,0 %), lexical 192/200 (96,0 %) ; 48k random 199/200 (99,5 %), lexical 195/200 (97,5 %) — tous ≥ 90 %, **aucun oubli** ; référence 32k 198/200 (99,0 %) / 193/200 (96,5 %).
- **Parse** : réel 61/61 (100 %) pour 40k et 48k ; littérature 300/300 (40k) et 299/300 (48k, 99,67 %) ; externe 499/500 (40k, 99,8 %) et 498/500 (48k, 99,6 %) ; gabarits 200/200 partout.
- **Base 32k** : réutilisée sans réévaluation (`work/n1-neural/evals/q28_nat10_32k_*.json`), conforme au pré-enregistrement (11/61, F1 0,5046, parse 61/61 ; 32/300 ; 33/500 ; 99,0 % / 96,5 %).
- **Déterminisme** : **non mesuré** (absent du pré-enregistrement et des sorties ; évaluations greedy uniques, pas de réexécution ni de comparaison de deux tirages).
- **Fuite des 61 phrases réelles** : **0/61** retrouvée dans `train_mix10.jsonl` (comparaison normalisée NFC/minuscules/espaces, égalité et sous-chaîne > 25 car.) — cohérent avec le corpus déjà exclu.
- **Contrôles négatifs de référence** (non rejoués ici) : q28 sans SFT 0/61 réel et 0/100 naturel ; sans mélange synthétique, gabarits oubliés à 10–13,5 %.

## Limites / ce qui pourrait le rendre faux

- **Une graine** (`seed 1`), une seule continuation : aucune variance ni intervalle de confiance ; les écarts de 2–3 items sur 61 et 3–13 sur 300 peuvent être du bruit.
- **Même mélange continué** (`train_mix10.jsonl`, 44 000 paires), sans nouvelles données ni normalisation ; 48k est initialisé depuis 40k (chaîne, pas deux modèles indépendants).
- **Learning rate non balayé** : 1e-5 pour 40k puis 5e-6 pour 48k, 8 000 pas fixes, sans sélection sur validation.
- **Cible = sorties du N1 classique**, pas de gold humain : l'exact stricte est sensible aux variantes de forme, le F1 mesure un accord partiel.
- **Arbitrage 48k** : perd l'exact réel (11/61 vs 14/61 à 40k et 11/61 à 32k ; F1 0,4724 vs 0,5046 à 32k) mais gagne la littérature (45/300, F1 0,4336 vs 32/300, F1 0,3796) et le F1 externe (0,3632 vs 0,3544) ; à expliciter avant toute intégration.
- **Externe non amélioré en exact** (32/500 à 40k, 27/500 à 48k, pour 33/500 à 32k) et littérature basse en absolu (14–15 % exact, F1 0,43).
- **Critère global 50 % exact / F1 0,5 non visé ici et toujours non atteint** ; le N1 classique reste le défaut.
- **Déterminisme non testé** ; base 32k non réévaluée ; contrôle q28 sans SFT repris de la référence sans réexécution.
- **Seuil 40k atteint par égalité** (14/61) : aucune marge ; gabarits sur 200 items (mouvements de 1–2 items dans le bruit).

## Fichiers et commandes

- **Pré-enregistrement** : [`../work/nuit-1218/prereg-n1-40k-48k.md`](../work/nuit-1218/prereg-n1-40k-48k.md) (référencé, non réécrit) ; **référence 32k** : [`rapport-n1-neural-naturel-10x.md`](rapport-n1-neural-naturel-10x.md).
- **JSON strict** : [`n1-40k-48k.json`](n1-40k-48k.json) (`json.dump(..., allow_nan=False)`).
- **Évaluations** : `work/nuit-1218/n1/q28_nat10_{40k,48k}_{reel64,naturel,externe,template_random,template_lexical}.json` ; checkpoints `work/nuit-1218/n1/q28_nat10_continue_mix_{40000,48000}.pt` ; lancement `work/nuit-1218/lancer_n1_40k_48k.sh`.
- **Commande d'éval** : `python3 tools/n1_neural_rsn.py eval --modele <ckpt> --data <jeu> --json <sortie> --max-octets 320 --device cuda` (gabarits avec `--limite 200`).
- **Aucun commit, aucun `git add`, aucun fichier existant modifié** ; seuls les deux livrables ont été créés.
