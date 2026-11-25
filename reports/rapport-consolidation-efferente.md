# Consolidation efférente — une liste par destination, sans perte : ÷886 d'adresses (793 958 → 896) et ÷355 d'octets sur le frame de poids, mais 1,7×/9× le frame d'activation quand le destinataire a les poids

> **Ligne de roadmap** : A6.2 (« il manque le flux ») · **Date** : 2026-11-24 ·
> **Verdict** : ✅ **exact et massif** quand le frame transmis est bien le frame
> **efférent** (les contributions `a_s · q_sd` des sources actives) : les adresses passent de
> **793 958 à 896** (÷886) et le frame de poids de **1,59 Mo à 4 484 o** (÷355) sur `attn_q`,
> sans aucune perte (30/30 frames exactes). ❌ **Ce n'est pas un gain** contre le frame
> d'activation (2 706 o) quand le destinataire possède déjà les poids : la liste consolidée a
> **D** entrées (896 ou 4 864), l'activation **S** (896).
>
> **Dispositif** : Qwen2.5-0.5B Q8_0 (24 couches, 896 cachés), trace DRVF v2 16 bits
> (`--act-thresh 0`), 5 couches (0, 6, 12, 18, 23), 2 projections (`attn_q` : 896 destinations ;
> `ffn_gate` : 4 864), 3 positions (16, 32, 48) → **30 frames** ; poids quantifiés par ligne
> comme `PushMat::build` (127 niveaux), contributions `a_s · q_sd` en **int64**.
> **Données** : [`consolidation-efferente.json`](consolidation-efferente.json).
> **Outil** : [`tools/consolidation_efferente.py`](../tools/consolidation_efferente.py).

## L'opération, et la condition de non-perte

Chaque source active `s` a une liste efférente `[(d, a_s · q_sd)]` : la contribution qu'elle
envoie à chaque destination `d`. Le consommateur, lui, additionne les contributions de même
`d`. **Consolider avant la sortie**, c'est faire cette addition une fois, au producteur :

```
v_d = Σ_s a_s · q_sd        (entier, exact)
```

et n'émettre que les `v_d` non nuls. Une somme nulle est une **annulation** : elle disparaît
sans perte, puisque la contribution totale à `d` est nulle. Les adresses deviennent les
**destinations uniques** au lieu d'être répétées une fois par source ; le frame consolidé est
trié par destination, donc l'**adressage relatif** (écarts varint) s'applique à la fin, sur une
seule liste.

**La quantité additionnée est la contribution, pas le poids brut.** Additionner les `q_sd`
seuls ne serait exact que si toutes les sources d'une destination partageaient la même
activation — ce qui n'est pas le cas d'une couche. Le frame de poids brut est mesuré à part
(colonne `poids`), pour montrer l'écart et parce que c'est lui qui est parfois appelé « frame
de poids » : dans une architecture *push*, l'événement porte déjà `a_s · q_sd`, et c'est le cas
exact.

## Ce qui est mesuré

Sur les 30 frames, pour chaque projection :

| projection | D | S | paires (adresses avant) | adresses après | ÷ adresses | frame poids | frame consolidé | frame activation |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `attn_q` | 896 | 888–896 | 784 148–793 958 | **896** | **875–886** | 1,57–1,59 Mo | **3 588–4 484 o** | 2 682–2 706 o |
| `ffn_gate` | 4 864 | 895–896 | 4 307 828–4 317 578 | **4 864** | **886–888** | 8,62–8,64 Mo | **24 324 o** | 2 703–2 706 o |

**Le gain d'adresses est ÷886** : il vaut le nombre de sources actives multiplié par la
part de poids non nuls (99,2 %), parce que chaque source touche presque toutes les
destinations et que l'union des destinations sature à `D`. Le frame de poids (i8) passe de **1,59 Mo à 4 484 o**
(÷355) sur `attn_q` et de **8,63 Mo à 24 324 o** (÷355) sur `ffn_gate` : moins que ÷886 parce
que la valeur consolidée n'est plus un i8 mais une **somme i24/i32** (3–4 octets).

| mesure | `attn_q` | `ffn_gate` |
|---|---:|---:|
| contribution non consolidée (i24) | 3,14–3,18 Mo | 17,23–17,27 Mo |
| consolidé | **4 484 o** | **24 324 o** |
| ÷ contributions | **700–884** | **709–710** |
| ÷ poids | **350–442** | **354–355** |
| consolidé / activation | **1,25–1,66×** | **9,0×** |
| largeur de valeur (poids → contribution → somme) | 1 → 3 → 3–4 o | 1 → 3 → 4 o |
| annulations exactes | **0 / 15** | **0 / 15** |
| frames exactes | **15 / 15** | **15 / 15** |

**Exactitude** : pour les 30 frames, `Σ_d v_d` égale la somme des contributions et chaque `v_d`
égale le produit scalaire `q_d · a` recalculé indépendamment (`exact` vrai partout). La plus
grande contribution vaut **4 161 409** (`32767 × 127`), la plus grande somme **51 497 174** :
elle tient sur **i32**. **Aucune annulation** sur cet échantillon : la règle est juste, mais
elle ne rapporte rien ici — le gain est entièrement la déduplication des adresses.

## Ce que le chiffre ne dit pas — et qui décide de la faisabilité

**1. Le frame consolidé n'est pas plus petit que le frame d'activation.** La liste consolidée a
`D` entrées (les destinations), la liste d'activation `S` (les sources). Pour `attn_q`, `D = S`
et le frame consolidé est **1,25–1,66× plus gros** ; pour `ffn_gate`, `D = 4 864` contre
`S = 896`, il est **9× plus gros**. Donc :

- si le **destinataire possède les poids**, envoyer les activations (2,7 ko) reste moins cher
  que d'envoyer les pré-activations consolidées (4,5 ko à 24 ko) ;
- si le **frame transmis est le frame efférent** (architecture *push* : les poids voyagent avec
  l'événement, le destinataire n'a pas la matrice), la consolidation est le bon levier —
  ÷355 sur le frame de poids, ÷886 sur les adresses.

C'est la question d'architecture, pas une question de codec. La mesure ne la tranche pas : elle
donne les deux côtés du compte.

**2. Les échelles par destination sont statiques.** Le frame consolidé porte des sommes
entières ; la valeur physique est `scale[d] · scale_activation · v_d`. Si le destinataire n'a
pas `scale[d]` (3 584 o pour 896 destinations, 19 456 o pour 4 864), il faut l'ajouter au frame :
`attn_q` 4 484 + 3 584 = **8 068 o** (2,98× l'activation), `ffn_gate` 24 324 + 19 456 =
**43 780 o** (16,2×). Ces échelles sont **statiques** : on peut les envoyer une fois et les
cacher, auquel cas le coût par frame revient à 4 484 / 24 324 o.

**3. L'adressage relatif est déjà à un octet.** Sur ces listes denses, les écarts valent 1 : le
varint coûte 1 o par adresse, et le gain vient du **nombre** d'adresses, pas de leur largeur.
Sur des listes creuses (top-k), les écarts seraient plus grands et le varint à longueur
variable jouerait son rôle — mais l'union des destinations saturerait encore à `D` pour `S`
grand, donc le ÷adresses resterait borné par `S·k / D`.

## Le contrôle négatif

- **Le frame de poids brut** (i8, non multiplié par l'activation) est mesuré : 1,59 Mo /
  8,63 Mo. Il est plus petit que le frame de contributions (3,18 / 17,25 Mo) — et pourtant il
  **n'est pas consolidable sans perte** : sommer des `q_sd` de sources qui n'ont pas la même
  activation ne donne pas la pré-activation. C'est le contrôle qui interdit de confondre
  « frame de poids » et « frame de contributions ».
- **L'activation seule** (2,7 ko) est le plancher : aucun frame consolidé ne descend en dessous
  pour `D ≥ S`. Elle sert de contrôle de réalisme : si la consolidation prétendait battre
  2,7 ko, c'est qu'elle aurait perdu quelque chose.
- **L'exactitude** est vérifiée frame par frame (30/30), pas seulement en moyenne : une
  destination oubliée ou une somme fausse ferait échouer `np.array_equal`.
- **Les annulations** sont comptées, pas supposées : 0/30. La règle « supprimer si annulation »
  est correcte, mais son gain est nul sur ce modèle — le chiffre le dit au lieu de le supposer.

## Ce qui pourrait le rendre faux

- **Un seul modèle, deux projections, trois positions** : Qwen2.5-0.5B Q8_0, `attn_q` et
  `ffn_gate`, positions 16/32/48. Les rapports sont stables (÷875–888, ÷350–355), mais un
  modèle à poids creux (MoE, top-k) changerait l'union des destinations et le gain.
- **La quantification des poids est refaite par ligne** (comme `PushMat::build`), pas les
  blocs Q8_0 du fichier : les valeurs diffèrent légèrement de celles du moteur ; le nombre
  d'adresses et l'exactitude entière, non.
- **Le frame est par projection** ; « une seule liste par couche » suppose une concaténation
  (ou des espaces d'adresses disjoints) des projections — le rapport par projection est
  conservé, le total est la somme.
- **Les activations sont celles de la trace**, pas d'un forward séparé : ce sont les entiers
  i16 que le moteur consomme, ce qui est le bon objet pour l'exactitude.
- **Le coût CPU de la consolidation** (un group-by sur ~800 k / 4,3 M de contributions par
  frame) n'est pas mesuré ici : il est réel, et il se paie au producteur.

## Ce que ça change

- **A6.2** : la consolidation efférente est **mesurée et exacte** — ÷886 d'adresses, ÷355
  d'octets sur le frame de poids, 30/30 frames justes, 0 annulation. C'est le levier que la
  première fiche n'avait pas mesuré : elle avait mesuré le joint `o+d` (le cas `S = 2`) et
  une coalescence d'adresses **avec perte**, qui n'est pas cette opération.
- **La question restante est l'architecture** : qui possède les poids ? Si le destinataire les
  a, le frame d'activation (2,7 ko) bat le consolidé (4,5–24 ko) ; si le frame efférent est ce
  qui voyage, la consolidation le divise par 355. La prochaine action est de trancher ce point
  et de mesurer le frame **de bout en bout** sur le chemin push, échelles statiques incluses.
- **Le codec n'est pas le levier** : l'adressage relatif est déjà à 1 o par adresse sur ces
  listes denses ; le gain est dans le **nombre d'adresses**, donc dans la consolidation.

## Pour refaire

```bash
python3 tools/consolidation_efferente.py --couches 0,6,12,18,23 \
    --projections q,g --positions 16,32,48 \
    --json reports/consolidation-efferente.json
```

La trace est celle de [`rapport-coalescence-flux.md`](rapport-coalescence-flux.md) (Qwen2.5-0.5B
Q8_0, 64 jetons, `--act-thresh 0`) ; l'outil lit les activations i16 et les poids du GGUF.

## Fichiers

- `tools/consolidation_efferente.py` — la consolidation, l'exactitude, les trois baselines.
- `reports/consolidation-efferente.json` — les 30 frames.
- `tools/porte-coalescence.sh` — vérifie aussi la consolidation (auto-test synthétique).
- `reports/rapport-coalescence-flux.md` — le joint `o+d` (cas `S = 2`) et la coalescence
  d'adresses **avec perte**, qui n'est pas cette opération.
