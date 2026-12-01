# 2026-12-01

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-12-01/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**2 commits** · **0 session(s)** · **2 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| distribue | 1 | [distribue.md](distribue.md) |
| mesures | 1 | [mesures.md](mesures.md) |

## Sessions DSH

Aucune session indexée pour ce jour ; voir
[l'index des sessions](../README.md#sessions).

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 11:52 | `26cde8908` | N6.7 — la table 14→7 est gelée dans un fichier et committée AVANT la mesure (pré-enregistrement ; un tiers reste à faire) |
| 12:13 | `9a1ad08da` | N6.7 — la table gelée reproduit les taux à l'identique et le pont tient sur 7 textes OCR anglais : 1 552 observables, 0,511 contre 0,150, p 0,0005 ; cosinus 0,9018, p 0,0245 |

## Le récit de la journée (écrit à la main)

<!-- notes -->

**N6.7 — la table gelée, et le pont sur l'OCR.** La table 14 → 7 a été **gelée dans un fichier
et committée avant les runs** (`26cde890`, sha256 `737a72d6…`) ; rejouée par `--table`, elle
reproduit les taux **à l'identique** (0,447 / 0,313 / 0,522 / 0,0) — le pré-enregistrement ne
change pas les chiffres, il rend la déclaration antérieure vérifiable (la déclaration par un
**tiers** reste à faire). Puis **7 textes OCR anglais** de la campagne (ré-OCRés ; un huitième est
la grammaire mandarine déjà mesurée) : réunis **1 552 observables**, **0,511** contre un nul de
**0,150** (**p 0,0005**), le mélange **0,167** (**p 0,0005**), le cosinus **0,9018** (**p 0,0245** —
il devient significatif). **Le pont tient sur de l'OCR bruité**, pas seulement sur du corpus
propre. Limites : 8 textes, l'anglais seulement (le décomposeur est anglais), un doublon.
[Fiche N6.7](../../reports/rapport-pont-dhatu-v14.md) ·
[OCR pool](../../reports/pont-dhatu-v14-ocr-pool.json).


**A6.2 — le flux, mesuré à part du chargement.** Sur le petit modèle (0,53 Go, 24 couches), une
passe de 128 jetons **écrit 16 592 092 o** d'activations (**3,12 %** du fichier) pendant qu'elle
**lit 502,7 Mio** pour charger ; la trace ne change **ni la PPL (22,7321) ni un octet lu** —
1 029 496 blocs froids, 0 chaud. Le joint experts du 30B fait **210,6 Go par passe de 192
jetons** (11,4× le fichier, 12,0× les poids experts) **en RAM**, jamais sur le disque : c'est la
**correction d'A6.2** (17,3 Go lus = le chargement). Négatifs nommés : hyper-connexions non
mesurées, frontières non pesées. [Fiche](../../reports/rapport-flux-a6.2.md).

**Palier 1, porte propre, livres, OCR — les sous-agents (01/12).** Le **palier 1** (73,4 M)
**bat le 34 M** sur la génération (V14 0,715/0,539 contre 0,188/0,067 ; le hasard 0,000) mais fait
**0/3 de cohérence stricte** : le critère est **non atteint**, et sa clause « répétition ≤ 3 » ne
sépare pas (max 2 partout). La **porte propre** est **reproduite** (2,7856 deux fois, test 2,8566,
permuté 1 636) et **outillée** (`tools/porte-n2.sh`, 27 s, codes 0/1/2). Le **corpus « vérifié » de
Panini est faux 3 fois sur 11** (`dracula_fr` = *Vocations Explained*, `metamorphosis_de` = *Library
Work with Children*, `pride_de` = anglais) ; **5 paires parallèles** extraites (7,33 Mo, 1,23 M
mots). **OCR** : le lot des 646 « textes courts » est **vide** (0/645 ≥ 50 car. ; 520 à 0 ;
605 = `f*.pdf`) — **seuil 50 inchangé**, re-télécharger 63 lignes de bibliothèque.
[Palier 1](../../reports/rapport-palier1-banc.md) · [Porte](../../reports/rapport-porte-n2.md) ·
[Livres](../../reports/rapport-livres-paralleles.md) · [OCR](../../reports/rapport-ocr-seuil.md).

**RAG de contenu — le gold dans le texte (01/12).** 25 questions dont le gold est un fait vérifié
dans les 40 premières pages : **retrieval 100 %** (fusion), **réponses 84 %**, **citation 84 %**,
**fidélité 96 %**, **2/2 refus** sur les questions hors bibliothèque ; le maillon faible n'est plus
le retrieval mais le **passage** (la phrase-preuve exacte 22/25) et l'**ordre des extraits**.
[Fiche](../../reports/rapport-banc-rag-contenu.md).

**Vérification croisée — les six résultats passent le contrôle (01/12).** 78 chiffres contrôlés,
**72 vérifiés** (68 indépendamment), **69 concordants**, **0 discordance sur les 6 chiffres-clés** ;
2 nuances et 1 discordance de **libellé** (A6.2 : 12 288 o par couche et 113,2 Mo × 48 ; palier 1 :
le « est » du prompt dans un tableau ; OCR : 605 documents de source `pdf` vs 611 fichiers) —
**corrigées**. 5 non vérifiés (mesures lourdes), 1 non vérifiable (torch absent).
[Fiche](../../reports/rapport-verification-croisee-2026-12-01.md).

**Les 8 traductions anglaises retrouvées (01/12).** Les traductions qui manquaient aux 11
fichiers français Wikisource étaient **dans les bases locales** de Panini (Gutenberg.org répondait
503) : Mousquetaires, Bovary, Germinal, Rouge et Noir, Vingt mille lieues, Bel-Ami, Père Goriot,
Mare au Diable — **13 paires** au total, **26 volumes**, langue et UTF-8 contrôlés ; les ratios
FR/EN sont plausibles (0,86–1,05) sauf **Bovary (1,50)** et la **Mare (1,46)**, expliqués par
l'édition. Restent Dracula FR, Métamorphose DE, Orgueil DE, Frankenstein DE (les fichiers
« vérifiés » sont faux). [Fiche](../../reports/rapport-livres-traductions.md).

**Phase D — le retrieval par titre.** Le RAG butait sur le retrieval (70 % @3). En retirant les
**mots de la question** du BM25 (+10) puis en ajoutant le **titre** (IDF des jetons du chemin,
+26) et en **fusionnant** les deux (RRF), le bon document est dans le top 3 **100 %** des 50
questions et la réponse est juste **86 %** (contre 60 % avec le BM25 seul) ; `chat_local
--bibliotheque` utilise la fusion par défaut (testé : Du Sautoy, Russ Miles, Métivier).
[Fiche RAG](../../reports/rapport-banc-rag.md) · [fusion](../../reports/banc-rag-fusion.json).

**La relève et la clôture.** La session précédente est **clôturée** : ses archives (4 sessions),
le journal du 28/11 régénéré, ses correctifs (`deepseek-flash`, or_roles, tests) et les **32 JSON**
de son banc de nuit sont committés (`485853b8c`). L'état et la roadmap sont remis à jour (N6.3a/b
**faits**, la suite : **palier 1**, **porte propre**, N6.6f). **Quatre sous-agents** travaillent en
parallèle (banc du palier 1, porte propre de N2, A6.2 le flux, livres parallèles Gutenberg) sous la
supervision de l'agent principal — leurs preuves seront relues et intégrées avant 17 h.

<!-- /notes -->
