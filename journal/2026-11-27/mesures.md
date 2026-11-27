# 2026-11-27 — Campagnes et mesures

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (2)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 09:07 | `620af0fea` | NATIF × NIPADA — L'ÉCART MESURÉ : LE SAC V14 (0,000 SUR L'ORDRE) CONTRE z (0,94–1,05) ; LA DTP EST UN CODEC DE POSITIONS (WER IDENTIQUE, 5/5) | `en-cours.md`, `genealogie-des-langues.md`, `modele-natif.md` (+12) |
| 09:20 | `39c035976` | FICHE — L'ÉCART NATIF × NIPADA : LE VERDICT PRÉCISÉ (z RÉAGIT À L'ORDRE SANS LE DISTINGUER DU CONTENU) | `en-cours.md`, `README.md`, `distribue.md` (+9) |

## Chiffres du jour

`0,000`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `757b47b5-f578-4090-a0a9-84794bf7e342` — Session bloquée plusieurs heures (début 2026-11-26 17:08, 17.0 h) → [rapport](../sessions/757b47b5-f578-4090-a0a9-84794bf7e342/rapport.md) · [digest](../sessions/757b47b5-f578-4090-a0a9-84794bf7e342/digest.md)
- `868aa6c8-7570-437a-a51a-c50d37c2e49c` — Comparaison Drave natif et Panini-nipada (début 2026-11-27 08:10, 1.2 h) → [rapport](../sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/rapport.md) · [digest](../sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/README.md](../../reports/README.md)
- [reports/rapport-ecart-natif-nipada.md](../../reports/rapport-ecart-natif-nipada.md)

<!-- notes -->
La question du jour : **l'écart entre le modèle natif Drave et Panini-Nipada**. Le piège était de le
traiter comme un classement : les deux ne mesurent pas le même objet. Le banc a donc cherché la seule
chose commensurable — la **lecture déclarée du sens** des deux bords, sur les mêmes articles de la DUDH.

Trois résultats, dont un qui a corrigé l'intuition de départ :

1. **La signature V14 est exactement un sac** : ordre, ponctuation, casse, diacritiques, **0,000** de
   distance relative, sans variance. Ce n'est pas une découverte — c'est une propriété du projecteur —
   mais c'est ce qui rend la comparaison possible : sa lecture du sens ne contient pas l'ordre.
2. **`z` n'est pas un sac, et n'est pas une identité** : l'ordre le déplace autant qu'un autre texte
   (**0,94–1,05**), et le non-sens aussi (**0,86–0,95**). Le premier passage, sur un seul texte,
   donnait **0,60** ; les cinq articles ont tranché contre lui. À 34,3 M, sur 192 octets, `z` est une
   statistique de bas niveau, pas un canoniseur.
3. **La DTP est un codec de positions** : le WER est **identique** sur un texte mélangé (**5/5**),
   **0,183** sur la DUDH, **0,943** sur un non-sens. La restitution de Nipada ne modélise pas l'ordre :
   elle le copie. Ce n'est pas un défaut — c'est une **unité** différente de celle du générateur natif.

La conséquence est pour nous : **`z` n'est pas un canoniseur**, et la sonde de neutralité du protocole
sémantique doit inclure une **sonde d'ordre**. L'identité **exacte et ordonnée** manque aux deux bords :
c'est la prochaine mesure, pas un score.
<!-- /notes -->
