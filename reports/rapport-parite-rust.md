# La parité Rust de la porte RSN — la brique SHA-256 est en place

> **Ligne de roadmap** : **N6.6d** (les trois mondes) · **Date** : 2026-11-28
> **Verdict** : ✅ **première brique de la parité : le SHA-256 du moteur Rust est bit-exact.**
> `drave-core` est **std-seul** (aucune crate, choix du dépôt) ; le module
> [`sha256.rs`](../drave-core/src/sha256.rs) implémente **FIPS 180-4** en pur `std`, passe les **4**
> vecteurs NIST (vide/`abc`, 448 bits, 896 bits, 1 000 octets) et rend, sur le **corps canonique d'un
> vrai document RSN**, le **même hash** que le codec Python (`4cfe5c19…`) et que `sha256sum`. Le CLI
> gagne `drave --sha256 FICHIER` (et `--sha256 --texte TEXTE`).
> **Dispositif** : `cargo build --release` (**52,69 s**) ; `cargo test --release sha256`
> (**4/4**) ; la comparaison sur `reports/format-rsn.json` (document 1) : le hash attendu, le hash
> Rust, le hash de `sha256sum` — les trois coïncident.
> **Contrôles** : les vecteurs NIST (dont la frontière de bloc à 1 000 octets) ; un vrai corps RSN
> (pas un cas de synthèse) ; et `sha256sum` comme tiers.
> **Ce qui reste pour la parité complète** : le **grand entier** (le produit de premiers fait des
> centaines de chiffres, et `std` n'a pas de big-int), le **JSON canonique** (l'ordre des clés et la
> sérialisation), et la **logique des 12 refus** dans le moteur Rust. Ce sont des briques pures, du
> même ordre que celle-ci.
> **JSON** : [`parite-rust.json`](parite-rust.json) · **Module** :
> [`../drave-core/src/sha256.rs`](../drave-core/src/sha256.rs) · **Porte** :
> [`rapport-porte-rsn.md`](rapport-porte-rsn.md).

## 1. La contrainte, et la brique

`drave-core` est **std-seul** : pas de `sha2`, pas de `num-bigint`, pas de `serde_json`. La parité
avec le codec Python demande donc des **briques pures**. La première est le **SHA-256**, que le
moteur numpy utilise pour l'identité du corps RSN.

## 2. Les preuves

| preuve | résultat |
|---|---|
| `cargo test --release sha256` | **4/4** vecteurs NIST (vide/`abc`, 448 bits, 896 bits, 1 000 octets) |
| hash du corps canonique (document 1 de `format-rsn.json`) | `4cfe5c19…` — **identique** au codec Python et à `sha256sum` |
| `drave --sha256 --texte abc` | `ba7816bf…` — le vecteur NIST standard |
| build release | **52,69 s** |

**Pourquoi 1 000 octets** : la frontière de bloc (le padding traverse deux blocs) est l'endroit où
les implémentations fautives se séparent. Le test y passe.

## 3. Ce qui reste

| brique | difficulté | mesure |
|---|---|---|
| le **grand entier** (produit de premiers) | `std` n'a pas de big-int ; il faut une multiplication et un formatage décimaux purs | le produit d'un vrai document (11–32 chiffres) |
| le **JSON canonique** | l'ordre des clés, les séparateurs, l'UTF-8 | le même corps → les mêmes octets qu'en Python |
| les **12 refus** | la logique de validation, dans le moteur | la porte `porte-rsn` côté Rust |

**L'ordre** : le JSON canonique d'abord (il conditionne le hash), puis le grand entier, puis les
refus. Chacun est une brique pure, testable isolément — comme le SHA-256.

## 4. Ce qui pourrait rendre cette fiche fausse

1. **Une brique n'est pas la parité** : le moteur Rust ne refuse encore **aucun** `rsn` ; le codec
   Python reste la seule porte. La fiche dit « première brique », pas « parité ».
2. **Le CLI hache des octets** : la parité exige le **JSON canonique** ; le test compare le hash du
   corps déjà canonisé par Python. La canonicalisation Rust reste à écrire.
3. **Le build** : 52,69 s sur cette machine ; l'ajout de modules allongera le temps, pas la
   correction.
4. **Le big-int** : le produit de premiers d'un document réel (11–32 chiffres ici) tiendra dans un
   grand entier simple ; à 10⁶ tokens, il faudra une vraie arithmétique.

## 5. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../drave-core/src/sha256.rs`](../drave-core/src/sha256.rs) | le module (FIPS 180-4, 4 tests) |
| [`../drave-core/src/main.rs`](../drave-core/src/main.rs) | le CLI `--sha256` |
| [`parite-rust.json`](parite-rust.json) | les vecteurs, la comparaison, le reste |
| [`rapport-porte-rsn.md`](rapport-porte-rsn.md) | la porte côté Python |

Reproduction :

```bash
cd drave-core && cargo test --release sha256 && cargo build --release
cd .. && ./drave-core/target/release/drave --sha256 /tmp/corps-canonique.json
```

## 6. Verdict

- **Le SHA-256 du moteur Rust est bit-exact** : 4/4 vecteurs NIST, et le hash d'un vrai corps RSN
  coïncide avec le codec Python et `sha256sum`.
- **La parité n'est pas finie** : le grand entier, le JSON canonique et les 12 refus restent —
  trois briques pures, du même ordre.
- **La contrainte std-seul est tenue** : aucune crate ajoutée.
