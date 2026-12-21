# 2026-12-20 — Portes et vérifications

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (7)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 01:18 | `ae7a21365` | N2 LARGE 16K — val 2,8532 / test 2,8355, val appariée 2,98/2,66/2,87 : progrès net vs 8k (3,03/3,00), référence 10 époques 2,6835 devant sur dépôt, large meilleur hors dépôt, porte 2,5 non atteinte ; 1 224 fiches / 1 701 JSON | `en-cours.md`, `manques.md`, `roadmap-n-natif.md` (+12) |
| 11:48 | `50081f096` | N2 LARGE 24K — val 2,7709 / test 2,7541, val appariée 2,90/2,66/2,82 : progrès vs 16k (2,8532/2,8355), référence 10 époques 2,6835/2,7368 proche sur test, large meilleur hors dépôt, porte 2,5 non atteinte (~0,25), test≤val ; 1 228 fiches / 1 705 JSON | `en-cours.md`, `manques.md`, `roadmap-n-natif.md` (+19) |
| 12:39 | `41e82b763` | HORS-LIGNE 30B — Qwen3-30B-A3B vérifié sous unshare -rn : santé 5 s, réponse OK, réseau externe Network is unreachable ; preuve ajoutée porte/notice ; N2 32k lancé | `capacites.md`, `en-cours.md`, `hors-ligne.md` (+14) |
| 13:58 | `457626500` | N2 LARGE 32K — val 2,7280 / test 2,7150, val appariée 2,86/2,68/2,80 : progrès vs 24k, le test bat la référence 10 époques (2,7368), la val reste au-dessus (2,6835), porte 2,5 manque ~0,22, test≤val ; 1 232 fiches / 1 709 JSON | `en-cours.md`, `manques.md`, `roadmap-n-natif.md` (+17) |
| 14:48 | `915f7a71a` | FIX en-cours — puce Maintenant <= 80 mots (N1 16k répliqué, N2 32k, hors-ligne H, passe des 114 portes) | `en-cours.md`, `README.md`, `distribue.md` (+12) |
| 22:31 | `833ba4652` | R31 SUPERVISION + REFUS CONDITIONNÉ — contenu 2x, refus 2x, pénalité p_code 0,1 : seed1 10/24 72/72 0 code cible (corrige le code hors gist), seed2 8/24 71/72 (typo inconnnu, 0 code), resumer contenu 0/6 → mitigé, pas de gain reproductible ; options r31_sft + 3 tests CPU ; 1 238 fiches / 1 715 JSON | `capacites.md`, `en-cours.md`, `manques.md` (+21) |
| 23:25 | `6ab6382e3` | N2 LARGE 40K — val 2,7087 / test 2,7068 (vs 32k 2,7280/2,7150) : le test bat la référence 10 époques (2,7368) de 0,0300, la val reste au-dessus (2,6835) de 0,0252, appariée litt 2,8461 (mieux) / wiki 2,695 / mix 2,8083 (légèrement dégradés), porte 2,5 manque ~0,2087, test≤val ; 5 919 s ; 1 239 fiches / 1 716 JSON | `en-cours.md`, `roadmap-n-natif.md`, `README.md` (+15) |

## Chiffres du jour

`5919 s` · `2,7087` · `2,7068` · `2,7280` · `2,7150` · `2,7368` · `0,0300` · `2,6835` · `0,0252` · `2,8461` · `2,695` · `2,8083`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `38c7e53b-fd13-4c30-882e-34cc35c01892` — Réponds simplement: OK (début 2026-12-20 17:57, 0.0 h) → [rapport](../sessions/38c7e53b-fd13-4c30-882e-34cc35c01892/rapport.md) · [digest](../sessions/38c7e53b-fd13-4c30-882e-34cc35c01892/digest.md)
- `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Vérification état projet vision roadmap (début 2026-12-18 09:23, 62.2 h) → [rapport](../sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md) · [digest](../sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md)
- `a1801d4d-74cf-44ec-a409-c240e11ff56c` — Reprise des chantiers FPGA (début 2026-12-19 12:13, 34.2 h) → [rapport](../sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/rapport.md) · [digest](../sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/digest.md)
- `dac51306-af09-4c7d-8502-d93a26a212f0` — Analyse les deux photos haute (début 2026-12-20 15:21, 0.0 h) → [rapport](../sessions/dac51306-af09-4c7d-8502-d93a26a212f0/rapport.md) · [digest](../sessions/dac51306-af09-4c7d-8502-d93a26a212f0/digest.md)
- `dcb05e37-4279-4184-8f2d-008460d9323e` — Regarde l'image /tmp/ppics/top_small.jpg (début 2026-12-20 16:37, 0.0 h) → [rapport](../sessions/dcb05e37-4279-4184-8f2d-008460d9323e/rapport.md) · [digest](../sessions/dcb05e37-4279-4184-8f2d-008460d9323e/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/README.md](../../reports/README.md)
- [reports/rapport-hors-ligne-porte.md](../../reports/rapport-hors-ligne-porte.md)
- [reports/rapport-n2-large-16k.md](../../reports/rapport-n2-large-16k.md)
- [reports/rapport-n2-large-24k.md](../../reports/rapport-n2-large-24k.md)
- [reports/rapport-n2-large-32k.md](../../reports/rapport-n2-large-32k.md)
- [reports/rapport-n2-large-40k.md](../../reports/rapport-n2-large-40k.md)
- [reports/rapport-r31-supervision.md](../../reports/rapport-r31-supervision.md)

<!-- notes -->

<!-- /notes -->
