# I13 — Interlingua sémantique Drave/Panini-FS et modules natifs

> **Statut** : mesurée · **Priorité** : P3 · **Programme** : I · **Dépend de** : I06, I10, I12
> **Ligne de roadmap** : I5.1 · **Fiches de résultat** : [`rapport-interlingua-synthese`](../../../reports/rapport-interlingua-synthese.md), [`entrée interlingua`](../../../reports/rapport-interlingua-modele.md), [`corpus`](../../../reports/rapport-interlingua-corpus.md), [`contrats`](../../../reports/rapport-interlingua-contrats.md), [`modèle natif`](../../../reports/rapport-interlingua-modele-natif.md), [`Panini hub`](../../../reports/rapport-interlingua-panini-hub.md), [`vérification`](../../../reports/rapport-interlingua-verification.md), [`parcours`](../../../reports/rapport-interlingua-parcours.md)
> **Résumé** : Un sens neutre (Panini-FS/RSN typé), N surfaces, N modules contractuels vérifiés — formats, actions et interactions opérés sur l'interlingua sans compression comme finalité.
> **Glossaire** : [RSN](../../theorie/glossaire/entrees/rsn-jeu.md) · [contrat](../../theorie/glossaire/entrees/contrat.md) · [rejeu](../../theorie/glossaire/entrees/rejeu.md)
> **Plan** : [`../interlingua-6-chantiers.md`](../interlingua-6-chantiers.md) — 6 chantiers, 10 vagues livrées (17–18/12).

## Le besoin

Le Programme I (I01–I12) opère les formats, actions et interactions **symboliquement** ; le
modèle natif (`drave-n0`) reste une baseline jouet (négatif A/B). Pour opérer « en sémantique
pure » — comme un locuteur opère plusieurs langues — il faut un **interlingua neutre typé**
au-dessus du socle Panini-FS, des **contrats de modules** par surface/action/interaction, des
**corpus/gold** multi-surfaces, des **briques natives** honnêtes, un **hub Panini-FS** sans
compression et une **boucle de vérification** proposer→qualifier→exécuter→auditer→rejouer.

## Le contrat

| élément | contenu |
|---|---|
| **entrée** | objets neutres typés (type, corps, annotations multiples, dictionnaire, provenance), surfaces 6 formats, actions 12/3 capacités, traces d'interaction, requêtes neutres |
| **sortie** | objets/annotations/versions, projections fidèles, verdicts qualifiés, journaux d'audit chaînés, rapports/JSON mesurés |
| **coût** | CPU seul, numpy/PyTorch optionnel ; porte `porte-interlingua` ≈ 44 s (128 tests) ; pas de réseau/GPU |
| **trace** | preuves, refus nommés, empreintes, journal d'audit JSONL 0600 chaîné, rejeu déterministe |

## Ce qui est mesuré (vagues 1–6, 17/12)

- **C1 interlingua** : 6 types, 9 rôles, annotations multiples, canonicalisation/équivalence,
  projection RSN↔socle **300/300** (12 tests).
- **C2 contrats** : registre **6 surfaces + 12 actions/3 capacités + 1 interaction**, **148
  contrôles**, 11/11 refus (6 tests) ; C2d contrats exécutables en vague 7.
- **C3 corpus/gold** : 60 docs × 6 formats × 3 seeds = 1 080 surfaces, 5 folds disjoints,
  fuite=0, chutes 1,0/0,8074/0,6667 ; 84 exemples stratifiés 28/28/28 ; 60 traces / 96
  événements / 6 actes ; bruit 1 080/72 gold conservé (11 tests).
- **C4 modèle natif** : encodeur 1,0=NB 1,0 (propre et bruité), décodeur symbolique 360/360,
  interpréteur stratifié capacité 1,0=1,0 / action 0,7857 / 12 classes 0,6071, politique 60
  traces famille 0,65 vs 0,70 / acte final 0,70 vs 0,55 (**négatifs écrits**) (12 tests).
- **C5 Panini hub** : index 3 303 o, requêtes, 24 projections fidèles, export non compressé,
  **FUSE réel 102,1 ms / 4/4 objets**, `flock` `<socle>.panini.lock` 0600 (9 tests).
- **C6 vérification** : 36/36 actions×surfaces, 17/17 refus, barrière qualification, audit
  JSONL 0600 chaîné, **8/8 tampering détectés**, redémarrage/rejeu (10 tests) ; C6d HMAC/ancre
  externe en vague 7.
- **Parcours intégral** : 6 étapes C1→C6, 13/13 refus (3 tests) ; **porte `porte-interlingua`**
  (113ᵉ porte) : **79 tests verts**, 9,7 s ; audit propriétés 16 tests / 856 cas / 541 refus.

## Portes

1. `bash tools/porte-interlingua.sh` : verte (8 modules de tests, 6 formats, 12 actions/3
   capacités, 1 interaction, JSON stricts, 4 refus négatifs) ;
2. tests de propriétés : canonicalisation/équivalence/altérations, index/requêtes/export sans
   mutation, barrière de qualification, aucun label dans les features ;
3. déterminisme : 2 fits/2 parcours identiques, rejeu identique, rejeu altéré détecté.

## Contrôles négatifs

- hash/type/rôle/annotation altérés → refus nommés (`HASH_INCOHERENT`, `TYPE_INCONNU`,
  `ANNOTATION_INVALIDE`, `ROLE_INCONNU`) ;
- surface non UTF-8/altérée, format/action/params inconnus → refus nommés ;
- étiquettes permutées/corpus permuté/unigramme → chutes mesurées (1,0/0,8074/0,6667) ;
- proposition non qualifiée ou modifiée après qualification → jamais exécutée ;
- audit altéré/supprimé/inséré/réordonné/remplacé → détecté (8/8) ;
- requête/index corrompus, export/import altéré, rôle blanc → refusés, aucune mutation.

## Ce qui pourrait le rendre faux

- B13-T15/gold humain absents : C4 est entraîné sur corpus synthétique/jouet ; la tête DRVM
  torch (parité 1,7e-5) n'est pas dans le binaire Rust ; le décodeur reste hybride gabarit+COPY
  (non full neural) ; pas de générateur libre ;
- corpus jouet : 3 classes, 3 sources, variantes dérivées du registre fermé ; 12 actions = 9
  labels sémantiques ; 5 familles ≠ 6 actes ; résultats 1,0 fragiles ;
- pré/postconditions C2/C6 déclaratives (C2d exécutable en cours, pas de preuve formelle) ;
- audit local 0600/flock avec HMAC/ancre + **signature Ed25519 + rotation** ; limites : clé privée
  hors ligne/HSM, révocation/CRL non gérée ; FUSE ABI x86_64/glibc ctypes ; pas de compression
  revendiquée.

## Étapes

1. ✅ vagues 1–6 : C1, C2, C3, C4, C5, C6 + parcours + porte + audit propriétés + corrections A1–A3 ;
2. ✅ vague 7 : C6d HMAC/ancre externe (13 tests), C3d corpus réel 90 docs/540 surfaces (7 tests), C2d contrats exécutables 211 contrôles (10 tests) ; porte 93 tests ; backlog I13 créé ;
3. ✅ vague 8 post-torch : PyTorch C4 CUDA (8 tests), tête DRVM torch (6 tests, parité 1,7e-5), décodeur appris (6 tests, négatif), signature Ed25519+rotation (15 tests) ; porte 115 tests ;
4. ✅ vague 9 : gold de référence T15/B13 non humain (1 014 items, humain=false, protocole) + I13 mesurée ; porte 124 tests ; 701 tests interaction ; limites nommées : gold humain T15/B13, ACME, HSM/révocation, tête native dans le binaire DRVM, qualité du décodeur appris ;
5. ✅ vague 10 (18/12) : A6.2 routage appris **÷2** vs top-2 / **÷8** vs dense (PPL 32,30 vs 35,99 ; **÷10 non atteint**, 30B non relancé) ; décodeur hybride gabarit+COPY **180/180** exact (libre 0/180, ablation 0,0 ; non full neural) ; DRVM renforcé **0,6296** vs NB 0,80 (négatif) ; **porte 128 tests**, 713 tests interaction ; limites : gold humain T15/B13, ACME/HSM, A6.2 ÷10/30B, décodeur hybride, tête DRVM hors Rust.

## Documents à écrire

- plan : [`../interlingua-6-chantiers.md`](../interlingua-6-chantiers.md) ;
- synthèse/reports : `reports/rapport-interlingua-*.md` et `reports/interlingua-*.json` ;
- état/roadmap : `docs/pilotage/en-cours.md`, `docs/pilotage/roadmap.md`.

## Voir aussi

- [Programme I](../programme-i.md) · [Roadmap](../roadmap.md) · [Programme I dans la roadmap](../roadmap.md) · [Backlog](index.md)
- [Contrat adaptateurs I12](../../implantation/adaptateurs-i12.md) · [Socle I06](I06-socle-semantique.md)
- [Synthèse du 17/12](../../../reports/rapport-journee-17-12.md) · [Rapport A6.2 HC](../../../reports/rapport-a6.2-hc.md)
