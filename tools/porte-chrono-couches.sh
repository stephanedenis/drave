#!/bin/bash
# porte-chrono-couches.sh — A6.2 : le chronomètre par couche mesure le corps de CHAQUE couche.
#
# POURQUOI CETTE PORTE EXISTE. La fiche A6.2 (reports/rapport-flux-a6.2.md § 7) nommait le
# manque : « aucun chronomètre par couche — la couche 0 ne se distingue pas de la 23 ». Le
# moteur a maintenant `--chrono-couches` ; cette porte verrouille ce qui rend le chiffre
# lisible, et pas seulement présent :
#
#   1. le drapeau ne change PAS la perplexité : même calcul, même PPL au chiffre près ;
#   2. il y a une ligne par couche, et la somme des couches est une PARTIE de la passe
#      (jamais plus : le total est le corps de la couche, sans l'embedding ni la tête) ;
#   3. sur le chemin par lots, les quatre postes sont additifs à 5 % du total — sans quoi
#      une colonne « attention » qui contient les projections ferait croire à une somme ;
#   4. sans le drapeau, aucune table n'est imprimée : un diagnostic qui parle tout le temps
#      n'est plus un diagnostic.
#
# Ce qu'elle ne vérifie pas : la reproductibilité du profil (elle dépend du cache et des
# fils, et c'est un résultat de la fiche, pas une invariante de la porte) ; ni le 30B
# (18,5 Go, hors budget d'une porte).
set -u
cd "$(dirname "$0")/.."
D=${D:-./drave-core/target/release/drave}
M=${MODELE:-models/Qwen2.5-0.5B-Q8_0.gguf}
[ -s "$M" ] || { echo "  ❌ modèle absent : $M"; exit 2; }
[ -s data/wiki_mix/propre/val.txt ] || { echo "  ❌ corpus absent : data/wiki_mix/propre/val.txt"; exit 2; }
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
python3 - "$T" <<'PY'
import pathlib, sys
b = pathlib.Path('data/wiki_mix/propre/val.txt').read_bytes()[:8000]
pathlib.Path(sys.argv[1], 'texte.txt').write_text(b.decode('utf-8', errors='ignore')[:3000])
PY
run () { $D "$M" --ppl-texte "$T/texte.txt" --limit 32 --ctx 64 --threads 8 "$@" 2>&1; }

echo "=== 1. le drapeau ne change pas la perplexité ==="
run > "$T/sans.log" || { echo "  ❌ la passe sans drapeau a échoué"; tail -3 "$T/sans.log"; exit 1; }
run --chrono-couches > "$T/avec.log" || { echo "  ❌ la passe avec drapeau a échoué"; tail -3 "$T/avec.log"; exit 1; }
ppl_sans=$(grep -o "perplexité [0-9.]* sur" "$T/sans.log" | head -1)
ppl_avec=$(grep -o "perplexité [0-9.]* sur" "$T/avec.log" | head -1)
if [ -z "$ppl_sans" ] || [ "$ppl_sans" != "$ppl_avec" ]; then
    echo "  ❌ PPL différente : sans='$ppl_sans' avec='$ppl_avec'"
    exit 1
fi
echo "  $ppl_avec · identique avec et sans le drapeau"

echo "=== 2. une ligne par couche, une somme qui reste sous la passe ==="
grep -q "chronomètre par couche" "$T/avec.log" || {
    echo "  ❌ le drapeau n'imprime pas la table"; exit 1; }
python3 - "$T/avec.log" <<'PY' || exit 1
import re, sys
t = open(sys.argv[1], encoding='utf-8').read()
m = re.search(r'chronomètre par couche.*?\n(.*?)\n  somme des couches : ([0-9.]+) s pour ([0-9.]+) jetons', t, re.S)
if not m:
    print("  ❌ table illisible (pas de ligne « somme des couches »)"); sys.exit(1)
rows = re.findall(r'^\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*$', m.group(1), re.M)
if len(rows) != 24:
    print(f"  ❌ {len(rows)} couche(s) au lieu de 24"); sys.exit(1)
vals = [[float(x) for x in r[1:]] for r in rows]
if any(v[4] <= 0.0 for v in vals):
    print("  ❌ un total de couche ≤ 0"); sys.exit(1)
tot = [v[4] for v in vals]
if max(tot) / min(tot) < 1.02:
    print("  ❌ tous les totaux identiques : la mesure ne distingue aucune couche"); sys.exit(1)
njet = float(m.group(3))
pm = re.search(r'temps de la passe : ([0-9.]+) s', t)
if not pm:
    print("  ❌ temps de la passe absent"); sys.exit(1)
passe = float(pm.group(1)) * 1e3 / njet
part = sum(tot) / passe
if not (0.5 <= part <= 1.0):
    print(f"  ❌ part des couches {part:.1%} hors [50 %, 100 %]"); sys.exit(1)
print(f"  {len(rows)} couches · somme {sum(tot):.2f} ms/jeton · passe {passe:.2f} ms/jeton ({part:.1%})")
PY

echo "=== 3. les quatre postes du chemin par lots sont additifs ==="
run --lot 32 > "$T/lot-sans.log" || { echo "  ❌ la passe lot sans drapeau a échoué"; exit 1; }
run --lot 32 --chrono-couches > "$T/lot-avec.log" || { echo "  ❌ la passe lot avec drapeau a échoué"; exit 1; }
python3 - "$T/lot-avec.log" <<'PY' || exit 1
import re, sys
t = open(sys.argv[1], encoding='utf-8').read()
m = re.search(r'chronomètre par couche.*?\n(.*?)\n  somme des couches', t, re.S)
if not m:
    print("  ❌ table du lot illisible"); sys.exit(1)
rows = re.findall(r'^\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*$', m.group(1), re.M)
vals = [[float(x) for x in r[1:]] for r in rows]
if len(vals) != 24:
    print(f"  ❌ {len(vals)} couche(s) au lieu de 24"); sys.exit(1)
post = sum(v[0] + v[1] + v[2] + v[3] for v in vals)
tot = sum(v[4] for v in vals)
ecart = post / tot - 1.0
if abs(ecart) > 0.05:
    print(f"  ❌ postes non additifs : {post:.2f} contre {tot:.2f} ms/jeton ({ecart:+.1%})"); sys.exit(1)
print(f"  postes {post:.2f} vs total {tot:.2f} ms/jeton (écart {ecart:+.1%}) · additifs")
PY

echo "=== 4. sans le drapeau, aucune table ==="
if grep -q "chronomètre par couche" "$T/sans.log"; then
    echo "  ❌ une table est imprimée sans le drapeau"; exit 1
fi
echo "  aucune table sans le drapeau"

echo "✅ porte-chrono-couches : 24 couches, PPL intacte, somme sous la passe, postes additifs au lot"
