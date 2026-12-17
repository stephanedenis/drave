# Rapport — Interlingua C5b, Panini-FS hub

**Dispositif** : `tools/interactions/panini_hub.py` au-dessus de `Socle` ; tests
`tools/tests/interactions/test_panini_hub.py` ; mesures `reports/interlingua-panini-hub.json`.

## Contrat livré

- `construire_index(socle)` : index déterministe `drave.panini.index` v1
  (`objets{id:{type,codec,sha256,annotations:[roles],provenance,dictionnaire}}`,
  `par_type`, `par_role`, `par_hash`), reconstructible depuis un socle persistant.
- `verifier_index(socle, index)` : structure + cohérence objet/index/socle, refus
  `INDEX_INVALIDE`, `OBJET_INCONNU`.
- `requeter(socle, requete)` / `compter` : filtres fermés type, codec, role, valeur,
  annotation, sha/id/hash, texte neutre (NFC, casefold), dictionnaire ; résultats triés
  par id ; `REQUETE_INVALIDE` sur clé ou valeur invalide.
- `annoter`, `patcher`, `promouvoir`, `versionner` : annotations hors empreinte,
  provenance conservée (journal de patch), promotion via `promotion.promouvoir` puis
  ré-encodage conservateur ; retours `objet`/`id`/`version` ; refus nommés.
- `projeter(socle, ids, formats=None)` : rendu des 6 formats via `formats.rendre`, relu
  par `formats.lire` ; `exporter_importer(socle, dossier)` via `adaptateur_fichiers` ;
  `vue_neutre(socle)` via `adaptateur_ontowave` + `verifier_vue`.

## Chiffres

- **4 objets** ; index **3303 octets**, déterministe et vérifié ; `par_role` : 2 `theme`.
- **6 requêtes** → n = `[4, 2, 1, 1, 2, 0]` ; `compter` identique à `n`.
- **Projection 6 formats** : 24 surfaces, **fidélité 100 %** (4/4 par format) ;
  octets : console 109, html 622, json-rsn 313, markdown 89, xml 549, csv 153.
- **Export/import** : 4 objets, 18 fichiers, **4046 octets avant → 4233 après**
  (ratio 1,0462, **compression = false**), fidélité exacte id/sha/annotations/provenance ;
  dédup : même contenu → même hash, 4 objets après ré-enregistrement.
- **OntoWave** : vue valide, empreinte vérifiée.
- **Temps** : 7 tests **0,128 s** ; mesure inline 0,033 s.

## Contrôles négatifs

- index corrompu (`par_type` altéré) → `INDEX_INVALIDE` ; entrée d'objet inventée →
  `OBJET_INCONNU` ; entrée modifiée → `INDEX_INVALIDE`.
- requête à clé inconnue / valeur invalide → `REQUETE_INVALIDE` ; requêtes négatives
  (`role=absent`, `texte=éléphant`, sha inconnu) → 0.
- hash altéré dans le socle → `HASH_INVALIDE`.
- id inconnu → `OBJET_INCONNU` ; annotation invalide → `ANNOTATION_INVALIDE` ;
  patch invalide → `PATCH_INVALIDE` ; format inconnu → `FORMAT_INCONNU` ;
  dictionnaire invalide → `DICTIONNAIRE_INVALIDE` ; candidat inconnu → `CANDIDAT_INCONNU`.

## Limites

- Ce hub **ne compresse pas** : l'export peut être plus gros (mesuré +4,6 %) ; aucune
  promesse de gain d'octets.
- Pas d'inférence sémantique : rôles et valeurs sont fournis par l'appelant.
- Adaptateurs existants uniquement (fichiers, OntoWave, formats) ; FUSE non requis/testé.
- Promotion passe par `promotion.promouvoir` (pas de méthode `Socle.promouvoir`).

## Ce qui pourrait être faux

- La persistance des annotations/patches réécrit le JSONL du socle sans verrou
  inter-processus : en écriture concurrente, une écriture pourrait être perdue.
- Le filtre `texte` décode via le dictionnaire courant ; un objet d'un autre dictionnaire
  serait refusé.
- La fidélité de projection porte sur un document « titre seul », pas sur une sémantique
  métier ou une structure riche.
