# I06 — Socle neutre : fidélité 10/10, déterminisme 10/10, traçabilité 10/10, refus 7/7

> **Ligne de roadmap** : I2.1 · **Date** : 2026-12-16 · **Verdict** : ✅ **un registre d'objets
> neutres et un dictionnaire versionné** — **10/10** restitutions exactes (`décodage == original`),
> **10/10** déterminismes (même entrée → même objet, même id), **10/10** traçabilités (chaque patch
> nomme l'unité et l'écart), **2** objets porteurs de patchs détectés comme **candidats** (10/10
> de détection, aucun faux positif), **7/7** refus nommés ; dictionnaire `socle-v1` version
> `9379c6c6…` (29 structures, 8 contenus).
>
> **Dispositif** : CPU seul, bibliothèque standard, sans modèle ; module
> [`socle.py`](../tools/interactions/socle.py), dictionnaire
> [`dictionnaire.json`](../tools/interactions/dictionnaire.json), schémas
> [`drave-objet-v1.json`](../tools/schemas/drave-objet-v1.json) et
> [`drave-socle-v1.json`](../tools/schemas/drave-socle-v1.json), tests
> [`test_socle.py`](../tools/tests/interactions/test_socle.py), porte
> [`porte-socle.sh`](../tools/porte-socle.sh), JSON brut
> [`i06-socle.json`](i06-socle.json). Fiche :
> [`I06-socle-semantique.md`](../docs/pilotage/backlog/I06-socle-semantique.md).

## Ce qui est mesuré

| mesure | résultat | conditions |
|---|---:|---|
| fidélité (`décodage == original`) | **10/10** | 8 textes couverts + 2 textes avec mot hors dictionnaire |
| déterminisme | **10/10** | deux encodages du même texte → même `id` ; décodage identique |
| traçabilité des patchs | **10/10** | chaque patch porte `position`, `ecart`, `raison`, `contenu {type: unité, position}` |
| objets porteurs de patchs | **2** | « Le dragon dort. » (`dragon`), « Le chat dort à Paris. » (`à`) |
| détection des candidats | **10/10** | `candidat == (patchs > 0)` sur les 10 textes (0 faux positif) |
| refus nommés | **7/7** | objet inconnu, hash faux, mauvaise version de dictionnaire, patch supprimé, patch en trop, objet invalide, dictionnaire invalide |

**Le contrat de l'objet** : `id = sha256:<sha>` et `sha256 = SHA-256(corps canonique)` ; le corps
est `{type:"representation", codec:"dictionnaire-v1", unites, patchs}`, **sans flottant** ;
l'annotation est hors empreinte ; la provenance porte le dictionnaire et sa version ; la
référence de dictionnaire est `{nom, version}`. Le dictionnaire est fermé (`noyau.structures`,
`nipada.contenus`, `patchs`), ses tokens sont uniques ; sa **version** est le SHA-256 de son JSON
canonique (git référence ce SHA par le commit qui l'ajoute).

**Le patch est la trace d'un échec, pas une astuce.** Un token absent du dictionnaire n'est pas
inventé ni arrondi : il devient un littéral référencé par un patch (`ecart`), stocké **dans le
corps** (donc dans l'identité). Supprimer le patch casse le décodage (`PATCH_INCONNU`) ; un patch
en trop est aussi refusé. Un contenu porteur de patchs est un **candidat** pour la version
suivante du dictionnaire.

**Le taux n'est pas le critère.** La représentation JSON pilote est plus **volumineuse** que la
source (ex. « Le chat dort. » : 13 octets source, 259 octets de corps JSON) : c'est un **format
d'API** lisible, pas un codec de compression. La compression n'est qu'une conséquence d'une
couverture sémantique ; ici, on mesure **fidélité, déterminisme et traçabilité** — le taux reste
un instrument, jamais un critère (I1–I5 de l'écosystème Panini).

## Les contrôles négatifs

- **objet inconnu** → `OBJET_INCONNU` ;
- **hash faux** (corps modifié sans recalcul) → `HASH_INVALIDE` ;
- **décoder avec une autre version du dictionnaire** → `VERSION_DICTIONNAIRE` ;
- **patch supprimé** (hash recalculé) → `PATCH_INCONNU` (index hors liste) ;
- **patch en trop** (non référencé) → `PATCH_INCONNU` ;
- **objet sans corps** → `OBJET_INVALIDE` ;
- **dictionnaire incomplet** → `DICTIONNAIRE_INVALIDE` ;
- **aucun patch inventé** : les littéraux sont tracés, jamais corrigés en silence.

## Ce qui pourrait le rendre faux

- **c'est un pilote local** : le dictionnaire `socle-v1` est petit (29 structures, 8 contenus) et
  le corpus est synthétique (10 phrases). Ce n'est pas le POC Panini-FS (E2) branché ni un
  système de fichiers : le branchement du capital Panini-FS reste ouvert (Q9/D8).
- **la version est un SHA-256 de contenu**, pas encore un commit/tag git manipulé par l'outil ;
  le lien git est une convention de dépôt (le commit qui ajoute la version référence son SHA).
- **le décodage exige le dictionnaire exact** : aucune migration d'archive n'est automatique ;
  un ré-encodage vérifié (I08) sera nécessaire avant de retirer une version.
- **pas de FUSE, pas de stockage atomique, pas de public/privé** : le registre est en mémoire ou
  un JSONL ; ces points sont I12 / Q19.
- **le patch est dans le corps** : il entre dans l'identité, donc un texte avec un mot inconnu
  n'a pas le même corps qu'avec le dictionnaire suivant — c'est voulu (la trace fait partie du
  contenu), mais il faut le savoir pour les comparaisons d'empreintes.

## Limites nommées

- Dictionnaire par tokens (mots/ponctuation/espaces), pas de morphologie ni de sémantique
  d'atomes ; pas de compression réelle (format JSON lisible).
- Pas de `lire` paginé ni de requête par contenu ; `candidats()` liste les objets porteurs de
  patchs.
- Le codec n'est pas importé du POC E2 ; il est écrit ici comme référence minimale du contrat.

## Reproduire

```bash
bash tools/porte-socle.sh
python3 -m tools.interactions.socle --mesure reports/i06-socle.json
```

## Fichiers

- [`tools/interactions/socle.py`](../tools/interactions/socle.py) — registre, dictionnaire, patchs, mesure.
- [`tools/interactions/dictionnaire.json`](../tools/interactions/dictionnaire.json) — dictionnaire `socle-v1`.
- [`tools/schemas/drave-objet-v1.json`](../tools/schemas/drave-objet-v1.json) · [`drave-socle-v1.json`](../tools/schemas/drave-socle-v1.json) — schémas.
- [`tools/tests/interactions/test_socle.py`](../tools/tests/interactions/test_socle.py) — 5 tests.
- [`tools/porte-socle.sh`](../tools/porte-socle.sh) — porte I06.
