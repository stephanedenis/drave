# Rapport — chef v14 MLP torch : checkpoint sérialisé et rechargé

Date : 2026-12-18 · pièce **N6.6f/v14 pièce 1** · statut : **sous le lexique, non intégré**.

## Verdict

Le chef v14 MLP torch (384→64→14, ReLU, dropout 0,2, arrêt précoce, 5 folds, graine 0) est sérialisé dans un `.npz` compact avec `.meta.json` (sha256, hyperparamètres, scalers, métriques par fold). Le rechargement sans torch reproduit les prédictions d'entraînement (écart max absolu 1.509e-07 ≤ tolérance 1.0e-05 ; moyenne 8.264e-09 ≤ 1.0e-06) et les métriques par fold et agrégées (égalité exacte après arrondi à 4 décimales).

**Le chef reste sous le lexique et n'est pas intégré** : MRR MLP torch 0,0209 (corr. +0.0878) < lexique 0,0262 (corr. +0.1617), écart MRR 0,0053. Le MLP bat le ridge (0,0183) et le nul (0,0168) mais pas l'instrument lexique.

## Chiffres et dispositif

| lecture | MRR moyen | écart | corr. moyenne |
|---|---:|---:|---:|
| lexique | 0,0262 | 0,0027 | +0.1617 |
| ridge | 0,0183 | 0,0009 | +0.1046 |
| mlp_torch | 0,0209 | 0,0029 | +0.0878 |
| mlp_torch_nul | 0,0168 | 0,0015 | — |

- Dispositif : 2000 paires, features `Z_mots` (384), 5 folds, graine 0, torch 2.15.0+cpu, CPU uniquement.
- Métriques par fold MLP torch : MRR [0.0203, 0.0248, 0.0203, 0.0228, 0.0163] ; corr. [0.0782, 0.0902, 0.0868, 0.0991, 0.0845].
- Identiques au JSON de référence `reports/chef-v14-mlp-torch.json` : **True** (lexique, ridge, MLP torch, nul, comparaison).
- Checkpoint : `reports/chef-v14-mlp-torch.npz` — 509505 octets, 127750 flottants de poids (25 550 par fold × 5) + 3840 de scalers ; sha256 `330c22d7baa9a59a1fb2f0074c1a6759d6e0f31f8047859997897e3655b37b3e`.
- Métadonnées : `reports/chef-v14-mlp-torch.meta.json` ; prédictions de référence : `work/chef-v14/predictions-entrainement.npz`.

## Mesure

```
work/venv-torch/bin/python tools/chef_v14_serialiser.py serialiser
python3 tools/chef_v14_serialiser.py verifier
python3 -m pytest tools/tests/test_chef_v14_serialiser.py -q
```

- Rechargement : 2000 paires vérifiées, 30 tenseurs contrôlés (formes, dtypes, finitude), sha256 vérifié ; écart max 1.509e-07, moyenne 8.264e-09.
- Inférence de rechargement : numpy float64 (poids float32 relus) ; entraînement torch en float32. La tolérance est documentée dans le meta (`tolerance_rechargement`).

## Contrôles négatifs

| cas | refus nommé | message |
|---|---|---|
| sha256_altere | `sha256_altere` | REFUS[sha256_altere] sha256 du npz 330c22d7baa9a59a1fb2f0074c1a6759d6e0f31f8047859997897e3655b37b3e != sha256 du meta 030c22d7baa9a59a1fb2f0074c1a6759d6e0f31f8047859997897e3655b37b |
| tenseur_manquant | `tenseur_manquant` | REFUS[tenseur_manquant] tenseur manquant : f0_w1 |
| forme_invalide | `forme_invalide` | REFUS[forme_invalide] tenseur f1_w2 : forme (14, 63) != attendue (14, 64) |
| prediction_divergente | `prediction_divergente` | REFUS[prediction_divergente] fold 0 : max_abs=1.242e-01 (tol 1.0e-05), moyenne_abs=6.689e-03 (tol 1.0e-06) |

## Ce qui pourrait le rendre faux

- Reproduction dépendante de `torch 2.15.0+cpu`, du nombre de threads CPU, de la graine et de l'ordre de tirage ; toute variation de version ou de matériel peut changer les poids.
- L'arrêt précoce conserve les **poids finaux**, pas le meilleur poids de validation : c'est le comportement du banc d'origine, documenté dans le meta ; le changer changerait les métriques.
- L'inférence de rechargement fait les produits matrice-vecteur en float64 à partir de poids float32 ; un accord plus lâche que la tolérance (1e-5 max, 1e-6 moyenne) signalerait un checkpoint altéré.
- Le sha256 lie le `.npz` au `.meta`, mais le `.meta` n'est pas signé : un attaquant qui réécrit le meta et recalcule le sha peut fabriquer un autre checkpoint cohérent (pas de signature).
- Les prédictions de référence d'entraînement vivent dans `work/chef-v14/` ; le contrôle de non-régression les utilise et rejoue les métriques contre `etats-2k.npz`.

## Limites — non testé

- Pas de test sur des entrées hors `work/nuit-27-11/etats-2k.npz` ni sur d'autres features (`Z_moyenne`, `Z_derniere`, `Z_max`).
- Pas de format d'export tiers (ONNX, safetensors), pas de GPU, pas de parallélisation.
- Pas de signature cryptographique du meta ni de scellement de l'historique d'entraînement.
- Pas d'intégration au chef : c'est volontaire, le MLP reste sous le lexique ; aucun checkpoint existant n'a été touché.

## Prochaine action

Passer à la pièce suivante de N6.6f/v14 ; ne pas intégrer ce chef tant qu'il reste sous le lexique.

Fichier JSON strict : `reports/chef-v14-checkpoint.json`.
