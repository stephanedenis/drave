# N2 — la porte propre outillée : 2,7856 reproduit, `tools/porte-n2.sh` verte en non-régression, seuil 2,5 manqué de 0,2856

> **Ligne de roadmap** : N2 (la porte de perplexité) · **Date** : 2026-12-01 · **Verdict** : le
> chiffre publié **2,7856** (PPL RoPE à 1 024 octets sur `data/corpus_propre`) est **reproduit à
> l'identique** (2,7856 deux fois, test **2,8566**, contrôle permuté **1 636,11**), et il tient
> maintenant dans une porte : **`tools/porte-n2.sh`**, 27 s de GPU, code **0** en non-régression
> (≤ 2,80), code **1** en mode chantier (seuil 2,5). Le seuil scientifique **n'est pas atteint** :
> il manque **0,2856** en validation et **0,3566** en test. Le **palier 1** (`mix1024-100m-palier1.pt`,
> 73,4 M, positions absolues, corpus wiki de 3,7 Go) donne **13,4683** au mètre absolu et
> **34,4472** au mètre RoPE sur le corpus propre : **aucun** de ces chiffres n'est comparable à
> son **3,02** (autre corpus, autre architecture) ni au seuil **2,5**.

## La question

`reports/rapport-etat-n2.md` laisse trois choses à faire : retrouver et **reproduire** le
checkpoint qui donne 2,7856, **écrire** la porte qui n'existait pas, et **mesurer** le palier 1
sans confondre son 3,02 avec la porte. La mission est exécutée ici, GPU libre, `HEAD = a772da6a6`,
sans réentraînement et sans commit.

## 1. Le checkpoint de la porte est `propre512-8k.pt`, pas un `mix1024-*`

Le brief de la mission annonçait « les 34 M `mix1024-*` » ; la mesure le corrige. Les trois
checkpoints de 34 301 224 paramètres mesurés ici à 1 024 octets sur `data/corpus_propre`, même
mètre, même corpus :

| checkpoint | params | positions | corpus d'entraînement | PPL val 1 024 | verdict |
|---|---:|---|---|---:|---|
| **`propre512-8k.pt`** | **34 301 224** | **rope** | `data/corpus_propre/train.txt` (3,24 Mo) | **2,7856** | **le checkpoint de la porte** |
| `mix1024-30k.pt` | 34 301 224 | rope | `data/wiki_mix/propre/train.txt` (1,02 Go) | 4,6855 | autre corpus |
| `mix1024-60k.pt` | 34 301 224 | rope | `data/wiki_mix/propre/train.txt` | 4,5406 | autre corpus |

Les `mix1024-*` sont bien des 34 M RoPE, mais entraînés sur le **corpus wiki mélangé d'un
gigaoctet** ; ils ne donnent pas 2,7856 sur le corpus propre. Leur `ppl_val` de sidecar
(2,4828 / 2,4038 pour 30 k / 60 k) est mesuré sur **leur** validation wiki, à `seq 1024` — ce
n'est pas la PPL de la porte, et les confondre est exactement l'erreur que la fiche d'état
signalait déjà.

L'identité du checkpoint de la porte, épinglée dans la porte :

| champ | valeur |
|---|---|
| fichier | `work/n2ac/propre512-8k.pt` |
| octets | 137 248 474 |
| sha256 | `37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc` |
| paramètres | 34 301 224 (`d_model` 384, 6 blocs, 4 têtes, `window` 512) |
| positions | `rope` (aucune table apprise utilisée) |
| recette | 8 000 pas × 8 × 512, lr 3e-4, graine 1, init `work/n2j/base-wiki-45m.pt` |
| sidecar `ppl_val` | 3,3639 — **autre protocole** (32 768 jetons, `seq` 512) ; ce n'est pas 2,7856 |

## 2. Reproduction et contrôles négatifs

Commande du mètre, rejouée telle quelle :

```bash
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python work/n2ac/eval_longueurs.py \
  work/n2ac/propre512-8k.pt --longueurs 1024 --rope --val data/corpus_propre
```

| mesure | valeur | protocole |
|---|---:|---|
| val, exécution 1 | **2,7856** | 8 lots × 16 fenêtres, canal fourni |
| val, exécution 2 | **2,7856** | identique, processus séparé → **déterminisme** |
| test (split `test.txt` → `val.txt`) | **2,8566** | même mètre, même taille (180 224 o) |
| permuté, graine 0, **même canal** | **1 636,1104** | contrôle négatif : la PPL monte de ×587 |
| publié, permuté (protocole non documenté) | 1 692,3919 | **non reproduit à l'identique** — autre permutation |

Le contrôle permuté **n'est pas fourni par le mètre** : `eval_longueurs.py` ne sait pas permuter
son entrée. Je l'ai construit dans la porte (permutation uniforme des octets de `val.txt`, graine
fixe 0, `val.canal` inchangé, histogramme vérifié identique). Il ne reproduit donc pas 1 692,39 —
dont le protocole n'est écrit nulle part — mais il établit la même chose : **le mètre est sensible
à l'ordre** (1 636 contre 2,79). Le chiffre de la porte est épinglé à `> 100`, pas à 1 692.

Coût mesuré : 6,7 s + 6,7 s + 6,6 s + 6,7 s de mètre, **26,8–27,4 s** pour la porte complète
(chargement du modèle compris, 4 processus).

## 3. `tools/porte-n2.sh` — ce qu'elle vérifie, et ses deux seuils

```bash
tools/porte-n2.sh                                  # non-régression (vert attendu, 27 s)
tools/porte-n2.sh --mode chantier                  # applique le seuil 2,5 (rouge aujourd'hui)
tools/porte-n2.sh --json reports/porte-n2.json     # + le JSON complet
tools/porte-n2.sh work/n2ac/mix1024-100m-palier1.pt --mode mesure --json work/porte-n2/palier1-mesure.json
tools/porte-n2.sh --help
```

| # | contrôle | aujourd'hui | échec |
|---|---|---|---|
| 1 | identité du checkpoint : sha256 épinglé, octets, sidecar (params, window, positions, corpus) | conforme | code 1, « hors référence » |
| 2 | identité du corpus : sha256 de `val.txt`/`test.txt` = constantes du manifeste | conforme | code 2 (la mesure n'est pas établie) |
| 3 | PPL val 1 024, **deux fois** | 2,7856 = 2,7856 | code 1 (non-déterminisme) |
| 4 | contrôle permuté (graine 0, même canal) | 1 636,11 > 100 | code 1 (le mètre ne mesure plus l'ordre) |
| 5 | cohérence avec le chiffre publié, tolérance ±0,01 | écart 0,0000 | code 1 (le mètre a bougé) |
| 6 | test 1 024, informatif ; alerte si test ≤ val | 2,8566 | avertissement seul |

**Les deux seuils, et pourquoi deux.** `PPL_val ≤ 2,80` est le **défaut vert** : une valeur
au-delà est une régression du checkpoint ou de l'instrument, pas un progrès de N2. `PPL_val < 2,5`
est le **seuil scientifique** : il est **imprimé à chaque exécution** mais **appliqué seulement**
en `--mode chantier`, pour qu'une rouge par conception n'ajoute pas une rouge permanente à la
passe complète. Le statut absolu est donc toujours dit : `2,7856 < 2,50 — non atteint, manque
0,2856 (statut absolu, non appliqué ici)`.

**Codes de sortie** — `0` porte tenue, `1` contrôle ou seuil rouge, `2` mesure non établie
(fichier absent, corpus modifié, mètre en échec). Jamais `0` quand rien n'a été mesuré.

**Tests de la porte** (exécutés, codes observés) :

| scénario | commande | code | ce qui est imprimé |
|---|---|---:|---|
| nominal | `tools/porte-n2.sh` | **0** | 2,7856 ; non-régression tenue (marge 0,0144) ; manque 0,2856 |
| chantier | `--mode chantier` | **1** | « porte chantier non atteinte : 2,7856 ≥ 2,50 (manque 0,2856) » |
| palier 1, sans seuil | `mix1024-100m-palier1.pt --mode mesure` | **0** | 34,4472 ; seuils non appliqués ; avertissement d'architecture |
| hors référence, en verdict | `mix1024-30k.pt --sans-controle` | **1** | « hors référence » + « régression : 4,6855 > 2,80 » |
| artefact absent | `inexistant.pt` | **2** | « checkpoint absent » |
| longueur non calibrée | `--longueur 512` | **2** | « seuils calibrés à 1 024 » |
| auto-test du contrôle | `N2_PERMUTATION=identite tools/porte-n2.sh` | **1** | « la validation permutée donne 2,7856 (≤ 100) : le mètre ne mesure plus l'ordre » |

**Intégration.** La porte est prise par le glob de `tools/toutes-les-portes.sh` :
`PORTES=n2 DELAI=300 bash tools/toutes-les-portes.sh` → **1 verte, 0 rouge, 28 s**, registre
`work/porte-n2/passe/registre.txt`. Elle ajoute donc **une verte** à la passe complète.
Elle **n'est pas** déclarée dans `docs/pilotage/references-non-regression.md` (hors périmètre de
cette mission : je n'écris pas dans `docs/`).

## 4. Le palier 1, mesuré sans être comparé

`work/n2ac/mix1024-100m-palier1.pt` n'est ni 34 M ni RoPE : **73 366 568 paramètres**, positions
**absolues** (table `pos.weight`), `window` **256**, `seq` 1024, 30 000 pas sur
`data/corpus_wiki_fr_palier1/train.txt` (**3 691 727 067 octets**), `ppl_val` de sidecar
**3,0209** sur « fin du train » (65 536 jetons) — son corpus, son protocole.

Commandes (les deux architectures, même validation) :

```bash
# architecture d'entraînement : positions absolues, window 256
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python work/n2ac/eval_longueurs.py \
  work/n2ac/mix1024-100m-palier1.pt --longueurs 256,1024 --val data/corpus_propre
# le mètre de la porte (RoPE), inadapté à ce checkpoint
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python work/n2ac/eval_longueurs.py \
  work/n2ac/mix1024-100m-palier1.pt --longueurs 1024 --rope --val data/corpus_propre
```

Mesures sur `data/corpus_propre` à 1 024 octets, même validation :

| mètre | longueur | PPL | ce que c'est |
|---|---:|---:|---|
| absolu (`charge`, architecture d'entraînement, `window` 256) | 256 | 21,1246 | fidèle à l'architecture, **autre corpus** |
| absolu | 1 024 | **13,4683** | fidèle à l'architecture, **autre corpus** |
| RoPE (`--rope`, le mètre de la porte) | 1 024 | **34,4472** | **mètre inadapté** : q/k tournés sur un modèle entraîné sans RoPE |
| RoPE, test | 1 024 | 33,0432 | idem |
| RoPE, permuté (graine 0) | 1 024 | 194,9952 | contrôle du mètre, pas du modèle |

**Nommer la limite, et ne pas comparer.** Trois différences se cumulent : le **corpus**
d'entraînement (wiki français de 3,7 Go contre 3,24 Mo de prose propre), l'**architecture**
(absolue contre RoPE : le mètre `--rope` mesure mal le palier 1, d'où 34,45 au lieu de 13,47), et
le **protocole** (le 3,0209 du sidecar est une fin de train à `seq` 1024, pas une validation
disjointe à 1 024 octets). Aucun des chiffres de ce tableau n'est comparable au **3,02** ni au
seuil **2,5** : 13,47 dit « ce modèle transfère mal sur ce corpus », pas « N2 échoue de 11 ».
C'est précisément pour cela que la porte ne les imprime pas comme des seuils (`--mode mesure`,
`seuils_appliqués: false` dans le JSON).

## 5. Ce qui pourrait être faux

- **2,7856 est choisi sur la validation** parmi quatre longueurs (128/256/512/1 024) ; le test
  donne **2,8566**, donc le manque honnête est **0,3566**, pas 0,2856. La porte applique le
  seuil à la validation et **imprime** le test sans le seuiller.
- **La PPL n'est pas la lecture.** Un chiffre sous 2,5 ne prouverait pas la restitution (règle
  du miroir) ; la porte mesure une perplexité, rien de plus.
- **Le mètre échantillonne** : 128 fenêtres de 1 025 octets ≈ 131 ko des 180 ko de la validation
  (≈ 73 %), tirées par Van der Corput, jamais à cheval sur deux chunks. La porte mesure la
  **reproductibilité de cette estimation**, pas la PPL exhaustive du split ; un autre tirage
  donnerait un autre chiffre (non mesuré ici).
- **Une seule graine, un seul run** (8 000 pas, 26 min) : pas de barre d'erreur ; le 2,7856 est
  ponctuel.
- **Une seule machine, un seul torch** (2.11.0+cu130, Quadro RTX 5000) : la tolérance de 0,01
  sur le chiffre publié et la marge de 0,0144 sous 2,80 sont étroites ; un changement de carte,
  de cuDNN ou de version peut rougir la porte sans que le checkpoint ait bougé — c'est le prix
  d'un mètre déterministe épinglé.
- **La porte est locale à Hauru** : `work/` et `data/` sont gitignorés. Sur un clone neuf ou une
  autre machine elle sort **2** (artefact absent), donc **rouge non tolérée** dans la passe
  complète. Pour la rendre durable il faudrait promouvoir le mètre et le checkpoint (ou le
  sortir du glob) ; c'est une décision de la session principale, pas de cette mission.
- **L'architecture est lue dans le sidecar**, pas dans le `.pt` ; le sha256 épingle les poids,
  pas la config. Un checkpoint aux mêmes noms de tenseurs mais au câblage différent se
  chargerait en silence (`strict=False` dans `charge_rope`) — c'est exactement le mode de
  défaillance de `tools/eval_n2_propre.py` (8,02 au lieu de 2,79).
- **Le contrôle permuté a un seuil absolu** (> 100) calibré sur la référence : sur le palier 1,
  déjà à PPL 34, il ne monte qu'à 195 (×5,7) — il passe, mais la marge dépend du modèle.
- **Le sidecar de la porte donne `ppl_val = 3,3639`**, qui n'est pas 2,7856 : c'est un autre
  protocole (32 768 jetons, `seq` 512). Quiconque lit le sidecar comme « la PPL de la porte » se
  trompe ; le chiffre de la porte est celui du mètre à 1 024 octets.

## 6. Fichiers

- La porte : `tools/porte-n2.sh` (entrée, en-tête documenté, codes, artefacts) et
  `tools/porte_n2.py` (corps : sous-processus du mètre, permutation, contrôles, JSON). Je n'ai
  modifié aucun autre fichier ; les modifications déjà présentes dans l'arbre (journal,
  `reports/INDEX.md`, `tools/…`) ne sont pas de moi et n'ont pas été touchées.
- Le JSON de la dernière exécution : `reports/porte-n2.json` (généré par
  `tools/porte-n2.sh --json reports/porte-n2.json` ; contient verdict, mesures, contrôles,
  seuils, limites).
- Mesures brutes non suivies : `work/porte-n2/essai-nominal.json`, `work/porte-n2/essai-chantier.json`,
  `work/porte-n2/palier1-mesure.json`, `work/porte-n2/passe/` (journal de la passe filtrée).
- Contexte : [`rapport-etat-n2`](rapport-etat-n2.md), [`n2-porte-propre`](rapport-n2-porte-propre.md),
  [`n2-porte-propre.json`](n2-porte-propre.json), [`corpus-propre.json`](corpus-propre.json).
