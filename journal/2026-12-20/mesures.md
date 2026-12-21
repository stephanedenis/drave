# 2026-12-20 — Campagnes et mesures

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (6)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 00:10 | `2688a1034` | N1 SEED2 / N2 1 ÉPOQUE / R31 ABLATION 2 GRAINES — N1 20× seed2 14/61 F1 0,5165 (réplication) ; N2 1 époque : large 3,03/3,00 bat la référence 3,17/3,17 à époque égale, réf. 10 époques 2,68 devant → large 16k en cours ; R31 neg seule 8/24, 72/72, 0 code confirmé seed2 ; 1 221 fiches / 1 698 JSON | `capacites.md`, `en-cours.md`, `manques.md` (+17) |
| 00:28 | `18baa70d2` | R31 NEG 112 — ablation neg seule à max_octets 112 : critère primaire maintenu 2 graines (8/24, 72/72, 0 code), resumer format 6/6 mais contenu 0/6 → travailler contenu/checkpoints ; 1 222 fiches / 1 699 JSON | `capacites.md`, `en-cours.md`, `manques.md` (+14) |
| 00:55 | `a2a9c70d0` | R31 EARLY400 — early stop 400 pas neg seul (112 o, 2 graines) : primaire maintenu 8/24, 72/72, 0 code ; resumer contenu toujours 0/6, pas de gain vs 800 → cible/supervision ; 1 223 fiches / 1 700 JSON | `capacites.md`, `en-cours.md`, `manques.md` (+13) |
| 13:15 | `e8ecff161` | R31 LR1E-4 — extra57 à lr 1e-4 : 9/24+9/24 (aucun gain), contrôles seed2 dégradés 69/72 + 1 code émis -> négatif, garder lr 5e-5 ; 1 231 fiches / 1 708 JSON | `capacites.md`, `en-cours.md`, `manques.md` (+19) |
| 14:44 | `aa2ca4b19` | N1 16K SEED2 — réplication positive 2 graines : reel 18/61 F1 0,560, externe 53/500 F1 0,417, nature 45/300, gabarits 99,5/96,0 % ; moyenne 16k 2 seeds 18,5/61 F1 0,548 vs 8k 15/61 ; 50 % exact loin (30,3 %) ; 1 233 fiches / 1 710 JSON | `capacites.md`, `en-cours.md`, `manques.md` (+21) |
| 17:59 | `e32bb824d` | BILAN 8H HORS-LIGNE — porte verte + harnais 9 outils + 30B/0.6B bout en bout sous unshare + banc 12 tâches (30B 11/12) + passe 114 portes 112/2 effectif + natif N1 16k répliqué, N2 32k test > réf10, R31 mitigé ; 1 234 fiches / 1 711 JSON | `capacites.md`, `en-cours.md`, `hors-ligne.md` (+20) |

## Chiffres du jour

`96,0 %` · `50 %` · `30,3 %` · `0,560` · `0,417` · `0,548` · `0,5165`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `38c7e53b-fd13-4c30-882e-34cc35c01892` — Réponds simplement: OK (début 2026-12-20 17:57, 0.0 h) → [rapport](../sessions/38c7e53b-fd13-4c30-882e-34cc35c01892/rapport.md) · [digest](../sessions/38c7e53b-fd13-4c30-882e-34cc35c01892/digest.md)
- `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Vérification état projet vision roadmap (début 2026-12-18 09:23, 61.0 h) → [rapport](../sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md) · [digest](../sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md)
- `a1801d4d-74cf-44ec-a409-c240e11ff56c` — Reprise des chantiers FPGA (début 2026-12-19 12:13, 34.2 h) → [rapport](../sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/rapport.md) · [digest](../sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/digest.md)
- `dac51306-af09-4c7d-8502-d93a26a212f0` — Analyse les deux photos haute (début 2026-12-20 15:21, 0.0 h) → [rapport](../sessions/dac51306-af09-4c7d-8502-d93a26a212f0/rapport.md) · [digest](../sessions/dac51306-af09-4c7d-8502-d93a26a212f0/digest.md)
- `dcb05e37-4279-4184-8f2d-008460d9323e` — Regarde l'image /tmp/ppics/top_small.jpg (début 2026-12-20 16:37, 0.0 h) → [rapport](../sessions/dcb05e37-4279-4184-8f2d-008460d9323e/rapport.md) · [digest](../sessions/dcb05e37-4279-4184-8f2d-008460d9323e/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/README.md](../../reports/README.md)
- [reports/rapport-hors-ligne-8h.md](../../reports/rapport-hors-ligne-8h.md)
- [reports/rapport-n1-40k-20x-16k-seed2.md](../../reports/rapport-n1-40k-20x-16k-seed2.md)
- [reports/rapport-n1-40k-20x-seed2.md](../../reports/rapport-n1-40k-20x-seed2.md)
- [reports/rapport-n2-ref-1ep.md](../../reports/rapport-n2-ref-1ep.md)
- [reports/rapport-r31-ablation-112.md](../../reports/rapport-r31-ablation-112.md)
- [reports/rapport-r31-ablation.md](../../reports/rapport-r31-ablation.md)
- [reports/rapport-r31-early400.md](../../reports/rapport-r31-early400.md)
- [reports/rapport-r31-extra57-lr1e4.md](../../reports/rapport-r31-extra57-lr1e4.md)

<!-- notes -->

<!-- /notes -->
