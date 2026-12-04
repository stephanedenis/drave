# Session 96ee5b99 — Chantier préféré en recherche fondamentale

> **Journaux :** [le jour](../../2026-12-04/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `96ee5b99-240c-4029-b384-2af3e23e55f6` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-04 00:07 |
| Durée | 0.2 h |
| Tours | 2 |
| Messages | 59 |
| Appels d'outils | 75 |
| Fichiers touchés | 0 |
| Commandes | 57 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — au niveau de la recherche fondamentale, quel serait ton chantier préféré?

**Tour 2** — Relis de façon adverse les cinq fiches écrites cette nuit et leurs JSON, dans /home/stephane/Data13TB/stephane/GitHub/Qtrinet :  1. `reports/rapport-memoire-horizon.md` + `reports/memoire-horizon.json` + `reports/memoire-horizon/` 2. `reports/rapport-memoire-scala.md` + `reports/memoire-scala.json` + `reports/memoire-scala/` 3. `reports/rapport-r21-gist.md` + `reports/r21-gist.json` + `reports/r21 … [1947 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — au niveau de la recherche fondamentale, quel serait ton chantier préféré?

*11 appels d'outils.* Actions notables :

- read
- grep
- bash — List theory docs
- bash — Check sizes of theory and report files

**Synthèse produite :**

⏵ Answering with the one line I would open, and why

Si je devais choisir un seul chantier de recherche fondamentale, ce serait **la mémoire de travail — R2.1, et la question qu'elle cache : pourquoi un réseau n'apprend-il pas ce qu'il sait lire ?**

C'est le seul endroit du dépôt où un négatif et un positif tiennent dans le même tableau 2×2, et où le négatif est total ([fiche](../../reports/rapport-memoire-travail-n5.md)) :

| | sans tampon | avec tampon |
|---|---:|---:|
| gelé (sonde seule) | −1,091 | **+0,879** |
| entraîné (LoRA rang 8) | −2,773 | **+0,964** |
| contrôle : cibles mélangées | −2,855 | −0,887 |

Le présent reste lisible partout (+0,99) : le protocole ne fuit pas. Le passé, lui, n'est lisible que si on l'**écrit dans l'entrée** ; et l'entraînement du réseau ne fait pas mieux que le contrôle à cibles mélangées. Le tampon lu directement vaut **1,000 pour zéro paire**. La formule de la fiche est exacte : le réseau apprend à **lire** une mémoire, il n'apprend pas à **être** une mémoire.

Pourquoi c'est de la recherche fondamentale et pas du réglage : ce n'est ni « il manque des paramètres » ni « il manque des données ». C'est une question sur ce que la descente de gradient **sélectionne** — elle prend la feature prédictive la moins chère (le présent) et n'a aucune raison d'aller chercher un signal à huit pas, même quand ce signal est linéairement décodable. C'est la version mesurable du *shortcut learning*, et c'est le même mécanisme qui explique trois autres négatifs : R0.4 (survol), R0.5 (routeur), B12.10 (M4 seul = 0). S'il n'y a qu'un mécanisme, on ne le paie pas trois fois.

Et il est presque gratuit : le tampon et l'outil existent (`tools/memoire_travail.py`), pas de GPU, pas de corpus. Le programme que j'ouvrirais, dans cet ordre :

1. **la courbe en k** (1, 2, 4, 8, 16) — si k=2 s'apprend et k=8 non, la thèse passe de « la mémoire est une structure » à « l'horizon est court » ; ce n'est pas la même théorie, et la fiche le réclame déjà (§4) ;
2. **un LoRA sur les dernières couches seulement** — si la mémoire s'apprend là, l'échec est une profondeur d'optimisation, pas une architecture ;
3. **le test en génération**, pas seulement en R² de sonde — le miroir entrée/sortie : est-ce que le tampon change une réponse, ou seulement une lecture ?

Contrôles obligatoires : cibles mélangées, témoin avenir, même budget, plusieurs graines. **Ce qui le réfuterait** : un tampon qui ne fait rien gagner en génération — la mémoire serait alors un arte
… [836 caractères tronqués]

### Tour 2 — Relis de façon adverse les cinq fiches écrites cette nuit et leurs JSON, dans /home/stephane/Data13TB/stephane/GitHub/Qt … [2227 caractères tronqués]

*64 appels d'outils.* Actions notables :

- bash — List the ten target files and two directories
- bash — Count lines and bytes of target files
- read
- bash — Read two raw horizon seed files
- bash — Read raw k1, tampon, debut4 and fin4 seed files
- bash — Aggregate all horizon raw runs by condition
- bash — Read raw scala seed files
- bash — Aggregate scala raw runs by condition
- bash — Check present R2 and search for embedding norms
- bash — Inspect memoire_courbe tool for device claims
- bash — Inspect memoire_courbe for norms and signal
- bash — Inspect r21 gist JSON structure
- bash — Print r21 gist resume and details keys
- bash — Inspect one r21 detail record
- … et 43 autres

**Synthèse produite :**

⏵ Delivering the adversarial review report

**Préambule.** Revue faite sur les versions courantes : `rapport-memoire-horizon.md` (mtime 00:08), `memoire-scala.md` (00:00), `rapport-r21-gist.md` (00:12), `rapport-sonde-atomes-3b.md` (22:55), `rapport-pont-dhatu-v14-fr.md` (22:58). ⚠️ Les deux premiers fichiers ont été modifiés **pendant** la revue — les chiffres ci-dessous sont contre les versions actuelles. Aucun fichier modifié, aucun commit. Les 25 liens relatifs des cinq fiches résolvent ; les tableaux markdown ont un nombre de cellules constant partout (d).

\## (a) Faux

1. **horizon §2, l. 59** : « R² −0,32, r +0,64 » → JSON k=2/24 couches : **−0,2611 / +0,5926** (l'en-tête dit −0,26/+0,59). Corriger en −0,26 / +0,59.
2. **horizon §3, l. 77** : « z_r reste au-dessus de 2 à k=8 » → tableau **+1,9** ; JSON `z_r_gele` 1,878, `z_r_entraine` 1,890 ; (0,0835−0,0072)/0,0409 = 1,87. Écrire « z_r ≈ 1,9, sous 2 ».
3. **horizon §5, l. 107** : « une graine à 0,38 » → bruts tampon entraîné r = **0,960 / 0,6445 / 0,9518** ; aucune à 0,38 (0,3742 est le 3B gain 2,4 de la scala). Corriger en « une graine à 0,64 » ; « dégrade » = en moyenne (0,852 vs 0,945), 2 graines sur 3.
4. **scala §4, l. 65** : « écart-type trois fois plus petit » → JSON **0,0785/0,0115 = 6,8×**. Corriger en « sept fois ».
5. **scala §4, l. 71** : « variance plus grande (0,27 contre 0,19) » → JSON **3B k=2 0,3137 ; 0,5B bf16 0,2226** (fp32 0,1855). Corriger en « 0,31 contre 0,22 » (bf16), ou dire fp32.
6. **scala l. 19** : « le présent (0,98–0,99 partout) » → 3B gain 1,0 : `gele_present` R² **0,759–0,906**, `gele_present_r` **0,929–0,964**. Seuls le 0,5B (0,979–0,985 / 0,992–0,994) et le 3B gain 2,4 (0,971–0,983 / 0,989–0,992) sont à 0,98–0,99. Corriger : « 0,98–0,99 pour le 0,5B et le 3B gain 2,4 ; 0,93–0,96 (r) pour le 3B gain 1,0 ».
7. **scala §4, l. 69-71** : « k=2 moins bien (0,601 contre 0,791) » → 0,791 est le **0,5B fp32** (N5-k) ; le contrôle **bf16 apparié** est **0,6139** (table). Corriger : 0,6012 (3B bf16) contre 0,6139 (0,5B bf16) = parité ; 0,791 est hors précision.
8. **sonde l. 6, 65, 79, 112** : « 500 regroupements / 500 tirages » → `sonde-atomes-3b-table.json` : `tirages` **400** ; p min 0,0025 = 1/401 ; la commande de reproduction dit `--tirages 400`. Corriger en 400.
9. **sonde §4bis, l. 77** : « p 0,003–0,020 » + « tendance monotone » → **A/L24 p 0,0549** (>0,020) ; R² non monotone (A 0,207→0,112→0,077→0,216→0,142 ; B 0,162→0,130→0,161→0,239→0,164). Corriger : « p 0,0025–0,0
… [5182 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** List theory docs
- **T1** Check sizes of theory and report files
- **T2** List the ten target files and two directories
- **T2** Count lines and bytes of target files
- **T2** Read two raw horizon seed files
- **T2** Read raw k1, tampon, debut4 and fin4 seed files
- **T2** Aggregate all horizon raw runs by condition
- **T2** Read raw scala seed files
- **T2** Aggregate scala raw runs by condition
- **T2** Check present R2 and search for embedding norms
- **T2** Inspect memoire_courbe tool for device claims
- **T2** Inspect memoire_courbe for norms and signal
- **T2** Inspect r21 gist JSON structure
- **T2** Print r21 gist resume and details keys
- **T2** Inspect one r21 detail record
- **T2** Read r21 gist tool header
- **T2** Recompute r21 rates from details vs resume
- **T2** Check dtype, greedy and token claims in tool
- **T2** Read r21 gist placement and scoring code
- **T2** Check KX-482 and sample outputs
- **T2** Reconstruct planted codes from tool seed
- **T2** Classify invented codes by distractor type
- **T2** Inspect sonde JSON top-level structure
- **T2** Inspect table JSON structure
- **T2** Print sonde resume, controles, dispositif
- **T2** Print full sonde curve by layer/cible/lecture
- **T2** Print all table-control entries
- **T2** Check best point sd, ranges and per-atom values
- **T2** Print B/7/L30 record fully
- **T2** Print controles including decale at L30
- **T2** Search for length control and model info
- **T2** Print sensitivity grid
- **T2** Check all decale p values by layer
- **T2** Check per-atom positivity claims across layers
- **T2** Check whether length control exists in tool
- **T2** Verify resume best points against curve
- **T2** Inspect pont dhatu fr JSON structure
- **T2** Print pont results, controls and sensitivities
- **T2** Compute sha256 of pont JSON and artefact
- **T2** Print absent words and type-level p
- … et 17 autres

## 4. Mesures et résultats marquants

- **T2** `"ligne": "autotest · signal : R² +0.907, p 0.001 | bruit : R² -0.107, p 0.355 → ✅",`
- **T2** `serait à ~20 %. S'ils se concentrent sur le distracteur **le plus proche de la question**, c'est un`
- **T2** `f"{c['autre']} | {c['aucun']} | {'—' if part is None else f'{part:.1%}'} |")`
- **T2** `> (r **0,593**), puis **0,125** à quatre pas et **0,084** à huit — une **décroissance**, pas une falaise ; le **LoRA** (rang 8, 6 époques, 4 séquences de 1 024 pas, toutes les`
- **T2** `Le tampon lit k=8 à **R² +0,841 ± 0,046** et **r +0,945 ± 0,023** (3 graines) : quand le passé est`
- **T2** `39:| documents | 30 × 12 sections, ~3 000 jetons | le fait est loin de la question |`
- **T2** `84:gist (0,967 contre 0,933) — mais il ne cite **jamais** (0 %) : il ne répond pas, il **recopie** un`
- **T2** `112:**76,7 %** de réponses justes. Le document fait 4 823 jetons, largement dans la fenêtre du 3B (32 k) :`
- **T2** `40:2. **14 atomes : pas de gain avec la profondeur.** A culmine à la **couche 0** (+0,110), sur la moyenne des embeddings — un sac lexical ; B culmine à la couche 6 (+0,066). La moyenne des 14 R² est `
- **T2** `79:**Réserves.** 14 tests non corrigés (7 couches × 2 sondes) : au seuil de Bonferroni 0,0036, seul le point L36/B (0,0025) passe ; l'argument est la **tendance**, pas un point. Les regroupements gard`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T2** : BEST A r2 0.2161 nul -0.1191 sd 0.0668 p 0.001 z 5.017964071856287 BEST B r2 0.2388 nul -0.1181 sd 0.0664 p 0.001 z 5.375 nul range all -0.1236 -0.0578 sd range 0.045 0.084 nul range moyenne -0.1217 -

