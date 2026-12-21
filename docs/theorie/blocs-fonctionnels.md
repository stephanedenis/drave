# Blocs fonctionnels — surface native Drave, intérieur multicouche natif ou matriciel

> **Résumé.** Un **bloc fonctionnel** est l'unité que le bus expose : seules ses **couches de surface** sont dans le graphe natif Drave (ports typés, DRVM/DRVF, trace et rejeu de surface) ; son **intérieur multicouche** reste opaque au bus et peut être exécuté soit en **natif Drave** (blocs événementiels/creux), soit par une **version matricielle standard** (noyaux denses CPU/GPU, puis FPGA), sous le même contrat et les mêmes portes. On peut ainsi optimiser une pile de couches (fusion, quantification, dense vs creux, backend) sans changer le bus ni la surface observable.

## 1. Le problème

Aujourd'hui, un modèle natif expose ses **blocs/couches** dans DRVM et le bus peut tracer, router et rejouer chaque frontière. C'est précieux pour l'observabilité, mais coûteux quand on veut :

- optimiser une **pile multicouche** (par exemple un MLP profond, un encodeur, un petit décodeur) sans exposer chaque couche au bus ;
- comparer une implémentation **native Drave** (listes valuées, blocs creux, routage) et une implémentation **matricielle standard** (matmul dense, noyaux GPU/CPU/FPGA) ;
- déporter une pile sur FPGA sans réécrire les contrats, les portes et les traces de surface ;
- garder la promesse de la vision : **bloc substituable, observable, rejouable**, sans imposer la même implémentation interne à tous.

## 2. Définitions

| terme | définition |
|---|---|
| **surface native Drave** | les entrées/sorties typées du bloc (surface, RSN, code, flux), les **couches de surface** qui les transforment (embedding/lecture, normalisation, port, route), leur entrée dans le manifeste DRVM et leur trace **DRVF de surface** ; seules ces couches sont adressables par le bus |
| **intérieur multicouche** | la pile de couches internes du bloc (`couches[]` : opérations, dimensions, profils), non exposée comme blocs du graphe ; elle peut être native (événements, sparse, top-k) ou matricielle (dense) |
| **profil `natif`** | l'intérieur est exécuté par les blocs/opérateurs natifs Drave (flux DRVF, blocs creux, routage) ; les couches de surface sont des blocs natifs |
| **profil `matriciel`** | le même intérieur est exécuté par des noyaux standard (matmul, biais, normes, activations) sur CPU/GPU ou, plus tard, FPGA ; seule la surface reste dans le graphe natif |
| **contrat de bloc fonctionnel** | identité, types d'entrée/sortie, niveau N1/N2/N3, profil(s), couches internes déclarées, niveau de trace (`surface` par défaut, `interne` en option), coût, tolérances, portes |

Un bloc fonctionnel **n'est pas** un modèle monolithique caché : son contrat, ses portes et sa trace de surface sont publics ; son intérieur peut être remplacé tant que le contrat et la porte de substitution passent.

## 3. Contrat et manifeste (extension DRVM)

Le manifeste DRVM garde ses quatre sections ; un bloc peut porter un champ optionnel `bloc_fonctionnel` (sans casser les blocs existants) :

```json
{
  "id": "exemple_encodeur",
  "type": "bloc_fonctionnel",
  "niveau": "N1",
  "surface": {"entree": "surface", "sortie": "rsn"},
  "profils": ["native", "matriciel"],
  "profil_actif": "matriciel",
  "couches": [
    {"nom": "matmul_0", "entree": 512, "sortie": 512},
    {"nom": "norm_0"},
    {"nom": "matmul_1", "entree": 512, "sortie": 128}
  ],
  "surface_exposee": ["embedding", "readout"],
  "trace": {"surface": true, "interne": false},
  "tolerance": {"sortie": 1e-4},
  "couts": {"octets_lus": null, "latence_ms": null, "energie_nj": null}
}
```

Règles :

1. **Seules les couches de surface** apparaissent dans le graphe DRVM/bus ; `couches` internes restent dans le bloc et ne sont pas adressables par un routeur.
2. **DRVF de surface** enregistre les faits aux ports du bloc (même format qu'aujourd'hui) ; une trace interne (`interne: true`) est opt-in pour le diagnostic, jamais le défaut.
3. Le **rejeu** se fait à la surface : mêmes entrées, même profil, même sortie (à tolérance près) ; le rejeu interne est un outil de mise au point.
4. Les **niveaux N1/N2/N3** sont inchangés : un bloc N2/N3 ne lit jamais la surface ; le contrat vérifie ses types comme avant.
5. Le **profil `matriciel`** est une implémentation du même contrat ; il n'a pas le droit d'introduire une entrée ou sortie non déclarée.

## 4. Optimiser une pile multicouche

- **Surface mince, intérieur libre** : la pile interne peut fusionner des couches, quantifier, utiliser des noyaux denses ou creux, ou changer de backend (CPU → GPU → FPGA) sans modifier les ports, la trace de surface ni les portes.
- **Comparaison honnête** : les profils `native` et `matriciel` sont évalués sur le **même corpus**, le **même contrat**, les **mêmes tolérances**, avec `porte-perturbation` et contrôles négatifs ; le gain mesuré est le seul critère de choix.
- **Observabilité graduée** : par défaut, le bus voit les faits de surface (coût maîtrisé) ; l'intérieur est tracé à la demande (`trace.interne`), comme un mode debug/rejeu.
- **Déport FPGA** : le profil `matriciel` peut viser un moteur dense (DSP) ou un flux creux (PE événementiel) sans exposer la pile au bus ; voir [`plan-blocs-fpga.md`](../implantation/plan-blocs-fpga.md).

## 5. Portes et contrôles négatifs (à créer)

| contrôle | attendu |
|---|---|
| **P1 — équivalence** | même entrée + même profil ⇒ même sortie à la tolérance déclarée ; `matriciel` vs `native` comparés sur le corpus |
| **P2 — surface seule** | le graphe DRVM ne contient que les couches de surface ; aucune couche interne n'est adressable par le bus |
| **P3 — trace/rejeu** | trace DRVF de surface identique au rejeu (SHA-256 identique) ; trace interne opt-in sans effet sur la sortie |
| **P4 — substitution** | le profil `matriciel` remplace `native` sans changer le contrat ; le coût (octets, latence, énergie) est mesuré |
| **P5 — contrôles négatifs** | poids aléatoires/permutés, entrée modifiée, couche manquante ou profil inconnu ⇒ refus nommé ou échec de porte, jamais silence |
| **P6 — N1/N2/N3** | la règle de non-fuite de surface reste vérifiée par le chargeur |

La porte shell [`porte-bloc-fonctionnel.sh`](../../tools/porte-bloc-fonctionnel.sh) est **livrée** (20/12, verte en 4,1 s : P1–P6, 7 tests Rust ciblés, 18 tests Python P0, CLI, A/B réel) ; la passe complète à 115 portes reste à jouer.

## 6. Premier pas (mis à jour 20/12)

1. **POC livré** : [`tools/bloc_fonctionnel.py`](../../tools/bloc_fonctionnel.py) et [`tools/tests/test_bloc_fonctionnel.py`](../../tools/tests/test_bloc_fonctionnel.py) (pile 2 couches, profils `matriciel` et `natif`, surface exposée, trace/rejeu de surface, contrôles P1–P6 ; 6 tests verts, `--porte` code 0).
2. **DRVM/moteur — fait 19/12** : champ optionnel validé strictement dans `drave-core/src/drvm.rs` et `tools/drvm.py` (clés fermées, 10 refus nommés, anciens manifestes inchangés) ; **`Bloc.bloc_fonctionnel: Option<BlocFonctionnel>`** structuré, résumé dans `Drvm::resume()`/`--drvm-inspect`, garde `Native::open` et `Drvm::en_gguf` refusant nommément tout bloc fonctionnel surface seule non branché ; DRVM réel inchangé (19 blocs, 126 tenseurs, 47 259 392 o) ([rapport moteur](../../reports/rapport-bloc-fonctionnel-moteur.md)).
3. **Profils exécutables `matriciel` + `natif` et porte shell — fait 20/12** : module `drave-core/src/bloc_fonctionnel.rs` + CLI `--drvm-bloc-executer`/`--drvm-bloc-rejouer` (option `--profil matriciel|natif`) ; poids `bf.<bloc>.<couche>.weight` (shape `[sortie, entree]`, f32) et `.bias` f32 ; profil `matriciel` dense f64 et **profil `natif` événementiel creux (listes des non-nuls)** ; **trace/rejeu DRVF v4 de surface** exacte ; refus nommés couche interne, profil inconnu, tenseur, activation, dimension et trace ; **A/B réel MLP 224→2304→224 : écart max 0,0 vs Python pour les deux profils, même SHA de trace**, rejeu identique ; **porte shell `porte-bloc-fonctionnel.sh` verte en 4,1 s** (P1–P6) ; **181 tests Rust, 18 tests Python P0** ([rapport exécutable](../../reports/rapport-bloc-fonctionnel-executable.md), [porte/natif](../../reports/rapport-bloc-fonctionnel-porte-natif.md)). **Intégration modèle complet — fait 20/12** : `Native::open` charge un bloc `b{i}` `local_mixer` portant `bloc_fonctionnel` (pile dense remplaçant son FFN, `d_model` en entrée/sortie), `Native::ffn` l'exécute ; variante DRVM `b0` (51,4 Mo) vs référence Python dense : logits à **9,5e-6** (bruit f32 de base), écart variante vs base 3,20 (FFN dense ≠ routé k-WTA) ([rapport modèle complet](../../reports/rapport-bloc-fonctionnel-modele-complet.md)). **Reste** : GGUF (refus documenté), trace/rejeu de surface au niveau modèle, A/B corpus/GPU/FPGA.
4. **A/B réel Python — fait** : MLP 224→2304→224 du bloc `b0` de `base-propre.drvm` (SHA-256 `4577eb03…ffe880`) : écart max **3,1086e-15** ≤ 1e-4, médian **0,9914 ms** matriciel vs **6,1891 ms** natif (×6,24), **1 539 événements / 12 312 o** vs **2 752 valeurs / 11 008 o**, poids/entrée/dimension/profil modifiés refusés ([rapport](../../reports/rapport-bloc-fonctionnel-drvm.md)). **Limite** : un seul FFN f32 CPU, natif Python/numpy, pas le moteur complet ni GPU/FPGA.
5. **À faire** : étendre l'A/B à l'attention/modèle complet et brancher le plan FPGA ([`plan-blocs-fpga.md`](../implantation/plan-blocs-fpga.md)).

## Voir aussi

- [Architecture native](architecture-native.md) · [Vision](vision.md) · [Modèle natif](modele-natif.md) · [Format des flux](../implantation/format-flux.md)
- [Plan des blocs fonctionnels pour le FPGA](../implantation/plan-blocs-fpga.md) · [Stratégies FPGA](../implantation/strategies-fpga.md)
