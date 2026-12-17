# Rapport — C6d audit persistant/signé (HMAC + ancre externe) et rejeu de la boucle de vérification

- **Données** : [`interlingua-verification.json`](interlingua-verification.json)
- **Module** : `tools/interactions/boucle_verification.py` (audit persistant chaîné, HMAC-SHA256
  optionnel, ancre externe 0600 atomique, vérification d'intégrité et rejeu).
- **Tests** : `tools/tests/interactions/test_boucle_verification.py` (13 tests, 0,43 s) ;
  `python3 -m unittest tools.tests.interactions.test_boucle_verification -v` → **OK** (13/13).
- **Porte** : `python3 -m tools.interactions.boucle_verification --porte` → **verte** (HMAC/ancre
  12/12) ; `bash tools/porte-interlingua.sh` → **verte** (86 tests, 10,9 s).
- **Commandes** :
  - `python3 -m unittest tools.tests.interactions.test_boucle_verification -v`
  - `python3 -m tools.interactions.boucle_verification --mesure reports/interlingua-verification.json`
  - `python3 -m tools.interactions.boucle_verification --porte`
  - `bash tools/porte-interlingua.sh`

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
| Temps de la mesure | 0,62 s (0,16/0,11/0,11 s par surface) |
| Temps des tests | 0,43 s |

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
  empreinte_attendue=None, evenements_attendus=None, cle=None, audit_key=None, hmac_key=None,
  audit_key_path=None, ancre_path=None)` ; `boucle_verification.verifier_journal(...)`.
- **Format** : JSONL UTF-8, un événement canonique par ligne (`seq`, `type`, `rejeu`,
  `resultat`, `prev_hash`, `hash`, plus `hmac` en mode HMAC) ; fichier **0600** (`os.open 0o600` +
  `fchmod`) ; écriture `O_APPEND` + `fsync` par événement ; verrou `flock` exclusif en écriture,
  partagé en lecture.
- **Chaînage** : `hash = sha256(prev_hash + canon(evt))` ; première ligne ancrée `prev_hash =
  "genesis"`. Les champs `jeton`/`token`/`secret*`/`audit_key`/`hmac_key` sont retirés avant
  écriture ; les jetons nécessaires au rejeu sont re-dérivés de façon déterministe.
- **Intégrité** : `verifier_journal()` relit la chaîne, vérifie séquence, `prev_hash`, hash,
  HMAC éventuel, ancre externe éventuelle, ancrage attendu et cohérence avec les événements en
  mémoire. Refus nommés : `AUDIT_ALTERE` (causes `HASH_INVALIDE`, `SEQUENCE_INVALIDE`,
  `CHAINE_BRISEE`, `GENESIS_INVALIDE`, `INCOHERENCE_MEMOIRE`, `ANCRAGE_INVALIDE`,
  `ANCRE_DIVERGENTE`, `ANCRE_MODE_INCOHERENT`, `REJEU_DIVERGENT`), `AUDIT_ILLISIBLE`
  (`JSON_INVALIDE`, `LIGNE_VIDE`, `ENCODAGE_INVALIDE`), `AUDIT_VIDE`, `AUDIT_ABSENT`.
- **Redémarrage** : une nouvelle instance sur le même `journal_path` relit/vérifie la chaîne,
  reconstitue le journal et les qualifications, continue la chaîne (seq/hash) et
  `rejouer`/`verifier_rejeu` donnent les mêmes empreintes avant/après.

## HMAC-SHA256 et ancre externe

- **Clé HMAC optionnelle** : `audit_key`/`hmac_key` (`str` ou `bytes`), `audit_key_path` (fichier
  lisible, contenu sans espaces de fin), ou variable d'environnement `DRAVE_AUDIT_HMAC_KEY`
  (priorité : paramètre explicite > fichier > env). La clé n'est **jamais** écrite dans le journal,
  les événements, l'ancre ou les rapports.
- **Formule** : chaque ligne reçoit `hmac = HMAC-SHA256(cle, prev_hash + "|" +
  canon(record sans hmac))` (le record couvre `seq`, `type`, `rejeu`, `resultat`, `prev_hash`,
  `hash`). `hash` reste `sha256(prev_hash + canon(payload sans prev_hash/hash/hmac))`.
- **Vérification** : `verifier_journal(..., cle=...)` recalcule le HMAC en temps constant.
  Refus nommés : `AUDIT_CLE_INVALIDE` (clé absente sur journal HMAC, vide ou invalide),
  `AUDIT_HMAC_INVALIDE` (mauvaise clé, altération d'un événement même avec hash recalculé, ou clé
  fournie sur journal non HMAC : cause `HMAC_ABSENT`). Sans clé à l'écriture, le mode chaîne
  simple existant est conservé.
- **Ancre externe** : `ancre_path` active l'écriture atomique (fichier temporaire 0600 + `fsync` +
  `os.replace`) d'une ancre JSON (`schema`, `version`, `tete`, `evenements`, `mode`) à chaque
  événement et sur demande via `ancrer()`. `verifier_journal(..., ancre_path=...)` compare tête,
  compteur et mode : `ANCRE_INVALIDE` (`ANCRE_ABSENTE`, `ANCRE_ILLISIBLE`,
  `ANCRE_JSON_INVALIDE`, `ANCRE_CHAMPS_INVALIDES`) ou `AUDIT_ALTERE` (`ANCRE_DIVERGENTE`,
  `ANCRE_MODE_INCOHERENT`). Le redémarrage sur même journal + ancre + clé continue la chaîne et
  met l'ancre à jour.

| Mesure audit persistant (chaîne simple) | Valeur |
|---|---:|
| Événements écrits (scénario morpion, console) | 13 |
| Journal (octets) / moyenne par événement | 21 854 / 1 681,1 |
| Permissions | `0o600` |
| Redémarrage OK / rejeu identique avant-après | oui / oui |
| Tampering détecté (chaîne) | 8 / 8 (`MODIFICATION`, `SUPPRESSION`, `INSERTION`, `REORDONNANCEMENT`, `CORRUPTION`, `VIDE`, `ABSENT`, `REMPLACEMENT_ANCRE`) |
| Aucun jeton dans le journal | oui |
| Temps écriture / vérification / redémarrage | 0,018 / 0,005 / 0,020 s |
| Temps total audit persistant | 0,2315 s (mesure complète 0,6155 s) |

| Mesure HMAC + ancre externe | Valeur |
|---|---:|
| Événements écrits | 13 |
| Journal (octets) / moyenne par événement | 22 816 / 1 755,1 |
| Ancre (octets) / mode / compteur | 154 / `hmac` / 13 |
| Permissions journal / ancre | `0o600` / `0o600` |
| Clé HMAC hors journal, ancre et rapport | oui |
| Contrôles HMAC/ancre justes | 12 / 12 (`HMAC_ECRIT`, `HMAC_VERIFIE`, `CLE_HORS_JOURNAL`, `HMAC_MAUVAISE_CLE`, `HMAC_CLE_ABSENTE`, `HMAC_ALTERATION`, `ANCRE_ECRITE`, `ANCRE_VERIFIEE`, `ANCRE_ALTEREE`, `ANCRE_ABSENTE`, `REMPLACEMENT_COMPLET_ANCRE`, `ANCRE_REDEMARRAGE`) |
| Redémarrage + rejeu identique avant-après | oui / oui |
| Temps écriture / vérification / redémarrage | 0,021 / 0,003 / 0,021 s |
| Temps total HMAC + ancre | 0,0999 s |

Contrôles négatifs (fichiers altérés dans un dossier temporaire) : modification d'un événement,
suppression d'une ligne, insertion d'une ligne, réordonnancement, JSON corrompu, fichier vide,
fichier absent et remplacement complet par une autre chaîne valide vérifiée avec l'empreinte de
tête attendue → tous refusés avec le code nommé attendu. Côté HMAC/ancre : mauvaise clé, clé
absente, clé fournie sur chaîne simple, altération d'événement avec hash recalculé, ancre
modifiée, ancre malformée/absente, remplacement complet du journal avec ancre ancienne → tous
refusés nommément.

## Limites

- La qualification est **symbolique** (registre fermé des capacités + schéma + permissions), pas
  une preuve formelle.
- Le proposeur « neural » est **factice et déterministe** : aucun modèle natif réel n'est branché.
- **HMAC-SHA256 et ancre externe sont désormais disponibles** en option ; il n'y a **pas de
  signature asymétrique**.
- La **clé HMAC doit être protégée hors dépôt et hors du journal** ; toute la sécurité repose sur
  son secret. La **rotation de clé** n'est pas gérée automatiquement (changer de clé exige
  d'archiver ou re-signer l'ancien journal).
- La sécurité reste **locale** : permissions `0600`, écriture atomique et verrou `flock`. Qui
  dispose d'un accès écriture au journal et à l'ancre ainsi que de la clé peut tout réécrire.
- Le **remplacement complet** du journal par une chaîne valide n'est détectable que si l'ancre
  externe (tête + compteur) est conservée hors du journal (et de préférence hors du dépôt) et
  fournie via `ancre_path` ; sans `ancre_path`, le mode chaîne simple reste documenté et ne
  détecte pas un remplacement complet.
- Les jetons sont retirés du fichier mais restent **déterministes et re-dérivables** pour le rejeu ;
  ce ne sont pas des secrets cryptographiques.
- Le client de traduction est un `client_faux` injecté : aucun appel réseau.
- Couverture limitée à **3 capacités / 12 actions / 3 surfaces**.

## Ce qui pourrait rendre ce résultat faux

- Si un appelant contourne `BoucleVerification` et invoque `Executeur` directement.
- Si un handler déclare un effet vérifié par lui-même sans contrôle indépendant.
- Si l'empreinte de proposition omettait un champ modifiable après qualification.
- Si le rejeu dépendait d'un état externe non journalisé (horloge, aléa, réseau).
- Si la clé HMAC ou l'ancre externe sont stockées à côté du journal avec un accès écriture partagé
  (rotation et protection de clé hors dépôt non automatisées).
- Si deux processus écrivent concurremment sans coordonner leurs lectures de `prev_hash` (le
  `flock` protège chaque ajout, pas la continuité de la tête entre lectures).
