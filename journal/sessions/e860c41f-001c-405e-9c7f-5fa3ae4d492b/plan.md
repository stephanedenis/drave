# Plan de session — programme I (formats, actions, interactions, socle sémantique)

> **Mandat demandé par l'humain le 2026-12-16** : « fais-en notre nouveau plan de travail à grande
> échelle et commence la planification détaillée pendant que l'autre session dsh continue. »
> La session 5bfd42e1 poursuit ses chantiers N/A/B/R ; cette session ouvre le **programme I** et
> en écrit la charte, le plan détaillé et les fiches de backlog.

- **Session** : `e860c41f-001c-405e-9c7f-5fa3ae4d492b`
- **Rôle** : **Programme I — les interactions** : formats, actions, protocole d'interaction, socle sémantique neutre (Panini-FS).
- **Périmètre** : `docs/theorie/interactions-modules.md`, `docs/pilotage/programme-i.md`, `docs/pilotage/plan-interactions.md`, `docs/pilotage/backlog/I*.md`, `docs/pilotage/backlog/index.md`, `docs/pilotage/backlog/dependances.md`, `tools/verifie_backlog.py`, `tools/carte_decisions.py`, `docs/schemas/backlog-dependances.svg`, `docs/schemas/chantiers-decision.svg`, `docs/README.md`, `docs/pilotage/README.md`, `docs/theorie/carte.md`, `docs/schemas/README.md`, `tools/session_report.py`.
- **Fichiers réservés** : `docs/theorie/interactions-modules.md`, `docs/pilotage/programme-i.md`, `docs/pilotage/plan-interactions.md`, `docs/pilotage/backlog/I*.md`, `docs/pilotage/backlog/index.md`, `docs/pilotage/backlog/dependances.md`, `tools/verifie_backlog.py`, `tools/carte_decisions.py`, `docs/schemas/backlog-dependances.svg`, `docs/schemas/chantiers-decision.svg`, `docs/README.md`, `docs/pilotage/README.md`, `docs/theorie/carte.md`, `docs/schemas/README.md`, `tools/session_report.py`.
- **Intégration ponctuelle** : `docs/pilotage/roadmap.md` et `docs/pilotage/en-cours.md` (passe courte, sans toucher les lignes de `5bfd42e1` ; le reste de ces fichiers reste à `5bfd42e1`).
- **Heartbeat** : 2026-12-16 10:21 EST
- **Prochaine action** : I03 interaction et I10 interfaces.
- **État** : actif

## Mandat et bornes

- **À faire** : formaliser le programme I à partir de l'architecture « systeme de modules sémantiques »
  (formats = surfaces, actions = opérations, RSN = type neutre, Panini-FS = socle neutre, pas compression) ;
  créer les 12 fiches I01–I12 ; les brancher dans le backlog et la roadmap ; mettre l'état à jour.
- **À ne pas faire** : modifier les territoires de la session `5bfd42e1` (`tools/rsn_blocs.py`,
  `tools/drvm_infere.py`, `tools/compose_sens.py`, `tools/porte-rsn.sh`, `docs/implantation/format-rsn.md`,
  `reports/rsn-blocs*`, `reports/README.md`, `journal/sessions/5bfd42e1-*`) ; lancer un run GPU ;
  toucher à N5 ou A5.4 ; écrire du code d'implémentation avant les contrats (vague 0).
- **Autres sessions** : `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` continue la journée N2/N4/N6.6f et FPGA.

## Livré dans cette passe (2026-12-16)

- **Théorie** : `docs/theorie/interactions-modules.md` (six couches, contrats, Panini-FS, sept obligations).
- **Charte** : `docs/pilotage/programme-i.md` (phases I0–I4, lois, dépendances, risques).
- **Plan détaillé** : `docs/pilotage/plan-interactions.md` (vagues, arborescence, portes, coexistence).
- **Backlog** : 12 fiches `I01–I12` + index + graphe régénéré (49 fiches, 65 arêtes dures, frontière 5).
- **Intégration** : `roadmap.md` (programme I), `en-cours.md` (session, compteurs), index de docs.
- **Outils** : `verifie_backlog.py` et `carte_decisions.py` acceptent `I` ; `session_report.py` nettoie le titre de table.
- **Prochaine action** : I01 `BlocFormat` + I02 `RSN-action` (contrats, schémas, portes).

## Fait le 2026-12-16 (matin)

- **I01 mesuré** (`porte-format` verte) : 3 formats (`console-texte`, `html`, `json-rsn`), miroir 72/72, invariance 24/24, sonde format 0,3333 (hasard), sonde classe 1,0, 6/6 refus ; `reports/rapport-i01-formats.md` + JSON.
- **I02 mesuré** (`porte-action` verte) : 3 capacités, 12 actions × 3 surfaces, 36/36, parité 12/12, idempotence 36/36, 8/8 refus ; `reports/rapport-i02-actions.md` + JSON.
- **Suite** : I03 interaction, I10 interfaces, I05 modules, I07 corpus, I11 cas d'usage.
