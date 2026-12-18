# Interlingua sémantique Drave/Panini-FS — plan des 6 chantiers

> **But** : rendre le modèle natif capable d'opérer **tous les formats, actions et interactions**
> comme un locuteur opère plusieurs langues — un **sens neutre**, N projections, N modules
> vérifiés. **Panini-FS n'est pas un compresseur** : c'est une représentation neutre,
> modulable, adressée par contenu (objets, annotations multiples, dictionnaire, provenance,
> patches, versions). La compression est au mieux un effet secondaire, jamais le critère.
> **Date** : 2026-12-17 · **Goal** : `goal-74fb00cd-589e-4282-a4b9-9f6bcbc8dac7` (rounds 1 000)
> · **Vague 1** : C1 interlingua, C3 corpus/gold, C5 Panini hub, C6 boucle vérification.

## Ce qui existe et ce qui manque

Le Programme I (I01–I12) est clos : 6 formats, 12 actions, 3 surfaces, 34 commandes, socle I06/I08,
adaptateurs I12 (fichiers/FUSE/OntoWave/file/sessions/comptes/TLS), 577 tests. Avec **I13
Interlingua** (vagues 1–10), la suite interaction compte **713 tests** et la porte
`porte-interlingua` **128 tests**. Le système
**symbolique** opère les formats/actions/interactions ; le **modèle natif** (`drave-n0`) est
un MLP numpy jouet (N1/N2 égalité 1,0 ; N3 0,1667 contre minimax 1,0 ; négatif écrit), sans
décodeur ni politique d'action/dialogue, sans tête dans DRVM (`torch`/B13-T15 absents).

## Les 6 chantiers

### C1 — Interlingua neutre typé (Panini-FS/RSN)
Objet neutre canonique : identité/hash, **type sémantique**, corps neutre, **annotations
multiples typées** (`role`, `valeur`, `source`, `confiance`), dictionnaire de types/rôles
versionné, provenance, patches/versions. Canonicalisation déterministe, équivalence
sémantique, projection RSN ↔ socle sans perte sémantique. Aucune réparation silencieuse ;
refus nommés. **Ne pas écraser l'ambiguïté** : plusieurs annotations coexistent.

### C2 — Modules contractuels surface / action / interaction
Chaque module expose un contrat fermé sur l'interlingua :
- **surface** : `décoder(surface) → objet neutre + annotations` ; `encoder(objet, format) →
  surface` ; fidélité, équivalence inter-formats, domaine, version, refus nommés ;
- **action** : capacité typée, paramètres, pré/postconditions, permissions, effet, domaine,
  codec surface → action neutre, exécution via le routeur unique ;
- **interaction** : actes de dialogue (demander, clarifier, confirmer, annuler, refuser,
  exécuter, expliquer), état, audit, rejeu.
Registre unique des modules (nom, type, version, domaine `D`, schéma, refus, tests/A/B).

### C3 — Corpus et gold multi-surfaces / actions / interactions
Corpus parallèle : même objet neutre → 6 surfaces, bruit/ambiguïté contrôlés, splits
disjoints, multi-seeds, contrôles négatifs (permutation, fuite=0, unigramme). Gold minimal
d'actions/intentions (12 actions/3 surfaces) et traces de dialogue machines. **B13/T15 ne
sont pas remplacés** : gold minimal documenté, limites nommées.

### C4 — Briques de modèle natif
Encodeur sémantique (surface → objet neutre), décodeur/projecteur (objet → surface),
interpréteur d'action (intention → action candidate + params + confiance), politique
d'interaction ; multi-tâches sur le même interlingua, invariance de format, abstention,
A/B honnête contre le classique. CPU/numpy d'abord (harnais/contrats) ; tête dans DRVM
seulement quand `torch`/gold disponibles ; le natif ne remplace un module que s'il le bat.

### C5 — Panini-FS comme plaque tournante
Registre/index sémantique (type, hash, rôle, annotation, provenance, version, capacité),
requêtes neutres, transformations (annoter, patcher, promouvoir/versionner, projeter),
articulation avec les adaptateurs I12 (fichiers, FUSE, OntoWave, file, sessions, TLS).
Preuve de **non-compression** : identité sha/id et information exactes conservées ; dédup
par contenu ; l'export peut être plus gros, la fidélité prime.

### C6 — Boucle de vérification
`proposer → qualifier → exécuter → auditer → rejouer` : le modèle propose, les modules
qualifient (capacité, domaine, paramètres, permissions, confiance), l'exécuteur exécute,
l'audit trace, le rejeu vérifie. **Aucune proposition non qualifiée ou modifiée après
qualification ne s'exécute.** Refus nommés, empreinte de qualification, tampering détecté,
déterminisme.

## Contrats transverses

- **Un sens, N projections** : les formats sont des surfaces ; les actions des transitions
  typées ; les interactions des actes de dialogue sur les objets neutres.
- **Pas de logique métier dans les surfaces**, pas de format dans les actions, pas de
  compression comme finalité.
- **Toute affirmation = mesure + contrôle négatif + ce qui pourrait être faux**, fiche
  `reports/`, JSON strict, commit. Tests rapides (<12 s) ; pas de réseau/GPU.
- **Frontières** : les sous-agents n'écrivent que leurs nouveaux fichiers ; le principal
  intègre, met à jour état/roadmap/fiches, passe portes/budgets et commite. Ne pas toucher
  aux fichiers de `5bfd42e1`.

## Vagues et critères de sortie

| vague | livrables | critère de sortie |
|---|---|---|
| **1** (17/12) | C1 interlingua, C3 corpus/gold, C5 hub, C6 boucle | modules + tests + rapports/JSON ; intégration et commit |
| **2** | C2 contrats de modules + C4 encodeur/décodeur/interpréteur/politique (baseline numpy) | contrats 6 formats/12 actions/interaction ; A/B et contrôles négatifs ; commit |
| **3** | C4 étendu (encodeur/décodeur sémantique entraîné, head DRVM si `torch`/gold), corpus enrichi, A/B par surface/action | négatif écrit ou gain mesuré ; limites nommées ; commit |
| **suite** | C5/C6 durcis, porte/conformité interlingua, docs/roadmap, tout vert | portes vertes, budgets, état/roadmap à jour |

## État au 2026-12-18 (vagues 1–10)

**Bilan au 18/12** : **713 tests** interaction, porte `porte-interlingua` **128 tests**, gold de
référence non humain 1 014 items ; les 6 chantiers C1–C6 sont mesurés (la table ci-dessous donne
les vagues 1–2, le détail des vagues suit).

| chantier | module | tests | résultat clé |
|---|---|---|---|
| C1 | `interlingua.py` | 12 | modèle typé, annotations multiples, projection 300/300 |
| C2 | `contrats_modules.py` | 6 | 6 surfaces/12 actions/1 interaction, 148 contrôles, 11 refus |
| C3 | `corpus_interlingua.py` | 7 | 60 docs × 6 formats × 3 seeds = 1080 surfaces, fuite 0 |
| C4 | `modele_interlingua.py` | 8 | encodeur 1,0=NB 1,0 ; interpréteur 0,0 vs 1,0 (négatif) ; politique 0,5 vs 0,6 |
| C5 | `panini_hub.py` | 7 | index/requêtes/projections/export exact non compressé, dédup |
| C6 | `boucle_verification.py` | 6 | 36/36 actions×surfaces, 17/17 refus, barrière+audit+rejeu |

Synthèse : [`rapport-interlingua-synthese.md`](../../reports/rapport-interlingua-synthese.md).
**Vague 3 livrée** : parcours intégral (`parcours_interlingua.py`, 3 tests, 13/13 refus), porte `porte-interlingua` (113ᵉ porte, 65 tests, 4,31 s), audit/propriétés (16 tests, 693 cas/397 refus) ; anomalies A1–A3 **corrigées en vague 4** (16 tests, 856 cas, 541 refus ; non-régression). **Vague 5 livrée** : C3c corpus stratifié/bruité/60 traces, C5c FUSE+verrou Panini, C6c audit chaîné 8/8 tampering ; porte 75 tests, 6,08 s. **Vague 6 livrée** : C4c encodeur bruité, interpréteur stratifié (capacité 1,0=1,0 ; action 0,7857/0,6071), politique 60 traces (famille 0,65 vs 0,7 ; acte final 0,7 vs 0,55) ; porte 79 tests, 9,51 s. **Vague 7 livrée** : C6d audit HMAC+ancre (13 tests), C2d contrats exécutables (211 contrôles, 10 tests), C3d corpus réel 90 docs/540 surfaces (7 tests), fiche backlog I13 ; porte 93 tests, 14,33 s. **Vague 8 post-torch** : T-1 PyTorch C4 CUDA (négatifs C3d/action/politique), T-2 tête DRVM torch (parité 1,7e-5, A/B négatif), T-3 décodeur appris (exact 0/180 vs symbolique 180/180), T-4 signature Ed25519+rotation ; porte 115 tests, 41,97 s. **Vague 9** : T-5 gold de référence non humain 1 014 items + protocole T15/B13, I13 mesurée (alors 701 tests, porte 124 tests). **Vague 10 (18/12)** : A6.2 routage appris ÷2 (PPL 32,30 vs 35,99, ÷10 non atteint, 30B non relancé), décodeur hybride gabarit+COPY 180/180 exact (libre 0/180, ablation sans copie 0,0), DRVM renforcé 0,6296 vs NB 0,80 (négatif) ; porte 128 tests, **total interaction 713 tests**.

## Voir aussi

- [Roadmap](roadmap.md) · [Programme I](programme-i.md) · [Plan interactions](plan-interactions.md)
- [Contrat des adaptateurs I12](../implantation/adaptateurs-i12.md) · [Socle I06](backlog/I06-socle-semantique.md)
- [Synthèse du 17/12](../../reports/rapport-journee-17-12.md) · [Rapport A6.2 HC](../../reports/rapport-a6.2-hc.md)
