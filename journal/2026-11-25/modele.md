# 2026-11-25 — Modèles, entraînement, parcimonie, biologie

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (2)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 07:46 | `39a9cb781` | NUIT — LE COÛT DE LA PARCIMONIE DÉCROÎT AVEC LA TAILLE ET LE RATTRAPAGE N'EXISTE QU'AU GRAND MODÈLE : +0,315 (2,76 M À 20 000), +0,210 (11,3 M), +0,118 (34,3 M À 10 000) ; LE PETIT ÉCART GRANDIT AU LIEU DE SE RÉSORBER | `en-cours.md`, `README.md`, `distribue.md` (+12) |
| 10:24 | `a4af2a5ee` | JOURNAL — SPIKEGPT-216M : 10,3 % DE SPIKES, 2 841 PAR JETON, 3 456 o DE FRAME, PPL 201 ; LE RÉFRACTAIRE EST DANS LE MODÈLE, LA QUALITÉ EST LE PRIX | `README.md`, `apprentissage.md`, `README.md` (+4) |

## Chiffres du jour

`10,3 %` · `0,315` · `0,210` · `0,118`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `f0a900f6-8039-4d1e-b9c5-c2526111472c` — Optimisation flux événements par coalescence (début 2026-11-24 20:10, 15.3 h) → [rapport](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md) · [digest](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/digest.md)
- `f782eaac-c67d-46c8-9e8b-9ba21be63d4f` — Optimisation Drave natif par adressage Huffman (début 2026-11-24 07:39, 24.2 h) → [rapport](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/rapport.md) · [digest](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/digest.md)

## Mesures et rapports touchés

- [reports/rapport-campagne-w2048.md](../../reports/rapport-campagne-w2048.md)

<!-- notes -->
**Impulsions (00 h 30 → 01 h).** Les deux listes d'activation par couche sont converties en
trains, **poids locaux au récepteur** (aucun poids transmis). **8 bits par vecteur** : PPL
**26,86** contre **27,52** exact — dans le bruit, l'encodage 8 bits ne dégrade pas. **Échelle
globale** : **89,8** (×3,27, 3 224 saturations) — la calibration est le piège. **Une impulsion
par cycle** (réfractaire) : N=64 **2 412**, N=1 **15 M** — la variance du taux est trop grande
pour un modèle analogique. **Sans synchronisation** : **13 M** — la permutation des sources
détruit l'adressage relatif ; le reset synchronisé est obligatoire. Le 8 bits exige donc la
**LUT unaire** (compte exact, plusieurs impulsions/cycle), l'**échelle par vecteur** et le
**reset**. Énergie : 13,87 impulsions/source (1,7× le binaire 8 bits), 256 créneaux de frame,
3,6× le temps à 1 GHz contre 112,5 MHz, compensé par 896 voies spatiales.
[Fiche](../reports/rapport-impulsions-activation.md).
<!-- /notes -->
