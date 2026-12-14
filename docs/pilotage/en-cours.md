# En ce moment

**Mis à jour : 2026-12-14, 18 h 02 HNE (A6.2 **clos** ; **N6.6f** 11/11 ; **critère v2** : q28 refusé d'une règle ; **N4.9** : 35/40 tenus ; matériel : **3/4 JTAG** (`1-3.2` câble), **3 cartes saines** (`1-3.1`, `1-3.3`, `1-3.4` en 0xA5A501E6), **0/2 liens** ; NIC x8, 2 ports 40G ; **1 069 f. / 1 553 JSON**)**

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
- **Ce que font les autres** : rien (session unique).
- **Prochaine action** : préparer N2/N4 pour 19 h 30.
- **Bloquants** : aucun.
- **Journal** : [la session](../../journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/).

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

**N4.9 (14/12) — consignes courtes.** Mots tenus : **35/40** préfixe au 142 M, **27–31/40** au 34 M pré-entraîné (base 0/40) ; **exact 0/40** (sans jeton de fin) ; échecs accentués (`île`) ([fiche](../../reports/rapport-n4-consignes-142m.md)).

**N — critère palier 1 v2 (14/12).** Pré-enregistré ; **q28 142 M refusé d'une règle** (boucle 8 o, 1/3), **73 M de deux**, **34 M de trois** ; contrôles refusés ; q28 V14 **0,681**, ciment **0,595**, 3/3 GV ([fiche](../../reports/rapport-palier1-critere.md)).

**N6.6f — le moteur exécute les blocs RSN (14/12).** `drvm_infere.py --rsn-blocs identite,flou` rend un document **valide**, **identique au codec** (`4cfe5c19…`) ; mélange : produit conservé, hash changé ; **11/11 contrôles** (`RSN_BLOC`, `RSN_HASH`, code 3) ; `porte-rsn` **8 cas** ([fiche](../../reports/rapport-rsn-blocs.md)).

**A5.4 — 3/4 JTAG, 3 cartes saines, lien down (14/12).** **3/4** FT232H (`1-3.1`, `1-3.3`, `1-3.4`) ; `1-3.2` échoue sur le port 2 du hub (« câble ? »). Les **3 cartes joignables sont saines** : `1-3.1`, `1-3.3`, `1-3.4` = **0xA5A501E6** (TX stable ; `1-3.1` débloquée). NIC **carrier 0** (down/up, forçage 40G : rien) ; optique `p6p1` **2/4**, `p6p2` **3/4**. Reste : câble `1-3.2`, sens **NIC→FPGA**, **DAC/CDR**. [USB](../../reports/rapport-usb-4-liens.md) · [NIC](../../reports/rapport-nic-40g-hauru.md) · [40G](../../reports/rapport-ring-40g-phy.md).

**N6.3 (04/12).** Le chef `v14` pré-entraîné sur l'anglais prédit la signature depuis le français : **+0,390** (7 dhātu), **+0,357** (14 atomes), p 0,005 ; mélangé −0,116 ([fiche](../../reports/rapport-chef-v14-3b.md)).

**N5-contenu (04/12).** 16 classes : **0,725/0,156/0,075** (k=1/2/4) à 0,5B ; tampon **0,392** ; 3B **0,977/0,281** ; mots réels **0,818/0,193** ([fiche](../../reports/rapport-memoire-contenu.md)).

**N5-k (04/12).** **r 0,891/0,593/0,125/0,084** (k=1/2/4/8) ; LoRA k=2 **0,791** ; tampon **0,945** ; le R² publié était l'**échelle** ; **la taille n'achète pas la mémoire** (3B **0,663** comme 0,5B 0,618) ([fiche](../../reports/rapport-memoire-horizon.md) · [scala](../../reports/rapport-memoire-scala.md)).

**R2.1 — la désambiguïsation se joue sur la séparation des concurrents (04/12).** Concurrents **adjacents** **100 %**, **absents** **94,4 %**, **séparés** **4,4 %** (proche) / **83,4 %** (loin) ; un **filtre d'entités** classique fait **88,3 %** à **118 jetons** sans oracle (deux graines ; **1,000** au 0,5B) contre **10,0 %** au document entier ([fiche](../../reports/rapport-r21-gist.md)).

**N6.7 — le pont tient en français (03/12).** 319 observables, **0,4671** contre 0,1557 (p 0,0012) sans décomposeur anglais ; clés sales **0,3539** (p 0,0175), couverture 3,9 % ([fiche](../../reports/rapport-pont-dhatu-v14-fr.md)).

**N6.2 (3B, 03/12).** **7 dhātu** dans `z` (R² **+0,239**, p 0,001, L30, FR→EN) ; table **14 → 7** bat 400 regroupements dès L12 (p 0,0025–0,055) ; **14 atomes** partiels (+0,110) ([fiche](../../reports/rapport-sonde-atomes-3b.md)).

**A6.2 — le flux (01/12).** Sur le 0,53 Go, une passe de 128 jetons **écrit 16,6 Mo** et **lit 502,7 Mio** ; la trace ne change pas la PPL (22,7321). Le joint experts du 30B est **1,097 Go/jeton** **en RAM**. [Fiche](../../reports/rapport-flux-a6.2.md).

**A6.2 — le temps, les octets, la coupe (14/12, clos).** `--chrono-couches` : dense **plat et reproductible** (0,5B r **0,97**, 23/24 à ±2 % de **1,096 ms/jeton**, L0 **+15,5 %**, MLP **84,6 %** ; Qwen3-0.6B 27/28, MLP **61,4 %** ; Q4_0 23/24, **20 % plus lent**) ; 30B : **le cache d'abord** (1 117 → 232 ms/jeton), profil **reproductible à 32 jetons** (r **0,84**, MLP r **0,96**). `--compte-experts` : **1,097 Go/jeton** mesuré, **0,773 au lot 4**, indépendant du cache. La coupe **12+12 = 24 à +0,4 %** (14+14 sur Qwen3 **+2,45 %**), frontière **3 584 / 4 096 o/jeton** ; **trace v3** : **2,12 %** du fichier (3,12 % avant), **+0,12 %** de PPL ; **lot 32** : **×1,64** de temps, **÷4,4** de flux (**0,247 Go/jeton**), **−0,03 %** de PPL ; non-équivalence **1,90 %** sur la **coupe 0:12**. [chrono](../../reports/rapport-chrono-couches.md) · [experts](../../reports/rapport-compteur-experts.md) · [coupe](../../reports/rapport-frontiere-coupe.md) · [trace](../../reports/rapport-trace-v3.md) · [placement](../../reports/rapport-placement-lot.md).
**Palier 1 (01/12).** Le 73,4 M **bat le 34 M** (V14 0,715/0,539 contre 0,188/0,067) mais **0/3 de cohérence** ; la **porte propre** est **2,7856** ; le corpus « vérifié » est **faux 3/11** ; **13 paires** de livres.

**OCR — le lot des « textes courts » est vide (01/12).** 645 documents ré-OCRés : **0 atteint 50 car.** (520 à 0) ; **seuil 50 inchangé**. [Fiche](../../reports/rapport-ocr-seuil.md).

**Phase D — le RAG (30/11).** 50 questions : retrieval@3 **70 %**, réponse@1 **60 %**, citation@1 **58 %**, fidélité@1 **98 %** ; contenu : **100/84/96 %**, maillon faible le **passage** (22/25) ; FR/DE non acquis, 14 B instable ([fiche](../../reports/rapport-banc-rag.md) · [FR/DE](../../reports/rapport-lexique-de.md)).


**Le modèle local 3–7 B (30/11).** Qwen2.5-3B : **23/24** et **10/10** au dur, 126 tok/s ; le 7B : mêmes scores ; le 3B est recommandé (2,1 Go, 0 $). [Fiche](../../reports/rapport-modele-local.md).

**N6.8 — le banc sémantique (30/11).** Les 14 atomes apparient les traductions des 31 articles de la DUDH : **MRR 0,3475**, **p 0,0001**, **sans mots communs** ; le lexical tombe de 0,842 à 0,235. [Fiche](../../reports/rapport-banc-semantique.md).

**N6.7 (29/11).** Table 14 → 7 : anglais **0,403** (p 0,0008), 7 textes OCR **0,511** (p 0,0005), **gelée** (`737a72d6…`) ([fiche](../../reports/rapport-pont-dhatu-v14.md)).

## Les chiffres de l'état

> Vérifié par `tools/revue_documentation.py`.

| invariant | valeur | contrôle |
|---|---|---|
| portes | **98** (dont `porte-chrono-couches` le 14/12) | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **1069** / **1553** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **138** (hors archive et README) | `docs/**/*.md` |
| coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
| sessions / mandats | **voir l'outil** | `python3 tools/audit_sessions.py` |
| dernière passe | **14/12 4 h 46** : passe **complète** — **96/98**, 2 rouges **tolérées** (`indice` 845 s, `melange` 105 s) ; `porte-chrono-couches`, `sessions` et `vision` **vertes** | `work/portes/nuit-finale/registre.txt` (local) — lire `awk '$1 ~ /^porte-/ && $2'` |

## Les chantiers et leurs bloquants

**Dépendances** : [le graphe](backlog/dependances.md) ; cette table ne garde que les **bloquants
externes** et la **prochaine action**.

| chantier | ligne ouverte | bloquant (ressource) | prochaine action |
|---|---|---|---|
| **A — le moteur** | **A6.2** | A3.4 (Colab) ; A5.4 (rig+ring) | **A6.2** : chronomètre par couche + compteur HC ; **A5.4** : **3/4 JTAG** (`1-3.2` : câble/port hub) ; `1-3.3`/`1-3.4` saines, `1-3.1` TX arrêté ; **carrier 0** ; reste la **voie 1** du design, le **sens NIC→FPGA** et le **DAC/CDR** |
| **B — l'intelligence** | **B13** | B1.5 (corpus) ; B10.3 (encodeur) ; J4 (décision humaine) | **le gold B13** ; la politique DRVM/native ; **J4** |
| **N — le natif** | **N2, N4** | aucun (N5 gelé par choix) | **N6.6f fait** (11/11 ; reste `rsn`, Rust, v14) ; **critère v2** mesuré (q28 refusé d'une règle) ; **le palier 1** ; la porte propre (0,29) ; **N4.9** : 35/40 tenus (préfixe), **arrêt non appris** |
| **R — le lecteur** | **J4** | J4 (décision humaine) ; Panini (26 signatures) ; R4.4 (vérité humaine des scans) | **J4** ; Panini ; R2/R3 attendent N5/N4 |
| **C1** **C2** **C3** **C4** **C5** **C6** **C7** | hors graphe (transférés au journal) | aucun (hors plan) | — |
| **Backlog — graphe** | **37 fiches, 43 arêtes, 3 à la frontière** | — (1 ligne sans fiche) | `verifie_backlog.py` |


## Ce qui reste

**N6.7** : la table est **gelée et committée avant les runs** (sha256 `737a72d6…`) et le pont est
mesuré sur **7 textes OCR anglais** (0,511, p 0,0005) — reste la déclaration par un **tiers** et les
OCR **français** (décomposeur anglais). **Listes** : clos — la qualité suit le **pas d'apprentissage** (~5,5e-4 ; au-dessus, le dense diverge) ; le format vit par le **bus**.
**N** : un run `--compteur-suite` ; la porte propre (0,29) ; N4 ; N6.6f **fait** (reste section `rsn`, moteur Rust, chef `v14`).
**A** : A2.6, A3.4, A5.4 (**voie 1 + DAC/CDR**), A6.2 **clos** (le HC : négatif nommé, pas de V4.1 local).
**R** : la décision de routage du tagger (option b) ; J4 — l'or de rôles mesuré (second annotateur **0,71**, adjudication à faire).
**B** : B13 (gold neuronal) ; B10.3. **Panini** : 26 signatures V14. **L** : la pragmatique, r353.
**D** : 11 livres Wikisource, Gutenberg.
**Publication** : `s/v7` est **en avance** sur `origin/s/v7` ; **pousser** (décision humaine).
**Sessions** : **Listes et Mémoire & pont closes les 13-14/12** ; **5/5** clos le 22/11 ([fiche](../../reports/rapport-cloture-sessions.md)).
**Coût** : le **plein** de l'agent (**89,35 $**) — travail lourd en remisée ; remise du week-end (**169,41 $**).
**Agent local** : Windows (test, ufw, BYOK 4.1), Inkling 2 Mini, session longue, routeur, préemption.

## Les questions ouvertes

- **R1** : **1 024 octets** ? → **R1.2** (3,0107 à octets constants).
- **N2** : **< 2,5** ? → **oui par la fenêtre** : 2,4759 / 2,4373 au grand corpus (1 024, 30 k pas) ; la porte **propre** reste à 2,7856. **Natif × Nipada** : quelle lecture est **exacte** ET **ordonnée** ? → **N6** la réunit (sac + ordre, exacts) ; N6.3a **fait** (lexique consolidé), N6.3b4 **négatif** ; la suite : le **palier 1**, la **porte propre**.
- **A5.4** : **3/4 JTAG** ; la **voie 1** du design et le **sens NIC→FPGA** tiennent-ils ? → le **DAC/CDR** tranche ; le **sens A/B** des AOC et **Slot2_CPU2** pour la labo.
- **Coût** : la **remise du week-end** est-elle réelle ? → sans elle, la borne est **169,41 $** au lieu de **149,03 $**.
- **Pensée** : l'**absence** est-elle annotable ? → le **v0 suivant** tranche ; la v3 sépare les cinq rôles (**18/18**) mais le gold v2 reste à **20/46** ; J4 suit.

## La carte

- Méthode : [contexte](../methode/contexte.md) · [continuité](../methode/continuite.md) ·
  [résultats](../methode/resultats.md) · [portes](../methode/portes.md) · plan : [roadmap](roadmap.md) ·
  [semaine 2](semaine-2.md) · [backlog](backlog/index.md) · preuves : [reports/](../../reports/) ·
  [journal/](../../journal/).
