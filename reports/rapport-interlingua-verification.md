# Rapport — C6c audit persistant/signé et rejeu de la boucle de vérification

- **Données** : [`interlingua-verification.json`](interlingua-verification.json)
- **Module** : `tools/interactions/boucle_verification.py` (audit persistant chaîné, vérification
  d'intégrité et rejeu ; corrige aussi `permissions_fournies` sur `None` dans `qualifier`).
- **Tests** : `tools/tests/interactions/test_boucle_verification.py` (10 tests, 0,35 s) ;
  `python3 -m unittest tools.tests.interactions.test_boucle_verification -v` → **OK**.
- **Porte** : `python3 -m tools.interactions.boucle_verification --porte` → **verte** ;
  `bash tools/porte-interlingua.sh` → **verte**.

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

## Audit persistant chaîné

- **API** : `BoucleVerification(..., journal_path=...)` ; `b.verifier_journal(chemin=None,
  empreinte_attendue=None, evenements_attendus=None)` ; `boucle_verification.verifier_journal(...)`.
- **Format** : JSONL UTF-8, un événement canonique par ligne (`seq`, `type`, `rejeu`,
  `resultat`, `prev_hash`, `hash`) ; fichier **0600** (`os.open 0o600` + `fchmod`) ; écriture
  `O_APPEND` + `fsync` par événement ; verrou `flock` exclusif en écriture, partagé en lecture.
- **Chaînage** : `hash = sha256(prev_hash + canon(evt))` ; première ligne ancrée `prev_hash =
  "genesis"`. Les champs `jeton`/`token`/`secret*` sont retirés avant écriture ; les jetons
  nécessaires au rejeu sont re-dérivés de façon déterministe.
- **Intégrité** : `verifier_journal()` relit la chaîne, vérifie séquence, `prev_hash`, hash,
  ancrage attendu et cohérence avec les événements en mémoire. Refus nommés : `AUDIT_ALTERE`
  (causes `HASH_INVALIDE`, `SEQUENCE_INVALIDE`, `CHAINE_BRISEE`, `GENESIS_INVALIDE`,
  `INCOHERENCE_MEMOIRE`, `ANCRAGE_INVALIDE`, `REJEU_DIVERGENT`), `AUDIT_ILLISIBLE`
  (`JSON_INVALIDE`, `LIGNE_VIDE`, `ENCODAGE_INVALIDE`), `AUDIT_VIDE`, `AUDIT_ABSENT`.
- **Redémarrage** : une nouvelle instance sur le même `journal_path` relit/vérifie la chaîne,
  reconstitue le journal et les qualifications, continue la chaîne (seq/hash) et
  `rejouer`/`verifier_rejeu` donnent les mêmes empreintes avant/après.

| Mesure audit persistant | Valeur |
|---|---:|
| Événements écrits (scénario morpion, console) | 13 |
| Journal (octets) / moyenne par événement | 21 854 / 1 681,1 |
| Permissions | `0o600` |
| Redémarrage OK / rejeu identique avant-après | oui / oui |
| Tampering détecté | 8 / 8 (`MODIFICATION`, `SUPPRESSION`, `INSERTION`, `REORDONNANCEMENT`, `CORRUPTION`, `VIDE`, `ABSENT`, `REMPLACEMENT_ANCRE`) |
| Aucun jeton dans le journal | oui |
| Temps écriture / vérification / redémarrage | 0,017 / 0,005 / 0,019 s |
| Temps total audit persistant | 0,122 s (mesure complète 0,479 s) |

Contrôles négatifs (fichiers altérés dans un dossier temporaire) : modification d'un événement,
suppression d'une ligne, insertion d'une ligne, réordonnancement, JSON corrompu, fichier vide,
fichier absent et remplacement complet par une autre chaîne valide vérifiée avec l'empreinte de
tête attendue → tous refusés avec le code nommé attendu.

## Limites

- La qualification est **symbolique** (registre fermé des capacités + schéma + permissions), pas
  une preuve formelle.
- Le proposeur « neural » est **factice et déterministe** : aucun modèle natif réel n'est branché.
- L'audit persistant est **chaîné par SHA-256 sans signature asymétrique ni HMAC externe** : un
  attaquant avec accès écriture+lecture peut recalculer toute la chaîne. La sécurité repose sur
  les permissions locales **0600** et `flock`.
- Le **remplacement complet** du journal par une chaîne valide n'est détectable que si
  l'empreinte de tête (ancre) est conservée hors du journal et fournie via `empreinte_attendue`.
- Les jetons sont retirés du fichier mais restent **déterministes et re-dérivables** pour le rejeu ;
  ce ne sont pas des secrets cryptographiques.
- Le client de traduction est un `client_faux` injecté : aucun appel réseau.
- Couverture limitée à **3 capacités / 12 actions / 3 surfaces**.

## Ce qui pourrait rendre ce résultat faux

- Si un appelant contourne `BoucleVerification` et invoque `Executeur` directement.
- Si un handler déclare un effet vérifié par lui-même sans contrôle indépendant.
- Si l'empreinte de proposition omettait un champ modifiable après qualification.
- Si le rejeu dépendait d'un état externe non journalisé (horloge, aléa, réseau).
- Si un attaquant remplace tout le journal par une chaîne valide sans que l'ancre externe soit
  vérifiée, ou s'il dispose d'un accès écriture au journal et à l'ancre.
- Si deux processus écrivent concurremment sans coordonner leurs lectures de `prev_hash` (le
  `flock` protège chaque ajout, pas la continuité de la tête entre lectures).
