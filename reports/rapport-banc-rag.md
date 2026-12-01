# Le banc RAG à gold — 50 questions, 3 répétitions, la citation contrôlée (Phase D)

> **Statut** : ✅ **mesuré le 2026-11-30 à 11 h 20** : **50 questions « Qui a écrit <titre> ? »**
> (gold = l'auteur du chemin `catalogue/<Auteur>/<Titre>/…`, donc **vérifiable dans le contexte**),
> posées **3 fois** à **température 0** à **Qwen2.5-3B-Instruct**, avec les **3 premiers textes**
> (BM25) et le **passage autour du mot**. Résultats : **retrieval@3 70 %**, **réponse@1 60 %**,
> **citation@1 58 %**, **fidélité@1 98 %** (aucun nom ni nombre inventé dans 49 réponses sur 50),
> **199 ms** par question. Le **contrôle de citation** est un détecteur de fabrication, pas une
> preuve de vérité.
> **Verdict** : ✅ **le RAG est mesurable** — avec la **fusion BM25 + titre**, le bon document est
> dans le top 3 **100 %** des 50 questions et la réponse est juste **86 %** (contre 60 % avec le
> BM25 seul) ; le modèle **ne fabrique pas** (fidélité 100 %). Le maillon faible était le
> retrieval (titres proches, copies) : la **fusion** le lève sur cette famille de questions.
> **Dispositif** : [`../tools/banc_rag.py`](../tools/banc_rag.py) ; `recherche.Index` (BM25) ;
> `index_texte.extraire_borne` (le passage) ; `chat_local.Serveur` (le 3 B, **redémarrage** si le
> serveur meurt) ; [`../tools/citations.py`](../tools/citations.py) (noms ≥ 2 mots capitalisés et
> nombres, comparés aux passages **et à la question**) ; 50 questions, 3 répétitions, 0 °C.
> **JSON** : [`banc-rag.json`](banc-rag.json) (BM25, 3 répétitions) ·
> [`banc-rag-bm25-stop.json`](banc-rag-bm25-stop.json) (BM25, stoplist) ·
> [`banc-rag-titre.json`](banc-rag-titre.json) (titre) ·
> [`banc-rag-fusion.json`](banc-rag-fusion.json) (fusion) ·
> [`banc-rag-7b.json`](banc-rag-7b.json) · [`banc-rag-top5.json`](banc-rag-top5.json).

## 1. Les chiffres

| mesure (50 questions, 3 répétitions) | valeur |
|---|---:|
| **retrieval@3** (le bon document est dans le top 3) | **70,0 %** |
| **réponse@1** (le gold est dans la réponse) | **60,0 %** |
| **réponse@3rep** (au moins une des 3) | **60,0 %** |
| **citation@1** (le rang du bon document est cité) | **58,0 %** |
| **fidélité@1** (aucun nom/nombre absent des passages) | **98,0 %** |
| temps par question | **199 ms** |

**Le partage avec l'autre famille** (25 « auteur » + 25 « mot rare », un run antérieur) :

| famille | retrieval@3 | réponse@1 | citation@1 | fidélité@1 |
|---|---:|---:|---:|---:|
| auteur (25) | 76 % | 68 % | 64 % | 88 % |
| mot rare (25) | 88 % | 28 % | 52 % | 52 % |
| **les deux (50)** | **82 %** | **48 %** | **56 %** | **70 %** |

La famille **« mot rare » est un mauvais banc** : les mots tirés sont souvent des noms propres ou
des concaténations (« annaskoulikari », « precisemoney ») et le gold (le titre) est bruité. La
famille **« auteur » est propre** et c'est elle qui est retenue pour le banc de référence.

### 1 bis. 3 B, 5 textes, 7 B — ce qui paie

| configuration (50 questions, 1 répétition) | retrieval | réponse@1 | citation@1 | fidélité@1 | ms |
|---|---:|---:|---:|---:|---:|
| **3 B, top 3** (le banc de référence, 3 reps) | 70 % (@3) | **60 %** | 58 % | 98 % | **199** |
| **3 B, top 5** | 76 % (@5) | **66 %** | 26 %\* | 100 % | 471 |
| **7 B, top 3** | 70 % (@3) | **66 %** | **70 %** | **100 %** | 591 |

\* La citation est **sensible au rang** : avec 5 textes, le bon document est souvent 4ᵉ ou 5ᵉ et le
modèle cite [1]–[2] ; le taux baisse **mécaniquement**, il ne mesure pas la même chose.

**Lecture.** Donner **5 textes** au 3 B fait gagner **+6 points** de réponse (60 → 66 %) pour
**+270 ms** ; le **7 B** fait le même score avec 3 textes, mais cite mieux (70 %) et coûte **3×**
le temps. **Le compromis est le 3 B à 5 textes** ; le 7 B se justifie quand la **citation** compte
plus que la latence.

### 1 ter. Le retrieval — BM25, titre, fusion (le gain)

| retrieval (50 questions, 1 répétition, 3 B top 3) | retrieval@3 | réponse@1 | citation@1 | fidélité@1 | ms |
|---|---:|---:|---:|---:|---:|
| **BM25** (stoplist d'origine) | 70 % | 60 % | 58 % | 98 % | **199** |
| BM25 + **mots de question retirés** | 80 % | 60 % | 58 % | 100 % | 358 |
| **Titre** seul (IDF des jetons du chemin) | **96 %** | 78 % | 52 % | 100 % | 263 |
| **Fusion** BM25 + titre (RRF) | **100 %** | **86 %** | 60 % | **100 %** | 304 |

**Lecture.** Retirer les mots de la question (« qui », « a écrit », « auteur ») du BM25 vaut
**+10 points** de retrieval ; le **titre** seul en vaut **+26** (le chemin `catalogue/Auteur/Titre`
est exactement ce que la question nomme) ; la **fusion RRF** des deux atteint **100 %** et
**86 %** de réponses. La **citation** ne monte pas (52–60 %) : la métrique est **sensible au rang**
et le modèle cite les passages qu'il lit, pas forcément le rang du gold.

**En production** : `chat_local --bibliotheque` utilise désormais la **fusion** par défaut
(`--retrieval fusion`) ; testé : « Le mystère des nombres » → **Marcus Du Sautoy**, « Antifragile
Software » → **Russ Miles**, « Kant à la plage » → **Métivier**. Le titre seul n'est pas le
défaut : sur une question de **sujet** (pas de titre), il ne vaut rien — c'est la fusion qui est
sûre.

## 2. Ce que les échecs disent

- **Les échecs de retrieval (15/50)** : le titre de la question ne retrouve pas le document —
  variantes de titre, copies, titres trop génériques. Le modèle fait alors ce qu'il doit :
  **il refuse** (« Ce n'est pas mentionné dans les extraits fournis »). Ce sont des **échecs de
  recherche**, pas de lecture.
- **Les échecs de réponse (20/50)** : 10 sont des refus après un retrieval manqué ; 10 sont des
  réponses fausses ou partielles malgré un bon retrieval (le modèle lit le mauvais passage).
- **La fidélité 98 %** : une seule réponse contient un nom absent des passages **et de la
  question** (« Structured Systems Analysis » quand le titre de la question est tronqué) — un
  **faux positif** du détecteur (le nom est dans la question, mais pas mot pour mot).

## 3. Le contrôle de citation — ce qu'il attrape, ce qu'il ne voit pas

`tools/citations.py` extrait de la réponse les **noms** (au moins **deux mots capitalisés** :
« Victor Hugo », « Immanuel Kant ») et les **nombres** (≥ 2 chiffres), et vérifie qu'ils sont dans
les passages **ou dans la question**. Sur le banc, il a d'abord produit des **faux positifs** —
débuts de phrase (« Parle de », « Répond ») et titres de la question —, corrigés en exigeant deux
mots capitalisés et en acceptant la question comme référence.

**Ce qu'il attrape** : un nom ou un chiffre **fabriqué** (« Jacques Derrida » absent du passage).
**Ce qu'il ne voit pas** : la **mauvaise attribution** (le nom est dans le passage mais attribué au
mauvais auteur — le cas Derrida/Kant du premier essai), les paraphrases, les noms d'un seul mot.
C'est un **garde-fou**, pas une preuve : la fidélité mesurée est une **borne haute**.

## 4. Ce qui pourrait le rendre faux

1. **Le gold est le chemin, pas le contenu** : l'auteur est dans le relpath (`catalogue/Russ
   Miles/Antifragile…`) ; le modèle le lit dans le contexte. Le banc mesure la **chaîne RAG**
   (retrieval, extraction, citation), pas la connaissance du livre.
2. **50 questions d'une seule famille** (« qui a écrit ») et un seul modèle (3 B) : le banc ne dit
   rien des questions à réponse longue, du raisonnement, du français soutenu.
3. **Les copies** : la bibliothèque contient 9 228 copies ; une question peut trouver une copie
   avec un auteur légèrement différent (le gold est l'auteur de la copie indexée).
4. **3 répétitions à température 0** : elles mesurent la **stabilité du serveur**, pas la diversité
   (à 0, les réponses sont quasi déterministes).
5. **Le redémarrage du serveur** : le 3 B tombe après ~25–50 requêtes ; le banc le redémarre et le
   note. Un serveur qui tombe est un **défaut d'exploitation** à corriger (slots, VRAM), pas un
   résultat du modèle.

**Falsification** : le banc serait réfuté si les réponses justes ne contenaient pas le gold, ou si
la fidélité tombait sous 90 % (le détecteur trouverait des fabrications en masse). Sur ce run, la
réponse@1 (60 %) et la fidélité (98 %) sont **mesurées**, pas espérées.

## 5. La suite

- **Améliorer le retrieval** (le maillon faible) : réformuler la question (déjà fait pour le RAG),
  élargir à 5 textes, dédoublonner les copies, essayer un rerank par titre.
- **Un gold de contenu** : des questions dont la réponse est **dans le texte** (page, chapitre),
  avec la vérité humaine — c'est le vrai banc, plus dur.
- **Un lecteur plus grand** : le 7 B (23/24, 71 tok/s) sur les passages longs.
- **Un serveur stable** : un seul slot, un contexte plus petit, un redémarrage supervisé.

**Ligne de roadmap** : **R** (le lecteur) et la **Phase D** du plan d'usage.
