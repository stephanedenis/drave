# Rapport — C6b boucle de vérification (proposer → qualifier → exécuter → auditer → rejouer)

- **Données** : [`interlingua-verification.json`](interlingua-verification.json)
- **Module** : `tools/interactions/boucle_verification.py` (réparé : `permissions_fournies` ne
  plantait plus sur `None` dans `qualifier`).
- **Tests** : `tools/tests/interactions/test_boucle_verification.py` (6 tests, 0,24 s) ;
  `python3 -m unittest tools.tests.interactions.test_boucle_verification -v` → **OK**.
- **Porte** : `python3 -m tools.interactions.boucle_verification --porte` → **verte**.

## Contrat

`BoucleVerification` enchaîne `proposer` (codec de surface → proposition typée empreintée, sans
exécution), `qualifier` (verdict accepté/refusé nommé + jeton scellé), `executer` (barrière de
qualification puis `Executeur`), `auditer` (journal + empreintes) et `rejouer`/`verifier_rejeu`
(rejeu sur boucle neuve, empreinte comparable). Aucune proposition non qualifiée, refusée ou
altérée après qualification n'atteint l'exécuteur.

## Couverture mesurée

| Mesure | Valeur |
|---|---:|
| Actions canoniques | 12 (4 morpion, 4 maths, 4 traduction) |
| Surfaces | 3 (`commande-console`, `requete-http`, `evenement-ui`) |
| Capacités | 3 (`morpion.jouer`, `maths.calculer`, `traduction.traduire`) |
| Propositions / qualifications acceptées / exécutions OK | 36 / 36 / 36 |
| Effets vérifiés | 36 / 36 |
| Parité des empreintes d'action entre surfaces | 12 / 12 |
| Annulations OK | 3 / 3 |
| Événements d'audit | 111 |
| Rejeu identique | 3 / 3 |
| Rejeu altéré détecté (`REJEU_DIVERGENT`) | 3 / 3 |
| Contrôles négatifs justes | 17 / 17 |
| Temps de la mesure | 0,40 s (0,16/0,10/0,13 s par surface) |
| Temps des tests | 0,24 s |

## Refus nommés couverts

`ACTION_INCONNUE`, `PARAMS_INVALIDE`, `HORS_DOMAINE` (domaine inconnu et domaine restreint),
`PERMISSION_REFUSEE`, `CONFIANCE_INSUFFISANTE`, `NON_QUALIFIEE` (proposition brute, qualification
refusée, abstention), `PROPOSITION_MODIFIEE` (proposition altérée après qualification),
`JETON_INVALIDE`, `PROPOSITION_INVALIDE`, `ABSTENTION` (proposeur `ProposeurNeuralFactice` à
confiance 0,05), `CONFIRMATION_REQUISE`, `EFFET_NON_VERIFIABLE`, `ANNULATION_INTERDITE`,
`ANNULATION_INCONNUE`. Le test vérifie aussi que l'audit de l'`Executeur` reste vide après toutes
les tentatives refusées.

## Audit et rejeu

L'audit est une liste d'événements (proposition, qualification, exécution, annulation) avec
empreinte SHA-256 déterministe du journal et empreinte de l'audit de l'`Executeur`. Le rejeu du
journal reproduit la même empreinte ; altérer une surface de proposition dans le journal rend le
rejeu divergent (`identique=False`, `ok=False`, `REJEU_DIVERGENT`).

## Limites

- La qualification est **symbolique** (registre fermé des capacités + schéma + permissions), pas
  une preuve formelle.
- Le proposeur « neural » est **factice et déterministe** : aucun modèle natif réel n'est branché.
- L'audit est **local en mémoire**, non signé et non persistant ; le jeton est déterministe.
- Le client de traduction est un `client_faux` injecté : aucun appel réseau.
- Couverture limitée à **3 capacités / 12 actions / 3 surfaces**.

## Ce qui pourrait rendre ce résultat faux

- Si un appelant contourne `BoucleVerification` et invoque `Executeur` directement.
- Si un handler déclare un effet vérifié par lui-même sans contrôle indépendant.
- Si l'empreinte de proposition omettait un champ modifiable après qualification.
- Si le rejeu dépendait d'un état externe non journalisé (horloge, aléa, réseau).
