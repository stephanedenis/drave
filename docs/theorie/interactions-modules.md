# Les interactions, les formats et les actions — le système de modules sémantiques

> **Ce que ce document est.** La **théorie** du **programme I** : comment Drave passe des surfaces
> linguistiques aux **surfaces de présentation** (les formats), aux **opérations** (les actions) et
> à l'**interaction** (le protocole d'état), avec la **RSN** pour type neutre et un **socle
> sémantique modulable** — le lien avec **Panini-FS**, qui n'est pas un projet de compression. La
> charte est [`programme-i.md`](../pilotage/programme-i.md), le plan détaillé
> [`plan-interactions.md`](../pilotage/plan-interactions.md), les contrats
> [`backlog/index.md`](../pilotage/backlog/index.md). **Illustration :** aucune n'est nécessaire —
> les tables portent le contrat.

## 1. Le problème : la langue n'est qu'une surface parmi d'autres

Drave a résolu, pour la **langue**, ce que la vision demande pour **tout** : une **surface**
(texte, notation, diagramme, interface, requête) devient une **RSN** (un corps canonique et typé,
une annotation hors empreinte), et c'est sur la RSN seule que la pensée opère — deux écritures du
même sens donnent le même corps, donc la même décision
([`modele-natif.md`](modele-natif.md), [`jeux-symboliques.md`](jeux-symboliques.md)).

Trois familles restent hors de ce contrat :

1. **les formats de présentation** — Markdown, HTML, JSON, tableaux, diagrammes, console, UI :
   un même RSN doit se **rendre** en plusieurs formats et s'en **relire**, comme il se traduit
   entre langues ;
2. **l'interprétation des actions** — une demande de l'utilisateur (clic, commande, phrase) doit
   devenir une **action RSN** typée, avec préconditions, effets, permissions et refus, pas un
   appel de fonction ad hoc ;
3. **le protocole d'interaction** — tours, état, clarification, confirmation, interruption,
   annulation, historique et rejeu : l'équivalent d'une conversation, mais transport-agnostique
   (console, API, UI, autre agent).

Le principe d'extension est le même que pour les langues : **le format, l'action et le protocole
sont des paramètres de surface, la RSN est le type qui circule, les modules sont aux bords**.

## 2. Les six couches du système

| couche | ce qu'elle porte | contrat | format / support |
|---|---|---|---|
| **0. Socle sémantique** | objets neutres, dictionnaire versionné, patchs | **registre d'objets** : corps + annotation + provenance + réf. dictionnaire/SHA ; encodage flou, **décodage déterministe** | RSN canonique, JSON/binaire, git |
| **1. Surfaces de présentation** | lire et rendre un format | **`BlocFormat`** : `lire`, `rendre`, `détecte`, `capacités`, `miroir` | un codec par format (console, HTML, JSON, tableau, diagramme…) |
| **2. Actions** | interpréter et exécuter | **RSN-action** : verbe, cible, paramètres, **préconditions/effets**, permissions, confirmation, idempotence, annulation, refus, trace | codec d'action + registre de capacités + exécuteur |
| **3. Interaction** | tenir l'état et les tours | **protocole** : `état + événement → état/action` ; RSN plurielle, arbre d'états, arrêt explicite | session/store, transport-agnostique |
| **4. Modèle natif** | proposer, prédire, encoder | ports N1/N2/N3 par surface et par action ; A/B contre le classique à RSN égale | DRVM, RSN, DRVF |
| **5. Hôte Drave** | router, substituer, tracer, rejouer | manifeste de module : ports, schémas, régimes, permissions, coût, **domaine de validité `D`**, refus | bus, registre, portes |

Le théorème d'indifférence reste vrai à chaque couche : même signature + même contrat + même
trace ⇒ blocs **substituables**, quelle que soit la technologie. « Natif » est une qualité de
modèle (DRVM + flux), pas un langage ni un monolithe
([`modele-natif.md`](modele-natif.md) § 4, [`trois-mondes.md`](trois-mondes.md)).

## 3. Les contrats minimaux

### 3.1 `BlocFormat` — un format est une surface

| élément | contenu |
|---|---|
| **entrée** | une surface (chaîne, document, événement) et un format déclaré |
| **sortie** | une RSN ou des **candidats** ; l'inverse : RSN → surface |
| **invariants** | canonique, séparable, typée, réversible ; le format vit dans l'**annotation**, jamais dans le corps |
| **mesures** | **invariance** (même sens, formats différents → même empreinte et même décision), **miroir** (`c(d(c(s))) = c(s)`), **sondes** neutre + informatif |
| **refus** | format inconnu, entrée ambiguë, format non supporté : refus **nommé** |

Un format n'est **pas** un schéma de corps : le schéma du corps appartient à la **famille de
contenu** (prédications linguistiques, RSN-jeu, AST mathématique, atomes V14) ; le format est le
**chemin de surface** ([`jeux-symboliques.md`](jeux-symboliques.md) § « Les cinq niveaux »).

### 3.2 `RSN-action` — une action est une opération typée

| élément | contenu |
|---|---|
| **corps** | `{domaine, nature: "action", verbe, cible, parametres}` — typé, sans flottant |
| **contrat** | `préconditions`, `effets`, `permissions`, `confirmation`, `idempotence`, `annulation`, `budget`, `refus` |
| **trace** | qui a interprété la surface, quel capability a été choisi, ce qui a été vérifié, le coût |
| **règle** | une **proposition** d'action du neuronal n'est jamais une exécution : elle passe par la qualification floue, puis par la vérification classique des préconditions et permissions |

### 3.3 Protocole d'interaction

Un état est un **ensemble de candidats** (RSN plurielle), avec parent, profondeur, budget,
statut et empreinte ([`pensee-iterative.md`](pensee-iterative.md)). Le protocole ajoute : le tour,
la **clarification** quand l'ambiguïté dépasse le seuil, la **confirmation** pour une action à
effet, l'**interruption**, l'**annulation** (retour à un état parent) et le **rejeu** de la
séquence. Il ne dépend ni de la console, ni du web, ni du protocole de transport.

### 3.4 Manifeste de module

Chaque module (format, action, exécuteur, encodeur) déclare : identifiant, version, ports typés,
schémas, régime (`neuronal`, `flou`, `noyau`), permissions, coût, **domaine de validité `D`**,
codes de refus et dépendances. Le routeur choisit par **domaine** et par **fait** — c'est la
version « système de modules » de la Mixture-of-Experts de l'écosystème (D25).

## 4. Le lien avec Panini-FS : neutre, pas compressé

Panini-FS est la **compression à dictionnaire sémantique** de l'écosystème Panini : **noyau**
(les structures) + **NIPADA** (les contenus) + **patchs** déterministes ; le flou est dans
l'encodage, le **décodage est déterministe** à `(représentation, dictionnaire versionné, patchs)`
figés ([`ECOSYSTEME.md`](../../../Panini/ECOSYSTEME.md) § 1.3, D14–D17). Le lien avec le
programme I est direct, et il n'est **pas** un objectif de taux de compression :

- **la compression n'est pas le but** : « c'est la **conséquence** d'une couverture sémantique » ;
  le taux est un **instrument**, jamais un critère (I1–I5) ;
- **un patch est la trace d'un échec** de la reconstruction, pas une astuce : il nomme le contenu
  et l'écart ;
- **la boucle de versionnement** — contenus porteurs de patchs → détection → fonction candidate →
  `Dᵢ₊₁` → ré-encodage — est exactement la boucle par laquelle un **échec d'interaction, de format
  ou d'action** devient un **candidat module** ; un module ne monte que par le **fait** qui le
  justifie (D23) ;
- **le dictionnaire se versionne avec git** : une archive référence le **SHA** du dictionnaire qui
  la décode ; le public/privé suit celui du corpus (D17, D22) ;
- **l'état présent** : Panini-FS n'est pas un FS Rust/FUSE — son capital est un **moteur Python
  7 couches** et un **round-trip texte ↔ atomes** (POC E2) ; l'interface de virtualisation et le
  stockage atomique restent à construire, la réactivation est prévue **dans Drave** (D8), Drave
  étant l'hôte (D24). `nipada-public` publie le graphe et la spécification API, pas encore les
  fonctions (D10) ; OntoWave est une cible d'affichage (D9) ;
- **conséquence de plan** : le premier livrable n'est pas un système de fichiers, c'est une **API
  de registre d'objets neutres** — corps canonique, annotation, provenance, référence de
  dictionnaire et SHA, patchs stockés dans le contenu — avec les trois tests du codec
  (fidélité, déterminisme, traçabilité). FUSE et OntoWave ne viennent qu'après un besoin mesuré.

**Frontière de non-contamination** : Panini fournit les régimes et les critères ; Drave exécute et
mesure ; aucun critère n'est partagé, aucune mesure Drave ne devient un critère Panini, et une
forme Panini ne dépend pas d'une donnée Drave (D1–D4, D24).

## 5. « Sémantique pure » : une propriété mesurable, pas une métaphysique

La RSN est un **quotient** `S/~` relatif à une relation « dire la même chose » ; la neutralité est
**relative au corpus**, et les universaux nommés restent des **candidats** — l'universalité est une
propriété du **domaine**, pas du vocabulaire (D26). « Interagir en sémantique pure » se traduit
donc par sept obligations falsifiables :

1. le format, la langue, l'action et le style sont dans l'**annotation**, jamais dans le corps ;
2. même sens → même empreinte, quel que soit le format ;
3. deux surfaces équivalentes → même décision/action ; deux sens différents ne collisionnent pas ;
4. toute action a pré/postconditions, permissions, confirmation si effet, refus nommé, trace et
   rejeu ;
5. la neutralité est prouvée par des **sondes** (le format doit **échouer** ; la classe doit
   **réussir**) sur un corpus équilibré ;
6. un module ne sert que sur son **domaine de validité `D`**, déclaré et vérifié à l'exécution ;
7. l'**inconnu** est une information, jamais une certitude inventée.

## 6. Ce qui bloque, et ce qui lèverait chaque blocage

| bloquant | état au 16/12 | ce qui le lève |
|---|---|---|
| contrat de format | formats ad hoc (grilles de jeux, notation canonique, HTML écrit à la main) ; pas de `BlocFormat` | I01 : contrat, registre, six formats pilotes |
| contrat d'action | fonctions ad hoc (`coup`, `calculer`, `traduire`) | I02 : RSN-action, capacités, codecs ; I04 : exécuteur, permissions, effets |
| protocole d'interaction | pas de session ni de tour | I03 : état + événement → état/action |
| manifeste de module | pas de registre commun (ports, `D`, permissions, coût, refus) | I05 : manifeste et routage |
| socle sémantique | POC Panini-FS ; pas de FS ni de dictionnaire servi | I06 : registre/API, dictionnaire versionné, patchs ; I08 : promotion et versions |
| corpus et sondes | mesurés pour la langue et les jeux, pas pour « même sens, dix formats » | I07 : corpus parallèles, traces d'actions, sondes, gold |
| modèle natif | `drave-n0` 11,47 M ; N1 neural q28 1–3/61 hors gabarits ; N3 neural ~15 % contre 100 % symbolique | I09 : ports et A/B par surface/action, après les corpus |
| sécurité des effets | ni permissions, ni sandbox, ni audit | I04 : exécuteur à effets vérifiés, refus par défaut |
| « pureté » | neutralité relative, universaux candidats | opérationnaliser par les sept obligations ci-dessus |

> **Mise à jour 16/12** : I01–I08, I10 et I11 sont mesurés (voir les fiches `reports/rapport-i01`
> à `rapport-i11`) ; I09 est partiel (ports et A/B négatif ; DRVM réel en features top-5
> testé, A/B négatif ; tête hors DRVM, `torch` absent) ; I12 est partiel
> (réseau/jeton/quota/sessions/persistance mesurés ; FUSE/OntoWave différés).
>
> **Mise à jour 18/12** : **I01–I13 sont mesurés/clos** — I09 clos (17/12, négatif), I12 clos
> (17/12), I13 Interlingua mesuré (6 chantiers, vagues 1–10, 713 tests, porte `porte-interlingua`
> 128 tests ; voir [`rapport-interlingua-synthese.md`](../../reports/rapport-interlingua-synthese.md)).

## 7. Ce qui pourrait rendre cette théorie fausse

- **le format fuit dans le corps** : la sonde de format réussit, l'invariance tombe ;
- **le corps porte des flottants ou l'annotation entre dans l'empreinte** ;
- **l'action contourne le contrat** : une UI exécute avant vérification, les effets ne sont pas
  rejouables ;
- **le dictionnaire de Panini-FS devient une course au taux** : au-delà du seuil de patchs par
  contenu (Q15/Q25), la couverture est un leurre ;
- **le natif ne bat jamais le classique sur son domaine** : le système reste un orchestrateur
  classique, ce qui est un résultat honnête mais pas la cible ;
- **la « sémantique pure » efface l'annotation et la provenance** : elle devient un mensonge.

## Où lire la suite

- **La charte** : [`programme-i.md`](../pilotage/programme-i.md) — phases I0–I4, lois, risques.
- **Le plan détaillé** : [`plan-interactions.md`](../pilotage/plan-interactions.md) — vagues,
  fichiers, portes, parallélisation.
- **Les contrats** : [`backlog/index.md`](../pilotage/backlog/index.md) § programme I.
- **Les acquis** : [`modele-natif.md`](modele-natif.md) · [`rsn-interface.md`](rsn-interface.md) ·
  [`jeux-symboliques.md`](jeux-symboliques.md) · [`pensee-iterative.md`](pensee-iterative.md) ·
  [`trois-mondes.md`](trois-mondes.md).
- **L'écosystème** : [`ECOSYSTEME.md`](../../../Panini/ECOSYSTEME.md) — Panini, NIPADA, Panini-FS,
  l'hôte Drave.
