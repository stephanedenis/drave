# N2 — re-pin de la porte propre sur **2,6835** (142 M q28) : val 2,6835 / test 2,7368 reproduits, seuil 2,5 manqué de **0,1835**, archive 2,7856 conservée

> **Ligne de roadmap** : **N2** (la porte propre < 2,5) · **Date** : 2026-12-17
> **Verdict** : ✅ **le meilleur point validé, `work/n2-clean-nuit/142m_rope_8k.pt`
> (142 M q28, sha256 `c1203b2a133ee354…825f`, 567 785 178 o, 141 935 400 paramètres), est sain et
> reproduit à l'identique** : **val 2,6835** (deux exécutions), **test 2,7368**, **permuté
> 2 113,03** (> 100). La porte N2 est **re-pinnée sur ce checkpoint par défaut** : `bash
> tools/porte-n2.sh` sort **code 0**, imprime la non-régression tenue (**2,6835 ≤ 2,80**, marge
> **0,1165**) et le statut absolu du seuil scientifique (**2,6835 < 2,50 — non atteint, manque
> 0,1835**). L'ancien point **2,7856** (`work/n2ac/propre512-8k.pt`, 34 M) est conservé comme
> **archive** et rejouable par `--archive` (val 2,7856, test 2,8566, manque 0,2856). Les contrôles
> restent bloquants : déterminisme, permutation, cohérence au chiffre publié ; l'auto-test
> `N2_PERMUTATION=identite` rougit bien en code 1, et `--mode chantier` rougit en code 1 avec
> « manque 0,1835 ».
> **Dispositif** : `tools/porte-n2.sh` → `tools/porte_n2.py` → `work/n2ac/eval_longueurs.py --rope`
> (8 lots × 16 fenêtres, canal fourni, longueur 1 024, corpus `data/corpus_propre`, sha256 val
> `d9ffb0bb…` et test `566d467e…` inchangés) ; garde [`test_porte_n2.py`](../tools/tests/test_porte_n2.py).
> **Contrôles négatifs** : val exécutée deux fois (égale), octets de validation permutés graine 0
> avec le même canal (2 113,03 > 100), auto-test d'identité (code 1), test > val, mode chantier
> (code 1), checkpoint absent (code 2), longueur non calibrée (code 2).
> **Ce qui pourrait le rendre faux** : une seule graine d'entraînement, un seul run ; `work/` et
> `data/` ne sont pas versionnés (porte locale à Hauru) ; le **seuil 2,5 n'est pas atteint**
> (**0,1835** en validation, **0,2368** en test) ; la tolérance 0,01 et la marge 0,1165 sous 2,80
> sont étroites ; l'architecture est lue dans le sidecar, pas dans le `.pt` ; un OOM transitoire
> du GPU 0 (processus tiers) a imposé de rejouer l'auto-test sur le GPU 1 (aucun processus tué).
> **JSON** : [`porte-n2-repin.json`](porte-n2-repin.json) · **Fiche amont** :
> [`rapport-n2-porte-propre-142m.md`](rapport-n2-porte-propre-142m.md) · [`n2-porte-propre-142m.json`](n2-porte-propre-142m.json) ·
> **Ancienne porte** : [`rapport-porte-n2.md`](rapport-porte-n2.md) · **Critère palier 1 v4** :
> [`palier1-critere-v4.md`](palier1-critere-v4.md) · [`palier1-critere-v4.json`](palier1-critere-v4.json).

## 1. La question

Le 15/12, la fiche [`rapport-n2-porte-propre-142m.md`](rapport-n2-porte-propre-142m.md) établissait
**2,6835** (test **2,7368**) au 142 M q28, mais la porte `tools/porte-n2.sh` restait épinglée sur
la référence publiée **2,7856** (`work/n2ac/propre512-8k.pt`, 34 M) : le meilleur checkpoint vivait
dans `work/` sans être épinglé. Mission : vérifier localement que le checkpoint 2,6835 existe, est
sain et reproductible, puis re-pinner la porte proprement — sans casser la non-régression
(`≤ 2,80`) ni confondre le vert avec le seuil scientifique (`< 2,5`).

## 2. Inventaire et identité du checkpoint

Artefacts locaux (non suivis) :

| artefact | rôle | état |
|---|---|---|
| `work/n2-clean-nuit/142m_rope_8k.pt` + `.pt.json` + `.drvm` | **référence active re-pinnée** (142 M q28, RoPE, fenêtre 512) | présent, sha256 vérifié |
| `work/n2ac/propre512-8k.pt` + `.pt.json` | **archive** 2,7856 (34 M, RoPE, fenêtre 512) | présent, sha256 vérifié |
| `work/nuit-26-11/q28.pt` + `.pt.json` | init q28 (100 k pas, 141 935 400 params, fenêtre 256) | présent (init du 142 M) |
| `work/n2ac/eval_longueurs.py`, `work/n2ac/rope_model.py`, `work/n2j/evalue_canal.py` | le mètre RoPE (CUDA-only) | présents |
| `data/corpus_propre/{val,test}.{txt,canal}` | corpus propre épinglé | sha256 conformes au manifeste |

Identité de la référence active :

| champ | valeur |
|---|---|
| fichier | `work/n2-clean-nuit/142m_rope_8k.pt` |
| octets | 567 785 178 |
| sha256 | `c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f` |
| paramètres | 141 935 400 |
| sidecar | `drave-n0-rope`, `window` 512, `positions` rope, `corpus` `data/corpus_propre/train.txt` |
| recette | init `work/nuit-26-11/q28.pt`, 8 000 pas, seq/window 512, lot 8, lr 1e-4, graine 1 |
| publié | val **2,6835**, test **2,7368**, permuté **2 113,0265** ([`n2-porte-propre-142m.json`](n2-porte-propre-142m.json)) |

L'archive 2,7856 : `work/n2ac/propre512-8k.pt`, 137 248 474 o, sha256
`37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc`, 34 301 224 paramètres,
sidecar `drave-n0-rope`, `window` 512, `positions` rope, `corpus` `data/corpus_propre/train.txt`.

## 3. La porte avant / après le re-pin

**Avant** (référence 2,7856, code 0) :

```
point        : work/n2ac/propre512-8k.pt (137 248 474 o)
sha256       : 37c5673b3d51f6f8…eefc  (référence épinglée)
val   1 024 : 2,7856   (7.0 s)
val   1 024 : 2,7856   (6.8 s, exécution 2)
test  1 024 : 2,8566   (7.1 s)
perm. 1 024 : 1636,1104   (6.9 s, graine 0, même canal)
non-régression : 2,7856 ≤ 2,80 — tenue (marge 0,0144)
seuil chantier : 2,7856 < 2,50 — non atteint, manque 0,2856 (statut absolu, non appliqué ici)
```

**Mesure du candidat avant re-pin** (`--mode mesure`, code 0, aucun seuil appliqué) :
val 2,6835 = 2,6835, test 2,7368, permuté 2 113,0265.

**Après** (référence active 2,6835, `bash tools/porte-n2.sh`, code 0, GPU 1 libre) :

| mesure | avant (archive 2,7856) | après (référence active 2,6835) |
|---|---:|---:|
| val 1 024, exécution 1 | 2,7856 | **2,6835** |
| val 1 024, exécution 2 | 2,7856 | **2,6835** |
| test 1 024 | 2,8566 | **2,7368** |
| permuté (graine 0, même canal) | 1 636,1104 | **2 113,0265** |
| écart au chiffre publié | 0,0000 | **0,0000** |
| non-régression ≤ 2,80 | tenue, marge 0,0144 | **tenue, marge 0,1165** |
| seuil 2,5 (statut absolu) | non atteint, manque 0,2856 | **non atteint, manque 0,1835** |
| code de sortie | 0 | **0** |

Sortie clé après re-pin :

```
  val   1 024 : 2,6835   (12.5 s)
  val   1 024 : 2,6835   (12.9 s, exécution 2)
  test  1 024 : 2,7368   (13.1 s)
  perm. 1 024 : 2113,0265   (12.6 s, graine 0, même canal)
  contrôles    : déterminisme identique · permutation sensible · test au-dessus du val · référence active 2,6835 (écart 0,0000)
  non-régression : 2,6835 ≤ 2,80 — tenue (marge 0,1165)
  seuil chantier : 2,6835 < 2,50 — non atteint, manque 0,1835 (statut absolu, non appliqué ici)
  ✅ porte-n2 : non-régression tenue : 2,6835 ≤ 2,80 ; le seuil scientifique reste à 0,1835
```

**Archive conservée** (`bash tools/porte-n2.sh --archive`, code 0) : val 2,7856 = 2,7856, test
2,8566, permuté 1 636,1104, marge 0,0144, manque 0,2856.

**Mode chantier** (`--mode chantier --sans-controle`, code **1** attendu) : « porte chantier non
atteinte : PPL 2,6835 ≥ seuil 2,50 (manque 0,1835) — appliqué ».

## 4. Ce qui a changé dans la porte

- **`tools/porte_n2.py`** : référence active re-pinnée (`REF_PT`, `REF_SHA`, `REF_OCTETS`,
  `REF_PARAMS`, `REF_VAL_1024=2.6835`, `REF_TEST_1024=2.7368`, `TOL_REF=0.01`) ; archive
  `propre512-8k` conservée dans des constantes `ARCHIVE_*` et une fonction `reference_epinglee` ;
  option **`--archive`** (sans POINT, sélectionne le checkpoint et les constantes 2,7856/2,8566 ;
  cohérence, identité et seuils portent alors sur l'archive) ; JSON **version 2** avec
  `reference_active`, `archive`, `checkpoint.reference_nom`, `controles.reference.nom` ; limites
  mises à jour (manque 0,1835 val / 0,2368 test, archive via `--archive`).
- **`tools/porte-n2.sh`** : en-tête et `--help` mis à jour (défaut
  `work/n2-clean-nuit/142m_rope_8k.pt`, `--archive`, 2,6835, manque 0,1835, coût ~57 s pour le
  142 M et ~27 s pour l'archive) ; dépendances : référence active + archive.
- **`tools/tests/test_porte_n2.py`** (nouveau ; aucun test N2 préexistant trouvé dans
  `tools/tests/`) : vérifie les constantes actives/archive, les identités sha256/taille/sidecar
  (2/2), le contrôle de permutation (multiensemble identique, canal inchangé, mode identité =
  identité), les codes rapides (`--help`, checkpoint absent code 2, longueur non calibrée code 2),
  et en `--integration` exécute la porte complète et contrôle le JSON (2,6835 = 2,6835, test
  2,7368, permuté > 100, marge 0,1165, manque 0,1835, code 0).

**Inchangés** : `reports/porte-n2.json` (mesure historique 2,7856 du 01/12),
`reports/n2-porte-propre*.{json,md}`, `tools/n1_neural_*.py`, `docs/pilotage/*`, `AGENTS.md`,
`journal/`, `backlog/` ; aucun `git add/commit/push`.

## 5. Contrôles et tests exécutés

| test / contrôle | commande | code | résultat |
|---|---|---:|---|
| nominal re-pinné | `bash tools/porte-n2.sh --json …` | **0** | val 2,6835 = 2,6835, test 2,7368, permuté 2 113,0265, marge 0,1165, manque 0,1835 |
| archive | `bash tools/porte-n2.sh --archive --json …` | **0** | val 2,7856 = 2,7856, test 2,8566, permuté 1 636,1104, manque 0,2856 |
| mode chantier | `bash tools/porte-n2.sh --mode chantier --sans-controle` | **1** | rouge attendu, « manque 0,1835 (appliqué) » |
| auto-test permutation | `N2_PERMUTATION=identite bash tools/porte-n2.sh` | **1** | « la validation permutée donne 2,6835 (≤ 100) : le mètre ne mesure plus l'ordre » ; déterminisme identique, test > val |
| garde N2 rapide | `python3 tools/tests/test_porte_n2.py` | **0** | constantes, identités 2/2, permutation, CLI |
| garde N2 intégration | `python3 tools/tests/test_porte_n2.py --integration` | **0** | porte complète 2,6835 / test 2,7368 / permuté > 100 / manque 0,1835 |
| tests N2 RSN | `python3 tools/tests/test_rsn_noyau.py` | **0** | RSN 3 niveaux : 5/5 tests |
| test N1 neural RSN | `python3 tools/tests/test_n1_neural_rsn.py` | **0** | N1 neural RSN : 6/6 tests |
| non-régression trois niveaux | `bash tools/porte-trois-niveaux.sh` | **0** | N1 surface, N2 RSN, N3 pensée : 22/22 critères, hors gold 20/20 + 3/3 chaînes, N1 neural 6/6 |
| passe filtrée des portes | `PORTES="n2" DELAI=300 bash tools/toutes-les-portes.sh` | **0** | 1 porte (`porte-n2`) verte, registre `work/portes-*` |

**Incident GPU sans conséquence** : un OOM transitoire du GPU 0 (processus tiers, 3,1 + 8,1 Gio
occupés) a fait échouer une première exécution de l'auto-test de permutation (code 2) ; aucun
processus n'a été tué, la mesure a été rejouée sur le **GPU 1** libre
(`CUDA_VISIBLE_DEVICES=1`) avec succès (code 1 attendu). Les valeurs numériques sont identiques
sur les deux GPU ; les durées de la première série (GPU 0 sous contention) étaient plus longues
(25–31 s/appel au lieu de 12,5–13,1 s).

## 6. Diff et fichiers

| fichier | état | rôle |
|---|---|---|
| [`../tools/porte_n2.py`](../tools/porte_n2.py) | modifié | référence active 2,6835, archive 2,7856, `--archive`, JSON v2 |
| [`../tools/porte-n2.sh`](../tools/porte-n2.sh) | modifié | usage/en-tête/dépendances re-pinnés |
| [`../tools/tests/test_porte_n2.py`](../tools/tests/test_porte_n2.py) | créé | garde de la porte N2 (constantes, identités, permutation, CLI, intégration) |
| [`porte-n2-repin.json`](porte-n2-repin.json) | créé | mesures avant/après, identités, contrôles, tests, commandes |
| [`rapport-porte-n2-repin.md`](rapport-porte-n2-repin.md) | créé | cette fiche |
| [`palier1-critere-v4.md`](palier1-critere-v4.md) · [`palier1-critere-v4.json`](palier1-critere-v4.json) | créés | proposition de critère palier 1 v4 (livrable séparé) |

Reproduction :

```bash
bash tools/porte-n2.sh --json work/n2-repin/apres-defaut-propre.json
bash tools/porte-n2.sh --archive
bash tools/porte-n2.sh --mode chantier
N2_PERMUTATION=identite bash tools/porte-n2.sh
python3 tools/tests/test_porte_n2.py --integration
```

## 7. Ce qui pourrait rendre cette fiche fausse

1. **Une seule graine, un seul run** : 2,6835 est ponctuel ; la porte n'a pas de barre d'erreur.
2. **Le seuil 2,5 n'est pas atteint** : il manque **0,1835** en validation et **0,2368** en test ;
   2,6835 est un progrès (36 % de l'écart comblé par rapport à 2,7856) mais **pas** la porte.
3. **Porte locale** : `work/` et `data/` sont gitignorés ; un clone neuf ne rejoue rien (code 2) et
   les checkpoints ne sont pas protégés contre une suppression/altération hors sha256.
4. **Contrôle négatif calibré** : la permutation doit dépasser 100 ; ici 2 113,03 (marge ×21), mais
   le seuil absolu hérite de la calibration de l'ancienne référence.
5. **Architecture lue dans le sidecar** : le sha256 épingle les poids et la taille, pas la config ;
   un `.pt` aux mêmes noms de tenseurs mais câblage différent se chargerait via `strict=False`.
6. **GPU partagé** : la porte est CUDA-only ; un GPU saturé peut provoquer un OOM (code 2, mesure
   non établie) — ici contourné par le GPU 1, sans tuer de processus.
7. **Marge de non-régression étroite** : 0,1165 sous 2,80 et tolérance ±0,01 sur le chiffre
   publié ; un changement de carte/version CUDA peut faire bouger le chiffre sans changer le
   checkpoint.

## 8. Verdict

- **Checkpoint 2,6835** : existe, sain, reproductible à l'identique (val 2,6835 deux fois, test
  2,7368, permuté 2 113,03), sha256 `c1203b2a…825f`.
- **Re-pin** : référence active = `work/n2-clean-nuit/142m_rope_8k.pt` ; `bash tools/porte-n2.sh`
  **vert** en non-régression (marge 0,1165) et imprime le statut absolu **manque 0,1835** ;
  `--mode chantier` **rouge** attendu ; archive 2,7856 rejouable par `--archive`.
- **Contrôles** : déterminisme, permutation (2 113,03 > 100), auto-test d'identité (code 1), test >
  val, archives et tests associés tous vérifiés ; `porte-trois-niveaux.sh` verte.
- **Blocage restant** : le seuil scientifique **< 2,5** n'est pas atteint (**0,1835** en val,
  **0,2368** en test) ; aucun artefact bloquant manquant (seul le futur banc v4 avec
  `--graines/--modeles` reste à ajouter pour la confirmation du critère palier 1 v4).
