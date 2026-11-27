# Le bloc `preuve` — le monde mathématique a son contrat

> **Ligne de roadmap** : **N6.4** (les trois mondes) · **Date** : 2026-11-27
> **Verdict** : ✅ **le monde mathématique est un bloc, pas un script.** Le contrat typé
> (`preuve → verdict`) rejoue les **42/42** entrées du corpus d'or CIC, rejette **36/36** preuves
> altérées d'un octet, rend le **même verdict** aux deux appels (**42/42** rejeux identiques), refuse
> une entrée malformée en la nommant, et coûte **4,27 ms** par preuve. C'est la **colonne M** du banc
> à trois colonnes : exacte, refusable, rejouable.
> **Dispositif** : `tools/bloc_preuve.py` (le bloc) au-dessus du vérificateur indépendant
> [`../tools/verificateur_cic.py`](../tools/verificateur_cic.py) (42/42, 36/36, 1 020 mutations
> exhaustives de `eq(2,2)`) ; le corpus `tools/tests/cic/corpus_dor_cic_v1.json` (46 714 o,
> sha256 vérifié, copie byte-identique de Panini).
> **Contrôles négatifs** : les 36 preuves altérées, l'entrée malformée, le rejeu, et la
> non-trivialité (le vérificateur exige qu'un noyau qui accepte tout et un noyau qui rejette tout
> **échouent** — 6 et 36 désaccords).
> **Ce qui pourrait le rendre faux** : le corpus est un **jouet** (42 entrées, un fragment CIC-lite) ;
> le bloc est **classique** (il ne lit pas la surface et ne prédit rien) ; l'indépendance est celle du
> vérificateur, pas du bloc ; et le coût (4,27 ms) est celui d'un fragment, pas d'une preuve réelle.
> **JSON** : [`bloc-preuve.json`](bloc-preuve.json) · **Bloc** :
> [`../tools/bloc_preuve.py`](../tools/bloc_preuve.py) · **Théorie** :
> [`../docs/theorie/trois-mondes.md`](../docs/theorie/trois-mondes.md).

## 1. Le contrat

| | contenu |
|---|---|
| **entrée** (type `preuve`) | `{preuve_hex, type_hex, empreinte}` — une preuve et son type en de Bruijn, l'empreinte `sha256(preuve ‖ type)` |
| **sortie** (type `verdict`) | `{verdict: "accepte" \| "rejette" \| "refus", code, ms}` |
| **refus** | `PREUVE_ENTREE` (champ manquant), `PREUVE_DECODE` (hex invalide), `PREUVE_OUVERTE` (preuve non close), `PREUVE_TYPE_OUVERT`, `PREUVE_TYPE_MAL_FORME`, `PREUVE_EMPREINTE` (hash faux) |
| **rejeu** | deux appels sur la même entrée rendent le **même** verdict et le même code |

**Ce que le bloc ne fait pas** : il ne lit pas la surface, il ne prédit rien, il ne produit pas de
degrés. Il **tranche** — c'est le monde mathématique, et c'est ce que le contrat lui demande.

## 2. Les mesures

| mesure | résultat |
|---|---|
| accords avec le corpus d'or | **42/42** (36 acceptés, 6 rejetés) |
| preuves altérées d'un octet rejetées | **36/36** |
| rejeux identiques (deux appels) | **42/42** |
| entrée malformée refusée | **oui**, code `PREUVE_ENTREE` |
| coût moyen par preuve | **4,27 ms** |
| temps du bloc complet (42 entrées) | **0,44 s** |

**Les contrôles plus lourds restent dans la porte** (`tools/porte-cic.sh`) : les **1 020** mutations
exhaustives de `eq(2,2)`, les **42/42** types altérés, le sha256 rejoué par une seconde
implémentation sans `hashlib`, et la non-trivialité (un noyau qui accepte tout fait 6 désaccords, un
noyau qui rejette tout en fait 36). Le bloc ne les duplique pas : il **réutilise** le vérificateur et
teste le **contrat**.

## 3. Ce que cela change pour les trois mondes

Le contrat de [`trois-mondes.md`](../docs/theorie/trois-mondes.md) § 3 dit qu'un bloc est défini par
sa **signature**, son **contrat**, sa **trace** et son **coût**. Le bloc `preuve` est le premier qui
les a tous les quatre :

| propriété du bloc | où elle est |
|---|---|
| **signature** | `preuve → verdict` (les deux types sont déclarés) |
| **contrat** | 42/42 + 36/36 + refus nommés + rejeu |
| **trace** | le JSON `bloc-preuve.json` : chaque entrée, son verdict, son code, son temps |
| **coût** | 4,27 ms par preuve (mesuré, pas estimé) |

**La colonne M du banc à trois colonnes est donc prête** : identité du sac (8/8), identité ordonnée
(8/8), preuve (42/42). La colonne F a son seuil calibré (τ_haut = 0,01) et sa limite (l'absence ne
se certifie pas). La colonne N a son natif (PPL 2,40) et sa sonde négative. **Le banc N6.6 peut
maintenant assembler les trois.**

## 4. Ce qui pourrait rendre cette fiche fausse

1. **Le corpus est un jouet.** 42 entrées, un fragment CIC-lite (Π, λ, app, ℕ, Id/J, Σ, Bool, Liste,
   Expr). 42/42 ne dit pas que le bloc vérifie **toutes** les preuves : il dit qu'il vérifie ce
   fragment, exactement. Un vrai texte mathématique demanderait un fragment plus large.
2. **Le bloc est classique.** Il ne lit pas la surface et ne prédit rien : son verdict ne dépend pas
   du natif. C'est voulu (le monde mathématique est exact), mais cela signifie que la **composition**
   avec les autres mondes n'est pas testée ici — elle est l'objet du banc N6.6.
3. **L'indépendance est celle du vérificateur.** Le bloc importe le vérificateur de Drave, qui
   n'importe rien de Panini ; mais un bug partagé entre le vérificateur et le bloc ne serait pas vu
   par ce test. La porte CIC (deux implémentations de SHA-256, mutations exhaustives) est la vraie
   garantie.
4. **Le coût est celui d'un fragment.** 4,27 ms pour `eq(2,2)` ne dit rien d'une preuve de 10⁶
   nœuds. Le coût d'un vrai noyau est une autre mesure.
5. **Le corpus d'or est une copie.** La copie de Drave est byte-identique à Panini (sha256 vérifié) ;
   si Panini change son corpus, la copie doit être re-tirée et le sha256 re-vérifié.

## 5. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/bloc_preuve.py`](../tools/bloc_preuve.py) | le bloc : contrat, refus, rejeu, mesures |
| [`bloc-preuve.json`](bloc-preuve.json) | les 42 entrées, les verdicts, les codes, les temps |
| [`../tools/verificateur_cic.py`](../tools/verificateur_cic.py) | le vérificateur indépendant (la garantie) |
| [`../tools/porte-cic.sh`](../tools/porte-cic.sh) | la porte : 42/42, 36/36, 1 020 mutations, non-trivialité |
| [`../docs/theorie/trois-mondes.md`](../docs/theorie/trois-mondes.md) | la théorie (le bloc, les trois colonnes) |

Reproduction :

```bash
python3 tools/bloc_preuve.py --autotest    # 42/42, 36/36, 42/42 rejeux, refus
python3 tools/porte-cic.sh                 # les contrôles lourds
```

## 6. Verdict

- **Le monde mathématique a son bloc** : une signature typée, un contrat (42/42, 36/36, refus,
  rejeu), une trace, un coût. Ce n'est plus un script, c'est une pièce du graphe.
- **La colonne M est prête** pour le banc à trois colonnes : identité du sac, identité ordonnée,
  preuve.
- **Ce qui reste** : le banc N6.6 (les trois colonnes ensemble), et un fragment plus large pour dire
  quelque chose d'un vrai texte mathématique.
