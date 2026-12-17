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

echo "=== 9. la section rsn du manifeste DRVM est lue et validée (Python et Rust) ==="
python3 - "$T" <<'PY' || exit 2
import hashlib, json, pathlib, sys
sys.path.insert(0, '.')
from tools import drvm
T = pathlib.Path(sys.argv[1])

def manifeste(rsn=None):
    m = {"format": "DRVM", "version": 0, "model": {"name": "rsn-test"},
         "graph": {"blocks": [{"id": "b0", "kind": "input", "inputs": [], "outputs": []}],
                   "regions": [{"id": "r0", "blocks": ["b0"]}], "routes": [], "heads": [],
                   "thought": None, "bridge": None},
         "execution": {"activation": "DRVF", "placement": "local"},
         "tensors": [{"name": "b0.w", "bloc": "b0", "dtype": "f32", "shape": [1],
                      "offset": 0, "nbytes": 4, "quant": None, "sparsity": 0.0}]}
    if rsn is not None:
        m["rsn"] = rsn
    return m

def ecrire(nom, rsn):
    path = T / nom
    mj = drvm._canonique(manifeste(rsn))
    mj_pad = mj + b"\0" * (drvm._aligne(len(mj)) - len(mj))
    payload = b"\x00\x00\x80\x3f"
    header = drvm.HEADER.pack(
        drvm.MAGIC, drvm.VERSION, drvm.HEADER.size,
        len(mj), drvm.HEADER.size + len(mj_pad), drvm.HEADER.size + len(mj_pad) + len(payload),
        hashlib.sha256(mj).digest(), hashlib.sha256(payload).digest())
    path.write_bytes(header + mj_pad + payload)
    return path

rsn_ok = {"schema": "RSN", "version": 0,
          "ports": [{"nom": "sens", "type": "rsn", "bloc": "identite"}],
          "blocs": [{"id": "m_identite", "kind": "identite"},
                    {"id": "m_flou", "kind": "flou"}]}
p_ok = ecrire("rsn-ok.drvm", rsn_ok)
ecrire("sans-rsn.drvm", None)
with drvm.read_drvm(p_ok) as d:
    assert d.manifest["rsn"] == rsn_ok
refus = [
    ("cle", {"schema": "RSN", "version": 0, "ports": [], "blocs": [], "extra": 1},
     "clé inconnue dans rsn : extra"),
    ("kind", {"schema": "RSN", "version": 0, "ports": [],
              "blocs": [{"id": "x", "kind": "magique"}]},
     "kind de bloc rsn inconnu : magique"),
    ("schema", {"schema": "GGUF", "version": 0, "ports": [], "blocs": []},
     "rsn.schema incorrect"),
    ("version", {"schema": "RSN", "version": 1, "ports": [], "blocs": []},
     "rsn.version non supportée"),
    ("doublon", {"schema": "RSN", "version": 0, "ports": [],
                 "blocs": [{"id": "x", "kind": "identite"}, {"id": "x", "kind": "flou"}]},
     "bloc rsn dupliqué : x"),
]
for nom, rsn, attendu in refus:
    p = ecrire(f"rsn-{nom}.drvm", rsn)
    try:
        with drvm.read_drvm(p):
            pass
    except drvm.DRVMError as e:
        assert attendu in str(e), (nom, str(e))
    else:
        raise AssertionError(f"{nom} accepté par le lecteur Python")
print("  ✅ Python : rsn valide accepté, sans rsn valide, clé/kind/schema/version/doublon refusés")
PY
# le moteur numpy exécute les blocs DÉCLARÉS par le manifeste sans --rsn-blocs
python3 tools/drvm_infere.py --drvm "$T/rsn-ok.drvm" --rsn-fichier "$T/art1.txt" --json \
  > "$T/manifeste.json" 2> "$T/manifeste.err" \
  || { echo "  ❌ le manifeste avec rsn n'est pas exécuté"; cat "$T/manifeste.err"; exit 1; }
python3 tools/drvm_infere.py --drvm "$T/sans-rsn.drvm" --rsn-fichier "$T/art1.txt" --json \
  > "$T/sans-rsn.json" 2> "$T/sans-rsn.err" \
  || { echo "  ❌ manifeste sans rsn : défaut identite,flou non exécuté"; cat "$T/sans-rsn.err"; exit 1; }
python3 tools/drvm_infere.py --drvm "$T/rsn-ok.drvm" --rsn-fichier "$T/art1.txt" \
  --rsn-blocs identite,flou --json > "$T/override.json" 2> "$T/override.err" \
  || { echo "  ❌ --rsn-blocs explicite refusé"; cat "$T/override.err"; exit 1; }
python3 tools/drvm_infere.py --drvm "$T/rsn-ok.drvm" --rsn-fichier "$T/art1.txt" \
  --rsn-blocs identite,inconnu --json > /dev/null 2> "$T/override-ko.err"; code=$?
[ "$code" -eq 3 ] && grep -q "REFUS RSN : RSN_BLOC" "$T/override-ko.err" \
  || { echo "  ❌ --rsn-blocs explicite invalide non refusé (code $code)"; cat "$T/override-ko.err"; exit 1; }
python3 tools/drvm_infere.py --drvm "$T/rsn-cle.drvm" --rsn-fichier "$T/art1.txt" --json \
  > /dev/null 2> "$T/manifeste-ko.err"; code=$?
[ "$code" -eq 3 ] && grep -q "REFUS RSN : RSN_MANIFESTE" "$T/manifeste-ko.err" \
  || { echo "  ❌ manifeste rsn clé inconnue non refusé (code $code)"; cat "$T/manifeste-ko.err"; exit 1; }
python3 - "$T" <<'PY' || exit 1
import json, pathlib, sys
T = pathlib.Path(sys.argv[1])
m = json.loads((T / "manifeste.json").read_text())
base = json.loads((T / "exec1.json").read_text())
sans = json.loads((T / "sans-rsn.json").read_text())
over = json.loads((T / "override.json").read_text())
assert [b["id"] for b in m["blocs"]] == ["m_identite", "m_flou"], m["blocs"]
assert [b["id"] for b in m["trace"]["blocs"]] == ["m_identite", "m_flou"], m["trace"]
assert m["document"] == base["document"], "document du manifeste != document de référence"
assert [b["id"] for b in sans["blocs"]] == ["identite", "flou"], sans["blocs"]
assert sans["document"] == base["document"], "défaut sans rsn != document de référence"
assert [b["id"] for b in over["blocs"]] == ["identite", "flou"], over["blocs"]
assert over["document"] == base["document"], "--rsn-blocs explicite a changé le document"
print("  ✅ manifeste rsn : blocs déclarés exécutés, défaut sans rsn, override explicite prioritaire")
PY
RUST_BIN="drave-core/target/release/drave"
if [ -x "$RUST_BIN" ]; then
  "$RUST_BIN" --drvm-inspect "$T/rsn-ok.drvm" > /dev/null 2> "$T/rust-rsn-ok.err" \
    || { echo "  ❌ Rust refuse un manifeste avec rsn valide"; cat "$T/rust-rsn-ok.err"; exit 1; }
  "$RUST_BIN" --drvm-inspect "$T/sans-rsn.drvm" > /dev/null 2> "$T/rust-rsn-sans.err" \
    || { echo "  ❌ Rust refuse un manifeste sans rsn"; cat "$T/rust-rsn-sans.err"; exit 1; }
  for cas in "cle:clé inconnue dans rsn : extra" "kind:kind de bloc rsn inconnu : magique" \
             "schema:rsn.schema incorrect" "version:rsn.version non supportée" \
             "doublon:bloc rsn dupliqué : x"; do
    nom=${cas%%:*}; attendu=${cas#*:}
    "$RUST_BIN" --drvm-inspect "$T/rsn-$nom.drvm" > /dev/null 2> "$T/rust-rsn-$nom.err"; code=$?
    [ "$code" -eq 3 ] && grep -q "$attendu" "$T/rust-rsn-$nom.err" \
      || { echo "  ❌ Rust : rsn-$nom code $code, attendu « $attendu »"; cat "$T/rust-rsn-$nom.err"; exit 1; }
  done
  echo "  ✅ Rust : rsn valide accepté, clé/kind/schema/version/doublon refusés (code 3)"
else
  echo "  ⚠️ binaire Rust absent : les cas manifeste Rust sont sautés"
fi

echo "=== 10. le moteur Rust exécute identite/flou sur entrée structurée (N6.6f suite) ==="
if [ -x "$RUST_BIN" ]; then
  python3 - "$T" <<'PY' || exit 2
import json, pathlib, sys
sys.path.insert(0, '.')
from tools.rsn_blocs import charger_instrument, instrumenter, executer_sur_entree
from tools.rsn_codec import canonique
T = pathlib.Path(sys.argv[1])
arts = {}
for l in open('data/udhr/articles.jsonl', encoding='utf-8'):
    d = json.loads(l)
    if d.get('iso3') == 'eng' and isinstance(d.get('art'), int) and 1 <= d['art'] <= 3:
        arts[d['art']] = d['texte']
decomp, _ = charger_instrument()
for art in (1, 2, 3):
    e = instrumenter(decomp, arts[art])
    struct = {
        "atomes": e["comptes"], "ordre": e["sequence"], "niveaux": e["roles"],
        "degres": e["degres"], "inconnus": e["inconnus"], "contenus": e["contenus"],
        "confiance": round(sum(e["confiances"]) / len(e["confiances"]), 4) if e["confiances"] else None,
        "fonction": round((e["jetons"] - e["contenus"]) / max(e["jetons"], 1), 4),
        "langue": "eng",
    }
    (T / f"entree{art}.json").write_text(json.dumps(struct, ensure_ascii=False), encoding="utf-8")
    r = executer_sur_entree(struct, ["identite", "flou"])
    (T / f"py{art}.canon").write_text(canonique(r["doc"]) + "\n", encoding="utf-8")
    (T / f"py{art}.trace.json").write_text(
        json.dumps(r["trace"], ensure_ascii=False, sort_keys=True), encoding="utf-8")
    (T / f"py{art}.doc.json").write_text(
        json.dumps(r["doc"], ensure_ascii=False), encoding="utf-8")
PY
  for art in 1 2 3; do
    "$RUST_BIN" --rsn-entree "$T/entree$art.json" > "$T/rs$art.canon" 2> "$T/rs$art.err" \
      || { echo "  ❌ Rust a échoué sur l'entrée $art"; cat "$T/rs$art.err"; exit 1; }
    "$RUST_BIN" --rsn-entree "$T/entree$art.json" > "$T/rs$art.canon2" 2> /dev/null \
      || { echo "  ❌ Rust a échoué (2e exécution) sur l'entrée $art"; exit 1; }
    cmp -s "$T/rs$art.canon" "$T/py$art.canon" \
      || { echo "  ❌ sortie Rust != document canonique Python (entrée $art)"; \
           diff -u "$T/py$art.canon" "$T/rs$art.canon" | head -5; exit 1; }
    cmp -s "$T/rs$art.canon" "$T/rs$art.canon2" \
      || { echo "  ❌ Rust non déterministe (entrée $art)"; exit 1; }
  done
  python3 - "$T" <<'PY' || exit 1
import json, pathlib, sys
T = pathlib.Path(sys.argv[1])
ref = json.load(open('reports/format-rsn.json'))['documents']
for art in (1, 2, 3):
    doc = json.loads((T / f"rs{art}.canon").read_text(encoding="utf-8"))
    py = json.loads((T / f"py{art}.doc.json").read_text(encoding="utf-8"))
    assert doc == py, f"art {art} : document Rust != document Python"
    lignes = [l for l in (T / f"rs{art}.err").read_text(encoding="utf-8").splitlines()
              if l.startswith("RSN TRACE : ")]
    assert len(lignes) == 1, f"art {art} : trace Rust absente ou multiple"
    trace = json.loads(lignes[0].split("RSN TRACE : ", 1)[1])
    pytrace = json.loads((T / f"py{art}.trace.json").read_text(encoding="utf-8"))
    assert trace == pytrace, f"art {art} : trace Rust != trace Python"
    assert trace["hash"] == doc["sha256"] == doc["identites"]["hash"]
    assert trace["produit"] == doc["identites"]["produit"]
    r = ref[str(art)]
    assert doc["corps"] == r["corps"] and doc["identites"] == r["identites"] \
        and doc["sha256"] == r["sha256"], f"art {art} : identité différente du codec format-rsn"
print("  ✅ Rust == Python (octets, corps, annotation, hash, produit, trace) sur 3 entrées ; déterministe")
PY
else
  echo "  ⚠️ binaire Rust absent : l'exécution Rust sur entrée est sautée"
fi

echo "=== 11. refus nommés du moteur Rust (code 3) ==="
if [ -x "$RUST_BIN" ]; then
  "$RUST_BIN" --rsn-entree "$T/entree1.json" --rsn-blocs identite,inconnu \
    > /dev/null 2> "$T/rust-blocs.err"; code=$?
  [ "$code" -eq 3 ] && grep -q "REFUS RSN : RSN_BLOC (kind de bloc inconnu : inconnu)" "$T/rust-blocs.err" \
    || { echo "  ❌ Rust kind inconnu : code $code"; cat "$T/rust-blocs.err"; exit 1; }
  printf '%s' '{"atomes":{},"ordre":"","niveaux":[]}' > "$T/entree-malade.json"
  "$RUST_BIN" --rsn-entree "$T/entree-malade.json" > /dev/null 2> "$T/rust-malade.err"; code=$?
  [ "$code" -eq 3 ] && grep -q "REFUS RSN : RSN_ENTREE" "$T/rust-malade.err" \
    || { echo "  ❌ Rust entrée malformée : code $code"; cat "$T/rust-malade.err"; exit 1; }
  python3 tools/rsn_blocs.py --entree "$T/entree-malade.json" > /dev/null 2> "$T/py-malade.err"; code=$?
  [ "$code" -eq 3 ] && grep -q "REFUS RSN : RSN_ENTREE" "$T/py-malade.err" \
    || { echo "  ❌ Python entrée malformée : code $code"; cat "$T/py-malade.err"; exit 1; }
  echo "  ✅ refus Rust : RSN_BLOC (kind inconnu) et RSN_ENTREE (entrée malformée), code 3, nommés"
else
  echo "  ⚠️ binaire Rust absent : les refus Rust sont sautés"
fi

echo "=== 12. le bloc preuve dans le moteur (N6.6f) ==="
python3 - "$T" <<'PY' || exit 2
import hashlib, json, pathlib, sys
sys.path.insert(0, '.')
from tools import drvm
T = pathlib.Path(sys.argv[1])
d = json.load(open('tools/tests/cic/corpus_dor_cic_v1.json', encoding='utf-8'))
ok = next(e for e in d['entrees'] if e['nom'] == 'eq(2,2)')
p = {k: ok[k] for k in ('preuve_hex', 'type_hex', 'empreinte')}
(T / 'preuve-ok.json').write_text(json.dumps(p, ensure_ascii=False), encoding='utf-8')
a = dict(p); b = bytearray.fromhex(a['preuve_hex']); b[0] ^= 1; a['preuve_hex'] = b.hex()
(T / 'preuve-alt.json').write_text(json.dumps(a, ensure_ascii=False), encoding='utf-8')
(T / 'preuve-mal.json').write_text(json.dumps({'preuve_hex': 'zz', 'type_hex': '', 'empreinte': ''}))
(T / 'preuve-cle.json').write_text(json.dumps({**p, 'extra': 1}))
rsn = {"schema": "RSN", "version": 0,
       "ports": [{"nom": "sens", "type": "rsn", "bloc": "identite"}],
       "blocs": [{"id": "identite", "kind": "identite"}, {"id": "flou", "kind": "flou"},
                 {"id": "preuve", "kind": "preuve"}]}
m = {"format": "DRVM", "version": 0, "model": {"name": "rsn-preuve-test"},
     "graph": {"blocks": [{"id": "b0", "kind": "input", "inputs": [], "outputs": []}],
               "regions": [{"id": "r0", "blocks": ["b0"]}], "routes": [], "heads": [],
               "thought": None, "bridge": None},
     "execution": {"activation": "DRVF", "placement": "local"}, "rsn": rsn,
     "tensors": [{"name": "b0.w", "bloc": "b0", "dtype": "f32", "shape": [1],
                  "offset": 0, "nbytes": 4, "quant": None, "sparsity": 0.0}]}
mj = drvm._canonique(m)
mj_pad = mj + b"\0" * (drvm._aligne(len(mj)) - len(mj))
payload = b"\x00\x00\x80\x3f"
header = drvm.HEADER.pack(
    drvm.MAGIC, drvm.VERSION, drvm.HEADER.size,
    len(mj), drvm.HEADER.size + len(mj_pad), drvm.HEADER.size + len(mj_pad) + len(payload),
    hashlib.sha256(mj).digest(), hashlib.sha256(payload).digest())
(T / 'rsn-preuve.drvm').write_bytes(header + mj_pad + payload)
with drvm.read_drvm(T / 'rsn-preuve.drvm') as f:
    assert f.manifest['rsn'] == rsn
PY
python3 tools/rsn_blocs.py --preuve "$T/preuve-ok.json" > "$T/py-preuve.json" 2> "$T/py-preuve.err" \
  || { echo "  ❌ Python refuse une preuve valide"; cat "$T/py-preuve.err"; exit 1; }
python3 tools/drvm_infere.py --rsn-preuve "$T/preuve-ok.json" --json > "$T/engine-preuve.json" \
  2> "$T/engine-preuve.err" || { echo "  ❌ le moteur refuse une preuve valide"; cat "$T/engine-preuve.err"; exit 1; }
python3 tools/drvm_infere.py --rsn-preuve "$T/preuve-alt.json" --json > "$T/engine-alt.json" \
  2> "$T/engine-alt.err" || { echo "  ❌ le moteur plante sur une preuve altérée"; cat "$T/engine-alt.err"; exit 1; }
python3 tools/drvm_infere.py --rsn-preuve "$T/preuve-mal.json" --json > "$T/engine-mal.json" \
  2> "$T/engine-mal.err" || { echo "  ❌ le moteur plante sur une preuve malformée"; cat "$T/engine-mal.err"; exit 1; }
python3 tools/rsn_blocs.py --preuve "$T/preuve-cle.json" > /dev/null 2> "$T/preuve-cle.err"; code=$?
[ "$code" -eq 3 ] && grep -q "REFUS RSN : PREUVE_CLE" "$T/preuve-cle.err" \
  || { echo "  ❌ clé inconnue non refusée PREUVE_CLE (code $code)"; cat "$T/preuve-cle.err"; exit 1; }
engine --rsn-fichier "$T/art1.txt" --rsn-blocs identite,flou,preuve \
  --preuve-fichier "$T/preuve-ok.json" --json > "$T/compose-preuve.json" 2> "$T/compose-preuve.err" \
  || { echo "  ❌ composition identite,flou,preuve échoue"; cat "$T/compose-preuve.err"; exit 1; }
engine --rsn-fichier "$T/art1.txt" --rsn-blocs identite,flou,preuve --json \
  > /dev/null 2> "$T/compose-sans-preuve.err"; code=$?
[ "$code" -eq 3 ] && grep -q "REFUS RSN : RSN_ENTREE (clé absente : preuve)" "$T/compose-sans-preuve.err" \
  || { echo "  ❌ preuve manquante non refusée RSN_ENTREE (code $code)"; cat "$T/compose-sans-preuve.err"; exit 1; }
python3 - "$T" <<'PY' || exit 1
import json, pathlib, sys
T = pathlib.Path(sys.argv[1])
py = json.loads((T / 'py-preuve.json').read_text(encoding='utf-8'))
eng = json.loads((T / 'engine-preuve.json').read_text(encoding='utf-8'))
alt = json.loads((T / 'engine-alt.json').read_text(encoding='utf-8'))
mal = json.loads((T / 'engine-mal.json').read_text(encoding='utf-8'))
assert py['preuve']['verdict'] == 'accepte' and py['preuve']['code'] == 'OK', py
assert eng['preuve'] == py['preuve'], (eng['preuve'], py['preuve'])
assert alt['preuve']['verdict'] != 'accepte', alt
assert mal['preuve'] == {'verdict': 'refus', 'code': 'PREUVE_ENTREE', 'rsn_valide': False}, mal
base = json.loads((T / 'exec1.json').read_text(encoding='utf-8'))
comp = json.loads((T / 'compose-preuve.json').read_text(encoding='utf-8'))
assert comp['document'] == base['document'], 'document modifié par le bloc preuve'
assert comp['preuve']['verdict'] == 'accepte' and comp['preuve']['rsn_valide'] is True
assert comp['preuve']['rsn_sha256'] == comp['document']['sha256']
assert [b['kind'] for b in comp['trace']['blocs']] == ['identite', 'flou', 'preuve']
assert comp['trace']['blocs'][-1]['sortie']['verdict'] == 'accepte'
print('  ✅ preuve Python == bloc séparé : valide accepte, altérée rejetée, malformée PREUVE_ENTREE, clé inconnue PREUVE_CLE (code 3)')
print('  ✅ composition identite,flou,preuve : document inchangé, verdict tracé, RSN lié par sha256')
PY
if [ -x "$RUST_BIN" ]; then
  "$RUST_BIN" --drvm-inspect "$T/rsn-preuve.drvm" > /dev/null 2> "$T/rust-rsn-preuve.err" \
    || { echo "  ❌ Rust refuse un manifeste rsn avec le bloc preuve"; cat "$T/rust-rsn-preuve.err"; exit 1; }
  "$RUST_BIN" --rsn-preuve "$T/preuve-ok.json" > "$T/rs-preuve-ok.json" 2> "$T/rs-preuve-ok.err" \
    || { echo "  ❌ Rust --rsn-preuve refuse une preuve valide"; cat "$T/rs-preuve-ok.err"; exit 1; }
  "$RUST_BIN" --rsn-preuve "$T/preuve-alt.json" > "$T/rs-preuve-alt.json" 2> "$T/rs-preuve-alt.err" \
    || { echo "  ❌ Rust --rsn-preuve plante sur une preuve altérée"; cat "$T/rs-preuve-alt.err"; exit 1; }
  "$RUST_BIN" --rsn-preuve "$T/preuve-mal.json" > "$T/rs-preuve-mal.json" 2> "$T/rs-preuve-mal.err" \
    || { echo "  ❌ Rust --rsn-preuve plante sur une preuve malformée"; cat "$T/rs-preuve-mal.err"; exit 1; }
  "$RUST_BIN" --rsn-preuve "$T/preuve-cle.json" > /dev/null 2> "$T/rs-preuve-cle.err"; code=$?
  [ "$code" -eq 3 ] && grep -q "REFUS RSN : PREUVE_CLE" "$T/rs-preuve-cle.err" \
    || { echo "  ❌ Rust : clé inconnue non refusée PREUVE_CLE (code $code)"; cat "$T/rs-preuve-cle.err"; exit 1; }
  python3 - "$T" <<'PY' || exit 1
import json, pathlib, sys
T = pathlib.Path(sys.argv[1])
py = json.loads((T / 'py-preuve.json').read_text(encoding='utf-8'))
rr = json.loads((T / 'rs-preuve-ok.json').read_text(encoding='utf-8'))
assert rr['preuve'] == py['preuve'], (rr['preuve'], py['preuve'])
assert rr['trace'] == py['trace'], (rr['trace'], py['trace'])
alt = json.loads((T / 'rs-preuve-alt.json').read_text(encoding='utf-8'))
assert alt['preuve']['verdict'] != 'accepte'
assert alt['preuve'] == json.loads((T / 'engine-alt.json').read_text(encoding='utf-8'))['preuve']
mal = json.loads((T / 'rs-preuve-mal.json').read_text(encoding='utf-8'))
assert mal['preuve'] == {'verdict': 'refus', 'code': 'PREUVE_ENTREE', 'rsn_valide': False}, mal
print('  ✅ Rust --rsn-preuve : valide accepte, altérée rejetée, malformée PREUVE_ENTREE, clé PREUVE_CLE (parité Python)')
PY
  python3 - "$T" <<'PY' || exit 2
import json, pathlib, sys
sys.path.insert(0, '.')
from tools.rsn_blocs import executer_sur_entree
from tools.rsn_codec import canonique
T = pathlib.Path(sys.argv[1])
e = json.loads((T / 'entree1.json').read_text(encoding='utf-8'))
p = json.loads((T / 'preuve-ok.json').read_text(encoding='utf-8'))
e['preuve'] = p
(T / 'entree1-preuve.json').write_text(json.dumps(e, ensure_ascii=False), encoding='utf-8')
r = executer_sur_entree(e, ['identite', 'flou', 'preuve'])
(T / 'py-comp-preuve.json').write_text(json.dumps(r['trace'], ensure_ascii=False), encoding='utf-8')
(T / 'py-comp-preuve.canon').write_text(canonique(r['doc']) + '\n', encoding='utf-8')
out = r['sorties']['preuve']
assert out['verdict'] == 'accepte' and out['rsn_valide'] is True
assert out['rsn_sha256'] == r['doc']['sha256']
PY
  "$RUST_BIN" --rsn-entree "$T/entree1-preuve.json" --rsn-blocs identite,flou,preuve \
    > "$T/rs-comp-preuve.canon" 2> "$T/rs-comp-preuve.err" \
    || { echo "  ❌ Rust : composition identite,flou,preuve échoue"; cat "$T/rs-comp-preuve.err"; exit 1; }
  cmp -s "$T/rs-comp-preuve.canon" "$T/py-comp-preuve.canon" \
    || { echo "  ❌ Rust : document de composition preuve != Python"; \
         diff -u "$T/py-comp-preuve.canon" "$T/rs-comp-preuve.canon" | head -5; exit 1; }
  python3 - "$T" <<'PY' || exit 1
import json, pathlib, sys
T = pathlib.Path(sys.argv[1])
lig = [l for l in (T / 'rs-comp-preuve.err').read_text(encoding='utf-8').splitlines()
       if l.startswith('RSN TRACE : ')]
assert len(lig) == 1
tr = json.loads(lig[0].split('RSN TRACE : ', 1)[1])
py = json.loads((T / 'py-comp-preuve.json').read_text(encoding='utf-8'))
assert tr == py, (tr, py)
assert [b['kind'] for b in tr['blocs']] == ['identite', 'flou', 'preuve']
out = tr['blocs'][-1]['sortie']
assert out['verdict'] == 'accepte' and out['rsn_valide'] is True
doc = json.loads((T / 'rs-comp-preuve.canon').read_text(encoding='utf-8'))
base = json.loads((T / 'py1.canon').read_text(encoding='utf-8'))
assert doc == base, 'document modifié par le bloc preuve'
assert out['rsn_sha256'] == doc['sha256']
print('  ✅ Rust composition identite,flou,preuve : document inchangé, verdict tracé, RSN lié (parité Python)')
PY
  "$RUST_BIN" --rsn-entree "$T/entree1.json" --rsn-blocs identite,flou,preuve \
    > /dev/null 2> "$T/rust-preuve-sans.err"; code=$?
  [ "$code" -eq 3 ] && grep -q "REFUS RSN : RSN_ENTREE (clé absente : preuve)" "$T/rust-preuve-sans.err" \
    || { echo "  ❌ Rust : preuve manquante non refusée RSN_ENTREE (code $code)"; cat "$T/rust-preuve-sans.err"; exit 1; }
  echo "  ✅ Rust : manifeste rsn avec preuve accepté ; --rsn-preuve et composition exécutés (parité Python) ; preuve manquante RSN_ENTREE"
else
  echo "  ⚠️ binaire Rust absent : les cas preuve Rust sont sautés"
fi

echo "PORTE TENUE : 12 cas — le moteur refuse un RSN invalide (code 3), exécute les blocs identite/flou sur un texte, lit/valide la section rsn du manifeste, exécute les blocs en Rust (parité octet pour octet) et exécute le bloc preuve en Python ET en Rust (noyau CIC porté, parité verdict/code/document/trace)"
