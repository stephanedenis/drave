# I07 — Corpus et sondes multi-formats / actions

> **Statut** : mesurée · **Priorité** : P1 · **Programme** : I · **Dépend de** : I01, I02
> **Ligne de roadmap** : I1.3 · **Résultats** : [`rapport-i07-corpus-interactions.md`](../../../reports/rapport-i07-corpus-interactions.md) — invariance 12/12, sonde format 0,1667 (fuite 1,0), classe 1,0 → mélangée 0,0, actions 36/36, refus 6/6 ; **A3** [`rapport-i07-robustesse.md`](../../../reports/rapport-i07-robustesse.md) — 60 docs, 3 classes, 5 folds : format 0,1667 partout, fuite 1,0, classe 1,0, mélangée 0,0, invariance 60/60, 0 collision, 6/6 contrôles
> **Résumé** : Un corpus parallèle d'objets neutres rendus en plusieurs formats et de traces d'actions avec pré/postconditions, et les sondes qui prouvent neutralité, informativité et invariance.
> **Glossaire** : [RSN](../../theorie/glossaire/entrees/representation-semantique-neutre.md) · [contrôle négatif](../../theorie/glossaire/entrees/controle-negatif.md)

## Le besoin

On ne peut pas prétendre qu'un format est neutre ou qu'une action est reproductible sans un
corpus et des contrôles. Pour la langue, le gold 612 et ses contre-épreuves existent ; pour les
jeux, le corpus de surfaces existe ; pour les formats et les actions, **rien**. Le corpus doit
être construit par le code (reproductible) : un même objet neutre rendu en 3+ formats, des traces
d'actions avec préconditions/effets, des cas d'ambiguïté, des paires équivalentes et des paires
négatives.

## Le contrat

| élément | contenu |
|---|---|
| **corpus formats** | objets neutres × formats pilotes (console-texte, html, json-rsn, tableau) ; paires équivalentes et paires négatives ; déséquilibre contrôlé |
| **corpus actions** | demandes de surface (console, HTTP, UI) → action attendue ; traces avec pré/postconditions, permissions, refus attendus |
| **sondes** | format (doit échouer), classe (doit réussir), ordre, neutralité par format, informativité |
| **gold** | gold d'interaction (à définir, lié au gold de pensée T15) ; tenu à l'écart |
| **refus** | corpus incomplet, étiquette manquante, paire non étiquetée → refus nommé, pas de complétion |

## L'état

**Mesurée le 2026-12-16** — 12 docs × 6 formats (72 surfaces), invariance **12/12**,
0 collision ; sonde format **0,1667** (fuite injectée **1,0**), sonde classe **1,0** (mélangée
**0,0**) ; 12 actions × 3 surfaces, **36/36** interprétations, parité **12/12**, refus **6/6**.
Porte [`porte-corpus-interactions.sh`](../../../tools/porte-corpus-interactions.sh) verte ; JSON
[`i07-corpus-interactions.json`](../../../reports/i07-corpus-interactions.json).

## Ce qui est mesuré

- **invariance** : même sens, formats différents → même empreinte et même décision ;
- **sondes** : échec de la sonde de format, succès de la sonde de classe (seuils pré-enregistrés) ;
- **exactitude d'action** : action attendue == action obtenue ; refus attendus == refus obtenus ;
- **couverture** : part des formats/actions/niveaux couverts.

## Portes

1. Toutes les paires équivalentes donnent la même empreinte et la même décision ; toutes les
   paires négatives diffèrent (0 collision).
2. La sonde de format reste sous le hasard ; la sonde de classe dépasse un seuil pré-enregistré
   dans la fiche avant la mesure.
3. Le gold est tenu à l'écart ; un mélange des étiquettes du gold fait tomber la mesure au hasard.

## Contrôles négatifs

- étiquettes mélangées → la couverture tombe au hasard ;
- format injecté dans le corps → la sonde de format réussit (le test échoue) ;
- surface aléatoire / action aléatoire → refus, score au hasard ;
- paire « équivalente » qui diffère en réalité → la porte la rejette.

## Ce qui pourrait le rendre faux

- le corpus est fabriqué par le même code que le format testé (circularité) ;
- les phrases/formats sont associés à une seule classe ou à une seule action ;
- le gold fuit dans l'entraînement ou dans les règles ;
- le seuil est choisi après la mesure au lieu d'être pré-enregistré.

## Étapes

1. écrire le contrat du corpus, les générateurs et le format des golds ; pré-enregistrer les seuils ;
2. construire le corpus formats (3+ formats) et le corpus actions (3+ actions) avec paires et refus ;
3. implémenter les sondes, les contrôles négatifs et le rejeu ; écrire la fiche et le JSON ;
4. brancher `porte-corpus-interactions.sh` ; alimenter I08 (promotion) et I09 (A/B natif).

## Documents à écrire

- `tools/interactions/corpus_interactions.*`, `tools/tests/interactions/` (golds et JSON) ;
- la fiche de résultat dans `reports/`.

## Voir aussi

- [Programme I](../programme-i.md) · [Plan détaillé](../plan-interactions.md) · [Backlog](index.md)
- [Corpus gelé](../../implantation/corpus-gele.md) · [La mesure](../../methode/miroir.md)
