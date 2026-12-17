# Rapport — Interlingua C5b/C5c, Panini-FS hub (FUSE + persistance verrouillée)

**Dispositif** : `tools/interactions/panini_hub.py` au-dessus de `Socle` ;
`tools/interactions/adaptateur_fuse.py` (lecture seule) ; tests
`tools/tests/interactions/test_panini_hub.py` ; mesures `reports/interlingua-panini-hub.json`
(reproductibles via `panini_hub.mesurer()`).

## Contrat livré (C5b)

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

## Contrat livré (C5c)

- `parcours_fuse(socle, point_montage=None, *, timeout=5.0, libfuse=None)` : monte via
  `adaptateur_fuse.monter` (lecture seule), lit `/index.json`, `/dictionnaire.json` et
  chaque `/objets/<sha>/corps.json`, `texte.txt`, `annotation.json`, `provenance.json` ;
  vérifie hash (`empreinte(corps)` = sha), corps, texte décodé, annotation, provenance ;
  démonte proprement et supprime le temporaire. Si FUSE est indisponible
  (`FUSE_INDISPONIBLE`/`FUSE_NON_SUPPORTE`) ou si `libfuse` est invalide, retourne un
  **refus nommé** (`ok=false`, `monte=false`, `code`, `refus.code`) sans crash ni hang.
- Persistance verrouillée : `_verrou_persistance(socle)` prend un `flock` exclusif
  (`LOCK_EX|LOCK_NB` borné à 5 s) sur le sidecar `<socle>.panini.lock` (mode `0600`,
  dossier parent créé), réentrant par thread ; `annoter`/`patcher`/`promouvoir` relisent
  le JSONL sous le verrou (`_rafraichir_sous_verrou`) avant de muter, puis écrasent en
  atomique (`mkstemp` `0600` + `fsync` + `os.replace` + `fsync` du dossier) ; `versionner`
  prend aussi le verrou. L'API `Socle` et les 7 tests existants sont inchangés.
- `mesurer(socle=None, *, avec_fuse=True, timeout=5.0)` : mesure reproductible (index,
  requêtes, projections, export/import, OntoWave, FUSE réel et verrou/concurrence).

## Chiffres

- **4 objets** ; index **3212 octets**, déterministe et vérifié ; `par_role` : 2 `theme`.
- **6 requêtes** → n = `[4, 2, 1, 1, 2, 0]` ; `compter` identique à `n`.
- **Projection 6 formats** : 24 surfaces, **fidélité 100 %** (4/4 par format).
- **Export/import** : 4 objets, 18 fichiers, **3955 octets avant → 4142 après**
  (ratio 1,0473, **compression = false**), fidélité exacte id/sha/annotations/provenance ;
  dédup : même contenu → même hash, 4 objets après ré-enregistrement.
- **OntoWave** : vue valide, 47 nœuds, 77 arêtes, empreinte vérifiée.
- **FUSE réel** (x86_64, libfuse3 3.18, `/dev/fuse`, `fusermount3`) : monté
  **102,088 ms**, 4/4 objets lus, **18 fichiers / 4142 octets**, fidélité 100 %
  (hash/corps/texte/annotation/provenance), lecture 4,195 ms, démontage 21,303 ms
  (`rc_serveur=0`, `residuel=false`, `temp_supprime=true`) ; négatifs :
  écriture refusée `EROFS`, objet inconnu refusé (`ENOENT`). Total parcours 127,586 ms.
- **Verrou/concurrence** : sidecar `<socle>.panini.lock` `0o600`, socle `0o600`,
  `flock` exclusif vérifié (second fd → `BlockingIOError`), relâché après chaque
  opération (`verrou_relache=true`) ; **2 processus** × 3 annotations sur le même objet
  → **6/6 annotations présentes**, sans perte.
- **Temps** : 9 tests **0,572 s** ; mesure `mesurer()` 0,30 s.

## Contrôles négatifs

- FUSE : `libfuse` explicite absente → `FUSE_INDISPONIBLE` nommé (pas de montage) ;
  écriture sur montage → `EROFS` ; objet inconnu → `ENOENT` ; démontage sans résidu.
- Concurrence : deux processus annotent le même socle persistant sans perte ; lock
  exclusif observé pendant la section critique et libre après.
- index corrompu (`par_type` altéré) → `INDEX_INVALIDE` ; entrée d'objet inventée →
  `OBJET_INCONNU` ; entrée modifiée → `INDEX_INVALIDE`.
- requête à clé inconnue / valeur invalide → `REQUETE_INVALIDE` ; requêtes négatives
  (`role=absent`, `texte=éléphant`, sha inconnu) → 0.
- hash altéré dans le socle → `HASH_INVALIDE`.
- id inconnu → `OBJET_INCONNU` ; annotation invalide → `ANNOTATION_INVALIDE` ;
  patch invalide → `PATCH_INVALIDE` ; format inconnu → `FORMAT_INCONNU` ;
  dictionnaire invalide → `DICTIONNAIRE_INVALIDE` ; candidat inconnu → `CANDIDAT_INCONNU`.

## Limites

- **FUSE** : ABI `ctypes` `struct stat`/`struct fuse_operations` redéclarée pour Linux
  **x86_64 glibc** seulement ; hors x86_64 → `FUSE_NON_SUPPORTE`. Dépend de `libfuse3`,
  `/dev/fuse`, `fusermount3`.
- Ce hub **ne compresse pas** : l'export peut être plus gros (mesuré +4,73 %) ; aucune
  promesse de gain d'octets.
- Pas d'inférence sémantique : rôles et valeurs sont fournis par l'appelant.
- Adaptateurs existants uniquement (fichiers, OntoWave, formats, FUSE) ;
  promotion passe par `promotion.promouvoir` (pas de méthode `Socle.promouvoir`).
- Verrou limité au sidecar `.panini.lock` : `Socle.enregistrer` verrouille le JSONL
  lui-même et non le sidecar, donc une concurrence mixte `enregistrer`/hub n'est pas
  sérialisée par ce verrou.

## Ce qui pourrait être faux

- `FUSE` : la preuve de montage dépend de l'environnement (noyau, permissions
  `/dev/fuse`, libfuse3) ; un montage réel peut échouer ailleurs et donner un refus nommé.
- Concurrence mesurée avec 2 processus et 3 annotations chacun ; des charges plus
  élevées ou un crash pendant l'écriture ne sont pas testés (l'écriture atomique limite
  toutefois les lignes partielles).
- Le filtre `texte` décode via le dictionnaire courant ; un objet d'un autre dictionnaire
  serait refusé.
- La fidélité de projection porte sur un document « titre seul », pas sur une sémantique
  métier ou une structure riche.
