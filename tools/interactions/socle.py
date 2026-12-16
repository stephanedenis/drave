#!/usr/bin/env python3
"""socle.py — I06 : le socle sémantique neutre (registre, dictionnaire versionné, patchs).

Lien avec **Panini-FS** : un **dictionnaire** (`noyau` = structures, `nipada` = contenus,
`patchs`), un **encodage** (le flou peut être dans l'encodage), un **décodage déterministe** à
`(représentation, dictionnaire, patchs)` figés ; un **patch est la trace d'un échec** (un token
absent du dictionnaire), stocké dans le contenu. **Le taux de compression n'est pas le critère** :
ce sont la fidélité, le déterminisme et la traçabilité. Ici, c'est un **registre d'objets**
(fichier/mémoire) et une **API**, pas un système de fichiers FUSE ; le capital Panini-FS (POC E2)
n'est pas encore branché (Q9/D8). Contrat :
[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 4 ;
fiche [`I06-socle-semantique.md`](../../docs/pilotage/backlog/I06-socle-semantique.md).

Usage :
  python3 -m tools.interactions.socle --porte
  python3 -m tools.interactions.socle --mesure reports/i06-socle.json
  python3 -m tools.interactions.socle --demo
"""
from __future__ import annotations

import argparse
import copy
import fcntl
import hashlib
import json
import os
import pathlib
import re
import sys
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import (  # noqa: E402
    Refus, canon_json, empreinte, enveloppe, enveloppe_refus, valide_annotation, valide_corps,
)

DICO_PATH = pathlib.Path(__file__).resolve().with_name("dictionnaire.json")
CLES_DICO = {"schema", "version", "nom", "noyau", "nipada", "patchs"}
CLES_NOYAU = {"structures"}
CLES_NIPADA = {"contenus"}
CLES_OBJET = {"schema", "version", "id", "sha256", "corps", "annotation", "provenance",
              "dictionnaire"}
CLES_CORPS = {"type", "codec", "unites", "patchs"}
CLES_PATCH = {"position", "ecart", "raison", "contenu"}
TOKEN_RE = re.compile(r"\w+|[^\w\s]|\s+", re.UNICODE)


def _lire_lignes_jsonl(texte: str, origine: str) -> dict[str, dict]:
    """Analyse un JSONL du socle ; toute ligne non conforme est un refus nommé."""
    objets: dict[str, dict] = {}
    for numero, ligne in enumerate(texte.splitlines(), start=1):
        if not ligne.strip():
            continue
        try:
            obj = json.loads(ligne)
        except (json.JSONDecodeError, ValueError) as exc:
            raise Refus("SOCLE_CORROMPU",
                        f"{origine} ligne {numero} illisible : {exc}") from exc
        if not isinstance(obj, dict) or not isinstance(obj.get("id"), str) or not obj["id"]:
            raise Refus("SOCLE_CORROMPU",
                        f"{origine} ligne {numero} : objet JSON sans id textuel")
        objets[obj["id"]] = obj
    return objets


def _lire_fd(fd: int) -> bytes:
    """Lit tout le contenu d'un descripteur sans modifier son offset (lecture sous verrou)."""
    morceaux: list[bytes] = []
    pos = 0
    while True:
        bloc = os.pread(fd, 65536, pos)
        if not bloc:
            break
        morceaux.append(bloc)
        pos += len(bloc)
    return b"".join(morceaux)


def _texte_utf8(valeur: Any, code: str, message: str) -> str:
    """Valide une chaîne encodable UTF-8 (refuse les surrogates isolés)."""
    if not isinstance(valeur, str):
        raise Refus(code, message)
    try:
        valeur.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise Refus(code, message) from exc
    return valeur


def valide_dictionnaire(dico: Any) -> dict:
    """Registre fermé du dictionnaire : noyau, nipadа, patchs ; unique et typé."""
    if not isinstance(dico, dict) or set(dico) != CLES_DICO:
        raise Refus("DICTIONNAIRE_INVALIDE", "dictionnaire : clés fermées attendues")
    if dico.get("schema") != "drave.dictionnaire" or dico.get("version") != 1:
        raise Refus("DICTIONNAIRE_INVALIDE", "dictionnaire : schema/version inconnus")
    if not isinstance(dico.get("nom"), str) or not dico["nom"]:
        raise Refus("DICTIONNAIRE_INVALIDE", "dictionnaire : nom non vide attendu")
    _texte_utf8(dico["nom"], "DICTIONNAIRE_INVALIDE", "dictionnaire : nom non encodable UTF-8")
    for cle, sous_cles in (("noyau", CLES_NOYAU), ("nipada", CLES_NIPADA)):
        bloc = dico.get(cle)
        if not isinstance(bloc, dict) or set(bloc) != sous_cles:
            raise Refus("DICTIONNAIRE_INVALIDE", f"dictionnaire : {cle} fermé attendu")
        for sc in sous_cles:
            valeurs = bloc[sc]
            if not isinstance(valeurs, list) or any(not isinstance(x, str) for x in valeurs):
                raise Refus("DICTIONNAIRE_INVALIDE", f"dictionnaire : {cle}.{sc} = liste de chaînes")
            for x in valeurs:
                _texte_utf8(x, "DICTIONNAIRE_INVALIDE",
                            f"dictionnaire : {cle}.{sc} contient un texte non encodable UTF-8")
    if not isinstance(dico.get("patchs"), list):
        raise Refus("DICTIONNAIRE_INVALIDE", "dictionnaire : patchs = liste attendue")
    vus: set[str] = set()
    for cle in ("noyau", "nipada"):
        for sc in (CLES_NOYAU if cle == "noyau" else CLES_NIPADA):
            for token in dico[cle][sc]:
                if token in vus:
                    raise Refus("DICTIONNAIRE_INVALIDE", f"token dupliqué : {token!r}")
                vus.add(token)
    try:
        json.dumps(dico, ensure_ascii=False, allow_nan=False).encode("utf-8")
    except (TypeError, ValueError, OverflowError, UnicodeEncodeError) as exc:
        raise Refus("DICTIONNAIRE_INVALIDE",
                    "dictionnaire non sérialisable JSON/UTF-8") from exc
    return dico


def version_dictionnaire(dico: dict) -> str:
    """La version du dictionnaire : SHA-256 de son JSON canonique (git référence ce SHA)."""
    valide_dictionnaire(dico)
    return hashlib.sha256(canon_json(dico).encode("utf-8")).hexdigest()


def charger_dictionnaire(chemin: pathlib.Path | None = None) -> dict:
    p = pathlib.Path(chemin) if chemin else DICO_PATH
    try:
        dico = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        raise Refus("DICTIONNAIRE_INVALIDE", f"dictionnaire illisible : {exc}") from exc
    return valide_dictionnaire(dico)


def tokeniser(texte: str) -> list[str]:
    """Découpe une surface en tokens qui se recollent **exactement** (mots, ponctuation, espaces)."""
    if not isinstance(texte, str):
        raise Refus("TEXTE_INVALIDE", "texte non textuel")
    tokens = TOKEN_RE.findall(texte)
    if "".join(tokens) != texte:
        raise Refus("TEXTE_INVALIDE", "tokenisation non fidèle (caractère hors grammaire)")
    return tokens


def _diff(a: Any, b: Any, chemin: str = "corps") -> list[dict]:
    out: list[dict] = []
    if type(a) is not type(b):
        return [{"chemin": chemin, "avant": a, "apres": b}]
    if isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append({"chemin": f"{chemin}.{k}", "avant": a.get(k), "apres": b.get(k)})
            else:
                out += _diff(a[k], b[k], f"{chemin}.{k}")
    elif isinstance(a, list):
        if len(a) != len(b):
            out.append({"chemin": f"{chemin}.longueur", "avant": len(a), "apres": len(b)})
        for i in range(min(len(a), len(b))):
            out += _diff(a[i], b[i], f"{chemin}[{i}]")
    elif a != b:
        out.append({"chemin": chemin, "avant": a, "apres": b})
    return out


class Socle:
    """Registre d'objets neutres + dictionnaire versionné + patchs (en mémoire ou fichier).

    Persistance JSONL (une ligne = un objet JSON, `id = sha256 du corps`) : l'ajout se fait
    sous verrou inter-processus `fcntl.flock` exclusif, après relecture du fichier sous le
    même verrou pour dédupliquer ; la ligne complète est écrite en un seul `os.write` (mode
    `0600`), suivie d'un `os.fsync` avant retour. En cas d'échec d'écriture, le fichier est
    tronqué à sa taille antérieure pour ne jamais laisser de ligne partielle. Une ligne
    illisible ou corrompue (JSON invalide, objet sans id, UTF-8 invalide) donne un **refus
    nommé** `SOCLE_CORROMPU` (jamais d'ignorance silencieuse) ; un échec d'E/S d'écriture donne
    `SOCLE_ECRITURE`. La lecture initiale se fait sous verrou partagé.
    """

    def __init__(self, dictionnaire: dict | None = None,
                 chemin: pathlib.Path | str | None = None) -> None:
        self.dictionnaire = valide_dictionnaire(copy.deepcopy(
            dictionnaire if dictionnaire is not None else charger_dictionnaire()))
        self.version = version_dictionnaire(self.dictionnaire)
        self.chemin = pathlib.Path(chemin) if chemin else None
        self._objets: dict[str, dict] = {}
        self._map: dict[str, dict] = {}
        for i, token in enumerate(self.dictionnaire["noyau"]["structures"]):
            self._map[token] = {"source": "noyau", "indice": i}
        for i, token in enumerate(self.dictionnaire["nipada"]["contenus"]):
            self._map[token] = {"source": "nipada", "indice": i}
        if self.chemin and self.chemin.exists():
            self._objets = self._charger_fichier()

    def _charger_fichier(self) -> dict[str, dict]:
        """Lit le JSONL sous verrou partagé ; refuse nommément toute ligne illisible."""
        assert self.chemin is not None
        try:
            with self.chemin.open("r", encoding="utf-8") as f:
                fcntl.flock(f.fileno(), fcntl.LOCK_SH)
                try:
                    texte = f.read()
                finally:
                    fcntl.flock(f.fileno(), fcntl.LOCK_UN)
        except UnicodeDecodeError as exc:
            raise Refus("SOCLE_CORROMPU",
                        f"{self.chemin} illisible en UTF-8 : {exc}") from exc
        except OSError as exc:
            raise Refus("SOCLE_CORROMPU",
                        f"{self.chemin} illisible : {exc}") from exc
        return _lire_lignes_jsonl(texte, str(self.chemin))

    def _ajouter_persistant(self, obj: dict) -> bool:
        """Ajoute l'objet au JSONL sous verrou exclusif ; rend True s'il a été écrit.

        Sous le verrou, le fichier est relu et analysé : un id déjà présent rend False sans
        réécriture (déduplication entre processus et entre instances). Les objets ajoutés
        par d'autres processus sont fusionnés dans `self._objets`.
        """
        assert self.chemin is not None
        try:
            self.chemin.parent.mkdir(parents=True, exist_ok=True)
            fd = os.open(self.chemin, os.O_RDWR | os.O_CREAT | os.O_APPEND, 0o600)
        except OSError as exc:
            raise Refus("SOCLE_ECRITURE",
                        f"ouverture du socle impossible : {exc}") from exc
        try:
            try:
                os.fchmod(fd, 0o600)
                fcntl.flock(fd, fcntl.LOCK_EX)
                try:
                    brut = _lire_fd(fd)
                    try:
                        contenu = brut.decode("utf-8")
                    except UnicodeDecodeError as exc:
                        raise Refus("SOCLE_CORROMPU",
                                    f"{self.chemin} illisible en UTF-8 : {exc}") from exc
                    existants = _lire_lignes_jsonl(contenu, str(self.chemin))
                    for oid, existant in existants.items():
                        self._objets.setdefault(oid, existant)
                    if obj["id"] in existants:
                        return False
                    ligne = json.dumps(obj, ensure_ascii=False, sort_keys=True,
                                       separators=(",", ":")) + "\n"
                    charge = ligne.encode("utf-8")
                    if brut and not brut.endswith(b"\n"):
                        charge = b"\n" + charge
                    taille_avant = os.fstat(fd).st_size
                    try:
                        n = os.write(fd, charge)
                        if n != len(charge):
                            raise OSError(f"écriture partielle ({n}/{len(charge)} octets)")
                        os.fsync(fd)
                    except OSError:
                        try:
                            os.ftruncate(fd, taille_avant)
                            os.fsync(fd)
                        except OSError:
                            pass
                        raise
                    self._objets[obj["id"]] = obj
                    return True
                finally:
                    fcntl.flock(fd, fcntl.LOCK_UN)
            except Refus:
                raise
            except OSError as exc:
                raise Refus("SOCLE_ECRITURE",
                            f"écriture du socle impossible : {exc}") from exc
        finally:
            os.close(fd)

    # -- enveloppe ---------------------------------------------------------
    def _env(self, operation: str, ok: bool, **champs: Any) -> dict:
        out = {"schema": "drave.socle", "version": 1, "operation": operation,
               "ok": bool(ok), "refus": None, "trace": [], "cout": {},
               "version_dictionnaire": self.version}
        out.update(champs)
        return out

    def _refus(self, operation: str, code: str, message: str) -> dict:
        return enveloppe_refus("drave.socle", 1, operation, None,
                               Refus(code, message).vers_dict(),
                               version_dictionnaire=self.version)

    # -- dictionnaire ------------------------------------------------------
    def versionner(self, dictionnaire: dict | None = None) -> dict:
        try:
            dico = valide_dictionnaire(copy.deepcopy(
                dictionnaire if dictionnaire is not None else self.dictionnaire))
            v = version_dictionnaire(dico)
            return self._env("version", True, nom=dico["nom"], version_dictionnaire=v)
        except Refus as exc:
            return self._refus("version", exc.code, exc.message)

    # -- encodage / registre ----------------------------------------------
    def encoder(self, texte: Any, langue: str | None = None,
                source: str | None = None) -> dict:
        """Construit l'objet neutre (corps canonique + annotation + provenance + dictionnaire)."""
        if not isinstance(texte, str) or not texte:
            raise Refus("TEXTE_INVALIDE", "texte vide ou non textuel")
        try:
            texte.encode("utf-8")
        except UnicodeEncodeError as exc:
            raise Refus("TEXTE_INVALIDE", "texte non encodable UTF-8") from exc
        tokens = tokeniser(texte)
        unites: list[dict] = []
        patchs: list[dict] = []
        for pos, tok in enumerate(tokens):
            if tok in self._map:
                unites.append(dict(self._map[tok]))
            else:
                idx = len(patchs)
                patchs.append({
                    "position": pos, "ecart": tok,
                    "raison": "absent du dictionnaire",
                    "contenu": {"type": "unite", "position": pos},
                })
                unites.append({"litteral": {"patch": idx}})
        corps = {"type": "representation", "codec": "dictionnaire-v1",
                 "unites": unites, "patchs": patchs}
        valide_corps(corps)
        sha = empreinte(corps)
        annotation = valide_annotation({
            "langue": langue or "und", "source": source or "socle",
            "longueur_source": len(texte), "unites": len(tokens), "patchs": len(patchs),
            "couverture": round((len(tokens) - len(patchs)) / max(1, len(tokens)), 6),
        })
        return {
            "schema": "drave.objet", "version": 1,
            "id": "sha256:" + sha, "sha256": sha,
            "corps": corps, "annotation": annotation,
            "provenance": {"operateur": "socle.encoder", "codec": "dictionnaire-v1",
                           "dictionnaire": self.dictionnaire["nom"],
                           "dictionnaire_version": self.version},
            "dictionnaire": {"nom": self.dictionnaire["nom"], "version": self.version},
        }

    def enregistrer(self, texte: Any, langue: str | None = None,
                    source: str | None = None) -> dict:
        try:
            obj = self.encoder(texte, langue=langue, source=source)
            if self.chemin:
                nouveau = self._ajouter_persistant(obj)
            else:
                nouveau = obj["id"] not in self._objets
                if nouveau:
                    self._objets[obj["id"]] = obj
            n_patchs = len(obj["corps"]["patchs"])
            return self._env("enregistrer", True, objet=obj, patchs=n_patchs,
                             candidat=n_patchs > 0, texte=texte,
                             trace=[{"etape": "encoder", "codec": "dictionnaire-v1",
                                     "dictionnaire": self.dictionnaire["nom"]}],
                             cout={"octets_source": len(texte.encode("utf-8")),
                                   "unites": len(obj["corps"]["unites"]),
                                   "patchs": n_patchs, "nouveau": nouveau})
        except Refus as exc:
            return self._refus("enregistrer", exc.code, exc.message)

    def objets(self) -> list[dict]:
        """Les objets enregistrés (copie), dans l'ordre trié des id."""
        return [copy.deepcopy(o) for _, o in sorted(self._objets.items())]

    def lire(self, id_: Any) -> dict:
        if not isinstance(id_, str):
            return self._refus("lire", "OBJET_INCONNU", "id d'objet non textuel")
        obj = self._objets.get(id_)
        if obj is None:
            return self._refus("lire", "OBJET_INCONNU", f"objet inconnu : {id_!r}")
        return self._env("lire", True, objet=copy.deepcopy(obj),
                         patchs=len(obj["corps"]["patchs"]),
                         candidat=bool(obj["corps"]["patchs"]))

    def _valide_objet(self, obj: Any) -> dict:
        if not isinstance(obj, dict) or set(obj) != CLES_OBJET:
            raise Refus("OBJET_INVALIDE", "objet : clés fermées attendues")
        if obj.get("schema") != "drave.objet" or obj.get("version") != 1:
            raise Refus("OBJET_INVALIDE", "objet : schema/version inconnus")
        corps = obj.get("corps")
        if not isinstance(corps, dict) or set(corps) != CLES_CORPS:
            raise Refus("OBJET_INVALIDE", "objet : corps fermé attendu")
        if corps.get("type") != "representation" or corps.get("codec") != "dictionnaire-v1":
            raise Refus("OBJET_INVALIDE", "objet : type/codec inconnus")
        valide_corps(corps)
        try:
            sha = empreinte(corps)
        except (UnicodeEncodeError, TypeError, ValueError, OverflowError) as exc:
            raise Refus("OBJET_INVALIDE",
                        "objet : corps non sérialisable JSON/UTF-8") from exc
        if obj.get("sha256") != sha or obj.get("id") != "sha256:" + sha:
            raise Refus("HASH_INVALIDE", "objet : sha256/id ne correspondent pas au corps")
        valide_annotation(obj.get("annotation"))
        dref = obj.get("dictionnaire")
        if not isinstance(dref, dict) or set(dref) != {"nom", "version"}:
            raise Refus("OBJET_INVALIDE", "objet : référence de dictionnaire fermée attendue")
        if not isinstance(dref.get("nom"), str) or not isinstance(dref.get("version"), str):
            raise Refus("OBJET_INVALIDE", "objet : référence de dictionnaire textuelle attendue")
        return obj

    def decoder(self, objet_ou_id: Any, dictionnaire: dict | None = None) -> dict:
        try:
            if isinstance(objet_ou_id, str):
                obj = self._objets.get(objet_ou_id)
                if obj is None:
                    raise Refus("OBJET_INCONNU", f"objet inconnu : {objet_ou_id!r}")
            elif isinstance(objet_ou_id, dict):
                obj = objet_ou_id
            else:
                raise Refus("OBJET_INCONNU", "objet ou id attendu")
            obj = self._valide_objet(obj)
            if dictionnaire is None:
                dico, version = self.dictionnaire, self.version
            else:
                dico = valide_dictionnaire(copy.deepcopy(dictionnaire))
                version = version_dictionnaire(dico)
            dref = obj["dictionnaire"]
            if dref["nom"] != dico["nom"] or dref["version"] != version:
                raise Refus("VERSION_DICTIONNAIRE",
                            f"objet décodé avec {dref['nom']}@{dref['version'][:12]} ; "
                            f"fourni {dico['nom']}@{version[:12]}")
            structures = dico["noyau"]["structures"]
            contenus = dico["nipada"]["contenus"]
            corps = obj["corps"]
            unites, patchs = corps["unites"], corps["patchs"]
            if not isinstance(unites, list) or not isinstance(patchs, list):
                raise Refus("OBJET_INVALIDE", "unites/patchs = listes attendues")
            for p in patchs:
                if not isinstance(p, dict) or set(p) != CLES_PATCH:
                    raise Refus("PATCH_INCONNU", "patch : clés fermées attendues")
            tokens: list[str] = []
            utilises: set[int] = set()
            for i, u in enumerate(unites):
                if not isinstance(u, dict):
                    raise Refus("OBJET_INVALIDE", f"unité {i} non objet")
                if set(u) == {"source", "indice"}:
                    if u["source"] not in ("noyau", "nipada"):
                        raise Refus("OBJET_INVALIDE", f"source inconnue : {u['source']!r}")
                    table = structures if u["source"] == "noyau" else contenus
                    if (not isinstance(u["indice"], int) or isinstance(u["indice"], bool)
                            or not (0 <= u["indice"] < len(table))):
                        raise Refus("OBJET_INVALIDE", f"indice hors table : {u!r}")
                    tokens.append(table[u["indice"]])
                elif set(u) == {"litteral"}:
                    v = u["litteral"]
                    if not isinstance(v, dict) or set(v) != {"patch"} or not isinstance(v.get("patch"), int):
                        raise Refus("PATCH_INCONNU", f"littéral sans patch valide : {u!r}")
                    idx = v["patch"]
                    if idx < 0 or idx >= len(patchs) or idx in utilises:
                        raise Refus("PATCH_INCONNU", f"patch inconnu ou dupliqué : {idx}")
                    patch = patchs[idx]
                    if not isinstance(patch.get("ecart"), str):
                        raise Refus("PATCH_INCONNU", f"patch sans écart : {idx}")
                    contenu = patch.get("contenu")
                    if (not isinstance(contenu, dict) or contenu.get("type") != "unite"
                            or contenu.get("position") != i):
                        raise Refus("PATCH_INCONNU", f"patch {idx} ne nomme pas l'unité {i}")
                    utilises.add(idx)
                    tokens.append(patch["ecart"])
                else:
                    raise Refus("OBJET_INVALIDE", f"unité inconnue : {u!r}")
            if utilises != set(range(len(patchs))):
                raise Refus("PATCH_INCONNU", "patch non référencé par le contenu")
            texte = "".join(tokens)
            return self._env("decoder", True, objet=obj, texte=texte,
                             patchs=len(patchs), candidat=bool(patchs),
                             trace=[{"etape": "decoder", "unites": len(tokens),
                                     "patchs": len(patchs)}],
                             cout={"octets_source": len(texte.encode("utf-8"))})
        except Refus as exc:
            return self._refus("decoder", exc.code, exc.message)

    def diff(self, a: Any, b: Any) -> dict:
        try:
            def resoudre(x: Any) -> dict:
                if isinstance(x, str):
                    obj = self._objets.get(x)
                    if obj is None:
                        raise Refus("OBJET_INCONNU", f"objet inconnu : {x!r}")
                    return self._valide_objet(obj)
                return self._valide_objet(x)
            oa, ob = resoudre(a), resoudre(b)
            d = _diff(oa["corps"], ob["corps"])
            return self._env("diff", True, id_a=oa["id"], id_b=ob["id"],
                             identiques=(oa["id"] == ob["id"] and not d),
                             corps_identiques=(oa["corps"] == ob["corps"]),
                             diff=d, trace=[{"etape": "diff", "differences": len(d)}])
        except Refus as exc:
            return self._refus("diff", exc.code, exc.message)

    def candidats(self) -> dict:
        cands = []
        for oid in sorted(self._objets):
            obj = self._objets[oid]
            if obj["corps"]["patchs"]:
                cands.append({"id": oid, "patchs": len(obj["corps"]["patchs"]),
                              "ecarts": sorted({p["ecart"] for p in obj["corps"]["patchs"]})})
        return self._env("candidats", True, candidats=cands, n=len(cands),
                         trace=[{"etape": "candidats", "n": len(cands)}])


# --------------------------------------------------------------------------- mesure et porte

def _textes_mesure() -> list[str]:
    return [
        "Le chat dort.",
        "Le chien mange la souris.",
        "La souris dort sur le toit.",
        "Le chat mange.",
        "Il dort.",
        "Le chien et le chat.",
        "Le chat de la maison.",
        "La maison est sur le toit.",
        "Le dragon dort.",
        "Le chat dort à Paris.",
    ]


def mesurer() -> dict:
    socle = Socle()
    textes = _textes_mesure()
    fidelite = determinisme = traceabilite = 0
    candidats_porteurs = 0
    candidats_ok = 0
    tailles = []
    patchs_total = 0
    for t in textes:
        r1 = socle.enregistrer(t, langue="fr")
        if not r1["ok"]:
            continue
        obj = r1["objet"]
        r1b = socle.enregistrer(t, langue="fr")
        d = socle.decoder(obj)
        if d["ok"] and d["texte"] == t:
            fidelite += 1
        if (r1b["ok"] and r1b["objet"]["id"] == obj["id"]
                and socle.decoder(obj)["texte"] == (d.get("texte") or "")):
            determinisme += 1
        # traçabilité : chaque patch a un écart dans le texte, une position, et un contenu nommé
        ok_p = True
        for p in obj["corps"]["patchs"]:
            if (not isinstance(p.get("ecart"), str) or p["ecart"] not in t
                    or not isinstance(p.get("contenu"), dict)
                    or p["contenu"].get("type") != "unite"):
                ok_p = False
        if ok_p:
            traceabilite += 1
        n_p = len(obj["corps"]["patchs"])
        patchs_total += n_p
        attendu = n_p > 0
        if attendu:
            candidats_porteurs += 1
        if attendu == bool(r1.get("candidat")):
            candidats_ok += 1
        tailles.append({"source": len(t.encode("utf-8")),
                        "corps": len(canon_json(obj["corps"]).encode("utf-8")),
                        "unites": len(obj["corps"]["unites"]), "patchs": n_p})
    # refus
    base = socle.enregistrer("Le chat dort.")["objet"]
    alt = copy.deepcopy(socle.dictionnaire)
    alt["nipada"]["contenus"] = list(alt["nipada"]["contenus"]) + ["dragon"]
    alt["nom"] = "socle-v1-alt"
    obj_hash = copy.deepcopy(base)
    obj_hash["corps"]["unites"][0]["indice"] = 0
    # modifier le corps sans changer le hash → HASH_INVALIDE
    obj_hash["corps"]["patchs"] = [{"position": 0, "ecart": "x",
                                    "raison": "test",
                                    "contenu": {"type": "unite", "position": 0}}]
    # objet avec patch supprimé mais hash recalculé → PATCH_INCONNU
    obj_patch = socle.enregistrer("Le dragon dort.")["objet"]
    corps2 = copy.deepcopy(obj_patch["corps"])
    corps2["patchs"] = []
    sha2 = empreinte(corps2)
    obj_patch_sans = copy.deepcopy(obj_patch)
    obj_patch_sans["corps"] = corps2
    obj_patch_sans["sha256"] = sha2
    obj_patch_sans["id"] = "sha256:" + sha2
    obj_patch_extra = copy.deepcopy(obj_patch)
    corps3 = copy.deepcopy(obj_patch["corps"])
    corps3["patchs"] = list(corps3["patchs"]) + [{"position": 0, "ecart": "y",
                                                  "raison": "test",
                                                  "contenu": {"type": "unite", "position": 0}}]
    sha3 = empreinte(corps3)
    obj_patch_extra["corps"] = corps3
    obj_patch_extra["sha256"] = sha3
    obj_patch_extra["id"] = "sha256:" + sha3
    obj_invalide = copy.deepcopy(base)
    obj_invalide.pop("corps", None)
    refus_cas = {
        "objet_inconnu": lambda: socle.lire("inconnu"),
        "hash_invalide": lambda: socle.decoder(obj_hash),
        "version_dictionnaire": lambda: socle.decoder(base, alt),
        "patch_supprime": lambda: socle.decoder(obj_patch_sans),
        "patch_extra": lambda: socle.decoder(obj_patch_extra),
        "objet_invalide": lambda: socle.decoder(obj_invalide),
        "dictionnaire_invalide": lambda: socle.versionner({"schema": "drave.dictionnaire"}),
    }
    attendus = {"objet_inconnu": "OBJET_INCONNU", "hash_invalide": "HASH_INVALIDE",
                "version_dictionnaire": "VERSION_DICTIONNAIRE",
                "patch_supprime": "PATCH_INCONNU", "patch_extra": "PATCH_INCONNU",
                "objet_invalide": "OBJET_INVALIDE",
                "dictionnaire_invalide": "DICTIONNAIRE_INVALIDE"}
    refus = {}
    for nom, fn in refus_cas.items():
        r = fn()
        refus[nom] = bool(not r["ok"] and r.get("refus", {}).get("code") == attendus[nom])
    return {
        "schema": "drave.mesure.socle",
        "version": 1,
        "dictionnaire": {"nom": socle.dictionnaire["nom"], "version": socle.version,
                         "structures": len(socle.dictionnaire["noyau"]["structures"]),
                         "contenus": len(socle.dictionnaire["nipada"]["contenus"])},
        "n_textes": len(textes),
        "fidelite": fidelite,
        "determinisme": determinisme,
        "tracabilite": traceabilite,
        "candidats_porteurs": candidats_porteurs,
        "candidats_detection_ok": candidats_ok,
        "patchs_total": patchs_total,
        "tailles": tailles,
        "refus": refus,
        "version": socle.versionner()["version_dictionnaire"],
    }


def porte() -> int:
    erreurs: list[str] = []
    socle = Socle()
    for t in ("Le chat dort.", "Le chien mange la souris.", "Le dragon dort."):
        r = socle.enregistrer(t, langue="fr")
        if not r["ok"]:
            erreurs.append(f"enregistrer : {r.get('refus')}")
            continue
        d = socle.decoder(r["objet"])
        if not (d["ok"] and d["texte"] == t):
            erreurs.append(f"fidélité {t!r} : {d.get('refus')}")
        d2 = socle.decoder(r["objet"]["id"])
        if not (d2["ok"] and d2["texte"] == t):
            erreurs.append(f"décodage par id {t!r}")
        if r["candidat"] != (r["patchs"] > 0):
            erreurs.append(f"candidat incohérent : {t!r}")
    if not socle.lire("inconnu").get("refus", {}).get("code") == "OBJET_INCONNU":
        erreurs.append("objet inconnu accepté")
    alt = copy.deepcopy(socle.dictionnaire)
    alt["nom"] = "autre"
    alt["nipada"]["contenus"] = alt["nipada"]["contenus"] + ["dragon"]
    obj = socle.enregistrer("Le chat dort.")["objet"]
    if socle.decoder(obj, alt).get("refus", {}).get("code") != "VERSION_DICTIONNAIRE":
        erreurs.append("mauvaise version de dictionnaire acceptée")
    if erreurs:
        for e in erreurs:
            print("  ❌", e)
        return 1
    print(f"  ✅ porte socle verte : dictionnaire {socle.dictionnaire['nom']}, "
          f"fidélité, déterminisme, patchs, refus")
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
        p = pathlib.Path(a.mesure)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"  mesure socle : {m['n_textes']} textes · fidélité {m['fidelite']}/{m['n_textes']}"
              f" · déterminisme {m['determinisme']}/{m['n_textes']}"
              f" · traçabilité {m['tracabilite']}/{m['n_textes']}")
        print(f"  patchs {m['patchs_total']} · candidats porteurs {m['candidats_porteurs']}"
              f" · détection candidats {m['candidats_detection_ok']}/{m['n_textes']}"
              f" · refus justes {sum(1 for v in m['refus'].values() if v)}/{len(m['refus'])}")
        print(f"  version dictionnaire {m['version'][:16]}…")
        print(f"  écrit : {p}")
        return 0
    if a.demo:
        socle = Socle()
        for t in ("Le chat dort.", "Le dragon dort."):
            r = socle.enregistrer(t, langue="fr")
            d = socle.decoder(r["objet"])
            print(json.dumps({"texte": t, "id": r["objet"]["id"], "patchs": r["patchs"],
                              "decode": d["texte"], "candidat": r["candidat"]},
                             ensure_ascii=False))
        return 0
    print("usage : --porte | --mesure JSON | --demo")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
