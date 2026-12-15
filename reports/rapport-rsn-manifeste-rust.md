# N6.6f suite — section `rsn` du manifeste DRVM et blocs `identite`/`flou` exécutés par le moteur Rust

> **Ligne de roadmap** : **N6.6f** (les trois mondes) · **Date** : 2026-12-15
> **Verdict** : ✅ **la section `rsn` du manifeste est LUE et VALIDÉE par les deux lecteurs
> (Python et Rust), et le moteur Rust EXÉCUTE les blocs `identite` et `flou` sur une entrée
> structurée — document canonique identique octet pour octet à `tools/rsn_blocs.py`.** Sur 3
> articles de la DUDH anglaise, les sorties Rust et Python sont **égales octet pour octet**
> (`1 125`, `1 720`, `866` octets canoniques ; hashes `4cfe5c19…`, `47651c6e…`, `c3b41454…`),
> la trace `{blocs, hash, produit}` est **égale** après parsing (hash et produit inclus), le
> document est valide et son identité est celle du codec de référence
> (`reports/format-rsn.json`). **16/16 contrôles**, dont les refus nommés (clé inconnue,
> `kind` inconnu, `schema`/`version` faux, `id` dupliqué, entrée malformée) **des deux côtés**.
> La porte [`../tools/porte-rsn.sh`](../tools/porte-rsn.sh) passe de **8 à 11 cas**, ses anciens
> cas intacts ; `cargo test --release` : **167 tests verts** ; les portes `porte-drvm-listes`,
> `porte-n3-court`, `porte-n3-moteurs`, `porte-n3-route`, `porte-n3-variante` restent **vertes**.
> **Dispositif** : `tools/drvm.py` et `drave-core/src/drvm.rs` (section `rsn` optionnelle, clés
> fermées : `schema` `"RSN"`, `version` `0`, `ports` `{nom,type,bloc}`, `blocs` `{id,kind}`,
> kinds `identite`/`flou`) ; `tools/drvm_infere.py` (blocs du manifeste si `--rsn-blocs` absent,
> défaut `identite,flou`, `--rsn-blocs` explicite prioritaire et validé `RSN_BLOC`) ;
> `drave-core/src/rsn_blocs.rs` (`--rsn-entree FICHIER.json`, réutilise `rsn.rs` pour SHA-256,
> produit, canonique, parseur JSON) ; `tools/rsn_blocs.py` (entrée structurée + `--entree`/
> `--canonique`) ; l'instrument du texte reste le décomposeur Panini (7 542 mots EN), τ_haut = **0,01**.
> **Contrôles négatifs** : clé `extra` dans `rsn` → refus Python `clé inconnue dans rsn : extra` et
> Rust code 3 nommé ; kind `magique` → refus Python et Rust code 3 ; `schema` faux, `version` 1,
> `id` dupliqué → refus des deux côtés ; manifeste **sans** `rsn` toujours accepté ; `--rsn-blocs
> identite,inconnu` avec manifeste valide → `RSN_BLOC` code 3 ; `--rsn-entree` kind inconnu →
> `RSN_BLOC` code 3 ; entrée malformée → `RSN_ENTREE` code 3 (Python et Rust) ; deux exécutions
> Rust identiques ; document corrompu / kind inconnu / bloc manquant restent refusés (cas 2, 4, 8
> de la porte, inchangés).
> **Ce qui pourrait le rendre faux** : le **texte** n'est pas exécuté par Rust (pas de lexique
> Rust) : le Rust consomme l'entrée structurée produite par l'instrument Python, pas un texte brut ;
> l'égalité octet pour octet repose sur `python_float_repr` (reproduction du `json.dumps` Python :
> arrondi + notation scientifique/`.0`), vérifiée sur les 3 articles mais pas sur une distribution
> aléatoire de flottants aux cas limites ; les rôles restent heuristiques et entrent dans le hash ;
> corpus de **3 articles anglais** ; la section `rsn` du manifeste ne porte pas le document RSN
> lui-même (le sidecar `--rsn` reste à vérifier) ; le bloc `preuve` reste un outil séparé.
> **JSON** : [`rsn-manifeste-rust.json`](rsn-manifeste-rust.json) · **Spécification** :
> [`../docs/implantation/format-rsn.md`](../docs/implantation/format-rsn.md) · **Porte** :
> [`../tools/porte-rsn.sh`](../tools/porte-rsn.sh).

## 1. La question

La composition `identite` + `flou` était exécutée par le moteur numpy (`drvm_infere.py`, N6.6f)
et la section `rsn` du manifeste DRVM n'était qu'une **proposition** de la spécification ; le
moteur Rust validait `--rsn` mais n'exécutait aucun bloc. Question : la section `rsn` est-elle
**lue et validée** par les deux lecteurs, et le moteur **Rust** rend-il le **même document RSN
canonique** que Python sur la même entrée, sans lexique ?

## 2. Ce qui a été ajouté

| pièce | ce qui change | garantie |
|---|---|---|
| `tools/drvm.py` | `rsn` ajouté aux clés racine connues ; `_valide_rsn` : clés fermées `{schema,version,ports,blocs}`, ports `{nom,type,bloc}`, blocs `{id,kind}`, kinds `identite`/`flou`, `id` unique | manifeste sans `rsn` valide comme avant ; clé/schema/version/kind/doublon refusés et nommés |
| `drave-core/src/drvm.rs` | `rsn` optionnelle dans `CLES_RACINE` ; `verifie_rsn` miroir de Python ; 1 test Rust ajouté | même lecture/validation dans les deux moteurs |
| `tools/drvm_infere.py` | `--rsn-blocs` par défaut `None` ; si absent et manifeste avec `rsn`, exécute les blocs déclarés ; sinon `identite,flou` ; explicite prioritaire | manifeste → blocs ; trace inchangée/déterministe |
| `drave-core/src/rsn_blocs.rs` + `rsn.rs` + `main.rs` | `--rsn-entree FICHIER.json` : entrée `{atomes,ordre,niveaux,degres,inconnus,contenus}` (+ `confiance`/`fonction`/`langue`/`jetons` optionnels) → document canonique (stdout) + trace (stderr) | égalité octet Python/Rust ; refus `RSN_BLOC`/`RSN_ENTREE` code 3 |
| `tools/rsn_blocs.py` | accepte l'entrée structurée dans `executer_sur_entree` (même normalisation que Rust) ; `--entree E.json [--canonique]` | référence de parité exécutable |

## 3. Les mesures (DUDH anglaise, articles 1 à 3)

| art | jetons | contenus | atomes | produit (ch.) | hash | statuts vrai/inconnu/faux | octets canoniques | = Python octet | trace = | déterm. | = codec |
|---:|---:|---:|---:|---:|---|---:|---:|---|---|---|---|
| 1 | 30 | 15 | 7 | 11 | `4cfe5c1924e9406d…` | 12/1/1 | 1 125 | oui | oui | oui | oui |
| 2 | 77 | 42 | 8 | 32 | `47651c6ee79ca626…` | 11/3/0 | 1 720 | oui | oui | oui | oui |
| 3 | 12 | 6 | 3 | 4 | `c3b414545fb15a22…` | 9/5/0 | 866 | oui | oui | oui | oui |

Les trois hashes et produits sont ceux du codec N6.1a (`reports/format-rsn.json`, corps et
identités) et de la composition N6.6e ; le document Rust est **octet pour octet** le document
canonique Python (`rsn_blocs.executer_sur_entree`) ; la trace Rust, lue sur `stderr` après
`RSN TRACE : `, est **égale** à la trace Python (`blocs`, `hash`, `produit`, sorties des blocs).
Statuts et `inconnu`/`couverture` : art 1 `0,0 / 1,0`, art 2 `0,2143 / 0,7857`, art 3 `0,5 / 0,5`.

## 4. Les contrôles — 16/16, et la porte

| contrôle | résultat |
|---|---|
| égalité octets Rust/Python (3 entrées) | oui (3/3) |
| document valide (codec Python) | oui (3/3) |
| trace Rust == trace Python | oui (3/3) |
| trace : `hash`/`produit` == document | oui (3/3) |
| déterminisme Rust (deux exécutions, stdout+stderr) | oui (3/3) |
| identité == codec `format-rsn.json` | oui (3/3) |
| manifeste `rsn` valide accepté Python **et** Rust | oui |
| manifeste **sans** `rsn` accepté Python **et** Rust | oui |
| `rsn` clé inconnue (`extra`) → refus Python + Rust (code 3, `clé inconnue dans rsn : extra`) | oui |
| `rsn` kind inconnu (`magique`) → refus Python + Rust (code 3, `kind de bloc rsn inconnu : magique`) | oui |
| `rsn` `schema` faux / `version` 1 / `id` dupliqué → refus Python + Rust (code 3) | oui |
| `drvm_infere` : blocs déclarés exécutés sans `--rsn-blocs` ; défaut sans `rsn` ; override explicite | oui (3/3) |
| `drvm_infere` : `--rsn-blocs identite,inconnu` (même sur manifeste valide) → `RSN_BLOC` code 3 | oui |
| `drvm_infere` : manifeste `rsn` invalide sans `--rsn-blocs` → `REFUS RSN : RSN_MANIFESTE` code 3 | oui |
| Rust `--rsn-entree --rsn-blocs identite,inconnu` → `RSN_BLOC` code 3 | oui |
| entrée structurée malformée → `RSN_ENTREE` code 3 (Python `rsn_blocs.py --entree` et Rust) | oui |

**La porte** `tools/porte-rsn.sh` tenait 8 cas ; elle en tient **11** : les cas 1 à 8 (validation
du document, hash faux/absent/illisible, codec/moteur Rust `--rsn`, exécution numpy, refus
`RSN_BLOC`/`RSN_HASH`) sont **inchangés**, et 9–11 couvrent le manifeste `rsn` (lecture,
validation, exécution pilotée par le manifeste, refus clé/kind des deux côtés), l'égalité
Rust/Python sur entrée structurée (3 articles, déterministe, hash/produit/trace) et les refus
nommés du Rust (`RSN_BLOC`, `RSN_ENTREE`, code 3).

`cargo test --release` : **167 tests verts** (0 échec), dont `la_section_rsn_est_optionnelle_et_validee`
et 4 tests `rsn_blocs` (document canonique/trace, flou/arrondis, refus nommés, flottants Python).
`cargo build --release` : OK.

## 5. Limites et ce qui pourrait rendre cette fiche fausse

1. **Le texte reste Python** : le Rust n'a pas le lexique ; `--rsn-entree` consomme l'entrée
   structurée produite par l'instrument (décomposeur Panini). Le Rust exécute le **contrat** des
   blocs, pas la lecture de surface.
2. **Parité des flottants** : l'égalité octet pour octet exige le même rendu que
   `json.dumps` Python ; `python_float_repr` le reproduit (arrondi, notation scientifique si
   exposant < -4 ou ≥ 16, `.0`), vérifié sur les 3 articles ; un cas limite d'arrondi non couvert
   par ces entrées pourrait diverger.
3. **3 articles anglais**, rôles heuristiques (dans le hash) : les statuts et tailles sont des
   exemples, pas une distribution.
4. **La section `rsn` déclare des blocs, pas un document** : le RSN sidecar passé par `--rsn`
   doit toujours être vérifié ; un DRVM sans `--rsn` n'est pas vérifié.
5. **Le bloc `preuve`** reste séparé (`tools/bloc_preuve.py`) ; et l'instrument reste le
   décomposeur, pas le chef `v14` du natif (N6.3b3).

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/drvm.py`](../tools/drvm.py) | lecteur DRVM : section `rsn` optionnelle validée |
| [`../drave-core/src/drvm.rs`](../drave-core/src/drvm.rs) | lecteur DRVM Rust : même validation + tests |
| [`../tools/drvm_infere.py`](../tools/drvm_infere.py) | blocs RSN du manifeste sans `--rsn-blocs`, défaut, override |
| [`../tools/rsn_blocs.py`](../tools/rsn_blocs.py) | entrée structurée, `--entree`, `--canonique` |
| [`../drave-core/src/rsn_blocs.rs`](../drave-core/src/rsn_blocs.rs) | blocs `identite`/`flou` Rust sur entrée structurée + tests |
| [`../drave-core/src/rsn.rs`](../drave-core/src/rsn.rs) | SHA-256/produit/canonique/parseur réutilisés ; test document réparé |
| [`../drave-core/src/main.rs`](../drave-core/src/main.rs) | CLI `--rsn-entree` |
| [`../tools/porte-rsn.sh`](../tools/porte-rsn.sh) | porte : 11 cas |
| [`../docs/implantation/format-rsn.md`](../docs/implantation/format-rsn.md) | spécification § 7 mise à jour |
| [`rsn-manifeste-rust.json`](rsn-manifeste-rust.json) | les mesures et les 16 contrôles |

Reproduction :

```bash
cd drave-core && cargo test --release && cargo build --release && cd ..
bash tools/porte-rsn.sh
# parité directe sur une entrée structurée :
python3 tools/rsn_blocs.py --entree ENTREE.json --canonique > /tmp/py.canon
./drave-core/target/release/drave --rsn-entree ENTREE.json > /tmp/rs.canon
cmp /tmp/py.canon /tmp/rs.canon
```

## 7. Verdict

- **Section `rsn`** : optionnelle, lue et validée par les **deux** lecteurs ; un manifeste sans
  `rsn` reste valide ; clé inconnue, schema/version faux, kind inconnu, id dupliqué refusés.
- **Moteur numpy** : sans `--rsn-blocs`, exécute les blocs déclarés par le manifeste, sinon
  `identite,flou` ; `--rsn-blocs` explicite prévaut et reste validé/refusé `RSN_BLOC`.
- **Moteur Rust** : exécute `identite` et `flou` sur l'entrée structurée ; document canonique
  **identique octet pour octet** à Python sur 3 articles réels, trace hash/produit égale,
  refus nommés code 3 (`RSN_BLOC`, `RSN_ENTREE`). **16/16 contrôles**, porte **11 cas** verte.
