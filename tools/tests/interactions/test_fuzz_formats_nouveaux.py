#!/usr/bin/env python3
"""A121r — fuzz déterministe des formats markdown, xml et csv.

Le test vérifie trois choses sur l'API publique de `tools.interactions.formats`
(`lire`, `miroir`, `detecte`, `rendre`, `empreinte`) :

1. ~120 surfaces adversariales par format : aucune exception, enveloppe valide,
   refus nommé quand `ok` est faux, et deux appels canoniques égaux ;
2. ~40 corps de documents aléatoires par format : `rendre` → `lire` exact,
   empreinte identique et `miroir` exact ;
3. contrôles négatifs : trois surfaces invalides par format et format inconnu.

Tout est reproductible avec `random.Random(20261216)`. Ce fichier ne corrige
jamais le produit : en cas de bug, il laisse échouer le test.
"""
from __future__ import annotations

import json
import random
import unittest

from tools.interactions import formats as F

SEED = 20261216
FORMATS = ("markdown", "xml", "csv")
N_SURFACES = 120
N_CORPS = 40


def _canon(obj: object) -> str:
    """Sérialisation canonique pour comparer deux réponses d'API."""
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def _resume_texte(s: str, limite: int = 160) -> str:
    if len(s) <= limite:
        return repr(s)
    return f"{s[:limite]!r}… (longueur={len(s)})"


def _resume_corps(corps: dict) -> str:
    return repr(corps)[:400]


def _texte_aleatoire(rng: random.Random, n: int | None = None) -> str:
    if n is None:
        n = rng.randint(0, 14)
    jetons = [
        "a", "Z", "0", " ", "é", "à", "中", "😀", "Ω", '"', "'", ",", "<",
        "&", "#", "> ", "- ", "\n", "\r", "\r\n", "\\", "—", "→",
    ]
    return "".join(rng.choice(jetons) for _ in range(n))


def _complete(base: list[str], rng: random.Random, fabrique, total: int = N_SURFACES) -> list[str]:
    surfaces = list(base)
    while len(surfaces) < total:
        surfaces.append(fabrique(rng))
    return surfaces[:total]


def _markdown_aleatoire(rng: random.Random) -> str:
    lignes = []
    for _ in range(rng.randint(0, 5)):
        genre = rng.randrange(8)
        t = _texte_aleatoire(rng, rng.randint(0, 15))
        if genre == 0:
            lignes.append("# " + t)
        elif genre == 1:
            lignes.append("#" + t)
        elif genre == 2:
            lignes.append("> " + t)
        elif genre == 3:
            lignes.append("- " + t)
        elif genre == 4:
            lignes.append(t)
        elif genre == 5:
            lignes.append("")
        elif genre == 6:
            lignes.append("   ")
        else:
            lignes.append("## " + t)
    separateur = rng.choice(["\n", "\r\n", "\r"])
    return separateur.join(lignes) + rng.choice(["", "\n"])


def _xml_aleatoire(rng: random.Random) -> str:
    t = _texte_aleatoire(rng, rng.randint(0, 12))
    genre = rng.randrange(10)
    if genre == 0:
        return f"<document><titre>{t}</titre><paragraphes></paragraphes><liste></liste></document>"
    if genre == 1:
        return (f"<document><titre>{t}</titre><paragraphes><p>{t}</p></paragraphes>"
                f"<liste><item>{t}</item></liste></document>")
    if genre == 2:
        return f"<document><titre>{t}</titre>"
    if genre == 3:
        return f"<{t or 'x'}/>"
    if genre == 4:
        return f"<document attr='{t}'><titre>x</titre><paragraphes/><liste/></document>"
    if genre == 5:
        return f"<?xml version='1.0'?><document><titre>{t}</titre><paragraphes/><liste/></document>"
    if genre == 6:
        return (f"<document><!-- {t} --><titre>x</titre><paragraphes/><liste/></document>")
    if genre == 7:
        return f"<document><titre>{t}</titre><paragraphes/><liste/></document>{t}"
    if genre == 8:
        entite = rng.choice(["inconnue", "xZZ", ""])
        return f"<document><titre>&#{entite};</titre><paragraphes/><liste/></document>"
    return (f"<document><titre>{t}</titre><inconnu>{t}</inconnu>"
            f"<paragraphes/><liste/></document>")


def _csv_aleatoire(rng: random.Random) -> str:
    lignes = [rng.choice(["type,valeur", "type, valeur", "TYPE,VALEUR", ""])]
    for _ in range(rng.randint(0, 4)):
        t = _texte_aleatoire(rng, rng.randint(0, 12))
        genre = rng.choice(["TITRE", "PARAGRAPHE", "ITEM", "INCONNU", ""])
        if rng.random() < 0.4:
            valeur = '"' + t.replace('"', '""') + '"'
            if rng.random() < 0.25:
                valeur = valeur[:-1]
        else:
            valeur = t
        lignes.append(f"{genre},{valeur}")
    separateur = rng.choice(["\n", "\r\n", "\r"])
    return separateur.join(lignes) + rng.choice(["", "\n"])


def _surfaces_markdown(rng: random.Random) -> list[str]:
    long5000 = "a" * 5000
    base = [
        "", " ", "   ", "\t", "\n", "\r\n", "\r", "\x00", "a\x00b",
        "# Titre", "# Titre\n", "# Titre\n> para\n",
        "# Titre\r\n> para\r\n- item\r\n",
        "# Titre\n- item\n> para\n",
        "#Titre\n", "# Titre sans dièse espace\n", "#Titre\n> p\n",
        "# Un\n# Deux\n", "# Un\n> p\n# Deux\n",
        "# T\nligne inconnue\n", "# T\n>\tpara\n", "# T\n-> item\n",
        "# \n", "#\n", "## Titre\n", "### x\n",
        "# T\n> \n- \n", "# T\n> p\n> \n- \n- x\n",
        '# T\n> guillemet "non fermé\n', "# T\n> 'abc\n",
        "# T\n> a\\nb\n", "# T\n> a\\zb\n", "# T\n> \\\\\n",
        "# T\n> \\r\\n\\t\n",
        "# T\n> " + long5000 + "\n",
        "# T\n> " + "é😀中" * 1000 + "\n",
        "# Titre é😀Ω\n> 中文\n- →\n",
        "\ufeff# Titre\n> p\n",
        "# T\n\n\n> p\n", "# T\n   \n- item\n",
        '# T\n> sans fermeture "\n- - \n',
        "# T\n# T\n", "# T\n> p\n> p\n",
        "# T\n> <xml>&amp;</xml>\n", "# T\n> # inner\n",
        "# T\n> - inner\n", "# T\n> > nested\n",
        "# T\n> " + "\\" * 100 + "\n",
    ]
    return _complete(base, rng, _markdown_aleatoire)


def _surfaces_xml(rng: random.Random) -> list[str]:
    long5000 = "a" * 5000
    base = [
        "", " ", "\x00", "a\x00b", "not xml", "<",
        '<?xml version="1.0" encoding="utf-8"?>\n'
        "<document><titre>T</titre><paragraphes><p>P</p></paragraphes>"
        "<liste><item>I</item></liste></document>\n",
        "<document><titre></titre><paragraphes></paragraphes><liste></liste></document>",
        "<document><titre>T</titre><paragraphes/><liste/></document>",
        "<document><titre>a&#13;b</titre><paragraphes><p>x&#13;&#10;y</p></paragraphes>"
        "<liste><item>é😀中</item></liste></document>",
        "<document><titre>" + long5000 + "</titre><paragraphes><p>" + long5000
        + "</p></paragraphes><liste><item>" + long5000 + "</item></liste></document>",
        "<document><titre>x</titre><paragraphes><p/><p/></paragraphes>"
        "<liste><item/><item/></liste></document>",
        "<document><titre><![CDATA[x<y&z]]></titre><paragraphes/><liste/></document>",
        "<document>",
        "<document><titre>x</titre>",
        "<document><titre>x</titre><paragraphes></paragraphes><liste></liste>",
        "<document><titre>x</titre><paragraphes></paragraphes><liste></liste></document>junk",
        "<document><titre>x</titre><paragraphes></paragraphes><liste></liste></document>"
        "<document/>",
        "<autre/>",
        "<autre><titre>x</titre><paragraphes/><liste/></autre>",
        "<document><titre>x</titre><inconnu>y</inconnu><paragraphes/><liste/></document>",
        "<document><titre>x</titre><paragraphes><b>y</b></paragraphes><liste/></document>",
        "<document><titre><b>x</b></titre><paragraphes/><liste/></document>",
        '<document attribut="1"><titre>x</titre><paragraphes/><liste/></document>',
        '<document><titre lang="fr">x</titre><paragraphes/><liste/></document>',
        '<document><titre>x</titre><paragraphes><p class="c">y</p></paragraphes>'
        "<liste/></document>",
        "<document><!-- commentaire --><titre>x</titre><paragraphes/><liste/></document>",
        "<document><titre>a<!-- c -->b</titre><paragraphes/><liste/></document>",
        "<!-- avant --><document><titre>x</titre><paragraphes/><liste/></document>",
        "<document><titre>x</titre><paragraphes/><liste/></document><!-- après -->",
        '<?xml version="1.0"?><document><titre>x</titre><paragraphes/><liste/></document>',
        '<?xml version="1.0"?><?pi donnees?>'
        "<document><titre>x</titre><paragraphes/><liste/></document>",
        "<document><?pi?> <titre>x</titre><paragraphes/><liste/></document>",
        "<document><titre>&inconnue;</titre><paragraphes/><liste/></document>",
        "<document><titre>&#xZZ;</titre><paragraphes/><liste/></document>",
        "<document><titre>&#" + "1" * 4301 + ";</titre><paragraphes/><liste/></document>",
        "<document><titre>" + ("&#" + "9" * 4301 + ";") * 2
        + "</titre><paragraphes/><liste/></document>",
        "<document><liste/><titre>x</titre><paragraphes/></document>",
        "<document><paragraphes/><titre>x</titre><liste/></document>",
        "<document><titre>x</titre><titre>y</titre><paragraphes/><liste/></document>",
        "<document><paragraphes/><liste/></document>",
        "texte avant <document><titre>x</titre><paragraphes/><liste/></document>",
        "<document><titre>x</titre>texte<paragraphes/><liste/></document>",
        "<document>\n  <titre>x</titre>\n  <paragraphes/>\n  <liste/>\n</document>",
        "<document><titre>x</titre><paragraphes><p>a</p>texte</paragraphes><liste/></document>",
        "<document><titre>x</titre><paragraphes/><liste><item>a</item>texte</liste></document>",
        "<titre>x</titre>",
        "<document/>",
        "<document><titre>x</titre><paragraphes></liste></document>",
        '<document><titre attr="non fermé>x</titre><paragraphes/><liste/></document>',
        "\ufeff<?xml version=\"1.0\"?><document><titre>x</titre>"
        "<paragraphes/><liste/></document>",
        '<!DOCTYPE document [<!ENTITY e "v">]><document><titre>&e;</titre>'
        "<paragraphes/><liste/></document>",
    ]
    return _complete(base, rng, _xml_aleatoire)


def _surfaces_csv(rng: random.Random) -> list[str]:
    long5000 = "a" * 5000
    base = [
        "", " ", "\x00", "a\x00b",
        "type,valeur\nTITRE,T\n",
        "type,valeur\nTITRE,Été 😀 中\n",
        "type,valeur\nTITRE,T\nPARAGRAPHE,P\nITEM,I\n",
        'type,valeur\r\nTITRE,T\r\nPARAGRAPHE,"a,b"\r\nITEM,"c""d"\r\n',
        'type,valeur\nTITRE,"a\nb"\n',
        'type,valeur\nTITRE,"a\r\nb"\n',
        'type,valeur\nTITRE,"a\rb"\n',
        'type,valeur\nTITRE,"a""b"\n',
        'type,valeur\nTITRE,""\n',
        "type,valeur\nTITRE,\n",
        "type,valeur\nTITRE,T",
        '"type","valeur"\nTITRE,T\n',
        "type,valeur\nTITRE," + long5000 + "\n",
        'type,valeur\nTITRE,"' + long5000 + '"\n',
        'type,valeur\nTITRE,T\nPARAGRAPHE,"a\n' + long5000 + '"\n',
        "a,b\nTITRE,T\n",
        "type\nTITRE,T\n",
        "type,valeur,extra\nTITRE,T\n",
        " type,valeur\nTITRE,T\n",
        "\ufefftype,valeur\nTITRE,T\n",
        "type, valeur\nTITRE,T\n",
        "type,valeur\n",
        "type,valeur\nTITRE\n",
        "type,valeur\nTITRE,T,extra\n",
        "type,valeur\n,T\n",
        "type,valeur\nFOO,T\n",
        "type,valeur\nINCONNU,T\n",
        "type,valeur\nPARAGRAPHE,P\nTITRE,T\n",
        "type,valeur\nITEM,I\nTITRE,T\n",
        "type,valeur\nTITRE,A\nTITRE,B\n",
        "type,valeur\nTITRE,T\nTITRE,U\n",
        'type,valeur\nTITRE,"abc',
        'type,valeur\n"abc',
        'type,valeur\nTITRE,"a"b\n',
        'type,valeur\nTITRE,a"b\n',
        'type,valeur\nTITRE,""""\n',
        "type,valeur\n\nTITRE,T\n",
        "type,valeur\n   \nTITRE,T\n",
        "type,valeur\nTITRE,T\n\n",
        'type,valeur\nTITRE,"a,b\n',
        "type,valeur\r\nTITRE,T\rITEM,I\n",
        "type,valeur\rTITRE,T\r",
        'type,valeur\nTITRE,T\nPARAGRAPHE,"x,y""z"\nITEM,""\n',
        ",valeur\nTITRE,T\n",
        'type,valeur\nTITRE,"é😀中,<&>#"\n',
        "type,valeur\nTITRE,T\nligne sans virgule\n",
    ]
    return _complete(base, rng, _csv_aleatoire)


_FABRIQUES = {
    "markdown": _surfaces_markdown,
    "xml": _surfaces_xml,
    "csv": _surfaces_csv,
}


def _corps_aleatoires(rng: random.Random, total: int = N_CORPS) -> list[dict]:
    """Corps neutres variés ; aucun caractère de contrôle XML interdit."""
    morceaux = [
        "", "a", "Z", "0", " ", "  ", "é", "à", "ç", "Ω", "中", "😀", "ß",
        "\u00a0", "\r", "\n", "\r\n", "\t", ",", '"', "'", "<", "&", ">",
        "#", "> ", "- ", "# ", "\\", "/", ";", ":", "|", "[", "]",
    ]

    def chaine(max_pieces: int = 4) -> str:
        n = rng.randint(0, max_pieces)
        return "".join(rng.choice(morceaux) for _ in range(n))

    corps = [
        {"type": "document", "titre": "", "paragraphes": [], "liste": []},
        {"type": "document", "titre": "Vide et retours",
         "paragraphes": ["", "\r\n", "\r", "\n"],
         "liste": ["", "\r", "\n"]},
        {"type": "document", "titre": "> titre\n- faux #",
         "paragraphes": ["> para", "# pas titre", "- item"],
         "liste": ["- ", "> ", "# "]},
        {"type": "document", "titre": '<tag attr="x">&amp; #1',
         "paragraphes": ['"guillemets"', "virgule, et < &"],
         "liste": ["é😀中", "ligne\r\nsuivante"]},
        {"type": "document", "titre": "T" * 200,
         "paragraphes": ["P" * 200, ""],
         "liste": ["I" * 200]},
        {"type": "document", "titre": "\\n\\r littéral",
         "paragraphes": ["a\\nb", "\\"],
         "liste": ["\\", "\\\\"]},
    ]
    while len(corps) < total:
        corps.append({
            "type": "document",
            "titre": chaine(),
            "paragraphes": [chaine() for _ in range(rng.randint(0, 4))],
            "liste": [chaine() for _ in range(rng.randint(0, 4))],
        })
    return corps[:total]


class TestFuzzFormatsNouveaux(unittest.TestCase):
    def _appel_sur(self, fonction, contexte: str):
        try:
            return fonction()
        except Exception as exc:  # noqa: BLE001
            self.fail(
                f"EXCEPTION inattendue · seed={SEED} · {contexte} · "
                f"attendu=enveloppe sans exception · obtenu={exc!r}"
            )

    def _verifie_enveloppe(self, env, contexte: str) -> None:
        if not isinstance(env, dict):
            self.fail(
                f"ENVELOPPE non dict · seed={SEED} · {contexte} · "
                f"attendu=dict · obtenu={type(env).__name__}: {env!r}"
            )
        if not isinstance(env.get("ok"), bool):
            self.fail(
                f"ENVELOPPE ok non booléen · seed={SEED} · {contexte} · "
                f"attendu=bool · obtenu={env.get('ok')!r}"
            )
        if env["ok"] is False:
            refus = env.get("refus")
            nomme = (
                isinstance(refus, dict)
                and isinstance(refus.get("code"), str)
                and bool(refus["code"].strip())
            )
            if not nomme:
                self.fail(
                    f"REFUS non nommé · seed={SEED} · {contexte} · "
                    f"attendu=dict avec code non vide · obtenu={refus!r}"
                )

    def test_surfaces_adversariales_deterministes(self):
        for fid in FORMATS:
            rng = random.Random(SEED)
            surfaces = _FABRIQUES[fid](rng)
            self.assertGreaterEqual(len(surfaces), N_SURFACES)
            for numero, surface in enumerate(surfaces):
                ctx = (
                    f"fid={fid!r} surface#{numero} "
                    f"surface={_resume_texte(surface)}"
                )
                operations = (
                    ("lire", lambda s=surface, f=fid: F.lire(s, f)),
                    ("miroir", lambda s=surface, f=fid: F.miroir(s, f)),
                    ("detecte", lambda s=surface: F.detecte(s)),
                )
                for operation, fonction in operations:
                    ctx_op = f"{ctx} operation={operation}"
                    r1 = self._appel_sur(fonction, ctx_op)
                    self._verifie_enveloppe(r1, ctx_op)
                    r2 = self._appel_sur(fonction, ctx_op)
                    self._verifie_enveloppe(r2, ctx_op)
                    if _canon(r1) != _canon(r2):
                        self.fail(
                            f"NON-DÉTERMINISME · seed={SEED} · {ctx_op} · "
                            f"attendu=2 appels canoniques égaux · "
                            f"obtenu1={_canon(r1)[:300]!r} obtenu2={_canon(r2)[:300]!r}"
                        )

    def test_roundtrip_rendre_lire_miroir(self):
        rng = random.Random(SEED)
        corps_liste = _corps_aleatoires(rng, N_CORPS)
        for numero, corps in enumerate(corps_liste):
            attendu_emp = F.empreinte(corps)
            for fid in FORMATS:
                ctx = (
                    f"fid={fid!r} corps#{numero} seed={SEED} "
                    f"corps={_resume_corps(corps)}"
                )
                r = self._appel_sur(
                    lambda c=corps, f=fid: F.rendre(c, f, langue="fr"),
                    f"{ctx} operation=rendre",
                )
                self._verifie_enveloppe(r, f"{ctx} operation=rendre")
                if not r["ok"]:
                    self.fail(
                        f"RENDU REFUSÉ · {ctx} operation=rendre · "
                        f"attendu=ok=True · obtenu={r.get('refus')!r}"
                    )
                if r.get("empreinte") != attendu_emp:
                    self.fail(
                        f"EMPREINTE RENDRE · {ctx} operation=rendre · "
                        f"attendu={attendu_emp!r} · obtenu={r.get('empreinte')!r}"
                    )
                surface = r.get("surface")
                if not isinstance(surface, str):
                    self.fail(
                        f"SURFACE non textuelle · {ctx} operation=rendre · "
                        f"attendu=str · obtenu={type(surface).__name__}"
                    )
                rl = self._appel_sur(
                    lambda s=surface, f=fid: F.lire(s, f),
                    f"{ctx} operation=lire",
                )
                self._verifie_enveloppe(rl, f"{ctx} operation=lire")
                if not rl["ok"]:
                    self.fail(
                        f"RELU REFUSÉ · {ctx} operation=lire · "
                        f"attendu=ok=True · obtenu={rl.get('refus')!r} · "
                        f"surface={_resume_texte(surface)}"
                    )
                if rl.get("corps") != corps:
                    self.fail(
                        f"ROUNDTRIP INEXACT · {ctx} operation=lire · "
                        f"attendu={corps!r} · obtenu={rl.get('corps')!r} · "
                        f"surface={_resume_texte(surface)}"
                    )
                if rl.get("empreinte") != attendu_emp:
                    self.fail(
                        f"EMPREINTE LIRE · {ctx} operation=lire · "
                        f"attendu={attendu_emp!r} · obtenu={rl.get('empreinte')!r}"
                    )
                m = self._appel_sur(
                    lambda s=surface, f=fid: F.miroir(s, f),
                    f"{ctx} operation=miroir",
                )
                self._verifie_enveloppe(m, f"{ctx} operation=miroir")
                if not (m["ok"] is True and isinstance(m.get("miroir"), dict)
                        and m["miroir"].get("exact") is True):
                    self.fail(
                        f"MIROIR INEXACT · {ctx} operation=miroir · "
                        f"attendu=ok=True exact=True · obtenu=ok={m.get('ok')!r} "
                        f"refus={m.get('refus')!r} miroir={m.get('miroir')!r}"
                    )
                if m.get("empreinte") != attendu_emp:
                    self.fail(
                        f"EMPREINTE MIROIR · {ctx} operation=miroir · "
                        f"attendu={attendu_emp!r} · obtenu={m.get('empreinte')!r}"
                    )
                miroir = m["miroir"]
                if (miroir.get("corps_avant") != corps
                        or miroir.get("corps_apres") != corps
                        or miroir.get("empreinte_avant") != attendu_emp
                        or miroir.get("empreinte_apres") != attendu_emp):
                    self.fail(
                        f"MIROIR CORPS/EMPREINTE · {ctx} operation=miroir · "
                        f"attendu corps={corps!r} empreinte={attendu_emp!r} · "
                        f"obtenu={miroir!r}"
                    )

    def test_controles_negatifs(self):
        cas = {
            "markdown": [
                ("", "titre absent"),
                ("#Titre\n", "dièse sans espace"),
                ("# Un\n# Deux\n", "deux titres"),
            ],
            "xml": [
                ("<document>", "XML malformé"),
                ("<autre/>", "racine inconnue"),
                ("<document><titre>x</titre></document>", "enfants manquants"),
            ],
            "csv": [
                ("", "en-tête absent"),
                ("a,b\nTITRE,T\n", "en-tête invalide"),
                ("type,valeur\nFOO,x\n", "type de ligne inconnu"),
            ],
        }
        for fid, surfaces in cas.items():
            self.assertEqual(len(surfaces), 3)
            for surface, motif in surfaces:
                ctx = (
                    f"negatif fid={fid!r} motif={motif!r} seed={SEED} "
                    f"surface={_resume_texte(surface)}"
                )
                for operation, fonction in (
                    ("lire", lambda s=surface, f=fid: F.lire(s, f)),
                    ("miroir", lambda s=surface, f=fid: F.miroir(s, f)),
                ):
                    r = self._appel_sur(fonction, f"{ctx} operation={operation}")
                    self._verifie_enveloppe(r, f"{ctx} operation={operation}")
                    if r["ok"] is not False or r["refus"].get("code") != "FORMAT_ILLISIBLE":
                        self.fail(
                            f"REFUS ATTENDU · seed={SEED} · {ctx} operation={operation} · "
                            f"attendu=ok=False code='FORMAT_ILLISIBLE' · "
                            f"obtenu=ok={r.get('ok')!r} refus={r.get('refus')!r}"
                        )
        corps = {"type": "document", "titre": "x", "paragraphes": [], "liste": []}
        for operation, fonction in (
            ("lire", lambda: F.lire("TITRE: x\n", "inconnu")),
            ("miroir", lambda: F.miroir("TITRE: x\n", "inconnu")),
            ("rendre", lambda: F.rendre(corps, "inconnu")),
        ):
            ctx = f"negatif format inconnu operation={operation} seed={SEED}"
            r = self._appel_sur(fonction, ctx)
            self._verifie_enveloppe(r, ctx)
            if r["ok"] is not False or r["refus"].get("code") != "FORMAT_INCONNU":
                self.fail(
                    f"FORMAT INCONNU ATTENDU · seed={SEED} · {ctx} · "
                    f"attendu=ok=False code='FORMAT_INCONNU' · "
                    f"obtenu=ok={r.get('ok')!r} refus={r.get('refus')!r}"
                )


if __name__ == "__main__":
    unittest.main()
