# I12 — File d'exécution durable (A305)

> **Ligne de roadmap** : I4.1 · **Date** : 2026-12-17 · **Verdict** : ✅ file JSON atomique 0600,
> verrou `flock` inter-processus, soumission idempotente, réservation/exécution via le routeur,
> reprises bornées, annulation, audit, reprise après redémarrage.
>
> **Dispositif** : CPU seul, stdlib ; [`file_execution.py`](../tools/interactions/file_execution.py),
> tests [`test_file_execution.py`](../tools/tests/interactions/test_file_execution.py) ; aucune
> logique métier (le worker appelle `commandes.executer`), aucun changement de schéma du noyau.

## Ce qui est mesuré

| mesure | résultat | conditions |
|---|---:|---|
| validation entrées | refus nommés | commande/params/priorité/max_tentatives/idempotence (`REQUETE_INVALIDE`, `PARAMS_INVALIDE`) |
| idempotence | 1 seul job | même clé `idempotence` → `deja=true`, même id |
| exécution | via routeur | `sante`/`version` → `termine`; commande inconnue → `en_attente` puis `echec` après `max_tentatives` |
| reprise | 2 tentatives | `en_attente` (1) → `echec` (2) ; `annuler` seulement `en_attente` (`TRANSITION_INVALIDE` sinon) |
| persistance | 0600 atomique | JSON tmp+fsync+replace, `.lock` 0600, aucun `.tmp.*`, relecture après redémarrage |
| corruption | `FILE_ILLISIBLE` | JSON cassé ou job mal formé refusé au chargement |
| concurrence | 40 threads + 30 processus | 4 threads × 10 + 2 processus × 15 soumissions → 70 jobs, aucune perte, 10 exécutions → 10 `termine` |
| audit | journal | événements soumission/réservation/fin/annulation, relus après redémarrage |

## Contrôles négatifs

- idempotence : une seconde soumission du même job ne crée pas de doublon ;
- un job annulé n'est plus réservable ; un job en `echec` après `max_tentatives` n'est plus repris ;
- une transition invalide (`terminer` hors `en_cours`, `annuler` hors `en_attente`) est refusée
  nommément ; un job inconnu rend `JOB_INCONNU` ;
- fichier corrompu → `FILE_ILLISIBLE`, jamais de chargement partiel silencieux.

## Ce qui pourrait le rendre faux

- le worker importe le routeur en paresseux : un test qui exécute hors dépôt sans `tools` ne peut
  pas traiter les jobs (la file reste utilisable, le traitement échoue proprement) ;
- le verrou `flock` est POSIX (Linux/macOS) ; pas de support Windows natif ;
- les résultats stockés peuvent être volumineux (tout le JSON de réponse est conservé) : borner
  la taille côté appelant si nécessaire ;
- la file n'est pas un ordonnanceur distribué : un seul worker par job garanti par le verrou,
  pas de lease/expiration de worker mort (un `en_cours` bloqué doit être libéré manuellement
  ou par une future politique de bail).

## Section 17/12 — Bail/expiration de worker (finition I12)

> **Ajout** : bail par réservation et reprise automatique des `en_cours` orphelins ; la limite
> « pas de lease/expiration de worker » de la section précédente est levée par ce dispositif.

| mesure | résultat | conditions |
|---|---|---|
| bail par réservation | `bail_echeance = maintenant + bail_s` | `reserver(worker, bail_s=None)` et `traiter_un(worker, bail_s=None)` ; défaut `self.bail_s` (300 s) ; bail persisté dans le job JSON 0600 |
| validation `bail_s` | refus nommés | entier/flottant fini > 0 ; sinon `CONFIG_INVALIDE` au constructeur, `PARAMS_INVALIDE` sur `reserver`/`traiter_un`, sans effet de bord |
| expiration | `bail_echeance < maintenant` (strict) | à l'échéance exacte, bail non expiré |
| reprise | `en_attente`, `worker=None`, tentatives conservées | si `tentatives < max_tentatives` ; sinon `echec` définitif, plus repris ; audit `bail_expire` (job_id, worker, état, tentatives) |
| libération automatique | avant de choisir un job | `reserver` et `traiter_un` appellent `liberer_expires()` sous verrou processus+thread ; un `en_cours` au bail futur n'est jamais volé |
| compatibilité | ancien snapshot sans champ bail | bail `None`/absent = **pas d'expiration** (un `en_cours` hérité n'est jamais repris) ; `terminer` efface le bail |
| tests | 8 tests, 0,26 s | horloge injectable, déterminisme (ids triés), bail court repris par B, bail long non expiré, borne stricte, échec après `max_tentatives`, persistance/relecture, validation, ancien snapshot |

### Limites du bail

- **horloge locale** (`time.time` par défaut) : pas de synchronisation d'horloge inter-machines ;
  un décalage d'horloge peut retarder ou avancer la reprise ;
- **pas de heartbeat automatique** : le worker doit renouveler son bail (ou terminer) avant
  l'échéance ; sans renouvellement, un `en_cours` expiré reprend après le bail ;
- un job `en_cours` expiré n'est repris qu'à l'appel de `liberer_expires()` ou du prochain
  `reserver()`/`traiter_un()` (pas de tâche de fond) ;
- la reprise réinjecte le job sans annuler le worker précédent : si celui-ci travaille encore,
  les deux peuvent exécuter la commande (idempotence métier à la charge de la commande) ;
- les anciens snapshots sans bail ne sont jamais expirés automatiquement (choix conservateur).
