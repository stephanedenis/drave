# Dossier de décisions humaines — point du 2026-12-17 17 h

> **Objet.** Les points qui attendent une **décision humaine** (ou une ressource que l'agent ne
> peut pas produire) ; pour chacun : la question exacte, la preuve disponible, les options et la
> recommandation de l'agent. Aucun de ces points ne bloque le travail autonome : ils sont
> consolidés ici et dans l'état. **Date** : 2026-12-17 · **Ligne** : J4, B13, Panini/L, R4.4, D.
>
> **JSON** : [`dossier-decisions-2026-12-17.json`](dossier-decisions-2026-12-17.json).

## 1. J4 — adjudication de l'or de rôles

- **Question** : valider ou arbitrer les **41 textes en désaccord** entre l'annotation de base
  (`reports/or-roles-base-v1.json`) et le second annotateur (`reports/or-roles-second.json`,
  **F1 moyen 0,7085** sur **46 textes**).
- **Preuve** : le tableau complet des désaccords est dans
  [`j4-roles-desaccords.csv`](j4-roles-desaccords.csv) (id, texte, F1, gold, prédiction) ;
  motifs dominants : possessif + relative (`or-f02`), destinataire/impératif (`or-f04`), négation
  (`or-f05`), phrases multi-propositions (`or-f06`), ponctuation/URL (`or-f12`), pluriels et
  énumérations (`or-f20`).
- **Options** : (a) adopter la seconde annotation comme or de travail et geler les 41 écarts
  comme « désaccords documentés » ; (b) arbitrer les 41 lignes une par une (environ 45 min de
  lecture) et publier un or v3 ; (c) conserver l'or de base et publier seulement l'accord 0,71.
- **Recommandation** : (b) en priorité sur les 10 cas de F1 ≤ 0,57, puis (a) pour le reste ;
  aucun blocage N/R n'en dépend avant le gold de pensée de B13.

## 2. B13 — gold de pensée (T15)

- **Question** : **l'absence est-elle annotable ?** et quel gold de pensée minimal
  (T15) sert de vérité au moteur de pensée ? Le gold v2 est à **20/46** selon la roadmap.
- **Preuve** : la porte B13 est à **183/183** (T132/T133 2/5 alignés) et le gold réel 432 donne
  acte 0,9954 ; le point ouvert est l'annotation de l'absence/des opérateurs, pas le code.
- **Options** : (a) publier un gold v3 minimal sur les 46 textes du gold v2 avec une colonne
  `absence` explicite (annotable / non annotable / hors sujet) ; (b) définir d'abord une règle
  d'annotation de l'absence (0/1/indéterminé) puis l'appliquer ; (c) laisser la question ouverte
  et garder le gold v2 comme borne.
- **Recommandation** : (a)+(b) en une passe : grille d'annotation `absence` (3 valeurs) et
  46 textes, mesure de l'accord ; aucun blocage pour N (le gold de pensée n'est pas requis par
  N1/N2/N3 actuels).

## 3. Panini / L — 26 signatures V14

- **Question** : côté Panini, **26 signatures V14** restent à déclarer/valider (et la signature
  V14 des 21 langues pour L).
- **Preuve** : les signatures et artefacts V14 existent dans `../Panini` (`research/data/`,
  `docs/rapports/PROPAGATION_V14_v0.4.0.md`) mais aucune source unique « 26 signatures »
  n'est présente dans Qtrinet ; le dépôt Panini a des modifications locales en cours.
- **Options** : (a) Stéphane déclare la liste canonique des 26 signatures dans Panini et la
  pointe depuis Qtrinet ; (b) l'agent produit un inventaire automatique des signatures
  présentes dans Panini pour validation humaine ; (c) reporter.
- **Recommandation** : (b) puis (a) ; ne pas modifier le dépôt Panini de Qtrinet sans arbitrage
  (déjà modifié par l'intégration D, voir § 5).

## 4. R4.4 — vérité humaine des scans

- **Question** : fournir une **vérité humaine** (transcription ou réponses aux questions) pour
  **10 pages de scans réels** (livre Verne 1/2) afin de mesurer la parité ; sans elle, le WER
  est mesuré (7,10 % sur Verne 1) mais la parité ne l'est pas.
- **Preuve** : `reports/rapport-r44-scans.md` § « Ce qui reste » : les scans simulés sont
  couverts, la validation réelle compare à la couche OCR d'Internet Archive (pas une vérité
  humaine) ; le fax reste à 21,9 % (dev) / 56,7 % (préservation).
- **Options** : (a) annoter 10 pages de scans réels (transcription ou 30 questions du banc) ;
  (b) accepter la limite nommée et clore R4.4 avec le WER seul ; (c) chercher une couche
  humaine existante dans Internet Archive.
- **Recommandation** : (a) si un humain peut y consacrer ~1 h ; sinon (b) est déjà l'état
  assumé du dépôt.

## 5. D — traductions DE intégrées ; Dracula FR bloqué ; Windows (session Coût)

- **Fait du 17/12** : les **3 traductions DE vérifiées** (Métamorphose, Orgueil, Frankenstein)
  sont **intégrées** dans `../Panini/data/gutenberg_multilingual_verified/` par
  [`../tools/integrer_traductions_de.py`](../tools/integrer_traductions_de.py), avec sauvegarde
  des anciens faux dans `work/livres_paralleles/backups/2026-12-17/`, mise à jour des
  métadonnées et vérification sha256 (fiche
  [`rapport-integration-traductions-de.md`](rapport-integration-traductions-de.md)).
  Le dépôt `../Panini` est laissé **modifié non committé** (3 fichiers + métadonnées).
- **Décision humaine** : valider/commiter ces changements dans Panini et confirmer l'édition
  PG-DE ; **Dracula FR** reste bloqué faute de source libre (le faux fichier reste en place) ;
  la session **Coût/Windows** attend une machine Windows (aucune action agent possible).
