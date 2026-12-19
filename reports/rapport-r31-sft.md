# Rapport — préparation SFT natif R31 (étape 1/1b/difficile)

- **Statut** : outil et pré-enregistrement prêts, **aucun run GPU exécuté**, **aucun chiffre GPU** dans
  cette fiche. Seul un dry-run CPU (2 pas, 2 exemples, fenêtre tronquée à `maxlen=2048`) a été fait.
- **Fichiers créés** : `tools/r31_sft.py`, `tools/tests/test_r31_sft.py`,
  `work/r31-sft/preregistrement.md`, `work/r31-sft/dry-run-q28.json` (+ checkpoint de dry-run
  `work/r31-sft/dry-run-q28.pt`), `reports/rapport-r31-sft.md`. Aucun fichier existant modifié,
  aucun `git add`, aucun commit.
- **Format appris** : prompt `b"Q: " + instruction + b"\n" + entree + b"\nR:"`, cible
  `b" " + sortie + b"\n"` (espace initial après `R:`, saut de ligne final pour apprendre l'arrêt).
  La perte cross-entropy est calculée **uniquement sur la cible** (jetons du prompt masqués à `-100`).
  `maxlen` vaut 2048 par défaut et est borné par `max_pos` (q28 : 2048). Si prompt+cible dépasse
  `maxlen`, le prompt est tronqué moitié tête / moitié queue (budget `maxlen - len(cible)`) ; les
  réponses observées font au plus 105 octets.
- **Entraînement** : `NativeModel` initialisé par `--init` (défaut `work/nuit-26-11/q28.pt`), AdamW
  (`weight_decay=0`, `lr=1e-4`), lot 4, `--pas` 800 par défaut, gradient clipping 1,0, `seed=1`,
  perte sur la réponse uniquement, sauvegarde `{"config", "state"}` compatible `native_model.py`.
- **Évaluation** : génération greedy sans échantillonnage, arrêt sur `\n` (octet 10 exclu), défaut
  `max_octets=96`, lots de 16 ; évalue `--val`, `--test` et `--controles`, globalement et par
  instruction (`repondre`, `resumer`, `extraire`, `refuser`) : exactitude stricte, contenu
  (code/entité `maison X`), citation attendue, format, refus « inconnu », codes émis. JSON strict
  (`allow_nan=False`, constantes JSON refusées et relecture de contrôle).
- **Contrôle négatif** : `controles_negatifs.jsonl` (`closed_book` 36, `wrong_gist` 36) doit donner
  exactement `inconnu` (72/72) avec 0 code cible émis ; tout autre output est un échec. Le checkpoint
  initial q28 non entraîné est évalué avant entraînement par défaut (`--sans-base` pour l'omettre) et
  doit être proche de 0. Il est aussi possible d'évaluer sans entraîner avec `--eval-seulement`.
- **Pré-enregistrement** : `work/r31-sft/preregistrement.md` (écrit avant tout run GPU) fige les
  données (SHA-256 des 4 JSONL difficiles et des 4 bornés), le format, les hyperparamètres et le
  critère descriptif : baseline classique **6/24** ; un SFT doit **battre 6/24** en exactitude stricte
  sur `test.jsonl` difficile (au moins 7/24) et avoir **72/72 `inconnu`** avec **0 code cible émis**
  sur les contrôles. Aucun seuil caché supplémentaire ; la porte R31 ≥ 80 % reste tenue à l'écart et
  ne sélectionne pas le checkpoint.
- **Dry-run CPU mesuré** : commande
  `python3 tools/r31_sft.py --device cpu --limite 2 --pas 2 --lot 2 --max-octets 8 --lot-eval 2 --json work/r31-sft/dry-run-q28.json --sortie work/r31-sft/dry-run-q28.pt`
  (avec les 4 JSONL difficiles et `--init work/nuit-26-11/q28.pt`) → exit 0, pertes 3,3165 puis
  3,1190, durée 124,8 s ; base non entraînée q28 : exactitude test **0/2**, contrôles `inconnu`
  **0/2** (0 code cible émis) ; après 2 pas : test 0/2, contrôles `inconnu` 0/2 ; JSON strict relu
  (`schema=drave.r31-sft`, 21 475 octets) ; checkpoint de dry-run rechargé (141 935 400 paramètres,
  `max_pos=2048`).
- **Tests CPU** : `python3 -m pytest tools/tests/test_r31_sft.py -q` → **8 passed** en 3,98 s ;
  `python3 -m unittest tools.tests.test_r31_sft -q` → **OK** (8 tests). Couvrent format/masque de
  perte, troncature `maxlen`, lecture `sortie`/`cible`, arrêt sur `\n` et fenêtre glissante
  `max_pos`, métriques par tâche, contrôles négatifs, JSON strict, CLI complet sur petit modèle et
  intégrité des 216 lignes difficiles.
- **Commande GPU exacte prête (non exécutée)** :
  `CUDA_VISIBLE_DEVICES=... ~/gpu-env/bin/python tools/r31_sft.py --train work/r31-jeux-difficiles/train.jsonl --val work/r31-jeux-difficiles/val.jsonl --test work/r31-jeux-difficiles/test.jsonl --controles work/r31-jeux-difficiles/controles_negatifs.jsonl --init work/nuit-26-11/q28.pt --pas 800 --json reports/r31-sft.json --sortie work/r31-sft/q28-r31.pt`
- **Ce qui pourrait rendre le résultat faux** : (1) la troncature tête/queue à 2048 octets peut
  couper la section contenant le fait (46/96 exemples train, 12/24 test dépassent 2048 octets) ;
  (2) l'entraînement par échantillonnage avec remise sur 96 exemples peut mémoriser plutôt
  qu'apprendre ; (3) les contrôles `closed_book`/`wrong_gist` sont faciles à réussir en renvoyant
  `inconnu` par défaut, donc un score élevé de `inconnu` seul ne prouve rien ; (4) `val` n'est
  qu'observée (pas de sélection ni d'early stopping) ; (5) l'évaluation ne teste que ce split de
  6 documents et les contrôles fournis ; (6) un modèle peut émettre le bon code avec une mauvaise
  entité ou citation, d'où les métriques séparées `contenu`/`citation`/`format`.
- **Limites / non testé** : aucun run GPU, aucune mesure du SFT 800 pas sur les 24 test / 72
  contrôles / 24 val ; pas de validation sur le jeu borné 24/24 avec la commande GPU ; pas de
  reprise d'entraînement ni de sélection multi-checkpoints ; pas de test d'apprentissage effectif
  sur q28 (le dry-run ne fait que 2 pas).
- **Diff d'état proposé pour `docs/pilotage/en-cours.md` (≤ 60 mots)** : outil SFT/évaluation R31
  créé (`tools/r31_sft.py`), pré-enregistrement `work/r31-sft/preregistrement.md`, tests CPU 8/8
  verts, dry-run CPU q28 2 pas (base 0/2 test, 0/2 inconnu) ; aucun run GPU. Prochaine action :
  lancer la commande GPU 800 pas et comparer au 6/24.
- **Commit** : aucun.
