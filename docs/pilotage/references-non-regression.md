# Références de non-régression

> **Ce que ce fichier porte.** Les **rouges tolérées** d'une passe complète, les **repères stables** qui ne
> changent pas d'une machine à l'autre, et où lire les chiffres. Les mesures de campagne sont dans `reports/`
> (une fiche par expérience) ; l'état courant est dans [`en-cours.md`](en-cours.md).

> **Sous-ensemble final du 17/12 (15 h 51 → 15 h 54, après les commits concurrents A6.2/I12) :**
> `PORTES="rsn n2 n3"` — **24/24 vertes, 0 rouge** (`porte-rsn` 12 cas, `porte-n2` 2,6835,
> `porte-trois-niveaux` ; journal `work/portes/final-1217/registre.txt`) ; docs, état, sessions,
> tableaux, journal et schémas verts au même moment (`T0 4 000`, `en-cours` 1 875 mots).
>
> **Passe du 17/12 (jour, 11 h 36 → 13 h 36) :** **112 portes, 109 vertes, 3 rouges** —
> `indice` (859 s) et `melange` (105 s) **tolérées** ; `porte-sessions` **rouge de circonstance**
> (plan d'une session clôturée `e860c41f` dont la ligne d'état était du texte libre, parseur strict),
> **corrigée** (`État : terminé`, ligne renommée en bilan) et **rejouée verte** ; `porte-trois-niveaux`
> (99ᵉ porte) **verte dans la passe** avec les tests N1 ajoutés (adaptateur 8/8, naturel 3/3, neutre
> 7/7, décodeur) ; `porte-rsn` **12 cas** verte ; `porte-n2` **2,6835** verte ; `cargo test --release`
> **174 verts**. Journal `work/portes/jour-1217/registre.txt`.
>
> **Passe du 16/12 (nuit, 00 h 32 → 02 h 27) :** **99 portes, 96 vertes, 3 rouges** —
> `indice` (851 s) et `melange` (104 s) **tolérées** ; `porte-tableaux` **rouge de circonstance**
> (page `en-cours.md` datée du 15/12, dernier commit daté du 16/12), **corrigée** (page au 16/12) et
> **rejouée verte** ; `porte-trois-niveaux` (**99ᵉ porte**) **verte dans la passe** (test N1 neural
> 4/4 inclus). `cargo test --release` **167 verts**. Journal `work/portes/nuit-1612/registre.txt`.
>
> **Passe du 15/12 (soir, 15 h 20 → 17 h 16) :** **99 portes, 96 vertes, 3 rouges** —
> `indice` (856 s) et `melange` (106 s) **tolérées** ; `porte-lecteur` **rouge de circonstance**
> (la ligne N de `docs/pilotage/roadmap.md` devenue trop longue pour le contrôleur R0.2),
> **corrigée** (ligne N condensée) et **rejouée verte** ; `porte-trois-niveaux` (**99ᵉ porte**)
> **verte dans la passe**. `cargo test --release` **167 verts**. Journal
> `work/portes/soir-1215/registre.txt`.
>
> **Passe du 15/12 (jour, 11 h 26 → 13 h 23) :** **98 portes, 95 vertes, 3 rouges** —
> `indice` (850 s) et `melange` (103 s) **tolérées** ; `porte-tableaux` **rouge de circonstance**
> (un tableau de `reports/rapport-livres-traductions-restantes.md` à 7 séparateurs pour 6 cellules),
> **corrigé et rejoué vert** (2 323 fichiers, 6 245 liens). `cargo test --release` **167 verts** ;
> `porte-rsn` **11 cas** ; `porte-flux` références **unifiées à 61,9920** (A8.3e). Journal
> `work/portes/jour-1215/registre.txt`.
>
> **Passe finale du 14/12 (nuit, 2 h 50 → 4 h 46) :** **98 portes, 96 vertes, 2 rouges**
> tolérées (`indice` 845 s, `melange` 105 s) ; `porte-chrono-couches` **verte** (11 s),
> `sessions` et `vision` **vertes**. Journal `work/portes/nuit-finale/registre.txt`.
>
> **Passe du 14/12 (nuit, 0 h 25 → 2 h 20) :** **98 portes, 96 vertes, 2 rouges**
> tolérées (`indice` 839 s, `melange` 105 s) ; **`porte-chrono-couches` verte** (la 98e porte),
> `sessions` et `vision` **vertes**. Journal `work/portes/nuit-1213b/registre.txt`.
>
> **Passe du 13/12 (nuit, 21 h 51 → 23 h 52) :** **97 portes, 95 vertes, 2 rouges**
> tolérées (`indice` 846 s, `melange` 106 s) ; `sessions`, `vision` et `document` **vertes**.
> Journal `work/portes/nuit-1213/registre.txt`.
>
> **Dernière passe — 2026-12-04 (2 h 07, fin de nuit) :** **97 portes, 95 vertes, 2 rouges** —
> `indice` (850 s) et `melange` (107 s), les deux **structurelles et tolérées**. `sessions`, `tableaux`,
> `document`, `vision` et `bloc-tableaux` sont **vertes** (la rouge de circonstance du 03/12 — tableaux à
> 7 cellules et timing sous charge — est **corrigée**). Journal `work/portes/nuit-full/registre.txt`.
>
> **Passe du 04/12 (jour, 12 h 54 → 14 h 52) :** **97 portes, 95 vertes, 2 rouges** tolérées
> (`indice` 865 s, `melange` 109 s) ; `sessions` **rouge de circonstance** (heartbeat à 99 min),
> **rejouée verte** après rafraîchissement ; `vision` 582 s verte. Journal
> `work/portes/jour-full/registre.txt`.
>
> **Sous-ensembles du 04/12 (jour) :** `etat`, `sessions`, `tableaux`, `bloc-tableaux`, `document`,
> `registre` — **6/6 vertes** (`work/portes/jour-1204/registre.txt`) ; `memoire`, `lexique`, `rsn`,
> `pont`, `n3-pont`, `peripherie` — **6/6 vertes** (`work/portes/jour-1204b/registre.txt`).
>
> `work/` n'est pas versionné : un clone public ne porte pas le registre ; la passe se rejoue.

> **Sous-ensemble du 16/12 (après N1 neural naturel) :** `PORTES="rsn n3"` — **23/23 vertes** ; `porte-trois-niveaux` verte (test N1 neural **6/6**), `revue_documentation`, `porte-tableaux`, `porte-document`, `porte-etat`, `porte-sessions`, `verifie_journal`, `verifier_schemas` verts ; résultat : [`rapport-n1-neural-naturel.md`](../../reports/rapport-n1-neural-naturel.md) (critère non atteint, N1 classique reste défaut).
>
> **Sous-ensemble du 15/12 :** `PORTES="rsn n3"` — **23/23 portes vertes** (dont `porte-trois-niveaux`, modèle natif à trois niveaux, 22/22 critères + hors gold 20/20 + 3/3 chaînes) ; `cargo test --release` **167 verts**. `porte-trois-niveaux` **rejouée verte** après les extensions postérieures à la passe complète (multi-saut, holdout étendu 20/20 + 3/3 chaînes, manifeste N1/N2/N3, test N1 neural 4/4) ; sous-ensemble RSN/N3 final **23/23 vertes**.

## 1. Ce qui se vérifie en une commande

| quoi | commande | attendu |
|---|---|---|
| tests unitaires | `cargo test --release` (dans `drave-core/`) | zéro échec ; le compte est dans la sortie |
| toutes les portes | `bash tools/toutes-les-portes.sh` | le nombre de portes est celui du disque (`ls tools/porte-*.sh`) ; voir la dernière passe ci-dessus |
| une porte | `bash tools/porte-<nom>.sh` | sa dernière ligne dit ce qu'elle verrouille |

**Ne jamais lire un verdict à travers un tube** : le registre est la source (`awk '$1 ~ /^porte-/ && $2'`), pas les marqueurs
`✅`/`❌` du source.

## 2. Les rouges tolérées

Deux rouges sont **structurelles** : elles nomment une limite connue du dépôt, pas une régression.

| porte | ce qu'elle dit | condition |
|---|---|---|
| `porte-indice` | l'indice extérieur ne bat pas le témoin à la marge exigée | **tolérée** tant que la mesure reste stable ; toute **autre** rouge est une régression |
| `porte-melange` | l'état de A ne rend pas le code de A dans le mélange | **tolérée** ; la cause est nommée dans la fiche de la porte |

`porte-sessions` n'est **pas** tolérée : une rouge vient d'un heartbeat périmé (mandat arrêté ou session
courante non rafraîchie). On met la session `en pause` ou on rafraîchit son heartbeat, puis on la rejoue : elle
doit être **verte**. `porte-reflexe` est **conditionnelle** : elle échoue par OOM quand l'agent désigné occupe le
GPU (règle 11) ; GPU libre, elle est verte.

Toute rouge **hors de ce tableau** est une **régression** : on la corrige avant de continuer.

Un **heartbeat** peut redevenir périmé après une passe : `python3 tools/sessions.py --status` le dit ;
on le rafraîchit et on rejoue `porte-sessions`.

## 3. Les repères stables

1. **Le crate reste `std` seul, zéro dépendance** — toute dépendance ajoutée est un refus, pas une négociation.
2. **Le profil `release` est le binaire de mesure** : toute promotion dans le chemin d'exécution se paie d'un
   passage des portes (`porte-flux` au minimum, cinq modes, ~2 min).
3. **On ne laisse jamais l'arbre cassé** : une tentative qui échoue se **renverse** (et la tentative est écrite
   dans le journal), elle ne reste pas à moitié appliquée.
4. **Chaque porte imprime son invariant sur sa dernière ligne** : c'est la référence, pas une durée recopiée ici.

## 4. Où sont les autres chiffres

- **mesures par expérience** : `reports/` (une fiche par fichier ; les campagnes éclatées en dossiers avec index,
  `reports/campagne-benefices/`, `reports/toutes-langues/`) ;
- **état des capacités** : [`docs/pilotage/en-cours.md`](en-cours.md) ; l'ancien état complet est archivé dans
  [`docs/archive/etat-cerveau.md`](../archive/etat-cerveau.md) ;
- **ce qui manque** : [`docs/pilotage/manques.md`](manques.md) (avec la mesure qui l'établit) ;
- **journal des événements** : `journal/AAAA-MM-JJ.md` (index du jour) et ses fichiers de thème ;
- **registre d'une passe** : `work/portes-<MMJJ>-<HHhMM>/registre.txt` (une ligne par porte : nom, code, durée).

## 5. Les passes précédentes

Les passes du **24/11** (93 portes, 90/3, avant `coalescence`), du **23/11** (93, 87/5 après réparation de
`tableaux` et `ressources`) et celles du **18 au 21/11** (90–91 portes, deux structurelles) sont décrites dans
le [journal](../../journal/) et les fiches de `reports/`. Les passes antérieures au **26/10** sont dans
[`reports/historique-passes-portes.md`](../../reports/historique-passes-portes.md).
