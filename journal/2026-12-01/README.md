# 2026-12-01

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-12-01/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**2 commits** · **0 session(s)** · **2 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| distribue | 1 | [distribue.md](distribue.md) |
| mesures | 1 | [mesures.md](mesures.md) |

## Sessions DSH

Aucune session indexée pour ce jour ; voir
[l'index des sessions](../README.md#sessions).

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 11:52 | `26cde8908` | N6.7 — la table 14→7 est gelée dans un fichier et committée AVANT la mesure (pré-enregistrement ; un tiers reste à faire) |
| 12:13 | `9a1ad08da` | N6.7 — la table gelée reproduit les taux à l'identique et le pont tient sur 7 textes OCR anglais : 1 552 observables, 0,511 contre 0,150, p 0,0005 ; cosinus 0,9018, p 0,0245 |

## Le récit de la journée (écrit à la main)

<!-- notes -->

**N6.7 — la table gelée, et le pont sur l'OCR.** La table 14 → 7 a été **gelée dans un fichier
et committée avant les runs** (`26cde890`, sha256 `737a72d6…`) ; rejouée par `--table`, elle
reproduit les taux **à l'identique** (0,447 / 0,313 / 0,522 / 0,0) — le pré-enregistrement ne
change pas les chiffres, il rend la déclaration antérieure vérifiable (la déclaration par un
**tiers** reste à faire). Puis **7 textes OCR anglais** de la campagne (ré-OCRés ; un huitième est
la grammaire mandarine déjà mesurée) : réunis **1 552 observables**, **0,511** contre un nul de
**0,150** (**p 0,0005**), le mélange **0,167** (**p 0,0005**), le cosinus **0,9018** (**p 0,0245** —
il devient significatif). **Le pont tient sur de l'OCR bruité**, pas seulement sur du corpus
propre. Limites : 8 textes, l'anglais seulement (le décomposeur est anglais), un doublon.
[Fiche N6.7](../../reports/rapport-pont-dhatu-v14.md) ·
[OCR pool](../../reports/pont-dhatu-v14-ocr-pool.json).

<!-- /notes -->
