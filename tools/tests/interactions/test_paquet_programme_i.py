#!/usr/bin/env python3
"""test_paquet_programme_i.py — A127 : le paquet du programme I est complet et cohérent.

Test statique, sans construction de roue, sans réseau, sans pip :

- `pyproject.toml` (lu via `tomllib`) déclare les paquets `tools.interactions`,
  `tools.interfaces`, `tools.cas_usage` et les données JSON / `vues/*` ;
- les données du programme I (`formats.json`, `capacites.json`, `modules.json`,
  `dictionnaire.json`) existent, sont du JSON valide et respectent leurs schémas et
  compteurs (6 formats, 3 capacités, 9 modules, 29 structures / 8 contenus) ; les
  vues (`index.html`, `app.js`, `style.css`) existent et sont non vides ;
- les modules Python attendus existent et s'importent ;
- `commandes.COMMANDES` a 34 commandes callables ; `formats_ids()` = 6, `M.ids()` = 9,
  `A.capacites_ids()` = 3 ;
- tous les schémas `tools/schemas/drave-*.json` se chargent ; les nouveaux schémas du
  programme I (`drave-session-v1.json`, `drave-promotion-v1.json`, et tout schéma
  `drave-diagnostic*.json` s'il existe) sont présents et valides ;
- contrôle négatif : `verifier_paquet` détecte une donnée manquante, vide, un JSON
  invalide ou un `pyproject.toml` amputé ; `test_empaquetage.py` reste vert.
"""
from __future__ import annotations

import fnmatch
import importlib
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

try:  # Python 3.11+ ; le paquet doit seulement tourner en 3.10, le test peut se sauter.
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - dépend de l'interpréteur
    tomllib = None  # type: ignore[assignment]

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import modules as M  # noqa: E402
from tools.interactions import socle as SOC  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402

PAQUETS_ATTENDUS = ("tools.interactions", "tools.interfaces", "tools.cas_usage")
DONNEES_INTERACTIONS = (
    "formats.json",
    "capacites.json",
    "modules.json",
    "dictionnaire.json",
)
DONNEES_INTERFACES = ("vues/*",)
VUES = ("index.html", "app.js", "style.css")
SCHEMAS_PROGRAMME_I = (
    "drave-session-v1.json",
    "drave-promotion-v1.json",
)
MODULES_INTERACTIONS = (
    "formats",
    "actions",
    "interaction",
    "executeur",
    "modules",
    "socle",
    "promotion",
    "natif_multisurface",
    "sessions",
    "validation",
    "diagnostic",
)
MODULES_INTERFACES = (
    "commandes",
    "console",
    "serveur",
    "mesure_interfaces",
    "mesure_i12",
    "mesure_i10b",
    "mesure_perf",
    "mesure_concurrence",
    "audit_securite",
    "catalogue",
)
MODULES_CAS_USAGE = ("morpion", "maths", "traduction")
TOUS_MODULES = (
    tuple(f"tools.interactions.{m}" for m in MODULES_INTERACTIONS)
    + tuple(f"tools.interfaces.{m}" for m in MODULES_INTERFACES)
    + tuple(f"tools.cas_usage.{m}" for m in MODULES_CAS_USAGE)
)
ATTENDUS_DONNEES = {
    "formats.json": ("drave.formats", "formats", 6),
    "capacites.json": ("drave.capacites", "capacites", 3),
    "modules.json": ("drave.modules", "modules", 9),
}


def _lire_pyproject() -> dict:
    if tomllib is None:
        raise unittest.SkipTest("tomllib absent (Python < 3.11) : métadonnées non lues")
    with (RACINE / "pyproject.toml").open("rb") as flux:
        return tomllib.load(flux)


def _paquets_declares(pyproject: dict) -> list[str]:
    """Liste les paquets déclarés (liste explicite ou motifs `packages.find.include`)."""
    setuptools = pyproject.get("tool", {}).get("setuptools", {})
    paquets = setuptools.get("packages")
    if isinstance(paquets, list):
        return [str(p) for p in paquets]
    if isinstance(paquets, dict):
        find = paquets.get("find", {})
        if isinstance(find, dict):
            include = find.get("include", [])
            if isinstance(include, list):
                return [str(p) for p in include]
    return []


def _donnees_declarees(pyproject: dict, paquet: str) -> list[str]:
    setuptools = pyproject.get("tool", {}).get("setuptools", {})
    donnees = setuptools.get("package-data", {})
    if not isinstance(donnees, dict):
        return []
    valeurs = donnees.get(paquet, [])
    return [str(v) for v in valeurs] if isinstance(valeurs, list) else []


def _paquet_declare(paquet: str, declarations: list[str]) -> bool:
    return any(paquet == d or fnmatch.fnmatch(paquet, d) for d in declarations)


def _donnee_couverte(attendu: str, declarations: list[str]) -> bool:
    if attendu in declarations:
        return True
    if attendu.endswith("/*"):
        prefixe = attendu[:-1]
        return any(d == attendu or d.startswith(prefixe) for d in declarations)
    return any(fnmatch.fnmatch(attendu, d) for d in declarations
               if "*" in d or "?" in d)


def _lire_json_verifie(racine: pathlib.Path, nom: str, erreurs: list[str]):
    chemin = racine / "tools" / "interactions" / nom
    if not chemin.is_file():
        erreurs.append(f"{nom} : fichier manquant ({chemin})")
        return None
    try:
        texte = chemin.read_text(encoding="utf-8")
    except OSError as exc:
        erreurs.append(f"{nom} : illisible ({exc})")
        return None
    if not texte.strip():
        erreurs.append(f"{nom} : fichier vide")
        return None
    try:
        return json.loads(texte)
    except json.JSONDecodeError as exc:
        erreurs.append(f"{nom} : JSON invalide ({exc})")
        return None


def verifier_paquet(racine: pathlib.Path = RACINE,
                    pyproject: dict | None = None) -> list[str]:
    """Vérifie statiquement le paquet du programme I et rend la liste des écarts."""
    racine = pathlib.Path(racine)
    erreurs: list[str] = []

    if pyproject is None:
        chemin = racine / "pyproject.toml"
        if not chemin.is_file():
            erreurs.append(f"pyproject.toml : fichier manquant ({chemin})")
        elif tomllib is None:
            erreurs.append("pyproject.toml : tomllib absent (Python < 3.11)")
        else:
            try:
                with chemin.open("rb") as flux:
                    pyproject = tomllib.load(flux)
            except (OSError, tomllib.TOMLDecodeError) as exc:
                erreurs.append(f"pyproject.toml : illisible ({exc})")

    if isinstance(pyproject, dict):
        declarations = _paquets_declares(pyproject)
        for paquet in PAQUETS_ATTENDUS:
            if not _paquet_declare(paquet, declarations):
                erreurs.append(f"paquet {paquet} : non déclaré dans pyproject.toml")
        for paquet in ("tools.jeux", "tools.jeux.codecs", "tools.jeux.regles"):
            if not _paquet_declare(paquet, declarations):
                erreurs.append(f"paquet {paquet} : non déclaré dans pyproject.toml")
        if not _donnee_couverte("lexique_multilingue.json",
                                _donnees_declarees(pyproject, "tools.jeux")):
            erreurs.append("package-data tools.jeux : lexique_multilingue.json absent")
        for paquet, attendus in (("tools.interactions", DONNEES_INTERACTIONS),
                                 ("tools.interfaces", DONNEES_INTERFACES)):
            donnees = _donnees_declarees(pyproject, paquet)
            for attendu in attendus:
                if not _donnee_couverte(attendu, donnees):
                    erreurs.append(
                        f"package-data {paquet} : donnée {attendu!r} non déclarée")
    elif pyproject is not None:
        erreurs.append("pyproject.toml : objet TOML attendu")

    for nom, (schema, cle, nombre) in ATTENDUS_DONNEES.items():
        doc = _lire_json_verifie(racine, nom, erreurs)
        if doc is None:
            continue
        if not isinstance(doc, dict):
            erreurs.append(f"{nom} : objet JSON attendu")
            continue
        if doc.get("schema") != schema:
            erreurs.append(f"{nom} : schéma {schema!r} attendu, reçu {doc.get('schema')!r}")
        if doc.get("version") != 1:
            erreurs.append(f"{nom} : version 1 attendue, reçue {doc.get('version')!r}")
        valeurs = doc.get(cle)
        if not isinstance(valeurs, list) or len(valeurs) != nombre:
            recu = len(valeurs) if isinstance(valeurs, list) else type(valeurs).__name__
            erreurs.append(f"{nom} : {nombre} entrées {cle} attendues, reçu {recu}")

    dico = _lire_json_verifie(racine, "dictionnaire.json", erreurs)
    if dico is not None:
        if not isinstance(dico, dict):
            erreurs.append("dictionnaire.json : objet JSON attendu")
        else:
            if dico.get("schema") != "drave.dictionnaire":
                erreurs.append(
                    f"dictionnaire.json : schéma 'drave.dictionnaire' attendu, "
                    f"reçu {dico.get('schema')!r}")
            if dico.get("version") != 1:
                erreurs.append(
                    f"dictionnaire.json : version 1 attendue, reçue {dico.get('version')!r}")
            noyau = dico.get("noyau")
            structures = noyau.get("structures") if isinstance(noyau, dict) else None
            if not isinstance(structures, list) or len(structures) != 29:
                recu = len(structures) if isinstance(structures, list) else type(structures).__name__
                erreurs.append(
                    f"dictionnaire.json : 29 structures attendues, reçu {recu}")
            nip = dico.get("nipada")
            contenus = nip.get("contenus") if isinstance(nip, dict) else None
            if not isinstance(contenus, list) or len(contenus) != 8:
                recu = len(contenus) if isinstance(contenus, list) else type(contenus).__name__
                erreurs.append(
                    f"dictionnaire.json : 8 contenus attendus, reçu {recu}")

    for nom in VUES:
        chemin = racine / "tools" / "interfaces" / "vues" / nom
        if not chemin.is_file():
            erreurs.append(f"vue {nom} : fichier manquant ({chemin})")
            continue
        try:
            if not chemin.read_text(encoding="utf-8").strip():
                erreurs.append(f"vue {nom} : fichier vide")
        except (OSError, UnicodeDecodeError) as exc:
            erreurs.append(f"vue {nom} : illisible ({exc})")

    dossier_schemas = racine / "tools" / "schemas"
    if not dossier_schemas.is_dir():
        erreurs.append(f"répertoire des schémas manquant ({dossier_schemas})")
    else:
        schemas = sorted(dossier_schemas.glob("drave-*.json"))
        if not schemas:
            erreurs.append("schémas : aucun fichier drave-*.json")
        noms = {p.name for p in schemas}
        for attendu in SCHEMAS_PROGRAMME_I:
            if attendu not in noms:
                erreurs.append(f"schéma programme I manquant : {attendu}")
        for chemin in schemas:
            try:
                doc = json.loads(chemin.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
                erreurs.append(f"schéma {chemin.name} : JSON invalide ({exc})")
                continue
            if not isinstance(doc, dict):
                erreurs.append(f"schéma {chemin.name} : objet JSON attendu")
    return erreurs


class TestPyprojectProgrammeI(unittest.TestCase):
    def test_paquets_declares(self):
        declarations = _paquets_declares(_lire_pyproject())
        for paquet in PAQUETS_ATTENDUS:
            self.assertTrue(
                _paquet_declare(paquet, declarations),
                f"{paquet} absent des paquets déclarés : {declarations}",
            )

    def test_donnees_declarees(self):
        pyproject = _lire_pyproject()
        donnees_interactions = _donnees_declarees(pyproject, "tools.interactions")
        for nom in DONNEES_INTERACTIONS:
            self.assertTrue(
                _donnee_couverte(nom, donnees_interactions),
                f"{nom} absent de package-data tools.interactions : {donnees_interactions}",
            )
        donnees_interfaces = _donnees_declarees(pyproject, "tools.interfaces")
        self.assertTrue(
            _donnee_couverte("vues/*", donnees_interfaces),
            f"vues/* absent de package-data tools.interfaces : {donnees_interfaces}",
        )

    def test_verifier_paquet_sans_ecart(self):
        self.assertEqual(verifier_paquet(RACINE), [])


class TestDonneesProgrammeI(unittest.TestCase):
    def _json(self, nom: str):
        chemin = RACINE / "tools" / "interactions" / nom
        self.assertTrue(chemin.is_file(), chemin)
        texte = chemin.read_text(encoding="utf-8")
        self.assertTrue(texte.strip(), f"{nom} vide")
        return json.loads(texte)

    def test_formats_json(self):
        doc = self._json("formats.json")
        self.assertEqual(doc["schema"], "drave.formats")
        self.assertEqual(doc["version"], 1)
        self.assertEqual(len(doc["formats"]), 6)
        self.assertEqual(len({f["id"] for f in doc["formats"]}), 6)

    def test_capacites_json(self):
        doc = self._json("capacites.json")
        self.assertEqual(doc["schema"], "drave.capacites")
        self.assertEqual(doc["version"], 1)
        self.assertEqual(len(doc["capacites"]), 3)
        self.assertEqual(len({c["id"] for c in doc["capacites"]}), 3)

    def test_modules_json(self):
        doc = self._json("modules.json")
        self.assertEqual(doc["schema"], "drave.modules")
        self.assertEqual(doc["version"], 1)
        self.assertEqual(len(doc["modules"]), 9)
        self.assertEqual(len({m["id"] for m in doc["modules"]}), 9)

    def test_dictionnaire_json(self):
        doc = self._json("dictionnaire.json")
        self.assertEqual(doc["schema"], "drave.dictionnaire")
        self.assertEqual(doc["version"], 1)
        self.assertEqual(len(doc["noyau"]["structures"]), 29)
        self.assertEqual(len(doc["nipada"]["contenus"]), 8)
        valide = SOC.valide_dictionnaire(doc)
        self.assertEqual(valide, doc)

    def test_vues_existent_et_non_vides(self):
        dossier = RACINE / "tools" / "interfaces" / "vues"
        for nom in VUES:
            with self.subTest(vue=nom):
                chemin = dossier / nom
                self.assertTrue(chemin.is_file(), chemin)
                self.assertTrue(chemin.read_text(encoding="utf-8").strip(),
                                f"vue vide : {nom}")


class TestModulesProgrammeI(unittest.TestCase):
    def test_fichiers_modules_presents(self):
        for nom in TOUS_MODULES:
            with self.subTest(module=nom):
                chemin = RACINE / (nom.replace(".", "/") + ".py")
                self.assertTrue(chemin.is_file(), chemin)

    def test_imports_modules(self):
        for nom in TOUS_MODULES:
            with self.subTest(module=nom):
                try:
                    module = importlib.import_module(nom)
                except ModuleNotFoundError as exc:
                    self.fail(f"{nom} : import impossible ({exc})")
                except Exception as exc:  # noqa: BLE001 — diagnostic du test
                    self.fail(f"{nom} : import en erreur ({type(exc).__name__}: {exc})")
                self.assertIsNotNone(module)

    def test_commandes_34_callables(self):
        self.assertEqual(len(C.COMMANDES), 34)
        self.assertEqual(len(set(C.COMMANDES)), 34)
        for nom, fonction in C.COMMANDES.items():
            with self.subTest(commande=nom):
                self.assertTrue(callable(fonction), f"{nom} non callable")

    def test_compteurs_registres(self):
        self.assertEqual(len(F.formats_ids()), 6)
        self.assertEqual(len(M.ids()), 9)
        self.assertEqual(len(A.capacites_ids()), 3)


class TestSchemasProgrammeI(unittest.TestCase):
    def test_tous_les_schemas_se_chargent(self):
        schemas = sorted((RACINE / "tools" / "schemas").glob("drave-*.json"))
        self.assertGreaterEqual(len(schemas), 15)
        for chemin in schemas:
            with self.subTest(schema=chemin.name):
                try:
                    doc = json.loads(chemin.read_text(encoding="utf-8"))
                except json.JSONDecodeError as exc:
                    self.fail(f"{chemin.name} : JSON invalide ({exc})")
                self.assertIsInstance(doc, dict, chemin.name)

    def test_schemas_programme_i_presents(self):
        dossier = RACINE / "tools" / "schemas"
        for nom in SCHEMAS_PROGRAMME_I:
            with self.subTest(schema=nom):
                chemin = dossier / nom
                self.assertTrue(chemin.is_file(), chemin)
                doc = json.loads(chemin.read_text(encoding="utf-8"))
                self.assertEqual(doc.get("type"), "object")
        # Le schéma de diagnostic n'existe que s'il a été ajouté : s'il est présent,
        # il doit être du JSON valide (déjà couvert par le test global ci-dessus).
        for chemin in sorted(dossier.glob("drave-diagnostic*.json")):
            with self.subTest(diagnostic=chemin.name):
                self.assertIsInstance(
                    json.loads(chemin.read_text(encoding="utf-8")), dict)


class TestControleNegatifPaquet(unittest.TestCase):
    def test_donnee_manquante_detectee(self):
        with tempfile.TemporaryDirectory() as tmp:
            racine = pathlib.Path(tmp)
            (racine / "tools" / "interactions").mkdir(parents=True)
            erreurs = verifier_paquet(racine, pyproject=_lire_pyproject())
            self.assertTrue(
                any("formats.json" in e and "manquant" in e for e in erreurs),
                erreurs,
            )

    def test_donnee_vide_detectee(self):
        with tempfile.TemporaryDirectory() as tmp:
            racine = pathlib.Path(tmp)
            dossier = racine / "tools" / "interactions"
            dossier.mkdir(parents=True)
            (dossier / "formats.json").write_text("   \n", encoding="utf-8")
            erreurs = verifier_paquet(racine, pyproject=_lire_pyproject())
            self.assertTrue(
                any("formats.json" in e and "vide" in e for e in erreurs),
                erreurs,
            )

    def test_json_invalide_detecte(self):
        with tempfile.TemporaryDirectory() as tmp:
            racine = pathlib.Path(tmp)
            dossier = racine / "tools" / "interactions"
            dossier.mkdir(parents=True)
            (dossier / "formats.json").write_text("{pas du json", encoding="utf-8")
            erreurs = verifier_paquet(racine, pyproject=_lire_pyproject())
            self.assertTrue(
                any("formats.json" in e and "JSON invalide" in e for e in erreurs),
                erreurs,
            )

    def test_pyproject_ampute_detecte(self):
        pyproject = _lire_pyproject()
        pyproject["tool"]["setuptools"]["packages"] = ["tools"]
        erreurs = verifier_paquet(RACINE, pyproject=pyproject)
        for paquet in PAQUETS_ATTENDUS:
            self.assertTrue(
                any(paquet in e and "non déclaré" in e for e in erreurs),
                (paquet, erreurs),
            )

    def test_empaquetage_reste_vert(self):
        resultat = subprocess.run(
            [sys.executable, "tools/tests/test_empaquetage.py"],
            cwd=RACINE, capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(
            resultat.returncode, 0,
            f"stdout:\n{resultat.stdout}\nstderr:\n{resultat.stderr}",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
