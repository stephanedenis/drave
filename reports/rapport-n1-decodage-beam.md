# Rapport — N1 neural : décodage par beam search RSN1 (largeur 4)

- **Verdict** : NÉGATIF — critère pré-enregistré non atteint ; ligne N (N1 neural, décodage structuré).
- **Chiffre** : beam RSN1 largeur 4 : exact **8/61** (13,11 %), F1 faits **0,3733**, parse **61/61** ; baseline greedy standard reproduite : **9/61**, F1 **0,4308**, parse **61/61** (Δ exact −1, Δ F1 −0,0575).
- **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam` → baseline 39,3 s, beam 837,9 s (×21,3), sortie JSON stricte vérifiée.
- **Dispositif** : 1 checkpoint (`q28_nat_grand_continue_mix_16000.pt`, sha256 `6db2a2a5…`), 61 phrases réelles (`test_reel_64.jsonl`), 0 réentraînement ; beam search RSN1 largeur 4, score log-prob cumulé (log-softmax 256 octets, masque de l'automate RSN1 de `tools/n1_neural_decode.py`), faisceaux finis conservés, vs greedy standard (`generer_standard`) ; imports de `tools/n1_neural_decode.py` et `tools/n1_decodage_roles.py` sans les modifier.
- **Contrôle négatif** : 10 chaînes malformées refusées par la grammaire et bloquées par le masque, 3 valides acceptées, préfixe `R` forcé ; LM-piège synthétique (octets malformés à +10 de log-prob masqués) → sortie valide `RSN1|agent=chat>dort\n`, score −0,05, largeur 1 piégée par le chemin greedy à −10/octet ; déterminisme unitaire et réel (3/3 premières phrases rejouées octet pour octet identiques) ; 61/61 sorties finies, valides grammaire et parsables ; JSON strict (NaN/Infinity refusés). Tous les contrôles sont verts (`tout_ok: true`).
- **Ce qui pourrait le rendre faux** : score log-prob cumulé brut sans normalisation par la longueur (favorise les sorties courtes : le beam perd 4 exacts et en gagne 3, avec des sorties plus courtes, p. ex. `reel-16` 48 vs 72 octets) ; une largeur 8, une normalisation de longueur ou un reclassement différent pourraient changer le résultat ; déterminisme réel testé sur 3 phrases seulement ; un seul checkpoint et 61 phrases ; les contrôles vérifient syntaxe et reproductibilité, pas la validité sémantique.
- **Limites** : 1 checkpoint, 61 phrases réelles, une seule largeur de beam (4), sans réentraînement ; largeur 8 non testée.
- **Prochaine action** : arrêter ce bras beam RSN1 largeur 4 tel quel ; si relance, tester largeur 8 avec normalisation de longueur ou reclassement des N meilleurs candidats valides, et élargir checkpoints/phrases avant toute conclusion générale.

## Pré-enregistrement

Écrit avant chargement du modèle dans `work/n1-beam/preregistrement.json` (horodatage `2026-12-18T18:20:56Z`, sha256 `c0cbff4ffcf5c87bef2e0d3d0651329bf55b3fdd8a24ee487fb767172fc80692`).
Critère : positif seulement si `exact > 9/61` OU `f1_faits > 0,4308`, avec `parse = 61/61`, baseline reproduite (`9/61`, F1 `0,4308`, parse `61/61`) et aucun contrôle négatif cassé ; sinon négatif nommé honnête.

## Résultats

| Mode | n | exact | exact % | parse | F1 faits | finis | grammaire valide | durée |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| greedy standard (baseline) | 61 | 9 | 14,75 % | 61/61 | 0,4308 | — | — | 39,3 s |
| beam RSN1 largeur 4 | 61 | 8 | 13,11 % | 61/61 | 0,3733 | 61/61 | 61/61 | 837,9 s |

- Différences d'exact : 4 phrases exactes perdues (`reel-02`, `reel-16`, `reel-27`, `reel-32`), 3 gagnées (`reel-03`, `reel-22`, `reel-57`), soit 8/61.
- Verdict complet : `reports/n1-decodage-beam.json` (`schema: drave.n1-decodage-beam`, JSON strict sans NaN/Infinity).

## Contrôles

- `grammaire` : 10 malformées refusées, 3 valides acceptées, préfixe masqué, JSON strict OK.
- `piege_beam` : octets malformés très probants refusés, bon chemin valide trouvé, déterministe.
- `determinisme_reel` : 3/3 phrases rejouées identiques octet pour octet.
- `sorties_beam_valides_et_parsables` : 61/61 valides grammaire, 61/61 parsables, 61/61 finies.
- Tests : `python3 tools/tests/test_n1_decodage_beam.py` vert (sans torch).

## Fichiers

- `tools/n1_decodage_beam.py` — outil (CLI, beam RSN1, contrôles, JSON strict).
- `tools/tests/test_n1_decodage_beam.py` — tests verts.
- `reports/n1-decodage-beam.json` — résultats mesurés, JSON strict.
- `work/n1-beam/` — `preregistrement.json`, `predictions_standard.jsonl`, `predictions_beam_l4.jsonl`, `run.log`.
