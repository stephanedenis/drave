# I05 — Modules : 9 modules, routage 9/9, domaines 9/9, substitution 18/18

> **Ligne de roadmap** : I0.4 · **Date** : 2026-12-16 · **Verdict** : ✅ **le registre est fermé
> et le routage par domaine `D` tient** — 9 modules (6 formats, 3 actions), **9/9** routes par
> format/action, **9/9** routes par domaine, **2/2** refus hors domaine, **18/18** substitutions
> de même contrat, **1/1** refus de contrat différent, **7/7** refus nommés.
>
> **Dispositif** : CPU seul, bibliothèque standard, sans modèle ; registre fermé
> [`modules.json`](../tools/interactions/modules.json), module
> [`modules.py`](../tools/interactions/modules.py), schémas
> [`drave-module-v1.json`](../tools/schemas/drave-module-v1.json) et
> [`drave-modules-v1.json`](../tools/schemas/drave-modules-v1.json), tests
> [`test_modules.py`](../tools/tests/interactions/test_modules.py), porte
> [`porte-modules.sh`](../tools/porte-modules.sh), JSON brut
> [`i05-modules.json`](i05-modules.json). Fiche :
> [`I05-modules.md`](../docs/pilotage/backlog/I05-modules.md).

**A17 — module `format.xml` (16/12)** : 5ᵉ format XML ajouté au registre ; **8 modules** (5 formats, 3 actions), **8/8** routes, **8/8** domaines, **13/13** substitutions (10 paires de formats + 3 paires d'actions), refus 7/7 (état à A17 ; 9 modules/6 formats depuis A62).

## Ce qui est mesuré

| mesure | résultat | conditions |
|---|---:|---|
| modules déclarés | **6** | `format.console-texte`, `format.html`, `format.json-rsn`, `action.morpion`, `action.maths`, `action.traduction` |
| routes par format/action | **9/9** | chaque format et chaque action route vers un module unique |
| routes par domaine `D` | **9/9** | format + `domaine.id`, action + `domaine.id` |
| refus hors domaine | **2/2** | `html` hors `presentation.console-texte` ; `morpion.jouer` hors `maths` → `HORS_DOMAINE` |
| substitutions de même contrat | **18/18** | 15 paires de formats (surface→rsn, `drave.format`) + 3 paires d'actions (surface-action→rsn-action, `drave.action`) |
| refus de contrat différent | **1/1** | format vs action → `CONTRAT_DIFFERENT` |
| refus nommés | **7/7** | module inconnu, clé de requête inconnue, requête sans cible, action inconnue, régime inconnu, domaine hors format, substitution inconnue |

**Le manifeste** est fermé : `id`, `version`, `ports` (`entree`, `sortie`), `schemas`,
`regime` (`neuronal`, `flou`, `noyau`), `permissions`, `cout` (`unite`, `modele`), `domaine`
(`id`, `formats`, `actions`), `refus`, `dependances`. Une clé inconnue, un régime inconnu ou un
module inconnu est refusé au chargement ou au routage.

**La substitution** est vérifiée par signature + contrat (mêmes ports, mêmes schémas) : deux
formats sont substituables sans toucher au consommateur, deux actions aussi ; un format et une
action ne le sont pas.

## Les contrôles négatifs

- **clé inconnue** dans une requête → `REQUETE_INVALIDE` ;
- **requête sans format ni action** → `REQUETE_INVALIDE` ;
- **module inconnu** → `MODULE_INCONNU` ;
- **régime inconnu** (`magique`) → `REQUETE_INVALIDE` ;
- **hors domaine `D`** → `HORS_DOMAINE` ;
- **format vs action** → `CONTRAT_DIFFERENT`, `substituable: false` ;
- **registre fermé** : une entrée avec clé inconnue, un régime hors vocabulaire ou un doublon
  d'identifiant est refusé par `charger_modules()`.

## Ce qui pourrait le rendre faux

- **le registre est un JSON à la main** : les modules qu'il déclare ne sont pas encore branchés
  sur les exécuteurs réels (I10/I11 les appelleront) ; le routage est cohérent avec le registre,
  pas avec l'usage.
- **le domaine `D` est déclaré** comme un couple (formats, actions) ; il n'est pas encore
  vérifié par un fait mesuré (I08) ni par une distribution hors domaine.
- **la substitution ne vérifie que ports + schémas** : la trace et le corps relèvent du test de
  contrat de chaque module (I01/I02), pas de ce routeur.
- **9 modules pilotes** : pas de modules neuronaux, pas de modules flous ; le champ `regime` est
  présent mais seul `noyau` est exercé.
- **cout** est déclaré (`unite`, `modele`) mais pas mesuré par module ici : I07/I11 le
  mesureront à l'appel.

## Limites nommées

- Pas de chargement dynamique de modules (registre statique, version 1).
- Pas de dépendances exécutées : `dependances` est déclaré et contrôlé comme donnée.
- Routage par un seul attribut à la fois (format ou action), pas de requête conjointe.

## Reproduire

```bash
bash tools/porte-modules.sh
python3 -m tools.interactions.modules --mesure reports/i05-modules.json
```

## Fichiers

- [`tools/interactions/modules.py`](../tools/interactions/modules.py) — manifeste, domaine `D`, routage, substitution.
- [`tools/interactions/modules.json`](../tools/interactions/modules.json) — registre fermé.
- [`tools/schemas/drave-module-v1.json`](../tools/schemas/drave-module-v1.json) · [`drave-modules-v1.json`](../tools/schemas/drave-modules-v1.json) — schémas.
- [`tools/tests/interactions/test_modules.py`](../tools/tests/interactions/test_modules.py) — 6 tests.
- [`tools/porte-modules.sh`](../tools/porte-modules.sh) — porte I05.
