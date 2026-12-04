# N6.3 — le chef `v14` à 7 dhātu : le transfert de langue tient, et il est propre à l'article

> **Ligne de roadmap** : **N6.3** (les trois mondes, le port `v14`) · **Date** : 2026-12-04
> **Verdict** : ✅ **le chef tient sur des articles tenus à l'écart, et il traverse la langue.** Un
> modèle linéaire entraîné sur les états **anglais** de 30 articles prédit la signature V14 de ces
> articles depuis les états **français** : **R² +0,390** (7 dhātu, ACP 16) et **+0,293** (ACP 6),
> contre des nuls de **−0,110** et **−0,044** (**p 0,005** pour les deux) ; l'inverse (FR→EN) donne **+0,424 / +0,304**. Les
> **14 atomes** transfèrent aussi (**+0,357 / +0,231**). Surtout, le **contrôle d'appariement** — les
> états français testés contre une cible **mélangée** — tombe à **−0,116** (p 0,005) : le chef rend la
> cible **de l'article**, pas un thème moyen. Le port `v14` n'est donc pas une sonde : c'est un
> **lecteur de contenu qui traverse FR↔EN**.
> **Dispositif** : les états `z` de `work/sonde-3b` (Qwen2.5-3B-Instruct, 30 articles de la DUDH,
> couche 30, moyenne des positions, 2 langues) et la cible V14 du texte **anglais** ; ridge
> (λ = 10) sur une ACP **apprise sur l'entraînement** (6 ou 16 composantes), standardisation et
> sous-espace appris sur l'entraînement puis appliqués au test ; laisser-un-dehors pour la langue
> identique ; 200 tirages pour chaque nul.
> **Contrôles** : nul de permutation des cibles (p 0,005), **appariement mélangé** (les états FR
> contre une cible permutée, p 0,005), deux lectures (ACP 6 et 16), deux cibles (7 dhātu, 14 atomes).
> **Ce qui pourrait le rendre faux** : voir § 4 — 30 articles, un seul modèle, la prémisse de la
> traduction (les deux textes partagent le contenu), une sonde linéaire.
> **JSON** : [`chef-v14-3b.json`](chef-v14-3b.json) · **Outil** : [`../tools/chef_v14_3b.py`](../tools/chef_v14_3b.py) ·
> **Précédent** : [`rapport-sonde-atomes-3b.md`](rapport-sonde-atomes-3b.md).

## 1. La question

La sonde N6.2 a montré que les 7 dhātu sont **décodables** dans `z` (R² +0,239, p 0,001, couche 30,
à travers la traduction). Mais une sonde laissée-un-dehors n'est pas un **chef** : la question de
N6.3 est de savoir si un modèle linéaire **entraîné** rend la cible sur des articles qu'il n'a jamais
vus, et s'il **transfère** d'une langue à l'autre. Le port `v14` doit lire le français et rendre les
atomes de la même matière.

## 2. Le dispositif

| pièce | choix | pourquoi |
|---|---|---|
| états | `z` de Qwen2.5-3B, couche 30, moyenne des positions | la couche où la sonde culmine |
| langues | EN et FR, 30 articles appariés | la traduction est le test |
| cible | V14 du texte **anglais** (sac d'atomes) | l'instrument fort |
| réduction | ACP **apprise sur l'entraînement**, standardisation idem | le test ne doit pas voir sa propre distribution |
| évaluations | LOO (langue identique), EN→FR, FR→EN | la référence et le transfert |
| nuls | cibles permutées (200), **appariement mélangé** (200) | le hasard et le thème |

**Le piège corrigé.** La première version standardisait le test avec ses **propres** statistiques :
en EN→FR, les états des deux langues n'ont ni la même moyenne ni le même écart-type, et le R² tombait
à **−17** (le décalage de distribution, pas la sémantique ; première version non conservée). La standardisation et l'ACP sont
maintenant **apprises sur l'entraînement** et appliquées au test.

## 3. Résultats

| cible | ACP | LOO EN | EN→FR | nul (p) | FR→EN | appariement mélangé (p) |
|---|---:|---:|---:|---:|---:|---:|
| **7 dhātu** | 16 | +0,084 | **+0,390** | −0,110 (0,005) | **+0,424** | −0,116 (0,005) |
| 7 dhātu | 6 | +0,216 | +0,293 | −0,044 (0,005) | +0,304 | −0,095 (0,005) |
| **14 atomes** | 16 | −0,045 | **+0,357** | −0,112 (0,005) | +0,439 | −0,105 (0,005) |
| 14 atomes | 6 | +0,058 | +0,231 | −0,043 (0,005) | +0,245 | −0,072 (0,005) |

*R² sur 30 articles ; le LOO est la moyenne des R² laissés-un-dehors ; le transfert entraîne sur les
30 états d'une langue et teste sur les 30 de l'autre ; le nul permute les cibles 200 fois.*

**Lecture.**

1. **Le transfert tient, et il est fort.** +0,390 (7 dhātu, ACP 16) et +0,424 dans l'autre sens : un
   chef linéaire entraîné sur une langue rend la cible de l'autre. Le port `v14` est viable.
2. **Le contrôle d'appariement tranche.** Contre une cible **mélangée**, le même chef tombe à
   **−0,116** : il rend la cible **de l'article**, pas un thème moyen de la DUDH. C'est le contrôle
   que la sonde N6.2 n'avait pas.
3. **Le grain fin transfère aussi.** Les 14 atomes ne sont pas un bruit : +0,357 (ACP 16). Le
   décodage « partiel » du grain fin (LOO −0,045 à ACP 16) venait du **manque de points** (n = 30,
   p = 2048), pas de l'absence d'information — le transfert, qui teste sur 30 articles distincts,
   le montre.
4. **ACP 16 > ACP 6 en transfert, l'inverse en LOO.** Le LOO sur 30 points sur-ajuste dès que le
   sous-espace grandit ; le transfert, avec un test séparé, en profite. C'est un argument pour
   évaluer un chef sur des articles tenus à l'écart, pas en LOO.

## 4. Ce qui pourrait le rendre faux

1. **30 articles, un seul modèle** : le R² de transfert a une variance ; un autre modèle ou un autre
   corpus déplacerait les valeurs (pas nécessairement le signe).
2. **La prémisse de la traduction** : les textes FR et EN partagent le contenu ; le chef peut lire ce
   contenu commun plutôt que « les atomes ». Le contrôle d'appariement écarte le thème moyen, pas
   cette prémisse — un test sur un texte FR **sans** traduction anglaise manque.
3. **La cible est un sac lexical** (décomposeur anglais) : elle mesure une projection de surface.
4. **La sonde est linéaire** : un code non linéaire serait invisible.
5. **Le natif n'est pas testé** : le chef est entraîné sur les états d'un 3B, pas sur `drave-n0`.

## 5. Suite

1. **Un texte français sans traduction** : la cible manque (l'instrument est anglais) ; construire une
   cible V14 française (l'artefact N6.3a) et refaire le transfert.
2. **Le chef dans le natif** : entraîner le même chef sur les états du natif et mesurer le transfert
   FR→EN.
3. **Le banc à trois colonnes** : le chef `v14` à 7 dhātu comme port du contrat RSN, mesuré sur la
   colonne F (degrés, `inconnu` calibré).
