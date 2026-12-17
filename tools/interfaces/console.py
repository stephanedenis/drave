#!/usr/bin/env python3
"""console.py — I10 : l'adaptateur console (sous-commandes + REPL `shell`).

La console construit une requête `drave.commande`, l'envoie au **même routeur** que l'API
(`commandes.executer`) et affiche la réponse. Codes de sortie : 0 succès, 3 refus métier,
4 dépendance absente, 5 usage, 1 autre erreur. `--json` sort la réponse canonique (y compris
un refus, pour la parité avec l'API) ; en mode humain, un refus va sur `stderr`.
Contrat : [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) ;
fiche [`I10-interfaces.md`](../../docs/pilotage/backlog/I10-interfaces.md).

Usage :
  python3 -m tools.interfaces.console --json sante
  python3 -m tools.interfaces.console --json format lire '<h1>T</h1>'
  python3 -m tools.interfaces.console shell
  python3 -m tools.interfaces.console serve --port 8765
"""
from __future__ import annotations

import argparse
import json
import os
import shlex
import sys
from typing import Any

from tools.interfaces import commandes as C
from tools.interfaces import comptes as CPT
from tools.interactions import diagnostic as DIAG


class ParserUsage(argparse.ArgumentParser):
    """ArgumentParser qui sort en 5 (usage) au lieu de 2."""

    def error(self, message: str) -> None:  # type: ignore[override]
        self.print_usage(sys.stderr)
        print(f"{self.prog}: erreur d'usage : {message}", file=sys.stderr)
        raise SystemExit(5)


def _requete(commande: str, params: dict) -> dict:
    return {"schema": C.SCHEMA_REQUETE, "version": 1, "commande": commande, "params": params}


def _commun() -> ParserUsage:
    p = ParserUsage(add_help=False)
    p.add_argument("--json", action="store_true", default=argparse.SUPPRESS,
                   help="sortie JSON canonique")
    return p


def _json_arg(valeur: str, nom: str) -> Any:
    try:
        return json.loads(valeur)
    except (json.JSONDecodeError, ValueError) as exc:
        print(f"{nom} JSON illisible : {exc}", file=sys.stderr)
        raise SystemExit(5) from exc


def _liste(valeurs: list[list[str]] | None) -> list[str]:
    """Aplatit une option répétable (`--permission a b --permission c`)."""
    return [v for groupe in (valeurs or []) for v in groupe]


def construire_parseur() -> argparse.ArgumentParser:
    commun = _commun()
    ap = ParserUsage(prog="drave-interactions",
                     description="Console du programme I — formats, actions, modules, interaction.")
    ap.add_argument("--json", action="store_true", help="sortie JSON canonique")
    ap.add_argument("--version", action="store_true", help="version")
    sous = ap.add_subparsers(dest="commande", required=False)

    for nom, aide in (("sante", "état du service et listes déclarées"),
                      ("version", "version"), ("capacites", "formats, capacités, modules"),
                      ("diagnostic", "diagnostic de santé du programme I")):
        sous.add_parser(nom, help=aide, parents=[commun])

    fmt = sous.add_parser("format", help="lire, rendre, miroir ou détecter un format",
                          parents=[commun])
    sfmt = fmt.add_subparsers(dest="sous_format", required=True)
    p = sfmt.add_parser("lire", parents=[commun])
    p.add_argument("surface")
    p.add_argument("--format", default=None)
    p.add_argument("--langue", default=None)
    p.add_argument("--niveau", type=int, default=4)
    p = sfmt.add_parser("rendre", parents=[commun])
    p.add_argument("--corps", required=True, help="corps JSON")
    p.add_argument("--format", required=True)
    p.add_argument("--langue", default="fr")
    p = sfmt.add_parser("miroir", parents=[commun])
    p.add_argument("surface")
    p.add_argument("--format", default=None)
    p.add_argument("--langue", default=None)
    p = sfmt.add_parser("detecte", parents=[commun])
    p.add_argument("surface")

    act = sous.add_parser("action", help="interpréter une action", parents=[commun])
    sact = act.add_subparsers(dest="sous_action", required=True)
    p = sact.add_parser("interpreter", parents=[commun])
    p.add_argument("surface")
    p.add_argument("--format", required=True)
    p.add_argument("--domaine", default=None)

    mod = sous.add_parser("module", help="router ou substituer un module", parents=[commun])
    smod = mod.add_subparsers(dest="sous_module", required=True)
    p = smod.add_parser("route", parents=[commun])
    p.add_argument("--format", default=None)
    p.add_argument("--action", default=None)
    p.add_argument("--domaine", default=None)
    p.add_argument("--regime", default=None)
    p = smod.add_parser("substituer", parents=[commun])
    p.add_argument("a")
    p.add_argument("b")

    inter = sous.add_parser("interaction", help="rejouer une séquence d'événements",
                            parents=[commun])
    sinter = inter.add_subparsers(dest="sous_interaction", required=True)
    p = sinter.add_parser("rejouer", parents=[commun])
    p.add_argument("--evenements", required=True, help="liste JSON d'événements")
    p.add_argument("--max-noeuds", type=int, default=50)

    mor = sous.add_parser("morpion", help="cas d'usage morpion (RSN-jeu)", parents=[commun])
    smor = mor.add_subparsers(dest="sous_morpion", required=True)
    p = smor.add_parser("lire", parents=[commun])
    p.add_argument("surface")
    p.add_argument("--niveau", type=int, default=4)
    p.add_argument("--langue", default=None)
    p = smor.add_parser("coup", parents=[commun])
    p.add_argument("--etat", required=True, help="état RSN-jeu en JSON")
    p.add_argument("--coup", required=True, help="coup (A1, phrase, ou JSON {case})")
    p = smor.add_parser("decision", parents=[commun])
    p.add_argument("--etat", required=True, help="état RSN-jeu en JSON")
    p.add_argument("--mode", default="exact", choices=("exact", "hasard", "heuristique"))
    p.add_argument("--graine", type=int, default=0)

    mat = sous.add_parser("maths", help="cas d'usage solveur mathématique", parents=[commun])
    smat = mat.add_subparsers(dest="sous_maths", required=True)
    p = smat.add_parser("calculer", parents=[commun])
    p.add_argument("formule")
    p.add_argument("--variables", default=None, help="objet JSON {nom: valeur}")
    p = smat.add_parser("deriver", parents=[commun])
    p.add_argument("formule")
    p.add_argument("--variable", default="x")
    p = smat.add_parser("resoudre", parents=[commun])
    p.add_argument("equation")
    p.add_argument("--variable", default="x")

    tra = sous.add_parser("traduire", help="cas d'usage traduction honnête", parents=[commun])
    tra.add_argument("texte")
    tra.add_argument("--de", required=True)
    tra.add_argument("--vers", required=True)
    tra.add_argument("--mode", default="auto", choices=("auto", "natif", "professeur", "cascade"))

    exe = sous.add_parser("executeur", help="exécuter une action RSN (permissions, effets)",
                          parents=[commun])
    sexe = exe.add_subparsers(dest="sous_executeur", required=True)
    p = sexe.add_parser("executer", parents=[commun])
    p.add_argument("--action", required=True, help="action RSN en JSON")
    p.add_argument("--etat", default=None, help="état d'exécution en JSON")
    p.add_argument("--permission", action="append", nargs="+", default=None, metavar="PERM",
                   help="permission accordée (répétable)")
    p.add_argument("--confirmation", action="store_true")
    p.add_argument("--budget", type=int, default=None)

    soc = sous.add_parser("socle", help="socle sémantique : registre, décodage, versions",
                          parents=[commun])
    ssoc = soc.add_subparsers(dest="sous_socle", required=True)
    p = ssoc.add_parser("enregistrer", parents=[commun])
    p.add_argument("texte")
    p.add_argument("--langue", default=None)
    p.add_argument("--source", default=None)
    p = ssoc.add_parser("lire", parents=[commun])
    p.add_argument("id")
    p = ssoc.add_parser("decoder", parents=[commun])
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--objet", default=None, help="objet neutre en JSON")
    g.add_argument("--id", default=None, help="identifiant d'objet enregistré")
    p = ssoc.add_parser("diff", parents=[commun])
    p.add_argument("--a", required=True, help="objet ou id A en JSON")
    p.add_argument("--b", required=True, help="objet ou id B en JSON")
    p = ssoc.add_parser("version", parents=[commun])
    p.add_argument("--dictionnaire", default=None, help="dictionnaire JSON alternatif")
    p = ssoc.add_parser("candidats", parents=[commun])
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--texte", action="append", nargs="+", default=None, metavar="T",
                   help="texte à enregistrer (répétable)")
    g.add_argument("--textes", default=None, help="liste JSON de textes")

    pro = sous.add_parser("promotion", help="détecter et promouvoir les candidats du socle",
                          parents=[commun])
    spro = pro.add_subparsers(dest="sous_promotion", required=True)
    p = spro.add_parser("detecter", parents=[commun])
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--texte", action="append", nargs="+", default=None, metavar="T",
                   help="texte à enregistrer (répétable)")
    g.add_argument("--textes", default=None, help="liste JSON de textes")
    p.add_argument("--min-contenus", type=int, default=None)
    p = spro.add_parser("promouvoir", parents=[commun])
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--texte", action="append", nargs="+", default=None, metavar="T",
                   help="texte à enregistrer (répétable)")
    g.add_argument("--textes", default=None, help="liste JSON de textes")
    p.add_argument("--ecart", required=True)
    p.add_argument("--fait", required=True, help="fait mesuré en JSON")
    p.add_argument("--cible", choices=("noyau", "nipada"), default=None)
    p.add_argument("--reference-git", default=None)
    p.add_argument("--min-contenus", type=int, default=None)

    ses = sous.add_parser("session", help="sessions multi-utilisateur (interaction/executeur)",
                          parents=[commun])
    sses = ses.add_subparsers(dest="sous_session", required=True)
    p = sses.add_parser("creer", parents=[commun])
    p.add_argument("--genre", choices=("interaction", "executeur"), default="interaction")
    p.add_argument("--permission", action="append", nargs="+", default=None, metavar="P",
                   help="permission de session (répétable)")
    p.add_argument("--max-noeuds", type=int, default=50)
    p.add_argument("--ttl", type=float, default=None, help="TTL en secondes")
    p.add_argument("--etat", default=None, help="état initial JSON (genre executeur)")
    p = sses.add_parser("lister", parents=[commun])
    p = sses.add_parser("evenement", parents=[commun])
    p.add_argument("--session-id", required=True)
    p.add_argument("--evenement", required=True, help="événement JSON")
    p = sses.add_parser("executer", parents=[commun])
    p.add_argument("--session-id", required=True)
    p.add_argument("--action", required=True, help="action RSN en JSON")
    p.add_argument("--contexte", default=None, help="contexte d'exécution JSON")
    p = sses.add_parser("annuler", parents=[commun])
    p.add_argument("--session-id", required=True)
    p.add_argument("--execution-id", required=True)
    p = sses.add_parser("audit", parents=[commun])
    p.add_argument("--session-id", required=True)
    p = sses.add_parser("fermer", parents=[commun])
    p.add_argument("--session-id", required=True)

    cpt = sous.add_parser("comptes",
                          help="comptes persistants (rôles, jetons, permissions)",
                          parents=[commun])
    cpt.add_argument("--comptes-fichier", default=None,
                     help="fichier JSON des comptes (ou DRAVE_COMPTES)")
    scpt = cpt.add_subparsers(dest="sous_comptes", required=True)

    def _parser_compte(nom: str, aide: str) -> argparse.ArgumentParser:
        pc = scpt.add_parser(nom, help=aide, parents=[commun])
        pc.add_argument("--comptes-fichier", default=argparse.SUPPRESS,
                        help="fichier JSON des comptes (ou DRAVE_COMPTES)")
        return pc

    pc = _parser_compte("creer", "créer un compte et rendre son jeton")
    pc.add_argument("nom", nargs="?", default=None)
    pc.add_argument("--nom", dest="nom_opt", default=None)
    pc.add_argument("--role", default="operateur")
    pc.add_argument("--permission", action="append", nargs="+", default=None,
                    metavar="P", help="permission du compte (répétable)")
    pc.add_argument("--permissions", default=None,
                    help="liste JSON de permissions (alternative à --permission)")
    pc.add_argument("--jeton", default=None, help="jeton initial (sinon généré)")
    _parser_compte("lister", "lister les comptes sans secrets")
    for nom, aide in (("revoquer", "révoquer un compte"),
                      ("reactiver", "réactiver un compte"),
                      ("rotation", "rotation du jeton d'un compte")):
        pc = _parser_compte(nom, aide)
        pc.add_argument("nom", nargs="?", default=None)
        pc.add_argument("--nom", dest="nom_opt", default=None)
    pc = _parser_compte("permissions", "changer rôle et/ou permissions d'un compte")
    pc.add_argument("nom", nargs="?", default=None)
    pc.add_argument("--nom", dest="nom_opt", default=None)
    pc.add_argument("--role", default=None)
    pc.add_argument("--permission", action="append", nargs="+", default=None,
                    metavar="P", help="permission du compte (répétable)")
    pc.add_argument("--permissions", default=None,
                    help="liste JSON de permissions")

    ex = sous.add_parser("exec", help="exécuter une requête drave.commande JSON", parents=[commun])
    ex.add_argument("--requete", required=True, help="requête JSON")
    sous.add_parser("shell", help="REPL interactive", parents=[commun])
    srv = sous.add_parser("serve", help="serveur HTTP local (API + UI)", parents=[commun])
    srv.add_argument("--hote", default="127.0.0.1",
                     help="adresse d'écoute (défaut 127.0.0.1)")
    srv.add_argument("--port", type=int, default=8765)
    srv.add_argument("--hotes", default=None,
                     help="hôtes supplémentaires acceptés dans Host/Origin, séparés par des "
                          "virgules (ex. « a.local,b.local ») ; ou DRAVE_HOTES")
    srv.add_argument("--jeton", default=None, help="jeton Bearer (ou DRAVE_API_TOKEN)")
    srv.add_argument("--limite-requetes", type=int, default=0)
    srv.add_argument("--fenetre", type=float, default=60.0)
    srv.add_argument("--socle", default=None, help="fichier JSONL du socle (ou DRAVE_SOCLE)")
    srv.add_argument("--sessions", default=None,
                     help="fichier JSON des sessions persistées (ou DRAVE_SESSIONS)")
    srv.add_argument("--jetons-fichier", default=None,
                     help="JSON {jeton: {nom, permissions}} (ou DRAVE_JETONS_FICHIER)")
    srv.add_argument("--comptes-fichier", default=None,
                     help="JSON des comptes persistants (ou DRAVE_COMPTES), exclusif "
                          "avec --jeton/--jetons-fichier")
    srv.add_argument("--cert", default=None, help="certificat TLS PEM (ou DRAVE_TLS_CERT)")
    srv.add_argument("--cle", default=None, help="clé TLS PEM (ou DRAVE_TLS_KEY)")
    srv.add_argument("--ca-clients", default=None,
                     help="CA clients PEM pour mTLS (ou DRAVE_CA_CLIENTS)")
    srv.add_argument("--crl", default=None,
                     help="CRL PEM de révocation, exige --ca-clients (ou DRAVE_CRL)")
    return ap


def _construire_requete(args: argparse.Namespace) -> dict | None:
    cmd = args.commande
    if cmd in ("sante", "version", "capacites"):
        return _requete(cmd, {})
    if cmd == "format":
        sf = args.sous_format
        if sf == "lire":
            p = {"surface": args.surface, "niveau": args.niveau}
            if args.format is not None:
                p["format"] = args.format
            if args.langue is not None:
                p["langue"] = args.langue
            return _requete("format.lire", p)
        if sf == "rendre":
            try:
                corps = json.loads(args.corps)
            except (json.JSONDecodeError, ValueError) as exc:
                print(f"corps JSON illisible : {exc}", file=sys.stderr)
                raise SystemExit(5) from exc
            return _requete("format.rendre", {"corps": corps, "format": args.format,
                                              "langue": args.langue})
        if sf == "miroir":
            p = {"surface": args.surface}
            if args.format is not None:
                p["format"] = args.format
            if args.langue is not None:
                p["langue"] = args.langue
            return _requete("format.miroir", p)
        if sf == "detecte":
            return _requete("format.detecte", {"surface": args.surface})
    if cmd == "action" and args.sous_action == "interpreter":
        p = {"surface": args.surface, "format": args.format}
        if args.domaine is not None:
            p["domaine"] = args.domaine
        return _requete("action.interpreter", p)
    if cmd == "module":
        if args.sous_module == "route":
            p = {k: v for k, v in (("format", args.format), ("action", args.action),
                                   ("domaine", args.domaine), ("regime", args.regime))
                 if v is not None}
            return _requete("module.route", p)
        if args.sous_module == "substituer":
            return _requete("module.substituer", {"a": args.a, "b": args.b})
    if cmd == "morpion":
        if args.sous_morpion == "lire":
            p = {"surface": args.surface, "niveau": args.niveau}
            if args.langue is not None:
                p["langue"] = args.langue
            return _requete("morpion.lire", p)
        try:
            etat = json.loads(args.etat)
        except (json.JSONDecodeError, ValueError) as exc:
            print(f"état JSON illisible : {exc}", file=sys.stderr)
            raise SystemExit(5) from exc
        if args.sous_morpion == "coup":
            coup = args.coup
            if coup.lstrip().startswith("{"):
                try:
                    coup = json.loads(coup)
                except (json.JSONDecodeError, ValueError) as exc:
                    print(f"coup JSON illisible : {exc}", file=sys.stderr)
                    raise SystemExit(5) from exc
            return _requete("morpion.coup", {"etat": etat, "coup": coup})
        if args.sous_morpion == "decision":
            return _requete("morpion.decision", {"etat": etat, "mode": args.mode,
                                                "graine": args.graine})
    if cmd == "maths":
        if args.sous_maths == "calculer":
            p = {"formule": args.formule}
            if args.variables is not None:
                try:
                    p["variables"] = json.loads(args.variables)
                except (json.JSONDecodeError, ValueError) as exc:
                    print(f"variables JSON illisibles : {exc}", file=sys.stderr)
                    raise SystemExit(5) from exc
            return _requete("maths.calculer", p)
        if args.sous_maths == "deriver":
            return _requete("maths.deriver", {"formule": args.formule,
                                             "variable": args.variable})
        if args.sous_maths == "resoudre":
            return _requete("maths.resoudre", {"equation": args.equation,
                                               "variable": args.variable})
    if cmd == "traduire":
        return _requete("traduire", {"texte": args.texte, "de": args.de,
                                     "vers": args.vers, "mode": args.mode})
    if cmd == "executeur" and args.sous_executeur == "executer":
        p: dict[str, Any] = {
            "action": _json_arg(args.action, "action"),
            "permissions": _liste(args.permission),
            "confirmation": bool(args.confirmation),
        }
        if args.etat is not None:
            p["etat"] = _json_arg(args.etat, "état")
        if args.budget is not None:
            p["budget"] = args.budget
        return _requete("executeur.executer", p)
    if cmd == "socle":
        ss = args.sous_socle
        if ss == "enregistrer":
            p = {"texte": args.texte}
            if args.langue is not None:
                p["langue"] = args.langue
            if args.source is not None:
                p["source"] = args.source
            return _requete("socle.enregistrer", p)
        if ss == "lire":
            return _requete("socle.lire", {"id": args.id})
        if ss == "decoder":
            if args.id is not None:
                return _requete("socle.decoder", {"objet": args.id})
            return _requete("socle.decoder", {"objet": _json_arg(args.objet, "objet")})
        if ss == "diff":
            return _requete("socle.diff", {"a": _json_arg(args.a, "a"),
                                           "b": _json_arg(args.b, "b")})
        if ss == "version":
            p = {}
            if args.dictionnaire is not None:
                p["dictionnaire"] = _json_arg(args.dictionnaire, "dictionnaire")
            return _requete("socle.version", p)
        if ss == "candidats":
            textes = (_json_arg(args.textes, "textes") if args.textes is not None
                      else _liste(args.texte))
            return _requete("socle.candidats", {"textes": textes})
    if cmd == "promotion":
        sp = args.sous_promotion
        textes = (_json_arg(args.textes, "textes") if args.textes is not None
                  else _liste(args.texte))
        if sp == "detecter":
            p = {"textes": textes}
            if args.min_contenus is not None:
                p["min_contenus"] = args.min_contenus
            return _requete("promotion.detecter", p)
        if sp == "promouvoir":
            p = {"textes": textes, "ecart": args.ecart,
                 "fait": _json_arg(args.fait, "fait")}
            if args.cible is not None:
                p["cible"] = args.cible
            if args.reference_git is not None:
                p["reference_git"] = args.reference_git
            if args.min_contenus is not None:
                p["min_contenus"] = args.min_contenus
            return _requete("promotion.promouvoir", p)
    if cmd == "session":
        ss = args.sous_session
        if ss == "creer":
            p = {"genre": args.genre, "permissions": _liste(args.permission),
                 "max_noeuds": args.max_noeuds}
            if args.ttl is not None:
                p["ttl_s"] = args.ttl
            if args.etat is not None:
                p["etat"] = _json_arg(args.etat, "état")
            return _requete("session.creer", p)
        if ss == "lister":
            return _requete("session.lister", {})
        if ss == "evenement":
            return _requete("session.evenement", {
                "session_id": args.session_id,
                "evenement": _json_arg(args.evenement, "événement")})
        if ss == "executer":
            p = {"session_id": args.session_id,
                 "action": _json_arg(args.action, "action")}
            if args.contexte is not None:
                p["contexte"] = _json_arg(args.contexte, "contexte")
            return _requete("session.executer", p)
        if ss == "annuler":
            return _requete("session.annuler", {
                "session_id": args.session_id, "execution_id": args.execution_id})
        if ss == "audit":
            return _requete("session.audit", {"session_id": args.session_id})
        if ss == "fermer":
            return _requete("session.fermer", {"session_id": args.session_id})
    if cmd == "exec":
        try:
            return json.loads(args.requete)
        except (json.JSONDecodeError, ValueError) as exc:
            print(f"requête JSON illisible : {exc}", file=sys.stderr)
            raise SystemExit(5) from exc
    if cmd == "interaction" and args.sous_interaction == "rejouer":
        try:
            evts = json.loads(args.evenements)
        except (json.JSONDecodeError, ValueError) as exc:
            print(f"événements JSON illisibles : {exc}", file=sys.stderr)
            raise SystemExit(5) from exc
        return _requete("interaction.rejouer", {"evenements": evts,
                                               "max_noeuds": args.max_noeuds})
    return None


def _reponse_comptes(commande: str, statut: str,
                     resultat: dict | None = None,
                     refus: dict | None = None) -> dict:
    return {"schema": C.SCHEMA_REPONSE, "version": 1, "commande": commande,
            "statut": statut, "resultat": resultat, "rsn": None,
            "refus": refus, "trace": [], "cout": {}}


def _executer_comptes(args: argparse.Namespace) -> int:
    sc = args.sous_comptes
    commande = f"comptes.{sc}"
    chemin = (getattr(args, "comptes_fichier", None)
              or os.environ.get("DRAVE_COMPTES") or None)
    if not chemin:
        print("option --comptes-fichier ou variable DRAVE_COMPTES requise",
              file=sys.stderr)
        return 5
    nom = getattr(args, "nom", None) or getattr(args, "nom_opt", None)
    try:
        store = CPT.ComptesStore(chemin=chemin)
        if sc == "creer":
            permissions = None
            if getattr(args, "permissions", None) is not None:
                permissions = _json_arg(args.permissions, "permissions")
            elif getattr(args, "permission", None) is not None:
                permissions = _liste(args.permission)
            res = store.creer(nom, role=args.role, permissions=permissions,
                              jeton=args.jeton)
            resultat = CPT.resultat_operation("creer", res)
        elif sc == "lister":
            resultat = CPT.resultat_operation("lister",
                                              comptes=store.lister())
        elif sc == "revoquer":
            resultat = CPT.resultat_operation("revoquer",
                                              store.revoquer(nom))
        elif sc == "reactiver":
            resultat = CPT.resultat_operation("reactiver",
                                              store.reactiver(nom))
        elif sc == "rotation":
            resultat = CPT.resultat_operation("rotation",
                                              store.rotation(nom))
        elif sc == "permissions":
            permissions = None
            if getattr(args, "permissions", None) is not None:
                permissions = _json_arg(args.permissions, "permissions")
            elif getattr(args, "permission", None) is not None:
                permissions = _liste(args.permission)
            resultat = CPT.resultat_operation(
                "permissions",
                store.permissions(nom, permissions=permissions,
                                  role=args.role))
        else:
            print(f"sous-commande comptes inconnue : {sc}", file=sys.stderr)
            return 5
    except CPT.Refus as exc:
        rep = _reponse_comptes(commande, "refus",
                               refus=exc.vers_dict())
        return _sortir(args, rep)
    rep = _reponse_comptes(commande, "ok", resultat=resultat)
    return _sortir(args, rep)


def _reponse_diagnostic() -> dict:
    d = DIAG.diagnostic()
    return {"schema": "drave.reponse", "version": 1, "commande": "diagnostic",
            "statut": "ok" if d["ok"] else "erreur", "resultat": d, "rsn": None,
            "refus": None, "trace": [], "cout": {}}


def _humain(reponse: dict) -> None:
    statut = reponse["statut"]
    if statut != "ok":
        refus = reponse.get("refus") or {}
        print(f"refus {refus.get('code', '?')} : {refus.get('message', '')}", file=sys.stderr)
        return
    res = reponse.get("resultat") or {}
    if str(reponse.get("commande", "")).startswith("comptes."):
        if res.get("comptes") is not None:
            for c in res["comptes"]:
                print(f"{c['nom']} · role={c['role']} · actif={c['actif']} · "
                      f"permissions={','.join(c['permissions'])}")
            if not res["comptes"]:
                print("comptes.lister : aucun compte")
        elif res.get("compte") is not None:
            c = res["compte"]
            ligne = (f"{c['nom']} · role={c['role']} · actif={c['actif']} · "
                     f"permissions={','.join(c['permissions'])}")
            if res.get("jeton") is not None:
                ligne += f" · jeton={res['jeton']}"
            print(ligne)
        else:
            print(f"{reponse['commande']} : ok")
        return
    if res.get("surface") is not None and res.get("operation") in ("rendre", "lire", "miroir"):
        if res.get("operation") == "rendre":
            print(res["surface"], end="")
        else:
            print(f"{res.get('operation')} · format={res.get('format')} · "
                  f"ok={res.get('ok')} · empreinte={res.get('empreinte')}")
    elif res.get("corps"):
        print(f"{res.get('capacite') or res.get('schema')} · empreinte={res.get('empreinte')}")
    elif res.get("texte_cible") is not None:
        print(res["texte_cible"])
    elif res.get("decision") is not None:
        print(f"decision={res['decision'].get('coup')} · methode={res['decision'].get('methode')}")
    elif res.get("resultat") is not None and isinstance(res.get("resultat"), dict):
        print(f"{res.get('operation')} : {res['resultat']}")
    else:
        print(f"{reponse['commande']} : ok")


def _sortir(args: argparse.Namespace, reponse: dict) -> int:
    if getattr(args, "json", False):
        print(json.dumps(reponse, ensure_ascii=False, indent=1))
    else:
        _humain(reponse)
    return C.code_console(reponse)


def _executer(args: argparse.Namespace) -> int:
    if getattr(args, "version", False):
        print(f"drave-interactions {C.VERSION}")
        return 0
    if not getattr(args, "commande", None):
        print("commande attendue (voir --help)", file=sys.stderr)
        return 5
    if args.commande == "shell":
        return shell(json_mode=bool(getattr(args, "json", False)))
    if args.commande == "comptes":
        return _executer_comptes(args)
    if args.commande == "serve":
        from tools.interfaces import serveur as S
        hotes = S._decouper_hotes(getattr(args, "hotes", None))
        S.servir(args.hote, args.port, jeton=args.jeton,
                 limite_requetes=args.limite_requetes, fenetre_s=args.fenetre,
                 socle_path=args.socle, sessions_path=args.sessions,
                 jetons_fichier=args.jetons_fichier, cert=args.cert, cle=args.cle,
                 hotes_supplementaires=hotes,
                 comptes_fichier=getattr(args, "comptes_fichier", None),
                 ca_clients=getattr(args, "ca_clients", None),
                 crl=getattr(args, "crl", None))
        return 0
    if args.commande == "diagnostic":
        return _sortir(args, _reponse_diagnostic())
    req = _construire_requete(args)
    rep = C.executer(req)
    return _sortir(args, rep)


def shell(json_mode: bool = False) -> int:
    """REPL minimale : lit des lignes, les route vers le même parseur."""
    parseur = construire_parseur()
    interactif = sys.stdin.isatty()
    if interactif:
        print("drave-interactions — tapez `aide`, `sante` ou `quitter`.")
    while True:
        try:
            ligne = input("drave> ") if interactif else sys.stdin.readline()
        except EOFError:
            break
        if not ligne:
            break
        ligne = ligne.strip()
        if not ligne:
            continue
        try:
            jetons = shlex.split(ligne)
        except ValueError as exc:
            print(f"ligne illisible : {exc}", file=sys.stderr)
            continue
        if not jetons:
            continue
        if jetons[0] in ("quitter", "exit", "q"):
            break
        if jetons[0] in ("aide", "help"):
            print("commandes : sante, version, capacites, format lire|rendre|miroir|detecte, "
                  "action interpreter, module route|substituer, interaction rejouer, "
                  "morpion lire|coup|decision, maths calculer|deriver|resoudre, traduire, "
                  "executeur executer, socle enregistrer|lire|decoder|diff|version|candidats, "
                  "promotion detecter|promouvoir, "
                  "session creer|lister|evenement|executer|annuler|audit|fermer, "
                  "comptes creer|lister|revoquer|reactiver|rotation|permissions, "
                  "exec, quitter")
            continue
        try:
            args = parseur.parse_args(jetons)
        except SystemExit as exc:
            if exc.code not in (0, 5):
                print(f"erreur d'usage (code {exc.code})", file=sys.stderr)
            continue
        if args.commande in ("shell", "serve"):
            print("commande indisponible dans le shell", file=sys.stderr)
            continue
        if json_mode:
            print(f"  [json] {ligne}", file=sys.stderr)
        if args.commande == "diagnostic":
            _sortir(args, _reponse_diagnostic())
            continue
        if args.commande == "comptes":
            try:
                _executer_comptes(args)
            except SystemExit as exc:
                if exc.code not in (0, 5):
                    print(f"erreur d'usage (code {exc.code})", file=sys.stderr)
            continue
        try:
            req = _construire_requete(args)
        except SystemExit as exc:
            if exc.code not in (0, 5):
                print(f"erreur d'usage (code {exc.code})", file=sys.stderr)
            continue
        rep = C.executer(req)
        _sortir(args, rep)
    return 0


def main(argv: list[str] | None = None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    parseur = construire_parseur()
    args = parseur.parse_args(sys.argv[1:] if argv is None else argv)
    return _executer(args)


if __name__ == "__main__":
    raise SystemExit(main())
