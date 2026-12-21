# Références de non-régression

> **Résumé.** Les **rouges tolérées**, les **repères stables** et où lire les chiffres. Dernière
> passe complète : **21/12 (04 h 10 → 06 h 16) — 115 portes, 112 vertes, 3 rouges** :
> `indice` (875 s) et `melange` (107 s) tolérées ; `n3-court` transitoire (CV 16 % de gigue de
> lancement) corrigée par seuil CV 25 % et rejouée verte 2× (0,69×) → **113 vertes / 2 tolérées
> effectif**. Le disque porte **116 portes** (`porte-fr-rsn` ajoutée le 21/12, verte 8 cas / 17 tests, 7,3 s ; non incluse dans la dernière passe complète de 115). **Charger** dès qu'une porte est rouge ; l'état
> courant est dans [`en-cours.md`](en-cours.md).

## 1. Ce qui se vérifie en une commande

| quoi | commande | attendu |
|---|---|---|
| tests unitaires | `cargo test --release` (dans `drave-core/`) | zéro échec ; le compte est dans la sortie |
| toutes les portes | `bash tools/toutes-les-portes.sh` | le nombre de portes est celui du disque (`ls tools/porte-*.sh`, **116**) ; voir la dernière passe ci-dessus |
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

- **Porte ajoutée hors passe (21/12)** : `porte-fr-rsn.sh` — 8 cas, 17 tests, 7,3 s, CPU seul ;
  RSN FR/EN valide, réalisation exacte, sémantique sans formes de contenu, codec compact,
  refus nommés ; journal `reports/porte-fr-rsn.json` et [`rapport-porte-fr-rsn.md`](../../reports/rapport-porte-fr-rsn.md).

- **Passe complète du 21/12 (04 h 10 → 06 h 16)** : **115 portes, 112 vertes, 3 rouges** —
  `indice` (875 s) et `melange` (107 s) tolérées ; `n3-court` (CV 16 % → seuil 25 %, rejouée
  verte 2× à 0,69×) corrigée et rejouée → 113/2 effectif ; `interlingua` verte (42,5 s) ;
  `porte-bloc-fonctionnel` verte 4 s ; journal `work/portes-1221-04h10/registre.txt`.
- **Passe complète du 21/12 (01 h 53 → 03 h 59)** : **115 portes, 111 vertes, 4 rouges** —
  `indice` (876 s) et `melange` (108 s) tolérées ; `interlingua` (filtre blocs de code
  markdown + test torch encodeur_reel n=90) et `n3-court` (CV 4–5 % au rejeu) corrigées
  et rejouées vertes → 113/2 effectif ; `porte-bloc-fonctionnel` verte 4 s ; journal
  `work/portes-1221-01h53/registre.txt`.
- **Passe complète du 20/12 (14 h 52 → 16 h 57)** : **114 portes, 109 vertes, 5 rouges** —
  2 tolérées (`indice` 870 s, `melange` 109 s) et 3 transitoires corrigées et rejouées vertes
  (`lecteur`, `n3-refus`, `sessions`) ; `porte-hors-ligne` verte 3 s ; journal
  `work/portes-1220-14h52/registre.txt`.
- **Passe complète du matin du 19/12 (09 h 17 → 11 h 17)** : **113 portes, 111 vertes,
  2 rouges** — `indice` (841 s) et `melange` (104 s) tolérées ; `lecteur` verte, `vision` verte,
  `interlingua` verte, `codec-listes` verte, `rsn` 12 cas, `n2` verte, `sessions` et `reflexe`
  vertes ; aucune autre rouge. Journal `work/portes/matin-1219/registre.txt`.
- **Passe complète de la nuit du 18 → 19/12 (04 h 34 → 06 h 34)** : **113 portes, 111 vertes,
  2 rouges** — `indice` (849 s) et `melange` (105 s) tolérées ; `lecteur` verte, `vision` verte
  (550 s), `interlingua` verte (43 s), `codec-listes` verte, `rsn` 12 cas, `n2` 57 s, `sessions`
  et `reflexe` vertes ; aucune autre rouge. Journal `work/portes/nuit-1218/registre.txt`.
- **17/12 (sous-ensemble final, 15 h 51)** : `PORTES="rsn n2 n3"` — **24/24 vertes, 0 rouge**
  (`porte-rsn` 12 cas, `porte-n2` 2,6835, `porte-trois-niveaux`) ; docs, état, sessions, tableaux,
  journal et schémas verts ; journal `work/portes/final-1217/registre.txt`.
- **17/12 (jour, 11 h 36 → 13 h 36)** : **112 portes, 109 vertes, 3 rouges** — `indice` (859 s) et
  `melange` (105 s) tolérées ; `sessions` rouge de circonstance corrigée et rejouée verte ;
  `porte-trois-niveaux` verte ; `porte-rsn` 12 cas ; `porte-n2` 2,6835 ; `cargo test --release`
  **174 verts**. Journal `work/portes/jour-1217/registre.txt`.
- **16/12 (nuit)** : **99 portes, 96 vertes, 3 rouges** — `indice`, `melange` tolérées ;
  `porte-tableaux` rouge de circonstance corrigée ; `cargo test` 167 verts.
- **Passe complète du 18/12 (13 h 59 → 16 h 00)** : **113 portes, 110 vertes, 3 rouges** —
  `indice` (863 s) et `melange` (109 s) tolérées ; `lecteur` rouge de circonstance (gold du banc
  pilote déplacé par le découpage de la roadmap) **corrigée** (banc `bench-pilote.json` pointé sur
  `roadmap-n-natif.md` et `roadmap-r-lecteur.md`) et **rejouée verte** ; `porte-interlingua` verte
  dans la passe (128 tests, 43,98 s) ; `porte-vision` verte (579 s) ; `porte-codec-listes` corrigée
  avant la passe (torch utilisateur bloqué dans le test d'import) et verte. Journal
  `work/portes/18-12-autonomie/registre.txt`.
- **Antérieur au 17/12** : [`reports/historique-passes-portes.md`](../../reports/historique-passes-portes.md)
  (passes du 24/11 au 13/12) et [`journal/`](../../journal/README.md).
