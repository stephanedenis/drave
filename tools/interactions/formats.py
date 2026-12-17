#!/usr/bin/env python3
"""formats.py — I01 : le contrat `BlocFormat`, le registre et six formats pilotes.

Un **format** est une **surface** comme une langue : il rend un corps neutre en surface et le
relit ; le format vit dans l'**annotation**, jamais dans le corps. Six formats pilotes :
`console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv`. Le contrat est dans
[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 3.1 et la
fiche [`I01-formats.md`](../../docs/pilotage/backlog/I01-formats.md).

Usage :
  python3 -m tools.interactions.formats --porte
  python3 -m tools.interactions.formats --mesure reports/i01-formats.json
  python3 -m tools.interactions.formats --demo
"""
from __future__ import annotations

import argparse
import csv
import html as _html
import io
import json
import pathlib
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import (  # noqa: E402
    Refus, canon_json, empreinte, enveloppe, enveloppe_refus, valide_annotation, valide_corps,
)
from tools.interactions.sondes import aplatir, features_texte, sonde  # noqa: E402

FORMATS_PATH = pathlib.Path(__file__).resolve().with_name("formats.json")
CLES_DOCUMENT = {"type", "titre", "paragraphes", "liste"}
CLES_FORMAT = {"id", "version", "description", "capacites", "refus"}
CLES_CAPACITES = {"lire", "rendre", "detecte", "miroir"}


# --------------------------------------------------------------------------- le corps neutre

def valide_document(corps: Any) -> dict:
    """Le corps neutre pilote : un document {type, titre, paragraphes, liste}, clés fermées."""
    valide_corps(corps)
    if not isinstance(corps, dict):
        raise Refus("CORPS_INVALIDE", "un document neutre est un objet")
    if set(corps) != CLES_DOCUMENT:
        raise Refus("CORPS_INVALIDE",
                    f"clés attendues exactement {sorted(CLES_DOCUMENT)}, reçues {sorted(corps)}")
    if corps["type"] != "document":
        raise Refus("CORPS_INVALIDE", "type attendu : document")
    if not isinstance(corps["titre"], str):
        raise Refus("CORPS_INVALIDE", "titre non textuel")
    for cle in ("paragraphes", "liste"):
        valeur = corps[cle]
        if not isinstance(valeur, list) or any(not isinstance(x, str) for x in valeur):
            raise Refus("CORPS_INVALIDE", f"{cle} doit être une liste de chaînes")
    textes = [corps["titre"], *corps["paragraphes"], *corps["liste"]]
    for texte in textes:
        try:
            texte.encode("utf-8")
        except UnicodeEncodeError as exc:
            raise Refus("CORPS_INVALIDE", "texte non encodable UTF-8 (surrogate isolé)") from exc
    return corps


# --------------------------------------------------------------------------- formats pilotes

class FormatBase:
    id = "?"
    ACCEPTES = ("FORMAT_INCONNU", "FORMAT_ILLISIBLE", "CORPS_INVALIDE")

    def capacites(self) -> dict:
        return {"lire": True, "rendre": True, "detecte": True, "miroir": True}

    def score_detection(self, surface: str) -> float:
        return 0.0

    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
        raise NotImplementedError

    def rendre(self, corps: dict, langue: str | None = None) -> str:
        raise NotImplementedError


def _echappe_console(s: str) -> str:
    return s.replace("\\", "\\\\").replace("\n", "\\n").replace("\r", "\\r")


def _deséchappe_console(s: str) -> str:
    out: list[str] = []
    i = 0
    while i < len(s):
        if s[i] == "\\" and i + 1 < len(s):
            c = s[i + 1]
            if c == "n":
                out.append("\n")
            elif c == "r":
                out.append("\r")
            elif c == "\\":
                out.append("\\")
            else:
                raise Refus("FORMAT_ILLISIBLE", f"échappement console inconnu : \\{c}")
            i += 2
            continue
        out.append(s[i])
        i += 1
    return "".join(out)


class ConsoleTexte(FormatBase):
    id = "console-texte"

    def score_detection(self, surface: str) -> float:
        # Le format console commence toujours par `TITRE: ` : ne regarder que la
        # première ligne non vide, sinon un champ CSV quoté multi-ligne contenant
        # une ligne `TITRE: x` était pris pour du console (0.95 > 0.9) — A91.
        for ligne in surface.splitlines():
            if not ligne.strip():
                continue
            return 0.95 if ligne.startswith("TITRE: ") else 0.0
        return 0.0

    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
        titre: str | None = None
        paragraphes: list[str] = []
        liste: list[str] = []
        for brute in surface.splitlines():
            if not brute:
                raise Refus("FORMAT_ILLISIBLE", "ligne vide dans le format console")
            if brute.startswith("TITRE: "):
                if titre is not None:
                    raise Refus("FORMAT_ILLISIBLE", "deux titres dans le format console")
                titre = _deséchappe_console(brute[len("TITRE: "):])
            elif brute.startswith("PARAGRAPHE: "):
                paragraphes.append(_deséchappe_console(brute[len("PARAGRAPHE: "):]))
            elif brute.startswith("ITEM: "):
                liste.append(_deséchappe_console(brute[len("ITEM: "):]))
            else:
                raise Refus("FORMAT_ILLISIBLE", f"ligne console non reconnue : {brute[:40]!r}")
        if titre is None:
            raise Refus("FORMAT_ILLISIBLE", "titre absent du format console")
        return {"type": "document", "titre": titre, "paragraphes": paragraphes,
                "liste": liste}, langue

    def rendre(self, corps: dict, langue: str | None = None) -> str:
        lignes = [f"TITRE: {_echappe_console(corps['titre'])}"]
        lignes += [f"PARAGRAPHE: {_echappe_console(p)}" for p in corps["paragraphes"]]
        lignes += [f"ITEM: {_echappe_console(x)}" for x in corps["liste"]]
        return "\n".join(lignes) + "\n"


class _ParseurHtml(HTMLParser):
    AUTORISES = {"html", "head", "meta", "title", "body", "h1", "p", "ul", "li"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.titre: str | None = None
        self.paragraphes: list[str] = []
        self.liste: list[str] = []
        self.langue: str | None = None
        self._buf: list[str] | None = None
        self._titre_buf: list[str] | None = None

    def handle_starttag(self, tag, attrs):
        if tag not in self.AUTORISES:
            raise Refus("FORMAT_ILLISIBLE", f"balise HTML non supportée : {tag}")
        if tag == "html":
            self.langue = dict(attrs).get("lang")
        elif tag in ("h1", "p", "li"):
            if self._buf is not None:
                raise Refus("FORMAT_ILLISIBLE", f"balise {tag} ouverte dans une autre")
            self._buf = []
        elif tag == "title":
            self._titre_buf = []

    def handle_startendtag(self, tag, attrs):
        if tag not in self.AUTORISES:
            raise Refus("FORMAT_ILLISIBLE", f"balise HTML non supportée : {tag}")

    def handle_data(self, data):
        if self._buf is not None:
            self._buf.append(data)
        elif self._titre_buf is not None:
            self._titre_buf.append(data)

    def handle_endtag(self, tag):
        if tag == "h1":
            if self._buf is None:
                raise Refus("FORMAT_ILLISIBLE", "h1 fermé sans ouverture")
            self.titre = "".join(self._buf)
            self._buf = None
        elif tag == "p":
            if self._buf is None:
                raise Refus("FORMAT_ILLISIBLE", "p fermé sans ouverture")
            self.paragraphes.append("".join(self._buf))
            self._buf = None
        elif tag == "li":
            if self._buf is None:
                raise Refus("FORMAT_ILLISIBLE", "li fermé sans ouverture")
            self.liste.append("".join(self._buf))
            self._buf = None
        elif tag == "title":
            self._titre_buf = None

    def termine(self) -> None:
        if self._buf is not None:
            raise Refus("FORMAT_ILLISIBLE", "balise HTML non fermée")
        if self.titre is None:
            raise Refus("FORMAT_ILLISIBLE", "h1 (titre) absent du HTML")


class Html(FormatBase):
    id = "html"

    def score_detection(self, surface: str) -> float:
        # La détection regarde le début de la surface : un contenu qui contient
        # « <html » (dans un JSON ou un Markdown) ne doit pas être pris pour du HTML.
        bas = surface.lstrip().lower()
        if bas.startswith(("<!doctype html", "<html", "<h1", "<p")):
            return 0.9
        return 0.0

    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
        parseur = _ParseurHtml()
        try:
            parseur.feed(surface)
            parseur.close()
        except Refus:
            raise
        except Exception as exc:  # noqa: BLE001
            raise Refus("FORMAT_ILLISIBLE", f"HTML invalide : {exc}") from exc
        parseur.termine()
        lang = parseur.langue or langue
        return {"type": "document", "titre": parseur.titre or "",
                "paragraphes": parseur.paragraphes, "liste": parseur.liste}, lang

    def rendre(self, corps: dict, langue: str | None = None) -> str:
        lang = _html.escape(langue or "und", quote=True)
        titre = _html.escape(corps["titre"], quote=False)
        morceaux = [
            "<!doctype html>",
            f'<html lang="{lang}">',
            f"<head><meta charset=\"utf-8\"><title>{titre}</title></head>",
            "<body>",
            f"<h1>{titre}</h1>",
        ]
        morceaux += [f"<p>{_html.escape(p, quote=False)}</p>" for p in corps["paragraphes"]]
        if corps["liste"]:
            morceaux.append("<ul>")
            morceaux += [f"<li>{_html.escape(x, quote=False)}</li>" for x in corps["liste"]]
            morceaux.append("</ul>")
        morceaux += ["</body>", "</html>", ""]
        return "\n".join(morceaux)


class JsonRsn(FormatBase):
    id = "json-rsn"

    def score_detection(self, surface: str) -> float:
        t = surface.lstrip()
        return 0.85 if t.startswith(("{", "[")) else 0.0

    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
        try:
            corps = json.loads(surface)
        except (json.JSONDecodeError, ValueError) as exc:
            raise Refus("FORMAT_ILLISIBLE", f"JSON invalide : {getattr(exc, 'msg', str(exc))}") from exc
        if not isinstance(corps, dict):
            raise Refus("FORMAT_ILLISIBLE", "le JSON-RSN doit être un objet")
        return corps, langue

    def rendre(self, corps: dict, langue: str | None = None) -> str:
        return canon_json(corps) + "\n"


class Markdown(FormatBase):
    id = "markdown"

    def score_detection(self, surface: str) -> float:
        for ligne in surface.splitlines():
            if not ligne.strip():
                continue
            return 0.95 if ligne.startswith("# ") else 0.0
        return 0.0

    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
        titre: str | None = None
        paragraphes: list[str] = []
        liste: list[str] = []
        for brute in surface.splitlines():
            if not brute.strip():
                continue
            if brute.startswith("# "):
                if titre is not None:
                    raise Refus("FORMAT_ILLISIBLE", "deux titres dans le format markdown")
                titre = _deséchappe_console(brute[len("# "):])
            elif brute.startswith("> "):
                paragraphes.append(_deséchappe_console(brute[len("> "):]))
            elif brute.startswith("- "):
                liste.append(_deséchappe_console(brute[len("- "):]))
            else:
                raise Refus("FORMAT_ILLISIBLE", f"ligne markdown non reconnue : {brute[:40]!r}")
        if titre is None:
            raise Refus("FORMAT_ILLISIBLE", "titre # absent du format markdown")
        return {"type": "document", "titre": titre, "paragraphes": paragraphes,
                "liste": liste}, langue

    def rendre(self, corps: dict, langue: str | None = None) -> str:
        morceaux = [f"# {_echappe_console(corps['titre'])}"]
        for p in corps["paragraphes"]:
            morceaux += ["", f"> {_echappe_console(p)}"]
        if corps["liste"]:
            morceaux.append("")
            morceaux += [f"- {_echappe_console(x)}" for x in corps["liste"]]
        return "\n".join(morceaux) + "\n"


def _echappe_xml(s: str) -> str:
    """Échappe strictement le texte XML ; `\\r` devient une référence pour survivre au parsing."""
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace("\r", "&#13;"))


class Xml(FormatBase):
    id = "xml"

    def score_detection(self, surface: str) -> float:
        t = surface.lstrip().lower()
        if t.startswith(("<?xml", "<document", "<!doctype document")):
            return 0.9
        return 0.0

    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
        try:
            parseur = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True, insert_pis=True))
            racine = ET.fromstring(surface, parser=parseur)
        except (ET.ParseError, ValueError, LookupError, TypeError) as exc:
            raise Refus("FORMAT_ILLISIBLE", f"XML invalide : {exc}") from exc
        titre, paragraphes, liste = _lire_document_xml(racine)
        return {"type": "document", "titre": titre, "paragraphes": paragraphes,
                "liste": liste}, langue

    def rendre(self, corps: dict, langue: str | None = None) -> str:
        def _valide_xml(texte: str) -> str:
            for c in texte:
                o = ord(c)
                if not (o in (0x9, 0xA, 0xD) or 0x20 <= o <= 0xD7FF
                        or 0xE000 <= o <= 0xFFFD or 0x10000 <= o <= 0x10FFFF):
                    raise Refus("CORPS_INVALIDE",
                                "caractère de contrôle interdit en XML")
            return texte
        _valide_xml(corps["titre"])
        for p in corps["paragraphes"]:
            _valide_xml(p)
        for x in corps["liste"]:
            _valide_xml(x)
        titre = _echappe_xml(corps["titre"])
        paragraphes = "".join(f"<p>{_echappe_xml(p)}</p>" for p in corps["paragraphes"])
        liste = "".join(f"<item>{_echappe_xml(x)}</item>" for x in corps["liste"])
        return (
            '<?xml version="1.0" encoding="utf-8"?>\n'
            f"<document><titre>{titre}</titre>"
            f"<paragraphes>{paragraphes}</paragraphes>"
            f"<liste>{liste}</liste></document>\n"
        )


def _refuse_xml(message: str) -> None:
    raise Refus("FORMAT_ILLISIBLE", message)


def _verifie_element_simple(el: ET.Element, role: str) -> str:
    """Un élément feuille sans attribut ni enfant, dont seul le texte est permis."""
    if not isinstance(el.tag, str):
        _refuse_xml(f"balise XML inconnue dans <{role}>")
    if el.attrib:
        _refuse_xml(f"attribut interdit sur <{role}> : {sorted(el.attrib)}")
    if len(el):
        _refuse_xml(f"balise inconnue dans <{role}>")
    return el.text or ""


def _lire_document_xml(racine: ET.Element) -> tuple[str, list[str], list[str]]:
    """Schéma XML fermé : `document` > `titre`, `paragraphes`/`p`, `liste`/`item`."""
    if not isinstance(racine.tag, str) or racine.tag != "document":
        _refuse_xml(f"racine XML attendue <document>, reçue <{racine.tag}>")
    if racine.attrib:
        _refuse_xml(f"attribut interdit sur <document> : {sorted(racine.attrib)}")
    if racine.text:
        _refuse_xml("texte inattendu dans <document>")
    enfants = list(racine)
    tags = [e.tag for e in enfants]
    for tag in tags:
        if not isinstance(tag, str) or tag not in {"titre", "paragraphes", "liste"}:
            _refuse_xml(f"balise XML inconnue : {tag!r}")
    if "titre" not in tags:
        _refuse_xml("titre absent du XML")
    for attendu in ("titre", "paragraphes", "liste"):
        if tags.count(attendu) != 1:
            _refuse_xml(f"<{attendu}> doit apparaître exactement une fois dans <document>")
    if tags != ["titre", "paragraphes", "liste"]:
        _refuse_xml(f"ordre des enfants de <document> invalide : {tags}")
    for enfant in enfants:
        if enfant.tail:
            _refuse_xml("texte inattendu entre les enfants de <document>")
    titre_el, paragraphes_el, liste_el = enfants
    titre = _verifie_element_simple(titre_el, "titre")
    paragraphes: list[str] = []
    if paragraphes_el.attrib:
        _refuse_xml(f"attribut interdit sur <paragraphes> : {sorted(paragraphes_el.attrib)}")
    if paragraphes_el.text:
        _refuse_xml("texte inattendu dans <paragraphes>")
    for enfant in paragraphes_el:
        if not isinstance(enfant.tag, str) or enfant.tag != "p":
            _refuse_xml(f"balise XML inconnue dans <paragraphes> : {enfant.tag!r}")
        if enfant.tail:
            _refuse_xml("texte inattendu entre les <p>")
        paragraphes.append(_verifie_element_simple(enfant, "p"))
    liste: list[str] = []
    if liste_el.attrib:
        _refuse_xml(f"attribut interdit sur <liste> : {sorted(liste_el.attrib)}")
    if liste_el.text:
        _refuse_xml("texte inattendu dans <liste>")
    for enfant in liste_el:
        if not isinstance(enfant.tag, str) or enfant.tag != "item":
            _refuse_xml(f"balise XML inconnue dans <liste> : {enfant.tag!r}")
        if enfant.tail:
            _refuse_xml("texte inattendu entre les <item>")
        liste.append(_verifie_element_simple(enfant, "item"))
    return titre, paragraphes, liste


class Csv(FormatBase):
    """CSV RFC 4180 strict : en-tête `type,valeur`, lignes `TITRE`, `PARAGRAPHE`, `ITEM`."""

    id = "csv"

    def score_detection(self, surface: str) -> float:
        t = surface.lstrip()
        if not t:
            return 0.0
        lignes = t.splitlines()
        return 0.9 if lignes and lignes[0] == "type,valeur" else 0.0

    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
        titre: str | None = None
        paragraphes: list[str] = []
        liste: list[str] = []
        try:
            lecteur = csv.reader(io.StringIO(surface, newline=""), strict=True)
            lignes = list(lecteur)
        except csv.Error as exc:
            raise Refus("FORMAT_ILLISIBLE", f"CSV invalide : {exc}") from exc
        except (ValueError, TypeError) as exc:
            raise Refus("FORMAT_ILLISIBLE", f"CSV illisible : {exc}") from exc
        if not lignes:
            raise Refus("FORMAT_ILLISIBLE", "en-tête CSV absent (attendu type,valeur)")
        if lignes[0] != ["type", "valeur"]:
            raise Refus("FORMAT_ILLISIBLE",
                        f"en-tête CSV invalide : {lignes[0]!r} (attendu ['type', 'valeur'])")
        for numero, ligne in enumerate(lignes[1:], start=2):
            if len(ligne) != 2:
                raise Refus("FORMAT_ILLISIBLE",
                            f"ligne CSV {numero} de largeur {len(ligne)} (2 colonnes attendues)")
            type_ligne, valeur = ligne
            if type_ligne == "TITRE":
                if titre is not None:
                    raise Refus("FORMAT_ILLISIBLE", "deux titres dans le format CSV")
                if paragraphes or liste:
                    raise Refus("FORMAT_ILLISIBLE",
                                "titre CSV invalide : il doit précéder les autres lignes")
                titre = valeur
            elif type_ligne == "PARAGRAPHE":
                paragraphes.append(valeur)
            elif type_ligne == "ITEM":
                liste.append(valeur)
            else:
                raise Refus("FORMAT_ILLISIBLE",
                            f"type de ligne CSV inconnu : {type_ligne!r}")
        if titre is None:
            raise Refus("FORMAT_ILLISIBLE", "titre CSV absent")
        return {"type": "document", "titre": titre, "paragraphes": paragraphes,
                "liste": liste}, langue

    def rendre(self, corps: dict, langue: str | None = None) -> str:
        flux = io.StringIO(newline="")
        ecrivain = csv.writer(flux, delimiter=",", quotechar='"', quoting=csv.QUOTE_MINIMAL,
                              lineterminator="\n")
        ecrivain.writerow(["type", "valeur"])
        ecrivain.writerow(["TITRE", corps["titre"]])
        for p in corps["paragraphes"]:
            ecrivain.writerow(["PARAGRAPHE", p])
        for x in corps["liste"]:
            ecrivain.writerow(["ITEM", x])
        return flux.getvalue()


_CLASSES: dict[str, type[FormatBase]] = {
    "console-texte": ConsoleTexte,
    "html": Html,
    "json-rsn": JsonRsn,
    "markdown": Markdown,
    "xml": Xml,
    "csv": Csv,
}
_REGISTRE: dict | None = None


# --------------------------------------------------------------------------- le registre

def charger_registre() -> dict:
    """Charge le registre fermé `formats.json` ; une clé ou un format inconnu est refusé."""
    global _REGISTRE
    if _REGISTRE is not None:
        return _REGISTRE
    try:
        data = json.loads(FORMATS_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        raise Refus("FORMAT_INCONNU", f"registre des formats illisible : {exc}") from exc
    if not isinstance(data, dict) or set(data) != {"schema", "version", "formats"}:
        raise Refus("FORMAT_INCONNU", "registre des formats : clés fermées attendues")
    if data.get("schema") != "drave.formats" or data.get("version") != 1:
        raise Refus("FORMAT_INCONNU", "registre des formats : schema/version inconnus")
    if not isinstance(data["formats"], list):
        raise Refus("FORMAT_INCONNU", "registre des formats : formats doit être une liste")
    vus: set[str] = set()
    for f in data["formats"]:
        if not isinstance(f, dict) or set(f) != CLES_FORMAT:
            raise Refus("FORMAT_INCONNU", "entrée de format : clés fermées attendues")
        fid = f["id"]
        if not isinstance(fid, str) or fid in vus:
            raise Refus("FORMAT_INCONNU", f"format dupliqué ou invalide : {fid!r}")
        if fid not in _CLASSES:
            raise Refus("FORMAT_INCONNU", f"format inconnu : {fid}")
        if not isinstance(f["capacites"], dict) or set(f["capacites"]) != CLES_CAPACITES:
            raise Refus("FORMAT_INCONNU", f"capacités incomplètes pour {fid}")
        vus.add(fid)
    _REGISTRE = data
    return data


def formats_ids() -> list[str]:
    return [f["id"] for f in charger_registre()["formats"]]


def _bloc(format_id: str | None) -> FormatBase:
    charger_registre()
    if not isinstance(format_id, str) or format_id not in _CLASSES:
        raise Refus("FORMAT_INCONNU", f"format inconnu : {format_id!r}")
    return _CLASSES[format_id]()


# --------------------------------------------------------------------------- API publique

def detecte(surface: str) -> dict:
    """Détecte le format le plus probable d'une surface (sans rien inventer)."""
    if not isinstance(surface, str):
        return enveloppe_refus("drave.format", 1, "detecte", None,
                               Refus("FORMAT_ILLISIBLE", "surface non textuelle").vers_dict())
    try:
        surface.encode("utf-8")
    except UnicodeEncodeError:
        return enveloppe_refus("drave.format", 1, "detecte", None,
                               Refus("FORMAT_ILLISIBLE",
                                     "surface non encodable UTF-8 (surrogate isolé)").vers_dict())
    try:
        charger_registre()
    except Refus as exc:
        return enveloppe_refus("drave.format", 1, "detecte", None, exc.vers_dict())
    scores = []
    for fid in formats_ids():
        score = _bloc(fid).score_detection(surface)
        scores.append({"format": fid, "confiance": round(float(score), 4)})
    scores.sort(key=lambda x: (-x["confiance"], x["format"]))
    meilleur = scores[0] if scores and scores[0]["confiance"] > 0 else None
    if meilleur is None:
        return enveloppe_refus("drave.format", 1, "detecte", None,
                               Refus("FORMAT_INCONNU", "aucun format reconnu").vers_dict(),
                               candidats=scores)
    return enveloppe("drave.format", 1, "detecte", meilleur["format"], True,
                     candidats=scores,
                     annotation={"format": meilleur["format"], "confiance": meilleur["confiance"]},
                     trace=[{"etape": "detecte", "candidats": len(scores)}],
                     cout={"octets": len(surface.encode("utf-8"))})


def lire(surface: str, format_id: str | None = None, niveau: int = 4,
         langue: str | None = None) -> dict:
    """Lit une surface et rend une RSN (corps neutre + annotation), ou un refus nommé."""
    if not isinstance(surface, str):
        return enveloppe_refus("drave.format", 1, "lire", format_id,
                               Refus("FORMAT_ILLISIBLE", "surface non textuelle").vers_dict())
    try:
        surface.encode("utf-8")
    except UnicodeEncodeError:
        return enveloppe_refus("drave.format", 1, "lire", format_id,
                               Refus("FORMAT_ILLISIBLE",
                                     "surface non encodable UTF-8 (surrogate isolé)").vers_dict())
    trace = []
    try:
        if format_id is None:
            det = detecte(surface)
            if not det["ok"]:
                return enveloppe_refus("drave.format", 1, "lire", None, det["refus"],
                                       trace=[{"etape": "detection", "refus": det["refus"]}],
                                       cout=det.get("cout"))
            format_id = det["format"]
            trace.append({"etape": "detection", "format": format_id})
        bloc = _bloc(format_id)
        corps, langue_lue = bloc.lire(surface, langue)
        trace.append({"etape": "codec", "format": format_id, "niveau": niveau})
        valide_document(corps)
        annotation = {"format": format_id, "langue": langue_lue or langue or "und",
                      "confiance": 1.0, "source": "codec-classique", "niveau": int(niveau)}
        valide_annotation(annotation)
        return enveloppe("drave.format", 1, "lire", format_id, True,
                         corps=corps, annotation=annotation, empreinte_=empreinte(corps),
                         surface=surface, trace=trace,
                         cout={"octets": len(surface.encode("utf-8"))})
    except Refus as exc:
        return enveloppe_refus("drave.format", 1, "lire", format_id, exc.vers_dict(),
                               trace=trace, cout={"octets": len(surface.encode("utf-8"))})


def rendre(corps: dict, format_id: str, langue: str | None = "fr",
           annotation: dict | None = None) -> dict:
    """Rend un corps neutre dans un format ; le format cible vit dans l'annotation."""
    trace = []
    try:
        bloc = _bloc(format_id)
        valide_document(corps)
        ann = valide_annotation(annotation)
        ann["format"] = format_id
        ann.setdefault("langue", langue or "und")
        ann.setdefault("source", "codec-classique")
        surface = bloc.rendre(corps, langue)
        if not isinstance(surface, str):
            raise Refus("FORMAT_ILLISIBLE", "le codec n'a pas rendu de surface textuelle")
        trace.append({"etape": "rendu", "format": format_id})
        return enveloppe("drave.format", 1, "rendre", format_id, True,
                         corps=corps, annotation=ann, empreinte_=empreinte(corps),
                         surface=surface, trace=trace,
                         cout={"octets": len(surface.encode("utf-8"))})
    except Refus as exc:
        return enveloppe_refus("drave.format", 1, "rendre", format_id, exc.vers_dict(), trace=trace)


def miroir(surface: str, format_id: str | None = None, langue: str | None = None) -> dict:
    """Le miroir entrée/sortie : `c(d(c(s))) = c(s)` pour le format demandé."""
    r1 = lire(surface, format_id, langue=langue)
    if not r1["ok"]:
        return enveloppe_refus("drave.format", 1, "miroir", r1.get("format"), r1["refus"],
                               trace=r1.get("trace"), cout=r1.get("cout"))
    fid = r1["format"]
    r2 = rendre(r1["corps"], fid, langue=r1["annotation"].get("langue"))
    if not r2["ok"]:
        return enveloppe_refus("drave.format", 1, "miroir", fid, r2["refus"],
                               trace=r1["trace"] + r2["trace"], cout=r1["cout"])
    r3 = lire(r2["surface"], fid, langue=r1["annotation"].get("langue"))
    exact = bool(r3["ok"] and r3["corps"] == r1["corps"] and r3["empreinte"] == r1["empreinte"])
    refus = None if exact else {"code": "MIROIR_FAUX",
                                "message": "le corps relu diffère du corps d'origine"}
    if not r3["ok"] and r3.get("refus"):
        refus = r3["refus"]
    m = {"corps_avant": r1["corps"], "empreinte_avant": r1["empreinte"],
         "surface_rendue": r2["surface"], "corps_apres": r3["corps"],
         "empreinte_apres": r3["empreinte"], "exact": exact}
    return enveloppe("drave.format", 1, "miroir", fid, exact,
                     surface=surface, corps=r1["corps"], annotation=r1["annotation"],
                     empreinte_=r1["empreinte"], refus=refus,
                     trace=r1["trace"] + r2["trace"] + r3["trace"],
                     cout={"octets": len(surface.encode("utf-8")),
                           "octets_rendus": len((r2.get("surface") or "").encode("utf-8"))},
                     miroir=m)


# --------------------------------------------------------------------------- mesure et porte

def _documents_mesure() -> list[dict]:
    """Corpus synthétique déterministe : 24 documents, deux classes lexicales, les formats du registre."""
    vocab_a = ["alpha", "beta", "gamma", "delta", "epsilon", "zeta"]
    vocab_b = ["etoile", "lune", "soleil", "riviere", "montagne", "foret"]
    docs = []
    for i in range(24):
        classe = "classe-a" if i < 12 else "classe-b"
        vocab = vocab_a if i < 12 else vocab_b
        titre = f"Document {i} {vocab[i % len(vocab)]}"
        paragraphes = [
            " ".join(vocab[(i + j) % len(vocab)] for j in range(7)),
            " ".join(vocab[(i * 3 + j) % len(vocab)] for j in range(5)),
        ]
        liste = [vocab[(i + 2) % len(vocab)], vocab[(i + 4) % len(vocab)]] if i % 2 == 0 else []
        docs.append({"type": "document", "titre": titre, "paragraphes": paragraphes,
                     "liste": liste, "_classe": classe})
    return docs


def mesurer() -> dict:
    """Mesure I01 : miroir, invariance, sondes, refus, fuite de format."""
    docs = _documents_mesure()
    formats = formats_ids()
    out_docs, total_rendus, miroir_ok = [], 0, 0
    for doc in docs:
        corps = {k: v for k, v in doc.items() if not k.startswith("_")}
        emp = empreinte(corps)
        par_format = {}
        for fid in formats:
            r = rendre(corps, fid, langue="fr")
            total_rendus += 1
            m = miroir(r["surface"], fid) if r["ok"] else {"ok": False, "refus": r["refus"]}
            if m.get("ok"):
                miroir_ok += 1
            else:
                par_format[fid] = {"ok": False, "refus": m.get("refus")}
                continue
            rl = lire(r["surface"], fid)
            fuite = fid in canon_json(rl.get("corps"))
            par_format[fid] = {"ok": rl["ok"], "empreinte": rl.get("empreinte"),
                               "annotation_format": rl.get("annotation", {}).get("format"),
                               "fuite_format": fuite}
        out_docs.append({"classe": doc["_classe"], "empreinte": emp, "formats": par_format})
    # invariance
    invariance_ok = sum(
        1 for d in out_docs
        if all(v.get("ok") and v.get("empreinte") == d["empreinte"] for v in d["formats"].values())
    )
    fuites = sum(1 for d in out_docs for v in d["formats"].values() if v.get("fuite_format"))
    # collisions : aucune empreinte de corps distinct ne doit se répéter
    empreintes = [d["empreinte"] for d in out_docs]
    collisions = len(empreintes) - len(set(empreintes))
    # sondes — découpage par document
    train_docs, test_docs = docs[:16], docs[16:]
    train_formats, test_formats = [], []
    for doc in train_docs:
        corps = {k: v for k, v in doc.items() if not k.startswith("_")}
        for fid in formats:
            train_formats.append((corps, fid))
    for doc in test_docs:
        corps = {k: v for k, v in doc.items() if not k.startswith("_")}
        for fid in formats:
            test_formats.append((corps, fid))
    sonde_format = sonde(train_formats, test_formats, lambda c: features_texte(aplatir(c)))
    train_classe = [({k: v for k, v in d.items() if not k.startswith("_")}, d["_classe"])
                    for d in train_docs]
    test_classe = [({k: v for k, v in d.items() if not k.startswith("_")}, d["_classe"])
                   for d in test_docs]
    sonde_classe = sonde(train_classe, test_classe, lambda c: features_texte(aplatir(c)))
    # refus
    refus = {}
    for nom, appel in {
        "format_inconnu": lambda: lire("TITRE: x\n", "inconnu"),
        "surface_vide": lambda: lire("", "console-texte"),
        "html_balise_inconnue": lambda: lire("<html><body><h1>T</h1><blink>x</blink></body></html>", "html"),
        "json_flottant": lambda: lire('{"type":"document","titre":"t","paragraphes":[],"liste":[],"x":1.5}', "json-rsn"),
        "corps_flottant": lambda: rendre({"type": "document", "titre": "t", "paragraphes": [1.2], "liste": []}, "html"),
        "corps_cle_inconnue": lambda: rendre({"type": "document", "titre": "t", "paragraphes": [], "liste": [], "x": 1}, "html"),
    }.items():
        r = appel()
        refus[nom] = r["ok"] is False and bool(r.get("refus"))
    return {
        "schema": "drave.mesure.formats",
        "version": 1,
        "n_documents": len(docs),
        "n_formats": len(formats),
        "formats": formats,
        "rendus": total_rendus,
        "miroir_exacts": miroir_ok,
        "invariance_exacte": invariance_ok,
        "fuites_format": fuites,
        "collisions": collisions,
        "sonde_format": sonde_format,
        "sonde_classe": sonde_classe,
        "refus": refus,
    }


def porte() -> int:
    """La porte I01 : six formats, miroir, invariance, refus."""
    docs = _documents_mesure()[:3]
    formats = formats_ids()
    erreurs: list[str] = []
    for doc in docs:
        corps = {k: v for k, v in doc.items() if not k.startswith("_")}
        emp = empreinte(corps)
        for fid in formats:
            r = rendre(corps, fid, langue="fr")
            if not r["ok"]:
                erreurs.append(f"rendre {fid} : {r['refus']}")
                continue
            m = miroir(r["surface"], fid)
            if not m["ok"] or not m.get("miroir", {}).get("exact"):
                erreurs.append(f"miroir {fid} : {m.get('refus')}")
            rl = lire(r["surface"], fid)
            if not rl["ok"] or rl["empreinte"] != emp:
                erreurs.append(f"invariance {fid} : {rl.get('refus') or rl.get('empreinte')}")
            if fid in canon_json(rl.get("corps")):
                erreurs.append(f"fuite de format {fid} dans le corps")
    for nom, appel, attendu in (
        ("format inconnu", lambda: lire("TITRE: x\n", "inconnu"), "FORMAT_INCONNU"),
        ("html inconnu", lambda: lire("<html><body><h1>T</h1><x>y</x></body></html>", "html"), "FORMAT_ILLISIBLE"),
        ("corps flottant", lambda: rendre({"type": "document", "titre": "t", "paragraphes": [1.5], "liste": []}, "html"), "CORPS_FLOTTANT"),
    ):
        r = appel()
        if r["ok"] or not r.get("refus") or r["refus"].get("code") != attendu:
            erreurs.append(f"refus {nom} : attendu {attendu}, obtenu {r.get('refus')}")
    if erreurs:
        for e in erreurs:
            print(f"  ❌ {e}")
        return 1
    print(f"  ✅ porte format verte : {len(formats)} formats ({', '.join(formats)}), "
          f"miroir, invariance, refus nommés")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--porte", action="store_true")
    ap.add_argument("--mesure", metavar="JSON", default=None)
    ap.add_argument("--demo", action="store_true")
    a = ap.parse_args(argv)
    if a.porte:
        return porte()
    if a.mesure:
        m = mesurer()
        path = pathlib.Path(a.mesure)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"  mesure formats : {m['n_documents']} documents × {m['n_formats']} formats")
        print(f"  miroir {m['miroir_exacts']}/{m['rendus']} · invariance {m['invariance_exacte']}/{m['n_documents']}"
              f" · fuites {m['fuites_format']} · collisions {m['collisions']}")
        print(f"  sonde format {m['sonde_format']['exactitude']} (hasard {m['sonde_format']['hasard']})"
              f" · sonde classe {m['sonde_classe']['exactitude']} (hasard {m['sonde_classe']['hasard']})")
        print(f"  refus justes {sum(1 for v in m['refus'].values() if v)}/{len(m['refus'])}")
        print(f"  écrit : {path}")
        return 0
    if a.demo:
        corps = {"type": "document", "titre": "Le chat dort",
                 "paragraphes": ["Le chat dort sur le toit."], "liste": ["toit", "chat"]}
        for fid in formats_ids():
            r = rendre(corps, fid, langue="fr")
            print(f"--- {fid} ---")
            print(r["surface"], end="")
        return 0
    print("usage : --porte | --mesure JSON | --demo")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
