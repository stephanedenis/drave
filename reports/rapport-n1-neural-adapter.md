# N1 neural — adaptateur `N1Neural` avec repli classique, défaut inchangé

**Ligne N** · **Verdict** : ✅ l'adaptateur [`../tools/n1_neural_adapter.py`](../tools/n1_neural_adapter.py)
branche un checkpoint q28 comme N1 avec **repli automatique** sur `N1Surface` classique ; le
modèle à trois niveaux par défaut reste strictement inchangé (22/22 critères, holdout 20/20 + 3/3
chaînes). Sur les 61 phrases réelles, le meilleur checkpoint naturel (`q28_nat_grand_continue_mix_16000`)
donne **9/61 exact (14,75 %)**, parse **61/61**, F1 **0,4308**, sans repli ; sur 30 phrases
naturelles, **28 voies neurales / 2 replis** (sorties tronquées en UTF-8) → exact neurale seule
**2/28**, F1 neurale seule **0,2887**.

- **API** : `N1Neural(chemin_modele=None, device="cpu", langue="fr", max_octets=160, lot=16,
  degre=0.5, classique=None)` ; chargement paresseux (aucun import torch sans usage réel),
  mode dégradé explicite si checkpoint absent/illisible ; `encoder_texte(texte, source_id="")`
  compatible `N1Surface`, `encoder_texte_neurale` (voie seule), `encoder_textes_lot`,
  `requete_texte`, `decoder`, `lire_canonique`, `statistiques()`, `derniere_voie`, compteurs.
- **Repli** : sortie vide, erreur de génération, `lire_compact` en échec ou aucune prédication
  valide → `N1Surface.encoder_texte` classique ; contextes N2 valides `{texte, span:[0,len],
  langue, version:"n1-neural", source_id}` ; corps neutres triés/dédoublonnés ; déterminisme.
- **Intégration additive** : `ModeleNatif3Niveaux(n1=None)` (défaut `N1Surface()` inchangé) ;
  `construire_modele(chemin_modele=None, ...)` ; CLI de démonstration. **L'adaptateur n'est pas
  le défaut** (qualité naturelle encore insuffisante).
- **Tests** : [`../tools/tests/test_n1_neural_adapter.py`](../tools/tests/test_n1_neural_adapter.py)
  **8/8** sans GPU (import sans torch, repli checkpoint absent/factice, parse RSN1/contexte/N2,
  7 sorties invalides, déterminisme/API déléguée, intégration holdout 20/20 + 3/3, lot) ;
  `test_modele_natif_3_niveaux.py` **22/22**, holdout **20/20 + 3/3**, `test_n1_neural_rsn.py`
  **6/6**.
- **Mesures** (`work/n1-adapter/mesures_160.json`, `mesures_280.json`) : réel 61 max_octets=160
  → 61 neurale / 0 classique, parse 61/61, exact 9/61, F1 0,4308, contexte 153/153 valide ;
  naturel 30 → 28 neurale / 2 classique (troncature UTF-8), parse 28/30, exact neurale seule
  2/28, F1 neurale seule 0,2887, contexte 101/101. À 280 octets : réel 61 identique (9/61,
  F1 0,4308), naturel 30 = 30 neurale, exact 2/30, F1 0,2718.

- **Meilleur checkpoint naturel 10× (17/12, `q28_nat10_continue_mix_24000`)** : à `max_octets=280`
  → 61 réelles : **61 voies neurales / 0 repli**, parse 61/61, **13/61 exact (21,31 %)**, F1
  **0,4742** ; 30 naturelles : **30/0 repli**, parse 30/30, exact 2/30, F1 **0,347** ; tests
  22/22, holdout 20/20 + 3/3, adaptateur 8/8 (`work/n1-adapter/mesures_nat10_continue.json`).
  Le repli reste indispensable pour les checkpoints moins stables ; ce meilleur modèle reste
  **non branché par défaut** (critère 50 % / F1 0,5 non atteint).

- **Limites / ce qui pourrait le rendre faux** : les cibles des corpus étant produites par le N1
  classique, le repli rend la référence par construction (l'exact « effectif » est gonflé sur les
  phrases repliées ; privilégier « neurale seule »/brut) ; la qualité intrinsèque du neural sur
  naturel est faible (exact 2/30, F1 ~0,27–0,29) ; span neuronal = phrase entière (pas aligné
  token) ; latence ~0,9–1,1 s/phrase (GPU q28) ; aucun défaut modifié.
