# Audit I-9 — propriétés des modules Interlingua

**Périmètre** : `tools/interactions/` — `interlingua.py`, `corpus_interlingua.py`,
`contrats_modules.py`, `panini_hub.py`, `boucle_verification.py`, `modele_interlingua.py`.
**Dispositif** : `tools/tests/interactions/test_interlingua_proprietes.py` (propriétés +
fuzz déterministes, seed fixe, stdlib, sans réseau, aucun fichier existant modifié).

## Résultats

- `python3 -m unittest tools.tests.interactions.test_interlingua_proprietes -v` : **16 tests, OK**.
- **856 cas** mesurés, **541 refus** nommés, **0 échec/erreur**, **≈0,48 s**.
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

## Anomalies (A1–A3 corrigées, tests de non-régression)

1. **A1 — `modele_interlingua.features_evenement` / `features_neutres` (moyenne) — CORRIGÉE** :
   `_neutraliser_metadonnees` retire récursivement les clés `label`/`classe`/`type`
   (sauf type neutre `document`, requis par le corpus)/`gold`/cibles et leurs valeurs avant
   aplatissement ; `features_evenement` et `features_neutres` filtrent aussi les clés de
   features interdites. **Preuve** : `test_aucune_feature_ne_contient_le_label` vérifie que
   `{"type":"refus","label":"classe-a"}` → `{}`, que les candidats ne produisent ni
   `label`/`classe`/`refus`/`type` en gardant `alpha`, et que le corpus garde ses features
   utiles ; `test_modele_interlingua.py` passe (aucun accès label, mesures inchangées).
   **Reste limite** : clés arbitraires non listées ou gold écrit dans un champ texte libre.
2. **A2 — `boucle_verification.BoucleVerification.executer` (faible) — CORRIGÉE** :
   la qualification porte une `qualification_empreinte` scellée sur `confiance`, `capacite`,
   `permissions_fournies`, `permissions_requises`, `seuil_confiance`, `domaine`, `trace`,
   etc. ; `executer` recalcule l'empreinte et refuse `QUALIFICATION_INVALIDE` (ou
   `PROPOSITION_MODIFIEE` selon l'altération) toute modification après qualification.
   **Preuve** : `test_boucle_qualification_obligatoire_et_cycle` mute chacun de ces champs
   et obtient un refus nommé, sans contournement de permission.
   **Reste limite** : pas de test de concurrence ni d'accès direct au stockage interne.
3. **A3 — `panini_hub._normalise_ajouts` (faible) — CORRIGÉE** :
   rôle et valeur sont validés (non blancs après `strip()`, encodables UTF-8, y compris
   récursivement dans les valeurs) et refusés par `ANNOTATION_INVALIDE`.
   **Preuve** : `test_dedup_et_invalides_sans_mutation` (même classe Panini) vérifie les
   refus pour `"   "`, `"\t\n"`, `"\ud800"` et valeurs blanches, avec socle/index inchangés.
   **Reste limite** : pas de normalisation Unicode/normalisation de casse des rôles au-delà
   du strip (conserve le reste du comportement).

## Limites et ce qui pourrait être faux

Fuzz borné et seedé (36 entrées boucle, ~20 mutations contrats, 24/36 actions), Socle en
mémoire + export temporaire (pas de multi-processus), domaine jouet 3 capacités/15 documents,
pas de mesure statistique du modèle. Les cas/refus sont comptés par les helpers de test, pas
par une instrumentation de couverture ; l'absence de contournement A2 repose sur l'empreinte
de qualification et l'inspection ciblée du chemin `executer`, pas sur une preuve formelle.
Les tests A1–A3 sont désormais des tests de non-régression (les comportements fautifs sont
refusés/absents).
