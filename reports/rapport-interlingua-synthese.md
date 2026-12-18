# Interlingua sémantique Drave/Panini-FS — synthèse des 6 chantiers (vagues 1–10)

> **En une ligne** : les 6 chantiers du plan [`interlingua-6-chantiers.md`](../docs/pilotage/interlingua-6-chantiers.md)
> ont leurs premières briques mesurées et testées — interlingua typé (C1), contrats de modules
> (C2), corpus/gold (C3), baseline native numpy (C4), Panini-FS hub (C5), boucle de vérification
> (C6) — avec **négatifs écrits** là où le classique gagne et **limites nommées** ; vagues 3–10
> livrées (porte `porte-interlingua` 128 tests, 713 tests interaction, gold non humain 1 014 items ;
> limites : gold humain T15/B13, ACME/HSM, A6.2 ÷10/30B, décodeur hybride, tête DRVM hors Rust).
>
> **Date** : 2026-12-17 · **Goal** : `goal-74fb00cd-589e-4282-a4b9-9f6bcbc8dac7` (rounds 1 000)
> · **Données** : [`interlingua-synthese.json`](interlingua-synthese.json) · **Aucun commit
> de sous-agent** : intégration et commits par le principal.

## Les 6 chantiers livrés (vague 1–2)

| chantier | module | résultat mesuré | tests | limites nommées |
|---|---|---|---|---|
| **C1 interlingua** | [`interlingua.py`](../tools/interactions/interlingua.py) | schéma `drave.interlingua.objet` v1 : 6 types, 9 rôles, annotations multiples, canonicalisation/équivalence, projection RSN↔socle fidèle **300/300** (1,0) | 12, 0,011 s | pas d'ontologie/inférence/compression ; dictionnaire hors empreinte |
| **C2 contrats** | [`contrats_modules.py`](../tools/interactions/contrats_modules.py) | registre **6 surfaces + 12 actions/3 capacités + 1 interaction** ; **148 contrôles** ; surfaces 90/90 fidèles, actions 12/12, 5 traces rejouables, 11/11 refus | 6, 0,18 s | pré/postconditions déclaratives, pas de preuve formelle |
| **C3 corpus/gold** | [`corpus_interlingua.py`](../tools/interactions/corpus_interlingua.py) | 60 docs × 6 formats × 3 seeds = **1 080 surfaces**, 5 folds disjoints, fuite=0 ; chutes négatives 1,0 / 0,8074 / 0,6667 ; 12 actions×3 surfaces ; 30 traces | 7, 0,75 s | corpus synthétique/jouet, T15/B13 absents, gold mécanique |
| **C4 modèle natif** | [`modele_interlingua.py`](../tools/interactions/modele_interlingua.py) | encodeur 1,0 = NB 1,0 (3 seeds) ; décodeur symbolique **360/360** fidèle ; interpréteur numpy 0,0 vs classique 1,0 (**négatif structurel**) ; politique 0,5 vs NB 0,6 | 8, 1,10 s | numpy linéaire (`torch` absent), corpus jouet, pas de DRVM/B13-T15 |
| **C5 Panini hub** | [`panini_hub.py`](../tools/interactions/panini_hub.py) | index 3 303 o reconstruit/vérifié, 6 requêtes [4,2,1,1,2,0], 24 projections 100 % fidèles, export 4 046→4 233 o (**non compressé**), dédup, OntoWave valide | 7, 0,13 s | pas de compression perdue, pas d'inférence, FUSE non testé |
| **C6 vérification** | [`boucle_verification.py`](../tools/interactions/boucle_verification.py) | **36/36** actions×surfaces qualifiées/exécutées, parité 12/12, **17/17** refus, barrière non qualifiée/altérée, rejeu 3/3 identique, altéré 3/3 | 6, 0,25 s | qualification symbolique pas preuve formelle, proposeur neural factice |

## Vague 3 livrée (17/12 17 h 35)

- **I-7 parcours intégral** (`parcours_interlingua.py`, 3 tests 1,0 s) : 6 étapes C1→C6 OK —
  2 objets/5 annotations/6 formats/12 projections fidélité 1,0 ; encodeur 1 seed + refus ;
  socle/index/requête/projection/export-import/OntoWave (74 nœuds) ; boucle 3 surfaces
  (action `jouer case:0`) résultat identique, audit 9 événements, rejeu identique ; **13/13**
  contrôles négatifs nommés ; 2 runs identiques ; ≈0,35 s.
- **I-8 porte `porte-interlingua`** (113ᵉ porte) : **8 modules de tests = 65 tests verts**,
  imports/6 formats/12 actions/3 capacités/1 interaction/équivalents+projection/10 rapports
  JSON stricts, 4 contrôles négatifs de refus ; **4,31 s** ; le test C2 a été corrigé pour ne
  plus réécrire les rapports suivis (il écrivait dans `reports/` à chaque run).
- **I-9 audit/propriétés** (`test_interlingua_proprietes.py`, 16 tests, **693 cas / 397 refus**,
  ≈0,41 s) : canonicalisation idempotente, équivalence, altérations, annotations multiples,
  index/requêtes/export sans mutation, boucle qualification/audit/rejeu, modèle sans fuite de
  label. **3 faiblesses documentées** : A1 (moyenne) `features_evenement`/`features_neutres`
  aplatissent `label`/`type` en repli hors surface ; A2 (faible) `BoucleVerification.executer`
  accepte une qualification modifiée sur `confiance`/`capacite`/`permissions_fournies` (les
  valeurs du jeton restent autoritaires) ; A3 (faible) `panini_hub` accepte un rôle `"   "`.
  **Corrigées en vague 4** (A-10) : A1 features filtrées récursivement (`label`/`classe`/`type`/`gold`), A2 qualification scellée par empreinte (`QUALIFICATION_INVALIDE`/`PROPOSITION_MODIFIEE`), A3 rôle/valeur blanc ou non UTF-8 refusé (`ANNOTATION_INVALIDE`) ; tests inversés en non-régression (16 tests, 856 cas, 541 refus, ≈0,48 s).

## Vague 5 livrée (17/12 18 h 05)

- **C3c corpus enrichi** : `exemples_actions_stratifies()` 84 exemples (28/28/28, 12 actions dans
  chaque split, fuite=0, 11/11 négatifs, sonde capacité 1,0 vs permutées 0,0) ; corpus sémantique
  bruité 1 080 variantes gold conservé 1,0 (permutées 0,0) ; actions bruitées 72/72 gold conservé ;
  `traces_interaction(n=60)` 12/famille, 96 événements, 6 actes, rejeu 60/60 ; mesure ≈1,16 s ;
  tests 11 (1,58 s).
- **C5c Panini hub** : **FUSE réel** (montage 102,1 ms, 4/4 objets, 18 fichiers/4 142 o, fidélité
  100 %, démontage rc=0 sans résidu, refus nommé `FUSE_INDISPONIBLE`) ; **persistance verrouillée**
  (`flock` exclusif borné 5 s sur `<socle>.panini.lock` 0600, relecture + écriture atomique, 2
  processus × 3 annotations → 6/6 sans perte) ; tests 9 (0,58 s).
- **C6c audit persistant chaîné** : `BoucleVerification(..., journal_path=...)` JSONL 0600
  append+fsync+flock, chaînage `hash=sha256(prev_hash+canon(event))` genesis, sans jetons ;
  `verifier_journal` détecte **8/8** altérations (modification, suppression, insertion,
  réordonnancement, corruption, vide, absent, remplacement avec ancre) ; redémarrage/rejeu
  identique ; 13 événements / 21 854 o / 0,122 s ; tests 10 (0,35 s).
- Porte Interlingua : **75 tests verts**, 6,08 s. Total modules de tests : 8.

## Vague 6 livrée (17/12 18 h 25)

- **C4c modèle natif enrichi** : encodeur **propre 1,0 → bruité 1,0** (chute 0,0, robustesse 1,0,
  égalité NB 1,0 ; plafond du corpus jouet) ; décodeur symbolique **360/360** fidèle ;
  **interpréteur stratifié** (84 exemples 28/28/28, 12 actions vues) : capacité **1,0 = 1,0**,
  action sémantique **0,7857** vs classique 1,0, action canonique 12 classes **0,6071**
  (négatif) ; ancien split par action reste négatif structurel 0,0 vs 1,0 ;
  **politique 60 traces** (5 familles équilibrées, 6 actes) : famille **0,65 vs NB 0,70**
  (négatif), acte final **0,70 vs NB 0,55** et majoritaire 0,60 (positif) ; rejeu identique ;
  contrôles fuite=0, permutées 0,0, refus `PORT_NON_ENTRAINE`/`HORS_DOMAINE`, aucun label dans
  les features. Tests **12** (5,2 s). Limites : numpy linéaire, `torch`/B13-T15 absents, corpus
  synthétique, décodeur symbolique, pas de tête DRVM.
- Porte Interlingua : **79 tests verts**, 9,51 s ; total 8 modules de tests.

## Vague 7 livrée (17/12 18 h 50)

- **C6d audit HMAC + ancre externe** : `BoucleVerification(..., audit_key/hmac_key, ancre_path)` ;
  HMAC-SHA256(`prev_hash|canon(evt sans hmac)`), clé jamais écrite, ancre JSON 0600 atomique ;
  refus `AUDIT_HMAC_INVALIDE`/`AUDIT_CLE_INVALIDE`/`ANCRE_INVALIDE`/`AUDIT_ALTERE` ;
  **13 tests** (0,44 s), tampering chaîne 8/8 + contrôles HMAC/ancre 12/12, 13 événements
  (chaîne 21 854 o, HMAC 22 816 o, ancre 154 o) ; limite restante : pas de signature
  asymétrique/rotation de clé, clé/ancre à conserver hors journal.
- **C2d contrats exécutables** : `verifier_contrat_executable`/`conformite_executable` exécutent
  **12/12 actions** via `Executeur` (12/12 effets observés, **52/52 refus** permission/params/
  état/confirmation, surfaces 90/90 + 18/18 validations, interaction 18/18 transitions,
  **3/3 négatifs falsifiés détectés**) = **211 contrôles exécutés** (0,13 s) ; déclaratif 148
  contrôles conservé ; **10 tests** (0,79 s) ; limites : états minimaux, effets codés, pas de
  preuve formelle.
- **C3d corpus réel** : 3 classes réelles équilibrées (littérature `corpus_fr_litterature.txt`
  200 lignes, théorie/méthode 8+8 fichiers docs, technique/implantation 8 fichiers) → **90 docs**
  (30/classe, 4 112 mots, 20–79/doc), **540 surfaces** 6 formats + 540 bruitées, provenance
  exacte, vocabulaire unique **1 519 vs 133** (jouet, 11,4×), sonde classe **0,8512**, permutées
  0,0883 (chute 0,763), corpus permuté équilibré 0,0685 (chute 0,783), neutre 0,3333, fuite=0,
  bruit gold conservé ; **7 tests** (3,65 s) ; limites : extraits bornés, 3 classes, rendus
  `formats.rendre`, bruit synthétique, pas de T15/B13/humain.
- **Porte Interlingua** : **93 tests verts**, 14,33 s ; 9 modules de tests ; 11 JSON stricts.
- **Backlog I13** : fiche [`I13-interlingua-semantique.md`](../docs/pilotage/backlog/I13-interlingua-semantique.md),
  phase I5 dans Programme I, index 13 fiches, frontière A6.2/I13/N2/N4.

## Vague 8 livrée — post-torch (17/12 21 h 30)

**torch 2.16.0+cu132 installé** (CUDA 13.2, 2× Quadro RTX 5000 16 Go, 2 devices ; site utilisateur).
- **T-1 PyTorch C4** (`modele_torch_interlingua.py`, 8 tests, 14,1 s) : device `cuda` ; encodeur
  C3/C3c 1,0 partout ; **C3d réel torch 0,80 vs numpy 0,7704 vs NB 0,863** (négatif vs NB) ;
  interpréteur capacité 1,0 partout, action sémantique torch 0,7619 vs numpy 0,7857 vs
  classique 1,0, action 12 classes torch 0,7024 > numpy 0,6071 ; politique famille torch 0,65
  vs numpy/NB 0,70, acte final 0,7167 > numpy 0,70 > NB 0,55 ; décodeur symbolique 360/360 ;
  fit moyen 115 ms, mesure 3 seeds 33,7 s ; contrôles négatifs tous vrais.
- **T-2 tête DRVM torch** (`tete_drvm_torch.py`, 6 tests, 2,7 s) : DRVM `work/n2h/base-propre.drvm`
  (46 Mo, 11,8 M params, 6 blocs, d_model 224, bytes) chargé en torch CUDA ; **parité torch/numpy
  écart max 1,7e-05** sur 3 prompts (argmax identiques) ; features profondes 2 016 dims
  (pont/blocs/pensée × last/mean/max), 182 forwards, 10,7 s ; **A/B C3d réel : NB 0,80 >
  tête DRVM torch 0,5852 > linéaire 0,5741 > top-5 numpy 0,3296** → **négatif écrit**,
  classique reste (+0,2556 vs top-5, −0,2148 vs NB) ; contrôles fuite 0/0, permutées 0,2889
  (chute 0,2963), features permutées 0,3222, bruit σ=4 0,3593, features aléatoires 0,3370.
- **T-3 décodeur sémantique appris** (`decodeur_appris_torch.py`, 6 tests, 7,7 s) : 150 docs
  (60 C3 + 90 réels) / 900 exemples, split par doc 90/30/30, GRU char+attention 1,05 M params
  (6 formats), CUDA, 15 époques, 56 s ; **exact test 0/180 = 0,0** (char accuracy 11,15 %,
  similarité 19,46 %) contre **symbolique `formats.rendre` 180/180 = 1,0 en 8,6 ms** → négatif
  honnête, aucun format simple appris mieux ; contrôles fuite 0, vocabulaire train seul,
  surfaces permutées char 3,21 %, cible aléatoire 0,51 %, refus nommés.
- **T-4 signature asymétrique + rotation** (`boucle_verification.py`, 15 tests, 0,62 s) :
  Ed25519 sur `prev_hash|hash` (clé privée jamais écrite), `key_id`, refus
  `AUDIT_SIGNATURE_INVALIDE`/`AUDIT_CLE_INVALIDE`/`AUDIT_CLE_ROTATION` ; rotation 12 avant/1
  après, ancien+nouveaux événements vérifiés, mauvaise clé refusée, HMAC/ancre compatibles.
- Porte Interlingua : **115 tests verts**, 41,97 s ; 11 modules de tests ; 14 JSON stricts.

## Vague 9 livrée — gold de référence non humain (17/12 21 h 45)

- **T-5 gold de référence T15/B13 minimal** (`gold_reference.py`, 9 tests, 3,0 s) : **1 014 items**
  (classe_document 900, action_stratifiee 84, dialogue 30) ; splits **444/285/285** ; sources
  C3 synthétique + C3d réel + actions + traces ; `humain=false`, `revue_humaine="absente"`,
  provenance complète, licence/usage, empreinte SHA-256 `0ee21612…` ; **protocole T15/B13**
  (double codage, accord brut ≥0,85, kappa ≥0,70, adjudication, désaccords conservés, test gelé,
  embargo/version, critères de remplacement) + `echantillon_annotation_humaine(n=30)` ; refus
  `GOLD_HUMAIN_NON_FOURNI` (impossible de marquer humain), `GOLD_VIDE`, `GOLD_PROVENANCE_MANQUANTE`,
  contrôles labels permutés chutent, fuite=0, déterminisme.
- **I13 passe au statut `mesurée`** (limites nommées : gold humain T15/B13 absent, ACME externe,
  HSM/révocation de clé, tête native intégrée au binaire DRVM non faite, qualité du décodeur
  appris négative) ; index 13 fiches, roadmap/Programme I mis à jour.
- **Porte Interlingua** : **124 tests verts**, 40,17 s ; 12 modules de tests ; 15 JSON stricts ;
  suite interaction complète **701 tests**.

## Vague 10 livrée — A6.2, décodeur hybride, DRVM renforcé (18/12 08 h 50)

- **A6.2 routage appris avec le flux** (`tools/a62_routage_appris.py`, 8 tests, 8,9 s) : sur
  `work/n2h/base-propre.drvm` (47,3 Mo, 6 blocs, 8 experts, top-2) + `data/corpus_en_val.txt`
  (fenêtres 128 o, splits disjoints 2048/512/1024, fuite=0) ; politique softmax linéaire par
  bloc distillée (état routeur 224 + position → 225 dims) : **fidélité top-1 0,993 /
  recouvrement top-2 0,996** ; au budget **k=1**, flux experts **4 658 688 o/jeton** = **÷2 vs
  top-2** (9 317 376) et **÷8 vs dense** (37 269 504), **PPL test 32,30** vs oracle top-2 35,99
  / oracle top-1 32,39 / dense 51,09 ; surface seule 0,381 → état nécessaire ; **porte
  « qualité égale, coût ÷10 » non atteinte** (÷2), **aucun run 30B relancé** (30B seulement
  dérivé des fiches) ; contrôles permuté 0,1815, random 0,117, majorité 0,226, fixe 0,183,
  OOD état 0,9896, budgets, déterminisme 0,0, refus nommés.
- **Décodeur sémantique hybride v2** (`decodeur_appris_torch.py`, 7 tests, 7,6 s) : MLP
  (1 411 params/format, 8 466 total) apprend le **gabarit** (marqueurs + ops COPY, 3 gabarits/
  format) + codec sur train ; contenu recopié par pointeur COPY depuis le neutre ; **exact test
  180/180 = 1,0000** (6 formats, 30/30 chacun) vs **GRU libre T-3 remesuré 0/180** (char 0,1094)
  et vs symbolique **180/180 en 0,0094 s** ; **ablation sans copie exact 0,0** (char 0,1080) ;
  cibles permutées 0,0 / aléatoires 0,0 ; **hybride, pas full neural** (`full_neural=false`) ;
  entraînement 6,35 s CUDA, total mesure 32,0 s ; 3 structures seulement, structure inédite non
  inventable.
- **DRVM natif renforcé** (`tete_drvm_torch.py`, 9 tests, 5,3 s) : variantes features poolées
  672, stats logits/têtes précoces, probas précoces, hybride octets, fine-tuning dernière
  couche pensée+tête (101 475 params, blocs gelés) ; parité torch/numpy 1,72e-05 ; **A/B C3d
  réel : NB 0,8000 > hybride 0,6407 > moyen MLP 0,6296** (+0,0444 vs 0,5852, +0,300 vs top-5
  0,3296, −0,1704 vs NB) > linéaire/profond 0,5852 > fine-tuning 0,5778 > early heads 0,5481
  > logits stats 0,4889 → **négatif écrit, le classique reste** ; coût 14,24 s CUDA ; contrôles
  fuite 0/0, permutées 0,2630, features permutées 0,2926, bruit σ=4 0,4667, features aléatoires
  0,3185.
- Porte Interlingua : **128 tests verts**, 44,12 s ; 15 JSON stricts ; tests vague 10 :
  A6.2 8 + décodeur 7 + DRVM 9.

## Ce que cela prouve

- **Un sens, N projections** : l'objet neutre typé (C1) se projette fidèlement dans les 6
  formats (C2/C4/C5) sans logique métier dans les surfaces ; les annotations multiples restent
  conservées et aucune compression n'est revendiquée (C5 : export plus gros que la source).
- **Le modèle natif est un candidat, pas un remplaçant** : l'encodeur égale le Naïve Bayes
  (1,0=1,0), l'interpréteur d'action perd le classique (négatif structurel écrit), la
  politique est confuse (0,5 vs 0,6) — les modules classiques restent la référence.
- **La boucle de sûreté tient** : aucune proposition non qualifiée ou modifiée après
  qualification n'est exécutée ; audit et rejeu sont déterministes (C6) ; les refus sont
  nommés dans tous les modules.
- **Panini-FS est bien un magasin neutre** : index/requêtes/transformations/adaptateurs
  exacts, dédup par contenu, pas de perte ; la fidélité prime sur la taille.

## Contrôles négatifs (transverses)

- C1 : hash altéré/type ou rôle inconnu/annotation dupliquée/conflit → refus nommés ;
- C2 : format/action/params/version/acte inconnus, surface non UTF-8 → 11/11 refus ;
- C3 : étiquettes permutées 1,0 de chute, corpus permuté 0,8074, unigramme 0,6667, fuite=0 ;
- C4 : fuite=0, étiquettes permutées 0,0 (chute 1,0), corpus permuté 0,3444 (chute 0,6556),
  `PORT_NON_ENTRAINE`/`HORS_DOMAINE` ;
- C5 : index corrompu, requête invalide, hash/id/format/annotation/dictionnaire invalides → refus ;
- C6 : 17 refus (`ACTION_INCONNUE`, `PARAMS_INVALIDE`, `HORS_DOMAINE`, `PERMISSION_REFUSEE`,
  `NON_QUALIFIEE`, `PROPOSITION_MODIFIEE`, `CONFIANCE_INSUFFISANTE`, `ABSTENTION`…), altération
  du rejeu détectée.

## Limites et ce qui pourrait être faux

- **Pas de `torch` / B13-T15** : C4 est une baseline numpy linéaire sur corpus jouet ; pas de
  tête DRVM, pas de gold humain ; les résultats 1,0 de l'encodeur sont fragiles (3 seeds, 3 classes).
- **Corpus synthétique** : les 1 080 surfaces viennent de rendus du même document ; les
  ambiguïtés sont contrôlées, pas naturelles ; N2/N3 restent des jouets.
- **Décodeur symbolique** : C4 ne fait pas de décodage neuronal (baseline déterministe via
  `formats.rendre`) ; le « modèle natif » n'a pas encore de générateur de surface.
- **Pré/postconditions déclaratives** : C2/C6 vérifient des contrats de code, pas une preuve
  formelle ; l'audit C6 est local en mémoire, non signé/non persistant.
- **FUSE non exercé** dans C5 (adaptateurs fichiers/OntoWave seulement) ; persistance
  annotations/patches hors verrou inter-processus signalée par C5b.
- **Vague 3 livrée** : parcours intégral, porte Interlingua (65 tests) et audit de propriétés
  (693 cas, A1–A3) ; **vague 4** : A1–A3 corrigées et tests de non-régression (856 cas, 541 refus).

## Prochaines actions

1. Intégrer vague 3 (parcours intégral, porte, audit) et corriger les anomalies réelles.
2. Enrichir C3 (corpus non synthétique/ambigu, gold action/dialogue) et C4 (encodeur/décodeur
   sémantique entraîné, multi-seeds, tête DRVM quand `torch`/B13-T15 disponibles).
3. Ré-exécuter A/B par surface/action/interaction, écrire les négatifs ou gains, mettre à jour
   roadmap/état et pousser les commits.
