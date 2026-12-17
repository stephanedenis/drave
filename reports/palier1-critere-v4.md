# N — critère du palier 1 **v4** (proposition pré-enregistrée) : génération q28 conforme sur les données v3, porte N2 non atteinte (2,6835 vs 2,5, manque 0,1835)

> **Ligne de roadmap** : **N** (le palier 1) · **Date** : 2026-12-17 · **Statut** : proposition
> pré-enregistrée **avant** toute mesure sur graines de confirmation ; vérifiée rétroactivement sur
> les données v3, sans entraînement.
> **Verdict de la vérification rétroactive** : le critère **A (génération) v4** classe **q28 PASS**
> (une seule boucle tolérée sur 15 sorties), **73 M refusé** (6 boucles, 40 %, trigrammes max 5),
> **34 M refusé** (UTF-8 13/15, V14 0,064), **aléatoire et unigramme refusés** (UTF-8 0/5, V14 0,000
> et 0,014). Le critère **B (porte N2)** reste **non atteint** : le meilleur checkpoint validé
> `work/n2-clean-nuit/142m_rope_8k.pt` (142 M q28, sha256 `c1203b2a…825f`) donne **2,6835** en
> validation et **2,7368** en test ; il manque **0,1835** (val) et **0,2368** (test) avant 2,5.
> **Le palier 1 n'est donc PAS validé** : la génération q28 est conforme à A, mais B échoue, et A
> n'a pas encore été mesuré sur le checkpoint exact de B.
> **Dispositif** : vérification sans GPU sur [`palier1-critere-v3.json`](palier1-critere-v3.json)
> (5 prompts × 3 graines de développement = 15 sorties par modèle, top-40 / T = 0,5, 200 octets) et
> mesures de la porte N2 re-pinnée ([`porte-n2-repin.json`](porte-n2-repin.json),
> [`rapport-porte-n2-repin.md`](rapport-porte-n2-repin.md)).
> **Contrôles négatifs** : poids au hasard (architecture q28, graine 1 234), unigramme d'octets,
> bases 73 M et 34 M ; permutation des octets et déterminisme de la porte N2.
> **Ce qui pourrait le rendre faux** : v4 est écrit **après** avoir vu les 3 graines de
> développement v3 ; 5 prompts fixes ; juge heuristique ; séparation des boucles q28/73 M
> indicative sur 15 sorties (Fisher bilatéral 0,080) ; le q28 du banc (`q28.pt`, absolu, fenêtre 256)
> et le checkpoint de la porte (`142m_rope_8k.pt`, RoPE, fenêtre 512, +8 000 pas) sont deux
> checkpoints différents ; une seule graine d'entraînement ; corpus propre de 3,24 Mo.
> **JSON** : [`palier1-critere-v4.json`](palier1-critere-v4.json) (sha256
> `9c23e04404191de5e128d2a9ab6a7a467f9383304007ff441b2642e649c315e1`, à figer avant confirmation) ·
> **v3** : [`rapport-palier1-critere-v3.md`](rapport-palier1-critere-v3.md) · **N2** :
> [`rapport-n2-porte-propre-142m.md`](rapport-n2-porte-propre-142m.md) ·
> [`n2-porte-propre-142m.json`](n2-porte-propre-142m.json) · **Porte** : [`../tools/porte-n2.sh`](../tools/porte-n2.sh).

## 1. La question

Le critère v3 (5 prompts, 3 graines 1 234 / 7 / 42, boucle ≥ 12 o, décision **≥ 2 graines sur 3**)
a été franchi par **q28 142 M 2/3** (graines 1 234 et 7), mais **la graine 42 échoue sur une boucle
réelle** (`… du Parlement du Royaume-Uni a …`), le **73 M est refusé 0/3** (2 boucles à chaque
graine, trigrammes 5/5/3) et la **référence 34 M 0/3** (UTF-8 3/5 à la graine 1 234, V14 0,04–0,09,
ciment 0,30–0,33). Trois faiblesses restent : (1) la majorité 2/3 est fragile et le verdict dépend
de la graine ; (2) le seuil de boucle et le ciment sont des choix dont il faut montrer qu'ils ne
sont pas arbitraires — le **ciment du contrôle aléatoire (0,821) dépasse celui de q28 (0,566)** ;
(3) le banc de génération mesure `work/nuit-26-11/q28.pt` (absolu, fenêtre 256), alors que la
**porte N2** mesure `work/n2-clean-nuit/142m_rope_8k.pt` (RoPE, fenêtre 512, +8 000 pas sur
`data/corpus_propre`) à **2,6835**, au-dessus du seuil **2,5** de **0,1835**.

v4 répond aux trois : **décision jointe** sur toutes les sorties pré-enregistrées (plus de vote par
graine), **seuils ancrés** sur les écarts mesurés et **ciment rétrogradé en diagnostic**, et **deux
conditions conjointes A (génération) + B (porte N2 < 2,5 sur le même checkpoint épinglé)**.

## 2. Le critère v4 (proposition pré-enregistrée)

### 2.1 Condition A — génération

Protocole inchangé pour la comparabilité : **top-40 / T = 0,5**, **200 octets**, **5 prompts**
(« La France est », « Le chat », « Dans la ville », « Le gouvernement a décidé », « Paris est »),
**5 nouvelles graines de confirmation** (2 026, 2 718, 31 415, 1 618, 4 242) → **25 sorties** par
modèle. Greedy mesuré mais non jugeant ; 50 octets rapportés.

| règle | condition v4 | ce qu'elle sépare |
|---|---|---|
| **R1 UTF-8** | toutes les sorties strictes, 0 octet invalide | 34 M (13/15) et contrôles (0/5) |
| **R2 mots** | mots pleins V14 de la génération ≥ **0,50** en moyenne globale **et** ≥ **0,50** à chaque graine | 34 M (0,064) et contrôles (0,000 / 0,014) ; ne sépare pas q28 de 73 M |
| **R3 dégénérescence** | taux de sorties en boucle (**cycle ≥ 12 o** ou **segment ≥ 16 o répété ≥ 3 fois**) ≤ **10 %** (≤ 1/15 en développement, ≤ 2/25 en confirmation) **et** trigrammes de mots générés ≤ **3** sur chaque sortie | 73 M (40 %, trigrammes 5) ; q28 = 6,7 %, trigrammes 3 |
| **R4 syntaxe** | ≥ **4/5** sorties avec au moins une GV à chaque graine ; le **ciment** moyen est rapporté mais **non décisif** | plancher de structure ; ne discrimine pas les candidats |

**Décision A** : toutes les sorties de toutes les graines pré-enregistrées satisfont **R1 à R4**
(ET joint sur l'ensemble). Une boucle isolée est tolérée (q28 1/15), une dégénérescence
systématique non (73 M 6/15).

**Pourquoi ces seuils ne sont pas arbitraires** (données v3, tableau au § 3) :

- **V14 ≥ 0,50** : seuil déjà pré-enregistré en v2 (ancré sur le banc du 01/12 : 73 M 0,5455,
  34 M 0,1005) ; c'est **5,6 ×** le maximum du petit modèle 34 M (0,0885) et il reste **0,1654**
  sous le minimum de q28 (0,6654) ; tout seuil de (0,0885 ; 0,5875] sépare 34 M de 73 M.
- **Boucles ≤ 10 %** : placé entre q28 (1/15 = 6,67 %) et le 73 M (6/15 = 40 %) — **1,5 ×** le taux
  de q28, **4 ×** sous celui du 73 M ; à 25 sorties, 10 % = ≤ 2 boucles. Trigrammes ≤ 3 séparent q28
  (max 3) du 73 M (max 5) ; 3 ou 4 séparent encore.
- **Ciment retiré des règles décisives** : non monotone avec la qualité (aléatoire 0,821 > q28
  0,566 ; 73 M 0,587 > q28) ; le garder comme règle aurait été arbitraire. Il reste un diagnostic.
- **R4 (GV)** : plancher non discriminant (34 M et contrôles font 5/5) ; la séparation repose sur
  R1/R2 (34 M, contrôles) et R3 (73 M).

### 2.2 Condition B — porte N2

`bash tools/porte-n2.sh --mode chantier` sur le **même checkpoint candidat épinglé** :

- identité sha256 + taille + sidecar conformes ;
- **PPL val à 1 024 octets < 2,5** (code 0 en mode chantier) ;
- déterminisme `val == val_bis` ; contrôle négatif permutation > 100 ; test > val rapporté.

**Décision palier 1** : atteint ssi **A ET B** sur le même checkpoint, et **tous les contrôles
négatifs échouent**. Aujourd'hui : **A passe rétroactivement sur le q28 de base** (3 graines de
développement), **B échoue sur `142m_rope_8k.pt`** (2,6835 > 2,5), et **A n'est pas mesuré sur
`142m_rope_8k.pt`** → **palier 1 non validé**.

## 3. Ancrage des seuils (mesures v3)

| modèle | textes | UTF-8 strict | V14 moyen (min graine) | boucles | taux | trigr. max | GV min/graine | ciment moyen |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **q28 142 M** | 15 | 15/15 | **0,6810** (0,6654) | 1 | **6,67 %** | **3** | 4/5 | 0,5660 |
| palier 1 73 M | 15 | 15/15 | 0,6236 (0,5875) | 6 | **40,0 %** | **5** | 5/5 | 0,5873 |
| référence 34 M | 15 | 13/15 | 0,0638 (0,0441) | 0 | 0 % | 1 | 5/5 | 0,3180 |
| contrôle aléatoire (g1234) | 5 | 0/5 | 0,0000 | 0 | 0 % | 1 | 5/5 | **0,8213** |
| contrôle unigramme (g1234) | 5 | 0/5 | 0,0143 | 0 | 0 % | 1 | 5/5 | 0,3939 |

**Séparations** : q28 vs 34 M = facteur **10,7** sur V14 + UTF-8 15/15 contre 13/15 ; q28 vs 73 M
= **6,7 % vs 40 %** de boucles + trigrammes **3 vs 5** (le V14 seul ne sépare pas : 0,681 vs 0,624) ;
q28 vs contrôles = UTF-8 **15/15 vs 0/5**, V14 0,681 vs 0,000/0,014. La séparation des boucles
q28/73 M sur 15 sorties reste **indicative** : Fisher bilatéral **0,080** (unilatéral 0,037) ;
IC 95 % Wilson q28 [1,2 % ; 29,8 %], 73 M [19,8 % ; 64,3 %] — d'où les 25 sorties de confirmation.

Détail de la boucle q28 (graine 42, « Le gouvernement a décidé ») : cycle consécutif de **28 o**
`u Parlement du Royaume-Uni a` (segment 28 o, 2 occurrences, trigrammes 2), **une** sortie sur 15.
Le 73 M boucle aux trois graines : cycles 15/19 o (g1234), 13/30 o (g7), 24/21 o (g42), segments
jusqu'à 56 o, trigrammes 5/5/3.

## 4. Vérification sur les données présentes (sans entraînement)

Recalcul sur les textes sauvés de [`palier1-critere-v3.json`](palier1-critere-v3.json) (boucles,
segments, trigrammes, V14, GV, ciment), puis application de A :

| modèle / contrôle | R1 UTF-8 | R2 mots | R3 boucle | R4 GV | **A v4** | verdict v3 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **q28 142 M** | ✅ | ✅ | ✅ (1/15, 6,7 %) | ✅ | **PASS** | PASSE 2/3 |
| palier 1 73 M | ✅ | ✅ | ❌ (6/15, 40 %, trigr. 5) | ✅ | **refusé** | refusé 0/3 |
| référence 34 M | ❌ (13/15) | ❌ (0,064) | ✅ | ✅ | **refusé** | refusé 0/3 |
| aléatoire | ❌ (0/5) | ❌ (0,000) | ✅ | ✅ | **refusé** | refusé |
| unigramme | ❌ (0/5) | ❌ (0,014) | ✅ | ✅ | **refusé** | refusé |

Le verdict est le même que v3 sur les données de développement, mais avec une règle **jointe**
(non majoritaire), un seuil de boucle **ancré** et le **ciment retiré** comme règle décisive.

## 5. La porte N2 (condition B) : re-pin sur 2,6835, seuil 2,5 manqué de 0,1835

| point | checkpoint | val 1 024 | test 1 024 | permuté | manque à 2,5 (val) |
|---|---|---:|---:|---:|---:|
| **référence active (repin 17/12)** | `work/n2-clean-nuit/142m_rope_8k.pt` (142 M q28, sha `c1203b2a…825f`) | **2,6835** | **2,7368** | 2 113,03 | **0,1835** |
| archive (`--archive`) | `work/n2ac/propre512-8k.pt` (34 M, sha `37c5673b…eefc`) | 2,7856 | 2,8566 | 1 636,11 | 0,2856 |

Le détail des contrôles (déterminisme, permutation, test > val, mode chantier code 1, auto-test
d'identité code 1) est dans [`rapport-porte-n2-repin.md`](rapport-porte-n2-repin.md) et
[`porte-n2-repin.json`](porte-n2-repin.json). Les autres bras de [`n2-porte-propre-142m.json`](n2-porte-propre-142m.json)
restent : 142 M aléatoire 2,9612, 142 M lr 2e-4 2,8170, 34 M lr 1e-4 2,7551, 73 M aléatoire 2,8533,
73 M init palier 1 2,9303.

**Deux checkpoints à ne pas confondre** : le banc de génération v3 mesure `work/nuit-26-11/q28.pt`
(q28 de base, absolu, fenêtre 256, PPL sidecar 2,760 sur `wiki_mix`) ; la porte N2 mesure
`work/n2-clean-nuit/142m_rope_8k.pt` (q28 + 8 000 pas RoPE sur `corpus_propre`, PPL 2,6835).
A n'a **pas encore** été mesuré sur ce dernier : c'est une des actions de confirmation.

## 6. Contrôles négatifs, falsifiabilité et confirmation

**Contrôles obligatoires en confirmation** : poids au hasard (architecture q28, graine de poids
1 234) et unigramme d'octets du corpus, sur les 5 graines de confirmation → agrégés sur 25 sorties,
ils doivent **échouer A** (R1 ou R2) ; les baselines 73 M et 34 M doivent aussi échouer ; la porte
N2 doit être rouge sur `N2_PERMUTATION=identite` (code 1) et sur corpus/sidecar modifiés (code 2).

**Ce qui falsifie v4** :

1. un contrôle négatif (aléatoire ou unigramme) passe A sur les 25 sorties → le critère ne mesure
   pas la langue ;
2. un petit modèle (73 M ou 34 M) passe A alors que q28 échoue → le critère ne distingue pas ;
3. q28 échoue A sur les 5 nouvelles graines → la prédiction « q28 atteint la génération du palier 1 »
   est réfutée ;
4. B reste ≥ 2,5 → le palier 1 n'est pas atteint même si A passe ;
5. un seuil est modifié après avoir vu les sorties de confirmation → v4 est caduc ;
6. le checkpoint ou le corpus change (sha256) → la mesure n'est pas établie.

**Pré-enregistrement** : ce document et son JSON (sha256 `9c23e044…15e1`) doivent être committés
**avant** toute mesure de confirmation, sans modifier les seuils ensuite. La confirmation porte sur
5 graines neuves (**2 026, 2 718, 31 415, 1 618, 4 242**) × 5 prompts = **25 sorties** par modèle ;
les 3 graines (1 234, 7, 42) restent le jeu de développement.

```bash
# Vérification rétroactive de A sur les données v3 (sans GPU) :
python3 - <<'PY'
import json
d=json.load(open('reports/palier1-critere-v3.json'))
def juge(ag):
    textes=sum(x['textes'] for x in ag); strict=sum(x['utf8_strict'] for x in ag)
    inv=sum(x['octets_invalides'] for x in ag)
    v14=[x['mots_valides_v14_generation'] for x in ag]
    boucles=sum(x['boucles'] for x in ag)
    trig=max(x['repetition_trigrammes_generation_max'] for x in ag)
    gv=min(x['sorties_avec_gv'] for x in ag)
    r1=strict==textes and inv==0
    r2=sum(v14)/len(v14)>=0.50 and min(v14)>=0.50
    r3=boucles/textes<=0.10 and trig<=3
    r4=gv>=4
    return (r1,r2,r3,r4,all((r1,r2,r3,r4)))
for nom,m in d['modeles'].items():
    print(nom, juge([g['agregat'] for g in m['graines'].values()]))
for nom,c in d['controles'].items():
    print(nom, juge([c['agregat']]))
PY
# -> q28_142m (True, True, True, True, True) ; palier1_73m (..., False, True, False) ;
#    reference_34m / aleatoire / unigramme : (False, False, True, True, False)

# Porte N2 (B) :
bash tools/porte-n2.sh                 # vert non-régression, manque 0,1835 imprimé
bash tools/porte-n2.sh --mode chantier # ROUGE attendu (code 1), seuil 2,5 non atteint
bash tools/porte-n2.sh --archive       # archive 2,7856, vert non-régression
python3 tools/tests/test_porte_n2.py --integration

# Confirmation proposée (APRÈS ajout des options --graines/--modeles au banc et commit de v4) :
PYTHONPATH=. CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python tools/banc_palier1_critere_v3.py \
    --graines 2026,2718,31415,1618,4242 \
    --modeles q28_142m,palier1_73m,reference_34m --controles \
    --sortie reports/palier1-critere-v4-confirmation.json
```

**Avertissement** : le banc `tools/banc_palier1_critere_v3.py` actuel code en dur les graines
(1 234, 7, 42) et les modèles ; les options `--graines/--modeles` (ou un banc v4) sont à ajouter
avant de lancer la confirmation. De même, la mesure de A sur `142m_rope_8k.pt` exige le chargeur
RoPE (`work/n2ac/rope_model.py`) ; elle reste à faire.

## 7. Ce qui pourrait rendre cette proposition fausse

1. **Écrit après les 3 graines de développement v3** : l'ajustement (joint, 10 %, ciment retiré) est
   assumé et la confirmation sur 5 graines neuves est obligatoire.
2. **5 prompts fixes** : un autre prompt peut déclencher une autre boucle ; l'extension des prompts
   est laissée à une version ultérieure, pas glissée dans v4.
3. **Juge heuristique** (`bl.Heuristique`), pas le gold ; le ciment n'est pas monotone.
4. **R4 (GV) non discriminant** : la séparation repose sur R1/R2 (34 M, contrôles) et R3 (73 M).
5. **Puissance limitée** : 15 sorties en développement (Fisher 0,080 pour les boucles) ; les 25
   sorties de confirmation donneront plus de précision, sans garantir la significativité.
6. **Checkpoints différents** : A mesure le q28 de base, B mesure le 142 M fine-tuné RoPE ;
   exiger le même checkpoint est précisément une règle de v4, non encore exécutée.
7. **Une graine d'entraînement, corpus propre de 3,24 Mo** (~10 époques) : la PPL 2,6835 est
   ponctuelle et `work/`/`data/` ne sont pas versionnés.

## 8. Fichiers

| fichier | rôle |
|---|---|
| [`palier1-critere-v4.json`](palier1-critere-v4.json) | critère v4 pré-enregistré, ancrages, vérification v3, contrôles, commandes |
| [`palier1-critere-v3.json`](palier1-critere-v3.json) | les 3 modèles × 3 graines et les contrôles (source de la vérification) |
| [`rapport-palier1-critere-v3.md`](rapport-palier1-critere-v3.md) | la mesure et le verdict v3 |
| [`rapport-porte-n2-repin.md`](rapport-porte-n2-repin.md) · [`porte-n2-repin.json`](porte-n2-repin.json) | le re-pin de la porte N2 sur 2,6835 et l'archive 2,7856 |
| [`n2-porte-propre-142m.json`](n2-porte-propre-142m.json) | les bras 142 M / 73 M / 34 M (PPL val/test) |
| [`../tools/porte-n2.sh`](../tools/porte-n2.sh) · [`../tools/porte_n2.py`](../tools/porte_n2.py) · [`../tools/tests/test_porte_n2.py`](../tools/tests/test_porte_n2.py) | la porte re-pinnée et sa garde |

## 9. Verdict

- **A (génération) v4** : q28 **PASS** (15/15 UTF-8, V14 0,681, 1 boucle/15, trigrammes 3, GV ≥ 4/5) ;
  73 M **refusé** (40 % de boucles, trigrammes 5) ; 34 M et contrôles **refusés** (UTF-8/V14).
- **B (porte N2)** : `142m_rope_8k.pt` **2,6835 val / 2,7368 test**, seuil **2,5 non atteint**,
  manque **0,1835** (val) / **0,2368** (test) ; porte verte en non-régression (marge 0,1165).
- **Palier 1** : **non validé** — A passe sur le q28 de base (rétroactif), B échoue, et A doit être
  mesuré sur le checkpoint exact de B.
- **Prochaine action** : committer v4 tel quel, ajouter `--graines/--modeles` (ou banc v4) et le
  chargeur RoPE, mesurer A sur `142m_rope_8k.pt` et sur les 5 graines neuves ; ne toucher aux
  seuils qu'après la confirmation, jamais avant.
