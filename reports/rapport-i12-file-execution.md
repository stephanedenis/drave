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
