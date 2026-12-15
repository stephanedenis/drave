#!/usr/bin/env python3
"""n1_surface.py — le niveau N1 « surface » du modèle natif : surface → RSN et RSN → surface.

Ce module est **déterministe, stdlib seulement, sans réseau ni LLM**. Il matérialise le
contrat N1 de `docs/theorie/modele-natif.md` § 2 :

  - `encoder(texte, langue=None)` : la surface → la RSN. Il appelle le bloc de langue natif
    `Heuristique().analyser`, prépare les rôles de GP avec la v3
    (`restitution_v3.preparer_annotation`, déterministe, local), puis produit un `State`
    de `tools/rsn.py` par `depuis_annotation`. Un texte vide (ou refusé par le bloc) rend
    un état `refus` à **zéro candidat**, pas une RSN inventée.

  - `decoder(rsn)` : la RSN → une **surface canonique**. Il ne lit **jamais**
    `Annotation.texte` : il ne reçoit qu'un `State` (candidats `predication`). Il prend les
    prédications (rôle, forme, span), résout les chevauchements par « le plus large au
    même début », garde les formes non chevauchantes dans l'ordre de la surface, joint par
    une espace et ajoute un point final si absent.

    Ce que le décodeur **peut** reconstruire : l'ordre des segments prédiqués et leurs
    formes, donc une phrase canonique lisible quand les prédications couvrent la phrase.
    Ce qu'il **ne peut pas** reconstruire : les jetons hors prédication (déterminants,
    prépositions isolées, verbes sans attachement, ponctuation interne), les ambiguïtés
    et les faits de surface (`graphème`, `mot`, `pos`, `phrase`). La RSN v1 est un
    **quotient avec spans/forms** : elle stocke aussi des faits de surface ; le décodeur
    sémantique ne les utilise pas. Une reconstruction exacte de la source par les faits
    `graphème` est possible (`reconstruire_par_faits`) mais c'est une **fuite de surface**
    du format v1, pas une reconstruction sémantique — elle est mesurée à part.

  - `corps_canonique(rsn)` / `empreinte_canonique(rsn)` : la projection sémantique
    comparée par le miroir et l'invariance : prédications normalisées (rôle dans le
    vocabulaire fermé, forme et cible canonisées), **sans** `langue` ni spans. C'est un
    corps de travail, pas la RSN complète : il reste porté par des formes de surface.

  - `normaliser_rsn(rsn)` : retire `langue` des corps (le `tools/rsn.py` actuel la met
    dans les faits et les prédications) sans modifier `tools/rsn.py` ni casser ses tests.

  - `python3 tools/n1_surface.py --bench` : mesure (a) déterminisme, (b) phrases rendues,
    (c) miroir RSN → surface → RSN, (d) invariance sur paraphrases documentées,
    (e) contrôles négatifs (vide, RSN corrompue, rôles permutés), (f) non-fuite
    (langue, texte source, tokens dans le corps canonique). Écrit
    `work/n1_surface/resultats.json` et imprime un tableau lisible.

Limites mesurées et assumées (chiffres dans `work/n1_surface/resultats.json`) :
  - le miroir **exact** du texte échoue : le décodeur sémantique est lossy et la RSN v1
    contient des faits de surface (spans, formes, langue) qu'une surface canonique réduite
    ne régénère pas ;
  - le corps brut de la RSN contient `langue` et des formes de surface (fuite du format) ;
  - la normalisation `sans_langue` enlève la langue mais pas les formes/spans ;
  - le vocabulaire de rôles reste surface (pas de lemmatisation) : les paraphrases
    lexicales ne convergent pas.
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

import tools.bloc_linguistique as bl  # noqa: E402
import tools.restitution as restitution  # noqa: E402
import tools.restitution_v3 as v3  # noqa: E402
import tools.rsn as rsn  # noqa: E402
from tools.roles_vocabulaire import RoleHorsVocabulaire, normaliser_role  # noqa: E402

SCHEMA_BENCH = "drave.n1.surface.bench"
VERSION = 1
RESULTATS_DEFAUT = RACINE / "work" / "n1_surface" / "resultats.json"
GOLD_V2 = RACINE / "tools" / "tests" / "linguistique" / "gold_restitution_v2.json"
GOLD_S = RACINE / "tools" / "structures" / "donnees" / "gold-analyseur.json"

# Le vocabulaire fermé des rôles, dans l'ordre utilisé par la permutation négative.
VOCAB_ROLES = ("predicat", "agent", "objet", "lieu", "temps", "qualite",
               "possesseur", "destinataire")
# Permutation cyclique sans point fixe des rôles (contrôle négatif).
PERMUTATION_ROLES = {r: VOCAB_ROLES[(i + 1) % len(VOCAB_ROLES)]
                     for i, r in enumerate(VOCAB_ROLES)}

# Paraphrases construites à la main pour la mesure d'invariance (d) : elles ne sont pas
# un gold linguistique, seulement des paires de surfaces du même sens.
PARAPHRASES = (
    {"nom": "fr_chat_lieu", "surfaces": [
        "Le chat dort sur le toit.", "Sur le toit, le chat dort."]},
    {"nom": "fr_ponctuation_casse", "surfaces": [
        "Le chat dort.", "le chat dort", "Le chat dort !"]},
    {"nom": "fr_espaces", "surfaces": [
        "Le chat dort sur le toit.", "Le chat  dort  sur le toit ."]},
    {"nom": "fr_paraphrase_lexicale", "surfaces": [
        "Le chat dort sur le toit.", "Le chat se repose sur le toit."]},
    {"nom": "fr_actif_passif", "surfaces": [
        "La femme a vu l'homme dans le parc.",
        "L'homme a été vu par la femme dans le parc."]},
    {"nom": "fr_ordre_arguments", "surfaces": [
        "Il a parlé à Marie de son projet.",
        "Il a parlé de son projet à Marie."]},
    {"nom": "fr_preposition_temps", "surfaces": [
        "Le train part à 14 h.", "Le train part vers 14 h."]},
    {"nom": "fr_politesse", "surfaces": [
        "Ferme la porte.", "Ferme la porte, s'il te plaît."]},
    {"nom": "en_aspect_lexical", "surfaces": [
        "The cat sleeps on the roof.", "The cat is sleeping on the roof."]},
    {"nom": "en_politesse", "surfaces": [
        "Where is the nearest train station, please?",
        "Where is the nearest train station?"]},
    {"nom": "en_ponctuation_casse", "surfaces": [
        "The cat sleeps on the roof.", "the cat sleeps on the roof"]},
)


class RSNInvalide(ValueError):
    """Une RSN qui viole le contrat typé (corps, rôle, spans) est refusée."""


# --------------------------------------------------------------------------- encodeur


def encoder(texte: str, langue: str | None = None) -> rsn.State:
    """Surface → RSN : `Heuristique` natif, rôles GP v3, puis `rsn.depuis_annotation`.

    Déterministe, stdlib seulement. Un texte vide, un non-texte ou un texte sans lettre
    ni chiffre est refusé par le bloc : on rend un `State` sans candidat, `statut="refus"`.
    """
    h = bl.Heuristique()
    annotation = h.analyser(texte, langue)
    if annotation.refus:
        return rsn.State("refus", [], parent=None, profondeur=0,
                         budget={"noeuds": 0, "max": 50}, statut="refus")
    v3.preparer_annotation(annotation, texte)
    return rsn.depuis_annotation(annotation, source=getattr(annotation, "source", "heuristique"))


# --------------------------------------------------------------------------- validation


def inspecter_rsn(etat) -> list[str]:
    """Les anomalies de contrat d'une RSN (liste vide = valide). Ne lève jamais."""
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
        if c.statut not in rsn.STATUTS:
            anomalies.append(f"{prefixe}: statut inconnu {c.statut!r}")
        type_ = corps.get("type")
        if type_ not in ("fait", "predication"):
            anomalies.append(f"{prefixe}: type de corps inconnu {type_!r}")
            continue
        for cle in ("debut", "fin"):
            valeur = corps.get(cle)
            if not isinstance(valeur, int) or isinstance(valeur, bool):
                anomalies.append(f"{prefixe}: {cle} doit être un entier")
        if (isinstance(corps.get("debut"), int) and isinstance(corps.get("fin"), int)
                and not isinstance(corps.get("debut"), bool)
                and not isinstance(corps.get("fin"), bool)
                and corps["debut"] > corps["fin"]):
            anomalies.append(f"{prefixe}: debut > fin")
        if "langue" in corps and not isinstance(corps["langue"], str):
            anomalies.append(f"{prefixe}: langue doit être une chaîne")
        if type_ == "fait":
            for cle in ("niveau", "classe", "forme"):
                if not isinstance(corps.get(cle), str):
                    anomalies.append(f"{prefixe}: fait sans {cle} chaîne")
        elif type_ == "predication":
            role = corps.get("role")
            if not isinstance(role, str):
                anomalies.append(f"{prefixe}: predication sans role chaîne")
            else:
                try:
                    normaliser_role(role, strict=True)
                except RoleHorsVocabulaire:
                    anomalies.append(f"{prefixe}: rôle hors vocabulaire {role!r}")
            if not isinstance(corps.get("forme"), str):
                anomalies.append(f"{prefixe}: predication sans forme chaîne")
            cible = corps.get("cible")
            if not isinstance(cible, dict) or not isinstance(cible.get("forme"), str):
                anomalies.append(f"{prefixe}: predication sans cible.forme chaîne")
            if "niveau" in corps and (not isinstance(corps["niveau"], int)
                                      or isinstance(corps["niveau"], bool)):
                anomalies.append(f"{prefixe}: niveau doit être un entier")
    return anomalies


def verifier_rsn(etat) -> rsn.State:
    """Lève `RSNInvalide` si la RSN ne respecte pas le contrat typé."""
    anomalies = inspecter_rsn(etat)
    if anomalies:
        raise RSNInvalide("; ".join(anomalies[:6]))
    return etat


def normaliser_rsn(etat: rsn.State, retirer_langue: bool = True) -> rsn.State:
    """Copie la RSN en retirant `langue` des corps (sans toucher `tools/rsn.py`).

    La normalisation ne cache pas les autres fuites de surface : `forme`, `debut`, `fin`
    et les faits `graphème`/`mot`/`document` restent dans la RSN normalisée.
    """
    verifier_rsn(etat)
    candidats = []
    for c in etat.candidats:
        corps = copy.deepcopy(c.corps)
        if retirer_langue:
            corps.pop("langue", None)
        candidats.append(rsn.Candidate(
            corps, annotation=copy.deepcopy(c.annotation), statut=c.statut,
            provenance=dict(c.provenance), cout=dict(c.cout), score=c.score))
    return rsn.State(etat.id, candidats, parent=etat.parent, profondeur=etat.profondeur,
                     budget=dict(etat.budget), statut=etat.statut)


# --------------------------------------------------------------------------- corps canonique


def predications(etat: rsn.State) -> list[dict]:
    """Les corps `predication` de la RSN, dans l'ordre d'insertion."""
    verifier_rsn(etat)
    return [c.corps for c in etat.candidats if c.corps.get("type") == "predication"]


def corps_canonique(etat: rsn.State) -> dict:
    """La projection sémantique comparée : prédications normalisées, sans langue ni spans.

    Chaque prédication devient `{role, forme, cible}` avec le rôle du vocabulaire fermé et
    les chaînes canonisées (`restitution.canoniser` : jetons lettres/chiffres, casse
    repliée, espaces normalisés). La liste est **triée** pour être indépendante de l'ordre
    d'insertion. Le corps garde les formes lexicales de surface : ce n'est pas un lemme.
    """
    preds = []
    for corps in predications(etat):
        role = normaliser_role(str(corps.get("role", "")), strict=True)
        forme = restitution.canoniser(str(corps.get("forme", "")))
        cible = restitution.canoniser(str((corps.get("cible") or {}).get("forme", "")))
        preds.append({"role": role, "forme": forme, "cible": cible})
    preds.sort(key=lambda x: (x["role"], x["forme"], x["cible"]))
    return {"type": "n1.corps_canonique", "predications": preds}


def empreinte_canonique(etat: rsn.State) -> str:
    """L'empreinte sha256 du corps canonique (même fonction que `rsn.h`)."""
    return rsn.h(corps_canonique(etat))


def decision(etat: rsn.State) -> dict:
    """Une décision N1 grossière et déterministe : cadre principal (agent, prédicat, lieu)
    et ensemble des rôles présents, lus dans le corps canonique.

    C'est un proxy de « même décision » pour le banc d'invariance : deux surfaces du même
    sens ont la même décision même si le corps canonique diffère par une forme.
    """
    preds = corps_canonique(etat)["predications"]

    def premier(role: str) -> str:
        for p in preds:
            if p["role"] == role:
                return p["forme"]
        return ""

    return {"agent": premier("agent"), "predicat": premier("predicat"),
            "lieu": premier("lieu"), "roles": sorted({p["role"] for p in preds})}


# --------------------------------------------------------------------------- décodeur


def decoder(etat: rsn.State) -> str:
    """RSN → surface canonique, **sans lire le texte source**.

    Le `State` ne contient que des candidats ; on ne lit que les corps `predication`
    (forme, role, debut, fin). Algorithme :
      1. tri des prédications par (debut, -longueur, role) ;
      2. sélection gloutonne des spans non chevauchants (le plus large au même début) ;
      3. formes remises dans l'ordre des spans, blancs normalisés, jointes par une espace ;
      4. point final ajouté si la dernière forme n'a pas de ponctuation finale.

    Ce décodeur est **lossy** : il ne rend que les formes prédiquées (pas les mots hors
    prédication ni la ponctuation interne), ne conserve ni la langue ni les spans. Un état
    refusé (0 candidat) ou sans prédication rend `""`.
    """
    verifier_rsn(etat)
    preds = [c.corps for c in etat.candidats if c.corps.get("type") == "predication"]
    if not preds:
        return ""
    tries = sorted(preds, key=lambda p: (int(p["debut"]),
                                         -(int(p["fin"]) - int(p["debut"])),
                                         str(p["role"])))
    choisis: list[tuple[int, int, str]] = []
    for p in tries:
        debut, fin = int(p["debut"]), int(p["fin"])
        if fin <= debut:
            continue
        if all(max(debut, x[0]) >= min(fin, x[1]) for x in choisis):
            forme = " ".join(str(p["forme"]).split())
            if forme:
                choisis.append((debut, fin, forme))
    choisis.sort(key=lambda x: (x[0], x[1], x[2]))
    texte = " ".join(x[2] for x in choisis).strip()
    if texte and texte[-1] not in ".!?…":
        texte += "."
    return texte


def reconstruire_par_faits(etat: rsn.State) -> str:
    """Diagnostic de **fuite de surface** (pas le décodeur sémantique N1).

    La RSN v1 stocke des faits `graphème` avec leur span et leur valeur : les concaténer
    par span reconstitue la source à l'identique. C'est la preuve que le format actuel
    transporte la surface ; ce n'est pas une reconstruction depuis le sens.
    """
    verifier_rsn(etat)
    faits = sorted(
        ((int(c.corps["debut"]), str(c.corps["forme"]))
         for c in etat.candidats
         if c.corps.get("type") == "fait" and c.corps.get("niveau") == "graphème"),
        key=lambda x: x[0])
    return "".join(forme for _, forme in faits)


# --------------------------------------------------------------------------- contrôles


def _copie_etat(etat: rsn.State, muter_corps=None) -> rsn.State:
    candidats = []
    for c in etat.candidats:
        corps = copy.deepcopy(c.corps)
        if muter_corps is not None and isinstance(corps, dict):
            muter_corps(corps)
        candidats.append(rsn.Candidate(
            corps, annotation=copy.deepcopy(c.annotation), statut=c.statut,
            provenance=dict(c.provenance), cout=dict(c.cout), score=c.score))
    return rsn.State(etat.id, candidats, parent=etat.parent, profondeur=etat.profondeur,
                     budget=dict(etat.budget), statut=etat.statut)


def permuter_roles_rsn(etat: rsn.State, mapping: dict[str, str] | None = None) -> rsn.State:
    """Contrôle négatif : permute les rôles des prédications (sans toucher aux spans).

    Par défaut, rotation cyclique sans point fixe des huit rôles du vocabulaire fermé.
    La structure reste valide ; c'est le **sens** des rôles qui est altéré, et le miroir
    ou l'invariance doivent le voir.
    """
    verifier_rsn(etat)
    table = mapping or PERMUTATION_ROLES

    def muter(corps: dict) -> None:
        if corps.get("type") != "predication":
            return
        role = normaliser_role(str(corps.get("role", "")), strict=True)
        nouveau = table.get(role, role)
        if nouveau != role:
            corps["role"] = nouveau

    return _copie_etat(etat, muter)


def _altérations(etat: rsn.State) -> list[tuple[str, rsn.State]]:
    """Les RSN corrompues du contrôle négatif (structurellement invalides)."""
    cas: list[tuple[str, rsn.State]] = []
    # On clone l'état et on altère la première prédication.
    preds = [i for i, c in enumerate(etat.candidats)
             if isinstance(c.corps, dict) and c.corps.get("type") == "predication"]
    if not preds:
        return cas
    index = preds[0]

    def clone_muter(muter) -> rsn.State:
        candidats = []
        for i, c in enumerate(etat.candidats):
            corps = copy.deepcopy(c.corps)
            if i == index:
                muter(corps)
            candidats.append(rsn.Candidate(
                corps, annotation=copy.deepcopy(c.annotation), statut=c.statut,
                provenance=dict(c.provenance), cout=dict(c.cout), score=c.score))
        return rsn.State(etat.id, candidats, parent=etat.parent,
                         profondeur=etat.profondeur, budget=dict(etat.budget),
                         statut=etat.statut)

    cas.append(("forme_manquante", clone_muter(lambda b: b.pop("forme", None))))
    cas.append(("role_inconnu", clone_muter(lambda b: b.__setitem__("role", "inventé"))))
    cas.append(("cible_non_dict", clone_muter(lambda b: b.__setitem__("cible", "dort"))))
    cas.append(("type_inconnu", clone_muter(lambda b: b.__setitem__("type", "mystère"))))
    cas.append(("flottant_dans_corps",
                clone_muter(lambda b: b.__setitem__("score_corps", 0.5))))
    cas.append(("debut_fin_inverses",
                clone_muter(lambda b: b.__setitem__("debut", int(b["fin"]) + 5))))
    # corps non-dict : on construit un candidat à corps chaîne.
    candidats = []
    for i, c in enumerate(etat.candidats):
        corps = "pas-un-dict" if i == 0 else copy.deepcopy(c.corps)
        candidats.append(rsn.Candidate(
            corps, annotation=copy.deepcopy(c.annotation), statut=c.statut,
            provenance=dict(c.provenance), cout=dict(c.cout), score=c.score))
    cas.append(("corps_non_dict", rsn.State(
        etat.id, candidats, parent=etat.parent, profondeur=etat.profondeur,
        budget=dict(etat.budget), statut=etat.statut)))
    return cas


# --------------------------------------------------------------------------- corpus / banc


def _charger_corpus() -> tuple[list[dict], list[str]]:
    """Corpus du banc : gold-analyseur (phrases réelles fr) + textes anglais du gold v2."""
    sources: list[str] = []
    corpus: list[dict] = []
    vus: set[str] = set()
    if GOLD_S.exists():
        donnees = json.loads(GOLD_S.read_text(encoding="utf-8"))
        phrases = donnees.get("phrases", [])
        for p in phrases:
            texte = str(p.get("texte", ""))
            if texte and texte not in vus:
                corpus.append({"id": str(p.get("id", f"s{len(corpus) + 1:03d}")),
                               "texte": texte, "source": "gold-analyseur"})
                vus.add(texte)
        sources.append(f"{GOLD_S.relative_to(RACINE)} ({len(phrases)} phrases fr)")
    if GOLD_V2.exists():
        donnees = json.loads(GOLD_V2.read_text(encoding="utf-8"))
        textes = donnees.get("textes", [])
        n_en = 0
        for x in textes:
            texte = str(x.get("texte", ""))
            if texte and texte not in vus and x.get("langue") == "en":
                corpus.append({"id": str(x.get("id", f"v{len(corpus) + 1:03d}")),
                               "texte": texte, "source": "gold_restitution_v2"})
                vus.add(texte)
                n_en += 1
        sources.append(f"{GOLD_V2.relative_to(RACINE)} ({n_en} phrases en hors doublon)")
    return corpus, sources


def _tokens_mots(texte: str) -> list[str]:
    return re.findall(r"[^\W_]+", (texte or "").casefold(), re.UNICODE)


def _analyse_fuite(etat: rsn.State, source: str, canon: dict) -> dict:
    """Mesure (f) : langue, texte source et tokens présents dans les corps."""
    candidats = etat.candidats
    avec_langue = sum(1 for c in candidats
                      if isinstance(c.corps, dict) and "langue" in c.corps)
    dans_corps = any(
        isinstance(c.corps, dict) and source in json.dumps(c.corps, ensure_ascii=False)
        for c in candidats)
    tokens_source = _tokens_mots(source)
    tokens_canon = collections.Counter()
    for p in canon.get("predications", []):
        tokens_canon.update(_tokens_mots(p.get("forme", "")))
        tokens_canon.update(_tokens_mots(p.get("cible", "")))
    restant = collections.Counter(tokens_source)
    communs = sum((restant & tokens_canon).values())
    return {
        "candidats": len(candidats),
        "candidats_avec_langue": avec_langue,
        "texte_source_dans_un_corps": dans_corps,
        "tokens_source": len(tokens_source),
        "tokens_source_retrouves_corps_canonique": communs,
        "reconstruction_faits_exacte": reconstruire_par_faits(etat) == source,
    }


def _resume_mesure(mesures: list[dict]) -> dict:
    cand_tot = sum(m["candidats"] for m in mesures)
    avec_langue = sum(m["candidats_avec_langue"] for m in mesures)
    tokens_tot = sum(m["tokens_source"] for m in mesures)
    tokens_communs = sum(m["tokens_source_retrouves_corps_canonique"] for m in mesures)
    return {
        "phrases": len(mesures),
        "candidats": cand_tot,
        "candidats_avec_langue": avec_langue,
        "taux_candidats_avec_langue": round(avec_langue / cand_tot, 4) if cand_tot else 0.0,
        "phrases_texte_source_dans_un_corps": sum(
            1 for m in mesures if m["texte_source_dans_un_corps"]),
        "taux_phrases_texte_source_dans_un_corps": round(
            sum(1 for m in mesures if m["texte_source_dans_un_corps"]) / len(mesures), 4)
        if mesures else 0.0,
        "phrases_reconstruction_faits_exacte": sum(
            1 for m in mesures if m["reconstruction_faits_exacte"]),
        "taux_reconstruction_faits_exacte": round(
            sum(1 for m in mesures if m["reconstruction_faits_exacte"]) / len(mesures), 4)
        if mesures else 0.0,
        "tokens_source": tokens_tot,
        "tokens_source_retrouves_corps_canonique": tokens_communs,
        "taux_tokens_source_retrouves_corps_canonique": round(
            tokens_communs / tokens_tot, 4) if tokens_tot else 0.0,
    }


def mesurer_bench(chemin_sortie: pathlib.Path | None = None,
                  ecrire: bool = True) -> dict:
    """Le banc N1 complet ; écrit le JSON et rend le rapport."""
    chemin_sortie = chemin_sortie or RESULTATS_DEFAUT
    corpus, sources = _charger_corpus()

    etats: list[rsn.State] = []
    langues = collections.Counter()
    determinisme_ok = 0
    empreintes_1: list[str] = []
    empreintes_2: list[str] = []
    rendus = 0
    miroir_corps = 0
    miroir_brut = 0
    non_rendus: list[dict] = []
    fuites_brutes: list[dict] = []
    fuites_normalisees: list[dict] = []
    perm_eligibles = 0
    perm_miroir = 0
    details_miroir: list[dict] = []

    for item in corpus:
        texte = item["texte"]
        etat1 = encoder(texte)
        etat2 = encoder(texte)
        empreintes_1.append(etat1.empreinte)
        empreintes_2.append(etat2.empreinte)
        if etat1.empreinte == etat2.empreinte:
            determinisme_ok += 1
        etats.append(etat1)
        langue = next((str(c.corps.get("langue")) for c in etat1.candidats
                       if isinstance(c.corps, dict) and c.corps.get("langue")), "refus")
        langues[langue] += 1
        surface = decoder(etat1)
        canon = corps_canonique(etat1)
        fuites_brutes.append(_analyse_fuite(etat1, texte, canon))
        etat_norm = normaliser_rsn(etat1, retirer_langue=True)
        fuites_normalisees.append(_analyse_fuite(etat_norm, texte, canon))
        if surface:
            rendus += 1
            etat_relu = encoder(surface)
            canon_relu = corps_canonique(etat_relu)
            eu = canon == canon_relu
            if eu:
                miroir_corps += 1
            if etat1.empreinte == etat_relu.empreinte:
                miroir_brut += 1
            details_miroir.append({
                "id": item["id"], "surface_canonique": surface,
                "corps_canonique_egal": eu,
                "empreinte_brute_egale": etat1.empreinte == etat_relu.empreinte,
            })
            # contrôle négatif : rôles permutés avant décodage
            etat_perm = permuter_roles_rsn(etat1)
            surface_perm = decoder(etat_perm)
            if surface_perm:
                perm_eligibles += 1
                if corps_canonique(etat_perm) == corps_canonique(encoder(surface_perm)):
                    perm_miroir += 1
        else:
            non_rendus.append({"id": item["id"], "texte": texte})

    # ---- (d) invariance : paraphrases documentées
    groupes = []
    for groupe in PARAPHRASES:
        surfaces = list(groupe["surfaces"])
        sts = [encoder(s) for s in surfaces]
        corps = [corps_canonique(st) for st in sts]
        decisions = [decision(st) for st in sts]
        meme_corps = all(c == corps[0] for c in corps)
        meme_decision = all(d == decisions[0] for d in decisions)
        # contrôle négatif : on permute les rôles d'une seule surface (la dernière)
        st_perm = permuter_roles_rsn(sts[-1])
        corps_perm = corps_canonique(st_perm)
        decision_perm = decision(st_perm)
        groupes.append({
            "nom": groupe["nom"], "surfaces": surfaces,
            "meme_corps_canonique": meme_corps,
            "meme_decision": meme_decision,
            "meme_corps_canonique_roles_permutes": corps_perm == corps[0],
            "meme_decision_roles_permutes": decision_perm == decisions[0],
            "decision": decisions[0],
            "corps_canonique_0": corps[0],
        })
    n_groupes = len(groupes)
    inv_corps = sum(1 for g in groupes if g["meme_corps_canonique"])
    inv_dec = sum(1 for g in groupes if g["meme_decision"])
    inv_perm_corps = sum(1 for g in groupes if g["meme_corps_canonique_roles_permutes"])
    inv_perm_dec = sum(1 for g in groupes if g["meme_decision_roles_permutes"])

    # ---- (e) contrôles négatifs : vide + RSN corrompue
    vide_resultats = []
    for texte in ("", "   ", "...", "\n\t"):
        st = encoder(texte)
        vide_resultats.append({
            "texte": texte, "candidats": len(st.candidats), "statut": st.statut,
            "decodeur": decoder(st),
            "refuse": len(st.candidats) == 0 and st.statut == "refus",
        })
    texte_temoin = "Le chat dort sur le toit."
    etat_temoin = encoder(texte_temoin)
    corruptions = []
    for nom, etat_altere in _altérations(etat_temoin):
        anomalies = inspecter_rsn(etat_altere)
        detecte_decodeur = False
        try:
            decoder(etat_altere)
        except RSNInvalide:
            detecte_decodeur = True
        corruptions.append({
            "cas": nom, "anomalies": anomalies,
            "detecte_par_inspection": bool(anomalies),
            "detecte_par_decodeur": detecte_decodeur,
            "detecte": bool(anomalies) or detecte_decodeur,
        })
    n_corruptions = len(corruptions)
    n_detectees = sum(1 for c in corruptions if c["detecte"])

    # ---- rapport
    n = len(corpus)
    rapport = {
        "schema": SCHEMA_BENCH,
        "version": VERSION,
        "ligne": "N1-surface",
        "definition": ("encodeur Heuristique+roles v3->rsn.depuis_annotation ; decodeur "
                       "canonique des predications (sans Annotation.texte) ; corps "
                       "canonique = predications normalisees triees (role, forme, cible), "
                       "sans langue ni spans"),
        "corpus": {
            "n": n, "sources": sources, "langues": dict(sorted(langues.items())),
        },
        "determinisme": {
            "phrases": n, "identiques": determinisme_ok,
            "taux": round(determinisme_ok / n, 4) if n else 0.0,
            "empreinte_globale_run1": hashlib.sha256(
                "".join(empreintes_1).encode()).hexdigest(),
            "empreinte_globale_run2": hashlib.sha256(
                "".join(empreintes_2).encode()).hexdigest(),
        },
        "decodage": {
            "phrases": n, "rendues": rendus,
            "taux": round(rendus / n, 4) if n else 0.0,
            "non_rendues": non_rendus,
        },
        "miroir": {
            "phrases": n, "surface_canonique_non_vide": rendus,
            "egalite_corps_canonique": miroir_corps,
            "taux_corps_canonique": round(miroir_corps / n, 4) if n else 0.0,
            "egalite_empreinte_brute": miroir_brut,
            "taux_empreinte_brute": round(miroir_brut / n, 4) if n else 0.0,
            "cause": ("miroir exact impossible : la surface canonique ne porte que les "
                      "formes des predications (lossy : jetons hors predication, "
                      "ponctuation interne, faits de surface et langue absents) ; la RSN "
                      "v1 stocke en plus graphème/mot/pos/phrase et spans, donc "
                      "l'empreinte brute n'est egale que si la surface canonique "
                      "redevient exactement la source"),
            "detail": details_miroir,
        },
        "invariance": {
            "groupes": n_groupes,
            "meme_corps_canonique": inv_corps,
            "taux_meme_corps_canonique": round(inv_corps / n_groupes, 4)
            if n_groupes else 0.0,
            "meme_decision": inv_dec,
            "taux_meme_decision": round(inv_dec / n_groupes, 4) if n_groupes else 0.0,
            "detail": groupes,
        },
        "controles_negatifs": {
            "texte_vide": vide_resultats,
            "texte_vide_refuses": sum(1 for x in vide_resultats if x["refuse"]),
            "texte_vide_total": len(vide_resultats),
            "rsn_corrompue": corruptions,
            "rsn_corrompue_detectees": n_detectees,
            "rsn_corrompue_total": n_corruptions,
            "roles_permutes_miroir": {
                "eligibles": perm_eligibles, "egalites": perm_miroir,
                "taux": round(perm_miroir / perm_eligibles, 4)
                if perm_eligibles else 0.0,
                "base_taux": round(miroir_corps / n, 4) if n else 0.0,
            },
            "roles_permutes_invariance": {
                "groupes": n_groupes,
                "meme_corps_canonique": inv_perm_corps,
                "taux_meme_corps_canonique": round(inv_perm_corps / n_groupes, 4)
                if n_groupes else 0.0,
                "base_taux": round(inv_corps / n_groupes, 4) if n_groupes else 0.0,
                "meme_decision": inv_perm_dec,
                "taux_meme_decision": round(inv_perm_dec / n_groupes, 4)
                if n_groupes else 0.0,
                "base_taux_decision": round(inv_dec / n_groupes, 4)
                if n_groupes else 0.0,
            },
        },
        "non_fuite": {
            "brut": _resume_mesure(fuites_brutes),
            "normalise_sans_langue": _resume_mesure(fuites_normalisees),
            "corps_canonique": {
                "champ_langue": False,
                "champs_debut_fin": False,
                "taux_tokens_source_retrouves": round(
                    sum(f["tokens_source_retrouves_corps_canonique"]
                        for f in fuites_brutes)
                    / max(1, sum(f["tokens_source"] for f in fuites_brutes)), 4),
            },
            "note": ("tools/rsn.py met 'langue' dans le corps des faits et des "
                     "predications ; la RSN brute stocke aussi des faits graphème et "
                     "document qui contiennent le texte source exact. normaliser_rsn() "
                     "retire langue sans toucher rsn.py, mais les formes et spans "
                     "restent : la neutralite n'est pas acquise au niveau N1."),
        },
        "limites": [
            "RSN v1 = quotient avec spans/forms : le corps contient la langue, les "
            "formes et les spans ; la reconstruction par les faits est exacte.",
            "decodeur semantique lossy : jetons hors predication, ponctuation, "
            "faits de surface et langue ne sont pas reconstruits.",
            "corps canonique = formes lexicales normalisees, pas de lemmatisation : "
            "les paraphrases lexicales/voix passive ne convergent pas.",
            "les paraphrases sont construites a la main (11 groupes), pas un gold.",
        ],
    }
    if ecrire:
        chemin_sortie.parent.mkdir(parents=True, exist_ok=True)
        chemin_sortie.write_text(
            json.dumps(rapport, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return rapport


# --------------------------------------------------------------------------- affichage


def formater_bench(rapport: dict, chemin: str = "") -> str:
    """Le tableau lisible du banc N1."""
    c = rapport["corpus"]
    det = rapport["determinisme"]
    dec = rapport["decodage"]
    mir = rapport["miroir"]
    inv = rapport["invariance"]
    neg = rapport["controles_negatifs"]
    nf = rapport["non_fuite"]
    lignes = [
        "N1 surface — encodeur surface→RSN et décodeur RSN→surface (déterministe, sans LLM)",
        f"corpus : {c['n']} phrases réelles · langues {c['langues']}",
        f"  sources : {'; '.join(c['sources'])}",
        "",
        "(a) déterminisme de l'encodeur (2 runs, même empreinte)",
        f"    {det['identiques']}/{det['phrases']} identiques  "
        f"({det['taux']:.4f})  run1={det['empreinte_globale_run1'][:16]} "
        f"run2={det['empreinte_globale_run2'][:16]}",
        "",
        "(b) phrases rendues par le décodeur (dans dét. : candidats/prédications)",
        f"    {dec['rendues']}/{dec['phrases']} rendues  ({dec['taux']:.4f})"
        f" · non rendues : {len(dec['non_rendues'])}",
        "",
        "(c) miroir RSN(surface) → surface canonique → RSN relue",
        f"    corps canonique égal : {mir['egalite_corps_canonique']}/{mir['phrases']}"
        f"  ({mir['taux_corps_canonique']:.4f})",
        f"    empreinte brute égale : {mir['egalite_empreinte_brute']}/{mir['phrases']}"
        f"  ({mir['taux_empreinte_brute']:.4f})",
        "",
        "(d) invariance sur paraphrases (11 groupes construits à la main)",
        f"    même corps canonique : {inv['meme_corps_canonique']}/{inv['groupes']}"
        f"  ({inv['taux_meme_corps_canonique']:.4f})",
        f"    même décision (cadre+rôles) : {inv['meme_decision']}/{inv['groupes']}"
        f"  ({inv['taux_meme_decision']:.4f})",
        "    groupes : " + " · ".join(
            f"{g['nom']}={'OK' if g['meme_corps_canonique'] else 'KO'}"
            for g in inv["detail"]),
        "",
        "(e) contrôles négatifs",
        f"    texte vide refusé : {neg['texte_vide_refuses']}/{neg['texte_vide_total']}",
        f"    RSN corrompue détectée : {neg['rsn_corrompue_detectees']}/"
        f"{neg['rsn_corrompue_total']}",
        f"    rôles permutés (miroir) : {neg['roles_permutes_miroir']['egalites']}/"
        f"{neg['roles_permutes_miroir']['eligibles']} "
        f"({neg['roles_permutes_miroir']['taux']:.4f}) vs base "
        f"{neg['roles_permutes_miroir']['base_taux']:.4f}",
        f"    rôles permutés (invariance) : "
        f"{neg['roles_permutes_invariance']['meme_corps_canonique']}/"
        f"{neg['roles_permutes_invariance']['groupes']} "
        f"({neg['roles_permutes_invariance']['taux_meme_corps_canonique']:.4f}) vs base "
        f"{neg['roles_permutes_invariance']['base_taux']:.4f}",
        "",
        "(f) non-fuite",
        f"    brut : langue dans {nf['brut']['candidats_avec_langue']}/"
        f"{nf['brut']['candidats']} candidats "
        f"({nf['brut']['taux_candidats_avec_langue']:.4f}) · texte source dans un corps "
        f"{nf['brut']['phrases_texte_source_dans_un_corps']}/{nf['brut']['phrases']} · "
        f"reconstruction exacte par faits "
        f"{nf['brut']['phrases_reconstruction_faits_exacte']}/{nf['brut']['phrases']}",
        f"    normalisé sans langue : langue "
        f"{nf['normalise_sans_langue']['candidats_avec_langue']}/"
        f"{nf['normalise_sans_langue']['candidats']} · reconstruction exacte par faits "
        f"{nf['normalise_sans_langue']['phrases_reconstruction_faits_exacte']}/"
        f"{nf['normalise_sans_langue']['phrases']}",
        f"    corps canonique : langue={nf['corps_canonique']['champ_langue']} · "
        f"spans={nf['corps_canonique']['champs_debut_fin']} · "
        f"tokens source retrouvés {nf['corps_canonique']['taux_tokens_source_retrouves']:.4f}",
        "",
        "limites : miroir exact non atteint (RSN v1 quotient avec spans/forms, décodeur "
        "lossy) ; le corps brut fuit langue et surface.",
    ]
    if chemin:
        lignes.append(f"résultats JSON : {chemin}")
    return "\n".join(lignes)


# --------------------------------------------------------------------------- CLI


def main() -> int:
    ap = argparse.ArgumentParser(description="N1 surface : surface→RSN, RSN→surface, banc.")
    ap.add_argument("--bench", action="store_true", help="mesurer le banc N1 complet")
    ap.add_argument("--texte", default=None, help="encoder+décoder un texte")
    ap.add_argument("--langue", default=None)
    ap.add_argument("--sortie", default=str(RESULTATS_DEFAUT))
    a = ap.parse_args()
    if a.bench:
        rapport = mesurer_bench(pathlib.Path(a.sortie), ecrire=True)
        print(formater_bench(rapport, a.sortie))
        return 0
    if a.texte is not None:
        etat = encoder(a.texte, a.langue)
        print(f"état {etat.id} · statut {etat.statut} · {len(etat.candidats)} candidats · "
              f"empreinte {etat.empreinte[:16]}")
        canon = corps_canonique(etat)
        print(f"corps canonique : {json.dumps(canon, ensure_ascii=False)}")
        print(f"surface canonique : {decoder(etat)!r}")
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
