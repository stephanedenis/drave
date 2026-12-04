# La sonde des atomes sur Qwen2.5-3B — le grain grossier passe, le grain fin à moitié

> **Ligne de roadmap** : **N6.2** (les trois mondes) · **Date** : 2026-12-03
> **Verdict** : 🟡 **positif au grain grossier, partiel au grain fin.** Les **7 dhātu** agrégés sont décodables linéairement de `z`, aux couches moyennes et profondes, **des deux côtés** : A (EN→EN) R² **+0,216** (nul −0,119, p **0,001**, couche 30) et B (FR→EN) R² **+0,239** (nul −0,118, p **0,001**, couche 30). Les **14 atomes** ne le sont que partiellement : le vecteur complet plafonne à R² **+0,110** (A, couche 0 = embeddings) et **+0,066** (B, couche 6) ; un noyau de 4 atomes est positif aux couches 6–36 dans les deux sondes (⊗, ⊞, ◇, №), ∆ l'est partout et ∃ à presque toutes ; ∼, ↗, ⧖, λ, ≍ et ≡ restent négatifs ou instables, ⊙ et ⊕ par intermittence.
> **Ce que cela change** : le nul du natif n'était pas une propriété de `z` en général. Un 3B porte la structure V14 **grossière**, et elle **traverse la traduction** : un chef linéaire `v14` est viable pour les 7 dhātu, pas pour les 14 atomes.
> **Contrôle de la table** : la table 14 → 7 bat 400 regroupements aléatoires de même taille à partir de la couche 12 (p 0,0025–0,055), pas à la couche 0 (p 0,26–0,32) — la structure est **construite par la profondeur**, pas un effet de fréquence (§ 4 bis).
> **Dispositif** : 30 articles de la DUDH ; cible = signature V14 du texte **anglais** (décomposeur à graphe, 7 542 mots, MWE contournés) ; lecture `z` = moyenne des états cachés hors padding ; fenêtre **192 octets** ; couches **0 6 12 18 24 30 36** ; ridge LOO (λ = 10) sur les **6** premières ACP ; **1 000** permutations des cibles.
> **Contrôles** : autotest du banc (signal R² **+0,907**, p 0,001 ; bruit **−0,107**, p 0,355), permutation (incluse), décalage de la cible (i+1), sensibilité k × λ.
> **JSON** : [sonde-atomes-3b.json](sonde-atomes-3b.json) · **Outil** : [../tools/sonde_atomes_qwen.py](../tools/sonde_atomes_qwen.py) · **Précédent** : [rapport-sonde-atomes.md](rapport-sonde-atomes.md) · **Théorie** : [../docs/theorie/trois-mondes.md](../docs/theorie/trois-mondes.md).

## 1. La question et le dispositif

N6.2 avait mesuré, sur le natif de 11 M (`mix1024-60k`), que `z` ne décode pas les 14 atomes : R² −0,045 (nul −0,115, p 0,067) sur le texte vu, −0,099 (p 0,334) à travers la traduction. Le nul vient-il du **modèle** (34 M), de la **lecture** (`z`), ou de la **cible** (un sac d'atomes) ? On refait la sonde sur **Qwen2.5-3B-Instruct** (36 couches, hidden 2048) en changeant trois choses : plusieurs couches, une cible plus grossière, deux lectures.

| pièce | choix | pourquoi |
|---|---|---|
| modèle | Qwen2.5-3B-Instruct, bf16, `cuda:0` | 3B au lieu de 11 M ; 36 couches à sonder |
| source / cible | FR et EN → V14 du texte **anglais**, fenêtre 192 o | la traduction est la question ; la même langue est le contrôle |
| cible 2 | 7 dhātu via `MAPPING` de `dhatu_v14.py` | plus grossière, donc plus de puissance à n = 30 |
| lecture | `z` = moyenne hors padding ; dernier token | `z` est la lecture du protocole ; le dernier token teste la localité |
| sonde | ridge LOO sur 6 ACP ; 1 000 permutations | n = 30, p = 2048 : sans réduction, un ridge interpole |

Les 30 articles sont appariés FR/EN ; les fenêtres font 13–40 tokens anglais, 19–53 français. La cible est calculée **une seule fois** par article, sur l'anglais, puis réutilisée par A et B. Elle est dominée par ∃ (0,381) et ⊙ (0,144) ; ≍ et ≡ y sont quasi constants.

## 2. La courbe par couche (le résultat principal)

R² moyen (p) par couche, lecture `z` ; nul moyen −0,113 à −0,122, écart-type 0,045 à 0,075 ; p minimal possible 0,001 avec 1 000 permutations.

| couche | A — 14 atomes | B — 14 atomes | A — 7 dhātu | B — 7 dhātu |
|---:|---:|---:|---:|---:|
| 0 (embeddings) | **+0,110** (0,001) | −0,030 (0,036) | +0,169 (0,001) | +0,011 (0,034) |
| 6 | +0,043 (0,002) | **+0,066** (0,002) | +0,132 (0,001) | +0,151 (0,001) |
| 12 | +0,067 (0,001) | +0,044 (0,002) | +0,207 (0,001) | +0,162 (0,001) |
| 18 | +0,002 (0,009) | +0,030 (0,004) | +0,112 (0,002) | +0,130 (0,002) |
| 24 | −0,017 (0,016) | +0,036 (0,001) | +0,077 (0,006) | +0,161 (0,001) |
| 30 | +0,058 (0,001) | +0,059 (0,003) | **+0,216** (0,001) | **+0,239** (0,001) |
| 36 | +0,028 (0,002) | +0,013 (0,006) | +0,142 (0,001) | +0,164 (0,001) |

1. **7 dhātu : le signal culmine à la couche 30 et, pour B, se construit avec la profondeur.** A passe de +0,169 (L0) à +0,216 (L30) ; B de +0,011 (L0) à +0,239 (L30) : pour B, la structure est **construite entre les couches 0 et 6** (0,011 → 0,151), pas dans les embeddings.
2. **14 atomes : pas de gain avec la profondeur.** A culmine à la **couche 0** (+0,110), sur la moyenne des embeddings — un sac lexical ; B culmine à la couche 6 (+0,066). La moyenne des 14 R² est tirée vers le bas par les cibles de variance quasi nulle (≍ 3 × 10⁻⁸, ≡ 6 × 10⁻⁶).
3. **Meilleur R² global : B / 7 dhātu / couche 30, +0,239**, ~5 écarts-types au-dessus du nul (σ = 0,066 au point). Ce n'est pas un plateau isolé : les couches 6 à 36 sont toutes à p ≤ 0,006 (A) et p ≤ 0,002 (B).

## 3. Les deux sondes et la traduction

- **A (EN→EN)** : le modèle lit le texte qu'il voit. 7 dhātu +0,216 à L30 ; 14 atomes +0,110 à L0 seulement : le contrôle lexical est positif au grain grossier, surface au grain fin.
- **B (FR→EN)** : cible anglaise, état français. R² **+0,239** à L30 pour les 7 dhātu, **au moins aussi fort que A** (+0,216) : **la structure V14 grossière traverse la traduction**.
- **14 atomes, B** : +0,066 à L6, +0,059 à L30. Même noyau qu'en A : ⊗ (0,453), ∆ (0,319), ◇ (0,292), ⊞ (0,216), ∃ (0,212), № (0,192) à L30 ; ∼, ↗, ⧖, λ, ≍, ≡ restent négatifs. Les 7 dhātu positifs à L30 en B : COMM +0,426, ITER +0,192, TRANS +0,453, DECIDE +0,328, LOCATE +0,198, GROUP +0,256, SEQ −0,182 — six sur sept.
- **Dernier token** : aucun signal (meilleur R² −0,010, p 0,076 pour A/7 dhātu ; le reste p > 0,13). L'information est **distribuée sur les positions**, pas concentrée à la fin.

## 4. Les contrôles

| contrôle | résultat | lecture |
|---|---|---|
| autotest du banc | signal R² **+0,907** (p 0,001) ; bruit **−0,107** (p 0,355) | le banc retrouve un signal connu et pas le bruit |
| permutation des cibles | 1 000 par sonde ; p = 0,001 (plancher) ; couches 6–36 à p ≤ 0,006 | le nul est celui du banc, pas une formule |
| décalage (cible de i+1) | 7 dhātu, L30 : A **−0,266** (p 0,990), B **−0,205** (p 0,906) ; 14 atomes : −0,179 (p 0,913) / −0,133 (p 0,619) | au niveau du nul, voire en dessous : pas de signal |
| sensibilité k × λ (L12, L30) | 7 dhātu : +0,09 à +0,25 (λ = 10), +0,06 à +0,10 (λ = 100) ; chute à λ = 1 pour k ≥ 8 (+0,03 à +0,11, et négatif pour les 14 atomes) | le résultat vit dans une plage de λ, pas d'un point |
| agrégation 14 → 7 | partition complète, 7 groupes (2, 1, 1, 3, 2, 4, 1) | la cible grossière est exacte |

Le décalage tombe **sous** le nul moyen de permutation (−0,118) : c'est un appariement structuré, pas un tirage aléatoire ; aucune décodabilité positive n'apparaît (p ≥ 0,12 partout, et ≥ 0,42 pour la lecture moyenne dès la couche 12).

### 4 bis. La table est-elle spéciale ? (contrôle ajouté le 03/12)

La cible 7 est une **projection linéaire** de la cible 14 : un regroupement en 7 dimensions peut être plus lisible simplement parce qu'il débruite, sans que la table a priori soit la bonne. Contrôle : **400 regroupements aléatoires** des 14 atomes en 7 groupes de **même taille** (2, 1, 1, 3, 2, 4, 1), même sonde, même couche (`tools/table_14_7_controle.py`, [JSON](sonde-atomes-3b-table.json)).

| couche | A : table | A : hasard | p_table | B : table | B : hasard | p_table |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | +0,169 | +0,142 ± 0,054 | 0,322 | +0,011 | −0,021 ± 0,049 | 0,259 |
| 6 | +0,132 | +0,070 ± 0,042 | 0,060 | +0,151 | +0,080 ± 0,049 | 0,075 |
| 12 | +0,207 | +0,099 ± 0,044 | **0,008** | +0,162 | +0,053 ± 0,045 | **0,013** |
| 18 | +0,112 | +0,010 ± 0,043 | **0,010** | +0,130 | +0,030 ± 0,046 | **0,010** |
| 24 | +0,077 | +0,010 ± 0,043 | 0,055 | +0,161 | +0,063 ± 0,048 | **0,020** |
| 30 | +0,216 | +0,094 ± 0,046 | **0,008** | +0,239 | +0,094 ± 0,057 | **0,005** |
| 36 | +0,142 | +0,056 ± 0,043 | **0,018** | +0,164 | +0,022 ± 0,060 | **0,003** |

**Lecture.** À la couche 0, la table ne fait pas mieux qu'un regroupement au hasard (p 0,32 / 0,26) : le signal de surface est la fréquence lexicale, et n'importe quelle agrégation la lit. À partir de la couche 12, la table observée bat les regroupements aléatoires (p 0,0025–0,055 ; A/L24 = 0,055) — et la tendance est **globale, non monotone** avec la profondeur. C'est ce qu'on attend d'une structure **construite** par le réseau : la surface a les mots, la profondeur a la table.

**Réserves.** 14 tests non corrigés (7 couches × 2 sondes) : au seuil de Bonferroni 0,0036, seul le point L36/B (0,0025) passe ; l'argument est la **tendance**, pas un point. Les regroupements gardent les tailles de la table ; une table de tailles différentes n'est pas testée, et 400 tirages ne résolvent pas un p en dessous de 0,0025. (Un premier passage à 500 tirages avait donné les mêmes conclusions ; c'est 400 que le JSON et la commande de reproduction portent.)

## 5. Ce qui pourrait rendre cette fiche fausse

1. **n = 30, k = 6 ACP, 56 tests non corrigés** (7 couches × 2 lectures × 2 cibles × 2 sondes). Un R² de 0,24 reste modeste ; le p = 0,001 est le plancher de 1 000 permutations. L'argument est la **largeur** de l'effet (couches 6–36), pas un test isolé.
2. **La sonde est linéaire** : un code non linéaire (produit, seuil, attention) serait invisible ; le nul ne dit rien contre un décodage par PLS ou par forêt.
3. **La fenêtre de 192 octets** : la cible est le sac d'atomes d'un préfixe (13–40 tokens anglais), et la coupure au dernier espace n'aligne pas FR et EN en mots.
4. **La cible est un sac lexical** : le B +0,239 peut refléter un thème ou un registre partagé par les traductions (droits, loi, personnes) plutôt que les atomes comme sens. Il manque un contrôle de **paraphrase** (même article reformulé) et un appariement FR aléatoire.
5. **Le modèle n'est pas le natif** : Qwen2.5-3B-Instruct est un modèle de dialogue, surtout anglais et chinois ; le français est hors du cœur de sa distribution et le texte est tokenisé sans gabarit de conversation. Le résultat vaut pour **ce** modèle.
6. **λ = 10 est un choix** : k ≥ 8 avec λ = 1 s'effondre (surapprentissage) ; un autre λ déplacerait les valeurs, pas le signe de B pour λ ∈ {10, 100}.
7. **Le vecteur des 14 atomes est presque dégénéré** : ≍ et ≡ sont quasi constants, quatre autres très rares ; leur R² est du bruit numérique. La moyenne des 14 R² est pessimiste ; la médiane et le R² par atome sont les lectures justes.

## 6. Limites

Une seule taille (3B), un seul modèle, un seul corpus (30 articles), un seul instrument (MWE désactivés : 57 expressions perdues), une seule lecture agrégée (`z`), aucune mesure de sortie. C'est une **présence linéaire partielle**, pas une preuve d'usage : le modèle peut porter les dhātu sans s'en servir pour prédire.

## 7. Suite

| action | pourquoi | mesure |
|---|---|---|
| N6.2b — sonde non linéaire et par token | le nul linéaire n'épuise pas la question | PLS / forêt sur les états sauvés (`work/sonde-3b/`) |
| N6.2c — contrôle de paraphrase | séparer thème et atomes | même article reformulé, cible inchangée |
| N6.3 — chef `v14` à 7 dhātu | le signal linéaire existe et traverse la traduction | R² > sonde, ou `inconnu` calibré |
| N6.3a — signature V14 française | la cible anglaise reste un détour | couverture et accord FR/EN |

Le prochain pas est **N6.2b** : les matrices `z` sont sauvées, la sonde non linéaire ne repaie pas l'inférence. Le verrou de N6.3 n'est plus « les atomes sont-ils là ? » mais « à quel grain, et pour quoi faire ? ».

## Reproduction

```bash
CUDA_VISIBLE_DEVICES=1 /home/stephane/Data13TB/stephane/gpu-env/bin/python tools/sonde_atomes_qwen.py \
  --articles 30 --fenetre 192 --couches 0 6 12 18 24 30 36 --permutations 1000 \
  --json reports/sonde-atomes-3b.json --sauver-etats work/sonde-3b/
# le contrôle de la table (§ 4 bis) : 400 regroupements aléatoires par couche
python3 tools/table_14_7_controle.py --etats work/sonde-3b --couches 0 6 12 18 24 30 36 \
  --tirages 400 --json reports/sonde-atomes-3b-table.json
```

47,0 s au total (13,7 s d'inférence), 3,086 G de paramètres en bf16 ; autotest seul : `python tools/sonde_atomes_qwen.py --autotest`.
