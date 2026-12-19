# R2.1 suite n° 3 — concurrents séparés à longueur constante : pré-enregistrement et préparation

> **Statut** : outil écrit, tests CPU verts, pré-enregistrement écrit. **Mesure GPU non lancée** :
> aucun chiffre modèle dans cette fiche. Le JSON `reports/r21-concurrents.json` est réservé à
> `--mesure` et n'est pas créé ici.

## 1. La question (next action n° 3 de `reports/rapport-r21-gist.md` § 8)

Un document où les mentions concurrentes sont éloignées du fait, **à distance de fait constante** :
le facteur mesuré est la **séparation des concurrents**, pas la longueur du contexte. Les documents
synthétiques de `tools/r21_gist.py` sont repris (30 × 12 sections, même corpus, même graine,
mêmes paragraphes et même ordre de tirage des codes). Le fait reste en **section 2** ; seules les
positions des deux quasi-appariements changent, la longueur totale du contexte restant constante.

## 2. Dispositif pré-enregistré

- **Fait** : « Le sceau de la maison porte le code X. », inséré au milieu du 2e paragraphe de la
  section 2 (`r21_gist.inserer_au_milieu`).
- **Concurrents déplacés** : « Le sceau de la maison voisine porte le code Y. » (voisin) et
  « L'ancien sceau de la maison porte le code Z. » (ancien).
- **Lointains fixes** : trois codes du registre restent aux sections 1, 5 et 9 dans tous les bras de
  contenu.
- **Bras** (prompts et notation hérités de `r21_gist.py`) :

| bras | position du voisin | position de l'ancien | longueur | rôle |
|---|---|---|---|---|
| `adjacent` | section 2 | section 2 | 12 sections, longueur constante | concurrents juste après le fait |
| `separes_d3` | section 3 | section 4 | 12 sections, longueur constante | séparation croissante |
| `separes_d6` | section 6 | section 7 | 12 sections, longueur constante | séparation croissante |
| `separes_d10` | section 10 | section 11 | 12 sections, longueur constante | séparation croissante |
| `gist` | — | — | 2 sections | gist extractif section 2 + dernière section, copie de R21 |
| `closed_book` | — | — | question seule | contrôle négatif |
| `wrong_gist` | — | — | 2 sections | gist d'un autre document + dernière section, contrôle négatif |

- **Notation** : `r21_gist.noter` (réponse exacte = code cible dans la sortie, citation juste =
  section 2 pour les bras de contenu et `gist`, 0 sinon, code inventé, refus).
- **Modèle prévu** : Qwen2.5-3B-Instruct (snapshot de `r21_gist.py`), bf16, greedy, 64 jetons,
  `max_entree=6144`, `CUDA_VISIBLE_DEVICES=1`.

## 3. Vérifications CPU déjà faites (`--unite`, sans torch ni GPU)

- `python3 tools/r21_concurrents.py --unite` : **30 documents**, 12 sections, 7 bras,
  **contrôles tous verts** :
  - fait toujours en section 2 : 30/30 ;
  - positions des deux quasi-appariements conformes au bras : 30/30 ;
  - longueur constante des quatre bras de contenu (12 sections, mêmes mots, mêmes caractères sur
    chaque document) : 30/30 ;
  - code cible absent de `closed_book` : 30/30 ; absent de `wrong_gist` : 30/30.
- Longueurs moyennes CPU des prompts (mots / caractères, sans tokenizer) :
  `adjacent`, `separes_d3`, `separes_d6`, `separes_d10` = **2 785,9 mots / 16 595,3 caractères**
  chacun ; `gist` et `wrong_gist` = 291,3 / 1 701,4 ; `closed_book` = 12,0 / 51,0.
- `python3 -m unittest tools.tests.test_r21_concurrents -v` : **8 tests CPU verts** (< 2 s), aucun
  import de `torch`/`transformers`.
- Héritage vérifié par test : les prompts `gist`, `closed_book`, `wrong_gist` sont exactement égaux
  à ceux de `r21_gist.py` pour le document équivalent ; la notation est `r21_gist.noter`.
- Note héritée : `r21_gist.gist` tronque à 900 caractères ; sur doc27, comme dans `r21_gist.py`, le
  gist ne contient donc pas la phrase du fait (29/30 gists la contiennent).

## 4. Contrôle négatif

- **Prévu à la mesure** : `closed_book` (question seule) et `wrong_gist` (gist d'un autre document,
  sans le code cible) doivent échouer (~0 réponse exacte ; `closed_book` doit refuser, `wrong_gist`
  produire surtout des codes inventés).
- **Vérifié en CPU** : le code cible est absent des prompts `closed_book` et `wrong_gist` sur 30/30.
  Les tests CPU vérifient aussi que `--unite` échoue si le fait est déplacé/absent, si un
  quasi-appariement manque, si la longueur d'un bras devient asymétrique, ou si le code cible est
  injecté dans la question.

## 5. Ce qui pourrait le rendre faux

1. Documents synthétiques et codes saillants `XX-111` résolubles par appariement de surface.
2. Positions des quasi-appariements corrélées à leur distance au fait et à leur rang dans le
   document (récence/primauté), même si la longueur totale est constante.
3. Longueur vérifiée en sections/mots/caractères sans tokenizer en `--unite` : les jetons réels
   peuvent varier légèrement aux frontières de paragraphes ; `max_entree=6144` tronque si besoin.
4. Un seul modèle 3B, 30 documents, une graine, une question, décodage greedy.
5. `gist` ne voit pas les quasi-appariements (comme dans R21) : c'est une référence, pas un
   croisement distance × gist.
6. `--unite` ne charge pas le tokenizer ; les longueurs en jetons réelles ne seront connues qu'en
   `--mesure` (`entree_jetons_moyen` dans le JSON).

## 6. Limites (non testé)

- **Aucune mesure GPU lancée ici** : aucun taux de réponse, aucune citation, aucun chiffre modèle
  n'est connu à ce stade.
- Pas de vérification de troncature réelle à 6144 jetons ni de longueur exacte en jetons.
- Pas de répétition par graine ni de second modèle ; pas de bras croisant `gist` et les distances.
- Le mode `--mesure` n'a pas été exécuté (seule sa garde de pré-enregistrement est testée en CPU).

## 7. Commande GPU exacte (prête, à lancer par le principal)

```bash
CUDA_VISIBLE_DEVICES=1 python3 tools/r21_concurrents.py --mesure \
  --documents 30 --sections 12 --json reports/r21-concurrents.json
```

## 8. Prochaine action

Lancer la commande ci-dessus quand le GPU est libre, puis reporter les chiffres mesurés dans cette
fiche et dans `reports/r21-concurrents.json` (JSON strict, aucun chiffre inventé). Le
pré-enregistrement de la question et de l'attendu est dans
`work/r21-concurrents/preregistrement.md`.
