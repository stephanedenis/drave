# N6.6f — le bloc `preuve` dans le moteur Python, la parité 42/42 avec le bloc séparé, et le chef v14 audité

> **Ligne de roadmap** : **N6.6f** (les trois mondes) · **Date** : 2026-12-17
> **Verdict** : ✅ **le bloc `preuve` est exécuté de bout en bout par le moteur Python** —
> `tools/rsn_blocs.py` (`--preuve`, `executer_preuve`) et `tools/drvm_infere.py`
> (`--rsn-preuve`, `--preuve-fichier`, `--rsn-blocs identite,flou,preuve`) — avec **42/42**
> accords (verdict **et** code) avec `tools/bloc_preuve.py`, **36/36** preuves altérées
> rejetées, **42/42** rejeux identiques, les **6** codes de refus du contrat à parité, une clé
> inconnue refusée **`PREUVE_CLE`** (code 3), et la composition **`identite,flou,preuve`** qui
> laisse le document RSN **inchangé** (`4cfe5c19…`, `47651c6e…`, `c3b41454…`) tout en liant le
> verdict au `sha256` du document. **18/18 contrôles**. Coût moyen du bloc : **4,38 ms**.
> **Ce qui n'est pas livré** : le noyau CIC n'est **pas porté en Rust** — le kind `preuve` est
> déclarable par le manifeste et `--rsn-blocs`, mais le moteur Rust le refuse **nommément**
> (`RSN_PREUVE_RUST`, code 3) ; la parité octet pour octet Rust/Python sur `preuve` reste à
> faire (§ 4, plan précis). Pour `v14`, aucune intégration : le chef ne bat pas le lexique
> (N6.3b3/b3bis/b4) et rien n'est sérialisé pour remplacer l'instrument (§ 5).
> **Dispositif** : `tools/rsn_blocs.py` (bloc `preuve` au-dessus de `tools/bloc_preuve.py:juger`
> et `tools/verificateur_cic.py`) ; `tools/drvm_infere.py` ; `tools/drvm.py` et
> `drave-core/src/drvm.rs` (kind `preuve` déclarable) ; corpus d'or CIC
> `tools/tests/cic/corpus_dor_cic_v1.json` ; DUDH anglaise articles 1–3 pour la composition.
> **Contrôles négatifs** : 36 preuves altérées d'un octet rejetées (parité de code comprise) ;
> entrée malformée → verdict `refus` `PREUVE_ENTREE` ; clé inconnue → `PREUVE_CLE` (code 3) ;
> document RSN falsifié → `RSN_HASH` (code 3) ; preuve absente en composition → `RSN_ENTREE`
> (code 3) ; kind inconnu → `RSN_BLOC` (code 3) ; rejeu identique (trace comprise) ; document
> composé identique à `identite,flou` seul et au codec `format-rsn.json`.
> **Ce qui pourrait le rendre faux** : le corpus CIC est un fragment jouet (42 entrées) ; le
> bloc `preuve` réutilise le juge de `bloc_preuve.py` (même implémentation, pas une seconde
> vérification indépendante) ; le Rust ne vérifie pas les preuves ; l'instrument reste le
> décomposeur Python, pas le chef `v14` du natif ; la composition testée porte sur 3 articles
> anglais et une preuve `eq(2,2)` ; `docs/implantation/format-rsn.md` n'a pas été modifié
> (hors périmètre de cette mission).
> **JSON** : [`rsn-preuve.json`](rsn-preuve.json) · **Modules** :
> [`../tools/rsn_blocs.py`](../tools/rsn_blocs.py) ·
> [`../tools/drvm_infere.py`](../tools/drvm_infere.py) ·
> [`../tools/drvm.py`](../tools/drvm.py) · **Rust** :
> [`../drave-core/src/rsn_blocs.rs`](../drave-core/src/rsn_blocs.rs) ·
> [`../drave-core/src/drvm.rs`](../drave-core/src/drvm.rs) · **Tests** :
> [`../tools/tests/test_rsn_preuve.py`](../tools/tests/test_rsn_preuve.py) · **Porte** :
> [`../tools/porte-rsn.sh`](../tools/porte-rsn.sh).

## 1. La question

`identite` et `flou` étaient exécutés par le moteur (N6.6f), mais `preuve` restait l'outil
séparé `tools/bloc_preuve.py` (42/42, 36/36, 4,27 ms). Il fallait **brancher le bloc `preuve`
dans le moteur** — entrée typée `preuve`, document RSN lié, sortie `verdict`/contrôles, refus
nommés — sans casser `identite`/`flou` ni la parité Rust existante, et auditer le chaînon
manquant pour que l'instrument (décomposeur) cède la place au **chef v14** du natif.

## 2. Le contrat exécuté par le moteur

| entrée du bloc `preuve` | sortie | refus |
|---|---|---|
| `{preuve_hex, type_hex, empreinte}` (type `preuve`, clés fermées), **et** un document RSN (`rsn`, ou celui composé par `identite,flou`) | `{verdict: "accepte"\|"rejette"\|"refus", code, rsn_valide, rsn_sha256?}` | `PREUVE_ENTREE`, `PREUVE_DECODE`, `PREUVE_OUVERTE`, `PREUVE_TYPE_OUVERT`, `PREUVE_TYPE_MAL_FORME`, `PREUVE_EMPREINTE` (verdict `refus`, contrat du bloc) ; `PREUVE_CLE` (clé inconnue, code 3) ; refus du document RSN (`RSN_HASH`, …) |

- **`tools/rsn_blocs.py`** : `BLOCS_CONNUS = ("identite", "flou", "preuve")` ; `bloc_preuve()`
  appelle **le même juge** que le bloc séparé (`tools/bloc_preuve.py:juger`), vérifie le
  document RSN (`rsn_codec.verifier`) et lie son `sha256` à la sortie ; `executer_preuve()`
  exécute le bloc seul ; `executer_sur_entree()` accepte `--rsn-blocs identite,flou,preuve`
  (le document composé est passé au bloc, quel que soit l'ordre déclaré).
- **`tools/drvm_infere.py`** : `--rsn-preuve ENTRÉE.json` (bloc seul) ; `--preuve-fichier
  CONTRAT.json` combiné à `--rsn-texte/--rsn-fichier --rsn-blocs identite,flou,preuve`
  (composition) ; sans `--preuve-fichier`, la composition avec `preuve` est refusée
  `RSN_ENTREE (clé absente : preuve)` code 3. La section `rsn` du manifeste DRVM peut déclarer
  `{"id": "m_preuve", "kind": "preuve"}` (Python `tools/drvm.py` et Rust `drvm.rs`).
- **`tools/rsn_blocs.py --preuve ENTRÉE.json`** : entrée plate
  `{preuve_hex, type_hex, empreinte[, rsn]}` ou enveloppée `{"rsn": …, "preuve": {…}}`.
- **Le comportement `identite`/`flou` est inchangé** : même ordre, même codec, mêmes refus,
  même trace, hashes identiques (`reports/rsn-blocs.json` rejoué : **11/11 contrôles**).

## 3. Les mesures (Python, corpus d'or CIC 42 entrées)

| mesure | résultat |
|---|---:|
| accords moteur = bloc séparé (verdict **et** code) | **42/42** (36 `accepte`, 6 `rejette`, 0 `refus`) |
| preuves altérées d'un octet rejetées | **36/36** (et parité de code 36/36) |
| rejeux identiques (verdict, code, trace) | **42/42** |
| refus typés à parité (`ENTREE`, `DECODE`, `EMPREINTE`, `TYPE_OUVERT`, `OUVERTE`, `TYPE_MAL_FORME`) | **6/6** |
| clé inconnue dans la preuve | **`PREUVE_CLE`**, code 3 |
| coût moyen du bloc `preuve` dans le moteur (42 entrées) | **4,384 ms** (juge seul : 3,902 ms ; `eq(2,2)` : 0,09 ms) |
| coût CLI `rsn_blocs.py --preuve` / `drvm_infere.py --rsn-preuve` | 83 ms / 159 ms (chargement noyau inclus) |

**Composition `identite,flou,preuve` (DUDH anglaise, articles 1–3, preuve `eq(2,2)`)** :

| art | jetons | hash (inchangé) | doc = sans `preuve` | doc = `format-rsn.json` | verdict | `rsn_sha256` lié | ms `preuve` |
|---:|---:|---|---:|---:|---|---:|---:|
| 1 | 30 | `4cfe5c1924e9406d` | oui | oui | `accepte`/`OK` | oui | 0,150 ms |
| 2 | 77 | `47651c6ee79ca626` | oui | oui | `accepte`/`OK` | oui | 0,181 ms |
| 3 | 12 | `c3b414545fb15a22` | oui | oui | `accepte`/`OK` | oui | 0,129 ms |

Le coût CLI de la composition (1 160 ms) reste le **chargement du décomposeur** ; les trois
blocs coûtent 0,18–0,24 ms. **18/18 contrôles** dans `reports/rsn-preuve.json`.

**Refus de bout en bout (CLI)** : `PREUVE_CLE` (code 3, `rsn_blocs.py --preuve`) ; preuve
malformée → sortie `{"verdict": "refus", "code": "PREUVE_ENTREE"}` (code 0, contrat typé) ;
document RSN falsifié dans l'entrée → `RSN_HASH` (code 3) ; preuve absente en composition →
`RSN_ENTREE (clé absente : preuve)` (code 3) ; kind inconnu → `RSN_BLOC (kind de bloc
inconnu : magique)` (code 3) ; document composé = document sans `preuve` (octet pour octet).

## 4. Rust : ce qui est fait, ce qui reste (honnêtement)

| volet Rust | état |
|---|---|
| manifeste `rsn` déclarant `preuve` (`drvm.rs`, `--drvm-inspect`) | ✅ accepté (Python et Rust) ; kind inconnu toujours refusé `RSN_BLOC`/`RSN_BLOC` |
| `--rsn-entree --rsn-blocs identite,flou,preuve` | ✅ refus **nommé** `RSN_PREUVE_RUST`, code 3 (jamais ignoré ni exécuté comme `flou`) |
| `identite`/`flou` Rust sur entrée structurée | ✅ inchangé, parité octet pour octet avec Python sur 3 entrées (porte-rsn cas 10) |
| `cargo test --release` | ✅ **168 passed**, 0 failed (dont 2 tests Rust ajoutés : `preuve_refusee_nommement_en_rust`, manifeste `rsn` avec `preuve`) |
| **exécution du noyau CIC en Rust** (`preuve`) | ❌ **non portée** — pas de parité octet pour octet Rust/Python sur `preuve` |

**Plan précis pour le noyau CIC en Rust** (non commencé, trop lourd pour cette fenêtre) :

1. **Port du format portable** (`tools/verificateur_cic.py` § format) dans un nouveau module
   `drave-core/src/cic.rs` : `TAGS`, `serialize`/`deserialize` (varint canonique, de Bruijn),
   `decode_exact` (refus `DecodeError`), `indices_hors_portee`/`est_clos`,
   `empreinte = sha256(preuve ‖ type)` via `sha256.rs`. Tests unitaires sur les 3 `defs`,
   21 `consts`, 42 entrées et les refus `octet en trop` / `étiquette inconnue` /
   `varint non canonique`.
2. **Port du noyau** (`Kernel` : `eval`, `nf`, `conv`, `infer`, `check`, `verify`,
   `type_bien_forme`, `subst_many`, `shift`, `apply_multi`) : caches par pointeur à remplacer
   par des `Rc`/index ou une mémoïsation par hachage structurel ; ~650 lignes Python → ~900
   lignes Rust. `type_bien_forme` doit rendre `Option<u8>` (sort) pour reproduire
   `PREUVE_TYPE_MAL_FORME`.
3. **Exécution dans `rsn_blocs.rs`** : accepter une entrée structurée
   `{"preuve": {"preuve_hex", "type_hex", "empreinte"}, "rsn": <doc>}` (ou plate), valider la
   section `rsn` (réutiliser `rsn::valider_document`), appliquer l'ordre exact des contrôles de
   `bloc_preuve.juger` (`PREUVE_ENTREE` → `PREUVE_DECODE` → `PREUVE_OUVERTE` →
   `PREUVE_TYPE_OUVERT` → `PREUVE_TYPE_MAL_FORME` → `PREUVE_EMPREINTE` → verdict), produire le
   JSON de trace déterministe (sans `ms`) et le document canonique Python (`canonique()`),
   brancher `--rsn-preuve` / composition dans `main.rs`, retirer `RSN_PREUVE_RUST`.
4. **Parité** : étendre `tools/porte-rsn.sh` (42 entrées + 36 altérées + 6 refus, comparaison
   octet pour octet du JSON de sortie/trace entre `drave --rsn-preuve` et
   `rsn_blocs.py --preuve`) ; ajouter au minimum 10 vecteurs unitaires Rust (dont les 6 refus
   et 4 verdicts) ; `cargo test --release`.
5. **Critère de sortie** : 42/42 verdicts, 36/36 altérées, 6/6 refus, JSON identique octet
   pour octet, et `tools/porte-rsn.sh` vert sans branche `RSN_PREUVE_RUST`.

En attendant : le bloc `preuve` est **exécuté par le moteur Python**, et le Rust **refuse
explicitement** au lieu de mentir ou d'ignorer.

## 5. Ce qui reste pour le chef `v14` (audit N6.3b3 / chef-v14*)

**Ce qui existe** : le lexique français consolidé (`reports/lexique-v14-30k.npz`, 0,86 Mo,
`meta.json`), la cible V14 française (`tools/v14_francais.py`, `reports/v14-lexique-fr.json`),
les corpus d'états du natif (`work/nuit-27-11/etats-mots.npz` : `X` mots×384, `offsets`, `Y` ;
`etats-2k.npz`, `paire-30k.json`) et du 3B (`work/sonde-3b/z_*`, `Y14_atomes.npy`), et les
scripts de banc (`tools/chef_v14.py`, `chef_v14_lectures.py`, `chef_v14_mlp.py`,
`chef_v14_mlp_torch.py`, `chef_v14_mots.py`, `chef_v14_3b.py`, `etats_mots.py`).

**Ce que les mesures disent (ne pas intégrer aujourd'hui)** :

| banc | résultat | conséquence |
|---|---|---|
| N6.3b3 (MLP numpy, lecture `mots`, 5 folds) | MRR 0,0193 ± 0,0037, corr **−0,006** ; nul 0,0175 | négatif, artefact de réglage |
| N6.3b3bis (MLP torch, dropout + arrêt précoce) | MRR 0,0209 ± 0,0029, corr **+0,088** ; nul 0,0168 | signal réel mais **sous le lexique** (0,0262, corr +0,162) |
| N6.3b4 (chef par mot + attention) | corr +0,078 / +0,068 ; nul MRR 0,0285 | la localité n'ajoute pas ; le MRR seul ment |
| N6.3 (chef 3B, FR→EN, 30 articles) | R² +0,390 / +0,293 (p 0,005) ; appariement mélangé −0,116 | transfert réel sur **3B**, pas sur le natif |
| lexique (instrument actuel) | corr +0,162, MRR 0,0262 | reste devant sur les mêmes paires |

**Les artefacts manquants pour que l'instrument cède la place** :

| pièce manquante | état | faisable ? |
|---|---|---|
| **checkpoint du chef** (poids, scaler/ACP, tête ridge ou MLP, vocabulaire) | aucun fichier sérialisé : les scripts réentraînent à chaque run ; seuls des états et des JSON de métriques existent | oui — entraîner une fois sur `etats-mots.npz` et écrire `work/n6-6f-preuve/chef-v14.*` (npz/json + sha256) |
| **adaptateur d'entrée par mot** natif → annotation | `tools/rsn_atomes.py:surface(decomp, texte)` lit les tokens du **décomposeur** ; le natif est un modèle d'**octets** (`tools/ecart_natif_nipada.py:Natif.etats(ids)`) ; les fins de mots sont approximées par `SEPARATEURS` dans `etats_mots.py` | oui — exposer `Natif.etats` + positions de fins de mots, aligner avec les tokens du décomposeur, et tester le désalignement |
| **tête de calibration** du port `v14` | aucun chef ne produit `degres` normalisés + `inconnu`/`couverture`/`confiance` ni `statut_l3` à τ_haut = 0,01 ; les bancs mesurent corr/MRR sur des paires, pas le contrat RSN | oui — définir la calibration sur 3 articles DUDH et mesurer l'écart au lexique |
| **rôles et ordre du corps `identite`** | le chef `v14` ne prédit que les atomes/degrés (F) ; `identite` a besoin de `niveaux` (rôles POS) et de la tokenisation/ordre ; ceux-ci viennent du décomposeur (`rsn_atomes.surface`, `l2_syntax`) | **non couvert par le chef** — il faut soit une tête rôles/tokenisation du natif, soit garder le décomposeur pour M et ne remplacer que F |
| **kind `v14` dans le contrat de blocs** | `BLOCS_CONNUS` = `identite`, `flou`, `preuve` ; aucun kind `v14`, aucun test de parité | oui après les 3 premiers points |
| **test de non-régression du remplacement** | remplacer l'instrument changerait les degrés, donc les documents RSN et les hashes des 3 articles ; aucun golden v14 signé n'existe | oui — un golden + un `statut_l3` calibré et un test de refus si couverture incomplète |

**Décision** : pas d'intégration minimale du chef `v14` dans l'instrument aujourd'hui. Elle
serait **non sûre** (le chef est sous le lexique en corrélation, sans poids sérialisés, sans
adaptateur mot↔octet ni rôles, et changerait tous les hashes sans golden). La voie praticable
est incrémentale : **(1)** sérialiser le chef (ridge/MLP torch) + métadonnées ; **(2)** écrire
l'adaptateur fins-de-mots natif → 14 degrés ; **(3)** garder le décomposeur pour M (rôles,
ordre) et exposer `v14` comme **seconde source F**, avec un test de parité et un refus nommé
si la couverture du lexique est absente ; **(4)** seulement ensuite, si un chef bat le lexique
sur les mêmes paires (N6.3b5), le substituer dans `rsn_atomes.surface`.

## 6. Ce qui pourrait rendre cette fiche fausse

1. **Le bloc réutilise le juge** : la parité 42/42 entre le moteur et `bloc_preuve.py` vérifie
   le branchement, pas le noyau ; la garantie reste `tools/porte-cic.sh` (1 020 mutations,
   non-trivialité, second SHA-256).
2. **Corpus jouet** : 42 entrées CIC-lite ; un vrai texte mathématique demanderait un fragment
   plus large et un coût différent.
3. **Rust non porté** : `RSN_PREUVE_RUST` est un refus honnête, pas une parité ; la
   spécification doit dire « Python seulement » pour `preuve` en attendant § 4.
4. **Document RSN lié mais pas consommé par le noyau** : le `sha256` du RSN est vérifié et
   recopié dans la sortie ; la preuve CIC ne porte pas sur le document RSN lui-même (ils sont
   liés par le contrat d'entrée, pas par une règle du noyau).
5. **Composition** : une seule preuve (`eq(2,2)`) et 3 articles anglais ; pas de preuve
   dépendant du texte ni de couplage sémantique mesuré.
6. **v14** : audit fondé sur les rapports N6.3b/b2/b3/b3bis/b4 et le contenu de `work/` ; un
   artefact non listé (hors dépôt) pourrait exister, mais rien n'est référencé par les fiches.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/rsn_blocs.py`](../tools/rsn_blocs.py) | bloc `preuve`, `executer_preuve`, composition `identite,flou,preuve`, CLI `--preuve` |
| [`../tools/drvm_infere.py`](../tools/drvm_infere.py) | `--rsn-preuve`, `--preuve-fichier`, composition `--rsn-blocs`, manifeste `rsn` |
| [`../tools/drvm.py`](../tools/drvm.py) · [`../drave-core/src/drvm.rs`](../drave-core/src/drvm.rs) | kind `preuve` déclarable dans la section `rsn` |
| [`../drave-core/src/rsn_blocs.rs`](../drave-core/src/rsn_blocs.rs) | refus nommé `RSN_PREUVE_RUST`, tests Rust |
| [`../tools/tests/test_rsn_preuve.py`](../tools/tests/test_rsn_preuve.py) | 7 tests : 42/42, 36/36, rejeu/refus, clé/RSN, composition, manifeste, Rust |
| [`../tools/porte-rsn.sh`](../tools/porte-rsn.sh) | porte **12 cas** (cas 12 : `preuve` Python + manifeste Rust + refus Rust) |
| [`rsn-preuve.json`](rsn-preuve.json) | mesures et 18 contrôles |
| `work/n6-6f-preuve/mesurer.py` | reproducteur des mesures et du JSON |

Reproduction :

```bash
PYTHONPATH=. python3 tools/tests/test_rsn_preuve.py           # 7/7
PYTHONPATH=. python3 work/n6-6f-preuve/mesurer.py             # 18/18 contrôles → reports/rsn-preuve.json
bash tools/porte-rsn.sh                                       # 12 cas, 17,8 s
bash tools/porte-trois-niveaux.sh                             # verte, 2,9 s
(cd drave-core && cargo test --release)                       # 168 passed
PYTHONPATH=. python3 -m pytest -q tools/tests/test_rsn_preuve.py tools/tests/test_rsn_noyau.py \
    tools/tests/test_rsn.py tools/tests/test_verificateur_cic.py   # 38 passed
python3 tools/rsn_blocs.py --mesure --articles 3 --json /tmp/rsn-blocs.json  # 11/11 contrôles, inchangé
```

## 8. Verdict

- **Le bloc `preuve` est branché dans le moteur Python** : `kind: "preuve"` accepté par
  `rsn_blocs.py`, `drvm_infere.py` et le manifeste DRVM ; **42/42** parité de verdict et de
  code avec `bloc_preuve.py`, **36/36** altérées rejetées, **42/42** rejeux, **6/6** refus
  typés, `PREUVE_CLE` code 3 ; composition `identite,flou,preuve` avec document **inchangé**
  et RSN lié par `sha256` ; **4,38 ms** en moyenne.
- **Non-régression** : `identite`/`flou` 11/11 inchangés, `porte-rsn` **12/12** (17,8 s),
  `porte-trois-niveaux` verte, `pytest` 38 passed, `cargo test --release` **168 passed**.
- **Rust** : kind `preuve` déclarable, exécution refusée **nommément** `RSN_PREUVE_RUST`
  (code 3) ; pas de parité octet pour octet sur `preuve` — plan § 4.
- **v14** : rien n'est intégré ; les mesures N6.3b3/b3bis/b4 restent sous le lexique, et les
  pièces manquantes (poids sérialisés, adaptateur fins-de-mots, calibration, rôles/tokenisation
  du corps) sont nommées § 5 avec un chemin d'intégration incrémental sûr.
- **À faire hors mission** : mettre `docs/implantation/format-rsn.md` § 6–7 à jour (bloc
  `preuve` : `PREUVE_CLE`, `RSN_PREUVE_RUST`, CLI ; kinds `preuve`) et `reports/README.md` /
  `reports/INDEX.md` (hors périmètre).
