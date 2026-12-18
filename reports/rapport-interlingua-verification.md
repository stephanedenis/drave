# Rapport — C6d/T-4 audit persistant/signé (HMAC, ancre externe, Ed25519 + rotation) et rejeu de la boucle de vérification

- **Données** : [`interlingua-verification.json`](interlingua-verification.json)
- **Module** : `tools/interactions/boucle_verification.py` (audit persistant chaîné, HMAC-SHA256
  optionnel, ancre externe 0600 atomique, signature Ed25519 + rotation de clé, vérification et rejeu).
- **Tests** : `tools/tests/interactions/test_boucle_verification.py` (15 tests, 0,61 s) ;
  `python3 -m unittest tools.tests.interactions.test_boucle_verification -v` → **OK** (15/15).
- **Porte** : `python3 -m tools.interactions.boucle_verification --porte` → **verte** (HMAC/ancre
  12/12, signature/rotation 11/11) ; `bash tools/porte-interlingua.sh` → **verte** (95 tests, 14,20 s).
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
| Temps de la mesure | 0,731 s (0,157/0,106/0,106 s par surface) |
| Temps des tests | 0,61 s |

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
| Temps total audit persistant | 0,3535 s (mesure complète 0,731 s) |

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
| Temps total HMAC + ancre | 0,2247 s |

| Mesure signature Ed25519 + rotation | Valeur |
|---|---:|
| Événements signés (avant / après rotation) | 13 (12 / 1) |
| Rotations de clé | 1 |
| Clés publiques connues | 2 |
| Vérifications de signature | 7 |
| Permissions du journal | `0o600` |
| Clé privée hors journal, ancre et rapport | oui |
| Contrôles signature/rotation justes | 11 / 11 (`SIG_ECRIT`, `SIG_VERIFIE`, `ANCIENNE_CLE_VERIFIABLE`, `ROTATION_NOUVELLE_CLE`, `ROTATION_CLE_INCONNUE`, `CLE_PUBLIQUE_ABSENTE`, `SIG_MAUVAISE_CLE_PUBLIQUE`, `SIG_INVALIDE_MAUVAISE_CLE`, `SIG_ALTERATION`, `HMAC_ANCRE_COMPATIBLES`, `CLE_PRIVEE_HORS_JOURNAL_RAPPORT`) |
| Temps total signature + rotation | 0,0340 s |

Contrôles négatifs (fichiers altérés dans un dossier temporaire) : modification d'un événement,
suppression d'une ligne, insertion d'une ligne, réordonnancement, JSON corrompu, fichier vide,
fichier absent et remplacement complet par une autre chaîne valide vérifiée avec l'empreinte de
tête attendue → tous refusés avec le code nommé attendu. Côté HMAC/ancre : mauvaise clé, clé
absente, clé fournie sur chaîne simple, altération d'événement avec hash recalculé, ancre
modifiée, ancre malformée/absente, remplacement complet du journal avec ancre ancienne → tous
refusés nommément.

## Signature Ed25519 et rotation de clé

- **API** : `BoucleVerification(..., signature_cle_privee=..., signature_cle_publique=...,
  signature_cles_publiques=...)` ; `verifier_journal(..., signature_cle_publique=...,
  signature_cles_publiques=...)` ; `b.rotation_cle(nouvelle_cle_privee, nouveau_key_id=None)`.
  Les clés sont des objets `cryptography` (`Ed25519PrivateKey`/`Ed25519PublicKey`) ou des
  chemins/chaînes PEM ; `signature_cles_publiques` accepte une liste, un dict `key_id -> clé`
  ou un fichier JSON de clés publiques.
- **Format** : chaque événement signé porte `signature` (base64, 64 octets) et `key_id`
  (empreinte publique SHA-256 tronquée à 16 hex, ou `nouveau_key_id` explicite à la rotation).
  `signature = Ed25519(cle_privee, prev_hash + "|" + hash)` ; `key_id`/`signature` sont exclus
  du payload haché. La clé privée n'est **jamais** écrite dans le journal, les événements,
  l'ancre ou les rapports.
- **Vérification** : `verifier_journal` vérifie chaîne, HMAC, ancre, signature et cohérence
  mémoire. Refus nommés : `AUDIT_SIGNATURE_INVALIDE` (`SIGNATURE_INVALIDE`,
  `SIGNATURE_ABSENTE`, `CHAMPS_SIGNATURE_INVALIDES`), `AUDIT_CLE_INVALIDE`
  (`CLE_PUBLIQUE_ABSENTE`, clé PEM invalide, clé privée absente à l'écriture),
  `AUDIT_CLE_ROTATION` (`CLE_INCONNUE` pour un `key_id` inconnu, collision de `key_id`).
- **Rotation** : `rotation_cle` bascule la signature des nouveaux événements sur la nouvelle
  clé tout en conservant les clés publiques connues ; un journal ancien reste vérifiable avec
  l'ancienne clé publique (ou une copie avant rotation), le journal combiné avec les deux clés.
  Événement signé avec une clé inconnue ou mauvaise clé publique → refus nommé. Une instance
  publique seule (sans clé privée) relit/vérifie mais refuse d'écrire (`AUDIT_CLE_INVALIDE`).

## Limites

- La qualification est **symbolique** (registre fermé des capacités + schéma + permissions), pas
  une preuve formelle.
- Le proposeur « neural » est **factice et déterministe** : aucun modèle natif réel n'est branché.
- **Signature asymétrique Ed25519 et rotation de clé sont disponibles** (`signature_cle_privee`,
  `signature_cle_publique`/`signature_cles_publiques`, `rotation_cle`) ; la **clé privée** doit
  être protégée **hors ligne/HSM** et n'est jamais persistée par le module.
- La **clé HMAC** doit être protégée hors dépôt et hors du journal. La **révocation/CRL des clés**
  n'est **pas gérée** : retirer une clé publique de la liste de vérification est la seule
  révocation locale, sans horodatage de compromission.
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
- Si la clé HMAC, la clé privée Ed25519 ou l'ancre externe sont stockées à côté du journal avec
  un accès écriture partagé (protection hors ligne/HSM non automatisée).
- Si une clé privée est compromise et n'est pas révoquée (pas de CRL/révocation gérée).
- Si deux processus écrivent concurremment sans coordonner leurs lectures de `prev_hash` (le
  `flock` protège chaque ajout, pas la continuité de la tête entre lectures).
