# Le RAG local — la question, la bibliothèque, le 3 B (Phase D)

> **Statut** : ✅ **mesuré le 2026-11-30 de 09 h 10 à 09 h 30** : cinq questions réelles posées à
> **Qwen2.5-3B-Instruct** avec les **3 premiers textes** de la bibliothèque (BM25) et le
> **passage autour du mot** : **2 à 4 réponses sourcées selon la température** (début du document :
> **0/5** ; passage : **2/5** ; passage + question reformulée : **3/5** à 0,3, **2 réponses + 2
> partielles** à 0), **0 hallucination observée**, **0,6–2,1 s** par question. **La variance est
> réelle et mesurée** : la même question peut être répondue ou refusée selon la température et la
> fenêtre.
> **Verdict** : ✅ **la mécanique du RAG local tient** — la question → la bibliothèque → le modèle
> → la réponse citée, en moins de 2 s, **0 $**, sur la bibliothèque de 7 335 textes. Le maillon
> faible n'est **pas le modèle** (il refuse quand l'extrait ne dit rien, il ne fabrique pas) : c'est
> le **retrieval sur une question naturelle** (BM25 lexical : « TCP » ne trouve pas les livres de
> réseaux) et la **fenêtre** (les 40 premières pages ; le chapitre des nombres premiers est plus
> loin).
> **Dispositif** : [`../tools/chat_local.py`](../tools/chat_local.py) (`--bibliotheque`) ;
> `recherche.Index` (BM25) ; `index_texte.extraire_borne` (le passage autour du mot, borné à 40
> pages) ; les 3 premiers textes ; 900 caractères de contexte ; 200 jetons ; température 0,2.
> **JSON** : [`rag-local.json`](rag-local.json) (début du document) ·
> [`rag-local-passages.json`](rag-local-passages.json) (passage) ·
> [`rag-local-reformule.json`](rag-local-reformule.json) (réformulée, 0,2) ·
> [`rag-local-t0.json`](rag-local-t0.json) (réformulée, 0).

## 1. Les cinq questions

| question | sources (BM25) | réponse | temps |
|---|---|---|---:|
| Comment apprendre à programmer en Python ? | [1] *Apprendre à programmer avec Python* (Swinnen) · [2] *Cahier d'activités Python pour les kids* | ✅ « syntaxe simple et évoluée… » cite [1] | 1,9 s |
| Que disent les livres sur TCP et les réseaux ? | [1] un livre de sécurité · [2] un livre de ML · [3] *How to Change the World* | ❌ refus : « les extraits ne mentionnent pas TCP » | 0,8 s |
| Qui a écrit la critique de la raison pure ? | [1] *L'écriture et la différence* (Derrida) · [2] *Kant à la plage* | ✅ « Immanuel Kant… » (le passage de [2] le dit) | 1,4 s |
| Quelle est la recette du couscous ? | [1] *À la plaque* (cuisine) · [2] QCM · [3] programmation | ❌ refus : « aucun élément sur le couscous » | 1,0 s |
| Que dit la bibliothèque sur les nombres premiers ? | [1] *Le mystère des nombres* (Du Sautoy) · [2] un EPUB · [3] un PDF | ❌ refus : « aucune information » | 0,6 s |

**Lecture.** Le modèle **suit la consigne** : il cite ses sources quand il répond, il **refuse**
quand le passage ne contient pas la réponse — il **n'invente pas**. Les réponses correctes sont
**ancrées** : le passage de Swinnen parle de la syntaxe Python, celui de *Kant à la plage* nomme
Kant. Les refus sont **justes** : le retrieval a manqué (TCP), ou la fenêtre de 40 pages ne
contient pas le sujet (nombres premiers), ou le document n'a pas la réponse (couscous).

### 1 bis. La réformulation et la température — la variance mesurée

Trois modes sur les mêmes cinq questions :

| question | début du doc. | passage | passage + question reformulée |
|---|---|---|---|
| Python | refus | réponse | **partielle** (« le livre, mais pas la méthode ») |
| TCP / réseaux | refus | refus | **réponse sourcée** (Arpanet, TCP/IP 1983, NSFNET 1986) à 0,3 ; **refus** à 0 |
| Kant | refus | réponse | **réponse** (Immanuel Kant) |
| Couscous | refus | refus | **réponse sourcée** (recette, [2]) à 0 ; **refus** à 0,2 |
| Nombres premiers | refus | refus | **partielle** (le livre, pas le chapitre) |

**La même question change de réponse** : TCP est répondu à 0,3 et refusé à 0 ; le couscous est
répondu à 0 et refusé à 0,2. Ce n'est pas un bug : le modèle est **stochastique**, et le passage
dépend des mots de la question. **Un banc RAG exige une température fixée, une graine, et un
gold** — ce que ces cinq questions ne sont pas. Ce qui est **stable**, c'est la **forme** : le
modèle cite, et il refuse quand le passage ne dit rien ; il n'a **pas inventé** de réponse sur ces
runs.

## 2. L'avant/après : le début du document contre le passage

| mode | réponses sourcées | partielle / refus | temps |
|---|---:|---:|---:|
| **début du document** (400 caractères) | **0/5** | 5 | 0,4–0,6 s |
| **passage autour du mot** (900 caractères) | **2/5** | 3 | 0,6–1,9 s |
| **passage + question reformulée** | **3/5** (0,3) · **2/5** (0) | 2 | 0,9–2,1 s |

Le début d'un livre, c'est la couverture, l'ISBN, la collection — **pas la réponse**. Le passage
autour du mot de la question change deux réponses sur cinq (Python, Kant) pour **+1,2 s** au plus.
C'est la première leçon d'ingénierie du RAG : **le contexte compte plus que le modèle**.

## 3. Ce qui pourrait le rendre faux

1. **Cinq questions, un seul modèle, une seule bibliothèque** : ce n'est pas un banc ; c'est une
   **preuve de mécanique**. Un RAG se juge sur des centaines de questions avec des réponses
   vérifiées.
2. **Le retrieval est lexical** : « TCP » ne trouve pas les livres de réseaux parce que le mot
   n'est pas dans leurs titres ni leurs 40 premières pages ; une question naturelle (« comment
   fonctionne Internet ? ») échouerait encore plus.
3. **La fenêtre de 40 pages** : le passage est cherché dans les 40 premières pages seulement ; un
   chapitre tardif n'existe pas pour le RAG.
4. **La fidélité n'est pas garantie** : ici le modèle a refusé plutôt que d'inventer, mais rien ne
   le **contraint** ; un nom, un chiffre peut être ajouté. Il faudrait un **contrôle de citation**
   (chaque nom de la réponse doit être dans le passage).
5. **Le contexte de 900 caractères** : trois passages de 300 caractères ; un passage plus long
   (2 000) aiderait, au prix de la fenêtre du modèle.

**Falsification** : la mécanique serait réfutée si le modèle répondait **sans** que le passage
contienne la réponse (hallucination) ou refusait quand il la contient (échec de lecture). Sur ces
runs, il refuse quand le passage ne dit rien et répond quand il le dit — mais la **variance** entre
températures interdit de conclure sur cinq questions : il faut un **banc RAG** (50 questions, gold,
température 0, trois répétitions).

## 4. Ce que ça change pour le quotidien

`python3 tools/drave_quotidien.py chat-local --bibliotheque` : on pose une question, la
bibliothèque rend trois passages, le 3 B répond **avec ses sources**, en **moins de 2 s**, **0 $**.
C'est l'usage « demander à sa bibliothèque » — **mécaniquement là**, mais **pas encore fiable** :
sur une question dont le mot-clé manque, le retrieval échoue et le modèle refuse (correctement).

La chaîne complète du quotidien est désormais **assemblée** : `search-livre` (BM25, MRR 0,8917) →
`chat-local --bibliotheque` (3 B, 126 tok/s) → `verify`/`compose` (la RSN). Ce qui manque n'est plus
la plomberie, c'est la **qualité du retrieval** et la **fidélité contrôlée**.

## 5. La suite

- **Réformuler la question** : extraire les mots-clés (le lexique, les stops) avant le BM25 ; un
  « comment fonctionne Internet ? » doit trouver « réseaux TCP/IP ».
- **Chercher le passage dans tout le livre** (pas seulement 40 pages) : l'extraction à la demande
  sur le top 3, avec le mot de la question ; coût ~1–3 s.
- **Contrôler les citations** : chaque nom propre et chaque nombre de la réponse doit apparaître
  dans le passage ; sinon, refuser.
- **Un lecteur plus grand** : le 7 B (23/24, 71 tok/s) lira mieux un passage long ; le 14 B
  (9 Go) tiendrait sur un GPU, à mesurer.

**Ligne de roadmap** : **R** (le lecteur — retrouver et lire) et la **Phase D** du plan d'usage.
