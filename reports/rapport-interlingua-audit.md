# Audit I-9 — propriétés des modules Interlingua

**Périmètre** : `tools/interactions/` — `interlingua.py`, `corpus_interlingua.py`,
`contrats_modules.py`, `panini_hub.py`, `boucle_verification.py`, `modele_interlingua.py`.
**Dispositif** : `tools/tests/interactions/test_interlingua_proprietes.py` (propriétés +
fuzz déterministes, seed fixe, stdlib, sans réseau, aucun fichier existant modifié).

## Résultats

- `python3 -m unittest tools.tests.interactions.test_interlingua_proprietes -v` : **16 tests, OK**.
- **693 cas** mesurés, **397 refus** nommés, **0 échec/erreur**, **≈0,41 s**.
- Interlingua : canonicalisation idempotente, équivalence réflexive/symétrique/transitive,
  altérations (corps/annotation/type/version/hash) refusées ou non équivalentes, annotations
  multiples conservées (y compris projection RSN et aller-retour socle), entrées non-dict,
  NaN/Inf, UTF-8 invalides refusées.
- Panini hub : index reconstruit identique, requêtes triées/idempotentes sur ids valides,
  export/import fidèle (3 objets, annotations + provenance) sans mutation de l'index,
  dédup, entrées invalides refusées sans mutation (hash du socle et de l'index comparés).
- Contrats/boucle : 24 actions tirées par seed — `interpreter`→`qualifier`→`executer`
  sans qualification ne s'exécute jamais, permission manquante refusée, modification de
  proposition/jeton/acceptation refusée, audit et rejeu déterministes, entrées aléatoires
  et surfaces tronquées → refus nommés sans exception ; descripteurs/surfaces invalides
  refusés.
- Modèle : deux fits même seed identiques (poids/probas/prédictions), features du corpus
  sans label, refus `PORT_NON_ENTRAINE`/`HORS_DOMAINE`/`ENTRAINEMENT_INVALIDE`, JSON strict
  rejette NaN/Inf.

## Anomalies (3 faiblesses, aucune correction appliquée)

1. **A1 — `modele_interlingua.features_evenement` / `features_neutres` (moyenne)** :
   `features_evenement({"type":"refus","label":"classe-a"})` et un candidat
   `{"texte":"alpha","label":"classe-a","type":"refus"}` produisent des clés `label`,
   `classe`, `refus` ; `features_neutres({"label":"classe-a"})` fait de même. Le docstring
   « sans type/label » n'est pas garanti hors surface. **Reproduction** : voir
   `test_aucune_feature_ne_contient_le_label`. **Impact** : fuite potentielle de gold si un
   événement/corps porte un label ; le corpus jouet actuel n'en porte pas dans le premier
   événement. **Non couvert** : corpus externes et clés arbitraires non énumérées.
2. **A2 — `boucle_verification.BoucleVerification.executer` (faible)** : modifier après
   qualification `confiance`, `capacite` ou `permissions_fournies` est accepté sans refus ;
   l'exécution utilise les valeurs stockées par jeton, donc pas de contournement de
   permission observé. **Reproduction** : `qm=copy(q); qm['confiance']=0.0;
   b.executer(qm, ...)` → `ok=True`. **Non couvert** : collision de jeton, concurrence.
3. **A3 — `panini_hub._normalise_ajouts` (faible)** : un rôle `"   "` (espaces) est accepté
   et indexé, alors qu'interlingua refuse les textes blancs. **Non couvert** :
   normalisation Unicode des rôles.

## Limites et ce qui pourrait être faux

Fuzz borné et seedé (36 entrées boucle, ~20 mutations contrats, 24/36 actions), Socle en
mémoire + export temporaire (pas de multi-processus), domaine jouet 3 capacités/15 documents,
pas de mesure statistique du modèle. Les cas/refus sont comptés par les helpers de test, pas
par une instrumentation de couverture ; l'absence de contournement A2 repose sur l'inspection
ciblée du chemin `executer`, pas sur une preuve formelle. Les tests caractérisent A1–A3 et
devront être inversés en non-régression si les modules sont corrigés.
