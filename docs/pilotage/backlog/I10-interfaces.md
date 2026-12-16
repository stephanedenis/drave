# I10 — Routeur de commandes et interfaces console, API, UI

> **Statut** : mesurée · **Priorité** : P0 · **Programme** : I · **Dépend de** : I01, I02, I03
> **Ligne de roadmap** : I0.5 · **Résultat** : [`rapport-i10-interfaces.md`](../../../reports/rapport-i10-interfaces.md) — parité console/API 12/12, refus 4/4, sécurité/UI 15/15, shell ; **A4** [`rapport-i10b-parite-etendue.md`](../../../reports/rapport-i10b-parite-etendue.md) — parité étendue **27/27** commandes, refus/dépendances **9/9** (400/422/503), sécurité 15/15, `socle.lire` persistant ; **A19** [`rapport-i10c-performance.md`](../../../reports/rapport-i10c-performance.md) — p50 0,005–0,490 ms en processus, HTTP 1,147/1,392 ms, refus 50/50 ; **A16** UI exemples Markdown/socle/promotion/session + statut HTTP ; **A13** console typée étendue (executeur/socle/promotion/session, 5 tests de parité) ; **A15** `validation.py` ; **A23** test d'intégration bout-en-bout
> **Résumé** : Un seul routeur de commandes derrière trois adaptateurs — console/REPL, API HTTP JSON et UI HTML/JS — avec parité stricte, refus nommés et zéro dépendance.
> **Glossaire** : [contrat](../../theorie/glossaire/entrees/contrat.md) · [trace](../../theorie/glossaire/entrees/trace.md)

## Le besoin

Les cas d'usage (morpion, maths, traduction) n'ont pas d'interface commune : `tools/drave.py` est
la CLI du bloc linguistique, il n'y a ni API HTTP ni UI, et une UI écrite par cas d'usage
risquerait de contenir des règles. Le programme I a besoin d'un **routeur unique** de commandes et
de trois adaptateurs minces : la console et le web doivent rendre **la même** réponse canonique,
et aucune logique ne doit fuir dans le client JS.

## Le contrat

| élément | contenu |
|---|---|
| **routeur** | `commande + params → réponse structurée` (validateur, noyau, enveloppe `schema`/`version`, `statut`, `resultat`/`rsn`, `refus`, `trace`, `cout`) |
| **console** | sous-commandes `drave …` + REPL `drave shell` ; codes 0 succès, 3 refus, 4 dépendance, 5 usage, 1 autre ; `--json` et `--jsonl` |
| **API** | `ThreadingHTTPServer` stdlib, `/api/v1/…`, `GET /`, `/api/v1/sante`, `/version`, `/capacites` ; `127.0.0.1` par défaut |
| **UI** | HTML + JS vanilla sans CDN, appelle **uniquement** l'API ; panneau RSN/trace ; échappement des textes |
| **refus** | console 3↔HTTP 422 ; dépendance 4↔503 ; usage 5↔400 ; charge 413 ; interne 500 ; `{statut, refus:{code, message}}` |
| **sécurité** | `Host`/`Origin` allowlist, corps borné, `Cache-Control: no-store`, `nosniff`, aucune clé côté client |

## L'état

**Mesurée le 2026-12-16** — **parité console/API 12/12** (même réponse canonique),
**refus 4/4** (console 3↔422, 5↔400), **sécurité/UI 15/15** (Host/Origin, 413, 404, `no-store`,
`nosniff`, CSP, UI sans CDN, JS sans `innerHTML`), shell ok. Porte
[`porte-interfaces.sh`](../../../tools/porte-interfaces.sh) verte ; JSON
[`i10-interfaces.json`](../../../reports/i10-interfaces.json).

## Ce qui est mesuré

- **parité console/API** : même requête → même réponse canonique (hors `cout`) ;
- couverture des routes et des refus ; temps par requête ;
- accessibilité/sécurité de base de l'UI (pas de CDN, pas de secret, pas de logique métier).

## Portes

1. Toute requête réussie en console et en API pour le même cas d'usage donne la **même empreinte**
   et le **même résultat** ; les refus sont les mêmes avec le code HTTP/console correspondant.
2. L'UI ne contient aucune règle ni calcul : le test de parité passe même si le JS est désactivé
   (formulaires serveur ou appels explicites) ; le HTML ne contient aucun secret.
3. `Host` ou `Origin` hors allowlist refusé ; corps au-delà de la limite refusé ; `no-store` présent.

## Contrôles négatifs

- déplacer une règle dans le JS → le test de parité échoue ;
- laisser une clé API dans une réponse ou le HTML → la porte échoue ;
- requête malformée / corps énorme / en-tête Host hostile → refus 400/413/403, pas 500.

## Ce qui pourrait le rendre faux

- l'API et la console appellent deux chemins différents au lieu du même routeur ;
- le serveur écoute sur `0.0.0.0` par défaut ;
- un framework ou un CDN entre comme dépendance silencieuse ;
- le `cout` (durée) entre dans l'empreinte comparée de parité.

## Étapes

1. écrire le contrat de commande/réponse, l'enveloppe commune et le schéma `drave.reponse` v1 ;
2. implémenter le routeur, la console et le REPL ; brancher les cas d'usage existants ;
3. implémenter le serveur stdlib (`/api/v1`, `/`, santé, capacités) et l'UI minimale ;
4. écrire la porte `porte-interfaces.sh` (parité + refus + sécurité) ; brancher I11.

## Documents à écrire

- `tools/interfaces/*.py`, `tools/interfaces/vues/`, `tools/schemas/drave-reponse-*.json` ;
- la fiche de résultat dans `reports/` ; un guide dans `docs/produit/`.

## Voir aussi

- [Programme I](../programme-i.md) · [Plan détaillé](../plan-interactions.md) · [Backlog](index.md)
- [Le produit](../../produit/README.md) — les codes de sortie et le hors-ligne par défaut
