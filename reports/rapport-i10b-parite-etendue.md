# I10b (A4) — Parité étendue console/API : 27/27 commandes, refus/dépendances 9/9, sécurité 15/15

> **Ligne de roadmap** : I0.5 · **Date** : 2026-12-16 · **Verdict** : ✅ **la parité tient sur
> 27 commandes** (sur 34 ; les 7 `session.*` exigent un processus persistant et sont mesurées
> par I12) : réponse **identique** console ↔ API (mêmes `statut`, `resultat`, `refus`, `trace`,
> `cout`), **27/27** ; **mapping des refus/dépendances 9/9** (usage **400**, métier **422**,
> dépendance **503**) ; **sécurité I10 inchangée 15/15** ; `socle.lire` avec persistance
> partagée `DRAVE_SOCLE` ↔ `--socle` **ok**.
>
> **Dispositif** : CPU seul, bibliothèque standard ; banc
> [`mesure_i10b.py`](../tools/interfaces/mesure_i10b.py), tests
> [`test_i10b.py`](../tools/tests/interactions/test_i10b.py), porte
> [`porte-i10b-parite.sh`](../tools/porte-i10b-parite.sh), JSON brut
> [`i10b-parite-etendue.json`](i10b-parite-etendue.json). Contexte :
> [`rapport-i10-interfaces.md`](rapport-i10-interfaces.md) ; fiche
> [`I10-interfaces.md`](../docs/pilotage/backlog/I10-interfaces.md).

## Ce qui est mesuré

| famille | commandes testées | parité |
|---|---|---:|
| info | `sante`, `version`, `capacites` | **3/3** |
| formats | `format.lire`, `format.rendre`, `format.miroir`, `format.detecte` | **4/4** |
| actions / modules / interaction | `action.interpreter`, `module.route`, `module.substituer`, `interaction.rejouer` | **4/4** |
| jeux | `morpion.lire`, `morpion.coup`, `morpion.decision` | **3/3** |
| maths | `maths.calculer`, `maths.deriver`, `maths.resoudre` | **3/3** |
| traduction | `traduire` (mode natif, refus nommé) | **1/1** |
| exécuteur | `executeur.executer` (morpion, permission accordée) | **1/1** |
| socle | `socle.enregistrer`, `socle.decoder`, `socle.diff`, `socle.version`, `socle.candidats`, `socle.lire` | **6/6** |
| promotion | `promotion.detecter`, `promotion.promouvoir` | **2/2** |
| **total** | **27** commandes sur **34** | **27/27** |

**Méthode** : chaque requête est envoyée à la console (`python3 -m tools.interfaces.console
--json exec --requete …`) dans un **processus neuf** et à l'API (`POST /api/v1/commande`) sur
un serveur éphémère `127.0.0.1:0` ; on compare les champs canoniques (`schema`, `version`,
`commande`, `statut`, `resultat`, `refus`, `trace`, `cout`). Les commandes testées sont les
commandes **sans état** ; `socle.lire` est testée à part avec un fichier JSONL temporaire
partagé entre la console (`DRAVE_SOCLE`) et le serveur (`--socle`).

**Mapping des refus et dépendances (9/9)** :

| cas | HTTP | statut | code |
|---|---:|---|---|
| commande inconnue | **400** | refus | `COMMANDE_INCONNUE` |
| requête invalide (schéma/version) | **400** | refus | `REQUETE_INVALIDE` |
| paramètres manquants | **400** | refus | `PARAMS_INVALIDE` |
| format inconnu | **422** | refus | `FORMAT_INCONNU` |
| traduction native refusée | **422** | refus | `TRADUCTION_NON_FIDELE` |
| objet socle invalide | **422** | refus | nommé |
| promotion sans fait valide | **422** | refus | nommé |
| session inconnue | **422** | refus | `SESSION_INCONNUE` |
| professeur non configuré | **503** | indisponible | `PROFESSEUR_INDISPONIBLE` |

**Sécurité I10 inchangée** : la re-mesure de `mesure_interfaces.mesurer()` redonne **15/15**
(UI, en-têtes no-store/nosniff/CSP, JS sans `innerHTML`, etc.) et la parité historique 12/12
reste verte (porte-interfaces).

## Les contrôles négatifs

- **commande inconnue / requête invalide / paramètres manquants** → **400**, pas 200 ;
- **refus métier** → **422** ; **dépendance absente** → **503** ;
- **traduction natif** reste un **refus nommé** `TRADUCTION_NON_FIDELE` (pas une approximation) ;
- **session inconnue** → **422** `SESSION_INCONNUE` ;
- **sécurité** : 15/15, aucune régression après l'ajout des sessions/jeton/quota.

## Ce qui pourrait le rendre faux

- **comparaison CLI ↔ API via `exec --requete`** : les sous-commandes typées de la console
  (`maths`, `morpion`, etc.) ne sont pas toutes couvertes par ce banc ; elles sont couvertes
  par les portes I10/I11 pour un sous-ensemble.
- **27 commandes sur 34** : les **7 `session.*`** sont exclues de la parité CLI (un processus
  console neuf ne garde pas la session) ; elles sont mesurées par I12 via HTTP et le routeur.
- **`socle.lire`** utilise un fichier temporaire et un seul objet ; la persistance multi-objets
  concurrente est mesurée par I12.
- **réponses comparées** : champs canoniques ; les dates/temps éventuels ne sont pas comparés
  (aucun dans ces réponses). Le banc ne mesure ni latence ni débit.

## Limites nommées

- Pas de test navigateur réel ni de test de charge ; la sécurité UI est vérifiée par analyse
  statique et requêtes HTTP.
- Les commandes `session.*` n'ont pas de parité CLI inter-processus (limite du modèle console
  « une commande = un processus ») ; le shell console persistant n'est pas testé par ce banc.
- 27/34 : les 7 exclues sont nommées ; aucune commande n'est silencieusement ignorée.

## Reproduire

```bash
bash tools/porte-i10b-parite.sh
python3 -m tools.interfaces.mesure_i10b --mesure reports/i10b-parite-etendue.json
```

## Fichiers

- [`tools/interfaces/mesure_i10b.py`](../tools/interfaces/mesure_i10b.py) — banc de parité + refus.
- [`tools/tests/interactions/test_i10b.py`](../tools/tests/interactions/test_i10b.py) — test.
- [`tools/porte-i10b-parite.sh`](../tools/porte-i10b-parite.sh) — porte A4.
