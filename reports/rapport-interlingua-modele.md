# Rapport — C1b, modèle interlingua neutre typé

**Ligne de roadmap** : C1b. **Dispositif** : `tools/interactions/interlingua.py` (stdlib + `Refus` de
`tools.interactions.commun`), tests `tools/tests/interactions/test_interlingua.py`, chiffres
`reports/interlingua-modele.json`. Aucun fichier existant modifié, aucun commit.

## Contrat

- **Objet** : schéma `drave.interlingua.objet` v1, clés fermées `{schema, version, id, sha256,
  type_semantique, corps, annotations, provenance, dictionnaire}`.
- **Types sémantiques fermés** (6) : `document`, `requete`, `action`, `etape_interaction`,
  `annotation`, `etiquette`.
- **Corps neutre** : `dict/list/str/int/bool/float` fini (`None` toléré), `NaN`/`Inf` refusés.
- **Annotations multiples** : liste de `{role, valeur, source, confiance}` ; rôles fermés (9) :
  `titre`, `classe`, `intention`, `capacite`, `parametre`, `action`, `etat`, `note`,
  `provenance` ; `source` non vide ; `confiance` numérique dans `[0, 1]` normalisée en flottant
  fini. Doublon exact `role/source/valeur` → `ANNOTATION_DUPLIQUEE` ; même `role/source` avec
  valeur différente → `ANNOTATION_CONFLIT` ; plusieurs sources sont conservées.
- **Dictionnaire** : `drave.dictionnaire_ig` v1, clés fermées `{schema, version, types, roles}`,
  listes fermées sans doublon ; un sous-ensemble valide restreint les types/rôles admis.
- **Provenance** : `{source}` ou `{source, date}` textuelles non vides.
- **Version** : entier `>= 1` (indexée dans l'empreinte).
- **Empreinte** : SHA-256 du JSON canonique de `{type_semantique, corps, annotations, provenance,
  version}` ; `id = "sha256:" + sha256`. Le dictionnaire est validé mais exclu de l'empreinte
  (documenté).
- **API** : `dictionnaire_interlingua`, `valider_objet`, `creer_objet`, `canoniser`,
  `empreinte_semantique`, `equivalents`, `ajouter_annotation`, `projeter_rsn`, `deprojet_rsn`,
  `vers_socle`, `depuis_socle`.
- **Projection RSN** : corps `{type: representation, codec: dictionnaire-v1, unites: [litteral
  patch 0], patchs: [ecart = JSON canonique du payload sémantique complet]}` ; réversible sans
  perte par `deprojet_rsn`.
- **Adaptation socle** : `vers_socle` rend les 8 champs `drave.objet` ; `id/sha256` sont ceux du
  corps socle ; les annotations multiples, le type, la provenance, la version et le dictionnaire
  complets sont conservés dans `annotation["interlingua"]` (structure documentée) et dans le corps
  projeté. `depuis_socle` vérifie le hash socle, confronte marqueur et corps, et reconstruit
  l'objet interlingua à l'identique ; un objet socle générique non marqué est adapté en `document`
  avec une annotation `note` de source `socle`.

## Chiffres mesurés

| Mesure | Valeur |
|---|---:|
| Types sémantiques / rôles fermés | 6 / 9 |
| Objets de l'échantillon (6 types × 9 rôles) | 6 |
| Annotations totales | 54 |
| Tests unitaires | 12/12 OK en 0,109 s |
| Création moyenne | 0,074 ms |
| Validation moyenne | 0,253 ms |
| Projection RSN moyenne | 0,616 ms |
| Aller-retour socle moyen | 1,659 ms |
| Fidélité projection RSN (`deprojet_rsn(projeter_rsn(o)) == o`) | 300/300 = 1,0 |
| Fidélité aller-retour socle (`depuis_socle(vers_socle(o)) == o`) | 300/300 = 1,0 |

## Contrôles négatifs

- Type inconnu → `TYPE_INCONNU` ; rôle inconnu ou hors dictionnaire → `ROLE_INCONNU`.
- Annotation malformée, source vide, confiance hors `[0,1]` ou booléenne → `ANNOTATION_INVALIDE`.
- Doublon → `ANNOTATION_DUPLIQUEE` ; conflit → `ANNOTATION_CONFLIT`.
- Corps avec `NaN`/`Inf` ou type non neutre → `CORPS_INVALIDE`.
- Version invalide → `VERSION_INVALIDE` ; provenance invalide → `PROVENANCE_INVALIDE`.
- Dictionnaire invalide → `DICTIONNAIRE_INTERLINGUA_INVALIDE`.
- Altération de `sha256`, `id`, `corps`, `version`, `provenance` ou annotation → `HASH_INCOHERENT`.
- Objet socle au hash altéré → `HASH_INCOHERENT` ; annotation et corps divergents →
  `INTERLINGUA_INVALIDE`. Clé supplémentaire/manquante → `INTERLINGUA_INVALIDE`.
- Aucune réparation silencieuse : toute entorse lève un `Refus` nommé.

## Limites

Pas d'ontologie, de sous-classes, d'inférence ni de raisonnement sur les annotations ; pas de
compression ni de normalisation de texte ; la projection stocke le payload JSON en clair (coût
linéaire) ; `equivalents` ignore le dictionnaire (validé séparément) ; l'adaptation socle
générique perd la sémantique interlingua absente en entrée.

## Ce qui pourrait être faux

- La règle « conflit `role/source` = refus » pourrait être trop stricte si des versions devaient
  partager la même source.
- Exclure le dictionnaire de l'empreinte peut masquer un changement de restriction s'il reste
  valide.
- La compatibilité socle est testée via `Socle()._valide_objet` (méthode privée) et les champs
  fermés, pas par un décodage complet `Socle.decoder` avec le dictionnaire socle.
- Les temps dépendent de la machine ; les tests restent unitaires et sans corpus externe massif.
