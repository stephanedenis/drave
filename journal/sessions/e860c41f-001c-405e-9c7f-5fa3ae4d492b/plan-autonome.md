# Plan de travail autonome — session `e860c41f` (programme I)

> **Mandat humain (2026-12-16)** : « Fais-toi un plan de travail autonome et indépendant de
> l'autre session dsh, puis continue en autonomie jusqu'à 17h. »
> **Début** : 2026-12-16 12 h 00 HNE · **Fin** : 2026-12-16 17 h 00 HNE.
**État au 2026-12-16 13 h 00** : A1–A12 **livrés, mesurés, commités**, vérification finale verte ; le plan a été étendu au-delà de A1–A5 (A6–A12) ; reste hors file : FUSE/OntoWave (non installés), tête native DRVM (`torch` absent), comptes persistants/révocation (I12 complet).
> **Indépendance** : ce plan ne dépend d'aucune action de la session `5bfd42e1` ; ses fichiers
> réservés ne sont ni modifiés ni attendus. Les seuls fichiers partagés touchés sont
> `docs/pilotage/roadmap.md` et `docs/pilotage/en-cours.md`, en **passes courtes** (hub), sans
> toucher aux lignes de `5bfd42e1`.

## 1. Règles d'autonomie

1. **Un seul écrivain** : je n'écris que dans mes fichiers réservés (`tools/interactions/`,
   `tools/interfaces/`, `tools/cas_usage/`, `tools/tests/interactions/`, `tools/schemas/`,
   `tools/porte-*` du programme I, `reports/rapport-i*`, `docs/produit/interactions.md`,
   `docs/pilotage/backlog/I*`, `docs/pilotage/plan-interactions.md`, `docs/pilotage/programme-i.md`,
   `journal/sessions/e860c41f-*`) et mes fichiers dérivés (SVG régénérés).
2. **Jamais bloquer** : si un item est bloqué par une ressource (`torch`, FUSE, OntoWave), je
   nomme le blocage dans l'état/le rapport et je prends l'item suivant de la file.
3. **Un résultat = mesure + fiche `reports/` + JSON + porte + commit + état** ; tout refus est
   nommé ; toute limite est écrite.
4. **Budget d'état ≤ 2 000 mots** : à chaque passe, je compacte avant de committer.
5. **Checkpoints** : 13 h 30 (A1), 14 h 30 (A2), 15 h 15 (A3), 16 h 00 (A4), 16 h 30 (A5),
   17 h 00 (clôture). Un checkpoint sans résultat : je change d'item, je ne force pas.
6. **Aucune modification** de `tools/n1_neural_rsn.py`, `tools/tests/test_n1_neural_rsn.py`,
   `tools/rsn_blocs.py`, `tools/drvm_infere.py`, `tools/compose_sens.py`, `tools/porte-rsn.sh`,
   `docs/implantation/format-rsn.md`, `reports/rsn-blocs*`, `reports/README.md`.

## 2. La file autonome (ordre = valeur / dépendance)

| # | item | pourquoi maintenant | livrables | critère de sortie | échéance |
|---|---|---|---|---|---|
| **A1** | **I12 partiel — réseau, multi-utilisateur, sessions et persistance** | I10/I11 livrés ; il manque l'exposition réelle : jeton, quota, sessions, persistance du socle ; FUSE/OntoWave restent différés | `tools/interactions/sessions.py` (sessions d'interaction/exécution, TTL/budget, rejeu), `serveur.py` : jeton `DRAVE_API_TOKEN` optionnel, quota/débit, `--socle` JSONL persisté ; tests ; `reports/rapport-i12-adaptateurs.md` + JSON ; fiche I12 partielle ; guide | porte `porte-i12` verte : sans/vrai/faux jeton (401/403/200), quota 429, isolation de sessions, rechargement JSONL fidèle, parité inchangée | 13 h 30 |
| **A2** | **I09 renforcé — moteur natif DRVM/Rust si exploitable** | `torch` absent mais `drave-core` et des `.drvm` existent ; tenter un A/B **réel** sur N1 (score de format par PPL du modèle natif) sans toucher aux fichiers de `5bfd42e1` | `natif_multisurface.py` : port natif DRVM optionnel (invoque le binaire en lecture seule), A/B réel si disponible ; tests ; rapport/JSON mis à jour ou blocage nommé `MOTEUR_DRVM` | soit un A/B réel mesuré (natif vs classique), soit un blocage nommé écrit et la porte reste verte | 14 h 30 |
| **A3** | **I07 robustesse — corpus élargi et folds multiples** | les sondes actuelles portent sur 12 docs / 4 test ; élargir pour un chiffre plus solide sans changer le contrat | `corpus_interactions.py` : 60 docs, 3 classes équilibrées, 5 folds déterministes ; `reports/rapport-i07-robustesse.md` + JSON ; mise à jour I07 | sonde format au hasard sur 5/5 folds ; sonde classe réussit sur 5/5 ; mélangée chute ; invariance 60/60 ; refus 6/6 | 15 h 15 |
| **A4** | **Parité étendue et robustesse des interfaces** | 26 commandes existent, la parité I10 n'en mesure que 12 ; étendre la mesure aux commandes I04/I06/I08 et aux refus de dépendance | `mesure_interfaces.py` : cas supplémentaires (exécuteur, socle, promotion, traduction refus) ; `reports/rapport-i10b-parite-etendue.md` + JSON ; tests | parité console/API sur toutes les commandes testées (≥ 20), refus/dépendances mappés, sécurité inchangée 15/15 | 16 h 00 |
| **A5** | **Vérification finale et clôture** | garantir l'état reprenable et les portes | passe des 11 portes I, portes existantes ciblées, revue doc, tableaux, schémas, état ≤ 2 000 mots, journal de session, commit de clôture | tout vert hors rouges préexistantes ; état court et reprenable ; commit | 16 h 30–17 h 00 |

**File de repli** (si un item est bloqué ou terminé avant l'heure) :
- **A6** — format `markdown` pilote (4ᵉ surface) + mise à jour I01/I07/I09 (non prévu dans les
  fiches : seulement si A1–A5 sont clos) ;
- **A7** — schémas JSON validés par un mini-validateur (test de forme des 10 schémas) ;
- **A8** — nettoyage des imports/typages et `compileall` de tous les modules I.

## 3. Dépendances et ressources

- **CPU seul**, bibliothèque standard + numpy (déjà dans le dépôt) ; aucun GPU, aucun réseau
  externe, aucune clé API.
- `torch` est absent : I09 natif reste partiel ; le binaire Rust `drave-core/target/release/drave`
  est le seul moteur natif disponible (A2, lecture seule).
- FUSE et OntoWave ne sont pas installés : différés (I12 partiel seulement).

## 4. Critère d'arrêt

À **17 h 00 HNE**, ou avant si la file est vide : arrêt sur un état **commité**, `en-cours` à
jour, session marquée terminée (ou en pause si la file est bloquée), et un bilan honnête des
chiffres, limites et blocages. Aucun résultat sans fiche, aucun blocage sans nom.


## 5. Bilan au 2026-12-16 13 h 00

| item | état | résultat | commit |
|---|---|---|---|
| A1 I12 partiel | ✅ | jeton 5/5, quota 4/4, sessions 11/11, persistance 5/5, TTL 2/2, concurrence 5/5 | `bf0f1d8d1` |
| A2 I09 DRVM réel | ✅ (négatif) | DRVM 19 blocs/126 tenseurs, features top-5 : classique 1,0 vs 0,5/0,5/0,5, φ 2/2, 16 appels | `3d50643ee` |
| A3 I07 robustesse | ✅ | 60 docs, 3 classes, 5 folds : format 0,25 partout, classe 1,0 → mélangée 0,0, invariance 60/60, 6/6 contrôles | `89c7fcb03` |
| A4 parité étendue | ✅ | 27/27 commandes (sur 34), refus/dépendances 9/9 (400/422/503), sécurité 15/15 | `73d8393b0` |
| A5 vérification | ✅ | 13 portes I vertes, empaquetage 12/12, docs/tableaux/schémas/backlog | `9547fe775` |
| A6 Markdown | ✅ | 4 formats, 7 modules : I01 96/96 + sonde 0,25 ; I05 7/7 routes, 9/9 substitutions ; I07 48 surfaces ; robustesse 240 surfaces | `efed4a867` |
| A7 schémas JSON | ✅ | 16 schémas `drave-*-v1` + 11 enveloppes réelles validés (mini-validateur stdlib) | `efed4a867` |
| A8 compileall | ✅ | tous les modules I compilent | `efed4a867` |
| A9 sessions persistantes | ✅ | snapshot JSON atomique 0600, reprise interaction/exécuteur + HTTP : 8/8 | `e490ccc91` |
| A10 multi-utilisateurs | ✅ | jetons/rôles, quota par identité, non-élévation 403, jeton UI : 7/7 puis 8/8 | `df5866c34` |
| A11 concurrence | ✅ | 5 sessions concurrentes + 5 écritures socle concurrentes fidèles : socle concurrent 5/5 | `d815e7b88` |
| A12 TLS optionnel | ✅ | TLS ≥ 1.2, HTTPS 200, HTTP en clair refusé, config incomplète refusée : 3/3 | `5966dc7c0` |

**Vérification finale (13 h)** : 13 portes I vertes ; `test_schemas_json` OK ; `compileall` OK ;
`test_empaquetage` 12/12 ; `revue_documentation` (1094 fiches / 1579 JSON / 155 docs / 112
portes) ; `porte-tableaux` (2369 fichiers) ; `verifier_schemas` ; `verifie_en_cours` (2000 mots) ;
`verifie_backlog` (49 fiches, 65 arêtes, frontière A6.2, I09, I12, N2, N4) ; `verifie_etat_a_jour`
vert. **Ce qui reste** : FUSE/OntoWave (non installés), tête native DRVM (`torch` absent),
comptes persistants/révocation (I12 complet) — bloqué ou différé par conception.
