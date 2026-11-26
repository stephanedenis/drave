# Session f0a900f6 — Optimisation flux événements par coalescence

> **Journaux :** [le jour](../../2026-11-24/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `f0a900f6-8039-4d1e-b9c5-c2526111472c` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-24 20:10 |
| Durée | 26.6 h |
| Tours | 12 |
| Messages | 339 |
| Appels d'outils | 368 |
| Fichiers touchés | 22 |
| Commandes | 255 |
| Sous-agents | 0 |
| Commits | 14 |
| Compactages de contexte | 1 |

## Objectifs déclarés

- **create** — Optimiser le moteur Rust+CUDA de Drave en autonomie jusqu'à 16h00 : (1) `__dp4a` dans le noyau lot Q8, (2) lot du forward complet du Qwen 0,5B sur GPU (projections + attention + tête) avec PPL et tok/s, (3) LIF/sparse pour les modèles spike ; chaque étape mesurée, fiche, JSON, commit, journal, état/
… [42 caractères tronqués]

## 1. Ce qui a été demandé

**Tour 1** — étudie la faisabilité d'optimiser les flux d'événement en utilisant une approche une approche avec coalescence / addition avant sortie pour réduire la taille du flux

**Tour 2** — on ne doit jamais avoir de pertes de données dans cette opération. l'optimisation vient de la consolidation des listes de poids efferents en une seule liste par couche. on additionne les poids dont la destination est identique (ou supprime de la liste s'il y a annulation). On a forcément moins d'adresses et l'adressage relatif à longueur variable peut être appliqué à la fin de la consolidation du  … [47 caractères tronqués]

**Tour 3** — On aurait donc des journaux d'événements plus compacts ou simplement un mode d'opération plus efficace en architecture distribuée?

**Tour 4** — en effet. Drave est basé sur les listes d'activations. ici, on ajoute des listes intermédiaires qui sont des produits de la liste d'activation sur les poids efferents. On pourrait refaire l'exercice avec des listes afférentes. Lidée est de passer en mode map-fold là où il y aurait un avantage architectural e.g préserver les caches sur un cpu ou traiter des matrices creuses de poids en continu sur  … [8 caractères tronqués]

**Tour 5** — pourrait-on convertir les listes d'activations avec poids efferents en trains d'impulsions voir https://raw.githubusercontent.com/stephanedenis/neuronspikes/refs/heads/main/src/neuronspikes/lut.py et ainsi travailler en fréquence très élevé de trains d'activations sans poids.

**Tour 6** — fais des essais que un petit modèle quantifié. note que les poids ne sont pas transmis et que l'effet d'activation précoce implique probablement une période réfractaire simple synchronisée (reset) sur le cycle de conversion analigue-impulsion pour ne pas fausser les calibrations de poids*seuil. autrement-dit, si on utilise un modèle entrainé analogique, le noeud récepteur ne devrait pas s'activer  … [484 caractères tronqués]

**Tour 7** — existe-t-il des modèles préentrainés en spikes?

**Tour 8** — go

**Tour 9** — fais des essais sur les plus gros modèles orientés spikes

**Tour 10** — optimise le moteur rust+cuda pour une performance maximale sur ces modèles

**Tour 11** — continue en autonomie jusqu'à 16h00

**Tour 12** — continue

## 2. Déroulé, étape par étape

### Tour 1 — étudie la faisabilité d'optimiser les flux d'événement en utilisant une approche une approche avec coalescence / additio … [45 caractères tronqués]

*153 appels d'outils.* Actions notables :

- bash — List repository root and git state
- read
- bash — Inspect source tree layout
- bash — Find event/bus related Python files
- bash — Count lines of key files
- bash — Search for event stream concept references
- bash — Inspect flux analysis tool and numpy transformer
- bash — Map output/emission functions in engine
- bash — Check prior work on coalescence
- bash — List flux/trace tools and gates
- bash — Locate models, data, and trace files
- bash — Read flux gate
- bash — Read headers of flux tools
- bash — Search architecture docs for coalescence/addition concepts
- … et 115 autres

**Synthèse produite :**

⏵ Synthèse du verdict de faisabilité et des livrables

**Verdict : la coalescence avant sortie n'est faisable que dans un cas précis — additionner des contributions qui visent le *même* canal. Dès qu'on rapproche des adresses *voisines*, le flux rétrécit mais la qualité s'effondre.**

\## Les deux mesures

**1. Adresses voisines (avec perte)** — trace DRVF réelle de Qwen2.5-0.5B Q8_0, 64 jetons, 16 bits, 2 750 739 événements / 8 295 241 o, PPL de rejeu 27,4964 :

| règle (w = 2, ÷2 d'octets) | L2 rel. | PPL | × PPL |
|---|---:|---:|---:|
| `base` (somme à `w·⌊i/w⌋`) | 0,867 | 10 949,37 | ×398 |
| `max` (somme à l'adresse du plus fort) | 0,403 | 157,5589 | **×5,73** |
| `sans-addition` (jette le reste) | 0,285 | 72,4847 | **×2,64** |
| `hasard` (groupes aléatoires) | 0,400 | — | — |

Le contrôle négatif est décisif : **additionner au mauvais canal est pire que jeter** (×5,73 contre ×2,64), et `hasard` vaut `max` — la localité ne compte pas. Mécanisme mesuré : les lignes de poids adjacentes sont quasi indépendantes (`ffn_gate` : cos 0,031 adjacent contre 0,031 au hasard), donc l'axe des adresses n'a pas de métrique. Aucune couche n'est épargnée (L2 par liste : 0,292 à 0,530).

**2. Mêmes adresses (exact)** — le résidu `h ← h + o + d`, `o` et `d` quantifiés 16 bits, 64 jetons :

| stratégie | événements | octets | PPL |
|---|---:|---:|---:|
| `q(o) + q(d)` — 2 listes | 2 752 046 | 8 299 146 | 27,5087 |
| `q(o + d)` — 1 liste | **1 376 069** | **4 149 711** | **27,5080** |
| `drop` — `q(o)` seul, même taille | 1 375 980 | 4 149 444 | 247 156 (×8 982) |
| `bucket` — adresses voisines, moitié des événements | 688 128 | 2 085 888 | 12 166 (×442) |

**÷2,00 en événements et en octets, PPL inchangée.** Le banc numpy reproduit le moteur à 0,05 % près (27,5087 contre 27,4964 ; 8 299 146 contre 8 295 241 o). Le gain tient quand le flux s'éclaircit : encore **45 % d'événements en moins** au seuil 0,10 (37 % de densité), parce que les supports de `o` et `d` se recouvrent.

\## Conditions de faisabilité

1. les listes visent le **même espace d'adresses** et le consommateur les **somme** (opérateur linéaire) ;
2. le producteur possède les termes, ou le combinateur les possède avant son émission suivante ;
3. la somme est **requantifiée une fois** (sinon saturation i16 et perte de masse) ;
4. le gain en événements est borné par le **recouvrement des supports** — ÷k au plus.

\## Livrables

- Fiche : [`reports/rapport-coalescence-flux.md`](reports/rapport-coalescence-flux.md)

… [1372 caractères tronqués]

### Tour 2 — on ne doit jamais avoir de pertes de données dans cette opération. l'optimisation vient de la consolidation des listes d … [327 caractères tronqués]

*30 appels d'outils.* Actions notables :

- bash — Read PushMat source-list format
- bash — Read PushMat builder and encoder
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/consolidation_efferente.py`
- bash — Vectorize address counting and smoke-test
- bash — Measure efferent consolidation across layers and projections
- job_output
- bash — Aggregate consolidation measurements
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-consolidation-efferente.md`
- bash — Check measured position distribution
- bash — Add consolidation self-test and gate hook
- bash — Fix synthetic pair count and rerun gate
- bash — Update state, roadmap and counts for consolidation
- bash — Inspect current counters and race with other session
- bash — Fix counters and trim state to budget
- … et 12 autres

**Synthèse produite :**

⏵ Consolidation efférente mesurée sans perte, 30/30 frames exactes

C'est bien cette opération-là que j'ai mesurée maintenant — pas la coalescence d'adresses voisines (avec perte) de la première fiche. Le résultat est net : **la consolidation est exacte et divise massivement le frame efférent, mais elle ne bat pas le frame d'activation quand le destinataire possède les poids.**

\## Ce qui a été mesuré

Qwen2.5-0.5B Q8_0, trace DRVF v2 16 bits, 5 couches (0/6/12/18/23), 2 projections (`attn_q` : D=896 ; `ffn_gate` : D=4 864), 3 positions (16/32/48) → **30 frames**. Poids quantifiés par ligne comme `PushMat::build`, contributions `a_s · q_sd` en int64.

| | `attn_q` | `ffn_gate` |
|---|---:|---:|
| adresses avant → après | 793 958 → **896** | 4 317 578 → **4 864** |
| **÷ adresses** | **÷886** | **÷888** |
| frame de poids → consolidé | 1,59 Mo → **4 484 o** | 8,63 Mo → **24 324 o** |
| **÷ octets (poids)** | **÷355** | **÷355** |
| contributions non consolidées | 3,14–3,18 Mo (÷700–884) | 17,25 Mo (÷709) |
| frame d'activation | 2 706 o | 2 706 o |
| consolidé / activation | **1,25–1,66×** | **9,0×** |
| exactitude | **15/15** | **15/15** |
| annulations exactes | **0** | **0** |

**Pourquoi le gain d'adresses (÷886) est plus grand que le gain d'octets (÷355)** : la valeur consolidée n'est plus un i8 mais une somme **i24/i32** (3–4 octets). L'adressage relatif, lui, est déjà à **1 octet par adresse** sur ces listes denses (écarts = 1) : le gain vient du **nombre** d'adresses, pas de leur largeur.

\## La condition de non-perte, à verrouiller dans votre design

La quantité additionnée doit être la **contribution** `a_s · q_sd`, pas le poids brut `q_sd` :

- `v_d = Σ_s a_s · q_sd` est exactement ce que le consommateur aurait accumulé — **30/30 frames vérifiées** (`v_d = q_d · a`, somme totale conservée, int64) ;
- `Σ_s q_sd` ne serait exact que si toutes les sources d'une destination partageaient la même activation — ce n'est pas le cas d'une couche. C'est la seule façon de perdre des données dans cette opération, et elle est évitée en multipliant l'activation **avant** d'émettre.

Les **annulations** sont bien supprimées sans perte (somme nulle = contribution totale nulle), mais elles valent **0/30** sur cet échantillon : le gain vient de la déduplication, pas des annulations.

\## Le point d'architecture qui décide de la faisabilité

Le frame consolidé a **D** entrées (les destinations), le frame d'activation **S** (les sources). Donc :

- si le **destinatair
… [1457 caractères tronqués]

### Tour 3 — On aurait donc des journaux d'événements plus compacts ou simplement un mode d'opération plus efficace en architecture d … [10 caractères tronqués]

**Synthèse produite :**

⏵ Distinguer journal (stockage) et frame (transport) — réponse

**Les deux, mais pas sur le même objet : c'est un mode d'opération distribué, pas un codec de journal.** La consolidation compacte le **frame efférent** ; elle ne compacte pas le journal d'événements existant, et elle change la nature de ce qu'on écrit.

| objet | avant | après | ce que ça vaut |
|---|---:|---:|---|
| journal DRVF d'activations (64 jetons) | 8,30 Mo | **inchangé** | la consolidation ne le touche pas |
| frame efférent `attn_q` (par frame) | 1,59 Mo | **4 484 o** | **÷355** |
| adresses `attn_q` | 793 958 | **896** | **÷886** |
| listes par projection | 896 (une par source) | **1** | **÷896 messages** |
| frame d'activation (référence) | 2 706 o | 4 484–24 324 o | **1,7×/9× plus gros** |

\## Journal : non

Le journal DRVF enregistre les **activations par source** : S événements par liste, 2,7 ko. La consolidation produit des **pré-activations par destination** : D événements, 4,5 à 24,3 ko selon la projection. Par liste, c'est donc **plus gros**, pas plus compact.

Et surtout, elle **perd la provenance** : le frame consolidé ne dit plus quelle source a contribué à quelle destination. Numériquement, rien n'est perdu (30/30 exactes) ; mais si le journal sert au diagnostic, à l'apprentissage ou au crédit d'activation, l'information « qui a envoyé quoi » n'est pas récupérable. C'est la seule perte de données de l'opération — elle n'est pas numérique, elle est sémantique.

Pour un journal, le levier de compacité reste ce qui existe déjà : `liste-h`, varints, Huffman, et ne pas journaliser les poids efférents.

\## Mode distribué : oui

Si le frame efférent est ce qui **voyage** (architecture *push*, le destinataire n'a pas la matrice), la consolidation est un vrai levier de transport :

- **÷355 d'octets** et **÷886 d'adresses** sur le frame ;
- **896 listes → 1** par projection : moins d'en-têtes, moins de messages, un buffer contigu, un seul adressage relatif à la fin ;
- le **fan-in se déplace** : le producteur fait le group-by (coût CPU non mesuré), le récepteur ne fait plus l'accumulation.

C'est bien un « mode d'opération plus efficace », pas une compression de log.

\## La condition qui décide

Si le **destinataire possède les poids**, le frame d'activation (2,7 ko) reste **moins cher** que le consolidé (4,5–24,3 ko) : dans ce cas, on n'envoie pas les poids, on envoie les activations, et la consolidation n'a pas lieu d'être sur le fil. Le gain n'existe que si le frame efférent 
… [788 caractères tronqués]

### Tour 4 — en effet. Drave est basé sur les listes d'activations. ici, on ajoute des listes intermédiaires qui sont des produits de … [288 caractères tronqués]

*28 appels d'outils.* Actions notables :

- bash — Read existing push/pull crossover report
- bash — Read CPU cache sizes
- bash — Add afferent frame and working sets, rerun
- bash — Locate FPGA study reports
- bash — Find FPGA study files from commit
- bash — Read FPGA target resources
- job_output
- bash — Summarize afferent frame and working sets
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-map-fold-afferent.md`
- bash — Update state and index for map-fold fiche
- bash — Fix counters and trim state budget
- bash — Sync JSON counter and recheck
- bash — Run fast gates before map-fold commit
- bash — Stage map-fold result files
- … et 12 autres

**Synthèse produite :**

⏵ Synthèse afférente : même consolidation, mode map-fold choisi par le working set

**Oui — et l'exercice afférent le tranche : la consolidation ne dépend pas du sens ; ce qui dépend du sens, c'est le *mode d'exécution*.** Les deux frames portent les mêmes `NZ` événements, le fold afférent donne exactement les mêmes pré-activations, et seule la table de lignes change.

\## 1. Le frame afférent est le même

| projection | S | D | frame efférent | frame afférent | écart | consolidé |
|---|---:|---:|---:|---:|---:|---:|
| `attn_q` | 888–896 | 896 | 1 571 852–1 591 504 o | 1 571 884–1 591 504 o | **0,0000 %** | 3 588–4 484 o |
| `ffn_gate` | 895–896 | 4 864 | 8 619 240–8 638 744 o | 8 635 116–8 654 616 o | **+0,18 %** | 24 324 o |

L'écart de `ffn_gate` est uniquement la table de lignes : `D − S = 3 968` en-têtes de 4 o. Le **fold** afférent `v_d = Σ_s a_s · q_sd` redonne les mêmes `v_d` et le même frame consolidé, **30/30 exactes**. La consolidation est un **group-by-sum** : commutative, direction-agnostique.

\## 2. Le mode, lui, est un choix de working set

| | S | D | chaud côté pull | chaud côté push |
|---|---:|---:|---:|---:|
| `attn_q` | 896 | 896 | `S×2` = 1,79 Ko | `D×4` = 3,58 Ko |
| `ffn_gate` | 896 | 4 864 | **1,79 Ko** | 19,46 Ko |
| `ffn_down` (analyse) | 4 864 | 896 | 9,73 Ko | **3,58 Ko** |

- **pull/afférent** : le vecteur d'activation `S` reste chaud, les lignes de poids streament ;
- **push/efférent** : l'accumulateur `D` reste chaud, les listes d'activation streament.

Règle : **pull si `S < D`, push si `D < S`**. Sur ce Xeon (L1 32 Ko, L2 256 Ko, L3 25 Mo), les deux ensembles tiennent en L1 pour le 0,5 B : le critère de cache ne tranche pas encore, et c'est le **croisement de densité ~22 %** qui décide (déjà mesuré : à 100 %, pull 0,171 ms contre push 0,801 ms sur `ffn_gate` ; à 10 %, push 0,078 contre pull 0,163). À 4k/14k, le critère de dimension mord : `ffn_gate` (accumulateur 57 Ko > L1) → pull, `ffn_down` → push.

\## 3. FPGA : plus régulier, pas plus rapide

Le PE événementiel du projet fait **1 évt/cycle** à 112,5 MHz. Pour `ffn_gate` : 4,32 M événements = **38,4 ms**, contre **0,89 ms** pour streamer 8,63 Mo à 9,66 Go/s. Le goulot est le **nombre d'événements**, pas les octets — et le sens du map-fold ne change pas ce nombre.

Ce qu'il change, c'est la **régularité** :

- **afférent (CSR)** : lignes contiguës, `a_s` en BRAM (1,8–9,7 Ko), sortie séquentielle, **pas de scatter** → le bon contrat pour un flux continu de poids creux ;
- 
… [1669 caractères tronqués]

### Tour 5 — pourrait-on convertir les listes d'activations avec poids efferents en trains d'impulsions voir https://raw.githubuserco … [156 caractères tronqués]

*1 appels d'outils.* Actions notables :

- web_fetch

**Synthèse produite :**

⏵ Faisabilité des trains d'impulsions : la LUT est un codeur unaire exact, mais 2^B créneaux par valeur

**Oui pour des valeurs 8 bits, non pour le flux exact 16/24 bits.** La LUT de [neuronspikes/lut.py](https://raw.githubusercontent.com/stephanedenis/neuronspikes/refs/heads/main/src/neuronspikes/lut.py) est un **codeur unaire** : une intensité `I` (0–255) devient `I` impulsions réparties sur **256 créneaux** par inversion de bits. Le compte est exact, la répartition est homogène, et l'addition des intensités se fait en **comptant** les impulsions. C'est propre — mais c'est un codeur, pas une synapse : il ne fait ni multiplication ni adressage.

\## Les trois opérations, séparément

- **Addition** : exacte. Deux trains superposés sur le même compteur donnent la somme des intensités, sans perte (si le compteur est assez large). C'est le vrai gain : le fold devient un compteur.
- **Multiplication `a_s · q_sd`** : pas gratuite. La LUT prend une intensité **déjà multipliée** ; il faut donc soit calculer le produit avant le codeur (le poids reste dans le pipeline), soit sélectionner une LUT **par poids** (i8 → 256 LUT × 8 Ko = **2 Mo** de ROM, une lecture par événement), soit multiplier deux trains par coïncidence — et là c'est **stochastique**, donc approché (variance en 1/√N), pas sans perte.
- **Adresse** : le train remplace la **valeur**, pas la destination. Il faut une voie par destination ou une adresse par train ; le coût d'adresse reste celui du frame actuel.

\## Le budget, sur les mesures existantes

`ffn_gate` : **4,32 M contributions**, PE événementiel à **1 évt/cycle, 112,5 MHz** = **38,4 ms**. Trains à **1 GHz**, longueur `2^B` créneaux par valeur :

| précision | créneaux/valeur | temps pour 4,32 M | vs PE 38,4 ms | LUT (matrice `2^B×2^B`) |
|---|---:|---:|---:|---:|
| 2 bits | 4 | 17 ms | **0,44×** | 16 o |
| 4 bits | 16 | 69 ms | 1,8× | 256 o |
| 8 bits | 256 | **1,11 s** | **29×** | **8 Ko** |
| 16 bits | 65 536 | 283 s | 7 370× | **512 Mo** |
| 24 bits | 16,7 M | 20 h | 1,9 M× | **35 To** |

À 8 bits — le régime de la LUT — le train est **29× plus lent** que le PE événementiel actuel, et **17× plus gros** en bits (32 o/valeur contre 1–2 o). Le « très haute fréquence » (1 GHz contre 112,5 MHz, ×8,9) ne compense pas l'expansion unaire (×32 à 8 bits, ×4 096 à 16 bits). Pour le **frame consolidé** (`D = 4 864` valeurs), le train à 8 bits fait 1,24 ms — mais les 4,32 M contributions qui le produisent restent le vrai coût.

\## Le mur de la précision
… [2331 caractères tronqués]

### Tour 6 — fais des essais que un petit modèle quantifié. note que les poids ne sont pas transmis et que l'effet d'activation préco … [764 caractères tronqués]

*20 appels d'outils.* Actions notables :

- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/impulsions_activation.py`
- bash — Fix phase model and smoke-test spike simulation
- bash — Vectorize transmission over tokens and retest
- job_output
- bash — Add 16-bit control and fix capture normalization
- bash — Run spike-train experiment on 64 tokens
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-impulsions-activation.md`
- bash — Update state, roadmap and index for spike results
- bash — Sync counters and check tree
- bash — Commit spike-train experiment results
- bash — Check date, review and counters after commit
- bash — Check state bullet and new journal file
- read
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/2026-11-25/modele.md`
- … et 2 autres

**Synthèse produite :**

⏵ Synthèse des essais : 8 bits viable, réfractaire et désync non

**Les essais sont faits sur Qwen2.5-0.5B Q8_0, 64 jetons, aux deux listes d'activation par couche (entrée attention, entrée FFN), poids locaux au récepteur — aucun poids transmis.** Résultats :

| régime | PPL | impulsions/source | verdict |
|---|---:|---:|---|
| exact | **27,519** | — | référence |
| 16 bits / vecteur | **27,522** | — | contrôle : la précision n'est pas le problème |
| **8 bits / vecteur** (LUT unaire, compte exact) | **26,862** | **13,87** | ✅ **le 8 bits tient** (dans le bruit) |
| 8 bits / **échelle globale** | **89,838** | 14,31 | ❌ ×3,27 — 3 224 saturations |
| **une impulsion/cycle**, N=1 | **15 172 253** | 0,082/cycle | ❌ |
| **une impulsion/cycle**, N=64 | **2 412** | 0,062/cycle (3,99/vecteur) | ❌ la variance |
| **sans synchronisation** (phase) | **13 101 170** | 0,083/cycle | ❌ l'adresse |

\## Ce que ça dit, point par point

**1. Le 8 bits par vecteur passe.** 26,862 contre 27,519 exact : la différence est dans le bruit des 63 jetons (pas un gain), donc l'encodage 8 bits **ne dégrade pas** le modèle. Le LUT unaire avec la même échelle par vecteur donne le même `x̂` au compte près : c'est le **compte exact** qui compte, pas le réfractaire.

**2. L'échelle globale est le piège de calibration — votre point « poids·seuil ».** Le 99,9e centile vaut 12,58, le maximum 336, et la moyenne |x| ~0,7 : une échelle unique gaspille les niveaux sur les petites valeurs et **sature 3 224 valeurs** (les activations précoces/larges) → **89,84** (×3,27). L'**échelle par vecteur** (AGC) est indispensable ; c'est un canal auxiliaire (1 f32/vecteur, 48 par jeton), pas un poids.

**3. Une impulsion par cycle est trop bruitée pour un modèle analogique.** Le taux est une Bernoulli ; l'erreur en `√(p(1−p)/N)` sur les petites activations (p ~ 0,06) vaut encore ~25 % à N=64 → **2 412** (×87,7) ; N=1 → **15,2 M**. Pour la précision 8 bits, il faudrait **N ~ 2^16** cycles. Le réfractaire n'est pas le problème : la **précision du taux** l'est. Un modèle entraîné analogique ne supporte pas cette conversion ; il faudrait un modèle entraîné en spikes.

**4. Sans synchronisation, l'adressage relatif est détruit.** La phase fixe par source envoie l'impulsion au créneau `(source + phase)` ; le récepteur l'attribue à **une autre source**. Même avec la fenêtre complète (`capture = 1,00`), la permutation coûte **13,1 M**. Votre attente est confirmée : la diffusion temporelle est réelle, et elle est **fa
… [2146 caractères tronqués]

### Tour 7 — existe-t-il des modèles préentrainés en spikes?

*14 appels d'outils.* Actions notables :

- web_search
- web_fetch

**Synthèse produite :**

⏵ Réponse : oui, mais un seul checkpoint langage public — SpikeGPT-216M

**Oui, il en existe — et il y en a même un directement utilisable pour Drave : SpikeGPT-216M, poids publics sur Hugging Face.** La distinction importante est entre trois familles, parce que « préentraîné en spikes » y recouvre trois choses différentes.

\## 1. Entraînés directement en spikes (les vrais)

| modèle | domaine | taille | poids publics |
|---|---|---|---|
| **SpikeGPT** | langage génératif, spikes binaires événementiels, RWKV | **45M et 216M** | ✅ **`ridger/SpikeGPT-OpenWebText-216M`** (Apache-2.0 : L18-D768, ctx 1024) |
| **SpikeLM** (ICML 2024) | langage, bi-spiking élastique, BERT-base, GLUE | ~110M | code oui, checkpoint non listé |
| **SpikeLLM** (2024-2025) | LLM 7–70B, LLAMA-7B W4A4, neurones GIF | 7–70B | papier seulement, pas de checkpoint identifié |
| **SpikingBERT** (AAAI 2024) | distillation BERT → spikes | BERT-base | code/poids à vérifier |
| **Spikformer** (ICLR 2023) | vision (ImageNet, CIFAR, DVS) | ViT-like | code oui, checkpoint non listé |
| **LaBraM** (Meta) | EEG, préentraînement à grande échelle | ViT | ✅ via NeuroAI |

Le papier SpikeGPT annonce « compétitif avec les modèles non-spikes sur ses benchmarks » et **20× moins d'opérations** sur matériel neuromorphique ([arXiv](https://arxiv.org/abs/2302.13939), [GitHub](https://github.com/ridgerchu/SpikeGPT), [checkpoint HF](https://huggingface.co/ridger/SpikeGPT-OpenWebText-216M)). SpikeLLM va plus loin (7–70B, −11 % de PPL WikiText2 contre OmniQuant W4A4), mais c'est un résultat de papier, pas un modèle téléchargeable ([arXiv](https://arxiv.org/abs/2407.04752)).

\## 2. Convertis ANN → SNN (pas « entraînés en spikes »)

**SpikingJelly `ann2snn`** (ResNet/VGG ImageNet), **BrainChip CNN2SNN**, **snnTorch** : on part de poids analogiques et on convertit. C'est exactement le cas que nos essais simulent — et le réfractaire une-impulsion y a échoué, alors que la LUT unaire 8 bits + AGC + reset tient. Ces modèles sont utiles pour le **déploiement**, pas pour prouver qu'un modèle spike est meilleur.

\## 3. Zoo matériel prêt à l'emploi

**BrainChip Akida** : AkidaNet, MobileNet, DS-CNN, YOLOv2, CenterNet, TENNs, PointNet++ — **poids .h5 téléchargeables**, quantification 8/4/4, **énergie par inférence mesurée** (0,07 mJ à 26 mJ), vision/audio/geste ([model zoo](https://doc.brainchipinc.com/beta/model_zoo_performance.html)). C'est le plus « production-ready », mais c'est du CNN/QAT converti, pas un transformer spi
… [1488 caractères tronqués]

### Tour 8 — go

*33 appels d'outils.* Actions notables :

- bash — Check Python, torch, HF hub, disk, GPU
- bash — List SpikeGPT checkpoint files on Hugging Face
- bash — Clone SpikeGPT code and list files
- bash — Create venv and install CPU torch
- bash — Check checkpoint size
- bash — Read SpikeGPT readme, requirements, run script
- bash — Download 862 MB SpikeGPT checkpoint
- bash — Read SpikeGPT inference model and tokenizer utils
- bash — Read inference loop and sampling
- bash — Read SpikeGPT FF/attention and spike code
- bash — Read tokenizer class and spike usage
- bash — Install tokenizers and verify torch
- bash — Check LIFNode defaults in vendored spikingjelly
- bash — Smoke-test SpikeGPT load, forward and spike hooks
- … et 18 autres

**Synthèse produite :**

⏵ SpikeGPT-216M exécuté : 10,3 % de spikes, 3,5 Ko/jeton — qualité en retrait

**Le checkpoint est réel, il tourne, et il donne exactement le régime que la conversion analogique ne pouvait pas tenir : une impulsion par canal et par pas, avec le réfractaire dans le modèle.** Voici ce que le banc a mesuré.

\## Dispositif

`ridger/SpikeGPT-OpenWebText-216M` (L18-D768, ctx 1 024, OpenWebText, 5B jetons, Apache-2.0), code `ridgerchu/SpikeGPT`, tokenizer NeoX 20B, **CPU seulement** (torch 2.15 CPU, 4 threads), **1 024 jetons** de `wikitext2_test`, hooks sur les **36 LIF** (`tau=2`, `v_threshold=1`, `v_reset=0`). Chargement **0,5 s**, forward **34 ms/jeton**.

\## Résultats

| grandeur | valeur |
|---|---:|
| PPL (1 023 jetons, wikitext2) | **201,1** |
| taux de spikes global | **10,27 %** (2 841 / 27 648 canaux) |
| attention / FFN | **7,6 %** (3,7–19,2) / **13,0 %** (1,9–46,3) |
| spikes par jeton | **2 841** |
| frame bitmap (36 × 768 bits) | **3 456 o** |
| frame par indices actifs (10 bits) | **3 551 o** |
| ops « spikes × fan-out » / MAC denses 216 M | **×99** (projection naïve) |

Le **FFN est presque deux fois plus actif que l'attention**, et varie d'un facteur **24** entre la couche la plus creuse et la plus active : la sparsité se lit couche par couche, exactement ce que le bus doit exposer. Le LIF tire **au plus une fois par canal et par pas** : le réfractaire est dans le modèle, pas à ajouter.

\## Ce que ça vaut face aux mesures précédentes

| | SpikeGPT-216M | Qwen2.5-0.5B (8 bits) |
|---|---:|---:|
| PPL | **201,1** (1 023 j.) | **26,86** (64 j.) |
| impulsions / jeton | **2 841** | **666** (13,87 × 48) |
| frame / jeton | **3,5 Ko** | **129,6 Ko** (trace DRVF) |
| réfractaire | **dans le modèle** | à ajouter → ×87,7 à N=64 |

Le frame de spikes est **37× plus petit** que la trace d'activations du 0,5B (3,5 Ko contre 129,6 Ko par jeton), mais les modèles, largeurs et architectures diffèrent : c'est un ordre de grandeur, pas une comparaison contrôlée. Le SpikeGPT émet **4,3× plus d'impulsions** que la LUT 8 bits (2 841 contre 666) pour un modèle **2,3× plus petit** : l'activité par paramètre est ~10× plus élevée.

**La qualité est le prix.** 201,1 contre 26,86 : le 216M/5B jetons OpenWebText n'est pas le 0,5B analogique ; le wikitext2 est hors domaine et les 1 023 jetons ne sont pas un banc. Mais l'ordre de grandeur est là — les modèles de langage spike publics sont encore petits et en retrait ; leur intérêt est l'événementiel et l'énergie, pas la PPL
… [1452 caractères tronqués]

### Tour 9 — fais des essais sur les plus gros modèles orientés spikes

*52 appels d'outils.* Actions notables :

- web_search
- web_fetch
- bash — Inspect SpikeLLM readme and Nord HF files
- bash — Download Nord code and check checkpoint size
- bash — Inspect Nord tokenizer, checkpoint load and config
- bash — List Nord checkpoint sizes on HF
- bash — Read Nord load function, presets and HF token
- bash — Check Nord v4 files and public LLaMA-3 tokenizer
- bash — Download Nord v4 code and public LLaMA-3 tokenizer
- bash — Download Nord v4 1.68 GB checkpoint
- bash — Install transformers for LLaMA tokenizer
- bash — Read Nord v4 chat/load code
- bash — Read Nord v4 config and model structure
- bash — Read Nord v4 generate and NordModel forward
- … et 30 autres

**Synthèse produite :**

⏵ Synthèse : le plus gros tourne, mais le 216M reste le meilleur

**Les trois Nord sont passés au banc — le 1,088B tourne sur CPU — et le résultat est net : le plus gros n'est pas le meilleur, et le 7–70B annoncé n'a pas de poids public.**

\## Ce qui est mesuré

| modèle | params | PPL (jetons) | zones actives | sortie | spikes/jeton | frame/jeton | forward |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Nord v5 1,088B** | 1 088,6 M | **457,9** (64) | **23,6 %** | 7,1 % | **62 793** | **33 280 o** | 2,3 s / 64 |
| **Nord v4.2 618M** | 618,8 M | **265,7** (64) | **11,3 %** | 20,0 % | **19 062** | **21 120 o** | 1,2 s / 64 |
| **Nord v4 140M** | 139,9 M | **415,1** (64) | **13,4 %** | 10,0 % | **4 661** | **4 340 o** | 0,4 s / 64 |
| **SpikeGPT 216M** | 216 M | **201,1** (1 023) | **10,3 %** | — | **2 841** | **3 456 o** | 34 ms/jeton |
| Qwen 0.5B 8 bits | 500 M | **26,86** (64) | 8 bits | — | 666 | 129 613 o | — |

Le **1,088B** (13,07 Go, checkpoint HF Apache-2.0) est le plus gros **exécutable**, mais le **moins bon** des Nord (457,9) : il est sous-entraîné (27 000 pas, perte 4,4) et son README est un texte de promotion. Le **618M** (perte 3,65) est le meilleur de la famille (265,7). Le **SpikeGPT 216M** reste le meilleur **langage spike public** mesuré (201,1 sur 1 023 jetons — les PPL ne sont pas contrôlées entre tailles, données et longueurs).

\## La sparsité du README n'est pas celle du frame

Le « 93 % » du Nord v5 est le taux de **sortie** (le readout : 7,1 % actif). Les **zones intermédiaires** sont à **23,6 %**, et c'est elles qui font le trafic : **62 793 spikes** et **33,3 Ko** de bitmap par jeton (13 canaux × 10 pas × 2 048). Le 618M : 19 062 spikes, 21,1 Ko ; le 140M : 4 661, 4,3 Ko ; le SpikeGPT 216M : 2 841, 3,5 Ko.

Autrement dit, **le plus gros a 22× plus de spikes et 9,6× plus de frame que le 216M**, pour une qualité inférieure sur l'échantillon. La sparsité d'un SNN se lit **par zone et par pas**, jamais au seul taux de sortie.

\## Ce qui existe vraiment

- **Le plus gros téléchargeable** : Nord 1,088B (13 Go), 618M (7,4 Go), 140M (1,7 Go) — HF `zerdovzad/Nord-AI`, Apache-2.0.
- **Le plus gros crédible** : SpikeGPT 216M (Apache-2.0, 1 023 jetons).
- **Le plus gros annoncé** : SpikeLLM 7–70B (ICLR 2025) — **pas de poids public**, le dépôt GitHub est un stub ; SpikeLM (BERT-base) non plus ; le Spikformer V2 (vision, ~173M) est sur Google Drive, non exécuté ; l'URCHIN (4,23M) est un papier BabyLM.

\## Livrables

- Fiche : [`reports/rapport-g
… [1032 caractères tronqués]

### Tour 10 — optimise le moteur rust+cuda pour une performance maximale sur ces modèles

*28 appels d'outils.* Actions notables :

- bash — Inspect GPU code size, flags and integration
- bash — List CUDA kernels and compile command
- bash — Read Q8 projection kernel and GPU API
- bash — Read GPU proj/tete kernel selection
- bash — Find GPU model flags and A5.4 report
- bash — Read GPU init gate and gpu-banc benchmark
- bash — Run GPU head benchmark baseline
- bash — Read MatriceGpu, Gpu and charger_tete
- bash — Locate kernel loading and gpu-banc dispatch
- bash — Read gpu-banc head loading code
- bash — Read Gpu field init and construction
- bash — Add batch kernels, Rust API and benchmark, build
- bash — Show full CUDA and Rust build errors
- bash — Inspect CUDA file structure around insertion
- … et 12 autres

**Synthèse produite :**

⏵ Le moteur a gagné le noyau lot : tête 2–3× la série et 14× le CPU, borné par le calcul

**J'ai ajouté au moteur un noyau CUDA « lot » pour la tête Q8, l'ai mesuré contre la série et le CPU, et la mesure dit où est le vrai plafond : le lot gagne bien 2–3× et 14×, mais le noyau est borné par le calcul, pas par la mémoire — le prochain levier est le `__dp4a`/les tenseurs INT8.**

\## Ce qui a changé dans le moteur

- `drave-core/gpu/drave_gpu.cu` : `tete_q8_lot` et `proj_q8_lot` — une tuile de **32 lignes de poids en mémoire partagée**, 256 fils, **B jetons** réutilisent les poids au lieu de les relire à chaque jeton (144,6 Mo par jeton sur la tête Qwen).
- `drave-core/src/gpu.rs` : `charger_lot`, `tete_lot`, `proj_lot` (les tampons x/out dimensionnés au lot).
- `drave-core/src/main.rs` : `--gpu-banc-lot` (série vs lot, écart inclus).

\## Ce qui est mesuré (tête 151 936 × 896, RTX 5000, sm_75)

| B | série (ms) | lot (ms) | × | écart |
|---:|---:|---:|---:|---:|
| 8 | 15,6 | 5,6 | **2,77** | 2,1·10⁻⁷ |
| 16 | 28,7 | 10,0 | **2,88** | 2,3·10⁻⁷ |
| 32 | 55,5 | 23,8 | **2,33** | 2,3·10⁻⁷ |
| 64 | 104,3 | 51,3 | **2,03** | 3,1·10⁻⁷ |

Tête limitée à 8 192 lignes (dans le L2) : jusqu'à **×3,12**. CPU 20 fils : **11,0 ms** par tête complète, soit **704 ms** pour 64 jetons — le lot GPU fait **51,3 ms** (0,8 ms/jeton), **13,7×** le CPU ; la série GPU fait 6,7×.

\## Pourquoi 2–3× et pas 64×

Le lot supprime bien le trafic (144,6 Mo une fois au lieu de B×), mais **8,7 G de MAC entiers** à 51,3 ms = **170 GMAC/s**, très loin du ~1 TMAC/s int32 du GPU : le noyau fait un `int` par fil et par produit, sans `__dp4a` ni tenseurs. Le plafond mémoire (0,32 ms) est 30× sous le mesuré. La prochaine action est donc le **`__dp4a`** (×4) puis le **`mma.sync` s8** (×10–30) — et pour les modèles spike, c'est **exact** : les activations binaires (0/1) × les poids Q8 donnent le même produit entier que le CPU.

\## Ce que ça vaut pour les modèles spike

Les têtes sont du même genre : SpikeGPT 216M = **50 277 × 768**, Nord 618M = **128 256 × 1 536**, Nord 1,088B = **128 256 × 2 048**. Le noyau lot s'y applique tel quel ; les prochaines briques sont le lot du **modèle complet** (projections + attention + tête), la **tuile LIF** des 10 pas et le chemin **sparse** (10–23 % d'activité) — c'est là que le moteur peut dépasser le dense.

\## Limites et livrables

Une seule tête (Qwen 0,5B), les têtes spike non exécutées, une machine (RTX 5000, PTX sm_75), le B=64 paie le rapatriement des 39 Mo ;
… [557 caractères tronqués]

### Tour 11 — continue en autonomie jusqu'à 16h00

*6 appels d'outils.* Actions notables :

- create_goal
- bash — Check current time and last commit
- todo_write
- bash — Add dp4a lot kernels, Rust API, benchmark and build
- bash — Run dp4a lot benchmark limited and full
- bash — Fix dp4a operand and rerun limited benchmark

**Synthèse produite :**

⏵ PTX invalide : correction du `dp4a` (opérande c distincte) et relance

### Tour 12 — continue

*3 appels d'outils.* Actions notables :

- bash — Fix dp4a PTX type, rebuild and benchmark
- bash — Inspect PTX dp4a line and validate with ptxas
- bash — Test dp4a type variants with ptxas

**Synthèse produite :**

⏵ `dp4a` : test des variantes de type au ptxas pour trouver la syntaxe acceptée

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/coalescence_flux.py` | 3 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/coalescence_join.py` | 2 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-coalescence-flux.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-coalescence.sh` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/2026-11-24/moteur.md` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/consolidation_efferente.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-consolidation-efferente.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/2026-11-24/memoire.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-map-fold-afferent.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/impulsions_activation.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-impulsions-activation.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/2026-11-25/modele.md` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/spikegpt_216m.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-spikegpt-216m.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/2026-11-25/apprentissage.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-gros-modeles-spikes.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-gpu-lot.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/gpu-lot.json` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/2026-11-25/moteur.md` | 0 | 1 |

### Commandes exécutées (échantillon)

- **T1** List repository root and git state
- **T1** Inspect source tree layout
- **T1** Find event/bus related Python files
- **T1** Count lines of key files
- **T1** Search for event stream concept references
- **T1** Inspect flux analysis tool and numpy transformer
- **T1** Map output/emission functions in engine
- **T1** Check prior work on coalescence
- **T1** List flux/trace tools and gates
- **T1** Locate models, data, and trace files
- **T1** Read flux gate
- **T1** Read headers of flux tools
- **T1** Search architecture docs for coalescence/addition concepts
- **T1** Read vision document header
- **T1** Check local models and dumps
- **T1** Find trace and dump flags in engine
- **T1** Check existing flux reports and assets
- **T1** Read numpy Qwen2 forward and its users
- **T1** Read prior flux measurement summaries
- **T1** Locate threshold and trace emission code
- **T1** Find activation threshold code
- **T1** Find where TraceFlux is written during forward
- **T1** Read act_thresh docs and quantizer location
- **T1** Search Rust for list addition/coalescence
- **T1** Check model doc and roadmap for list fusion
- **T1** Check engine CLI flags for traces and PPL
- **T1** Check Q8 dequant support and numpy
- **T1** Run engine without args for usage
- **T1** Find flag parsing definitions
- **T1** Inspect flux-forcer loading and constraints
- **T1** Tokenize wikitext test with engine tokenizer
- **T1** Baseline perplexity with 64 tokens
- **T1** Baseline PPL for two activation thresholds
- **T1** Write baseline DRVF trace
- **T1** Replay baseline trace and check PPL identity
- **T1** Read DRVF v2 encoder reference
- **T1** Fix scale accounting and run coalescence study
- **T1** Check trace value range and activation levels
- **T1** Read activation levels function
- **T1** Trace PPL activation level defaults
- … et 215 autres

## 4. Mesures et résultats marquants

- **T1** `ed902a66 ÉTUDE FPGA — LE NATIF 11 M EST UNE MACHINE D'ATTENTION (84 % DE L'ARITHMÉTIQUE, 42 % DES OCTETS), PAS UN FFN CREUX (6 %, 15 %) : SIX STRATÉGIES, LE FIT À 4,09 MO AVEC LA FENÊTRE 256, ET M0/M1`
- **T1** `docs/theorie/glossaire.md:80:   2 319 lignes de Rust sans dépendance, 5,3 G événements/s sur CPU, 16 jetons`
- **T1** `docs/theorie/histoire.md:12:| **le virage événementiel** | l'idée qui a tout changé : ne plus multiplier des matrices, mais **pousser des listes d'activation** vers leurs destinations (AER, *Address E`
- **T1** `drave-core/src/engine.rs:612:                    // événement pour économiser 0,2 % du temps de token — mesuré :`
- **T1** `croisement mesuré est à ~22 % de densité) — mais elle se prend PAR COUCHE, pas`
- **T1** `journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/rapport.md:2584:Trois chantiers avant que le GPU gagne vraiment : **noyaux coalescés** (on est loin des 380 Go/s), **lancements groupés ou flux as`
- **T1** `journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/digest.md:25028:⏵ Verdict mesuré : projections **31 → 24 ms** ✓ mais la tête explose (23 → 159 ms) — accès non coalescés. Je garde ce qui gagne`
- **T1** `journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/digest.md:25087:Trois chantiers avant que le GPU gagne vraiment : **noyaux coalescés** (on est loin des 380 Go/s), **lancements groupés ou flux as`
- **T1** `journal/sessions/d31b3d9b-58e4-4d34-85fa-381b6f6a6a76/digest.md:32247:- Measured link economics: latency law 3,4 ms/token per ms RTT; 448 fibres = +2,81 % and ÷1,8 in octets; cliff **between 448 and 3`
- **T1** `journal/sessions/d31b3d9b-58e4-4d34-85fa-381b6f6a6a76/digest.md:32275:- Measured link economics: latency law 3,4 ms/token per ms RTT; 448 fibres = +2,81 % and ÷1,8 in octets; cliff **between 448 and 3`
- **T1** `journal/2026-10-10/reprise-historique.md:733:| Déport GPU | rentable seulement au-delà de **8 Mo** par matrice ; la tête n'est **pas** déportée (noyau non coalescé, 23 → 159 ms) |`
- **T1** `# A8.3a — le régime 1 % a ses propres références et ses propres plafonds : la`
- **T1** `# l'écart entre deux nœuds, elle vérifie l'absolu. Tolérance 5e-4 (0,05 %) :`
- **T1** `printf "  %-34s %s  ❌ (mode 4 %s > mode 2 %s)\n" "$nom" "$ecart" "$ecart" "$ecart2"; echec=1`
- **T1** `réelle de 512 jetons : 132 396 736 octets en v1, **66 370 408** en v2 (−49,87 %),`
- **T1** `docs/pilotage/roadmap.md:34:| **L — le bloc langue** | surface, heuristique CPU + neuronal, [contrat](../theorie/glossaire/entrees/contrat.md), cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 lan`
- **T1** `docs/pilotage/roadmap.md:316:| **B13** | le **moteur de pensée** : RSN plurielle, arbre d'états, anytime | ✅ **state store v0** + moteur + **AC-3/alpha-bêta** + **DRVF `thought`** + **banc anytime** +`
- **T1** `docs/pilotage/roadmap.md:335:| **N2** | la distillation : corpus, professeur, [curriculum](../theorie/glossaire/entrees/curriculum.md) | 🔬 | **N2.h** — corpus dédupliqué (**0 %** de fuite) : la chaîne`
- **T1** `docs/pilotage/roadmap.md:442:| **R4.4** | **vision/OCR** : scans, figures, layout | 🔬 **mesuré sur scans simulés ; ouvert sur les scans réels** : 5 familles (photo **55,9 → 6,7 %** de WER, test **5,7 `
- **T1** `docs/theorie/modele-natif.md:332:porte sur le **corps**, pas sur les agrégats. Le prix des autres fonctions est mesuré : `flou` **+2,09 %**,`
- **T1** `/dev/mapper/system-root   11T  9,1T  1,8T  84% /home/stephane/Data13TB`
- **T1** `> **activations réelles** de V4-Flash (`DRAVE_DUMP_COUCHES`, 43 couches × 4`
- **T1** `> d'hyper-connexion × 4 096, soit **65 536 octets en f32**).`
- **T1** `| 0,01 | 12 071 | 36 227 o | 55,3 % | 25 180 o | 38,4 % | **0,041** |`
- **T1** `| 0,02 | 9 448 | 28 360 o | 43,3 % | 19 935 o | 30,4 % | 0,100 |`
- **T1** `| 0,05 | 5 829 | 17 502 o | 26,7 % | 12 697 o | 19,4 % | 0,244 |`
- **T1** `| 0,10 | 3 193 | 9 593 o | 14,6 % | 7 424 o | 11,3 % | 0,441 |`
- **T1** `Le flux peut donc descendre à **un quart du dense** — au prix de 24 % d'erreur L2`
- **T1** `| **1** | 16 384 | **55,3 %** | **43,3 %** | **26,7 %** |`
- **T1** `| 4 (= les 4 copies hc) | 4 096 | 66,0 % | 61,8 % | 54,5 % |`
- **T1** `| 16 | 1 024 | 65,7 % | 60,0 % | 52,3 % |`
- **T1** `| 64 | 256 | 64,6 % | 58,3 % | 50,6 % |`
- **T1** `| 512 | 32 | 73,9 % | 68,1 % | 57,5 % |`
- **T1** `coûte 68 % du dense là où une seule en coûte 43 %. Deux raisons mesurables :`
- **T1** `l'en-tête (14 octets par liste : 7 168 octets, soit 11 % du dense, pour 512 listes)`
- **T1** `événements ≥ 5 % du max de chaque tranche gardée) ne renverse pas la conclusion :`
- **T1** `à erreur comparable, G = 64 avec ε = 1e-2 donne 28,2 % du dense pour 0,31 d'erreur,`
- **T1** `là où **une seule liste donne 26,7 % pour 0,24**.`
- **T1** `Le croisement push/pull du projet est mesuré à **~22 % de densité** — corrigé le 27/09 dans`
- **T1** `[`rapport-croisement-push-pull.md`](rapport-croisement-push-pull.md) §1 (ce rapport disait 10 %, c'était`
- **T1** `| **9** | **20,1 %** | 6 | 40,5 % |`
- **T1** `| 0 | 25,9 % | 5 | 45,6 % |`
- **T1** `| 4 | 26,7 % | **1** | **56,3 %** |`
- **T1** `| 3 | 28,8 % | 8 | 29,2 % |`
- **T1** `Neurones actifs dans au moins 90 % des jetons, par couche : **0,89 % à 1,90 %**`
- **T1** `et c'est cohérent avec la mesure d'activation du projet (0,08 % « chauds » plus`
- **T1** `de 90 % du temps sur un autre modèle et un autre seuil).`
- **T1** `Par couche, les **10 % de neurones les plus forts portent 26 % à 67 %** de la`
- **T1** `magnitude, et le 1 % le plus fort en porte 5 % à 16 %. La couche 9 est la plus`
- **T1** `concentrée (67 % pour 10 %), la couche 1 la moins (26 %) — et c'est aussi la plus`
- **T1** `**28 % à 86 %**. Les couches 5 à 8 se partagent 84-86 % de leurs neurones`
- **T1** `partage que 28 %.`
- **T1** `drave-core/src/episodique.rs:160:/// CE QU'ELLE COÛTE : `d × c` additions par état (32 768 pour 4 096 × 8), payées une`
- **T1** `29:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** ; **A5.4 : étude faite, M0/M1 hors rig** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargeme`
- **T1** `284:| **A2** | placer sur une machine : [KV](../theorie/glossaire/entrees/kv.md) paginé, [GPU](../theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md), [top-k](../theorie/glossaire/ent`
- **T1** `occupation des poids : 99.2 % de non-nuls (489995762 sur 493961216) — attention 99.1 % · experts 0.0 %`
- **T1** `part de l'attention dans le flux total : 9.0 %`
- **T1** `63 tokens notés — perplexité cumulée 27.496  (14.7 tok/s)`
- **T1** `=== perplexité 27.4964 sur 63 tokens (0 événements, 4.3 s) ===`
- **T1** `63 tokens notés — perplexité cumulée 4532.741  (7.7 tok/s)`
- **T1** `=== perplexité 4532.7413 sur 63 tokens (439003095 événements, 8.2 s) ===`
- **T1** `63 tokens notés — perplexité cumulée 27.496  (15.1 tok/s)`
- **T1** `[trace] 3072 listes · 2750739 neurones actifs · 8 Mo`
- **T1** `=== perplexité 27.4964 sur 63 tokens (0 événements, 4.2 s) ===`
- **T1** `63 tokens notés — perplexité cumulée 27.496  (15.6 tok/s)`
- **T1** `=== perplexité 27.4964 sur 63 tokens (0 événements, 4.0 s) ===`
- **T1** `[still running after 60000ms; moved to background job bash-43]`
- **T1** `=== perplexité 157.5589 sur 63 tokens (0 événements, 4.0 s) ===`
- **T1** `=== perplexité 1050.7108 sur 63 tokens (0 événements, 4.0 s) ===`
- **T1** `=== perplexité 72.4847 sur 63 tokens (0 événements, 4.0 s) ===`
- **T1** `=== perplexité 10949.3738 sur 63 tokens (0 événements, 4.0 s) ===`
- **T1** `[trace] 3072 listes · 2281623 neurones actifs · 7 Mo`
- **T1** `=== perplexité 34.9180 sur 63 tokens (46507302 événements, 8.4 s) ===`
- **T1** `[trace] 3072 listes · 1883644 neurones actifs · 6 Mo`
- **T1** `=== perplexité 52.4733 sur 63 tokens (126675857 événements, 9.6 s) ===`
- **T1** `=== perplexité 199.7193 sur 63 tokens (29213595 événements, 8.0 s) ===`
- **T1** `=== perplexité 97.8658 sur 63 tokens (35020618 événements, 8.0 s) ===`
- **T1** `- un chiffre sans dispositif (« 73 % ») ;`
- **T1** `une référence décalée de **10 %** (`61,9920` contre `68,1912`) est **refusée** — vérifié avant le`
- **T1** `- **Tolérance 5e-4** : elle attrape une dérive de 0,05 %, pas une dérive de 0,01 %.`
- **T1** `est `porte-pont` (références relatives **+2,81 % / +25,35 %** dans l’historique), puis les portes de`
- **T1** `> **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko. La lire **par`
- **T1** `| [`rapport-base-reelle.md`](rapport-base-reelle.md) | **B13** — la base honnête : `--reel`, 452 phrases, POS 88,91 %, F1 79,06 % |`
- **T1** `| 09:33 | `303eba5f` | JOURNAL — LE 24/11 : LE DÉCODEUR RUST DONNE LA MÊME PERPLEXITÉ, LE 34 M TRANCHE, LE PLAN 2×2 CORRIGE (LE SIGNE SUIT LE PAS, PAS LA TAILLE), ET LES DEUX AXES QUI RESTENT SONT MES`
- **T1** ``18,56 Go` · `×2` · `×1,3` · `×2,67``
- **T1** `| 09:05 | `7b57626d` | SYNTHÈSE — L'AVANTAGE DU MASQUE EST UN ARTEFACT DE PAS : LE PLAN 2×2 (1,85 / 2,76 / 11,3 M × DEUX RECETTES) MONTRE QUE LE SIGNE SUIT LE lr (1e-3 : MASQUÉ −0,45 À −1,32 BPB ; 5e-`
- **T1** `| 09:29 | `bf59865f` | EXÉCUTION — LA DISTRIBUTION EST MESURÉE SUR LES ACTIVATIONS : LE K-WTA GARDE 25 %, LA LISTE COÛTE ×2,67 MOINS D'OCTETS QUE LA RANGÉE DENSE, IDENTIQUE SUR LES SIX BLOCS ; LE RAPP`
- **T1** ``3,1280` · `3,1630` · `0,951` · `0,868` · `0,035` · `0,327` · `25 %` · `×2,67` · `×2``
- **T1** `| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** ; **A5.4 : étude faite, M0/M1 hors rig** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargement*`
- **T1** `54:- **A6.2 — coalescence** (24/11) : le joint exact `o+d` divise le flux par **2** (2 752 046 → 1 376 069 événements ; 8,30 → 4,15 Mo) à PPL **27,5080** contre **27,5087** ; les **adresses voisines**`
- **T1** `+| [rapport-coalescence-flux.md](rapport-coalescence-flux.md) | Coalescence des flux — l'addition avant sortie ne paie que si les adresses sont les mêmes : ÷2 sans perte sur le joint exact, ×5,7 de PP`
- **T1** `- **A2.6** (24/11) : bande **7,0 Go/s** ; **branchée** sous opt-in (**1,10 Go/jeton · 157 ms → VRAM**), **15/15** tests ; clusters **comptés**, **décision branchée** ; **clos** ; [fiche](../../reports`
- **T1** `-- **A6.2 / A5** (24/11) : **17,3 Go lus** = le **chargement** (une couche : 1,96 Go) ; lot **+31 %**, cache RAM **sans effet**, manque le **flux** — [A6.2](../../reports/rapport-a6.2-residence.md) ; `
- **T1** `-- **A5/A6** : ternaire **plancher** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; le masque **amortit** le pas (**bascule ~5,5e-4**, à **11,3 M** `
- **T1** `+- **A6.2 / A5** (24/11) : **17,3 Go lus** = le **chargement** (une couche : 1,96 Go) ; lot **+31 %**, cache RAM **sans effet**, manque le **flux** — [A6.2](../../reports/rapport-a6.2-residence.md) ; `
- **T1** `+- **A5/A6** : ternaire **plancher** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; le masque **amortit** le pas (**bascule ~5,5e-4**, à **11,3 M** `
- **T1** `-| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** ; **A5.4 : étude faite, M0/M1 hors rig** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargement`
- **T1** `+| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** ; **A5.4 : étude faite, M0/M1 hors rig** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargement`
- **T1** `| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 **mesurés** ; **R0.4 et R0.5 closes (négatifs nommés)** ; `
- **T1** `[still running after 60000ms; moved to background job bash-102]`
- **T1** `ca135a6e COALESCENCE — L'ADDITION AVANT SORTIE NE PAIE QUE SI LES ADRESSES SONT LES MÊMES : LE JOINT EXACT DIVISE LE FLUX PAR 2 SANS PERTE (PPL 27,5080 CONTRE 27,5087), LES ADRESSES VOISINES COÛTENT ×`
- **T1** `journal/2026-11-24/README.md:78:| 20:46 | `ca135a6e` | COALESCENCE — L'ADDITION AVANT SORTIE NE PAIE QUE SI LES ADRESSES SONT LES MÊMES : LE JOINT EXACT DIVISE LE FLUX PAR 2 SANS PERTE (PPL 27,5080 CO`
- **T1** `journal/2026-11-24/distribue.md:20:| 20:46 | `ca135a6e` | COALESCENCE — L'ADDITION AVANT SORTIE NE PAIE QUE SI LES ADRESSES SONT LES MÊMES : LE JOINT EXACT DIVISE LE FLUX PAR 2 SANS PERTE (PPL 27,5080`
- **T1** `| 09:19 | `5b379db1` | EXÉCUTION — LE CREUX NE GAGNE QUE 10 % SUR GPU (×1,09 AU LOT 1, ×1,32 AU LOT 64) ET PERD AU-DELÀ (×0,52 À 25 %, ×0,32 À 40 %), SUR CPU IL PERD ×2 ; LE GAIN ROBUSTE EST LA DISTRI`
- **T1** `[still running after 60000ms; moved to background job bash-106]`
- **T1** `5583fbe0 JOURNAL — LE 24/11 : LA COALESCENCE TRANCHE (JOINT ÷2 SANS PERTE, ADRESSES ×5,73), ET LA NOTE HUMAINE RESTE DANS MOTEUR`
- **T2** `[still running after 60000ms; moved to background job bash-112]`
- **T2** `53:- **A6.2 / A5** (24/11) : **17,3 Go lus** = le **chargement** (une couche : 1,96 Go) ; lot **+31 %**, cache RAM **sans effet**, manque le **flux** — [A6.2](../../reports/rapport-a6.2-residence.md) `
- **T2** `- **A5/A6** : ternaire **plancher** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; le masque **amortit** le pas (**bascule ~5,5e-4** ; à 1e-3 le mas`
- **T2** `-**D** : la diversité — **11 livres** Wikisource (8,76 Mo) ; Gutenberg 503 ; étendre.`
- **T2** `+**D** : **11 livres** Wikisource (8,76 Mo), Gutenberg 503 ; étendre.`
- **T2** `[still running after 60000ms; moved to background job bash-124]`
- **T2** `[still running after 60000ms; moved to background job bash-127]`
- **T4** `Elles donnent **exactement le même résultat** — vérifié : perplexité 19,2647 au`
- **T4** `Mesure refaite sur `blk.0.ffn_gate.weight` (4 864 × 896, 4,36 M poids), 16 threads,`
- **T4** `| 0 % | 0,004 | 0,167 | 0,03 |`
- **T4** `| 1 % | 0,019 | 0,162 | 0,12 |`
- **T4** `| 5 % | 0,047 | 0,168 | 0,28 |`
- **T4** `| **10 %** | 0,078 | 0,163 | **0,48** |`
- **T4** `| **25 %** | 0,180 | 0,163 | **1,11** |`
- … (tronqué)

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T2** : ok [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/consolidation_efferente.py", line 242, in <module>     sys.exit(main())              ~~~~^^

## 6. Commits

- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/msg-coalescence.txt <<'EOF' COALESCENCE — L'ADDITION AVANT SORTIE NE PAIE QUE SI LES ADRESSES S
- JOURNAL — LE 24/11 : LA COALESCENCE TRANCHE (JOINT ÷2 SANS PERTE, ADRESSES ×5,73), ET LA NOTE HUMAINE RESTE DANS MOTEUR" 2>&1 | tail -8
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/msg-consolidation.txt <<'EOF' CONSOLIDATION EFFÉRENTE — UNE LISTE PAR DESTINATION, SANS PERTE :
- JOURNAL — LE 24/11 : LA CONSOLIDATION EFFÉRENTE EST MESURÉE (÷886 ADRESSES, ÷355 OCTETS, 30/30 EXACTE) ; LE FRAME CONSOLIDÉ RESTE 1,7×/9× L'ACTIVATION SI LE DES
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/msg-mapfold.txt <<'EOF' MAP-FOLD AFFÉRENT — LA CONSOLIDATION EST DIRECTION-AGNOSTIQUE (MÊME FRA
- JOURNAL — MAP-FOLD : LA CONSOLIDATION EST DIRECTION-AGNOSTIQUE (MÊME FRAME, MÊMES PRÉ-ACTIVATIONS 30/30) ; LE MODE EST UN WORKING SET (PULL SI S<D, PUSH SI D<S)
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add tools/impulsions_activation.py reports/rapport-impulsions-activation.md reports/impulsions-activat
- JOURNAL — IMPULSIONS : LE TAUX 8 BITS PAR VECTEUR PASSE (26,86 CONTRE 27,52) ; L'IMPULSION UNIQUE PAR CYCLE (2 412) ET LA DÉSYNCHRONISATION (13 M) NE PASSENT PA
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add tools/spikegpt_216m.py reports/rapport-spikegpt-216m.md reports/spikegpt-216m.json reports/INDEX.m
- JOURNAL — SPIKEGPT-216M : 10,3 % DE SPIKES, 2 841 PAR JETON, 3 456 o DE FRAME, PPL 201 ; LE RÉFRACTAIRE EST DANS LE MODÈLE, LA QUALITÉ EST LE PRIX" 2>&1 | tail 
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add reports/rapport-gros-modeles-spikes.md reports/nord-v5-1b.json reports/nord-v42-618m.json reports/
- JOURNAL — GROS MODÈLES SPIKE : LE NORD 1,088B TOURNE (458), LE 618M 266, LE 140M 415 ; LE 216M RESTE LE MEILLEUR (201) ; LE 7B SANS POIDS" 2>&1 | tail -5
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add drave-core/gpu/drave_gpu.cu drave-core/gpu/drave_gpu.ptx drave-core/src/gpu.rs drave-core/src/main
- JOURNAL — LE LOT Q8 : LA TÊTE 2–3× LA SÉRIE, 14× LE CPU ; LE NOYAU RESTE BORNÉ PAR LE CALCUL (170 GMAC/s)" 2>&1 | tail -4; git log --oneline -2; git status --sh

