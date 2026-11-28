# 2026-11-27 — Campagnes et mesures

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (9)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 09:07 | `620af0fea` | NATIF × NIPADA — L'ÉCART MESURÉ : LE SAC V14 (0,000 SUR L'ORDRE) CONTRE z (0,94–1,05) ; LA DTP EST UN CODEC DE POSITIONS (WER IDENTIQUE, 5/5) | `en-cours.md`, `genealogie-des-langues.md`, `modele-natif.md` (+12) |
| 09:20 | `39c035976` | FICHE — L'ÉCART NATIF × NIPADA : LE VERDICT PRÉCISÉ (z RÉAGIT À L'ORDRE SANS LE DISTINGUER DU CONTENU) | `en-cours.md`, `README.md`, `distribue.md` (+9) |
| 11:37 | `9d98c11cc` | N6 — LES TROIS MONDES : LE CORPS À DEUX IDENTITÉS (SAC 8/8, ORDRE 8/8) ; LA SONDE DES ATOMES EST NÉGATIVE (p 0,067/0,334) — IL FAUT UNE CIBLE V14 FRANÇAISE | `README.md`, `en-cours.md`, `roadmap.md` (+20) |
| 16:24 | `7e4073c50` | N6 — LA CIBLE V14 FRANÇAISE (2 265 MOTS, p 0,013) ET LE BLOC PREUVE (42/42, 36/36, REJEU 42/42, 4,27 ms) ; NUIT 30 K + CHEF PROGRAMMÉE | `en-cours.md`, `roadmap.md`, `trois-mondes.md` (+22) |
| 17:29 | `2c0c037a2` | N6.3c — LE LEXIQUE 30 K : COUVERTURE 90,4 %, CORR 0,346, p 0,010 ; LES NOMS DOMINENT, L'IDF EST LA SUITE | `en-cours.md`, `README.md`, `distribue.md` (+12) |
| 17:55 | `15c1d93b4` | N6.3b — LE CHEF v14 EST NÉGATIF : MRR 0,0169 CONTRE 0,0219 AU LEXIQUE (p 0,317) ; z DILUE LE TOKEN, LA LECTURE PAR TOKEN EST LA SUITE | `en-cours.md`, `roadmap.md`, `README.md` (+13) |
| 19:00 | `753779fd4` | N6.3b2 — LA LECTURE PAR MOTS EST LA SEULE SIGNIFICATIVE (MRR 0,0190, p 0,040) ; z EST LA PIRE (0,0169, p 0,317) ; LE PORT v14 SE LIT AUX FINS DE MOTS | `en-cours.md`, `roadmap.md`, `README.md` (+14) |
| 19:04 | `04b0d81c8` | N6.6 — LE BANC À TROIS COLONNES : N (PPL 2,40, mots 0,0190), F (τ 0,01, couverture 90,4 %), M (SAC 8/8, ORDRE 8/8, PREUVE 42/42) ; LA COMPOSITION EST SPÉCIFIÉE, PAS EXÉCUTÉE (N6.6c) | `en-cours.md`, `roadmap.md`, `README.md` (+14) |
| 22:19 | `bad962372` | N6.3b2bis — LA VALIDATION 5 FOLDS TEMPÈRE : mots RESTE LA MEILLEURE LECTURE (0,0183 ± 0,0009) MAIS SON AVANTAGE SUR z EST DANS LE BRUIT ; LE LEXIQUE GAGNE (0,0262 ± 0,0027) | `en-cours.md`, `README.md`, `distribue.md` (+13) |

## Chiffres du jour

`0,0183` · `0,0009` · `0,0262` · `0,0027` · `90,4 %` · `0,0190` · `0,040` · `0,0169` · `0,317` · `0,0219` · `0,346` · `0,010`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `757b47b5-f578-4090-a0a9-84794bf7e342` — Session bloquée plusieurs heures (début 2026-11-26 17:08, 17.1 h) → [rapport](../sessions/757b47b5-f578-4090-a0a9-84794bf7e342/rapport.md) · [digest](../sessions/757b47b5-f578-4090-a0a9-84794bf7e342/digest.md)
- `868aa6c8-7570-437a-a51a-c50d37c2e49c` — Comparaison Drave natif et Panini-nipada (début 2026-11-27 08:10, 15.7 h) → [rapport](../sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/rapport.md) · [digest](../sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/README.md](../../reports/README.md)
- [reports/rapport-banc-trois-mondes.md](../../reports/rapport-banc-trois-mondes.md)
- [reports/rapport-bloc-preuve.md](../../reports/rapport-bloc-preuve.md)
- [reports/rapport-chef-v14-lectures.md](../../reports/rapport-chef-v14-lectures.md)
- [reports/rapport-chef-v14.md](../../reports/rapport-chef-v14.md)
- [reports/rapport-ecart-natif-nipada.md](../../reports/rapport-ecart-natif-nipada.md)
- [reports/rapport-rsn-atomes.md](../../reports/rapport-rsn-atomes.md)
- [reports/rapport-sonde-atomes.md](../../reports/rapport-sonde-atomes.md)
- [reports/rapport-v14-francais-30k.md](../../reports/rapport-v14-francais-30k.md)
- [reports/rapport-v14-francais.md](../../reports/rapport-v14-francais.md)

<!-- notes -->
La question du jour : **l'écart entre le modèle natif Drave et Panini-Nipada**. Le piège était de le
traiter comme un classement : les deux ne mesurent pas le même objet. Le banc a donc cherché la seule
chose commensurable — la **lecture déclarée du sens** des deux bords, sur les mêmes articles de la DUDH.

Trois résultats, dont un qui a corrigé l'intuition de départ :

1. **La signature V14 est exactement un sac** : ordre, ponctuation, casse, diacritiques, **0,000** de
   distance relative, sans variance. Ce n'est pas une découverte — c'est une propriété du projecteur —
   mais c'est ce qui rend la comparaison possible : sa lecture du sens ne contient pas l'ordre.
2. **`z` n'est pas un sac, et n'est pas une identité** : l'ordre le déplace autant qu'un autre texte
   (**0,94–1,05**), et le non-sens aussi (**0,86–0,95**). Le premier passage, sur un seul texte,
   donnait **0,60** ; les cinq articles ont tranché contre lui. À 34,3 M, sur 192 octets, `z` est une
   statistique de bas niveau, pas un canoniseur.
3. **La DTP est un codec de positions** : le WER est **identique** sur un texte mélangé (**5/5**),
   **0,183** sur la DUDH, **0,943** sur un non-sens. La restitution de Nipada ne modélise pas l'ordre :
   elle le copie. Ce n'est pas un défaut — c'est une **unité** différente de celle du générateur natif.

La conséquence est pour nous : **`z` n'est pas un canoniseur**, et la sonde de neutralité du protocole
sémantique doit inclure une **sonde d'ordre**. L'identité **exacte et ordonnée** manque aux deux bords :
c'est la prochaine mesure, pas un score.

**N6 — les trois mondes (11 h 50).** La demande : Drave doit pouvoir être le meilleur du neuronal, du
flou et du mathématique, et le natif doit intégrer Nipada et Panini. La réponse n'est pas une fusion
d'algorithmes : c'est un **contrat** où chaque monde a son port et sa garantie.

Deux mesures, dont une négative :

1. **Le corps RSN à deux identités** ([fiche](../../reports/rapport-rsn-atomes.md)). Le sac
   (`∏ p_a^{compte_a}`) est exact et **invariant** au mélange (8/8) ; le hash du corps (atomes + ordre
   + niveaux) **change** (8/8) ; les degrés restent dans l'annotation, où ils sont **invariants** au
   mélange (8/8, preuve qu'ils sont un sac). Et l'`inconnu` déclaré par la **couverture** — pas par
   l'instrument, qui a un repli morphologique et répond toujours — prédit le WER de la DTP :
   **ρ = 1,0** sur 5 articles. Le monde flou **informe**.
2. **La sonde des atomes est négative** ([fiche](../../reports/rapport-sonde-atomes.md)). `z` ne
   décode pas linéairement les 14 atomes V14 : p = 0,067 sur le texte vu, 0,334 à travers la
   traduction. Le banc, lui, retrouve un signal synthétique (R² 0,907, p 0,005) : le nul est dans la
   cible. Conséquence : le chef `v14` doit être **entraîné**, et pour l'entraîner il faut une
   **signature V14 française** — la mesure qui manque depuis J3.2.

La division du travail est écrite : le neuronal propose, le flou annote, le mathématique identifie.
Le natif n'a pas à apprendre l'identité — elle se calcule ; il apprend les **degrés** et les
**niveaux**. La prochaine action est **N6.3a** : une cible V14 dans la langue du modèle.

**N6 — le format et le flou (14 h).** Deux pièces de plus, et deux résultats.

1. **Le format RSN** ([fiche](../../reports/rapport-format-rsn.md), [spec](../../docs/implantation/format-rsn.md)).
   Le corps à deux identités devient un fichier : six clés, une canonicalisation, un produit de
   premiers, un hash. Le codec **refuse** : 12/12 refus nommés, aller-retour, 8/8 documents de la
   DUDH valides. Coût : corps 416 o (2,1–3,0× le texte), document 1 106 o, encodeur 0,036 ms,
   vérificateur 0,056 ms — **le format est gratuit, l'instrument coûte 7,8 ms**. La porte manque
   encore : le moteur ne refuse pas un `rsn` invalide (N6.6).

2. **La calibration floue** ([fiche](../../reports/rapport-flou-calibration.md)). Le degré est une
   **confiance de présence** : 0/2 922 basculements au-dessus de 0,02, 5,8 % en dessous de 0,005 →
   **τ_haut = 0,01**, mesuré. Mais l'**absence ne se certifie pas** (aucune tranche n'atteint 50 % de
   basculements) : `faux` exige la couverture. Et l'`inconnu` **ne prédit pas** l'instabilité
   (ρ = 0,19, p = 0,29) : la corrélation à 5 articles ne se généralise pas. Le flou est une garantie
   **locale**, pas générale.

3. **Un défaut de l'instrument, trouvé et contourné** : la boucle MWE du projecteur V14 n'incrémente
   pas `i` quand elle trouve une expression ; elle boucle à l'infini sur la DUDH article 26. Les
   outils désactivent les 57 MWE, et le défaut est écrit dans la fiche.

**N6 — la cible française et le bloc preuve (16 h 20).**

1. **N6.3a — une cible V14 française** ([fiche](../../reports/rapport-v14-francais.md)). Sur 1 000
   paires FR/EN d'OpenSubtitles, un lexique de **2 265** mots appris par projection parallèle :
   corrélation centrée **0,21**, MRR **0,044** contre 0,029, **p 0,013**. Le signal est faible mais
   réel ; la couverture est 57 %. ⧖ a appris le temps (`demain`, `hier`, `semaine`).
2. **N6.4 — le bloc preuve** ([fiche](../../reports/rapport-bloc-preuve.md)). Le monde mathématique a
   un contrat : **42/42** accords, **36/36** preuves altérées rejetées, rejeu **42/42**, refus nommés,
   **4,27 ms** par preuve.
3. **La nuit est programmée** (`tools/lance-nuit-27-11.sh`) : à 19 h 30, le TMX filtré (30 000
   paires), le lexique élargi, le chef `v14` sur 2 000 paires ; à 5 h, la passe complète des 94 portes.

**N6.3c — le lexique 30 k (17 h 30).** Le corpus parallèle élargi (TMX filtré, 30 000 paires) porte la
couverture de **57,4 %** à **90,4 %**, la corrélation centrée de **0,21** à **0,346**, et le MRR à
**2,3×** le hasard (**p = 0,010**, 100 permutations) ; le lexique passe à **22 999** mots. Mais les
top mots sont des **noms** (`osborne`, `mado`) : le grand corpus achète la statistique, pas le sens.
La pondération IDF est la prochaine mesure ; le chef `v14` (2 000 paires) tourne.

**N6.3b — le chef v14 est négatif (17 h 55).** Sur 2 000 paires (1 600/400), le ridge
`z(FR) → v14(EN)` fait MRR **0,0169** (p = 0,317) contre **0,0219** pour le lexique sur les mêmes
paires, et 0,0164 pour le hasard. Le chef est à peine au-dessus du hasard, en dessous de l'instrument :
`z` (la moyenne des états) dilue le token. Troisième mesure qui dit la même chose, après la sonde et
la confrontation. La suite est une autre lecture (par token, pooling appris, MLP), pas un ridge de plus.

**N6.3b2 — la lecture par mots (19 h).** Sur le même état, le même passage et les mêmes 2 000 paires,
quatre lectures donnent : `moyenne` (`z`) 0,0169 (**p 0,317**), `derniere` 0,0189 (p 0,050),
**`mots` 0,0190 (p 0,040)**, `max` 0,0176 (p 0,089) ; le lexique 0,0219. La moyenne est la **pire** ;
la fin de mot est la **seule significative** et ferme 87 % de l'écart au lexique. Conséquence de
conception : le port `v14` du natif se lit **aux fins de mots**, pas sur `z`.

**N6.6 — le banc à trois colonnes (19 h 10).** Les trois mondes sont assemblés : N (PPL 2,40, `mots`
0,0190), F (τ_haut 0,01, couverture 90,4 %), M (sac 8/8, ordre 8/8, format 12/12, preuve 42/42). Le
banc ne mesure rien : il lit les JSON et dit, colonne par colonne, la meilleure pièce, sa garantie, sa
limite. La composition est **spécifiée et outillée** (contrat RSN, trois blocs), mais **pas exécutée**
par le moteur : la porte (N6.6c) est la pièce manquante. Le maillon faible est le neuronal (le lexique
bat le modèle) ; le maillon fort est le mathématique (identités exactes, preuve).

**N6.6c — la porte RSN (19 h 15).** Le format n'était qu'un outil : le moteur ne refusait rien. Il
refuse maintenant un document RSN invalide **avant de calculer** — `RSN_HASH` pour un hash faux,
`RSN_LISIBLE` pour un fichier absent ou illisible, code **3** — et rend l'identité d'un document
valide. La porte `tools/porte-rsn.sh` tient les **4** cas, avec un contrôle positif. Le moteur Rust
n'a pas encore la parité (N6.6d).
<!-- /notes -->
