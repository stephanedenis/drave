# Le banc du palier 1 — 50 octets sur trois prompts

> **Ligne de roadmap** : N2 (le natif) · **Date** : 2026-12-01 · **Verdict** : ⚠️ **le critère
> n'est pas atteint au sens strict, il est approché.** Le 73 M du palier 1
> (`work/n2ac/mix1024-100m-palier1.drvm`, PPL val 3,0209) écrit du **français local** sur les
> trois prompts ; 2 des 3 sorties **greedy bouclent** avant 50 octets et les 3 échantillonnées
> contiennent une faute (mot inventé, sémantique). Le 34 M de référence
> (`work/n2ac/mix1024-60k.drvm`, PPL val 2,4038) produit du **bruit numérique** sur les 3 : le
> palier 1 le bat nettement, malgré une PPL **pire** — mots pleins V14 sur la génération
> **0,715 / 0,539** contre **0,188 / 0,067**, et **0,000** pour les deux contrôles. La clause
> « répétition ≤ 3 » est satisfaite par **les deux** modèles (max 2) : à 50 octets, elle ne sépare
> pas le français du bruit.

## 1. Ce que les restes de session contenaient — et ne contenaient pas

Les fichiers non committés `reports/banc-generation-q11…q28.json` et
`reports/banc-grammaticalite-q11…q28.json` (32 fichiers, 26–27/11) sont des **checkpoints d'une
autre série** :

| fait | valeur |
|---|---|
| modèle | `work/nuit-26-11/q11…q28.pt` — **141 935 400 paramètres** (pas le 73 M du palier 1) |
| recette | 8 tranches chaînées de 10 000 pas depuis `p111` (q1) et `p211` (q2), lr 1e-4 |
| corpus | `data/corpus_wiki_fr_palier1/train.txt` (3,69 Go) ; val `data/wiki_mix/propre/val.txt` |
| PPL val | 2,896 (q11) → 2,791 (q18) ; 2,862 (q21) → **2,760** (q28) |
| dispositif | **20 prompts, 128 octets**, 3 réglages (greedy, top-40/0,8, top-20/0,5), n = 128 |

Agrégat des 16 checkpoints (moyennes) :

| réglage | mots valides (50 k) | répétition (trigrammes) | distinct-2 |
|---|---:|---:|---:|
| greedy | 0,947 | **10,2** (7–16) | 0,568 |
| top-40 / 0,8 | 0,889 | **1,62** (1–2) | — |
| top-20 / 0,5 | 0,913 | **4,75** (3–15) | — |

Grammaticalité (16 fichiers) : greedy GV **2,18**, sans verbe **0,287**, ciment **0,61** ;
top-40/0,8 GV **3,08**. Le contrôle aléatoire de ces fichiers garde GV 2,3–4,0 — le ciment
récompense les textes longs et réguliers, il ne mesure pas la qualité seule (déjà noté dans
[`rapport-r1-13000-pas.md`](rapport-r1-13000-pas.md)).

**Conclusion sur les restes** : ils ne contiennent **pas** le banc du palier 1 (73 M) ni les trois
prompts du critère ni 50 octets. Ils mesurent un **142 M postérieur** (nuit du 26–11) à 128 octets.
Ils sont agrégés ici pour le contexte, pas réutilisés comme résultat du palier 1. Le banc du 73 M
est refait.

## 2. Le dispositif

| | palier 1 | référence 34 M |
|---|---|---|
| DRVM | `work/n2ac/mix1024-100m-palier1.drvm` | `work/n2ac/mix1024-60k.drvm` |
| paramètres (manifeste) | **73 366 568** | **34 301 224** |
| corpus d'entraînement | `data/corpus_wiki_fr_palier1/train.txt`, 3 691 727 067 o, épinglé `fae5bb73…` | `data/wiki_mix/propre/train.txt`, 1 017 487 092 o |
| PPL val (sidecar) | **3,0209** (65 536 jetons, fin du train) | **2,4038** (65 536 jetons, fin du train) |
| fenêtre du manifeste | **256** (le sidecar dit `seq` 1 024) | **1 024** |
| moteur | `tools/drvm_infere.py` (numpy seul, sans torch) | idem |
| prompts | « La France est », « Le chat », « Dans la ville » | idem |
| octets générés | **50** par prompt | idem |
| décodages | **greedy** (celui de l'outil) + **top-40 / T = 0,5** (ajouté ici, graine 1234) | idem |
| lexiques | V14 (22 882 mots pleins) et 50 000 formes du corpus | idem |
| contrôles | poids au hasard (même architecture, graine 1234) ; unigramme d'octets du corpus ; rejeu d'un banc torch enregistré | — |

Le banc complet a tourné deux fois pour la référence (deux processus) : les deux runs donnent des
sorties **identiques au bit** (greedy déterministe, échantillonnage à graine fixe) — la
reproductibilité est acquise, pas supposée.

**Temps** : 103–129 s par sortie de 50 octets pour le 73 M, 47–56 s pour le 34 M, soit
**0,4 octet/s** environ pour le 73 M. Le moteur numpy **n'a pas de cache KV** et refait la passe
avant sur tout le contexte à chaque octet : ces durées ne sont pas un débit de production.

## 3. Les sorties (verbatim)

> **Lecture des tableaux** : les sorties du **34 M** sont montrées **avec le dernier mot du
> prompt** (« est » + « a dome… ») ; celles du **palier 1** sans le prompt (les 50 octets générés).
> Le JSON stocke les 50 octets générés pour les deux.

### Palier 1, greedy

| prompt | 50 octets générés |
|---|---|
| La France est | ` un film de Jean Bertrand et de Jean Bertrand et d` |
| Le chat | `te de la commune de Berlin est un chanteur de la c` |
| Dans la ville | ` de Paris et de la commune de Paris et de la commu` |

### Palier 1, top-40 / T = 0,5

| prompt | 50 octets générés |
|---|---|
| La France est | ` créée en 1938 par le portrait de l'architecte C` |
| Le chat | `ine de l'année 1969 est élu à l'année 1960 et ` |
| Dans la ville | `, comme précisément à Marseille Pays et réalis` |

### Référence 34 M

| prompt | greedy | top-40 / 0,5 |
|---|---|---|
| La France est | ` esta dome e don d 2 da 20 20 201 201 201 20 20 la 201` | ` esti que dé a Fin pr B fa 2  1 adere Elesest é e e ` |
| Le chat | `tin de en 1 1 de a 1 la da 1 1 1  1 19 1 1 19 1 19 ` | `oit d  done ma a e 201 a Fre e 201 himen 102 1 20 ` |
| Dans la ville | `nes d de des d d de del de dest de 1  le dest ecel` | `la da 1 A desie la bud. dra dailetarie dat ba ena ` |

## 4. Les mesures

| modèle / décodage | V14 gén. | V14 texte | 50 k gén. | rép. trigrammes | plus long segment | UTF-8 strict | octets invalides | GV | sans verbe |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **palier 1, greedy** | **0,715** | 0,691 | 0,851 | 2 | **24 o** | 3/3 | 0 | 1,33 | 1/3 |
| **palier 1, top-40/0,5** | **0,539** | 0,546 | 0,905 | 1 | 13 o | 3/3 | 0 | 1,33 | 0/3 |
| référence 34 M, greedy | 0,188 | 0,202 | **0,912** | 2 | 8 o | 3/3 | 0 | 1,00 | 1/3 |
| référence 34 M, top-40/0,5 | 0,067 | 0,101 | 0,700 | 1 | 7 o | 3/3 | 0 | 1,67 | 0/3 |
| poids au hasard | **0,000** | 0,278\* | 0,000 | 1 | 17 o\*\* | 0/3 | 112 | 0,33 | 2/3 |
| unigramme d'octets | **0,000** | 0,074\* | 0,358 | 1 | 3 o | 0/3 | 14 | 3,33\*\* | 0/3 |

\* Le « texte » inclut le prompt : « La France » y contribue pour un mot V14 sur trois, d'où 0,278
pour un modèle qui ne produit **aucun** mot. La colonne « gén. » ne mesure que les 50 octets
produits.
\*\* Le segment répété du contrôle aléatoire est une suite d'**octets invalides**, pas une boucle de
mots. Le GV 3,33 de l'unigramme est un artefact de l'analyseur sur des lettres au hasard.

- **La validité qui sépare est le V14, et seulement sur la génération.** Le lexique V14 est un
  lexique de **mots pleins** : il ne contient ni « la », ni « de », ni « est », ni les nombres.
  Son taux absolu n'est donc pas « la part de français » (un texte français normal plafonne vers
  0,7) ; il vaut comme **comparaison** : **0,715 / 0,539** contre **0,188 / 0,067**, et **0,000**
  pour les deux contrôles.
- **Le 50 k du corpus s'inverse** : le bruit du 34 M obtient **0,912** de « mots valides » contre
  **0,851** pour le palier 1, parce que le lexique contient les nombres et les fragments qu'il
  émet (« 201 », « da », « esta »). La métrique historique du banc **récompense le bruit** ; elle
  ne doit plus être lue seule.
- **La répétition trigramme ne sépare rien non plus** : ≤ 2 partout. À 50 octets, « répétition
  ≤ 3 » est satisfait par un modèle qui boucle deux fois **et** par un modèle qui produit du
  bruit sans jamais se répéter. Le plus long segment répété est plus parlant : **20 et 24 octets**
  pour le palier 1 en greedy (deux boucles), 8 au plus pour le 34 M.
- **UTF-8** : 3/3 strict pour les deux modèles et les deux décodages, **0 octet invalide** ; 0/3
  et **112 / 14 octets invalides** pour les contrôles poids-au-hasard et unigramme. Le 34 M dérive
  en **chiffres ASCII**, pas en octets invalides : l'UTF-8 discrimine le bruit d'octets, pas la
  dérive en mots.
- **Grammaticalité** : GV 1,33 (palier 1) contre 1,0–1,67 (34 M) ; le « sans verbe » ne sépare pas
  (1/3 contre 1/3 en greedy). Surtout, l'**unigramme d'octets** obtient GV **3,33** — soit mieux
  que les deux modèles : l'analyseur récompense les suites de lettres et d'espaces, pas la
  phrase. Il ne peut pas être le juge unique (même réserve que dans
  [`rapport-r1-13000-pas.md`](rapport-r1-13000-pas.md)).

**Jugement de cohérence (manuel, texte par texte)** :

- *palier 1, greedy* — (1) phrase correcte jusqu'à « Bertrand », puis boucle de 20
  octets ; (2) accord fautif « Le chatte », puis phrase syntaxiquement française mais
  sémantiquement incohérente (« la commune de Berlin est un chanteur »), tronquée ; (3) GN
  français, boucle de 24 octets, aucun verbe. **0/3 au sens strict.**
- *palier 1, top-40* — (1) phrase complète, syntaxe correcte, sémantique étrange (« créée par le
  portrait »), pas de boucle ; (2) mot inventé « chatine », syntaxe française, sémantique
  incohérente ; (3) début français, « Marseille Pays » et « réalis » tronqué, pas de boucle.
  **0/3 au sens strict, 3/3 si l'on ne juge que la syntaxe locale.**
- *34 M* — 0/3 : mots-outils et nombres, aucun mot plein, aucune phrase.

## 5. Les contrôles

- **Le moteur est fidèle (contrôle fort).** Le même DRVM du 34 M, rejoué en numpy avec le prompt
  « La France est un pays » sur 64 octets, rend **exactement** le texte torch enregistré le 18/11
  dans `reports/banc-generation-34m-64o.json` : 64/64 octets identiques. Le banc numpy mesure
  donc bien le modèle entraîné, pas un moteur approximatif.
- **Poids au hasard, même architecture** (73 M, graine 1234) : 0/3 UTF-8 strict, **112 octets
  invalides** sur 150, V14 génération **0,000**, 50 k génération **0,000**, GV 0,33. Le banc
  détecte bien un modèle qui n'a rien appris.
- **Unigramme d'octets du corpus** (aucune structure) : 0/3 UTF-8 strict, **14 octets invalides**,
  V14 génération **0,000**, 50 k génération **0,358** (des lettres au hasard rencontrent des
  fragments du lexique), GV **3,33** — un artefact de l'analyseur. Ce contrôle est le plus utile :
  il montre que le 50 k et le GV, seuls, **classeraient du bruit au-dessus du palier 1**.
  *Note de méthode : le premier run de ce contrôle avait un bug (`bytes()` sur un `ndarray`
  int64 : huit octets par tirage, des NUL) ; il a été refait avec `.astype(np.uint8).tobytes()`.
  Le JSON ne contient que la version corrigée.*
- **Le 34 M est le contrôle d'échelle** : même architecture (384 de large au lieu de 640), 2×
  moins de paramètres, 1 Go au lieu de 3,69 Go, une PPL **meilleure** (2,40 contre 3,02) — et il
  produit du bruit. La PPL ne prédit pas la génération (les val diffèrent, la comparaison de PPL
  n'est déjà pas permise).
- **La reproductibilité** : deux runs indépendants de la référence (deux processus) donnent des
  sorties identiques.

## 6. Ce qui pourrait rendre ce résultat faux

1. **Trois prompts × 50 octets = 150 octets par bras** : c'est un échantillon minuscule. Les
   boucles du palier 1 peuvent être un accident de ces trois prompts ; le classement
   palier 1 / 34 M est net, le détail des taux ne l'est pas.
2. **La parité numpy ↔ torch n'est prouvée que sur le 34 M** (64 octets). `torch` est absent de
   l'environnement (`ModuleNotFoundError: No module named 'torch'`), donc le 73 M n'a pas été
   rejoué contre torch. Le DRVM contient les mêmes tenseurs et le code est le même, mais un bug
   propre au 73 M (forme, configuration) n'est pas exclu.
3. **Le lexique V14 n'est pas un dictionnaire général** : il ignore les mots-outils de 1–2
   lettres et beaucoup de formes fléchies (« chatte », « commune »). Le taux V14 sous-estime donc
   le français réel ; il ne vaut que pour comparer les bras.
4. **Le 50 k du corpus est contaminé** par les nombres et les fragments du wiki : il gonfle le
   34 M à 0,85 de « mots valides » alors que son texte est du bruit. La métrique historique du
   banc (`mots_valides`) ne doit plus être lue seule.
5. **Le greedy est un régime connu pour boucler** (voir [`rapport-decodage-r1.md`](rapport-decodage-r1.md)) :
   `tools/drvm_infere.py` n'implémente que lui. L'échantillonnage top-40/0,5 a été ajouté ici
   (une graine, 1 234) ; il n'est pas dans l'outil.
6. **La fenêtre du DRVM du palier 1 est 256 octets**, pas 1 024 : le sidecar dit `seq: 1024` mais
   le manifeste dit `window: 256`. À 50 octets, la fenêtre n'est pas sollicitée ; la ligne
   « fenêtre 1 024 » de la fiche du checkpoint est fausse pour ce DRVM.
7. **Le run palier 1 n'a peut-être pas vu le corpus en entier** : le sidecar (30 000 pas × lot 8 ×
   1 024) donne 245,8 M jetons, soit **0,067 époque** des 3,69 Go ; le rapport du 22/11 annonce
   « 27 jetons/paramètre », ce qui suppose un lot effectif de 64 (8×). Les deux ne se réconcilient
   pas sans le script d'entraînement. Le bench ne tranche pas, mais la lecture « la donnée paie »
   en dépend.
8. **La PPL 3,0209 est mesurée sur 65 536 jetons de la fin du train**, pas sur un val tenu à part
   — même réserve que pour la référence (voir
   [`rapport-natif-val-deux-decoupages.md`](rapport-natif-val-deux-decoupages.md)).

## 7. Ce que ça change, et la suite

- **Le critère, tel qu'écrit, ne mesure pas ce qu'on croit.** À 50 octets, « répétition ≤ 3 » est
  satisfait par un modèle qui boucle deux fois et par un modèle qui produit du bruit sans se
  répéter. Il faut **nommer le décodage** (le greedy boucle), **la longueur** (50 octets ne
  contient qu'un cycle) et **le juge** (la cohérence n'est pas la répétition).
- **Le palier 1 est proche, pas franchi.** Il produit des phrases françaises locales là où le
  34 M produit du bruit ; son mode d'échec est net : la **boucle** en greedy, le **mot inventé**
  et la **troncature** en échantillonnage. C'est un modèle qui a appris la langue, pas encore le
  propos.
- **Suite proposée** : (a) refaire le banc à 3 × 200 octets, avec un détecteur de boucle
  (segment ≥ 12 octets répété) et le juge de grammaticalité ; (b) rétablir torch pour vérifier la
  parité du 73 M ; (c) réécrire le critère du palier 1 **avant** de conclure (décodage, longueur,
  juge) ; (d) le 142 M (q28) est le candidat suivant : son banc 128 octets donne greedy 0,935 /
  rép 11 et top-40 0,875 / rép 2 — le même compromis boucle/diversité, à rejouer sur 3 prompts.

## 8. Fichiers et commandes

Fichiers écrits : `reports/palier1-banc.json`, ce rapport, et sous `work/palier1-banc/` :
`banc.py` (le banc), `merge.py` (la fusion), `rejeu.py` (le contrôle de parité),
`parite.py` (échoue : torch absent), `fix_unigramme.py` (la correction du contrôle),
`mesures.json`, `mesures-reference.json`.

```bash
# le banc complet (73 M + 34 M + contrôles)
python3 work/palier1-banc/banc.py --modeles palier1_73m,reference_34m --controles \
    --sortie work/palier1-banc/mesures.json

# la référence seule, en parallèle (reproductibilité)
python3 work/palier1-banc/banc.py --modeles reference_34m \
    --sortie work/palier1-banc/mesures-reference.json

# le contrôle de parité (rejeu du banc torch du 18/11, 34 M, 64 octets)
python3 work/palier1-banc/rejeu.py

# la fusion et le JSON final
python3 work/palier1-banc/merge.py

# l'outil seul, pour une sortie ponctuelle
python3 tools/drvm_infere.py --drvm work/n2ac/mix1024-100m-palier1.drvm \
    --prompt "La France est" --n 50
```

## Voir aussi

- [le plan natif](../docs/pilotage/natif-plan.md) · [le banc de génération](../tools/banc_generation.py) ·
  [le banc de grammaticalité](../tools/banc_grammaticalite.py) ·
  [le rapport du 100 M sur le palier 1](rapport-100m-palier1.md) ·
  [le décodage r1](rapport-decodage-r1.md) · [les restes de la nuit 26-11](banc-generation-q28.json)
