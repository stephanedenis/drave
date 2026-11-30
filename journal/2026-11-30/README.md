# 2026-11-30

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-11-30/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**5 commits** · **1 session(s)** · **3 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| docs | 2 | [docs.md](docs.md) |
| memoire | 2 | [memoire.md](memoire.md) |
| modele | 1 | [modele.md](modele.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `868aa6c8-7570-437a-a51a-c50d37c2e49c` | Comparaison Drave natif et Panini-nipada | 2026-11-27 08:10 | 64.0 h | [rapport](../sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/rapport.md) · [digest](../sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 00:06 | `88eb6f20f` | en-cours — la date suit le commit : 2026-11-30, 00 h 06 |
| 00:06 | `a33e07198` | en-cours — la date de la passe reste au 29/11 (le commit est daté du 29/11) |
| 00:06 | `d3441db62` | portes — la passe du 29/11 21 h 55 après la Phase A : 94/96, 2 rouges tolérées (indice, melange) ; tableaux, document, vision, ocr vertes |
| 08:35 | `811699af8` | N6.8 — le banc sémantique : les 14 atomes apparient les traductions des 31 articles DUDH (fra/eng), cosinus centré MRR 0,3475 P@1 0,2581 p 0,0020 sans mots communs ; le lexical tombe de 0,842 à 0,235 |
| 08:46 | `d9275373c` | Phase C — le modèle local 3–7 B : Qwen2.5-3B-Instruct 23/24 (95,8 %) à 123 tok/s, 7B 23/24 à 71 tok/s, 0,5B 17/24 (hallucinations) ; le 3B est recommandé (2,1 Go, GPU 2× RTX 5000) |

## Le récit de la journée (écrit à la main)

<!-- notes -->
**N6.8 — les atomes traversent la langue.** Sur les **31 articles** de la DUDH appariés fra/eng,
la signature d'un article français retrouve son article anglais par les **14 atomes** : cosinus
centré **MRR 0,3475**, **P@1 0,2581**, **p 0,0001**, **sans mots communs** (57 cognates retirés) ;
le baseline **lexical** tombe de **0,842** à **0,235**, sous les atomes. Le verdict « le sens ne
classe pas » valait pour les **titres** et le **reranking** ; au niveau de l'article, les atomes
portent un signal **indépendant des mots**. [Fiche](../../reports/rapport-banc-semantique.md).

**Le 3 B local.** Sur 24 invites, **Qwen2.5-3B-Instruct Q4_K_M** fait **23/24 (95,8 %)** à
**123 tok/s** et **10/10 au banc dur**, le **7B** **23/24** et **10/10** à 71 tok/s, le **0,5 B** **17/24** (5/10 au dur) (Brésil « français », Joconde
« Monet », 4 continents, vitesse de la lumière ×1 000…) et le 1,5 B distill 10/24. GPU
**2 × RTX 5000 (16 Go)**, démarrage 2 s. **Le 3 B est recommandé** (2,1 Go, 0 $).
[Fiche](../../reports/rapport-modele-local.md). L'assistant est **utilisable** :
`drave chat-local` (une fois ou REPL) — testé « capitale de la France ? » → *Paris*,
« qui a écrit Les Misérables ? » → *Victor Hugo*, puis « en quelle année ? » → *1802*.
Le **RAG local** (`--bibliotheque`) : 5 questions → la bibliothèque → le 3 B ; **2 à 4 réponses
sourcées selon la température, 0 hallucination**, 0,6–2,1 s ; sans les passages, 0/5 — le maillon
faible est le retrieval. [Fiche](../../reports/rapport-rag-local.md).

**Le RAG mesuré.** 50 questions « qui a écrit X ? » (gold dans le chemin), 3 répétitions à 0 °C :
**retrieval@3 70 %, réponse@1 60 %, citation@1 58 %, fidélité@1 98 %**, 199 ms (top 5 : 66 % ; 7 B : 66 %, citation 70 %) ; le **contrôle de
citation** attrape les noms et chiffres absents des passages. **FR/DE** : transfert bge **bloqué**
(serveur instable), co-occurrence **négative** (MRR 0,1199, p 0,63). **14 B** : serveur **instable**
(tombe après ~10–13 requêtes). [Fiche RAG](../../reports/rapport-banc-rag.md) ·
[FR/DE](../../reports/rapport-lexique-de.md).
<!-- /notes -->
