#!/usr/bin/env python3
"""drave_n0.py — I09 : `drave-n0`, petit modèle numpy entraîné (MLP 1 couche cachée tanh + softmax).

Sans torch : initialisation seedée, Adam déterministe plein lot, régularisation L2 simple,
arrêt anticipé sur le dev (poids du meilleur dev restaurés). Trois ports typés N1 (surface→format,
6 formats), N2 (corps→classe, φ(RSN) du corps seul), N3 (état→coup morpion), avec domaine `D`
déclaré, splits train/dev/test disjoints et contrôles négatifs. Le tout est intégré à
`natif_multisurface.mesurer()` sous la clé `drave_n0`.

Usage :
  python3 -m tools.interactions.drave_n0 --mesure reports/i09-drave-n0.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

try:
    import numpy as np  # noqa: E402
    NUMPY_DISPONIBLE = True
except ImportError:  # pragma: no cover — environnement sans numpy
    np = None  # type: ignore[assignment]
    NUMPY_DISPONIBLE = False


def _exige_numpy() -> None:
    if np is None:
        raise Refus("DEPENDANCE_ABSENTE",
                    "numpy requis pour drave-n0 (modèle numpy entraîné)")

from tools.cas_usage import morpion as MO  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402
from tools.interactions.corpus_interactions import documents_formats  # noqa: E402
from tools.interactions.sondes import aplatir, features_texte, sonde  # noqa: E402


# --------------------------------------------------------------------------- modèle drave-n0

def _vocabulaire(exemples: list[dict]) -> list[str]:
    return sorted({w for f in exemples for w in f})


class MLP:
    """MLP numpy : une couche cachée tanh + softmax, Adam déterministe, L2, arrêt anticipé."""
    def __init__(self, n_classes: int, hidden: int = 16, seed: int = 0,
                 epochs: int = 250, lr: float = 0.05, l2: float = 1e-4,
                 patience: int = 25) -> None:
        self.n_classes = int(n_classes)
        self.hidden = int(hidden)
        self.seed = int(seed)
        self.epochs = int(epochs)
        self.lr = float(lr)
        self.l2 = float(l2)
        self.patience = int(patience)
        self.vocab: list[str] = []
        self.W1: np.ndarray | None = None
        self.b1: np.ndarray | None = None
        self.W2: np.ndarray | None = None
        self.b2: np.ndarray | None = None
        self.epochs_effectifs = 0
    def _mat(self, features: list[dict], vocab: list[str] | None = None) -> np.ndarray:
        _exige_numpy()
        vocab = self.vocab if vocab is None else vocab
        idx = {w: i for i, w in enumerate(vocab)}
        X = np.zeros((len(features), len(vocab)), dtype=np.float64)
        for i, f in enumerate(features):
            for w, n in f.items():
                if w in idx:
                    X[i, idx[w]] = float(n)
        normes = np.linalg.norm(X, axis=1, keepdims=True)
        return X / np.where(normes > 0, normes, 1.0)
    @staticmethod
    def _softmax(z: np.ndarray) -> np.ndarray:
        _exige_numpy()
        z = z - z.max(axis=1, keepdims=True)
        e = np.exp(z)
        return e / e.sum(axis=1, keepdims=True)
    def _logits_X(self, X: np.ndarray) -> np.ndarray:
        _exige_numpy()
        if self.W1 is None or self.b1 is None or self.W2 is None or self.b2 is None:
            raise Refus("PORT_NON_ENTRAINE", "modèle drave-n0 non entraîné")
        return np.tanh(X @ self.W1 + self.b1) @ self.W2 + self.b2
    def fit(self, features: list[dict], labels: list[int],
            dev_features: list[dict] | None = None,
            dev_labels: list[int] | None = None) -> "MLP":
        _exige_numpy()
        vocab = _vocabulaire(features)
        self.vocab = vocab
        X = self._mat(features, vocab)
        y = np.asarray(labels, dtype=np.int64)
        Xd = self._mat(dev_features, vocab) if dev_features else None
        yd = np.asarray(dev_labels, dtype=np.int64) if dev_labels is not None else None
        d = len(vocab)
        rng = np.random.default_rng(self.seed)
        self.W1 = rng.normal(0.0, np.sqrt(2.0 / (d + self.hidden)), size=(d, self.hidden))
        self.b1 = np.zeros(self.hidden, dtype=np.float64)
        self.W2 = rng.normal(0.0, np.sqrt(2.0 / (self.hidden + self.n_classes)),
                             size=(self.hidden, self.n_classes))
        self.b2 = np.zeros(self.n_classes, dtype=np.float64)
        params = [self.W1, self.b1, self.W2, self.b2]
        m = [np.zeros_like(p) for p in params]
        v = [np.zeros_like(p) for p in params]
        Y = np.eye(self.n_classes, dtype=np.float64)[y]
        n = max(1, len(y))
        meilleur: list[np.ndarray] | None = None
        meilleure_perte = float("inf")
        sans_amelioration = 0
        for ep in range(1, self.epochs + 1):
            H = np.tanh(X @ self.W1 + self.b1)
            P = self._softmax(H @ self.W2 + self.b2)
            dlog = (P - Y) / n
            grads = [
                X.T @ ((dlog @ self.W2.T) * (1.0 - H * H)) + self.l2 * self.W1,
                ((dlog @ self.W2.T) * (1.0 - H * H)).sum(axis=0),
                H.T @ dlog + self.l2 * self.W2,
                dlog.sum(axis=0),
            ]
            for j, (p, g) in enumerate(zip(params, grads)):
                m[j] = 0.9 * m[j] + 0.1 * g
                v[j] = 0.999 * v[j] + 0.001 * (g * g)
                mh = m[j] / (1.0 - 0.9 ** ep)
                vh = v[j] / (1.0 - 0.999 ** ep)
                p -= self.lr * mh / (np.sqrt(vh) + 1e-8)
            self.epochs_effectifs = ep
            if Xd is not None and yd is not None:
                Pd = self._softmax(self._logits_X(Xd))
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
            self.W1, self.b1, self.W2, self.b2 = meilleur
        return self
    def logits(self, features: list[dict]) -> np.ndarray:
        _exige_numpy()
        return self._logits_X(self._mat(features))
    def predict(self, features: list[dict]) -> list[int]:
        _exige_numpy()
        return [int(i) for i in np.argmax(self.logits(features), axis=1)]
    def phi(self, corps: dict) -> list[float]:
        """φ(RSN) : activation cachée du MLP sur le **corps seul** (jamais surface/annotation)."""
        _exige_numpy()
        if self.W1 is None or self.b1 is None:
            raise Refus("PORT_NON_ENTRAINE", "modèle drave-n0 non entraîné")
        X = self._mat([features_texte(aplatir(corps))])
        h = np.tanh(X @ self.W1 + self.b1)[0]
        return [float(round(x, 8)) for x in h]

# --------------------------------------------------------------------------- ports typés

class _PortDrave:
    regime = "neuronal"

    def __init__(self, nom: str, domaine: dict, entraine: bool = False) -> None:
        self.nom = nom
        self.domaine = dict(domaine)
        self.entraine = bool(entraine)
        self.modele: MLP | None = None

    def capacites(self) -> dict:
        return {"nom": self.nom, "regime": self.regime, "domaine": self.domaine,
                "entraine": self.entraine}

    def _entraine_ou_refus(self) -> MLP:
        if not self.entraine or self.modele is None:
            raise Refus("PORT_NON_ENTRAINE", f"port {self.nom} non entraîné")
        return self.modele


class PortN1(_PortDrave):
    """N1 : surface → format (6 formats), domaine = formats autorisés."""

    def __init__(self, formats: list[str], entraine: bool = False) -> None:
        super().__init__("port.n1.format.drave-n0",
                         {"id": "n1.format", "formats": list(formats), "actions": []}, entraine)
        self.formats = list(formats)

    def entrainer(self, surfaces: list[tuple[str, str]],
                  dev: list[tuple[str, str]] | None = None, **kw: Any) -> "PortN1":
        feats = [features_texte(s) for s, _ in surfaces]
        labels = [self.formats.index(f) for _, f in surfaces]
        df = [features_texte(s) for s, _ in dev] if dev else None
        dl = [self.formats.index(f) for _, f in dev] if dev else None
        self.modele = MLP(len(self.formats), hidden=16, seed=7, **kw).fit(
            feats, labels, df, dl)
        self.entraine = True
        return self

    def predire(self, surface: str) -> str:
        if not isinstance(surface, str):
            raise Refus("PORT_NON_ENTRAINE", "surface non textuelle")
        if not self.entraine or self.modele is None:
            raise Refus("PORT_NON_ENTRAINE", f"port {self.nom} non entraîné")
        if not self.formats:
            raise Refus("HORS_DOMAINE", "aucun format dans le domaine")
        i = int(np.argmax(self.modele.logits([features_texte(surface)])[0]))
        fmt = self.formats[i]
        if fmt not in (self.domaine.get("formats") or []):
            raise Refus("HORS_DOMAINE", f"format {fmt!r} hors domaine")
        return fmt


class PortN2(_PortDrave):
    """N2 : corps → classe, φ(RSN) du corps seul (plongement caché)."""

    def __init__(self, classes: list[str], entraine: bool = False) -> None:
        super().__init__("port.n2.embedding.drave-n0",
                         {"id": "n2.classe", "formats": [], "actions": [],
                          "taches": ["classe"]}, entraine)
        self.classes = list(classes)

    def entrainer(self, corps: list[dict], labels: list[str],
                  dev: list[tuple[dict, str]] | None = None, **kw: Any) -> "PortN2":
        feats = [features_texte(aplatir(c)) for c in corps]
        y = [self.classes.index(x) for x in labels]
        df = [features_texte(aplatir(c)) for c, _ in dev] if dev else None
        dl = [self.classes.index(x) for _, x in dev] if dev else None
        self.modele = MLP(len(self.classes), hidden=16, seed=11, **kw).fit(feats, y, df, dl)
        self.entraine = True
        return self

    def phi(self, corps: dict) -> list[float]:
        modele = self.modele
        if modele is None:
            raise Refus("PORT_NON_ENTRAINE", "port N2 drave-n0 non entraîné")
        # φ ne lit que le corps : ni surface, ni annotation.
        return modele.phi(corps)

    def predire(self, corps: dict, tache: str = "classe") -> str:
        if not self.entraine:
            raise Refus("PORT_NON_ENTRAINE", f"port {self.nom} non entraîné")
        if tache not in (self.domaine.get("taches") or []):
            raise Refus("HORS_DOMAINE", f"tâche {tache!r} hors domaine")
        if self.modele is None:
            raise Refus("PORT_NON_ENTRAINE", f"port {self.nom} non entraîné")
        f = features_texte(aplatir(corps))
        return self.classes[int(np.argmax(self.modele.logits([f])[0]))]


class PortN3(_PortDrave):
    """N3 : politique état → coup (morpion), domaine = actions autorisées."""

    def __init__(self, actions: list[str], entraine: bool = False) -> None:
        super().__init__("port.n3.politique.drave-n0",
                         {"id": "n3.politique", "formats": [], "actions": list(actions)},
                         entraine)
        self.actions = list(actions)
        self.cases = list(range(9))

    @staticmethod
    def _features(etat: dict) -> dict[str, int]:
        corps = etat.get("corps", {}) if isinstance(etat, dict) else {}
        cases = corps.get("cases", [])
        f = {f"c{i}_{v or 'vide'}": 1 for i, v in enumerate(cases)}
        f[f"trait_{corps.get('trait', '?')}"] = 1
        return f

    def entrainer(self, etats: list[dict], coups: list[int],
                  dev: list[tuple[dict, int]] | None = None, **kw: Any) -> "PortN3":
        feats = [self._features(e) for e in etats]
        y = [int(c) for c in coups]
        df = [self._features(e) for e, _ in dev] if dev else None
        dl = [int(c) for _, c in dev] if dev else None
        self.modele = MLP(len(self.cases), hidden=16, seed=13, **kw).fit(feats, y, df, dl)
        self.entraine = True
        return self

    def predire(self, etat: dict, action: str = "morpion.jouer") -> int:
        if not self.entraine:
            raise Refus("PORT_NON_ENTRAINE", f"port {self.nom} non entraîné")
        if action not in (self.domaine.get("actions") or []):
            raise Refus("HORS_DOMAINE", f"action {action!r} hors domaine")
        if self.modele is None:
            raise Refus("PORT_NON_ENTRAINE", f"port {self.nom} non entraîné")
        i = int(np.argmax(self.modele.logits([self._features(etat)])[0]))
        return int(self.cases[i])


# --------------------------------------------------------------------------- mesure et contrôles

def _ab(tache: str, classique: float, neuronal: float, n: int, eps: float = 1e-9) -> dict:
    gagnant = "neuronal" if neuronal > classique + eps else "classique"
    return {"tache": tache, "n": n, "classique": round(classique, 4),
            "neuronal": round(neuronal, 4), "gagnant": gagnant,
            "verdict": ("le port neuronal bat le classique" if gagnant == "neuronal"
                        else "négatif écrit : le classique reste")}


def _scores(attendus: list[str], predits: list[str]) -> dict:
    n = len(attendus)
    exactitude = round(sum(a == p for a, p in zip(attendus, predits)) / max(1, n), 4)
    rappels: dict[str, float] = {}
    for c in sorted(set(attendus)):
        idx = [i for i, a in enumerate(attendus) if a == c]
        rappels[str(c)] = round(sum(predits[i] == c for i in idx) / max(1, len(idx)), 4)
    macro = round(sum(rappels.values()) / max(1, len(rappels)), 4)
    return {"n": n, "exactitude": exactitude, "recall_macro": macro, "recall": rappels}


def _corps(doc: dict) -> dict:
    return {k: v for k, v in doc.items() if not k.startswith("_")}


def _cles_corps(corps: list[dict]) -> list[str]:
    return [json.dumps(c, ensure_ascii=False, sort_keys=True, separators=(",", ":")) for c in corps]


def _positions_uniques(positions: list | None = None) -> list[tuple[str, dict, int]]:
    if positions is None:
        from tools.interactions.natif_multisurface import _positions_morpion
        positions = _positions_morpion(40, seed=3)
    vus: set[str] = set()
    out: list[tuple[str, dict, int]] = []
    for item in positions:
        if len(item) == 3:
            cle, etat, coup = item
        else:
            etat, coup = item
            cle = json.dumps(etat, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        if cle in vus:
            continue
        vus.add(cle)
        out.append((cle, etat, int(coup)))
    return out


def _controles_negatifs(feats_train: list[dict], y_train: list[int],
                        feats_dev: list[dict], y_dev: list[int],
                        feats_test: list[dict], y_test: list[int], n_classes: int,
                        hidden: int, seed: int) -> dict:
    """Étiquettes permutées, corpus permuté (appariement rompu) et unigramme majoritaire."""
    _exige_numpy()
    rng = np.random.default_rng(seed - 1)
    perm_lab = [int(i) for i in rng.permutation(np.asarray(y_train, dtype=np.int64))]
    m_lab = MLP(n_classes, hidden=hidden, seed=seed).fit(
        feats_train, perm_lab, feats_dev, y_dev)
    p_lab = m_lab.predict(feats_test)
    acc_lab = round(sum(a == b for a, b in zip(p_lab, y_test)) / max(1, len(y_test)), 4)

    ordre = rng.permutation(len(feats_train))
    feats_perm = [feats_train[int(i)] for i in ordre]
    m_cor = MLP(n_classes, hidden=hidden, seed=seed).fit(
        feats_perm, y_train, feats_dev, y_dev)
    p_cor = m_cor.predict(feats_test)
    acc_cor = round(sum(a == b for a, b in zip(p_cor, y_test)) / max(1, len(y_test)), 4)

    compte: dict[int, int] = {}
    for y in y_train:
        compte[int(y)] = compte.get(int(y), 0) + 1
    majoritaire = max(sorted(compte), key=lambda k: compte[k])
    p_uni = [majoritaire] * len(y_test)
    acc_uni = round(sum(a == b for a, b in zip(p_uni, y_test)) / max(1, len(y_test)), 4)
    return {
        "hasard": round(1.0 / max(1, n_classes), 4),
        "etiquettes_permutees": {"exactitude": acc_lab, "chute_vs_modele": None},
        "corpus_permute": {"exactitude": acc_cor, "chute_vs_modele": None},
        "unigramme": {"exactitude": acc_uni, "classe_majoritaire": int(majoritaire)},
    }


def mesurer(positions: list | None = None) -> dict:
    _exige_numpy()
    docs = documents_formats(12)
    # Split stratifié disjoint : 8 train / 2 dev / 2 test (les deux classes partout).
    idx_train, idx_dev, idx_test = [0, 1, 2, 3, 6, 7, 8, 9], [4, 10], [5, 11]
    train_docs = [docs[i] for i in idx_train]
    dev_docs = [docs[i] for i in idx_dev]
    test_docs = [docs[i] for i in idx_test]
    formats = F.formats_ids()

    def surfaces(ds: list[dict]) -> list[tuple[str, str]]:
        return [(F.rendre(_corps(d), fid)["surface"], fid) for d in ds for fid in formats]

    str_tr, str_dv, str_te = surfaces(train_docs), surfaces(dev_docs), surfaces(test_docs)
    s1 = PortN1(formats).entrainer(str_tr, dev=str_dv)
    s1_bis = PortN1(formats).entrainer(str_tr, dev=str_dv)
    y1_te = [fid for _, fid in str_te]
    p1_te = [s1.predire(s) for s, _ in str_te]
    det1 = p1_te == [s1_bis.predire(s) for s, _ in str_te]
    cl1 = sum(F.detecte(s).get("format") == fid for s, fid in str_te) / len(str_te)
    sc1 = _scores(y1_te, p1_te)
    ab1 = _ab("N1 format — drave-n0 (MLP numpy)", cl1, sc1["exactitude"], len(str_te))

    corps_tr = [_corps(d) for d in train_docs]
    corps_dv = [_corps(d) for d in dev_docs]
    corps_te = [_corps(d) for d in test_docs]
    y_tr2 = [d["_classe"] for d in train_docs]
    y_dv2 = [d["_classe"] for d in dev_docs]
    y_te2 = [d["_classe"] for d in test_docs]
    s2 = PortN2(["classe-a", "classe-b"]).entrainer(
        corps_tr, y_tr2, dev=list(zip(corps_dv, y_dv2)))
    s2_bis = PortN2(["classe-a", "classe-b"]).entrainer(
        corps_tr, y_tr2, dev=list(zip(corps_dv, y_dv2)))
    p2_te = [s2.predire(c) for c in corps_te]
    det2 = p2_te == [s2_bis.predire(c) for c in corps_te]
    sc2 = _scores(y_te2, p2_te)
    cl2 = sonde(list(zip(corps_tr, y_tr2)), list(zip(corps_te, y_te2)),
                lambda c: features_texte(aplatir(c)))["exactitude"]
    ab2 = _ab("N2 classe — drave-n0 (MLP numpy)", cl2, sc2["exactitude"], len(corps_te))

    phi_ok = 0
    for d in docs:
        corps = _corps(d)
        vecs = []
        for fid in formats:
            lec = F.lire(F.rendre(corps, fid)["surface"], fid)
            if not lec.get("ok"):
                vecs = []
                break
            vecs.append(tuple(s2.phi(lec["corps"])))
        if len(vecs) == len(formats) and len(set(vecs)) == 1:
            phi_ok += 1

    pos = _positions_uniques(positions)
    n = len(pos)
    if n >= 6:
        n_test = max(2, n // 5)
        n_dev = max(2, n // 5)
        tr_p, dv_p, te_p = pos[:n - n_dev - n_test], pos[n - n_dev - n_test:n - n_test], pos[n - n_test:]
    else:
        tr_p, dv_p, te_p = pos, [], pos
    s3 = PortN3(["morpion.jouer"]).entrainer(
        [e for _, e, _ in tr_p], [c for _, _, c in tr_p],
        dev=[(e, c) for _, e, c in dv_p] or None)
    s3_bis = PortN3(["morpion.jouer"]).entrainer(
        [e for _, e, _ in tr_p], [c for _, _, c in tr_p],
        dev=[(e, c) for _, e, c in dv_p] or None)
    y3_te = [c for _, _, c in te_p]
    p3_te = [s3.predire(e) for _, e, _ in te_p]
    det3 = p3_te == [s3_bis.predire(e) for _, e, _ in te_p]
    sc3 = _scores([str(c) for c in y3_te], [str(c) for c in p3_te])
    cl3 = sum(MO.decision(e, "exact").get("decision", {}).get("coup", {}).get("case") == c
              for _, e, c in te_p) / max(1, len(te_p))
    ab3 = _ab("N3 politique — drave-n0 (MLP numpy)", cl3, sc3["exactitude"], len(te_p))

    ctr1 = _controles_negatifs(
        [features_texte(s) for s, _ in str_tr], [formats.index(f) for _, f in str_tr],
        [features_texte(s) for s, _ in str_dv], [formats.index(f) for _, f in str_dv],
        [features_texte(s) for s, _ in str_te], [formats.index(f) for _, f in str_te],
        len(formats), 16, 7)
    ctr1["etiquettes_permutees"]["chute_vs_modele"] = round(
        sc1["exactitude"] - ctr1["etiquettes_permutees"]["exactitude"], 4)
    ctr1["corpus_permute"]["chute_vs_modele"] = round(
        sc1["exactitude"] - ctr1["corpus_permute"]["exactitude"], 4)
    ctr2 = _controles_negatifs(
        [features_texte(aplatir(c)) for c in corps_tr],
        [0 if y == "classe-a" else 1 for y in y_tr2],
        [features_texte(aplatir(c)) for c in corps_dv], [0 if y == "classe-a" else 1 for y in y_dv2],
        [features_texte(aplatir(c)) for c in corps_te], [0 if y == "classe-a" else 1 for y in y_te2],
        2, 16, 11)
    ctr2["etiquettes_permutees"]["chute_vs_modele"] = round(
        sc2["exactitude"] - ctr2["etiquettes_permutees"]["exactitude"], 4)
    ctr2["corpus_permute"]["chute_vs_modele"] = round(
        sc2["exactitude"] - ctr2["corpus_permute"]["exactitude"], 4)
    ctr3 = _controles_negatifs(
        [PortN3._features(e) for _, e, _ in tr_p], [c for _, _, c in tr_p],
        [PortN3._features(e) for _, e, _ in dv_p], [c for _, _, c in dv_p],
        [PortN3._features(e) for _, e, _ in te_p], [c for _, _, c in te_p],
        9, 16, 13)
    ctr3["etiquettes_permutees"]["chute_vs_modele"] = round(
        sc3["exactitude"] - ctr3["etiquettes_permutees"]["exactitude"], 4)
    ctr3["corpus_permute"]["chute_vs_modele"] = round(
        sc3["exactitude"] - ctr3["corpus_permute"]["exactitude"], 4)

    # Disjoint et absence de fuite (documents, surfaces, corps, états).
    docs_disjoints = not (set(idx_train) & set(idx_dev) or
                          set(idx_train) & set(idx_test) or set(idx_dev) & set(idx_test))
    fuite_surfaces = len(set(str_tr) & set(str_te))
    fuite_corps = len(set(_cles_corps(corps_tr)) & set(_cles_corps(corps_te)))
    fuite_etats = len({k for k, _, _ in tr_p} & {k for k, _, _ in te_p})

    refus = {}
    for nom, appel, code in [
        ("non_entraine_n1", lambda: PortN1(formats).predire("TITRE: x\n"), "PORT_NON_ENTRAINE"),
        ("non_entraine_n2", lambda: PortN2(["classe-a"]).predire({"type": "document"}),
         "PORT_NON_ENTRAINE"),
        ("non_entraine_n3", lambda: PortN3(["morpion.jouer"]).predire({"corps": {}}),
         "PORT_NON_ENTRAINE"),
        ("hors_domaine_n2", lambda: PortN2(["classe-a"], entraine=True).predire(
            {"type": "document"}, tache="autre"), "HORS_DOMAINE"),
        ("hors_domaine_n3", lambda: PortN3(["morpion.jouer"], entraine=True).predire(
            {"corps": {}}, action="maths.calculer"), "HORS_DOMAINE"),
    ]:
        try:
            appel()
            refus[nom] = False
        except Refus as exc:
            refus[nom] = exc.code == code

    ab = [ab1, ab2, ab3]
    return {
        "schema": "drave.mesure.i09_drave_n0",
        "version": 1,
        "modele": "drave-n0",
        "architecture": {"type": "MLP", "couche_cachee": "tanh", "sortie": "softmax",
                         "hidden": 16, "optimiseur": "adam", "lr": 0.05, "l2": 1e-4,
                         "epochs_max": 250, "patience": 25, "init": "seedee (numpy)",
                         "early_stop": "dev, meilleur poids restaure", "numpy": True,
                         "torch": False},
        "split": {"train": len(idx_train), "dev": len(idx_dev), "test": len(idx_test),
                  "stratifie": True, "documents_disjoints": bool(docs_disjoints),
                  "fuite": {"surfaces_train_test": fuite_surfaces,
                            "corps_train_test": fuite_corps,
                            "etats_train_test": fuite_etats}},
        "tailles": {
            "N1": {"n_train": len(str_tr), "n_dev": len(str_dv), "n_test": len(str_te),
                   "dim_entree": len(s1.modele.vocab) if s1.modele else 0,
                   "n_classes": len(formats),
                   "epochs": s1.modele.epochs_effectifs if s1.modele else 0},
            "N2": {"n_train": len(corps_tr), "n_dev": len(corps_dv), "n_test": len(corps_te),
                   "dim_entree": len(s2.modele.vocab) if s2.modele else 0,
                   "n_classes": 2, "phi_dim": 16,
                   "epochs": s2.modele.epochs_effectifs if s2.modele else 0},
            "N3": {"n_train": len(tr_p), "n_dev": len(dv_p), "n_test": len(te_p),
                   "dim_entree": len(s3.modele.vocab) if s3.modele else 0,
                   "n_classes": 9,
                   "epochs": s3.modele.epochs_effectifs if s3.modele else 0},
        },
        "scores": {"N1": sc1, "N2": sc2, "N3": sc3},
        "ab": ab,
        "classique_gagne_partout": all(x["gagnant"] == "classique" for x in ab),
        "phi_invariant_format": phi_ok, "phi_total": len(docs),
        "formats_verifies": len(formats),
        "determinisme": {"N1": bool(det1), "N2": bool(det2), "N3": bool(det3),
                         "toutes": bool(det1 and det2 and det3)},
        "controles_negatifs": {"N1": ctr1, "N2": ctr2, "N3": ctr3},
        "refus": refus,
        "limites": [
            "torch absent : entraînement numpy seulement, pas de modèle natif Rust/DRVM ici",
            "tête drave-n0 hors du bloc DRVM (DRVM inchangée) ; N2/N3 sur corpus jouet",
            "B13/T15 absents : pas de comparaison de lignes budget/latence",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mesure", metavar="JSON", default=None)
    a = ap.parse_args(argv)
    if a.mesure:
        m = mesurer()
        p = pathlib.Path(a.mesure)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
                     encoding="utf-8")
        for x in m["ab"]:
            print(f"  {x['tache']} : classique {x['classique']} vs drave-n0 {x['neuronal']}"
                  f" → {x['gagnant']}")
        print(f"  φ invariant {m['phi_invariant_format']}/{m['phi_total']}"
              f" · déterminisme {m['determinisme']['toutes']}"
              f" · écrit : {p}")
        return 0
    print("usage : --mesure JSON")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
