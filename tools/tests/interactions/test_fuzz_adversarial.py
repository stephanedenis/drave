#!/usr/bin/env python3
"""test_fuzz_adversarial.py — A30 : fuzz adversarial déterministe des interactions.

Graine unique et fixe : ``random.Random(20261216)``. Chaque test recrée sa propre
instance de générateur pour être indépendant de l'ordre d'exécution.

Couvre :
- formats : 300 chaînes/surfaces adversariales (très longues 5 000 caractères,
  Unicode aléatoire hors substituts, octets nuls ``\\x00``, ``\\r\\n``, guillemets,
  JSON tronqué ``{"type":``, HTML malformé ``<script>``, Markdown malformé
  ``#`` / ``> `` / ``- ``, chaînes vides, espaces seuls, formats inconnus) ;
  ``F.lire``, ``F.miroir`` et ``F.detecte`` ne doivent jamais lever, doivent rendre
  une enveloppe dict avec ``ok`` booléen et un refus nommé (code non vide) si
  ``ok`` est faux, et être déterministes sur deux appels ;
- actions : 100 surfaces aléatoires/invalides sur les trois formats
  (``commande-console``, ``requete-http``, ``evenement-ui``) ; ``A.interpreter``
  ne lève jamais, refuse nommément l'invalide, est déterministe ;
- interaction : 20 séquences aléatoires d'événements (types valides, inconnus et
  quelques formes malformées, surfaces aléatoires) sur deux ``Session()``
  fraîches ; ``evenement`` ne lève jamais, un refus laisse l'empreinte d'état
  inchangée (l'état complet inchangé hors transitions explicites du contrat
  ``CONFIRMATION_REFUSEE`` et ``BUDGET_DEPASSE``), et les deux sessions
  rejouent exactement la même chose ;
- socle : 10 textes adverses (Unicode, longueur 300, caractères de contrôle) ;
  ``enregistrer`` / ``decoder`` ne lèvent pas, fidélité si ``ok``, déterminisme.

Contrôles négatifs explicites : des entrées manifestement invalides rendent un
refus nommé au code attendu, jamais un ``ok`` silencieux. Contrôles positifs :
les mêmes modules acceptent et restituent des entrées valides (le test ne peut
pas être vert par refus généralisé).

Un vrai bug produit (exception non rattrapée, état modifié après refus,
non-déterminisme) n'est pas corrigé ici : le test échoue explicitement avec
l'entrée exacte, la graine, l'attendu et l'obtenu.
"""
from __future__ import annotations

import json
import pathlib
import random
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import interaction as I  # noqa: E402
from tools.interactions import socle as S  # noqa: E402

GRAINE = 20261216
FORMATS_ACTION = ("commande-console", "requete-http", "evenement-ui")
# Formats demandés pour `lire`/`miroir` : valides, None (détection) et inconnus.
FIDS_ESSENCE = (None, "console-texte", "html", "json-rsn", "markdown",
                "inconnu", "", "xml-rsn")
# Refus qui sont des transitions explicites du contrat (cf. interaction.py) :
# l'empreinte d'état reste la même, mais pas l'objet état complet.
TRANSITIONS_REFUS_CONTRAT = ("CONFIRMATION_REFUSEE", "BUDGET_DEPASSE")


# --------------------------------------------------------------------------- outils

def _rng() -> random.Random:
    return random.Random(GRAINE)


def _canon(valeur) -> str:
    """JSON canonique pour comparer deux résultats sans dépendre de l'ordre des clés."""
    return json.dumps(valeur, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _apercu(texte: str, limite: int = 140) -> str:
    """Représentation lisible d'une entrée, complète si elle est courte."""
    if len(texte) <= limite:
        return repr(texte)
    demi = limite // 2
    return f"{texte[:demi]!r} ... {texte[-20:]!r} (len={len(texte)})"


def _entree_exacte(texte: str, limite: int = 160) -> str:
    """Entrée exacte : repr direct, ou plage répétée compactée sans ambiguïté."""
    if len(texte) <= limite:
        return repr(texte)
    meilleure_longueur, debut = 0, 0
    i = 0
    while i < len(texte):
        j = i + 1
        while j < len(texte) and texte[j] == texte[i]:
            j += 1
        if j - i > meilleure_longueur:
            meilleure_longueur, debut = j - i, i
        i = j
    if meilleure_longueur >= 40:
        fin = debut + meilleure_longueur
        morceaux = []
        if debut > 0:
            morceaux.append(repr(texte[:debut]))
        morceaux.append(f"{texte[debut]!r} * {meilleure_longueur}")
        if fin < len(texte):
            morceaux.append(repr(texte[fin:]))
        return " + ".join(morceaux)
    return f"{texte[:80]!r} ... {texte[-20:]!r} (len={len(texte)})"


def _unicode_aleatoire(rng: random.Random, longueur: int) -> str:
    """Unicode aléatoire en points de code valides (hors substituts D800–DFFF)."""
    morceaux: list[str] = []
    for _ in range(longueur):
        while True:
            cp = rng.randint(0, 0x10FFFF)
            if 0xD800 <= cp <= 0xDFFF:
                continue
            morceaux.append(chr(cp))
            break
    return "".join(morceaux)


def _refus_nomme(enveloppe: dict) -> bool:
    """Vrai si l'enveloppe porte un refus dict avec un code non vide."""
    refus = enveloppe.get("refus") if isinstance(enveloppe, dict) else None
    return (isinstance(refus, dict)
            and isinstance(refus.get("code"), str)
            and bool(refus["code"]))


def _enveloppe_ok(enveloppe) -> bool:
    return isinstance(enveloppe, dict) and isinstance(enveloppe.get("ok"), bool)


# --------------------------------------------------------------------------- générateurs

def _surfaces_adverses(rng: random.Random) -> list[tuple[str, str, str | None]]:
    """300 chaînes/surfaces adversariales déterministes pour formats.py."""
    cas: list[tuple[str, str, str | None]] = []

    def ajoute(nom: str, surface: str, fid: str | None = None) -> None:
        cas.append((nom, surface, fid))

    # 1) vides et espaces (3)
    ajoute("vide", "", "json-rsn")
    ajoute("espaces", " ")
    ajoute("espaces_controle", " \t\r\n \x0b\x0c ", "console-texte")

    # 2) très longues ~5 000 caractères (7)
    ajoute("long_5000_nuls", "\x00" * 5000, "console-texte")
    ajoute("long_5000_crlf", "\r\n" * 2500, None)
    ajoute("long_5000_guillemets", '"' * 5000, "json-rsn")
    ajoute("long_5000_unicode", _unicode_aleatoire(rng, 5000), None)
    ajoute("long_5000_html_malforme", "<script>" * 625, "html")
    ajoute("long_5000_markdown_malforme", "> " * 2500, "markdown")
    ajoute("long_5000_json_tronque_entier_geant", '{"type":' + "9" * 4992, "json-rsn")

    # 3) octets nuls (20)
    alphabet_nuls = "abcXYZ0123 \t\r\n\x00\x01\"'\\<{}[]#>-:/=\x7f"
    for i in range(20):
        s = "".join(rng.choice(alphabet_nuls) for _ in range(rng.randint(1, 40)))
        pos = rng.randint(0, len(s))
        s = s[:pos] + "\x00" + s[pos:]
        ajoute(f"octet_nul_{i}", s)

    # 4) retours chariot / sauts de ligne (20)
    alphabet_crlf = "abcXYZ0123\r\n\t \x00\"'<{}#>-"
    for i in range(20):
        s = "".join(rng.choice(alphabet_crlf) for _ in range(rng.randint(1, 40)))
        pos = rng.randint(0, len(s))
        s = s[:pos] + "\r\n" + s[pos:]
        ajoute(f"crlf_{i}", s)

    # 5) guillemets et échappements (20)
    alphabet_guillemets = "\"'`\\/abcXYZ 0123{}[]\n\r\x00"
    for i in range(20):
        s = "".join(rng.choice(alphabet_guillemets) for _ in range(rng.randint(1, 50)))
        pos = rng.randint(0, len(s))
        s = s[:pos] + rng.choice(['"', "'", '\\"', "'''"]) + s[pos:]
        ajoute(f"guillemets_{i}", s)

    # 6) JSON tronqué ou malformé (30)
    fixtures_json = [
        '{"type":', '{"type":"document"', '{"type":"document","titre":',
        '{"type":"document","titre":"x"', '{"type":"document","titre":"x","paragraphes":[',
        '[', '[{', '{"a":', '{"verbe":"jouer"', '{"evenement":"action"',
    ]
    for i in range(30):
        if i < len(fixtures_json):
            s = fixtures_json[i]
        else:
            base = rng.choice(fixtures_json)
            if rng.random() < 0.5:
                queue = '"' + _unicode_aleatoire(rng, rng.randint(0, 20))
            else:
                queue = "".join(
                    rng.choice('{}[],:"\\0123456789abcxyz \n\t')
                    for _ in range(rng.randint(0, 25))
                )
            s = base + queue
        ajoute(f"json_tronque_{i}", s)

    # 7) HTML malformé (30)
    fixtures_html = [
        "<script>alert(1)</script>", "<script>", "<html><body><h1>x</h1>",
        "<p>", "<p>x</p></div>", '<html lang="fr"><body><h1>T</h1><blink>x</blink></body></html>',
        "<!doctype html><html><body><h1>T</h1>", "<h1>T</h1><p>unclosed",
        "<ul><li>a<li>b</ul>", "<html><body></body></html>", "<h1></h1>", "<p></p>",
        "<<<>>>", "<div><p>x</p></div>", "<!doctype html><script>x</script>",
        "<html><body><h1>a & b</h1><p>&inconnu; &#xZZ;</p></body></html>",
        "<title>t</title>",
        '<html><head><meta charset="utf-8"></head><body><h1>T</h1></body></html>',
    ]
    balises = ("<p>", "</p>", "<h1>", "</h1>", "<script>", "</script>",
               "<li>", "<ul>", "<blink>", "<div>", "<!--", "-->", "<!doctype")
    for i in range(30):
        if i < len(fixtures_html):
            s = fixtures_html[i]
        else:
            s = rng.choice(fixtures_html) + "".join(
                rng.choice(balises) for _ in range(rng.randint(1, 6))
            )
            if rng.random() < 0.3:
                s += _unicode_aleatoire(rng, rng.randint(0, 12))
        ajoute(f"html_malforme_{i}", s)

    # 8) Markdown malformé (30)
    fixtures_md = [
        "#", "# ", "### titre", "> p", "- item", "# titre\n> p\n- item",
        "# titre\n# deuxième", "# titre\nligne libre", "# titre\nPARAGRAPHE: x",
        "TITRE: x\n", "# titre\n> p\\q", "# titre\n- item\\x", "> \n> ",
        "- \n- ", "# \n> ", "#titre", "#  titre", "> - #", "# titre\n\n> p",
        "- item\n# titre", "# titre\n\t> p", "# titre\n> p\r\n- i",
    ]
    for i in range(30):
        if i < len(fixtures_md):
            s = fixtures_md[i]
        else:
            s = rng.choice(fixtures_md) + "\n" + rng.choice(
                ["# ", "> ", "- ", "#", ">", "-", "ligne", "\\q", "\x00"]
            ) + _unicode_aleatoire(rng, rng.randint(0, 8))
        ajoute(f"markdown_malforme_{i}", s)

    # 9) console malformée (10)
    fixtures_console = [
        "TITRE:x", "TITRE: x\nPARAGRAPHE: \\q", "ITEM: x\n", "PARAGRAPHE: x\n",
        "TITRE: x\n\nPARAGRAPHE: y", "TITRE: a\nTITRE: b", "  TITRE: x",
        "TITRE: x\rPARAGRAPHE: y", "TITRE: " + "a" * 200, "TITRE: x\nITEM: y\\",
    ]
    for i, s in enumerate(fixtures_console):
        ajoute(f"console_malforme_{i}", s)

    # 10) formats inconnus (20)
    fixtures_inconnus = [
        "inconnu", "xml", "yaml", "toml", "ini", "csv", "FORMAT: inconnu",
        "format=xyz", '<?xml version="1.0"?><doc/>', "<yaml><a/></yaml>",
        "---\na: 1\n---", "---json---", "unknown-format\nTITRE: x",
        "application/json", "text/html", "format:inconnu", "id=xyz",
        '{"format":"inconnu"}', "[format inconnu]", "bin\x00\xff",
    ]
    for i, s in enumerate(fixtures_inconnus):
        ajoute(f"format_inconnu_{i}", s)

    # 11) Unicode aléatoire (110)
    for i in range(110):
        s = _unicode_aleatoire(rng, rng.randint(0, 80))
        ajoute(f"unicode_aleatoire_{i}", s)

    # Complète les formats non forcés par cycle déterministe.
    resultat: list[tuple[str, str, str | None]] = []
    for idx, (nom, surface, fid) in enumerate(cas):
        if fid is None:
            fid = FIDS_ESSENCE[idx % len(FIDS_ESSENCE)]
        resultat.append((nom, surface, fid))
    return resultat


def _jeton_aleatoire(rng: random.Random, n: int) -> str:
    alphabet = "abcXYZ0123'\"/\\-_.=+*$"
    return "".join(rng.choice(alphabet) for _ in range(max(1, n)))


def _payload_aleatoire(rng: random.Random, n: int) -> str:
    if rng.random() < 0.5:
        return _jeton_aleatoire(rng, n)
    return _unicode_aleatoire(rng, n)


def _surfaces_action_adverses(rng: random.Random) -> list[tuple[str, str, str]]:
    """100 surfaces d'action aléatoires/invalides (toutes doivent être refusées)."""
    cas: list[tuple[str, str, str]] = []

    def ajoute(nom: str, surface: str, fmt: str) -> None:
        cas.append((nom, surface, fmt))

    # 24 cas invalides explicites (8 par format)
    ajoute("console_vide", "", "commande-console")
    ajoute("console_sans_cible", "jouer", "commande-console")
    ajoute("console_verbe_inconnu", "voler case:0", "commande-console")
    ajoute("console_cible_invalide", "jouer case:9", "commande-console")
    ajoute("console_param_manquant", "traduire texte de=fr vers=en", "commande-console")
    ajoute("console_param_hors_enum",
           "traduire texte de=fr vers=en texte=x mode=magique", "commande-console")
    ajoute("console_param_inconnu", "jouer case:4 foo=1", "commande-console")
    ajoute("console_guillemet_ouvert", 'jouer case:4 "', "commande-console")

    ajoute("http_vide", "", "requete-http")
    ajoute("http_accolade", "{", "requete-http")
    ajoute("http_null", "null", "requete-http")
    ajoute("http_liste", "[]", "requete-http")
    ajoute("http_cle_inconnue", '{"verbe":"jouer","cible":"case:4","x":1}', "requete-http")
    ajoute("http_sans_cible", '{"verbe":"jouer"}', "requete-http")
    ajoute("http_verbe_inconnu", '{"verbe":"voler","cible":"case:0"}', "requete-http")
    ajoute("http_cible_invalide", '{"verbe":"jouer","cible":"case:9"}', "requete-http")

    ajoute("ui_vide", "", "evenement-ui")
    ajoute("ui_accolade", "{", "evenement-ui")
    ajoute("ui_mauvais_evenement",
           '{"evenement":"autre","verbe":"jouer","cible":"case:4"}', "evenement-ui")
    ajoute("ui_sans_cible", '{"evenement":"action","verbe":"jouer"}', "evenement-ui")
    ajoute("ui_cle_inconnue",
           '{"evenement":"action","verbe":"jouer","cible":"case:4","x":1}', "evenement-ui")
    ajoute("ui_verbe_inconnu",
           '{"evenement":"action","verbe":"voler","cible":"case:0"}', "evenement-ui")
    ajoute("ui_cible_invalide",
           '{"evenement":"action","verbe":"jouer","cible":"case:9"}', "evenement-ui")
    ajoute("ui_parametres_non_objet",
           '{"evenement":"action","verbe":"jouer","cible":"case:4","parametres":"x"}',
           "evenement-ui")

    # 25 surfaces console aléatoires, construites invalides par le verbe ou un jeton en trop
    for i in range(25):
        if i < 15:
            verbe = f"inconnu_{i}_{rng.choice(['voler', 'danser', 'xyz', 'manger'])}"
            cible = rng.choice(["case:0", "texte", _jeton_aleatoire(rng, 8)])
            surface = f"{verbe} {cible}"
            if rng.random() < 0.5:
                surface += " " + _payload_aleatoire(rng, rng.randint(1, 12))
        else:
            extra = _jeton_aleatoire(rng, rng.randint(1, 10))
            surface = f"jouer case:4 {extra}"
        ajoute(f"console_aleatoire_{i}", surface, "commande-console")

    # 25 surfaces HTTP aléatoires invalides
    for i in range(25):
        if i < 12:
            base = json.dumps(
                {"domaine": rng.choice(["morpion", "maths", "traduction", "inconnu"]),
                 "verbe": rng.choice(["jouer", "calculer", "traduire", "voler"]),
                 "cible": rng.choice(["case:4", "formule:2^3", "texte", "zzz"]),
                 "parametres": {}},
                ensure_ascii=False, sort_keys=True,
            )
            corruption = rng.randint(1, 5)
            surface = base[:-corruption]
        elif i < 21:
            obj = {
                "verbe": rng.choice(["jouer", "voler", "calculer"]),
                "cible": rng.choice(["case:4", "case:9", "formule:1"]),
                "x_inconnu": _payload_aleatoire(rng, rng.randint(0, 10)),
            }
            surface = json.dumps(obj, ensure_ascii=False, sort_keys=True)
        elif i < 24:
            surface = rng.choice([
                '{"verbe": 123, "cible": "case:4"}',
                '{"cible": "case:4"}',
                '{"verbe": "jouer", "cible": 54321}',
            ])
        else:
            # JSON valide, mais entier géant (> limite Python 4300 chiffres) : surface
            # invalide (cible non textuelle) qui doit donner un refus nommé.
            surface = '{"verbe":"jouer","cible":' + "9" * 5000 + "}"
        ajoute(f"http_aleatoire_{i}", surface, "requete-http")

    # 26 surfaces UI aléatoires invalides
    for i in range(26):
        if i < 10:
            base = json.dumps(
                {"evenement": "action",
                 "domaine": rng.choice(["morpion", "maths", "traduction", "inconnu"]),
                 "verbe": rng.choice(["jouer", "calculer", "traduire", "voler"]),
                 "cible": rng.choice(["case:4", "formule:2^3", "texte", "zzz"]),
                 "parametres": {}},
                ensure_ascii=False, sort_keys=True,
            )
            surface = base[:-rng.randint(1, 5)]
        elif i < 20:
            if rng.random() < 0.5:
                obj = {
                    "evenement": rng.choice(["autre", "click", "", None]),
                    "verbe": "jouer",
                    "cible": "case:4",
                }
            else:
                obj = {
                    "evenement": "action",
                    "verbe": "jouer",
                    "cible": "case:4",
                    "x_inconnu": _payload_aleatoire(rng, rng.randint(0, 10)),
                }
            surface = json.dumps(obj, ensure_ascii=False, sort_keys=True)
        else:
            surface = rng.choice([
                '{"evenement":"action","verbe":"jouer"}',
                '{"evenement":"action","verbe":"jouer","cible":123}',
                '{"evenement":"action","verbe":"jouer","cible":"case:4","parametres":"x"}',
                '{"evenement":"action","verbe":"voler","cible":"case:0"}',
                '{"evenement":"action","verbe":"jouer","cible":"case:9"}',
                '{"evenement":"action","verbe":"jouer","cible":"case:4","parametres":[1]}',
            ])
        ajoute(f"ui_aleatoire_{i}", surface, "evenement-ui")

    return cas


def _surface_aleatoire(rng: random.Random) -> str:
    choix = rng.randint(0, 4)
    if choix == 0:
        return _unicode_aleatoire(rng, rng.randint(0, 40))
    if choix == 1:
        alphabet = "abcXYZ0123 \t\r\n\x00\"'\\<{}[]#>-:=/"
        return "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 50)))
    if choix == 2:
        return rng.choice(["", " ", "\x00", "\r\n", '{"type":', "<script>",
                           "# ", "> ", "- ", '"'])
    if choix == 3:
        return rng.choice([
            "jouer case:4", "voler case:0", "jouer case:9",
            '{"verbe":"jouer","cible":"case:4"}',
            '{"evenement":"action","verbe":"jouer","cible":"case:4"}',
            "traduire texte de=fr vers=en texte='Le chat dort.'",
        ])
    # Surface JSON valide avec un entier géant : cas adversarial réaliste.
    return '{"verbe":"jouer","cible":' + "9" * rng.randint(4301, 4600) + "}"


def _sequences_evenements(rng: random.Random) -> list[list[object]]:
    """20 séquences d'événements : types valides, inconnus, formes malformées."""
    types = ("demande", "choix", "confirmation", "interruption", "annulation",
             "manger", "inconnu", "")
    sequences: list[list[object]] = []
    for _ in range(20):
        sequence: list[object] = []
        for _ in range(rng.randint(1, 12)):
            if rng.random() < 0.05:
                sequence.append(rng.choice([{}, None, [], "texte", {"type": None}]))
                continue
            typ = rng.choice(types)
            if typ == "demande":
                evt: dict = {"type": "demande"}
                if rng.random() < 0.95:
                    evt["surface"] = _surface_aleatoire(rng)
                if rng.random() < 0.95:
                    evt["format"] = rng.choice(FORMATS_ACTION + ("inconnu", "", None))
                if rng.random() < 0.2:
                    evt["domaine"] = rng.choice(["morpion", "maths", "traduction", "inconnu"])
                if rng.random() < 0.05:
                    evt["extra_inconnu"] = 1
                sequence.append(evt)
            elif typ == "choix":
                sequence.append({
                    "type": "choix",
                    "choix": rng.choice(["c1", "c2", "c0", "c9", "", "candidat",
                                         _unicode_aleatoire(rng, rng.randint(0, 8))]),
                })
            elif typ == "confirmation":
                evt = {"type": "confirmation"}
                if rng.random() < 0.9:
                    evt["confirme"] = rng.choice([True, False, True, False, "oui", None])
                sequence.append(evt)
            else:
                sequence.append({"type": typ})
        sequences.append(sequence)
    return sequences


def _textes_adverses_socle(rng: random.Random) -> list[str]:
    """10 textes adverses : Unicode, longueur 300, contrôles, patchs."""
    return [
        "Le chat dort.",
        "a" * 300,
        _unicode_aleatoire(rng, 300),
        "\x00\x01\x02\x03\x04\x05\x06\x07\x08\x0b\x0c\x0e\x0f\x7f",
        "Le chat\x00 dort.\r\n",
        "é" * 300,
        "e\u0301" * 150,
        "\u200f\u202e\u2066\u2069" * 75,
        "😀﷽𠀀𝕳" * 75,
        "Le dragon dort.",
    ]


# --------------------------------------------------------------------------- tests

class TestFuzzFormats(unittest.TestCase):
    def test_300_surfaces_adversariales(self):
        rng = _rng()
        cas = _surfaces_adverses(rng)
        self.assertEqual(len(cas), 300)
        erreurs: list[str] = []
        for nom, surface, fid in cas:
            operations = (
                ("lire", lambda s=surface, f=fid: F.lire(s, f)),
                ("miroir", lambda s=surface, f=fid: F.miroir(s, f)),
                ("detecte", lambda s=surface: F.detecte(s)),
            )
            for operation, appel in operations:
                try:
                    r1 = appel()
                    r2 = appel()
                except Exception as exc:  # noqa: BLE001 - propriété « aucune exception »
                    erreurs.append(
                        f"{operation} a levé {type(exc).__name__}: {exc} | "
                        f"attendu=aucune exception, obtenu={type(exc).__name__}: {exc} | "
                        f"cas={nom} fid={fid!r} len={len(surface)} "
                        f"entrée_exacte={_entree_exacte(surface)} graine={GRAINE}"
                    )
                    continue
                if not _enveloppe_ok(r1) or not _enveloppe_ok(r2):
                    erreurs.append(
                        f"{operation} n'a pas rendu d'enveloppe dict avec ok booléen | "
                        f"cas={nom} fid={fid!r} obtenu={_apercu(repr(r1))}"
                    )
                    continue
                if r1["ok"] is False and not _refus_nomme(r1):
                    erreurs.append(
                        f"{operation} ok=False sans refus nommé | cas={nom} "
                        f"fid={fid!r} refus={r1.get('refus')!r}"
                    )
                if _canon(r1) != _canon(r2):
                    erreurs.append(
                        f"{operation} non déterministe | cas={nom} fid={fid!r} "
                        f"entrée_exacte={_entree_exacte(surface)} graine={GRAINE}"
                    )
        if erreurs:
            self.fail("fuzz formats adversarial : "
                      + f"{len(erreurs)} anomalie(s) sur {len(cas)} surfaces\n"
                      + "\n".join(erreurs[:12]))

    def test_controles_positifs_formats(self):
        corps = {"type": "document", "titre": "Titre", "paragraphes": ["Un paragraphe."],
                 "liste": ["item"]}
        for fid in F.formats_ids():
            with self.subTest(format=fid):
                rendu = F.rendre(corps, fid, langue="fr")
                self.assertTrue(rendu["ok"], rendu.get("refus"))
                lu = F.lire(rendu["surface"], fid)
                self.assertTrue(lu["ok"], lu.get("refus"))
                self.assertEqual(lu["corps"], corps)
                miroir = F.miroir(rendu["surface"], fid)
                self.assertTrue(miroir["ok"], miroir.get("refus"))
                self.assertTrue(miroir["miroir"]["exact"])
                detection = F.detecte(rendu["surface"])
                self.assertTrue(detection["ok"], detection.get("refus"))
                self.assertEqual(detection["format"], fid)


class TestFuzzActions(unittest.TestCase):
    def test_100_surfaces_action_adversariales(self):
        rng = _rng()
        cas = _surfaces_action_adverses(rng)
        self.assertEqual(len(cas), 100)
        vus_par_format = {fid: 0 for fid in FORMATS_ACTION}
        erreurs: list[str] = []
        for nom, surface, fmt in cas:
            vus_par_format[fmt] += 1
            try:
                r1 = A.interpreter(surface, fmt)
                r2 = A.interpreter(surface, fmt)
            except Exception as exc:  # noqa: BLE001 - propriété « aucune exception »
                erreurs.append(
                    f"A.interpreter a levé {type(exc).__name__}: {exc} | "
                    f"attendu=aucune exception, obtenu={type(exc).__name__}: {exc} | "
                    f"cas={nom} format={fmt!r} len={len(surface)} "
                    f"entrée_exacte={_entree_exacte(surface)} graine={GRAINE}"
                )
                continue
            if not _enveloppe_ok(r1) or not _enveloppe_ok(r2):
                erreurs.append(
                    f"A.interpreter sans enveloppe dict/ok booléen | cas={nom} "
                    f"format={fmt!r} obtenu={_apercu(repr(r1))}"
                )
                continue
            if r1["ok"] is not False:
                erreurs.append(
                    f"A.interpreter a accepté une surface invalide (ok silencieux) | "
                    f"cas={nom} format={fmt!r} entrée_exacte={_entree_exacte(surface)}"
                )
            elif not _refus_nomme(r1):
                erreurs.append(
                    f"A.interpreter refus sans code nommé | cas={nom} format={fmt!r} "
                    f"refus={r1.get('refus')!r}"
                )
            if _canon(r1) != _canon(r2):
                erreurs.append(
                    f"A.interpreter non déterministe | cas={nom} format={fmt!r} "
                    f"entrée_exacte={_entree_exacte(surface)} graine={GRAINE}"
                )
        for fid in FORMATS_ACTION:
            self.assertGreater(vus_par_format[fid], 0, f"aucune surface testée pour {fid}")
        if erreurs:
            self.fail("fuzz actions adversarial : "
                      + f"{len(erreurs)} anomalie(s) sur {len(cas)} surfaces\n"
                      + "\n".join(erreurs[:12]))

    def test_controle_positif_action(self):
        for surface, fmt in (
            ("jouer case:4", "commande-console"),
            ('{"domaine":"morpion","verbe":"jouer","cible":"case:4","parametres":{}}',
             "requete-http"),
            ('{"evenement":"action","domaine":"morpion","verbe":"jouer",'
             '"cible":"case:4","parametres":{}}', "evenement-ui"),
        ):
            with self.subTest(format=fmt):
                r = A.interpreter(surface, fmt)
                self.assertTrue(r["ok"], r.get("refus"))
                self.assertEqual(r["corps"]["cible"], "case:4")


class TestFuzzInteraction(unittest.TestCase):
    def test_20_sequences_evenements_adversariaux(self):
        rng = _rng()
        sequences = _sequences_evenements(rng)
        self.assertEqual(len(sequences), 20)
        erreurs: list[str] = []
        for index, sequence in enumerate(sequences):
            s1 = I.Session()
            s2 = I.Session()
            res1: list[dict] = []
            res2: list[dict] = []
            for position, evt in enumerate(sequence):
                avant = s1.courant()
                try:
                    r1 = s1.evenement(evt)
                    r2 = s2.evenement(evt)
                except Exception as exc:  # noqa: BLE001 - propriété « aucune exception »
                    erreurs.append(
                        f"Session.evenement a levé {type(exc).__name__}: {exc} | "
                        f"attendu=aucune exception, obtenu={type(exc).__name__}: {exc} | "
                        f"séquence={index} position={position} "
                        f"evt_exact={_entree_exacte(repr(evt))} graine={GRAINE}"
                    )
                    break
                res1.append(r1)
                res2.append(r2)
                if not _enveloppe_ok(r1) or not _enveloppe_ok(r2):
                    erreurs.append(
                        f"Session.evenement sans enveloppe dict/ok booléen | "
                        f"séquence={index} position={position} obtenu={_apercu(repr(r1))}"
                    )
                    continue
                if r1["ok"] is False:
                    if not _refus_nomme(r1):
                        erreurs.append(
                            f"Session.evenement refus sans code nommé | "
                            f"séquence={index} position={position} evt={evt!r}"
                        )
                        continue
                    code = r1["refus"]["code"]
                    apres = s1.courant()
                    if apres["empreinte"] != avant["empreinte"]:
                        erreurs.append(
                            f"état modifié après refus (empreinte changée) | "
                            f"séquence={index} position={position} "
                            f"evt_exact={_entree_exacte(repr(evt))} "
                            f"refus={code} avant={avant['empreinte']} "
                            f"apres={apres['empreinte']} graine={GRAINE}"
                        )
                    elif code not in TRANSITIONS_REFUS_CONTRAT and apres != avant:
                        erreurs.append(
                            f"état complet modifié après refus | séquence={index} "
                            f"position={position} evt_exact={_entree_exacte(repr(evt))} "
                            f"refus={code}"
                        )
                if _canon(r1) != _canon(r2):
                    erreurs.append(
                        f"Session.evenement non déterministe (même séquence, deux "
                        f"sessions) | séquence={index} position={position} "
                        f"evt_exact={_entree_exacte(repr(evt))} graine={GRAINE}"
                    )
            if _canon(res1) != _canon(res2) or s1.courant() != s2.courant():
                erreurs.append(
                    f"rejeu de séquence non déterministe | séquence={index} "
                    f"graine={GRAINE} evts={_entree_exacte(repr(sequence))}"
                )
        if erreurs:
            self.fail("fuzz interaction adversarial : "
                      + f"{len(erreurs)} anomalie(s) sur {len(sequences)} séquences\n"
                      + "\n".join(erreurs[:12]))

    def test_controle_positif_interaction(self):
        s = I.Session()
        r = s.evenement({"type": "demande", "surface": "jouer case:4",
                         "format": "commande-console"})
        self.assertTrue(r["ok"], r.get("refus"))
        self.assertEqual(r["etat"]["statut"], "settled")
        self.assertIsNotNone(r.get("action"))


class TestFuzzSocle(unittest.TestCase):
    def test_10_textes_adverses(self):
        rng = _rng()
        textes = _textes_adverses_socle(rng)
        self.assertEqual(len(textes), 10)
        erreurs: list[str] = []
        for index, texte in enumerate(textes):
            s1 = S.Socle()
            s2 = S.Socle()
            try:
                r1 = s1.enregistrer(texte, langue="fr")
                r2 = s2.enregistrer(texte, langue="fr")
            except Exception as exc:  # noqa: BLE001 - propriété « aucune exception »
                erreurs.append(
                    f"Socle.enregistrer a levé {type(exc).__name__}: {exc} | "
                    f"attendu=aucune exception, obtenu={type(exc).__name__}: {exc} | "
                    f"texte={index} len={len(texte)} "
                    f"texte_exact={_entree_exacte(texte)} graine={GRAINE}"
                )
                continue
            if not _enveloppe_ok(r1) or not _enveloppe_ok(r2):
                erreurs.append(
                    f"Socle.enregistrer sans enveloppe dict/ok booléen | texte={index}"
                )
                continue
            if r1["ok"] is False:
                if not _refus_nomme(r1):
                    erreurs.append(
                        f"Socle.enregistrer refus sans code nommé | texte={index} "
                        f"refus={r1.get('refus')!r}"
                    )
                continue
            # Déterminisme : deux socles frais produisent le même objet et le même résultat.
            if _canon(r1) != _canon(r2):
                erreurs.append(
                    f"Socle.enregistrer non déterministe | texte={index} "
                    f"len={len(texte)} graine={GRAINE}"
                )
            # Ré-enregistrer sur le même socle garde le même id/corps (idempotence).
            try:
                r1b = s1.enregistrer(texte, langue="fr")
            except Exception as exc:  # noqa: BLE001
                erreurs.append(
                    f"Socle.enregistrer (bis) a levé {type(exc).__name__}: {exc} | "
                    f"texte={index} graine={GRAINE}"
                )
                continue
            if not r1b.get("ok") or r1b["objet"]["id"] != r1["objet"]["id"]:
                erreurs.append(
                    f"Socle.enregistrer (bis) id instable | texte={index} "
                    f"id1={r1['objet']['id']!r} id2={r1b.get('objet', {}).get('id')!r}"
                )
            try:
                d1 = s1.decoder(r1["objet"])
                d2 = s1.decoder(r1["objet"])
                d_id = s1.decoder(r1["objet"]["id"])
            except Exception as exc:  # noqa: BLE001 - propriété « aucune exception »
                erreurs.append(
                    f"Socle.decoder a levé {type(exc).__name__}: {exc} | "
                    f"attendu=aucune exception, obtenu={type(exc).__name__}: {exc} | "
                    f"texte={index} len={len(texte)} "
                    f"texte_exact={_entree_exacte(texte)} graine={GRAINE}"
                )
                continue
            for nom_appel, d in (("objet", d1), ("objet_bis", d2), ("id", d_id)):
                if not _enveloppe_ok(d):
                    erreurs.append(
                        f"Socle.decoder ({nom_appel}) sans enveloppe dict/ok booléen | "
                        f"texte={index}"
                    )
                elif d["ok"] is False and not _refus_nomme(d):
                    erreurs.append(
                        f"Socle.decoder ({nom_appel}) refus sans code nommé | "
                        f"texte={index} refus={d.get('refus')!r}"
                    )
            if d1.get("ok") is not True:
                erreurs.append(
                    f"Socle.decoder a refusé un texte pourtant enregistré | "
                    f"texte={index} refus={d1.get('refus')!r}"
                )
                continue
            if d1.get("texte") != texte:
                erreurs.append(
                    f"Socle.decoder non fidèle | texte={index} len={len(texte)} "
                    f"attendu={_apercu(texte)} obtenu={_apercu(str(d1.get('texte')))} "
                    f"graine={GRAINE}"
                )
            if not (_canon(d1) == _canon(d2) == _canon(d_id)):
                erreurs.append(
                    f"Socle.decoder non déterministe | texte={index} "
                    f"len={len(texte)} graine={GRAINE}"
                )
        if erreurs:
            self.fail("fuzz socle adversarial : "
                      + f"{len(erreurs)} anomalie(s) sur {len(textes)} textes\n"
                      + "\n".join(erreurs[:12]))

    def test_controle_positif_socle(self):
        so = S.Socle()
        r = so.enregistrer("Le chat dort.", langue="fr")
        self.assertTrue(r["ok"], r.get("refus"))
        d = so.decoder(r["objet"])
        self.assertTrue(d["ok"], d.get("refus"))
        self.assertEqual(d["texte"], "Le chat dort.")


class TestControlesNegatifs(unittest.TestCase):
    def test_entrees_invalides_refus_nommes_et_non_silencieux(self):
        cas = [
            ("formats_lire_json_tronque",
             lambda: F.lire('{"type":', "json-rsn"), "FORMAT_ILLISIBLE"),
            ("formats_lire_format_inconnu",
             lambda: F.lire("TITRE: x\n", "inconnu"), "FORMAT_INCONNU"),
            ("formats_miroir_vide",
             lambda: F.miroir("", "console-texte"), "FORMAT_ILLISIBLE"),
            ("formats_detecte_inconnu",
             lambda: F.detecte("qqchose sans format"), "FORMAT_INCONNU"),
            ("actions_verbe_inconnu",
             lambda: A.interpreter("voler case:0", "commande-console"), "ACTION_INCONNUE"),
            ("actions_cible_invalide",
             lambda: A.interpreter("jouer case:9", "commande-console"), "CIBLE_INVALIDE"),
            ("actions_json_invalide",
             lambda: A.interpreter("{", "requete-http"), "FORMAT_ILLISIBLE"),
            ("interaction_evenement_inconnu",
             lambda: I.Session().evenement({"type": "manger"}), "EVENEMENT_INCONNU"),
            ("interaction_action_inconnue",
             lambda: I.Session().evenement({"type": "demande", "surface": "voler case:0",
                                            "format": "commande-console"}),
             "ACTION_INCONNUE"),
            ("socle_texte_vide",
             lambda: S.Socle().enregistrer(""), "TEXTE_INVALIDE"),
            ("socle_objet_inconnu",
             lambda: S.Socle().lire("inconnu"), "OBJET_INCONNU"),
        ]
        for nom, appel, code_attendu in cas:
            with self.subTest(cas=nom):
                try:
                    r = appel()
                except Exception as exc:  # noqa: BLE001
                    self.fail(f"{nom} : exception non rattrapée "
                              f"{type(exc).__name__}: {exc} (graine={GRAINE})")
                self.assertIsInstance(r, dict, nom)
                self.assertIs(r.get("ok"), False,
                              f"{nom} : ok silencieux au lieu d'un refus nommé ({r!r})")
                self.assertTrue(_refus_nomme(r), f"{nom} : refus sans code ({r.get('refus')!r})")
                self.assertEqual(r["refus"]["code"], code_attendu, nom)


if __name__ == "__main__":
    unittest.main(verbosity=2)
