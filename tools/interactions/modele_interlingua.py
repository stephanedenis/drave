"""modele_interlingua.py — C4 : baseline modèle natif sur l'interlingua (numpy).

Quatre blocs mesurés, tous sur des features **neutres** (jamais de méta-format, jamais de label) :

1. **Encodeur** surface/format -> classe sémantique : `formats.lire` (corps neutre) ->
   sac de mots `sondes.features_texte(aplatir(corps))` -> régression softmax numpy.
   Split 5 folds C3 disjoints (train/dev/test), 3 seeds, A/B honnête contre Naïve Bayes.
2. **Décodeur** objet neutre -> surface : baseline **symbolique** déterministe
   `formats.rendre` sur le corps neutre de l'objet. Aucune prétention neuronale.
3. **Interpréteur d'action** requête -> capacité : features neutres = sac de mots de la
   surface (sans le format), classifieur numpy, split C3 disjoint par action. A/B contre
   `actions.interpreter` (le classique gagne : négatif structurel écrit).
4. **Politique d'interaction** premier événement -> acte de dialogue : features neutres du
   premier événement, split temporel 20/10, baseline majoritaire + Naïve Bayes vs numpy.

Contrôles négatifs : étiquettes permutées, corpus permuté, fuite train/test=0, modèle non
entraîné (`PORT_NON_ENTRAINE`), surface corrompue/hors domaine (`HORS_DOMAINE`), aucun
accès aux labels par feature, JSON strict sans NaN.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import random
import re
import sys
import time
import unicodedata
from typing import Any

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import corpus_interlingua as C  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402
from tools.interactions.interlingua import (  # noqa: E402
    creer_objet, equivalents, valider_objet,
)
from tools.interactions.sondes import aplatir, features_texte, sonde  # noqa: E402

CLASSES = tuple(sorted(C.CLASSES))
SEUIL_ABSTENTION = 0.55
COUVERTURE_MIN = 0.50
COUVERTURE_ACTION_MIN = 0.75
COUVERTURE_POLITIQUE_MIN = 0.50
FAMILLES = tuple(C.FAMILLES)


# --------------------------------------------------------------------------- modèle numpy

class ModeleLineaire:
    """Régression softmax numpy (Adam pleine batch, L2, arrêt anticipé dev optionnel)."""

    def __init__(self, n_classes: int, seed: int = 0, epochs: int = 180,
                 lr: float = 0.08, l2: float = 1e-3, patience: int = 30) -> None:
        self.n_classes = int(n_classes)
        self.seed = int(seed)
        self.epochs = int(epochs)
        self.lr = float(lr)
        self.l2 = float(l2)
        self.patience = int(patience)
        self.vocab: list[str] = []
        self.W: np.ndarray | None = None
        self.b: np.ndarray | None = None
        self.epochs_effectifs = 0

    @property
    def entraine(self) -> bool:
        return self.W is not None and self.b is not None

    def _mat(self, features: list[dict[str, int]]) -> np.ndarray:
        idx = {w: i for i, w in enumerate(self.vocab)}
        X = np.zeros((len(features), len(self.vocab)), dtype=np.float64)
        for i, f in enumerate(features):
            for w, n in f.items():
                if w in idx:
                    X[i, idx[w]] = float(n)
        normes = np.linalg.norm(X, axis=1, keepdims=True)
        return X / np.where(normes > 0, normes, 1.0)

    @staticmethod
    def _softmax(z: np.ndarray) -> np.ndarray:
        z = z - z.max(axis=1, keepdims=True)
        e = np.exp(z)
        return e / e.sum(axis=1, keepdims=True)

    def fit(self, features: list[dict[str, int]], labels: list[str],
            dev_features: list[dict[str, int]] | None = None,
            dev_labels: list[str] | None = None) -> "ModeleLineaire":
        if not features or len(features) != len(labels):
            raise Refus("ENTRAINEMENT_INVALIDE", "features/labels vides ou de tailles différentes")
        self.vocab = sorted({w for f in features for w, n in f.items() if n})
        X = self._mat(features)
        classes = sorted(set(labels))
        y = np.asarray([classes.index(y_) for y_ in labels], dtype=np.int64)
        d = len(self.vocab)
        rng = np.random.default_rng(self.seed)
        W = rng.normal(0.0, np.sqrt(1.0 / max(1, d)), size=(d, self.n_classes))
        b = np.zeros(self.n_classes, dtype=np.float64)
        params = [W, b]
        m = [np.zeros_like(p) for p in params]
        v = [np.zeros_like(p) for p in params]
        Y = np.eye(self.n_classes, dtype=np.float64)[y]
        n = max(1, len(y))
        Xd = self._mat(dev_features) if dev_features else None
        yd = (np.asarray([classes.index(y_) for y_ in dev_labels], dtype=np.int64)
              if dev_labels is not None else None)
        meilleur: list[np.ndarray] | None = None
        meilleure_perte = float("inf")
        sans_amelioration = 0
        for ep in range(1, self.epochs + 1):
            P = self._softmax(X @ params[0] + params[1])
            dlog = (P - Y) / n
            grads = [X.T @ dlog + self.l2 * params[0], dlog.sum(axis=0)]
            for j, (p, g) in enumerate(zip(params, grads)):
                m[j] = 0.9 * m[j] + 0.1 * g
                v[j] = 0.999 * v[j] + 0.001 * (g * g)
                mh = m[j] / (1.0 - 0.9 ** ep)
                vh = v[j] / (1.0 - 0.999 ** ep)
                p -= self.lr * mh / (np.sqrt(vh) + 1e-8)
            self.epochs_effectifs = ep
            if Xd is not None and yd is not None:
                Pd = self._softmax(Xd @ params[0] + params[1])
                perte = float(-np.mean(np.log(np.maximum(Pd[np.arange(len(yd)), yd], 1e-12))))
                if perte < meilleure_perte - 1e-6:
                    meilleure_perte = perte
                    sans_amelioration = 0
                    meilleur = [p.copy() for p in params]
                else:
                    sans_amelioration += 1
                    if sans_amelioration >= self.patience:
                        break
        if meilleur is not None:
            params = meilleur
        self.W, self.b = params[0], params[1]
        return self

    def _exige(self) -> None:
        if not self.entraine:
            raise Refus("PORT_NON_ENTRAINE", "modèle numpy non entraîné")

    def proba(self, features: list[dict[str, int]]) -> np.ndarray:
        self._exige()
        return self._softmax(self._mat(features) @ self.W + self.b)

    def predict(self, features: list[dict[str, int]]) -> list[int]:
        return [int(i) for i in np.argmax(self.proba(features), axis=1)]

    def etat(self) -> dict:
        self._exige()
        return {"W": self.W.tolist(), "b": self.b.tolist(), "vocab": list(self.vocab)}


def _couverture(features: dict[str, int], vocab: set[str]) -> float:
    total = sum(features.values())
    if total <= 0:
        return 0.0
    return sum(n for w, n in features.items() if w in vocab) / total


def _predire_abstention(modele: ModeleLineaire, classes: list[str],
                        features: dict[str, int], seuil: float,
                        couverture_min: float) -> dict:
    """Prédit avec refus hors domaine (couverture) et seuil d'abstention (confiance)."""
    modele._exige()
    cov = _couverture(features, set(modele.vocab))
    if cov < couverture_min:
        raise Refus("HORS_DOMAINE",
                    f"couverture vocabulaire {cov:.3f} < {couverture_min:.3f}")
    p = modele.proba([features])[0]
    i = int(np.argmax(p))
    conf = float(p[i])
    if conf < seuil:
        raise Refus("HORS_DOMAINE", f"confiance {conf:.3f} < seuil {seuil:.3f} (abstention)")
    return {"classe": classes[i], "confiance": round(conf, 4),
            "couverture": round(cov, 4)}


# --------------------------------------------------------------------------- 1. encodeur

_CLES_METADONNEES_INTERDITES = frozenset({
    "label", "labels", "classe", "classes", "class", "gold", "gold_label",
    "gold_labels", "target", "targets", "cible", "cibles", "famille", "familles",
    "capacite", "capacites", "acte", "actes", "type", "types", "refus",
    "abstention", "confiance",
})
_CLES_TYPE_NEUTRE = frozenset({"document"})
_CLES_FEATURES_INTERDITES = frozenset({
    "label", "labels", "classe", "classes", "class", "gold", "target",
    "targets", "cible", "cibles",
})


def _normaliser_cle(cle: Any) -> str:
    texte = unicodedata.normalize("NFKD", str(cle))
    texte = "".join(c for c in texte if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "_", texte.strip().lower()).strip("_")


def _neutraliser_metadonnees(valeur: Any) -> Any:
    """Retire récursivement les clés de gold/métadonnées (hors type neutre document)."""
    if isinstance(valeur, dict):
        out: dict[Any, Any] = {}
        for k, v in valeur.items():
            cle = _normaliser_cle(k)
            if cle in _CLES_METADONNEES_INTERDITES:
                if (cle == "type" and isinstance(v, str)
                        and _normaliser_cle(v) in _CLES_TYPE_NEUTRE):
                    out[k] = v
                continue
            out[k] = _neutraliser_metadonnees(v)
        return out
    if isinstance(valeur, (list, tuple)):
        return [_neutraliser_metadonnees(x) for x in valeur]
    return valeur


def _features_sans_metadonnees(valeur: Any) -> dict[str, int]:
    feats = features_texte(aplatir(_neutraliser_metadonnees(valeur)))
    return {k: n for k, n in feats.items() if k not in _CLES_FEATURES_INTERDITES}


def features_neutres(corps: dict) -> dict[str, int]:
    """Sac de mots du corps neutre seul : aucune méta-format, aucun label/gold."""
    return _features_sans_metadonnees(corps)


def features_surface(surface: str, format_id: str | None = None) -> dict[str, int]:
    """Lit la surface via formats.lire puis extrait les features neutres du corps."""
    r = F.lire(surface, format_id, langue="fr")
    if not r["ok"]:
        code = (r.get("refus") or {}).get("code", "FORMAT_ILLISIBLE")
        raise Refus("HORS_DOMAINE", f"surface illisible ou corrompue ({code})")
    return features_neutres(r["corps"])


class EncodeurSemantique:
    def __init__(self, classes: tuple[str, ...] = CLASSES, seed: int = 0,
                 seuil_abstention: float = SEUIL_ABSTENTION,
                 couverture_min: float = COUVERTURE_MIN) -> None:
        self.classes = list(classes)
        self.seuil_abstention = float(seuil_abstention)
        self.couverture_min = float(couverture_min)
        self.modele = ModeleLineaire(len(self.classes), seed=seed)

    def fit(self, features: list[dict[str, int]], labels: list[str],
            dev_features: list[dict[str, int]] | None = None,
            dev_labels: list[str] | None = None) -> "EncodeurSemantique":
        self.modele.fit(features, labels, dev_features, dev_labels)
        return self

    def predire_features(self, features: dict[str, int]) -> dict:
        return _predire_abstention(self.modele, self.classes, features,
                                   self.seuil_abstention, self.couverture_min)

    def encode(self, surface: str, format_id: str | None = None) -> dict:
        self.modele._exige()
        features = features_surface(surface, format_id)
        return self.predire_features(features)


# --------------------------------------------------------------------------- 2. décodeur

def projeter(objet: dict, format_id: str) -> dict:
    """Décodeur baseline symbolique : objet neutre -> surface via formats.rendre.

    Aucune prétention neuronale : le corps neutre de l'objet est rendu par le codec
    classique du format. Limite nommée : ce n'est pas un décodeur appris.
    """
    o = valider_objet(objet)
    r = F.rendre(o["corps"], format_id, langue="fr")
    if not r["ok"]:
        ref = r.get("refus") or {}
        raise Refus(ref.get("code", "RENDU_IMPOSSIBLE"), ref.get("message", "rendu refusé"))
    surface = r["surface"]
    return {"ok": True, "format": format_id, "surface": surface,
            "octets": len(surface.encode("utf-8")), "objet_sha256": o["sha256"]}


def decoder(objet: dict, format_id: str) -> dict:
    return projeter(objet, format_id)


# --------------------------------------------------------------------------- 3. actions

def features_action(surface: str) -> dict[str, int]:
    """Sac de mots de la surface d'action : jamais le format, jamais la capacité gold."""
    return features_texte(surface)


class InterpreteurAction:
    def __init__(self, classes: list[str] | None = None, seed: int = 0,
                 seuil_abstention: float = SEUIL_ABSTENTION,
                 couverture_min: float = COUVERTURE_ACTION_MIN) -> None:
        self.classes = list(classes or [])
        self.seuil_abstention = float(seuil_abstention)
        self.couverture_min = float(couverture_min)
        self.modele = ModeleLineaire(len(self.classes), seed=seed)

    def fit(self, features: list[dict[str, int]], labels: list[str],
            dev_features: list[dict[str, int]] | None = None,
            dev_labels: list[str] | None = None) -> "InterpreteurAction":
        self.classes = sorted(set(labels))
        self.modele = ModeleLineaire(len(self.classes), seed=self.modele.seed)
        self.modele.fit(features, labels, dev_features, dev_labels)
        return self

    def interpreter(self, surface: str) -> dict:
        self.modele._exige()
        features = features_action(surface)
        res = _predire_abstention(self.modele, self.classes, features,
                                  self.seuil_abstention, self.couverture_min)
        return {"capacite": res["classe"], "confiance": res["confiance"],
                "couverture": res["couverture"]}


# --------------------------------------------------------------------------- 4. politique

def features_evenement(evenement: dict) -> dict[str, int]:
    """Features neutres du premier événement (surface ou candidats), sans type/label."""
    if "surface" in evenement:
        return features_texte(evenement["surface"])
    if "candidats" in evenement:
        return _features_sans_metadonnees(evenement["candidats"])
    return _features_sans_metadonnees(evenement)


class PolitiqueInteraction:
    def __init__(self, seed: int = 0, seuil_abstention: float = SEUIL_ABSTENTION,
                 couverture_min: float = COUVERTURE_POLITIQUE_MIN) -> None:
        self.classes = list(FAMILLES)
        self.seuil_abstention = float(seuil_abstention)
        self.couverture_min = float(couverture_min)
        self.modele = ModeleLineaire(len(self.classes), seed=seed)

    def fit(self, features: list[dict[str, int]], labels: list[str]) -> "PolitiqueInteraction":
        self.classes = sorted(set(labels))
        self.modele = ModeleLineaire(len(self.classes), seed=self.modele.seed)
        self.modele.fit(features, labels)
        return self

    def predire_acte(self, evenement: dict) -> dict:
        self.modele._exige()
        features = features_evenement(evenement)
        res = _predire_abstention(self.modele, self.classes, features,
                                  self.seuil_abstention, self.couverture_min)
        return {"acte": res["classe"], "confiance": res["confiance"],
                "couverture": res["couverture"]}


# --------------------------------------------------------------------------- mesures

def _exactitude(attendus: list[str], predits: list[str]) -> float:
    if not attendus:
        return 0.0
    return round(sum(int(a == p) for a, p in zip(attendus, predits)) / len(attendus), 4)


def _evaluer_encodeur_seed(seed: int, n: int = 60) -> dict:
    cs = C.corpus_semantique(n, seed)
    docs = cs["documents"]
    formats = list(cs["formats"])
    par_doc: dict[str, list[dict[str, int]]] = {}
    for d in docs:
        par_doc[d["id"]] = [features_surface(d["surfaces"][fid], fid) for fid in formats]
    train_acc, dev_acc, test_acc, clas_acc = [], [], [], []
    perm_acc, corpus_acc = [], []
    invariance_ok = invariance_tot = 0
    fuite = 0
    determinisme = True

    def exemples(sel: list[dict]) -> tuple[list[dict[str, int]], list[str]]:
        feats, labs = [], []
        for d in sel:
            for f in par_doc[d["id"]]:
                feats.append(f)
                labs.append(d["classe"])
        return feats, labs

    for fold in range(C.NB_FOLDS):
        test = [d for d in docs if d["fold"] == fold]
        dev = [d for d in docs if d["fold"] == (fold + 1) % C.NB_FOLDS]
        train = [d for d in docs if d["fold"] not in (fold, (fold + 1) % C.NB_FOLDS)]
        ids = [(set(d["id"] for d in train), set(d["id"] for d in dev), set(d["id"] for d in test))]
        fuite += len(ids[0][0] & ids[0][2]) + len(ids[0][0] & ids[0][1]) + len(ids[0][1] & ids[0][2])
        f_tr, y_tr = exemples(train)
        f_dev, y_dev = exemples(dev)
        f_te, y_te = exemples(test)
        enc = EncodeurSemantique(seed=seed * 100003 + fold)
        enc.fit(f_tr, y_tr, f_dev, y_dev)
        train_acc.append(_exactitude(y_tr, [enc.classes[i] for i in enc.modele.predict(f_tr)]))
        dev_acc.append(_exactitude(y_dev, [enc.classes[i] for i in enc.modele.predict(f_dev)]))
        pred_te = [enc.classes[i] for i in enc.modele.predict(f_te)]
        test_acc.append(_exactitude(y_te, pred_te))
        s_classique = sonde(list(zip(f_tr, y_tr)), list(zip(f_te, y_te)), lambda x: x)
        clas_acc.append(s_classique["exactitude"])
        # invariance de format : même prédiction sur les 6 formats du même doc
        for d in test:
            preds = {enc.classes[enc.modele.predict([f])[0]] for f in par_doc[d["id"]]}
            invariance_tot += 1
            invariance_ok += int(len(preds) == 1)
        # contrôles négatifs : étiquettes permutées cycliquement + labels mélangés
        classes = sorted(CLASSES)
        tourne = {classes[i]: classes[(i + 1) % len(classes)] for i in range(len(classes))}
        y_perm = [tourne[y_] for y_ in y_tr]
        enc_perm = EncodeurSemantique(seed=seed * 100003 + fold)
        enc_perm.fit(f_tr, y_perm)
        perm_acc.append(_exactitude(y_te, [enc_perm.classes[i] for i in enc_perm.modele.predict(f_te)]))
        rng = random.Random(seed * 1009 + fold)
        y_mel = list(y_tr)
        rng.shuffle(y_mel)
        enc_mel = EncodeurSemantique(seed=seed * 100003 + fold)
        enc_mel.fit(f_tr, y_mel)
        corpus_acc.append(_exactitude(y_te, [enc_mel.classes[i] for i in enc_mel.modele.predict(f_te)]))
        if fold == 0:
            enc_bis = EncodeurSemantique(seed=seed * 100003 + fold)
            enc_bis.fit(f_tr, y_tr, f_dev, y_dev)
            determinisme = bool(enc.modele.etat() == enc_bis.modele.etat()
                                and enc.modele.predict(f_te) == enc_bis.modele.predict(f_te))
    moy = lambda xs: round(sum(xs) / len(xs), 4)  # noqa: E731
    enc_test = EncodeurSemantique(seed=seed * 100003)
    # modèle final entraîné sur tout le corpus pour les refus (contrôles)
    f_all, y_all = exemples(docs)
    enc_test.fit(f_all, y_all)
    confiances, abstentions = [], 0
    for f in par_doc[docs[0]["id"]]:
        try:
            r = enc_test.predire_features(f)
            confiances.append(r["confiance"])
        except Refus as exc:
            if exc.code == "HORS_DOMAINE":
                abstentions += 1
            else:
                raise
    # seuil d'abstention contrôlé : confiance artificiellement basse -> refus
    seuil_test = EncodeurSemantique(seed=0, seuil_abstention=0.999999)
    seuil_test.fit(f_all, y_all)
    try:
        seuil_test.predire_features(f_all[0])
        seuil_abstention_ok = False
    except Refus as exc:
        seuil_abstention_ok = exc.code == "HORS_DOMAINE"
    # refus : non entraîné, surface corrompue, hors domaine, labels absents des features
    refus = {}
    try:
        EncodeurSemantique().encode(docs[0]["surfaces"]["markdown"], "markdown")
        refus["non_entraine"] = False
    except Refus as exc:
        refus["non_entraine"] = exc.code == "PORT_NON_ENTRAINE"
    for nom, surface, fid in (
        ("corrompue", "<document><titre>incomplet", "xml"),
        ("hors_domaine", "bonjour le monde ceci est un texte inconnu", "console-texte"),
    ):
        try:
            enc_test.encode(surface, fid)
            refus[nom] = False
        except Refus as exc:
            refus[nom] = exc.code == "HORS_DOMAINE"
    refus["labels_absents_features"] = all(
        not (set(f) & set(CLASSES)) for d in docs[:5] for f in par_doc[d["id"]])
    test_moy = moy(test_acc)
    perm_moy = moy(perm_acc)
    corpus_moy = moy(corpus_acc)
    return {
        "seed": seed, "n_folds": C.NB_FOLDS,
        "train": moy(train_acc), "dev": moy(dev_acc), "test": test_moy,
        "classique_test": moy(clas_acc),
        "delta_numpy_moins_classique": round(test_moy - moy(clas_acc), 4),
        "invariance": round(invariance_ok / max(1, invariance_tot), 4),
        "determinisme": determinisme,
        "etiquettes_permutees": perm_moy,
        "corpus_permute": corpus_moy,
        "chute_etiquettes_permutees": round(test_moy - perm_moy, 4),
        "chute_corpus_permute": round(test_moy - corpus_moy, 4),
        "fuite": fuite,
        "confiance_moyenne": round(sum(confiances) / max(1, len(confiances)), 4),
        "abstentions": abstentions,
        "seuil_abstention_ok": bool(seuil_abstention_ok),
        "refus": refus,
        "controles": {
            "fuite_zero": fuite == 0,
            "invariance_6_formats": invariance_ok == invariance_tot,
            "determinisme": determinisme,
            "etiquettes_permutees_chutent": perm_moy <= 0.6 and test_moy - perm_moy >= 0.3,
            "corpus_permute_chute": corpus_moy <= 0.6 and test_moy - corpus_moy >= 0.3,
            "seuil_abstention": bool(seuil_abstention_ok),
            "refus": all(refus.values()),
        },
    }


def evaluer_encodeur(seeds: tuple[int, ...] = (0, 1, 2), n: int = 60) -> dict:
    par_seed = [_evaluer_encodeur_seed(s, n) for s in seeds]
    moy = lambda cle: round(sum(p[cle] for p in par_seed) / len(par_seed), 4)  # noqa: E731
    return {
        "seeds": list(seeds), "n_docs": n, "n_formats": len(F.formats_ids()),
        "n_exemples_par_seed": n * len(F.formats_ids()),
        "seuil_abstention": SEUIL_ABSTENTION, "couverture_min": COUVERTURE_MIN,
        "train": moy("train"), "dev": moy("dev"), "test": moy("test"),
        "classique_test": moy("classique_test"),
        "delta_numpy_moins_classique": moy("delta_numpy_moins_classique"),
        "invariance": moy("invariance"),
        "etiquettes_permutees": moy("etiquettes_permutees"),
        "corpus_permute": moy("corpus_permute"),
        "chute_etiquettes_permutees": moy("chute_etiquettes_permutees"),
        "chute_corpus_permute": moy("chute_corpus_permute"),
        "fuite": sum(p["fuite"] for p in par_seed),
        "confiance_moyenne": moy("confiance_moyenne"),
        "par_seed": par_seed,
        "controles": {k: all(p["controles"][k] for p in par_seed) for k in par_seed[0]["controles"]},
    }


def evaluer_decodeur(n: int = 60, seed: int = 0) -> dict:
    cs = C.corpus_semantique(n, seed)
    formats = list(F.formats_ids())
    par_format = {f: {"projections": 0, "fideles": 0} for f in formats}
    determinisme = True
    total = fideles = 0
    for d in cs["documents"]:
        obj = creer_objet("document", d["corps"])
        for fid in formats:
            r1 = projeter(obj, fid)
            r2 = projeter(obj, fid)
            determinisme = determinisme and r1["surface"] == r2["surface"]
            relu = F.lire(r1["surface"], fid, langue="fr")
            ok = bool(relu["ok"] and relu["corps"] == obj["corps"]
                      and equivalents(obj, creer_objet("document", relu["corps"])))
            par_format[fid]["projections"] += 1
            par_format[fid]["fideles"] += int(ok)
            total += 1
            fideles += int(ok)
    refus_invalide = False
    try:
        projeter({"schema": "invalide"}, "markdown")
    except Refus:
        refus_invalide = True
    return {
        "n_objets": n, "n_formats": len(formats), "n_projections": total,
        "fidelite": round(fideles / max(1, total), 4), "fideles": fideles,
        "par_format": {f: round(v["fideles"] / max(1, v["projections"]), 4)
                       for f, v in par_format.items()},
        "determinisme": bool(determinisme),
        "pretention_neuronale": False,
        "controles": {"fidelite_6_formats": fideles == total and total == n * len(formats),
                      "determinisme": bool(determinisme),
                      "objet_invalide_refuse": refus_invalide},
    }


def _actes_classiques(exemples: list[dict]) -> list[str]:
    out = []
    for e in exemples:
        r = A.interpreter(e["surface"], e["format"])
        out.append(r["capacite"] if r["ok"] else "__refus__")
    return out


def evaluer_interpreteur(seeds: tuple[int, ...] = (0, 1)) -> dict:
    ca = C.corpus_actions()
    ex = ca["exemples"]
    train = [e for e in ex if e["split"] == "train"]
    test = [e for e in ex if e["split"] == "test"]
    f_tr = [features_action(e["surface"]) for e in train]
    y_tr = [e["capacite"] for e in train]
    f_te = [features_action(e["surface"]) for e in test]
    y_te = [e["capacite"] for e in test]
    par_seed = []
    for seed in seeds:
        it = InterpreteurAction(seed=seed)
        it.fit(f_tr, y_tr)
        preds, refuses, confs = [], 0, []
        for e in test:
            try:
                r = it.interpreter(e["surface"])
                preds.append(r["capacite"])
                confs.append(r["confiance"])
            except Refus as exc:
                if exc.code != "HORS_DOMAINE":
                    raise
                refuses += 1
                preds.append("__refus__")
        # refus d'une action inconnue et d'un modèle non entraîné
        refus = {}
        try:
            it.interpreter("voler case:0")
            refus["action_inconnue"] = False
        except Refus as exc:
            refus["action_inconnue"] = exc.code == "HORS_DOMAINE"
        try:
            InterpreteurAction().interpreter(test[0]["surface"])
            refus["non_entraine"] = False
        except Refus as exc:
            refus["non_entraine"] = exc.code == "PORT_NON_ENTRAINE"
        refus["labels_absents_features"] = all(
            not any(y in " ".join(f) for y in set(y_tr + y_te)) for f in f_te[:3])
        par_seed.append({
            "seed": seed, "numpy_test": _exactitude(y_te, preds),
            "refus_test": refuses, "confiance_moyenne": round(
                sum(confs) / max(1, len(confs)), 4),
            "refus": refus, "controles": {"refus": all(refus.values())},
        })
    classique = _actes_classiques(test)
    classique_acc = _exactitude(y_te, classique)
    numpy_acc = round(sum(p["numpy_test"] for p in par_seed) / len(par_seed), 4)
    refuses_total = sum(p["refus_test"] for p in par_seed)
    return {
        "n_actions": ca["n_actions"], "n_exemples": ca["n_surfaces"],
        "n_train": len(train), "n_test": len(test),
        "splits": ca["splits"], "split_disjoint_par_action": ca["disjoints"],
        "classique_test": classique_acc, "numpy_test": numpy_acc,
        "delta_numpy_moins_classique": round(numpy_acc - classique_acc, 4),
        "refus_test_moyen": round(refuses_total / max(1, len(par_seed)), 2),
        "seeds": list(seeds), "par_seed": par_seed,
        "classes_train": sorted(set(y_tr)), "classes_test": sorted(set(y_te)),
        "negatif": "split disjoint par action : capacités test absentes du train ; "
                   "le classifieur ne peut pas inventer une capacité jamais vue",
        "controles": {"disjoints": ca["disjoints"],
                      "refus": all(p["controles"]["refus"] for p in par_seed),
                      "aucun_acces_label": all(p["refus"]["labels_absents_features"]
                                               for p in par_seed)},
    }


def evaluer_politique(seeds: tuple[int, ...] = (0, 1), n_traces: int = 30) -> dict:
    ti = C.traces_interaction(n_traces)
    traces = ti["traces"]
    coupure = int(len(traces) * 2 / 3)  # split temporel 20/10 pour n=30
    train = traces[:coupure]
    test = traces[coupure:]
    f_tr = [features_evenement(t["evenements"][0]) for t in train]
    y_tr = [t["famille"] for t in train]
    f_te = [features_evenement(t["evenements"][0]) for t in test]
    y_te = [t["famille"] for t in test]
    ids_tr = {t["id"] for t in train}
    ids_te = {t["id"] for t in test}
    # majorité
    compte: dict[str, int] = {}
    for y in y_tr:
        compte[y] = compte.get(y, 0) + 1
    majorite = sorted(compte.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
    maj_acc = _exactitude(y_te, [majorite] * len(y_te))
    nb = sonde(list(zip(f_tr, y_tr)), list(zip(f_te, y_te)), lambda x: x)
    par_seed = []
    for seed in seeds:
        pol = PolitiqueInteraction(seed=seed)
        pol.fit(f_tr, y_tr)
        preds, refuses, confs = [], 0, []
        for t in test:
            try:
                r = pol.predire_acte(t["evenements"][0])
                preds.append(r["acte"])
                confs.append(r["confiance"])
            except Refus as exc:
                if exc.code != "HORS_DOMAINE":
                    raise
                refuses += 1
                preds.append("__refus__")
        refus = {}
        try:
            pol.predire_acte({"type": "demande", "surface": "xyzzy plugh quux"})
            refus["hors_domaine"] = False
        except Refus as exc:
            refus["hors_domaine"] = exc.code == "HORS_DOMAINE"
        try:
            PolitiqueInteraction().predire_acte(test[0]["evenements"][0])
            refus["non_entraine"] = False
        except Refus as exc:
            refus["non_entraine"] = exc.code == "PORT_NON_ENTRAINE"
        # contrôle : étiquettes permutées cycliquement
        classes = sorted(set(y_tr))
        tourne = {classes[i]: classes[(i + 1) % len(classes)] for i in range(len(classes))}
        pol_perm = PolitiqueInteraction(seed=seed)
        pol_perm.fit(f_tr, [tourne[y] for y in y_tr])
        perm_acc = _exactitude(y_te, [pol_perm.classes[i]
                                      for i in pol_perm.modele.predict(f_te)])
        par_seed.append({
            "seed": seed, "numpy_test": _exactitude(y_te, preds),
            "refus_test": refuses,
            "confiance_moyenne": round(sum(confs) / max(1, len(confs)), 4),
            "etiquettes_permutees": perm_acc, "refus": refus,
            "controles": {"refus": all(refus.values())},
        })
    numpy_acc = round(sum(p["numpy_test"] for p in par_seed) / len(par_seed), 4)
    return {
        "n_traces": n_traces, "n_train": len(train), "n_test": len(test),
        "coupure_temporelle": coupure,
        "majorite": majorite, "majoritaire_test": maj_acc,
        "classique_test": nb["exactitude"], "numpy_test": numpy_acc,
        "delta_numpy_moins_classique": round(numpy_acc - nb["exactitude"], 4),
        "delta_numpy_moins_majoritaire": round(numpy_acc - maj_acc, 4),
        "rejeu_identique": ti["rejeu_identique"],
        "rejeu_altere_different": ti["rejeu_altere_different"],
        "rejeu": {"identique": ti["rejeu_identique"],
                  "altere_different": ti["rejeu_altere_different"]},
        "seeds": list(seeds), "par_seed": par_seed,
        "controles": {
            "temporel_disjoint": len(ids_tr & ids_te) == 0,
            "rejeu_identique": ti["rejeu_identique"],
            "rejeu_altere_different": ti["rejeu_altere_different"],
            "refus": all(p["controles"]["refus"] for p in par_seed),
        },
    }


def mesurer(seeds: tuple[int, ...] = (0, 1, 2), n: int = 60,
            n_traces: int = 30) -> dict:
    t0 = time.perf_counter()
    enc = evaluer_encodeur(seeds, n)
    dec = evaluer_decodeur(n, seed=seeds[0] if seeds else 0)
    act = evaluer_interpreteur(tuple(seeds[:2]))
    pol = evaluer_politique(tuple(seeds[:2]), n_traces)
    controles = {
        "encodeur": enc["controles"],
        "decodeur": dec["controles"],
        "interpreteur": act["controles"],
        "politique": pol["controles"],
    }
    return {
        "schema": "drave.mesure.interlingua_modele_natif",
        "version": 1,
        "seeds": list(seeds),
        "dispositif": {
            "corpus": "C3 corpus_interlingua (corpus_semantique n=60 × 6 formats, "
                      "corpus_actions 12×3, traces_interaction n=30)",
            "features": "sac de mots neutre (sondes.features_texte/aplatir) ; jamais de méta-format",
            "modele": "régression softmax numpy (Adam pleine batch, L2, arrêt anticipé dev)",
            "decodeur": "baseline symbolique formats.rendre (aucune prétention neuronale)",
        },
        "encodeur": enc,
        "decodeur": dec,
        "interpreteur": act,
        "politique": pol,
        "controles_negatifs": {
            "fuite_train_test": enc["fuite"],
            "etiquettes_permutees": enc["etiquettes_permutees"],
            "chute_etiquettes_permutees": enc["chute_etiquettes_permutees"],
            "corpus_permute": enc["corpus_permute"],
            "chute_corpus_permute": enc["chute_corpus_permute"],
            "invariance_format": enc["invariance"],
            "modele_non_entraine_refuse": all(
                p["refus"]["non_entraine"] for p in enc["par_seed"]
            ) and all(p["refus"]["non_entraine"] for p in act["par_seed"])
            and all(p["refus"]["non_entraine"] for p in pol["par_seed"]),
            "surface_corrompue_hors_domaine_refuse": all(
                p["refus"]["corrompue"] and p["refus"]["hors_domaine"] for p in enc["par_seed"]
            ) and all(p["refus"]["action_inconnue"] for p in act["par_seed"])
            and all(p["refus"]["hors_domaine"] for p in pol["par_seed"]),
            "aucun_acces_labels_features": all(
                p["refus"]["labels_absents_features"] for p in enc["par_seed"]
            ) and act["controles"]["aucun_acces_label"],
            "determinisme_encodeur": enc["par_seed"][0]["determinisme"],
            "determinisme_decodeur": dec["determinisme"],
        },
        "controles": {k: all(v.values()) for k, v in controles.items()},
        "limites": [
            "torch absent : modèle numpy seulement (softmax linéaire), pas de MLP profond ni de transformer",
            "corpus jouet synthétique (vocabulaire fermé, 3 classes, 12 actions, 30 traces)",
            "décodeur symbolique baseline formats.rendre, pas de décodeur appris",
            "pas de tête DRVM/B13-T15 ni de gold humain",
            "interpréteur d'action : split disjoint par action rend les capacités test inconnues du train (négatif structurel)",
            "politique : exécution et annulation partagent le même premier événement (confusion irréductible)",
        ],
        "temps_s": round(time.perf_counter() - t0, 4),
    }


def _json_strict(valeur: Any) -> str:
    return json.dumps(valeur, ensure_ascii=False, indent=1, allow_nan=False) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mesure", metavar="JSON", default=None)
    a = ap.parse_args(argv)
    if a.mesure:
        m = mesurer()
        p = pathlib.Path(a.mesure)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(_json_strict(m), encoding="utf-8")
        e, d, i, po = m["encodeur"], m["decodeur"], m["interpreteur"], m["politique"]
        print(f"  encodeur : test {e['test']} vs NB {e['classique_test']}"
              f" (delta {e['delta_numpy_moins_classique']}) · invariance {e['invariance']}"
              f" · fuite {e['fuite']}")
        print(f"  décodeur : {d['fideles']}/{d['n_projections']} fidèles ({d['fidelite']})")
        print(f"  interpréteur : numpy {i['numpy_test']} vs classique {i['classique_test']}"
              f" (delta {i['delta_numpy_moins_classique']})")
        print(f"  politique : numpy {po['numpy_test']} vs NB {po['classique_test']}"
              f" · majoritaire {po['majoritaire_test']}")
        print(f"  contrôles : {m['controles']} · temps {m['temps_s']}s")
        return 0 if all(m["controles"].values()) else 1
    print("usage : --mesure JSON")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
