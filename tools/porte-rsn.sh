#!/bin/bash
# porte-rsn.sh — N6.6c : le MOTEUR refuse un RSN invalide, avant de calculer.
#
# POURQUOI CETTE PORTE EXISTE. Le format RSN refuse (12/12) et le bloc preuve est exact, mais
# tant que le MOTEUR ne refuse pas, le format est un outil, pas une porte. Cette porte exige :
#   1. un document RSN VALIDE : le moteur tourne et rend l'identité dans sa sortie ;
#   2. un document au hash FAUX : refus nommé RSN_HASH, code 3, rien n'est calculé ;
#   3. un fichier ABSENT : refus RSN_LISIBLE, code 3 ;
#   4. un fichier ILLISIBLE (pas du JSON) : refus RSN_LISIBLE, code 3 ;
#   5. le codec RUST (`--rsn-doc`) : le valide passe (code 0) et le hash faux est refusé
#      (code 3, RSN_HASH) — la parité des deux codecs à la porte.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE RSN — LE MOTEUR REFUSE UN SENS INVALIDE ==="
T=$(mktemp -d "${TMPDIR:-/tmp}/porte-rsn-XXXXXX")
trap 'rm -rf "$T"' EXIT
python3 - "$T" <<'PY'
import json, sys
d = json.load(open('reports/format-rsn.json'))['documents']['1']
json.dump(d, open(sys.argv[1] + '/valide.json', 'w'), ensure_ascii=False)
bad = json.loads(json.dumps(d)); bad['sha256'] = '0' * 64; bad['identites']['hash'] = '0' * 64
json.dump(bad, open(sys.argv[1] + '/faux.json', 'w'), ensure_ascii=False)
PY
MOTEUR="python3 tools/drvm_infere.py --drvm work/n2ac/mix1024-60k.drvm --prompt La --n 1 --json"

echo "=== 1. document valide ==="
$MOTEUR --rsn "$T/valide.json" > "$T/ok.json" 2> "$T/ok.err" || { echo "  ❌ le valide est refusé"; cat "$T/ok.err"; exit 1; }
grep -q '"valide": true' "$T/ok.json" || { echo "  ❌ le valide n'est pas accepté"; exit 1; }
echo "  ✅ valide : le moteur tourne et rend l'identité"

echo "=== 2. hash faux ==="
$MOTEUR --rsn "$T/faux.json" > /dev/null 2> "$T/ko.err"; code=$?
[ "$code" -eq 3 ] || { echo "  ❌ code $code au lieu de 3"; cat "$T/ko.err"; exit 1; }
grep -q "REFUS RSN : RSN_HASH" "$T/ko.err" || { echo "  ❌ refus non nommé"; cat "$T/ko.err"; exit 1; }
echo "  ✅ refus RSN_HASH (code 3), rien n'est calculé"

echo "=== 3. fichier absent ==="
$MOTEUR --rsn "$T/absent.json" > /dev/null 2> "$T/ko2.err"; code=$?
[ "$code" -eq 3 ] && grep -q "RSN_LISIBLE" "$T/ko2.err" || { echo "  ❌ absent non refusé (code $code)"; exit 1; }
echo "  ✅ refus RSN_LISIBLE (code 3)"

echo "=== 4. fichier illisible ==="
echo 'pas du json' > "$T/illisible.json"
$MOTEUR --rsn "$T/illisible.json" > /dev/null 2> "$T/ko3.err"; code=$?
[ "$code" -eq 3 ] && grep -q "RSN_LISIBLE" "$T/ko3.err" || { echo "  ❌ illisible non refusé (code $code)"; exit 1; }
echo "  ✅ refus RSN_LISIBLE (code 3)"

echo "=== 5. le codec Rust (parité avec Python) ==="
RUST_BIN="drave-core/target/release/drave"
if [ -x "$RUST_BIN" ]; then
  "$RUST_BIN" --rsn-doc "$T/valide.json" > /dev/null 2>&1 || { echo "  ❌ le codec Rust refuse un document valide"; exit 1; }
  "$RUST_BIN" --rsn-doc "$T/faux.json" > /dev/null 2> "$T/rust.err"; code=$?
  [ "$code" -eq 3 ] && grep -q "RSN_HASH" "$T/rust.err" || { echo "  ❌ le codec Rust n'a pas refusé (code $code)"; cat "$T/rust.err"; exit 1; }
  echo "  ✅ Rust : valide (code 0) et hash faux (code 3, RSN_HASH)"
else
  echo "  ⚠️ binaire Rust absent : le cas Rust est sauté (construire drave-core)"
fi

echo "=== 6. le moteur Rust : --rsn refuse AVANT le chargement ==="
if [ -x "$RUST_BIN" ]; then
  "$RUST_BIN" /nonexistent.gguf --rsn "$T/faux.json" > /dev/null 2> "$T/rust2.err"; code=$?
  [ "$code" -eq 3 ] && grep -q "RSN_HASH" "$T/rust2.err" || { echo "  ❌ le moteur Rust n'a pas refusé avant le chargement (code $code)"; cat "$T/rust2.err"; exit 1; }
  "$RUST_BIN" /nonexistent.gguf --rsn "$T/valide.json" > /dev/null 2> "$T/rust3.err" || true
  grep -q "RSN VALIDE" "$T/rust3.err" || { echo "  ❌ le moteur Rust n'a pas validé le document"; exit 1; }
  echo "  ✅ Rust : refus RSN_HASH (code 3) avant tout chargement, et RSN VALIDE pour le valide"
fi

echo "=== 7. le moteur EXÉCUTE les blocs identite et flou (N6.6f) ==="
python3 - "$T" <<'PY' || exit 2
import json, sys
T = sys.argv[1]
arts = {}
for l in open('data/udhr/articles.jsonl', encoding='utf-8'):
    d = json.loads(l)
    if d.get('iso3') == 'eng' and isinstance(d.get('art'), int) and 1 <= d['art'] <= 3:
        arts[d['art']] = d['texte']
open(T + '/art1.txt', 'w', encoding='utf-8').write(arts[1])
from tools.rsn_atomes import melange_mots
open(T + '/art1-melange.txt', 'w', encoding='utf-8').write(melange_mots(arts[1], 0))
PY
engine() { python3 tools/drvm_infere.py "$@"; }
engine --rsn-fichier "$T/art1.txt" --rsn-blocs identite,flou --json > "$T/exec1.json" 2> "$T/exec1.err" \
  || { echo "  ❌ le moteur ne compose pas"; cat "$T/exec1.err"; exit 1; }
engine --rsn-fichier "$T/art1.txt" --rsn-blocs identite,flou --json > "$T/exec2.json" 2> "$T/exec2.err" \
  || { echo "  ❌ le moteur ne compose pas (2e exécution)"; cat "$T/exec2.err"; exit 1; }
python3 - "$T" <<'PY' || exit 1
import json, sys
T = sys.argv[1]
a = json.load(open(T + '/exec1.json')); b = json.load(open(T + '/exec2.json'))
doc = a['document']
if sorted(doc) != sorted(['format', 'version', 'corps', 'annotation', 'identites', 'sha256']) or doc['format'] != 'RSN':
    sys.exit('  ❌ document non conforme au format RSN')
if a['rsn']['valide'] is not True or a['trace']['hash'] != doc['sha256'] or doc['identites']['hash'] != doc['sha256']:
    sys.exit('  ❌ identité non tracée ou non valide')
if a['document'] != b['document'] or a['trace'] != b['trace']:
    sys.exit('  ❌ non déterministe (document ou trace)')
if [x['kind'] for x in a['blocs']] != ['identite', 'flou']:
    sys.exit('  ❌ blocs exécutés différents')
ref = json.load(open('reports/format-rsn.json'))['documents']['1']
if ref['corps'] != doc['corps'] or ref['identites'] != doc['identites'] or ref['sha256'] != doc['sha256']:
    sys.exit('  ❌ corps ou identités différents du codec (format-rsn.json)')
print('  ✅ identite et flou exécutés : document valide, déterministe, identique au codec (N6.1a)')
PY
engine --rsn-fichier "$T/art1-melange.txt" --rsn-blocs identite,flou --json > "$T/melange.json" 2> "$T/melange.err" \
  || { echo "  ❌ échec sur le mélange"; cat "$T/melange.err"; exit 1; }
python3 - "$T" <<'PY' || exit 1
import json, sys
T = sys.argv[1]
a = json.load(open(T + '/exec1.json'))['document']; m = json.load(open(T + '/melange.json'))['document']
if m['identites']['produit'] != a['identites']['produit'] or m['sha256'] == a['sha256']:
    sys.exit('  ❌ le mélange ne sépare pas le sac et l\'ordre')
if m['annotation']['degres'] != a['annotation']['degres']:
    sys.exit('  ❌ le mélange change les degrés')
print('  ✅ mélange : même produit, hash différent, mêmes degrés')
PY

echo "=== 8. les refus des blocs (N6.6f) ==="
for cas in "identite,inconnu:RSN_BLOC" "identite:RSN_BLOC"; do
  blocs=${cas%%:*}; attendu=${cas##*:}
  engine --rsn-fichier "$T/art1.txt" --rsn-blocs "$blocs" --json > /dev/null 2> "$T/bloc.err"; code=$?
  [ "$code" -eq 3 ] && grep -q "REFUS RSN : $attendu" "$T/bloc.err" \
    || { echo "  ❌ blocs=$blocs : code $code au lieu de 3 ($attendu)"; cat "$T/bloc.err"; exit 1; }
done
python3 - "$T" <<'PY'
import json, sys
T = sys.argv[1]; d = json.load(open(T + '/exec1.json'))['document']
d['sha256'] = '0' * 64; d['identites']['hash'] = '0' * 64
json.dump(d, open(T + '/corrompu.json', 'w'), ensure_ascii=False)
PY
engine --rsn "$T/corrompu.json" > /dev/null 2> "$T/cor.err"; code=$?
[ "$code" -eq 3 ] && grep -q "RSN_HASH" "$T/cor.err" \
  || { echo "  ❌ document corrompu non refusé (code $code)"; cat "$T/cor.err"; exit 1; }
echo "  ✅ kind inconnu (RSN_BLOC) et bloc manquant (RSN_BLOC) refusés (code 3) ; document corrompu refusé (RSN_HASH)"

echo "PORTE TENUE : 8 cas — le moteur refuse un RSN invalide (code 3), exécute les blocs identite/flou sur un texte et trace l'identité"
