# R2.1 suite n° 1 — le gist appris (préparation, non mesuré)

> **Statut** : outil et tests CPU prêts ; **mesure GPU non lancée**, aucun chiffre modèle produit.
> **Pré-enregistrement** : [`work/r21-gist-appris/preregistrement.md`](../work/r21-gist-appris/preregistrement.md).
> **Ligne de roadmap** : R2.1 · **Suite du résultat** : [`rapport-r21-gist.md`](rapport-r21-gist.md) § 8, next action n° 1.

## 1. Question

Sur les documents synthétiques de `tools/r21_gist.py` (fait en section 2, trois codes lointains du
registre, deux quasi-appariements « sceau de la maison voisine » / « ancien sceau de la maison »),
que devient le gist si on **remplace le gist extractif par un résumé du modèle** (Qwen2.5-3B-Instruct,
consigne « Résume en 2 phrases. Garde les entités et codes exacts. ») ? Quelle est la **perte** en
réponse exacte et en citation juste, à quel coût en jetons, et le résumé est-il **fidèle au fait**
(code cible présent dans le résumé) ?

## 2. Dispositif prévu (deux passes, GPU)

- Modèle : Qwen2.5-3B-Instruct local (même snapshot que `r21_gist.py`), `CUDA_VISIBLE_DEVICES=1`,
  bf16, greedy (0 °C), 64 jetons pour le résumé et 64 pour la réponse, `max_entree=6144`.
- 30 documents, 12 sections, graine 20261203, corpus `data/corpus_fr_litterature.txt`, consigne et
  format de réponse **exacts** de `r21_gist.py` (`CONSIGNE`, `QUESTION`, citation `(section N)`,
  refus « inconnu »).
- **Passe 1 — résumé** : le modèle résume la section 2 (et, si le bras le demande, la dernière
  section, dite région compagnonne).
- **Passe 2 — réponse** : six bras (`--conditions` par défaut) :
  - `gist_extractif` : gabarit exact du bras `gist` de `r21_gist.py` (gist extractif S2 + dernière
    section + question) ;
  - `gist_appris` : résumé appris de la section 2 à la place du gist extractif, même gabarit ;
  - `gist_appris_plus_derniere` : résumé appris de la section 2 + résumé appris de la dernière
    section à la place des deux régions ;
  - `full2` : document entier, fait en section 2 (porte de référence) ;
  - `closed_book` : question seule (contrôle négatif) ;
  - `wrong_gist` : résumé appris de la section 2 d'un AUTRE document + dernière section courante +
    question (contrôle négatif du gist appris).
- **Mesures** : fidélité du résumé au fait (`fidelite_s2`), exactitude, citation juste, code inventé,
  refus, jetons d'entrée de la réponse, jetons du résumé (entrée + sortie), coût total, et perte
  `gist_extractif − gist_appris`. JSON strict `reports/r21-gist-appris.json` écrit uniquement par
  `--mesure`.

## 3. Préparation CPU déjà vérifiée (aucun modèle, aucun GPU)

- `python3 tools/r21_gist_appris.py --unite` : **30 documents**, 12 sections, 6 bras, contrôles
  structurels, contrôles négatifs et prompts **tous verts** (les résumés appris sont remplacés par
  des stubs CPU explicitement étiquetés « résumé factice de contrôle », pas des sorties du modèle).
- Contrôles négatifs CPU : le code cible est **absent** de `closed_book` et de `wrong_gist` sur
  **30/30** documents ; `wrong_gist` porte bien le code de l'autre document (stub) et diffère de
  `gist_appris`.
- Réutilisation par import de `tools/r21_gist.py` sans le modifier : `gist_extractif` et `full2`
  sont **identiques** aux gabarits de `r21_gist.py` ; `noter` et `section_du_fait` passent par
  `r21_gist.noter` / `r21_gist.section_du_fait` (section attendue 2 pour les gists et `full2`, 0 pour
  `closed_book`/`wrong_gist`).
- `python3 -m unittest tools.tests.test_r21_gist_appris -v` : **8 tests CPU verts** (< 1 s), aucun
  import de `torch`/`transformers` dans le module, rien écrit dans `reports/`.
- **Observation CPU sur le bras de référence** : `rg.gist(doc)` tronque le gist extractif à 900
  caractères ; sur le document `doc27`, la phrase du fait tombe après la coupe, donc le code cible
  est absent de `gist_extractif` (comportement pré-existant de `r21_gist.py`, non modifié). L'outil
  le signale dans le JSON `--unite` (`gist_extractif_sans_fait`) sans le compter comme échec.

## 4. Ce qui pourrait le rendre faux

- Documents synthétiques, question unique, consigne de résumé qui demande explicitement de garder
  les codes : le résumé 2 phrases est un compresseur guidé, proche d'un oracle de saillance.
- Auto-résumé par le même modèle 3B que la réponse : la perte mesurée peut être sous- ou
  sur-estimée par l'auto-consistance du modèle avec sa propre formulation.
- n = 30, une seule graine, greedy 0 °C, un seul modèle, codes saillants `XX-111` résolubles par
  appariement de surface.
- Coût du résumé partagé entre les bras (mis en commun) ; les jetons du résumé sont comptés à part
  et additionnés dans `cout_total_jetons_moyen`.
- Citation jugée par motif `section N`, pas par un humain ; `wrong_gist` réutilise le résumé du
  document suivant.
- La troncature pré-existante du gist extractif (`doc27`) peut avantager le gist appris sur ce seul
  document dans l'écart de perte.

## 5. Limites (ce qui n'est pas testé ici)

- **Aucune mesure modèle n'a été exécutée** : ni fidélité, ni exactitude, ni citation, ni coût en
  jetons réels ne sont disponibles dans cette fiche ; le JSON de mesure n'existe pas encore.
- Un seul corpus, une seule langue, une seule question, un seul modèle 3B.
- Pas de mesure de la restitution (R3) ni du temps de préfill ; les jetons sont un proxy de coût.

## 6. Commande GPU exacte (à lancer par le principal, pas lancée ici)

```bash
CUDA_VISIBLE_DEVICES=1 python3 tools/r21_gist_appris.py --mesure \
    --documents 30 --sections 12 --json reports/r21-gist-appris.json
```

## 7. Prochaine action

Exécuter la commande GPU ci-dessus avec `CUDA_VISIBLE_DEVICES=1`, contrôler que le JSON strict
`reports/r21-gist-appris.json` est produit avec `fidelite_s2` et les six bras, puis compléter cette
fiche avec les chiffres mesurés (exactitude, citation, fidélité, coût, perte) et le contrôle négatif
observé — sans rien inventer avant le run.
