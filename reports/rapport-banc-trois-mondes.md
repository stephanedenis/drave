# Le banc à trois colonnes — les trois mondes mesurés, la composition spécifiée

> **Ligne de roadmap** : **N6.6** (les trois mondes) · **Date** : 2026-11-27
> **Verdict** : ✅ **les trois colonnes existent, et chacune a sa meilleure pièce mesurée** : le
> **neuronal** (PPL **2,40**, **0,87** mot valide, la lecture `mots` **0,0190**), le **flou** (degré
> calibré τ_haut **0,01**, lexique 30 k : couverture **90,4 %**, **p 0,010**), le **mathématique**
> (sac **8/8**, ordre **8/8**, format **12/12** refus, preuve **42/42**). ⚠️ **La composition n'est pas
> encore exécutée** : elle a un **contrat** (RSN v0) et **trois blocs** (identité, flou, preuve), mais
> le moteur ne les exécute pas — le format est un **sidecar**. La règle de Pareto (« aucune régression
> sur N/F/M, un gain là où la composition apporte ») n'est donc **pas encore évaluable**. La pièce
> manquante est **N6.6c : la porte du moteur**.
> **Dispositif** : `tools/banc_trois_mondes.py` lit **11** JSON de résultats déjà committés (génération,
> sonde, lectures, flou, lexique 30 k, RSN, format, preuve, modèle) et les assemble ; il ne mesure rien
> de neuf. Le JSON est [`banc-trois-mondes.json`](banc-trois-mondes.json).
> **Contrôles** : chaque colonne renvoie à sa fiche et à ses contrôles (permutations, altérations,
> refus). Le banc, lui, n'ajoute pas de contrôle : il **ne prétend rien**.
> **Ce qui pourrait le rendre faux** : les colonnes ne sont pas mesurées sur le même corpus (sous-titres
> pour la cible, DUDH pour la sonde et le flou, le corpus d'or jouet pour la preuve) ; le banc est une
> **synthèse**, pas une expérience ; et il pourrait donner l'illusion que la composition est faite alors
> qu'elle est **spécifiée**.
> **JSON** : [`banc-trois-mondes.json`](banc-trois-mondes.json) · **Outil** :
> [`../tools/banc_trois_mondes.py`](../tools/banc_trois_mondes.py).

## 1. Les trois colonnes

| colonne | meilleure pièce | le chiffre | garantie | limite |
|---|---|---|---|---|
| **N — neuronal** | le lexique (l'instrument), pas le modèle | corr. **0,346**, **p 0,010** ; le natif : PPL **2,40**, **0,87** mot valide, lecture `mots` **0,0190** (p 0,040) | prédire, couvrir l'**ouvert** | pas d'identité ; la lecture `mots` ne bat pas le lexique (0,0219) |
| **F — flou** | le degré calibré et l'`inconnu` | τ_haut **0,01** ; **0/2 922** basculements au-dessus de 0,02 ; `inconnu` → instabilité ρ **0,19** (n.s.) | degrés, ambiguïté, **inconnu** | l'absence ne se certifie pas ; l'`inconnu` n'est pas la stabilité ; les noms dominent |
| **M — mathématique** | le sac, l'ordre, la preuve | sac **8/8**, ordre **8/8**, format **12/12** refus, preuve **42/42**, **36/36** altérées, rejeu **42/42** | identité **exacte**, preuve, rejeu | corpus d'or **jouet** ; niveaux heuristiques ; la porte moteur manque |

**La lecture honnête** : dans la colonne N, la meilleure pièce n'est **pas** le modèle — c'est le
lexique. Le natif ne gagne pas la colonne neuronale ; il fournit une **lecture** (`mots`) qui approche
l'instrument. C'est le résultat de N6.3b/N6.3b2, et le banc ne le maquille pas.

## 2. La composition — ce qui est fait, ce qui manque

| pièce | état | où |
|---|---|---|
| **le contrat** (RSN v0) | ✅ spécifié et implémenté | [`format-rsn.md`](../docs/implantation/format-rsn.md), `rsn_codec.py` |
| **le bloc `identite`** | ✅ outil (produit, hash, 12 refus) | `rsn_codec.py`, `rsn_atomes.py` |
| **le bloc `flou`** | ✅ outil (degrés, τ, Ł3, inconnu) | `flou_calibration.py`, `rsn_atomes.py` |
| **le bloc `preuve`** | ✅ bloc typé (42/42, refus, rejeu) | `bloc_preuve.py` |
| **la porte du moteur** | ❌ la pièce manquante | le moteur numpy ne refuse pas un `rsn` invalide, n'exécute pas les blocs |
| **le banc N6.6** | ✅ ce document | `banc_trois_mondes.py` |

**Ce que la composition a** : un contrat, trois blocs, un format refusable, une preuve exacte.
**Ce qu'elle n'a pas** : l'**exécution** — un modèle qui rend un `rsn`, un moteur qui le refuse s'il
est invalide, et un banc qui compare la composition aux mondes seuls. C'est **N6.6c**, et c'est une
tâche de code (pas de mesure) : le moteur numpy doit appeler `verifier()` sur le sidecar et refuser.

## 3. La règle de décision (théorie § 9)

| colonne | tâche | référence (le monde seul) | ce que la composition doit faire |
|---|---|---|---|
| **N** | prédire, couvrir | le natif (PPL 2,40) | ≤ la PPL + ε, et la lecture `v14` ≥ le lexique |
| **F** | degrés, `inconnu` | le lexique calibré | l'`inconnu` doit prédire l'erreur **là où il le peut** (la restitution), pas la stabilité |
| **M** | identité, preuve | le codec | même sac → même produit, ordre différent → hash différent, 42/42 |

**Statut actuel de la règle** :

- **M** : ✅ tenue (les identités et la preuve sont exactes).
- **F** : ⚠️ partielle (le degré est calibré pour la présence ; l'`inconnu` n'est pas un prédicteur
  général).
- **N** : ⚠️ la colonne est tenue par le **lexique**, pas par le natif ; la composition n'ajoute pas
  encore.
- **La comparaison composition ↔ mondes seuls** : ❌ pas encore, faute de moteur.

## 4. Ce que le banc dit du programme

1. **Les trois mondes sont réels** : chacun a une pièce mesurée, avec un chiffre et un contrôle. Ce
   n'est plus un vocabulaire.
2. **Le maillon faible est le neuronal** : le modèle ne bat pas le lexique pour les atomes, et sa
   meilleure lecture (`mots`) est une approximation de l'instrument. La composition ne peut pas
   prétendre au Pareto tant que ce maillon n'est pas meilleur.
3. **Le maillon fort est le mathématique** : identités exactes, format refusable, preuve exacte. C'est
   là que la composition a le plus à offrir — et c'est là qu'elle est la plus facile à exécuter
   (classique, déterministe).
4. **La porte est une tâche de code** : faire refuser au moteur un `rsn` invalide, et exécuter les
   blocs `identite`/`flou`/`preuve` sur un texte. C'est le prochain pas, et il rendra la règle de
   Pareto **évaluable**.

## 5. Ce qui pourrait rendre cette fiche fausse

1. **Les colonnes ne sont pas sur le même corpus.** N : sous-titres (la cible) et DUDH (la sonde) ;
   F : DUDH (la calibration) et sous-titres (le lexique) ; M : le corpus d'or jouet. La comparaison
   est **structurelle**, pas un score.
2. **C'est une synthèse, pas une expérience.** Le banc ne mesure rien ; il lit des JSON déjà
   committés. Une erreur dans une fiche source se propage ici.
3. **Le mot « composition » est ambigu.** Ici, il désigne le **contrat** (les blocs qui se parlent),
   pas l'exécution d'un modèle qui rend un `rsn`. La fiche le dit, mais un lecteur pressé pourrait
   croire que c'est fait.
4. **Les chiffres sont datés** (27/11). Les JSON sources peuvent changer ; le banc doit être relancé.
5. **Le corpus d'or est un jouet** (42 entrées) : la colonne M est exacte **sur ce fragment**, pas sur
   un vrai texte mathématique.

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/banc_trois_mondes.py`](../tools/banc_trois_mondes.py) | le banc (lit les JSON, assemble, statue) |
| [`banc-trois-mondes.json`](banc-trois-mondes.json) | les trois colonnes et la composition |
| [`rapport-ecart-natif-nipada.md`](rapport-ecart-natif-nipada.md) · [`rapport-rsn-atomes.md`](rapport-rsn-atomes.md) · [`rapport-format-rsn.md`](rapport-format-rsn.md) · [`rapport-flou-calibration.md`](rapport-flou-calibration.md) · [`rapport-bloc-preuve.md`](rapport-bloc-preuve.md) · [`rapport-sonde-atomes.md`](rapport-sonde-atomes.md) · [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) · [`rapport-chef-v14-lectures.md`](rapport-chef-v14-lectures.md) | les pièces |
| [`../docs/theorie/trois-mondes.md`](../docs/theorie/trois-mondes.md) | la théorie (N6, les ports, la règle) |

Reproduction :

```bash
python3 tools/banc_trois_mondes.py
```

## 7. Verdict

- **Les trois colonnes sont mesurées** : N (PPL 2,40, `mots` 0,0190), F (τ 0,01, couverture 90,4 %),
  M (sac 8/8, ordre 8/8, preuve 42/42).
- **La composition est spécifiée et outillée** : contrat RSN, trois blocs, format refusable.
- **Elle n'est pas exécutée** : la porte du moteur (N6.6c) manque. La règle de Pareto n'est pas
  évaluable.
- **Le programme est plus honnête qu'avant** : il sait ce que chaque monde garantit, ce que chacun
  échoue à garantir, et ce qui reste à construire pour les composer.
