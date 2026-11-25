# 2026-11-24 — Mémoire épisodique, consolidation, greffe

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (6)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 08:57 | `53fb1a29` | VEILLE — INKLING 2 MINI : LA BOUCLE DU MILIEU AVEC PORTE NULLE (LE DEGRÉ DE LIBERTÉ QUI MANQUE À --recurrence-max), LA COMPTABILITÉ DES PASSES, LE NVFP4/ÉLAGAGE/TRANSITIF ; 3 EXPÉRIENCES POUR DRAVE | `en-cours.md`, `README.md`, `distribue.md` (+12) |
| 14:38 | `11c5ac5d` | PORTES — PASSE DU 24/11 : 93 PORTES, 90/3 ; INDICE ET MELANGE STRUCTURELLES ; SESSIONS DE CIRCONSTANCE (UN MANDAT MORT PASSÉ EN PAUSE, LE COURANT RAFRAÎCHI) ET REPASSÉE VERTE ; DRVM-LISTES ET CODEC-LISTES VERTES | `references-non-regression.md`, `README.md`, `distribue.md` (+13) |
| 18:18 | `2b66f38a` | PORTES — DEUX PASSES LE 24/11, 93 PORTES 90/3 CHACUNE ; INDICE ET MELANGE STRUCTURELLES, SESSIONS CIRCONSTANCIEL (HEARTBEAT DE LA SESSION COURANTE, RAFRAÎCHI, VERT APRÈS) | `en-cours.md`, `references-non-regression.md`, `README.md` (+12) |
| 21:59 | `c18d9ed2` | CONSOLIDATION EFFÉRENTE — UNE LISTE PAR DESTINATION, SANS PERTE : ÷886 D'ADRESSES (793 958 → 896) ET ÷355 D'OCTETS SUR LE FRAME DE POIDS, 30/30 FRAMES EXACTES ; MAIS 1,7×/9× LE FRAME D'ACTIVATION QUAND LE DESTINATAIRE A LES POIDS | `en-cours.md`, `roadmap.md`, `README.md` (+19) |
| 22:02 | `98700a7c` | JOURNAL — LE 24/11 : LA CONSOLIDATION EFFÉRENTE EST MESURÉE (÷886 ADRESSES, ÷355 OCTETS, 30/30 EXACTE) ; LE FRAME CONSOLIDÉ RESTE 1,7×/9× L'ACTIVATION SI LE DESTINATAIRE A LES POIDS | `README.md`, `attention.md`, `distribue.md` (+11) |
| 22:27 | `51693212` | JOURNAL — MAP-FOLD : LA CONSOLIDATION EST DIRECTION-AGNOSTIQUE (MÊME FRAME, MÊMES PRÉ-ACTIVATIONS 30/30) ; LE MODE EST UN WORKING SET (PULL SI S<D, PUSH SI D<S), LE FPGA RESTE BORNÉ PAR LES ÉVÉNEMENTS | `README.md`, `attention.md`, `distribue.md` (+12) |

## Chiffres du jour

`÷886` · `÷355`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `2abacbb9-10cb-4862-923d-18bf7068bef9` — Optimisation Drave natif par adressage Huffman (début 2026-11-24 07:38, 0.0 h) → [rapport](../sessions/2abacbb9-10cb-4862-923d-18bf7068bef9/rapport.md) · [digest](../sessions/2abacbb9-10cb-4862-923d-18bf7068bef9/digest.md)
- `4586c3b7-b963-4483-8177-54150a075c38` — Stratégies DRave natif sur FPGA (début 2026-11-24 19:12, 0.7 h) → [rapport](../sessions/4586c3b7-b963-4483-8177-54150a075c38/rapport.md) · [digest](../sessions/4586c3b7-b963-4483-8177-54150a075c38/digest.md)
- `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Clôturer les sessions du workspace (début 2026-11-22 09:31, 47.5 h) → [rapport](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/rapport.md) · [digest](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/digest.md)
- `b241c85d-2496-429c-b70e-fb63308fca7c` — Tu es le sous-agent « (début 2026-11-24 08:25, 0.3 h) → [rapport](../sessions/b241c85d-2496-429c-b70e-fb63308fca7c/rapport.md) · [digest](../sessions/b241c85d-2496-429c-b70e-fb63308fca7c/digest.md)
- `f0a900f6-8039-4d1e-b9c5-c2526111472c` — Optimisation flux événements par coalescence (début 2026-11-24 20:10, 2.3 h) → [rapport](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md) · [digest](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/digest.md)
- `f782eaac-c67d-46c8-9e8b-9ba21be63d4f` — Optimisation Drave natif par adressage Huffman (début 2026-11-24 07:39, 15.1 h) → [rapport](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/rapport.md) · [digest](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/rapport-consolidation-efferente.md](../../reports/rapport-consolidation-efferente.md)
- [reports/rapport-inkling-2-mini.md](../../reports/rapport-inkling-2-mini.md)

<!-- notes -->
**Correction du cadre (21 h 10 → 22 h 10).** La demande n'était pas la coalescence d'adresses
voisines — qui est avec perte et que la première fiche avait mesurée — mais la
**consolidation efférente sans perte** : additionner les contributions `a_s · q_sd` de même
destination, supprimer les annulations, trier, puis adresser en relatif. Mesure sur 30 frames :
**793 958 → 896** adresses (÷886) et **1,59 Mo → 4 484 o** (÷355) sur `attn_q`,
**4 317 578 → 4 864** et **8,63 Mo → 24 324 o** sur `ffn_gate`, **30/30 exactes**, **0 annulation**.
La condition : additionner les **contributions**, pas les poids bruts (`q_sd`), sinon ce n'est
plus sans perte. Et la comparaison qui décide : le frame consolidé a `D` entrées, l'activation
`S` — il est **1,7×/9×** plus gros si le destinataire a les poids ; le levier vaut pour
l'architecture *push*, où le frame efférent voyage. [Fiche](../reports/rapport-consolidation-efferente.md).
<!-- /notes -->
