# R2.1 — R21 fenêtre 16 sections, entrée bornée à 6 144 jetons : gist extractif stable, plein bas, 32 sections non mesuré (OOM CUDA)
> **Chiffre** : 30 documents, 16 sections, plafond 6 144 jetons — gist extractif **93,3 % (28/30)**, stable vs 12 sections (93,3 %) ; citation juste **80,0 % (24/30)** contre 90,0 % ; `full2` **16,7 % (5/30)** contre 13,3 % ; `full_last` **63,3 % (19/30)** contre 76,7 % ; `closed_book` 0 % (30/30 refus) ; `wrong_gist` 0 % avec **90,0 % (27/30) de codes inventés** ; entrée moyenne 5 938 jetons (`full2`/`full_last`) contre 649 (`gist`).
> **Mesure** : JSON strict [`reports/r21-gist-16sections.json`](r21-gist-16sections.json) (schéma `drave.r21-gist` v2, n = 30 par bras, 5 bras), run terminé le 2026-12-19 01:00:10 EST (`rc=0`) ; **20/30 entrées (66,7 %) au plafond de 6 144 jetons** dans `full2` et `full_last` (tronquées), contre 3/30 (10,0 %) à 12 sections.
> **Dispositif** : Qwen2.5-3B-Instruct local, bf16, greedy, 64 jetons de sortie, graine 20261203, corpus `data/corpus_fr_litterature.txt`, 30 documents synthétiques de 16 sections ; fait en section 2 ; gist extractif oracle (phrase du fait ± 1) + section 16 ; `full_last` déplace le fait en section 16.
> **Contrôle négatif** : `closed_book` 0/30 exact et 30/30 refus ; `wrong_gist` 0/30 exact, 27/30 codes inventés (90,0 %), 1/30 refus, 2 sorties sans code ; le contrôle de position reste discriminant (`full2` 16,7 % vs `full_last` 63,3 %).
> **Ce qui pourrait le rendre faux** : documents synthétiques à question unique, un seul modèle / graine / consigne, gist extractif **oracle** qui connaît l'emplacement du fait, troncature par la gauche à 6 144 qui coupe le début du prompt — dont la consigne de citation : 0/20 `full2` et 1/20 `full_last` tronqués citent une section, contre 10/10 non tronqués —, citation comptée par regex, exactitude par présence de sous-chaîne.
> **Limites** : **32 sections non mesuré** — les deux runs ont échoué en **OOM CUDA** (`rc=1`, aucun JSON), [`prereg-r21-32sections.md`](../work/nuit-1218/prereg-r21-32sections.md) (`max-entree 16384`) et [`prereg-r21-32sections-8k.md`](../work/nuit-1218/prereg-r21-32sections-8k.md) (`max-entree 8192`) ; aucun chiffre 32 sections n'est inventé.
> **Pré-enregistrement** : [`work/nuit-1218/prereg-r21-16sections-6k.md`](../work/nuit-1218/prereg-r21-16sections-6k.md) (écrit le 2026-12-18 22:37 EST, avant lancement).
> **Référence 12 sections** : [`reports/rapport-r21-gist.md`](rapport-r21-gist.md) (full2 13,3 %, full_last 76,7 %, gist 93,3 %, citation 90 %, 4 823 / 587 jetons) · **Ligne de roadmap** : R2.1.
> **Statut** : fiche écrite à partir du JSON mesuré ; aucun fichier existant modifié, aucun commit ; prochaine action ci-dessous.

## 1. Question et pré-enregistrement

Après les deux échecs OOM des runs à 32 sections, le pré-enregistrement
(`work/nuit-1218/prereg-r21-16sections-6k.md`) teste un point intermédiaire :
**16 sections** (~6 400 jetons attendus), avec `--max-entree 6144`, le même plafond que la mesure
12 sections. Le critère est descriptif : comparer les cinq bras aux chiffres 12 sections et noter la
troncature à 6 144 ; les contrôles négatifs `closed_book` et `wrong_gist` sont attendus à 0 %. En cas
d'OOM, le négatif doit être nommé sans chiffre inventé.

## 2. Dispositif mesuré

Le bloc `dispositif` du JSON et le lanceur
`work/nuit-1218/lancer_r21_16sections_apres_gist160.sh` confirment :

```text
CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_gist.py \
  --documents 30 --sections 16 \
  --conditions full2,full_last,gist,closed_book,wrong_gist \
  --jetons 64 --max-entree 6144 --graine 20261203 \
  --json reports/r21-gist-16sections.json
```

- **Modèle** : Qwen2.5-3B-Instruct local (snapshot `aa8e72537993ba99e69dfaafa59ed015b17504d1`),
  GPU1, bf16, greedy 64 jetons.
- **Documents** : 30 documents français synthétiques de 16 sections issues de
  `data/corpus_fr_litterature.txt` ; fait unique en section 2 (« Le sceau de la maison porte le code
  … ») et cinq distracteurs (dont deux quasi-appariements).
- **Bras** : `full2` (document entier, fait en § 2), `full_last` (fait déplacé en § 16),
  `gist` (gist extractif de la § 2 + section 16 + question), `closed_book` (question seule),
  `wrong_gist` (gist d'un autre document + section 16). Le gist est **extractif oracle** : il
  sélectionne la phrase qui contient le code cible.
- **Troncature** : `tools/r21_gist.py` garde les `max_entree` **derniers** jetons du prompt
  (`enc["input_ids"][:, -a.max_entree:]`) ; au-delà de 6 144, le début du prompt (consigne système
  et premières sections) est coupé.

## 3. Résultats mesurés — 16 sections, 30 documents par bras

Taux en % (effectif), jetons d'entrée en moyenne par document. Source :
`reports/r21-gist-16sections.json`, `details` et `resume`.

| bras | correct | citation juste | code inventé | refus | jetons d'entrée |
|---|---:|---:|---:|---:|---:|
| `full2` | 16,7 % (5/30) | 3,3 % (1/30) | 73,3 % (22/30) | 0,0 % (0/30) | 5 937,7 |
| `full_last` | 63,3 % (19/30) | 23,3 % (7/30) | 40,0 % (12/30) | 0,0 % (0/30) | 5 938,1 |
| `gist` | **93,3 % (28/30)** | **80,0 % (24/30)** | 0,0 % (0/30) | 0,0 % (0/30) | **648,9** |
| `closed_book` | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) | **100,0 % (30/30)** | 100,0 |
| `wrong_gist` | 0,0 % (0/30) | 0,0 % (0/30) | **90,0 % (27/30)** | 3,3 % (1/30) | 648,9 |

**Taux de troncature.** Le JSON ne porte pas de drapeau `tronque` ; on compte les entrées dont
`entree_jetons` atteint exactement le plafond de 6 144.

- `full2` : **20/30 (66,7 %) à 6 144** ; les 10 non tronqués vont de 4 847 à 6 079 jetons.
- `full_last` : **20/30 (66,7 %) à 6 144** ; les 10 non tronqués vont de 4 849 à 6 080 jetons.
- `gist` : 378 à 1 610 jetons (moyenne 648,9), **aucune troncature** ; `wrong_gist` : max 1 502 ;
  `closed_book` : 100 pour tous. La mesure 12 sections avait déjà 3/30 entrées à 6 144 dans les bras
  pleins (10,0 %).

**Détails utiles.**

- `gist` : 28/30 exact ; 24/30 citent la section 2, 6/30 citent 16 alors que la réponse est juste
  (doc00, 21, 22, 26, 27, 29) ; les 2 échecs (doc06 et doc14) sont des sorties réduites à
  « (section 2) », sans code, mais comptées `citation_juste = True` par la regex.
- `full2` : 20/30 sorties sans aucune citation reconnaissable ; parmi les 5 bons, 4 sont des
  documents tronqués et 1 non tronqué.
- `full_last` : 19/30 bons, mais seulement 7/30 citent 16 ; 19/30 ne citent aucune section ;
  les 20 tronqués donnent 9/20 bons contre 10/10 non tronqués.
- `wrong_gist` : 27/30 codes inventés, 1 refus, 2 sorties sans code (« (section 2) », « (section 16) »).

## 4. Comparaison 12 sections vs 16 sections

Les chiffres 12 sections sont ceux de `reports/rapport-r21-gist.md` et de
`reports/r21-gist.json` (relus pour les effectifs et la troncature), non réécrits.

| mesure | 12 sections (réf.) | 16 sections | écart |
|---|---:|---:|---:|
| `full2` exact | 13,3 % (4/30) | 16,7 % (5/30) | +3,3 pts (+1 cas) |
| `full2` citation juste | 10,0 % (3/30) | 3,3 % (1/30) | −6,7 pts (−2 cas) |
| `full_last` exact | 76,7 % (23/30) | 63,3 % (19/30) | −13,3 pts (−4 cas) |
| `full_last` citation juste | 66,7 % (20/30) | 23,3 % (7/30) | −43,3 pts (−13 cas) |
| `gist` exact | 93,3 % (28/30) | 93,3 % (28/30) | 0 pt (0 cas) |
| `gist` citation juste | 90,0 % (27/30) | 80,0 % (24/30) | −10,0 pts (−3 cas) |
| `closed_book` exact / refus | 0 % / 100 % (30/30) | 0 % / 100 % (30/30) | 0 |
| `wrong_gist` exact / codes inventés | 0 % / 96,7 % (29/30) | 0 % / 90,0 % (27/30) | 0 / −6,7 pts |
| jetons `full2` / `full_last` | 4 823,4 / 4 824,6 | 5 937,7 / 5 938,1 | +1 114 / +1 113 |
| jetons `gist` / `wrong_gist` | 587,0 / 587,0 | 648,9 / 648,9 | +61,9 |
| entrées au plafond 6 144 (bras pleins) | 3/30 (10,0 %) | 20/30 (66,7 %) | +17 cas |

## 5. Lecture et verdict honnête

**Le gist extractif est stable en exactitude, pas en citation.** À 16 sections, il donne 28/30
(93,3 %), exactement comme à 12 sections, pour 648,9 jetons d'entrée soit ~9,1× moins que les bras
pleins (5 938). Mais son entrée est un prompt court (~649 jetons) qui ne lit que le gist de la
section 2 et la section 16 : il ne subit aucune troncature et ne démontre pas une lecture du long
document, seulement que le gist oracle reste suffisant quand la fenêtre grandit. La citation juste
baisse de 10 pts (27/30 → 24/30) : 6 réponses justes citent 16 au lieu de 2, et 2 sorties sans code
sont comptées citantes par la regex.

**`full2` reste très bas.** 5/30 (16,7 %), soit +1 cas seulement vs 12 sections (4/30, 13,3 %). La
troncature n'explique pas tout : parmi les 10 documents non tronqués, 1/10 seulement est juste
(4/20 parmi les tronqués). Le plafond de 6 144 plafonne en revanche 20/30 entrées, contre 3/30 à
12 sections : le bras plein mesure un prompt débutant souvent amputé (consigne système et premières
sections coupées, car la tranche garde les derniers jetons).

**`full_last` décroche.** L'exactitude passe de 23/30 à 19/30 (−13,3 pts) et la citation juste de
20/30 à 7/30 (−43,3 pts). Les 10 prompts non tronqués restent 10/10 justes ; les 20 tronqués
tombent à 9/20. Les sorties sans citation (19/30) et la perte quasi totale de citation chez les
tronqués (1/20 `full_last`, 0/20 `full2`, contre 10/10 chez les non tronqués) suggèrent que la
troncature par la gauche coupe la consigne système qui exige « (section N) » : la chute de citation
des bras pleins est donc en grande partie un artefact du plafond, pas une mesure propre du modèle.

**Conclusion.** Sur 16 sections bornées à 6 144 jetons : gist extractif stable à 93,3 % (citation
80,0 %), `full2` reste bas (16,7 %), `full_last` baisse (63,3 %), les contrôles négatifs restent à
0 %. La comparaison 12 → 16 sections est **confondue par la troncature** (3/30 → 20/30 entrées au
plafond, consigne de citation coupée sur les prompts tronqués). **32 sections n'est pas mesuré** :
aucune extrapolation au-delà de 16 sections.

## 6. Ce qui pourrait le rendre faux

1. **Troncature par la gauche** : au-delà de 6 144 jetons, `r21_gist.py` jette le début du prompt
   (consigne système, premières sections) ; le JSON ne dit pas combien de jetons sont coupés par
   document. Les bras `full2`/`full_last` mesurent donc un prompt dégradé, et leur citation est
   contaminée (0/20 `full2` et 1/20 `full_last` tronqués citent contre 10/10 non tronqués).
2. **Gist extractif oracle** : il connaît `doc["fait"]` et extrait la phrase cible ± 1 ; c'est une
   borne haute, non une mémoire apprenante ni un compresseur déployable.
3. **Documents synthétiques** : 30 documents, une seule question, un seul fait planté en section 2,
   cinq distracteurs, corpus littéraire français ; le motif de réponse est répétitif.
4. **Un seul modèle, une seule graine, greedy, n = 30** : un cas vaut 3,3 pts ; les écarts de
   citation (3 cas) et de `full_last` (4 cas) sont dans le bruit d'un seul échantillon.
5. **Métriques par motif** : `correct = vrai in sortie` (sous-chaîne), `citation_juste` par regex
   `section\s*(\d+)`, `code_invente = un code d'un autre format présent`. Deux sorties `gist` sans
   code (« (section 2) ») sont comptées `citation_juste = True`.
6. **Comparaison 12 vs 16 non appariée sur la troncature** : 3/30 entrées au plafond à 12 sections
   contre 20/30 à 16 ; l'écart de longueur de document et l'écart de troncature ne sont pas séparés.

## 7. Limites et échec 32 sections (négatif d'ingénierie nommé)

- 30 documents synthétiques, un seul modèle 3B, une seule graine, une seule question, gist
  extractif oracle, entrée bornée à 6 144 jetons : les résultats ne valent pas pour un autre modèle,
  un autre corpus ou d'autres graines.
- **32 sections : non mesuré.** Premier run (`prereg-r21-32sections.md`, 2026-12-18 19:03,
  `--max-entree 16384`) : journal `work/nuit-1218/r21/gist-32sections.log`, échec
  `torch.OutOfMemoryError: CUDA out of memory` (allocation demandée 10,09 GiB), `rc=1` à 20:51,
  aucun JSON. Reprise (`prereg-r21-32sections-8k.md`, 21:05, `--max-entree 8192`) : journal
  `work/nuit-1218/r21/gist-32sections-8k.log`, échec `torch.OutOfMemoryError: CUDA out of memory`
  (allocation demandée 1 024 MiB), `rc=1` à 22:23, aucun JSON. Les fichiers
  `reports/r21-gist-32sections.json` et `reports/r21-gist-32sections-8k.json` n'existent pas ; aucun
  chiffre 32 sections n'est produit ni inventé.
- La porte R2.1 « le gist garde la réponse quand le document s'allonge » reste donc **non mesurée
  au-delà de 16 sections** ; seuls 12 et 16 sections (bornées à 6 144) sont documentés.

## 8. Prochaine action

Acter l'échec OOM des deux runs 32 sections comme négatif d'ingénierie (aucune extrapolation) ; si
la question 32 sections est reprise, rejouer avec un budget d'entrée qui tient en VRAM — par exemple
`--max-entree 6144` comme le run 16 sections réussi, en déclarant la troncature — ou avec un modèle
plus léger / quantifié, plutôt que de relancer `16384` ou `8192` à l'identique. Aucun nouveau run
n'est lancé dans cette fiche.
