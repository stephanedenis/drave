# Le modèle local 3–7 B — 23/24 pour le 3 B, 123 tok/s (Phase C)

> **Statut** : ✅ **mesuré le 2026-11-30 à 08 h 55** : sur le banc de **24 invites** (20 questions
> factuelles + 4 consignes de forme), **Qwen2.5-3B-Instruct Q4_K_M fait 23/24 (95,8 %)** à
> **122,7 tok/s** et **Qwen2.5-7B-Instruct Q4_K_M fait 23/24 (95,8 %)** à **70,9 tok/s**, sur les
> **2 × Quadro RTX 5000 (16 Go)** de la machine ; le **0,5 B** (base) fait **17/24 (70,8 %)** et le
> **1,5 B R1-distill** **10/24 (41,7 %)**. Démarrage du serveur : **2–3 s**.
> **Verdict** : ✅ **le 3–7 B est validé** — le **3 B** est le **meilleur compromis** (23/24 et
> 10/10, 2,1 Go, **126 tok/s**) ; le 7 B **n'ajoute rien** (mêmes scores) et coûte **1,7× plus de
> temps** ; le 0,5 B **hallucine** (17/24 : Brésil « français », Joconde « Monet », planète « la
> Terre », 4 continents, *Roméo* « La Fontaine », vitesse de la lumière ×1 000) et n'est pas un
> assistant ; le 1,5 B distill est un modèle de **raisonnement** (8/10 au dur) au français cassé.
> **Dispositif** : [`../tools/banc_modele.py`](../tools/banc_modele.py) ; `llama-server` (CUDA,
> `-ngl 99`) ; l'API `/v1/chat/completions` (le gabarit de chat du modèle) ; température 0 ;
> **120 jetons** (512 pour le distill) ; le score = sous-chaînes attendues dans la réponse
> normalisée ; **JSON** : un par modèle.
> **JSON** : les quatre du banc facile ([3 B](banc-modele-qwen2.5-3b-instruct-q4_k_m.json) ·
> [7 B](banc-modele-qwen2.5-7b-instruct-q4_k_m-00001-of-00002.json) ·
> [0,5 B](banc-modele-Qwen2.5-0.5B-Q8_0.json) · [1,5 B](banc-modele-deepseek-r1-distill-qwen-1.5b-q4_k_m.json))
> et les quatre du banc dur ([3 B](banc-modele-dur-qwen2.5-3b-instruct-q4_k_m.json) ·
> [7 B](banc-modele-dur-qwen2.5-7b-instruct-q4_k_m-00001-of-00002.json) ·
> [0,5 B](banc-modele-dur-Qwen2.5-0.5B-Q8_0.json) · [1,5 B](banc-modele-dur-deepseek-r1-distill-qwen-1.5b-q4_k_m.json)).

## 1. Les chiffres

| modèle | taille | quant. | **facile /24** | **dur /10** | tok/s | démarrage | temps (24 faciles) |
|---|---:|---|---:|---:|---:|---:|---:|
| **Qwen2.5-3B-Instruct** | **2,1 Go** | Q4_K_M | **23/24 (95,8 %)** | **10/10 (100 %)** | **125,9** | 2,1 s | **6,3 s** |
| Qwen2.5-7B-Instruct | 4,7 Go | Q4_K_M | 23/24 (95,8 %) | 10/10 (100 %) | 73,0 | 3,1 s | 10,8 s |
| Qwen2.5-0.5B (base) | 0,5 Go | Q8_0 | 17/24 (70,8 %) | 5/10 (50 %) | 282,2 | ~1,5 s | 4,2 s |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,1 Go | Q4_K_M | 10/24 (41,7 %) | 8/10 (80 %) | 213,2 | 2,1 s | 26,1 s |

Les 24 invites : 20 questions factuelles à réponse vérifiable (« capitale de la France »,
« 17 × 23 », « TCP », « 1789 »…) et 4 consignes de forme (« réponds uniquement par OUI », « une
phrase de cinq mots », « trois couleurs », « traduis *le chat dort* »). Le score est un **décompte
de sous-chaînes** dans la réponse normalisée — grossier, reproductible, sans jugement humain.

### 1 bis. Le banc dur — 10 questions de raisonnement

Un second banc, plus dur, pour départager : heure d'arrivée d'un train (9 h 15 + 2 h 45), le
problème des **trois machines** (3 pièces en 3 minutes → 100 machines, 100 pièces), le plus petit
premier > 50, les deux tiers de 12, la capitale de l'Autriche, **2026 en chiffres romains**, l'aire
d'un rectangle 6 × 4, le jour à +10 depuis mardi, les côtés d'un dodécagone, la moitié de 2¹⁰.

**Le 3 B et le 7 B font 10/10** ; le 0,5 B **5/10** ; le 1,5 B distill **8/10** (le raisonnement
lui convient mieux que les faits, mais son français reste cassé). **La conclusion ne change pas :
le 3 B égale le 7 B pour 1,7× moins de temps.**

## 2. Ce que les échecs disent

- **0,5 B** : les erreurs sont des **hallucinations** franches — Brésil « français », Joconde
  « Monet », planète la plus proche « la Terre », **4 continents**, *Roméo et Juliette* « de
  La Fontaine », vitesse de la lumière **299 792 458 000 m/s** (×1 000). C'est le modèle que le
  plan jugeait inutilisable ; le banc le confirme.
- **1,5 B R1-distill** : le modèle de **raisonnement** écrit un long raisonnement (512 jetons) et
  rend un français cassé (« la français », « l'Éarth », « Roméo and Juliette… The Office »). Le
  banc n'est pas fait pour lui ; il est **hors comparaison**.
- **3 B et 7 B** : une seule erreur au banc facile, la **consigne de forme** « une phrase de cinq
  mots » — le 7 B écrit *« Ciel bleu et calme. »* (4 mots), le 3 B une phrase de 6 mots. Les 20
  questions factuelles passent **toutes**. La consigne de forme est le vrai test : elle sépare un
  modèle qui **sait** d'un modèle qui **suit une instruction**.
- **Deux corrections de banc, déclarées** : (1) à 120 jetons, les réponses du banc dur étaient
  **tronquées** avant la conclusion — le banc dur tourne à **384 jetons** ; (2) la question des
  machines acceptait « 3 » et refusait « trois minutes » : l'accept est la **phrase de conclusion**
  (« cent pièces en trois minutes »), pas le nombre nu. Après correction, 3 B et 7 B font 10/10.
- **Une question a été remplacée** : « combien de continents ? » — le 7 B répond **cinq**, ce qui
  se défend (5, 6 ou 7 selon les conventions) ; le banc ne doit pas trancher une convention. Elle
  est remplacée par « combien de joueurs de football sur le terrain ? » (11).

## 3. Les contrôles et les limites

- **Le gabarit de chat est appliqué** : les réponses passent par `/v1/chat/completions`, pas par un
  simple complément de texte ; sans lui, le 1,5 B répond « la capitalite de la France ».
- **Température 0** : le banc mesure la réponse la plus probable, pas la diversité.
- **24 invites, une langue (français), des questions faciles** : c'est un **plancher**, pas une
  évaluation de raisonnement. Un modèle peut réussir les 20 faits par cœur et échouer sur une
  question nouvelle.
- **Le 3 B et le 7 B sont à égalité (23/24)** : sur 24 invites, l'écart n'est pas significatif ;
  le 7 B n'est **pas** meilleur ici, et il est **1,7× plus lent**.
- **La mémoire** : 16 Go par GPU ; le 3 B (2,1 Go) laisse de la place, le 7 B (4,7 Go) aussi, le
  14 B (9 Go) tiendrait, le 22 B (13 Go) serait juste.
- **Le 1,5 B distill** est un modèle de raisonnement : 512 jetons ne suffisent pas toujours, et le
  gabarit Qwen n'est pas le sien ; il est déclaré hors comparaison.

## 4. Ce que ça change pour le quotidien

Le plan disait « un modèle 3–7 B est le levier le plus rentable ». C'est **mesuré** : le 3 B passe
de **70,8 % à 95,8 %** par rapport au 0,5 B, à **123 tok/s** sur GPU, pour **2,1 Go** et **0 $**.
**La recommandation est le 3 B** : il tient dans 16 Go, démarre en 2 s, et ne coûte rien. Le 7 B
reste disponible pour les cas difficiles, mais ce banc ne lui trouve pas d'avantage.

L'assistant local devient **utilisable** : `python3 tools/drave_quotidien.py chat-local` (ou
`chat-local "question"` pour une fois) démarre `llama-server` sur le 3 B, tient la conversation et
s'arrête en sortant — testé : « capitale de la France ? » → *Paris* ; « qui a écrit Les
Misérables ? » → *Victor Hugo*, puis « en quelle année est-il né ? » → *1802*. La bibliothèque
(`search-livre`) et la RSN (vérifier, composer) sont les autres briques du quotidien.

## 5. La suite

- **Un banc plus dur** : raisonnement à plusieurs étapes, français long, questions sans réponse
  unique — le 3 B y perdra sans doute des points, et c'est là que le 7 B ou le 14 B pourraient
  payer.
- **Le 14 B local** (`deepseek-r1-distill-qwen-14b-q4_k_m.gguf`, 9 Go) : il **se charge** et
  répond (**33–40 tok/s** à `-ngl 99`, **6,4 tok/s** à `-ngl 20`), mais son serveur **tombe après
  quelques requêtes** (connexion fermée) : `-ngl 99` vers la 10–13ᵉ, `-ngl 20` vers la 6ᵉ ; trois
  bancs interrompus (9/24, 13/24, **0/10**). **Instabilité du serveur**, pas un verdict sur le
  modèle : il répond juste (Paris) quand le serveur vit. À reprendre avec un **binaire ou une
  machine plus stables**.
- **L'intégration** : `tools/chat.py` parle au moteur Drave (non construit) ; un `drave
  chat-local` branché sur `llama-server` rendrait l'assistant accessible depuis le CLI.
- **Le choix** : le 3 B par défaut, le 7 B/14 B sur demande, le 0,5 B retiré de l'usage.

**Ligne de roadmap** : **B** (l'intelligence — la langue et la réponse) et la **Phase C** du plan
d'usage.
