# R53 — Traduction RSN au paragraphe (Gutenberg multilingue)

> **Statut** : **T0 et T1 faits 21/12**, T2 à faire · **Priorité** : P0 · **Programme** : R · **Dépend de** : —
> **Contraint par** : RSN v0/interlingua mesurés en format/preuve (42/42, projection 300/300, 128 tests) mais aucun moteur de traduction ; B10.2bis négatif (chrF 11,2/16,4 contre plancher 39,6)
> **Ligne de roadmap** : T0–T4 (nouvelle priorité T) · **Fiches de résultat** : [`rapport-traduction-rsn-t0.md`](../../../reports/rapport-traduction-rsn-t0.md) (T0), [`rapport-traduction-rsn-t1.md`](../../../reports/rapport-traduction-rsn-t1.md) (T1) ; `rapport-traduction-rsn-*.md` pour T2–T4
> **Résumé** : Traduire un paragraphe simple entre les langues du corpus Gutenberg multilingue via la RSN/interlingua, avec un banc au paragraphe et des portes mesurées.
> **Glossaire** : [chrF](../../theorie/glossaire/entrees/chrf.md) · [RSN](../../theorie/glossaire/entrees/representation-semantique-neutre.md) · [contrôle négatif](../../theorie/glossaire/entrees/controle-negatif.md).

## Le besoin

La mission veut lire/traduire toutes les langues, mais la RSN n'est aujourd'hui qu'un format pivot et un contrat de preuve : le décodeur sémantique mesuré est sous le plancher chrF (5,3–7,8 contre 39,6), l'interlingua projette des formats sur corpus synthétique, et aucun banc Gutenberg au paragraphe n'existait. **T0 (21/12)** a figé ce banc : 17 œuvres / 39 fichiers / 16 paires (12 en→fr, 1 en→es, 3 en→de), 26 321 paires 1:1, splits sans fuite exacte (17786/2711/5724), plancher chrF macro test **23,01** (décalée 14,69, vide 0), 15 paires banc V1 + 1 exploratoire (Pride EN→DE) + Dracula FR bloquée ([fiche T0](../../../reports/rapport-traduction-rsn-t0.md), [JSON](../../../reports/traduction-rsn-t0.json)). **T1 (21/12)** a mesuré la baseline RSN/interlingua existante sur le test T0 (16 paires ×2 sens, pré-enregistrée) : **négative** — macro V1 plancher 23,33 · RSN 15,42 · RSN+interlingua 15,87 (delta −7,46, **0/30 directions positives**) ; le pivot interlingua est fidèle (11 180/11 180) mais aucune sortie ne réalise la langue cible (langue permutée 0/30 changement) ; l'allemand s'effondre à l'analyse (1,61 préd./par, 31,45 % de sorties RSN vides). Il reste les modules langue (T2) puis le décodeur (T3) ([fiche T1](../../../reports/rapport-traduction-rsn-t1.md), [JSON](../../../reports/traduction-rsn-t1.json)).

## Le contrat

| élément | contenu |
|---|---|
| **entrée** | un paragraphe texte en langue L1 du corpus Gutenberg multilingue (en, fr, de, es dans l'inventaire local) et la langue cible L2 |
| **sortie** | un paragraphe en L2, avec trace de l'analyse RSN/interlingua, des règles/décodeur et des citations de provenance |
| **coût** | caractères/jetons analysés et générés, temps par paragraphe, taille de la représentation intermédiaire |
| **trace** | hash du paragraphe source et cible, version du lexique/modèle, profil, rejeu déterministe |

## Ce qui est mesuré

- **chrF** par paire et par paragraphe sur le test, comparé au **plancher** `chrF(surface L1, référence L2)` ; moyenne macro par langue cible ;
- **couverture** : taux d'analyse (source → RSN), taux de réalisation, préservation des noms/nombres/ponctuation ;
- **fuite** : séparation train/val/test par œuvre/chapitre et paragraphe, aucune paire test dans l'entraînement ;
- **contrôles** : sortie vide, copie de la source, langue cible permutée, paragraphes mélangés, ablation sans RSN ;
- **coût** : temps et taille de trace par paragraphe.

## Portes

1. **chrF test > plancher** sur chaque paire du corpus, et **chrF moyen macro ≥ 39,6** (seuil R52) une fois T3/T4 livrés ;
2. **contrôle de fuite** : aucun paragraphe test dans l'entraînement, rejeu identique sur deux exécutions, et sortie qui change quand la cible change (pas de copie source) ;
3. **couverture des langues** : toutes les paires documentées par T0 mesurées ou explicitement déclarées hors périmètre ; aucune langue revendiquée sans mesure.

## Contrôles négatifs

- **surface source** contre référence : sans traduction, chrF = plancher ; toute mesure doit le dépasser ;
- **langue cible permutée** et **paragraphes mélangés** : la qualité doit chuter ;
- **copie/recopie** et **sans RSN** : la baseline doit être battue par le chemin RSN ;
- **fuite** : chercher les hashes/paragraphes de test dans le train et les exclure.

## Ce qui pourrait le rendre faux

- inventaire incomplet ou versions Gutenberg mal alignées (en-têtes, chapitres décalés, tomes partiels) ;
- plancher trop bas ou corpus trop facile ; sélection sur le test ; fuite de paragraphes quasi identiques entre œuvres ;
- chrF élevé par recopie de noms/ponctuation sans traduction réelle ; langues non vues ;
- seeding/version de lexique non figés ; petit N de paragraphes alignés.

## Étapes

1. **T0** ✅ fait 21/12 : inventaire langues/œuvres/paires, alignement paragraphe, splits, hashes, plancher chrF, contrôle de fuite — manifeste et banc figés ([fiche](../../../reports/rapport-traduction-rsn-t0.md)) ;
2. **T1** ✅ fait 21/12 : baseline RSN/interlingua avec les modules existants, mesure **négative** (15,87 contre plancher 23,33 macro V1 ; 0/30 directions positives), fiche ([`rapport-traduction-rsn-t1.md`](../../../reports/rapport-traduction-rsn-t1.md)) ; langues initiales en/fr puis de/es ;« simple » reste question humaine ;
3. **T2** : modules langue (analyse V14/N6.3 + réalisation) pour en/fr puis de/es ; mesurer couverture ;
4. **T3** : décodeur/générateur RSN conditionné (attention croisée/unités multiples, copie, arrêt chrF, 3 graines) ;
5. **T4/T5** : portes, contrôle humain, intégration RSN/lecteur/hors-ligne et `porte-traduction-rsn`.

## Documents à écrire

- la spécification d'implantation dans `docs/implantation/` (document à créer en T2/T3 : analyse, réalisation, décodeur, format de trace) ;
- fiche(s) de résultat dans `reports/` et JSON strict ;
- mise à jour de la roadmap T, de `en-cours` et de la fiche.

## Voir aussi

- [Roadmap T — traduction RSN](../roadmap-t-traduction.md) · [Audit de maturité](../../../reports/rapport-rsn-traduction-gutenberg.md)
- [R52 — décodeur multilingue](R52-multilingue-decodeur.md) · [B10.2bis](B10.2bis-decodeur-attention-croisee.md) · [B10.3](B10.3-raisonnement-z.md) · [Interlingua](../interlingua-6-chantiers.md) · [Protocole sémantique](../../theorie/protocole-semantique.md)
