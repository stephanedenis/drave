# En ce moment

**Mis à jour : 2026-12-16, 16 h 45 HNE (**programme I** 10 mesurées + I09/I12 partiels + A3/A4 ; **N1 neural q28** 100 % aléatoire / 99,28 % lexical ; **naturel** F1 0,295/0,395, critère non atteint ; N1 réel 28/64 ; N6.6f 11 cas ; critère v3 2/3 ; N4.9 35/40 ; N2 2,6835 ; **1 099 f. / 1 583 JSON**)**

> **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
>
> **Comment lire.** Identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
>
> **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire. Les autres
> rendent un **diff** (voir [continuité](../methode/continuite.md)).

## Sessions en cours

> Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
> [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
> `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
> le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pause`.
>
> **Règle 11** : serveurs locaux arrêtés ; professeurs par l'**API DeepSeek** ; GPU à Drave.

### Session `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — Travaux non-FPGA *(active)*

- **Id** : `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — [`plan.md`](../../journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md).
- **Rôle** : **N6.6f + nuit non-FPGA** — blocs RSN par le moteur, puis N2/N4.
- **Plan** : N6.6f (fait) ; préparer la nuit non-FPGA.
- **Ambition** : que le moteur exécute le contrat RSN, pas un script à côté.
- **Objectif final** : un run de nuit non-FPGA lancé.
- **Stratégie** : une seule implémentation (`rsn_blocs`), porte, fiche.
- **Ce qu'elle fait** : N6.6f livré (11/11, porte 8 cas) ; prépare la nuit.
- **Ce que font les autres** : `e860c41f` (programme I), territoires disjoints.
- **Prochaine action** : journée du 15/12 (plan dans `plan.md`) — N2 contrôles 142 M, N4 arrêt, critère v3, N6.6f suite, A8.3, D.
- **Bloquants** : aucun.
- **Journal** : [la session](../../journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/).

### Session `e860c41f-001c-405e-9c7f-5fa3ae4d492b` — Programme I *(active)*

- **Id** : `e860c41f-001c-405e-9c7f-5fa3ae4d492b` — [`plan.md`](../../journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md).
- **Rôle** : **Programme I** — formats, actions, interactions, socle sémantique neutre (Panini-FS).
- **Plan** : charte [`programme-i.md`](programme-i.md) · plan [`plan-interactions.md`](plan-interactions.md) · 12 fiches I01–I12.
- **Ambition** : formats et actions = surfaces comme les langues.
- **Stratégie** : classique, zéro dépendance ; Panini-FS = socle neutre ; natif après corpus/A-B.
- **Objectif final** : I0–I3 livrés et mesurés.
- **Ce qu'elle fait** : I01–I08, I10, I11 mesurés ; I09/I12 partiels ; A29 [200/200](../../reports/rapport-i10d-concurrence.md) · A39 [13/13](../../reports/rapport-i10e-securite.md) · A1–A280 faits, [synthèse vague 2](../../reports/rapport-vague2-programme-i.md).
- **Ce que font les autres** : `5bfd42e1` poursuit N2/N4/N6.6f et FPGA.
- **Prochaine action** : A5 vérification finale et clôture (puis repli A6–A8 si temps).
- **Bloquants** : aucun (B13 gold de pensée T15 pour I09, Panini-FS Q9 pour I12).
- **Journal** : [la session](../../journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/).

### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût & agent local *(en pause)*

- **Id** : `a9775987-49a7-4c03-82b1-375e8f0c5e03` — [`plan.md`](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md).
- **Rôle** : **Coût** — les deux usages de DeepSeek, la fenêtre, l'agent local.
- **Plan** : règle 12, deux compteurs, agent local (Windows, session longue, routeur, préemption).
- **Ambition** : le prix d'une tâche en deux lignes ; la nuit n'est plus « gratuite » par convention.
- **Stratégie** : mesurer, corriger la règle, porter l'agent local sur Windows.
- **Objectif final** : deux compteurs, une règle de nuit explicite, une fiche chiffrée avec contrôle.
- **Ce qu'elle fait** : rien — **en pause** (Windows manque).
- **Ce que font les autres** : N (le palier 1) ; R (J4).
- **Prochaine action** : **Windows** (test, ufw, BYOK 4.1) ; session longue, routeur, préemption.
- **Bloquants** : une machine Windows.
- **Journal** : [la session](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/).

## Ce qui est en cours

**Programme I — les interactions (16/12).** 10 mesurées + I09/I12 partiels : I01 [144/144](../../reports/rapport-i01-formats.md) · I02 [12/12, 8/8](../../reports/rapport-i02-actions.md) · I03 [36](../../reports/rapport-i03-interaction.md) · I05 [9/9](../../reports/rapport-i05-modules.md) · I10 [12/12, 15/15](../../reports/rapport-i10-interfaces.md) · I11 [12/12](../../reports/rapport-i11-cas-usage.md) · I04 [10/10](../../reports/rapport-i04-executeur.md) · I06 [10/10](../../reports/rapport-i06-socle.md) · I07 [12/12](../../reports/rapport-i07-corpus-interactions.md) · I08 [4→1, 8/8](../../reports/rapport-i08-promotion.md) · I09 [partiel](../../reports/rapport-i09-natifs-multisurfaces.md) · I12 [partiel](../../reports/rapport-i12-adaptateurs.md) · A3 [60/5](../../reports/rapport-i07-robustesse.md) · A4 [27/27](../../reports/rapport-i10b-parite-etendue.md).

**Modèle natif à 3 niveaux (15/12).** N1/N2/N3 fonctionnels : 22/22, porte 99, miroir réel 28/64 ([fiche](../../reports/rapport-modele-natif-3-niveaux.md)).

**N1 neural q28 (15/12).** Gabarits : **100 %** aléatoire (1000/1000), **99,28 %** lexical (1382/1392), bout en bout 400/400, gabarit tenu 83,5 %, hors gabarits 1–3/61 ; QA neural 15 % vs N3 100 % ([fiche](../../reports/rapport-n1-neural.md)).

**N1 surface réelle (15/12).** 64 phrases : neutre 61/64, **miroir 28/64** (négatif), fuite langue 100 % ([fiche](../../reports/rapport-n1-surface.md)).

**N1 neural naturel (16/12).** Critère **non atteint** : F1 **0,295** (littérature 500) / **0,4375** (61 réelles), exact 5,2–14,75 %, parse 95–99,6 % ; meilleur compromis init gabarits+mélange : 9/61, F1 0,431, gabarits 97,5/97,5 % ; **N1 classique reste défaut** ([fiche](../../reports/rapport-n1-neural-naturel.md)).

**N6.6f (15/12).** `--rsn-entree` = document Python **octet pour octet** (3 articles, **16/16**), `porte-rsn` **11 cas**, `cargo test` **167** ([fiche](../../reports/rapport-rsn-manifeste-rust.md)).

**A8.3e (15/12).** Lots 1/2/4/8 = **61,9920** (Q8_0), **47,3769** (Q4_0), écart **0,00 %** ; A8.3 opt-in ([fiche](../../reports/rapport-a83e-lot.md)).

**D — traductions (15/12).** 3/4 vérifiées (DE : Métamorphose, Orgueil, Frankenstein) ; **Dracula FR bloquée** ; candidates sous `work/` ([fiche](../../reports/rapport-livres-traductions-restantes.md)).

**N4.10 — split par règle (15/12).** 2 règles vues (1 000 paires) : **20/20** et **98/98 exacts** sur elles ; **2 règles tenues : 0/20 et 0/98** (zéro-shot) ; toutes règles 16/20, 19/20, 98/98 ([fiche](../../reports/rapport-n4-10-split-regles.md)).

**N2 — porte propre (15/12).** **2,6835** (test 2,7368 ; reste **0,1835**) ; contrôles : 142 M aléatoire 2,9612, lr 2e-4 2,8170, 34 M 2,7551, 73 M 2,8533/2,9303 ; le **prior q28** porte le gain ([fiche](../../reports/rapport-n2-porte-propre-142m.md)).

**N4.9 — consignes courtes (15/12).** Terminateur `\n` : **exact 35/40** au 142 M (0/40 sans), 28/40 au 34 M ; vus 40/40 ; **règles inédites 0/20** ([fiche](../../reports/rapport-n4-9-terminateur.md)).

**N — critère palier 1 v3 (15/12).** Pré-enregistré ; **q28 142 M PASSE 2/3 graines** (1234, 7 ; 42 : 1 boucle), **73 M et 34 M refusés 0/3**, contrôles refusés ([fiche](../../reports/rapport-palier1-critere-v3.md)).

**A5.4 — 3/4 JTAG, 3 cartes saines, lien down (14/12).** `1-3.1`, `1-3.3`, `1-3.4` = **0xA5A501E6** (`1-3.2` : port 2 du hub, « câble ? »). NIC **carrier 0** ; optique `p6p1` 2/4, `p6p2` 3/4. Reste : câble `1-3.2`, sens **NIC→FPGA**, **DAC/CDR** ([NIC](../../reports/rapport-nic-40g-hauru.md) · [40G](../../reports/rapport-ring-40g-phy.md)).

**R2.1 (04/12).** Adjacents **100 %**, absents 94,4 %, séparés 4,4 % ; filtre **88,3 %** à 118 jetons contre 10,0 % document ([fiche](../../reports/rapport-r21-gist.md)).

**A6.2 — clos (14/12).** Flux : 16,6 Mo écrits et 502,7 Mio lus (0,53 Go), trace sans effet PPL ; experts 1,097 Go/jeton en RAM, coupe 12+12 +0,4 %, trace v3 +0,12 % PPL, lot 32 ÷4,4 ([flux](../../reports/rapport-flux-a6.2.md) · [chrono](../../reports/rapport-chrono-couches.md)).

**Palier 1 (01/12).** Le 73,4 M **bat le 34 M** (V14 0,715/0,539 contre 0,188/0,067) mais **0/3 de cohérence** ; la **porte propre** est **2,7856** ; le corpus « vérifié » est **faux 3/11** ; **13 paires** de livres.

**Phase D — le RAG (30/11).** 50 questions : retrieval@3 **70 %**, réponse@1 60 %, citation@1 58 %, fidélité@1 98 % ; maillon faible le **passage** (22/25) ([fiche](../../reports/rapport-banc-rag.md)).


**N6.7 (29/11).** Table 14 → 7 : anglais **0,403**, OCR 7 textes **0,511** (p 0,0005), **gelée** ([fiche](../../reports/rapport-pont-dhatu-v14.md)).

## Les chiffres de l'état

> Vérifié par `tools/revue_documentation.py`.

| invariant | valeur | contrôle |
|---|---|---|
| portes | **112** (dont les portes I01–I12 + robustesse I07 + parité I10b 16/12) | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **1099** / **1583** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **155** (hors archive et README) | `docs/**/*.md` |
| coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
| sessions / mandats | **voir l'outil** | `python3 tools/audit_sessions.py` |
| dernière passe | **16/12 02 h 27** : passe complète **99/99**, 2 rouges **tolérées** (`indice` 851 s, `melange` 104 s), `porte-tableaux` (page datée du 15/12) **corrigée au 16/12** et rejouée verte ; `porte-trois-niveaux` verte dans la passe | `work/portes/nuit-1612/registre.txt` (local) — lire `awk '$1 ~ /^porte-/ && $2'` |

## Les chantiers et leurs bloquants

**Dépendances** : [le graphe](backlog/dependances.md) ; cette table ne garde que les **bloquants
externes** et la **prochaine action**.

| chantier | ligne ouverte | bloquant (ressource) | prochaine action |
|---|---|---|---|
| **A — le moteur** | **A6.2** | A3.4 (Colab) ; A5.4 (rig+ring) | **A6.2** : chronomètre par couche + compteur HC ; **A5.4** : **3/4 JTAG** (`1-3.2` : câble/port hub) ; `1-3.3`/`1-3.4` saines, `1-3.1` TX arrêté ; **carrier 0** ; reste la **voie 1** du design, le **sens NIC→FPGA** et le **DAC/CDR** |
| **B — l'intelligence** | **B13** | B1.5 (corpus) ; B10.3 (encodeur) ; J4 (décision humaine) | **le gold B13** ; la politique DRVM/native ; **J4** |
| **N — le natif** | **N2, N4** | aucun (N5 gelé par choix) | **modèle natif 3 niveaux** (22/22, porte 99) ; **N1 neural** (gabarits 100 % / 99,28 % ; naturel F1 0,295/0,4375, exact ≤14,75 %, critère non atteint) ; **N6.6f numpy+Rust** (11 cas) ; **critère v3** q28 **PASSE 2/3** ; **N2** **2,6835** ; **N4.9** 35/40 ; **N4.10** 0/20 |
| **R — le lecteur** | **J4** | J4 (décision humaine) ; Panini (26 signatures) ; R4.4 (vérité humaine des scans) | **J4** ; Panini ; R2/R3 attendent N5/N4 |
| **I — les interactions** | **I09, I12 (partiels)** | `torch` absent pour une tête native DRVM ; FUSE/OntoWave/TLS différés | clôture faite 16/12 (repli A6–A8) |
| **C1** **C2** **C3** **C4** **C5** **C6** **C7** | hors graphe (transférés au journal) | aucun (hors plan) | — |
| **Backlog — graphe** | **49 fiches, 65 arêtes, 5 à la frontière** | — (1 ligne sans fiche) | `verifie_backlog.py` |


## Ce qui reste

**N6.7** : table gelée ; reste la déclaration par un **tiers** et les OCR **français**. **Listes** : clos (le pas d'apprentissage décide ; le format vit par le bus).
**N** : modèle natif **3 niveaux** (22/22) ; **N1 neural** gabarits 100 % / 99,28 % ; naturel F1 0,295/0,4375, exact ≤14,75 % (critère non atteint) ; porte propre **0,1835** ; **N4.9** 35/40 ; **N4.10** 0/20 ; critère v3 **2/3** ; N1 réel **28/64**.
**A** : A2.6, A3.4, A5.4 (**voie 1 + DAC/CDR**), A6.2 **clos** ; **A8.3e** défaut à trancher.
**I** : dix fiches mesurées (I01–I08, I10, I11), I09/I12 partiels ; 494 tests, 13/13 portes I, synthèse vague 2.
**R** : la décision de routage du tagger (option b) ; J4 — l'or de rôles mesuré (second annotateur **0,71**, adjudication à faire).
**B** : B13 gold de pensée (à définir, T15) ; T132/T133 ; B10.3. **Panini** : 26 signatures V14. **L** : signature V14 des 21 langues.
**D** : 3/4 traductions DE vérifiées à intégrer ; **Dracula FR bloquée**.
**Publication** : `s/v7` en avance sur `origin/s/v7` ; **pousser** (décision humaine).
**Sessions** : Listes et Mémoire & pont closes (13–14/12) ; **5/5** clos le 22/11.
**Coût** : plein agent **89,35 $** (remise week-end **169,41 $**). **Agent local** : Windows (ufw, BYOK 4.1), session longue, routeur, préemption.

## Les questions ouvertes

- **R1** : **1 024 octets** ? → **R1.2** (3,0107 à octets constants).
- **N2** : **< 2,5** ? → **oui par la fenêtre** : 2,4759 / 2,4373 au grand corpus (1 024, 30 k pas) ; la porte **propre** reste à **2,6835** (142 M q28 ; manque **0,1835**). **Natif × Nipada** : quelle lecture est **exacte** ET **ordonnée** ? → **N6** la réunit (sac + ordre, exacts) ; N6.3a **fait** (lexique consolidé), N6.3b4 **négatif** ; la suite : le **palier 1**, la **porte propre**.
- **A5.4** : **3/4 JTAG** ; la **voie 1** du design et le **sens NIC→FPGA** tiennent-ils ? → le **DAC/CDR** tranche ; le **sens A/B** des AOC et **Slot2_CPU2** pour la labo.
- **Coût** : la **remise du week-end** est-elle réelle ? → sinon la borne est **169,41 $** (au lieu de 149,03 $).
- **Pensée** : l'**absence** est-elle annotable ? → le **v0 suivant** tranche ; gold v2 à **20/46** ; J4 suit.

## La carte

- Méthode : [contexte](../methode/contexte.md) · [continuité](../methode/continuite.md) ·
  [résultats](../methode/resultats.md) · [portes](../methode/portes.md) · plan : [roadmap](roadmap.md) ·
  [semaine 2](semaine-2.md) · [backlog](backlog/index.md) · preuves : [reports/](../../reports/) ·
  [journal/](../../journal/).
