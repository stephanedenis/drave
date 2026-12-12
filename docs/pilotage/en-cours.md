# En ce moment

**Mis à jour : 2026-12-11, 8 h 55 HNE (matériel : **MAC/PCS 40G construit** — 18 366 cellules, **trois bitstreams**, **4/4** cartes programmées, **0/2 liens** ; NIC x8, 2 ports 40G ; 909 f. / 1 393 JSON)**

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

### Session `9a4f27c3-962c-4b60-9791-7e76d8074ba6` — Mémoire & pont *(actif)*

- **Id** : `9a4f27c3-962c-4b60-9791-7e76d8074ba6` — [`plan.md`](../../journal/sessions/9a4f27c3-962c-4b60-9791-7e76d8074ba6/plan.md).
- **Rôle** : **Mémoire & pont** — l'usage (N5 → R2.1) et la profondeur du pont dhātu (N6.7, N6.2).
- **Plan** : N5-k (la courbe en k), N6.7-fr (le pont français), N6.2-3B (la sonde des atomes), R2.1 (le gist).
- **Ambition** : relier **ce que le réseau peut lire** et **ce qu'il utilise** : la courbe en k de la mémoire
  de travail, et le pont sur une langue que le décomposeur ne couvre pas.
- **Stratégie** : N5-k (GPU0) ; le pont français (CPU) ; la sonde des atomes sur un 3B (GPU1) ; R2.1 si le temps.
- **Objectif final** : trois fiches, trois JSON, une ligne d'état par résultat, portes vertes, un commit par résultat.
- **Fait** : le **pont FR** (0,4671 contre 0,1557, p 0,0012 ; 319 observables) et la **sonde 3B** (7 dhātu R² +0,239, p 0,001 ; la table bat les regroupements au hasard dès L12) — fiches en cours.
- **Ce qu'elle fait** : la courbe en k, puis les couches du LoRA.
- **Ce que font les autres** : A6.2 (le flux) ; N (le palier 1) ; R (J4).
- **Prochaine action** : la courbe en k (1, 2, 4, 8, 16), gelé + entraîné, contrôle à cibles mélangées.
- **Bloquants** : aucun (GPU libre, modèles locaux).
- **Journal** : [la session](../../journal/sessions/9a4f27c3-962c-4b60-9791-7e76d8074ba6/).

### Session `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Listes, l'adressage des poids *(en pause ; en clôture)*

- **Id** : `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — [`plan.md`](../../journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md).
- **Rôle** : **Listes** — quel code d'adresses pour un poids, après A5/A6. **Plan** : A5 et N.
- **Ambition** : un codec mesuré en bits exacts. **Stratégie** : le codec, puis le banc, puis la nuit.
- **Objectif final** : la liste la moins chère à qualité égale, et le code qui la lit.
- **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **`liste-h` dans DRVM** (codec, décodeur **Rust** ; parité **1,4·10⁻⁴**) ; non-FFN quantifié **3,61 Mo** ; sortie **0,952**/**0,971** ; **alerte** : 73 M ne reproduit pas son PPL — [fiches](../../reports/rapport-listes-huffman.md), [moteur](../../reports/rapport-drvm-listes.md), [alerte](../../reports/rapport-alerte-ppl-73m.md).
- **Ce qu'elle fait** : le codec, le banc, la porte.
- **Ce que font les autres** : N (le palier 1) ; A (A2.6) ; R0.7 (J4).
- **Prochaine action** : **clore la session** — la ligne est close (le pas décide, le format vit par le bus) ; le codec et la parité sont faits.
- **Bloquants** : heartbeat à rafraîchir. **Journal** : [la session](../../journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/).

**Coût** (`a9775987…`, en pause) : **1 005×**, 149,03 $ DSH contre 0,148 $ professeur ; prochaine : Windows, Inkling 2 Mini. [plan](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md).

## Ce qui est en cours

**A5.4 — refclk 644 vivant (11/12).** e40 : **tls=0** ; Qsys : **séquences** et **carte** ; 125 MHz morte ; **`enable_mif=0`**, **`reconfig_mif_read=0`** ; **wrapper édité**, MIF **active** ; **UIF décodé** : LCH/OFFSET/DATA (séquence) ; **MIF read-only** ; **UIF sur `reconfig_mgmt[2:0]`**, `reconfig_mif_*` = stream. Reste : NIC, AOC, 9/9, 4/4.
[40G](../../reports/rapport-ring-40g-phy.md).
[NIC](../../reports/rapport-nic-40g-hauru.md) · [rig](../../reports/rapport-rig-acces-jtag.md) · [40G](../../reports/rapport-ring-40g-phy.md).

**N6.3 — le chef `v14` transfère (04/12).** Entraîné sur les états **anglais** d'un 3B, il prédit la signature V14 depuis les états **français** : **+0,390** (7 dhātu), **+0,357** (14 atomes), p 0,005 ; l'appariement mélangé tombe à −0,116 — c'est l'**article**, pas le thème ([fiche](../../reports/rapport-chef-v14-3b.md)).

**N5-contenu — la mémoire d'un jeton (04/12).** 16 classes : **0,725** (k=1), **0,156** (k=2), **0,075** (k=4) à 0,5B ; tampon **0,392** ; 3B **0,977** / **0,281** ; mots réels **0,818** / **0,193** ([fiche](../../reports/rapport-memoire-contenu.md)).

**N5-k — l'écho de la mémoire (04/12).** **r 0,891** (k=1), **0,593** (k=2), **0,125** (k=4), **0,084** (k=8) ; LoRA k=2 **0,791** ; tampon **0,945** ; le R² publié était l'**échelle**, pas le signal. **La taille n'achète pas la mémoire** : à gain calibré, le 3B lit **0,663** comme le 0,5B (0,618) ([fiche](../../reports/rapport-memoire-horizon.md) · [scala](../../reports/rapport-memoire-scala.md)).

**R2.1 — la désambiguïsation se joue sur la séparation des concurrents (04/12).** Concurrents **adjacents** **100 %**, **absents** **94,4 %**, **séparés** **4,4 %** (proche) / **83,4 %** (loin) ; un **filtre d'entités** classique fait **88,3 %** à **118 jetons** sans oracle (deux graines ; **1,000** au 0,5B) contre **10,0 %** au document entier ([fiche](../../reports/rapport-r21-gist.md)).

**N6.7 — le pont tient en français (03/12).** 319 observables, **0,4671** contre 0,1557 (p 0,0012) sans décomposeur anglais ; clés sales **0,3539** (p 0,0175), couverture 3,9 % ([fiche](../../reports/rapport-pont-dhatu-v14-fr.md)).

**N6.2 (3B) — les atomes sont dans un 3B (03/12).** Les **7 dhātu** sont dans `z` (R² **+0,239**, p 0,001, L30, FR→EN) ; la table **14 → 7** bat **400** regroupements dès L12 (p 0,0025–0,055), pas à L0 ; les **14 atomes** restent partiels (+0,110) ([fiche](../../reports/rapport-sonde-atomes-3b.md)).

**A6.2 — le flux (01/12).** Sur le 0,53 Go, une passe de 128 jetons **écrit 16,6 Mo** et **lit 502,7 Mio** ; la trace ne change pas la PPL (22,7321). Le joint experts du 30B est **1,097 Go/jeton** **en RAM**. [Fiche](../../reports/rapport-flux-a6.2.md).

**Palier 1 (01/12).** Le 73,4 M **bat le 34 M** (V14 0,715/0,539 contre 0,188/0,067) mais **0/3 de cohérence** ; la **porte propre** est **2,7856** ; le corpus « vérifié » est **faux 3/11** ; **13 paires** de livres.

**OCR — le lot des « textes courts » est vide (01/12).** 645 documents ré-OCRés : **0 atteint 50 car.** (520 à 0) ; **seuil 50 inchangé**. [Fiche](../../reports/rapport-ocr-seuil.md).

**Phase D — le RAG (30/11).** 50 questions « qui a écrit X ? » (3 répétitions, 0 °C, le 3 B) : retrieval@3 **70 %**, réponse@1 **60 %**, citation@1 **58 %**, fidélité@1 **98 %** ; sur 25 questions de contenu : retrieval **100 %**, réponses **84 %**, fidélité **96 %** ; le maillon faible est le **passage** (22/25). Le lexique **FR/DE** n'est pas acquis (MRR 0,1199, p 0,63) ; le **14 B** est instable. [Fiche](../../reports/rapport-banc-rag.md) · [FR/DE](../../reports/rapport-lexique-de.md).


**Le modèle local 3–7 B (30/11).** Qwen2.5-3B : **23/24** et **10/10** au dur, 126 tok/s ; le 7B : mêmes scores ; le 3B est recommandé (2,1 Go, 0 $). [Fiche](../../reports/rapport-modele-local.md).

**N6.8 — le banc sémantique (30/11).** Les 14 atomes apparient les traductions des 31 articles de la DUDH : **MRR 0,3475**, **p 0,0001**, **sans mots communs** ; le lexical tombe de 0,842 à 0,235. [Fiche](../../reports/rapport-banc-semantique.md).

**N6.7 — le pont dhātu × V14 (29/11).** La table 14 → 7 tient en anglais (0,403 contre 0,143, p 0,0008) et sur 7 textes OCR (0,511 contre 0,150, p 0,0005) ; la table est **gelée** (sha256 `737a72d6…`). [Fiche](../../reports/rapport-pont-dhatu-v14.md).

## Les chiffres de l'état

> Vérifié par `tools/revue_documentation.py`.

| invariant | valeur | contrôle |
|---|---|---|
| portes | **97** (dont `porte-rsn` le 27/11 et `porte-lexique` le 28/11) | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **949** / **1433** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **138** (hors archive et README) | `docs/**/*.md` |
| coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
| sessions / mandats | **voir l'outil** | `python3 tools/audit_sessions.py` |
| dernière passe | **04/12 14 h 52** : passe **complète** — **95/97**, 2 rouges **tolérées** (`indice`, `melange`) ; `sessions` rejouée **verte**, `vision` **verte** | `work/portes/nuit-full/registre.txt` (local) — lire `awk '$1 ~ /^porte-/ && $2'` |

## Les chantiers et leurs bloquants

**Dépendances** : [le graphe](backlog/dependances.md) ; cette table ne garde que les **bloquants
externes** et la **prochaine action**.

| chantier | ligne ouverte | bloquant (ressource) | prochaine action |
|---|---|---|---|
| **A — le moteur** | **A6.2** | A3.4 (Colab) ; A5.4 (rig+ring) | **A6.2** : chronomètre par couche + compteur HC ; **A5.4** : **licence faite (07/12)**, **M1 calculé (4,40 Mo)**, **NIC installée (10/12, x8, 2×40G, câblée B)**, **G3 la PHY 40G** (`ring_phy`), le **ring**, le **bus matériel** |
| **B — l'intelligence** | **B13** | B1.5 (corpus) ; B10.3 (encodeur) ; J4 (décision humaine) | **le gold B13** ; la politique DRVM/native ; **J4** |
| **N — le natif** | **N2, N4** | aucun (N5 gelé par choix) | **le palier 1** (corpus épinglé) ; la porte propre (0,29) |
| **R — le lecteur** | **J4** | J4 (décision humaine) ; Panini (26 signatures) ; R4.4 (vérité humaine des scans) | **J4** ; Panini ; R2/R3 attendent N5/N4 |
| **C1** **C2** **C3** **C4** **C5** **C6** **C7** | hors graphe (transférés au journal) | aucun (hors plan) | — |
| **Backlog — graphe** | **37 fiches, 43 arêtes, 3 à la frontière** | — (1 ligne sans fiche) | `verifie_backlog.py` |


## Ce qui reste

**N6.7** : la table est **gelée et committée avant les runs** (sha256 `737a72d6…`) et le pont est
mesuré sur **7 textes OCR anglais** (0,511, p 0,0005) — reste la déclaration par un **tiers** et les
OCR **français** (décomposeur anglais). **N6.6d** : la **parité Rust** de la porte RSN est un chantier à part — `drave-core` est **std-seul** (aucune dépendance, par choix) ; il faut y porter un **SHA-256** et un **grand entier** purs, plus le JSON canonique : multi-heures, à planifier.
**Listes** : clos — la qualité suit le **pas d'apprentissage** (~5,5e-4 ; au-dessus, le dense diverge) ; le format vit par le **bus**.
**N** : un run `--compteur-suite` ; la porte propre (0,29) ; N4.
**A** : A2.6, A3.4, A5.4 (**G3 d'abord**), A6.2.
**R** : la décision de routage du tagger (option b) ; J4 — l'or de rôles mesuré (second annotateur **0,71**, adjudication à faire).
**B** : B13 (gold neuronal) ; B10.3. **Panini** : 26 signatures V14. **L** : la pragmatique, r353.
**D** : 11 livres Wikisource, Gutenberg.
**Publication** : `s/v7` est **en avance** sur `origin/s/v7` ; **pousser** (décision humaine).
**Sessions** : **5/5** clos le 22/11 ([fiche](../../reports/rapport-cloture-sessions.md)).
**Coût** : le **plein** de l'agent (**89,35 $**) — travail lourd en remisée ; remise du week-end (**169,41 $**).
**Agent local** : Windows (test, ufw, BYOK 4.1), Inkling 2 Mini, session longue, routeur, préemption.

## Les questions ouvertes

- **R1** : **1 024 octets** ? → **R1.2** (3,0107 à octets constants).
- **N2** : **< 2,5** ? → **oui par la fenêtre** : 2,4759 / 2,4373 au grand corpus (1 024, 30 k pas) ; la porte **propre** reste à 2,7856. **Natif × Nipada** : quelle lecture est **exacte** ET **ordonnée** ? → **N6** la réunit (sac + ordre, exacts) ; N6.3a **fait** (lexique consolidé), N6.3b4 **négatif** ; la suite : le **palier 1**, la **porte propre**.
- **A5.4** : **NIC installée** (x8, 2 × 40G, 2/2 down) ; **la PHY 40G tient ?** → `ring_phy` sur 2 cartes + DAC ; le **sens A/B** des AOC et **Slot2_CPU2** pour la labo.
- **Coût** : la **remise du week-end** est-elle réelle ? → sans elle, la borne est **169,41 $** au lieu de **149,03 $**.
- **Pensée** : l'**absence** est-elle annotable ? → le **v0 suivant** tranche ; la v3 sépare les cinq rôles (**18/18**) mais le gold v2 reste à **20/46** ; J4 suit.

## La carte

- Méthode : [contexte](../methode/contexte.md) · [continuité](../methode/continuite.md) ·
  [résultats](../methode/resultats.md) · [portes](../methode/portes.md) · plan : [roadmap](roadmap.md) ·
  [semaine 2](semaine-2.md) · [backlog](backlog/index.md) · preuves : [reports/](../../reports/) ·
  [journal/](../../journal/).
