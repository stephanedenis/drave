//! rsn_blocs.rs — N6.6f suite : les blocs `identite` et `flou` exécutés par le moteur Rust.
//!
//! POURQUOI. Le moteur Python (`tools/rsn_blocs.py`) exécute les blocs sur la surface lue par
//! l'instrument (le décomposeur anglais). Le Rust n'a pas le lexique : il reçoit l'**entrée
//! structurée** `{atomes, ordre, niveaux, degres, inconnus, contenus}` (et en option
//! `confiance`, `fonction`, `langue`, `jetons`) et produit le **document RSN canonique**
//! — mêmes octets, même hash, même produit que `rsn_blocs.executer_sur_entree`.
//!
//! - bloc `identite` (M) : `atomes`, `ordre`, `niveaux` -> corps exact, produit de premiers
//!   (`rsn::produit`), hash SHA-256 du corps canonique (`rsn::canonique` + `sha256.rs`) ;
//! - bloc `flou` (F) : degrés + couverture -> `statut_l3` (τ_haut = 0,01), `inconnu`,
//!   `couverture`, `confiance`, `fonction`, `langue` ;
//! - assemblage : le document canonique à six clés (`annotation`, `corps`, `format`,
//!   `identites`, `sha256`, `version`), clés triées, séparateurs `,` et `:`, UTF-8 ;
//! - trace : `{blocs: [{id, kind, sortie}], hash, produit}`, identique à celle de Python.
//!
//! REFUS. Un kind inconnu (`RSN_BLOC`), une entrée malformée (`RSN_ENTREE`, `RSN_ATOME`,
//! `RSN_COMPTE`, `RSN_ORDRE`, `RSN_NIVEAUX`) sont refusés et **nommés** — jamais ignorés.

use std::collections::BTreeMap;

use crate::rsn::{canonique, echappe, parse_json, produit, symbole_connu, Json};

pub const TAU_HAUT: f64 = 0.01;

#[derive(Debug, Clone)]
pub struct RefusRsn {
    pub code: String,
    pub message: String,
}

impl RefusRsn {
    pub fn new(code: &str, message: impl Into<String>) -> Self {
        Self { code: code.to_string(), message: message.into() }
    }
}

impl std::fmt::Display for RefusRsn {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "{} ({})", self.code, self.message)
    }
}

/// Le rendu Python de `json.dumps(float)` : représentation la plus courte qui
/// revient au même f64, notation scientifique si exposant < -4 ou >= 16, `.0`
/// ajouté aux flottants entiers. C'est ce qui rend le document **identique octet
/// pour octet** à `rsn_codec.canonique` (json.dumps sort_keys=True).
pub fn python_float_repr(x: f64) -> String {
    if x == 0.0 {
        return if x.is_sign_negative() { "-0.0".into() } else { "0.0".into() };
    }
    if x.is_nan() || x.is_infinite() {
        return "null".into();
    }
    let e = format!("{:e}", x); // plus courte mantisse qui round-trip, ex. "1.87228e-1"
    let (mant, exp_s) = e.split_once('e').unwrap_or((&e, "0"));
    let exp: i32 = exp_s.parse().unwrap_or(0);
    if exp < -4 || exp >= 16 {
        let signe = if exp >= 0 { '+' } else { '-' };
        format!("{}e{}{:02}", mant, signe, exp.abs())
    } else {
        let mut s = format!("{}", x);
        if !s.contains('.') && !s.contains('e') && !s.contains('E') {
            s.push_str(".0");
        }
        s
    }
}

/// L'arrondi de Python `round(x, decimales)` pour les valeurs de l'annotation
/// (décimales dans [0,1] en pratique) : le formatage décimal de Rust arrondit
/// la valeur binaire exacte, puis on relit le flottant.
fn arrondir(x: f64, decimales: usize) -> f64 {
    if !x.is_finite() {
        return x;
    }
    format!("{:.*}", decimales, x).parse::<f64>().unwrap_or(x)
}

fn champ<'a>(o: &'a [(String, Json)], nom: &str) -> Option<&'a Json> {
    o.iter().find(|(k, _)| k == nom).map(|(_, v)| v)
}

fn requis<'a>(o: &'a [(String, Json)], nom: &str) -> Result<&'a Json, RefusRsn> {
    champ(o, nom).ok_or_else(|| RefusRsn::new("RSN_ENTREE", format!("clé absente : {nom}")))
}

fn entier_positif(ou: &str, j: &Json) -> Result<u64, RefusRsn> {
    match j {
        Json::Num(x) if x.is_finite() && *x >= 0.0 && x.fract() == 0.0 => Ok(*x as u64),
        _ => Err(RefusRsn::new("RSN_ENTREE", format!("{ou} invalide"))),
    }
}

struct Entree {
    atomes: BTreeMap<String, u64>,
    ordre: String,
    niveaux: Vec<String>,
    degres: BTreeMap<String, f64>,
    inconnus: u64,
    contenus: u64,
    jetons: u64,
    confiance: Option<f64>,
    fonction: f64,
    langue: String,
    preuve: Option<Json>,
}

const CLES_ENTREE: &[&str] = &[
    "atomes", "ordre", "niveaux", "degres", "inconnus", "contenus",
    "confiance", "fonction", "langue", "jetons",
];
const CLES_PREUVE: &[&str] = &["preuve_hex", "type_hex", "empreinte"];

fn parse_entree_racine(root: &Json) -> Result<Entree, RefusRsn> {
    let o = match root {
        Json::Obj(o) => o,
        _ => return Err(RefusRsn::new("RSN_ENTREE", "l'entrée doit être un objet")),
    };
    for (k, _) in o {
        if k == "preuve" {
            continue;
        }
        if !CLES_ENTREE.contains(&k.as_str()) {
            return Err(RefusRsn::new("RSN_ENTREE", format!("clé inconnue dans l'entrée : {k}")));
        }
    }
    let preuve = champ(o, "preuve").cloned();
    let mut atomes = BTreeMap::new();
    match requis(o, "atomes")? {
        Json::Obj(a) => {
            for (s, v) in a {
                if !symbole_connu(s) {
                    return Err(RefusRsn::new("RSN_ATOME", format!("atome inconnu : {s}")));
                }
                let n = match v {
                    Json::Num(x) if x.is_finite() && *x >= 0.0 && x.fract() == 0.0 => *x as u64,
                    _ => return Err(RefusRsn::new(
                        "RSN_COMPTE", format!("compte invalide pour {s}"))),
                };
                atomes.insert(s.clone(), n);
            }
        }
        _ => return Err(RefusRsn::new("RSN_ENTREE", "atomes doit être un objet")),
    }
    let ordre = match requis(o, "ordre")? {
        Json::Str(s) => s.clone(),
        _ => return Err(RefusRsn::new("RSN_ENTREE", "ordre doit être une chaîne")),
    };
    let niveaux = match requis(o, "niveaux")? {
        Json::Arr(a) => {
            let mut n = Vec::new();
            for v in a {
                match v {
                    Json::Str(s) => n.push(s.clone()),
                    _ => return Err(RefusRsn::new("RSN_NIVEAUX", "niveaux doit être une liste de chaînes")),
                }
            }
            n
        }
        _ => return Err(RefusRsn::new("RSN_NIVEAUX", "niveaux doit être une liste de chaînes")),
    };
    if ordre.chars().any(|c| c != '·' && !symbole_connu(&c.to_string())) {
        return Err(RefusRsn::new("RSN_ORDRE", "symbole inconnu dans ordre"));
    }
    if niveaux.len() != ordre.chars().count() {
        return Err(RefusRsn::new("RSN_NIVEAUX", "len(niveaux) != len(ordre)"));
    }
    let mut degres = BTreeMap::new();
    match requis(o, "degres")? {
        Json::Obj(d) => {
            for (s, v) in d {
                if !symbole_connu(s) {
                    return Err(RefusRsn::new(
                        "RSN_ATOME", format!("atome inconnu dans degres : {s}")));
                }
                match v {
                    Json::Num(x) if x.is_finite() => {
                        degres.insert(s.clone(), *x);
                    }
                    _ => return Err(RefusRsn::new(
                        "RSN_ENTREE", format!("degré invalide pour {s}"))),
                }
            }
        }
        _ => return Err(RefusRsn::new("RSN_ENTREE", "degres doit être un objet")),
    }
    let inconnus = entier_positif("inconnus", requis(o, "inconnus")?)?;
    let contenus = entier_positif("contenus", requis(o, "contenus")?)?;
    let jetons = match champ(o, "jetons") {
        None => ordre.chars().count() as u64,
        Some(v) => entier_positif("jetons", v)?,
    };
    let confiance = match champ(o, "confiance") {
        None | Some(Json::Null) => None,
        Some(Json::Num(x)) if x.is_finite() => Some(*x),
        Some(_) => return Err(RefusRsn::new("RSN_ENTREE", "confiance invalide")),
    };
    let fonction = match champ(o, "fonction") {
        None | Some(Json::Null) => {
            let num = jetons as i128 - contenus as i128;
            arrondir(num as f64 / jetons.max(1) as f64, 4)
        }
        Some(Json::Num(x)) if x.is_finite() => *x,
        Some(_) => return Err(RefusRsn::new("RSN_ENTREE", "fonction invalide")),
    };
    let langue = match champ(o, "langue") {
        None => "eng".to_string(),
        Some(Json::Str(s)) => s.clone(),
        Some(_) => return Err(RefusRsn::new("RSN_ENTREE", "langue doit être une chaîne")),
    };
    Ok(Entree { atomes, ordre, niveaux, degres, inconnus, contenus, jetons,
                confiance, fonction, langue, preuve })
}

fn parse_blocs(arg: Option<&str>) -> Result<Vec<(String, String)>, RefusRsn> {
    let brut = arg.unwrap_or("identite,flou");
    let noms: Vec<String> = brut.split(',').map(|s| s.trim().to_string())
        .filter(|s| !s.is_empty()).collect();
    if noms.is_empty() {
        return Err(RefusRsn::new("RSN_BLOC", "aucun bloc à exécuter"));
    }
    let mut config: Vec<(String, String)> = Vec::new();
    for nom in noms {
        if !crate::drvm::RSN_KINDS.contains(&nom.as_str()) {
            return Err(RefusRsn::new("RSN_BLOC", format!("kind de bloc inconnu : {nom}")));
        }
        if config.iter().any(|(id, _)| id == &nom) {
            return Err(RefusRsn::new("RSN_BLOC", format!("bloc dupliqué : {nom}")));
        }
        if config.iter().any(|(_, kind)| kind == &nom) {
            return Err(RefusRsn::new("RSN_BLOC", format!("kind dupliqué : {nom}")));
        }
        config.push((nom.clone(), nom));
    }
    let kinds: Vec<&str> = config.iter().map(|(_, k)| k.as_str()).collect();
    if kinds == ["preuve"] {
        return Ok(config);
    }
    let manque: Vec<&str> = ["identite", "flou"].iter()
        .filter(|k| !config.iter().any(|(_, kind)| kind == *k))
        .copied().collect();
    if !manque.is_empty() {
        return Err(RefusRsn::new(
            "RSN_BLOC", format!("composition incomplète, blocs manquants : {}", manque.join(", "))));
    }
    Ok(config)
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct PreuveSortie {
    pub verdict: &'static str,
    pub code: &'static str,
    pub rsn_valide: bool,
    pub rsn_sha256: Option<String>,
}

#[derive(Debug)]
pub struct Execution {
    pub document_canonique: String,
    pub trace_json: String,
    pub hash: String,
    pub produit: String,
    pub preuve_seule: bool,
    pub preuve_json: Option<String>,
    pub resultat_json: Option<String>,
}

fn preuve_json(o: &PreuveSortie) -> String {
    let mut s = String::from("{\"code\":\"");
    s.push_str(&echappe(o.code));
    s.push('"');
    if let Some(sha) = &o.rsn_sha256 {
        s.push_str(",\"rsn_sha256\":\"");
        s.push_str(&echappe(sha));
        s.push('"');
    }
    s.push_str(",\"rsn_valide\":");
    s.push_str(if o.rsn_valide { "true" } else { "false" });
    s.push_str(",\"verdict\":\"");
    s.push_str(&echappe(o.verdict));
    s.push_str("\"}");
    s
}

fn extraire_preuve(root: &Json) -> Result<(Vec<(String, Json)>, Option<Json>), RefusRsn> {
    let o = match root {
        Json::Obj(o) => o,
        _ => return Err(RefusRsn::new("PREUVE_ENTREE", "la preuve doit être un objet")),
    };
    if let Some(p) = champ(o, "preuve") {
        let mut plates: Vec<String> = o
            .iter()
            .filter(|(k, _)| k != "preuve" && k != "rsn")
            .map(|(k, _)| k.clone())
            .collect();
        if !plates.is_empty() {
            plates.sort();
            return Err(RefusRsn::new(
                "PREUVE_CLE",
                format!("clé inconnue dans la preuve : {}", plates.join(", ")),
            ));
        }
        let po = match p {
            Json::Obj(po) => po,
            _ => return Err(RefusRsn::new("PREUVE_ENTREE", "preuve doit être un objet")),
        };
        let mut inconnues: Vec<String> = po
            .iter()
            .filter(|(k, _)| !CLES_PREUVE.contains(&k.as_str()))
            .map(|(k, _)| k.clone())
            .collect();
        if !inconnues.is_empty() {
            inconnues.sort();
            return Err(RefusRsn::new(
                "PREUVE_CLE",
                format!("clé inconnue dans la preuve : {}", inconnues.join(", ")),
            ));
        }
        let doc_rsn = match champ(o, "rsn") {
            None => None,
            Some(Json::Obj(ro)) => Some(Json::Obj(ro.clone())),
            Some(_) => {
                return Err(RefusRsn::new(
                    "RSN_FORMAT",
                    "document RSN de la preuve refusé",
                ))
            }
        };
        Ok((po.clone(), doc_rsn))
    } else {
        let mut inconnues: Vec<String> = o
            .iter()
            .filter(|(k, _)| !CLES_PREUVE.contains(&k.as_str()) && k != "rsn")
            .map(|(k, _)| k.clone())
            .collect();
        if !inconnues.is_empty() {
            inconnues.sort();
            return Err(RefusRsn::new(
                "PREUVE_CLE",
                format!("clé inconnue dans la preuve : {}", inconnues.join(", ")),
            ));
        }
        let payload: Vec<(String, Json)> = o
            .iter()
            .filter(|(k, _)| CLES_PREUVE.contains(&k.as_str()))
            .cloned()
            .collect();
        let doc_rsn = match champ(o, "rsn") {
            None => None,
            Some(Json::Obj(ro)) => Some(Json::Obj(ro.clone())),
            Some(_) => {
                return Err(RefusRsn::new(
                    "RSN_FORMAT",
                    "document RSN de la preuve refusé",
                ))
            }
        };
        Ok((payload, doc_rsn))
    }
}

fn bloc_preuve(
    payload: &[(String, Json)],
    doc_rsn: Option<&Json>,
    noyau: &crate::cic::Kernel,
) -> Result<PreuveSortie, RefusRsn> {
    let mut inconnues: Vec<String> = payload
        .iter()
        .filter(|(k, _)| !CLES_PREUVE.contains(&k.as_str()))
        .map(|(k, _)| k.clone())
        .collect();
    if !inconnues.is_empty() {
        inconnues.sort();
        return Err(RefusRsn::new(
            "PREUVE_CLE",
            format!("clé inconnue dans la preuve : {}", inconnues.join(", ")),
        ));
    }
    let mut rsn_sha: Option<String> = None;
    if let Some(doc) = doc_rsn {
        let refus = crate::rsn::verifier_json(doc);
        if !refus.is_empty() {
            return Err(RefusRsn::new(
                &refus.join(","),
                "document RSN de la preuve refusé",
            ));
        }
        if let Json::Obj(o) = doc {
            if let Some(Json::Str(s)) = champ(o, "sha256") {
                rsn_sha = Some(s.clone());
            }
        }
    }
    let rsn_valide = doc_rsn.is_some();
    for cle in CLES_PREUVE {
        if !matches!(champ(payload, cle), Some(Json::Str(s)) if !s.is_empty()) {
            return Ok(PreuveSortie {
                verdict: "refus",
                code: "PREUVE_ENTREE",
                rsn_valide,
                rsn_sha256: rsn_sha,
            });
        }
    }
    let phex = match champ(payload, "preuve_hex") {
        Some(Json::Str(s)) => s.clone(),
        _ => unreachable!(),
    };
    let thex = match champ(payload, "type_hex") {
        Some(Json::Str(s)) => s.clone(),
        _ => unreachable!(),
    };
    let emp = match champ(payload, "empreinte") {
        Some(Json::Str(s)) => s.clone(),
        _ => unreachable!(),
    };
    let j = crate::cic::juger_hex(&phex, &thex, &emp, noyau);
    Ok(PreuveSortie {
        verdict: j.verdict,
        code: j.code,
        rsn_valide,
        rsn_sha256: rsn_sha,
    })
}

fn charger_noyau() -> Result<crate::cic::Kernel, RefusRsn> {
    crate::cic::noyau_embarque()
        .map_err(|e| RefusRsn::new("RSN_PREUVE_CORPUS", e))
}

fn executer_preuve_seule(texte: &str) -> Result<Execution, RefusRsn> {
    let root = parse_json(texte)
        .map_err(|e| RefusRsn::new("RSN_ENTREE", format!("JSON invalide : {e}")))?;
    let (payload, doc_rsn) = extraire_preuve(&root)?;
    let noyau = charger_noyau()?;
    let sortie = bloc_preuve(&payload, doc_rsn.as_ref(), &noyau)?;
    let pj = preuve_json(&sortie);
    let trace_json = format!(
        "{{\"blocs\":[{{\"id\":\"preuve\",\"kind\":\"preuve\",\"sortie\":{}}}],\"hash\":null,\"produit\":null}}",
        pj
    );
    let resultat_json = format!(
        "{{\"blocs\":[{{\"id\":\"preuve\",\"kind\":\"preuve\"}}],\"preuve\":{},\"schema\":\"drave.rsn-execution\",\"trace\":{},\"version\":1}}",
        pj, trace_json
    );
    Ok(Execution {
        document_canonique: String::new(),
        trace_json,
        hash: String::new(),
        produit: String::new(),
        preuve_seule: true,
        preuve_json: Some(pj),
        resultat_json: Some(resultat_json),
    })
}

/// Exécute le bloc `preuve` seul sur une entrée plate ou enveloppée.
pub fn executer_preuve_entree(texte: &str, blocs: Option<&str>) -> Result<Execution, RefusRsn> {
    if let Some(b) = blocs {
        let noms: Vec<String> = b
            .split(',')
            .map(|s| s.trim().to_string())
            .filter(|s| !s.is_empty())
            .collect();
        if noms.is_empty() {
            return Err(RefusRsn::new("RSN_BLOC", "aucun bloc à exécuter"));
        }
        for nom in &noms {
            if !crate::drvm::RSN_KINDS.contains(&nom.as_str()) {
                return Err(RefusRsn::new(
                    "RSN_BLOC",
                    format!("kind de bloc inconnu : {nom}"),
                ));
            }
        }
        if noms.len() != 1 || noms[0] != "preuve" {
            return Err(RefusRsn::new(
                "RSN_BLOC",
                "le mode preuve exécute le bloc preuve seul",
            ));
        }
    }
    executer_preuve_seule(texte)
}

/// Exécute les blocs sur une entrée structurée JSON (identite, flou, et preuve optionnel).
pub fn executer_entree(texte: &str, blocs: Option<&str>) -> Result<Execution, RefusRsn> {
    let config = parse_blocs(blocs)?;
    let kinds: Vec<&str> = config.iter().map(|(_, k)| k.as_str()).collect();
    if kinds == ["preuve"] {
        return executer_preuve_seule(texte);
    }
    let root = parse_json(texte)
        .map_err(|e| RefusRsn::new("RSN_ENTREE", format!("JSON invalide : {e}")))?;
    let avec_preuve = kinds.contains(&"preuve");
    if !avec_preuve {
        if let Json::Obj(o) = &root {
            if champ(o, "preuve").is_some() {
                return Err(RefusRsn::new(
                    "RSN_ENTREE",
                    "clé inconnue dans l'entrée : preuve",
                ));
            }
        }
    }
    let e = parse_entree_racine(&root)?;
    let payload_preuve: Option<Vec<(String, Json)>> = if avec_preuve {
        match &e.preuve {
            Some(Json::Obj(o)) => {
                let mut inconnues: Vec<String> = o
                    .iter()
                    .filter(|(k, _)| !CLES_PREUVE.contains(&k.as_str()))
                    .map(|(k, _)| k.clone())
                    .collect();
                if !inconnues.is_empty() {
                    inconnues.sort();
                    return Err(RefusRsn::new(
                        "PREUVE_CLE",
                        format!("clé inconnue dans la preuve : {}", inconnues.join(", ")),
                    ));
                }
                Some(o.clone())
            }
            Some(_) => {
                return Err(RefusRsn::new(
                    "PREUVE_ENTREE",
                    "preuve doit être un objet",
                ))
            }
            None => return Err(RefusRsn::new("RSN_ENTREE", "clé absente : preuve")),
        }
    } else {
        None
    };
    let atomes_pos: Vec<(String, u64)> = e.atomes.iter()
        .filter(|(_, n)| **n > 0).map(|(k, n)| (k.clone(), *n)).collect();
    let corps = canonique(&atomes_pos, &e.ordre, &e.niveaux);
    let hash = crate::sha256::hex_digest(corps.as_bytes());
    let prod = produit(&atomes_pos)
        .ok_or_else(|| RefusRsn::new("RSN_ATOME", "symbole inconnu dans atomes"))?;
    let refus = crate::rsn::valider(&atomes_pos, &e.ordre, &e.niveaux,
                                    Some(&hash), Some(&prod));
    if !refus.is_empty() {
        return Err(RefusRsn::new(&refus.join(","), "document RSN refusé"));
    }

    // bloc `flou` : les degrés bruts fixent le statut, l'annotation est arrondie.
    let denom = e.contenus.max(1) as f64;
    let ratio = e.inconnus as f64 / denom;
    let inconnu = arrondir(ratio, 4);
    let couverture = arrondir(1.0 - ratio, 4);
    let mut statut: BTreeMap<String, &'static str> = BTreeMap::new();
    for (a, v) in &e.degres {
        let s = if *v >= TAU_HAUT {
            "vrai"
        } else if *v > 0.0 || e.inconnus > 0 {
            "inconnu"
        } else {
            "faux"
        };
        statut.insert(a.clone(), s);
    }
    let compte = |cible: &str| statut.values().filter(|v| **v == cible).count();

    let mut ann = String::from("{\"confiance\":");
    match e.confiance {
        Some(x) => ann.push_str(&python_float_repr(x)),
        None => ann.push_str("null"),
    }
    ann.push_str(",\"couverture\":");
    ann.push_str(&python_float_repr(couverture));
    ann.push_str(",\"degres\":{");
    for (i, (a, v)) in e.degres.iter().enumerate() {
        if i > 0 {
            ann.push(',');
        }
        ann.push('"');
        ann.push_str(&echappe(a));
        ann.push_str("\":");
        ann.push_str(&python_float_repr(arrondir(*v, 6)));
    }
    ann.push_str("},\"fonction\":");
    ann.push_str(&python_float_repr(e.fonction));
    ann.push_str(",\"inconnu\":");
    ann.push_str(&python_float_repr(inconnu));
    ann.push_str(",\"langue\":\"");
    ann.push_str(&echappe(&e.langue));
    ann.push_str("\",\"statut_l3\":{");
    for (i, (a, v)) in statut.iter().enumerate() {
        if i > 0 {
            ann.push(',');
        }
        ann.push('"');
        ann.push_str(&echappe(a));
        ann.push_str("\":\"");
        ann.push_str(v);
        ann.push('"');
    }
    ann.push_str("}}");

    let document = format!(
        "{{\"annotation\":{},\"corps\":{},\"format\":\"RSN\",\"identites\":{{\"hash\":\"{}\",\"produit\":\"{}\"}},\"sha256\":\"{}\",\"version\":0}}",
        ann, corps, hash, echappe(&prod), hash);

    let mut preuve_sortie_json: Option<String> = None;
    if let Some(payload) = payload_preuve.as_ref() {
        if let Err(refus) = crate::rsn::valider_document(&document) {
            return Err(RefusRsn::new(
                &refus.join(","),
                "le document composé est refusé",
            ));
        }
        let doc_rsn = parse_json(&document).map_err(|e| {
            RefusRsn::new("RSN_FORMAT", format!("document composé illisible : {e}"))
        })?;
        let noyau = charger_noyau()?;
        let sortie = bloc_preuve(payload, Some(&doc_rsn), &noyau)?;
        preuve_sortie_json = Some(preuve_json(&sortie));
    }

    let mut trace_blocs = Vec::new();
    for (id, kind) in &config {
        let sortie = match kind.as_str() {
            "identite" => {
                format!("{{\"hash\":\"{}\",\"produit_chiffres\":{}}}", hash, prod.chars().count())
            }
            "flou" => format!(
                "{{\"couverture\":{},\"inconnu\":{},\"statut_l3\":{{\"faux\":{},\"inconnu\":{},\"vrai\":{}}}}}",
                python_float_repr(couverture), python_float_repr(inconnu),
                compte("faux"), compte("inconnu"), compte("vrai")),
            "preuve" => preuve_sortie_json
                .clone()
                .unwrap_or_else(|| "null".to_string()),
            autre => {
                return Err(RefusRsn::new(
                    "RSN_BLOC",
                    format!("kind de bloc inconnu : {autre}"),
                ))
            }
        };
        trace_blocs.push(format!(
            "{{\"id\":\"{}\",\"kind\":\"{}\",\"sortie\":{}}}",
            echappe(id), echappe(kind), sortie));
    }
    let trace_json = format!(
        "{{\"blocs\":[{}],\"hash\":\"{}\",\"produit\":\"{}\"}}",
        trace_blocs.join(","), hash, echappe(&prod));

    Ok(Execution {
        document_canonique: document,
        trace_json,
        hash,
        produit: prod,
        preuve_seule: false,
        preuve_json: preuve_sortie_json,
        resultat_json: None,
    })
}

#[cfg(test)]
mod tests {
    use super::*;

    fn entree_simple() -> String {
        // Un mini-texte à deux atomes, deux tokens de contenu, un inconnu absent.
        r#"{"atomes":{"∃":1,"∆":1},"ordre":"·∃·∆","niveaux":["a","b","c","d"],"degres":{"∃":0.5,"∆":0.25,"∼":0.25},"inconnus":0,"contenus":2,"confiance":0.9,"fonction":0.2,"langue":"eng"}"#.to_string()
    }

    #[test]
    fn document_canonique_et_trace() {
        let r = executer_entree(&entree_simple(), None).expect("exécution");
        assert_eq!(r.produit, "6");
        let corps = canonique(&[("∃".to_string(), 1), ("∆".to_string(), 1)],
                              "·∃·∆", &["a".to_string(), "b".to_string(), "c".to_string(), "d".to_string()]);
        let h = crate::sha256::hex_digest(corps.as_bytes());
        assert_eq!(r.hash, h);
        assert!(r.document_canonique.starts_with(
            "{\"annotation\":{\"confiance\":0.9,\"couverture\":1.0,"));
        assert!(r.document_canonique.contains(
            "\"degres\":{\"∃\":0.5,\"∆\":0.25,\"∼\":0.25}"));
        assert!(r.document_canonique.contains("\"statut_l3\":{\"∃\":\"vrai\",\"∆\":\"vrai\",\"∼\":\"vrai\"}"));
        assert!(r.document_canonique.contains(&format!("\"sha256\":\"{h}\",\"version\":0}}")));
        assert!(r.trace_json.contains(&format!("\"hash\":\"{h}\"")));
        assert!(r.trace_json.contains("\"produit\":\"6\""));
        assert!(r.trace_json.contains("\"produit_chiffres\":1"));
    }

    #[test]
    fn flou_statut_et_arrondis() {
        let e = r#"{"atomes":{"∃":2},"ordre":"∃∃","niveaux":["a","b"],"degres":{"∃":0.0,"∆":0.001,"∼":0.5},"inconnus":1,"contenus":4}"#;
        let r = executer_entree(e, None).unwrap();
        // ∃ = 0.0 et inconnus > 0 -> inconnu ; ∆ = 0.001 < 0.01 -> inconnu ; ∼ = 0.5 -> vrai
        assert!(r.document_canonique.contains("\"couverture\":0.75,\"degres\""));
        assert!(r.document_canonique.contains("\"inconnu\":0.25,\"langue\":\"eng\",\"statut_l3\""));
        assert!(r.document_canonique.contains("\"statut_l3\":{\"∃\":\"inconnu\",\"∆\":\"inconnu\",\"∼\":\"vrai\"}"));
        // fonction non fournie : (2 - 4) / 2 = -1.0
        assert!(r.document_canonique.contains("\"fonction\":-1.0"));
        // confiance absente -> null, langue défaut eng
        assert!(r.document_canonique.contains("\"confiance\":null"));
        assert!(r.document_canonique.contains("\"langue\":\"eng\""));
    }

    #[test]
    fn refus_nommes() {
        let r = executer_entree(&entree_simple(), Some("identite,inconnu")).unwrap_err();
        assert_eq!(r.code, "RSN_BLOC");
        assert!(r.message.contains("kind de bloc inconnu : inconnu"));
        let r = executer_entree(&entree_simple(), Some("identite")).unwrap_err();
        assert_eq!(r.code, "RSN_BLOC");
        assert!(r.message.contains("composition incomplète"));
        let r = executer_entree("{}", None).unwrap_err();
        assert_eq!(r.code, "RSN_ENTREE");
        let r = executer_entree("pas du json", None).unwrap_err();
        assert_eq!(r.code, "RSN_ENTREE");
        let mauvais = entree_simple().replace("\"contenus\":2", "\"contenus\":-1");
        let r = executer_entree(&mauvais, None).unwrap_err();
        assert_eq!(r.code, "RSN_ENTREE");
        let mauvais = entree_simple().replace("\"∃\":1", "\"Ω\":1");
        let r = executer_entree(&mauvais, None).unwrap_err();
        assert!(r.code == "RSN_ATOME" || r.code == "RSN_ENTREE");
    }

    fn preuve_eq22() -> String {
        let entrees = crate::cic::entrees_corpus_embarque().expect("corpus");
        let (nom, _, phex, thex, emp) = &entrees[0];
        assert_eq!(nom, "eq(2,2)");
        format!(
            "{{\"preuve_hex\":\"{phex}\",\"type_hex\":\"{thex}\",\"empreinte\":\"{emp}\"}}"
        )
    }

    #[test]
    fn preuve_executee_et_refus_nommes() {
        let p = preuve_eq22();
        // --rsn-preuve / --rsn-entree --rsn-blocs preuve
        let r = executer_preuve_entree(&p, None).unwrap();
        assert!(r.preuve_seule);
        let pj = r.preuve_json.as_ref().unwrap();
        assert!(pj.contains("\"code\":\"OK\""), "{pj}");
        assert!(pj.contains("\"rsn_valide\":false"), "{pj}");
        assert!(pj.contains("\"verdict\":\"accepte\""), "{pj}");
        assert!(r.resultat_json.as_ref().unwrap().contains("\"schema\":\"drave.rsn-execution\""));
        let r2 = executer_entree(&p, Some("preuve")).unwrap();
        assert_eq!(r2.preuve_json, r.preuve_json);

        // enveloppé + clé inconnue -> PREUVE_CLE (code 3, RefusRsn)
        let wrap = format!("{{\"preuve\":{p}}}");
        assert!(executer_preuve_entree(&wrap, None).is_ok());
        let extra = format!("{}", p.trim_end().trim_end_matches('}'));
        let extra = format!("{extra},\"extra\":1}}");
        let r = executer_preuve_entree(&extra, None).unwrap_err();
        assert_eq!(r.code, "PREUVE_CLE");

        // preuve malformée -> verdict refus PREUVE_ENTREE (contrat typé, pas un refus processus)
        let mal = r#"{"preuve_hex":"zz","type_hex":"","empreinte":""}"#;
        let r = executer_preuve_entree(mal, None).unwrap();
        let pj = r.preuve_json.unwrap();
        assert!(pj.contains("\"code\":\"PREUVE_ENTREE\""), "{pj}");
        assert!(pj.contains("\"verdict\":\"refus\""), "{pj}");

        // les 6 codes de refus du contrat (miroir de test_rsn_preuve.py)
        let entrees = crate::cic::entrees_corpus_embarque().unwrap();
        let (_, _, p0, _, e0) = &entrees[0];
        let cas = [
            (r#"{"preuve_hex":"zz","type_hex":"","empreinte":""}"#.to_string(), "PREUVE_ENTREE"),
            (r#"{"preuve_hex":"zz","type_hex":"0100","empreinte":"x"}"#.to_string(), "PREUVE_DECODE"),
            (format!("{{\"preuve_hex\":\"{p0}\",\"type_hex\":\"{}\",\"empreinte\":\"x\"}}", entrees[0].3), "PREUVE_EMPREINTE"),
            (format!("{{\"preuve_hex\":\"{p0}\",\"type_hex\":\"0000\",\"empreinte\":\"{e0}\"}}"), "PREUVE_TYPE_OUVERT"),
            (r#"{"preuve_hex":"0000","type_hex":"0100","empreinte":"x"}"#.to_string(), "PREUVE_OUVERTE"),
            (format!("{{\"preuve_hex\":\"{p0}\",\"type_hex\":\"06\",\"empreinte\":\"{e0}\"}}"), "PREUVE_TYPE_MAL_FORME"),
        ];
        for (entree, code) in cas {
            let r = executer_preuve_entree(&entree, None).unwrap();
            let pj = r.preuve_json.unwrap();
            assert!(pj.contains(&format!("\"code\":\"{code}\"")), "{entree} -> {pj}");
            assert!(pj.contains("\"verdict\":\"refus\""), "{entree} -> {pj}");
        }

        // un kind inconnu reste refusé RSN_BLOC
        let r = executer_entree(&entree_simple(), Some("identite,flou,magique")).unwrap_err();
        assert_eq!(r.code, "RSN_BLOC");
    }

    #[test]
    fn preuve_lie_rsn_et_composition() {
        let base = executer_entree(&entree_simple(), None).unwrap();
        let doc_rsn = &base.document_canonique;
        let p = preuve_eq22();
        let entree = format!("{{\"rsn\":{doc_rsn},\"preuve\":{p}}}");
        let r = executer_preuve_entree(&entree, None).unwrap();
        let pj = r.preuve_json.as_ref().unwrap();
        assert!(pj.contains("\"rsn_valide\":true"), "{pj}");
        assert!(pj.contains(&format!("\"rsn_sha256\":\"{}\"", base.hash)), "{pj}");
        assert!(pj.contains("\"verdict\":\"accepte\""), "{pj}");

        // document RSN falsifié -> RSN_HASH (code 3)
        let faux = doc_rsn.replace(&base.hash, &"0".repeat(64));
        let entree = format!("{{\"rsn\":{faux},\"preuve\":{p}}}");
        let err = executer_preuve_entree(&entree, None).unwrap_err();
        assert!(err.code.contains("RSN_HASH"), "{}", err.code);

        // rsn non objet -> RSN_FORMAT
        let entree = format!("{{\"rsn\":3,\"preuve\":{p}}}");
        let err = executer_preuve_entree(&entree, None).unwrap_err();
        assert_eq!(err.code, "RSN_FORMAT");

        // composition identite,flou,preuve : document inchangé, verdict tracé, RSN lié
        let entree = entree_simple().trim_end_matches('}').to_string()
            + &format!(",\"preuve\":{p}}}");
        let comp = executer_entree(&entree, Some("identite,flou,preuve")).unwrap();
        assert_eq!(comp.document_canonique, base.document_canonique);
        assert_eq!(comp.hash, base.hash);
        let pj = comp.preuve_json.as_ref().unwrap();
        assert!(pj.contains("\"rsn_valide\":true"), "{pj}");
        assert!(pj.contains(&format!("\"rsn_sha256\":\"{}\"", comp.hash)), "{pj}");
        assert!(pj.contains("\"verdict\":\"accepte\""), "{pj}");
        assert!(comp.trace_json.contains(
            "{\"id\":\"preuve\",\"kind\":\"preuve\",\"sortie\":{\"code\":\"OK\""));
        assert!(comp.trace_json.contains(&format!(
            "\"rsn_sha256\":\"{}\",\"rsn_valide\":true,\"verdict\":\"accepte\"",
            comp.hash
        )));

        // preuve absente en composition -> RSN_ENTREE (clé absente : preuve)
        let err = executer_entree(&entree_simple(), Some("identite,flou,preuve")).unwrap_err();
        assert_eq!(err.code, "RSN_ENTREE");
        assert!(err.message.contains("clé absente : preuve"));

        // preuve fournie hors composition -> RSN_ENTREE (clé inconnue dans l'entrée : preuve)
        let err = executer_entree(&entree, Some("identite,flou")).unwrap_err();
        assert_eq!(err.code, "RSN_ENTREE");
        assert!(err.message.contains("clé inconnue dans l'entrée : preuve"));

        // clé inconnue dans le contrat de preuve en composition -> PREUVE_CLE
        let p_extra = format!("{},\"extra\":1}}", preuve_eq22().trim_end_matches('}'));
        let entree_bad = format!(
            "{},\"preuve\":{}}}",
            entree_simple().trim_end_matches('}'),
            p_extra
        );
        let err = executer_entree(&entree_bad, Some("identite,flou,preuve")).unwrap_err();
        assert_eq!(err.code, "PREUVE_CLE");
    }

    #[test]
    fn flottants_comme_python() {
        assert_eq!(python_float_repr(0.0), "0.0");
        assert_eq!(python_float_repr(1.0), "1.0");
        assert_eq!(python_float_repr(0.187228), "0.187228");
        assert_eq!(python_float_repr(0.000883), "0.000883");
        assert_eq!(python_float_repr(1e-6), "1e-06");
        assert_eq!(python_float_repr(5e-7), "5e-07");
        assert_eq!(python_float_repr(1e-5), "1e-05");
        assert_eq!(python_float_repr(0.0001), "0.0001");
        assert_eq!(python_float_repr(1e15), "1000000000000000.0");
        assert_eq!(python_float_repr(1e16), "1e+16");
        assert_eq!(python_float_repr(0.95), "0.95");
    }
}
