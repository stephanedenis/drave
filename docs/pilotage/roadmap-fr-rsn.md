# Roadmap — programme F : fr-RSN, modèle linguistique en logique floue (CPU)

> **Résumé.** Nouvelle ligne au 21/12/2026 : un modèle linguistique **fr-RSN** en logique floue,
> exécutable **CPU**, qui analyse des **documents complets** `fr → RSN` puis réalise
> `RSN → fr` (métrique d'aller-retour + structure + style + miroir RSN). **F0 est fait**
> ([fiche](../../reports/rapport-modele-fr-rsn.md), [JSON](../../reports/fr-rsn.json)) et
> **F1b est fait** : fr-rsn/1 ajoute ponctuation et morphosyntaxe fermée en annotation, le
> mode sémantique passe de **18,63 à 40,82** de chrF macro sans formes de contenu, avec
> 4/4 complets exacts et 4/4 RSN valides ([fiche F1b](../../reports/rapport-modele-fr-rsn-v1.md),
> [JSON F1b](../../reports/fr-rsn-v1.json)). Restent **F1a** gold structure/style, **F1c**
> codec compact, **F2** pack `en`, **F3** porte/intégration.
> **Ne pas charger** pour une autre tâche : l'état courant est [`en-cours.md`](en-cours.md).

## 1. Pourquoi cette ligne

La demande du 21/12 : *« travaille sur un modèle linguistique fr-rsn en logique floue pour
cpu »*, précisée par l'humain : **pas n-gram**, **analyse des documents complets fr-rsn puis
rsn-fr comme métrique**, avec les aspects **non propres au français** (structure du document,
style) en plus des aspects plus purement linguistiques. Cette ligne n'est pas la priorité T
(traduction) ni N6 (natif) : elle fournit un **analyseur/réalisateur documentaire** réutilisable
pour T2 (modules langue) et les trois mondes.

## 2. Les chantiers F

| # | chantier | contrat / livrable | porte / critère | état |
|---|---|---|---|---|
| **F0** ✅ | Le modèle fr-RSN et le banc d'aller-retour | `tools/fr_rsn.py` : structure/style universels flous + pack français (POS, atomes V14, Ł3), RSN v0 étendue en annotation, réalisation 4 modes, table de réalisation hors banc ; banc 4 documents complets ; contrôles copie/vide/blocs mélangés/ablations/refus/déterminisme ; 14 tests | RSN valide 4/4, aller-retour complet exact 4/4 (chrF 100), structure/style mesurés, JSON strict, test verts | ✅ **fait 21/12** ([fiche](../../reports/rapport-modele-fr-rsn.md)) |
| **F1b** ✅ | Réalisation sémantique enrichie (fr-rsn/1) | couches `ponctuation`, `morphosyntaxe` fermée et traits abstraits en annotation ; table `(atome, POS, traits)` de 103 entrées ; modes `semantique` et `semantique_nu` | chrF sémantique 18,63 → **40,82** ; 4/4 complets exacts, 4/4 RSN valides ; 14 tests | ✅ **fait 21/12** ([fiche](../../reports/rapport-modele-fr-rsn-v1.md)) |
| **F1a** (prochaine) | Gold structure/style déclaré | annoter un échantillon de blocs (8 types) et de styles (7 degrés) ; mesurer l'accord et le contrôle permuté | accord au gold mesuré vs contrôle | ⏳ à faire |
| **F1c** | Codec compact RSN | réduire le JSON complet (10,90 Mo, ratio 18,4–29,7×) sans changer corps/couches ; sérialisation compacte et empreinte | ratio RSN/source réduit, aller-retour complet exact conservé | ⏳ à faire |
| **F2** | Portabilité linguistique | ajouter un **pack `en`** (et un test `de` ou `es`) au même moteur universel ; pack `fr` inchangé ; RSN valide dans la nouvelle langue | même banc d'aller-retour sur documents anglais ; structure/style identiques ; pas de fuite du pack français | ⏳ à faire |
| **F3** | Intégration et porte | brancher le pack `fr-RSN` dans T2 (modules langue de traduction) ; porte `porte-fr-rsn.sh` ; trace/rejeu | porte ajoutée et verte, hors-ligne, JSON strict | ⏳ à faire |

## 3. Ordre et dépendances

1. **F0 fait le 21/12** : le contrat de couches et le banc sont figés ; il n'y a plus de
   n-gramme, la métrique est l'aller-retour sur documents complets, et les aspects universels
   (structure, style) sont mesurés séparément de la couche française.
2. **F1b fait le 21/12** : le mode sémantique lit désormais ponctuation et morphosyntaxe
   fermée (sans formes de contenu) et double son chrF ; **F1a** (gold structure/style) et
   **F1c** (codec compact) restent avant d'élargir.
3. **F2** : la portabilité est le test qui dit si la séparation universel/spécifique tient ;
   elle ne demande que le pack linguistique de la nouvelle langue, pas de réécrire le moteur.
4. **F3** : l'intégration dans T2/T3 attend un pack stable et une porte ; ne pas mélanger avec
   les seuils T1/T4.

## 4. Décisions humaines / questions ouvertes

- **Gold structure/style** : un échantillon annoté par l'humain (ou une validation d'un
  tirage) est-il disponible ? Sinon, un gold semi-automatique déclaré (règles de mise en
  page) serait un contrôle plus faible — à trancher en F1.
- **Langue suivante** : `en` d'abord (déjà deux documents anglais testés en structure/style)
  ou `de`/`es` selon le corpus T0 ? Proposition : `en` d'abord.
- **Compression** : le JSON RSN complet (18–30× la source en fr-rsn/1, contre 14–24× en v0)
  est fait pour l'analyse, pas pour le stockage ; le codec compact F1c est-il prioritaire
  avant T2 ?

## 5. Voir aussi

- [La fiche F0](../../reports/rapport-modele-fr-rsn.md) · [JSON F0](../../reports/fr-rsn.json)
- [La fiche F1b](../../reports/rapport-modele-fr-rsn-v1.md) · [JSON F1b](../../reports/fr-rsn-v1.json)
- [Spécification fr-RSN](../implantation/fr-rsn.md) · [Format RSN v0](../implantation/format-rsn.md)
- [Roadmap maître](roadmap.md) · [En-cours](en-cours.md) · [Session F](../../journal/sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/plan.md)
- [Programme T](roadmap-t-traduction.md) · [Trois mondes](../theorie/trois-mondes.md)
