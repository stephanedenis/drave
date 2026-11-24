# Session b241c85d — Tu es le sous-agent «

> **Journaux :** [le jour](../../2026-11-24/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `b241c85d-2496-429c-b70e-fb63308fca7c` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-24 08:25 |
| Durée | 0.3 h |
| Tours | 1 |
| Messages | 108 |
| Appels d'outils | 121 |
| Fichiers touchés | 1 |
| Commandes | 66 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es le sous-agent « Inkling 2 Mini → Drave ». Mission : étudier https://thinkingmachines.ai/news/inkling-2-mini/ (Thinking Machines Lab, 20/11/2026) et produire une note de veille qui dit ce que Drave peut en tirer, avec des expériences candidates et leurs contrôles.  Le texte de l'article a été récupéré dans /tmp/inkling.html (445 Ko, rendu JS). Extrais-le avec : python3 - <<'PY' import re, htm … [3504 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es le sous-agent « Inkling 2 Mini → Drave ». Mission : étudier https://thinkingmachines.ai/news/inkling-2-mini/ (Thin … [3784 caractères tronqués]

*121 appels d'outils.* Actions notables :

- bash — Vérifier article et branche
- bash — Lister racine et reports
- bash — Extraire le texte de l'article
- bash — Trouver fiches récentes pertinentes
- read
- bash — Plier le texte pour lecture
- bash — Tailles docs et état git
- bash — Tailles fiches et journal
- bash — Inventaire outils et modèles
- grep
- bash — Fiches cycle/boucle/pensée
- bash — Lire en-têtes cycle_entraine et iterer_bloc
- bash — Lire fiches récurrence et cycle
- bash — Lire pensées silencieuse et troisième passe
- … et 83 autres

**Synthèse produite :**

⏵ Note livrée, vérifiée, et transmise au parent

\## Diff

**Fichier neuf** : `reports/rapport-inkling-2-mini.md` — **249 lignes**, untracked (`??`), non committé.

```
$ git diff --no-index --stat /dev/null reports/rapport-inkling-2-mini.md
 /dev/null => reports/rapport-inkling-2-mini.md | 249 +++++++++++++++++
 1 file changed, 249 insertions(+)
```

Structure : §1 ce que dit l'article (dispositif + 11 claims vérifiés/critiqués) · §2 six idées avec
ligne A/B/N/R, mécanisme, plus petite expérience, mesure, contrôle, coût · §3 ce qui ne s'applique
pas/risques · §4 trois expériences prioritaires · §5 sources. Je n'ai touché ni `en-cours`, ni
`roadmap`, ni `AGENTS` ; aucun autre fichier modifié de mon fait, aucun commit, aucun gros
entraînement (la seule mesure est une arithmétique d'en-tête GGUF, < 1 s). Liens : 5 376 OK ;
budget : inchangé (les 2 violations `docs/README` et `roadmap` sont préexistantes).

\## Résumé en 10 lignes

1. **Inkling 2 Mini** : 24 couches bouclées, milieu ×3 (48 applications), MoE 26,4 B / 3,4 B actifs /
   5,4 B lus par jeton, NVFP4 sur 20 couches + MXFP8 sur 4, ~20 Go, DeepSWE 48,2 %, Vals 46,5 %.
2. Le mécanisme gagnant n'est pas « boucler » : boucler **le milieu**, garder prélude/final à une
   passe, partager le milieu, et une **porte nulle à l'init** — chaque passe repart du prélude, donc
   les trois passes sont identiques au départ et **t = 1 vaut le non-bouclé**.
3. Drave a mesuré la **falaise** : 82,9 (sans récurrence) → 88,0/88,4 (`--recurrence-max 2/4`),
   « précis ou itérable » ; Inkling donne précisément le degré de liberté manquant.
4. La comptabilité de l'article est **cohérente** (5,4 = 2 × 2,7 ; 3,4 = 2,7 + 0,7), mais le tableau
   étiquette 5,4 comme « actifs » alors que c'est le **total lu par jeton** : convention à nommer.
5. Mesure du jour sur le 30B local : **2,095 Go/jeton** ; milieu ×3 = **3,731 Go (+78,1 %)**, dernière
   moitié ×3 = **3,759** (même coût), tout ×3 = **5,423** ; **20,1 %** des poids/jeton comme Inkling.
6. **NVFP4 natif = « entraîner dans le format »** : +18,6 % de bpb en post-hoc contre +0,15 % en
   imposé (`liste-h`) ; mais 10 % de FFN coûtent +10,8 % à 11,3 M, et le dense 4 bits gagne au-delà
   de ~11 Mo.
7. L'élagage 384 → 128 ne réduit **pas** les lectures/jeton (8 actifs constants), seulement
   l'empreinte : le « plus rapide » est un effet **mémoire/cache**, pas d'activité.
8. Le vrai ingrédient manquant de « pruning and healing » est le **professeur** (1 T jetons
   distillés) ; Dr
… [2684 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md` | 5 | 24 |

### Commandes exécutées (échantillon)

- **T1** Vérifier article et branche
- **T1** Lister racine et reports
- **T1** Extraire le texte de l'article
- **T1** Trouver fiches récentes pertinentes
- **T1** Plier le texte pour lecture
- **T1** Tailles docs et état git
- **T1** Tailles fiches et journal
- **T1** Inventaire outils et modèles
- **T1** Fiches cycle/boucle/pensée
- **T1** Lire en-têtes cycle_entraine et iterer_bloc
- **T1** Lire fiches récurrence et cycle
- **T1** Lire pensées silencieuse et troisième passe
- **T1** Lire option récurrence du trainer natif
- **T1** Lire l'outil de budget documents
- **T1** Lire aiguille 30B et fiche natif
- **T1** Lire l'outil octets par jeton
- **T1** Chercher tâche N-Hop existante
- **T1** Lire la fin de l'outil octets
- **T1** Chercher cellule de pensée
- **T1** Vérifier présence des GGUF
- **T1** Mesurer octets par jeton du 30B
- **T1** Voir le résumé 30B
- **T1** Calculer coût boucle sur 30B
- **T1** Comptabilité boucle sur le 30B local
- **T1** Lire index reports et revue doc
- **T1** Baseline budget documents
- **T1** Lire la règle des fiches courantes
- **T1** Lire fiche listes 12M
- **T1** Lire fiche DRVM listes
- **T1** Vérifier matériel GPU
- **T1** Lire ressources matérielles
- **T1** Lire modèle natif pensée
- **T1** Chercher usages documentés de --partage
- **T1** Lire récurrence du rapport modèle Drave
- **T1** Date et état courant
- **T1** Lire fiche A2.6 branchement
- **T1** Lire banc de pensée et jeux
- **T1** Chercher banc de raisonnement natif
- **T1** Lister outils raisonnement
- **T1** Lire corpus raisonnement
- … et 26 autres

## 4. Mesures et résultats marquants

- **T1** `1c64920e CAMPAGNE — LE POINT 2,76 M AGGRAVE L'ÉNIGME : LE DENSE NE BOUGE PAS (3,5759 → 3,5899 QUAND LA CAPACITÉ +50 %) ALORS QUE LE MASQUÉ S'AMÉLIORE (−0,454 → −0,754) ; CE N'EST DONC PAS UNE RÉGULARI`
- **T1** `| **0** (pas de boucle) | **R² +0,906** | R² −0,350 |`
- **T1** `| 0,5 | R² +0,112 | R² −2,215 |`
- **T1** `| 1,0 | R² +0,125 | R² −4,873 |`
- **T1** `directement : R² 1,000) ou l'**entraînement** (une tête par profondeur).`
- **T1** `# C2 bis — le cycle ENTRAÎNÉ : ×228 au pas 4, mais il dégrade encore (et le moteur le confirme)`
- **T1** `> 32,56 → 52,24, soit ×1,4 par pas) et **ne bat jamais une passe** (18,40). Le **moteur** le`
- **T1** `> LoRA rang 8 sur les **24 couches**, objectif = **somme des pertes des quatre pas**, 10 époques,`
- **T1** `* **l'entraînement change la NATURE de la boucle** : la divergence est **géométrique** (×23, ×11,`
- **T1** `×3,9 par pas) avant, et devient **lente** (×1,23, ×1,44, ×1,60) après. À quatre pas, le facteur`
- **T1** `* **mais la boucle ne converge pas, et elle n'aide pas** : chaque pas coûte ~40 % de perplexité de`
- **T1** `×228 plus proche) ;`
- **T1** `32,6 · 52,2) : l'écart passe de **+1,7 %** au pas 1 à **+19,6 %** au pas 4. C'est la`
- **T1** `récurrence linéaire de 64 canaux plafonne (R² +0,104), et un cycle **entraîné** reste en dessous`
- **T1** `LoRA rang 8 sur 24 couches) :`
- **T1** `linéaire** par langue atteint un **cosinus de 0,78-0,92** et retrouve la bonne traduction dans **28-67 %** des cas`
- **T1** `(hasard 0,7 %), le contrôle négatif restant à ~0 — *la représentation neutre existe mais doit être alignée*, comme`
- **T1** `la composition **est là** — retrieval **0,61** (hasard 0,5 %), **ordre 0,84** (hasard 25 %) à la **couche 18** ; le`
- **T1** `**Mesure 81** : la composition **profite de la taille** — 0,76 / 0,865 au 7 B (couche 14 sur 28, soit 50 % de la`
- **T1** `et le retrieval de la phrase suivante reste au **hasard** (0-8,9 % contre 2,2 %), aux trois tailles ; un opérateur`
- **T1** `**contrastif** (InfoNCE) ne fait pas mieux (2,2-11,1 %) — *l'objectif n'est pas la cause* ✗✓. Un MLP contrastif`
- **T1** `effondrement 0,933-0,995) — ni le MLP (retrieval 0-1,15 %, dans la série 14-27 % contre 25 %) ne retrouvent la`
- **T1** `0,84 / 0,78 / 0,51** (FR) et **1,00 / 0,98 / 0,85 / 0,52 / 0,53** (EN) pour 2 à 6 entités, contre **5 %** de hasard ;`
- **T1** `"(0 = aucun ; 0,25 = on annule 75 %% des activations)")`
- **T1** `| fichier | le `.pt` (`work/n2ac/mix1024-60k.pt`) et le **DRVM** (`work/n2ac/mix1024-60k.drvm`, **130,9 Mo**, `inspect` **sans torch**) |`
- **T1** `print(f"     à 6,5 Go/s sur le bus (PCIe x8, chiffre du dépôt) : "`
- **T1** `print(f"     à 20 Go/s (lecture CPU mesurée)                   : "`
- **T1** `print(f"     à 200 Mo/s (disque dur, lectures non cachées)     : "`
- **T1** `à 6,5 Go/s sur le bus (PCIe x8, chiffre du dépôt) :    127 ms/jeton`
- **T1** `à 20 Go/s (lecture CPU mesurée)                   :     41 ms/jeton`
- **T1** `à 200 Mo/s (disque dur, lectures non cachées)     :    4.1 s/jeton`
- **T1** `à 6,5 Go/s sur le bus (PCIe x8, chiffre du dépôt) :    169 ms/jeton`
- **T1** `à 20 Go/s (lecture CPU mesurée)                   :     55 ms/jeton`
- **T1** `à 200 Mo/s (disque dur, lectures non cachées)     :    5.5 s/jeton`
- **T1** `milieu 12-35 x3      3.731 Go  facteur 1.781  +78.1%`
- **T1** `fin 24-47 x3         3.759 Go  facteur 1.795  +79.5%`
- **T1** `tout x3              5.423 Go  facteur 2.589  +158.9%`
- **T1** `> **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko. La lire **par`
- **T1** `| [`rapport-base-reelle.md`](rapport-base-reelle.md) | **B13** — la base honnête : `--reel`, 452 phrases, POS 88,91 %, F1 79,06 % |`
- **T1** `# Natif — le préfixe imposé gagne à l'échelle (2,3409 contre 2,3576 après coup et 2,3963 au hasard), mais 10 % de FFN coûte +10,8 % de bpb ; le format ne paie qu'en dessous de ~11 Mo`
- **T1** `> le FFN à **10 %** coûte **+0,2272 bpb (+10,8 %)** quand la structure est **imposée avec un`
- **T1** `> 9,40 Mo (×4,81)**. À taille égale, il **bat le dense 2 bits de 0,41 bpb et le dense ternaire`
- **T1** `> de 0,51** ; au-dessus de ~11 Mo, le **dense 4 bits** reprend la main.`
- **T1** `Le banc de 575 k avait donné « la structure imposée est gratuite » (+0,011 bpb à 10 %). Tient-elle`
- **T1** `| **préfixe imposé (`hubs`)** | **2,3409 ± 0,010** | **+0,2272 (+10,8 %)** | 1 380 | **656,1** |`
- **T1** `| prune → réentraînement (`taille`) | 2,3576 ± 0,008 | +0,2439 (+11,5 %) | 0 | 1 085,5 |`
- **T1** `| masque aléatoire (`uniforme`) | 2,3963 | +0,2826 (+13,4 %) | 0 | 1 085,6 |`
- **T1** `**Le préfixe imposé est le meilleur des trois supports à 10 %** : −0,0167 bpb contre le`
- **T1** `prune → réentraînement, −0,0554 contre le masque aléatoire — et il coûte **39,4 % d'adresses en`
- **T1** `moins** (656,1 contre 1 082,4, plancher-hubs 645,6 à +1,6 %). C'est la même hiérarchie que le`
- **T1** `| `hubs` (10 % entraîné) | 2,31879 | **2,31855** | 45,20 Mo | **9,40 Mo** | **×4,81** |`
- **T1** `| `libre` (dense) | 2,09058 | 2,09064 | 45,20 Mo | 17,55 Mo | ×2,58 |`
- **T1** `# Moteur — le FFN natif entre dans DRVM en listes (fichier ÷ 4,05) ; le Rust refuse plutôt que de lire, et la compression après coup coûte +18,6 % de bpb là où la contrainte entraînée coûte +0,30 %`
- **T1** `> de banc entraîné dense, ranger le FFN en listes à 10 % divise le FFN par 21,3 (fichier`
- **T1** `> ×3,67) et coûte **+0,6735 bpb (+18,6 %)** — et **int8 ou ternaire donnent le même bpb** :`
- **T1** `> parcimonie **imposée à l'entraînement** coûte **+0,0054 bpb (+0,15 %)** en passant par le`
- **T1** `> format, et le fichier tombe à **0,618 Mo (÷3,72)** : le format n'a de sens qu'avec le modèle`
- **T1** `| `encoder_matrice` / `decoder_matrice` ([`codec_listes.py`](../tools/codec_listes.py)) | le tenseur `liste-h` v1 : magie, **version**, axe, mode de valeurs ; hubs (présents dans ≥ 95 % des listes) tr`
- **T1** `**Le banc (575 540 paramètres, validation épinglée, 6 lots de 16 × 192)** — le même modèle`
- **T1** `| f32 | 3,61833 | — | 2,302 Mo |`
- **T1** `| **entraîné 10 % (`hubs`) + `liste-h` int8** | **3,62369** | **+0,0054** | **0,618 Mo** |`
- **T1** `| entraîné 10 % + `liste-h` ternaire | 3,71614 | +0,0978 | 0,580 Mo |`
- **T1** `| dense int8 (`liste-h` à densité 1) | 3,61830 | +0,0000 | 1,027 Mo |`
- **T1** `| dense 4 bits (est.) | 3,61867 | +0,0003 | 0,756 Mo |`
- **T1** `| dense 2 bits (est.) | 3,71420 | +0,0959 | 0,646 Mo |`
- **T1** `docs/theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md:4:> **TL;DR — GPU · Quadro RTX 5000 · miroir VRAM · déport.** Les deux Quadro RTX 5000 (16 Go chacune) servent de *déport* : le`
- **T1** `| contenu après **1** pas | **87,0 %** = **exactement l'identité** ✗ |`
- **T1** `| *(rappel : l'opérateur d'un pas donnait 72,0 % à 1 pas ✓)* | |`
- **T1** `(cosinus 0,14 → 0,70 ✓), on peut extraire une empreinte du texte (42 % contre 77 % ✓), on peut même`
- **T1** `- **Fait** : **1 005×** — **149,03 $** DSH contre **0,148 $** professeur ; **60 %** au plein tarif ; **56 %** en lecture de cache ; borne haute **169,41 $** ; **règle 12** et **cycle de préparation** `
- **T1** `- **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **`liste-h`** dans DRVM (parité **1,4·10⁻⁴** ; décodeur **Rust** : même PPL que numpy) ; non-FFN quantifié **3,61 M`
- **T1** `- **N2 — 100 M mesuré** : greedy **0,882** vs **0,884** (34 M), répétition **6** vs **9** ([banc](../../reports/rapport-banc-generation-100m.md)) ; **val épinglé 4,6792** contre **4,0139** (**+16,57 %`
- **T1** `- **A2.6 — la règle des experts** (18-19/11) : bande **7,0 Go/s**, PPL **37,2013** ; **branchée** sous opt-in (**1,10 Go/jeton · 156,9 ms → VRAM**), **15/15** tests ; restent la **décision** et la lec`
- **T1** `- **A5 — localité des poids, 27B** : fenêtre **nulle** ; **seul gain, 0,75× : 1,55 b/p contre 1,71** (**−9 à −13 %**) — [fiche](../../reports/rapport-localite-poids-27b.md), [JSON](../../reports/local`
- **T1** `- **A5/A6** (22-23/11) : ternaire au **plancher d'entropie** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** d'adresses ; à **11,3 M** 10 % coûtent **+`
- **T1** `# A2.6 — la règle des experts est branchée (trace sous opt-in) : 1,10 Go/jeton, 6,99 Go/s, 156,9 ms → VRAM`
- **T1** `> et imprime la trace sur le vrai 30B : `experts : 1.10 Go/jeton · 8 lecteurs · bande 6.99 Go/s ·`
- **T1** `> 156.9 ms/jeton → VRAM (VRAM libre 14.57 Go, RAM libre 68.72 Go, budget 1000.0 ms)`. **Sans`
- **T1** `**calcule** ce qu'un jeton lit (1,10 Go), **applique** la bande mesurée (6,99 Go/s à 8 lecteurs),`
- **T1** `**nomme** le coût (156,9 ms/jeton) et le support (VRAM), et **refuserait** en le disant si le budget`
- **T1** `- **Le chiffre est la mesure** : la trace rend **1,10 Go/jeton** et **156,9 ms**, les valeurs du`
- **T1** `rapport de la bande (1,097 Go ; 156,95 ms) — le helper scanne donc les bons tenseurs.`
- **T1** `faudra les portes du régime 1 % pour l'épinger.`
- **T1** `règle rend **VRAM** — le cas sur cette machine, 156,9 ms < 1 s — le cache est créé comme avant ; si`
- **T1** `CE QU'ON MESURE ✓✓ (hasard 5 %) :`
- **T1** `reports/rapport-pensee-sans-verbaliser.md:31:la composition **est là** — retrieval **0,61** (hasard 0,5 %), **ordre 0,84** (hasard 25 %) à la **couche 18** ; le`
- **T1** `reports/rapport-pensee-sans-verbaliser.md:205:**0,83** (pont) ; au **32 B** (nf4), 0,410 à la couche 18 (précoce) et **0,600/0,772** à la couche 32 (50 %). Mais`
- **T1** `reports/rapport-pensee-sans-verbaliser.md:208:corrigées le même jour (la couche 18, puis la profondeur 50 %) : c'étaient des effets du **point de mesure**.`
- **T1** `30:  milieu contre **1,24–1,36×** pour la fin, **27/28** évaluations ; le non-bouclé coûte **7,5 %**`
- **T1** `31:  d'entraînement en moins mais **140 %** d'inférence en plus pour la même perte sur 512 k. Le choix`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : cca_raisonnement.py corpus_raisonnement_paires.py corpus_raisonnement.py courbe_chaine.py pont_raisonnement.py raisonnement_entrainement.py raisonnement_latent.py verifier_chaine_etat.py [exit code: 1

