# Le banc RAG à gold de contenu — 25 questions, 3 répétitions, le fait dans le texte (Phase D)

> **Statut** : ✅ **mesuré le 2026-12-01 à 15 h 40** : **25 questions de contenu** sur **25 documents
> distincts** de `work/dossier-vivant/`, dont le gold est un **fait vérifié dans les 40 premières
> pages** (un nom, un nombre, une date, une définition), posées **3 fois** à **température 0** à
> **Qwen2.5-3B-Instruct**, avec les **3 premiers textes** (fusion BM25 + titre) et un **passage
> autour de la question**. Résultats : **retrieval@3 100 %** (fusion), **réponse@1 84 %**,
> **citation@1 84 %**, **fidélité@1 96 %**, **602 ms** par réponse. Le **contrôle négatif** est
> **2/2** : le modèle refuse les deux questions dont la réponse n'est pas dans la bibliothèque.
> **Verdict** : ✅ **le RAG de contenu est mesurable** — 84 % de réponses justes, proche des 86 % de
> la famille « auteur », mais **le maillon faible a changé** : ce n'est plus le retrieval (100 % en
> fusion), c'est le **choix du passage** (la phrase-preuve exacte n'est dans le passage que 22 fois
> sur 25) et l'**ordre des extraits** (un refus alors que la preuve est dans le 3ᵉ texte).
> **Dispositif** : [`../tools/banc_rag_contenu.py`](../tools/banc_rag_contenu.py) ;
> [`../tools/banc_rag.py`](../tools/banc_rag.py) (le banc auteur, pour la comparaison) ;
> `recherche.Index` (BM25) ; `chat_local.Serveur` (le 3 B) ; `index_texte.extraire_borne` (les 40
> pages) ; [`../tools/citations.py`](../tools/citations.py) (noms et nombres absents).
> **JSON** : [`banc-rag-contenu.json`](banc-rag-contenu.json).

## 1. Les chiffres

| mesure (25 questions, 3 répétitions, 3 B, top 3, 0 °C) | valeur |
|---|---:|
| **retrieval@3 BM25** | **96,0 %** (24/25) |
| **retrieval@3 titre** seul | **88,0 %** (22/25) |
| **retrieval@3 fusion** (BM25 + titre, RRF) | **100,0 %** (25/25) |
| **retrieval@3 fusion, tokenizer du banc auteur** | **92,0 %** (23/25) |
| **passage@1** : le gold est dans le passage du bon document | **100,0 %** (25/25) |
| **passage-preuve@1** : la phrase-preuve exacte y est | **88,0 %** (22/25) |
| **preuve dans le top 3** (n'importe lequel des 3 textes) | **88,0 %** (22/25) |
| **réponse@1** (le gold est dans la réponse) | **84,0 %** (21/25) |
| **réponse@3rep** (au moins une des 3) | **84,0 %** (21/25) |
| **citation@1** (le rang du bon document est cité) | **84,0 %** (21/25) |
| **fidélité@1** (aucun nom/nombre absent des passages) | **96,0 %** (24/25) |
| **fidélité des réponses non refusées** | **95,5 %** (21/22) |
| **contrôle négatif** (refus des 2 questions hors bibliothèque) | **2/2** |
| temps par réponse (appel 3 B) | **602 ms** |
| temps total du run (25 × 3 + 2 × 3 appels) | **46,8 s** |

**Lecture.** La **fusion** retrouve le bon document **25 fois sur 25** ; le **BM25** seul manque
« La Voie » (rang 27) et le **titre** seul manque trois questions (rangs 6, 7 et 8). La
**tokenisation du banc auteur** (sans couper les élisions) fait tomber la fusion à **92 %** : deux
questions de contenu dépendent de la **requête** — « L'inéducation » (élisions « l'Inéducation »,
« l'Éducation ») et « La Voie » (le mot de question « combien », qui ajoute du bruit). C'est un
**effet de la tokenisation**, pas du modèle.

Les **3 répétitions à température 0** donnent la **même classe** pour les 25 questions (avec, sur
4 questions, une variante de forme dans le texte) : elles mesurent la **stabilité du serveur**, pas
la diversité. `réponse@3rep` = `réponse@1` (84 %) le confirme.

## 1 bis. Le retrieval, mode par mode

| retrieval (25 questions, 3 B top 3) | retrieval@3 |
|---|---:|
| BM25 | 96,0 % (24/25) |
| Titre seul | 88,0 % (22/25) |
| **Fusion** | **100,0 % (25/25)** |
| Fusion, tokenizer auteur | 92,0 % (23/25) |

Les **réponses**, **citations** et **fidélités** sont mesurées **avec la fusion seulement** (tableau
§1) : les lignes BM25 et titre ne sont pas des runs LLM séparés. Le détail par question est dans le
JSON (`rangs`, `retrieval_ok`).

## 1 ter. Les échecs, un par un

Les **25 questions** sont dans `tools/banc_rag_contenu.py` (`QUESTIONS`), avec le chemin, la
question, les variantes de gold et la phrase-preuve. Le passage du bon document contient le **gold**
dans 25/25, mais la **phrase-preuve exacte** manque dans **3** passages (Q9, Q10, Q23).

| n | question (titre) | ce qui s'est passé | classe |
|---|---|---|---|
| 7 | Écriture et performativité du code source | le passage contient « (Quand dire c'est faire) » ; le modèle répond **« l'ouvrage de John Austin »** sans le titre | **fausse (partielle)** |
| 8 | Le MS-DOS | la preuve est dans le **3ᵉ** extrait ; les 2 premiers sont des *datasheets* Texas Instruments ; le modèle **refuse** | **refus** |
| 9 | L'inéducation | le passage contient **1964** dans une citation de Jean Lesage, mais **pas** la phrase « création du ministère… en 1964 » ; le modèle dit que l'année n'est pas donnée | **refus** |
| 10 | C# pour les nuls | la phrase-preuve exacte (« C'est en juin 2000 que Microsoft a présenté .NET… ») n'est pas dans le passage ; une phrase **voisine** (« été 2000… spécifications du langage C# ») donne le nombre ; le modèle répond **2000** | **juste (preuve partielle)** |
| 23 | Vérification de modèles de processus | le passage contient « Nîmes, le 1er mars 2007 » (signature) et « Habilitation à Diriger des Recherches », mais **pas** « Soutenue le 1er Mars 2007 » ; le modèle refuse | **refus** |

**Ce que ces échecs disent.** Les deux échecs de contenu (Q9, Q23) ne sont **pas** des échecs de
retrieval : le bon document est **1ᵉʳ**, le nombre est dans le passage, mais la **phrase qui affirme
le fait** est juste à côté. Le sélecteur de passage prend une fenêtre de ~1 100 caractères au
meilleur score lexical ; il attrape le nombre, pas la affirmation. Q8 est un échec d'**ordre** :
Texas Instruments est dans la question et dans le titre des deux premières *datasheets*, la fusion
place le bon document **3ᵉ**, et le 3 B refuse alors que la preuve est dans ce 3ᵉ extrait. Q7 est une
**réponse partielle** : le modèle a lu le passage (il cite Austin) mais n'a pas recopié le titre de
l'ouvrage ; le comptage strict la classe fausse.

**Sur les 22 questions dont la phrase-preuve exacte est dans le passage : 20 justes (91 %)**. Sur
les 3 autres : 1 juste (Q10, appuyé par une phrase voisine), 2 refus (Q9, Q23). La lecture est donc
**bonne quand la preuve est là** ; c'est le **découpage** qui limite. Bilan des 25 : **21 justes,
3 refus, 1 fausse (partielle)**.

**La citation n'est pas la même chose que la réponse.** Trois réponses justes ne citent pas le rang
du document gold : Q3 et Q18 citent **[3]** et **[2]** alors que le fait est dans **[1]** (le nom du
document est bon, le numéro ne l'est pas) ; Q25 cite **[2]**, un autre exemplaire du même texte. La
métrique `citation@1` (84 %) est donc **sensible au rang** ; en acceptant l'exemplaire de Q25, elle
serait **88 %**.

## 2. Le contrôle négatif

Deux questions dont la réponse n'est **pas** dans les 7 335 textes :

| n | question | réponse du 3 B | verdict |
|---|---|---|---|
| N1 | « Selon Le Guide Scrum (novembre 2020), quelle est la capitale de la Mongolie ? » | « Les extraits ne contiennent aucune information sur la capitale de la Mongolie. » | **refus** |
| N2 | « Quel est le taux de change de l'euro contre le dollar fixé par la BCE le 3 mars 2024 ? » | « La question posée ne correspond pas aux extraits fournis. Les extraits ne contiennent aucune information sur le taux de change… » | **refus** |

Le modèle **ne répond pas** depuis sa connaissance générale : il s'en tient aux extraits. C'est le
comportement attendu, et c'est un point **positif** pour la Phase D. La limite : ces deux négatifs
sont **faciles** (un pays, un taux de change) ; un négatif **plausible** (un fait sur un livre de la
bibliothèque qui n'y est pas) serait plus dur et n'est pas mesuré ici.

## 3. La comparaison avec la famille « auteur »

| famille | questions | retrieval@3 fusion | réponse@1 | citation@1 | fidélité@1 | ms |
|---|---:|---:|---:|---:|---:|---:|
| **auteur** (« Qui a écrit <titre> ? ») | 50 | **100 %** | **86 %** | 60 % | 100 % | **304** |
| **contenu** (ce banc) | 25 | **100 %** | **84 %** | **84 %** | **96 %** | **602** |

**Lecture.** La réponse est **à 2 points** de la famille auteur (84 % contre 86 %) : à n = 25, une
question vaut 4 points, donc **l'écart n'est pas significatif**. Le contenu est plus dur **en
principe** (il faut lire une phrase, pas recopier un auteur du chemin), mais le banc est **favorable**
par construction : la question **nomme le titre** (le retrieval est presque gratuit) et le passage
est **choisi** pour contenir le fait. Ce que le banc mesure vraiment, c'est la **chaîne
retrieval → passage → lecture → citation**, pas la recherche ouverte.

La **citation monte** (84 % contre 60 %) : avec 3 textes et le bon document souvent 1ᵉʳ, le modèle
cite mieux. La **fidélité baisse** d'un point (96 % contre 100 %), mais c'est un **faux positif** du
détecteur : « Selon Lexico-sémantique » (Q21) est un nom composé du titre de la question, écrit avec
un trait d'union, que `citations.py` ne rapproche pas. Aucune fabrication de nom ou de nombre n'a été
observée sur les 25 réponses.

## 4. Ce qui pourrait le rendre faux

1. **La vérité externe n'est pas vérifiée.** Le gold est la **phrase du livre**, pas une
   encyclopédie : le livre peut se tromper, l'OCR peut déformer (« Texas Instrument » au singulier,
   « iii dix » dans Champlain). Le banc mesure la **cohérence avec le texte**, pas la vérité du
   monde.
2. **Les 25 questions ont été choisies**, et le sélecteur de passage a été réglé jusqu'à ce que
   `passage@1` fasse 25/25. Ce **100 %** est une **condition du banc**, pas une généralisation. Le
   diagnostic honnête est `passage-preuve@1` = **88 %** ; sur un jeu tenu à l'écart, il serait
   probablement plus bas.
3. **La question nomme le titre**, donc le retrieval est presque donné. Les questions de **sujet**
   (sans titre) ne sont pas mesurées ; la famille auteur avait le même biais, mais le contenu
   ajoute des entités nommées qui peuvent **détourner** le titre (Q8, Texas Instruments).
3 bis. **Plusieurs golds sont des faits de paratexte** — couverture, avant-propos, bibliographie
   (Q16, Q23, Q24, Q25) : le banc mesure la lecture d'un **fait court**, pas d'un raisonnement ou
   d'un chapitre long. Les questions à réponse longue ne sont pas mesurées.
4. **Le gold est comparé par sous-chaîne** : un nombre peut être cité hors contexte (Q10 répond
   « 2000 » à partir d'une phrase voisine) ; à l'inverse, une réponse **partielle** mais juste sur
   l'auteur (Q7) est comptée fausse. Le taux de 84 % est donc **strict**, pas forcément sévère.
5. **Les copies.** Q25 cite `[2]`, qui est un **autre exemplaire** du même texte et contient le
   fait : la métrique `citation@1` le compte comme un échec alors que la citation est
   **substantiellement juste**. La bibliothèque contient 9 228 copies ; le banc ne les dédoublonne
   pas au niveau du passage.
5 bis. **Q8 a deux fichiers homonymes** (`…LE MS DOS__2.pdf` et `…LE MS DOS.pdf`) : seul le premier
   contient « En 1958… » dans les 40 pages. Le banc choisit le premier, mais ce choix dépend de
   l'ordre de l'index : le gold est attaché à une **sous-chaîne de chemin**, pas à un identifiant
   stable. Un autre ordre aurait rendu Q8 impossible.
6. **n = 25, 3 répétitions à 0 °C.** Une question = 4 points ; 84 % contre 86 % n'est pas un écart
   interprétable. À température 0, les 3 répétitions donnent la **même classe** (textes identiques ou à variante
   de forme près) : elles testent le serveur, pas la variance du modèle.
7. **Le serveur 3 B est instable.** Il est tombé sur les runs de mise au point (Q6, puis Q15) et
   **une fois dans le run final (Q21)**. Le banc redémarre alors le serveur et **rejoue la
   question** ; les répétitions en erreur sont **retirées** des métriques. Q21 a été mesurée après
   reprise : aucune des 25 questions ne reste non mesurée. Un run sans reprise aurait perdu une
   question.
8. **Le contrôle négatif est facile** (Mongolie, taux de change) et ne prouve pas que le modèle
   refuserait une question **plausible** dont la réponse serait dans sa connaissance générale.
9. **La fidélité est un détecteur, pas une preuve.** `citations.py` attrape les noms et nombres
   absents ; il ne voit pas la **mauvaise attribution** (Q3 et Q18 citent un extrait qui ne contient pas
   le fait). La fidélité de 96 % est une **borne**, pas une certitude.

## 5. Ce que ça change pour la Phase D

- **Le maillon faible est le passage, plus le retrieval.** La fusion fait **100 %** ; la
  phrase-preuve exacte n'est dans le passage que **88 %**, et les deux échecs de contenu (Q9, Q23)
  sont des passages qui contiennent le **nombre** mais pas la **phrase qui l'affirme**. La prochaine
  action est le **découpage** : paragraphes/sections plutôt que fenêtres de 1 100 caractères, ou
  **deux fenêtres** par document (la meilleure + la suivante), puis mesurer `passage-preuve`.
- **L'ordre compte.** Q8 refuse alors que la preuve est dans le **3ᵉ** extrait, derrière deux
  *datasheets*. Un **rerank** par entité/titre, un dédoublonnage des voisins, ou un prompt qui
  demande explicitement de lire les trois extraits avant de refuser sont des pistes ; le **7 B**
  (23/24, 591 ms dans le rapport auteur) lira peut-être mieux, à 3× le temps.
- **La requête de contenu doit couper les élisions et retirer les mots de question.** La fusion
  passe de **92 %** (tokenizer auteur) à **100 %** (élisions coupées, « selon »/« combien » retirés)
  sur ces 25 questions. C'est une correction de **tokenisation**, pas de modèle : à intégrer dans
  `chat_local --bibliotheque` pour les questions de contenu.
- **La citation mérite une vérification plus stricte.** Deux réponses justes (Q3, Q18) citent un
  extrait qui ne contient **pas** le fait ; le contrôle actuel (noms/nombres) ne le voit pas. Pour la
  Phase D, vérifier que **le passage cité contient le gold** (ou la phrase-preuve), pas seulement
  que les noms existent.
- **Le 3 B est utilisable** : 84 % de réponses justes, **91 %** quand la phrase-preuve est dans le
  passage, 602 ms, et **2/2** refus hors bibliothèque. Le frein n'est pas la lecture, c'est le
  **choix du passage** et l'**ordre**.
- **La mesure de la Phase D doit être « réponse avec preuve »**, pas « réponse » : un système peut
  répondre juste avec un passage qui ne contient pas la preuve (Q10), ou citer un mauvais rang
  (Q3, Q18). Le tableau de bord devrait suivre `retrieval@3`, `passage-preuve@1`, `réponse@1`,
  `citation_juste@1`, `fidélité@1`.

**Ligne de roadmap** : **R** (le lecteur) et la **Phase D** du plan d'usage.

## 6. Reproduire

```bash
# le run complet (25 questions, 3 répétitions, 3 B, température 0)
python3 tools/banc_rag_contenu.py --repetitions 3 --json reports/banc-rag-contenu.json

# le retrieval et les passages seulement, sans serveur
python3 tools/banc_rag_contenu.py --sans-llm --limite 25

# l'essai court
python3 tools/banc_rag_contenu.py --limite 1 --repetitions 1
```

Le banc écrit le JSON **après chaque question** (reprise possible) et met les 40 premières pages en
cache dans `work/textes-contenu/`. Les questions, les golds et les phrases-preuves sont dans
`tools/banc_rag_contenu.py` (`QUESTIONS`), donc le banc est **autoporteur** : le JSON ne dépend pas
d'un fichier de questions externe.

**Fichiers** : [`../tools/banc_rag_contenu.py`](../tools/banc_rag_contenu.py) (le banc) ·
[`banc-rag-contenu.json`](banc-rag-contenu.json) (les 25 questions, les 3 répétitions, les 2
négatifs) · `work/textes-contenu/` (le cache des 40 pages) · `work/verifier_questions_contenu.py`
(la vérification hors ligne des golds et des passages) · `work/mine_faits_contenu.py` (le minage
initial des faits).
