# Porte fr-RSN (F3) — 8 cas verts en CPU : RSN, réalisation exacte, sémantique fermée, codec, refus + pack en

> **Ligne de roadmap** : **F3** (fr-RSN, porte et intégration) · **Date** : 2026-12-21
> **Verdict** : ✅ **la porte `tools/porte-fr-rsn.sh` est verte : 8 cas, 17 tests unitaires**,
> en **~8 s** (CPU seulement, aucun `torch` importé). Elle verrouille : tests fr-RSN ;
> analyse CLI française déterministe + RSN valide ; réalisation complète exacte sur l'UDHR
> française ; **pack anglais** (UDHR EN, RSN valide + texte exact) ; modes `semantique` et
> `semantique_nu` sur table construite par CLI ; codec compact `FRRSNC1` (décodage exact,
> corruption magie/version/empreinte refusée nommément) ; refus CLI d'un RSN corrompu
> (**code 3**, `FR_RSN_DOC`) ; document vide (RSN valide, `inconnu = 1`) et **CPU seul**.
> **Limites** : la porte teste le contrat et les refus sur l'UDHR FR/EN, pas les 4+3
> documents du banc (fiches F0/F1b/F1c/F2) ; la table sémantique de la porte est construite
> sur l'UDHR elle-même (plomberie, pas qualité) ; elle n'exécute pas le banc complet ni la
> passe des **116 portes**.
> **JSON** : [`porte-fr-rsn.json`](porte-fr-rsn.json) · **Porte** : [`../tools/porte-fr-rsn.sh`](../tools/porte-fr-rsn.sh) ·
> **Modèle** : [`../tools/fr_rsn.py`](../tools/fr_rsn.py) · **Tests** : [`../tools/tests/test_fr_rsn.py`](../tools/tests/test_fr_rsn.py).

## 1. Ce que la porte exige

| # | cas | attendu | obtenu |
|---|---|---|---|
| P1 | tests unitaires fr-RSN | 17 tests verts | 17 verts |
| P2 | CLI `--analyser` UDHR FR ×2 | analyses identiques, RSN valide | identique, RSN valide |
| P3 | CLI `--realiser --mode complet` UDHR FR | texte identique | exact |
| P4 | `--analyser-en` + `--realiser` UDHR EN | RSN valide, texte exact | valide, exact |
| P5 | `semantique` + `semantique_nu` avec table CLI | sorties non vides, pas la source | ok |
| P6 | codec compact `FRRSNC1` | décodage exact, corruptions magie/version/empreinte refusées nommément | exact, refus nommés |
| P7 | CLI `--realiser` sur RSN corrompu | code **3**, `FR_RSN_DOC` | code 3, `FR_RSN_DOC` |
| P8 | document vide + CPU seul | RSN valide, `inconnu = 1`, `torch` non importé | conforme, CPU seul |

Dernière ligne : `PORTE TENUE : fr-RSN fr+en, RSN valide, réalisation exacte, sémantique,
codec compact, refus nommés (17 tests)`. Durée mesurée : ~8 s.

## 2. Ce que la porte ne couvre pas (limites nommées)

1. **Contrat sur UDHR FR/EN, pas le banc** : les 4 documents français et 3 documents anglais
   (métriques, ablations, contrôles blocs mélangés, sonde de style) sont mesurés dans les
   fiches F0/F1b/F1c/F2 et leur JSON ; la porte ne les rejoue pas (banc ~31 s).
2. **Table sémantique de plomberie** : P5 construit la table sur l'UDHR elle-même pour
   vérifier le mode ; les chiffres de qualité utilisent `germinal/fr.txt` hors banc.
3. **Pas la passe complète** : la porte est ajoutée à la liste des **116 portes**, mais la
   passe complète des 116 portes n'est pas relancée ici (les portes ciblées `rsn`, `lexique`,
   `bloc-linguistique`, `sessions`, `tableaux`, docs, journal et taille passent).
4. **Pas de test de charge ni de flux adversarial** : le codec n'a pas de borne de taille de
   décompression ; la porte ne teste pas de bombe LZMA.

## 3. Fichiers et reproduction

```bash
bash tools/porte-fr-rsn.sh
python3 tools/tests/test_fr_rsn.py -v
```

| fichier | rôle |
|---|---|
| [`../tools/porte-fr-rsn.sh`](../tools/porte-fr-rsn.sh) | porte shell 8 cas, codes de sortie et refus nommés |
| [`porte-fr-rsn.json`](porte-fr-rsn.json) | résultat de la porte : cas, durée, code |
| [`../tools/fr_rsn.py`](../tools/fr_rsn.py) · [`../tools/tests/test_fr_rsn.py`](../tools/tests/test_fr_rsn.py) | modèle et 17 tests |
| [`rapport-modele-fr-rsn.md`](rapport-modele-fr-rsn.md) · [`rapport-modele-fr-rsn-v1.md`](rapport-modele-fr-rsn-v1.md) · [`rapport-rsn-compact.md`](rapport-rsn-compact.md) · [`rapport-modele-fr-rsn-en.md`](rapport-modele-fr-rsn-en.md) | fiches F0/F1b/F1c/F2 |

## 4. Verdict

- **La porte est verte** : 8 cas, 17 tests, FR + pack EN, RSN valide, réalisation exacte,
  sémantique sans formes de contenu, codec compact, refus nommés, CPU seul.
- **Le disque passe de 115 à 116 portes** ; `porte-fr-rsn` est la référence de non-régression
  du modèle fr-RSN.
- **Reste F3/T2** : brancher le pack `fr-RSN` dans les modules langue de traduction T2
  (session T) ; le pack `en` et le contrat sont prêts.
