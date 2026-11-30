# En ce moment

**Mis à jour : 2026-11-30, 13 h 10 HNE (Phase A : la bibliothèque est **interrogeable** — 16 563 fichiers, **7 335 textes distincts** (9 228 copies, hash), BM25 **MRR 0,8917**, P@5 0,95, 0,3 ms ; le sens ne classe pas ; OCR 0/5→5/5 ; veille testée ; portes 94/96)**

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

### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût, les deux usages de DeepSeek *(en pause)*

- **Id** : `a9775987-49a7-4c03-82b1-375e8f0c5e03` — [`plan.md`](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md).
- **Rôle** : **Coût** — mesurer l'agent (**DSH**) et le **professeur**, corriger la règle de la fenêtre pleine.
- **Plan** : coût.
- **Ambition** : le prix d'une tâche en deux lignes, et la nuit plus jamais « gratuite » par convention.
- **Stratégie** : les traces d'abord, le prix par fenêtre, puis la règle.
- **Objectif final** : deux compteurs, une règle de nuit, des leviers chiffrés.
- **Fait** : **1 005×** — **149,03 $** DSH contre **0,148 $** professeur ; **60 %** au plein tarif ; **56 %** en lecture de cache ; borne haute **169,41 $** ; **règle 12** et **cycle de préparation** ; **5/5** mandats clos (`d916d591`) ; [fiche](../../reports/rapport-cout-deux-usages.md), [JSON](../../reports/cout-api.json).
- **Ce qu'elle fait** : les **deux usages** et les leviers : **−44,67 $** en déplaçant le plein, **−41,9 $** (projection) par un contexte court, la nuit à scripts.
- **Ce que font les autres** : N (le palier 1) ; B13 et R0.7 attendent **J4** et la décision `auto`.
- **Prochaine action** : **Windows** (test, ufw, BYOK 4.1) ; **Inkling 2 Mini** (#1/#2/#3) ; **session longue**, **routeur**, **préemption**.
- **Bloquants** : aucun ; la remise du week-end est à confirmer (borne **169,41 $**).
- **Journal** : [la session](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/).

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

## Ce qui est en cours

**Phase D — le RAG mesuré (30/11 13 h).** **50 questions** « qui a écrit X ? » (gold = l'auteur du
chemin), **3 répétitions** à 0 °C, le 3 B : **retrieval@3 70 %**, **réponse@1 60 %**, **citation@1
58 %**, **fidélité@1 98 %** (le contrôle de citation attrape les noms/chiffres absents), **199 ms**
par question. Le **lexique FR/DE** n'est pas acquis : transfert bge **bloqué** (serveur instable
après 300–6 000 tâches), co-occurrence **négative** (MRR 0,1199, p 0,63). Le **14 B** est **instable** (serveur qui tombe après 6–13 requêtes, `-ngl 99` comme `-ngl 20`). [Fiche RAG](../../reports/rapport-banc-rag.md) ·
[FR/DE](../../reports/rapport-lexique-de.md).


**Le modèle local 3–7 B (30/11 08 h 55).** Sur 24 invites, **Qwen2.5-3B-Instruct Q4_K_M** fait
**23/24 (95,8 %)** et **10/10 au banc dur** à **126 tok/s**, le **7B** **23/24** et **10/10** à 71 tok/s, le **0,5 B** **17/24** (5/10 au dur)
(hallucinations : Brésil « français », Joconde « Monet »…), le 1,5 B distill 10/24 (8/10 au dur). GPU
**2 × RTX 5000 (16 Go)**, démarrage 2 s. **Le 3 B est recommandé** (2,1 Go, 0 $) et l'assistant est **utilisable** : `drave chat-local` (Paris, Victor Hugo, 1802, 391) et le **RAG local** (`--bibliotheque`) répond avec sources (**2 à 4/5 selon la température**, 0 hallucination, 0,6–2,1 s ; la variance est mesurée). [Fiche](../../reports/rapport-modele-local.md) ·
[JSON](../../reports/banc-modele-qwen2.5-3b-instruct-q4_k_m.json).


**N6.8 — le banc sémantique (30/11 00 h 30).** Les **14 atomes** apparient les traductions des **31
articles** de la DUDH (fra/eng) : **cosinus centré MRR 0,3475**, **P@1 0,2581**, **p 0,0001**,
**sans mots communs** (les 57 cognates retirés) ; le **lexical** tombe de **0,842** à **0,235**,
sous les atomes. Les atomes **traversent la langue** au niveau de l'article — le verdict « le sens
ne classe pas » valait pour les **titres** et le **reranking**, pas pour l'appariement
interlingue. [Fiche](../../reports/rapport-banc-semantique.md) ·
[JSON](../../reports/banc-semantique.json).


**Phase A — la bibliothèque interrogeable (29/11 23 h 30).** L'index de termes des **7 335 textes
distincts** (16 563 fichiers signés, **9 228 copies repliées par le hash RSN** ; dont 285 OCR ;
299 329 termes, 4,06 M paires, 29,8 Mo) et la recherche **BM25** : **MRR@10 0,8917**, **P@5
0,95** sur 20 requêtes étiquetées, **0,3 ms** par requête ; le dédoublonnage par le hash **divise
l'index par deux et améliore le MRR** (0,8267 → 0,8917) ; le **bonus de titre** vaut **+0,098** ;
le contrôle négatif rend **0** ; les **285 OCR** passent de **0/5 à 5/5** (MRR 0,9) ; les **accents sont repliés** (4/4 sans accent, MRR 0,875) ; **10 questions réelles : 7/10** pertinentes (les erreurs sont lexicales ; **la non-réponse n'est pas un seuil** (scores réels 7,07–24,85 contre absents 12,30–22,32) ; le **sens ne classe pas** (fusion 0,835, rerank 0,871/0,793, sens seul 0,0 contre BM25 0,8917). La **veille**
(`tools/veille_biblio.py`) est **testée** (2 fichiers → 2 RSN → cherchables). `drave index-livre`,
`search-livre`, `etat-biblio`, `serve-recherche` (HTTP). [Fiche](../../reports/rapport-recherche-quotidien.md) ·
[JSON](../../reports/recherche-quotidien.json) · [plan d'usage](../pilotage/utilisation.md).


**N6.7 — le pont dhātu × V14 est mesuré.** La table a priori 14 → 7 tient mot par mot sur 3 textes
anglais sur 4 : Mandarin **0,447** (**p 0,0003**), *corpus_en* **0,313** (**p 0,0127**),
*wikitext2* **0,522** (**p 0,0003**) ; réunis **583 observables, 0,403 contre 0,143, p 0,0008** ;
le **mélange des atomes** effondre le taux (**p 0,0001**). Négatifs nommés : UDHR anglais **0/40**
(couverture), cosinus groupé **p 0,064**. [Fiche](../../reports/rapport-pont-dhatu-v14.md) · [JSON](../../reports/pont-dhatu-v14.json) ·
[outil](../../tools/dhatu_v14.py).

**Campagne OCR — FINIE** (29/11 16 h 40). **1 232/1 232**, **285 succès** (23,1 %),
**947 erreurs** nommées (646 pages au texte < 50 car., 210 sans pages, 91 pages minuscules),
**285/285 RSN valides**, **0 doublon**, **4 h 37** (script), couverture **0,4584** ; les 947 échecs n'ont coûté que **0,22 h**. Le « 794 vrais
scans » de la fiche du dossier vivant était un **surcompte par les pages**. [Fiche](../../reports/rapport-ocr-campagne.md) ·
[JSON](../../reports/ocr-campagne-etat.json) · [outil](../../tools/ocr_scans.py) ·
[état](../../tools/etat_ocr.py). Suite : re-télécharger les 210 sans pages, décider le seuil des
textes courts, mesurer la fidélité (R4.4).

## Les chiffres de l'état

> Vérifié par `tools/revue_documentation.py`.

| invariant | valeur | contrôle |
|---|---|---|
| portes | **96** (dont `porte-rsn` le 27/11 et `porte-lexique` le 28/11) | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **891** / **1355** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **136** (hors archive et README) | `docs/**/*.md` |
| coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
| sessions / mandats | **voir l'outil** | `python3 tools/audit_sessions.py` |
| dernière passe | **30/11 08 h 47** : passe **complète** après N6.8, la Phase C et le RAG — **94/96**, 2 rouges **tolérées** (`indice`, `melange`) ; `tableaux`, `document`, `vision`, `ocr` **vertes** | `work/portes-1130-08h47/registre.txt` (local, non versionné) — lire `awk '$1 ~ /^porte-/ && $2'` |

## Les chantiers et leurs bloquants

**Dépendances** : [le graphe](backlog/dependances.md) ; cette table ne garde que les **bloquants
externes** et la **prochaine action**.

| chantier | ligne ouverte | bloquant (ressource) | prochaine action |
|---|---|---|---|
| **A — le moteur** | **A6.2** | A3.4 (Colab) ; A5.4 (rig+ring) | **A6.2** : le flux ; **A5.4** : M0/M1 |
| **B — l'intelligence** | **B13** | B1.5 (corpus) ; B10.3 (encodeur) ; J4 (décision humaine) | **le gold B13** ; la politique DRVM/native ; **J4** |
| **N — le natif** | **N2, N4** | aucun (N5 gelé par choix) | **le palier 1** (corpus épinglé) ; la porte propre (0,29) |
| **R — le lecteur** | **J4** | J4 (décision humaine) ; Panini (26 signatures) ; R4.4 (vérité humaine des scans) | **J4** ; Panini ; R2/R3 attendent N5/N4 |
| **C1** **C2** **C3** **C4** **C5** **C6** **C7** | hors graphe (transférés au journal) | aucun (hors plan) | — |
| **Backlog — graphe** | **37 fiches, 43 arêtes, 3 à la frontière** | — (1 ligne sans fiche) | `verifie_backlog.py` |


## Ce qui reste

**N6.7** : la table du pont est déclarée **avant** la mesure mais écrite par son auteur — la
répliquer avec une table **pré-enregistrée** dans un fichier (`--table` est prêt), et la passer
aux textes OCR de la campagne. **N6.6d** : la **parité Rust** de la porte RSN est un chantier à part — `drave-core` est **std-seul** (aucune dépendance, par choix) ; il faut y porter un **SHA-256** et un **grand entier** purs, plus le JSON canonique : multi-heures, à planifier.
**Nuit 27-28/11** : **close** — 95 portes lues (93/95, 2 **tolérées**), résultats N6 committés, compteurs à jour ; la session s'arrête.

**Listes** : clos — la qualité suit le **pas d'apprentissage** (~5,5e-4 ; au-dessus, le dense diverge) ; le format vit par le **bus**.
**N** : un run `--compteur-suite` ; la porte propre (0,29) ; N4.
**A** : A2.6, A3.4, A5.4, A6.2.
**R** : la décision de routage du tagger (option b) ; J4 — l'or de rôles mesuré (second annotateur **0,71**, adjudication à faire).
**B** : B13 (gold neuronal) ; B10.3. **Panini** : 26 signatures V14. **L** : la pragmatique, r353.
**D** : 11 livres Wikisource, Gutenberg.
**Publication** : `s/v7` est **en avance** sur `origin/s/v7` ; **pousser** (décision humaine).
**Sessions** : **5/5** clos le 22/11 ([fiche](../../reports/rapport-cloture-sessions.md)).
**Coût** : le **plein** de l'agent (**89,35 $**) — travail lourd en remisée ; remise du week-end (**169,41 $**).
**Agent local** : Windows (test, ufw, BYOK 4.1), Inkling 2 Mini, session longue, routeur, préemption.

## Les questions ouvertes

- **R1** : **1 024 octets** ? → **R1.2** (3,0107 à octets constants).
- **N2** : **< 2,5** ? → **oui par la fenêtre** : 2,4759 / 2,4373 au grand corpus (1 024, 30 k pas) ; la porte **propre** reste à 2,7856. **Listes** : à quelle densité la qualité tient-elle ? → la nuit (5/10/25 %). **Natif × Nipada** : quelle lecture est **exacte** ET **ordonnée** ? → **N6** la réunit (sac + ordre, exacts) ; la sonde des atomes est **négative**, donc la prochaine mesure est **une signature V14 française** (N6.3a).
- **A5.4** : **P1 tranché** — GPU **29,37 G év/s** contre FPGA projeté (19,3) → le kernel GPU.
- **Coût** : la **remise du week-end** est-elle réelle ? → sans elle, la borne est **169,41 $** au lieu de **149,03 $**.
- **Pensée** : l'**absence** est-elle annotable ? → le **v0 suivant** tranche ; la v3 sépare les cinq rôles (**18/18**) mais le gold v2 reste à **20/46** ; J4 suit.

## La carte

- Méthode : [contexte](../methode/contexte.md) · [continuité](../methode/continuite.md) ·
  [résultats](../methode/resultats.md) · [portes](../methode/portes.md) · plan : [roadmap](roadmap.md) ·
  [semaine 2](semaine-2.md) · [backlog](backlog/index.md) · preuves : [reports/](../../reports/) ·
  [journal/](../../journal/).
