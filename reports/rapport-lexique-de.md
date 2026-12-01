# Le lexique FR/DE — deux tentatives, un blocage et un négatif (N6.8)

> **Statut** : ❌ **mesuré le 2026-11-30 de 11 h 30 à 13 h** : le lexique allemand **n'est pas
> obtenu**. Deux méthodes ont été essayées :
> **(1) le transfert par embeddings** (bge-m3 multilingue, k plus proches voisins du lexique FR)
> — **bloqué par le serveur** : `llama-server --embeddings` **ferme la connexion** après **300 à
> 6 000 tâches** (lots de 64 et 256, redémarrages, relevé propre, aucune erreur) ; l'artefact n'a
> pas été écrit.
> **(2) le transfert par co-occurrence** sur les 31 articles parallèles de la DUDH (PMI, k = 5,
> **leave-one-out**) — **négatif** : **MRR 0,1199**, **P@1 0,0000**, **P@5 0,2903**, contre un nul
> de **0,1299 ± 0,0269** (**p 0,6302**) ; couverture allemande **0,523**.
> **Verdict** : ❌ **la généralisation fra/allemand n'est pas acquise** — le transfert n'est pas
> gratuit, et les deux voies essayées sont, l'une bloquée par l'outil, l'autre **au hasard**. Le
> résultat **FR↔EN** (N6.8 : MRR 0,3475, p 0,0001 sans mots communs) reste **acquis** ; il ne se
> transporte pas à l'allemand avec 31 articles et une méthode de co-occurrence.
> **Dispositif** : [`../tools/lexique_de.py`](../tools/lexique_de.py) (bge-m3, k = 10) ;
> [`../tools/lexique_de_cooc.py`](../tools/lexique_de_cooc.py) (PMI, k = 5, leave-one-out) ;
> `data/udhr/articles.jsonl` (31 articles fra+deu) ; le lexique FR 22 999 mots.
> **JSON** : [`banc-semantique-de.json`](banc-semantique-de.json).

## 1. La méthode 1 — le transfert par embeddings (bloqué)

Chaque mot allemand est plongé par **bge-m3**, ses **10 plus proches voisins français** dans le
lexique V14 sont trouvés, et leurs poids d'atomes sont moyennés. L'idée : le multilingue de bge
rapproche « Freiheit » de « liberté », et le lexique français fournit les atomes.

**Le blocage.** Le serveur d'embeddings (`llama-server -m bge-m3 --embeddings`) **ferme la
connexion** après **300 tâches** (lot de 64), **6 144 tâches** (lot de 256) et **301 tâches**
(redémarrage tous les 20 lots) — toujours **proprement** (« cleaning up before exit »), **sans
erreur** dans le journal. Deux tailles de lots, un serveur par processus, un journal : le serveur
n'est pas stable sur 23 249 embeddings. Les petits lots (32, 128, 256) **passent** en test ; c'est
la **durée** qui le tue.

**Ce que ça coûte** : le lexique allemand n'a pas été écrit ; aucun artefact.

**Les tentatives de contournement** : un serveur par lot (100 mots, redémarrage à chaque lot,
ports 8300+) — le **premier serveur du build ne répond pas** dans les 180 s (le même serveur,
lancé à la main, répond en 2,6–3,5 s et embarque) ; les démarrages en série dans le processus de
construction échouent. Le blocage est donc **opérationnel** (le serveur d'embeddings ne tient pas
dans ce contexte), pas une propriété de la méthode.

## 2. La méthode 2 — la co-occurrence (négative)

Les 31 articles sont des **traductions** : les mots qui co-occurrent dans un article sont des
traductions probables. On compte les co-occurrences FR × DE, on garde les **PMI positifs**, et
chaque mot allemand reçoit la moyenne (pondérée) des vecteurs V14 de ses **5 meilleurs voisins
français**. L'évaluation est **leave-one-out** : pour chaque article tenu à l'écart, le lexique est
reconstruit **sans ses co-occurrences**, l'article allemand est signé, et l'on mesure s'il retrouve
son article français parmi les 31 (cosinus centré des 14 degrés).

| mesure (31 articles, leave-one-out) | valeur |
|---|---:|
| couverture allemande | 0,523 |
| **MRR** | **0,1199** |
| **P@1** | **0,0000** |
| **P@5** | 0,2903 |
| nul (10 000 permutations) | **0,1299 ± 0,0269** |
| **p** | **0,6302** |

**Le hasard, et rien de plus.** La couverture est faible (la moitié des mots allemands n'ont pas de
voisin PMI), et les voisins PMI sont bruités : 31 articles, un vocabulaire étroit, et des
co-occurrences de comptage 1. La méthode ne peut pas fonctionner avec si peu de données.

## 3. Ce qui manquerait pour réussir

1. **Un serveur d'embeddings stable** : le transfert bge était la meilleure chance ; il faut un
   binaire qui tienne 23 k embeddings (lot par lot, ou un `llama-embedding` dédié), ou un autre
   modèle d'embeddings.
2. **Plus de données parallèles** : 31 articles de la DUDH, c'est trop peu pour une induction
   lexicale ; il faudrait des **livres bilingues** ou un **dictionnaire FR/DE**. **Vérifié le
   01/12** : les bases Gutenberg de Panini (`backlog_gutenberg_{fr,de,en,es}.db`) portent **fr 11 /
   de 10 œuvres**, mais **aucune œuvre parallèle FR/DE** (les titres ne se recoupent pas : *Le
   Fantôme de l'Opéra*, *Les Mille et une nuits* côté fr ; *Dr. Mabuse*, *Die Traumdeutung* côté
   de) — le corpus parallèle FR/DE n'est **pas** dans ces bases.
3. **Le lexique FR/DE de Panini** (`v14_lexicons_enriched.json`) : **30 mots par atome** — une
   amorce, pas un lexique.
4. **Une autre méthode** : un dictionnaire bilingue existant, ou un alignement de mots par
   traduction automatique.

## 4. Ce que ce négatif dit

**Le pont FR↔EN n'est pas un pont universel.** Les atomes traversent la langue quand les deux
lexiques sont **projetés à partir d'un même modèle** (le V14 de Panini pour l'anglais, le lexique
français pour le français) et que les textes sont des **traductions**. Avec 31 articles et une
co-occurrence naïve, l'allemand ne suit pas. Ce n'est pas la fin de l'hypothèse : c'est la preuve
qu'il faut **un vrai lexique allemand**, pas un transfert de fortune.

**Falsification** : le résultat serait réfuté si la co-occurrence donnait un MRR au-dessus du nul
(elle donne 0,1199 contre 0,1299, p 0,63), ou si le transfert bge, stable, donnait un signal — ce
qui reste **à essayer**.

**Ligne de roadmap** : **N6.8** (l'extension du banc sémantique) et le **blocage nommé** du serveur
d'embeddings.
