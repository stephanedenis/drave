# Le format RSN v0 — le corps exact, l'annotation floue, deux identités

> **Ce que ce document est.** La **spécification** du format qui fait voyager le « sens » entre les
> blocs de Drave : un **corps exact** (comptes d'atomes, ordre, niveaux), une **annotation floue**
> (degrés, confiance, inconnu, langue), et **deux identités** (le produit de premiers du sac, le hash
> du corps). C'est le contrat de [`trois-mondes.md`](../theorie/trois-mondes.md) § 4–5, rendu
> **sérialisable, versionné, refusable et rejouable**. L'implémentation de référence est
> [`tools/rsn_codec.py`](../../tools/rsn_codec.py) ; la mesure est dans
> [`reports/rapport-format-rsn.md`](../../reports/rapport-format-rsn.md).
>
> **Statut** : **v0, implémenté et exécuté par les deux moteurs.** Le moteur DRVM refuse un
> `rsn` invalide (`--rsn`, N6.6c), **exécute les blocs `identite`, `flou` et `preuve`** sur un
> texte (`--rsn-texte`/`--rsn-fichier`, `--rsn-preuve`, `--preuve-fichier`, `--rsn-blocs`,
> N6.6f), **lit et valide la section optionnelle `rsn` du manifeste** (Python `tools/drvm.py`
> et Rust `drave-core/src/drvm.rs`), et le moteur **Rust** exécute `identite`/`flou` sur une
> **entrée structurée** (`--rsn-entree`) et `preuve` (`--rsn-preuve`, `--rsn-entree --rsn-blocs
> preuve`, composition `identite,flou,preuve`), document **identique octet pour octet** à
> `tools/rsn_blocs.py` ; codec et blocs refusent ce qu'ils ne comprennent pas (11 codes +
> `RSN_BLOC`, `RSN_ENTREE`, `PREUVE_CLE`). Le **texte** reste lu par l'**instrument Python** (décomposeur) ;
> le Rust n'a pas le lexique. Mesures :
> [`reports/rapport-rsn-preuve.md`](../../reports/rapport-rsn-preuve.md) ·
> [`reports/rapport-rsn-preuve-rust.md`](../../reports/rapport-rsn-preuve-rust.md) ·
> [`reports/rapport-rsn-blocs.md`](../../reports/rapport-rsn-blocs.md) ·
> [`reports/rapport-rsn-manifeste-rust.md`](../../reports/rapport-rsn-manifeste-rust.md).

## 1. Pourquoi un format, et pas une structure en mémoire

Une structure en mémoire ne se **rejoue** pas, ne se **refuse** pas, ne se **compare** pas entre deux
machines. Le format RSN existe pour trois raisons :

1. **l'identité est calculable** : le produit et le hash sont des fonctions du corps, pas du hasard
   d'une exécution ;
2. **le refus est explicite** : un corps inconnu, une version inconnue, un flottant dans le corps, un
   hash faux — le lecteur **refuse** au lieu de deviner ;
3. **le coût est mesurable** : la taille du corps, le temps du hash, le nombre de tokens ; un format
   qu'on ne peut pas chiffrer n'est pas optimisable.

## 2. Le fichier

Un fichier `.rsn.json`, un objet JSON à **six clés**, pas une de plus :

```json
{
  "format": "RSN",
  "version": 0,
  "corps": {"atomes": {"∃": 1, "∆": 1}, "ordre": "·∃·∼", "niveaux": ["modifier", "subject"]},
  "annotation": {"degres": {"∃": 0.19}, "confiance": 0.85, "inconnu": 0.0, "couverture": 1.0,
                 "langue": "eng", "statut_l3": {"∃": "vrai"}},
  "identites": {"produit": "6", "hash": "…"},
  "sha256": "…"
}
```

**Le corps** porte le sens exact ; **l'annotation** porte le bruit ; **les identités** sont
recalculées et vérifiées ; **sha256** est le hash du corps canonique (le même que `identites.hash`,
dupliqué pour la vérification du fichier).

## 3. Le corps

| champ | type | règle |
|---|---|---|
| `atomes` | objet `symbole → entier ≥ 0` | les 14 symboles V14 seulement ; les comptes des mots de contenu ; un compte nul est **omis** |
| `ordre` | chaîne | un symbole par token ; `·` pour un mot fonction (le porteur de l'ordre, pas du sens) ; longueur = nombre de tokens |
| `niveaux` | liste de chaînes | une étiquette par token (rôle, POS) ; même longueur que `ordre` |

**Ce que le corps ne contient jamais** : un flottant, une langue, une date, une confiance, un degré.
Ces choses sont dans l'annotation. **Le corps est l'invariant** : deux textes du même sens ont le même
corps ; deux textes qui diffèrent par la langue, l'époque ou la confiance ont le même corps **si**
leurs atomes et leur ordre sont les mêmes — et c'est voulu.

**La canonicalisation** : JSON à clés triées, séparateurs `,` et `:`, sans espace, UTF-8. Le hash est
le SHA-256 de cette forme. Un corps qui n'est pas canonique est **refusé** à la lecture (il ne se
rejoue pas) ; l'encodeur, lui, canonicalise toujours.

## 4. Les deux identités

| identité | formule | propriété | ce qu'elle ignore |
|---|---|---|---|
| **le sac** | `produit = ∏ p_a^{compte_a}` sur les 14 premiers (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43) | exact, unique (FTA) ; **invariant** à l'ordre | l'ordre, les niveaux |
| **l'ordre** | `hash = SHA-256(corps canonique)` | exact ; **sensible** à l'ordre et aux niveaux | les degrés, la langue |

Un texte et son mélange de mots : **même `produit`**, **deux `hash`**. C'est la réconciliation de
Nipada (le sac) et de Drave (l'ordre), et c'est **mesuré** ([fiche](../../reports/rapport-rsn-atomes.md)).

## 5. L'annotation

| champ | type | sens |
|---|---|---|
| `degres` | objet `symbole → flottant [0,1]` | la distribution V14 du texte (somme 1) — le monde flou |
| `confiance` | flottant ou `null` | la confiance moyenne de l'instrument |
| `inconnu` | flottant [0,1] | la fraction de mots de contenu **non couverts** par le lexique |
| `couverture` | flottant [0,1] | `1 - inconnu` |
| `langue` | code ISO ou `null` | la langue de la surface (jamais dans le corps) |
| `statut_l3` | objet `symbole → "vrai" \| "faux" \| "inconnu"` | le pont vers le noyau |

**L'annotation n'entre jamais dans le hash.** Deux textes de même corps peuvent avoir deux
annotations (deux langues, deux confiances) : c'est la même identité de sens, deux chemins.

## 6. Les refus

Le lecteur **refuse** (il ne devine pas) :

| refus | condition | code |
|---|---|---|
| format inconnu | `format != "RSN"` | `RSN_FORMAT` |
| version inconnue | `version` absente ou `!= 0` | `RSN_VERSION` |
| clé inconnue | une clé hors des six | `RSN_CLE` |
| atome inconnu | un symbole hors des 14 | `RSN_ATOME` |
| compte invalide | un compte négatif ou non entier | `RSN_COMPTE` |
| flottant dans le corps | un nombre non entier dans `corps` | `RSN_FLOTTANT` |
| ordre incohérent | un symbole hors des 14 (hors `·`) | `RSN_ORDRE` |
| niveaux incohérents | `len(niveaux) != len(ordre)` | `RSN_NIVEAUX` |
| hash faux | `sha256(corps) != identites.hash` | `RSN_HASH` |
| produit faux | le produit recalculé diffère | `RSN_PRODUIT` |
| annotation dans le corps | une clé d'annotation dans `corps` | `RSN_FUITE` |
| bloc invalide | `kind` de bloc inconnu, bloc dupliqué, ou composition incomplète (`identite`/`flou` manquant) | `RSN_BLOC` |
| entrée structurée invalide | clé inconnue/absente, type faux, atome/compte/ordre/niveaux invalide (`--rsn-entree`) | `RSN_ENTREE` (ou `RSN_ATOME`, `RSN_COMPTE`, `RSN_ORDRE`, `RSN_NIVEAUX`) |
| preuve invalide | contrat typé (`preuve_hex`, `type_hex`, `empreinte`, `rsn`) : entrée, décodage, clôture, type ou empreinte | `PREUVE_ENTREE`, `PREUVE_DECODE`, `PREUVE_OUVERTE`, `PREUVE_TYPE_OUVERT`, `PREUVE_TYPE_MAL_FORME`, `PREUVE_EMPREINTE` (verdict `refus`) |
| clé inconnue dans la preuve | une clé hors du contrat de la preuve | `PREUVE_CLE` (code 3) |
| preuve absente en composition | `--rsn-blocs identite,flou,preuve` sans preuve fournie | `RSN_ENTREE` (code 3) |

C'est la règle déjà écrite pour DRVM : **l'inconnu est une erreur, pas une extension**. Le refus
`RSN_BLOC` est rendu par le moteur avec le **code de sortie 3**, jamais ignoré. L'ancien refus
Rust `RSN_PREUVE_RUST` (noyau CIC absent) est **retiré** : le Rust exécute désormais `preuve`.

## 7. L'intégration DRVM (lue, validée, exécutée par les deux moteurs)

Le manifeste DRVM porte une section **optionnelle** `rsn` — un manifeste sans `rsn` reste valide
comme avant :

```json
{
  "rsn": {
    "schema": "RSN", "version": 0,
    "ports": [{"nom": "sens", "type": "rsn", "bloc": "identite"}],
    "blocs": [{"id": "identite", "kind": "identite"}, {"id": "flou", "kind": "flou"}]
  }
}
```

**La section est LUE et VALIDÉE par les deux lecteurs** (`tools/drvm.py` et
`drave-core/src/drvm.rs`). Clés **fermées** : `schema`, `version`, `ports`, `blocs` ; chaque port
est `{nom, type, bloc}` (chaînes non vides), chaque bloc `{id, kind}` ; kinds autorisés
**`identite`, `flou` et `preuve`**. Sont refusés — et nommés — une clé inconnue (racine, `rsn`,
port ou bloc), un `schema` différent de `"RSN"`, une `version` différente de `0`, un `kind`
inconnu et un `id` dupliqué. `rsn` est ajouté aux clés racine connues des deux lecteurs ; la règle
« clé inconnue refusée » reste entière.

Les **types de blocs** (`identite`, `flou` et `preuve` sont **exécutés par le moteur Python** et
par le **moteur Rust** : `identite`/`flou` sur entrée structurée, `preuve` seul ou en
composition) :

| kind | rôle | entrées | sorties | nature |
|---|---|---|---|---|
| `identite` | calcule le corps, le produit, le hash | `v14` (degrés), `ordre`, `niveaux` | `rsn` | classique, déterministe |
| `flou` | calcule le statut Ł3, l'`inconnu`, la couverture | `v14`, la couverture du lexique | `statut` | classique, déterministe |
| `preuve` | vérifie une preuve (CIC) et lie son verdict au `sha256` du RSN | `preuve` (`preuve_hex`, `type_hex`, `empreinte`), `rsn` ou document composé | `verdict` (`rsn_sha256`) | classique, exact ; Python et Rust |

**L'instrument et le texte restent Python.** L'entrée de `identite`/`flou` est la **même** : ce
que l'instrument rend de la surface (`tools/rsn_atomes.py:surface` — comptes, ordre, niveaux,
degrés bruts, couverture). Le moteur numpy (`tools/drvm_infere.py`) les exécute dans l'ordre
demandé :

```bash
python3 tools/drvm_infere.py --rsn-fichier TEXTE.txt --rsn-blocs identite,flou --json
python3 tools/drvm_infere.py --rsn-texte "La France est un pays" --rsn-blocs identite,flou --json
```

- sans `--rsn-blocs` explicite, quand le manifeste DRVM porte une section `rsn`, le moteur exécute
  les **blocs déclarés par le manifeste** ; sinon il retombe sur le défaut `identite,flou` ;
  `--rsn-blocs` explicite **prévaut** toujours et reste validé/refusé `RSN_BLOC` ;
- le document RSN est assemblé et **vérifié** par `rsn_codec.verifier` ;
- la **trace** est déterministe : `{blocs: [{id, kind, sortie}], hash, produit}` ;
- un `kind` inconnu, un bloc dupliqué ou une composition incomplète est **refusé** (`RSN_BLOC`,
  code 3) ; un document corrompu reste refusé (`RSN_HASH`, code 3) ;
- sur 3 articles de la DUDH, le document est **identique bit à bit** au codec de référence
  (`reports/format-rsn.json`) et à la composition `N6.6e`, le mélange de mots garde le produit et
  change le hash : **11/11 contrôles** ([fiche](../../reports/rapport-rsn-blocs.md)).
- Le coût des blocs est négligeable (0,1–0,2 ms par bloc sur 12–77 jetons) ; le coût du moteur
  (≈ 1,2 s par article) est le chargement du décomposeur, pas les blocs.

**Le bloc `preuve` en Python (N6.6f).** `rsn_blocs.py --preuve ENTRÉE.json` et
`drvm_infere.py --rsn-preuve ENTRÉE.json` exécutent le bloc seul ; `--preuve-fichier CONTRAT.json`
avec `--rsn-blocs identite,flou,preuve` compose. Le juge est celui de `tools/bloc_preuve.py`
(`juger`), le document est vérifié par `rsn_codec.verifier` et son `sha256` lié à la sortie
`rsn_sha256`. Mesures : **42/42** accords de verdict et de code avec le bloc séparé, **36/36**
preuves altérées rejetées, **6/6** refus typés à parité, **42/42** rejeux identiques (trace
comprise) ; sur **3 articles DUDH**, le document reste inchangé par `preuve` et identique octet
pour octet à `identite,flou` seul et au codec ; coût moyen **4,38 ms** par bloc
([fiche](../../reports/rapport-rsn-preuve.md)).

**L'exécution Rust sur ENTRÉE STRUCTURÉE (N6.6f suite).** Le Rust n'a pas le lexique : le moteur
`drave-core` reçoit par `--rsn-entree FICHIER.json` l'entrée structurée
`{atomes, ordre, niveaux, degres, inconnus, contenus}` (et, en option, `confiance`, `fonction`,
`langue`, `jetons`) et exécute les blocs `identite` et `flou` — réutilisant `rsn.rs` (SHA-256,
produit de premiers, corps canonique, parseur JSON). Il produit le **document RSN canonique**
(`corps`, `annotation` avec `statut_l3` et τ_haut = **0,01**, `identites.produit/hash`,
`sha256`) **identique octet pour octet** à `rsn_blocs.executer_sur_entree` sur la même entrée, et
trace `{blocs, hash, produit}` sur la sortie d'erreur (stdout = document canonique seul) :

```bash
python3 tools/rsn_blocs.py --entree ENTREE.json --canonique
./drave-core/target/release/drave --rsn-entree ENTREE.json
```

- égalité vérifiée sur 3 articles réels de la DUDH anglaise (corps, annotation, hash, produit,
  trace ; 1 125 / 1 720 / 866 octets canoniques) ; le document Rust a les mêmes hash
  `4cfe5c19…`, `47651c6e…`, `c3b41454…` que le codec et Python ;
- un `kind` inconnu (`--rsn-blocs`) est refusé `RSN_BLOC` (code 3) ; une entrée malformée
  (clé inconnue/absente, type faux, JSON illisible) est refusée `RSN_ENTREE` (code 3), nommée.

**Le bloc `preuve` en Rust (N6.6f suite).** Le noyau CIC-lite est porté dans
`drave-core/src/cic.rs` et branché dans `rsn_blocs.rs`/`main.rs` : `--rsn-preuve FICHIER.json`
(bloc seul), `--rsn-entree F --rsn-blocs preuve`, et composition `identite,flou,preuve` (entrée
structurée + clé `preuve`). **Parité Python/Rust** : **42/42** entrées (verdict, code, JSON
`preuve`, trace, rejeux identiques), **36/36** preuves altérées rejetées, **6/6** refus typés,
**12/12** refus du codec RSN, **3/3** articles DUDH 1–3 : document canonique **identique octet
pour octet** à Python et **inchangé** par `preuve`, verdict `accepte`, RSN **lié par
`rsn_sha256`**. `RSN_PREUVE_RUST` est **retiré** (ni émis ni dans le source). Coût CLI Rust
**5,24 ms** contre **87,33 ms** côté Python ([fiche](../../reports/rapport-rsn-preuve-rust.md)).

**Ce que le moteur ne fait pas encore** : exécuter le Rust directement sur du **texte**
(l'instrument reste le décomposeur Python, pas le chef `v14` du natif) ; le RSN sans `--rsn`
passé en argument reste un sidecar à vérifier explicitement. **`v14` n'est pas intégré** : le chef
est **sous le lexique** (N6.3b3/b3bis/b4), et il manque le **checkpoint sérialisé**,
l'**adaptateur mot→octet** natif et la **tête de calibration** (degrés, `inconnu`, `statut_l3` à
τ_haut = 0,01) ; les rôles/ordre du corps viennent du décomposeur. Audit :
[`rapport-rsn-preuve.md`](../../reports/rapport-rsn-preuve.md) § 5.

## 8. Le coût, et pourquoi il est optimisable

| opération | coût | ce qui l'optimise |
|---|---|---|
| construire le corps | `O(tokens)` | l'ordre et les niveaux viennent du flux, pas d'un recalcul |
| le produit | 14 exponentiations | un cache par article ; les comptes sont des petits entiers |
| le hash | `O(tokens)` | le corps est déjà canonique ; pas de re-sérialisation |
| la vérification | `O(tokens)` | le hash seul suffit pour l'identité ; le corps pour le détail |
| la comparaison | `O(1)` | deux hash égaux → même corps ; sinon, le diff des comptes |

**Le levier d'optimisation** : un modèle qui rend le corps **incrémentalement** (par token) n'a pas
besoin de re-sérialiser tout le texte ; le hash se met à jour par bloc (Merkle), et le produit par
compte. C'est la version « usage optimisable » du contrat : le sens devient un **état incrémental**,
pas un recalcul.

## 9. Ce qui pourrait rendre ce format faux

1. **La quantification par atome dominant** : le corps ne garde qu'un atome par token ; un token à
   deux atomes proches rend le hash instable. Le remède (quantifier par seuils) est une **version 1**.
2. **Les niveaux heuristiques** : les rôles viennent d'une heuristique (pas d'un gold) ; ils sont dans
   le hash, donc un rôle instable change l'identité ordonnée. À refaire avec le gold J4.
3. **Le produit grandit** : à 10⁶ tokens, les exposants sont grands (des centaines de chiffres) ;
   exact, mais il faut un codec d'entiers et un test à l'échelle.
4. **Le sidecar reste explicite** : le moteur refuse un `rsn` invalide (N6.6c), exécute
   `identite`, `flou` et `preuve` (N6.6f), et lit/valide la section optionnelle `rsn` du manifeste
   (§ 7, Python et Rust) ; mais un DRVM sans `--rsn` n'est pas vérifié — la section `rsn` déclare
   des blocs, elle ne porte pas le document. Le **texte** reste lu par l'instrument Python (le
   Rust exécute les blocs sur l'entrée structurée, pas sur le lexique).
5. **La canonicalisation est une convention** : un changement de sérialisation change tous les hash.
   C'est une version de format (`version: 0`), pas une erreur — mais elle doit être déclarée.
