#!/usr/bin/env python3
"""dhatu_v14.py — le pont entre les 7 dhātu (Panini-FS) et les 14 atomes V14 (Panini).

POURQUOI. Drave sait signer un texte en atomes V14 (le décomposeur de Panini) et, séparément,
compter les 7 opérateurs informationnels de Panini-FS (COMM, ITER, TRANS, DECIDE, LOCATE, GROUP,
SEQ) sur des listes de mots. Les deux vocabulaires prétendent décrire la même matière —
l'information d'un texte — sans qu'aucun pont n'ait été mesuré. Ce script mesure le pont :
chaque atome V14 est affecté A PRIORI à un dhātu (une table déclarée, 14 → 7), puis on vérifie
mot par mot si le dhātu prédit par l'atome est bien celui que le mot déclenche dans les listes.

LE DISPOSITIF. Pour chaque mot de contenu du texte :
  - le décomposeur donne son atome dominant et sa confiance (source « lexicon » seulement —
    un atome deviné par le repli morphologique n'est pas une certitude) ;
  - les listes de dhātu donnent l'ensemble des dhātu que ce mot déclenche ;
  - le mot est un SUCCÈS si le dhātu prédit par la table appartient à cet ensemble.
La statistique est le taux de succès sur tous les mots observables. Le hasard est simulé par
permutation de la table (les 14 symboles sont réaffectés aux 7 dhātu en conservant les tailles
de groupes, 10 000 tirages, graine fixée). p = (1 + #{nul ≥ observé}) / (1 + tirages).

LES DEUX CONTRÔLES NÉGATIFS.
  1. La table permutée : si le pont n'existe pas, une affectation au hasard fait aussi bien.
  2. L'atome mélangé : on garde les dhātu de chaque mot et on remplace son atome par un atome
     tiré au hasard selon la fréquence du texte — la liaison mot ↔ atome est rompue, les marges
     sont conservées. Si le taux ne s'effondre pas, c'est la fréquence, pas la sémantique.

CE QUI N'EST PAS MESURÉ. Le décomposeur est anglais (7 542 mots) : le pont n'est mesuré que sur
des textes anglais. Un texte français donnerait des atomes de repli (source ≠ « lexicon »), qui
sont écartés — la couverture s'effondre et le test ne dit rien. La mesure est lexicale : elle
valide une projection de surface, pas une structure profonde ; elle ne dit rien de l'ordre des
mots (le taux est un sac de mots). Enfin, un p non significatif ne réfute pas le pont : il dit
que ce texte, ces listes et cette table ne le montrent pas.

USAGE.
  python3 tools/dhatu_v14.py --autotest
  python3 tools/dhatu_v14.py --texte chemin.txt [--n-perm 10000] [--json]
  python3 tools/dhatu_v14.py --campagne [--json]
"""

import argparse
import contextlib
import io
import json
import pathlib
import random
import sys
import unicodedata

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.rsn_atomes import ATOMES, PREMIER, charger_decomposeur  # noqa: E402

DHATUS = ["COMM", "ITER", "TRANS", "DECIDE", "LOCATE", "GROUP", "SEQ"]

# La table du pont, déclarée A PRIORI (jamais ajustée sur les données). Chaque atome reçoit le
# dhātu dont la définition de Panini-FS est la plus proche ; les groupes sont inégaux (1 à 4)
# parce que le vocabulaire V14 est plus fin que les 7 opérateurs.
MAPPING = {
    "∃": "LOCATE",   # ÊTRE — existence, substrat : l'ancrage
    "∆": "DECIDE",   # DIFFÉRENCE — gradient : ce qui départage (seuil, critère)
    "∼": "GROUP",    # RAPPORT — relation, appartenance
    "↗": "COMM",     # ORIENTATION — direction du flux : le canal
    "⊙": "COMM",     # SUJET — agent, source de l'énoncé
    "⧖": "SEQ",      # TEMPS — durée, séquence
    "◇": "DECIDE",   # MODALITÉ — possible / nécessaire : la branche
    "№": "ITER",     # NOMBRE — quantité, accumulation
    "⊕": "LOCATE",   # ESPACE — localisation, repère
    "⊗": "TRANS",    # OPÉRATION — action, transformation
    "λ": "DECIDE",   # FONCTION — finalité, usage : le critère du choix
    "⊞": "GROUP",    # STRUCTURE — organisation, agencement
    "≍": "GROUP",    # SYMÉTRIE — équilibre, appartenance
    "≡": "GROUP",    # ÉQUATION — équivalence, classe
}

# Les listes de dhātu, déclarées : un mot déclenche un dhātu s'il appartient à sa liste. Les
# listes se recouvrent (un mot peut déclencher deux dhātu) — c'est voulu : une projection, pas
# une partition. L'anglais d'abord ; le français est fourni pour la lecture, non testé ici.
LEXIQUE = {
    "COMM": set("""say said says tell tells told speak speaks spoke spoken word words language
        message signal source target channel reader author write writes wrote written book text
        sentence phrase meaning mean means express expression hear hears heard listen read reads
        reader talk talks talked speech name names called term terms pronounce pronunciation
        sound sounds letter letters alphabet vocabulary dictionary example examples translation
        translate""".split()),
    "ITER": set("""repeat repeats repeated again each every all more many much several often
        always usually sometimes frequency loop iterate accumulation total sum number count
        counts counted times twice once both few less least most another other others same""".split()),
    "TRANS": set("""become becomes became change changes changed transform transforms transformed
        make makes made make turn turns turned produce produces produced create creates created
        build builds built form forms formed convert converts converted process processes
        processed operation operations act acts acted action actions work works worked""".split()),
    "DECIDE": set("""if then else choose chooses chose chosen choice decide decides decided
        decision must should may might can could would will condition conditions rule rules
        criterion criteria threshold whether or either neither possible impossible necessary
        need needs needed require requires required""".split()),
    "LOCATE": set("""where here there in at on place places position positions locate located
        location context between above under below left right near far inside outside before
        after front back top bottom middle around through across along""".split()),
    "GROUP": set("""group groups set sets class classes kind kinds type types category part parts
        whole member members belong belongs include includes included contain contains contained
        collection structure structures system systems family families list lists order""".split()),
    "SEQ": set("""first second third then next after before finally order sequence begin begins
        began end ends ended start starts started follow follows followed precede precedes
        step steps stage stages time times when while during until since""".split()),
}

FRANCAIS = {
    "COMM": set("""dire dit disons mot mots langue langage message sens signifie écrire écrit
        livre texte phrase auteur lecteur communiquer communication parole nom appelle""".split()),
    "ITER": set("""chaque tout tous toute plusieurs souvent toujours répéter fois nombre compte
        total somme encore autre autres même""".split()),
    "TRANS": set("""devenir devient changer transformer faire fait produire créer construire
        former convertir traduire opération action agir travail fonctionner""".split()),
    "DECIDE": set("""si choisir choix décider décision doit devrait peut possible nécessaire
        condition règle critère seuil ou soit besoin falloir""".split()),
    "LOCATE": set("""où ici là dans sur sous place position situer contexte entre dessus dessous
        gauche droite près loin dedans dehors avant après travers""".split()),
    "GROUP": set("""groupe ensemble classe sorte type catégorie partie tout membre appartenir
        inclure contenir collection structure système famille liste ordre""".split()),
    "SEQ": set("""d'abord puis ensuite après avant enfin ordre séquence début fin commencer suivre
        étape temps quand pendant jusqu'ici depuis""".split()),
}


def normaliser(token: str) -> str:
    """Minuscule, sans ponctuation ni accents de bord — la clé des listes."""
    t = token.lower().strip()
    t = "".join(c for c in t if not unicodedata.category(c).startswith("P"))
    return t


def dhatau_du_mot(mot: str) -> set:
    s = set()
    for d in DHATUS:
        if mot in LEXIQUE[d] or mot in FRANCAIS[d]:
            s.add(d)
    return s


def mots_observables(decomp, texte: str) -> list:
    """[(mot normalisé, atome dominant)] pour les mots de contenu couverts par le lexique."""
    r = decomp.decompose(texte)
    out = []
    for i, tok in enumerate(r.tokens):
        l1 = r.l1_morphology[i] if i < len(r.l1_morphology) else {}
        l3 = r.l3_v14[i] if i < len(r.l3_v14) else {}
        if l1.get("is_function"):
            continue
        if l3.get("source") != "lexicon":
            continue                      # un atome deviné n'est pas une certitude
        v14 = l3.get("v14") or {}
        if not v14:
            continue
        dominant = max(v14, key=lambda s: v14[s])
        if dominant not in MAPPING:
            continue
        mot = normaliser(str(l1.get("lemma") or tok))
        if not mot:
            continue
        out.append((mot, dominant))
    return out


def taux(observables: list, mapping: dict) -> tuple:
    """(succès, observables) — un mot compte si ses listes de dhātu ne sont pas vides."""
    succes = total = 0
    for mot, atome in observables:
        d = dhatau_du_mot(mot)
        if not d:
            continue
        total += 1
        if mapping[atome] in d:
            succes += 1
    return succes, total


def permuter(mapping: dict, rng: random.Random) -> dict:
    """Réaffecte les 14 symboles aux 7 dhātu en conservant les tailles de groupes."""
    valeurs = list(mapping.values())
    rng.shuffle(valeurs)
    return dict(zip(mapping.keys(), valeurs))


def melanger_atomes(observables: list, rng: random.Random) -> list:
    """Rompt mot ↔ atome : chaque atome est retiré selon la fréquence du texte."""
    atomes = [a for _, a in observables]
    return [(m, rng.choice(atomes)) for m, _ in observables]


def cosinus(a: list, b: list) -> float:
    na = sum(x * x for x in a) ** 0.5
    nb = sum(x * x for x in b) ** 0.5
    if not na or not nb:
        return 0.0
    return sum(x * y for x, y in zip(a, b)) / (na * nb)


def vecteurs(observables: list) -> tuple:
    """Les deux vecteurs à 7 dimensions : dhātu des mots, atomes agrégés par la table."""
    v_mots = [0.0] * len(DHATUS)
    v_atomes = [0.0] * len(DHATUS)
    for mot, atome in observables:
        for d in dhatau_du_mot(mot):
            v_mots[DHATUS.index(d)] += 1.0
        v_atomes[DHATUS.index(MAPPING[atome])] += 1.0
    return v_mots, v_atomes


def mesurer(observables: list, n_perm: int = 10000, graine: int = 20261129) -> dict:
    succes, total = taux(observables, MAPPING)
    obs = succes / total if total else 0.0

    rng = random.Random(graine)
    nuls = []
    for _ in range(n_perm):
        s, t = taux(observables, permuter(MAPPING, rng))
        nuls.append(s / t if t else 0.0)
    p_table = (1 + sum(1 for x in nuls if x >= obs)) / (1 + n_perm)

    rng2 = random.Random(graine + 1)
    nuls_mel = []
    for _ in range(n_perm):
        s, t = taux(melanger_atomes(observables, rng2), MAPPING)
        nuls_mel.append(s / t if t else 0.0)
    p_melange = (1 + sum(1 for x in nuls_mel if x >= obs)) / (1 + n_perm)

    v_mots, v_atomes = vecteurs(observables)
    cos_obs = cosinus(v_mots, v_atomes)
    rng3 = random.Random(graine + 2)
    cos_nuls = []
    for _ in range(n_perm):
        v_atomes_p = [0.0] * len(DHATUS)
        mp = permuter(MAPPING, rng3)
        for _, atome in observables:
            v_atomes_p[DHATUS.index(mp[atome])] += 1.0
        cos_nuls.append(cosinus(v_mots, v_atomes_p))
    p_cos = (1 + sum(1 for x in cos_nuls if x >= cos_obs)) / (1 + n_perm)

    par_dhatu = {}
    for d in DHATUS:
        par_dhatu[d] = {"mots": 0, "atomes": 0, "succes": 0, "observables": 0}
    for mot, atome in observables:
        ds = dhatau_du_mot(mot)
        par_dhatu[MAPPING[atome]]["atomes"] += 1
        for d in ds:
            par_dhatu[d]["mots"] += 1
        if ds:
            par_dhatu[MAPPING[atome]]["observables"] += 1
            if MAPPING[atome] in ds:
                par_dhatu[MAPPING[atome]]["succes"] += 1

    return {
        "observables": total,
        "couverture_atomes": len(observables),
        "succes": succes,
        "taux": round(obs, 4),
        "p_table": p_table,
        "nul_table": round(sum(nuls) / len(nuls), 4) if nuls else None,
        "p_melange": p_melange,
        "nul_melange": round(sum(nuls_mel) / len(nuls_mel), 4) if nuls_mel else None,
        "cosinus": round(cos_obs, 4),
        "nul_cosinus": round(sum(cos_nuls) / len(cos_nuls), 4) if cos_nuls else None,
        "p_cosinus": p_cos,
        "vecteur_mots": {d: int(v_mots[i]) for i, d in enumerate(DHATUS)},
        "vecteur_atomes": {d: int(v_atomes[i]) for i, d in enumerate(DHATUS)},
        "par_dhatu": par_dhatu,
        "graine": graine,
        "n_perm": n_perm,
    }


def autotest() -> int:
    echecs = []

    if sorted(set(MAPPING.values())) != sorted(DHATUS):
        echecs.append("la table ne couvre pas les 7 dhātu")
    if set(MAPPING) != {s for s, _ in ATOMES}:
        echecs.append("la table ne couvre pas les 14 atomes")

    # un mot couvert mais dont le dhātu prédit est absent est un échec observable (0,1) ;
    # un mot hors listes n'est pas observable (0,0)
    ok = taux([("word", "⊗")], MAPPING)
    if ok != (0, 1):
        echecs.append("word/⊗ : attendu (0,1) — word est COMM, ⊗ est TRANS")
    ok = taux([("xyzzy", "⊗")], MAPPING)
    if ok != (0, 0):
        echecs.append("xyzzy/⊗ : attendu (0,0) — hors listes")
    ok = taux([("say", "↗")], MAPPING)
    if ok != (1, 1):
        echecs.append("say/↗ : attendu (1,1) — say est COMM, ↗ est COMM")

    # la permutation conserve les tailles de groupes
    rng = random.Random(1)
    mp = permuter(MAPPING, rng)
    if sorted(mp.values()) != sorted(MAPPING.values()):
        echecs.append("permutation : les groupes changent")

    # le mélange conserve les observables
    obs = [("say", "⊗"), ("word", "↗")]
    if len(melanger_atomes(obs, rng)) != len(obs):
        echecs.append("mélange : nombre d'observables modifié")

    if echecs:
        for e in echecs:
            print("ECHEC:", e)
        return 1
    print(f"autotest OK — 14 atomes, 7 dhātu, {len(LEXIQUE['COMM'])} mots COMM, "
          f"table : " + ", ".join(f"{d}:{list(MAPPING.values()).count(d)}" for d in DHATUS))
    return 0


def principal() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--texte", action="append", default=None,
                   help="fichier texte à mesurer (répétable)")
    a.add_argument("--campagne", action="store_true",
                   help="les textes déclarés de la campagne")
    a.add_argument("--dossier", default=None,
                   help="un dossier de .txt à mesurer (tous les fichiers, un par texte)")
    a.add_argument("--n-perm", type=int, default=10000)
    a.add_argument("--graine", type=int, default=20261129)
    a.add_argument("--table", default=None,
                   help="un JSON atome → dhātu (14 clés, 7 valeurs) qui remplace la table "
                        "déclarée — pour une réplication indépendante")
    a.add_argument("--pool", action="store_true",
                   help="réunir les observables de tous les textes en une seule mesure")
    a.add_argument("--autotest", action="store_true")
    a.add_argument("--json", action="store_true")
    args = a.parse_args()

    if args.autotest:
        return autotest()

    table = MAPPING
    if args.table:
        table = json.loads(pathlib.Path(args.table).read_text(encoding="utf-8"))
        if set(table) != set(MAPPING):
            print(f"table invalide : il faut les 14 atomes, reçu {len(table)} clés", file=sys.stderr)
            return 2
        if sorted(set(table.values())) != sorted(DHATUS):
            print(f"table invalide : les valeurs doivent couvrir les 7 dhātu", file=sys.stderr)
            return 2
        globals()["MAPPING"] = table

    textes = []
    if args.campagne:
        textes += [
            ("mandarin", RACINE / "work/ocr/texte/mandarin-grammar.txt"),
            ("udhr_en", RACINE / "data/udhr/udhr_train.txt"),
            ("corpus_en", RACINE / "data/corpus_en.txt"),
            ("wikitext2", RACINE / "data/wikitext2_test.txt"),
        ]
    for t in args.texte or []:
        textes.append((pathlib.Path(t).stem, pathlib.Path(t)))
    if args.dossier:
        for f in sorted(pathlib.Path(args.dossier).glob("*.txt")):
            textes.append((f.stem, f))

    if not textes:
        a.print_help()
        return 2

    bavard = io.StringIO()
    with contextlib.redirect_stdout(bavard):
        decomp, graphe = charger_decomposeur()
    if not args.json:
        print(f"[decomposeur] {bavard.getvalue().strip()}", file=sys.stderr)
    resultats = {}
    if args.pool:
        tous = []
        for nom, chemin in textes:
            if not chemin.exists():
                resultats[nom] = {"erreur": f"absent : {chemin}"}
                continue
            texte = chemin.read_text(encoding="utf-8", errors="replace")
            obs = mots_observables(decomp, texte[:40000])
            resultats[nom] = {"caracteres": min(len(texte), 40000), "observables": len(obs)}
            tous += obs
        r = mesurer(tous, n_perm=args.n_perm, graine=args.graine)
        resultats["_pool"] = r
        if not args.json:
            print(f"[pool] {len(tous)} mots couverts · {r['observables']} observables · "
                  f"taux {r['taux']:.3f} (p table {r['p_table']:.4f}, p mélange {r['p_melange']:.4f}) · "
                  f"cosinus {r['cosinus']:.3f} (p {r['p_cosinus']:.4f})")
        if args.json:
            print(json.dumps({"graphe": str(graphe), "table": table,
                              "resultats": resultats}, ensure_ascii=False, indent=1))
        return 0
    for nom, chemin in textes:
        if not chemin.exists():
            resultats[nom] = {"erreur": f"absent : {chemin}"}
            continue
        texte = chemin.read_text(encoding="utf-8", errors="replace")
        # 40 000 caractères suffisent : au-delà, la mesure change de nature (un livre n'est pas
        # un texte homogène) et le décomposeur devient lent.
        obs = mots_observables(decomp, texte[:40000])
        r = mesurer(obs, n_perm=args.n_perm, graine=args.graine)
        r["caracteres"] = min(len(texte), 40000)
        resultats[nom] = r
        if not args.json:
            print(f"[{nom}] {r['caracteres']} car · {r['observables']} mots observables · "
                  f"taux {r['taux']:.3f} (p table {r['p_table']:.4f}, p mélange {r['p_melange']:.4f}) · "
                  f"cosinus {r['cosinus']:.3f} (p {r['p_cosinus']:.4f})")
    if args.json:
        print(json.dumps({"graphe": str(graphe), "table": table,
                          "resultats": resultats}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(principal())
