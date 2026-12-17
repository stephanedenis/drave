#!/usr/bin/env python3
"""n1_surface_neutre.py — projection neutre de la RSN v1 pour N1 et mesure de la fuite.

La RSN v1 (`tools/rsn.py`) est un **quotient avec spans et formes** : ses corps portent
`langue`, `debut`/`fin`, `niveau`, des faits `graphème`/`mot`/`pos` et des prédications
`role/forme/cible` qui contiennent encore des formes de surface. Ce module définit une
**projection neutre** additive, déterministe et rétrocompatible :

  `projeter_neutre(rsn, texte=None, langue=None, source_id=None) -> EtatNeutre`

  - **corps** : seules les prédications sont conservées, sous la forme neutre canonique
    `{"type": "predication", "role": ..., "forme": ..., "cible": ...}` (rôle du vocabulaire
    fermé, chaînes canonisées par `restitution.canoniser`, `cible` chaîne comme dans
    `tools/modele_natif_3niveaux.N1Surface`). Aucun fait de surface, aucun span/offset,
    aucune `langue`, aucun `niveau`/`classe`, aucun flottant.
  - **annotation** : les informations de source sont **déplacées** hors du corps dans
    `candidate.annotation["source"]` (contexte de source, span du candidat, origine) et,
    pour l'état entier, dans `EtatNeutre.annotation_source` (texte source si reconstruit,
    langue, source_id, tokens hors prédication, spans des prédications). Elles ne sont
    jamais dans le corps et n'entrent pas dans l'empreinte RSN (`rsn.empreinte`).
  - **refus** : une RSN corrompue (non-État, corps non-dict, flottant, type inconnu, rôle
    hors vocabulaire, forme/cible manquante, span inversé, `cible` non conforme) est
    refusée par `RSNInvalide`. Un corps `fait` de surface est **nettoyé** (retiré).
  - **idempotence** : `projeter_neutre(projeter_neutre(e))` est identique à
    `projeter_neutre(e)` (corps, annotations, empreinte, `annotation_source`).

Fonctions :
  - `projeter_neutre` / `verifier_neutre` / `inspecter_neutre` : projection et contrat ;
  - `corps_neutres`, `predications_neutres`, `annotation_source` : lecture ;
  - `decoder_neutre` / `lire_notation_canonique` : miroir canonique des corps neutres
    (notation `RSN-PREDICATIONS v1`, compatible avec `N1Surface`) ;
  - `decoder_surface_annote` : restitution **assistée** par l'annotation de source N1
    (à ne jamais confondre avec une reconstruction sémantique du corps neutre) ;
  - `analyser_fuite`, `categories_echecs`, `mesurer_bench` : mesure avant/après et banc.

CLI :
  python3 tools/n1_surface_neutre.py --bench
  python3 tools/n1_surface_neutre.py --texte "Le chat dort sur le toit."
"""
from __future__ import annotations

import argparse
import collections
import copy
import hashlib
import json
import pathlib
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

import tools.n1_surface as n1  # noqa: E402
import tools.restitution as restitution  # noqa: E402
import tools.rsn as rsn  # noqa: E402
from tools.roles_vocabulaire import RoleHorsVocabulaire, normaliser_role  # noqa: E402

SCHEMA_BENCH = "drave.n1.surface.v2"
VERSION = 1
VERSION_ANNOTATION = "n1-surface-v2"
HEADER_CANONIQUE = "RSN-PREDICATIONS v1"
NEUTRAL_KEYS = ("type", "role", "forme", "cible")
NEUTRAL_KEYS_SET = frozenset(NEUTRAL_KEYS)
GLOBAL_SOURCE_KEYS = ("texte", "langue", "source_id", "version",
                      "tokens_hors_predication", "spans_predications")
SPAN_KEYS = ("debut", "fin", "span", "spans", "offset", "offsets")
RESULTATS_DEFAUT = RACINE / "work" / "n1-surface-v2" / "resultats.json"
RAPPORT_DEFAUT = RACINE / "reports" / "n1-surface-v2.json"


class RSNInvalide(n1.RSNInvalide):
    """La RSN d'entrée viole le contrat v1 ou le contrat neutre."""


RSNNeutreInvalide = RSNInvalide


class EtatNeutre(rsn.State):
    """Un `rsn.State` neutre, avec son annotation de source séparée.

    `annotation_source` est hors des corps et hors de l'empreinte RSN : c'est le
    contexte de surface que N1 seul peut lire (`decoder_surface_annote`).
    """

    __slots__ = ("annotation_source",)

    def __init__(self, id: str, candidats: list[rsn.Candidate], parent=None,
                 profondeur: int = 0, budget: dict | None = None,
                 statut: str = "ouvert", annotation_source: dict | None = None):
        super().__init__(id, candidats, parent=parent, profondeur=profondeur,
                         budget=budget, statut=statut)
        self.annotation_source = copy.deepcopy(annotation_source or {})


# --------------------------------------------------------------------------- validation


def _est_entier(valeur) -> bool:
    return isinstance(valeur, int) and not isinstance(valeur, bool)


def _anomalies_entree(etat) -> list[str]:
    """Les anomalies d'une RSN d'entrée (v1 brute, nettoyable, ou déjà neutre)."""
    anomalies: list[str] = []
    if not isinstance(etat, rsn.State):
        return [f"etat n'est pas un State : {type(etat).__name__}"]
    for i, c in enumerate(etat.candidats):
        prefixe = f"candidat[{i}]"
        if not isinstance(c, rsn.Candidate):
            anomalies.append(f"{prefixe}: n'est pas un Candidate")
            continue
        corps = c.corps
        if not isinstance(corps, dict):
            anomalies.append(f"{prefixe}: corps n'est pas un dict")
            continue
        try:
            rsn.canonicaliser(corps)
        except (TypeError, ValueError) as exc:
            anomalies.append(f"{prefixe}: corps non canonique ({exc})")
            continue
        type_ = corps.get("type")
        if type_ not in ("fait", "predication"):
            anomalies.append(f"{prefixe}: type de corps inconnu {type_!r}")
            continue
        presents = [cle for cle in ("debut", "fin") if cle in corps]
        for cle in presents:
            if not _est_entier(corps[cle]):
                anomalies.append(f"{prefixe}: {cle} doit être un entier")
        if len(presents) == 1:
            anomalies.append(f"{prefixe}: span incomplet ({presents[0]} seul)")
        if len(presents) == 2 and _est_entier(corps["debut"]) and _est_entier(corps["fin"]):
            if corps["debut"] > corps["fin"]:
                anomalies.append(f"{prefixe}: debut > fin")
        if type_ != "predication":
            # Les faits de surface (graphème/mot/pos/document/span/langue) sont
            # nettoyés par la projection : on ne les refuse pas ici.
            continue
        role = corps.get("role")
        if not isinstance(role, str) or not role.strip():
            anomalies.append(f"{prefixe}: predication sans role chaîne")
        else:
            try:
                normaliser_role(role, strict=True)
            except RoleHorsVocabulaire:
                anomalies.append(f"{prefixe}: rôle hors vocabulaire {role!r}")
        forme = corps.get("forme")
        if not isinstance(forme, str) or not restitution.canoniser(forme):
            anomalies.append(f"{prefixe}: predication sans forme exploitable")
        cible = corps.get("cible")
        # Corps brut v1 (il porte d'autres clés que le corps neutre) : la cible est
        # l'objet {"forme": ...} de tools/rsn.py. Corps déjà neutre : cible chaîne
        # (ou dict pour tolérer une entrée rsn.py sans spans).
        est_brut = any(k not in NEUTRAL_KEYS_SET for k in corps)
        if est_brut:
            if not isinstance(cible, dict) or not isinstance(cible.get("forme"), str):
                anomalies.append(f"{prefixe}: predication brute sans cible.forme chaîne")
            elif not restitution.canoniser(cible.get("forme", "")):
                anomalies.append(f"{prefixe}: cible vide")
        else:
            if isinstance(cible, dict):
                if not isinstance(cible.get("forme"), str):
                    anomalies.append(f"{prefixe}: cible.forme non chaîne")
                elif not restitution.canoniser(cible.get("forme", "")):
                    anomalies.append(f"{prefixe}: cible vide")
            elif not isinstance(cible, str) or not restitution.canoniser(cible):
                anomalies.append(f"{prefixe}: predication sans cible chaîne exploitable")
    return anomalies


def verifier_entree(etat) -> rsn.State:
    """Lève `RSNInvalide` si la RSN d'entrée est corrompue."""
    anomalies = _anomalies_entree(etat)
    if anomalies:
        raise RSNInvalide("; ".join(anomalies[:6]))
    return etat


def inspecter_neutre(etat) -> list[str]:
    """Les anomalies du contrat neutre (liste vide = valide). Ne lève jamais.

    Le contrat est strict : chaque corps est exactement
    `{type, role, forme, cible}`, sans span, langue, fait ni métadonnée de surface ;
    les chaînes sont canoniques et non vides ; aucun flottant dans le corps.
    """
    anomalies: list[str] = []
    if not isinstance(etat, rsn.State):
        return [f"etat n'est pas un State : {type(etat).__name__}"]
    for i, c in enumerate(etat.candidats):
        prefixe = f"candidat[{i}]"
        if not isinstance(c, rsn.Candidate):
            anomalies.append(f"{prefixe}: n'est pas un Candidate")
            continue
        corps = c.corps
        if not isinstance(corps, dict):
            anomalies.append(f"{prefixe}: corps n'est pas un dict")
            continue
        try:
            rsn.canonicaliser(corps)
        except (TypeError, ValueError) as exc:
            anomalies.append(f"{prefixe}: corps non canonique ({exc})")
            continue
        cles = set(corps)
        if cles != NEUTRAL_KEYS_SET:
            anomalies.append(
                f"{prefixe}: clés non neutres {sorted(cles - NEUTRAL_KEYS_SET)} "
                f"manquantes {sorted(NEUTRAL_KEYS_SET - cles)}")
        if corps.get("type") != "predication":
            anomalies.append(f"{prefixe}: type neutre attendu 'predication', "
                             f"reçu {corps.get('type')!r}")
        role = corps.get("role")
        try:
            normalise = normaliser_role(role, strict=True) if isinstance(role, str) else ""
        except RoleHorsVocabulaire:
            normalise = ""
        if not isinstance(role, str) or normalise != role or not role:
            anomalies.append(f"{prefixe}: rôle neutre invalide {role!r}")
        for cle in ("forme", "cible"):
            valeur = corps.get(cle)
            if (not isinstance(valeur, str) or not valeur
                    or restitution.canoniser(valeur) != valeur):
                anomalies.append(f"{prefixe}: {cle} non canonique ou vide {valeur!r}")
        if not isinstance(c.annotation, dict):
            anomalies.append(f"{prefixe}: annotation non dict")
    return anomalies


def verifier_neutre(etat) -> rsn.State:
    """Lève `RSNInvalide` si l'état ne respecte pas le contrat neutre."""
    anomalies = inspecter_neutre(etat)
    if anomalies:
        raise RSNInvalide("; ".join(anomalies[:6]))
    return etat


# --------------------------------------------------------------------------- helpers


def _contexte_existant(etat) -> dict | None:
    """Le contexte source déjà présent dans une annotation (état déjà neutre)."""
    if isinstance(etat, EtatNeutre):
        ctx = getattr(etat, "annotation_source", None)
        if isinstance(ctx, dict) and ctx.get("version") == VERSION_ANNOTATION:
            return copy.deepcopy(ctx)
    for c in getattr(etat, "candidats", []):
        ann = getattr(c, "annotation", None)
        if not isinstance(ann, dict):
            continue
        src = ann.get("source")
        if isinstance(src, dict) and src.get("version") == VERSION_ANNOTATION:
            return copy.deepcopy({k: src.get(k) for k in GLOBAL_SOURCE_KEYS})
    return None


def _span_candidat(corps: dict, annotation: dict) -> tuple[int | None, int | None]:
    d, f = corps.get("debut"), corps.get("fin")
    if _est_entier(d) and _est_entier(f):
        return int(d), int(f)
    src = annotation.get("source") if isinstance(annotation, dict) else None
    if isinstance(src, dict) and src.get("version") == VERSION_ANNOTATION:
        ds, fs = src.get("debut"), src.get("fin")
        if _est_entier(ds) and _est_entier(fs):
            return int(ds), int(fs)
    return None, None


def _reconstruire_faits(etat: rsn.State) -> str | None:
    """Reconstitue la source par les faits `graphème`, si la RSN en porte."""
    faits = []
    for c in etat.candidats:
        corps = c.corps
        if (isinstance(corps, dict) and corps.get("type") == "fait"
                and corps.get("niveau") == "graphème"
                and _est_entier(corps.get("debut"))
                and isinstance(corps.get("forme"), str)):
            faits.append((int(corps["debut"]), str(corps["forme"])))
    if not faits:
        return None
    faits.sort(key=lambda x: x[0])
    return "".join(forme for _, forme in faits)


def _tokens_hors_predication(source: str | None,
                             spans: list[tuple[int, int]]) -> list[dict]:
    """Les tokens de la source qui ne sont couverts par aucune prédication."""
    if not isinstance(source, str) or not source:
        return []
    n = len(source)
    bornes = sorted(
        (max(0, min(n, int(d))), max(0, min(n, int(f))))
        for d, f in spans if _est_entier(d) and _est_entier(f) and int(f) > int(d))
    fusion: list[list[int]] = []
    for d, f in bornes:
        if fusion and d <= fusion[-1][1]:
            fusion[-1][1] = max(fusion[-1][1], f)
        else:
            fusion.append([d, f])
    hors = []
    for m in re.finditer(r"[^\W_]+", source, re.UNICODE):
        s, e = m.span()
        if not any(d <= s and e <= f for d, f in fusion):
            hors.append({"debut": s, "fin": e, "texte": m.group(0)})
    return hors


def _est_corps_neutre(corps) -> bool:
    return (isinstance(corps, dict) and set(corps) == NEUTRAL_KEYS_SET
            and corps.get("type") == "predication")


# --------------------------------------------------------------------------- projection


def projeter_neutre(etat: rsn.State, texte: str | None = None,
                    langue: str | None = None,
                    source_id: str | None = None) -> EtatNeutre:
    """Projette une RSN v1 (ou déjà neutre) vers son corps neutre + annotation source.

    Ce qui est **retiré des corps** : `langue`, `debut`, `fin` et tout span/offset,
    `niveau`, `classe`, les faits `graphème`/`mot`/`pos`/`document` et toute clé de
    surface ; seules les prédications restent, sous `{type, role, forme, cible}` avec
    rôle normalisé et chaînes canonisées.
    Ce qui est **déplacé dans l'annotation** : `annotation_source` (état) et
    `candidate.annotation["source"]` (par candidat) portent le texte source si fourni
    ou reconstruit par les faits `graphème`, la langue, le `source_id`, le span du
    candidat, les tokens hors prédication et les spans des prédications.
    Un état sans prédication (texte vide/refus, ou RSN de faits seuls) rend un état
    neutre à 0 candidat, `statut="refus"`.
    """
    verifier_entree(etat)
    ctx_ex = _contexte_existant(etat)

    if texte is not None:
        source_txt = str(texte)
    elif ctx_ex is not None and ("texte" in ctx_ex):
        source_txt = ctx_ex.get("texte")
        if source_txt is not None and not isinstance(source_txt, str):
            source_txt = str(source_txt)
    else:
        source_txt = _reconstruire_faits(etat)

    if langue is not None:
        langue_val = str(langue)
    elif ctx_ex is not None and ("langue" in ctx_ex):
        langue_val = ctx_ex.get("langue")
    else:
        langue_val = next(
            (str(c.corps.get("langue")) for c in etat.candidats
             if isinstance(c.corps, dict) and isinstance(c.corps.get("langue"), str)
             and c.corps.get("langue")), None)

    if source_id is not None:
        sid = str(source_id)
    elif ctx_ex is not None:
        sid = ctx_ex.get("source_id")
    else:
        sid = None

    preds_entree = []
    for c in etat.candidats:
        corps = c.corps
        if isinstance(corps, dict) and corps.get("type") == "predication":
            d, f = _span_candidat(corps, c.annotation)
            preds_entree.append((c, d, f))
    spans = [(d, f) for _, d, f in preds_entree if d is not None and f is not None]
    tokens_hors = _tokens_hors_predication(source_txt, spans)

    global_source = {
        "texte": source_txt,
        "langue": langue_val,
        "source_id": sid,
        "version": VERSION_ANNOTATION,
        "tokens_hors_predication": tokens_hors,
        "spans_predications": [[d, f] for d, f in sorted(spans)],
    }

    prepares = []
    for c, d, f in preds_entree:
        corps = c.corps
        role = normaliser_role(str(corps.get("role", "")), strict=True)
        forme = restitution.canoniser(str(corps.get("forme", "")))
        cible_brute = corps.get("cible")
        if isinstance(cible_brute, dict):
            cible_txt = cible_brute.get("forme", "")
        else:
            cible_txt = cible_brute
        cible = restitution.canoniser(str(cible_txt or ""))
        if not role or not forme or not cible:
            raise RSNInvalide(
                f"prédication inexploitable : role={role!r} forme={forme!r} "
                f"cible={cible!r}")
        ann_orig = c.annotation if isinstance(c.annotation, dict) else {}
        src_orig = ann_orig.get("source")
        if isinstance(src_orig, dict) and src_orig.get("version") == VERSION_ANNOTATION:
            origine = src_orig.get("origine")
        else:
            origine = src_orig if isinstance(src_orig, str) else None
        confiance = ann_orig.get("confiance", c.score)
        try:
            confiance = float(confiance)
        except (TypeError, ValueError):
            confiance = float(c.score) if c.score is not None else 0.5
        ann_source = copy.deepcopy(global_source)
        ann_source["debut"] = d
        ann_source["fin"] = f
        ann_source["origine"] = origine
        annotation = {"confiance": confiance, "source": ann_source}
        corps_neutre = {"type": "predication", "role": role,
                        "forme": forme, "cible": cible}
        prepares.append((corps_neutre, annotation, c, d, f))

    prepares.sort(key=lambda x: (
        x[0]["role"], x[0]["forme"], x[0]["cible"],
        x[3] if x[3] is not None else -1,
        x[4] if x[4] is not None else -1,
        x[1]["confiance"], str(x[1]["source"].get("origine"))))

    candidats = []
    for corps_neutre, annotation, origine_c, _, _ in prepares:
        candidats.append(rsn.Candidate(
            corps_neutre,
            annotation=copy.deepcopy(annotation),
            statut=origine_c.statut,
            provenance=copy.deepcopy(origine_c.provenance),
            cout=copy.deepcopy(origine_c.cout),
            score=origine_c.score,
        ))
    corps_liste = [c.corps for c in candidats]
    id_ = "n1.neutre:" + hashlib.sha256(
        rsn.canonicaliser(corps_liste)).hexdigest()[:16]
    statut = "refus" if not candidats else (
        etat.statut if etat.statut in rsn.STATUTS else "ouvert")
    etat_neutre = EtatNeutre(
        id_, candidats, parent=None, profondeur=0,
        budget={"noeuds": len(candidats), "max": 50},
        statut=statut, annotation_source=global_source)
    if inspecter_neutre(etat_neutre):  # pragma: no cover - garde-fou interne
        raise RSNInvalide("; ".join(inspecter_neutre(etat_neutre)[:6]))
    return etat_neutre


# --------------------------------------------------------------------------- lecture


def corps_neutres(etat: rsn.State) -> list[dict]:
    """Les corps neutres, dans l'ordre de l'état (liste de dicts)."""
    verifier_neutre(etat)
    return [c.corps for c in etat.candidats]


def predications_neutres(etat: rsn.State) -> list[dict]:
    """Les prédications neutres triées par (role, forme, cible)."""
    return sorted(corps_neutres(etat),
                  key=lambda b: (b["role"], b["forme"], b["cible"]))


def annotation_source(etat: rsn.State) -> dict:
    """L'annotation de source séparée (jamais un corps)."""
    ctx = _contexte_existant(etat)
    if ctx is not None:
        return ctx
    return {}


def empreinte_neutre(etat: rsn.State) -> str:
    """L'empreinte Merkle de l'état neutre (corps seuls, annotation exclue)."""
    verifier_neutre(etat)
    return etat.empreinte


# --------------------------------------------------------------------------- décodeur neutre


def decoder_neutre(etat: rsn.State) -> str:
    """Corps neutres → notation canonique `RSN-PREDICATIONS v1` (sans annotation).

    Seuls les corps neutres sont lus : aucune `annotation.source`, aucun `texte`.
    Un état neutre vide (0 prédication) rend `""`.
    """
    verifier_neutre(etat)
    preds = predications_neutres(etat)
    if not preds:
        return ""
    lignes = [HEADER_CANONIQUE]
    for b in preds:
        lignes.append(f"{b['role']}\t{b['forme']}\t{b['cible']}")
    return "\n".join(lignes) + "\n"


def lire_notation_canonique(surface: str) -> list[dict]:
    """Relit la notation canonique en corps neutres triés ; refuse le malformé."""
    if not isinstance(surface, str) or not surface:
        raise RSNInvalide("notation canonique vide")
    lignes = surface.splitlines()
    if not lignes or lignes[0] != HEADER_CANONIQUE:
        raise RSNInvalide("en-tête canonique absent")
    corps = []
    for i, ligne in enumerate(lignes[1:], 2):
        if not ligne:
            continue
        champs = ligne.split("\t")
        if len(champs) != 3 or any(not x.strip() for x in champs):
            raise RSNInvalide(f"ligne {i} mal formée")
        role = normaliser_role(champs[0], strict=True)
        forme = restitution.canoniser(champs[1])
        cible = restitution.canoniser(champs[2])
        if not role or not forme or not cible:
            raise RSNInvalide(f"ligne {i} vide après canonisation")
        corps.append({"type": "predication", "role": role,
                      "forme": forme, "cible": cible})
    if not corps:
        raise RSNInvalide("aucune prédication dans la notation canonique")
    return sorted(corps, key=lambda b: (b["role"], b["forme"], b["cible"]))


def decoder_surface_annote(etat: rsn.State) -> str:
    """Restaure la surface depuis l'annotation de source **N1** (pas le corps neutre).

    ATTENTION : ce n'est **pas** un décodeur sémantique. Il lit `annotation_source`
    (ou `candidate.annotation["source"]`), qui contient par construction la surface
    déplacée hors du corps. Si aucune source n'est disponible, il retombe sur la
    notation canonique des corps neutres (`decoder_neutre`).
    """
    verifier_neutre(etat)
    ctx = annotation_source(etat)
    texte = ctx.get("texte")
    if isinstance(texte, str):
        return texte
    return decoder_neutre(etat)


# --------------------------------------------------------------------------- mesure


def _valeurs_chaines(obj) -> list[str]:
    """Toutes les valeurs chaînes d'un corps JSON (jamais les clés)."""
    if isinstance(obj, str):
        return [obj]
    if isinstance(obj, dict):
        out = []
        for v in obj.values():
            out.extend(_valeurs_chaines(v))
        return out
    if isinstance(obj, (list, tuple)):
        out = []
        for v in obj:
            out.extend(_valeurs_chaines(v))
        return out
    return []


def _tokens_intersection(source_tokens: list[str], textes: list[str]) -> int:
    dispo = collections.Counter()
    for t in textes:
        dispo.update(n1._tokens_mots(t))
    cible = collections.Counter(source_tokens)
    return sum((cible & dispo).values())


def _tokens_formes_cibles(etat: rsn.State) -> list[str]:
    textes = []
    for c in etat.candidats:
        corps = c.corps
        if isinstance(corps, dict) and corps.get("type") == "predication":
            textes.append(str(corps.get("forme", "")))
            cible = corps.get("cible")
            if isinstance(cible, dict):
                textes.append(str(cible.get("forme", "")))
            else:
                textes.append(str(cible or ""))
    return textes


def analyser_fuite(etat: rsn.State, source: str) -> dict:
    """Mesure la surface présente dans les corps d'un état (brut ou neutre)."""
    source = source or ""
    tokens_source = n1._tokens_mots(source)
    candidats = etat.candidats
    corps = [c.corps for c in candidats if isinstance(c.corps, dict)]
    langue = sum(1 for b in corps if "langue" in b)
    spans = sum(1 for b in corps if any(k in b for k in SPAN_KEYS))
    faits = sum(1 for b in corps if b.get("type") == "fait")
    faits_surface = sum(
        1 for b in corps
        if b.get("type") == "fait"
        or b.get("niveau") in ("graphème", "grapheme", "mot", "pos", "document", "discours")
        or any(k in b for k in ("graphème", "grapheme", "pos", "mot")))
    metadata = sum(1 for b in corps if set(b) != NEUTRAL_KEYS_SET
                   or b.get("type") != "predication")
    texte_dans_corps = any(source and source in json.dumps(b, ensure_ascii=False)
                           for b in corps)
    reconst_faits = _reconstruire_faits(etat)
    tokens_corps = _tokens_intersection(
        tokens_source, [t for b in corps for t in _valeurs_chaines(b)])
    tokens_sem = _tokens_intersection(tokens_source, _tokens_formes_cibles(etat))
    formes = [str(b.get("forme", "")) for b in corps
              if b.get("type") == "predication"]
    reconst_formes = " ".join(sorted(formes))
    return {
        "candidats": len(candidats),
        "candidats_avec_langue": langue,
        "candidats_avec_span": spans,
        "candidats_faits": faits,
        "candidats_faits_surface": faits_surface,
        "candidats_metadonnees_surface": metadata,
        "phrases_texte_source_dans_un_corps": bool(texte_dans_corps),
        "reconstruction_faits": reconst_faits if reconst_faits is not None else "",
        "reconstruction_faits_exacte": reconst_faits == source,
        "reconstruction_formes_concatennees": reconst_formes,
        "reconstruction_formes_exacte": bool(source) and reconst_formes == source,
        "tokens_source": len(tokens_source),
        "tokens_source_dans_corps": tokens_corps,
        "tokens_source_dans_formes_cibles": tokens_sem,
    }


def _resume_fuite(mesures: list[dict]) -> dict:
    n = len(mesures)
    cand = sum(m["candidats"] for m in mesures)
    tokens_tot = sum(m["tokens_source"] for m in mesures)
    tokens_corps = sum(m["tokens_source_dans_corps"] for m in mesures)
    tokens_sem = sum(m["tokens_source_dans_formes_cibles"] for m in mesures)

    def taux(a, b):
        return round(a / b, 4) if b else 0.0

    return {
        "phrases": n,
        "candidats": cand,
        "candidats_avec_langue": sum(m["candidats_avec_langue"] for m in mesures),
        "taux_candidats_avec_langue": taux(
            sum(m["candidats_avec_langue"] for m in mesures), cand),
        "candidats_avec_span": sum(m["candidats_avec_span"] for m in mesures),
        "candidats_faits": sum(m["candidats_faits"] for m in mesures),
        "candidats_faits_surface": sum(m["candidats_faits_surface"] for m in mesures),
        "candidats_metadonnees_surface": sum(
            m["candidats_metadonnees_surface"] for m in mesures),
        "phrases_texte_source_dans_un_corps": sum(
            1 for m in mesures if m["phrases_texte_source_dans_un_corps"]),
        "taux_phrases_texte_source_dans_un_corps": taux(
            sum(1 for m in mesures if m["phrases_texte_source_dans_un_corps"]), n),
        "phrases_reconstruction_faits_exacte": sum(
            1 for m in mesures if m["reconstruction_faits_exacte"]),
        "taux_reconstruction_faits_exacte": taux(
            sum(1 for m in mesures if m["reconstruction_faits_exacte"]), n),
        "phrases_reconstruction_formes_exacte": sum(
            1 for m in mesures if m["reconstruction_formes_exacte"]),
        "tokens_source": tokens_tot,
        "tokens_source_dans_corps": tokens_corps,
        "taux_tokens_source_dans_corps": taux(tokens_corps, tokens_tot),
        "tokens_source_dans_formes_cibles": tokens_sem,
        "taux_tokens_source_dans_formes_cibles": taux(tokens_sem, tokens_tot),
    }


def _liste_preds(etat: rsn.State) -> list[dict]:
    out = []
    for c in etat.candidats:
        b = c.corps if isinstance(c.corps, dict) else {}
        if b.get("type") == "predication":
            if isinstance(b.get("cible"), dict):
                cible = restitution.canoniser(str(b["cible"].get("forme", "")))
            else:
                cible = restitution.canoniser(str(b.get("cible", "")))
            role_brut = b.get("role") if isinstance(b.get("role"), str) else ""
            out.append({
                "role": normaliser_role(role_brut, strict=False),
                "forme": restitution.canoniser(str(b.get("forme", ""))),
                "cible": cible,
            })
    return sorted(out, key=lambda x: (x["role"], x["forme"], x["cible"]))


def categoriser_echec(etat_brut: rsn.State, surface: str, source: str) -> dict:
    """Catégorie de perte d'un échec du miroir sémantique N1."""
    preds = [c.corps for c in etat_brut.candidats
             if isinstance(c.corps, dict) and c.corps.get("type") == "predication"]
    spans = sorted((int(p["debut"]), int(p["fin"])) for p in preds
                   if _est_entier(p.get("debut")) and _est_entier(p.get("fin")))
    overlap = any(spans[i][1] > spans[i + 1][0] for i in range(len(spans) - 1))
    formes = " ".join(restitution.canoniser(str(p.get("forme", ""))) for p in preds)
    cibles_absentes = []
    for p in preds:
        cible = p.get("cible")
        cible_txt = (cible.get("forme", "") if isinstance(cible, dict)
                     else str(cible or ""))
        cible_c = restitution.canoniser(str(cible_txt))
        if cible_c and cible_c not in formes:
            cibles_absentes.append(cible_c)
    manquants = collections.Counter(n1._tokens_mots(source)) - collections.Counter(
        n1._tokens_mots(surface))
    if not surface:
        categorie = "non_rendu_sans_predication" if not preds else "non_rendu"
    elif overlap:
        categorie = "chevauchement_spans"
    elif cibles_absentes:
        categorie = "cible_absente_formes"
    elif manquants:
        categorie = "jetons_hors_predication"
    else:
        categorie = "reanalyse_roles_cibles"
    return {
        "categorie": categorie,
        "chevauchement_spans": overlap,
        "cibles_absentes": sorted(set(cibles_absentes)),
        "tokens_manquants": sorted(manquants.elements()),
    }


def _json_etat_complet(etat: EtatNeutre) -> str:
    return json.dumps({
        "json": etat.json(),
        "annotation_source": etat.annotation_source,
        "annotations": [c.annotation for c in etat.candidats],
    }, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _sha(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def mesurer_bench() -> dict:
    """Le banc N1-surface-v2 : fuite avant/après, miroir, contrôles, déterminisme."""
    corpus, sources = n1._charger_corpus()
    langues = collections.Counter()
    fuites_brutes, fuites_neutres = [], []
    details_miroir = []
    failures = []
    categories = collections.Counter()
    categories_exemples = collections.defaultdict(list)
    tokens_absents = collections.Counter()
    tokens_sem_tot = 0
    tokens_src_tot = 0
    tokens_brut_tot = 0
    pred_total = 0
    pred_conservees = 0
    phrases_pred_conservees = 0
    phrases_annotation_texte = 0
    candidats_annotation_source = 0
    determinisme_ok = 0
    idempotence_ok = 0
    digest_run1, digest_run2 = [], []
    decoder_rendu = 0
    surface_naturelle_exacte = 0
    miroir_corps = 0
    miroir_brut = 0
    decoder_neutre_rendu = 0
    miroir_canonique_neutre = 0
    decoder_annote_exact = 0
    miroir_annote_etat = 0
    roles_perm_eligibles = 0
    roles_perm_projection_diff = 0
    roles_perm_miroir_semantique = 0
    roles_perm_miroir_annote = 0
    non_rendus = []
    details_fuite_exemple = None

    for item in corpus:
        texte = item["texte"]
        tokens_source = n1._tokens_mots(texte)
        tokens_src_tot += len(tokens_source)
        etat1 = n1.encoder(texte)
        etat2 = n1.encoder(texte)
        langue = next((str(c.corps.get("langue")) for c in etat1.candidats
                       if isinstance(c.corps, dict) and c.corps.get("langue")), "refus")
        langues[langue] += 1

        p1 = projeter_neutre(etat1, source_id=item["id"])
        p2 = projeter_neutre(etat2, source_id=item["id"])
        p1_bis = projeter_neutre(p1)
        if (p1.empreinte == p2.empreinte
                and _json_etat_complet(p1) == _json_etat_complet(p2)):
            determinisme_ok += 1
        if (_json_etat_complet(p1) == _json_etat_complet(p1_bis)
                and p1.empreinte == p1_bis.empreinte):
            idempotence_ok += 1
        digest_run1.append(_sha(_json_etat_complet(p1)))
        digest_run2.append(_sha(_json_etat_complet(p2)))

        # ---- fuite avant / après
        fb = analyser_fuite(etat1, texte)
        fn = analyser_fuite(p1, texte)
        fuites_brutes.append(fb)
        fuites_neutres.append(fn)
        tokens_brut_tot += fb["tokens_source_dans_corps"]
        tokens_sem_tot += fn["tokens_source_dans_formes_cibles"]
        absents = collections.Counter(tokens_source) - collections.Counter(
            n1._tokens_mots(" ".join(_tokens_formes_cibles(p1))))
        absents_formes = collections.Counter(tokens_source) - collections.Counter(
            n1._tokens_mots(" ".join(
                str(c.corps.get("forme", "")) for c in p1.candidats
                if isinstance(c.corps, dict))))
        tokens_absents.update(absents)
        if p1.annotation_source.get("texte") == texte:
            phrases_annotation_texte += 1
        candidats_annotation_source += sum(
            1 for c in p1.candidats
            if isinstance(c.annotation.get("source"), dict)
            and c.annotation["source"].get("version") == VERSION_ANNOTATION)

        # ---- conservation des prédications
        canon_raw = n1.corps_canonique(etat1)["predications"]
        preds_neutres = sorted(_liste_preds(p1),
                               key=lambda x: (x["role"], x["forme"], x["cible"]))
        pred_total += len(canon_raw)
        if canon_raw == preds_neutres:
            phrases_pred_conservees += 1
        pred_conservees += sum(
            (collections.Counter(
                tuple(sorted(p.items())) for p in canon_raw)
             & collections.Counter(
                 tuple(sorted(p.items())) for p in preds_neutres)).values())

        # ---- décodeur naturel N1 (inchangé) et miroir existant
        surface = n1.decoder(etat1)
        if surface:
            decoder_rendu += 1
            if surface == texte:
                surface_naturelle_exacte += 1
            relu = n1.encoder(surface)
            canon_relu = n1.corps_canonique(relu)
            ok_corps = canon_raw == canon_relu["predications"]
            ok_brut = etat1.empreinte == relu.empreinte
            if ok_corps:
                miroir_corps += 1
            if ok_brut:
                miroir_brut += 1
            details_miroir.append({
                "id": item["id"], "surface_canonique": surface,
                "corps_canonique_egal": ok_corps,
                "empreinte_brute_egale": ok_brut,
            })
            if not ok_corps:
                infos = categoriser_echec(etat1, surface, texte)
                failures.append({
                    "id": item["id"], "texte": texte, "surface_canonique": surface,
                    "categorie": infos["categorie"],
                    "cibles_absentes": infos["cibles_absentes"],
                    "tokens_manquants": infos["tokens_manquants"],
                })
                categories[infos["categorie"]] += 1
                if len(categories_exemples[infos["categorie"]]) < 5:
                    categories_exemples[infos["categorie"]].append({
                        "id": item["id"], "texte": texte,
                        "surface_canonique": surface,
                        "cibles_absentes": infos["cibles_absentes"],
                    })
        else:
            non_rendus.append({"id": item["id"], "texte": texte})
            infos = categoriser_echec(etat1, surface, texte)
            failures.append({
                "id": item["id"], "texte": texte, "surface_canonique": "",
                "categorie": infos["categorie"],
                "cibles_absentes": infos["cibles_absentes"],
                "tokens_manquants": infos["tokens_manquants"],
            })
            categories[infos["categorie"]] += 1
            if len(categories_exemples[infos["categorie"]]) < 5:
                categories_exemples[infos["categorie"]].append({
                    "id": item["id"], "texte": texte, "surface_canonique": "",
                    "cibles_absentes": infos["cibles_absentes"],
                })

        # ---- décodeur neutre (corps seuls)
        notation = decoder_neutre(p1)
        if notation:
            decoder_neutre_rendu += 1
            lus = lire_notation_canonique(notation)
            corps_tries = sorted(
                corps_neutres(p1),
                key=lambda b: (b["role"], b["forme"], b["cible"]))
            if lus == corps_tries:
                miroir_canonique_neutre += 1

        # ---- décodeur assisté par l'annotation de source (N1 seul)
        restaure = decoder_surface_annote(p1)
        if restaure == texte:
            decoder_annote_exact += 1
        if restaure:
            p_relu = projeter_neutre(n1.encoder(restaure), source_id=item["id"])
            if p_relu.empreinte == p1.empreinte and _liste_preds(p_relu) == preds_neutres:
                miroir_annote_etat += 1
        if details_fuite_exemple is None and item["id"] == "p002":
            details_fuite_exemple = {
                "id": item["id"], "texte": texte,
                "corps_neutres": corps_neutres(p1),
                "annotation_source_extrait": {
                    "langue": p1.annotation_source.get("langue"),
                    "tokens_hors_predication": p1.annotation_source.get(
                        "tokens_hors_predication"),
                },
                "tokens_absents_du_corps_neutre": sorted(absents.elements()),
                "tokens_absents_des_formes": sorted(absents_formes.elements()),
                "note": ("p002 : « vu » reste dans le corps neutre comme cible de "
                         "prédication mais n'est pas une forme ; le décodeur naturel "
                         "n'émet que les formes et perd donc « vu »."),
            }

        # ---- contrôle négatif : rôles permutés
        if canon_raw:
            roles_perm_eligibles += 1
            perm = n1.permuter_roles_rsn(etat1)
            p_perm = projeter_neutre(perm, source_id=item["id"])
            if _liste_preds(p_perm) != preds_neutres:
                roles_perm_projection_diff += 1
            surf_perm = n1.decoder(perm)
            if surf_perm:
                relu_perm = n1.encoder(surf_perm)
                if n1.corps_canonique(perm) == n1.corps_canonique(relu_perm):
                    roles_perm_miroir_semantique += 1
            restaure_perm = decoder_surface_annote(p_perm)
            if restaure_perm:
                p_relu_perm = projeter_neutre(
                    n1.encoder(restaure_perm), source_id=item["id"])
                if (p_relu_perm.empreinte == p_perm.empreinte
                        and _liste_preds(p_relu_perm) == _liste_preds(p_perm)):
                    roles_perm_miroir_annote += 1

    # ---- contrôles : textes vides, RSN corrompue, nettoyage
    vides = []
    for texte in ("", "   ", "...", "\n\t"):
        etat = n1.encoder(texte)
        p = projeter_neutre(etat)
        notation = decoder_neutre(p)
        vides.append({
            "texte": texte, "candidats_bruts": len(etat.candidats),
            "candidats_neutres": len(p.candidats), "statut": p.statut,
            "refuse": len(p.candidats) == 0 and p.statut == "refus",
            "decodeur_neutre": notation,
            "decodeur_annote": decoder_surface_annote(p),
            "anomalies_neutres": inspecter_neutre(p),
        })

    temoin = n1.encoder("Le chat dort sur le toit.")
    corruptions = []
    for nom, altere in n1._altérations(temoin):
        refuse = False
        erreur = ""
        try:
            projeter_neutre(altere)
        except n1.RSNInvalide as exc:
            refuse = True
            erreur = str(exc)[:160]
        corruptions.append({"cas": nom, "refuse": refuse, "erreur": erreur})

    sale = rsn.State("sale", [
        rsn.Candidate({"type": "fait", "niveau": "graphème", "classe": "lettres",
                       "forme": "Le", "debut": 0, "fin": 2, "langue": "fr"}),
        rsn.Candidate({"type": "fait", "niveau": "mot", "classe": "mot",
                       "forme": "Le", "debut": 0, "fin": 2, "langue": "fr",
                       "span": [0, 2], "offset": 0}),
        rsn.Candidate({"type": "predication", "role": "agent", "forme": "Le chat",
                       "debut": 0, "fin": 7, "cible": {"forme": "dort"},
                       "niveau": 1, "langue": "fr", "span": [0, 7]}),
        rsn.Candidate({"type": "predication", "role": "predicat", "forme": "dort",
                       "debut": 8, "fin": 12, "cible": {"forme": "chat"},
                       "niveau": 0, "langue": "fr", "offset": 8}),
    ], statut="ouvert")
    p_sale = projeter_neutre(sale, texte="Le chat dort.", source_id="sale")
    corps_sale = [c.corps for c in p_sale.candidats]
    interdits_dans_corps = sum(
        1 for b in corps_sale if any(
            cle in b for cle in (*SPAN_KEYS, "langue", "niveau", "graphème",
                                 "grapheme", "mot", "pos")) or set(b) != NEUTRAL_KEYS_SET)
    nettoyage = {
        "candidats_avant": len(sale.candidats),
        "candidats_apres": len(p_sale.candidats),
        "faits_surface_avant": sum(
            1 for c in sale.candidats if c.corps.get("type") == "fait"),
        "faits_surface_apres": sum(
            1 for c in p_sale.candidats if c.corps.get("type") == "fait"),
        "champs_surface_avant": sum(
            1 for c in sale.candidats
            if any(k in c.corps for k in (*SPAN_KEYS, "langue", "niveau"))),
        "corps_avec_champs_interdits_apres": interdits_dans_corps,
        "anomalies_neutres": inspecter_neutre(p_sale),
        "source_deplacee_annotation": p_sale.annotation_source.get("texte"),
        "note": ("les faits graphème/mot/span/langue sont retirés des corps ; la "
                 "source (ici fournie) est dans annotation_source, pas dans un corps"),
    }

    n = len(corpus)
    resume_brut = _resume_fuite(fuites_brutes)
    resume_neutre = _resume_fuite(fuites_neutres)
    categories_json = {k: categories.get(k, 0) for k in (
        "non_rendu_sans_predication", "non_rendu", "chevauchement_spans",
        "cible_absente_formes", "jetons_hors_predication", "reanalyse_roles_cibles")}
    report = {
        "schema": SCHEMA_BENCH,
        "version": VERSION,
        "ligne": "N1-surface",
        "definition": (
            "projection neutre N1 : corps = predications {type,role,forme,cible} "
            "normalisees (role du vocabulaire ferme, chaines canonisees), sans langue, "
            "span, fait de surface ni metadonnee ; source deplacee dans "
            "candidate.annotation['source'] et EtatNeutre.annotation_source ; "
            "mesure avant/apres sur les 64 phrases du banc n1_surface."),
        "corpus": {"n": n, "sources": sources, "langues": dict(sorted(langues.items()))},
        "determinisme": {
            "phrases": n,
            "projection_deux_executions_identiques": determinisme_ok,
            "taux": round(determinisme_ok / n, 4) if n else 0.0,
            "idempotence": idempotence_ok,
            "taux_idempotence": round(idempotence_ok / n, 4) if n else 0.0,
            "digest_run1": _sha("".join(digest_run1)),
            "digest_run2": _sha("".join(digest_run2)),
        },
        "predications": {
            "total_brut": pred_total,
            "conservees": pred_conservees,
            "taux_conservees": round(pred_conservees / pred_total, 4)
            if pred_total else 0.0,
            "phrases_conservees": phrases_pred_conservees,
            "phrases_total": n,
            "note": ("conservation des occurences de predications normalisees ; "
                     "1 doublon de corps dans h031 est conserve (171 occurrences, "
                     "170 corps distincts)"),
        },
        "avant_apres": {
            "brut": resume_brut,
            "neutre": resume_neutre,
            "annotation_source": {
                "phrases_avec_texte_source": phrases_annotation_texte,
                "phrases_total": n,
                "candidats_avec_annotation_source": candidats_annotation_source,
                "note": ("la surface est conservee dans l'annotation separee "
                         "(annotation_source et candidate.annotation['source']) ; "
                         "elle est hors des corps et hors de l'empreinte RSN"),
            },
            "tokens": {
                "source_total": tokens_src_tot,
                "brut_dans_corps": tokens_brut_tot,
                "brut_taux": round(tokens_brut_tot / tokens_src_tot, 4)
                if tokens_src_tot else 0.0,
                "neutre_dans_formes_cibles": tokens_sem_tot,
                "neutre_taux": round(tokens_sem_tot / tokens_src_tot, 4)
                if tokens_src_tot else 0.0,
                "absents": sum(tokens_absents.values()),
                "top_absents": tokens_absents.most_common(15),
                "explication": (
                    "les tokens restants dans le corps neutre sont les formes "
                    "lexicales des sujets/complements/verbes attaches (le contenu "
                    "semantique des predications, pas des metadonnees de surface) ; "
                    "les tokens absents sont les verbes non attaches, copules et "
                    "fragments hors predication. 0,9000 est un recouvrement "
                    "lexical, pas une reconstruction : il ne peut pas tomber a 0 "
                    "sans lemmatisation/identifiants opaques."),
            },
        },
        "preuve_exemple": details_fuite_exemple,
        "miroir_decodeur": {
            "decodeur_naturel": {
                "phrases_rendues": decoder_rendu,
                "taux_rendues": round(decoder_rendu / n, 4) if n else 0.0,
                "surface_egale_source": surface_naturelle_exacte,
                "non_rendues": non_rendus,
            },
            "miroir_semantique_naturel": {
                "egalite_corps_canonique": miroir_corps,
                "taux_corps_canonique": round(miroir_corps / n, 4) if n else 0.0,
                "egalite_empreinte_brute": miroir_brut,
                "taux_empreinte_brute": round(miroir_brut / n, 4) if n else 0.0,
                "note": "mesures du banc n1_surface.py conservees (avant projection)",
            },
            "decodeur_neutre": {
                "phrases_rendues": decoder_neutre_rendu,
                "taux_rendues": round(decoder_neutre_rendu / n, 4) if n else 0.0,
                "miroir_canonique_neutre": miroir_canonique_neutre,
                "taux_miroir_canonique": round(miroir_canonique_neutre / n, 4)
                if n else 0.0,
                "note": ("notation canonique des seuls corps neutres : "
                         "61/61 etats non vides font un aller-retour exact ; "
                         "3/64 sans predication rendent vide"),
            },
            "amelioration_annotation_surface": {
                "restitution_exacte_source": decoder_annote_exact,
                "taux_restitution_exacte": round(decoder_annote_exact / n, 4)
                if n else 0.0,
                "miroir_etat_neutre_apres_restitution": miroir_annote_etat,
                "taux_miroir_etat": round(miroir_annote_etat / n, 4)
                if n else 0.0,
                "fuite_corps_neutre": {
                    "langue": resume_neutre["candidats_avec_langue"],
                    "span": resume_neutre["candidats_avec_span"],
                    "faits_surface": resume_neutre["candidats_faits_surface"],
                    "texte_source_dans_corps": resume_neutre[
                        "phrases_texte_source_dans_un_corps"],
                },
                "note": (
                    "la restitution 64/64 vient de l'annotation de source N1 "
                    "(surface deplacee hors du corps), pas d'une reconstruction "
                    "semantique : le corps neutre reste sans langue/span/grapheme. "
                    "Le miroir semantique naturel du corps seul reste 28/64 ; "
                    "cette amelioration est une restauration de surface, a ne pas "
                    "compter comme fidelite semantique."),
            },
            "echecs_categories": categories_json,
            "echecs_total": len(failures),
            "echecs_exemples": {
                k: categories_exemples.get(k, []) for k in categories_json},
            "echecs_detail": failures,
        },
        "controles_negatifs": {
            "texte_vide": {
                "cas": vides,
                "refuses": sum(1 for v in vides if v["refuse"]),
                "total": len(vides),
            },
            "rsn_corrompue": {
                "cas": corruptions,
                "refusees": sum(1 for c in corruptions if c["refuse"]),
                "total": len(corruptions),
            },
            "roles_permutes": {
                "eligibles": roles_perm_eligibles,
                "projection_differente": roles_perm_projection_diff,
                "taux_projection_differente": round(
                    roles_perm_projection_diff / roles_perm_eligibles, 4)
                if roles_perm_eligibles else 0.0,
                "miroir_semantique_egalites": roles_perm_miroir_semantique,
                "taux_miroir_semantique": round(
                    roles_perm_miroir_semantique / roles_perm_eligibles, 4)
                if roles_perm_eligibles else 0.0,
                "miroir_annote_egalites": roles_perm_miroir_annote,
                "taux_miroir_annote": round(
                    roles_perm_miroir_annote / roles_perm_eligibles, 4)
                if roles_perm_eligibles else 0.0,
                "note": ("les rôles permutés changent les corps neutres ; le miroir "
                         "sémantique tombe à 0 et le miroir assisté par annotation "
                         "échoue aussi sur l'égalité d'état RSN (il restitue la "
                         "surface source, pas les rôles permutés)"),
            },
            "nettoyage_corps_surface": nettoyage,
        },
        "verdict": {
            "fuite_langue_corps": {
                "avant": resume_brut["taux_candidats_avec_langue"],
                "apres": resume_neutre["taux_candidats_avec_langue"],
            },
            "fuite_spans_corps": {
                "avant": resume_brut["candidats_avec_span"],
                "apres": resume_neutre["candidats_avec_span"],
            },
            "fuite_faits_surface": {
                "avant": resume_brut["candidats_faits_surface"],
                "apres": resume_neutre["candidats_faits_surface"],
            },
            "texte_source_reconstruit_corps": {
                "avant": resume_brut["phrases_reconstruction_faits_exacte"],
                "apres": resume_neutre["phrases_reconstruction_faits_exacte"],
            },
            "tokens_source_corps": {
                "avant_taux": resume_brut["taux_tokens_source_dans_corps"],
                "apres_taux": resume_neutre[
                    "taux_tokens_source_dans_formes_cibles"],
            },
            "miroir_semantique_naturel": {
                "avant": miroir_corps, "apres": miroir_corps, "total": n,
            },
            "miroir_assiste_annotation": {
                "avant": 0, "apres": miroir_annote_etat, "total": n,
                "note": "restauration de surface par annotation N1, pas semantique",
            },
        },
        "limites": [
            "la projection neutre conserve les formes lexicales des predications "
            "(role/forme/cible) : 0,9000 des tokens source restent presents comme "
            "contenu semantique, pas comme metadonnees ; pas de lemmatisation.",
            "l'annotation de source porte encore la surface par construction "
            "(texte, spans, tokens hors predication) ; elle est hors corps et hors "
            "empreinte mais accessible a N1/debug.",
            "le miroir naturel du decodeur N1 n'est pas ameliore par le corps "
            "neutre : 28/64 inchange ; la hausse a 64/64 via l'annotation est une "
            "restitution de surface, pas une reconstruction semantique.",
            "3 phrases sans predication (Une belle maison., La ferme., Don't forget "
            "to bring your passport.) donnent un etat neutre vide (statut refus) ; "
            "leur source n'existe que dans le contexte d'annotation.",
            "la source reconstruite dans la projection vient des faits graphème de "
            "la RSN v1 ; sans ces faits ni texte fourni, annotation.source.texte "
            "reste null.",
        ],
        "ce_qui_pourrait_le_rendre_faux": [
            "le corpus de 64 phrases est un gold d'analyseur (59 fr + 5 en), pas un "
            "echantillon representatif ; les taux 0,9000/28/64 dependent de ce banc.",
            "la mesure de tokens est un recouvrement lexical (Counter) sensible a "
            "la tokenisation regex [^\\W_]+ et a la canonisation (apostrophes, casse).",
            "les 3 phrases sans predication sont classees 'refus' par projection : "
            "si on exige un etat neutre non vide pour toute phrase, la projection "
            "ne peut pas porter ces phrases sans synthetiser une predication.",
            "la compatibilite N2RSN est verifiee sur le schema des corps "
            "{type,role,forme,cible} et l'admission par N2RSN ; les roles sont "
            "normalises dans le vocabulaire ferme de tools/roles_vocabulaire.py "
            "(ex. patient->objet), ce qui peut differer du gold historique N1Surface.",
            "le decodeur assiste par annotation est trivialement exact quand la "
            "source est dans l'annotation : un corpus sans erreur d'encodage ne "
            "prouve pas la fidelite semantique.",
        ],
        "fichiers": {
            "module": "tools/n1_surface_neutre.py",
            "test": "tools/tests/test_n1_surface_neutre.py",
            "banc_existant": "tools/n1_surface.py",
            "resultats": "work/n1-surface-v2/resultats.json",
            "rapport_json": "reports/n1-surface-v2.json",
            "rapport_md": "reports/rapport-n1-surface-v2.md",
        },
        "commandes": [
            "python3 tools/n1_surface_neutre.py --bench",
            "python3 tools/tests/test_n1_surface_neutre.py",
            "python3 tools/tests/test_n1_surface.py",
        ],
    }
    return report


# --------------------------------------------------------------------------- affichage


def formater_bench(rapport: dict, chemin: str = "") -> str:
    av = rapport["avant_apres"]
    brut, neutre = av["brut"], av["neutre"]
    mir = rapport["miroir_decodeur"]
    neg = rapport["controles_negatifs"]
    det = rapport["determinisme"]
    lignes = [
        "N1 surface v2 — projection neutre, fuite avant/après, miroir (64 phrases)",
        f"corpus : {rapport['corpus']['n']} phrases · {rapport['corpus']['langues']}",
        "",
        "(a) déterminisme / idempotence",
        f"    projection 2 exécutions identiques : "
        f"{det['projection_deux_executions_identiques']}/{det['phrases']} "
        f"({det['taux']:.4f}) · digest {det['digest_run1'][:16]} = "
        f"{det['digest_run2'][:16]}",
        f"    idempotence : {det['idempotence']}/{det['phrases']} "
        f"({det['taux_idempotence']:.4f})",
        "",
        "(b) fuite avant / après projection neutre",
        f"    langue dans les corps : {brut['candidats_avec_langue']}/"
        f"{brut['candidats']} ({brut['taux_candidats_avec_langue']:.4f}) → "
        f"{neutre['candidats_avec_langue']}/{neutre['candidats']} "
        f"({neutre['taux_candidats_avec_langue']:.4f})",
        f"    spans/offsets dans les corps : {brut['candidats_avec_span']} → "
        f"{neutre['candidats_avec_span']}",
        f"    faits de surface dans les corps : {brut['candidats_faits_surface']} → "
        f"{neutre['candidats_faits_surface']}",
        f"    texte source dans un corps : "
        f"{brut['phrases_texte_source_dans_un_corps']}/{brut['phrases']} → "
        f"{neutre['phrases_texte_source_dans_un_corps']}/{neutre['phrases']}",
        f"    reconstruction exacte par faits : "
        f"{brut['phrases_reconstruction_faits_exacte']}/{brut['phrases']} → "
        f"{neutre['phrases_reconstruction_faits_exacte']}/{neutre['phrases']}",
        f"    tokens source dans les corps : "
        f"{brut['tokens_source_dans_corps']}/{brut['tokens_source']} "
        f"({brut['taux_tokens_source_dans_corps']:.4f}) → "
        f"{neutre['tokens_source_dans_formes_cibles']}/{neutre['tokens_source']} "
        f"formes/cibles ({neutre['taux_tokens_source_dans_formes_cibles']:.4f})",
        f"    annotation source séparée : "
        f"{av['annotation_source']['phrases_avec_texte_source']}/"
        f"{av['annotation_source']['phrases_total']} phrases",
        "",
        "(c) prédications conservées",
        f"    {rapport['predications']['conservees']}/"
        f"{rapport['predications']['total_brut']} occurrences "
        f"({rapport['predications']['taux_conservees']:.4f}) · "
        f"{rapport['predications']['phrases_conservees']}/"
        f"{rapport['predications']['phrases_total']} phrases",
        "",
        "(d) décodeur / miroir",
        f"    décodeur naturel : {mir['decodeur_naturel']['phrases_rendues']}/"
        f"{rapport['corpus']['n']} rendues "
        f"({mir['decodeur_naturel']['taux_rendues']:.4f})",
        f"    miroir sémantique naturel : "
        f"{mir['miroir_semantique_naturel']['egalite_corps_canonique']}/"
        f"{rapport['corpus']['n']} ({mir['miroir_semantique_naturel']['taux_corps_canonique']:.4f}) "
        f"· empreinte brute "
        f"{mir['miroir_semantique_naturel']['egalite_empreinte_brute']}/"
        f"{rapport['corpus']['n']}",
        f"    décodeur neutre (corps seuls) : "
        f"{mir['decodeur_neutre']['phrases_rendues']}/"
        f"{rapport['corpus']['n']} · miroir canonique "
        f"{mir['decodeur_neutre']['miroir_canonique_neutre']}/"
        f"{rapport['corpus']['n']}",
        f"    miroir assisté annotation source : "
        f"{mir['amelioration_annotation_surface']['miroir_etat_neutre_apres_restitution']}/"
        f"{rapport['corpus']['n']} "
        f"(restitution exacte source "
        f"{mir['amelioration_annotation_surface']['restitution_exacte_source']}/"
        f"{rapport['corpus']['n']}, annotation N1 seule — pas sémantique)",
        f"    échecs naturels : {mir['echecs_total']} "
        f"{mir['echecs_categories']}",
        "",
        "(e) contrôles négatifs",
        f"    texte vide refusé : {neg['texte_vide']['refuses']}/"
        f"{neg['texte_vide']['total']}",
        f"    RSN corrompue refusée : {neg['rsn_corrompue']['refusees']}/"
        f"{neg['rsn_corrompue']['total']}",
        f"    rôles permutés : projection différente "
        f"{neg['roles_permutes']['projection_differente']}/"
        f"{neg['roles_permutes']['eligibles']} · miroir sémantique "
        f"{neg['roles_permutes']['miroir_semantique_egalites']}/"
        f"{neg['roles_permutes']['eligibles']} · miroir annoté "
        f"{neg['roles_permutes']['miroir_annote_egalites']}/"
        f"{neg['roles_permutes']['eligibles']}",
        f"    nettoyage corps surface : {neg['nettoyage_corps_surface']['faits_surface_avant']} "
        f"faits → {neg['nettoyage_corps_surface']['faits_surface_apres']}, "
        f"champs interdits après = "
        f"{neg['nettoyage_corps_surface']['corps_avec_champs_interdits_apres']}",
        "",
        "limites : le corps neutre conserve les formes lexicales des prédications "
        "(0,9000 des tokens = contenu, pas métadonnées) ; le miroir 64/64 assisté "
        "vient de l'annotation de source N1, le miroir sémantique reste 28/64.",
    ]
    if chemin:
        lignes.append(f"résultats JSON : {chemin}")
    return "\n".join(lignes)


# --------------------------------------------------------------------------- CLI


def main() -> int:
    ap = argparse.ArgumentParser(
        description="N1 surface v2 : projection neutre et mesure de la fuite.")
    ap.add_argument("--bench", action="store_true", help="mesurer le banc v2")
    ap.add_argument("--texte", default=None, help="projeter et inspecter un texte")
    ap.add_argument("--sortie", default=str(RESULTATS_DEFAUT))
    ap.add_argument("--rapport-json", default=str(RAPPORT_DEFAUT))
    ap.add_argument("--sans-rapport", action="store_true",
                    help="ne pas écrire reports/n1-surface-v2.json")
    a = ap.parse_args()
    if a.bench:
        rapport = mesurer_bench()
        chemin = pathlib.Path(a.sortie)
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text(
            json.dumps(rapport, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if not a.sans_rapport:
            chemin_rapport = pathlib.Path(a.rapport_json)
            chemin_rapport.parent.mkdir(parents=True, exist_ok=True)
            chemin_rapport.write_text(
                json.dumps(rapport, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8")
        print(formater_bench(rapport, str(chemin)))
        return 0
    if a.texte is not None:
        etat = n1.encoder(a.texte)
        p = projeter_neutre(etat)
        print(f"neutre {p.id} · statut {p.statut} · {len(p.candidats)} prédications · "
              f"empreinte {p.empreinte[:16]}")
        print("corps neutres :", json.dumps(corps_neutres(p), ensure_ascii=False))
        print("annotation_source :",
              json.dumps(annotation_source(p), ensure_ascii=False))
        print("décodeur neutre :", repr(decoder_neutre(p)))
        print("décodeur annoté N1 :", repr(decoder_surface_annote(p)))
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
