# Impulsions d'activation — le taux 8 bits par vecteur passe (26,86 contre 27,52), l'impulsion unique par cycle ne passe pas (N=64 : 2 412), et la désynchronisation est fatale (13 M)

> **Ligne de roadmap** : A6.2 (le flux) · A5.4 (le matériel) · **Date** : 2026-11-24 ·
> **Verdict** : ✅ **faisable** en **LUT unaire 8 bits**, **échelle par vecteur**, **plusieurs
> impulsions par cycle** et **reset synchronisé** : la PPL est **26,862** contre **27,519** exact
> (différence dans le bruit des 63 jetons), l'encodage est exact au compte près. ❌ **non
> faisable** avec **une seule impulsion par cycle** (réfractaire) : N=1 → **15 172 253**, N=64 →
> **2 412** ; et **sans synchronisation** : **13 101 170**. ❌ **non faisable** avec une
> **échelle globale** : **89,838** (×3,27), 3 224 saturations.
>
> **Dispositif** : Qwen2.5-0.5B Q8_0, 64 jetons de `wikitext2_test`, forward numpy pur
> (`src/gguf_min.py` + `src/transformer_np.py`) ; la transmission est appliquée aux **deux
> listes par couche** (entrée d'attention, entrée FFN), soit 48 vecteurs de 896 sources par
> jeton ; **les poids ne sont pas transmis** — le récepteur garde ses poids locaux ; le canal
> porte la magnitude (taux), le signe et une échelle.
> **Données** : [`impulsions-activation.json`](impulsions-activation.json).
> **Outil** : [`tools/impulsions_activation.py`](../tools/impulsions_activation.py).

## Ce qui est comparé

| mode | transmission | PPL | impulsions/source¹ | saturation |
|---|---|---:|---:|---:|
| `exact` | aucune | **27,519** | — | — |
| `rate16_pervec` | 16 bits, échelle par vecteur (contrôle de précision) | **27,522** | — | 0 |
| `rate8_pervec` | 8 bits, échelle par vecteur, compte exact | **26,862** | **13,87** | 0 |
| `rate8_fixe` | 8 bits, échelle **globale** (99,9e centile = 12,58) | **89,838** | 14,31 | **3 224** |
| `lut8` | LUT unaire, 0–255 impulsions/cycle, compte exact | **89,838** | 14,31 | 3 224 |
| `stoch N=1` | 1 impulsion/cycle max, 1 cycle (réfractaire) | **15 172 253** | 0,082 | 0 |
| `stoch N=64` | 1 impulsion/cycle max, 64 cycles | **2 412** | 0,062 | 0 |
| `unsync N=1` | phases aléatoires, adressage par créneau | **13 101 170** | 0,083 | 0 |

¹ Pour `stoch`, la colonne est par **cycle** ; sur 64 cycles, 0,062 × 64 = **3,99 impulsions/source**.

Le **contrôle de précision** (`rate16`, 27,522) reproduit l'exact à 0,01 % : la perte des 8 bits
n'est pas l'effet mesuré. Le **8 bits par vecteur** donne 26,862, soit **−2,4 %** — dans le bruit
des 63 jetons, pas un gain : l'encodage 8 bits **ne dégrade pas** le modèle. Le **LUT unaire** avec
la même échelle par vecteur aurait exactement la même PPL (c'est le même `x̂` au compte près) ;
l'énergie est de **13,87 impulsions par source** (moyenne sur les 48 vecteurs/jeton), contre
**8 bits** pour le code binaire — **1,7×**, pas 32×, parce que la distribution est concentrée
près de zéro (le maximum, lui, coûte 255 impulsions).

## Les trois échecs, et ce qu'ils disent

**1. L'échelle globale est le piège de calibration.** Le 99,9e centile des |activation| vaut
**12,58**, mais le maximum **336,28** et la moyenne |x| ~0,7 : l'échelle globale gaspille les
niveaux sur les petites valeurs et **sature 3 224 valeurs** (les activations précoces/larges).
PPL **89,84** (×3,27). L'échelle **par vecteur** (chaque vecteur normalisé à son max) est la
seule qui tient : 26,86. C'est le point « calibrations poids·seuil » : la calibration n'est pas
un détail, c'est un canal auxiliaire (1 f32 par vecteur, 48 par jeton) — pas un poids, mais
indispensable.

**2. Une impulsion par cycle (réfractaire) est trop bruitée pour un modèle entraîné analogique.**
Le taux `p = |x|/échelle` est échantillonné par une Bernoulli par cycle ; sur N cycles, le compte
donne `p` avec une erreur en `√(p(1−p)/N)`. À N=64, l'erreur relative sur les petites activations
(p ~ 0,06) est encore ~25 %, et la PPL est **2 412** (×87,7) ; à N=1, **15,2 M**. Pour atteindre
la précision 8 bits (0,4 %), il faudrait **N ~ 2^16** cycles — la latence et l'énergie
correspondantes. **Le réfractaire n'est pas le problème ; la précision du taux l'est.** Le modèle
analogique n'est pas robuste à l'échantillonnage de Bernoulli ; il faudrait un modèle entraîné
en spikes, pas un modèle analogique converti.

**3. Sans synchronisation, l'adressage relatif est détruit.** Chaque source a une phase fixe ;
son impulsion tombe dans le créneau `(source + phase)` et le récepteur l'attribue au créneau —
donc à une **autre source**. La permutation de l'activation coûte **13,1 M** de PPL, même avec la
fenêtre complète (`capture = 1,00`) : le problème n'est pas la perte d'impulsions, c'est
l'**identité de la source**. Le reset synchronisé est **obligatoire** ; c'est lui qui donne au
créneau sa valeur d'adresse. La « grande diffusion dans le temps » attendue est confirmée, et
elle est fatale à l'adressage relatif.

## Ce que le sans-réfractaire réussit

Le LUT unaire (0–255 impulsions par cycle, compte exact) **fonctionne numériquement** : avec
l'échelle par vecteur, c'est le 26,86 du `rate8_pervec`. Il n'y a donc **pas besoin** du
réfractaire pour la qualité ; il faut au contraire **plusieurs impulsions par cycle** (le compte
exact), et c'est l'**échelle** qui décide. Le prix est l'énergie et la latence :

- **impulsions par source** : 13,87 (LUT, échelle par vecteur) contre 3,99 (stoch N=64) — le LUT
  coûte 3,5× plus d'impulsions que le réfractaire N=64, mais sa PPL est 90× meilleure ;
- **temps de frame** : 256 créneaux (le maximum) contre 8 bits pour le code binaire — **32×**
  la longueur sérielle ; à 1 GHz contre 112,5 MHz pour le PE événementiel (**8,9×**), il reste
  un déficit de **3,6×** en temps, que seules les **voies spatiales** (896 sources en parallèle)
  compensent : le frame fait alors 256 ns, contre 7,2 µs pour 896 octets à 1 Gbit/s.

L'énergie par impulsion est **constante** (binaire), mais le **nombre** d'impulsions porte la
valeur : l'énergie totale suit l'activité, elle n'est pas « plus basse » que le code binaire à qualité égale — elle est ~1,7× supérieure en moyenne. Le « tout dans la fréquence » est exact
pour la **forme** du signal, pas pour le **budget** à précision 8 bits.

## Ce qui pourrait le rendre faux

- **Un modèle, 64 jetons, une fenêtre** : les PPL absolues ne sont pas un banc ; les 8 bits à
  26,86 contre 27,52 sont dans le bruit (63 jetons), et le −2,4 % n'est pas un gain. Les échecs
  (2 412, 13 M, 89,8) sont, eux, hors de portée du bruit.
- **Simulation, pas matériel** : la LUT, le timing, l'énergie et les 896 voies sont des modèles ;
  aucun RTL, aucune synthèse.
- **L'échelle fixe est calibrée in-sample** (99,9e centile des mêmes 64 jetons) : une calibration
  hors échantillon serait du même ordre, pas meilleure.
- **Le réfractaire N=64 est le meilleur point mesuré** ; N=256 n'est pas mesuré — l'extrapolation
  (16 impulsions/source, erreur ~12 %) reste loin des 8 bits.
- **Le modèle de désynchronisation** est la permutation de phase + la fenêtre ; un autre modèle
  (horloge libre, gigue) serait différent, mais l'identité de source resterait le problème.
- **Le canal auxiliaire** (échelle par vecteur, signe) n'est pas compté dans les impulsions :
  c'est 1 f32 + 1 bit par source, à ajouter au bilan.

## Ce que ça change

- **A6.2** : la conversion en impulsions n'est **pas** un codec du flux exact ; c'est un **mode
  de transmission 8 bits** des activations, avec les poids locaux au récepteur. Il tient
  (26,86) à condition de garder **le compte exact** (LUT unaire), **l'échelle par vecteur** et
  **le reset synchronisé**. Les trois échecs mesurés ferment les variantes « une impulsion par
  cycle », « échelle globale » et « sans sync ».
- **A5.4** : l'architecture à retenir est **LUT unaire + AGC par vecteur + reset**, avec des
  voies spatiales (le frame de 256 créneaux) ; le réfractaire une-impulsion n'est intéressant
  qu'en basse précision ou avec un modèle entraîné en spikes.
- **Le journal d'événements** reste binaire (les listes d'activation) ; le train d'impulsions
  est un **format de fil** pour un récepteur qui a les poids, pas un journal : il perd la
  valeur exacte (8 bits) et l'adresse sans le reset.

## Fichiers

- `tools/impulsions_activation.py` — les 8 régimes, la PPL, les impulsions, la capture.
- `reports/impulsions-activation.json` — les mesures.
- `reports/rapport-consolidation-efferente.md` · `reports/rapport-map-fold-afferent.md` — les
  deux autres modes (contributions consolidées, afférent/efférent).
