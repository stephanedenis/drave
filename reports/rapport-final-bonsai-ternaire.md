# Bonsai ternaire — rapport final : l'entropie est au plancher, le gain est ailleurs

> **En une ligne** : sur `Ternary-Bonsai-2-27B` (Q2_0) et sur son modèle de base `Qwen3.8-27B` (bf16), **il n'y a
> pas de structure d'ordre à découvrir** — pas de localité (droite 45° sur neuf matrices, cinq couches, deux
> granularités), pas de concentration par neurone (les lignes sont gaussiennes), pas d'espace d'indices global (la
> tête n'a pas les canaux du corps). Le fichier ternaire est **au plancher d'entropie** : 1,585 b/poids, support
> i.i.d., Jaccard égal à la prédiction à la quatrième décimale. Les seuls octets disponibles sont le **seuil ternaire**
> (−9 à −13 %) et la **représentation en masque** (−12,5 % à erreur de reconstruction égale, à valider en PPL). Ce qui
> garde de la valeur : le modèle comme **cible d'exécution** et l'étude **avant quantification**.

Ce rapport clôt le chantier ouvert le 22/11 et prépare le suivant : l'**élagage topologique** sur un modèle **non
quantifié** (§ 8).

Ligne de roadmap : **A5** (formats) ; suite en **A6** (élagage).

## 1. La question

Un modèle ternaire est-il un bon candidat pour Drave — pour le faire tourner, et pour y trouver la « structure qui bat
la taille » ? Trois sous-questions ont été mesurées : (a) la localité des origines et des destinations dans les poids,
(b) la structure des listes afférentes et efférentes (le sens des adresses), (c) ce qu'un ordre signifiant fait gagner
sur l'encodage des listes.

## 2. Le dispositif

- **Modèle de base** : `Qwen/Qwen3.8-27B` bf16 (27,78 G de paramètres, 18 fragments `safetensors`), lu par
  **requêtes HTTP partielles** (en-tête `safetensors` + `data_offsets`) — aucun téléchargement des 55,6 Go.
- **Modèle ternaire** : `Ternary-Bonsai-2-27B-Q2_0.gguf` (7,63 Go, `qwen35`, 26,87 G de poids ternaires,
  enveloppe d'échelle g128, rotation de Hadamard par blocs de 1024 avec signes explicites).
- **Matrices sondées** : couche 0 complète (`attn_qkv`, `attn_gate`, `ssm_out`, `ffn_gate`, `ffn_up`, `ffn_down`),
  `up_proj`/`down_proj` des couches 3, 4, 15, 23, 31, 39, 47, 63, `q_proj` L3, `attn_qkv` L32, `lm_head`
  (248 320 × 5 120).
- **Machine** : Hauru, CPU pour les analyses (tris, produits creux, spectres), **GPU pour la référence de qualité**.
- **Référence de qualité** : `llama-perplexity` sur l'arbre amont `8d60873` compilé pour SM 7.5 →
  **PPL 4,7165 ± 0,177** sur la prose du dépôt, `Paris` en sortie, **pp512 619,8 t/s · tg128 32,94 t/s** sur une
  RTX 5000, **2 cartes en layer split +5 %** seulement.
- **Outils écrits** : lecteur `safetensors` par plages, Hadamard normalisée par blocs, dé-tournement validé sur
  matrice plantée, métriques de fenêtre / Jaccard / entropie des écarts.

## 3. Ce qui est mesuré

| thème | chiffre | verdict |
|---|---|---|
| localité des poids | fenêtre d'origines = **W/n_in** au dixième près (2,5 · 5 · 10 · 20 · 40 · 80 % pour 128→4 096) | aucune |
| lignes du bf16 | part du décile supérieur **0,444** contre **0,439** pour une gaussienne | gaussiennes |
| dé-tournement Hadamard | primal **indiscernable de deux nuls** (3 875 dims contre 3 870/3 896) ; robuste au segment de signes | ne récupère rien |
| rotation | erreur ternaire identique à la base primale sur `qkv`, **+2,2 %** sur `down` | n'aide pas |
| couches du milieu | fenêtre identique à `B = 32` et `B = 128` sur 0/15/23/31/39/47/63 ; seule la couche 63 diffère (rang 77 % contre 86-89 %, lignes 3,82×) | pas de spécialisation visible |
| dernière couche, afférent | 18 hubs, dim 3994 dans **79 %** des 248 320 listes, norme **4,8×**, r = **0,937** avec la présence ; **5 067/5 120** dims lues par < 5 % | structure de magnitude |
| dernière couche, efférent | les jetons poussés par une dimension : mélange multilingue sans famille | pas de structure |
| liste afférente = sens | traductions dans le top-10 : **12 %** (0 % au hasard) ; rappel morphologique **4,9 %** (0 %) | faible mais réel |
| deux axes par couche | le seul axe structuré est l'**efférent de la couche 0** : 40 hubs, **tous dans `v`**, 36/48 têtes, 12× le nul | précoce et unilatéral |
| espace d'indices global | couches 15-47 : r = 0,90-0,97 ; **couche 31 vs tête : r = +0,009** | pas global |
| spectre des colonnes | 15 axes au-dessus du bruit (bord 4,00) mais **2 %** de la trace | faible |
| ordre signifiant | listes au plancher d'entropie à 0,3 % près ; gain de l'ordre **−0,1 à −2,4 %** | quasi nul |
| représentation | masque 40 % + signes + échelles = **7 663 bits** contre **8 756** pour le ternaire dense, à erreur égale | **−12,5 %** |

## 4. Ce qui est fermé

1. **Chercher une localité d'ordre dans les poids** : fermé. Ni le bf16 ni le ternaire n'en ont, à aucune
   granularité testée ; un objet i.i.d. est invariant par permutation, et la mesure le confirme à la quatrième
   décimale.
2. **Récupérer la structure par dé-tournement** : fermé. La transformée est orthogonale donc sans effet sur le Gram, et
   l'alignement sur les axes a été détruit par la quantification — mesuré contre deux nuls.
3. **Réduire l'entropie par réorganisation des adresses** : fermé. Les listes sont au plancher ; le gain maximal est de
   2,4 %, et c'est un gain d'encodage, pas de contenu.
4. **Un espace d'indices unique pour le modèle** : fermé. Le corps partage un profil (r ≥ 0,90), la tête a le sien
   (r ≈ 0).

## 5. Ce qui reste ouvert

1. **La représentation** : le masque à 40 % promet **−12,5 %** à erreur de reconstruction égale. Non validé en
   **PPL** — c'est la seule ligne qui peut encore rendre des octets. Elle exige un écrivain GGUF (Q2_0 + en-tête
   `prism.hadamard`), avec le contrôle « même seuil que le fichier » qui doit reproduire 4,7165.
2. **L'activité** : tout ce rapport porte sur les **poids**. L'activité est le seul endroit où le modèle peut encore
   avoir de la structure — et c'est elle qui décide du régime événementiel par étage. Mesure : densité d'activation
   par couche, avec masque aléatoire de même densité.
3. **La quantification Drave** : colonnes normalisées repliées dans l'activation (−0,4 à −0,7 % d'erreur, 10 Kio par
   matrice, préserve le profil que la rotation aplatit), blocs de rotation plus petits, hubs explicités.

## 6. Les corrections que l'étude a dû faire

Quatre erreurs attrapées par les contrôles — elles font partie du résultat :

| erreur | ce qui l'a attrapée | conséquence |
|---|---|---|
| « 12-14 % de gain de l'ordre » | la formule `Σ log₂(écart)` sous-estime le code ; l'entropie des écarts donne 0-2,4 % | le gain réel est 5× plus petit |
| « 5 sondes sur 6 sont sémantiques » | métrique automatique sur des listes fixées d'avance | 12 % de traductions, 4,9 % de morphologie |
| « groupement par blocs d'entrée » | blocs **aléatoires** de même taille | artefact d'échantillon (1,02 contre 1,09) |
| « ne pas utiliser le GPU » | relecture de la règle 11 : les GPU sont réservés **à** Drave, pas interdits à Drave | le GPU sert aux mesures qui y gagnent |

## 7. Ce qui est réutilisable

- **Outils** : lecteur `safetensors` par plages (aucun téléchargement complet), Hadamard par blocs,
  dé-tournement validé, métriques fenêtre/Jaccard/entropie, analyse des deux axes.
- **Artefacts** : l'arbre amont compilé (`IA/src/llama-upstream`, SM 7.5, `-Xcompiler -U_GNU_SOURCE` — nécessaire
  depuis glibc 2.43), le fichier ternaire et le bf16 de base en cache.
- **Références** : **PPL 4,7165 ± 0,177** (même extrait, même dispositif), 619,8 t/s de préremplissage, 32,94 t/s de
  génération sur une carte.
- **Pièges connus** : le vocabulaire est en encodage octet (`Ġ` = espace, accents en mojibake) ; les indices `n_in`
  des tableaux top-k valent `k` (deux heures perdues) ; `np.add.at` est inutilisable à cette échelle.

## 8. Le programme suivant : l'élagage topologique sur un modèle non quantifié

La leçon centrale — **la structure doit être étudiée avant la quantification** — définit le programme suivant : un
**grand modèle non quantifié**, et des élagages **topologiques** plutôt que par magnitude.

- **Objet** : `Qwen3.8-27B` bf16 (déjà accessible par plages ; 55,6 Go évitables) ou un modèle plus petit pour les
  itérations rapides. À trancher au démarrage.
- **Hypothèse** : un élagage guidé par la **topologie des relations** (hubs afférents/efférents, communautés de
  listes, centralité spectrale, résistance effective) préserve mieux la perplexité, à densité égale, qu'un élagage par
  magnitude — et surtout il **réduit le coût de représentation** (le plancher d'entropie du masque), ce que la
  magnitude ne garantit pas.
- **Élagages à comparer** : magnitude (référence), structuré (têtes, canaux, blocs), support creux avec repousse
  (type RigL), et **topologique** (par les mesures de ce rapport).
- **Contrôles obligatoires** : élagage aléatoire à densité égale ; et un contrôle de *coût* — un élagage qui ne réduit
  pas l'entropie du masque n'est pas un gain Drave, même s'il préserve la PPL.
- **Métriques** : PPL (référence 4,7165), erreur de reconstruction, structure conservée (rétention des hubs, Jaccard
  des listes), et **coût en bits** de la représentation obtenue.

## 9. Ce qui pourrait rendre ce rapport faux

- **Une couche ou un modèle** : neuf matrices sur cinq couches, un seul modèle ; un autre modèle pourrait avoir une
  structure que celui-ci n'a pas.
- **La révision du bf16** peut différer de celle quantifiée par Prism (fichier du 04/11, dépôt du 07/11).
- **L'erreur de Frobenius n'est pas la PPL** : le −12,5 % de la représentation en masque est conditionnel.
- **Les mesures sont sur les poids** : l'activité n'est pas couverte, et c'est peut-être là que tout se joue.
- **Les moyennes cachent les queues** : la couche 63 et les hubs de la couche 0 sont des exceptions réelles ; un
  modèle plus grand en aura davantage.

## 10. Prochaines actions

1. **Écrivain GGUF** et PPL du masque à 40 % — contrôle : même seuil que le fichier doit reproduire 4,7165.
2. **Densité d'activation par couche** (GPU) — la mesure qui manque à tout ce rapport.
3. **Ouvrir le chantier d'élagage topologique** : choisir le modèle non quantifié, poser les quatre élagages et le
   contrôle de coût.

## 11. Les fiches et les données

- [Localité et structure des poids](rapport-localite-poids-27b.md) — [JSON](localite-poids-27b.json)
- [Indices sémantiques et deux axes](rapport-indices-semantiques-27b.md) — [JSON](indices-semantiques-27b.json)
- Mesures de référence : `llama-perplexity` 4,7165 ± 0,177 ; `llama-bench` pp512 619,8 · tg128 32,94 (une carte).
