# I08 — Promotion par le fait : `dragon` résorbe 3 patchs, 6/6 ré-encodages fidèles, extension conservatrice, 8/8 refus

> **Ligne de roadmap** : I2.2 · **Date** : 2026-12-16 · **Verdict** : ✅ **un candidat n'entre
> dans `D_{i+1}` que par le fait** — candidats détectés : `dragon` (3 contenus, éligible),
> `à` (1 contenu, **refusé** comme patch déguisé) ; promotion de `dragon` avec fait
> `{porte, contrôle négatif}` : **patchs 4 → 1** (**3 résorbés**), ré-encodage **6/6 fidèle**,
> **extension conservatrice** (listes préfixes, aucun objet ne grossit), version SHA-256
> changée, référence git attachée, **8/8 refus** nommés.
>
> **Dispositif** : CPU seul, bibliothèque standard, sans modèle ; module
> [`promotion.py`](../tools/interactions/promotion.py), socle
> [`socle.py`](../tools/interactions/socle.py), schéma
> [`drave-promotion-v1.json`](../tools/schemas/drave-promotion-v1.json), tests
> [`test_promotion.py`](../tools/tests/interactions/test_promotion.py), porte
> [`porte-promotion.sh`](../tools/porte-promotion.sh), JSON brut
> [`i08-promotion.json`](i08-promotion.json). Fiche :
> [`I08-promotion.md`](../docs/pilotage/backlog/I08-promotion.md).

## Ce qui est mesuré

| mesure | résultat | conditions |
|---|---:|---|
| candidats détectés | 2 | `dragon` dans **3** contenus, `à` dans **1** contenu |
| candidats éligibles (≥ 2 contenus) | **1** | `dragon` ; `à` reste un patch |
| promotion de `dragon` avec fait | **oui** | fait `{porte: true, controle_negatif: "temoin", dispositif: "promotion-test"}` |
| patchs avant → après | **4 → 1** | **3 patchs résorbés** (un par contenu portant `dragon`) |
| ré-encodage des objets | **6/6 fidèles** | `décodage(nouveau) == texte` pour les 6 objets |
| extension conservatrice | **oui** | listes anciennes = préfixes des nouvelles ; `patchs_apres ≤ patchs_avant` et `taille_apres ≤ taille_avant` pour chaque objet |
| version du dictionnaire | **changée** | `dictionnaire_avant.version ≠ dictionnaire_apres.version` (SHA-256) |
| référence git | **attachée** | `reference_git = "ref-test"` (le commit/tag réel est une étape de dépôt) |
| refus nommés | **8/8** | fait absent, fait incomplet, porte fausse, candidat unique, candidat inconnu, cible invalide, version absente, version invalide (+ déjà présent dans la mesure) |

**La boucle.** `detecter_candidats` compte, pour chaque `ecart` de patch, les **contenus
indépendants** (identifiés par l'id de l'objet). Un token qui ne réduit qu'un contenu est
refusé (`CANDIDAT_UNIQUE`) : c'est un patch déguisé, pas une fonction de dictionnaire. Un
candidat sans fait mesuré reste candidat (`FAIT_ABSENT`/`FAIT_INSUFFISANT`). L'extension ajoute
le token **en suffixe** (`noyau.structures` ou `nipada.contenus`) : tous les indices anciens
restent valides, donc les objets de `D_i` se décodent encore avec `D_i`, et le ré-encodage sur
`D_{i+1}` est vérifié avant toute promotion.

## A123 — dictionnaire actif persisté côté routeur (16/12)

`commandes.py` persiste le dictionnaire promu dans un **sidecar** `socle.jsonl.dico.json`
(écriture atomique `tmp`+`fsync`+`replace`, mode `0600`) quand `--socle` / `DRAVE_SOCLE` est
utilisé ; `_socle()` le recharge ensuite à chaque commande. Conséquences vérifiées par
`test_api_socle_promotion.py` (3 tests, 2,3 s) : après `promotion.promouvoir dragon`,
`socle.version` rend la version D1 ; re-promouvoir `dragon` → **`DEJA_PRESENT`** ; décoder un
objet D0 avec D1 → **`VERSION_DICTIONNAIRE`** ; redémarrage serveur → D1 conservé ; JSONL
toujours en `0600`. **A177** : le JSONL est réécrit atomiquement (tmp+fsync+replace, `0600`) avec
tous les objets ré-encodés sous D1 (leurs ids changent si des patchs sont résorbés ; un ancien
id D0 rend `OBJET_INCONNU`) ; deux promotions successives sur le même `--socle` fonctionnent
(`test_concurrence_promotion.py` : 4 promotions concurrentes via le routeur, 4/4 ok, sidecar
valide, JSONL décodable sous D1, re-promotion `DEJA_PRESENT`). **A146** : un sidecar corrompu (JSON invalide, dictionnaire invalide, vide)
est **refusé nommé `DICTIONNAIRE_ACTIF_INVALIDE`** au lieu de retomber silencieusement sur D0
(`test_socle_sidecar.py`, 5 tests, 0,04 s ; `test_cli_promotion_sidecar.py`, 2 tests, 2,9 s,
17 sous-processus CLI). Sans `--socle`, la promotion reste sans persistance (limite nommée).

## A183/A190 — concurrence inter-processus et verrou (16/12)

`test_concurrence_promotion_processus.py` (3 tests, 0,74 s) : deux processus CLI lancent
des promotions concurrentes sur le même `DRAVE_SOCLE`. Avant A190 : écritures atomiques mais
**25/30 pertes silencieuses** (2 `ok`, un seul token persisté) ou 1 `ok` + `REENCODAGE_NON_VERIFIE`,
sans corruption ; séquentiel 2/2 ; négatif `FAIT_INSUFFISANT` sans modification. **A190** :
verrou `fcntl.flock` inter-processus sur `socle.jsonl.lock` (0600) autour des mutations du
socle (enregistrer, candidats, promotion) → les deux promotions concurrentes réussissent
**2/2** et les deux tokens persistent ; test renforcé (`presents == {zorgon, plimbluk}`) ;
l'état reste cohérent/décodable. Limite : les appels directs `Socle(chemin)` hors routeur ne
prennent pas ce verrou (seul le JSONL a son flock par ajout). **A224** : sans `--socle`, le
socle en mémoire est désormais partagé dans le processus (shell/serveur) et la promotion en
mémoire ré-encode les objets sous le dictionnaire promu : `socle.version` rend D1,
re-promotion `DEJA_PRESENT`, `socle.lire` d'un nouvel objet ok ; toujours non persisté
(perdu à l'arrêt), testé dans `test_shell_typed_etendu.py` (5 tests, 0,7 s).

## A247/A250 — cibles, référence git et validation (16/12)

`test_promotion_cibles.py` (6 tests, 6,3 s) : `--cible noyau --reference-git ref-a247` via CLI
et HTTP → `noyau.structures` contient `dragon`, `reference_git` restituée, extension
conservatrice, sidecar 0600 D1, re-promotion `DEJA_PRESENT` ; cibles invalides →
`CIBLE_INVALIDE` (CLI 3 / HTTP 422) sans écriture ; deux promotions successives
(`dragon` noyau + `renard` nipadа) en processus séparés persistent et restent décodables ;
**A250** : `reference_git` non textuelle (objet/liste/entier) → refus nommé `PARAMS_INVALIDE`
(avant : acceptée 200 et stockée telle quelle) ; `dictionnaire_apres` est un résumé
`{nom, version}`, le dictionnaire complet est sous `resultat.dictionnaire` (attente A247
corrigée en conséquence).

## A94 — chaîne de promotions D0→D3 (16/12)

`test_chaines_promotion.py` (**3 tests, 0,34 s**) : corpus déterministe de **14 textes**,
3 tokens inconnus partagés (5 contenus chacun) + 1 token unique ; chaîne de **3 promotions**
(`zorgon`→nipada, `plimbluk`→noyau, `vrakthar`→nipada) soit **D0→D3** et **4 versions SHA-256
distinctes** ; à chaque étape : listes des versions antérieures = préfixes, ré-encodage fidèle
sans croissance, patchs **16→11→6→1** (5 résorbés par promotion), token promu absent des patchs,
token unique conservé puis refusé `CANDIDAT_UNIQUE`, `DEJA_PRESENT` ; **D0..D3 décodent
fidèlement** leurs objets respectifs (Socle(D_i) rechargé), D3 ré-encode exactement ; deux
chaînes identiques → mêmes versions/dictionnaire, autre ordre → version finale différente mais
fidélité et conservatisme maintenus ; sans fait valide ou token déjà promu → dictionnaire/version
inchangés. Aucun bug produit.

## A40 — propriétés de promotion (16/12)

`test_proprietes_promotion.py` (seed 20261216, **5 tests, 2,44 s**) : **20 corpus** déterministes
(8–15 phrases, accents, 3 inconnus partagés + 2 uniques), **60 promotions** de candidats
éligibles + **20 promotions cible `noyau`** ; vérifie listes préfixes, aucun objet ne grossit,
aucun patch n'augmente, token promu résorbé partout, ré-encodage fidèle, version changée,
`patchs_resorbes` exact, `reference_git` tracée, déterminisme et rejeu fidèle ; contrôles
négatifs `FAIT_ABSENT`, `FAIT_INSUFFISANT`, `CANDIDAT_UNIQUE`, `CIBLE_INVALIDE`,
`VERSION_ABSENTE`, `VERSION_INVALIDE`, `DEJA_PRESENT`. Aucun bug produit.

## Les contrôles négatifs

- **sans fait** → `FAIT_ABSENT`, le dictionnaire n'est pas touché ;
- **fait incomplet** (seulement `porte`) → `FAIT_INSUFFISANT` ;
- **porte fausse** (`porte: false`) → `FAIT_INSUFFISANT` ;
- **candidat unique** (`à`) → `CANDIDAT_UNIQUE` ;
- **candidat inconnu** (`zzz`) → `CANDIDAT_INCONNU` ;
- **cible invalide** → `CIBLE_INVALIDE` ;
- **version absente / invalide** → `VERSION_ABSENTE` / `VERSION_INVALIDE` ;
- **déjà présent** : `dragon` une seconde fois → `DEJA_PRESENT` ;
- **objet de `D_i` décodé avec `D_{i+1}`** → `VERSION_DICTIONNAIRE` (refus nommé, pas de
  décodage silencieux) ;
- **ré-encodage** : si un objet perdait la fidélité ou grossissait, la promotion serait refusée
  (`REENCODAGE_NON_VERIFIE` / `EXTENSION_NON_CONSERVATRICE`).

## Ce qui pourrait le rendre faux

- **corpus synthétique** : 6 textes, `dragon` dans 3, `à` dans 1 ; les seuils (≥ 2 contenus) et
  le fait sont des données de test, pas des mesures de qualité réelle.
- **le fait est passé en paramètre** : l'outil **vérifie sa forme** (porte + contrôle négatif)
  et le trace, mais il ne rejoue pas la porte du module promu ; la promotion d'un module réel
  devra porter le fait mesuré par la porte du module (I01/I02/…).
- **la version est un SHA-256 de dictionnaire** ; la référence git est une chaîne déclarée, pas
  un `git tag` créé par l'outil — la convention est que le commit qui ajoute la version la
  référence.
- **la taille mesurée est celle du corps JSON** ; le dictionnaire lui-même grossit d'un token
  (c'est attendu : l'extension ajoute une fonction, elle ne retire rien).
- **un seul candidat promu** ; le mécanisme de rejet d'une fonction qui modifie ou retire une
  entrée n'est couvert que par l'invariant « préfixe » (aucune modification n'est possible dans
  cette API).

## Limites nommées

- Pas de suppression de version : une archive référence un SHA ; conserver les versions
  décodables est une convention de dépôt (branches/tags).
- Pas de public/privé ni de migration d'archives automatique.
- Le contrôle d'extension compare les tailles de corps JSON, pas une taille compressée réelle.

## Reproduire

```bash
bash tools/porte-promotion.sh
python3 -m tools.interactions.promotion --mesure reports/i08-promotion.json
```

## Fichiers

- [`tools/interactions/promotion.py`](../tools/interactions/promotion.py) — détection, promotion, versions.
- [`tools/schemas/drave-promotion-v1.json`](../tools/schemas/drave-promotion-v1.json) — schéma.
- [`tools/tests/interactions/test_promotion.py`](../tools/tests/interactions/test_promotion.py) — 4 tests.
- [`tools/porte-promotion.sh`](../tools/porte-promotion.sh) — porte I08.
