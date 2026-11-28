#!/bin/bash
# porte-lexique.sh — le lexique V14 consolidé : l'instrument est INTÈGRE et ne RÉGRESSE pas.
#
# POURQUOI CETTE PORTE EXISTE. Le lexique a un artefact, un cache, des mesures — mais rien ne
# garantissait qu'ils restent cohérents : un sha256 oublié, un JSON qui dérive, une métrique qui
# s'effondre, et personne ne le verrait. Cette porte vérifie cinq choses :
#   1. l'artefact (sha256, forme, version) → VALIDE ;
#   2. l'autotest du codec (4/4 : chargement, format, sha256, forme) ;
#   3. le cache 30 k : les sha256 de son meta.json correspondent aux fichiers ;
#   4. les métriques clés au-dessus de leur seuil (centroïde 0,30 ; ridge 0,010 ; p ≤ 0,05 ;
#      transfert 0,15) — une régression est une ROUGE ;
#   5. un artefact corrompu est REFUSÉ (LEX_SHA256).
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE LEXIQUE — L'INSTRUMENT V14 EST INTÈGRE ==="
ART=reports/lexique-v14-30k.meta.json

echo "=== 1. l'artefact ==="
python3 tools/lexique_v14.py --verifier "$ART" | grep -q "^VALIDE" || { echo "  ❌ artefact refusé"; python3 tools/lexique_v14.py --verifier "$ART"; exit 1; }
echo "  ✅ artefact vérifié (sha256, forme, version, Ȳ)"

echo "=== 2. l'autotest du codec ==="
python3 tools/lexique_v14.py --autotest | grep -q "True · format True · sha256 True · forme True" || { echo "  ❌ autotest en échec"; exit 1; }
echo "  ✅ autotest 4/4"

echo "=== 3. le cache 30 k ==="
python3 - <<'PY' || { echo "  ❌ cache non conforme"; exit 1; }
import hashlib, json, pathlib, sys
m = json.load(open('work/lexique-v14/meta.json'))
for f, e in m['sha256'].items():
    got = hashlib.sha256(pathlib.Path('work/lexique-v14', f).read_bytes()).hexdigest()
    if got != e:
        print(f'  sha256 faux : {f}'); sys.exit(1)
print(f"  {m['paires']} paires, {len(m['sha256'])} fichiers empreintés")
PY

echo "=== 4. les métriques (non-régression) ==="
python3 - <<'PY' || { echo "  ❌ une métrique est sous son seuil"; exit 1; }
import json, sys
f = json.load(open('reports/lexique-folds.json'))
cent = f['agregat']['centroide']['corr_moyenne']
ridge = f['agregat']['ridge_l1.0']['mrr_moyen']
p = json.load(open('reports/ridge-permutation-30k.json'))['p']
t = json.load(open('reports/lexique-transfert.json'))['resultat']['sous_titres_sur_verne']['corr']
seuils = [('centroide_corr', cent, 0.30, '>='), ('ridge_mrr', ridge, 0.010, '>='),
          ('permutation_p', p, 0.05, '<='), ('transfert_corr', t, 0.15, '>=')]
mauvais = [k for k, v, s, op in seuils if (v < s if op == '>=' else v > s)]
print('  ' + ' · '.join(f'{k} {v:.4f}' for k, v, s, op in seuils) + (f" · SOUS LE SEUIL : {mauvais}" if mauvais else ''))
sys.exit(1 if mauvais else 0)
PY

echo "=== 5. la corruption est refusée ==="
cp reports/lexique-v14-30k.npz /tmp/lex-corrompu.npz
python3 - <<'PY'
import json, pathlib
m = json.load(open('reports/lexique-v14-30k.meta.json')); m['npz'] = '/tmp/lex-corrompu.npz'
pathlib.Path('/tmp/lex-corrompu.meta.json').write_text(json.dumps(m))
p = pathlib.Path('/tmp/lex-corrompu.npz'); b = bytearray(p.read_bytes()); b[100] ^= 1; p.write_bytes(b)
PY
python3 tools/lexique_v14.py --verifier /tmp/lex-corrompu.meta.json | grep -q "REFUS.*LEX_SHA256" || { echo "  ❌ un artefact corrompu n'est pas refusé"; exit 1; }
echo "  ✅ corruption refusée (LEX_SHA256)"

echo "PORTE TENUE : artefact vérifié, autotest 4/4, cache empreinté, métriques au-dessus des seuils, corruption refusée"
