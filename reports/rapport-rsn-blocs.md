# N6.6f — le moteur DRVM exécute les blocs `identite` et `flou` : document RSN valide, trace déterministe, 11/11 contrôles

> **Ligne de roadmap** : **N6.6f** (les trois mondes) · **Date** : 2026-12-14
> **Verdict** : ✅ **le moteur exécute la composition au lieu de l'outiller à côté.** Sur 3 articles
> de la DUDH anglaise, `tools/drvm_infere.py --rsn-fichier/--rsn-texte --rsn-blocs identite,flou`
> produit un **document RSN valide**, **identique bit à bit** au codec de référence
> (`reports/format-rsn.json`, N6.1a) et à la composition `N6.6e` : les hashes sont
> `4cfe5c1924e9406d…`, `47651c6ee79ca626…`, `c3b414545fb15a22…` ; le **mélange de mots** garde le
> produit (le sac) et change le hash (l'ordre) ; deux exécutions rendent le **même document et la
> même trace** ; un kind inconnu ou une composition incomplète sont refusés **`RSN_BLOC` (code 3)**,
> un document corrompu reste refusé **`RSN_HASH` (code 3)**. **11/11 contrôles** ; la porte
> [`porte-rsn`](../tools/porte-rsn.sh) passe de 6 à **8 cas** (8 s).
> **Dispositif** : `tools/rsn_blocs.py` (les blocs `identite` et `flou` + la mesure) ; le moteur
> `tools/drvm_infere.py` (`--rsn-texte`, `--rsn-fichier`, `--rsn-blocs`) ; l'instrument est le
> décomposeur Panini (7 542 mots EN), l'entrée commune des deux blocs est `rsn_atomes.surface` ;
> τ_haut = **0,01** (mesuré, `flou-calibration`). `compose_sens.py` exécute désormais les mêmes
> blocs (la composition N6.6e reste **8/8**, inchangée).
> **Contrôles négatifs** : kind inconnu → `RSN_BLOC` code 3 ; bloc manquant (`identite` seul) →
> `RSN_BLOC` code 3 ; document corrompu → `RSN_HASH` code 3 ; mélange → même produit, hash
> différent, mêmes degrés ; déterminisme → deux exécutions identiques ; refactor de l'instrument
> (`rsn_atomes.surface`) **bit-identique** sur les 3 articles (avant/après comparés).
> **Ce qui pourrait le rendre faux** : l'instrument est le **décomposeur**, pas le chef `v14` du
> natif (N6.3b3) ; corpus de **3 articles anglais** ; rôles heuristiques (dans le hash) ; seul le
> moteur **numpy** exécute les blocs (le moteur **Rust** valide `--rsn` sans exécuter) ; le RSN reste
> un **sidecar**, la section `rsn` du manifeste n'est pas lue ; le bloc `preuve` reste un outil
> séparé. Le coût moteur (≈ 1,2 s/article) est le chargement du décomposeur, pas les blocs.
> **JSON** : [`rsn-blocs.json`](rsn-blocs.json) · **Modules** :
> [`../tools/rsn_blocs.py`](../tools/rsn_blocs.py) ·
> [`../tools/drvm_infere.py`](../tools/drvm_infere.py) · **Spécification** :
> [`../docs/implantation/format-rsn.md`](../docs/implantation/format-rsn.md) · **Porte** :
> [`../tools/porte-rsn.sh`](../tools/porte-rsn.sh).

## 1. La question

La composition des trois mondes **s'exécutait déjà** (N6.6e, 8/8) — mais dans un **script à côté**
(`compose_sens.py`), pas dans le **moteur** : `drvm_infere.py` savait refuser un `rsn` invalide
(`--rsn`, N6.6c) et ne savait pas **exécuter** les blocs `identite` et `flou`. La pièce manquante
était **N6.6f** ([`rapport-composition-sens.md`](rapport-composition-sens.md) § 5). Question : le
moteur exécute-t-il les deux blocs classiques, assemble-t-il un document vérifiable, et trace-t-il
son identité ?

## 2. Ce que le moteur fait maintenant

| step | ce qui se passe | garantie |
|---|---|---|
| **instrument** | la surface est lue **une fois** (`rsn_atomes.surface` : comptes, ordre, niveaux, degrés bruts, inconnus) | entrée **commune** des deux blocs |
| **bloc `identite`** (M) | `atomes`, `ordre`, `niveaux` → corps exact, `produit` (premiers), `hash` (SHA-256 du corps canonique) | classique, déterministe |
| **bloc `flou`** (F) | degrés + couverture → `statut_l3` (τ_haut 0,01), `inconnu`, `couverture`, `confiance` | classique, déterministe |
| **assemblage + porte** | `rsn_codec.encoder` puis `verifier` ; divergence d'identité → `RSN_HASH` | refus, pas de silence |
| **trace** | `{blocs: [{id, kind, sortie}], hash, produit}` | déterministe, rejouable |

```bash
python3 tools/drvm_infere.py --rsn-fichier TEXTE.txt --rsn-blocs identite,flou --json
python3 tools/drvm_infere.py --rsn-texte "La France est un pays" --rsn-blocs identite,flou --json
```

Un `--rsn` fourni en plus est vérifié **avant** les blocs et son identité est recopiée dans
`rsn_entree` ; les deux options de texte (`--rsn-texte` et `--rsn-fichier`) sont exclusives.

## 3. Les mesures (DUDH anglaise, articles 1 à 3)

| art | jetons | atomes | produit (ch.) | hash | statuts vrai/inconnu/faux | inconnu | valide | déterm. | = format-rsn | mélange : sac = / hash ≠ |
|---:|---:|---:|---:|---|---|---:|---|---|---|---|
| 1 | 30 | 7 | 11 | `4cfe5c1924e9406d` | 12/1/1 | 0,000 | oui | oui | oui | oui / oui |
| 2 | 77 | 8 | 32 | `47651c6ee79ca626` | 11/3/0 | 0,214 | oui | oui | oui | oui / oui |
| 3 | 12 | 3 | 4 | `c3b414545fb15a22` | 9/5/0 | 0,500 | oui | oui | oui | oui / oui |

**Les deux croisements.** Le hash et le produit de l'article 1 sont **ceux déjà publiés** par le
lot de 100 documents (`rapport-lot-100.md` : `4cfe5c19…`) et par le codec N6.1a
(`reports/format-rsn.json`, corps et identités **identiques** pour les 3 articles). La composition
`N6.6e` committée (`reports/composition-sens.json`) redonne les mêmes hash[0:16], produits et
atomes : la composition outillée et le moteur exécutent désormais **les mêmes blocs**.

## 4. Les contrôles — 11/11, et les refus

| contrôle | résultat |
|---|---|
| document valide (codec) | oui (3/3) |
| trace : `trace.hash == document.sha256` | oui (3/3) |
| déterminisme (document **et** trace, deux exécutions) | oui (3/3) |
| identité = codec `format-rsn.json` (corps, produit, hash) | oui (3/3) |
| identité = composition `N6.6e` committée | oui (3/3) |
| mélange : même produit | oui (3/3) |
| mélange : hash différent | oui (3/3) |
| mélange : mêmes degrés | oui (3/3) |
| **kind inconnu** (`identite,inconnu`) | **code 3**, `REFUS RSN : RSN_BLOC (kind de bloc inconnu : inconnu)` |
| **bloc manquant** (`identite` seul) | **code 3**, `REFUS RSN : RSN_BLOC (composition incomplète, blocs manquants : flou)` |
| **document corrompu** (`--rsn`) | **code 3**, `REFUS RSN : RSN_HASH` |

**La porte** `tools/porte-rsn.sh` tenait 6 cas (refus d'un RSN invalide, codec et moteur Rust) ;
elle en tient **8** : le moteur exécute les blocs, le document est valide, déterministe et égal au
codec, le mélange sépare sac et ordre, les refus `RSN_BLOC` et `RSN_HASH` sont nommés (code 3).
Durée mesurée : **8,3 s**.

## 5. Le coût

| poste | article 1 | article 2 | article 3 |
|---|---:|---:|---:|
| bloc `identite` | 0,114 ms | 0,145 ms | 0,178 ms |
| bloc `flou` | 0,035 ms | 0,056 ms | 0,104 ms |
| moteur CLI complet (processus) | 1 157 ms | 1 325 ms | 1 189 ms |

Les blocs coûtent **0,15 à 0,28 ms** par article ; le reste du temps moteur est le **chargement du
décomposeur** (instrument), pas le contrat RSN.

## 6. Ce que cela change

1. **La pièce manquante de N6.6 est posée** : la colonne M et la colonne F ont un **exécuteur dans
   le moteur** (`drvm_infere.py`), pas seulement un script de banc ; la porte `porte-rsn` couvre le
   chemin exécuté.
2. **Une seule implémentation** : `compose_sens.py` (N6.6e) et le moteur partagent
   `tools/rsn_blocs.py` ; l'instrument rend la surface **une** fois (`rsn_atomes.surface`, refactor
   bit-identique). Une divergence entre la composition et le moteur ne peut plus passer inaperçue.
3. **La règle de refus s'étend** : `RSN_BLOC` (kind inconnu, duplicat, composition incomplète) est
   nommé dans la spécification (`format-rsn.md` § 6–7) et testé par la porte.

## 7. Ce qui pourrait rendre cette fiche fausse

1. **L'instrument est le décomposeur**, pas le chef `v14` du natif (N6.3b3) : le moteur exécute le
   **contrat**, pas l'intégration du modèle ; un chef `v14` remplacera l'instrument plus tard.
2. **3 articles anglais**, un seul genre : les statuts (12/1/1, 11/3/0, 9/5/0) sont des exemples,
   pas une distribution ; la couverture française n'est pas mesurée ici.
3. **Les rôles sont heuristiques** et entrent dans le hash : un rôle instable change l'identité
   ordonnée (limite déjà nommée par N6.1a).
4. **Seul le moteur numpy exécute les blocs** ; le moteur **Rust** valide `--rsn` sans exécuter, et
   la section `rsn` du manifeste n'est pas lue (le RSN reste un **sidecar** passé en argument).
5. **Le bloc `preuve` reste un outil séparé** (`bloc_preuve.py`) : il n'est pas dans le moteur.
6. **Le coût moteur** (≈ 1,2 s) inclut le chargement du décomposeur à chaque processus ; il n'est
   pas un débit de production.

## 8. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/rsn_blocs.py`](../tools/rsn_blocs.py) | les blocs `identite` et `flou`, l'exécution, les refus, la mesure |
| [`../tools/drvm_infere.py`](../tools/drvm_infere.py) | le moteur : `--rsn-texte`, `--rsn-fichier`, `--rsn-blocs`, trace |
| [`../tools/rsn_atomes.py`](../tools/rsn_atomes.py) | `surface` : l'instrument, une seule lecture de la surface |
| [`../tools/compose_sens.py`](../tools/compose_sens.py) | la composition N6.6e exécute les mêmes blocs |
| [`../tools/porte-rsn.sh`](../tools/porte-rsn.sh) | la porte : 8 cas (refus + exécution) |
| [`../docs/implantation/format-rsn.md`](../docs/implantation/format-rsn.md) | la spécification (`RSN_BLOC`, § 7 mis à jour) |
| [`rsn-blocs.json`](rsn-blocs.json) | les mesures par article, les refus, les contrôles |

Reproduction :

```bash
python3 tools/rsn_blocs.py --mesure --articles 3 --json reports/rsn-blocs.json
bash tools/porte-rsn.sh
python3 tools/compose_sens.py --articles 3 --json /tmp/composition-sens.json
```

## 9. Verdict

- **Le moteur exécute `identite` et `flou`** sur un texte : document RSN valide, trace déterministe,
  **11/11 contrôles**.
- **L'identité est celle du codec** (hash `4cfe5c19…` sur l'article 1) et celle de la composition
  N6.6e ; le mélange garde le sac et change l'ordre.
- **Les refus sont nommés** : `RSN_BLOC` (kind inconnu, bloc manquant), `RSN_HASH` (document
  corrompu), code 3.
- **Ce qui reste** : la section `rsn` du manifeste (sidecar → manifeste), l'exécution des blocs par
  le moteur Rust, le bloc `preuve` dans le moteur, et le chef `v14` à la place de l'instrument.
