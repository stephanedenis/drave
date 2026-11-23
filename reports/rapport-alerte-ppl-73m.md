# Alerte — le point de contrôle 30 k du 73 M ne reproduit pas son `ppl_val` (2,9406 annoncé, 38,72 remesuré, deux moteurs)

> **En une ligne** : `work/n2ac/mix1024-100m-30k.pt` (73 366 568 paramètres) porte dans son JSON
> `ppl_val 2,9406` ; le **même** `ppl()` du **même** code, sur le **même** découpage, rend
> **38,72** ; le moteur Rust, sur un extrait de la même validation, rend **45,25**. Le DRVM et le
> `.pt` sont bien ceux de la course (les empreintes du JSON correspondent), donc ce n'est ni un
> fichier remplacé ni une lecture fausse : **c'est un chiffre annoncé qui ne se reproduit pas**.
>
> **Ligne de roadmap** : **N** (le natif, la reproductibilité) · **Date** : 2026-11-23 ·
> Données : [`alerte-ppl-73m.json`](alerte-ppl-73m.json) · Fiche de la famille :
> [`rapport-native-reproductibilite.md`](rapport-native-reproductibilite.md) (16/11).

## 1. Le fait

| mesure | valeur | dispositif |
|---|---:|---|
| `ppl_val` **annoncé** par le JSON de la course | **2,9406** | `perte_finale` 1,179 nat, `tetes: false`, 30 000 pas, seq 1 024, lot 8, « fin du train » (50 874 354 o) |
| `ppl_val` **remesuré**, même fonction, mêmes fenêtres | **38,72** | `tools/entrainer_native.ppl(val, seq=1024, lot=8, n_lots=8, compteur=0)` |
| PPL **Rust** sur un extrait de la même validation | **45,25** | `drave --drvm-native-ppl mix1024-100m-30k.drvm @extrait` (2 047 o) |
| CE d'entraînement à la fin de la course (`perte_finale`) | 1,179 nat | JSON |

**Un écart de ×13 sur la même fonction et le même découpage.** L'écart Rust/Python (45,25 contre
38,72) est normal : fenêtres et longueurs différentes — mais les deux sont à ×13-15 du 2,94.

## 2. Ce qui est vérifié, et qui exclut les fausses pistes

1. **Le fichier est bien celui de la course** : `sha256_drvm` du JSON (`f6e9a801…`) = sha256 du
   `mix1024-100m-30k.drvm` sur disque. Le `.pt` et le `.drvm` portent la même date (21/11 22:50).
2. **Le corpus n'a pas bougé** : `data/wiki_mix/propre/train.txt` date du **2/11 12:25**, avant
   la course ; sa taille (1 017 487 092 o) est celle du JSON.
3. **Le chargement est complet** : zéro clé manquante, zéro clé en trop, zéro forme différente
   entre le `.pt` et le `NativeModel` de la configuration ; les poids sont en f32.
4. **Le modèle n'est pas aléatoire** : une initialisation fraîche donne une CE de **5,55** nat ;
   le point de contrôle donne **3,66** sur la validation — il a appris, mais pas jusqu'à 1,18.
5. **Les têtes précoces sont au hasard**, ce qui est **cohérent** avec `tetes: false` (elles
   n'ont jamais reçu de gradient : CE 23 à 55) — un indice que le fichier est bien celui d'une
   course sans têtes, mais pas une explication de l'écart principal.
6. **Le sur-apprentissage est réel** : 1,18 nat en entraînement contre 3,66 en validation — le
   modèle est loin d'être « à 2,94 sur une validation honnête » ; c'est peut-être le vrai
   résultat, et le 2,94 le chiffre faux.

## 3. Les hypothèses, par ordre de plausibilité

1. **Le `ppl_val` du JSON vient d'un autre découpage** que « la fin du train » : le JSON porte
   `val: "fin du train"` et `octets_val: 50 874 354`, mais la fonction de l'époque pouvait noter
   la **fin du train** (les 50 Mo **du train**, avant le `-n_val`) au lieu du `val`. Ce serait un
   bug de mesure, pas de modèle — et il expliquerait un facteur de cet ordre sur un modèle
   sur-appris (les fenêtres seraient vues à l'entraînement).
2. **Le `.pt` a été écrit avant la dernière évaluation** (le `torch.save` vient *après* le
   `ppl()` final dans le code actuel ; une version antérieure pouvait sauver avant).
3. **Un changement du `forward` entre le 21/11 et aujourd'hui** (le dernier commit sur
   `native_model.py` est du **17/11**, donc *avant* la course — cette piste est la plus faible).

## 4. Ce que ça change, et ce qu'il faut faire

**Ne pas utiliser ce `ppl_val` comme référence** : la fiche du banc 11,3 M et le Pareto du format
s'appuient sur des **bpb remesurés** par un dispositif explicite (`tools/bpb_natif.py`), pas sur
les chiffres des JSON d'entraînement.

**Trois corrections à porter dans le trainer** (elles rendent le défaut impossible) :
1. **écrire l'empreinte de la validation** (sha256 de la tranche) et la **fenêtre** (compteur,
   seq, lot, n_lots) dans le JSON, comme le fait déjà l'épingle du corpus ;
2. **recalculer le `ppl_val` juste après le `torch.save`**, sur le fichier relu, et l'écrire à
   côté du chiffre de la course : deux nombres qui doivent coïncider ;
3. **refuser un JSON dont les deux PPL diffèrent** (`porte` du trainer), plutôt que de le laisser
   devenir une référence.

## 5. Ce qui pourrait rendre cette alerte fausse

- **Un corpus modifié depuis** : les dates et tailles concordent, mais un contenu réécrit à
  taille égale ne serait pas vu par la taille (l'empreinte du corpus épinglé `fae5bb73…` est
  recalculable — à faire).
- **Un environnement différent** (torch, dtype, threads) : la CE ne varierait pas de ×13 avec
  ces causes.
- **Une erreur dans ma remesure** : elle est reproduite par le moteur Rust, indépendant du code
  Python.
