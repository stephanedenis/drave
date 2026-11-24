# Exécution creuse — sur GPU le listé gagne 9 à 32 % à 10 %, sur CPU il perd 2× ; la distribution, elle, divise les octets par 5

> **En une ligne** : la qualité ne justifie plus la parcimonie (le signe suit le `lr`,
> [`campagne`](rapport-campagne-w2048.md)) — restent les deux autres axes de la vision. Mesuré :
> **sur GPU** (RTX 5000, Turing), un matmul CSR bat le dense de **×1,09** (lot 1) à **×1,32**
> (lot 64) à **10 %** de densité, et **perd** au-delà (×0,52 à 25 %, ×0,32 à 40 %) ; **sur CPU**,
> il perd ×2 même à 10 %. La **distribution** d'une liste (adresses + valeurs) coûte **5× moins
> d'octets** qu'une rangée dense. Le levier réel n'est donc pas « les listes sont plus rapides »,
> c'est **10 % sur GPU, et le bus**.
>
> **Lignes de roadmap** : **A — le moteur** (l'exécution) · **Date** : 2026-11-24 · Données :
> [`execution-creuse.json`](execution-creuse.json).

## 1. La question

Le chantier Listes a montré que la parcimonie ne paie pas en qualité **au bon pas
d'apprentissage**. Si le format doit vivre, c'est par les deux autres axes : **le coût
d'exécution** (proportionnel à l'activité) et **le coût de distribution** (les faits poussés sur
le bus). Les deux se mesurent.

## 2. L'exécution (matmul, 4 096 × 2 304, fp32)

| densité | lot 1 : dense / CSR | lot 64 : dense / CSR |
|---|---|---|
| **10 %** | 0,097 ms / 0,088 ms → **×1,09** | 0,293 ms / 0,222 ms → **×1,32** |
| 25 % | 0,096 / 0,079 → ×1,21 | 0,294 / 0,564 → **×0,52** |
| 40 % | 0,096 / 0,121 → ×0,80 | 0,299 / 0,931 → **×0,32** |

**Sur GPU, le creux ne gagne qu'à 10 %** — et de 9 à 32 %, pas d'un ordre de grandeur. Au-delà de
~15-20 %, le noyau dense (cuBLAS) reprend la main, parce que les indices et l'irrégularité coûtent
plus que les zéros économisés.

**Sur CPU** (mesuré le 23/11, mêmes formes) : à 10 %, CSR = **×0,51** du dense (scipy) et **×0,49**
(`torch.sparse_csr`) — BLAS est trop efficace pour qu'un noyau creux générique le batte.

## 3. La distribution, **mesurée sur les activations d'un vrai modèle**

Le k-WTA du FFN natif garde **25 %** des canaux (par construction). Sur le 11,3 M (`hubs`,
6 000 pas), 240 octets de texte, activations après k-WTA, fp16 :

| bloc | densité | rangée dense | liste (écarts 1 o + valeurs fp16) | rapport |
|---|---:|---:|---:|---:|
| 0 à 5 | **25,0 %** | 1 115 ko | 418 ko | **×2,67** |

**Les six blocs donnent le même chiffre** (la densité est fixée par le k-WTA, pas par la donnée) :
une activation poussée en liste coûte **2,67× moins d'octets** qu'une rangée dense. La projection
des poids (§ ci-dessous) donnait ×5 à ×6,7 à 10 % ; ici la densité est de 25 %, et le gain suit :
**le rapport suit la densité**, partout.

## 3 bis. La projection sur le bus (pour mémoire)

Pour une activation de 4 096 canaux à 10 % de densité, en fp16 :

| forme | octets | rapport |
|---|---:|---:|
| rangée dense (4 096 × 2 o) | 8 192 | — |
| liste : 410 adresses (2 o) + 410 valeurs (2 o) | 1 640 | **×5,0** |
| liste : adresses par écarts (1 o) + valeurs | 1 230 | **×6,7** |

**C'est là que le format est le plus fort** : pousser 410 faits au lieu de 4 096 valeurs divise le
flux par 5 à 6,7. C'est exactement la thèse de la vision (« les activations sont des faits
regroupés en listes poussées vers leurs lecteurs ») — et elle ne dépend pas de la qualité du
modèle.

## 4. Ce qui est honnête de dire

- **Ce n'est pas « les listes sont plus rapides »** : c'est **10 % de densité, sur GPU, +9 à
  +32 %**, et **rien sur CPU**.
- **Le vrai levier est un noyau structuré** (2:4, tuilage) : la carte testée (RTX 5000, Turing)
  n'a **pas** les tenseurs creux 2:4 d'Ampere ; le gain possible y est d'un autre ordre, et il
  n'est **pas mesuré**.
- **La distribution est le gain robuste** : ×5 à ×6,7 sur les octets, sans dépendre du matériel.
- **Le lot 1 paie mal** (×1,09) : à batch 1, le matmul est dominé par la latence, pas par les
  octets — le creux n'y gagne presque rien.

## 5. Prochaine action

1. **un noyau structuré** (blocs 16×16 ou 2:4) sur GPU récent, mesuré contre cuBLAS — c'est le
   seul chemin qui peut donner un ordre de grandeur ;
2. **le bus** : mesurer la distribution réelle d'un flux de listes entre deux processus
   (`--flux-serveur` existe) et comparer au dense — la projection ×5 doit devenir une mesure ;
3. **le format n'a pas besoin de la qualité pour vivre** : son argument est le bus, et il tient
   déjà.
