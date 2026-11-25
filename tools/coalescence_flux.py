#!/usr/bin/env python3
"""Coalescence d'un flux d'événements AVANT SORTIE : regrouper des adresses
voisines et ADDITIONNER leurs valeurs, puis émettre un seul événement.

Le problème
-----------
Un flux DRVF est une suite de listes valuées : `(adresse, valeur)`. Aujourd'hui
chaque canal actif est un événement, même quand son voisin immédiat l'est
aussi. Or le consommateur applique une matrice : `y = W x`. Si l'on remplace
plusieurs événements d'un même voisinage par un seul, portant la SOMME de leurs
valeurs, le flux rétrécit — et la masse totale (`Σ x`) est conservée. Ce n'est
plus exact pour `W x`, parce que la ligne de poids lue change : c'est cette
perte-là qu'il faut mesurer, pas la seule taille.

L'addition se fait en unités PHYSIQUES (`v · échelle`), puis la liste émise est
requantifiée UNE fois sur ses propres niveaux : c'est ce que ferait un
producteur réel, et cela évite la saturation i16 qui, sinon, détruit la masse
(32 767 + 32 767 sature à 32 767).

Les règles comparées (toutes à nombre d'événements comparable)
-------------------------------------------------------------
    base           somme dans l'adresse `w · ⌊i/w⌋` (quantifie l'adresse)
    max            somme dans l'adresse du plus fort |v| du groupe (garde la
                   ligne dominante : l'erreur ne porte que sur les faibles)
    sans-addition  garde le plus fort |v|, jette les autres (contrôle NÉGATIF :
                   même taille, sans l'addition — si l'addition ne sert à rien,
                   cette règle doit faire aussi bien)
    hasard         mêmes groupes, mais tirés au hasard (contrôle NÉGATIF de la
                   LOCALITÉ : mêmes compte et taille, voisinage détruit)

Le zéro est un événement qu'on ne pousse pas : une somme qui s'annule disparaît
du flux. C'est un gain gratuit de l'addition, compté à part.

Usage
-----
    coalescence_flux.py <trace.drvf> --sortie <out.drvf> --regle max --largeur 2
    coalescence_flux.py <trace.drvf> --etude --largeurs 1,2,4,8
    coalescence_flux.py <trace.drvf> --etude --regles base,max,hasard --json out.json
"""
import argparse
import json
import os
import random
import struct
import sys

MAGIE = b"DRVF"
ENTETE = struct.Struct("<4sHII")
LISTE = struct.Struct("<HIIf")
FIN = struct.Struct("<H")
I16_MIN, I16_MAX = -32768, 32767


def lire(chemin):
    """Rend (n_layer, hidden, listes). listes = [(couche, pos, ech, [(i,v)])]."""
    with open(chemin, "rb") as f:
        blob = f.read()
    magie, version, n_layer, hidden = ENTETE.unpack_from(blob, 0)
    if magie != MAGIE:
        raise SystemExit(f"{chemin} : ce n'est pas une trace DRVF")
    if version == 3:
        raise SystemExit("v3 (valeurs i8 + échelles de bloc) : coalescer avant "
                         "décodage n'a pas de sens ; repasser la trace en v2")
    off = ENTETE.size
    listes = []
    while off + FIN.size <= len(blob):
        couche, = FIN.unpack_from(blob, off)
        if couche == 0xFFFF:
            break
        couche, pos, n, ech = LISTE.unpack_from(blob, off)
        off += LISTE.size
        actifs, prev = [], 0
        for _ in range(n):
            if version == 1:
                i, v = struct.unpack_from("<Ih", blob, off)
                off += 6
            else:
                d = blob[off]
                off += 1
                if d == 255:
                    i, = struct.unpack_from("<H", blob, off)
                    off += 2
                else:
                    i = prev + d
                v, = struct.unpack_from("<h", blob, off)
                off += 2
            prev = i
            actifs.append((i, v))
        listes.append((couche, pos, ech, actifs))
    return n_layer, hidden, listes


def ecrire(chemin, n_layer, hidden, listes):
    """Écrit une trace v2 (écart u8, 255 = indice absolu u16, valeur i16)."""
    with open(chemin, "wb") as f:
        f.write(ENTETE.pack(MAGIE, 2, n_layer, hidden))
        for couche, pos, ech, actifs in listes:
            f.write(LISTE.pack(couche, pos, len(actifs), ech))
            prev = 0
            for i, v in actifs:
                ecart = i - prev
                if 0 <= ecart < 255:
                    f.write(struct.pack("<B", ecart))
                else:
                    f.write(b"\xff" + struct.pack("<H", i))
                f.write(struct.pack("<h", max(I16_MIN, min(I16_MAX, int(v)))))
                prev = i
        f.write(FIN.pack(0xFFFF))


def groupes(actifs, regle, w, graine=0):
    """Groupes d'indices : voisins par adresse, ou tirés au hasard."""
    n = len(actifs)
    if w <= 1 or n == 0:
        return [[k] for k in range(n)]
    if regle == "hasard":
        ordre = list(range(n))
        random.Random(graine).shuffle(ordre)
        return [ordre[s:s + w] for s in range(0, n, w)]
    out, debut = [], 0
    while debut < n:
        cle = actifs[debut][0] // w
        fin = debut + 1
        while fin < n and actifs[fin][0] // w == cle:
            fin += 1
        out.append(list(range(debut, fin)))
        debut = fin
    return out


def requantifier(events, niveaux):
    """(adresse, valeur physique) → (adresse, v i16), échelle ; une seule fois."""
    mx = max((abs(x) for _, x in events), default=0.0)
    if mx == 0.0:
        return [], 0.0
    ech = mx / niveaux
    out = []
    for i, x in sorted(events):
        q = int(round(x / ech))
        if q != 0:
            out.append((i, max(I16_MIN, min(I16_MAX, q))))
    return out, ech


def agreger(actifs, ech, regle, w, graine=0):
    """Rend (liste émise, échelle émise, statistiques).

    `w = 1` est l'identité EXACTE (aucune requantification) : le contrôle.
    `sans-addition` retire des événements sans les additionner : aucune
    requantification non plus, sinon le contrôle porterait une erreur qui ne
    vient pas de l'addition.
    """
    if w <= 1:
        return list(actifs), ech, {"annules": 0, "deplaces": 0}
    niveaux = max((abs(v) for _, v in actifs), default=I16_MAX) or I16_MAX
    somme = {}
    annules = deplaces = 0
    for g in groupes(actifs, regle, w, graine):
        paires = [actifs[k] for k in g]
        if regle == "sans-addition":
            i, _ = max(paires, key=lambda p: (abs(p[1]), -p[0]))
            somme[i] = somme.get(i, 0.0) + next(v for j, v in paires if j == i) * ech
            continue
        adr = ((paires[0][0] // w) * w if regle == "base"
               else max(paires, key=lambda p: (abs(p[1]), -p[0]))[0])
        x = sum(v * ech for _, v in paires)
        deplaces += sum(1 for i, _ in paires if i != adr)
        if x == 0.0:
            annules += len(paires)
            continue
        somme[adr] = somme.get(adr, 0.0) + x
    if regle == "sans-addition":
        # Les valeurs sont des originales : rendues telles quelles, même échelle.
        return sorted((i, int(round(x / ech))) for i, x in somme.items()), ech, \
            {"annules": annules, "deplaces": deplaces}
    out, ech2 = requantifier(list(somme.items()), niveaux)
    return out, ech2, {"annules": annules, "deplaces": deplaces}


def dense(actifs, ech):
    """Vecteur dense reconstruit, en unités physiques."""
    d = {}
    for i, v in actifs:
        d[i] = d.get(i, 0.0) + v * ech
    return d


def erreurs(ref, new):
    """Sommes brutes : (L2 diff², L1 diff, L2 réf², L1 réf, L1 neuve, L1 réf).

    La masse SIGNÉE ne veut rien dire ici (les listes se compensent d'une liste
    à l'autre) : c'est la masse L1, `Σ |x|`, qui mesure ce que l'addition
    conserve.
    """
    l2r = l1r = mr = l2n = l1n = mn = 0.0
    for x in ref.values():
        l2r += x * x
        l1r += abs(x)
        mr += abs(x)
    vus = set()
    for i, y in new.items():
        vus.add(i)
        x = ref.get(i, 0.0)
        d = y - x
        l2n += d * d
        l1n += abs(d)
        mn += abs(y)
    for i, x in ref.items():                 # adresses disparues
        if i not in vus:
            l2n += x * x
            l1n += abs(x)
    return l2n, l1n, l2r, l1r, mn, mr


def octets_v2(listes):
    """Taille EXACTE d'une trace v2 : en-tête, listes, écarts, sentinelle."""
    n = ENTETE.size + FIN.size
    for couche, pos, ech, actifs in listes:
        n += LISTE.size
        prev = 0
        for i, v in actifs:
            n += 2
            ecart = i - prev
            n += 1 if 0 <= ecart < 255 else 3
            prev = i
    return n


def etudier(listes, largeurs, regles, graine=0):
    ref = {f"{c}:{p}": dense(a, e) for c, p, e, a in listes}
    n_ev_ref = sum(len(a) for _, _, _, a in listes)
    oct_ref = octets_v2(listes)
    l2r_tot = l1r_tot = mr_tot = 0.0
    for d in ref.values():
        for x in d.values():
            l2r_tot += x * x
            l1r_tot += abs(x)
            mr_tot += abs(x)
    res = []
    for regle in regles:
        for w in largeurs:
            if w == 1 and regle != "base":
                continue
            n_ev = n_zero = n_depl = 0
            l2n = l1n = mn = 0.0
            sorties = []
            for couche, pos, ech, actifs in listes:
                new, ech2, st = agreger(actifs, ech, regle, w, graine)
                n_ev += len(new)
                n_zero += st["annules"]
                n_depl += st["deplaces"]
                e2, e1, r2, r1, mm, rm = erreurs(ref[f"{couche}:{pos}"], dense(new, ech2))
                l2n += e2
                l1n += e1
                mn += mm
                sorties.append((couche, pos, ech2, new))
            res.append({
                "regle": regle, "largeur": w,
                "evenements": n_ev, "evenements_ref": n_ev_ref,
                "evenements_annules": n_zero, "adresses_deplacees": n_depl,
                "octets": octets_v2(sorties), "octets_ref": oct_ref,
                "erreur_l2_rel": ((l2n / l2r_tot) ** 0.5) if l2r_tot else 0.0,
                "erreur_l1_rel": (l1n / l1r_tot) if l1r_tot else 0.0,
                "masse_l1_rel": (mn / mr_tot) if mr_tot else 0.0,
            })
    return res


def autotest():
    """Vérifie les invariants sur une liste SYNTHÉTIQUE (aucun modèle, < 1 s).

    Ce que la porte verrouille : l'identité est exacte, l'addition conserve la
    masse, une somme nulle disparaît, `max` change l'adresse de la queue, et
    `hasard` est déterministe à graine fixe. Les nombres attendus sont écrits
    à la main : si le codec change, ils doivent changer avec lui.
    """
    lst = [(0, 100), (1, 40), (2, -20), (4, 7), (5, -7), (8, 10), (9, 20)]
    ech = 0.01
    # 1. identité (w = 1) : ni valeur, ni échelle, ni octet ne bougent.
    out, ech2, st = agreger(lst, ech, "base", 1)
    assert out == lst and ech2 == ech and st == {"annules": 0, "deplaces": 0}
    # 2. base w=2 : 3 événements, la paire 4/5 s'annule, la masse est conservée.
    out, ech2, st = agreger(lst, ech, "base", 2)
    assert out == [(0, 100), (2, -14), (8, 21)], out
    assert abs(ech2 - 0.014) < 1e-15 and st["annules"] == 2, (ech2, st)
    assert octets_v2([(0, 0, ech2, out)]) == 39
    # 3. max w=2 : mêmes valeurs, mais la queue est placée sur le plus fort (9).
    out_max, _, _ = agreger(lst, ech, "max", 2)
    assert out_max == [(0, 100), (2, -14), (9, 21)], out_max
    # 4. sans-addition : aucune somme, quatre événements, les valeurs d'origine.
    out_na, ech_na, _ = agreger(lst, ech, "sans-addition", 2)
    assert len(out_na) == 4 and ech_na == ech, (out_na, ech_na)
    assert out_na == [(0, 100), (2, -20), (4, 7), (9, 20)], out_na
    # 5. hasard : déterministe à graine fixe, et pas égal à `max` en général.
    a, _, _ = agreger(lst, ech, "hasard", 2, 7)
    b, _, _ = agreger(lst, ech, "hasard", 2, 7)
    assert a == b, (a, b)
    # 6. aller-retour d'écriture : identité bit-à-bit.
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        x, y = td + "/a.drvf", td + "/b.drvf"
        ecrire(x, 1, 16, [(0, 0, ech, lst)])
        _, _, lus = lire(x)
        ecrire(y, 1, 16, lus)
        assert open(x, "rb").read() == open(y, "rb").read()
    print("✅ coalescence d'adresses : identité, somme, annulation, max, hasard, octets")
    return 0


def main():
    if "--autotest" in sys.argv:
        return autotest()
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("trace")
    ap.add_argument("--sortie")
    ap.add_argument("--regle", default="max",
                    choices=["base", "max", "sans-addition", "hasard"])
    ap.add_argument("--largeur", type=int, default=2)
    ap.add_argument("--graine", type=int, default=0)
    ap.add_argument("--etude", action="store_true")
    ap.add_argument("--largeurs", default="1,2,4,8")
    ap.add_argument("--regles", default="base,max,sans-addition,hasard")
    ap.add_argument("--json")
    a = ap.parse_args()

    n_layer, hidden, listes = lire(a.trace)
    if a.etude:
        largeurs = [int(x) for x in a.largeurs.split(",") if x]
        regles = [r.strip() for r in a.regles.split(",") if r.strip()]
        res = etudier(listes, largeurs, regles, a.graine)
        taille_ref = os.path.getsize(a.trace)
        print(f"{a.trace} : {len(listes)} listes · {n_layer} couches · {hidden} cachés "
              f"· {taille_ref} octets · {sum(len(x[3]) for x in listes)} événements")
        print(f"{'règle':<14} {'w':>2} {'évén.':>10} {'évén./réf':>9} {'octets':>10} "
              f"{'oct./réf':>8} {'annulés':>8} {'déplacés':>9} {'L2 rel':>9} "
              f"{'L1 rel':>9} {'masse':>10}")
        for r in res:
            print(f"{r['regle']:<14} {r['largeur']:>2} {r['evenements']:>10} "
                  f"{r['evenements']/r['evenements_ref']:>9.4f} {r['octets']:>10} "
                  f"{r['octets']/r['octets_ref']:>8.4f} "
                  f"{r['evenements_annules']:>8} {r['adresses_deplacees']:>9} "
                  f"{r['erreur_l2_rel']:>9.4f} {r['erreur_l1_rel']:>9.4f} "
                  f"{r['masse_l1_rel']:>10.6f}")
        if a.json:
            with open(a.json, "w") as f:
                json.dump({"trace": a.trace, "octets_ref": taille_ref,
                           "octets_v2_calcule": octets_v2(listes),
                           "n_listes": len(listes), "resultats": res}, f, indent=1)
        return 0
    if not a.sortie:
        raise SystemExit("--sortie est requis hors --etude")
    out = []
    for couche, pos, ech, actifs in listes:
        new, ech2, _ = agreger(actifs, ech, a.regle, a.largeur, a.graine)
        out.append((couche, pos, ech2, new))
    ecrire(a.sortie, n_layer, hidden, out)
    print(f"{a.trace} → {a.sortie} : {len(listes)} listes · règle {a.regle} · "
          f"largeur {a.largeur} · {os.path.getsize(a.sortie)} octets")
    return 0


if __name__ == "__main__":
    sys.exit(main())
