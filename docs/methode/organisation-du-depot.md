# Organisation du dépôt — quel dossier pour quoi

> Écrit le **2026-10-10 10:20 HAE** (EDT, UTC−4) ; **revu le 2026-10-28 09 h 15 HAE**. Ce document est la **règle** : il dit ce qui va
> dans `docs/`, dans `reports/` et dans `journal/`, comment nommer, et comment horodater. Il
> existe parce que les trois dossiers étaient utilisés **en désordre** : des suivis d'avancement
> et des résultats de campagne dans `docs/`, des rapports de dizaines d'expériences dans un seul
> fichier de 179 Ko, et des **dates dans le futur**.

---

## 0. Les points d'entrée (ce qu'on lit en arrivant)

| fichier | rôle | remarque |
|---|---|---|
| `README.md` | ce qu'est Drave, trois commandes, **où est quoi** | la vitrine, 333 lignes |
| `REPRISE.md` | la **check-list de démarrage** : quoi lire, quoi vérifier, les pièges, où écrire | revu le 27/10 |
| `docs/pilotage/en-cours.md` | l'**état courant** (synthèse, chantiers, questions) | la page vivante |
| `docs/pilotage/roadmap.md` | le **plan unique** : A, B, N, R, I (et S/L/D) et la prochaine action | la feuille de route |
| `docs/pilotage/backlog/index.md` | le **backlog** : une fiche par fonctionnalité (R et lignes ouvertes A/B/N) | le suivi des contrats |
| `docs/pilotage/references-non-regression.md` | les **repères chiffrés** (ce qui ne doit pas bouger) | repères + historique |
| `docs/README.md` | l'**inventaire** de `docs/` | la carte d'orientation |
| `docs/theorie/carte.md` | l'**index des sujets** (un lien par fichier) | la carte des blocs |
| `journal/AAAA-MM-JJ.md` | la **journée en cours**, par thème | — |

**Règle** : ces fichiers **renvoient**, ils ne recopient pas. Un détail mesuré va dans
`reports/`, un principe dans `docs/`, un fait daté dans `journal/`. Deux fichiers d'entrée de
709 et 1 828 lignes ont été allégés le 2026-10-10 pour cette raison (versions longues conservées
dans `journal/`, voir `journal/2026-10-10/reprise-historique.md`).

## 1. `docs/` — quatre familles et trois transversaux

**Ce qui y va** : quatre types de documents, chacun dans son dossier. Ne pas mélanger un plan avec une théorie,
ni une méthode avec un résultat.

| famille | contenu | exemples |
|---|---|---|
| **`docs/methode/`** | **comment on travaille** : mission, résultats, rangement, portes, contexte, miroir, Panini, ressources, illustrations, organisation | `mission.md`, `resultats.md`, `portes.md` |
| **`docs/pilotage/`** | **où l'on en est** : état courant, roadmap, backlog, manques, repères de non-régression, utilisation | `en-cours.md`, `roadmap.md`, `backlog/`, `manques.md` |
| **`docs/theorie/`** | **ce qui reste vrai** : vision, carte, histoire, protocole, universaux, modules, jeux, généalogie, synthèse, glossaire | `vision.md`, `glossaire.md`, `synthese/` |
| **`docs/implantation/`** | **comment c'est construit** : formats, convertisseur, contexte long, banc externe, NUMA, NVMe/AMD | `format-flux.md`, `format-clusters.md` |
| **`docs/produit/`** | ce qui **s'utilise** : quickstart, premier produit, exemples, CI | `demarrage.md`, `README.md`, `ci.md` |
| **`docs/schemas/`** | les **schémas partagés** (SVG, sources `.mmd`/`.puml`) | `format-flux.svg` |
| **`docs/archive/`** | les **plans, notes et études datés**, hors chargement | `plan-*.md`, `note-*.md` |

**Ce qui n'y va pas** : le récit d'une session, la liste des rounds, les résultats d'une
expérience. Un résultat mesuré est un `reports/`, un événement est un `journal/` ; `docs/` n'en
garde que la **conséquence** (« la capacité C6 est faite », avec le lien).

Nommage :

| préfixe | contenu | où |
|---|---|---|
| `plan-*.md`, `roadmap-*.md` (daté), `etat-*.md`, `note-*.md`, `*-pour-drave.md` | un **plan, une note ou un état daté** : ce qui n'est plus vrai quand les chiffres changent | `docs/archive/` — **hors du chargement par défaut** |
| (sans préfixe) | un **domaine vivant** : méthode, pilotage, théorie, implantation, produit | `docs/<famille>/` |

> **Exception unique** : `docs/pilotage/roadmap.md` est le **plan vivant** (A/B/N/R/I) ; il ne va pas dans
> `docs/archive/`. Dès qu'un plan est remplacé, il est archivé sous `roadmap-<sujet>-AAAA-MM-JJ.md`.

### 1bis. Un tableau qui ne rend pas est un tableau qui n'existe pas

Une **seule** ligne au mauvais nombre de cellules fait rendre **tout** le tableau comme du texte —
et comme le texte reste visible, personne ne le voit. Trois règles, vérifiées par
`tools/porte-tableaux.sh` (une des **portes**, tous les fichiers, ~1 s) :

1. l'en-tête, le séparateur et **chaque** ligne ont le **même nombre de cellules** ;
2. une barre de valeur absolue **dans un espace de code** s'écrit `∣` (U+2223) : `\` + `|` s'y affiche
   avec son antislash (mistune ne le déséchappe pas dans les backticks) ; **hors** tableau, une
   barre simple suffit ;
3. un tableau **triangulaire** (des lignes de plus en plus longues) ne rend pas : on élargit
   l'en-tête et on remplit les trous par `—`.

## 2. `reports/` — UNE EXPÉRIENCE PAR FICHIER

**Ce qui y va** : un fichier par expérience, avec **la question**, **le protocole**, **les
mesures**, **le verdict** (y compris négatif), et la **date réelle** du travail. Un rapport
négatif vaut un rapport positif : c'est ce qui empêche de refaire l'essai.

**Règle de taille** : si un fichier couvre plusieurs expériences, il devient un **dossier** —
`reports/<campagne>/` avec un **index** `reports/<campagne>.md` qui liste les fichiers et relie
chacun en une ligne (question → verdict). Le monolithe part en `reports/archive/`.

Nommage : `rapport-<sujet>.md` (une mesure), ou `reports/<campagne>/<NN>-<sujet>.md` (extrait
d'une campagne). Chaque fichier commence par un en-tête de quatre lignes :

```text
> Campagne : <nom> · expérience <NN>
> Question : ...
> Verdict : ... (une ligne, avec le chiffre)
> Date réelle : AAAA-MM-JJ HH:MM HAE (source : commit <hash>)
```

## 3. `journal/` — LES ÉVÉNEMENTS, DATÉS, PAR JOUR ET PAR THÈME

**Ce qui y va** : ce qui s'est passé, **quand**, avec des **liens** vers les autres fichiers.
Une journée de ce dépôt ne tient pas dans un fichier — elle touche le moteur, les protocoles,
les mesures, les portes et la documentation — donc **chaque jour est découpé par thème** :

| fichier | rôle |
|---|---|
| `journal/AAAA-MM-JJ/` | le **dossier du jour** : un dossier par jour, jamais un fichier `AAAA-MM-JJ*.md` à la racine |
| `journal/AAAA-MM-JJ/README.md` | l'**index du jour** : les thèmes, tous les commits, les sessions, le **récit écrit à la main** (bloc « notes », préservé) |
| `journal/AAAA-MM-JJ/<thème>.md` | les **commits du jour de ce thème**, les titres de tour de session qui s'y rattachent, les mesures touchées |
| `journal/AAAA-MM-JJ/<récit>.md` | une pièce longue écrite à la main (ex. le récit du sprint) |
| `journal/sessions/<id>/` | les rapports de session (automates, `tools/session_report.py`) ; chaque rapport renvoie à son jour et à `en-cours` |
| `journal/README.md` | l'index général : les journées (dossiers) et les sessions — **régénéré**, ne pas éditer |

Le jour est un **dossier** ; le thème est un **fichier** : `ls journal/2026-10-1*/attention.md`
suit un thème d'un jour à l'autre. Vérifier : `python3 tools/verifie_journal.py`.

**C'est automatisé** (`tools/journal_auto.py`, appelé par le `pre-commit`) : les commits du jour
viennent de **git** (heure d'auteur, en HAE), les sessions actives de `journal/README.md`, et les
**étapes du jour** — les lignes `⏵ …` que l'agent écrit dans le journal de session pour dire ce
qu'il fait, tour par tour — sont reprises dans le thème correspondant : c'est le détail riche,
classé, sans recopier la conversation. Titres de tour et liens vers les rapports complets
complètent chaque fichier. Les thèmes sont attribués par mots-clés du sujet et par
chemins touchés (liste dans le script : `tools/journal_auto.py --lister`). **Tout ce qui est
écrit à la main dans le bloc « notes » est conservé** d'une génération à l'autre — le reste est
régénéré, donc on n'écrit pas en dehors du bloc.

**Ce qui n'y va pas** : les résultats (un lien vers `reports/`), l'état consolidé (un lien vers
`docs/pilotage/en-cours.md`).

## 4. Le fuseau horaire — et l'erreur à ne pas refaire

**Règle** : tout horodatage est écrit en **heure locale de la machine**, notée **HAE** (heure
avancée de l'Est = `EDT`, `UTC−4`), au format `AAAA-MM-JJ HH:MM HAE`. La machine est en
`America/Montreal` sans `TZ` exporté ; `date` répond en EDT.

**L'erreur commise** : les documents de campagne portaient des estampilles **inventées** (« 10
octobre 18 h », « 11 octobre 6 h 45 », « 12 octobre 3 h ») — écrites en **avançant une horloge
supposée** au fil des rounds, jamais lues sur la machine. Résultat : des heures et des **jours
dans le futur**, et une chronologie qui n'existe pas. Ce n'est pas un décalage de fuseau (UTC
n'expliquerait que quatre heures) : c'est une **horloge fabriquée**.

**La source de vérité est git** : `git log --format='%ad %h %s' --date=format:'%m-%d %H:%M'`.
Le travail du sprint « cerveau » s'est fait du **2026-10-09 15 h 30** au **2026-10-10 10 h 13
HAE**, en 77 commits. Toute date d'un document doit pouvoir être **retrouvée dans git** ; sinon
elle s'écrit « date inconnue » — jamais une date plausible.

**Deuxième occurrence, le jour même (2026-10-10).** La règle ci-dessus a été écrite le matin et
**enfreinte l'après-midi** : des fiches ont porté 16:50, 17:55, 18:35, 19:00 alors que l'horloge
disait 15:54 — jusqu'à **3 h 06 d'avance**, parce que les heures étaient **estimées** au fil du
travail au lieu d'être lues. Corrigé en prenant l'heure du **commit** qui a écrit chaque document
(`git log --diff-filter=A --format=%ad`), et la leçon est précisée : **une estampille s'écrit
APRÈS un appel à `date`, ou se prend dans git** ; si l'heure n'est pas disponible, on écrit
« heure inconnue » — c'est toujours mieux qu'une heure plausible.

## 5. Ce que ça change pour la suite

À chaque round : (1) le fait et l'heure réelle dans le `journal/` du jour, avec liens ;
(2) la mesure dans un fichier `reports/` ; (3) la conséquence dans `docs/pilotage/en-cours.md` ;
(4) `date` — jamais une horloge supposée.
