# Le plan détaillé du programme I — vagues, fichiers, portes

> **Ce que ce document est.** Le **plan d'exécution** du programme I : vagues de travail, fichiers
> et dossiers à créer, portes d'acceptation, contrôles négatifs, parallélisation et
> **coexistence** avec la session `5bfd42e1`. **État au 2026-12-18 : planification détaillée v3 (I09 et I12 clos le 17/12 ; I13 Interlingua mesuré les 17–18/12 — voir [`programme-i.md`](programme-i.md) et [`interlingua-6-chantiers.md`](interlingua-6-chantiers.md)).**
> La théorie est [`interactions-modules.md`](../theorie/interactions-modules.md), la charte
> [`programme-i.md`](programme-i.md), les contrats [`backlog/index.md`](backlog/index.md).
> **Ne pas charger par défaut** : on charge la fiche de la vague en cours.

## 1. Principes d'exécution

1. **Contrats d'abord** : aucune implémentation avant le contrat, le schéma et la porte (vague 0).
2. **Classique d'abord, natif ensuite** : I1–I2 sont classiques, déterministes, hors ligne ; le
   natif (I09) ne vient qu'avec un corpus et un A/B sur la même RSN.
3. **Zéro dépendance** : bibliothèque standard Python, pas de framework web, pas de clé, pas de
   réseau par défaut ; sympy reste un oracle de test, jamais une dépendance d'exécution.
4. **Un seul noyau, trois interfaces** : console, API HTTP et UI appellent le **même routeur de
   commandes** ; aucune règle, aucun calcul, aucune traduction dans le client.
5. **Refus nommés** : console → code 0/3/4/5/1 ; HTTP → 200/400/413/422/503/500 ; JSON
   `{statut, refus:{code, message}}` avec `schema` et `version`.
6. **Déterminisme et rejeu** : JSON canonique, graines et budgets dans la requête, pas
   d'horodatage dans `resultat`, trace optionnelle (`trace: true`), empreinte SHA-256.
7. **Panini-FS = couverture, pas taux** : fidélité (`décodage == original`), déterminisme, traçabilité
   des patchs ; le taux est un instrument, jamais un critère (I1–I5 de l'écosystème).

## 2. Arborescence cible (proposée, non créée en v0)

| chemin | rôle | fiche |
|---|---|---|
| `tools/interactions/formats.*` | `BlocFormat`, registre, formats pilotes (console, HTML, JSON, tableau) | I01 |
| `tools/interactions/actions.*` | RSN-action, registre de capacités, codecs d'action | I02 |
| `tools/interactions/interaction.*` | protocole d'état/tour, clarification, confirmation, annulation | I03 |
| `tools/interactions/executeur.*` | exécution, permissions, sandbox, effets vérifiés, audit, undo | I04 |
| `tools/interactions/modules.*` | manifeste de module, domaine `D`, routage, substitution | I05 |
| `tools/interactions/socle.*` | registre d'objets neutres, dictionnaire versionné, patchs | I06 |
| `tools/interactions/corpus_interactions.*` | corpus parallèles, traces d'actions, sondes | I07 |
| `tools/interactions/promotion.*` | faits, versions, patch → candidat → module | I08 |
| `tools/interactions/natif_multisurface.*` | ports natifs par surface/action, A/B | I09 |
| `tools/cas_usage/` | façades `morpion.py`, `maths.py`, `traduction.py` | I11 |
| `tools/interfaces/*.py`, `vues/` | routeur unique, CLI/REPL, HTTP + UI | I10 |
| `tools/schemas/` | schémas versionnés : requête/réponse, format, action, interaction, module | I01–I05 |
| `tools/tests/interactions/` | tests de conformité, refus, parité, rejeu | toutes |

Les modules métier existants ne bougent pas (`tools/jeux/`, `tools/bloc_maths.py`,
`tools/bloc_linguistique.py`, `tools/rsn_interface.py`, `tools/modele_natif_3niveaux.py`) :
les façades les appellent, elles ne les réécrivent pas.

## 3. Vagues et ordre

| vague | fiches | livrable | critère de sortie | parallélisable |
|---|---|---|---|---|
| **V0 — contrats** | **I01**, **I02** | contrats, schémas v1, tests de conformité, portes | `porte-format` et `porte-action` vertes : deux implémentations du même contrat passent le même test ; refus nommés | **oui**, I01 et I02 en parallèle |
| **V0bis — interaction et interfaces** | **I03**, **I10**, **I05** | protocole `état + événement → état/action`, routeur unique, console/HTTP/UI minimal, manifeste de module | parité CLI/API (même empreinte, même décision) ; paire refusée des deux côtés ; manifeste refuse un module inconnu | I03 après I02 ; I10 après I01–I03 ; I05 en parallèle après I01/I02 |
| **V1 — tranches verticales** | **I11**, **I04**, **I07** | morpion + maths + traduction honnête en console/API/UI ; exécuteur à permissions ; corpus et sondes | `porte-interfaces` verte ; cas d'usage de bout en bout ; actions sans permission refusées ; sondes d'invariance | I11 après I10 ; I04 après I03 ; I07 après I01/I02 |
| **V2 — socle Panini-FS** | **I06**, **I08** | API de registre d'objets neutres, dictionnaire versionné, patchs ; promotion par fait et git | fidélité, déterminisme, traçabilité ; patch → candidat → version ; refus d'un objet inconnu | I06 après I05 ; I08 après I06 et I07 |
| **V3 — natif multi-surfaces** | **I09** | ports N1/N2/N3 par format/action, A/B classique vs neural | ✅ clos 17/12 : négatif écrit (`drave-n0` MLP numpy entraîné ; N1/N2 égalité, N3 0,1667 vs minimax 1,0) | — (tête DRVM bloquée par `torch`/B13-T15) |
| **V4 — adaptateurs lourds** | **I12** | FUSE, OntoWave, exposition réseau, multi-utilisateur | ✅ clos 17/12 : FUSE noyau, OntoWave-vue, fichiers, file durable, comptes, verrou sessions, mTLS/CRL, parcours intégral | — (limites nommées) |

**File « jamais en attente »** : V0 a toujours I01 ou I02 libre ; si I02 est bloqué par un choix
de schéma, on avance I01 et I10 ; si un corpus manque en V1, on écrit la porte et le gold avant la
mesure. Aucune vague ne dépend de A5.4, de N5 ou d'une clé API.

## 4. Ce que chaque vague livre, fichier par fichier

### V0 — I01 `BlocFormat`

- **Contrat** : `lire(surface, format) → RSN | candidats`, `rendre(RSN, format) → surface`,
  `détecte(surface) → confiance`, `capacités()`, `miroir(surface) → {corps_avant, corps_après}`.
- **Schéma** : `tools/schemas/drave-format-*.json` ; registre `formats.json` (id, version,
  capacités, refus, domaine).
- **Formats pilotes** : `console-texte`, `html`, `json-rsn` (un même RSN rendu dans les trois).
- **Porte** : deux surfaces équivalentes dans deux formats → même empreinte ; format inconnu →
  refus `FORMAT_INCONNU` ; format dans l'annotation uniquement.
- **Contrôle négatif** : une surface dont le format est injecté dans le corps doit faire échouer
  la sonde de format ; un format qui mélange deux sens doit échouer en collision.

### V0 — I02 `RSN-action`

- **Contrat** : corps `{domaine, nature:"action", verbe, cible, parametres}` typé sans flottant ;
  enveloppe `préconditions`, `effets`, `permissions`, `confirmation`, `idempotence`, `annulation`,
  `budget`, `refus`, `trace`.
- **Schéma** : `tools/schemas/drave-action-*.json` ; registre de capacités `capacites.json`.
- **Codecs pilotes** : commande console, requête HTTP, événement UI → RSN-action.
- **Porte** : `assert` idempotent sur l'action ; action sans capacité → refus ; précondition
  fausse → refus ; même action en console et en HTTP → même empreinte.
- **Contrôle négatif** : une action sans préconditions ne peut pas être marquée `prête` ; une
  proposition neuronale ne s'exécute jamais sans qualification ni vérification.

### V0bis — I03 interaction, I10 interfaces, I05 modules

- **I03** : `État` (RSN plurielle) + `Événement` → `État'` ou `ActionRSN` ou `Refus` ; tours,
  clarification, confirmation, interruption, annulation, historique, rejeu. Porte : deux surfaces
  de requête équivalentes → même événement → même action ; sortie `settled` toujours justifiée.
- **I10** : `tools/interfaces/commandes.*` (routeur unique) ; `console.py` (sous-commandes et
  `drave shell`) ; `serveur.py` (`ThreadingHTTPServer`, `127.0.0.1` par défaut, `Host`/`Origin`,
  taille bornée, `no-store`) ; `vues/` HTML+JS vanilla sans CDN. Porte : **parité console/API**
  (même requête → même réponse canonique, hors `cout`), refus 3↔422, 4↔503, 5↔400, 413.
- **I05** : manifeste `module.json` (id, version, ports, schémas, régime, permissions, coût,
  domaine `D`, codes de refus, dépendances) ; routeur par domaine/format/action ; substitution.
  Porte : un module inconnu est **refusé** (pas ignoré) ; un module hors de `D` est refusé.

### V1 — I11 cas d'usage, I04 exécuteur, I07 corpus

- **I11** : `morpion` (codecs/règles/minimax existants), `maths` (`bloc_maths` : calculer,
  dériver, résoudre, refus nommés), `traduction` (contrat `BlocTraduction` : mode `professeur-api`
  opt-in et mode `natif-rsn` en refus nommé tant que le décodeur est sous le plancher chrF).
  Console + API + UI ; panneau RSN/trace ; morpion sans session serveur (état RSN porté par le
  client et revalidé) ; maths sans `eval`, bornes de taille ; aucune clé côté client.
- **I04** : exécuteur typé : préconditions, permissions, confirmation, idempotence, sandbox,
  effets vérifiés, audit, annulation ; refus par défaut. Porte : action sans permission refusée ;
  effet non vérifiable refusé ; deux exécutions même trace.
- **I07** : corpus parallèles multi-formats (même objet neutre en 3+ formats), traces d'actions
  avec pré/postconditions, gold d'interaction, sondes neutralité/informativité **par format**,
  contrôles négatifs (format aléatoire, étiquettes mélangées). Cible et seuils **pré-enregistrés**
  dans la fiche avant la mesure.

### V2 — I06 socle neutre, I08 promotion

- **I06** : `tools/interactions/socle.*` — registre d'objets neutres (corps + annotation +
  provenance + référence de dictionnaire + SHA), dictionnaire versionné (`noyau`, `NIPADA`,
  `patchs`), encodage flou, **décodage déterministe**, patchs stockés dans le contenu, git comme
  versionnement, public/privé. **Pas de FUSE, pas de KPI de compression.** Porte : fidélité,
  déterminisme, traçabilité ; objet ou dictionnaire inconnu refusé ; un patch nomme son échec.
- **I08** : faits et domaines `D` ; la boucle patch → détection → candidat → fonction → `Dᵢ₊₁` →
  ré-encodage ; promotion d'un module par le **fait** qui le justifie (D23) ; versionnement par
  commit SHA ; extension conservatrice. Porte : un candidat sans fait mesuré reste candidat ;
  ré-encodage vérifié avant retrait de l'ancienne version.

### V3 — I09 natif multi-surfaces

- Ports N1 par surface, N2 plongement RSN (fitté sur le corps seul), N3 politiques d'action ;
  corpora et sonde d'ordre ; A/B classique vs neuronal sur la **même RSN** ; routage par `D`.
- Porte : le natif bat le classique sur son domaine ou le négatif est écrit ; la sonde d'ordre
  sépare le contenu de l'ordre ; aucun résultat sans contrôle négatif. **N5 reste gelé** jusqu'au
  verdict de R11 ; pas d'entraînement lourd avant I07/I08.

### V4 — I12 adaptateurs lourds

- FUSE, OntoWave, exposition réseau, multi-utilisateur (jeton, quotas, TLS par proxy), file
  d'exécution. Seulement après un usage réel mesuré ; le noyau et les schémas ne changent pas.

## 5. Portes à créer (et ce qu'elles vérifient)

| porte | fiche | contrôle principal | contrôle négatif |
|---|---|---|---|
| `porte-format.sh` | I01 | deux formats → même empreinte/décision ; miroir | format injecté dans le corps → sonde échoue |
| `porte-action.sh` | I02 | schéma, préconditions, refus nommés, idempotence | action sans capacité/précondition refusée |
| `porte-interaction.sh` | I03 | même événement → même action/refus ; arrêt justifié | ambiguïté sans clarification refusée |
| `porte-interfaces.sh` | I10, I11 | **parité CLI/API** (même RSN, empreinte, décision) ; 3↔422, 4↔503, 5↔400, 413 | logique dans l'UI → test de parité échoue |
| `porte-modules.sh` | I05 | manifeste, domaine `D`, routage, substitution | module inconnu ou hors `D` refusé |
| `porte-executeur.sh` | I04 | permissions, effets vérifiés, audit, undo | action sans permission refusée |
| `porte-corpus-interactions.sh` | I07 | corpus, sondes neutralité/informativité, invariance | étiquettes mélangées → chute au hasard |
| `porte-socle.sh` | I06 | fidélité, déterminisme, traçabilité des patchs | objet/dictionnaire inconnu refusé |
| `porte-promotion.sh` | I08 | patch → candidat → version ; ré-encodage vérifié | candidat sans fait reste candidat |
| `porte-natif-multisurface.sh` | I09 | A/B natif vs classique par domaine | sonde d'ordre aléatoire → échec |

Chaque porte est **légère** (stdlib, sans réseau, sans GPU) sauf I09 ; elles rejoignent
`tools/porte-*.sh` et la passe complète.

## 6. Parallélisation et coexistence avec l'autre session

- **V0** : I01 et I02 en parallèle (deux fiches, fichiers disjoints, deux sous-agents possibles).
  I03 après I02 ; I10 après I01–I03 ; I05 après I01–I02.
- **V1** : I11 (une fois I10), I04 (après I03), I07 (après I01–I02) en parallèle.
- **Un écrivain par fichier** : cette session réserve les fichiers du programme I ; la session
  `5bfd42e1` garde ses fichiers (`tools/rsn_blocs.py`, `docs/implantation/format-rsn.md`,
  `reports/rsn-blocs*`, etc.). Aucun fichier de code n'est partagé avant la vague 0.
- **État** : `roadmap.md` et `en-cours.md` sont écrits par une seule session à la fois ; cette
  session a fait une passe courte d'intégration du programme I et rend la main à `5bfd42e1` pour
  ses lignes N/A/B/R.
- **Aucun GPU, aucun réseau** pour I0–I2 ; I09 seulement après mesure et décision.

## 7. Questions humaines (non bloquantes)

- **Nom du programme `I`** : « interactions » — à confirmer ; le changement d'identifiant se fait
  avant la première fiche mesurée.
- **Gold de pensée (T15)** : le définir pour I09 (politiques d'action) ; d'ici là, I09 reste
  `spécifiée`.
- **Panini-FS (Q9)** : forme du chargement dans Drave (module, CLI, service) — la vague V2 écrit
  d'abord le contrat d'API ; le branchement FUSE attend.
- **public/privé du dictionnaire** (Q19) : règle de séparation à poser en I06.
- **Traduction v0** : `professeur-api` opt-in seulement (clé côté serveur, cache par SHA-256,
  coût publié) ; le mode `natif-rsn` reste un refus nommé tant que le décodeur est sous le plancher.

## 8. Definition of done

Un item du programme I est **fini** quand : contrat écrit, schéma versionné, implémentation
minimale, porte verte, contrôle négatif écrit, fiche de résultat dans `reports/`, ligne de
roadmap/état, commit explicite. Un contrat sans porte ni contrôle négatif reste une **idée**
([`_modele.md`](backlog/_modele.md)).


## 9. Exécution au 16/12/2026

| vague | fiches | état | résultat |
|---|---|---|---|
| V0 | I01, I02, I03, I05, I10 | ✅ mesurées | formats 144/144 miroir, 24/24 invariance, sonde 0,1667 ; 12 actions, parité 12/12, 8/8 refus ; 36 demandes, 12 confirmations, invariance 12/12 ; 9 modules, routage 9/9, substitution 18/18 ; parité console/API 12/12, refus 4/4, sécurité 15/15 |
| V1 | I11, I04, I07 | ✅ mesurées | morpion 12/12 sans perte, maths 6/6 + refus 4/4, traduction honnête, parité 3/3 ; 10/10 exécutions, effets/idempotence 10/10, annulations 4/4, refus 7/7 ; invariance 12/12, sonde format 0,1667 (fuite 1,0), classe 1,0 (mélangée 0,0), actions 36/36 ; robustesse 72 surfaces ×5 = 360, sonde 0,1667 |
| V2 | I06, I08 | ✅ mesurées | dictionnaire `socle-v1`, fidélité/déterminisme/traçabilité 10/10, 2 candidats, refus 7/7 ; `dragon` 3 contenus promu, patchs 4→1, ré-encodage 6/6 fidèle, extension conservatrice, refus 8/8 |
| V3 | I09 | ✅ **clos (17/12, négatif)** | ports N1/N2/N3 + domaine `D` + A/B : `drave-n0` MLP numpy entraîné (split 8/2/2), N1 1,0=1,0, N2 1,0=1,0, N3 1,0 vs 0,1667, φ 12/12, refus 5/5, contrôles négatifs ; **A2** DRVM réel négatif (0,3333/0,5/0,5) ; tête hors DRVM (`torch` absent) |
| V4 | I12 | ✅ **clos (17/12)** | réseau/sessions/persistance + comptes/admin (14 tests), verrou sessions (3 processus, pertes 0), adaptateurs fichiers/OntoWave (10/10, 24 tests), **FUSE noyau réel** (4 objets/16 fichiers, 5 tests), file durable (40 threads+30 processus, 4 tests), mTLS/CRL (5 tests), parcours intégral (1 test) |

**Où lire** : les fiches de résultat sont dans [`reports/`](../../reports/) (`rapport-i01` à
`rapport-i11`) ; l'état vivant est dans [`en-cours.md`](../pilotage/en-cours.md). La prochaine
action réelle est **clôturée** : I09 et I12 sont clos au 17/12 (voir synthèse de la journée et
fiches I09/I12) ; restent optionnels la tête native dans DRVM (`torch`/B13-T15) et ACME.

**A3 (16/12)** : robustesse I07 sur 60 documents, 3 classes, 5 folds — sonde format 0,2 partout, fuite 1,0, classe 1,0, mélangée 0,0, invariance 60/60, 0 collision ; seuils pré-enregistrés ; fiche [`rapport-i07-robustesse.md`](../../reports/rapport-i07-robustesse.md).

**A4 (16/12)** : parité étendue console/API **27/27** commandes (sur 34 ; 7 `session.*` exclues, mesurées I12), refus/dépendances **9/9** (400 usage / 422 métier / 503 dépendance), sécurité 15/15 ; fiche [`rapport-i10b-parite-etendue.md`](../../reports/rapport-i10b-parite-etendue.md).

**A6 (16/12)** : 4ᵉ format `markdown` historique (voir A17 pour le 5ᵉ : `xml`) ; nombres historiques A6 : I01 120/120, sonde 0,2 ; I05 8 modules, 8/8, 13/13 ; I07 60 surfaces, robustesse 300 ; I09 φ 12/12 sur 5 formats. **État final 16/12** : 6 formats 144/144, sonde 0,1667 ; 9 modules, 9/9 et 18/18 ; 72 surfaces, robustesse 360 ; 36 clés de schémas ; 494 tests, 13/13 portes I, 21 bugs réels.

**Vague 3 (16/12)** : A65 allowlist hôtes (`--hotes`/`DRAVE_HOTES`, 10 tests) ; A85 persistance sessions TTL/ids/corruption (3 tests) ; A62 CSV (6 formats/9 modules) ; A39 audit sécurité (13/13) ; A61 catalogue interfaces (6/9/3/34/33) ; A74 test comparateur DRVM ; A78 exemple XML guide ; A40 propriétés promotion (20 corpus, 60 promotions, 5 tests) ; A42 contrats API HTTP (9 tests, 44 requêtes) ; A54 erreurs DRVM (4 tests, cache/timeout) ; A56 `--min-contenus` console typée. **Vague 2 suite (16/12)** : A17 format XML (5 formats, 8 modules, 120/120, 0,2) ; A35 exemples du guide (9 tests) ; A44 shell console (6 tests), A46 schémas annotation v1/v2, A48 exemples guide ; A36 persistance CLI inter-processus (`DRAVE_SOCLE`/`DRAVE_SESSIONS`, 2 tests) ; A29 concurrence HTTP (200/200, 40 sessions, 40/40 refus) ; A30 fuzz adversarial (300 surfaces, 100 actions, 20 séquences) + correctif `ValueError` entiers >4300 chiffres ; A31 invariants registres (19 tests, 0,021 s, 0 anomalie) ; A32 UI exemples/sécurité (3 tests, 0,556 s) ; **A20a** propriétés formats (320 cas, 7 tests, 0,28 s) ; A20b propriétés actions/socle/interaction (11 tests, 0,062 s) ; A24 schémas des 34 commandes (33/34 en ok + 6 refus, 4 tests) ; A26 diagnostic 14/14 (3 tests). **Vague 2 (16/12)** : A62 format CSV (6ᵉ format, 9 modules) ; A17 format XML (5ᵉ format, 8 modules) ; A13 console typée (executeur/socle/promotion/session, 5 tests de parité), A14 persistance socle durcie (flock/fsync/0600/dédup, 2 processus 32 ids), A15 validateur JSON Schema (`validation.py`), A16 UI étendue (exemples/statut/jeton), A18 3 modèles DRVM négatifs (N1 0,3333/0,1667/0,3333), A19 performance (p50 0,005–0,490 ms, HTTP 1,15/1,39 ms), A23 intégration bout-en-bout + correctif détection HTML par préfixe.

**Vague 6 (16/12)** : A116 exemples UI HTTP (9 exemples, 5 tests) ; A118/A123 socle+promotion HTTP + dictionnaire actif persisté (DEJA_PRESENT/VERSION_DICTIONNAIRE) ; A122 console `diagnostic` ;  A109 concurrence sessions (6 tests, 80 sessions, 32 événements, 8 exécutions) ;  A113 intégration CLI 6 formats (33 appels, 4 tests) ; A110 serveur (file 128, Origin https, 7 tests) ; **Vague 5 (16/12)** : A91 détection console par première ligne `TITRE: ` → CSV prioritaire sur champ quoté ; A94 chaînes de promotions D0→D3 (14 textes, 4 versions, patchs 16→11→6→1, D0..D3 décodent, 3 tests) ; A92 fuzz HTTP (80 requêtes, aucun 500, 3 tests).

**Vague 26 (16/12)** : A294/A298 fuzz socle diff/lire 150 appels + 2 bugs corrigés (surrogates) ;  A291/A297 fuzz événements sessions + 3 bugs corrigés ; A295 fuzz routeur seed 2 300 requêtes ; A294/A296 en cours ;  A285/A286 HTTP brut 21 requêtes + fermeture client sans traceback (4 tests) ;  A282/A283 fuzz `formats.rendre` 900 appels + 2 bugs corrigés (surrogates, contrôle XML) ; A285 HTTP brut en cours ;  A278/A280 fuzz exécuteur 200 combinaisons + correctifs (33 exceptions) ; A279/A280 fuzz socle/promotion 200 appels + correctifs (décodage, surrogates, seuil) ;  A275 fuzz interaction 300 séquences/3587 transitions (3 tests) ; A276/A277 fuzz modules 200 combinaisons + 2 bugs corrigés (substituer, clés mixtes) ;  A272 charge TLS multi-rôles 120 requêtes (1 test, 0×500) ; A273 sessions concurrence + redémarrage (1 test) ; A275/A276 en cours ;  A263 12 actions executeur (9 tests, 10 ok/2 refus maths) ; A269 fuzz détection formats 400 chaînes ; A270/A271 fuzz actions 300 surfaces + 2 bugs corrigés (shlex, surrogates) ;  A252 limites corps HTTP (6 tests) ; A254 propriétés 6 formats 360 cas (6 tests) ; A259 charge mixte 200 requêtes (5 tests, 0×500) ;  A248/A251 enveloppes API + schémas drave.info/drave.dictionnaire (5 tests, 36 clés) ;  A227r fuzz HTTP 82 requêtes (1 test) ; A247/A250 cibles/référence git + validation (6 tests) ; A248 en cours ;  A242 métadonnées schémas (8 tests) ; A249 paquet tools.jeux/lexique ; A247/A248 en cours ; **Vague 18 (16/12)** : A225 CLI serveur TLS+rôles (5 tests) ; A226 TTL/quota HTTP (5 tests) ; A241 santé JSON rapports (1583 fichiers, 3 NaN hérités) ; A242/A227 en cours ; **Vague 17 (16/12)** : A222/A228 fuzz validateur 9 900 appels + 3 bugs corrigés (bool/int, entiers géants, schéma non hachable) ; A223 serveur CLI bout en bout (5 tests) ; A225–A227 en cours ; **Vague 15/16 (16/12)** : A206 artefacts/verrous 0600 (6 tests) ; A207 shell typé étendu (5 tests) ; A221 API sidecar corrompu (3 tests) ; A224 socle mémoire partagé par processus ; A222/A223 en cours ; **Vague 13/14 (16/12)** : A201 parcours complet TLS/rôles/6 formats/promotion/sessions/redémarrage (1 test, 3,9 s) ; A209 sécurité XML (8 tests) ; A215 détection XML DOCTYPE ; A206 artefacts/verrous et A207 shell typé en cours ;  A183/A190 concurrence inter-processus promotions (verrou flock `.lock`, 2/2, 3 tests) ; A187 TLS+rôles+allowlist (6 tests) ; A199 cohérence catalogue/diagnostic (15 tests) ;  A180 fuzz JSONL Socle (8 tests, 21 fichiers corrompus) ; A181 fuzz snapshots Sessions (6 tests, 9 sous-cas corrigés) ; **Vague 10 (16/12)** : A171 fuzz CLI (80 invocations, 8 tests) ; A172 fuzz shell (98 lignes, 7 tests) + bug JSON cassé tuait le shell corrigé ;  A149/A150 fuzz routeur 250 requêtes + 3 bords corrigés ; A168 exécuteur HTTP 3 capacités (8 tests) ;  A148 CLI sessions typées persistantes (3 tests) ; A175/A177 promotions concurrentes 4/4 + JSONL réécrit atomiquement sous D1 ; A149 fuzz routeur et A168 exécuteur HTTP en cours ; **Vague 8 (16/12)** : A121r fuzz formats (360 surfaces) ; A124 CLI promotion sidecar (2 tests) ; A127 paquet (19 tests) ; A132/A146 sidecar corrompu → DICTIONNAIRE_ACTIF_INVALIDE (5 tests) ; **A141 (16/12)** : route `GET /api/v1/diagnostic` (auth/quota, enveloppe diagnostic 16/16) + 3 tests.

**Vague 2 finale (16/12)** : 6 formats, 9 modules, 3 capacités, 34 commandes, 19 fichiers de schémas (36 clés), 494 tests interaction verts, 13/13 portes I, 21 bugs réels corrigés ; synthèse [`rapport-vague2-programme-i.md`](../../reports/rapport-vague2-programme-i.md).

**Journée 17/12** : I09 clos (drave-n0 MLP numpy, négatif écrit) ; I12 clos (comptes persistants/admin, verrou inter-processus sessions, adaptateurs fichiers/OntoWave, FUSE noyau réel, file d'exécution durable, mTLS/CRL, parcours intégral) ; A296/A306 durcissements (actions 12/12, surfaces UTF-8, numpy optionnel). Voir [`rapport-journee-17-12.md`](../../reports/rapport-journee-17-12.md).
