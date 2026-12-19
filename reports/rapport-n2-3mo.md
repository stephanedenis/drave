# N2 142 M sur sous-corpus apparié 3,24 Mo — négatif nommé, encore plus mauvais
> **Ligne de roadmap** : N2 · **Date** : 2026-12-19 · **Verdict** : négatif nommé — val 3,5783 / test 3,5716, plus mauvais que la référence (2,6835 / 2,7368) et que le large (3,0255 / 3,0011) ; branche pré-enregistrée 3 (mixte/indéterminé), anomalie à investiguer.
> **Chiffre** : val 1 024 **3,5783**, test **3,5716** ; écart **+0,8948** en val vs référence et **+0,5528** vs large ; test ≤ val (**−0,0067**, alerte split).
> **Mesure** : `bash tools/porte-n2.sh work/nuit-1218/n2-3mo/142m_3mo_8k.pt --mode mesure --json work/nuit-1218/n2-3mo/mesure-3mo.json` → val 3,5783 = val bis, test 3,5716, permutation 1 353,4991 (graine 0) ; courbe `eval_longueurs.py --rope` : L128 3,9363, L256 3,7265, L512 3,6321, L1024 3,5783.
> **Dispositif** : 142 M q28 (141 935 400 paramètres), RoPE, seq/window 512, lot 8, lr 1e-4, graine 1, init `work/nuit-26-11/q28.pt`, 8 000 pas = 32 768 000 octets vus ≈ 10,10 époques ; corpus `data/corpus_propre_large_3mo/train.txt` (3 244 855 o, 32 461 passages, mélange 11,16 % dépôt / 52,77 % littérature / 36,07 % wiki, canal fourni, contamination 0/2 814) ; évaluation sur `data/corpus_propre/{val,test}.txt` inchangés.
> **Contrôle négatif** : les deux branches pré-enregistrées échouent — val 3,5783 n'est ni proche de la référence (|Δ| 0,8948 > 0,15) ni dans ±0,05 du large (Δ 0,5528), et le garde-fou test > val échoue (3,5716 ≤ 3,5783) ; seuil < 2,5 non atteint (manque 1,0783 en val).
> **Ce qui pourrait le rendre faux** : l'écart est réel dans le mètre (déterminisme et permutation OK) mais son explication n'est pas établie — un seul seed, un seul lr ; la val/test est du dépôt alors que le sous-corpus n'en contient que 11,16 % (3 912 passages) répétés 10,1× ; sur-apprentissage visible au log ; qualité/mélange du sous-corpus, canal et fenêtres non écartés.
> **Limites** : 3mo ne teste pas « 29 Mo × 10 époques » ; un seul seed/lr ; pas de val hors dépôt ; contamination exacte seulement ; PPL ≠ lecture (miroir) ; mètre CUDA-only, config lue dans le sidecar non épinglée par le sha256 des poids.
> **Prochaine action** : investiguer l'anomalie 3mo (évaluer le même point sur une val littérature/wiki appariée ; comparer fenêtres/canal et la courbe de sur-apprentissage) et répliquer avec un autre seed avant de conclure sur le mélange de domaines.
> **Fichiers** : [`rapport-n2-3mo.md`](rapport-n2-3mo.md) · [`n2-3mo.json`](n2-3mo.json) ; sources `work/nuit-1218/n2-3mo/*` ; pré-enregistrement [`../work/n2-large-diagnostic/preregistrement.md`](../work/n2-large-diagnostic/preregistrement.md) ; rapports amont [`rapport-n2-large-diagnostic.md`](rapport-n2-large-diagnostic.md), [`rapport-n2-large.md`](rapport-n2-large.md), [`rapport-n2-seeds-n5.md`](rapport-n2-seeds-n5.md).

## Résultat

Le run N2 142 M sur le sous-corpus apparié `data/corpus_propre_large_3mo/` (3 244 855 o,
32 461 passages) reproduit exactement la recette de la référence et du large : 141 935 400
paramètres, 8 000 pas, seq/window 512, lot 8, lr 1e-4, graine 1, init q28. À 8 000 pas,
32 768 000 octets ont été vus, soit **10,0984 époques** du sous-corpus — exactement le même
nombre d'époques que la référence (3 244 858 o, 10,0984) et ~9× plus que le large
(29 057 860 o, 1,1277 époque). Le sidecar confirme `perte_finale` 1,0166 et `ppl_val` interne
3,9228 (32 768 jetons) ; le log donne 4,210 de PPL val au pas 8 000, après un minimum d'environ
3,251 vers le pas 2 050 suivi d'une remontée continue.

La mesure `porte-n2` en mode mesure donne **val 1 024 = 3,5783**, **test 1 024 = 3,5716**,
**permutation = 1 353,4991**, déterminisme exact (3,5783 = 3,5783) et **test ≤ val**
(−0,0067, alerte split). La courbe de longueur est monotone décroissante : L128 3,9363,
L256 3,7265, L512 3,6321, L1024 3,5783.

## Tableau comparatif référence / large / 3mo

| grandeur | référence (3,24 Mo, dépôt) | large (29,06 Mo, mélange) | 3mo (3,24 Mo, mélange apparié) | 3mo − réf | 3mo − large |
|---|---:|---:|---:|---:|---:|
| composition (dépôt/litt/wiki, %) | dépôt seul | 11,2 / 52,8 / 36,1 | 11,16 / 52,77 / 36,07 | — | — |
| val 1 024 | 2,6835 | 3,0255 | **3,5783** | **+0,8948** | **+0,5528** |
| test 1 024 | 2,7368 | 3,0011 | **3,5716** | **+0,8348** | **+0,5705** |
| test − val | +0,0533 | −0,0244 | −0,0067 | — | — |
| permutation 1 024 | — | 257,6271 | 1 353,4991 | — | — |
| époques vues (32 768 000 o / train) | 10,0984 | 1,1277 | 10,0984 | — | — |
| perte finale (sidecar) | 0,9033 | 1,1248 | 1,0166 | — | — |
| PPL val interne (sidecar, 32 768 jetons) | 3,1779 | 2,8209 | 3,9228 | — | — |
| passages (non vides) | 35 753 | 297 715 | 32 461 | — | — |

Valeurs référence/large : `reports/rapport-n2-large.md`, `reports/n2-large.json` et
`reports/corpus-propre-large.json` ; valeurs 3mo : `work/nuit-1218/n2-3mo/*` et
`reports/n2-large-diagnostic.json`. Le pré-enregistrement `work/n2-large-diagnostic/preregistrement.md`
prévoyait deux lectures : (1) val(3mo) ≤ val(large) − 0,10 et |val(3mo) − 2,6835| ≤ 0,15 →
effet époques/volume ; (2) |val(3mo) − 3,0255| ≤ 0,05 et > réf + 0,10 → effet mélange/domaines ;
(3) sinon mixte/indéterminé. Ici **ni (1) ni (2)** ne tiennent : val 3,5783 est à +0,8948 de la
référence et +0,5528 du large → **règle 3, négatif nommé encore plus mauvais**. L'alerte
test ≤ val se reproduit (3,5716 ≤ 3,5783, −0,0067) : c'est le 2e point sur 3 à la reproduire
(après le large), ce que le pré-enregistrement lit comme un renforcement de l'hypothèse d'une
propriété du split (le 3e point est un autre corpus).

## Contrôles et anomalie

- **Déterminisme** : val = val bis = 3,5783 (2 exécutions, 12,0 s / 11,8 s).
- **Permutation** : 1 353,4991 > seuil 100 (graine 0, même canal) → mètre sensible.
- **Contamination** : `verifie_contamination.py` → 0/2 814 fenêtres en val et 0/2 814 en test,
  0 doublon de ligne entre splits (0/1 617 val, 0/1 641 test), shingles exhaustifs 128 o = 0 ;
  sha256 val/test conformes ; canal 3 244 855 o, classes 0–4, sans frontières.
- **Porte** : code 0, seuils non appliqués (mode mesure), anomalies `[]`, avertissement
  `test (3,5716) ≤ val (3,5783) : vérifier le split` ; checkpoint `reference: false` (sha256
  attendu de la référence différent, normal pour un nouveau corpus) ; `sidecar_conforme: null`.
- **Faits pour l'explication (non causale)** : (a) le log montre un sur-apprentissage après
  ~2 050 pas (PPL val interne 3,251 → 4,210 au pas 8 000) alors que la perte d'entraînement
  descend à 1,0166 ; (b) le sous-corpus ne contient que 11,16 % de dépôt (362 160 o,
  3 912 passages retenus sur 35 142 uniques disponibles), répétés 10,1×, alors que val/test
  sont `data/corpus_propre/{val,test}.txt` (dépôt) ; (c) la tranche de val interne (derniers
  5 % du corpus, segment wiki) donne `ppl_val` 3,9228 au 3mo contre 2,8209 au large (même
  queue wiki) et 3,1779 à la référence (queue dépôt) ; (d) le large a vu tous les passages
  dépôt (3,24 Mo) une fois (~1,13 époque), pas un sous-échantillon dépôt répété.
- **Anomalie à investiguer** : ces faits orientent vers un sur-apprentissage du sous-corpus
  mélangé répété (sous-représentation du domaine d'évaluation dépôt, 3 912 passages dépôt
  seulement) mais ne l'établissent pas. La branche pré-enregistrée attendait un point
  intermédiaire entre 2,6835 et 3,0255 ; l'écart +0,55 vs large et +0,89 vs référence reste
  donc une anomalie à investiguer (qualité/mélange du sous-corpus, canal, fenêtres
  d'évaluation), avec un seul seed et sans évaluation sur val littérature/wiki appariée.

## Limites

Un seul seed et un seul lr ; une seule recette d'init/architecture ; 3mo ne teste pas
« 29 Mo à 10 époques » ni une val appariée hors dépôt ; contamination exacte seulement
(paraphrases et fragments < 96 o non couverts) ; PPL ≠ lecture (règle du miroir) ; mètre
CUDA-only ; configuration lue dans le sidecar non épinglée par le sha256 des poids ;
les gradients/états CUDA ne sont pas rejoués bit-à-bit.

## Prochaine action

Évaluer `work/nuit-1218/n2-3mo/142m_3mo_8k.pt` sur une validation appariée littérature/wiki
(et/ou les fenêtres du sous-corpus) pour séparer sur-apprentissage et décalage de domaine ;
vérifier canal et fenêtres d'évaluation ; répliquer le point 3mo avec une autre graine avant
de conclure sur l'effet mélange/domaines. Références amont : `reports/rapport-n2-large-diagnostic.md`,
`reports/rapport-n2-large.md`, `reports/rapport-n2-seeds-n5.md` (non réécrits).
