# La parité Rust de la porte RSN — les trois briques sont bit-exactes

> **Ligne de roadmap** : **N6.6d** (les trois mondes) · **Date** : 2026-11-28
> **Verdict** : ✅ **la parité a ses trois briques de base, bit-exactes, et ses premiers refus.** `drave-core`
> est **std-seul** (aucune crate) ; il porte désormais un **SHA-256** (FIPS 180-4, **4/4** vecteurs
> NIST), un **JSON canonique** du corps RSN (clés triées, échappement standard, **identique** à
> `json.dumps` sur un vrai document), et un **grand entier** (le produit de premiers, base 10⁹,
> **identique** à Python sur 11 et **32** chiffres). Le CLI gagne `--sha256` et `--rsn-corps`.
> **Les refus de corps sont faits** : `RSN_ATOME`, `RSN_ORDRE`, `RSN_NIVEAUX`, `RSN_HASH`,
> `RSN_PRODUIT` — code **3**, `REFUS RSN : <CODES>` ; le CLI prend `--attendu <sha256>` et
> `--produit <produit>`. **Il reste les refus de document** (format, version, clés, fuite), qui
> exigent un **parseur JSON** pur std, puis la porte complète.
> **Dispositif** : `cargo build --release` (**~54 s**) ; `cargo test --release rsn` (**4/4**) ;
> `drave --rsn-corps FICHIER [--canonique]` rend le canonique, le hash et le produit ; la comparaison
> porte sur les documents 1 et 2 de [`format-rsn.json`](format-rsn.json).
> **Contrôles** : les vecteurs NIST (dont la frontière de bloc) ; le hash, le canonique et le produit
> d'un **vrai** document RSN contre le codec Python ; et deux tailles de produit (11 et 32 chiffres).
> **Ce qui pourrait le rendre faux** : trois briques ne sont pas la porte — le moteur Rust ne refuse
> encore **aucun** `rsn` ; la canonicalisation est testée sur un document ; le produit à 10⁶ tokens
> demandera une arithmétique plus large.
> **JSON** : [`parite-rust.json`](parite-rust.json) · **Modules** :
> [`../drave-core/src/sha256.rs`](../drave-core/src/sha256.rs) ·
> [`../drave-core/src/rsn.rs`](../drave-core/src/rsn.rs) · **Porte** :
> [`rapport-porte-rsn.md`](rapport-porte-rsn.md).

## 1. Les trois briques

| brique | fichier | preuve | bit-exact ? |
|---|---|---|---|
| **SHA-256** (FIPS 180-4) | `sha256.rs` | **4/4** vecteurs NIST (vide/`abc`, 448, 896, 1 000 octets) ; le hash du corps RSN = le codec Python = `sha256sum` | ✅ |
| **JSON canonique** | `rsn.rs` | clés triées, échappement standard ; le canonique du **document 1** est **identique** à `json.dumps(ensure_ascii=False, sort_keys=True)` | ✅ |
| **grand entier** (produit de premiers) | `rsn.rs` | base 10⁹ ; le produit du document 1 (**11** chiffres) et du document 2 (**32** chiffres) est **identique** à Python | ✅ |

**Les tests unitaires** : `cargo test --release rsn` → **4/4** (le corps simple, l'échappement,
les petits produits, le symbole inconnu) ; `cargo test --release sha256` → **4/4** (NIST).

## 2. Le CLI

```bash
drave --sha256 FICHIER            # le hash des octets
drave --sha256 --texte TEXTE      # le hash d'une chaîne
drave --rsn-corps FICHIER [--canonique]   # le canonique, le hash et le produit du corps
```

Le `--rsn-corps` lit le format texte simple (`atomes SYM COMPTE`, `ordre SUITE`, `niveaux ROLE`) :
c'est la porte d'entrée des briques, pas encore le document RSN complet.

## 2 bis. Les refus de corps — 5 nommés, code 3

| refus | condition | vérifié sur |
|---|---|---|
| `RSN_ATOME` | un symbole hors des 14 | le test unitaire |
| `RSN_ORDRE` | un caractère de l'ordre hors des 14 (et `·`) | le test unitaire |
| `RSN_NIVEAUX` | `len(niveaux) != len(ordre)` | le test unitaire |
| `RSN_HASH` | le hash recalculé diffère de `--attendu` | le **document 1** (code 3) |
| `RSN_PRODUIT` | le produit recalculé diffère de `--produit` | le **document 1** (code 3) |

**Les preuves** : `cargo test --release rsn` → **7/7** (dont les 6 tests de refus) ; le CLI sur le
document 1 : **valide** (code 0, le produit rendu), **hash faux** (code 3, `RSN_HASH`), **produit
faux** (code 3, `RSN_PRODUIT`). C'est le même contrat que `porte-rsn` côté Python, pour le corps.

## 3. Ce qui reste

| brique | difficulté | mesure |
|---|---|---|
| les **refus de corps** (symbole, ordre, niveaux, hash, produit) | faible : les briques sont là | 5 refus nommés, code 3 |
| les **refus de document** (format, version, clés, fuite) | moyenne : il faut un **parseur JSON** pur std | les 7 refus restants |
| la **porte complète** | l'intégration au CLI du moteur | le même comportement que `porte-rsn` (4/4, code 3) |

**L'ordre** : les refus de corps d'abord (ils testent les trois briques), puis le parseur JSON et les
refus de document, puis la porte.

## 4. Ce qui pourrait rendre cette fiche fausse

1. **Trois briques ne sont pas la porte** : le moteur Rust ne refuse encore aucun `rsn` ; le codec
   Python reste la seule porte. La fiche dit « briques », pas « parité ».
2. **La canonicalisation est testée sur un document** (le 1) ; les cas d'échappement réels (guillemets
   dans un rôle) sont couverts par un test unitaire, pas par un document.
3. **Le produit à 10⁶ tokens** (des centaines de chiffres) tiendra dans la base 10⁹ (des dizaines de
   membres), mais la multiplication est en O(n²) : le coût est à mesurer.
4. **Le parseur JSON** n'existe pas : les refus de document attendent.

## 5. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../drave-core/src/sha256.rs`](../drave-core/src/sha256.rs) | le SHA-256 (4 tests NIST) |
| [`../drave-core/src/rsn.rs`](../drave-core/src/rsn.rs) | le JSON canonique, le grand entier (4 tests) |
| [`../drave-core/src/main.rs`](../drave-core/src/main.rs) | les CLI `--sha256` et `--rsn-corps` |
| [`parite-rust.json`](parite-rust.json) | les trois briques, les comparaisons, le reste |
| [`rapport-porte-rsn.md`](rapport-porte-rsn.md) | la porte côté Python (4/4) |

Reproduction :

```bash
cd drave-core && cargo test --release && cargo build --release
cd .. && ./drave-core/target/release/drave --rsn-corps /tmp/corps.txt --canonique
```

## 6. Verdict

- **Les trois briques de la parité sont bit-exactes** : SHA-256 (4/4 NIST), JSON canonique, grand
  entier (11 et 32 chiffres).
- **La contrainte std-seul est tenue** : aucune crate.
- **La porte Rust a ses refus de corps** (5 nommés, code 3) ; il reste les refus de document (le
  parseur JSON) et l'intégration complète.
