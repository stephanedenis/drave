# Plan de session — 3e90c861-2b12-456d-9251-4f26ed24fa46

> **Mandat vivant.** Écris ce fichier **avant** `en-cours`, mets-le à jour à chaque cycle,
> et passe `État : en pause` (arrêt) ou `État : terminé` (retrait) quand elle s'arrête.

- **Session** : `3e90c861-2b12-456d-9251-4f26ed24fa46`
- **Rôle** : **modèle linguistique fr-RSN en logique floue pour CPU**
- **Périmètre** : modèle documentaire `fr → RSN` puis `RSN → fr`, couches universelles (structure, style) et couche linguistique française, logique floue, métrique d'aller-retour, contrôles, tests CPU.
- **Fichiers réservés** : `tools/fr_rsn.py`, `tools/tests/test_fr_rsn.py`, `reports/rapport-modele-fr-rsn.md`, `reports/fr-rsn*.json`, `docs/implantation/fr-rsn.md`, `docs/pilotage/roadmap-fr-rsn.md`, `work/fr-rsn/`, `journal/sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/`.
- **Heartbeat** : 2026-12-21 10:35 EST
- **Prochaine action** : implémenter `fr → RSN` (corps RSN v0 + annotation structure/style/linguistique) et `RSN → fr`, puis mesurer l'aller-retour sur documents complets avec ablations et contrôles.
- **État** : actif

## Mandat (2026-12-21)

Le modèle **fr-RSN** n'est pas un n-gramme : il analyse des **documents complets** vers une
RSN documentaire en logique floue, puis réalise `RSN → fr`. La métrique principale est
l'**aller-retour** (`fr → RSN → fr` comparé au document source) ; elle se double de la
fidélité de structure et de style (aspects **non propres au français**, réutilisables pour
d'autres langues) et de la couche linguistique française (POS, rôles, atomes V14 flous,
couverture/`inconnu`/Ł3). CPU seulement, déterministe, sans réseau.

## Architecture visée (v0)

1. **Couche structure (universelle)** : lignes, blocs, mise en page (espaces, retours, indentation),
   types de blocs flous (titre, paragraphe, vers, dialogue, liste, tableau, code, citation) par
   fonctions d'appartenance et opérateurs flous ; dérivation du type par maximum.
2. **Couche style (universelle)** : traits typographiques (apostrophe, guillemets, tiret) et
   degrés flous de style (vers, dialogue, technique, prose dense, exclamatif, interrogatif,
   narration) à partir de traits de mise en page, ponctuation et rythme ; mesures de séparation
   et contrôles.
3. **Couche linguistique française** : tokenisation et POS heuristiques existants
   (`bloc_linguistique`), mots de contenu, degrés V14 par le lexique consolidé
   (`calibration_v14`), agrégat annotation (`degres`, `confiance`, `inconnu`, `couverture`,
   `statut_l3`), atomes dominants et forme canonique des unités.
4. **Corps RSN v0 exact** : `atomes` (comptes), `ordre` (un symbole par unité, `·` sinon),
   `niveaux` (POS par unité), produit de premiers et hash SHA-256 via `rsn_codec.encoder`,
   validation `rsn_codec.verifier`.
5. **Réalisation `RSN → fr`** : rendu à partir des couches ; modes `complet`, `sans_style`,
   `sans_structure`, et `semantique` (sans formes lexicales, table de réalisation
   `(atome, POS) → forme` apprise sur un document d'entraînement hors banc).
6. **Banc** : documents français complets hétérogènes (juridique, roman/vers, théâtre, technique
   structuré) ; métriques : chrF, fidélité de structure, accord de style, identité RSN
   (sac/ordre/hash) après ré-analyse ; contrôles : copie source, sortie vide, blocs mélangés,
   motifs mélangés, style coupé, structure aplatie, table de réalisation entraînée sur un autre
   corpus ; CPU (ms, octets RSN/source, déterminisme).
7. **Portabilité** : la couche structure/style doit tourner sans pack français sur un document
   anglais (test + mesure) — preuve que les aspects universels ne sont pas français.

## Premiers pas

1. Prototype rapide de tokenisation/POS/POS alignement sur les 4 documents du banc ; vérifier
   que la structure et les traits de style se calculent sans le pack français.
2. Écrire `tools/fr_rsn.py` (analyse, réalisation, banc, CLI), `tools/tests/test_fr_rsn.py`.
3. Mesurer, ajuster les seuils flous **avant** de regarder le test s'il y a des décisions
   apprises (la table de réalisation est apprise sur un document séparé uniquement).
4. Fiche `reports/rapport-modele-fr-rsn.md`, JSON strict `reports/fr-rsn.json`,
   `docs/implantation/fr-rsn.md`, roadmap/en-cours/journal, revue docs, portes ciblées, commit.
