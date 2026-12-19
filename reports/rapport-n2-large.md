# N2 142 M sur corpus propre élargi — verdict négatif nommé

> **Chiffre** : val 1 024 **3,0255**, test **3,0011** — aucun gain vs la référence 2,6835 / 2,7368 (**+0,3420** en val, +0,2643 en test).
> **Mesure** : `tools/porte-n2.sh work/nuit-1218/n2-large/142m_large_8k.pt --mode mesure --json work/nuit-1218/n2-large/mesure-large.json` (déterminisme identique, permutation 257,6271) ; courbe `eval_longueurs.py --rope` : L128 3,3908, L256 3,1792, L512 3,0976, L1024 3,0255.
> **Dispositif** : 142 M q28, RoPE 512, 8 000 pas, lr 1e-4, graine 1, init q28, sur `data/corpus_propre_large/train.txt` (29,06 Mo, 297 715 passages, canal, contamination 0 val/test) ; évaluation sur `data/corpus_propre/{val,test}.txt` inchangés.
> **Contrôle négatif** : permutation 257,6271 (> 100) sensible, déterminisme identique (3,0255 = 3,0255), contamination 0 ; **alerte : test ≤ val** (split à vérifier).
> **Ce qui pourrait le rendre faux** : le split (test < val) ; l'étude change le volume ET les époques (~1,1 vs ~10) ET le mélange de domaines ; un seul seed ; contrôle de contamination exact seulement.
> **Limites** : corpus_litt_propre non revérifié, un seed, un lr, PPL ≠ lecture, mètre CUDA-only, pas de preuve volume vs pas.
> **Prochaine action** : égaliser les époques ou le mélange (contrôle volume seul) et évaluer sur `corpus_litt_propre/val.txt` ; vérifier le split val/test.
> **Fichiers** : `reports/rapport-n2-large.md`, `reports/n2-large.json` ; sources `work/nuit-1218/n2-large/*`, pré-enregistrement `work/nuit-1218/prereg-n2-large.md`, corpus `reports/rapport-corpus-propre-large.md`.
> **Verdict** : négatif nommé — la val monte de +0,3420 ; aucun seuil appliqué (mode mesure).

## Le résultat

Pré-enregistrement : [`work/nuit-1218/prereg-n2-large.md`](../work/nuit-1218/prereg-n2-large.md).
Corpus propre élargi : [`reports/rapport-corpus-propre-large.md`](rapport-corpus-propre-large.md) (référencé, non réécrit :
29 057 860 o, 297 715 passages, contamination 0/2 814 en val et en test, canal même format).

La question était : le levier « corpus propre plus large » (29,06 Mo, 8,95×) abaisse-t-il la porte N2 à budget
de 8 000 pas égal ? La réponse mesurée est **non** : la val passe de 2,6835 à **3,0255** (+0,3420, soit +12,7 %)
et le test de 2,7368 à **3,0011** (+0,2643). Le seuil scientifique (< 2,5) reste loin.

| grandeur | référence (`data/corpus_propre`, 3,24 Mo) | large (`data/corpus_propre_large`, 29,06 Mo) | écart |
|---|---:|---:|---:|
| train (octets) | 3 244 858 | 29 057 860 | ×8,95 |
| passages | 35 732 | 297 715 | ×8,33 |
| époques vues (32,77 Mo / train) | ~10,1 | ~1,13 | — |
| pas | 8 000 | 8 000 | 0 |
| val 1 024 | **2,6835** | **3,0255** | **+0,3420** |
| test 1 024 | 2,7368 | 3,0011 | +0,2643 |
| permis. 1 024 (graine 0) | — | 257,6271 | sensible |
| déterminisme | — | identique (3,0255 = 3,0255) | vrai |
| perte finale (sidecar) | — | 1,1248 | — |
| PPL val sidecar (32768 j) | — | 2,8209 | — |

Courbe de longueur du point large (`work/nuit-1218/n2-large/courbe-large.json`) :
L128 **3,3908** · L256 **3,1792** · L512 **3,0976** · L1024 **3,0255** — décroissance
monotone, cohérente avec RoPE, sans anomalie de longueur.

## Dispositif

- Architecture et recette de `work/n2-clean-nuit/142m` : 141 935 400 paramètres, dim 896, expert-hidden
  896, RoPE seq/window 512, lot 8, lr 1e-4, graine 1, init `work/nuit-26-11/q28.pt`, 8 000 pas.
- Données : `data/corpus_propre_large/train.txt` + `train.canal` (29 057 860 o, 297 715 passages,
  mélange 11,2 % dépôt / 52,8 % littérature / 36,1 % wiki, contamination exacte 0 val/test).
- Évaluation sur `data/corpus_propre/{val,test}.txt` inchangés (sha256 val `d9ffb0bb…`, test `566d467e…`,
  conformes dans `mesure-large.json`), mètre `work/n2ac/eval_longueurs.py --rope` (8 lots × 16 fenêtres,
  canal fourni). Entraînement : 5 469,3 s ; mesure : 58,8 s.
- Point : `work/nuit-1218/n2-large/142m_large_8k.pt`, sha256 `8267523073…937a`, 567 785 311 o ;
  `reference: false` (HORS RÉFÉRENCE attendue `c1203b2a…`), `mode: mesure`, aucun seuil appliqué.

## Contrôles

- **Permutation** (graine 0, même canal) : **257,6271** > seuil 100 → mètre sensible à l'ordre ; le 3,0255
  n'est donc pas un artefact de tokenisation/canal.
- **Déterminisme** : val 1 024 = **3,0255** et val bis = **3,0255** (14,9 s / 14,2 s) → identique.
- **Split / test ≤ val** : test **3,0011** ≤ val **3,0255** → **alerte** `porte-n2` (`test (3,0011) ≤ val (3,0255) :
  vérifier le split`) ; `test_superieur_val: false`. À nommer : soit bruit d'échantillonnage (8 lots × 16 fenêtres),
  soit proximité/dérive entre val et test ; le verdict ne dépend pas de ce point (la val monte de toute façon).
- **Contamination** : 0/2 814 val et 0/2 814 test (exacte, fenêtre 128 o + ligne ≥ 64 o), val sha256 conforme ;
  `contamination_val: 0.0` dans `mesure-large.json`.
- **Seuils** : non appliqués (mode mesure) — `seuils_appliques: false`, `anomalies: []`.

## Ce qui pourrait rendre ce résultat faux

1. **Confusion volume / époques** : à 8 000 pas, la référence voit ~10,1 époques et le large ~1,13 ;
   la comparaison ne teste pas « plus de volume à époques égales », elle teste un corpus 9× plus grand
   vu **une seule fois**. Un sous-entraînement du large expliquerait le +0,3420 sans condamner le volume.
2. **Confusion volume / domaines** : le mélange déplace le domaine (52,8 % littérature, 36,1 % wiki,
   11,2 % dépôt) alors que val/test restent `data/corpus_propre` ; un effet de décalage de domaine
   (au moins autant qu'un effet de volume) est possible.
3. **Split anormal** : test < val peut signaler un val/test non indépendants ou un tirage particulier ;
   à vérifier avant de conclure sur toute marge fine.
4. **Contrôle exact seulement** : paraphrases et fragments < 128 o hors ligne ≥ 64 o ne sont pas couverts ;
   la contamination n'est établie que pour l'exact.
5. **Un seul seed, un seul lr** : pas de barre d'erreur ; l'écart de +0,3420 est grand mais non répliqué.

## Limites (non testé)

- Nombre d'époques non égalisé (1,13 vs 10,1) et pas de preuve isolant volume vs pas.
- Mélange de domaines non isolé (aucun contrôle « large sous-échantillonné » ou « domaines appariés »).
- Un seul seed (graine 1), un seul lr (1e-4) ; pas de réplication.
- `data/corpus_litt_propre/val.txt` (probe littérature tenu à l'écart) **non revérifié** sur ce point.
- PPL ≠ lecture (règle du miroir) ; mètre CUDA-only ; le point n'est pas la référence active ; pas de
  comparaison aux autres probes OOD (anglais, wikitext2).
- Le pré-enregistrement prévoyait le cas « val ne baisse pas » : verdict **négatif nommé**.

## Prochaine action

1. Vérifier le split `data/corpus_propre/{val,test}` (indépendance, tirage, écart de 0,0244) avant de
   réutiliser l'alerte test ≤ val.
2. Tester le volume **à époques égales** : soit ~71 000 pas sur le large (10 époques, coûteux), soit
   un contrôle à budget égal en octets vus sur un sous-échantillon apparié du large (mélange de domaines
   contrôlé) ; ensuite seulement conclure sur le levier volume.
3. Évaluer aussi sur `data/corpus_litt_propre/val.txt` (probe à tenir à l'écart) et répliquer avec un
   2e seed pour obtenir une barre d'erreur.

## Fichiers de la fiche

- `reports/rapport-n2-large.md` (cette fiche)
- `reports/n2-large.json` (JSON strict, `allow_nan=False`, sans NaN/Infinity)
- Sources : `work/nuit-1218/n2-large/{mesure-large.json,courbe-large.json,142m_large.log,mesure-large.log,courbe-large.log}`,
  `work/nuit-1218/prereg-n2-large.md`, `reports/rapport-corpus-propre-large.md`.
