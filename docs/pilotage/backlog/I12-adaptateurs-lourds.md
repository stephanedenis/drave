# I12 — Adaptateurs lourds : FUSE, OntoWave, réseau et multi-utilisateur

> **Statut** : partiel · **Priorité** : P3 · **Programme** : I · **Dépend de** : I06, I10
> **Ligne de roadmap** : I4.1 · **Résultat** : [`rapport-i12-adaptateurs.md`](../../../reports/rapport-i12-adaptateurs.md) — réseau/sessions/persistance : jeton 5/5, quota 4/4, sessions 11/11, persistance 5/5, TTL 2/2, **sessions persistées 8/8** (reprise HTTP), **multi-utilisateurs 8/8, TLS 3/3** (rôles par jeton, quota par identité, non-élévation 403), concurrence 5/5 ; FUSE/OntoWave différés
> **Résumé** : Brancher le socle sémantique sur des surfaces lourdes — système de fichiers FUSE, affichage OntoWave, exposition réseau et multi-utilisateur — seulement après un usage réel mesuré.
> **Glossaire** : [contrat](../../theorie/glossaire/entrees/contrat.md) · [rejeu](../../theorie/glossaire/entrees/rejeu.md)

## Le besoin

Le socle (I06) et les interfaces (I10) sont d'abord locaux et stateless. FUSE, OntoWave, le réseau
et le multi-utilisateur sont des **adaptateurs lourds** : ils ne doivent venir que lorsqu'un usage
réel les réclame, sans changer le noyau ni les schémas. Panini-FS est en attente (D8) et
l'interface de virtualisation/stockage atomique reste à construire ; OntoWave est une cible
d'affichage (D9). Les supposer acquises serait une promesse non mesurée.

## Le contrat

| adaptateur | ce qu'il fait | ce qu'il ne change pas |
|---|---|---|
| **FUSE / système de fichiers** | expose les objets du registre comme fichiers/répertoires sémantiques | corps, annotation, id, dictionnaire, refus |
| **OntoWave** | affiche des objets sémantiques et neuronaux | le format est une surface ; aucune logique dans la vue |
| **réseau / multi-utilisateur** | TLS par proxy, jeton, quotas, file, sessions signées ou serveur | le routeur de commandes et les schémas |
| **rôles/permissions** | rôles, lecture/écriture, public/privé | le manifeste de module et l'exécuteur |

## L'état

**Partiel le 2026-12-16** — réseau/multi-utilisateur livré : jeton Bearer optionnel
(401/403/200, non divulgué), quota 429 + `Retry-After`, sessions isolées interaction/exécuteur
(permissions non élargies, rejeu, annulation, audit, fermeture, TTL, borne), persistance JSONL du
socle (rechargement fidèle, candidats), **sessions persistées** (snapshot JSON atomique 0600, reprise après redémarrage, reprise HTTP), **multi-utilisateurs** (jetons/rôles, quota par identité, non-élévation 403), **TLS** (certificat/clé PEM, HTTPS, HTTP en clair refusé), concurrence 5/5. **FUSE et OntoWave restent différés**
(non installés) ; TLS/comptes/rôles/sessions persistées restent hors partiel. Porte
[`porte-i12.sh`](../../../tools/porte-i12.sh) verte ; JSON
[`i12-adaptateurs.json`](../../../reports/i12-adaptateurs.json).

## Ce qui est mesuré

- débit/latence de l'adaptateur ; nombre d'objets servis ;
- intégrité : les identités et le décodage déterministe sont préservés à travers l'adaptateur ;
- sécurité : isolement public/privé, authentification, quotas ; aucun secret côté client.

## Portes

1. L'adaptateur lourd restitue **exactement** les objets du socle (même empreinte, même décodage) ;
   un objet inconnu ou un dictionnaire absent est refusé comme dans le socle.
2. Aucune logique métier n'est ajoutée dans l'adaptateur : les tests du noyau et de parité
   restent verts sans changement de schéma.
3. Un usage réel est mesuré (volume, temps, refus justes) **avant** la mise en service ; le critère
   de sortie est un besoin nommé, pas une démonstration de technologie.

## Contrôles négatifs

- un adaptateur qui « répare » un objet invalide ou ignore un dictionnaire absent → refus attendu,
  la porte échoue ;
- une clé ou un secret exposé côté client/réseau → la porte échoue ;
- un accès hors public/privé → refus, la porte échoue.

## Ce qui pourrait le rendre faux

- l'adaptateur devient une seconde source de vérité du socle ;
- le réseau ou le FS impose un format qui n'est pas une surface (`BlocFormat`) ;
- la démonstration FUSE est présentée comme un stockage atomique achevé ;
- le multi-utilisateur introduit des sessions non rejouables.

## Étapes

1. écrire le contrat d'adaptateur et la liste des prérequis (stockage, auth, affichage) ;
2. attendre un usage réel mesuré et la décision Q9 sur la forme de chargement ;
3. implémenter un adaptateur à la fois, avec les tests du socle rejoués ;
4. écrire la fiche de résultat et le bilan de sécurité.

## Documents à écrire

- un contrat d'adaptateur dans `docs/implantation/` ;
- la fiche de résultat dans `reports/` ; mise à jour de Q9/Q19 dans l'écosystème (hors dépôt).

## Voir aussi

- [Programme I](../programme-i.md) · [Plan détaillé](../plan-interactions.md) · [Backlog](index.md)
- [Écosystème Panini](../../../../Panini/ECOSYSTEME.md) — D8, D9, Q9, Q19
