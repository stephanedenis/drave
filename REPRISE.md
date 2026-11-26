# Reprise — démarrer une session de travail

> **Check-list, pas un état.** L'état vit dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; le plan
> dans [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; l'ancien index par module est archivé
> ([`docs/archive/etat-modules-2026-10-10.md`](docs/archive/etat-modules-2026-10-10.md)). Ce fichier ne dit que : quoi lire, quoi vérifier,
> quels pièges éviter, et où écrire. Le détail mesuré est dans [`reports/`](reports/) — **une fiche
> par expérience**. Version longue d'avant le 2026-10-10 :
> [`journal/2026-10-10/reprise-historique.md`](journal/2026-10-10/reprise-historique.md).

**Vous arrivez ?** Ce fichier est la **check-list d'une session**, pas une introduction. Le parcours
est [`docs/theorie/parcours.md`](docs/theorie/parcours.md) (profil 6) ; le produit
[`docs/produit/demarrage.md`](docs/produit/demarrage.md) ; le vocabulaire
[`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) § « Lire les identifiants ».

## 1. Les cinq premières minutes

```bash
date                                   # le fuseau réel (HNE en hiver, HAE en été) : on LIT l'horloge
git log --oneline -5                   # ce qui vient d'être fait
ls journal/ | tail -5                  # la journée en cours, par thème
```

Puis, dans l'ordre : [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) (l'état, **d'abord**) → **un**
document de tâche (`docs/methode/...`) → la fiche `reports/` du chantier. Le journal du jour ne se lit
que si l'on a besoin du **récit** ; la roadmap se lit par **résumé + section**.

### Le cycle DSH

1. **Goal unique par programme** — `max_goal_rounds` **1 000** (pas 20/50) ; on reprend avec `update_goal resume`.
2. **Lire** `en-cours` (« Session en cours » + « Ce qui reste »), puis **un** document de tâche.
3. **Déléguer** 2 à 4 sous-agents sur les actions indépendantes ; le principal garde l'état, la roadmap, les commits.
4. **Intégrer** : vérifier, mettre à jour `en-cours` (une ligne/résultat + prochaine action), la roadmap, committer.
5. **Si la limite tombe** : écrire `en-cours` + ce fichier, committer, puis `update_goal resume`.
6. **Goal en pause** : ouvrir la session qui le porte, demander « reprends le goal » ; l'agent fait `get_goal` puis `update_goal resume`. Si la pause vient de la limite, `edit max_goal_rounds=1000` avant.

Un sous-agent ne touche **jamais** `en-cours`, `roadmap` ou `AGENTS` ; il rend un **diff d'état** que le principal applique.

## 2. Ce qui doit être vert

| quoi | commande | attendu |
|---|---|---|
| tests | `cd drave-core && cargo test --release` | zéro échec ; le compte est dans la sortie |
| le calcul (non-régression) | `tools/porte-flux.sh` | cinq modes verts, ~2 min |
| toutes les portes | `tools/toutes-les-portes.sh` | toutes tournent ; les rouges sont **celles de `docs/pilotage/references-non-regression.md`** ; la passe dure **des heures** (≈5 h) |
| l'état | `python3 tools/verifie_en_cours.py` | ✅ état court, structuré et reprenable |
| le journal | `python3 tools/verifie_journal.py` | ✅ un dossier par jour, sessions ancrées |
| les repères chiffrés | [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md) | la dernière passe et les rouges tolérées |
| la revue | `python3 tools/revue_documentation.py` | ✅ tout passe |
| les budgets | `python3 tools/taille_documents.py` | ✅ tous les documents dans leur budget |

**APRÈS UN REDÉMARRAGE, `/tmp` EST VIDE — et c'est prévu.** Les portes **régénèrent elles-mêmes**
leurs prérequis (`tools/_corpus.sh` : le corpus d'identifiants, qui est `data/wikitext2_test.txt`
tokenisé par le modèle, **identique au bit près** ; `porte-reparti-moteur.sh` entraîne et exporte en
plus le modèle dont elle a besoin). **Plus aucune exception depuis le 12/10** — les deux cas qui dépendaient de `/tmp` sont réparés
**par leurs défauts**, pas par des variables qu'il faut penser à passer :

* `porte-topologie.sh` : prérequis **régénérés** (modèle dense à 24 couches, identifiants tokenisés
  dans `~/IA/scratch/prerequis/ids_qwen05_wt2.txt` si absents, limite bornée à 255 comme
  l'artefact de campagne) — porte **tenue** (30,4363 puis 42,5477, écarts **0,00e0**) ;
* `porte-greffe.sh`, `porte-indice.sh`, `porte-melange.sh` : la botte de foin est **versionnée**
  dans le dépôt (`tools/niah_4096_0.5.txt`, régénérable par `tools/construire-niah.py`). Elle
  vivait dans `/tmp/campagne24` **sans jamais avoir été versionnée** : sa disparition a rendu trois
  portes « code 2 » le 12/10, et c'est la leçon — **un fichier d'entrée de mesure qui n'est pas
  versionné rend la mesure non reproductible** (on ne peut plus distinguer « le moteur a changé » de
  « l'entrée a changé »).

Sur la botte de foin **régénérée**, `porte-greffe` est verte ; `porte-indice` et `porte-melange`
sont **rouges pour une raison de contenu** (l'indice extérieur tombe à 482 jetons de l'aiguille pour
un hasard à 370) — la porte documente elle-même que l'effet est **réel mais non robuste**.
Les fiches de `reports/` citent des chemins de `/tmp` dans leur section « protocole, pour rejouer » :
elles **donnent la commande d'entraînement**, donc tout se reconstruit — rien ne dépend d'un fichier
temporaire qui aurait disparu sans trace.

**Toute modification du chemin d'exécution se paie d'un `porte-flux.sh`** (cinq modes, deux
minutes) — sans quoi trois modes étaient restés cassés en silence.

## 3. Les pièges de l'environnement (chacun a coûté une erreur)

- **un nœud sert UNE connexion** : les bancs doivent le **relancer** entre deux essais (ne pas le
  faire a fait croire que tous les drapeaux étaient inertes) ;
- **`--flux` ne prend pas d'argument** (`--flux f32` reste dense, en silence) et **un drapeau
  inconnu est ignoré** : utiliser `--options-strict` pour qu'il refuse ;
- **`--limit` ne veut pas dire la même chose selon le chemin** : `--ppl` note les N **premiers**
  jetons, `--ppl-reparti` tronque aux N **derniers** — dans une porte, **compter** les jetons ;
- **une position ne se devine pas** : `--tokenize` et `--prompt` ne comptent pas les mêmes jetons
  (`--etat-fin` existe pour ça) ;
- **un nœud refuse une plage d'une seule couche** ;
- **`pkill -f "<nom>"` se tue lui-même** si le motif apparaît dans sa propre ligne de commande ;
- **ne pas éditer un script pendant qu'il tourne** : bash lit au fur et à mesure ;
- **pas d'accent dans un nom de variable bash** (les noms de fonction, oui) ;
- **sérialiser les gros lecteurs de disque** (deux lecteurs de 63 Go en parallèle : 8,6 Mo/s) ;
- **`sys.exit("message")` sort toujours en 1** — une porte « verte » rendait 1 ;
- **`..Default::default()` donne 0,0 à un f32** : un poids de greffe nul, en silence ;
- **un fichier `.ids` du dépôt ne dit pas avec quel tokenizer il a été fait** :
  `data/wikitext2_test.txt.ids` vient d'un **autre** tokenizer que Qwen2.5 — le modèle complet y
  rend **7 379** de perplexité au lieu de 16,6. Une mesure qui s'y appuie est absurde **sans que
  rien ne le signale** ⇒ tokeniser soi-même (`--tokenize --fichier TEXTE --sortie F`) ;
- **un GGUF ne dit pas dans son NOM d'où il vient** : `models/Qwen2.5-0.5B-Q8_0.gguf` est
  **l'Instruct**, pas le base — et le cache HF local `models--Qwen--Qwen2.5-0.5B` est le **base**.
  Preuve : les normes (stockées en **f32** dans le GGUF) sont **identiques au bit** à celles de
  l'Instruct et diffèrent de **1,5 à 2,5 %** de celles du base ; une différence f32 ne peut pas
  être de la quantification. Le métadata du GGUF le dit (`finetune = Instruct`), le nom du fichier
  non. Vérifier **avant** de comparer des états : la première sonde rendait cos 0,94 contre le
  mauvais modèle ([`reports/rapport-n4-dessin-b.md`](reports/rapport-n4-dessin-b.md) § 1) ;
- **un morceau de test se vérifie en COMPTANT** : `--train "$(seq 0 29 …)"` **contient** m20, donc
  `--test m20` n'était pas un test — la fuite valait **×8** sur la perplexité, et trois énoncés
  publiés en découlaient (`reports/rapport-c8-echelle.md`, rectification du 14/10). Le banc
  `tools/n4_dessin_b.py` le dit maintenant lui-même (`⚠ FUITE`) ;
- **un export F32 ne s'exécute pas** : `q8_view` ne connaît que Q8_0 (et Q4_0/Q4_K/Q6_K) — un GGUF
  dense écrit en F32 se charge puis **panique** à la première projection (« q8_view : type 0 non
  géré »). Le format d'échange est **Q8_0** ; les normes et les biais restent en f32
  (`tools/exporter_gguf_dense.py`) ;
- **la graine ne rend pas reproductible ce qui traverse les couches** : trois entraînements au
  MÊME protocole et à la MÊME graine donnent, pour l'adaptateur de sortie (états précalculés),
  exactement le même chiffre — et pour les bras LoRA, ÷1,32 · ÷1,46 · ÷1,43 sur m32 (cuBLAS choisit
  ses noyaux selon l'état de la mémoire). Un chiffre qui rétropropage se cite avec son **étendue
  entre exécutions**, jamais seul ;
- **un repère de CORPUS n'est pas un repère de morceau** : le « modèle complet 14,2342 » des fiches
  C8 est la moyenne géométrique des 33 morceaux ; sur m32 le modèle complet rend **7,42**. Diviser
  une perplexité **par morceau** par un chiffre de **corpus** double le rapport annoncé ;
- **`--etat-sortie PREFIXE` écrit `PREFIXE.<position>`** : c'est un **préfixe de fichier**, pas un
  dossier. Donner un dossier fait écrire `dossier.4`, `dossier.5`… et la relecture répond « aucun
  état lu » — la capture, elle, a bien eu lieu ;
- **un contrôle tautologique ne contrôle rien** : sous reparamétrisation, `module.weight` **est**
  déjà `signes · clamp(θ).exp()`, donc comparer les deux rend toujours 0. C'est ce faux contrôle
  qui a laissé **M8** ouvert deux jours — le vrai contrôle se fait **après** le retrait ;
- **`tie_word_embeddings` partage un TENSEUR, pas une formule** : `lm_head.weight` **est**
  `model.embed_tokens.weight`. Toute reparamétrisation de l'un **casse le partage** en silence
  (l'autre reste figé à sa valeur initiale, et l'écriture suivante écrase le mauvais). Exclure les
  poids **partagés** — `named_parameters(remove_duplicate=False)` les révèle ;
- **une mesure à un seul moment ne dit pas *où* ça casse** : recalculer la **même** grandeur à
  chaque étape (avant/après restauration/écriture/relecture) est ce qui a trouvé M8 ;
- **écrire dans un poids reparamétré n'écrit RIEN** : `mod.weight` est une valeur *calculée*, donc
  `mod.weight.mul_(...)` et `.copy_(...)` remplissent un temporaire — en silence. Trois sites du
  harnais faisaient ça (élagage, masque, ratio de signes) ; tout passe maintenant par
  `ecrire_poids`, qui écrit dans le **paramètre** et **vérifie** que le poids a bougé ;
- **un poids log-normal ne peut pas être NUL** (`|w| = e^θ ≥ e^−12 = 6,1e-6`) : un élagage ne
  l'annule qu'à la **quantification** de l'export. Le harnais **compte** ces poids et les annonce
  au lieu de laisser croire que l'élagage a fait zéro.

## 4. Les règles de méthode (le dépôt les applique à lui-même)

1. **un chiffre ne se vérifie pas par sa cohérence**, mais par comparaison à une valeur connue ;
2. **deux nombres égaux ne prouvent pas qu'ils mesurent la même chose** (18,5520 = 18,5520 était
   deux réglages inertes ; `0 ≡ 4` puits était un zéro **avalé** par un `if > 0`) ;
3. **une mesure d'inertie faite là où l'inertie est attendue ne dit rien** ;
4. **une porte rouge s'instruit jusqu'à sa cause** — deux fois, la cause était la porte ;
5. **une erreur avalée coûte plus cher que l'erreur** (un `except Exception` masquait un `import`
   manquant : 296 étapes perdues en silence) ;
6. **on ne laisse jamais l'arbre cassé** : une tentative qui échoue se renverse, et s'écrit.

## 5. Où écrire

[`docs/methode/organisation-du-depot.md`](docs/methode/organisation-du-depot.md) — en résumé : **`docs/`** = fond,
principes, plans, **état** ; **`reports/`** = **une fiche par expérience** (question, protocole,
mesures, verdict, date réelle) ; **`journal/AAAA-MM-JJ/<thème>.md`** = les **événements datés**,
avec liens (générés par `tools/journal_auto.py`, l'index du jour est `journal/AAAA-MM-JJ/README.md`).
**Tout horodatage suit le fuseau réel** (HNE en hiver, HAE en été), et la source de vérité d'une date est **git**.

## 6. La carte du dépôt

| chemin | quoi |
|---|---|
| `drave-core/` | le moteur Rust (`std` seul) : `model.rs`, `gguf.rs`, `topologie.rs`, `episodique.rs`, `trace_globale.rs`, `bus.rs`, `main.rs` |
| `tools/` | portes (`porte-*.sh`), campagne, harnais Python, `journal_auto.py`, `carte-fenetre-puits.sh` |
| `models/` | les GGUF utilisés par les portes et les mesures |
| `docs/` | fond, plans, état, conventions, glossaire |
| `reports/` | les mesures, une fiche par expérience (+ `reports/archive/` des monolithes d'origine) |
| `journal/` | les événements datés, par jour et par thème (+ `journal/sessions/`) |

## 7. Le premier pas, si rien n'est en cours

`docs/pilotage/roadmap.md` porte la **prochaine action par ligne** ; `docs/pilotage/en-cours.md` dit l'état **courant**.
L'ancien index par module est archivé dans
[`docs/archive/etat-modules-2026-10-10.md`](docs/archive/etat-modules-2026-10-10.md). S'il n'y a
plus de liste : la consigne du dépôt est de **choisir ce qui est mesurable maintenant**, de lui
donner une porte, et de l'écrire — un round qui **corrige** une mesure fausse vaut un round qui
en ajoute une.
