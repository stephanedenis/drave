# Session 466fc2ad — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-11-26/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `466fc2ad-b8da-4c43-9f38-97f2602b1f72` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-26 18:07 |
| Durée | 0.3 h |
| Tours | 1 |
| Messages | 57 |
| Appels d'outils | 60 |
| Fichiers touchés | 2 |
| Commandes | 48 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Tu écris DEUX nouveaux fichiers, rien d'autre, aucun commit : `reports/rapport-boucle-raisonnement.md` (la fiche) et `reports/boucle-raisonnement.json` (les données brutes). Réponds en français.  CONVENTIONS (à respecter absolument). Lis `docs/methode/resultats.md` : une fiche porte le chiffre, la mesure, le dispositif, le **contrôle négatif** … [4868 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Tu écris DEUX nouveaux fichiers, rien d'autre, aucun commit : `re … [5148 caractères tronqués]

*60 appels d'outils.* Actions notables :

- read
- bash — Lister reports et vérifier l'outil
- bash — Lire le début de garde_boucle.py
- bash — Vérifier la trace de session
- bash — Lancer garde_boucle sans argument
- bash — Lancer la garde sur la trace et capturer le rc
- bash — Sortie JSON de la garde
- bash — Extraire les 3 pas et les statistiques de contrôle
- bash — Chercher un script de déciles existant
- bash — Lire le reste de garde_boucle.py
- bash — Calculer comptes, répétitions et déciles directement
- bash — Vérifier variantes d'événements et déciles
- bash — Tester les déciles par blocs et variantes de comptage
- bash — Comparer conventions de déciles
- … et 44 autres

**Synthèse produite :**

⏵ Rédaction de la réponse finale et des preuves

Deux fichiers écrits, aucun commit, rien d'autre touché.

\## 1. `reports/rapport-boucle-raisonnement.md` — 98 lignes (≤ 120)

```
\# 27 h dans deux pas de raisonnement — la boucle se paie en délai, pas en jetons

> **Ligne de roadmap** : — (méthode DSH) · **Date** : 2026-11-26 ·
> **Verdict** : ✅ **27,09 h** et **43 434 jetons** de raisonnement perdus dans **2 pas longs sur 266** (8,79 h et
> 18,30 h ; un troisième, **50 min 53 s**, est signalé par l'outil) ; ✅ la même signature dans les deux —
> répétition `**the` de **89,0 %** puis **97,4 %**, délai moyen de **1 739** puis **2 610 ms**, **81 570 ms** au
> pire — et un **contrôle négatif** net : **263** pas sur 266 ne sont pas signalés, **242** durent moins d'une
> minute ; ⚠️ la cause est la **porte** `maxTokens` 256 000 + `reasoningEffort: max` **sans échéance** — ni outil
> bloqué (**368** appels, **368** résultats) ni réseau (les jetons arrivent, de plus en plus espacés).
```

Sections : Ce qui est mesuré (tableau des 3 pas) · La progression du délai (deux séries de déciles) · Le contrôle négatif (263/266, 242 < 1 min, 21 pas de plus d'une minute) · La cause de porte · Ce que ça change (règle des 30 min d'`AGENTS.md`, `tools/garde_boucle.py`, plafond 32 768) · Ce qui pourrait la rendre fausse (5 puces). Liens relatifs vers `../tools/garde_boucle.py`, `../AGENTS.md`, `boucle-raisonnement.json`.

\## 2. `reports/boucle-raisonnement.json` — 182 lignes

```
{
  "date": "2026-11-26",
  "ligne": "— (méthode DSH)",
  "session": "f0a900f6-8039-4d1e-b9c5-c2526111472c",
  "modele": "deepseek-flash",
  "reglages": {
    "reasoningEffort": "max",
    "maxTokens": 256000,
    "echeance_murale": null,
    "delai_inactivite_flux_s": 300
  },
```

Objet : `pas` (3 entrées, avec `durée_s`, `tokens`, `tok_s`, `repetition`, `delai_moyen_ms`, `delai_max_ms`, `4gramme`, `occurrences`, + déciles, `dt_nuls`, mots `**the`), `controle` (266/3/263/242/0.066, plus les champs qui documentent la portée), `outil`, `seuils`, `total`, `profil_dsh`, `methode`, `verdict`.

\## Vérifications

```
$ python3 -c "import json;json.load(open('reports/boucle-raisonnement.json'))"
OK json.load
valide · pas 3 · signales 3 · propres 263 · pas_longs 2

$ wc -l reports/rapport-boucle-raisonnement.md
98

$ liens relatifs
  ../tools/garde_boucle.py -> OK
  boucle-raisonnement.json -> OK
  ../AGENTS.md -> OK

$ croisement automatique des chiffres fiche → JSON
chiffres de la fiche absents du JSON : aucun

… [761 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/boucle-raisonnement.json` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md` | 1 | 6 |

### Commandes exécutées (échantillon)

- **T1** Lister reports et vérifier l'outil
- **T1** Lire le début de garde_boucle.py
- **T1** Vérifier la trace de session
- **T1** Lancer garde_boucle sans argument
- **T1** Lancer la garde sur la trace et capturer le rc
- **T1** Sortie JSON de la garde
- **T1** Extraire les 3 pas et les statistiques de contrôle
- **T1** Chercher un script de déciles existant
- **T1** Lire le reste de garde_boucle.py
- **T1** Calculer comptes, répétitions et déciles directement
- **T1** Vérifier variantes d'événements et déciles
- **T1** Tester les déciles par blocs et variantes de comptage
- **T1** Comparer conventions de déciles
- **T1** Tester array_split
- **T1** Chercher maxTokens 32768
- **T1** Vérifier si une fiche existe déjà et la règle des 30 min
- **T1** Lire le passage de continuite.md
- **T1** Lire le digest de la session parente
- **T1** Chercher les chiffres dans le digest
- **T1** Lire les déciles du digest
- **T1** Calculer déciles en blocs fixes N//10
- **T1** Chercher les occurrences du 4-gramme dans le digest
- **T1** Chercher le profil DSH maxTokens 32768
- **T1** Chercher le réglage maxTokens du profil DSH
- **T1** Lire les réglages DSH importés
- **T1** Lire la configuration du profil dsh-tui
- **T1** Lister les pas propres les plus répétitifs
- **T1** Statistiques de répétition par seuil de durée
- **T1** Inspecter les événements de flux et usage
- **T1** Compter les types d'événements de la trace
- **T1** Apparier appels et résultats d'outils
- **T1** Inspecter la structure d'un résultat d'outil
- **T1** Apparier appels et résultats par toolCallId
- **T1** Vérifier interrupted et rc=0
- **T1** Chercher CUDA_ERROR_INVALID_PTX
- **T1** Calculer dt nuls et caractères par fragment
- **T1** Compléter le JSON et valider
- **T1** Ajouter le déclencheur et la durée du pas le plus répété
- **T1** Compter les lignes et valider le JSON
- **T1** Vérifier les liens relatifs et les titres
- … et 8 autres

## 4. Mesures et résultats marquants

- **T1** `produire : le modèle répétait « **the **the **the … » (90 % puis 98 % des mots)`
- **T1** `et le délai inter-token montait de 11 ms à 81 s. Aucun garde-fou ne l'a arrêtée ;`
- **T1** `répétition = (occurrences du 4-gramme de mots le plus fréquent × 4) / mots du`
- **T1** `2 000 ms.`
- **T1** `traceback. 100 % hors-ligne.`
- **T1** `garde-boucle · f0a900f6 · seuils : durée > 300 s · rép. > 30,0 % · délai moyen > 2 000 ms`
- **T1** `2     1  24/11 21:46   2 min 00 s    9 887    82,3    0,4 %  ok`
- **T1** `2     2  24/11 21:48   4 min 04 s   10 129    41,5    0,3 %  ok`
- **T1** `3     1  24/11 22:10   1 min 14 s    5 925    79,8    0,5 %  ok`
- **T1** `4     1  24/11 22:16   1 min 47 s    8 420    78,3    0,3 %  ok`
- **T1** `5     2  25/11 08:09   4 min 53 s   13 944    47,5    0,3 %  ok`
- **T1** `6     1  25/11 08:28   4 min 38 s   23 850    85,9    0,5 %  ok`
- **T1** `6     8  25/11 08:42   1 min 40 s    8 389    83,6    0,6 %  ok`
- **T1** `8     6  25/11 10:13   2 min 09 s    5 062    39,3    0,6 %  ok`
- **T1** `10     2  25/11 11:43   1 min 45 s    5 471    52,1    0,4 %  ok`
- **T1** `10     3  25/11 11:45   3 min 13 s    9 308    48,3    0,6 %  ok`
- **T1** `10     4  25/11 11:48   1 min 56 s    5 350    46,2    0,6 %  ok`
- **T1** `10     5  25/11 11:50   1 min 48 s    6 563    60,5    0,5 %  ok`
- **T1** `10     7  25/11 11:54   1 min 58 s    7 611    64,3    0,9 %  ok`
- **T1** `10     9  25/11 11:57   1 min 33 s    8 123    86,9    1,5 %  ok`
- **T1** `10    10  25/11 11:58   1 min 23 s    7 995    96,6    1,7 %  ok`
- **T1** `10    15  25/11 12:04   2 min 18 s   16 222   117,5    6,6 %  ok`
- **T1** `11     5  25/11 13:05       8,79 h   18 189     0,6   89,0 %  ⚠ durée+répétition`
- **T1** `12     1  25/11 21:54   2 min 39 s    3 750    23,6    6,1 %  ok`
- **T1** `12     3  25/11 21:58  50 min 53 s   10 494     3,4   71,5 %  ⚠ durée+répétition`
- **T1** `12     4  25/11 22:49      18,30 h   25 245     0,4   97,4 %  ⚠ durée+répétition+délai`
- **T1** `pire pas : tour 12 pas 4 — 18,30 h · 25 245 tokens · rép. 97,4 %`
- **T1** `f"rép. > {pct(seuils[1])} · délai moyen > 2 000 ms")`
- **T1** `mots 8993 | 'the' 8460 (94.1 %)`
- **T1** `top 4-gramme ('**the', '**the', '**the', '**the') chevauche: 18189 (89.1 %) | non chev: 2002 (89.0 %) mots couverts 8008`
- **T1** `mots 5129 | 'the' 4368 (85.2 %)`
- **T1** `top 4-gramme ('**the', '**the', '**the', '**the') chevauche: 10494 (71.6 %) | non chev: 917 (71.5 %) mots couverts 3668`
- **T1** `mots 12591 | 'the' 12410 (98.6 %)`
- **T1** `top 4-gramme ('**the', '**the', '**the', '**the') chevauche: 25245 (97.2 %) | non chev: 3065 (97.4 %) mots couverts 12260`
- **T1** `tokens 18189 mots 8993 gram 8990 | **the 8099 (90.1 %) | the 8443 (93.9 %)`
- **T1** `top4 ('**the', '**the', '**the', '**the') cnt 8008 (89.08 % des 4-grammes)`
- **T1** `N 18189 zeros 10116 (55.6 %) somme_s 31639.6`
- **T1** `tokens 10494 mots 5129 gram 5126 | **the 3931 (76.6 %) | the 4364 (85.1 %)`
- **T1** `top4 ('**the', '**the', '**the', '**the') cnt 3668 (71.56 % des 4-grammes)`
- **T1** `N 10494 zeros 5694 (54.3 %) somme_s 3053.2`
- **T1** `tokens 25245 mots 12591 gram 12588 | **the 12298 (97.7 %) | the 12391 (98.4 %)`
- **T1** `top4 ('**the', '**the', '**the', '**the') cnt 12238 (97.22 % des 4-grammes)`
- **T1** `N 25245 zeros 14445 (57.2 %) somme_s 65878.4`
- **T1** `docs/archive/plan-mla-vision.md:26:DeepSeek-V3, contre 2 × 128 × 128 = 32 768 pour une attention à 128 têtes). Le`
- **T1** `docs/theorie/synthese/07-modeles-alternatifs-entree-sortie.md:88:- **La langue est un petit paramètre** : **1,33 %** des poids (32 768 au dernier étage), bascule **5 ms**,`
- **T1** `reports/rapport-attention-creuse.md:46:| 32 768 | 0,1 % |`
- **T1** `reports/rapport-gpu-topk-tout.md:24:| 32 768 | **0,29** | 0,35 | 30,97 | fusionné (×1,2) |`
- **T1** `reports/07/p1.md:66:| 3 | où le brancher ? | LoRA sur le **dernier étage** seul ✓ | **−44,6 %** pour **32 768** poids = **1,33 %** (84 % du gain) | ✓✓ la **surface** suffit |`
- **T1** `reports/07/p1.md:116:2. **La langue est un paramètre de 1,33 %** ✓✓ (32 768 poids au dernier étage), qui **commande la sortie** ✓ et`
- **T1** `reports/07/p1.md:327:| **dernier étage** (rang 8 ✓) | **32 768** | **1,33 %** | **1,7714** ✓✓ (−44,6 %) | 2,7439 (+44,4 %) |`
- **T1** `reports/07/p1.md:330:* **LE DERNIER ÉTAGE SUFFIT PRESQUE** ✓✓ : avec **32 768 paramètres** — **1,33 %** du modèle ✓✓ — il prend`
- **T1** `reports/07/p1.md:466:| la **langue** est un paramètre **petit** | adaptateur au dernier étage | **32 768** poids = **1,33 %** ✓✓ |`
- **T1** `fragment répété — `**the` pesait **90 %** puis **98 %** des mots — et un **délai inter-token** qui monte`
- **T1** `(11 ms → 81 s).`
- **T1** `642:  décile 0:   1818 tok  mean     11.3 ms  max     307 ms   11-25 13:05:40 → 11-25 13:06:00`
- **T1** `643:  décile 1:   1818 tok  mean     37.3 ms  max     720 ms   11-25 13:06:00 → 11-25 13:07:08`
- **T1** `644:  décile 2:   1818 tok  mean    201.6 ms  max    3172 ms   11-25 13:07:08 → 11-25 13:13:15`
- **T1** `645:  décile 3:   1818 tok  mean    507.3 ms  max    7891 ms   11-25 13:13:15 → 11-25 13:28:37`
- **T1** `646:  décile 4:   1818 tok  mean    949.1 ms  max   11510 ms   11-25 13:28:37 → 11-25 13:57:22`
- **T1** `647:  décile 5:   1818 tok  mean   1455.3 ms  max   11490 ms   11-25 13:57:22 → 11-25 14:41:28`
- **T1** `648:  décile 6:   1818 tok  mean   2334.8 ms  max   16395 ms   11-25 14:41:28 → 11-25 15:52:13`
- **T1** `649:  décile 7:   1818 tok  mean   3238.6 ms  max   43422 ms   11-25 15:52:13 → 11-25 17:30:21`
- **T1** `650:  décile 8:   1818 tok  mean   3566.6 ms  max   57238 ms   11-25 17:30:21 → 11-25 19:18:25`
- **T1** `651:  décile 9:   1818 tok  mean   5080.8 ms  max   38015 ms   11-25 19:18:25 → 11-25 21:52:22`
- **T1** `656:  décile 0:   1049 tok  mean     11.4 ms  max     289 ms   11-25 21:58:28 → 11-25 21:`
- **T1** `829:| tour 11, pas 5 | 25/11 13:05:38 | 25/11 21:52:59 (**abort**) | **8 h 47** | 18 189 | 54 089 car., **90 % « \*\*the »** |`
- **T1** `838:- **Le débit s'effondre à l'intérieur de la boucle** : délai inter-token par décile, pas de 13:05 → **11 ms → 37 → 202 → 507 → 949 → 1 455 → 2 335 → 3 239 → 3 567 → 5 081 ms** (max 57 s). Pas de 2`
- **T1** `décile 0:   1818 tok  mean     11.3 ms  max     307 ms   11-25 13:05:40 → 11-25 13:06:00`
- **T1** `décile 1:   1818 tok  mean     37.3 ms  max     720 ms   11-25 13:06:00 → 11-25 13:07:08`
- **T1** `décile 2:   1818 tok  mean    201.6 ms  max    3172 ms   11-25 13:07:08 → 11-25 13:13:15`
- **T1** `décile 3:   1818 tok  mean    507.3 ms  max    7891 ms   11-25 13:13:15 → 11-25 13:28:37`
- **T1** `décile 4:   1818 tok  mean    949.1 ms  max   11510 ms   11-25 13:28:37 → 11-25 13:57:22`
- **T1** `décile 5:   1818 tok  mean   1455.3 ms  max   11490 ms   11-25 13:57:22 → 11-25 14:41:28`
- **T1** `décile 6:   1818 tok  mean   2334.8 ms  max   16395 ms   11-25 14:41:28 → 11-25 15:52:13`
- **T1** `décile 7:   1818 tok  mean   3238.6 ms  max   43422 ms   11-25 15:52:13 → 11-25 17:30:21`
- **T1** `décile 8:   1818 tok  mean   3566.6 ms  max   57238 ms   11-25 17:30:21 → 11-25 19:18:25`
- **T1** `décile 9:   1818 tok  mean   5080.8 ms  max   38015 ms   11-25 19:18:25 → 11-25 21:52:22`
- **T1** `reste  :      9 tok  mean   4186.3 ms  max   37676 ms`
- **T1** `décile 0:   1049 tok  mean     11.4 ms  max     289 ms   11-25 21:58:28 → 11-25 21:`
- **T1** `20 11-24 20:15    1    1277      0%     275    0.00h`
- **T1** `28 11-24 20:15    1     480      0%     121    0.00h`
- **T1** `36 11-24 20:15    1     152      0%      42    0.00h`
- **T1** `44 11-24 20:15    1     353      0%      92    0.00h`
- **T1** `52 11-24 20:15    1     635      0%     126    0.00h`
- **T1** `58 11-24 20:15    1     932      0%     220    0.00h`
- **T1** `66 11-24 20:15    1    2710      0%     616    0.00h`
- **T1** `74 11-24 20:16    1     552      0%     132    0.00h`
- **T1** `82 11-24 20:16    1    2041      0%     423    0.00h`
- **T1** `90 11-24 20:16    1    2497      0%     577    0.00h`
- **T1** `98 11-24 20:16    1    3267      0%     808    0.00h`
- **T1** `106 11-24 20:16    1    5716      0%    1323    0.00h`
- **T1** `114 11-24 20:16    1     169      0%      43    0.00h`
- **T1** `122 11-24 20:17    1     355      0%      82    0.00h`
- **T1** `130 11-24 20:17    1      74      0%      23    0.00h`
- **T1** `138 11-24 20:17    1    1895      0%     419    0.00h`
- **T1** `146 11-24 20:18    1   13139      0%    3181    0.01h`
- **T1** `154 11-24 20:18    1     208      0%      52    0.00h`
- **T1** `162 11-24 20:18    1     160      0%      48    0.00h`
- **T1** `168 11-24 20:18    1    1055      0%     309    0.00h`
- **T1** `# débit tombant de 11 ms à 81 s par token). 32 768 borne le pire cas sans`
- **T1** `tour  8 pas 20  25/11 10:24      1.6s     107 tok  mots    54  rép 14.8 %  occ 2`
- **T1** `tour 10 pas 14  25/11 12:03     32.4s    4728 tok  mots  2497  rép 11.9 %  occ 74`
- **T1** `tour  1 pas 99  24/11 20:43      1.5s     179 tok  mots    88  rép 9.1 %  occ 2`
- **T1** `tour  8 pas 15  25/11 10:21      3.3s     200 tok  mots    96  rép 8.3 %  occ 2`
- **T1** `tour  1 pas 34  24/11 20:23      0.5s      67 tok  mots    52  rép 7.7 %  occ 1`
- **T1** `tour  8 pas 19  25/11 10:24      1.3s      85 tok  mots    52  rép 7.7 %  occ 1`
- **T1** `tour  1 pas 14  24/11 20:16      1.4s      82 tok  mots    53  rép 7.5 %  occ 1`
- **T1** `tour  1 pas 30  24/11 20:22      1.3s     110 tok  mots    54  rép 7.4 %  occ 1`
- **T1** `tour  9 pas 25  25/11 11:27      2.6s     234 tok  mots   108  rép 7.4 %  occ 2`
- **T1** `tour  2 pas  4  24/11 21:53      1.7s     238 tok  mots   115  rép 7.0 %  occ 2`
- **T1** `tour  1 pas  4  24/11 20:15      0.8s      92 tok  mots    60  rép 6.7 %  occ 1`
- **T1** `tour  2 pas 20  24/11 22:02      2.9s     215 tok  mots   120  rép 6.7 %  occ 2`
- **T1** `nb propres > 6,6 % : 12`
- **T1** `nb propres > 6,6 % et >= 500 mots : 1`
- **T1** `>=   0 s : n=263  rép min 0.0 %  médiane 1.7 %  max 14.8 %`
- **T1** `>=  30 s : n= 54  rép min 0.3 %  médiane 0.8 %  max 11.9 %`
- **T1** `>=  60 s : n= 21  rép min 0.3 %  médiane 0.6 %  max 6.6 %`
- **T1** `>= 120 s : n=  8  rép min 0.3 %  médiane 0.5 %  max 6.6 %`
- **T1** `(11, 5) | dt 18189 | nuls 10116 55.6 % | chars 54089 | chars/dt 2.97 | fragments texts 18190 | chars/frag 2.97`
- **T1** `(12, 3) | dt 10494 | nuls 5694 54.3 % | chars 31027 | chars/dt 2.96 | fragments texts 10495 | chars/frag 2.96`
- … (tronqué)

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : === ~/.dsh === total 16 drwx------. 1 stephane stephane  292 22 nov 09:01 . drwx--x---+ 1 stephane stephane 2458 25 nov 21:54 .. drwxr-xr-x. 1 stephane stephane   18 20 sep 18:09 .agent-presets -rw-r-
- **T1** : >=   0 s : n=263  rép min 0.0 %  médiane 1.7 %  max 14.8 % >=  30 s : n= 54  rép min 0.3 %  médiane 0.8 %  max 11.9 % >=  60 s : n= 21  rép min 0.3 %  médiane 0.6 %  max 6.6 % >= 120 s : n=  8  rép mi

