# Coalescence des flux — l'addition avant sortie ne paie que si les adresses sont les mêmes : ÷2 sans perte sur le joint exact, ×5,7 de PPL sur les adresses voisines

> **Ligne de roadmap** : A6.2 (« il manque le flux ») · **Date** : 2026-11-24 ·
> **Verdict** : ✅ **faisable et exact** quand le consommateur **additionne** les listes
> (deux contributions au même canal : ÷2 d'octets, PPL inchangée) ; ❌ **non faisable** quand
> la coalescence rapproche des adresses **voisines** (÷2 d'octets, PPL ×5,73, et le contrôle
> « sans addition » fait mieux que l'addition).
>
> **Dispositif** : Qwen2.5-0.5B Q8_0 (24 couches, 896 cachés), `data/wikitext2_test.txt`
> tokenisé par le tokenizer du modèle, **64 jetons**, `ctx 64`, `--lot 1`, 4 threads ;
> trace DRVF v2 (`--act-thresh 0`, 16 bits, 3 072 listes, 2 750 739 événements, 8 295 241 o),
> rejeu par `--flux-forcer` ; contributions `o` (attention) et `d` (FFN) prises dans le
> forward numpy (`src/gguf_min.py` + `src/transformer_np.py`), quantifiées 16 bits.
> **Données** : [`coalescence-adresses.json`](coalescence-adresses.json),
> [`coalescence-join.json`](coalescence-join.json),
> [`coalescence-join-seuils.json`](coalescence-join-seuils.json).
> **Outils** : [`tools/coalescence_flux.py`](../tools/coalescence_flux.py),
> [`tools/coalescence_join.py`](../tools/coalescence_join.py).

## La question

Un flux d'événements est une suite de listes `(adresse, valeur)`. Avant de l'écrire,
peut-on **coalescer** les événements — regrouper plusieurs adresses et **additionner** leurs
valeurs — pour réduire la taille du flux ? Deux objets très différents se cachent derrière
cette phrase, et c'est la mesure qui les sépare :

1. **adresses voisines** — on rapproche des canaux adjacents et on somme dans un seul ;
   le consommateur lit une **autre ligne de poids** : l'opération est avec perte ;
2. **mêmes adresses** — on ajoute des contributions qui visaient **le même canal** (par
   exemple la sortie d'attention `o` et la sortie FFN `d`, que le résidu additionne) ; le
   consommateur reçoit exactement la somme qu'il aurait calculée : l'opération est exacte.

La question de faisabilité est donc double : **combien d'octets** chaque forme économise, et
**ce qu'elle coûte** en perplexité de bout en bout.

## Ce qui est mesuré

### 1. Adresses voisines — le flux rétrécit, la qualité s'effondre

Trace dense de référence (θ = 0, 16 bits) : **2 750 739 événements**, **8 295 241 o**,
PPL de rejeu **27,4964**. À nombre d'événements comparable (w = 2, un événement par paire
d'adresses) :

| règle (w = 2) | événements | octets | L2 rel. | PPL rejeu | × PPL |
|---|---:|---:|---:|---:|---:|
| identité (w = 1) | 2 750 739 | 8 295 241 | 0 | **27,4964** | 1,00 |
| `base` — somme à `w·⌊i/w⌋` | 1 375 916 | 4 170 772 | 0,867 | **10 949,37** | **398** |
| `max` — somme à l'adresse du plus fort | 1 375 916 | 4 170 772 | 0,403 | **157,5589** | **5,73** |
| `sans-addition` — garde le plus fort, jette le reste | 1 376 252 | 4 171 780 | 0,285 | **72,4847** | **2,64** |
| `hasard` — groupes tirés au hasard, somme | 1 375 418 | 4 169 278 | 0,400 | — | — |

Le résultat contre-intuitif est dans la comparaison `max` / `sans-addition` : à **même
taille**, **additionner** les valeurs au mauvais canal est **pire que les jeter**
(L2 0,403 contre 0,285 ; PPL ×5,73 contre ×2,64). Et `hasard` fait aussi bien que `max`
(L2 0,400 contre 0,403) : la **localité ne vaut rien** — seule compte l'adresse conservée.
À w = 4, `max` donne PPL **1 050,71** (×38,2) et 2 107 081 o.

Le même dispositif au seuil θ = 0,01 (2 281 623 événements, 6 887 893 o, PPL de base
**34,9180**) donne **199,7193** (×5,72) pour `max` et **97,8658** (×2,80) pour
`sans-addition` : le verdict ne dépend pas du régime de densité.

**Pourquoi** : la ligne de poids lue change. Sur les matrices de la couche 12,
le cosinus moyen entre lignes **adjacentes** vaut **0,128** pour `attn_q` (hasard 0,042),
mais **0,031 contre 0,031** pour `ffn_gate` et **0,040 contre 0,040** pour `attn_output` :
l'axe des adresses n'a **aucune métrique** dans la FFN et la projection de sortie. L'erreur
L2 par liste (w = 2, `max`) va de **0,292** (attn 22) à **0,530** (ffn 1) — aucune couche
n'est épargnée.

### 2. Mêmes adresses — la seule addition qui ne coûte rien

Le cas réel : la couche calcule `h ← h + o + d`. Un producteur qui possède `o` et `d` peut
n'émettre que `o + d`. Sur les **64 jetons**, 24 couches (listes pleines à 16 bits) :

| stratégie | listes | événements | octets | erreur L2 | PPL (numpy) |
|---|---:|---:|---:|---:|---:|
| `exact` — aucune liste (référence) | — | — | — | — | **27,5194** |
| `sep` — `q(o) + q(d)`, deux listes | 2/layer | **2 752 046** | **8 299 146** | 2,50·10⁻⁴ | **27,5087** |
| `fused` — `q(o + d)`, une liste | 1/layer | **1 376 069** | **4 149 711** | 2,47·10⁻⁴ | **27,5080** |
| `drop` — `q(o)` seul (même taille que `fused`) | 1/layer | 1 375 980 | 4 149 444 | 0,940 | **247 156,27** |
| `bucket` — `q(o+d)` coalescé w=2 (moitié de `fused`) | 1/layer | 688 128 | 2 085 888 | 0,756 | **12 165,89** |

**÷2,00 en événements et en octets, PPL inchangée** (27,5080 contre 27,5087, soit −0,0025 %).
Les deux contrôles négatifs ferment l'interprétation : sans `d` (`drop`), la PPL est
**×8 982** à taille égale ; en rapprochant les adresses (`bucket`), elle est **×442** à
moitié de taille. C'est bien l'**addition au même canal** qui paie, pas la réduction seule.

Le banc numpy est **validé contre le moteur** : mêmes 64 jetons, la trace du moteur donne
**2 750 739 événements / 8 295 241 o / PPL 27,4964** ; le banc numpy `sep` donne
**2 752 046 / 8 299 146 / 27,5087** — **0,05 %** d'écart sur les trois.

Le gain tient quand le flux s'éclaircit : le rapport `fused/sep` en événements reste
**0,500** (θ = 0), **0,510** (θ = 0,01), **0,518** (θ = 0,02), **0,533** (θ = 0,05),
**0,551** (θ = 0,10, 332,6 événements par liste, 37 % de densité) — soit encore **45 %
d'événements en moins** au seuil le plus dur. Les supports de `o` et `d` se recouvrent
fortement ; c'est ce recouvrement qui fait le gain, pas la densité.

## Le contrôle négatif

Trois contrôles, à chaque fois **à taille comparable** pour isoler la cause :

- **identité** (w = 1) : trace **bit-à-bit identique** (`cmp`), rejeu PPL **27,4964** — le
  harnais ne perturbe rien ;
- **`sans-addition`** (adresses voisines) : même nombre d'événements que `max`, erreur plus
  faible — si l'addition valait quelque chose, ce contrôle devrait faire **moins bien** ;
  il fait mieux, donc l'hypothèse « additionner les voisins aide » est réfutée ;
- **`drop`** (mêmes adresses) : à la taille de `fused`, jeter `d` donne ×8 982 — la
  réduction d'octets n'est pas obtenue en supprimant de l'information ;
- **`bucket`** : à la moitié de `fused`, rapprocher les adresses donne ×442 — l'addition
  exacte n'est pas un effet de bord de la quantification.

## Ce qui pourrait le rendre faux

- **Un modèle, une fenêtre** : Qwen2.5-0.5B Q8_0, 64 jetons de `wikitext2_test`, une seule
  fenêtre. Les PPL absolues ne sont pas un banc ; les comparaisons sont **appariées** et les
  écarts (×5,7, ×8 982) sont hors de portée du bruit d'échantillonnage. Un autre modèle
  pourrait déplacer les facteurs, pas le sens.
- **16 bits** : le régime mesuré est celui de la qualité (`--ppl` à 16 bits). En 8 bits
  (`--abits 8`), le flux est plus petit par événement et le nombre d'événements change ; la
  conclusion « les adresses sont porteuses » ne dépend pas du codec, mais les rapports
  exacts, si.
- **Le joint mesuré est `o + d`** sur un transformer dense. Les autres joints réels (sorties
  d'experts MoE, copies d'hyper-connexion, fragments de tenseur) ne sont pas mesurés ici :
  la loi (÷k, bornée par le recouvrement des supports) est générale, le chiffre ÷2 ne l'est
  pas.
- **Le producteur doit posséder les deux termes** : si `o` et `d` sont sur deux nœuds, le
  joint se fait au combinateur et n'économise que le saut suivant. La mesure ne dit pas où
  sont les joints dans le graphe actuel — c'est la prochaine action.
- **La somme n'est exacte qu'au sens flottant** : la liste émise est quantifiée une fois,
  d'où 2,5·10⁻⁴ d'écart relatif sur la somme reconstruite — identique à la quantification
  séparée, et invisible en PPL.
- **Le seuil** : le tableau des seuils mesure les **tailles** ; la PPL des variantes à
  θ > 0 n'est pas rejouée. Le point θ = 0 est le régime de qualité, c'est lui qui tranche.

## Ce que ça change

- **A6.2** : le levier du flux n'est pas dans le codec, il est **en amont** — additionner les
  contributions que le consommateur additionne déjà, avant de les écrire. Sur ce modèle,
  cela divise le flux du joint par **2** sans perte.
- **A5** : la liste est déjà proche de son optimum d'encodage ; ce qui reste à gagner est le
  **nombre de listes** et le **recouvrement de leurs supports**, pas leur représentation.
- **La coalescence d'adresses est close** : c'est une quantization d'adresse qui coûte
  ×5,7 de PPL à ÷2 ; le contrôle `sans-addition` montre même que l'addition y est nuisible.
  Aucune variante de voisinage (base, max, hasard) ne rattrape ce coût.
- **Prochaine action** : instrumenter les joints réels du graphe (experts, hyper-connexions,
  frontières de blocs) et mesurer le flux **de bout en bout** avec l'addition au producteur
  ou au combinateur ; puis la porte de non-régression du joint (÷2 à PPL constante).

## Pour refaire

```bash
./drave-core/target/release/drave models/Qwen2.5-0.5B-Q8_0.gguf --tokenize \
    --fichier data/wikitext2_test.txt --sortie work/coalescence/ids.txt
./drave-core/target/release/drave models/Qwen2.5-0.5B-Q8_0.gguf --ppl work/coalescence/ids.txt \
    --limit 64 --ctx 64 --lot 1 --threads 4 --act-thresh 0 --trace-flux work/coalescence/base0.drvf
python3 tools/coalescence_flux.py work/coalescence/base0.drvf --etude \
    --json reports/coalescence-adresses.json
python3 tools/coalescence_join.py --n 64 --json reports/coalescence-join.json
```

La PPL de rejeu se lit avec `--flux-forcer` sur la trace coalescée ; les variantes se
régénèrent par `coalescence_flux.py <trace> --sortie <out> --regle max --largeur 2`.

## Fichiers

- `tools/coalescence_flux.py` — coalescence d'adresses DRVF v2 (4 règles, contrôles, JSON).
- `tools/coalescence_join.py` — joint exact `o + d`, PPL numpy, 5 stratégies, seuils.
- `tools/porte-coalescence.sh` — la porte : identité, somme, annulation, joint (sans modèle).
- `reports/coalescence-adresses.json` — le tableau des adresses (13 variantes).
- `reports/coalescence-join.json` — les 5 stratégies du joint sur 64 jetons.
- `reports/coalescence-join-seuils.json` — le gain du joint selon le seuil.
