# Clôture — session `3e90c861` (modèle fr-RSN en logique floue)

> **Archivée le 2026-12-23.** Jour : [2026-12-21/README.md](../../2026-12-21/README.md) ·
> État : [en-cours.md](../../../docs/pilotage/en-cours.md) · Index : [journal/README.md](../../README.md) ·
> Transfert : [etat-transfere.md](../../2026-12-21/etat-transfere.md) ·
> Roadmap F : [roadmap-fr-rsn.md](../../../docs/pilotage/roadmap-fr-rsn.md) ·
> Rapport auto : [rapport.md](rapport.md) · Digest : [digest.md](digest.md).

## Ce qui est livré

**21 commits fr-RSN** de F0 (`94c952a7a`) à F9-ter (`cb4e27694`), tous mesurés, écrits,
testés, documentés et committés :

- **F0→F1c — modèle et sémantique** : `tools/fr_rsn.py` (analyse/réalisation documentaire
  complète `fr→RSN→fr`, structure/style flous universels, pack français V14, annotation
  `fr-rsn/1`, codec compact `FRRSNC1`) ; 4 documents complets, RSN valides 4/4, complet
  exact 4/4 (chrF 100), sémantique **41,31** (F8) contre 18,59 pour `semantique_nu` ;
  codec **647 100 o** (1,446× source, ÷16,85), décodage exact 4/4.
- **F1a→F1a-quater + F5 — golds** : 6 golds de structure à **100 %** (280/280 blocs,
  gold6 aveugle 34/34, p 0,001) ; gold de style élargi 28 extraits / 7 dimensions
  (**strict 78,57 %, acceptable et top-2 100 %**, p 0,001).
- **F2/F4/F4-bis/F6 — pack anglais** : même moteur universel, RSN valide 3/3, exact 3/3,
  sémantique **49,82** (morphologie + dérivation POS-gatée, couverture **47,99 %**, hash
  3/3) ; ridge de caractères mesuré et non retenu.
- **F3/F3-T2/F7/F7-bis/F7-ter — porte et modules T2** : `tools/porte-fr-rsn.sh` verte
  (8 cas, 17 tests, 116 portes) ; modules T2 `fr`/`en` sur 10 460 paragraphes test T0 :
  RSN valides 100 %, complet exact 100 %, sémantique **FR 44,14 / EN 49,14** contre nu
  17,53 / 21,67, miroir hash 100 %, fuite 0, `de`/`es` refusés ; morphologie FR activée
  dans T2 FR seulement (couverture **69,48 %**), F1b restant à 41,31 ; parité Rust absente.
- **F9/F9-bis/F9-ter — rendement** : banc T2 parallèle 40 threads (évaluation ×11,6–15,6),
  cache disque des tables (3,3–4,3 Ko, invalidation automatique par SHA-256 du code,
  écriture atomique) : **4,11 s à chaud** pour 10 460 paragraphes, **×22,3** vs 91,6 s
  séquentiel froid, **égalité stricte** des métriques T2 conservée.

## Vérification finale

- **32 tests verts** : modèle 17, golds 5, lex_en 4, lex_fr 2, T2 2, parallèle/cache 2.
- **10 portes ciblées vertes** : `fr-rsn`, `rsn`, `lexique`, `bloc-linguistique`,
  `bloc-tableaux`, `budget`, `document`, `état`, `format`, `tableaux` (passe du 2026-12-21
  17 h 26, code 0).
- `verifie_en_cours.py`, `taille_documents.py`, `revue_documentation.py`,
  `porte-tableaux.sh`, `verifie_journal.py` : verts (**1 270 fiches / 1 760 JSON /
  171 docs / 116 portes**).
- La **passe complète des 116 portes** n'a pas été rejouée dans cette session (elle dure
  plusieurs heures) ; seules les portes ciblées ci-dessus l'ont été.

## Limites nommées (héritées)

- Golds d'agent déclarés (pas humains), gold6 aveugle limité à 34 blocs ; style multi-labels
  avec 4 extraits par classe ; règles de titres dédiées aux conventions Gutenberg/sections.
- Morphologie EN/FR régulière et POS heuristique, faux positifs possibles ; morphologie FR
  active seulement dans T2 FR ; ridge non retenu.
- T2 `fr`/`en` seulement ; `de`/`es` refusés (`FR_RSN_LANGUE`) ; **parité Python/Rust non
  faite** ; cache de tables local non versionné, sans verrou ; pas de cache d'analyses.
- Machine partagée : les temps du banc F9 sont ponctuels ; l'égalité stricte des métriques
  est le contrôle solide.

## Reste / passation

La session F est **archivée** : elle sort de `en-cours`. La priorité suivante est la
**priorité T** (session `85de8da3`) : **T2b** — modules `de`/`es` et parité Python/Rust,
puis T3 décodeur. Côté F, restent ouverts dans la roadmap : **F9-quater** (cache
d'analyses / port Rust ciblé), **F7-quater** (faux positifs morphologie FR). Détail :
[roadmap F](../../../docs/pilotage/roadmap-fr-rsn.md), [roadmap T](../../../docs/pilotage/roadmap-t-traduction.md).
