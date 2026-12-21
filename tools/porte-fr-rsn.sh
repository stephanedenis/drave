#!/bin/bash
# porte-fr-rsn.sh — F3 : le modèle fr-RSN (fr + pack en) tient son contrat CPU.
#
# Ce que la porte verrouille :
#   1. tests unitaires fr-RSN (17 tests, flou, structure/style, RSN, modes, codec, pack en) ;
#   2. CLI `--analyser` sur l'UDHR française : RSN valide, déterministe (2 exécutions) ;
#   3. CLI `--realiser --mode complet` : texte identique à l'UDHR française ;
#   4. CLI `--analyser-en` + `--realiser` sur l'UDHR anglaise : RSN valide, texte exact ;
#   5. mode sémantique sans formes lexicales : table construite par CLI, sortie non vide,
#      `semantique_nu` fonctionne, la sortie n'est pas le texte source ;
#   6. codec compact : encodage/décodage exact, corruption refusée nommément ;
#   7. refus nommé CLI : document RSN corrompu -> code 3, `FR_RSN_DOC` ;
#   8. document vide : RSN valide, inconnu = 1 ; import sans torch (CPU seul).
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE FR-RSN — LE MODÈLE TIENT SON CONTRAT CPU (FR + PACK EN) ==="
T=$(mktemp -d "${TMPDIR:-/tmp}/porte-fr-rsn-XXXXXX")
trap 'rm -rf "$T"' EXIT

echo "=== 1. tests unitaires ==="
python3 tools/tests/test_fr_rsn.py -q > "$T/tests.log" 2>&1 || { echo "  ❌ tests fr-RSN en échec"; tail -20 "$T/tests.log"; exit 1; }
grep -q "^OK" "$T/tests.log" || { echo "  ❌ tests fr-RSN sans OK"; tail -20 "$T/tests.log"; exit 1; }
nb_tests=$(grep -oE "Ran [0-9]+ tests" "$T/tests.log" | grep -oE "[0-9]+" | tail -1)
echo "  ✅ tests fr-RSN : ${nb_tests:-?} verts"

echo "=== 2-3. CLI français (analyse déterministe + réalisation exacte) ==="
python3 tools/fr_rsn.py --analyser data/udhr/_fra.txt --sortie "$T/fr1.rsn.json" || { echo "  ❌ analyse FR"; exit 1; }
python3 tools/fr_rsn.py --analyser data/udhr/_fra.txt --sortie "$T/fr2.rsn.json" || { echo "  ❌ analyse FR 2"; exit 1; }
cmp -s "$T/fr1.rsn.json" "$T/fr2.rsn.json" || { echo "  ❌ analyse FR non déterministe"; exit 1; }
python3 tools/fr_rsn.py --realiser "$T/fr1.rsn.json" --mode complet --sortie "$T/fr.txt" || { echo "  ❌ réalisation FR"; exit 1; }
cmp -s data/udhr/_fra.txt "$T/fr.txt" || { echo "  ❌ réalisation FR non exacte"; exit 1; }
python3 - "$T/fr1.rsn.json" <<'PY' || exit 1
import json, sys
sys.path.insert(0, '.')
from tools import rsn_codec
d = json.load(open(sys.argv[1], encoding='utf-8'))
refus = rsn_codec.verifier(d)
if refus:
    sys.exit('  ❌ RSN FR invalide : ' + ','.join(refus))
if d['annotation']['langue'] != 'fra' or d['annotation']['modele'] != 'fr-rsn/1':
    sys.exit('  ❌ en-tête annotation FR inattendu')
if d['annotation']['inconnu'] + d['annotation']['couverture'] != 1.0:
    sys.exit('  ❌ couverture + inconnu != 1')
print('  ✅ FR : RSN valide, déterministe, réalisation exacte')
PY

echo "=== 4. pack anglais (UDHR EN) ==="
python3 tools/fr_rsn.py --analyser-en data/udhr/_eng.txt --sortie "$T/en.rsn.json" || { echo "  ❌ analyse EN"; exit 1; }
python3 tools/fr_rsn.py --realiser "$T/en.rsn.json" --mode complet --sortie "$T/en.txt" || { echo "  ❌ réalisation EN"; exit 1; }
cmp -s data/udhr/_eng.txt "$T/en.txt" || { echo "  ❌ réalisation EN non exacte"; exit 1; }
python3 - "$T/en.rsn.json" <<'PY' || exit 1
import json, sys
sys.path.insert(0, '.')
from tools import rsn_codec
d = json.load(open(sys.argv[1], encoding='utf-8'))
if rsn_codec.verifier(d):
    sys.exit('  ❌ RSN EN invalide')
if d['annotation']['langue'] != 'eng':
    sys.exit('  ❌ langue EN attendue')
print('  ✅ EN : RSN valide, réalisation exacte')
PY

echo "=== 5. mode sémantique (sans formes de contenu) ==="
python3 tools/fr_rsn.py --construire-table data/udhr/_fra.txt --sortie "$T/table.json" || { echo "  ❌ table FR"; exit 1; }
python3 tools/fr_rsn.py --realiser "$T/fr1.rsn.json" --mode semantique --table "$T/table.json" --sortie "$T/sem.txt" || { echo "  ❌ réalisation sémantique"; exit 1; }
python3 tools/fr_rsn.py --realiser "$T/fr1.rsn.json" --mode semantique_nu --table "$T/table.json" --sortie "$T/sem_nu.txt" || { echo "  ❌ réalisation sémantique_nu"; exit 1; }
[ -s "$T/sem.txt" ] && [ -s "$T/sem_nu.txt" ] || { echo "  ❌ sortie sémantique vide"; exit 1; }
if cmp -s data/udhr/_fra.txt "$T/sem.txt"; then echo "  ❌ le mode sémantique recopie la source"; exit 1; fi
echo "  ✅ sémantique et sémantique_nu fonctionnent sans formes de contenu"

echo "=== 6. codec compact FRRSNC1 ==="
python3 tools/fr_rsn.py --compacter "$T/fr1.rsn.json" --sortie "$T/fr.frrsn" || { echo "  ❌ encodage compact"; exit 1; }
python3 tools/fr_rsn.py --decompacter "$T/fr.frrsn" --sortie "$T/fr_dec.json" || { echo "  ❌ décodage compact"; exit 1; }
cmp -s "$T/fr1.rsn.json" "$T/fr_dec.json" || { echo "  ❌ décodage compact non identique"; exit 1; }
python3 - "$T/fr.frrsn" <<'PY' || exit 1
import sys
sys.path.insert(0, '.')
from tools import fr_rsn
blob = open(sys.argv[1], 'rb').read()
for nom, modif, attendu in (
    ('magie', lambda b: b'X' + b[1:], 'FR_RSN_COMPACT_MAGIC'),
    ('version', lambda b: b[:7] + bytes([99]) + b[8:], 'FR_RSN_COMPACT_VERSION'),
    ('empreinte', lambda b: b[:fr_rsn.ENTETE_COMPACT - 1] + bytes([b[fr_rsn.ENTETE_COMPACT - 1] ^ 1]) + b[fr_rsn.ENTETE_COMPACT:], 'FR_RSN_COMPACT_SHA256'),
):
    try:
        fr_rsn.decoder_compact(modif(blob))
        sys.exit(f'  ❌ corruption {nom} acceptée')
    except fr_rsn.RefusFrRSN as e:
        if e.code != attendu:
            sys.exit(f'  ❌ corruption {nom} : {e.code} au lieu de {attendu}')
print('  ✅ codec compact : décodage exact, corruptions refusées nommément')
PY

echo "=== 7. refus nommé CLI (document corrompu) ==="
python3 - "$T/fr1.rsn.json" "$T/corrompu.json" <<'PY'
import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
d['sha256'] = '0' * 64; d['identites']['hash'] = '0' * 64
json.dump(d, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False)
PY
python3 tools/fr_rsn.py --realiser "$T/corrompu.json" --mode complet > /dev/null 2> "$T/cor.err"; code=$?
[ "$code" -eq 3 ] && grep -q "FR_RSN_DOC" "$T/cor.err" || { echo "  ❌ refus attendu code 3 FR_RSN_DOC (code $code)"; cat "$T/cor.err"; exit 1; }
echo "  ✅ document RSN corrompu refusé (code 3, FR_RSN_DOC)"

echo "=== 8. vide et CPU seul ==="
python3 - <<'PY' || exit 1
import sys
sys.path.insert(0, '.')
from tools import fr_rsn, rsn_codec
d = fr_rsn.analyser_fr("")
if rsn_codec.verifier(d) or d['annotation']['inconnu'] != 1.0:
    sys.exit('  ❌ document vide non conforme')
if 'torch' in sys.modules:
    sys.exit('  ❌ torch importé par fr_rsn')
print('  ✅ document vide conforme, aucun torch importé (CPU seul)')
PY

echo "PORTE TENUE : fr-RSN fr+en, RSN valide, réalisation exacte, sémantique, codec compact, refus nommés (${nb_tests} tests)"
