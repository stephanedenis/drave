# A6.2 — la trace v3 : 2,12 % du fichier au lieu de 3,12 %, pour +0,12 % de PPL au rejeu

> **En une ligne** : la trace v2 (indices par écarts, valeurs i16) pèse **16 592 092 o** — **3,12 %**
> du fichier du modèle — et se rejoue **au chiffre près** (PPL **22,7321**). La trace v3
> (`DRAVE_TRACE_BLOCS=1` : valeurs **i8**, échelle **f16** par bloc de 32) pèse **11 276 190 o** —
> **2,12 %** du fichier, **−32,0 %** — et se rejoue à **22,7586** : **+0,0265 de PPL (+0,12 %)**.
> Le flux d'activations descend donc **sous les 3,12 %** de la fiche A6.2, au prix d'un dixième
> de point de perplexité ; la réponse à la question posée est **oui**, et le prix est chiffré.
>
> **Ligne de roadmap** : **A6.2** (le flux, son codec) · **Date** : 2026-12-14 ·
> **Données** : [`trace-v3.json`](trace-v3.json) · **Bruts** : `work/chrono-couches/{trace,replay}-v{2,3}.log`.

## 1. La question

La fiche A6.2 ([`rapport-flux-a6.2.md`](rapport-flux-a6.2.md) § 7, action 5) laissait une
question ouverte : « la trace v3 (`DRAVE_TRACE_BLOCS=1`) : rejouer les 128 jetons et comparer
2 o/activation (i8 + échelles) à 3 o — la seule façon de savoir si le flux peut descendre sous
3,12 % ». Le format v3 existait dans le code (valeurs i8, une échelle f16 par bloc de 32
canaux) mais **n'avait jamais été mesuré** : le commentaire annonçait « ~22 % plus petit »,
sans chiffre.

Le banc : produire les deux traces sur la même passe, les rejouer avec `--flux-forcer`, et
comparer **taille**, **fidélité du rejeu** et **calcul inchangé**.

## 2. Le dispositif

| | |
|---|---|
| modèle | `Qwen2.5-0.5B-Q8_0.gguf` (531 068 480 o, 24 couches, hidden 896, sha256 `25130a98…`) |
| jetons | **128** (ids `/tmp/ids30.txt`, sha256 `ef47f6a6…`), contexte 256, 20 fils |
| v2 | `--trace-flux` : indices par écarts, valeurs **i16** |
| v3 | `DRAVE_TRACE_BLOCS=1 --trace-flux` : valeurs **i8**, échelle **f16** par bloc de 32 canaux |
| rejeu | `--flux-forcer <trace>` : les activations enregistrées remplacent celles calculées |

```sh
D=./drave-core/target/release/drave; M=models/Qwen2.5-0.5B-Q8_0.gguf
$D "$M" --ppl /tmp/ids30.txt --limit 128 --ctx 256 --threads 20 --trace-flux work/trace-v2.drvf
DRAVE_TRACE_BLOCS=1 $D "$M" --ppl /tmp/ids30.txt --limit 128 --ctx 256 --threads 20 \
   --trace-flux work/trace-v3.drvf
$D "$M" --ppl /tmp/ids30.txt --limit 128 --ctx 256 --threads 20 --flux-forcer work/trace-v2.drvf
$D "$M" --ppl /tmp/ids30.txt --limit 128 --ctx 256 --threads 20 --flux-forcer work/trace-v3.drvf
```

## 3. Les chiffres

| | **v2** (i16) | **v3** (i8 + échelles) | écart |
|---|---:|---:|---:|
| octets de la trace | **16 592 092** | **11 276 190** | **−32,0 %** |
| listes | 6 144 | 6 144 | 0 |
| activations enregistrées | **5 502 020** | **5 410 759** | −1,66 % |
| octets par activation | **3,016** | **2,084** | **−30,9 %** |
| part du fichier du modèle | **3,124 %** | **2,123 %** | **−1,00 point** |
| PPL de la passe (avec trace) | **22,7321** | **22,7321** | 0 |
| **PPL du rejeu** | **22,7321** | **22,7586** | **+0,0265 (+0,12 %)** |

**Les faits** :

- **La v3 est 32,0 % plus petite** que la v2 (11,28 Mo contre 16,59 Mo), et **2,084 o par
  activation** contre 3,016. Le commentaire du code annonçait ~22 % ; la mesure dit **32,0 %**.
- **La v2 rejoue au chiffre près** : PPL **22,7321**, identique à la passe sans trace. Le
  format i16 est **sans perte** pour ce texte, et le rejeu est **exact** (6 144 listes servies,
  0 manquante).
- **La v3 rejoue à 22,7586** : **+0,0265 de PPL (+0,12 %)**. Le coût est petit mais **réel** ;
  il vient de la quantification i8 : **1,66 % des activations** tombent à zéro.
- **La trace ne change pas le calcul** dans les deux versions : PPL **22,7321** avec la trace
  v2 comme avec la v3. La différence de rejeu est donc bien celle du **codec**, pas de la passe.

## 4. Le contrôle négatif

1. **La v2 est le témoin sans perte** : son rejeu donne **22,7321**, le chiffre de la passe
   sans trace. Si le rejeu v2 avait dérivé, la comparaison v3 n'aurait plus mesuré le codec.
2. **Le calcul est identique avec et sans trace** (22,7321 dans les deux) : la trace est un
   **enregistrement**, pas un chemin de calcul.
3. **La perte de la v3 est nommée** : **1,66 %** d'activations perdues, **+0,12 %** de PPL au
   rejeu. Un codec qui n'aurait rien perdu serait suspect (il n'aurait pas quantifié).
4. **Les listes sont les mêmes** : 6 144 dans les deux, 0 manquante au rejeu — la v3 change la
   **valeur**, pas la **structure**.

## 5. Ce qui pourrait rendre cela faux

- **128 jetons, un seul modèle** (Qwen2.5-0.5B Q8_0) : le **+0,12 %** est celui de ce texte,
  pas une borne. Un texte plus atypique, ou un autre modèle, peut payer plus.
- **Le rejeu mesure la RECONSTRUCTION des activations, pas la qualité du modèle** : une PPL de
  rejeu plus haute ne dit pas que le modèle est moins bon, elle dit que le codec perd de
  l'information.
- **La v3 n'est pas un format de transport validé** : la lecture par un nœud distant (REFD)
  n'est pas testée ici ; le gain de taille est mesuré sur disque, pas sur le fil.
- **Le commentaire du code est périmé** (« ~22 % ») : la mesure (32,0 %) fait foi, et la
  présente fiche le dit.

## 6. Prochaine action

1. **Le transport** : relire une trace v3 par le chemin de rejeu d'un nœud distant (REFD) et
   vérifier que la perte de PPL ne dépend pas du lien.
2. **Le placement** : la v3 fait passer le flux d'activations sous **2,12 %** du fichier — à
   confronter au flux d'experts (**1,097 Go/jeton au lot 1**, **0,773 au lot 4**).
3. **Le codec de la trace** : la v3 est un premier pas ; la question « 2 o/activation » est
   tranchée à **2,084 o**, et le coût de fidélité à **+0,12 %**.

## 7. Fichiers

- **Fiche** : `reports/rapport-trace-v3.md` · **JSON** : `reports/trace-v3.json`
- **Bruts** : `work/chrono-couches/trace-v{2,3}.log`, `replay-v{2,3}.log`, traces `.drvf`
- **Code** : `TraceFlux::ecrire` (`drave-core/src/model.rs`) ; `DRAVE_TRACE_BLOCS=1`.
