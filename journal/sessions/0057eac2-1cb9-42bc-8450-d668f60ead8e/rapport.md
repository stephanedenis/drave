# Session 0057eac2 — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-01/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `0057eac2-1cb9-42bc-8450-d668f60ead8e` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-01 15:03 |
| Durée | 0.7 h |
| Tours | 1 |
| Messages | 71 |
| Appels d'outils | 73 |
| Fichiers touchés | 4 |
| Commandes | 60 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du projet Drave. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Français, ton sobre, chiffres mesurés, négatifs écrits. Ne committe pas ; ne touche pas docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/. Écris uniquement dans reports/, tools/ (un banc) et work/.  MISSION : construire un **banc RAG à gold de contenu** (25 à 50 questions dont la ré … [2460 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du projet Drave. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Français, ton sobre, chiff … [2740 caractères tronqués]

*73 appels d'outils.* Actions notables :

- bash — Lister le dépôt, tools, dossier-vivant, reports RAG
- bash — Taille des fichiers clés
- read
- bash — Inspecter bm25-meta.json
- bash — Inspecter termes/index JSONL, GPU, modèle
- bash — Vérifier modèle GGUF et serveurs actifs
- bash — Statistiques sur la bibliothèque indexée
- bash — Vérifier le GGUF Qwen 3B
- bash — Lister des candidats français avec faits
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/mine_faits_contenu.py`
- bash — Miner les faits dans 160 documents
- bash — Voir le début des candidats minés
- bash — Voir les candidats 44-136 compactement
- bash — Retrouver les faits et chemins des candidats
- … et 53 autres

**Synthèse produite :**

⏵ Banc de contenu terminé, résultat transmis au parent

**Banc RAG à gold de contenu — 25 questions, 3 répétitions, 3 B, 0 °C.**

| mesure | valeur |
|---|---:|
| retrieval@3 BM25 / titre / **fusion** | 96 % / 88 % / **100 %** |
| fusion avec le tokenizer du banc auteur | 92 % (23/25) |
| réponse@1 | **84 %** (21 justes, 3 refus, 1 partielle) |
| citation@1 | 84 % |
| fidélité@1 | 96 % (95,5 % des non-refusées) |
| passage-preuve@1 (phrase exacte) | 88 % |
| contrôle négatif | **2/2 refus** |
| temps par appel 3 B | 602 ms |

**Lecture.** La fusion retrouve le bon document **25/25** ; le maillon faible est le **passage** : la phrase-preuve exacte n'y est que **22/25**. Trois échecs typés : Q7 réponse partielle (Austin sans le titre), Q8 refus alors que la preuve est dans le 3ᵉ extrait (deux *datasheets* Texas Instruments devant), Q9/Q23 passages qui contiennent le nombre mais pas la phrase qui l'affirme. Comparaison auteur : **100 %/86 %** ; le contenu fait **84 %**, écart non significatif à n = 25, mais la mesure est **favorable par construction** (titre nommé, sélecteur réglé). Le serveur 3 B est tombé une fois (Q21) ; reprise automatique, 25/25 mesurées.

**Fichiers écrits** :
- [`tools/banc_rag_contenu.py`](tools/banc_rag_contenu.py)
- [`reports/banc-rag-contenu.json`](reports/banc-rag-contenu.json)
- [`reports/rapport-banc-rag-contenu.md`](reports/rapport-banc-rag-contenu.md)

**Commande exacte** :
```bash
python3 tools/banc_rag_contenu.py --repetitions 3 --json reports/banc-rag-contenu.json
```

**Limites** : 25 questions choisies, sélecteur de passage réglé (`passage@1` 100 % = condition, pas généralisation) ; plusieurs golds de paratexte ; gold comparé par sous-chaîne ; copies/homonymes ; fidélité = détecteur, pas preuve. Aucun commit ; `docs/pilotage/*`, `AGENTS.md` et `journal/` non touchés.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/mine_faits_contenu.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/verifier_questions_contenu.py` | 2 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/banc_rag_contenu.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-banc-rag-contenu.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Lister le dépôt, tools, dossier-vivant, reports RAG
- **T1** Taille des fichiers clés
- **T1** Inspecter bm25-meta.json
- **T1** Inspecter termes/index JSONL, GPU, modèle
- **T1** Vérifier modèle GGUF et serveurs actifs
- **T1** Statistiques sur la bibliothèque indexée
- **T1** Vérifier le GGUF Qwen 3B
- **T1** Lister des candidats français avec faits
- **T1** Miner les faits dans 160 documents
- **T1** Voir le début des candidats minés
- **T1** Voir les candidats 44-136 compactement
- **T1** Retrouver les faits et chemins des candidats
- **T1** Vérifier définitions MEHARI et autres docs
- **T1** Vérifier gold, retrieval et passage des 25 questions
- **T1** Inspecter les passages sélectionnés des échecs
- **T1** Trouver doc inéducation et faits de remplacement
- **T1** Tester le sélecteur par phrase sur les 24 docs
- **T1** Retester avec tokens sans élision et score de couverture
- **T1** Diagnostiquer les scores de phrases
- **T1** Vérifier questions corrigées et scoring pondéré
- **T1** Vérifier les 25 questions finales
- **T1** Inspecter les 4 passages en échec
- **T1** Appliquer fenêtre glissante et préfixes, revérifier
- **T1** Inspecter passages 16 et 23
- **T1** Tester fenêtre 1500 et question 23 corrigée
- **T1** Fenêtre centrée sur la meilleure phrase
- **T1** Revenir à la fenêtre 1100 et corriger la question 16
- **T1** Mesurer le retrieval avec le tokenizer du banc auteur
- **T1** Date, port 8110, état git
- **T1** Compiler et essayer le banc sans LLM
- **T1** Corriger les négatifs non mesurés et retester
- **T1** Essai du banc avec le serveur 3 B
- **T1** Lire les réponses négatives du 3 B
- **T1** Ajouter les marqueurs de refus et retester
- **T1** Lancer le banc de contenu complet (25 questions)
- **T1** Inspecter les échecs du run
- **T1** Ajouter passage_preuve et preuve_top
- **T1** Lancer le banc complet avec 3 répétitions
- **T1** Inspecter Q7, Q15 et les échecs du run 3 reps
- **T1** Ajouter la reprise après erreur serveur
- … et 20 autres

## 4. Mesures et résultats marquants

- **T1** `47 [5] 300.0 La Colombiere 2014, Claude La Colombiere Sermons :: À la formation continue6, le nombre d’étudiants est passé de 7 810 en 2012-2013 à 8 500 en 2014-2015, ce qui correspond à une augmentat`
- **T1** `50 [5] Etude mobilite 2013 :: En fait, il est estimé6 qu’en 2017, le nombre total d’appareils mobiles correspondrait à environ 60 % de la population mondiale d’adultes.`
- **T1** `98 [4] nouveau projet 08 :: 8 — colophon Fondé en 2012 par Nicolas Langelier et Jocelyn Maclure. distribution Flammarion/Socadis : 514.277.8807 Nouveau Projet est imprimé au Québec sur du papier Rolla`
- **T1** `[01/3] non mesuré · R True (rang 1) · P True · Modélisation des Systèmes d'Information`
- **T1** `[02/3] non mesuré · R True (rang 1) · P True · UML 2 par la pratique`
- **T1** `[03/3] non mesuré · R True (rang 1) · P True · Le Guide Scrum (novembre 2020)`
- **T1** `questions 3 · llm False · retrieval@3_bm25 100.0% · retrieval@3_titre 66.7% · retrieval@3_fusion 100.0% · retrieval@3_fusion_auteur 100.0% · passage@1 100.0%`
- **T1** `[02/2] non mesuré · R True (rang 1) · P True · UML 2 par la pratique`
- **T1** `questions 2 · llm False · retrieval@3_bm25 100.0% · retrieval@3_titre 100.0% · retrieval@3_fusion 100.0% · retrieval@3_fusion_auteur 100.0% · passage@1 100.0%`
- **T1** `[01/1] juste      · R True (rang 1) · P True · Modélisation des Systèmes d'Information`
- **T1** `questions 1 · llm True · reponses 1 · retrieval@3_bm25 100.0% · retrieval@3_titre 100.0% · retrieval@3_fusion 100.0% · retrieval@3_fusion_auteur 100.0% · passage@1 100.0% · reponse@1 100.0% · reponse@`
- **T1** `[01/25] juste      · R True (rang 1) · P True · Modélisation des Systèmes d'Information`
- **T1** `[02/25] juste      · R True (rang 1) · P True · UML 2 par la pratique`
- **T1** `[03/25] juste      · R True (rang 1) · P True · Le Guide Scrum (novembre 2020)`
- **T1** `[04/25] juste      · R True (rang 1) · P True · Fusion de scénarios UML et génération de c`
- **T1** `[05/25] juste      · R True (rang 1) · P True · Modélisation centrée sur les processus`
- **T1** `[06/25] non_mesure · R True (rang 1) · P True · Initiation à la programmation objet avec J`
- **T1** `[07/25] juste      · R True (rang 1) · P True · Écriture et performativité du code source`
- **T1** `[08/25] refus      · R True (rang 3) · P True · Le MS-DOS`
- **T1** `[09/25] faux       · R True (rang 1) · P True · L'inéducation`
- **T1** `[10/25] juste      · R True (rang 1) · P True · C# pour les nuls`
- **T1** `[11/25] juste      · R True (rang 1) · P True · ITIL`
- **T1** `[12/25] juste      · R True (rang 1) · P True · Les Celtes`
- **T1** `[13/25] juste      · R True (rang 1) · P True · Architecture en 30 secondes`
- **T1** `[14/25] juste      · R True (rang 1) · P True · La physique surprise`
- **T1** `[15/25] juste      · R True (rang 1) · P True · Note COVID-19`
- **T1** `[16/25] juste      · R True (rang 1) · P True · Bien programmer en Java 7`
- **T1** `[17/25] juste      · R True (rang 1) · P True · Le Guide Scrum (juillet 2013)`
- **T1** `[18/25] juste      · R True (rang 1) · P True · Le Guide des certifications SI`
- **T1** `[19/25] juste      · R True (rang 2) · P True · La Voie`
- **T1** `[20/25] juste      · R True (rang 1) · P True · L'endettement ou le crépuscule des peuples`
- **T1** `[21/25] juste      · R True (rang 1) · P True · Lexicosémantique et sémantique`
- **T1** `[22/25] juste      · R True (rang 1) · P True · Les 100 schémas du management`
- **T1** `[23/25] faux       · R True (rang 1) · P True · Vérification de modèles de processus`
- **T1** `[24/25] juste      · R True (rang 1) · P True · Notes de cours INF-23299 – Génie logiciel`
- **T1** `[25/25] juste      · R True (rang 1) · P True · Oeuvres de Champlain`
- **T1** `questions 25 · llm True · reponses 25 · retrieval@3_bm25 96.0% · retrieval@3_titre 88.0% · retrieval@3_fusion 100.0% · retrieval@3_fusion_auteur 92.0% · passage@1 100.0% · reponse@1 84.0% · reponse@3r`
- **T1** `3 Le Guide Scrum (novembre 2020) | fid True [] [] | cite False rang 1`
- **T1** `6 Initiation à la programmation objet avec Java | fid True [] [] | cite False rang 1`
- **T1** `8 Le MS-DOS | fid True [] [] | cite False rang 3`
- **T1** `18 Le Guide des certifications SI | fid True [] [] | cite False rang 1`
- **T1** `21 Lexicosémantique et sémantique | fid False ['Selon Lexico-sémantique'] [] | cite True rang 1`
- **T1** `25 Oeuvres de Champlain | fid True [] [] | cite False rang 1`
- **T1** `[06/25] juste      · R True (rang 1) · P True · Initiation à la programmation objet avec J`
- **T1** `[07/25] faux       · R True (rang 1) · P True · Écriture et performativité du code source`
- **T1** `[15/25] non_mesure · R True (rang 1) · P True · Note COVID-19`
- **T1** `questions 25 · llm True · reponses 25 · retrieval@3_bm25 96.0% · retrieval@3_titre 88.0% · retrieval@3_fusion 100.0% · retrieval@3_fusion_auteur 92.0% · passage@1 100.0% · passage_preuve@1 88.0% · pre`
- **T1** `15 Note COVID-19 | fid True [] [] | cite False rang 1`
- **T1** `[2] catalogue/Texas Instruments, Incorporated [SLRS008,D/L293, L293D Quadruple Half-H Drivers (Rev. D) (946)/L293, L293D Quadruple Half-H Drivers (Rev. - Texas Instruments, Incorporated [SLRS008,D.pdf`
- **T1** `[23/25] refus      · R True (rang 1) · P True · Vérification de modèles de processus`
- **T1** `8:> **citation@1 84 %**, **fidélité@1 96 %**, **603 ms** par réponse. Le **contrôle négatif** est`
- **T1** `35:| **fidélité des réponses non refusées** | **95,8 %** (23/24) |`
- **T1** `37:| temps par réponse (appel 3 B) | **603 ms** |`
- **T1** `38:| temps total du run (25 × 3 + 2 × 3 appels) | **42,8 s** |`
- **T1** `53:| BM25 | 96 % | 84 % | 84 % | 96 % | 603 |`
- **T1** `54:| Titre seul | 88 % | 80 % | 76 % | 96 % | 603 |`
- **T1** `55:| **Fusion** | **100 %** | **84 %** | **84 %** | **96 %** | **603** |`
- **T1** `56:| Fusion, tokenizer auteur | 92 % | 80 % | 80 % | 96 % | 603 |`
- **T1** `108:| **contenu** (ce banc) | 25 | **100 %** | **84 %** | **84 %** | **96 %** | **603** |`
- **T1** `174:  passage, 603 ms, et **2/2** refus hors bibliothèque. Le frein n'est pas la lecture, c'est le`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 59, in <module> KeyError: 9 [exit code: 1]

