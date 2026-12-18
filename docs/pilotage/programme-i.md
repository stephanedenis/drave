# Le programme I — les interactions, les formats et les actions

> **Charte de programme.** Ce document dit ce qu'est **I**, pourquoi il existe, ses phases I0–I5,
> ses lois, ses dépendances et sa prochaine action. **État au 2026-12-18 : I01–I13 mesurés/clos —
> I09 clos par le négatif (le classique reste) ; I12 clos (FUSE noyau, OntoWave-vue, comptes,
> mTLS/CRL, file, verrou) ; I13 Interlingua mesuré (6 chantiers, vagues 1–10, 713 tests, porte
> 128 tests).**
> La théorie est [`interactions-modules.md`](../theorie/interactions-modules.md), le plan détaillé
> [`plan-interactions.md`](plan-interactions.md), les contrats
> [`backlog/index.md`](backlog/index.md) § programme I, l'ordre dans
> [`roadmap.md`](roadmap.md). Cette page ne remplace ni la roadmap ni les fiches.
>
> **Ce que I n'est pas.** Ni un nouveau modèle monolithique, ni un projet de compression, ni un
> remplacement de A/B/N/R. C'est le **système de modules** qui étend la neutralité déjà acquise
> pour les **langues** aux **formats de présentation**, aux **actions** et à l'**interaction**.
> Drave reste l'hôte : les modules Panini (noyau, NIPADA, Panini-FS) s'exécutent **dans** Drave
> ([`ECOSYSTEME.md`](../../../Panini/ECOSYSTEME.md) D24).

## 1. Pourquoi le programme I

Drave interface déjà le symbolique et le neuronal par **la RSN** : un corps canonique, typé, sans
flottant, une annotation hors empreinte, deux identités exactes (sac et ordre), 12 refus. Ce
contrat a servi la langue (N1 surface, N2 RSN, N3 pensée), les jeux symboliques (surface → RSN-jeu
→ décision) et les trois régimes ([`trois-mondes.md`](../theorie/trois-mondes.md)).

Il manque trois extensions du même geste :

1. **les formats** : un même sens doit se **rendre** en console, HTML, JSON, tableau, diagramme,
   UI, et s'en **relire** — comme il se traduit entre langues. Aujourd'hui, chaque interface écrit
   son format à la main ;
2. **les actions** : une demande (commande, clic, phrase) doit devenir une **action RSN** typée
   avec préconditions, effets, permissions, confirmation, annulation, refus nommé et trace — pas
   un appel de fonction ad hoc ;
3. **l'interaction** : tours, état, clarification, confirmation, interruption, annulation,
   historique et rejeu, transport-agnostiques.

Le socle de représentation neutre modulable est le **même** que celui que Panini-FS nomme
« dictionnaire sémantique » : noyau + NIPADA + patchs, décodage déterministe, versionnement git —
**sans** que le taux de compression soit un critère. Un contenu se compresse quand le dictionnaire
sait l'exprimer ; sinon il reste en littéral. Un patch est la **trace d'un échec** de
reconstruction ; dans Drave, il devient un **candidat module** pour la version suivante.

## 2. Ce qui existe, ce qui manque

| acquis (à réutiliser) | manque (à construire) |
|---|---|
| **RSN** canonique + annotation + deux identités + 12 refus ([`format-rsn.md`](../implantation/format-rsn.md)) | contrat `BlocFormat` et registre des formats |
| **trois niveaux** N1/N2/N3 + modèle natif 3 niveaux (22/22) | RSN-action, registre de capacités, exécuteur |
| **interface RSN** à cinq verbes ([`rsn-interface.md`](../theorie/rsn-interface.md)) | protocole d'interaction (session, tours) |
| **codecs par jeu** + pensée exacte ([`jeux-symboliques.md`](../theorie/jeux-symboliques.md)) | manifeste de module, domaine `D`, routage |
| **bloc de langue** à quatre modes ([`contrat-bloc-langue.md`](../theorie/contrat-bloc-langue.md)) | socle sémantique : registre d'objets + dictionnaire versionné |
| **blocs structurels** : maths (R4.3), tableaux (R4.1), code (R4.2) | corpus multi-formats/actions et sondes |
| **moteur de pensée** B13 (183/183 portes ; gold de pensée T15 à définir) | modèle natif multi-surfaces (ports N1/N2/N3, A/B) |
| **Panini-FS** : moteur Python 7 couches, round-trip texte ↔ atomes (POC E2) | API de registre, FUSE/OntoWave (plus tard) |

Les bloquants détaillés et ce qui les lève sont dans
[`interactions-modules.md`](../theorie/interactions-modules.md) § 6.

## 3. Les phases

| phase | la question à laquelle elle répond | fiches | état |
|---|---|---|---|
| **I0 — les contrats** | un format, une action, une interaction et un module ont-ils un contrat typé, refusable et rejouable — sans modèle ? | I01 format · I02 action · I03 interaction · I05 manifeste/routage · I10 interfaces/parité | ✅ **clos (16/12)** : I01, I02, I03, I05, I10 mesurés |
| **I1 — les premiers modules** | trois cas d'usage réels (morpion, maths, traduction honnête) tiennent-ils de bout en bout en console, API et UI ? | I11 cas d'usage pilotes · I04 exécuteur · I07 corpus/sondes | ✅ **clos (16/12)** : I11, I04, I07 mesurés |
| **I2 — le socle Panini-FS** | un registre d'objets neutres, un dictionnaire versionné et la boucle patch → candidat → module fonctionnent-ils, avec fidélité, déterminisme et traçabilité ? | I06 socle neutre · I08 promotion/versions | ✅ **clos (16/12)** : I06 et I08 mesurés |
| **I3 — le natif multi-surfaces** | le modèle natif bat-il le classique **sur son domaine**, sur la même RSN, pour un format et une action donnés ? | I09 ports natifs et A/B | ✅ **clos (17/12, négatif écrit)** : `drave-n0` MLP numpy entraîné ; N1/N2 égalité 1,0, N3 0,1667 vs minimax 1,0 ; A/B DRVM réel négatif ; tête hors DRVM, `torch` absent |
| **I4 — les adaptateurs lourds** | FUSE, OntoWave, exposition réseau et multi-utilisateur — seulement si un usage mesuré les réclame | I12 adaptateurs lourds | ✅ **clos (17/12)** : FUSE noyau réel, OntoWave-vue, adaptateurs fichiers, comptes/admin, verrou sessions, file durable, mTLS/CRL, parcours intégral |
| **I5 — l'interlingua sémantique** | un sens neutre Panini-FS/RSN typé, N surfaces, N modules contractuels, vérification et corpus — sans compression comme finalité | I13 interlingua sémantique | ✅ **mesurée (17–18/12)** : 6 chantiers, vagues 1–10 livrées, 713 tests, porte `porte-interlingua` 128 tests ; limites nommées (gold humain T15/B13, ACME/HSM, A6.2 ÷10/30B, décodeur hybride non full neural, tête DRVM hors Rust) |

**Ordre arrêté** : I01 et I02 d'abord (parallèles, sans dépendance), puis I03 et I10 ; I05, I06,
I07 ensuite ; I08 ; I09 ; I12 en dernier.

## 4. Les cinq lois du programme

1. **Le format est une surface, pas un corps.** Format, langue, style et action vivent dans
   l'annotation ; le corps ne change pas avec eux.
2. **Une action n'est jamais une exécution directe.** Proposition (neuronal) → qualification
   (flou) → vérification (noyau/classique : préconditions, permissions) → exécution tracée.
3. **Le refus est un résultat.** Format inconnu, entrée ambiguë, action sans permission, formule
   hors sous-ensemble : refus nommé, jamais d'approximation silencieuse.
4. **Tout se rejoue.** Même entrée → même RSN → même décision/action ; trace et diff disent **où**
   une exécution diverge.
5. **La compression n'est pas le critère.** Couverture, fidélité, déterminisme et traçabilité le
   sont ; le taux est un instrument, jamais un objectif.

## 5. Dépendances, ressources et file

- **Acquis utilisés** : N1 (`drave-n0`), B11 (base typée), B5/B6 (jeux et logique), R4.1–R4.3
  (tableaux, code, maths), B13 (moteur de pensée, **gold de pensée T15 à définir**).
- **Extérieur** : Panini-FS (D8, Q9 : forme de chargement) ; la théorie Panini fournit les régimes,
  Drave exécute ; aucun code partagé aujourd'hui (D3).
- **Ressources** : **CPU seul**, bibliothèque standard, hors ligne par défaut, pas de dépendance
  nouvelle ; **aucun GPU** avant I09 ; **N5 reste gelé** ; **A5.4/FPGA n'est pas touché**.
- **File « jamais en attente »** : I01 et I02 sont libres et parallèles ; si I03 attend, on prend
  I10 ou I05 ; si un corpus manque, on écrit le contrat et la porte avant la mesure.

## 6. Risques et ce qui rendrait le programme faux

| risque | effet | parade |
|---|---|---|
| **la logique fuit dans l'UI** | la parité console/API casse, la neutralité devient décorative | test de parité CLI/API ; zéro logique côté client |
| **l'action contourne le contrat** | effets non rejouables, permissions absentes | exécuteur I04, refus par défaut, audit |
| **le format entre dans le corps** | sonde de format réussie, invariance perdue | sondes neutre + informatif, empreinte stable |
| **Panini-FS devient une course au taux** | dictionnaire de cas particuliers | patch = trace d'échec ; seuil de patchs (Q15/Q25) ; couverture > taux |
| **le natif n'apporte rien** | orchestrateur classique honnête | A/B sur la même RSN ; si le natif perd, on le dit et on garde le classique |
| **trop large d'un coup** | dispersion | vagues et portes : I0 d'abord, aucune implémentation avant les contrats |

## 7. Prochaine action

**I01–I13 sont clos/mesurés au 18/12** : I09 (négatif écrit, le classique reste), I12
(adaptateurs lourds : fichiers, FUSE noyau, OntoWave-vue, file durable, comptes, mTLS/CRL,
verrou sessions) et I13 Interlingua (vagues 1–10, 713 tests, porte 128 tests, gold de référence
non humain 1 014 items). Restent **optionnels et nommés** : une tête native **dans** DRVM
(B13/T15), ACME/certificats publics pour TLS, décodeur full neural. Le guide d'usage de la
console, de l'API et de l'UI est [`docs/produit/interactions.md`](../produit/interactions.md).

## Où lire la suite

- **La théorie** : [`interactions-modules.md`](../theorie/interactions-modules.md).
- **Le plan détaillé** : [`plan-interactions.md`](plan-interactions.md).
- **Les contrats** : [`backlog/index.md`](backlog/index.md) § programme I.
- **L'ordre** : [`roadmap.md`](roadmap.md) (index) et [`programme-i.md`](programme-i.md).
- **L'écosystème** : [`ECOSYSTEME.md`](../../../Panini/ECOSYSTEME.md).


## Suite — Interlingua sémantique et modules natifs (17/12)

Les 6 chantiers qui prolongent le Programme I (interlingua typé, contrats de modules, corpus/gold, modèle natif, Panini-FS hub, boucle de vérification) sont **mesurés** (vagues 1–10, 17–18/12) : plan [`interlingua-6-chantiers.md`](interlingua-6-chantiers.md), fiche [`backlog/I13-interlingua-semantique.md`](backlog/I13-interlingua-semantique.md), synthèse [`reports/rapport-interlingua-synthese.md`](../../reports/rapport-interlingua-synthese.md).
