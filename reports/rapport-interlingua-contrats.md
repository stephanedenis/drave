# Rapport interlingua — contrats de modules (C2)

## Contrat
Descriptors fermés et versionnés : `ModuleSurface` (id, domaine, schéma document, decoder,
encoder, refus), `ModuleAction` (capacité/action neutre, domaine, schéma de paramètres,
pré/postconditions déclaratives, permissions), `ModuleInteraction` (actes de dialogue fermés,
états, transitions). Validation fermée : doublons, versions inconnues, domaines vides, champs
manquants → refus nommés (`MODULE_INVALIDE`, `MODULE_DUPLIQUE`, `DOMAINE_INVALIDE`,
`CONTRAT_INVALIDE`, `VERSION_INVALIDE`). Lien interlingua : `vers_objet_neutre` /
`depuis_objet_neutre` via `creer_objet`, `projeter_rsn`, `deprojet_rsn`.

## Registre
- surfaces : 6 (6 formats existants encapsulés)
- actions : 12 / capacités : 3
- module interaction : 1

## Chiffres mesurés
- contrôles : 148 ; ok : True
- surfaces : 90/90 fidèles
  (fidélité 1.000, 15 documents × 6 formats)
- actions : 12/12 conformes
  (36 interprétations, 3 surfaces)
- interaction : 5/5 traces rejouables,
  5 actes fermés, 6 états,
  18 transitions
- interlingua : 6/6 formats
  (objet ↔ projection RSN équivalents, surface ré-encodée fidèle)
- négatifs : 11/11 refus attendus obtenus
- temps : conformité déclarative 0.0383 s ; exécutable 0.1292 s ; tests 0.82 s

## Conformité exécutable (nouveau)
Section `executable` (schéma `drave.contrats.conformite_executable`, `mode=execute`) distincte des
chiffres déclaratifs ci-dessus (clés de premier niveau) :
- actions exécutées réellement via `Executeur` : 12/12
  (3 capacités), conformes 12/12
- effets/postconditions observés : 12/12
  (12/12 codes)
- refus exécutés/refusés : 52/52
  (permission absente, params invalides, état/précondition invalide, confirmation/client)
- surfaces : 90/90 fidèles
  (encode→decode), 18/18 validations refusées
- interaction : 18/18 transitions exécutées,
  18/18 rejouées identiquement
- négatifs falsifiés détectés : 3/3
  (postcondition falsifiée par exécution, précondition retirée par refus observé non déclaré,
  postcondition vidée par validation déclarative)
- contrôles exécutés : 211
- temps exécutable : 0.1292 s

## Contrôles négatifs
| contrôle | attendu | obtenu | refusé |
|---|---|---|---|
| format_inconnu | `FORMAT_INCONNU` | `FORMAT_INCONNU` | oui |
| action_inconnue | `ACTION_INCONNUE` | `ACTION_INCONNUE` | oui |
| params_invalides | `PARAMETRE_INVALIDE` | `PARAMETRE_INVALIDE` | oui |
| double_module | `MODULE_DUPLIQUE` | `MODULE_DUPLIQUE` | oui |
| version_invalide | `VERSION_INVALIDE` | `VERSION_INVALIDE` | oui |
| surface_non_utf8 | `FORMAT_ILLISIBLE` | `FORMAT_ILLISIBLE` | oui |
| surface_alteree | `FORMAT_ILLISIBLE` | `FORMAT_ILLISIBLE` | oui |
| acte_dialogue_inconnu | `EVENEMENT_INCONNU` | `EVENEMENT_INCONNU` | oui |
| domaine_vide | `DOMAINE_INVALIDE` | `DOMAINE_INVALIDE` | oui |
| champ_manquant | `MODULE_INVALIDE` | `MODULE_INVALIDE` | oui |
| contrat_invalide | `CONTRAT_INVALIDE` | `CONTRAT_INVALIDE` | oui |

## Limites
- pré/postconditions déclaratives (codes) non prouvées formellement
- modules existants encapsulés, aucun nouveau format ni nouvelle action
- la conformité mesure le corpus à seed fixe (15 docs × 6 formats)
- les transitions d'interaction sont déclaratives et couvrent les traces du corpus
- conformité exécutable : échantillon de scénarios sur états de test minimaux (pas une preuve formelle)
- les effets observés sont les codes codés dans les handlers (pose_symbole, resultat_calcule, texte_cible)

## Ce qui pourrait être faux
- un format plus permissif pourrait rendre un corps identique sans être fidèle au sens
- malgré la conformité exécutable, pré/postconditions restent des codes des handlers (pas de preuve formelle)
- une trace hors corpus pourrait emprunter une transition non déclarée
- un handler peut vérifier un effet codé sans garantir le sens réel de l'action (client factice)
- des paramètres ou états hors de l'échantillon exécuté pourraient contourner une précondition non testée

## Fichiers
`tools/interactions/contrats_modules.py`, `tools/tests/interactions/test_contrats_modules.py`,
`reports/rapport-interlingua-contrats.md`, `reports/interlingua-contrats.json`.
