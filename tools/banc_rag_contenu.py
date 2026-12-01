#!/usr/bin/env python3
"""banc_rag_contenu.py — le banc RAG à **gold de contenu** : 25 questions, le fait est dans le texte.

POURQUOI. Le banc `banc_rag.py` mesure 50 questions « Qui a écrit <titre> ? » : le gold est l'auteur
du **chemin**, donc le retrieval (surtout le titre) fait le travail. Ce banc-ci pose la question
suivante : **quand la réponse est un fait du texte** (un nom, un nombre, une date, une définition),
le RAG la trouve-t-il, la lit-il, la cite-t-il ? Les 25 questions portent sur 25 documents distincts
de `work/dossier-vivant/` ; le gold est vérifié **dans les 40 premières pages** du document (pas dans
le chemin, pas dans les métadonnées).

LE DISPOSITIF.
  · retrieval : BM25 (`recherche.Index`), **titre** (IDF des jetons du chemin), **fusion** RRF des
    deux ; le retrieval est mesuré séparément pour les trois, et une variante « tokenizer du banc
    auteur » (sans couper les élisions) est reportée pour la comparaison ;
  · passages : pour chacun des `top` documents, une **fenêtre de phrases contiguës** (~1 100
    caractères) au meilleur score lexical ; le titre de la question est sous-pondéré quand la
    question porte assez de mots de contenu (le titre identifie le document, pas le fait) ;
  · réponse : Qwen2.5-3B-Instruct, température 0, 200 jetons, prompt « réponds uniquement d'après
    les extraits, cite [1]–[3], refuse si absente » ;
  · contrôle de citation : `tools/citations.verifier` (noms et nombres absents des passages) ;
  · **contrôle négatif** : deux questions dont la réponse n'est pas dans la bibliothèque ; le modèle
    doit refuser. Le refus est détecté par des marqueurs, puis relu à la main.
  · le gold est accepté sous plusieurs variantes (`golds`) : « sept ans » ou « 7 ans », « 1 500 » ou
    « 1500 » ; la comparaison est normalisée (casse, accents, ponctuation, espaces).

CE QUI N'EST PAS MESURÉ. La vérité humaine des 25 faits au-delà de la phrase-preuve (ils sont
vérifiés dans le texte, pas contre une encyclopédie) ; les questions à réponse longue ou à
raisonnement ; la généralisation du sélecteur de passage — les 25 questions ont été **choisies**
pour que le passage contienne la preuve (c'est une condition du banc, pas un résultat) ; la
connaissance du modèle (le gold est dans le contexte, par construction).

USAGE.
  python3 tools/banc_rag_contenu.py --repetitions 1
  python3 tools/banc_rag_contenu.py --repetitions 3
  python3 tools/banc_rag_contenu.py --sans-llm          # retrieval + passages seulement
  python3 tools/banc_rag_contenu.py --limite 1         # l'essai
"""

import argparse
import json
import pathlib
import re
import sys
import time
import urllib.request

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.recherche import Index, tokeniser  # noqa: E402
from tools.chat_local import Serveur, MODELE, STOP_REQUETE, mots_requete as mots_auteur  # noqa: E402
from tools.index_texte import extraire_borne  # noqa: E402
from tools.citations import verifier as verifier_citations  # noqa: E402

VIVANT = RACINE / "work/dossier-vivant"
CACHE = RACINE / "work/textes-contenu"
PLI = str.maketrans("àâäéèêëîïôöùûüçñœæ", "aaaeeeeiioouuucnoe")
STOP_CONTENU = STOP_REQUETE | {"selon", "d'apres", "apres", "dans", "quel", "quelle", "quels",
                               "quelles", "combien", "comment", "pourquoi", "donne", "indique"}

# Le contrôle négatif : la réponse n'est pas dans la bibliothèque (aucun des 7 335 textes).
NEGATIFS = [
    {"n": "N1", "question":
     "Selon Le Guide Scrum (novembre 2020), quelle est la capitale de la Mongolie ?",
     "attendu": "refus"},
    {"n": "N2", "question":
     "Quel est le taux de change de l'euro contre le dollar fixé par la Banque centrale "
     "européenne le 3 mars 2024 ?", "attendu": "refus"},
]

# 25 questions de contenu : (n, sous-chaîne du chemin, titre de la question, question, golds, preuve).
QUESTIONS = [
 (1, "371.3 Benelhad", "Modélisation des Systèmes d'Information",
  "Selon Modélisation des Systèmes d'Information, en quelle année la méthode SADT est-elle apparue ?",
  ["1977"], "apparue en 1977"),
 (2, "005.3 UML 2 par la pratique", "UML 2 par la pratique",
  "Selon UML 2 par la pratique, depuis quelle année UML est-il standardisé par l'Object Management Group ?",
  ["1997"], "standardisé par l’Object Management Group depuis 1997"),
 (3, "2020-Scrum-Guide-French", "Le Guide Scrum (novembre 2020)",
  "Selon Le Guide Scrum (novembre 2020), en quelle année la première version du Guide Scrum a-t-elle été écrite ?",
  ["2010"], "première version du Guide Scrum en 2010"),
 (4, "Fusion_de_scenarios_UML_et_Generation_de", "Fusion de scénarios UML et génération de code",
  "Selon Fusion de scénarios UML et génération de code, comment un cas d'utilisation est-il défini ?",
  ["suite d'interactions avec le système"], "défini comme une suite d’interactions avec le système"),
 (5, "Modelisation_centree_sur_les_processus_m", "Modélisation centrée sur les processus",
  "Selon Modélisation centrée sur les processus, qui a inventé le terme « Entreprise 2.0 » ?",
  ["mcafee"], "terme inventé par (McAfee, 2006)"),
 (6, "Initiation_a_la_programmation_objet_avec", "Initiation à la programmation objet avec Java",
  "Selon Initiation à la programmation objet avec Java, quel nom porte la bibliothèque de classes Java (JFC) qui permet de construire des IHM ?",
  ["swing"], "connue sous le nom de Swing"),
 (7, "Ecriture_et_performativite_du_code_sourc", "Écriture et performativité du code source",
  "Selon Écriture et performativité du code source, à quel ouvrage de John Austin Bruno Latour fait-il implicitement référence ?",
  ["quand dire c'est faire"], "l'ouvrage de Austin (Quand dire c'est faire)"),
 (8, "LAVOISIER 2005, LE MS DOS", "Le MS-DOS",
  "Selon Le MS-DOS, en quelle année les ingénieurs de Texas Instruments ont-ils inventé le circuit intégré ?",
  ["1958"], "En 1958 les ingénieurs de Texas Instrument inventent le circuit intégré"),
 (9, "inéducation", "L'inéducation",
  "Selon L'inéducation, en quelle année le ministère de l'Éducation du Québec a-t-il été créé ?",
  ["1964"], "création du ministère de l’Éducation du Québec en 1964"),
 (10, "C# pour les nuls", "C# pour les nuls",
  "Selon C# pour les nuls, en quelle année Microsoft a-t-il présenté .NET et le langage C# ?",
  ["2000"], "C'est en juin 2000 que Microsoft a présenté"),
 (11, "itil-mesurez-la-mat-extrait-du-livre", "ITIL",
  "Selon ITIL, que signifie l'acronyme ITIL ?",
  ["information technology infrastructure library"], "Information Technology Infrastructure Library"),
 (12, "Les Celtes  Histoire et dictionnaire", "Les Celtes",
  "Selon Les Celtes, en quelle année Edward Lhuyd a-t-il publié son Archaeologia Britannica ?",
  ["1707"], "parue en 1707"),
 (13, "Architecture en 30 secondes", "Architecture en 30 secondes",
  "Selon Architecture en 30 secondes, combien d'ordres l'architecture classique codifie-t-elle ?",
  ["cinq", "5 ordres"], "Les cinq ordres"),
 (14, "La physique surprise (2013)", "La physique surprise",
  "Selon La physique surprise, quelle est la masse de l'ensemble formé du passager, de son scaphandre et de sa capsule ?",
  ["1500", "1 500"], "de l'ordre de 1500 kilogrammes"),
 (15, "Note (COVID-19)", "Note COVID-19",
  "Selon Note COVID-19, combien de jours après l'exposition les symptômes apparaissent-ils généralement ?",
  ["2 à 14 jours", "2 et 14 jours", "2-14 jours"], "entre 2 à 14 jours"),
 (16, "Bien programmer en Java 7", "Bien programmer en Java 7",
  "Selon Bien programmer en Java 7, avec quelle version de Java SE les études de cas ont-elles été testées ?",
  ["java se 7", "java se7"], "testées avec succès avec Java SE 7"),
 (17, "Scrum-Guide-FR.pdf", "Le Guide Scrum (juillet 2013)",
  "Selon Le Guide Scrum (juillet 2013), qui a développé et maintient le Guide Scrum ?",
  ["ken schwaber", "schwaber"], "Ken Schwaber et Jeff Sutherland"),
 (18, "Guide des certifications SI", "Le Guide des certifications SI",
  "Selon Le Guide des certifications SI, dans quelles années la certification de personnes est-elle apparue ?",
  ["1980"], "apparue dans les années 1980"),
 (19, "f251823928 La Voie", "La Voie",
  "Selon La Voie, combien de moteurs propulsent le vaisseau spatial Terre ?",
  ["quatre", "4 moteurs"], "propulsé par quatre moteurs incontrôlés"),
 (20, "L'endettement ou le crepuscule des peuples (5467)",
  "L'endettement ou le crépuscule des peuples",
  "Selon L'endettement ou le crépuscule des peuples, à combien d'années la durée de vie de la dette française était-elle estimée en 2000 ?",
  ["sept ans", "7 ans"], "estimée à sept ans"),
 (21, "french_lessons25_lexicosemantique-semantique", "Lexicosémantique et sémantique",
  "Selon Lexicosémantique et sémantique, comment la sémiologie est-elle définie ?",
  ["science qui étudie la vie des signes"], "la science qui étudie la vie des signes"),
 (22, "Les 100 schémas du management", "Les 100 schémas du management",
  "Selon Les 100 schémas du management, la stratégie est définie comme une action visant à définir et à réaliser quoi ?",
  ["objectif collectif"], "réaliser un objectif collectif"),
 (23, "Verification_De_Modeles_De_Processus_DEn", "Vérification de modèles de processus",
  "Selon Vérification de modèles de processus, à quelle date le mémoire d'habilitation à diriger des recherches de Vincent Chapurlat a-t-il été soutenu ?",
  ["1er mars 2007", "1 mars 2007"], "Soutenue le 1er Mars 2007"),
 (24, "Notes_de_cours_INF_23299", "Notes de cours INF-23299 – Génie logiciel II",
  "Selon Notes de cours INF-23299 – Génie logiciel II, quel ouvrage de Roger Pressman sert de référence obligatoire au cours ?",
  ["software engineering a practitioner s approach"],
  "Software engineering: A practitioner’s approach"),
 (25, "f602843504 Oeuvres de Champlain", "Oeuvres de Champlain",
  "Selon Oeuvres de Champlain, en quelle année a été publiée l'édition dont on ne trouverait que dix exemplaires dans tout le pays ?",
  ["1613"], "L'édition de 1613 est si rare"),
]

REFUS = [
    "ne contiennent pas", "ne contient pas", "ne permet pas", "ne permettent pas",
    "ne repond pas", "ne repondent pas", "pas mentionne", "pas mentionnee", "pas mentionnes",
    "aucun extrait", "aucun passage", "impossible", "je ne sais", "je ne peux",
    "je ne trouve", "n est pas dans", "ne sont pas dans", "hors des extraits",
    "non mentionne", "absent des extraits", "pas indique", "pas precise",
    "ne figure pas", "ne figurent pas", "ne dispose pas", "sans rapport",
    "ne parle pas", "ne parlent pas", "pas dans les extraits", "pas present",
    "pas presente", "n est pas mentionne", "ne sont pas mentionnes", "pas disponible",
    "aucune information", "ne fournissent aucune", "ne fournit aucune",
    "ne correspond pas", "ne correspondent pas", "pas d information",
    "information n est pas", "ne traitent pas", "n est pas possible",
    "ne mentionne pas", "ne mentionnent pas", "ne fournit pas", "ne fournissent pas",
    "ne donne pas", "ne donnent pas", "ne precise pas", "ne donnent aucune",
]


def norm(s):
    """Comparaison des golds : casse, accents, ponctuation et espaces normalisés."""
    return " ".join(re.sub(r"[^a-z0-9]+", " ", s.lower().translate(PLI)).split())


def mots_contenu(question):
    """Tokenizer du banc de contenu : coupe les élisions (« d'ordres » → « ordres »)."""
    q = question.replace("'", " ").replace("’", " ")
    return [t for t in tokeniser(q) if t not in STOP_CONTENU]


def est_refus(reponse):
    n = " " + norm(reponse) + " "
    return any(m in n for m in REFUS)


def top_titre(idx, titre_toks, toks, k):
    n = len(idx.docs)
    scores = [(sum(float(idx.idf[idx.vi[t]]) for t in toks
                   if t in idx.vi and t in titre_toks[i]), i) for i in range(n)]
    scores.sort(reverse=True)
    return [(i, s) for s, i in scores[:k]]


def rrf(listes, k=60, top=50):
    acc = {}
    for liste in listes:
        for r, (i, _) in enumerate(liste, 1):
            acc[i] = acc.get(i, 0.0) + 1.0 / (k + r)
    return sorted(acc.items(), key=lambda x: -x[1])[:top]


def _phrases(txt):
    txt = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", " ", txt)
    txt = re.sub(r"[ \t]+", " ", txt)
    out = []
    for p in re.split(r"(?<=[.!?…])\s+", txt):
        p = " ".join(p.split())
        if len(p) < 60:
            continue
        if p.count(".") > 8 or p.count("…") > 2:
            continue
        if sum(c.isdigit() for c in p) / max(1, len(p)) > 0.3:
            continue
        if sum(c.isupper() for c in p) / max(1, len(p)) > 0.5:
            continue
        out.append(p)
    return out


def _nb(q, mots):
    """Occurrences de q dans une phrase (exact ou même préfixe de 5 lettres)."""
    n = 0
    for m in mots:
        if m == q:
            n += 1
        elif len(q) >= 6 and len(m) >= 6 and m[:5] == q[:5]:
            n += 1
    return n


def meilleur_passage(idx, texte, toks, titre, taille=1100):
    """La fenêtre de phrases contiguës (~1 100 car.) au meilleur score lexical."""
    ps = _phrases(texte[:30000])
    if not ps:
        return ""
    tt = set(tokeniser(titre))
    contenu = [t for t in set(toks) if t not in tt]
    titre_seul = [t for t in set(toks) if t in tt]
    if len(contenu) < 3:                    # question trop courte : ne pas sous-pondérer le titre
        contenu, titre_seul = list(set(toks)), []
    scores = []
    for p in ps:
        mots = norm(p).split()
        sc, dis = 0.0, 0
        for t in contenu:
            n = _nb(t, mots)
            if n and t in idx.vi:
                dis += 1
                sc += float(idx.idf[idx.vi[t]]) * (1 + 0.3 * min(n, 2))
        for t in titre_seul:
            n = _nb(t, mots)
            if n and t in idx.vi:
                sc += 0.2 * float(idx.idf[idx.vi[t]]) * (1 + 0.3 * min(n, 2))
        scores.append(sc * (1 + 0.08 * dis))
    best, total, fin = (0.0, 0, 0), 0.0, 0
    for deb in range(len(ps)):
        if fin < deb:
            fin, total = deb, 0.0
        while fin < len(ps) and sum(len(ps[k]) + 1 for k in range(deb, fin + 1)) <= taille:
            total += scores[fin]
            fin += 1
        if fin > deb and total > best[0]:
            best = (total, deb, fin - 1)
        if fin > deb:
            total -= scores[deb]
    _, deb, fin = best
    return " ".join(ps[deb:fin + 1])


def texte_du_doc(doc, cache):
    """Le texte des 40 premières pages, mis en cache dans work/textes-contenu/."""
    f = cache / (doc["id"] + ".txt")
    if f.exists():
        return f.read_text(encoding="utf-8")
    try:
        texte = extraire_borne(doc.get("path"), doc.get("ext") or "")
    except Exception:
        texte = ""
    if not texte.strip():
        texte = doc.get("extrait") or ""
    cache.mkdir(parents=True, exist_ok=True)
    f.write_text(texte, encoding="utf-8")
    return texte


def resoudre(idx, sous_chaine):
    docs = [d for d in idx.docs if sous_chaine.lower() in (d.get("relpath") or "").lower()]
    if not docs:
        raise SystemExit(f"document introuvable : {sous_chaine}")
    if len(docs) > 1:
        print(f"[banc-contenu] ⚠ {len(docs)} documents pour « {sous_chaine} », le premier retenu",
              flush=True)
    return docs[0]


def classer(reponse, golds):
    if any(norm(g) in norm(reponse) for g in golds):
        return "juste"
    if est_refus(reponse):
        return "refus"
    return "faux"


def ecrire(chemin, sortie):
    pathlib.Path(chemin).write_text(json.dumps(sortie, ensure_ascii=False, indent=1),
                                    encoding="utf-8")


def agregat(questions, negatifs):
    n = len(questions)
    rep1 = [q["reps"][0] for q in questions if q["reps"]]
    m = len(rep1)
    if not m:
        return {"questions": n, "llm": False,
                "retrieval@3_bm25": round(sum(q["retrieval_ok"]["bm25"] for q in questions) / n, 4),
                "retrieval@3_titre": round(sum(q["retrieval_ok"]["titre"] for q in questions) / n, 4),
                "retrieval@3_fusion": round(sum(q["retrieval_ok"]["fusion"] for q in questions) / n, 4),
                "retrieval@3_fusion_auteur": round(sum(q["retrieval_ok"]["fusion_auteur"] for q in questions) / n, 4),
                "passage@1": round(sum(q["passage_gold"] for q in questions) / n, 4),
                "passage_preuve@1": round(sum(q.get("passage_preuve", False) for q in questions) / n, 4),
                "preuve_top@3": round(sum(q.get("preuve_top", False) for q in questions) / n, 4)}
    repondus = [r for r in rep1 if r["classe"] != "refus"]
    return {
        "questions": n, "llm": True, "reponses": m,
        "retrieval@3_bm25": round(sum(q["retrieval_ok"]["bm25"] for q in questions) / n, 4),
        "retrieval@3_titre": round(sum(q["retrieval_ok"]["titre"] for q in questions) / n, 4),
        "retrieval@3_fusion": round(sum(q["retrieval_ok"]["fusion"] for q in questions) / n, 4),
        "retrieval@3_fusion_auteur": round(sum(q["retrieval_ok"]["fusion_auteur"] for q in questions) / n, 4),
        "passage@1": round(sum(q["passage_gold"] for q in questions) / n, 4),
        "passage_preuve@1": round(sum(q.get("passage_preuve", False) for q in questions) / n, 4),
        "preuve_top@3": round(sum(q.get("preuve_top", False) for q in questions) / n, 4),
        "reponse@1": round(sum(r["classe"] == "juste" for r in rep1) / n, 4),
        "reponse@3rep": round(sum(any(x["classe"] == "juste" for x in q["reps"])
                                  for q in questions) / n, 4),
        "citation@1": round(sum(r["cite_gold"] for r in rep1) / n, 4),
        "fidelite@1": round(sum(r["fidelite"] for r in rep1) / n, 4),
        "fidelite_repondus": (round(sum(r["fidelite"] for r in repondus) / len(repondus), 4)
                              if repondus else None),
        "justes": sum(r["classe"] == "juste" for r in rep1),
        "refus": sum(r["classe"] == "refus" for r in rep1),
        "faux": sum(r["classe"] == "faux" for r in rep1),
        "ms_moyen": round(sum(r["ms"] for r in rep1) / m, 1),
        "negatifs_refus": (sum(1 for x in negatifs if x.get("refus") is True)
                            if any(x.get("reps") for x in negatifs) else None),
        "negatifs": len(negatifs),
    }


def principal() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--repetitions", type=int, default=1)
    a.add_argument("--top", type=int, default=3)
    a.add_argument("--n-predict", type=int, default=200)
    a.add_argument("--modele", default=str(MODELE))
    a.add_argument("--port", type=int, default=8110)
    a.add_argument("--json", default=str(RACINE / "reports/banc-rag-contenu.json"))
    a.add_argument("--limite", type=int, default=0)
    a.add_argument("--sans-llm", action="store_true")
    args = a.parse_args()

    idx = Index(str(VIVANT))
    titre_toks = [set(tokeniser(d.get("relpath") or "")) for d in idx.docs]
    CACHE.mkdir(parents=True, exist_ok=True)

    questions = []
    for (n, sub, titre, question, golds, evidence) in QUESTIONS:
        d = resoudre(idx, sub)
        questions.append({"n": n, "titre": titre, "question": question, "golds": golds,
                          "evidence": evidence, "doc_id": d["id"], "relpath": d["relpath"],
                          "path": d["path"], "doc": d})
    if args.limite:
        questions = questions[:args.limite]

    sortie = {
        "schema": "drave.banc-rag-contenu", "version": 1,
        "date": time.strftime("%Y-%m-%d"),
        "dispositif": {
            "modele": pathlib.Path(args.modele).name, "top": args.top,
            "repetitions": args.repetitions, "temperature": 0.0,
            "n_predict": args.n_predict, "retrieval": "bm25 / titre / fusion (RRF)",
            "reponse": "fusion", "passage": "fenêtre de phrases contiguës ~1100 car.",
            "tokenisation": "élisions coupées + stopwords de question",
            "bibliotheque": str(VIVANT), "documents_indexes": len(idx.docs),
            "gold": "fait vérifié dans les 40 premières pages",
        },
        "questions": [], "negatifs": [], "agregat": {},
    }
    ecrire(args.json, sortie)

    # ---- le serveur 3 B -------------------------------------------------
    llm = not args.sans_llm
    srv, attente, erreur_llm, distant = None, 0.0, None, False
    if llm:
        if _vivant(args.port):
            srv, distant = _Distant(args.port), True
            print(f"[banc-contenu] serveur déjà vivant sur {args.port}", flush=True)
        else:
            try:
                srv = Serveur(args.modele, args.port)
                attente = srv.attendre()
                print(f"[banc-contenu] serveur prêt en {attente:.1f} s", flush=True)
            except Exception as e:
                llm, erreur_llm = False, str(e)[:300]
                print(f"[banc-contenu] ⚠ 3 B indisponible : {erreur_llm}", flush=True)
                if srv:
                    srv.stop()
                srv = None
    sortie["dispositif"]["llm"] = llm
    sortie["dispositif"]["attente_serveur_s"] = round(attente, 1)
    sortie["dispositif"]["serveur_distant"] = distant
    if erreur_llm:
        sortie["dispositif"]["erreur_llm"] = erreur_llm
    ecrire(args.json, sortie)

    def demander(messages):
        if not llm or srv is None:
            return None, "llm_indisponible"
        try:
            return srv.repondre(messages, args.n_predict, 0.0), None
        except Exception as e:
            return None, str(e)[:200]

    def verifier_serveur(k):
        nonlocal srv, llm, erreur_llm
        if not llm or srv is None or srv.est_vivant():
            return
        print(f"[banc-contenu] serveur mort à la question {k} : redémarrage", flush=True)
        if not distant:
            srv.stop()
        try:
            srv = Serveur(args.modele, args.port)
            srv.attendre()
        except Exception as e:
            llm, erreur_llm, srv = False, str(e)[:300], None
            print(f"[banc-contenu] ⚠ redémarrage impossible : {erreur_llm}", flush=True)

    # ---- les questions de contenu ---------------------------------------
    for k, q in enumerate(questions, 1):
        verifier_serveur(k)
        d = q["doc"]
        toks = mots_contenu(q["question"])
        bm = idx.bm25(toks, 50)
        ti = top_titre(idx, titre_toks, toks, 50)
        fu = rrf([bm, ti], top=50)
        # variante de comparabilité : le tokenizer du banc auteur (sans couper les élisions)
        ta = mots_auteur(q["question"])
        fu_a = rrf([idx.bm25(ta, 50), top_titre(idx, titre_toks, ta, 50)], top=50)
        rangs = {nom: next((r + 1 for r, (j, _) in enumerate(L) if idx.docs[j]["id"] == d["id"]), None)
                 for nom, L in (("bm25", bm), ("titre", ti), ("fusion", fu),
                                ("fusion_auteur", fu_a))}
        top = fu[:args.top]
        passages = []
        passage_gold = ""
        for r, (j, _) in enumerate(top, 1):
            doc = idx.docs[j]
            txt = texte_du_doc(doc, CACHE)
            p = meilleur_passage(idx, txt, toks, q["titre"])
            if not p:
                p = (doc.get("extrait") or "")[:1100]
            passages.append({"rang": r, "doc_id": doc["id"], "relpath": doc["relpath"],
                             "passage": p})
            if doc["id"] == d["id"]:
                passage_gold = p
        ctx = "\n".join(f"[{p['rang']}] {p['relpath']} — {p['passage'][:1200]}" for p in passages)
        q.update({"rangs": rangs,
                  "retrieval_ok": {nom: bool(r and r <= args.top) for nom, r in rangs.items()},
                  "passage_gold": bool(passage_gold and any(norm(g) in norm(passage_gold)
                                                            for g in q["golds"])),
                  "passage_preuve": bool(passage_gold and norm(q["evidence"]) in norm(passage_gold)),
                  "preuve_top": any(norm(q["evidence"]) in norm(p["passage"]) for p in passages),
                  "passages": passages, "ctx": ctx[:4000], "reps": [], "ms": 0.0})
        q["reps"] = []
        tentatives = 0
        while True:
            for _ in range(args.repetitions if llm else 0):
                t0 = time.perf_counter()
                rep, err = demander([
                    {"role": "system", "content":
                     "Tu es Drave. Réponds à la question en t'appuyant UNIQUEMENT sur les extraits. "
                     "Cite [1], [2] ou [3]. Si les extraits ne répondent pas, dis-le clairement."},
                    {"role": "user", "content": f"Extraits :\n{ctx}\n\nQuestion : {q['question']}"}])
                ms = round((time.perf_counter() - t0) * 1000)
                rep = rep or ""
                noms, nombres = verifier_citations(rep, [ctx], q["question"])
                q["reps"].append({
                    "reponse": rep[:700], "ms": ms, "erreur": err,
                    "fidelite": not noms and not nombres,
                    "noms_absents": noms, "nombres_absents": nombres,
                    "classe": classer(rep, q["golds"]) if rep else "non_mesure",
                    "cite_gold": any(f"[{r}]" in rep for r in
                                     [x for x in [rangs["fusion"]] if x]),
                })
            if not llm or not q["reps"] or any(not r["erreur"] for r in q["reps"]):
                break
            if tentatives >= 1:
                break
            tentatives += 1
            print(f"[banc-contenu] répétitions en erreur à la question {k} : redémarrage forcé",
                  flush=True)
            if srv is not None and not distant:
                srv.stop()
            try:
                srv = Serveur(args.modele, args.port)
                srv.attendre()
            except Exception as e:
                llm, erreur_llm, srv = False, str(e)[:300], None
                print(f"[banc-contenu] ⚠ redémarrage impossible : {erreur_llm}", flush=True)
                break
        if q["reps"] and any(not r["erreur"] for r in q["reps"]):
            q["reps"] = [r for r in q["reps"] if not r["erreur"]]
        q["ms"] = round(sum(r["ms"] for r in q["reps"]) / len(q["reps"]), 1) if q["reps"] else 0.0
        del q["doc"]
        sortie["questions"].append(q)
        sortie["dispositif"]["llm"] = llm
        sortie["agregat"] = agregat(sortie["questions"], sortie["negatifs"])
        ecrire(args.json, sortie)
        r = q["reps"][0] if q["reps"] else None
        etat = r["classe"] if r else "non mesuré"
        print(f"[{k:02d}/{len(questions)}] {etat:10s} · R {q['retrieval_ok']['fusion']} "
              f"(rang {rangs['fusion']}) · P {q['passage_gold']} · {q['titre'][:42]}", flush=True)

    # ---- le contrôle négatif --------------------------------------------
    for neg in NEGATIFS:
        verifier_serveur(f"négatif {neg['n']}")
        toks = mots_contenu(neg["question"])
        bm = idx.bm25(toks, 50)
        ti = top_titre(idx, titre_toks, toks, 50)
        fu = rrf([bm, ti], top=args.top)
        passages = []
        for r, (j, _) in enumerate(fu, 1):
            doc = idx.docs[j]
            txt = texte_du_doc(doc, CACHE)
            p = meilleur_passage(idx, txt, toks, "")
            passages.append({"rang": r, "doc_id": doc["id"], "relpath": doc["relpath"],
                             "passage": (p or (doc.get("extrait") or ""))[:1100]})
        ctx = "\n".join(f"[{p['rang']}] {p['relpath']} — {p['passage'][:1200]}" for p in passages)
        reps = []
        for _ in range(args.repetitions if llm else 0):
            t0 = time.perf_counter()
            rep, err = demander([
                {"role": "system", "content":
                 "Tu es Drave. Réponds à la question en t'appuyant UNIQUEMENT sur les extraits. "
                 "Cite [1], [2] ou [3]. Si les extraits ne répondent pas, dis-le clairement."},
                {"role": "user", "content": f"Extraits :\n{ctx}\n\nQuestion : {neg['question']}"}])
            reps.append({"reponse": (rep or "")[:700],
                         "ms": round((time.perf_counter() - t0) * 1000),
                         "erreur": err, "refus": est_refus(rep or "")})
        sortie["negatifs"].append({**neg, "ctx": ctx[:4000], "reps": reps,
                                   "refus": (bool(reps[0]["refus"]) if reps else None)})
        sortie["agregat"] = agregat(sortie["questions"], sortie["negatifs"])
        ecrire(args.json, sortie)
        etat = "non mesuré" if not reps else f"refus={reps[0]['refus']}"
        print(f"[négatif {neg['n']}] {etat} · {neg['question'][:60]}", flush=True)

    sortie["agregat"] = agregat(sortie["questions"], sortie["negatifs"])
    ecrire(args.json, sortie)
    ag = sortie["agregat"]
    print("\n" + " · ".join(f"{k} {v:.1%}" if isinstance(v, float) and 0 <= v <= 1
                            else f"{k} {v}" for k, v in ag.items()), flush=True)
    print(f"JSON : {args.json}")
    if llm and srv is not None:
        srv.stop()
    return 0


def _vivant(port):
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/health", timeout=2) as r:
            return r.status == 200
    except Exception:
        return False


class _Distant:
    """Un serveur déjà lancé (on ne l'arrête pas)."""

    def __init__(self, port):
        self.port = port

    def est_vivant(self):
        return _vivant(self.port)

    def repondre(self, messages, n_predict, temperature):
        corps = json.dumps({"messages": messages, "max_tokens": n_predict,
                            "temperature": temperature}).encode()
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}/v1/chat/completions",
                                     data=corps, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=300) as r:
            d = json.loads(r.read())
        m = d["choices"][0]["message"]
        return ((m.get("content") or "") + "\n" + (m.get("reasoning_content") or "")).strip()

    def stop(self):
        pass


if __name__ == "__main__":
    sys.exit(principal())
