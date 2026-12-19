# R2.1 suite n° 2 — le gist appris à résumés 160 jetons (mesuré)
> **Chiffre** : sur 30 documents, le gist appris à résumés 160 jetons donne **14/30 réponses exactes (46,7 %)** contre **28/30 (93,3 %)** pour le gist extractif — perte résiduelle de **46,7 points** d'exactitude et **30,0 points** de citation juste (60,0 % contre 90,0 %), pour un coût total moyen de **1 146,7 jetons** contre 587,0 (+559,7 ; +95,3 %). La perte vs extractif reste de 46,7 pts, mais s'améliore de +40,0 pts vs le run à 64 jetons (6,7 %, 2/30).
> **Mesure** : JSON strict `reports/r21-gist-appris-160.json` (schéma `drave.r21-gist-appris`, v1, 2026-12-19), 30 documents, 12 sections, 6 bras, `--jetons-resume 160` ; fidélité S2 au code **86,7 % (26/30)** et **8/30 résumés S2 encore tronqués à 160 jetons** (26,7 % ; 8/30 aussi pour le résumé de la dernière section).
> **Dispositif** : Qwen2.5-3B-Instruct local, GPU1, bf16, greedy 0 °C, graine 20261203, 160 jetons de résumé et 64 jetons de réponse, `max_entree=6144`, deux passes (résumé puis réponse), 6 bras ; consigne de résumé « Résume en 2 phrases. Garde les entités et codes exacts. ».
> **Contrôle négatif** : `closed_book` 0/30 exact, 30/30 refus, 0 code inventé ; `wrong_gist` 0/30 exact, 12/30 (40,0 %) codes inventés, 13/30 (43,3 %) refus. Le JSON porte bien n = 30 par bras (0/30 exact et 30/30 refus pour `closed_book` ; pas de dénominateur 60).
> **Ce qui pourrait le rendre faux** : documents synthétiques à question unique, consigne « garde les entités et codes exacts » (compresseur guidé), auto-résumé par le même 3B, n = 30, un seul modèle / graine / question, 8/30 résumés encore tronqués, relation « sceau/maison » lue par co-occurrence lexicale et non par un juge sémantique.
> **Pré-enregistrement** : [`work/nuit-1218/prereg-r21-gist-appris-long.md`](../work/nuit-1218/prereg-r21-gist-appris-long.md).
> **Référence 64 jetons** : [`reports/rapport-r21-gist-appris.md`](rapport-r21-gist-appris.md) (2/30 contre 28/30, fidélité 13/30 = 43,3 %, 27/30 résumés tronqués) ; ses chiffres ne sont pas réécrits ici.
> **Ligne de roadmap** : R2.1 · **Suite** : [`rapport-r21-gist.md`](rapport-r21-gist.md), et prochaine action ci-dessous.
> **Statut** : fiche écrite à partir du JSON mesuré ; aucun nouveau run GPU lancé.

## 1. Question et pré-enregistrement

Le pré-enregistrement (`work/nuit-1218/prereg-r21-gist-appris-long.md`, écrit avant lancement)
demande si la perte du gist appris à 64 jetons vs le gist extractif est due à la troncature des
résumés : à 64 jetons, 27/30 résumés S2 étaient tronqués, l'exactitude tombait à 2/30 (6,7 %) et la
perte atteignait 86,66 points. Le test relance le même dispositif avec `--jetons-resume 160` et
mesure fidélité S2 au code, relation « sceau de la maison », exactitude, citation, refus, coût et
taux de résumés encore tronqués. Les résultats 64 jetons de référence sont dans
[`reports/rapport-r21-gist-appris.md`](rapport-r21-gist-appris.md) (non réécrits).

## 2. Dispositif mesuré

Dispositif du pré-enregistrement confirmé par le bloc `dispositif` du JSON et le lanceur
`work/nuit-1218/lancer_r21_gist_appris_long.sh` : Qwen2.5-3B-Instruct local (snapshot
`aa8e72537993ba99e69dfaafa59ed015b17504d1`), corpus `data/corpus_fr_litterature.txt`, 30 documents,
12 sections, graine 20261203, bf16, greedy, 160 jetons de résumé, 64 jetons de réponse,
`max_entree=6144`, deux passes (`resume`, `reponse`). Six bras : `gist_extractif`, `gist_appris`,
`gist_appris_plus_derniere`, `full2`, `closed_book`, `wrong_gist`. Le coût du résumé est imputé au
bras qui l'utilise.

## 3. Résultats mesurés — tableau comparatif à 160 jetons

`reports/r21-gist-appris-160.json`, n = 30 par bras. Taux en % (effectif) ; jetons en moyenne par
document.

| bras | correct | citation juste | code inventé | refus | coût résumé | coût total | fidélité S2 au code cible |
|---|---:|---:|---:|---:|---:|---:|---:|
| `gist_extractif` | 93,3 % (28/30) | 90,0 % (27/30) | 0,0 % (0/30) | 3,3 % (1/30) | 0,0 | 587,0 | — (pas de résumé) |
| `gist_appris` | 46,7 % (14/30) | 60,0 % (18/30) | 0,0 % (0/30) | 43,3 % (13/30) | 539,2 | 1 146,7 | 86,7 % (26/30) |
| `gist_appris_plus_derniere` | 50,0 % (15/30) | 63,3 % (19/30) | 0,0 % (0/30) | 43,3 % (13/30) | 1 060,4 | 1 414,5 | 86,7 % (26/30) |
| `full2` | 13,3 % (4/30) | 10,0 % (3/30) | 86,7 % (26/30) | 0,0 % (0/30) | 0,0 | 4 823,4 | — (pas de résumé) |
| `closed_book` | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) | 100,0 % (30/30) | 0,0 | 100,0 | — (pas de résumé) |
| `wrong_gist` | 0,0 % (0/30) | 0,0 % (0/30) | 40,0 % (12/30) | 43,3 % (13/30) | 539,2 | 1 146,7 | 0/30 code cible (résumé d'un autre document) |

Entrée réponse moyenne : `gist_appris` 607,5 jetons ; `gist_appris_plus_derniere` 354,1 ;
`gist_extractif` 587,0 ; `full2` 4 823,4 ; `closed_book` 100,0. Détail de la passe résumé S2 :
412,8 jetons en entrée et 126,4 en sortie en moyenne ; résumé de la dernière section : 404,6 en
entrée et 116,6 en sortie. Aucun code inventé dans les résumés S2 (`codes_inventes_dans_resume_s2`
= 0,0 %). La fidélité S2 ne teste que la présence du code cible : sur 26 résumés fidèles, 14
seulement donnent une réponse exacte (12 échecs, dont des refus) ; les 4 résumés non fidèles ne
donnent aucune réponse exacte.

## 4. Effet du budget 160 jetons vs 64 jetons et vs extractif

| mesure | 64 jetons (réf.) | 160 jetons | écart 160 vs 64 |
|---|---:|---:|---:|
| exactitude `gist_appris` | 6,7 % (2/30) | 46,7 % (14/30) | +40,0 pts (+12 cas) |
| citation juste `gist_appris` | 26,7 % (8/30) | 60,0 % (18/30) | +33,3 pts |
| refus `gist_appris` | 93,3 % (28/30) | 43,3 % (13/30) | −50,0 pts |
| fidélité S2 au code | 43,3 % (13/30) | 86,7 % (26/30) | +43,3 pts |
| résumés S2 tronqués | 27/30 | 8/30 | −19 cas |
| coût total `gist_appris` | 1 021,7 | 1 146,7 | +125,0 |
| exactitude `gist_appris_plus_derniere` | 6,7 % (2/30) | 50,0 % (15/30) | +43,3 pts |
| perte vs `gist_extractif` (exactitude) | 86,66 pts | 46,66 pts | −40,0 pts |

**Verdict** : la troncature n'explique qu'une partie de la perte. Elle chute de 27/30 à 8/30 résumés
S2 à la limite de 160 jetons (les 8 sorties à 160 s'arrêtent en cours de phrase ; 8/30 aussi pour
le résumé de la dernière section), la fidélité au code grimpe de 43,3 % à 86,7 % et l'exactitude de
6,7 % à 46,7 %, mais la perte vs extractif reste de **46,7 points**. Parmi les 8 résumés S2
tronqués, 4/8 donnent une réponse exacte ; parmi les 22 non tronqués, 10/22 (45,5 %). La
troncature n'est donc pas le facteur dominant du résidu ; l'écart tient surtout à la perte de la
relation entre le code et le fait (ci-dessous). `gist_appris_plus_derniere` gagne 1 cas (15/30
contre 14/30) mais coûte 1 414,5 jetons (+267,8 vs `gist_appris`). En jetons, le gist appris à
160 jetons reste très au-dessus du gist extractif (1 146,7 contre 587,0).

## 5. Relation « sceau/maison » dans les résumés (lecture lexicale)

Le JSON ne contient pas de champ de fidélité relationnelle pré-enregistré ; il contient le texte
des résumés S2, ce qui permet une lecture par co-occurrence lexicale (mots « sceau » et « maison »,
insensible à la casse), à considérer comme une approximation et non comme une mesure sémantique :

- 16/30 résumés S2 contiennent « sceau », 16/30 contiennent « maison », **14/30 contiennent les deux** ;
- ces 14 résumés sont tous fidèles au code ; **13/14 donnent une réponse exacte** avec `gist_appris` ;
- deux exceptions montrent la limite de cette lecture : doc04 répond juste avec « dont le sceau porte
  le code MD-521 » sans le mot « maison » ; doc26 contient « Le sceau de la maison » mais sans
  relier le code cible (réponse « inconnu »).
- 12 des 26 résumés fidèles au code ne donnent pas la bonne réponse (dont 11 sans co-occurrence) :
  la perte résiduelle est donc surtout une perte de relation, pas seulement de code.

## 6. Contrôles négatifs

- `closed_book` (question seule) : **0/30 exact**, 0/30 citation juste, 0/30 code inventé,
  **30/30 refus** (100 %). Le modèle n'invente pas de code sans texte. Le JSON donne n = 30 ; la
  mention « 0/60 » ne correspond à aucun champ de ce JSON (30 questions, un passage par bras).
- `wrong_gist` (résumé S2 d'un autre document + dernière section courante) : **0/30 exact**, 0/30
  citation juste, **12/30 codes inventés (40,0 %)**, **13/30 refus (43,3 %)**. Les codes inventés
  sont ceux d'autres documents, jamais le code cible ; le contrôle reste valide (0/30 exact, aucun
  code cible).
- `gist_appris`, `gist_appris_plus_derniere` et `gist_extractif` : 0/30 code inventé.

## 7. Ce qui pourrait le rendre faux

- **Documents synthétiques à question unique** : codes saillants `XX-111` et quasi-appariements
  « sceau de la maison voisine » / « ancien sceau de la maison » ; la tâche reste largement un
  appariement de surface, non un test de résumé ouvert.
- **Consigne guidée** : « Résume en 2 phrases. Garde les entités et codes exacts. » transforme le
  résumé en compresseur orienté vers les codes, proche d'un oracle de saillance.
- **Auto-résumé par le même Qwen2.5-3B-Instruct** : le modèle résume puis répond avec sa propre
  formulation ; la perte peut être sous- ou sur-estimée par auto-consistance, et le résumé à 2
  phrases peut omettre la relation tout en conservant le code.
- **Troncature résiduelle** : 8/30 résumés S2 et 8/30 résumés de la dernière section atteignent
  encore exactement 160 jetons et sont coupés en cours de phrase ; un budget plus long, ou sans
  plafond, pourrait encore changer le résultat.
- **Relation mesurée par mots-clés** : la co-occurrence « sceau » + « maison » (14/30) n'est ni
  pré-enregistrée ni validée par un juge ; elle rate doc04 et accepte doc26 à tort.
- **Taille et généricité** : n = 30, un seul modèle, une seule graine (20261203), greedy, une seule
  question, un seul corpus synthétique et un seul budget de résumé (160) ; pas de test de
  signification, pas d'intervalle, pas de réplique multi-graines.
- **Coût en jetons** : proxy de coût sans temps de préfill ni latence ; le résumé est partagé mais
  imputé intégralement à chaque bras qui l'utilise.

## 8. Limites (ce qui n'est pas testé ici)

- Aucun nouveau run GPU pour cette fiche : elle lit `reports/r21-gist-appris-160.json` ; ni le
  temps de préfill, ni la restitution (R3), ni un juge humain ne sont mesurés.
- Un seul budget au-delà de 64 (160 jetons) ; pas de bras sans plafond de résumé, donc la part
  exacte de la troncature résiduelle n'est pas isolée plus avant.
- Pas de métrique relationnelle dans le JSON ; la relation « sceau/maison » est une lecture
  lexicale secondaire, non pré-enregistrée.
- La cause du faible score `full2` (4/30 exact, 26/30 codes inventés, 3 entrées à 6 144 jetons)
  n'est pas analysée ici.
- Un seul modèle, une seule graine, un seul corpus, une seule question, n = 30 : les chiffres sont
  descriptifs et non extrapolables à un corpus réel ou à un autre modèle.

## 9. Commande et JSON

```bash
CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_gist_appris.py --mesure \
    --documents 30 --sections 12 --jetons-resume 160 \
    --json reports/r21-gist-appris-160.json
```

(Lanceur : `work/nuit-1218/lancer_r21_gist_appris_long.sh`, après `n2/seed4.done`.) Résultat lu :
`reports/r21-gist-appris-160.json` existe, schéma `drave.r21-gist-appris` version 1, date
2026-12-19, 30 documents, 6 bras, `resume.gist_appris.correct = 0.4667`,
`resume_global.fidelite_s2 = 0.8667`,
`perte_gist_appris_sur_extractif = {"exactitude": 0.4666, "citation_juste": 0.3}`.

## 10. Prochaine action

1. Écarter définitivement la troncature résiduelle en relançant la passe résumé sans plafond (ou
   avec un budget nettement > 160) et en enregistrant la raison d'arrêt ; comparer la perte avec
   les 46,7 points mesurés ici.
2. Mesurer une fidélité **relationnelle** pré-enregistrée (« le sceau de la maison porte le code
   cible ») plutôt qu'une simple co-occurrence lexicale, et l'ajouter au JSON des prochains runs.
3. Tirer au clair le faible score `full2` (4/30 exact, 26/30 codes non cibles) et ne pas présenter
   le gist appris comme une économie de jetons (1 146,7 contre 587,0).
