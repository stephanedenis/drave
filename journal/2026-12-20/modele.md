# 2026-12-20 — Modèles, entraînement, parcimonie, biologie

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (3)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 10:36 | `1dcc3e3d1` | HORS-LIGNE EMBALLAGE — harnais auto-démarre llama-server local (loopback), démo complète porte+banc+0.6B, manifeste modèles Apache-2.0 avec SHA + vérificateur; tests verts | `hors-ligne.md`, `README.md`, `memoire.md` (+15) |
| 22:26 | `e219fed83` | P0 MODÈLE COMPLET — Native::open/Native::ffn intègrent un bloc fonctionnel b0 (FFN dense ffn_up/ffn_down, tenseurs bf.b0.*) ; variante DRVM 51,4 Mo, 256 logits vs référence Python dense écart max 9,5e-6 (bruit f32 de base), écart vs base 3,20 (FFN dense ≠ routé k-WTA), GGUF toujours refusé ; 181 tests Rust, 19 Python P0 ; 1 237 fiches / 1 714 JSON | `plan-blocs-fpga.md`, `capacites.md`, `en-cours.md` (+27) |
| 22:55 | `172d7c8e3` | P0 MODÈLE COMPLET — A/B corpus 6 prompts (1 à 31 octets, UTF-8) : écart variante Rust vs Python dense max 1,1444e-5 ≤ bruit f32 de base 1,5259e-5 ; ok true ; 1 238 fiches / 1 715 JSON (inchangé) | `en-cours.md`, `README.md`, `distribue.md` (+13) |

## Chiffres du jour

`51,4 Mo`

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
- [reports/rapport-bloc-fonctionnel-modele-complet.md](../../reports/rapport-bloc-fonctionnel-modele-complet.md)

<!-- notes -->

<!-- /notes -->
