# A6.2 — latence réelle des régimes de flux (petit MoE, CPU) : le flux d'octets n'est pas corrélé au temps ici
- **Chiffre** : flux d'octets d'experts ×**51,2** (727 920 o/jeton int4 G=32 → 37 269 504 o dense f32), mais durée médiane ×**1,0454** seulement (0,6765 s int8 → 0,7072 s f32 top-1), soit 0,6606–0,6906 ms/jeton et 1445–1510 jetons/s ; corrélation descriptive n=5 : **Pearson −0,06462**, **Spearman −0,1**.
- **Mesure** : `~/gpu-env/bin/python tools/a62_latence.py --mesure --json reports/a62-latence.json` → **37,634 s**, JSON strict 21 779 o sans NaN/Inf ; tests : `~/gpu-env/bin/python -m unittest tools.tests.test_a62_latence -v` → **10 tests verts** en 0,695 s.
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M paramètres, 6 blocs, 8 experts, top-2), `data/corpus_en_val.txt`, split test 20000..21024, seq 128 (8 fenêtres, 1 024 positions/passe), politique apprise `etat` top-1 k=1 (L2 1e-4, score dev 0,9954), CPU 1 thread torch, 2 passes chaudes + 5 passes chronométrées par régime autour de `a62.eval_perplexite`.
- **Contrôle négatif** : poids d'experts aléatoires (`degrader_poids_aleatoires`) → PPL **62,6681** vs **32,2952** (+94,05 %), latence médiane 0,6953 s vs 0,7072 s (inchangée, dans le bruit) ; PPL et NLL identiques bit-à-bit sur les 5 passes des 6 régimes ; SHA-256 modèle avant/après identique (`4577eb03fd3b8db7…`).
- **Ce qui pourrait le rendre faux** : machine CPU partagée (charge ~6), bruit de mesure (écart-type 0,006–0,031 s, étendue 0,014–0,077 s) et n=5 pour une corrélation fragile ; l'ordre des régimes (int4 0,6999 s > dense 0,6910 s ; int8 0,6765 s le plus rapide) est dans le bruit et ne doit pas être surinterprété ; le chronomètre englobe `log_softmax`/NLL ; un autre ordonnancement, plus de threads, un batch ou un vrai kernel sparse/int changerait le résultat.
- **Limites** : petit modèle 11,8 M, CPU uniquement, overhead Python/torch et calcul NLL inclus, aucun kernel matériel sparse/int4/int8 ni accès réel aux échelles, 1 corpus/split/graine, non transposable au 30B.
- **Prochaine action** : mesurer un chemin d'exécution réellement sparse/quantifié (accès aux seuls experts routés + échelles, kernel int4/int8 éventuel) avant toute extrapolation au 30B.
- **JSON / outil / tests** : `reports/a62-latence.json` · `tools/a62_latence.py` · `tools/tests/test_a62_latence.py` · `work/a62-latence/` (pré-enregistrement archivé, SHA-256 `3c93bcf4c3f9da51…`) · aucun fichier existant modifié, aucun commit.
- **Statut** : question et attendu pré-enregistrés avant exécution dans ce rapport (copie horodatée `2026-12-18T19:01:15-05:00` dans `work/a62-latence/preregistrement.md`), puis résultats ajoutés sans changer la question ; verdict descriptif, aucun seuil caché.

## 1. Question pré-enregistrée

Sur `work/n2h/base-propre.drvm` (11,8 M paramètres, 6 blocs, 8 experts, top-2), corpus
`data/corpus_en_val.txt`, split test 20000..21024, seq 128, politique apprise top-1 k=1,
en CPU (1 thread torch), les régimes dont le **flux d'octets d'experts par jeton** varie
de 727 920 o (int4 groupé G=32) à 37 269 504 o (dense f32), soit un facteur ~51,
montrent-ils un **temps de passage réel** corrélé au flux d'octets ?

C'est une question **descriptive** : on rapporte durée murale, ms/jeton, jetons/s,
écart-type et étendue sur 5 passes après 2 chaudes, ainsi que la corrélation
(flux o/jeton ↔ temps médian par passe) sur les 5 régimes principaux. Aucun seuil
de corrélation n'est fixé à l'avance.

## 2. Attendu pré-enregistré

Le code existant (`a62_routage_appris.ModeleDRVM.forward` et
`a62_flux_int6.quantifier_modele_groupes`) exécute des matmuls denses sur **tous** les
experts à chaque bloc, masque ensuite les experts non choisis, et remplace les
tenseurs quantifiés par des **copies f32 déquantifiées**. Aucun noyau sparse ni
kernel int4/int8 matériel n'est appelé ; le flux d'octets est un compte, pas un accès
mémoire réel. Attendu : temps de passage du **même ordre** pour tous les régimes
(écarts faibles, dominés par le bruit machine, le surcoût de la politique Python et
l'ordre d'exécution), corrélation flux↔temps **faible ou non monotone** — donc pas
de preuve ici que réduire le flux réduit la latence. Un temps qui chuterait
fortement avec le flux infirmerait cet attendu et signalerait un effet caché à
expliquer. La PPL de chaque régime doit être **identique à chaque passe**
(déterminisme), et le contrôle négatif (poids d'experts aléatoires) doit
**changer la PPL** (attendu ~62,67 vs 32,30), pas seulement la latence.

## 3. Protocole pré-enregistré

- Modèle : `work/n2h/base-propre.drvm`, SHA-256 vérifié avant/après, original non modifié.
- Corpus : `data/corpus_en_val.txt`, tranches disjointes train 0..2048, dev 10000..10512,
  test 20000..21024 (fuite = 0), fenêtres seq 128, 8 fenêtres = 1024 positions traitées
  par passe (1016 cibles NLL ; ms/jeton = durée / 1024 positions traitées).
- Politique : `etat` apprise top-1 k=1 via `a62_routage_appris.entrainer_jeu`
  (250 époques, lr 0,05, L2 ∈ {1e-4, 1e-2}, graine 20261218), identique aux rapports précédents.
- Régimes mesurés (via import de `a62_flux_int6` et `a62_flux_quant`, sans les modifier) :
  1. `f32_appris_top1` — référence f32, politique apprise top-1 k=1 ;
  2. `f32_oracle_top2` — routeur existant top-2 f32 (oracle), k=2 ;
  3. `dense_f32` — dense f32 (tous les experts), k=8 ;
  4. `int4_g32_appris_top1` — experts int4 groupé G=32, politique apprise top-1 ;
  5. `int8_par_tenseur_appris_top1` — experts int8 par tenseur (disponible), politique apprise top-1 ;
  6. `poids_aleatoires_appris_top1` — contrôle négatif : poids d'experts réinitialisés
     aléatoirement (même moyenne/écart-type), politique apprise top-1.
- Chronométrage : `time.perf_counter()` autour d'un appel complet
  `a62_routage_appris.eval_perplexite` sur le test ; `torch.set_num_threads(1)` ;
  2 passes chaudes non chronométrées puis 5 passes chronométrées par régime.
  Chargement, collecte train/dev, entraînement de politique et quantification sont
  **hors** du chronomètre.
- Déterminisme : PPL et tableau NLL comparés exactement entre les 5 passes de chaque régime.
- Contrôle négatif : `q.degrader_poids_aleatoires` ; la PPL doit différer de la référence f32.
- Sortie : `reports/a62-latence.json` en JSON strict (`allow_nan=False`), statistiques
  durée/ms/jeton/jetons/s (moyenne, médiane, écart-type, étendue), corrélation descriptive.
- Limites déjà nommées : petit modèle 11,8 M, CPU seulement, overhead Python/torch,
  pas de kernel matériel, non transposable au 30B, 1 seul corpus/split/graine.

## 4. Résultats mesurés (test, 1 024 positions/passe, seq 128, CPU 1 thread)

Commande : `~/gpu-env/bin/python tools/a62_latence.py --mesure --json reports/a62-latence.json`
→ durée totale **37,634 s** (hors chronomètre : chargement, collecte train/dev,
entraînement de la politique, quantification), JSON strict **21 779 o**, date
`2026-12-18T19:08:33-05:00`, politique reproduite (`l2=1e-4`, `score_dev=0,9954`).

| régime | flux o/jeton | ÷ top-2 | durée médiane (s) | moyenne ± écart-type (s) | étendue (s) | ms/jeton médian | jetons/s moyen | PPL test |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `f32_appris_top1` | 4 658 688 | 2,00 | 0,7072 | 0,7036 ± 0,0138 | 0,0354 | 0,6906 | 1455,8 | 32,2952 |
| `f32_oracle_top2` | 9 317 376 | 1,00 | 0,6899 | 0,6865 ± 0,0198 | 0,0494 | 0,6738 | 1492,7 | 35,9870 |
| `dense_f32` | 37 269 504 | 0,25 | 0,6910 | 0,6922 ± 0,0176 | 0,0450 | 0,6748 | 1480,2 | 51,0936 |
| `int4_g32_appris_top1` | 727 920 | 12,80 | 0,6999 | 0,7092 ± 0,0242 | 0,0599 | 0,6835 | 1445,3 | 32,4768 |
| `int8_par_tenseur_appris_top1` | 1 164 792 | 8,00 | 0,6765 | 0,6783 ± 0,0062 | 0,0142 | 0,6606 | 1509,8 | 32,0441 |
| `poids_aleatoires_appris_top1` (contrôle) | 4 658 688 | 2,00 | 0,6953 | 0,7000 ± 0,0312 | 0,0768 | 0,6790 | 1465,1 | 62,6681 |

Les 5 durées individuelles de chaque régime sont dans le JSON (`statistiques.durees_s`).
Exemple `f32_appris_top1` : 0,6847 / 0,7072 / 0,7201 / 0,6953 / 0,7109 s.

**Réponse descriptive à la question pré-enregistrée** : **non, le flux d'octets n'est
pas corrélé au temps de passage réel ici.** Entre `int4_g32` (727 920 o, ÷12,8 vs top-2,
÷51,2 vs dense) et `dense_f32` (37 269 504 o), le flux varie de **×51,2** tandis que
le temps médian ne varie que de **×1,0454** (0,6765–0,7072 s sur les 5 régimes
principaux). Corrélations descriptives (n=5, sans seuil ni test d'hypothèse) :
**Pearson −0,06462**, **Spearman −0,1**. `int4_g32` n'est pas plus rapide que
`dense_f32` (0,6999 s vs 0,6910 s) ; `int8_par_tenseur` est le plus rapide
(0,6765 s), avec ~4 % d'écart sur le médian le plus lent, du même ordre que le bruit
mesuré (écart-type 0,006–0,031 s). L'attendu pré-enregistré est donc confirmé :
le code exécute des matmuls denses f32 sur tous les experts et déquantifie en copies
f32 ; le compte d'octets n'est pas un coût machine. Toute différence fine de
classement entre régimes serait surinterprétée avec n=5.

## 5. Contrôle négatif et contrôles

- **Contrôle négatif** : `poids_aleatoires_appris_top1` (poids d'experts réinitialisés
  aléatoirement, même moyenne/écart-type) → PPL **62,6681** contre **32,2952** pour la
  référence f32 (+30,3729, **+94,05 %**) : la PPL change nettement, pas seulement la
  latence (médiane 0,6953 s vs 0,7072 s, écart dans le bruit). Le banc n'est donc pas
  un simple chronomètre aveugle : il voit bien un changement de poids.
- **Déterminisme** : pour chacun des 6 régimes, les 5 passes donnent une PPL identique
  et un tableau NLL bit-à-bit identique (`ecart_nll_max = 0,0`), y compris après les
  2 passes chaudes (`ppl_chauffe_identique_aux_passes = true`).
- **Reproduction des références** : PPL mesurées = attendues des rapports A6.2
  (`32,2952` f32 top-1 ; `35,9870` top-2 oracle ; `32,4768` int4 G=32 ; `32,0441`
  int8 par tenseur ; `62,6681` aléatoire), écarts nuls à 4 décimales.
- **Intégrité** : modèle original intact bit-à-bit et SHA-256 avant/après identique
  (`4577eb03fd3b8db7138f4b6ebe62fd2772b1109d4dd27d2a0bb7f47b34ffe880`).
- **JSON strict** : sérialisation avec `allow_nan=False`, aucune valeur NaN/Inf,
  relecture `json.loads` avec `parse_constant` refusant les constantes non standard.
- **Tests** : 10 tests verts (`tools/tests/test_a62_latence.py`), 0,695 s, couvrant
  statistiques, corrélations, JSON strict, flux des régimes, mesure courte réelle
  déterministe, contrôle négatif et refus nommés.

## 6. Verdict et limites

**Verdict (descriptif)** : dans ce dispositif, réduire le flux d'octets d'experts de
×51,2 ne réduit pas le temps de passage (temps médian ×1,0454, Pearson −0,065,
Spearman −0,1) ; l'attendu pré-enregistré est confirmé. Le flux d'octets n'est pas
une mesure de latence ici.

**Limites** : petit modèle 11,8 M (6 blocs, 8 experts, 1 corpus, 1 split de 1 024
jetons, 1 graine) ; CPU uniquement avec 1 thread torch et charge machine partagée
(load ~6) ; la passe chronométrée inclut le forward torch + `log_softmax`/NLL et
l'overhead Python ; aucun kernel matériel sparse/int4/int8, aucune déquantification
à la volée ni accès réel aux échelles ; n=5 par régime (l'ordre fin des régimes est
dans le bruit) ; résultats non transposables au 30B, à un autre matériel, un autre
batch ou un autre format d'exécution. Aucun fichier existant modifié, aucun commit.
