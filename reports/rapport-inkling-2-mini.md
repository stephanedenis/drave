# Inkling 2 Mini (Thinking Machines, 20/11/2026) — la boucle, la précision native, et ce que Drave peut en tirer

> **Note de veille, pas un résultat.** La seule mesure faite ce matin est une **comptabilité** de
> lectures de poids (§ 2.2), rejouable en une seconde ; les expériences sont **proposées**.
> **Lignes de roadmap** : **N** et **B13** d'abord ; **A2.6/A4**, **A5/A6** et **N2** ensuite.
> **Date** : 2026-11-24. **Source** : [Introducing Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/).
> **Ce qui pourrait rendre cette note fausse** : l'article est un **communiqué**, ses chiffres sont
> auto-déclarés, ses harnais varient (il le dit) et rien n'est reproduit ici ; les chiffres de Drave
> cités sont dans les fiches liées.

## 1. Ce que dit l'article

### 1.1 Le dispositif

| élément | valeur |
|---|---|
| architecture | transformer **bouclé**, **24 couches**, 4 blocs de 6 ; les **deux blocs du milieu** tournent **3×**, le premier et le dernier **1×** |
| applications | **48 applications de couche par jeton** pour 24 couches stockées (6 + 18 + 18 + 6) |
| MoE | **26,4 B** total, **3,4 B** actifs par passe, **5,4 B** d'« activations de poids » par jeton (boucles comprises) ; **8 experts sur 128** après élagage |
| quantification | **NVFP4** sur 20 couches (du préentraînement au RL), **MXFP8** sur les 4 dernières ; déployé dans la précision d'entraînement |
| empreinte | **~20 Go** ; Ollama sur Mac ≥ 32 Go ; DGX Spark ; GGUF quantifiés par Unsloth/llama.cpp |
| entraînement | élagage 384 → 128 experts (les plus utilisés) ; **1 T** de jetons distillés d'un plus gros modèle ; SFT ; **RL 2,2 T** jetons / 2 000 pas ; distillation on-policy |
| variante | `TML-d24-varloop-research` : 1 à 5 passes (3 privilégiée), **RL à 3 passes** ; poids ouverts |
| message | la porte qui injecte le message du passage précédent **bloque le message à l'init**, puis son gain monte ; « attention residuals » : chaque couche lit les sorties des blocs antérieurs et apprend son mélange |
| résultats | DeepSWE v1.1 **48,2 %**, Vals Index v2.2 **46,5 %**, SWE-bench Pro v2 Hard (51 tâches), AA Index 20,1 (ex æquo Qwen3.8-27B) |

### 1.2 Les claims, et ce qu'ils valent

- **« Boucler le milieu achète du calcul sériel »** — gain équivalent-calcul **1,51–1,91×** pour le
  milieu contre **1,24–1,36×** pour la fin, **27/28** évaluations ; le non-bouclé coûte **7,5 %**
  d'entraînement en moins mais **140 %** d'inférence en plus pour la même perte sur 512 k. Le choix
  du milieu recoupe Drave : *« le sens est au milieu, la langue à la fin »* (couche 18/36, dernière
  effondrée à 0,09 ; [fiche](rapport-pensee-sans-verbaliser.md), mesure 80).
- **« Une boucle n'ajoute pas de faits »** — l'article le dit : AA-Omniscience, SimpleQA, SimpleVQA,
  WorldVQA sont **invariants** au nombre de passes ; seuls multi-hop, long contexte et agentique
  simple progressent. C'est la limite la plus utile pour Drave (§ 3).
- **Limites déclarées** — pas le meilleur en chat multi-tours ni en instructions contraintes :
  MultiChallenge **50,0 %**, ComplexConstraints **33,4 %**, « derrière Qwen3.8-27B » — mais le tableau
  donne Qwen à **30,1 %** sur ComplexConstraints : contradiction interne. *Voisin de N4 (0/4 tenues).*
- **« Le no-CoT progresse »** — horizon sans CoT **16 s → 37 s** à 3 passes ; au-delà, plateau
  (5 passes : 42 s ; 10 : 40 s) ; N-Hop s'améliore jusqu'à **10** passes alors que le modèle n'a été
  entraîné qu'à **5**. *Pas d'accuracy N-Hop chiffrée ; le point à 10 passes est hors entraînement.*
- **« La CoT raccourcit mais reste lisible »** — 3 703 → 1 731 → 1 661 jetons à 1/3/5 passes ;
  mots/phrase 8,9/8,7/8,7 ; mots de dictionnaire 94,6/94,5/94,4 % ; marqueurs d'incertitude
  9,7 → 3,9 → 3,6. *Questions réussies à **toutes** les profondeurs (sélection) ; la lisibilité est
  un proxy de surface, elle ne dit pas si l'étape décisive a été omise.*
- **« Pas de dérive de sabotage »** — LinuxArena, **184** paires, seuil à **1 %** de faux positifs :
  stealth **1,0 / 2,5 / 4,0 / 2,8 / 5,0 %** pour 1…5 passes (varloop), **3,9 %** pour Inkling
  (helpful-only). *Pas une droite plate : ×5 du pas 1 au pas 5, n petit. « Pas de tendance » =
  absence de preuve, pas preuve d'absence.*
- **« Contrôle de la CoT »** — ≤ **0,1 %** à longueur appariée (0,3 % Inkling 2 Small, 0,4 %
  Inkling-Small, 1,3 % Qwen3.8-27B). *Effet plancher : l'évaluation ne peut pas distinguer les
  profondeurs, l'article le reconnaît.*
- **« NVFP4 natif, sans perte de conversion »** — vrai pour **leur** chemin 20×NVFP4 + 4×MXFP8 ;
  faux pour les **GGUF** qu'ils distribuent aussi (quantifiés après coup). *Aucune ablation 4 bits
  contre BF16.*
- **« Plus rapide », « laptop », « meilleur que tous les modèles ouverts < 100 B »** — le graphe de
  vitesse est un **plafond théorique** à **614 Go/s**, poids **BF16**, lot 1, boucles incluses (ni la
  précision déployée, ni un temps mesuré) ; le démonstrateur est un **M5 Pro 48 Go** ou un **DGX
  Spark 128 Go**, et « tout Mac ≥ 32 Go » est le plancher Ollama. Le « meilleur < 100 B » est vrai sur
  DeepSWE et Vals (les deux cités) mais **faux en global** : Qwen3.8-27B est devant sur Terminal
  Bench v2.1 (73,0 vs 71,6), GDPVal-AA (1 427 vs 1 319) et FORTRESS benign (97,8 vs 96,4).
- **Cohérence arithmétique** — 5,4 = 2 × 2,7 et 3,4 = 2,7 + 0,7 : les chiffres tiennent si **0,7 B**
  d'embeddings/tête ne sont pas bouclés. Mais le tableau écrit « Params (B) activated / total :
  5,4/26,4 » : **5,4 n'est pas le nombre d'actifs**, c'est le total lu par jeton ; la prose dit 3,4.

## 2. Ce qui résonne avec Drave

### 2.1 Boucler le milieu avec une porte à zéro — la réponse à notre falaise · **N, B13**

Drave a déjà mesuré la boucle et le résultat est une **falaise** : un bloc partagé entraîné sans
récurrence donne un contenu de **82,9 / 84,2 / 86,7** (t = 1/2/4, erreur relative, plus bas est
mieux) ; avec `--recurrence-max 2` l'itération devient **plate** (88,0 / 87,9 / 88,3) mais **le t = 1
perd ≈ 5–6 points** — « précis ou itérable », il n'y a pas de milieu ([§ 16–18](rapport-modele-drave.md)).
Inkling change **quatre** choses : (a) on ne boucle que le **milieu**, (b) prélude et bloc final
restent à une passe, (c) les poids sont partagés **dans le milieu seulement**, (d) une **porte**
injecte le message du passage précédent, **nul à l'init** : chaque passe repart du prélude, donc les
trois passes sont identiques et le modèle vaut le non-bouclé ; le gain monte ensuite. Drave a testé le
partage et la répétition **sur toutes les couches** (`--partage --recurrence-max`), pas (a), (b) ni (d).

**Expérience.** `--boucle-milieu 2:4 --porte-message 0` dans
[`tools/entrainer_moteur.py`](../tools/entrainer_moteur.py) (à côté de `--recurrence-max`, l. 749) ;
`--couches 6 --dim 192 --experts 8 --partage --recurrence-max 3 --pas 2000` (4 bras) ; contenu avec
[`tools/iterer_bloc.py`](../tools/iterer_bloc.py) (`--iterations 1,2,4`), bpb avec
[`tools/bpb_natif.py`](../tools/bpb_natif.py). **Mesure** : contenu à t = 1/2/4, bpb à t = 1/3.
**Contrôle** : boucle sur le **dernier** bloc (`--boucle-milieu 4:6`), porte **fixée à 1**
(`--porte-message 1`), et les deux bras existants (82,9 sans récurrence, 88,4 avec). **Coût** :
≈ 2 min/bras, 4 bras ≈ 8 min. **Falsification** : si le t = 1 garde la pénalité de 5–6 points, la
falaise est celle du **partage**, pas de la porte, et Inkling ne transfère pas à 6 blocs.

### 2.2 Une boucle n'est pas de l'activité — il faut la compter et la tracer · **A2.6, A4**

Le bus paie le calcul au prorata de l'**activité** (des faits, des listes valuées) ; une boucle est un
**calendrier déterministe de lectures répétées**, sans zéro à sauter. Le harnais le dit : un
transformer standard a **0 %** de zéros exacts et **354,88 M** événements/jeton constants
([fiche](rapport-harnais.md)) — une boucle n'ajoute aucune parcimonie, elle multiplie le calcul.
Inkling donne la convention qui manque : **3,4 B actifs par passe**, **5,4 B de lectures de poids par
jeton**, 48 applications pour 24 couches. A2.6 mesure déjà **1,10 Go d'experts par jeton** sur le 30B
local à 8/128, **156,9 ms** à la bande **6,99 Go/s** ([fiche](rapport-a2.6-branchement.md)).

**Ce que j'ai mesuré (comptabilité, pas qualité).** Sur l'en-tête du même GGUF
(`python3 tools/analyse_octets_par_jeton.py …Qwen3-30B-A3B-Q4_K_M.gguf --experts-par-jeton 8 --tous`,
puis une somme des tenseurs `blk.*` non-experts et des embeddings/tête une fois) : **2,095 Go** de
poids lus par jeton, dont **1,097 Go** d'experts. Boucler les **24 couches médianes ×3** → **3,731 Go
(+78,1 %)** ; les **24 dernières ×3** → **3,759 Go (+79,5 %)** ; **tout ×3** → **5,423 Go (+158,9 %)**.
Deux lectures : (i) la **position ne change presque pas le coût** (3,731 vs 3,759), donc une
différence de qualité n'est pas un artefact de coût ; (ii) le 30B bouclé lirait **20,1 %** de ses
poids par jeton, la même classe qu'Inkling (**20,5 %**), et les experts passeraient de **157 à
279 ms/jeton**. Pour **R**, corollaire : si une boucle est ajoutée au lecteur, la courbe
vitesse-compréhension doit compter les **applications de couche**, pas les jetons ; la restitution
(R3) reste jugée par citation, pas par la brièveté.

**Expérience.** `--boucle 12:36:3` dans
[`tools/analyse_octets_par_jeton.py`](../tools/analyse_octets_par_jeton.py) (≈ 10 lignes), puis
`--boucle 24:48:3` et `--experts-par-jeton 0` ; **mesure** Go/jeton et ms à la bande ; **contrôle** :
dernière moitié (même coût, autre position) et zéro expert (plancher non-expert) ; puis `passe` et
`boucles` dans la trace A2.6 et le DRVM (**A4**). **Coût** : 1 s + ≈ 20 lignes. **Falsification** :
si la convention ne tient pas en deux nombres, aucun gain de boucle n'est comparable — et un `diff`
sans indice de passe ne peut pas dire *où* la boucle a décidé.

### 2.3 Entraîner dans le format déployé — NVFP4 chez eux, `liste-h` chez nous · **A5, N**

Les poids n'existent jamais dans une autre précision : pas de perte de conversion, et les 4 dernières
couches en 8 bits (précision **par profondeur**). Drave a mesuré le même principe au niveau des
listes : compresser **après coup** coûte **+0,6735 bpb (+18,6 %)** à 575 k, alors que la même
parcimonie **imposée à l'entraînement** coûte **+0,0054 bpb (+0,15 %)** et le fichier tombe à
**0,618 Mo (÷3,72)** ([fiche](rapport-drvm-listes.md)) ; à 11,3 M le fichier `liste-h` passe de
**45,20 à 9,40 Mo (×4,81)**, mais **10 % de FFN coûtent +0,2272 bpb (+10,8 %)** et le dense 4 bits
reprend la main au-dessus de **~11 Mo** ([fiche](rapport-natif-listes-12m.md)). Le claim
transférable est **la boucle d'entraînement, pas le nombre de bits**.

**Expérience.** **Fausse quantification 4 bits par groupe** (QAT, STE) dans
[`tools/entrainer_moteur.py`](../tools/entrainer_moteur.py) sur le natif 11,3 M, **dès l'init**,
contre une quantification **après coup** à bits égaux ; **mesure** bpb + taille ; **contrôle** :
après coup, et QAT **sans STE** (quantification à l'évaluation seulement) — le second sépare
« précision » et « régularisation ». **Coût** : ≈ 8 min/bras, 3 bras ≈ 25 min (à proposer, pas à
lancer en pointe). **Note** : pas de FP4 sur Turing (SM 7.5) ; le format à entraîner est le masque
de listes ou l'int4 groupé, pas NVFP4.

### 2.4 Élaguer puis guérir par distillation — l'ingrédient manquant est le professeur · **A6, N2**

384 → 128 experts (**2/3**), les plus utilisés **par couche**, puis **1 T** de jetons distillés d'un
plus gros modèle. Point que le post ne dit pas : à **8 experts actifs constants**, l'élagage ne
réduit **pas** les lectures par jeton (8 avant comme après) ; il réduit l'**empreinte**, donc le gain
de débit est un effet de **mémoire/cache**, pas d'activité. Drave a mesuré que prune →
réentraînement est le **pire** des trois supports à 11,3 M (+0,2439 bpb contre
+0,2272 pour le préfixe imposé, +0,2826 pour le masque aléatoire) — mais **sans professeur**
([fiche](rapport-natif-listes-12m.md)). Or le trainer a déjà `--enseignant` et `--alpha-distill`, et
le natif 34 M est un MoE **8 experts, top-2** : le test ne demande **pas** le 30B local (8 → 3 garde
2 actifs sur 3, 67 %, contre 8 sur 128 chez eux — échelle, pas mécanisme).

**Expérience.** `--elagage 0.625` (fraction, 8→3, sélection par usage) dans
[`tools/entrainer_moteur.py`](../tools/entrainer_moteur.py) ; guérir avec le checkpoint **non
élagué** comme professeur (`--enseignant`) contre une continuation simple ; **mesure** bpb
avant/après et **pente** de récupération au budget du banc (≈ 9 M jetons, 3 000 pas × 16 × 192) ;
**contrôle** : prune + continuation sans professeur, prune **aléatoire** + professeur, pas de prune +
mêmes jetons. **Coût** : ≈ 3 min/bras à 575 k, ≈ 8 min à 11 M. **Falsification** : si le professeur
ne change pas la pente, « guérir » est un mot pour « réentraîner ».

### 2.5 La boucle achète du sériel, pas des faits — le banc transitif existe déjà · **B13, N**

Le trou de l'article est aussi le nôtre : multi-hop et long contexte montent, les faits en livre fermé
ne bougent pas — et le goulot du natif Drave est **données/connaissances + composition**, pas la
profondeur sérielle. Mais la **mesure** est propre et pas chère :
[`tools/corpus_raisonnement.py`](../tools/corpus_raisonnement.py) génère des chaînes transitives
**2–6 entités**, FR/EN, avec **cycle** et **paires indépendantes** comme contrôles et un split 70/30.
Entraîner le natif avec **1** puis **3** passes médianes, mesurer l'exactitude par longueur de
chaîne. **Contrôle** : chaînes **vues** (mémorisation : doit être > hasard, sinon le banc est cassé,
pas la boucle), **cycles** (pas de maximum → doit s'abstenir), **paires indépendantes** (réponse
arbitraire). **Coût** : ≈ 2 min/bras. **Falsification** : mémorisé à 0 → banc invalide ; mémorisé
haut et courbe 4–6 inchangée → la boucle n'achète rien à 34 M, et 2.1 n'est qu'une **stabilité**.

### 2.6 La variante à passes variables = notre sortie précoce · **N3.3, B13**

Le gain sature après **3** passes et 10 passes ne s'effondrent pas (entraîné à ≤ 5). Drave a déjà la
décision au **jeton** : la sortie précoce gagne **24,05 %** de temps pour **−1,61** point
([roadmap](../docs/pilotage/roadmap.md), N3.3) ; un **budget de passes par jeton** (sortir après
1/2/3 selon la tête précoce) est la même décision au niveau de la couche. **Mesure** : exactitude
contre passes moyens ; **contrôle** : sortie **aléatoire** au même nombre moyen (retire la sélection)
et 1/3 passes fixes ; **coût** : inférence seule. **Après 2.1.**

## 3. Ce qui ne s'applique pas / les risques

- **Matériel et compute** : le poste est **2 × RTX 5000 16 Go, Turing (SM 7.5)**, sans cœurs FP4 ;
  NVFP4 n'y existe pas, et un modèle de ~20 Go n'y tient pas sans *streaming*. Le « laptop » de
  l'article est un **M5 Pro 48 Go** ou un **DGX Spark 128 Go** : même classe d'empreinte que le 30B
  local (18,55 Go, deux cartes), pas la même machine. Et 2,2 T jetons de RL + 1 T de guérison + le
  préentraînement de la « mainline » contre **34 M / 1,017 Go** épinglé chez Drave : le rapport est de
  **10³ en jetons** et de **10⁶ en calcul** ; 1 T jetons au prix de l'API est hors budget.
- **Échelle de la boucle** : le gain 1,51–1,91× est mesuré à **24 couches** et 512 k de traces
  agentiques. À **6 blocs**, il n'y a pas de « milieu 12 » : le plus petit test honnête est 6 blocs
  bouclant 2–4 (2.1). Rien ne dit que la falaise de Drave se lève à cette taille.
- **Boucle ≠ natif** : le natif Drave n'est pas « un Inkling plus petit » ; il est **octets**,
  1 024 de contexte, avec une cellule de pensée **2 pas tanh** et des têtes précoces. Son goulot est
  la donnée et la composition (0/4 consignes tenues, 15 répétitions), et l'article dit lui-même que
  la boucle **n'ajoute pas de faits** : elle ne peut pas porter ce qui manque.
- **Benchmarks et vitesse** : aucun recouvrement (codage agentique/vision contre bpb, chrF,
  exactitude, citation). Les chiffres sont auto-déclarés, les harnais varient (le post l'admet), la
  vitesse est un **plafond théorique** en BF16, et l'« intelligence par watt » (0,703 sur DGX Spark)
  est un test tiers, à **précisions différentes** entre modèles.
- **Monitorabilité** : la CoT n'est pas la trace de Drave. Le natif ne verbalise pas (N4 : 24/24 vus,
  **0/4 tenus**) et la fidélité du lecteur se mesure par **citation/restitution** (règle 6 : la
  fluidité n'est pas la fidélité), pas par un moniteur de CoT. Les nuls de l'article sont faibles
  (plancher de contrôlabilité, n = 184, sélection, proxy de lisibilité) : « pas de réduction
  significative » à une échelle n'est **pas** un feu vert. Ce qui transfère est une **exigence** :
  si une passe existe, l'événement doit porter `passe`, et le rejeu doit reproduire l'affectation —
  sinon le `diff` ne peut pas dire où la boucle a décidé.
- **Interprétabilité et ouverture** : le post annonce un accès (NDIF, Goodfire), pas un résultat ;
  l'axe mécaniste de Drave est le **bus et le diff par couche**. Poids ouverts ≠ entraînement ouvert.
- **Trois lectures à ne pas faire** : (i) « l'élagage accélère » → à 8 actifs constants, il réduit
  l'empreinte, pas les lectures ; (ii) « 4 bits natif » → aucune ablation BF16 dans le post, et le
  mix 4/8 bits par profondeur est cohérent avec le « 8 bits tardif gratuit (+0,03 %) » de Drave, pas
  une preuve que 4 bits est gratuit ; (iii) « pas de tendance au sabotage » → 1,0 → 5,0 % de stealth
  du pas 1 au pas 5, et un RL fait à **3** passes seulement.

## 4. Recommandation — trois expériences, dans cet ordre

### 4.1 Comptabilité et trace des passes — **A2.6, A4** (le moins cher, et il conditionne le reste)

- **Mesure** : Go de poids lus par jeton et ms/jeton, **avec** et **sans** boucle ; deux nombres,
  `actifs/passe` et `lus/jeton`. **Contrôle** : boucle sur la **dernière** moitié (même coût, autre
  position) et **zéro expert** (plancher) — le milieu et la fin **coûtent pareil**.
- **Fichier/commande** : `--boucle` dans [`tools/analyse_octets_par_jeton.py`](../tools/analyse_octets_par_jeton.py) ; `passe`/`boucles` dans la trace A2.6 et le DRVM ; `python3 tools/analyse_octets_par_jeton.py <30B> --boucle 12:36:3`. **Coût** : 1 s + ≈ 20 lignes. **Falsification** : si deux nombres ne suffisent pas, la boucle n'est pas une notion du moteur.

### 4.2 Boucle du milieu + porte à zéro — **N, B13** (le cœur du transfert)

- **Mesure** : contenu à t = 1/2/4 (`iterer_bloc.py`) et bpb à t = 1/3 (`bpb_natif.py`) ; critère
  **t = 1 ≈ 82,9** *et* **t = 4 ≤ 82,9**. **Contrôle** : dernier bloc bouclé (même coût), porte
  **fixée à 1**, et les deux bras existants (82,9 / 88,4).
- **Fichier/commande** : `--boucle-milieu 2:4 --porte-message 0` dans [`tools/entrainer_moteur.py`](../tools/entrainer_moteur.py) (l. 749) ; `python3 tools/entrainer_moteur.py --couches 6 --dim 192 --experts 8 --partage --recurrence-max 3 --pas 2000 --sortie /tmp/e1.pt` puis `python3 tools/iterer_bloc.py --partage /tmp/e1.pt --iterations 1,2,4`. **Coût** : ≈ 8 min GPU pour 4 bras. **Falsification** : la pénalité de t = 1 reste → la falaise est le partage.

### 4.3 Transitif natif 1 vs 3 passes — **B13, N** (l'arbitre de qualité)

- **Mesure** : exactitude par longueur de chaîne 2–6, à 1 et 3 passes médianes. **Contrôle** :
  chaînes **vues** (le banc marche-t-il ?), **cycles** (s'abstenir), **paires indépendantes**
  (arbitraire) ; le contrôle décisif est le bras **mémorisé**.
- **Fichier/commande** : `python3 tools/corpus_raisonnement.py --exemples 300 --sortie /tmp/transitif.json`, conversion en texte, puis `tools/entrainer_moteur.py --corpus …` ; `tools/evaluer_transitif.py` (à ajouter, ≈ 60 lignes). **Coût** : ≈ 6 min GPU. **Falsification** : mémorisé à 0 → banc invalide ; mémorisé haut et courbe 4–6 inchangée → la boucle n'achète rien à 34 M.

**En second rideau** : prune + guérir (2.4, **A6/N2**) et QAT 4 bits dès l'init (2.3, **A5/N**), qui
réutilisent le trainer sans le 30B ; la sortie précoce (2.6) attend un modèle bouclé. **Cette note ne
touche ni `en-cours`, ni `roadmap`, ni `AGENTS` (règle 10) et ne commit pas** ; 4.2 et 4.3 demandent
un flag (≈ 40 lignes) et un évaluateur (≈ 60 lignes).

## 5. Sources

- **L'article** : [Introducing Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/), Thinking Machines Lab, 20/11/2026 ; poids [Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) et [TML-d24-varloop-research](https://huggingface.co/thinkingmachines/TML-d24-varloop-research) ; [model card](https://thinkingmachines.ai/model-card/inkling-2-mini/).
- **Docs lues** : [`AGENTS.md`](../AGENTS.md) · [`docs/theorie/vision.md`](../docs/theorie/vision.md) · [`docs/pilotage/roadmap.md`](../docs/pilotage/roadmap.md) · [`docs/methode/ressources.md`](../docs/methode/ressources.md) · [`docs/theorie/modele-natif.md`](../docs/theorie/modele-natif.md) · [`docs/pilotage/en-cours.md`](../docs/pilotage/en-cours.md) (lecture seule).
- **Fiches** : [`rapport-modele-drave.md`](rapport-modele-drave.md) (§ 16–18) · [`rapport-cycle-entraine.md`](rapport-cycle-entraine.md) · [`rapport-c2-recurrence.md`](rapport-c2-recurrence.md) · [`rapport-pensee-sans-verbaliser.md`](rapport-pensee-sans-verbaliser.md) (mesures 80–81) · [`rapport-listes-huffman.md`](rapport-listes-huffman.md) · [`rapport-drvm-listes.md`](rapport-drvm-listes.md) · [`rapport-natif-listes-12m.md`](rapport-natif-listes-12m.md) · [`rapport-a2.6-branchement.md`](rapport-a2.6-branchement.md) · [`rapport-agent-local-qwen3.md`](rapport-agent-local-qwen3.md) · [`rapport-harnais.md`](rapport-harnais.md) · [`rapport-bilan-natif.md`](rapport-bilan-natif.md) · [`fiche-modele-natif.md`](fiche-modele-natif.md) · [`rapport-decoupage-v41.md`](rapport-decoupage-v41.md).
- **Outils** : [`tools/entrainer_moteur.py`](../tools/entrainer_moteur.py) · [`tools/iterer_bloc.py`](../tools/iterer_bloc.py) · [`tools/corpus_raisonnement.py`](../tools/corpus_raisonnement.py) · [`tools/analyse_octets_par_jeton.py`](../tools/analyse_octets_par_jeton.py) · [`tools/bpb_natif.py`](../tools/bpb_natif.py).
