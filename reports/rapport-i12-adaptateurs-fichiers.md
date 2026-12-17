# I12 (partiel) — Adaptateurs fichiers et OntoWave : 24 tests, 10/10 objets fidèles, 42 fichiers / 9 304 octets

> **Ligne de roadmap** : I4.1 · **Date** : 2026-12-16 · **Verdict** : ✅ **adaptateur
> fichiers mesuré (aller-retour fidèle, déterminisme, 0600/0700, refus nommés) et vue
> OntoWave neutre déterministe à empreinte vérifiable** — ⚠️ **ce ne sont pas des
> adaptateurs lourds complets** : pas de montage FUSE noyau (libfuse3 runtime présent
> sans en-têtes ni bindings Python), et OntoWave (cible d'affichage, D9) reste absent.
>
> **Dispositif** : CPU seul, bibliothèque standard, sans modèle ; adaptateur fichiers
> [`adaptateur_fichiers.py`](../tools/interactions/adaptateur_fichiers.py), vue
> [`adaptateur_ontowave.py`](../tools/interactions/adaptateur_ontowave.py), tests
> [`test_adaptateur_fichiers.py`](../tools/tests/interactions/test_adaptateur_fichiers.py)
> et [`test_adaptateur_ontowave.py`](../tools/tests/interactions/test_adaptateur_ontowave.py).
> **Aucun commit**, aucun autre fichier modifié ; `bash tools/porte-i12.sh` verte
> (inchangée, code 0).

## Contrat

**Adaptateur fichiers** (`exporter(socle, dossier)`, `importer(dossier)` / alias
`relire`, `mesurer()`). Export déterministe d'un `Socle` vers une arborescence close :

```
<dossier>/index.json
<dossier>/dictionnaire.json
<dossier>/objets/<sha256>/corps.json
<dossier>/objets/<sha256>/texte.txt
<dossier>/objets/<sha256>/annotation.json
<dossier>/objets/<sha256>/provenance.json
```

- JSON canonique (clés triées, séparateurs compacts, UTF-8) + `\n` ; `texte.txt` est le
  texte décodé exact ; dossiers **0700**, fichiers **0600** (vérifiés à l'export et à
  l'import) ; aucun secret (seuls les champs des objets et le dictionnaire sont écrits).
- L'import ne répare jamais et n'écrit rien : il relit le dictionnaire, contrôle l'index
  fermé, l'arborescence exacte (aucun fichier/dossier supplémentaire, aucun lien
  symbolique), les modes, `id`/`sha256`/`dossier`, l'empreinte du corps, l'annotation, la
  provenance, puis **décode chaque objet avec le dictionnaire importé** et exige
  `texte.txt == décodage fidèle`. Il rend `{dictionnaire, version_dictionnaire, index,
  objets triés par id}`.
- Refus nommés : `ADAPTATEUR_ILLISIBLE` (dossier/index/JSON illisible, socle non
  conforme), `OBJET_INVALIDE` (objet absent/clés inconnues, texte non fidèle, provenance
  non objet), `HASH_INVALIDE` (corps ≠ sha256, id/sha ou sha/dossier incohérents,
  empreinte ≠ sha), `DICTIONNAIRE_INVALIDE` (absent, JSON cassé, schéma invalide,
  version incohérente avec l'index), `FICHIER_INTERDIT` (fichier/dossier supplémentaire,
  dossier d'objet inconnu, lien symbolique, mode trop ouvert, destination non vide),
  `ANNOTATION_INVALIDE`, `VERSION_DICTIONNAIRE`, `PATCH_INCONNU`, `OBJET_INCONNU`
  (codes du socle propagés par le décodage de contrôle).

**Vue OntoWave** (`vue_ontowave(socle)`, `verifier_vue(vue)`). **Vue, pas remplacement** :
OntoWave est absent ; le module produit un graphe JSON neutre
`{schema:"drave.vue_ontowave", version:1, noeuds:[...], aretes:[...], meta:{...}}` :

- nœuds triés par `id` : `objet` (`sha256`, `nb_unites`, `nb_patchs`), `dictionnaire`
  (`nom`, `version`), `annotation` (`objet`, `champs`), `token` (dictionnaire ou
  littéral de patch : `source`, `indice`, `valeur`) ;
- arêtes typées et triées : `definit` (dictionnaire → token), `reference` (objet →
  dictionnaire), `annote` (objet → annotation), `utilise` (objet → token du dictionnaire,
  avec `position`), `ecart` (objet → token littéral, avec `position`) ;
- pas de logique métier, d'exécution ni de format dans le corps : les objets sont
  d'abord validés/décodés **par le socle** (aucune réimplémentation du décodage), puis
  projetés en surface ; `meta` porte `source`, `cible_ontowave:"absente"`, compteurs et
  `empreinte` = SHA-256 du JSON canonique de la vue sans `empreinte` ;
- refus nommés : `VUE_INVALIDE` (socle factice, vue/empreinte/compteurs/ordre/arête
  invalides), `DICTIONNAIRE_INVALIDE`, `OBJET_INVALIDE`, `HASH_INVALIDE`,
  `ANNOTATION_INVALIDE`, et codes du socle propagés (`PATCH_INCONNU`, etc.).

## Ce qui est mesuré

Mesure `mesurer()` : 10 textes français du jeu du socle (`socle-v1`, version
`9379c6c6ef23…`), aller-retour dans un dossier temporaire :

| grandeur | valeur |
|---|---:|
| textes encodés / objets exportés | **10 / 10** |
| décodages fidèles après import | **10 / 10** |
| fichiers sur disque | **42** (10 × 4 + index + dictionnaire) |
| octets sur disque (= octets écrits) | **9 304** |
| temps d'export | **8,672 ms** |
| temps d'import (avec vérifications et décodage) | **10,016 ms** |

Deux exports successifs du même socle donnent le **même arbre** (mêmes chemins, modes et
SHA-256 de chaque fichier) et la même vue OntoWave (nœuds, arêtes et empreinte
identiques), y compris avec un ordre d'insertion différent. Démo OntoWave sur un texte
(`Le chat dort.`) : 40 nœuds, 45 arêtes, empreinte `a980c87b…`.

## Contrôles négatifs (tests)

`python3 -m unittest tools.tests.interactions.test_adaptateur_fichiers
tools.tests.interactions.test_adaptateur_ontowave` : **24 tests, 0,469 s** (réel 0,572 s,
< 8 s ; 18 tests fichiers + 6 tests OntoWave).

- **fichiers** : dossier absent → `ADAPTATEUR_ILLISIBLE` ; dictionnaire absent, JSON
  cassé, schéma invalide ou version d'index incohérente → `DICTIONNAIRE_INVALIDE` ;
  fichier supplémentaire (racine ou objet), dossier d'objet inconnu, lien symbolique,
  mode 0644/0755, destination non vide → `FICHIER_INTERDIT` ; objet absent →
  `OBJET_INVALIDE` ; corps modifié → `HASH_INVALIDE` ; id/sha ou sha/dossier incohérents
  → `HASH_INVALIDE` ; `texte.txt` altéré → `OBJET_INVALIDE` ; annotation JSON cassée /
  provenance / corps / index cassés → `ADAPTATEUR_ILLISIBLE` ; annotation liste →
  `ANNOTATION_INVALIDE` ; socle non `Socle` → `ADAPTATEUR_ILLISIBLE` ; l'import ne
  modifie pas l'arbre (empreinte avant/après identique), même en cas de refus.
- **OntoWave** : vue identique sur deux appels et deux ordres d'insertion ; nœuds/arêtes
  triés et référentiels ; absence de clés `codec`/`corps`/`execution`/`script`/`eval`/
  `import` ; altération d'un attribut, empreinte fausse/absente, schéma inconnu, nœuds
  désordonnés, arête orpheline (même avec empreinte recalculée) → `VUE_INVALIDE` ;
  socle `None`/factice → `VUE_INVALIDE` ; dictionnaire invalide →
  `DICTIONNAIRE_INVALIDE` ; objet hash incohérent → `HASH_INVALIDE` ; clé manquante →
  `OBJET_INVALIDE` ; annotation liste → `ANNOTATION_INVALIDE` ; patch supprimé avec hash
  recalculé → `PATCH_INCONNU`.
- **mesure** : deux appels donnent les mêmes objets/fichiers/octets/octets écrits et
  `fideles=10`, temps finis et positifs, somme < 8 s.

## Limites

- **FUSE noyau bloqué** : libfuse3 runtime présent mais **pas d'en-têtes ni de bindings
  Python** ; aucun montage noyau n'est tenté. L'adaptateur fichiers est une
  arborescence de fichiers ordinaires, pas un système de fichiers monté, et pas un
  stockage atomique.
- **OntoWave absent** (cible d'affichage, D9) : seule une **vue neutre** est produite ;
  ce n'est ni un rendu, ni un remplacement du format, ni une seconde source de vérité.
- **Import en mémoire** : `importer()` reconstruit et vérifie les objets mais ne crée
  pas de `Socle` persistant (le JSONL du socle reste la source de vérité) ; les refus
  sont des exceptions `Refus`, pas des enveloppes HTTP.
- Le contrôle des modes est une vérification à la lecture (pas de protection contre une
  course TOCTOU) ; pas de `fsync` des répertoires, pas de fichier temporaire/rename pour
  l'export (une interruption peut laisser un export partiel, que l'import refusera).

## Ce qui pourrait le rendre faux

- **Une seconde source de vérité** : si un consommateur modifie l'arborescence exportée
  puis la réimporte comme un socle, l'adaptateur deviendrait un stockage de fait ; le
  contrat ne le prévoit pas et l'import exige l'égalité stricte avec le socle/décodage.
- **Une réparation déguisée** : l'import rejette tout écart, mais un futur changement du
  socle (champs d'objet, annotation, patchs) sans mise à jour de l'adaptateur produirait
  des refus systématiques ou, pire, un format figé divergent.
- **Les flottants d'annotation** : `annotation.json` accepte les flottants (hors
  empreinte) et est sérialisé en JSON canonique avec `sort_keys` ; une annotation non
  finie (`NaN`/`Infinity`) est refusée, mais une évolution de `valide_annotation`
  pourrait changer la surface.
- **Le coût** : 10 textes et 42 fichiers seulement ; un socle de milliers d'objets
  multiplierait les fichiers/dossiers et les vérifications O(n) sans mesure de charge.
- **OntoWave** : la neutralité est vérifiée par absence de clés interdites et par un
  jeu fini de types ; un besoin réel d'affichage pourrait exiger des attributs ou des
  arêtes non couverts, et l'empreinte de la vue ne prouve que son intégrité, pas sa
  pertinence pour une cible absente.
- **FUSE** : tant que les en-têtes/bindings ne sont pas disponibles, aucune promesse de
  montage noyau ni de sémantique POSIX n'est mesurée.

## Reproduire

```bash
python3 -m unittest tools.tests.interactions.test_adaptateur_fichiers tools.tests.interactions.test_adaptateur_ontowave
python3 -c "from tools.interactions.adaptateur_fichiers import mesurer; print(mesurer())"
python3 -m tools.interactions.adaptateur_ontowave --demo
bash tools/porte-i12.sh
```

## Fichiers

- [`tools/interactions/adaptateur_fichiers.py`](../tools/interactions/adaptateur_fichiers.py) — export/import déterministe 0700/0600, refus nommés, mesure.
- [`tools/interactions/adaptateur_ontowave.py`](../tools/interactions/adaptateur_ontowave.py) — vue neutre OntoWave + vérification d'empreinte.
- [`tools/tests/interactions/test_adaptateur_fichiers.py`](../tools/tests/interactions/test_adaptateur_fichiers.py) — 18 tests.
- [`tools/tests/interactions/test_adaptateur_ontowave.py`](../tools/tests/interactions/test_adaptateur_ontowave.py) — 6 tests.
- [`reports/rapport-i12-adaptateurs-fichiers.md`](rapport-i12-adaptateurs-fichiers.md) — ce rapport.
