# N6.6f suite — le noyau CIC porté en Rust : le bloc `preuve` exécuté par `drave-core`

> **Ligne de roadmap** : **N6.6f** (les trois mondes) · **Date** : 2026-12-17
> **Verdict** : ✅ **le bloc `preuve` est exécuté de bout en bout par le moteur Rust** —
> le noyau CIC-lite de `tools/verificateur_cic.py` est porté dans `drave-core/src/cic.rs`
> (format de de Bruijn canonique, portée, noyau bidirectionnel, conversion, corpus d'or
> embarqué) et branché dans `rsn_blocs.rs` / `main.rs` (`--rsn-preuve`,
> `--rsn-entree --rsn-blocs preuve`, composition `identite,flou,preuve`). **Parité
> Python↔Rust** : **42/42** entrées du corpus (verdict, code, JSON `preuve`, trace,
> rejeux identiques), **36/36** preuves altérées rejetées (parité de code et de trace),
> **6/6** refus typés du contrat, **12/12** refus du codec RSN dans le bloc, **3/3**
> compositions sur les articles DUDH 1–3 (document canonique **identique octet pour
> octet** à Python et **inchangé** par `preuve`, verdict `accepte`, `rsn_sha256` lié).
> `RSN_PREUVE_RUST` n'est plus émis ni présent dans le source. **22/22 contrôles** dans
> [`rsn-preuve-rust.json`](rsn-preuve-rust.json).
> **Dispositif** : `drave-core/src/cic.rs` (nouveau) ; `drave-core/src/rsn_blocs.rs`
> (extraction preuve, jugement CIC, composition, trace) ; `drave-core/src/rsn.rs`
> (`verifier_json` fidèle à `rsn_codec.verifier`, parseur JSON optimisé) ;
> `drave-core/src/main.rs` (`--rsn-preuve`, `--rsn-entree`) ;
> `work/n6-6f-preuve-rust/mesurer.py` ; `tools/tests/test_rsn_preuve.py` (7e test remplacé) ;
> `tools/porte-rsn.sh` (cas 12 étendu à la parité Rust) ; corpus d'or CIC
> `tools/tests/cic/corpus_dor_cic_v1.json` (sha256 vérifié à la compilation) ; DUDH anglaise
> articles 1–3.
> **Contrôles négatifs** : 36 preuves altérées d'un octet rejetées ; 6 codes de refus
> typés à parité ; 12 refus du codec RSN à parité ; document RSN falsifié → `RSN_HASH`
> (code 3) ; clé inconnue → `PREUVE_CLE` (code 3) ; `rsn` non objet → `RSN_FORMAT`
> (code 3) ; preuve absente en composition → `RSN_ENTREE (clé absente : preuve)` (code 3) ;
> kind inconnu → `RSN_BLOC` (code 3) ; rejeu Rust identique 42/42 ; non-trivialité
> (36 `accepte` / 6 `rejette`, un noyau accepte-tout ou rejette-tout échoue) ;
> recherche `RSN_PREUVE_RUST` dans `drave-core/src` vide.
> **Ce qui pourrait le rendre faux** : corpus CIC jouet (42 entrées) ; le noyau Rust est un
> **port** du noyau Python (même sémantique, pas une seconde implémentation indépendante) ;
> le document RSN est lié par `sha256` (vérifié puis recopié), la preuve CIC ne porte pas
> sur le document ; composition sur 3 articles anglais et une seule preuve `eq(2,2)` ;
> le parseur JSON `rsn::Json` stocke les nombres en `f64` : un document RSN invalide écrivant
> un compte entier sous forme flottante (`1.0`) serait lu comme entier (les flottants non
> entiers `1.5` sont bien refusés `RSN_FLOTTANT`) ; la sortie CLI Rust `--rsn-preuve` omet
> `durees_ms` (non déterministe) et trie les clés — la parité est sur les champs
> déterministes (`preuve`, `trace`) et sur les octets canoniques.

## 1. Le contrat exécuté par le moteur Rust

| entrée | sortie | refus |
|---|---|---|
| `--rsn-preuve F` : plate `{preuve_hex, type_hex, empreinte[, rsn]}` ou enveloppée `{"preuve": {...}, "rsn": <doc>}` | JSON déterministe `{blocs, preuve:{verdict, code, rsn_valide[, rsn_sha256]}, schema, trace, version}` (clés triées, sans `durees_ms`) | contrat typé `PREUVE_ENTREE`, `PREUVE_DECODE`, `PREUVE_OUVERTE`, `PREUVE_TYPE_OUVERT`, `PREUVE_TYPE_MAL_FORME`, `PREUVE_EMPREINTE` (verdict `refus`, code 0) ; processus code 3 : `PREUVE_CLE`, `RSN_FORMAT`, codes du codec RSN (`RSN_HASH`, …) |
| `--rsn-entree F --rsn-blocs preuve` | même chemin `preuve` seul ; `preuve` JSON sur stdout, `RSN TRACE : …` sur stderr | idem |
| `--rsn-entree F --rsn-blocs identite,flou,preuve` : entrée structurée + `"preuve": {preuve_hex, type_hex, empreinte}` | document RSN canonique **inchangé** sur stdout (octets Python), trace sur stderr avec le bloc `preuve` et `rsn_sha256` du document composé | preuve absente → `RSN_ENTREE (clé absente : preuve)` ; clé inconnue → `PREUVE_CLE` ; `preuve` hors composition → `RSN_ENTREE (clé inconnue dans l'entrée : preuve)` |

Le contrat de jugement suit l'ordre exact de `bloc_preuve.py:juger` : champs présents et
non vides (`PREUVE_ENTREE`) → hexadécimal + décodage canonique (`PREUVE_DECODE`) → preuve
close (`PREUVE_OUVERTE`) → type sans indice hors portée (`PREUVE_TYPE_OUVERT`) → type bien
formé `[] ⊢ A : sort n` (`PREUVE_TYPE_MAL_FORME`) → `sha256(preuve || type)`
(`PREUVE_EMPREINTE`) → `accepte`/`rejette` (`OK`). Le document RSN est validé par
`rsn::verifier_json` (mêmes codes et ordre que `rsn_codec.verifier`) puis son `sha256` est
recopié dans `rsn_sha256`. `identite`/`flou` restent strictement inchangés (porte-rsn
cas 10 : 3 entrées, document canonique et trace identiques octet pour octet).

## 2. Parité mesurée (Rust ↔ Python)

| mesure | résultat |
|---|---:|
| entrées du corpus : verdict **et** code | **42/42** (36 `accepte`, 6 `rejette`, 0 `refus`) |
| sortie `preuve` identique à `rsn_blocs.executer_preuve` | **42/42** |
| trace identique (objet et JSON canonique trié) | **42/42** |
| rejeux Rust identiques (sortie octet pour octet) | **42/42** |
| preuves altérées d'un octet rejetées | **36/36** |
| altérées : parité de code et de trace | **36/36** |
| refus typés du contrat (`ENTREE`, `DECODE`, `EMPREINTE`, `TYPE_OUVERT`, `OUVERTE`, `TYPE_MAL_FORME`) | **6/6** |
| refus du codec RSN dans le bloc (`rsn_codec.autotest`, 12 cas) | **12/12** |
| document RSN lié par `rsn_sha256` (`4cfe5c19…`) | oui |
| document RSN falsifié → `RSN_HASH` (code 3) | oui |
| clé inconnue → `PREUVE_CLE` (code 3) ; `rsn` non objet → `RSN_FORMAT` (code 3) | oui |
| preuve manquante en composition → `RSN_ENTREE` (code 3) ; kind inconnu → `RSN_BLOC` (code 3) | oui |
| `RSN_PREUVE_RUST` dans le source Rust | absent |
| contrôles JSON | **22/22** |

**Composition `identite,flou,preuve` (DUDH anglaise, articles 1–3, preuve `eq(2,2)`)** :

| art | jetons | hash | doc = sans `preuve` | doc = `format-rsn` | canonique Rust = Python (octet) | trace Rust = Python | verdict | `rsn_sha256` lié | ms Rust CLI | ms `preuve` Python |
|---:|---:|---|---:|---:|:---:|:---:|---|---:|---:|---:|
| 1 | 30 | `4cfe5c1924e9406d…` | oui | oui | oui | oui | `accepte`/`OK` | oui | 5,783 | 0,151 |
| 2 | 77 | `47651c6ee79ca626…` | oui | oui | oui | oui | `accepte`/`OK` | oui | 5,715 | 0,211 |
| 3 | 12 | `c3b414545fb15a22…` | oui | oui | oui | oui | `accepte`/`OK` | oui | 4,382 | 0,137 |

**Durées** (42 entrées, même machine) :

| mesure | résultat |
|---|---:|
| CLI Rust `--rsn-preuve` (moyenne, 42 appels ; total 220,043 ms) | **5,239 ms** |
| CLI Rust `--rsn-entree … --rsn-blocs identite,flou,preuve` (moyenne 3 art.) | **5,293 ms** |
| CLI Python `rsn_blocs.py --preuve` (moyenne, chargement inclus) | **87,329 ms** |
| bloc Python `preuve` en processus (moyenne) | **5,143 ms** (mural 5,203 ms) |

La CLI Rust inclut le démarrage du processus et le parsing du corpus embarqué (46 Ko) ;
elle est ~16,7× plus rapide que la CLI Python équivalente, et à parité avec le seul bloc
Python en processus (5,2 ms contre 5,1 ms).

## 3. Tests et portes

| commande | résultat |
|---|---|
| `(cd drave-core && cargo test --release)` | **174 passed**, 0 failed (5 tests `cic::tests` + 2 tests `rsn_blocs::tests` preuve, 1 ancien refus remplacé) |
| `PYTHONPATH=. python3 tools/tests/test_rsn_preuve.py` | **7/7** (le 7e verrouille 42 + 36 + 6 refus + RSN + composition 3 articles Rust) |
| `pytest -q tools/tests/test_rsn_preuve.py tools/tests/test_rsn_noyau.py tools/tests/test_rsn.py tools/tests/test_verificateur_cic.py` | **38 passed** |
| `bash tools/porte-rsn.sh` | **12 cas**, vert, 17,5 s (cas 12 : preuve Python **et** Rust, parité verdict/code/document/trace) |
| `bash tools/porte-trois-niveaux.sh` | verte, 2,9 s |
| `PYTHONPATH=. python3 work/n6-6f-preuve-rust/mesurer.py` | **22/22 contrôles** → `reports/rsn-preuve-rust.json` |

## 4. Limites et ce qui reste

- **Pas de seconde implémentation indépendante** : `cic.rs` est un port fidèle de
  `verificateur_cic.py` (même ordre des contrôles, mêmes étiquettes, même noyau) ; la
  garantie de correction du noyau reste `porte-cic.sh` côté Python, la parité Rust vérifie
  le port sur les 42 entrées et les 36 altérations.
- **Corpus jouet** : 42 entrées CIC-lite ; un texte mathématique plus large demanderait
  d'autres vecteurs.
- **Liaison RSN** : le `sha256` du document est vérifié et recopié ; la preuve CIC ne porte
  pas sur le document.
- **Parseur JSON** : les nombres sont stockés en `f64` (`rsn::Json`) ; un document RSN
  invalide avec un compte écrit `1.0` ne serait pas distingué de l'entier `1`.
- **Composition** : une seule preuve (`eq(2,2)`) et 3 articles anglais.
- **Format CLI Rust** : `--rsn-preuve` rend un JSON déterministe trié sans `durees_ms` ;
  la comparaison octet pour octet porte sur le document canonique de composition et sur
  la trace canonique, pas sur un wrapper Python indenté contenant des durées.
- **Hors périmètre** : `docs/implantation/format-rsn.md` (retirer la mention « Python
  seulement » pour `preuve`), `reports/README.md`, `reports/INDEX.md`, `en-cours`,
  `roadmap`, `journal`, `backlog` n'ont pas été modifiés.

## 5. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../drave-core/src/cic.rs`](../drave-core/src/cic.rs) | noyau CIC-lite Rust : tags/varint/de Bruijn, `serialize`, `decode_exact`, portée, `Kernel` (`eval`, `nf`, `conv`, `infer`, `check`, `verify`, `type_bien_forme`), corpus embarqué + sha256, `juger_hex` |
| [`../drave-core/src/rsn_blocs.rs`](../drave-core/src/rsn_blocs.rs) | extraction preuve, `bloc_preuve`, exécution `preuve` seule et composition `identite,flou,preuve`, trace déterministe |
| [`../drave-core/src/rsn.rs`](../drave-core/src/rsn.rs) | `verifier_json` (ordre/codes de `rsn_codec.verifier`), parseur JSON optimisé |
| [`../drave-core/src/main.rs`](../drave-core/src/main.rs) | `--rsn-preuve`, `--rsn-entree` (preuve seule ou composition) |
| [`../tools/porte-rsn.sh`](../tools/porte-rsn.sh) | cas 12 : preuve Python + Rust, parité et refus |
| [`../tools/tests/test_rsn_preuve.py`](../tools/tests/test_rsn_preuve.py) | 7 tests Python, dont parité Rust 42/36/6 + composition |
| [`../work/n6-6f-preuve-rust/mesurer.py`](../work/n6-6f-preuve-rust/mesurer.py) | reproducteur des mesures et du JSON |
| [`rsn-preuve-rust.json`](rsn-preuve-rust.json) | mesures, détails des refus, 22 contrôles |

Reproduction :

```bash
(cd drave-core && cargo test --release && cargo build --release)   # 174 passed
PYTHONPATH=. python3 tools/tests/test_rsn_preuve.py                # 7/7
PYTHONPATH=. python3 -m pytest -q tools/tests/test_rsn_preuve.py \
    tools/tests/test_rsn_noyau.py tools/tests/test_rsn.py tools/tests/test_verificateur_cic.py # 38 passed
bash tools/porte-rsn.sh                                            # 12 cas, ~17,5 s
bash tools/porte-trois-niveaux.sh                                  # verte, ~2,9 s
PYTHONPATH=. python3 work/n6-6f-preuve-rust/mesurer.py             # 22/22 → reports/rsn-preuve-rust.json
```

## 6. Verdict

- **Le noyau CIC est porté en Rust** et le bloc `preuve` est exécuté par `drave-core` :
  **42/42** parité verdict/code/JSON/trace, **36/36** altérées rejetées, **6/6** refus
  typés, **12/12** refus du codec RSN, composition `identite,flou,preuve` **3/3**
  (document inchangé, canonique identique octet pour octet, verdict `accepte`,
  `rsn_sha256` lié), CLI Rust **5,24 ms** contre **87,33 ms** côté Python.
- **Non-régression** : `identite`/`flou` inchangés, `cargo test --release` **174 passed**,
  `test_rsn_preuve.py` **7/7**, `pytest` RSN/CIC **38 passed**, `porte-rsn` **12/12**,
  `porte-trois-niveaux` verte.
- **Le plan § 4 de `rapport-rsn-preuve.md` est exécuté** (étapes 1–5) ; le refus
  `RSN_PREUVE_RUST` est retiré au profit de l'exécution réelle, sans repli silencieux.
