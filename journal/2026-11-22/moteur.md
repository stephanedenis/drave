# 2026-11-22 — Moteur : chargement, calcul, listes, quantification

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (1)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 01:41 | `49931b79` | PORTES ROUGES — LE TERRAIN : MODELS/ N'A QUE DEUX QUANTIFICATIONS DU 0,5 B (Q4_0, Q8_0) ET UN DOSSIER VISION ; AUCUN 7 B NI 14 B LOCAL — LES DEUX PORTES SONT ROUGES PAR CONSTRUCTION DU TERRAIN, PAS PAR DÉFAUT DE CODE | `en-cours.md`, `README.md`, `memoire.md` (+5) |

## Sessions actives ce jour

- `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Clôturer les sessions du workspace (début 2026-11-22 09:31, 4.2 h) → [rapport](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/rapport.md) · [digest](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/digest.md)
- `be8f61ed-3c24-4e20-9373-1cb30f8605f6` — Ternary-Bonsai-2-27B comme candidat pour Drave (début 2026-11-22 09:43, 4.0 h) → [rapport](../sessions/be8f61ed-3c24-4e20-9373-1cb30f8605f6/rapport.md) · [digest](../sessions/be8f61ed-3c24-4e20-9373-1cb30f8605f6/digest.md)
- `e181ce02-cd50-488a-a6be-e84b79d40dcc` — Documentation Drave avec diagrammes et implémentation (début 2026-10-31 17:40, 516.9 h) → [rapport](../sessions/e181ce02-cd50-488a-a6be-e84b79d40dcc/rapport.md) · [digest](../sessions/e181ce02-cd50-488a-a6be-e84b79d40dcc/digest.md)

## Mesures et rapports touchés

- [reports/rapport-portes-rouges.md](../../reports/rapport-portes-rouges.md)

<!-- notes -->
### 13 h 20 — A5 : la localité n'existe pas, le seuil oui

On cherchait la « structure d'ordre jamais étudiée » : une forte localité des origines et des destinations qui
rendrait les listes compactes. Mesure sur `Qwen3.8-27B` bf16 (couche 0, cinq matrices lues par **plages HTTP**,
aucun téléchargement des 55,6 Go) et sur le fichier ternaire : la meilleure fenêtre de `W` origines tient
exactement `W/n_in` de l'énergie — **2,5 · 5 · 10 · 20 · 40 · 80 %** pour 128 → 4 096 origines, la droite 45° au
dixième près. Les lignes sont **gaussiennes** (part du décile 0,444 contre **0,439** attendu), donc la
« concentration » n'est qu'une statistique d'ordre, pas une structure.

Le dé-tournement Hadamard est **exact** (aller-retour 0,0 ; matrice plantée recouvrée à corr **1,0000**, mauvaise
convention rejetée à **−0,0001**) mais ne récupère rien : la base primale est indiscernable de deux nuls, et le
résultat ne dépend pas du segment de signes. La rotation n'aide pas non plus à l'erreur ternaire (identique sur
`qkv`, **+2,2 %** sur `down`).

Ce qui reste : **le seuil ternaire est sous-optimal**. À 0,75× la moyenne|w| au lieu de 0,5×, l'erreur baisse de
**5 à 7 %** à 55 % de densité ; à erreur égale le coût tombe à **1,55 b/p contre 1,71**, soit **−9 à −13 %**.
Prochaine action : écrivain GGUF puis **PPL** contre **4,7165 ± 0,177**.
<!-- /notes -->
