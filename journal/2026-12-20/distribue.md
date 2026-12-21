# 2026-12-20 — Régions, flux, protocoles, budgets, pannes

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (4)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 13:00 | `8b60b5000` | HORS-LIGNE BOUT EN BOUT — harnais + Qwen3-0.6B auto-démarré sous unshare -rn : lit note.md, réponse correcte, 2 étapes, trace SHA, réseau externe Network is unreachable ; preuve ajoutée rapports/notice/capacités | `capacites.md`, `en-cours.md`, `hors-ligne.md` (+14) |
| 17:07 | `30ff93feb` | HORS-LIGNE BOUT EN BOUT 30B — harnais + Qwen3-30B-A3B auto-démarré sous unshare -rn : lit note.md, réponse correcte en 2 étapes, même trace SHA que 0,6B, réseau externe Network unreachable ; --llama-arg ajouté au harnais | `capacites.md`, `en-cours.md`, `hors-ligne.md` (+15) |
| 19:38 | `d6479f535` | P0 EXÉCUTABLE — profil matriciel dense Rust : tenseurs bf.<bloc>.<couche> (f32), CLI --drvm-bloc-executer/--drvm-bloc-rejouer, trace/rejeu DRVF v4 de surface (SHA identique), refus couches internes/profil natif ; A/B réel MLP 224→2304→224 écart max 0,0 vs Python f64, 14,5 ms processus compris ; 181 tests Rust (+5), 18 tests Python P0 (+4) ; 1 235 fiches / 1 712 JSON | `format-flux.md`, `plan-blocs-fpga.md`, `capacites.md` (+26) |
| 21:50 | `a019f8480` | P0 NATIF + PORTE 115 — profil natif événementiel creux (listes des non-nuls) : A/B réel MLP 224→2304→224 écart 0,0, SHA de trace identique au matriciel, rejeu identique ; porte-bloc-fonctionnel.sh verte 4,1 s (P1–P6, 7 tests Rust ciblés, 18 Python P0) ; 1 236 fiches / 1 713 JSON ; 115 portes | `plan-blocs-fpga.md`, `capacites.md`, `en-cours.md` (+29) |

## Chiffres du jour

`4,1 s` · `14,5 ms`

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
- [reports/rapport-bloc-fonctionnel-executable.md](../../reports/rapport-bloc-fonctionnel-executable.md)
- [reports/rapport-bloc-fonctionnel-porte-natif.md](../../reports/rapport-bloc-fonctionnel-porte-natif.md)
- [reports/rapport-harnais-local.md](../../reports/rapport-harnais-local.md)

<!-- notes -->

<!-- /notes -->
