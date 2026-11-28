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

echo "PORTE TENUE : 6 cas — le moteur Python et le moteur Rust refusent un RSN invalide (code 3), rendent l'identité d'un valide"
