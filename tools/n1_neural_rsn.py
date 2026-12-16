#!/usr/bin/env python3
"""n1_neural_rsn.py — N1 neural : le natif q28 apprend surface → RSN (format compact).

LE BUT. Le modèle natif à trois niveaux utilise le bloc de langue classique en N1. Ici on
prépare le **remplacement neural** : un corpus synthétique de phrases simples, leur RSN
neutre (prédications `role/forme/cible`), et un SFT de `drave-n0` (q28 142 M / 34 M) sur
`Q: phrase\\nR: RSN1|role=forme>cible;...` avec terminateur `\\n`.

CE QUI EST MESURÉ. Le corpus (par gabarit), l'apprentissage (perte), et sur des jeux tenus à
l'écart — aléatoire, lexical (mots jamais vus), gabarit tenu (sans `est_lieu`) — le taux de
sorties parsables, l'exactitude structurelle et le F1 des faits (role, forme, cible), avec la
référence classique et le contrôle q28 de base (sans SFT).

USAGE.
  python3 tools/n1_neural_rsn.py corpus --sortie work/n1-neural/corpus
  python3 tools/n1_neural_rsn.py sft --init work/nuit-26-11/q28.pt --train ... --sortie ...
  python3 tools/n1_neural_rsn.py eval --modele ... --data ... --json ...
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import random
import re
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.modele_natif_3niveaux import (N1Surface, N2RSN, N3Pensee, RefusSurface,  # noqa: E402
                                        normaliser)

SUJETS = ["le chat", "la fille", "le chien", "le garçon", "la femme", "le boulanger",
          "le professeur", "le renard", "le vendeur", "le pêcheur", "le musicien",
          "le directeur", "la vache", "la souris", "la chèvre", "le fermier", "le cheval",
          "l'oiseau", "l'enfant", "le médecin", "le pilote", "le jardinier", "le facteur",
          "la cuisinière", "le peintre", "la couturière", "le lion", "la poule", "le canard",
          "le lapin", "la tortue", "la fourmi", "le loup", "l'ours", "le singe", "la grenouille",
          "le serpent", "la mouche", "l'abeille", "le papillon", "le voisin", "la voisine",
          "l'étudiant", "l'étudiante", "le client", "la cliente", "le roi", "la reine",
          "le pirate", "la sorcière", "le dragon", "le chevalier", "la princesse", "le prince",
          "le géant", "la fée", "le nain", "l'ogre", "le fantôme", "le robot", "l'astronaute",
          "le pompier", "le juge", "l'avocat", "le notaire", "l'infirmier", "le dentiste",
          "le pharmacien", "le libraire", "la fleuriste", "le boucher", "le poissonnier",
          "le cordonnier", "le tailleur", "le menuisier", "le plombier", "l'électricien",
          "le maçon", "le cuisinier", "la serveuse", "le serveur", "le chauffeur", "le passager",
          "la passagère", "le voyageur", "la voyageuse", "le touriste", "la touriste",
          "le guide", "la guide", "le soldat", "la soldate", "le capitaine", "le marin",
          "le filleul", "la filleule"]
VERBES_INTR = ["dort", "sourit", "part", "arrive", "chante", "travaille", "marche", "court",
               "saute", "vole", "nage", "rit", "pleure", "tombe", "reste", "voyage", "danse",
               "crie", "parle", "joue"]
VERBES_TRANS = ["mange", "regarde", "lit", "vend", "écoute", "prépare", "boit", "attrape",
                "cherche", "trouve", "porte", "ouvre", "ferme", "dessine", "écrit", "voit",
                "entend", "suit", "pousse", "tire", "garde", "appelle", "aime", "déteste",
                "lave", "range", "compte", "mesure", "pèse", "coupe", "plante", "arrose",
                "cueille", "observe", "poursuit", "évite", "touche", "prend", "donne", "montre",
                "cache", "perd", "gagne", "achète", "paie", "reçoit", "envoie", "apporte",
                "emmène", "ramène", "conduit", "soulève", "pose", "jette", "lance"]
OBJETS = ["un livre", "une pomme", "le pain", "la souris", "le fromage", "une lettre",
          "un gâteau", "la balle", "un ballon", "le journal", "une fleur", "un panier",
          "le poisson", "la mer", "le ciel", "la musique", "un tableau", "la voiture",
          "le vélo", "la porte", "la fenêtre", "la table", "la chaise", "le lit", "le tapis",
          "le toit", "la maison", "la colline", "la forêt", "le jardin", "la cuisine",
          "la salle", "l'école", "le parc", "la rue", "la ville", "le village", "la rivière",
          "la montagne", "un fruit", "une carotte", "le lait", "le chocolat", "un morceau",
          "une image", "un dessin", "une chanson", "un poème", "une histoire", "le courrier",
          "un colis", "une clé", "un sac", "une carte", "le menu", "une assiette", "un verre",
          "un couteau", "une fourchette"]
LIEUX = ["sur le toit", "sur la table", "sur le tapis", "dans la maison", "dans la cuisine",
         "dans le jardin", "dans la salle", "dans le parc", "dans la forêt", "sur la colline",
         "à Paris", "à Lyon", "à l'école", "vers la mer", "sous la table", "devant la porte",
         "derrière la maison", "près de la rivière", "dans la rue", "dans la ville",
         "au village", "à la montagne", "sur la chaise", "dans le lit", "sur le banc",
         "dans le pré", "sur le chemin", "au marché", "à la maison", "dans la grange"]

ROLES_ATTENDUS = {
    "intr": {"agent", "predicat"},
    "intr_lieu": {"agent", "predicat", "lieu"},
    "trans": {"agent", "predicat", "patient"},
    "est_lieu": {"agent", "predicat", "lieu"},
    "trans_lieu": {"agent", "predicat", "patient", "lieu"},
    # gabarits riches (corpus_riche)
    "adj_trans": {"agent", "predicat", "patient"},
    "adj_intr": {"agent", "predicat"},
    "adj_lieu": {"agent", "predicat", "lieu"},
    "passe_trans": {"agent", "predicat", "patient"},
    "rel_lieu": {"agent", "predicat", "lieu", "qualite"},
    "plural_intr": {"agent", "predicat"},
    "neg_intr": {"agent", "predicat"},
    "adv_intr": {"agent", "predicat", "temps"},
}

# Vocabulaire des gabarits riches (accordé ; le bloc de langue classique filtre le reste).
SUJETS_ADJ = ["Le petit chat", "La petite fille", "Le grand chien", "La vieille femme",
              "Le jeune garçon", "Le vieux lion", "Le gros chat", "La belle maison",
              "Le petit oiseau", "Le bon boulanger", "La jeune fille", "Le grand cheval",
              "La petite sœur", "Le vieux renard", "Le jeune pêcheur", "La belle princesse"]
VERBES_RICHES_INTR = ["dort", "chante", "marche", "saute", "pleure", "joue", "rit", "vole",
                      "nage", "travaille"]
VERBES_RICHES_TRANS = ["mange", "regarde", "lit", "vend", "écoute", "prépare", "boit",
                       "attrape", "cherche", "trouve", "porte", "ouvre", "ferme", "dessine"]
PARTICIPES = {"mange": "mangé", "regarde": "regardé", "lit": "lu", "vend": "vendu",
              "écoute": "écouté", "prépare": "préparé", "boit": "bu", "attrape": "attrapé",
              "cherche": "cherché", "trouve": "trouvé", "porte": "porté", "ouvre": "ouvert",
              "ferme": "fermé", "dessine": "dessiné"}
SUJETS_PLURIEL = ["Les chats", "Les filles", "Les chiens", "Les femmes", "Les garçons",
                  "Les oiseaux", "Les chevaux", "Les lions", "Les souris", "Les renards"]
VERBES_PLURIEL = ["dorment", "chantent", "marchent", "sautent", "jouent", "rient", "volent",
                  "nagent", "travaillent", "courent"]
VERBES_NEG = ["dort", "chante", "marche", "saute", "joue", "rit", "parle", "travaille"]
ADVERBES = ["souvent", "hier", "demain", "toujours", "ici", "vite", "lentement", "maintenant"]


def rendre_compact(corps_list: list[dict]) -> str:
    """RSN neutre → format compact d'une ligne : RSN1|role=forme>cible;..."""
    items = []
    for b in sorted(corps_list, key=lambda x: (x["role"], x["forme"], x["cible"])):
        for k in ("role", "forme", "cible"):
            v = str(b[k])
            if any(c in v for c in "|;=>\n\r\t"):
                raise ValueError(f"caractère interdit dans {k}: {v!r}")
        items.append(f"{b['role']}={b['forme']}>{b['cible']}")
    if not items:
        raise ValueError("RSN vide")
    return "RSN1|" + ";".join(items)


def lire_compact(texte: str) -> list[dict]:
    """Format compact → corps neutres (triés) ; RefusSurface si mal formé."""
    if not isinstance(texte, str):
        raise RefusSurface("sortie non texte")
    t = texte.strip()
    if not t.startswith("RSN1|"):
        raise RefusSurface("en-tête RSN1 absent")
    reste = t[len("RSN1|"):]
    if not reste:
        raise RefusSurface("RSN1 vide")
    out = []
    for item in reste.split(";"):
        if item.count("=") < 1 or item.count(">") < 1:
            raise RefusSurface(f"item mal formé : {item!r}")
        role, rv = item.split("=", 1)
        if ">" not in rv:
            raise RefusSurface(f"item mal formé : {item!r}")
        forme, cible = rv.split(">", 1)
        role, forme, cible = normaliser(role), normaliser(forme), normaliser(cible)
        if not role or not forme:
            raise RefusSurface(f"item vide : {item!r}")
        out.append({"type": "predication", "role": role, "forme": forme, "cible": cible})
    return sorted(out, key=lambda x: (x["role"], x["forme"], x["cible"]))


def empreinte_preds(preds: list[dict]) -> str:
    return hashlib.sha256(json.dumps(preds, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def _split_vocab(seed: int = 7, frac: float = 0.2):
    rng = random.Random(seed)
    def part(lst):
        l = list(lst); rng.shuffle(l)
        k = max(2, int(round(len(l) * frac)))
        return sorted(l[k:]), sorted(l[:k])
    return {nom: part(lst) for nom, lst in (
        ("sujets", SUJETS), ("intr", VERBES_INTR), ("trans", VERBES_TRANS),
        ("objets", OBJETS), ("lieux", LIEUX))}


def _candidat(template: str, rng: random.Random, voc: dict, lexical: bool = False) -> str:
    """Un candidat ; en mode lexical, UN SEUL emplacement vient du vocabulaire tenu
    (le reste vient du train) : la phrase contient un mot jamais vu, le gabarit reste vu."""
    def pick(nom):
        train, tenu = voc[nom]
        if lexical and rng.random() < 0.5:
            return rng.choice(tenu)
        return rng.choice(train)
    if template == "intr":
        s = rng.choice(voc["sujets"][1]) if lexical and rng.random() < 0.5 else rng.choice(voc["sujets"][0])
        v = rng.choice(voc["intr"][1]) if lexical and s in voc["sujets"][0] else rng.choice(voc["intr"][0])
        return f"{s} {v}."
    if template == "intr_lieu":
        slot = rng.choice(("sujet", "verbe", "lieu")) if lexical else "train"
        s = rng.choice(voc["sujets"][1] if slot == "sujet" else voc["sujets"][0])
        v = rng.choice(voc["intr"][1] if slot == "verbe" else voc["intr"][0])
        l = rng.choice(voc["lieux"][1] if slot == "lieu" else voc["lieux"][0])
        return f"{s} {v} {l}."
    if template == "trans":
        slot = rng.choice(("sujet", "verbe", "objet")) if lexical else "train"
        s = rng.choice(voc["sujets"][1] if slot == "sujet" else voc["sujets"][0])
        v = rng.choice(voc["trans"][1] if slot == "verbe" else voc["trans"][0])
        o = rng.choice(voc["objets"][1] if slot == "objet" else voc["objets"][0])
        return f"{s} {v} {o}."
    if template == "est_lieu":
        slot = rng.choice(("sujet", "lieu")) if lexical else "train"
        s = rng.choice(voc["sujets"][1] if slot == "sujet" else voc["sujets"][0])
        l = rng.choice(voc["lieux"][1] if slot == "lieu" else voc["lieux"][0])
        return f"{s} est {l}."
    if template == "trans_lieu":
        slot = rng.choice(("sujet", "verbe", "objet", "lieu")) if lexical else "train"
        s = rng.choice(voc["sujets"][1] if slot == "sujet" else voc["sujets"][0])
        v = rng.choice(voc["trans"][1] if slot == "verbe" else voc["trans"][0])
        o = rng.choice(voc["objets"][1] if slot == "objet" else voc["objets"][0])
        l = rng.choice(voc["lieux"][1] if slot == "lieu" else voc["lieux"][0])
        return f"{s} {v} {o} {l}."
    raise ValueError(template)


def _analyser(n1: N1Surface, texte: str, template: str):
    try:
        occ = n1.encoder_texte(texte, "synth")
    except RefusSurface:
        return None
    corps = [o["corps"] for o in occ]
    roles = {c["role"] for c in corps}
    attendus = ROLES_ATTENDUS[template]
    if roles != attendus:
        return None
    if len(corps) != len(roles):  # doublon de rôle : on écarte
        return None
    compact = rendre_compact(corps)
    return {"texte": texte, "compact": compact, "corps": corps,
            "roles": sorted(roles), "template": template}


def construire_corpus(sortie: str | pathlib.Path, seed: int = 7, quotas: dict | None = None):
    sortie = pathlib.Path(sortie); sortie.mkdir(parents=True, exist_ok=True)
    q = {"train": {"intr": 640, "intr_lieu": 800, "trans": 960, "est_lieu": 800},
         "val": {"intr": 100, "intr_lieu": 100, "trans": 100, "est_lieu": 100},
         "test_random": {"intr": 100, "intr_lieu": 100, "trans": 100, "est_lieu": 100},
         "test_lexical": {"intr": 100, "intr_lieu": 100, "trans": 100, "est_lieu": 100},
         "train_sans_est": {"intr": 640, "intr_lieu": 800, "trans": 960},
         "test_template_est": {"est_lieu": 200}}
    if quotas:
        q.update(quotas)
    voc = _split_vocab(seed)
    n1 = N1Surface()
    rng = random.Random(seed)
    vus = set()
    stats = {}
    for jeu, quotas_jeu in q.items():
        lignes = []
        for template, cible_n in quotas_jeu.items():
            essais = 0; trouves = 0
            max_essais = max(2000, cible_n * 200)
            while trouves < cible_n and essais < max_essais:
                essais += 1
                lexical = jeu == "test_lexical"
                texte = _candidat(template, rng, voc, lexical=lexical)
                texte = texte[0].upper() + texte[1:]
                cle = f"{jeu}|{texte}"
                if cle in vus:
                    continue
                vus.add(cle)
                item = _analyser(n1, texte, template)
                if item is None:
                    continue
                if len(item["compact"]) + len(texte) + 16 > 220:
                    continue
                item["id"] = f"{jeu}-{len(lignes):05d}"
                item["split"] = "lexical" if lexical else "random"
                lignes.append(item)
                trouves += 1
            stats[f"{jeu}/{template}"] = {"trouves": trouves, "essais": essais}
        # mélange déterministe
        rng.shuffle(lignes)
        p = sortie / f"{jeu}.jsonl"
        with p.open("w", encoding="utf-8") as f:
            for item in lignes:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")
        stats[f"{jeu}/total"] = len(lignes)
    meta = {"schema": "drave.n1-neural.corpus", "version": 1, "date": "2026-12-15",
            "seed": seed, "quotas": q, "stats": stats,
            "vocabulaire": {k: {"train": len(v[0]), "tenu": len(v[1]), "tenu_exemples": v[1][:6]}
                            for k, v in voc.items()},
            "format": "Q: phrase\\nR: RSN1|role=forme>cible;...\\n"}
    (sortie / "corpus.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return meta


def _candidat_riche(template: str, rng: random.Random, voc: dict) -> str:
    if template in ("intr", "intr_lieu", "trans", "est_lieu"):
        return _candidat(template, rng, voc, lexical=False)
    if template in ("adj_trans", "adj_intr", "adj_lieu"):
        s = rng.choice(SUJETS_ADJ)
        if template == "adj_trans":
            return f"{s} {rng.choice(VERBES_RICHES_TRANS)} {rng.choice(OBJETS)}."
        if template == "adj_intr":
            return f"{s} {rng.choice(VERBES_RICHES_INTR)}."
        return f"{s} {rng.choice(VERBES_RICHES_INTR)} {rng.choice(LIEUX)}."
    if template == "passe_trans":
        v = rng.choice(list(PARTICIPES))
        return f"{rng.choice(SUJETS_ADJ)} a {PARTICIPES[v]} {rng.choice(OBJETS)}."
    if template == "rel_lieu":
        return f"{rng.choice(SUJETS_ADJ)} qui {rng.choice(VERBES_RICHES_INTR)} est {rng.choice(LIEUX)}."
    if template == "plural_intr":
        return f"{rng.choice(SUJETS_PLURIEL)} {rng.choice(VERBES_PLURIEL)}."
    if template == "neg_intr":
        s = rng.choice(["Le chat", "La fille", "Le chien", "La femme", "Le garçon", "Le lion"])
        return f"{s} ne {rng.choice(VERBES_NEG)} pas."
    if template == "adv_intr":
        s = rng.choice(["Le chat", "La fille", "Le chien", "La femme", "Le garçon", "Le lion"])
        return f"{s} {rng.choice(VERBES_RICHES_INTR)} {rng.choice(ADVERBES)}."
    raise ValueError(template)


def construire_corpus_riche(sortie: str | pathlib.Path, seed: int = 7):
    """Corpus riche : gabarits de base + adjectifs, passé composé, relatives, pluriel,
    négation, adverbes ; cibles = RSN neutre du bloc classique ; contrôle hors gabarits
    séparé (61 phrases réelles)."""
    sortie = pathlib.Path(sortie); sortie.mkdir(parents=True, exist_ok=True)
    base_voc = _split_vocab(seed)
    voc = {k: (v[0], []) for k, v in base_voc.items()}
    q = {"train": {"intr": 300, "intr_lieu": 300, "trans": 300, "est_lieu": 300,
                   "adj_trans": 700, "adj_intr": 300, "adj_lieu": 300, "passe_trans": 600,
                   "rel_lieu": 600, "plural_intr": 300, "neg_intr": 300, "adv_intr": 300},
         "val": {"intr": 25, "intr_lieu": 25, "trans": 25, "est_lieu": 25,
                 "adj_trans": 50, "adj_intr": 50, "adj_lieu": 50, "passe_trans": 50,
                 "rel_lieu": 50, "plural_intr": 50, "neg_intr": 50, "adv_intr": 50},
         "test_random": {"intr": 25, "intr_lieu": 25, "trans": 25, "est_lieu": 25,
                         "adj_trans": 50, "adj_intr": 50, "adj_lieu": 50, "passe_trans": 50,
                         "rel_lieu": 50, "plural_intr": 50, "neg_intr": 50, "adv_intr": 50}}
    n1 = N1Surface(); rng = random.Random(seed); stats = {}; vus = set()
    for jeu, quotas in q.items():
        lignes = []
        for template, cible_n in quotas.items():
            essais = 0; trouves = 0
            max_essais = max(3000, cible_n * 500)
            while trouves < cible_n and essais < max_essais:
                essais += 1
                texte = _candidat_riche(template, rng, voc)
                texte = texte[0].upper() + texte[1:]
                cle = f"{jeu}|{texte}"
                if cle in vus:
                    continue
                vus.add(cle)
                item = _analyser(n1, texte, template)
                if item is None:
                    continue
                if len(item["compact"]) + len(texte) + 16 > 220:
                    continue
                item["id"] = f"{jeu}-{len(lignes):05d}"
                item["split"] = "random"
                lignes.append(item); trouves += 1
            stats[f"{jeu}/{template}"] = {"trouves": trouves, "essais": essais}
        rng.shuffle(lignes)
        with (sortie / f"{jeu}.jsonl").open("w", encoding="utf-8") as f:
            for item in lignes:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")
        stats[f"{jeu}/total"] = len(lignes)
    meta = {"schema": "drave.n1-neural.corpus-riche", "version": 1, "date": "2026-12-16",
            "seed": seed, "quotas": q, "stats": stats,
            "format": "Q: phrase\nR: RSN1|role=forme>cible;...\n",
            "controle_hors_gabarits": "work/n1-neural/test_reel_64.jsonl (61 phrases réelles)"}
    (sortie / "corpus.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return meta


# --------------------------------------------------------------------------- naturel

def _phrases_litteraires(chemin: str | pathlib.Path, rng: random.Random):
    """Phrases du corpus littéraire propre : paragraphes recollés, phrases ponctuées."""
    texte = pathlib.Path(chemin).read_text(encoding="utf-8", errors="ignore")
    paras = re.split(r"\n\s*\n", texte)
    rng.shuffle(paras)
    for para in paras:
        p = " ".join(para.split())
        for s in re.split(r"(?<=[.!?…])\s+", p):
            s = s.strip().strip('"').strip("'")
            if len(s) < 30 or len(s) > 140 or len(s.split()) < 5:
                continue
            if sum(ch.isalpha() for ch in s) / max(1, len(s)) < 0.65:
                continue
            if sum(ch.isdigit() for ch in s) > 3:
                continue
            if any(ch in s for ch in "\t{}[]<>|_`"):
                continue
            yield s


def _jeu_reel_exclu() -> set[str]:
    """Les 61 phrases réelles (gold-analyseur + 5 EN) : jamais dans l'entraînement."""
    out = set()
    g = RACINE / "tools/structures/donnees/gold-analyseur.json"
    v2 = RACINE / "tools/tests/linguistique/gold_restitution_v2.json"
    if g.exists():
        out |= {normaliser(p["texte"]) for p in json.loads(g.read_text(encoding="utf-8"))["phrases"]}
    if v2.exists():
        out |= {normaliser(t["texte"]) for t in json.loads(v2.read_text(encoding="utf-8"))["textes"]
                 if t.get("id") in ("f07", "f08", "f09", "f35", "f36")}
    return out


def construire_corpus_naturel(sortie: str | pathlib.Path, seed: int = 7,
                              quotas: dict | None = None):
    """Corpus naturel français : littérature propre (train/val/test par document) + UDHR.
    Cibles = RSN neutre du N1 classique ; phrases des 61 réelles exclues ; longueur
    totale Q+R <= 256 octets."""
    sortie = pathlib.Path(sortie); sortie.mkdir(parents=True, exist_ok=True)
    q = {"train": 4000, "val": 300, "test": 300, "test_udhr": 80}
    if quotas:
        q.update(quotas)
    n1 = N1Surface(); rng = random.Random(seed)
    exclus = _jeu_reel_exclu()
    stats = {}; vus = set()
    sources = {
        "train": RACINE / "data/corpus_litt_propre/train.txt",
        "val": RACINE / "data/corpus_litt_propre/val.txt",
        "test": RACINE / "data/corpus_litt_propre/test.txt",
    }
    for jeu, cible_n in q.items():
        if jeu == "test_udhr":
            lignes_u = (RACINE / "data/udhr/_fra.txt").read_text(encoding="utf-8", errors="ignore").splitlines()
            candidats = []
            for ligne in lignes_u:
                for s in re.split(r"(?<=[.!?…])\s+", ligne.strip()):
                    s = s.strip()
                    if s:
                        candidats.append(s)
            source = "data/udhr/_fra.txt"
            gen = iter(candidats)
        else:
            source = str(sources[jeu].relative_to(RACINE))
            gen = _phrases_litteraires(sources[jeu], rng)
        lignes = []; essais = 0; refus = 0; trop_long = 0; interdits = 0; exclus_n = 0
        cible_tot = 0
        for s in gen:
            if len(lignes) >= cible_n:
                break
            essais += 1
            if essais > 200000:
                break
            cle = normaliser(s)
            if cle in exclus:
                exclus_n += 1; continue
            if cle in vus:
                continue
            try:
                occ = n1.encoder_texte(s, "naturel")
            except RefusSurface:
                refus += 1; continue
            corps = [o["corps"] for o in occ]
            try:
                compact = rendre_compact(corps)
            except ValueError:
                interdits += 1; continue
            longueur = len(("Q: " + s + "\nR: " + compact + "\n").encode("utf-8"))
            if longueur > 256:
                trop_long += 1; continue
            vus.add(cle)
            lignes.append({"id": f"nat-{jeu}-{len(lignes):05d}", "texte": s, "compact": compact,
                           "corps": corps, "roles": sorted({c["role"] for c in corps}),
                           "template": "naturel", "split": jeu, "longueur": longueur,
                           "source": source})
            cible_tot += 1
        if jeu != "test_udhr":
            rng.shuffle(lignes)
        with (sortie / f"{jeu}.jsonl").open("w", encoding="utf-8") as f:
            for item in lignes:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")
        stats[jeu] = {"n": len(lignes), "essais": essais, "refus": refus,
                      "trop_long": trop_long, "interdits": interdits,
                      "exclus_reel": exclus_n, "source": source}
    meta = {"schema": "drave.n1-neural.corpus-naturel", "version": 1, "date": "2026-12-16",
            "seed": seed, "quotas": q, "stats": stats,
            "format": "Q: phrase\nR: RSN1|role=forme>cible;...\n",
            "exclusion": "les 61 phrases réelles (gold-analyseur + 5 EN) sont exclues du train",
            "maxlen": 256}
    (sortie / "corpus.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return meta


def construire_corpus_reel(sortie: str | pathlib.Path, seed: int = 7):
    """Corpus réel : phrases des golds réels (gold_reel, gold_gele, gold_json), hors les
    61 phrases d'évaluation, cibles = RSN neutre du N1 classique, longueur <= 256."""
    sortie = pathlib.Path(sortie); sortie.mkdir(parents=True, exist_ok=True)
    n1 = N1Surface(); rng = random.Random(seed)
    exclus = _jeu_reel_exclu(); vus = set(); lignes = []
    stats = {}; refus = 0; trop_long = 0; interdits = 0; exclus_n = 0
    fichiers = [
        RACINE / "tools/tests/linguistique/gold_reel.json",
        RACINE / "tools/tests/linguistique/gold_gele.json",
        RACINE / "tools/tests/linguistique/gold.json",
    ]
    for f in fichiers:
        if not f.exists(): continue
        n0, e0, r0, l0, i0 = len(lignes), exclus_n, refus, trop_long, interdits
        d = json.loads(f.read_text(encoding="utf-8"))
        for p in d.get("phrases", []):
            s = p.get("texte") if isinstance(p, dict) else p
            if not isinstance(s, str): continue
            s = " ".join(s.split())
            if not s: continue
            cle = normaliser(s)
            if cle in exclus: exclus_n += 1; continue
            if cle in vus: continue
            try: occ = n1.encoder_texte(s, "reel")
            except RefusSurface: refus += 1; continue
            corps = [o["corps"] for o in occ]
            try: compact = rendre_compact(corps)
            except ValueError: interdits += 1; continue
            L = len(("Q: " + s + "\nR: " + compact + "\n").encode("utf-8"))
            if L > 256: trop_long += 1; continue
            vus.add(cle)
            lignes.append({"id": f"reel-train-{len(lignes):05d}", "texte": s, "compact": compact,
                           "corps": corps, "roles": sorted({c["role"] for c in corps}),
                           "template": "reel_gold", "split": "train", "longueur": L,
                           "source": str(f.relative_to(RACINE))})
        stats[f.name] = {"n_ajoutes": len(lignes) - n0, "exclus": exclus_n - e0,
                         "refus": refus - r0, "trop_long": trop_long - l0,
                         "interdits": interdits - i0}
    rng.shuffle(lignes)
    with (sortie / "train.jsonl").open("w", encoding="utf-8") as f:
        for r in lignes:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    meta = {"schema": "drave.n1-neural.corpus-reel", "version": 1, "date": "2026-12-16",
            "seed": seed, "n": len(lignes), "stats": stats,
            "exclusion": "les 61 phrases réelles d'évaluation sont exclues",
            "format": "Q: phrase\nR: RSN1|role=forme>cible;...\n"}
    (sortie / "corpus.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return meta


# --------------------------------------------------------------------------- SFT / eval


def _exemple(pair: dict, maxlen: int = 224, terminateur: bool = True):
    q = ("Q: " + pair["texte"] + "\nR:").encode("utf-8")
    r = (" " + pair["compact"] + ("\n" if terminateur else "")).encode("utf-8")
    ids = (q + r)[:maxlen]
    n_q = min(len(q), len(ids))
    return list(ids), n_q


def sft(train: str, init: str, sortie: str, pas: int = 4000, lot: int = 4,
        lr: float = 1e-4, maxlen: int = 224, seed: int = 1, device: str = "cuda",
        eval_tous: int = 0, val: str | None = None) -> dict:
    import torch
    import torch.nn.functional as F
    from tools.native_model import NativeConfig, NativeModel
    torch.manual_seed(seed)
    ck = torch.load(init, map_location="cpu", weights_only=False)
    cfg = NativeConfig(**{k: v for k, v in ck["config"].items() if k in NativeConfig.__annotations__})
    m = NativeModel(cfg).to(device); m.load_state_dict(ck["state"], strict=False)
    opt = torch.optim.AdamW(m.parameters(), lr=lr, weight_decay=0.0)
    data = [json.loads(l) for l in pathlib.Path(train).read_text(encoding="utf-8").splitlines() if l.strip()]
    rng = random.Random(0)
    t0 = time.time(); pertes = []
    for pas_ in range(1, pas + 1):
        m.train(); ex = [_exemple(rng.choice(data), maxlen=maxlen) for _ in range(lot)]
        L = max(len(x[0]) for x in ex)
        x = torch.zeros((lot, L), dtype=torch.long, device=device)
        y = torch.full((lot, L), -100, dtype=torch.long, device=device)
        for i, (ids, nq) in enumerate(ex):
            x[i, :len(ids)] = torch.tensor(ids, device=device)
            y[i, nq - 1:len(ids) - 1] = torch.tensor(ids[nq:], device=device)
        logits = m(x)["logits"]
        perte = F.cross_entropy(logits.reshape(-1, 256), y.reshape(-1), ignore_index=-100)
        opt.zero_grad(); perte.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(), 1.0); opt.step()
        if pas_ % 100 == 0:
            pertes.append({"pas": pas_, "perte": round(float(perte), 4),
                           "s": round(time.time() - t0, 1)})
            print(f"pas {pas_} · perte {float(perte):.4f} · {time.time()-t0:.0f}s", flush=True)
        if eval_tous and val and pas_ % eval_tous == 0:
            m.eval(); res = evaluer_modele(m, val, device=device, limite=100)
            print(f"  eval val pas {pas_}: exact {res['exact']}/{res['n']} parse {res['parse']}/{res['n']}", flush=True)
    m.eval()
    torch.save({"config": cfg.__dict__, "state": m.state_dict()}, sortie)
    meta = {"sortie": sortie, "init": init, "train": train, "pas": pas, "lot": lot,
            "lr": lr, "maxlen": maxlen, "seed": seed, "paires": len(data),
            "duree_s": round(time.time() - t0, 1), "pertes": pertes}
    pathlib.Path(str(sortie) + ".json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return meta


def _charger(chemin: str, device: str = "cuda"):
    import torch
    from tools.native_model import NativeConfig, NativeModel
    ck = torch.load(chemin, map_location="cpu", weights_only=False)
    cfg = NativeConfig(**{k: v for k, v in ck["config"].items() if k in NativeConfig.__annotations__})
    m = NativeModel(cfg); m.load_state_dict(ck["state"]); m.to(device).eval()
    return m, cfg


def generer_greedy(m, prompt: str, max_octets: int = 160) -> tuple[str, bytes]:
    import torch
    ids = list(prompt.encode("utf-8")) or [32]
    debut = len(ids); dev = next(m.parameters()).device
    with torch.no_grad():
        for _ in range(max_octets):
            x = torch.tensor([ids[-m.cfg.max_pos:]], dtype=torch.long, device=dev)
            s = int(m(x)["logits"][0, -1].argmax())
            ids.append(s)
            if s == 10:
                break
    octets = bytes(ids[debut:])
    return octets.decode("utf-8", "replace"), octets


def generer_greedy_lot(m, prompts: list[str], max_octets: int = 160, lot: int = 16):
    """Génération greedy batchée (padding à droite, logit à la fin réelle de chaque ligne)."""
    import torch
    dev = next(m.parameters()).device
    res = []
    for debut_lot in range(0, len(prompts), lot):
        batch = prompts[debut_lot:debut_lot + lot]
        seqs = [list(p.encode("utf-8")) or [32] for p in batch]
        debuts = [len(s) for s in seqs]
        finis = [False] * len(seqs)
        for _ in range(max_octets):
            if all(finis):
                break
            L = max(len(s) for s in seqs)
            x = torch.zeros((len(seqs), L), dtype=torch.long, device=dev)
            for i, s in enumerate(seqs):
                x[i, :len(s)] = torch.tensor(s[-m.cfg.max_pos:], dtype=torch.long, device=dev)
            with torch.no_grad():
                logits = m(x)["logits"]
            for i, s in enumerate(seqs):
                if finis[i]:
                    continue
                nxt = int(logits[i, len(s) - 1].argmax())
                s.append(nxt)
                if nxt == 10:
                    finis[i] = True
        for s, d in zip(seqs, debuts):
            octets = bytes(s[d:])
            res.append((octets.decode("utf-8", "replace"), octets))
    return res


def evaluer_modele(m, data_path: str, device: str = "cuda", limite: int | None = None,
                   max_octets: int = 160, lot: int = 16) -> dict:
    rows = [json.loads(l) for l in pathlib.Path(data_path).read_text(encoding="utf-8").splitlines() if l.strip()]
    if limite:
        rows = rows[:limite]
    par_template = {}
    details = []
    exact = parse = 0
    tp = fp = fn = 0
    prompts = ["Q: " + r["texte"] + "\nR:" for r in rows]
    sorties = generer_greedy_lot(m, prompts, max_octets=max_octets, lot=lot)
    for i, r in enumerate(rows):
        out, octets = sorties[i]
        sortie = out.strip()
        try:
            preds = lire_compact(sortie)
            ok_parse = True
        except RefusSurface:
            preds = []
            ok_parse = False
        attendus = r["corps"]
        set_p = {(x["role"], x["forme"], x["cible"]) for x in preds}
        set_a = {(x["role"], x["forme"], x["cible"]) for x in attendus}
        ok_exact = ok_parse and set_p == set_a
        parse += ok_parse; exact += ok_exact
        tp += len(set_p & set_a); fp += len(set_p - set_a); fn += len(set_a - set_p)
        t = r.get("template", "?")
        d = par_template.setdefault(t, {"n": 0, "exact": 0, "parse": 0})
        d["n"] += 1; d["exact"] += ok_exact; d["parse"] += ok_parse
        if len(details) < 12 and not ok_exact:
            details.append({"id": r.get("id"), "texte": r["texte"], "attendu": r["compact"],
                            "obtenu": sortie[:160], "parse": ok_parse})
    f1 = (2 * tp / (2 * tp + fp + fn)) if (2 * tp + fp + fn) else 0.0
    return {"n": len(rows), "exact": exact, "exact_taux": round(exact / max(1, len(rows)), 4),
            "parse": parse, "parse_taux": round(parse / max(1, len(rows)), 4),
            "faits_tp": tp, "faits_fp": fp, "faits_fn": fn, "f1_faits": round(f1, 4),
            "par_template": {k: {**v, "exact_taux": round(v["exact"] / v["n"], 4),
                                 "parse_taux": round(v["parse"] / v["n"], 4)} for k, v in par_template.items()},
            "echecs": details}


def evaluer(chemin: str, data: str, sortie: str | None = None, device: str = "cuda",
            limite: int | None = None, max_octets: int = 160) -> dict:
    m, cfg = _charger(chemin, device)
    res = evaluer_modele(m, data, device=device, limite=limite, max_octets=max_octets)
    res = {"modele": chemin, "data": data, "parametres": m.nb_parametres(), **res}
    if sortie:
        pathlib.Path(sortie).write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return res


def question_depuis_corps(corps: list[dict], graine: int = 0) -> tuple[str, str]:
    """Construit une question naturelle RSN (gabarit N1) et sa réponse depuis un corps gold."""
    par_role = {b["role"]: b for b in corps}
    if "agent" in par_role and "predicat" not in par_role:
        raise ValueError("corps sans predicat")
    agent = par_role.get("agent", {}).get("forme", "")
    predicat = par_role.get("predicat", {}).get("forme", "")
    if "patient" in par_role and "agent" in par_role and "predicat" in par_role:
        patient = par_role["patient"]["forme"]
        if graine % 2 == 0:
            return f"Que {predicat} {agent} ?", patient
        return f"Qui {predicat} {patient} ?", agent
    if "lieu" in par_role and "agent" in par_role and "predicat" in par_role:
        lieu = par_role["lieu"]["forme"]
        if graine % 2 == 0:
            return f"Où {predicat} {agent} ?", lieu
        return f"Que fait {agent} ?", predicat
    if "agent" in par_role and "predicat" in par_role:
        if graine % 2 == 0:
            return f"Que fait {agent} ?", predicat
        return f"Qui {predicat} ?", agent
    raise ValueError(f"question impossible pour {sorted(par_role)}")


def _repondre_depuis_corps(corps: list[dict], question: str) -> str | None:
    n2 = N2RSN()
    preds = []
    for b in corps:
        preds.append({"corps": b,
                      "contexte": {"texte": "neural", "span": [0, 6], "langue": "fr",
                                   "version": "n1-neural", "source_id": "s0"},
                      "degre": 0.5})
    if not preds:
        return None
    n2.asserer_predications(preds)
    req = N1Surface().requete_texte(question)
    r = N3Pensee(n2.vue_sans_surface(), n2.occurrences).repondre(req)
    return r["reponse"]


def evaluer_bout_en_bout_modele(m, data_path: str, device: str = "cuda",
                                limite: int | None = None, max_octets: int = 160,
                                lot: int = 16) -> dict:
    """N1 neural (sortie compacte) → N2 → N3 : réponse à une question naturelle par phrase."""
    rows = [json.loads(l) for l in pathlib.Path(data_path).read_text(encoding="utf-8").splitlines() if l.strip()]
    if limite:
        rows = rows[:limite]
    prompts = ["Q: " + r["texte"] + "\nR:" for r in rows]
    sorties = generer_greedy_lot(m, prompts, max_octets=max_octets, lot=lot)
    n1_ok = rep_ok = ref_ok = 0
    details = []
    for i, r in enumerate(rows):
        out = sorties[i][0].strip()
        try:
            preds = lire_compact(out)
        except RefusSurface:
            preds = []
        if preds == r["corps"]:
            n1_ok += 1
        q, attendu = question_depuis_corps(r["corps"], graine=i)
        att_norm = normaliser(attendu)
        rep = _repondre_depuis_corps(preds, q) if preds else None
        ref = _repondre_depuis_corps(r["corps"], q)
        ok = (rep is not None and normaliser(rep) == att_norm)
        ok_ref = (ref is not None and normaliser(ref) == att_norm)
        rep_ok += ok; ref_ok += ok_ref
        if len(details) < 12 and not ok:
            details.append({"id": r.get("id"), "question": q, "attendu": att_norm,
                            "n1_exact": preds == r["corps"], "reponse": rep,
                            "reference": ref, "sortie": out[:120]})
    n = len(rows)
    return {"n": n, "n1_exact": n1_ok, "n1_exact_taux": round(n1_ok / max(1, n), 4),
            "reponse_exacte": rep_ok, "reponse_exacte_taux": round(rep_ok / max(1, n), 4),
            "reference_classique_exacte": ref_ok,
            "reference_taux": round(ref_ok / max(1, n), 4), "echecs": details}


def evaluer_bout_en_bout(chemin: str, data: str, sortie: str | None = None,
                         device: str = "cuda", limite: int | None = None,
                         max_octets: int = 160) -> dict:
    m, cfg = _charger(chemin, device)
    res = evaluer_bout_en_bout_modele(m, data, device=device, limite=limite, max_octets=max_octets)
    res = {"modele": chemin, "data": data, "parametres": m.nb_parametres(), **res}
    if sortie:
        pathlib.Path(sortie).write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return res


def construire_qa(corpus_dir: str, sortie_dir: str, seed: int = 7):
    """Construit des paires question→réponse (N3 neural) depuis les phrases du corpus."""
    import random
    src = pathlib.Path(corpus_dir); dst = pathlib.Path(sortie_dir); dst.mkdir(parents=True, exist_ok=True)
    rng = random.Random(seed); stats = {}
    for jeu in ("train", "val", "test_random", "test_lexical"):
        p = src / f"{jeu}.jsonl"
        if not p.exists():
            continue
        rows = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
        out = []
        for i, r in enumerate(rows):
            try:
                q, a = question_depuis_corps(r["corps"], graine=i)
            except ValueError:
                continue
            out.append({"texte": q, "compact": normaliser(a), "attendu": normaliser(a),
                        "question": q, "reponse": normaliser(a), "template": r.get("template"),
                        "source_id": r.get("id"), "corps": r["corps"]})
        rng.shuffle(out)
        (dst / f"{jeu}.jsonl").write_text(
            "\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n", encoding="utf-8")
        stats[jeu] = len(out)
    meta = {"schema": "drave.n1-neural.qa", "version": 1, "date": "2026-12-15",
            "corpus": str(corpus_dir), "stats": stats}
    (dst / "qa.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return meta


def evaluer_qa_modele(m, data_path: str, device: str = "cuda", limite: int | None = None,
                      max_octets: int = 64, lot: int = 16) -> dict:
    rows = [json.loads(l) for l in pathlib.Path(data_path).read_text(encoding="utf-8").splitlines() if l.strip()]
    if limite:
        rows = rows[:limite]
    prompts = ["Q: " + r["texte"] + "\nR:" for r in rows]
    sorties = generer_greedy_lot(m, prompts, max_octets=max_octets, lot=lot)
    exact = prefixe = 0; echecs = []
    for i, r in enumerate(rows):
        out = normaliser(sorties[i][0].strip())
        att = normaliser(r["attendu"])
        ok = out == att
        exact += ok
        prefixe += out.startswith(att) if att else False
        if len(echecs) < 12 and not ok:
            echecs.append({"id": r.get("source_id"), "question": r["texte"],
                           "attendu": att, "obtenu": out[:80]})
    n = len(rows)
    return {"n": n, "exact": exact, "exact_taux": round(exact / max(1, n), 4),
            "prefixe": prefixe, "prefixe_taux": round(prefixe / max(1, n), 4),
            "echecs": echecs}


def evaluer_qa(chemin: str, data: str, sortie: str | None = None, device: str = "cuda",
               limite: int | None = None, max_octets: int = 64) -> dict:
    m, cfg = _charger(chemin, device)
    res = evaluer_qa_modele(m, data, device=device, limite=limite, max_octets=max_octets)
    res = {"modele": chemin, "data": data, "parametres": m.nb_parametres(), **res}
    if sortie:
        pathlib.Path(sortie).write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sp = ap.add_subparsers(dest="cmd", required=True)
    c = sp.add_parser("corpus"); c.add_argument("--sortie", default="work/n1-neural/corpus")
    c.add_argument("--seed", type=int, default=7)
    cr = sp.add_parser("corpus-riche"); cr.add_argument("--sortie", default="work/n1-neural/corpus_riche")
    cr.add_argument("--seed", type=int, default=7)
    cn = sp.add_parser("corpus-naturel"); cn.add_argument("--sortie", default="work/n1-neural/corpus_naturel")
    cn.add_argument("--seed", type=int, default=7)
    crel = sp.add_parser("corpus-reel"); crel.add_argument("--sortie", default="work/n1-neural/corpus_reel")
    crel.add_argument("--seed", type=int, default=7)
    s = sp.add_parser("sft")
    s.add_argument("--init", required=True); s.add_argument("--train", required=True)
    s.add_argument("--sortie", required=True); s.add_argument("--pas", type=int, default=4000)
    s.add_argument("--lot", type=int, default=4); s.add_argument("--lr", type=float, default=1e-4)
    s.add_argument("--maxlen", type=int, default=224); s.add_argument("--seed", type=int, default=1)
    s.add_argument("--device", default="cuda")
    s.add_argument("--eval-tous", type=int, default=0); s.add_argument("--val", default=None)
    e = sp.add_parser("eval")
    e.add_argument("--modele", required=True); e.add_argument("--data", required=True)
    e.add_argument("--json", default=None); e.add_argument("--device", default="cuda")
    e.add_argument("--limite", type=int, default=None); e.add_argument("--max-octets", type=int, default=160)
    b = sp.add_parser("eval-bout-en-bout")
    b.add_argument("--modele", required=True); b.add_argument("--data", required=True)
    b.add_argument("--json", default=None); b.add_argument("--device", default="cuda")
    b.add_argument("--limite", type=int, default=None); b.add_argument("--max-octets", type=int, default=160)
    q = sp.add_parser("qa"); q.add_argument("--corpus", required=True); q.add_argument("--sortie", required=True)
    qa = sp.add_parser("eval-qa")
    qa.add_argument("--modele", required=True); qa.add_argument("--data", required=True)
    qa.add_argument("--json", default=None); qa.add_argument("--device", default="cuda")
    qa.add_argument("--limite", type=int, default=None); qa.add_argument("--max-octets", type=int, default=64)
    a = ap.parse_args()
    if a.cmd == "corpus":
        meta = construire_corpus(a.sortie, a.seed)
        print(json.dumps(meta["stats"], ensure_ascii=False, indent=1))
    elif a.cmd == "corpus-riche":
        meta = construire_corpus_riche(a.sortie, a.seed)
        print(json.dumps({k: v for k, v in meta["stats"].items() if k.endswith("/total")}, ensure_ascii=False, indent=1))
    elif a.cmd == "corpus-naturel":
        meta = construire_corpus_naturel(a.sortie, a.seed)
        print(json.dumps(meta["stats"], ensure_ascii=False, indent=1))
    elif a.cmd == "corpus-reel":
        meta = construire_corpus_reel(a.sortie, a.seed)
        print(json.dumps(meta["stats"], ensure_ascii=False, indent=1))
    elif a.cmd == "sft":
        meta = sft(a.train, a.init, a.sortie, a.pas, a.lot, a.lr, a.maxlen, a.seed,
                   a.device, a.eval_tous, a.val)
        print(json.dumps({k: meta[k] for k in ("sortie", "pas", "lr", "duree_s")}, ensure_ascii=False))
    elif a.cmd == "eval":
        res = evaluer(a.modele, a.data, a.json, a.device, a.limite, a.max_octets)
        print(json.dumps({k: res[k] for k in ("modele", "data", "n", "exact", "exact_taux",
                                              "parse", "parse_taux", "f1_faits")}, ensure_ascii=False, indent=1))
    elif a.cmd == "eval-bout-en-bout":
        res = evaluer_bout_en_bout(a.modele, a.data, a.json, a.device, a.limite, a.max_octets)
        print(json.dumps({k: res[k] for k in ("modele", "data", "n", "n1_exact", "n1_exact_taux",
                                              "reponse_exacte", "reponse_exacte_taux",
                                              "reference_taux")}, ensure_ascii=False, indent=1))
    elif a.cmd == "qa":
        meta = construire_qa(a.corpus, a.sortie)
        print(json.dumps(meta["stats"], ensure_ascii=False, indent=1))
    elif a.cmd == "eval-qa":
        res = evaluer_qa(a.modele, a.data, a.json, a.device, a.limite, a.max_octets)
        print(json.dumps({k: res[k] for k in ("modele", "data", "n", "exact", "exact_taux",
                                              "prefixe", "prefixe_taux")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
