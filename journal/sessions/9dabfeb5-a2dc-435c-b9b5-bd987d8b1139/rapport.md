# Session 9dabfeb5 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `9dabfeb5-a2dc-435c-b9b5-bd987d8b1139` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 01:51 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 22 |
| Appels d'outils | 39 |
| Fichiers touchés | 1 |
| Commandes | 33 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **20 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis `reports/r21-filtre.json` par script python ciblé (pas en entier). CPU uniquement.  OBJECTIF : la fiche de la mesure **R21 filtre classique 12 sections** est absente (`reports/rapport-r21-filtre.md` n'existe pa … [2207 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **20 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2487 caractères tronqués]

*39 appels d'outils.* Actions notables :

- bash — Lister fichiers R21 et état Git
- bash — Inspecter structure JSON R21
- bash — Afficher dispositif, résumé et clés JSON
- bash — Localiser pré-enregistrement et références R21
- bash — Chercher dossiers et pré-enregistrements R21 filtre
- bash — Vérifier clés restantes du JSON
- read
- job_kill
- bash — Calculer statistiques exactes par bras
- bash — Chercher pré-enregistrement et historique filtre
- bash — Lister work/memoire et fichiers pré-enregistrement
- bash — Repérer passages filtre dans rapport gist
- bash — Inspecter commit 12 sections R21
- bash — Chercher références pré-enregistrement filtre
- … et 23 autres

**Synthèse produite :**

⏵ Fiche reconstituée, validée et transmise au parent

1. fait — `reports/rapport-r21-filtre.md` créée depuis le JSON : filtre 93,3 % (28/30), filtre_section 83,3 %, bm25 93,3 %, bm25_top3 100 %, full 13,3 % (26/30 inventés), closed_book 0 % (30/30 refus), 3/30 full tronqués.
2. fichiers — seul fichier créé : `reports/rapport-r21-filtre.md` ; sources : `reports/r21-filtre.json`, `reports/rapport-r21-filtre-16sections.md`, `reports/rapport-r21-gist.md`, `reports/r21-filtre-ordre.json`, `tools/r21_filtre.py` ; aucun fichier existant modifié.
3. mesure — validation Python des taux JSON, liens relatifs et égalité filtre/bm25 (30/30) : OK ; `wc -l` = 249 ; `git status --short` = `?? reports/rapport-r21-filtre.md`.
4. contrôle négatif — `closed_book` 0/30 exact, 30/30 refus « (inconnu) (section 4) » ; `full` 26/30 codes inventés pour 4/30 exacts ; `filtre_section` 5/30 sans code ; 2 refus faux positifs sur bon code.
5. ce qui pourrait le rendre faux — filtre/bm25 identiques 30/30 ; `citation_2` devinée ; compteur refus artificiel ; JSON antérieur au correctif d'élision `a5d94df3f` ; troncature inférée de `entree_jetons == 6144` ; une seule graine ; banc synthétique n = 30 ; pas de pré-enregistrement 12 sections.
6. limites — non testés : documents réels, autres entités/questions/modèles/langues/lexiques, n > 30, tests statistiques, 32 sections, citation des bras sans étiquette ; reconstitution sans nouveau run.
7. prochaine action — rejouer `tools/r21_filtre.py` corrigé sur les deux graines, ajouter un drapeau troncature, corriger le compteur refus, étiqueter ou retirer `citation_2`, séparer filtre vs bm25, pré-enregistrer avant run.
8. diff d'état — ligne pour en-cours : « R2.1 : fiche 12 sections reports/rapport-r21-filtre.md reconstituée le 2026-12-19 depuis reports/r21-filtre.json (filtre 93,3 %, bm25_top3 100 %, full 13,3 %, 3/30 tronqués) ; aucun fichier existant modifié ; pré-enregistrement 12 sections introuvable. »
9. commit — aucun.
10. blocage — aucun (pré-enregistrement 12 sections introuvable, documenté dans la fiche).

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `reports/rapport-r21-filtre.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Lister fichiers R21 et état Git
- **T1** Inspecter structure JSON R21
- **T1** Afficher dispositif, résumé et clés JSON
- **T1** Localiser pré-enregistrement et références R21
- **T1** Chercher dossiers et pré-enregistrements R21 filtre
- **T1** Vérifier clés restantes du JSON
- **T1** Calculer statistiques exactes par bras
- **T1** Chercher pré-enregistrement et historique filtre
- **T1** Lister work/memoire et fichiers pré-enregistrement
- **T1** Repérer passages filtre dans rapport gist
- **T1** Inspecter commit 12 sections R21
- **T1** Chercher références pré-enregistrement filtre
- **T1** Chercher pré-enregistrement dans historique et logs
- **T1** Lire en-têtes logs filtre et JSON ordre
- **T1** Comparer les deux graines et échecs filtre
- **T1** Lire récit filtre et fichiers Git associés
- **T1** Chercher mentions pré-enregistrement et index
- **T1** Extraire distributions citations, troncature et échecs
- **T1** Détailler citations, troncature et échecs
- **T1** Vérifier arguments par défaut et statut work
- **T1** Vérifier config modèle, troncature et métriques
- **T1** Chercher protocole filtre dans le digest de session
- **T1** Lire pré-enregistrement 16 sections voisin
- **T1** Détailler refus et troncature full
- **T1** Vérifier correctif, absence fiche et docstring
- **T1** Résumé comparatif des deux graines
- **T1** Vérifier absence pré-enregistrement 12 sections
- **T1** Comparer sorties 12 et 16 sections
- **T1** Lire définitions métriques et inférence
- **T1** Voir le diff du correctif d'élision
- **T1** Vérifier échecs du filtre et citations
- **T1** Vérifier en-tête, taille et état Git
- **T1** Contrôler taux, liens et affirmation filtre/bm25

## 4. Mesures et résultats marquants

- **T1** `[still running after 60000ms; moved to background job bash-4334]`
- **T1** `2c50496be R2.1 — la désambiguïsation se joue sur la séparation des concurrents : adjacents 100 %, absents 94,4 %, séparés 4,4 % ; un filtre d'entités classique fait 93,3 % à 118 jetons sans oracle (do`
- **T1** `11:> (93,3 %, citation 90,0 %) fait un peu mieux ; le filtre, lui, ne sait pas où est le fait.`
- **T1** `180:**Lecture.** Le filtre rend **88,3 %** à **118 jetons**, sans oracle — le gist n'est pas nécessaire.`
- **T1** `231:sans savoir où est le fait. Le gist oracle (93,3 %, citation 90 %) fait un peu mieux ; le filtre, lui,`
- **T1** `journal/2026-12-04/README.md:48:| 12:06 | `2c50496be` | R2.1 — la désambiguïsation se joue sur la séparation des concurrents : adjacents 100 %, absents 94,4 %, séparés 4,4 % ; un filtre d'entités clas`
- **T1** `journal/2026-12-04/README.md:49:| 12:17 | `f22fb19b4` | R2.1 (réplication du filtre) — 60 documents : filtre 88,3 %, bm25_top3 98,3 %, document entier 10,0 % ; instrument 30/30 sur les deux graines |`
- **T1** `journal/2026-12-04/README.md:51:| 12:25 | `5fa053e2c` | R2.1/N5-contenu — le filtre est indépendant du modèle (1,000 au 0,5B, 88,3 % au 3B) mais le contexte long fait moins de mal au petit (0,533 cont`
- **T1** `journal/2026-12-04/memoire.md:16:| 12:06 | `2c50496be` | R2.1 — la désambiguïsation se joue sur la séparation des concurrents : adjacents 100 %, absents 94,4 %, séparés 4,4 % ; un filtre d'entités cla`
- **T1** `journal/2026-12-04/memoire.md:58:**R2.1 — le filtre d'entités.** Le modèle résout quand les concurrents sont **adjacents** (100 %) ou`
- **T1** `journal/2026-12-04/memoire.md:59:**absents** (94,4 %), pas quand du texte les **sépare** (4,4 %). Un filtre classique (23 modificateurs)`
- **T1** `journal/2026-12-04/modele.md:14:| 12:25 | `5fa053e2c` | R2.1/N5-contenu — le filtre est indépendant du modèle (1,000 au 0,5B, 88,3 % au 3B) mais le contexte long fait moins de mal au petit (0,533 cont`
- **T1** `journal/2026-12-04/docs.md:14:| 12:17 | `f22fb19b4` | R2.1 (réplication du filtre) — 60 documents : filtre 88,3 %, bm25_top3 98,3 %, document entier 10,0 % ; instrument 30/30 sur les deux graines | `e`
- **T1** `Loading weights:   0%|          | 0/434 [00:00<?, ?it/s]`
- **T1** `Loading weights:   6%|▌         | 27/434 [00:00<00:01, 257.05it/s]`
- **T1** `Loading weights:  12%|█▏        | 53/434 [00:00<00:01, 258.40it/s]`
- **T1** `Loading weights:  20%|██        | 87/434 [00:00<00:01, 290.62it/s]`
- **T1** `Loading weights:  27%|██▋       | 117/434 [00:00<00:01, 289.85it/s]`
- **T1** `Loading weights:  34%|███▍      | 148/434 [00:00<00:00, 288.75it/s]`
- **T1** `Loading weights:  41%|████      | 179/434 [00:00<00:00, 294.91it/s]`
- **T1** `Loading weights:  48%|████▊     | 209/434 [00:00<00:00, 279.88it/s]`
- **T1** `Loading weights:  56%|█████▌    | 242/434 [00:00<00:00, 283.86it/s]`
- **T1** `Loading weights:  63%|██████▎   | 275/434 [00:00<00:00, 297.35it/s]`
- **T1** `Loading weights:  70%|███████   | 305/434 [00:01<00:00, 278.24it/s]`
- **T1** `Loading weights:  78%|███████▊  | 337/434 [00:01<00:00, 289.98it/s]`
- **T1** `Loading weights:  85%|████████▍ | 367/434 [00:01<00:00, 272.24it/s]`
- **T1** `Loading weights:  92%|█████████▏| 398/434 [00:01<00:00, 278.87it/s]`
- **T1** `Loading weights:  98%|█████████▊| 427/434 [00:01<00:00, 271.93it/s]`
- **T1** `Loading weights: 100%|██████████| 434/434 [00:01<00:00, 283.47it/s]`
- **T1** `Loading weights:   7%|▋         | 29/434 [00:00<00:01, 274.47it/s]`
- **T1** `Loading weights:  15%|█▍        | 64/434 [00:00<00:01, 304.79it/s]`
- **T1** `Loading weights:  22%|██▏       | 97/434 [00:00<00:01, 315.46it/s]`
- **T1** `Loading weights:  30%|██▉       | 129/434 [00:00<00:01, 300.39it/s]`
- **T1** `Loading weights:  37%|███▋      | 160/434 [00:00<00:00, 296.96it/s]`
- **T1** `Loading weights:  44%|████▍     | 190/434 [00:00<00:00, 297.41it/s]`
- **T1** `Loading weights:  51%|█████     | 220/434 [00:00<00:00, 282.71it/s]`
- **T1** `Loading weights:  58%|█████▊    | 251/434 [00:00<00:00, 289.36it/s]`
- **T1** `Loading weights:  65%|██████▍   | 281/434 [00:00<00:00, 272.46it/s]`
- **T1** `Loading weights:  72%|███████▏  | 314/434 [00:01<00:00, 271.93it/s]`
- **T1** `Loading weights:  79%|███████▉  | 342/434 [00:01<00:00, 272.88it/s]`
- **T1** `Loading weights:  86%|████████▌ | 374/434 [00:01<00:00, 263.51it/s]`
- **T1** `Loading weights:  95%|█████████▍| 411/434 [00:01<00:00, 282.85it/s]`
- **T1** `Loading weights: 100%|██████████| 434/434 [00:01<00:00, 287.58it/s]`
- **T1** `**R2.1 — le filtre d'entités.** Le modèle résout quand les concurrents sont **adjacents** (100 %) ou`
- **T1** `**absents** (94,4 %), pas quand du texte les **sépare** (4,4 %). Un filtre classique (23 modificateurs)`
- **T1** `retrouve **30/30** la phrase exacte et rend **88,3 %** (3B, 60 documents) et **1,000** (0,5B) à`
- **T1** `f22fb19b4 R2.1 (réplication du filtre) — 60 documents : filtre 88,3 %, bm25_top3 98,3 %, document entier 10,0 % ; instrument 30/30 sur les deux graines`
- **T1** `reports/INDEX.md:1008:| [rapport-r21-filtre-16sections.md](rapport-r21-filtre-16sections.md) | R2.1 — R21 filtre classique, fenêtre 16 sections bornée à 6 144 jetons : filtre 93,3 %, bm25_top3 100 %, `
- **T1** `reports/README.md:113:- **18/12** — N4.11 [`rapport-n4-11-couverture-regles.md`](rapport-n4-11-couverture-regles.md)  ; N4.12 [`rapport-n4-12-robustesse.md`](rapport-n4-12-robustesse.md)  · [`rapport-`
- **T1** `9238:1. **La citation des bras du filtre est invalide** (point 3) : sans étiquette de section, `citation_2` compte un « section 2 » inventé ; la colonne du tableau et « le 3B cite 43 % » de la synthès`
- **T1** `9270:1. **La citation des bras du filtre** : sans étiquette de section, elle ne mesure rien — or la citation est présentée comme la moitié de la porte R2.1, et la synthèse en tire « le 3B cite 43 % ».`
- **T1** `- **Question** : le filtre d'entités classique R2.1 (12 sections : filtre 88,3 % à 118 jetons,`
- **T1** `- **Critère** : descriptif ; comparer aux 12 sections (filtre 88,3 %, full/closed_book) ; noter`
- **T1** `la troncature éventuelle à 6 144 et les contrôles closed_book ~0 % ; si OOM/échec, négatif`
- **T1** `# R2.1 — R21 filtre classique, 12 sections : filtre 93,3 %, bm25_top3 100 %, full 13,3 % et 3/30 entrées tronquées`
- **T1** `> **Chiffre** : 30 documents, 12 sections, graine 20261203 — `filtre` **93,3 % (28/30)** (citation §2 33,3 %, 118,1 jetons), `filtre_section` **83,3 % (25/30)**, `bm25` **93,3 % (28/30)**, `bm25_top3``
- **T1** `> **Comparaisons** : 16 sections ([`rapport-r21-filtre-16sections.md`](rapport-r21-filtre-16sections.md)) — `filtre` 93,3 % identique, `bm25_top3` 100 %, `full` 16,7 % (contre 13,3 %), troncature 3/30`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "<string>", line 8, in <module>     print(nom, 'citation counts', dict(sorted(c.items())))                                        ~~~~~~^^^^^^^^^^^ T

