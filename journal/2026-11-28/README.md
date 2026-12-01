# 2026-11-28

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-11-28/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**20 commits** · **1 session(s)** · **7 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| attention | 1 | [attention.md](attention.md) |
| docs | 2 | [docs.md](docs.md) |
| memoire | 4 | [memoire.md](memoire.md) |
| mesures | 2 | [mesures.md](mesures.md) |
| modele | 2 | [modele.md](modele.md) |
| moteur | 5 | [moteur.md](moteur.md) |
| portes | 4 | [portes.md](portes.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `868aa6c8-7570-437a-a51a-c50d37c2e49c` | Comparaison Drave natif et Panini-nipada | 2026-11-27 08:10 | 32.3 h | [rapport](../sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/rapport.md) · [digest](../sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 06:58 | `e0ff01fde` | ÉTAT — NUIT CLOSE : 95 PORTES, 93/95, LES 2 ROUGES SONT TOLÉRÉES (indice, melange) ; porte-rsn VERTE ; LES RÉSULTATS N6 SONT DANS L'ÉTAT |
| 07:01 | `cb9c2e438` | JOURNAL — LA NUIT N6 : QUATRE RÉSULTATS ET 95 PORTES (93/95, 2 TOLÉRÉES) ; LE LEXIQUE GAGNE, LA LECTURE mots EST LA MEILLEURE |
| 07:04 | `e72ea9c77` | ÉTAT — L'EN-TÊTE PASSE AU 28/11 (LA COLLISION AVEC LA SESSION 10 h 12 EST RÉSOLUE ; LE RESTE DE L'ÉTAT ÉTAIT À JOUR) |
| 08:28 | `07fa223f5` | N6.6e — LA COMPOSITION EXÉCUTÉE : UN TEXTE TRAVERSE M (PRODUIT, HASH) → F (DEGRÉS, Ł3, INCONNU) → N (PORTE) ; 8/8 CONTRÔLES |
| 08:32 | `ab42278ef` | N6.3e2 — LE FILTRE DE NOMS NE PAIE PAS (0,0243 CONTRE 0,0262, 4 FOLDS SUR 4) ; LES NOMS PORTENT DU SIGNAL DE PAIRE, LA LONGUEUR EST MARGINALE |
| 08:40 | `efea1a6b4` | N6.3e3 — LE RIDGE EST CONTRÔLÉ : MRR 0,0256 CONTRE UN NUL DE 0,0158 (HASARD 0,0164), p 0,032 ; LE NUL EST PLAT, L'APPARIEMENT PORTE LE SIGNAL |
| 08:44 | `21cd9f28b` | ÉTAT — LA PARITÉ RUST (N6.6d) EST NOMMÉE : drave-core EST STD-SEUL, IL FAUT SHA-256 ET GRAND ENTIER PURS |
| 08:49 | `9f6f7f8ce` | N6.6d — LA BRIQUE SHA-256 DU RUST EST BIT-EXACTE (4/4 NIST, HASH D'UN VRAI CORPS RSN IDENTIQUE AU CODEC PYTHON) ; RESTENT LE GRAND ENTIER, LE JSON CANONIQUE ET LES 12 REFUS |
| 08:57 | `fa07db67c` | N6.6d — LES TROIS BRIQUES DE LA PARITÉ RUST SONT BIT-EXACTES : SHA-256 (4/4 NIST), JSON CANONIQUE, GRAND ENTIER (11 ET 32 CHIFFRES) ; RESTENT LES REFUS ET LE PARSEUR JSON |
| 09:02 | `996080232` | N6.6d — LES 5 REFUS DE CORPS DE LA PORTE RUST SONT OPÉRATIONNELS (RSN_ATOME, ORDRE, NIVEAUX, HASH, PRODUIT ; CODE 3) ; 7/7 TESTS ; RESTENT LE PARSEUR JSON ET LES REFUS DE DOCUMENT |
| 09:08 | `60794f0ba` | N6.6d — LE CODEC RUST EST À PARITÉ 12/12 AVEC LE CODEC PYTHON : PARSEUR JSON PUR STD, 11 CODES, HASH ET PRODUIT IDENTIQUES ; RESTENT L'INTÉGRATION AU MOTEUR ET LA PORTE |
| 09:11 | `c1e1f15b0` | N6.6d — LA PORTE porte-rsn COUVRE LES DEUX CODECS (5/5) : LE MOTEUR PYTHON ET LE CODEC RUST REFUSENT LE MÊME DOCUMENT (CODE 3) |
| 09:16 | `b426e3763` | N6.6d — LA PARITÉ RUST EST CLOSE : L'OPTION --rsn DU MOTEUR VALIDE AVANT TOUT CHARGEMENT (CODE 3) ; PORTE 6/6, CODEC 12/12 |
| 11:08 | `ada3be213` | N6.3b3 — LE CHEF NON LINÉAIRE NE PAIE PAS : MLP 0,0193 ± 0,0037 CONTRE RIDGE 0,0183 ± 0,0009 (+0,0011, 2/5 FOLDS) ET CORRÉLATION −0,006 ; LE NUL RECOUVRE L'OBSERVÉ |
| 11:25 | `4e8762571` | N6.3b3bis — LE MLP TORCH (ARRÊT PRÉCOCE + DROPOUT) FAIT 0,0209, CORR +0,088 : AU-DESSUS DU RIDGE (0,0183) ET DU NUL (0,0168) ; LE NÉGATIF NUMPY ÉTAIT EN PARTIE UN ARTEFACT |
| 12:12 | `09e1f1c77` | N6.3b4 — LA LECTURE PAR TOKEN N'AJOUTE PAS : SOMME 0,0384 (CORR +0,078), ATTENTION 0,0375 (+0,068), SOUS LE RIDGE (+0,111) ; LE NUL 0,0285 INVALIDE LE MRR |
| 13:14 | `460ac2d32` | N6.3a — LE LEXIQUE CONSOLIDÉ : ARTEFACT 0,86 Mo (FLOAT16, SHA256, Ȳ, 4 REFUS), JEU 30 K CACHÉ, 5 FOLDS (CORR 0,342 ; RIDGE λ=1 MRR 0,0141 = 84× LE HASARD), TRANSFERT VERNE 0,220 CONTRE 0,067 ; FUITE DU JSON CORRIGÉE |
| 13:27 | `2680ff9fe` | N6.3e3 — LE RIDGE EST SIGNIFICATIF SUR LE 30 K : 0,01486 CONTRE UN NUL DE 0,00136 (HASARD 0,00017), p 0,032 ; LA CONSOLIDATION DU LEXIQUE A SON CONTRÔLE COMPLET |
| 13:31 | `d581e1b67` | N6.3a — LA PORTE LEXIQUE : L'INSTRUMENT V14 EST INTÈGRE (ARTEFACT, CACHE, MÉTRIQUES, CORRUPTION REFUSÉE) ; 96 PORTES |
| 15:39 | `9578a2868` | ÉTAT — PASSE COMPLÈTE DU 28/11 : 96 PORTES, 94 VERTES, 2 ROUGES TOLÉRÉES (indice, melange) ; porte-lexique VERTE ; LE LEXIQUE EST CONSOLIDÉ |

## Le récit de la journée (écrit à la main)

<!-- notes -->
**La nuit du 27 au 28/11 — N6, les trois mondes.** La session autonome a livré quatre résultats
mesurés et committés, puis la passe complète des portes.

1. **N6.3c — le lexique V14 français élargi** (30 000 paires FR/EN filtrées) : couverture **90,4 %**
   (contre 57,4 %), corrélation **0,346**, MRR **2,3×** le hasard, **p 0,010** ; mais les top mots
   sont des **noms** — le grand corpus achète la statistique, pas le sens.
2. **N6.3e — le ridge** : le retrieval **triple** (MRR 0,0288 contre 0,0094 au centroïde) ; le profil
   ne change pas (0,342).
3. **N6.3b — le chef `v14`** : négatif (MRR 0,0169 contre 0,0219 au lexique, p 0,317) ;
   **N6.3b2** : la lecture `mots` (fins de mots) est la meilleure ; **la validation 5 folds** tempère
   (0,0183 ± 0,0009, l'avantage sur `z` est dans le bruit ; le lexique gagne 0,0262 ± 0,0027).
4. **N6.4 — le bloc `preuve`** : 42/42, 36/36, rejeu 42/42, 4,27 ms.
5. **N6.6 — le banc à trois colonnes** et **N6.6c — la porte RSN** : le moteur refuse un sens invalide
   (4/4, code 3) ; `porte-rsn` est **verte** dans la passe complète.

**La passe de 5 h** : **95 portes**, **93/95**, les 2 rouges (`indice`, `melange`) sont **tolérées**
par `references-non-regression.md` ; `vision` verte (564 s) ; `registre work/portes-1128-05h00/`.

**La conclusion honnête** : le modèle ne bat pas le lexique, mais la **lecture** qui marche est
identifiée (`mots`), le **flou** est calibré (τ_haut 0,01) et la **porte** du format tient. Le
programme N6 a ses trois colonnes, son banc, et un maillon faible nommé.

**N6.6e — la composition exécutée (8 h 30).** Le banc disait la pièce manquante : la composition
n'était pas exécutée. Elle l'est : `tools/compose_sens.py` fait traverser un texte par les trois
mondes — le corps exact (produit, hash), les degrés et le statut Ł3 (τ = 0,01), puis la porte qui
valide. **8/8 contrôles** : même produit sur le mélange, hash différent, corruption refusée
(`RSN_HASH`), non-sens inconnu. Sur l'article 3 (couverture 0,5), **5 atomes** restent `inconnu` —
l'absence n'est pas certifiée. La composition tourne **sans** le chef du natif ; c'est l'instrument
qui la porte, et le chef (N6.3b3) la remplacera.

**N6.3e2 — le filtre de noms (8 h 35).** La limite nommée du lexique (« les noms dominent ») est
close par un **négatif** : retirer les mots capitalisés hors début de phrase **baisse** le MRR
(0,0243 contre 0,0262, dans 4 folds sur 4) — les noms portent du signal de paire. La normalisation
par la longueur est marginale (0,0275, dans le bruit). Et les noms ne sont que **6/84** des top-6 :
le « les noms dominent » décrivait les extrêmes. Le levier reste le ridge (0,0288).

**N6.3e3 — le contrôle du ridge (8 h 45).** Le ridge du lexique a son contrôle : MRR **0,0256** sur
2 000 paires, nul (30 permutations) **0,0158 ± 0,0021** — le **hasard** (0,0164) —, observé au-dessus du
maximum du nul, **p 0,032**. Le signal vient de l'appariement, pas de la structure des comptes. La
limite nommée de N6.3e est close ; reste la parité Rust de la porte RSN.

**N6.6d — la brique SHA-256 du Rust (8 h 55).** `drave-core` est std-seul : la parité de la porte RSN
demande des briques pures. La première est en place : un SHA-256 FIPS 180-4, **4/4** vecteurs NIST
(dont la frontière de bloc à 1 000 octets), et sur le corps canonique d'un vrai document RSN le
**même hash** que le codec Python et que `sha256sum` (`4cfe5c19…`). Restent le grand entier (le
produit de premiers), le JSON canonique et les 12 refus.

**N6.6d — les trois briques de la parité Rust (8 h 58).** Après le SHA-256, le **JSON canonique**
(identique à `json.dumps` sur le document 1) et le **grand entier** (produit de premiers, 11 et 32
chiffres, identiques à Python). `cargo test --release rsn` : 4/4. La contrainte std-seul est tenue.
Restent les refus de corps, le parseur JSON et la porte complète.

**N6.6d — les refus de corps (9 h 02).** La porte Rust a ses cinq refus de corps : `RSN_ATOME`,
`RSN_ORDRE`, `RSN_NIVEAUX`, `RSN_HASH`, `RSN_PRODUIT` — code **3**, `REFUS RSN : <CODES>`, avec
`--attendu <sha256>` et `--produit <produit>`. `cargo test --release rsn` : **7/7** ; sur le document
1, le valide passe (code 0), le hash faux et le produit faux sont refusés (code 3). Restent les refus
de document (le parseur JSON) et la porte complète.

**N6.6d — le codec Rust à parité 12/12 (9 h 12).** Le parseur JSON pur std, les six clés, le format, la
version, la fuite, le hash et le produit : `drave --rsn-doc` rend **les mêmes codes que le codec
Python sur les 12 cas** (code 3 pour les refus), et `cargo test --release rsn` passe **9/9**.
Restent l'intégration de l'option `--rsn` au chemin du moteur et la porte `porte-rsn` côté Rust.

**N6.6d — la porte couvre les deux codecs (9 h 15).** `porte-rsn` passe à **5 cas** : le document
valide (le moteur tourne), le hash faux (code 3), le fichier absent, le fichier illisible, et le
**codec Rust** (`--rsn-doc`) qui refuse le même document (code 3, `RSN_HASH`) et accepte le valide.
La parité des deux codecs est vérifiée à la porte ; reste l'option `--rsn` sur l'inférence Rust.

**N6.6d — la parité est close (9 h 18).** L'option `--rsn` du moteur Rust valide le document **avant**
tout chargement : `REFUS RSN : RSN_HASH` (code 3) sur un document corrompu, `RSN VALIDE` et l'identité
sur un valide, le drapeau retiré pour que le parseur d'options ne le signale pas. `porte-rsn` passe à
**6 cas** (le codec et le moteur Rust). La parité Rust de la porte RSN est **close** : 3 briques
bit-exactes, 11 codes, 12/12 cas, 6/6 à la porte.

**N6.3b3 — le chef non linéaire est négatif (11 h 08).** Le MLP numpy (384→64→14) sur la lecture
`mots` fait MRR **0,0193 ± 0,0037** contre **0,0183 ± 0,0009** au ridge (+0,0011 ± 0,0033, 2/5
folds) — un match nul — et sa **corrélation centrée est −0,006** : il n'apprend pas le profil des
atomes. Son nul (cibles mélangées) recouvre l'observé. La leçon : ce n'est pas la non-linéarité qui
manque, c'est le signal ; la suite est une autre lecture, pas un plus gros MLP.

**N6.3b3bis — le MLP torch (11 h 25).** Torch installé (2.15 CPU, venv `work/venv-torch`), le MLP
refait avec **arrêt précoce** et **dropout** : **0,0209 ± 0,0029**, corr **+0,088**, au-dessus du
ridge (0,0183) et du nul (0,0168, proche du hasard). Le négatif numpy (corr 0) était **en partie un
artefact d'implémentation**. Le lexique reste devant (0,0262). La leçon : une non-linéarité mal
réglée ne paie pas ; bien réglée, elle extrait un peu.

**N6.3b4 — la lecture par token n'ajoute pas (12 h 15).** Torch installé, le chef par mot (somme
0,0384, corr +0,078 ; attention 0,0375, +0,068) reste **sous** le ridge (0,111) et le MLP torch
(0,088) ; le **nul à 0,0285** (5,7× le hasard) montre que le MRR récompense une prédiction lisse —
la corrélation est le seul juge. Le lexique (0,0451, +0,147) reste devant. La leçon : le plafond est
l'information, pas la lecture ; la suite est un modèle plus grand ou une autre annotation.

**Le lexique consolidé (13 h 15).** Artefact **0,86 Mo** (float16, sha256, Ȳ, 4 refus), jeu 30 k caché
(cibles empreintées), **5 folds** : centroïde corr **0,342**, ridge λ=1 corr **0,340** et MRR **0,0141**
(**84×** le hasard) ; **transfert Verne** : **0,220** contre 0,067 pour la constante (68 % de
couverture), et le Verne en domaine (700 paires) fait **moins bien** (0,157) — la **taille bat le
domaine**. Une **fuite** a été trouvée : le JSON sauvegardé est le centroïde plein (le bloc « top
mots » écrase le vocabulaire) ; l'éval honnête est le 5 folds (procédé) + Verne (artefact).

**Le contrôle du ridge sur le 30 k (13 h 28).** Observé **0,01486** (corr +0,342), nul (30
permutations) **0,00136 ± 0,00016**, **p = 0,032** : le signal de l'appariement est 8,7× le maximum
du nul, 87× le hasard. La consolidation du lexique a son contrôle complet : artefact, cache, 5 folds,
λ=1, transfert Verne, permutation.

**La porte lexique (13 h 35).** Le lexique consolidé a sa **porte** : `porte-lexique` vérifie l'artefact
(sha256, forme, version, Ȳ), l'autotest du codec (4/4), le cache 30 k (les sha256), les métriques clés
au-dessus de leurs seuils (centroïde 0,342 ; ridge 0,0141 ; p 0,032 ; transfert 0,220), et refuse un
artefact **corrompu** (`LEX_SHA256`). 5/5. Le dépôt passe à **96 portes** ; la passe complète est
lancée avant 16 h.

**La passe complète du 28/11 (15 h 39).** **96 portes**, **94 vertes**, **2 rouges tolérées**
(`indice`, `melange`) ; la nouvelle **`porte-lexique` est verte** (artefact vérifié, autotest 4/4,
cache empreinté, métriques au-dessus des seuils, corruption refusée). `vision` verte (564 s).
Journaux : `work/portes-1128-13h34/`.
<!-- /notes -->
