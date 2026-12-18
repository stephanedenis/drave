# Références de non-régression

> **Résumé.** Les **rouges tolérées**, les **repères stables** et où lire les chiffres. Dernière
> passe complète : **17/12 — 112 portes, 109 vertes, 3 rouges** (`indice` et `melange` tolérées ;
> `sessions` rouge de circonstance corrigée et rejouée verte). Le disque porte **113 portes**
> depuis l'ajout de `porte-interlingua` (128 tests, verte isolément le 18/12) ; la passe complète
> du 18/12 est la prochaine étape. **Charger** dès qu'une porte est rouge ; l'état courant est dans
> [`en-cours.md`](en-cours.md).

## 1. Ce qui se vérifie en une commande

| quoi | commande | attendu |
|---|---|---|
| tests unitaires | `cargo test --release` (dans `drave-core/`) | zéro échec ; le compte est dans la sortie |
| toutes les portes | `bash tools/toutes-les-portes.sh` | le nombre de portes est celui du disque (`ls tools/porte-*.sh`) ; voir la dernière passe ci-dessus |
| une porte | `bash tools/porte-<nom>.sh` | sa dernière ligne dit ce qu'elle verrouille |

**Ne jamais lire un verdict à travers un tube** : le registre est la source
(`awk '$1 ~ /^porte-/ && $2' "$JOURNAUX/registre.txt"`), pas les marqueurs `✅`/`❌` du source.

## 2. Les rouges tolérées

| porte | ce qu'elle dit | condition |
|---|---|---|
| `porte-indice` | l'indice extérieur ne bat pas le témoin à la marge exigée | **tolérée** tant que la mesure reste stable ; toute autre rouge est une régression |
| `porte-melange` | l'état de A ne rend pas le code de A dans le mélange | **tolérée** ; la cause est nommée dans la fiche de la porte |

`porte-sessions` n'est **pas** tolérée : une rouge vient d'un heartbeat périmé (mandat arrêté ou
session non rafraîchie). On met la session `en pause` ou on rafraîchit son heartbeat, puis on la
rejoue : elle doit être **verte**. `porte-reflexe` est **conditionnelle** : elle échoue par OOM
quand l'agent désigné occupe le GPU (règle 11) ; GPU libre, elle est verte. Toute rouge **hors**
de ce tableau est une régression : on la corrige avant de continuer.

## 3. Les repères stables

1. **Le crate reste `std` seul, zéro dépendance** — toute dépendance ajoutée est un refus.
2. **Le profil `release` est le binaire de mesure** : toute promotion dans le chemin d'exécution se
   paie d'un passage des portes (`porte-flux` au minimum, cinq modes, ~2 min).
3. **On ne laisse jamais l'arbre cassé** : une tentative qui échoue se renverse (et se raconte dans
   le journal), elle ne reste pas à moitié appliquée.
4. **Chaque porte imprime son invariant sur sa dernière ligne** : c'est la référence, pas une durée
   recopiée ici.

## 4. Où sont les autres chiffres

- **mesures par expérience** : [`reports/`](../../reports/) (une fiche par fichier ; campagnes en
  dossiers avec index) ;
- **état des capacités** : [`en-cours.md`](en-cours.md) ; l'ancien état complet est archivé dans
  [`docs/archive/etat-cerveau.md`](../archive/etat-cerveau.md) ;
- **ce qui manque** : [`manques.md`](manques.md) (avec la mesure qui l'établit) ;
- **journal des événements** : [`journal/`](../../journal/README.md) ;
- **registre d'une passe** : `work/portes-<MMJJ>-<HHhMM>/registre.txt` (non versionné ; un clone
  public rejoue la passe).

## 5. Les passes précédentes

- **17/12 (sous-ensemble final, 15 h 51)** : `PORTES="rsn n2 n3"` — **24/24 vertes, 0 rouge**
  (`porte-rsn` 12 cas, `porte-n2` 2,6835, `porte-trois-niveaux`) ; docs, état, sessions, tableaux,
  journal et schémas verts ; journal `work/portes/final-1217/registre.txt`.
- **17/12 (jour, 11 h 36 → 13 h 36)** : **112 portes, 109 vertes, 3 rouges** — `indice` (859 s) et
  `melange` (105 s) tolérées ; `sessions` rouge de circonstance corrigée et rejouée verte ;
  `porte-trois-niveaux` verte ; `porte-rsn` 12 cas ; `porte-n2` 2,6835 ; `cargo test --release`
  **174 verts**. Journal `work/portes/jour-1217/registre.txt`.
- **16/12 (nuit)** : **99 portes, 96 vertes, 3 rouges** — `indice`, `melange` tolérées ;
  `porte-tableaux` rouge de circonstance corrigée ; `cargo test` 167 verts.
- **Passe complète du 18/12** : `porte-interlingua` (113ᵉ porte) **verte isolément** (128 tests,
  44,12 s) ; la passe complète de la ligne 113 est à jouer avant de clore le cycle, et son registre
  sera écrit dans `work/portes/<nom>/registre.txt`.
- **Antérieur au 17/12** : [`reports/historique-passes-portes.md`](../../reports/historique-passes-portes.md)
  (passes du 24/11 au 13/12) et [`journal/`](../../journal/README.md).
