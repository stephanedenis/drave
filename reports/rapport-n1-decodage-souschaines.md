# N1 neural — décodage contraint par les sous-chaînes exactes de l'entrée : négatif nommé
**Ligne N** · **Chiffre** : le greedy standard retrouve **9/61 exact** (14,75 %), parse 61/61, **F1 0,4308** ; la contrainte par sous-chaînes exactes de l'entrée normalisée tombe à **8/61 exact** (13,11 %), parse 61/61, **F1 0,3718** (rôle libre) ; rôle connu = identique (61/61 sorties), variante brute sensible à la casse = **0/61 exact**, F1 0,1981.
**Mesure** : comparaison greedy sans réentraînement sur le même checkpoint `work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt` (sha256 `6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252`) et les 61 phrases de `work/n1-neural/test_reel_64.jsonl`, `max_octets=320`, GPU 1 ; le baseline standard reproduit exactement 9/61 et F1 0,4308.
**Dispositif** : `tools/n1_decodage_souschaines.py` — trie des suffixes du texte normalisé (`NFC` + `str.lower()`, ponctuation et espaces conservés), développé en octets pour le décodage avec frontières de caractères Unicode ; grammaire RSN1 complète ; `forme` et `cible` doivent être des sous-chaînes exactes non vides de l'entrée, le rôle reste libre (variante vocabulaire connu) ; réutilise par import `tools/n1_neural_decode.py` et `tools/n1_decodage_roles.py` sans les modifier.
**Contrôle négatif** : sorties avec `forme` absente (`le chien`), `cible` absente (`mange`), champ non contigu (`le chat dort`) ou concaténé (`chatdort`) refusées par le masque ; casse hors convention, milieu de caractère UTF-8, champs vides et 8 chaînes malformées refusés ; 0 violation du masque sur les 61 sorties contraintes ; JSON strict sans `NaN`/`Infinity`.
**Ce qui pourrait le rendre faux** : une seule convention de normalisation (NFC + minuscules ; 344/344 champs d'or sont des sous-chaînes, 268/344 en brut) ; le trie autorise les sous-chaînes à l'intérieur des mots ; l'évaluation normalise ensuite via `lire_compact` ; un seul checkpoint, 61 phrases, greedy déterministe sans beam ; la variante brute s'effondre donc le choix de casse pèse fort.
**Limites** : un checkpoint, 61 phrases brutes, sans beam/reranking/réentraînement, pas de variante ponctuation retirée ni corpus normalisé 22 rôles, pas de jugement sémantique hors F1 des triplets.
**Test** : `python3 tools/tests/test_n1_decodage_souschaines.py` → OK (trie, masque, refus hors entrée, multi-octets, rôles, JSON strict).
**JSON** : `reports/n1-decodage-souschaines.json` (schéma `drave.n1-decodage-souschaines`, strict) ; sorties : `work/n1-souschaines/predictions_{standard,souschaines,souschaines_roles,souschaines_brut}.jsonl`.
**Suite** : ne pas retenir ce masque par défaut ; explorer beam contraint, reclassement par score ou perte structurée / corpus normalisé.

## Dispositif

- **Convention nommée** : `NFC + minuscules Unicode (str.lower()), ponctuation et espaces conservés, sous-chaînes exactes non vides aux frontières de caractères Unicode`. Variante `souschaines_brut` : texte brut sensible à la casse. Les séparateurs RSN1 (`=`, `;`, `>`, `|`, contrôles) restent interdits dans les champs même s'ils figurent dans l'entrée.
- **Automate** : trie des suffixes (donc de toutes les sous-chaînes) du texte normalisé ; à un nœud, chaque arête est un caractère Unicode ; le décodage octet par octet suit le nœud aux frontières et l'ensemble des continuations candidates au milieu d'un caractère multi-octets ; `>` (fin de `forme`) et `;`/`\n` (fin de `cible`) ne sont autorisés qu'aux frontières et sur un champ non vide.
- **Modes** : `standard` (greedy standard), `souschaines` (rôle libre), `souschaines_roles` (rôle restreint à `ROLES_N1_CONNUS`, 25 rôles), `souschaines_brut` (texte brut). Aucun réentraînement, aucun beam.
- **Réutilisation par import** : `generer_standard`, `_charger`, `_prompt`, `PREFIXE`, `CTRL` de `tools/n1_neural_decode.py` ; `greedy_masque`, `_evaluer_sortie`, `ROLES_N1_CONNUS`, `dumps_strict`, `charger_json_strict`, `sha256_fichier` de `tools/n1_decodage_roles.py`. Aucun fichier existant modifié.

## Résultats (61 phrases réelles, même checkpoint)

| mode | exact | parse | F1 faits | durée | violations masque | sorties champ hors entrée |
|---|---:|---:|---:|---:|---:|---:|
| greedy standard | **9/61 · 14,75 %** | 61/61 · 100 % | **0,4308** | 39,6 s | — | 2 (4 champs) |
| sous-chaînes (rôle libre) | 8/61 · 13,11 % | 61/61 · 100 % | 0,3718 | 35,7 s | 0 | 0 |
| sous-chaînes + rôles connus | 8/61 · 13,11 % | 61/61 · 100 % | 0,3718 | 35,7 s | 0 | 0 |
| sous-chaînes texte brut | 0/61 · 0,00 % | 61/61 · 100 % | 0,1981 | 35,1 s | 0 | 0 |

- Le baseline standard **reproduit exactement** le chiffre publié (9/61 exact, F1 0,4308, parse 61/61).
- La contrainte change 39/61 sorties par rapport au standard : elle **perd 4 exact** (`reel-02`, `reel-16`, `reel-27`, `reel-32`) et **en gagne 3** (`reel-03`, `reel-22`, `reel-57`), soit 8/61. `souschaines` et `souschaines_roles` produisent 61/61 sorties identiques.
- Le standard émet 2 sorties avec des champs absents de l'entrée (`reel-15` : répétition de `où je vis est grande` ; `reel-62` : `qui brown fox jumps over the lazy dog`), soit 4 champs ; la contrainte les élimine toutes (0/61, `respecte_souschaines` vrai pour 61/61 dans les trois modes contraints).
- La variante brute s'effondre à 0/61 (F1 0,1981, 58/61 sorties différentes du standard) : la casse du texte source et des champs d'or est décisive ; la convention normalisée est donc la seule testée favorablement.
- Sur le corpus d'or, **344/344** champs `forme`/`cible` sont des sous-chaînes exactes de l'entrée normalisée (contre **268/344**, 77,9 %, en brut) : la contrainte n'exclut aucune cible d'or, mais dévie le greedy.

## Contrôles négatifs et tests

- `controles_negatifs()` : `tout_ok = true`. Champs absents/non contigus/concaténés refusés par `valide` **et** par le parcours du masque ; séparateur interdit sur champ vide et au milieu d'un caractère UTF-8 (`caf\xc3>` refusé, candidats `é/è` partageant `0xC3` gérés) ; rôle hors vocabulaire refusé en variante rôles ; 8 chaînes malformées refusées ; JSON strict refuse `NaN`, `Infinity`, `-Infinity`.
- `python3 tools/tests/test_n1_decodage_souschaines.py` → `décodage sous-chaînes : trie, masque, refus hors entrée, multi-octets, rôles, JSON strict OK` (code de sortie 0, sans torch).
- `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines` → `controles_tout_ok: true`, lignes de résultats ci-dessus ; JSON relu par `charger_json_strict` sans erreur.

## Verdict

⚠️ **Négatif nommé** : restreindre `forme` et `cible` à des sous-chaînes exactes de l'entrée normalisée, sans réentraînement, ne gagne pas sur ce checkpoint et ces 61 phrases (8/61 exact, F1 0,3718) par rapport au greedy standard (9/61 exact, F1 0,4308) ; la variante rôle libre/connu est neutre, la variante brute est catastrophique (0/61). La contrainte supprime bien les champs hallucinés (2 sorties standard → 0), mais sans convertir ce gain de fidélité à l'entrée en gain d'exact ou de F1. Ne pas retenir ce masque par défaut.
