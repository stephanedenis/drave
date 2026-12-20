//! DRVM v0 — lecteur du conteneur natif de modèle Drave.
//!
//! Ce n'est pas un GGUF amélioré : le manifeste porte un **graphe** (blocs,
//! ports, routes, têtes, pont) et le payload porte des tenseurs alignés par
//! bloc. Le lecteur refuse une version, un type de bloc ou une section qu'il ne
//! connaît pas ; il n'exécute jamais un fichier à moitié compris.
//!
//! Le crate reste **std seul** : le JSON minimal est analysé à la main.

use std::collections::{BTreeMap, BTreeSet};
use std::fs;
use std::path::Path;

pub const MAGIC: &[u8; 4] = b"DRVM";
pub const VERSION: u16 = 0;
pub const HEADER_SIZE: usize = 92;
pub const ALIGNEMENT: usize = 64;
pub const BLOCS_CONNUS: &[&str] = &[
    "input", "local_mixer", "sparse_ffn", "state", "early_head",
    "thought", "bridge", "output",
];

#[derive(Debug, Clone)]
pub enum Json {
    Null,
    Bool(bool),
    Nombre(f64),
    Chaine(String),
    Tableau(Vec<Json>),
    Objet(Vec<(String, Json)>),
}

impl Json {
    pub fn get(&self, cle: &str) -> Option<&Json> {
        match self {
            Json::Objet(v) => v.iter().find(|(k, _)| k == cle).map(|(_, v)| v),
            _ => None,
        }
    }
    pub fn as_str(&self) -> Option<&str> {
        if let Json::Chaine(s) = self { Some(s) } else { None }
    }
    pub fn as_u64(&self) -> Option<u64> {
        if let Json::Nombre(n) = self { Some(*n as u64) } else { None }
    }
    pub fn as_f64(&self) -> Option<f64> {
        if let Json::Nombre(n) = self { Some(*n) } else { None }
    }
    pub fn as_array(&self) -> Option<&[Json]> {
        if let Json::Tableau(v) = self { Some(v) } else { None }
    }
}

/// Les clés sont des listes FERMÉES : une clé inconnue est refusée, jamais
/// ignorée. C'est la règle déjà appliquée à `kind` (`docs/theorie/modele-natif.md`) :
/// un manifeste à moitié compris qui s'exécute est un manifeste qui ment. Avant
/// le 17/11, le lecteur DÉCLARAIT `routes`, `regions`, `heads`, `thought`,
/// `bridge` dans son en-tête et les IGNORAIT en silence.
const CLES_RACINE: &[&str] = &[
    "format", "version", "model", "graph", "tensors", "execution", "rsn",
];
/// Sections toujours requises. `rsn` est OPTIONNELLE : un manifeste sans section
/// `rsn` reste valide comme avant ; une section `rsn` présente est lue et validée.
const SECTIONS_REQUISES: &[&str] = &["format", "version", "model", "graph", "tensors", "execution"];
const CLES_GRAPHE: &[&str] = &["blocks", "regions", "routes", "heads", "thought", "bridge"];
const CLES_BLOC: &[&str] = &["id", "kind", "inputs", "outputs", "impl", "contrat",
                              "bloc_fonctionnel"];
/// Champ OPTIONNEL `bloc_fonctionnel` d'un bloc (P0, docs/theorie/blocs-fonctionnels.md).
/// Absent : rien ne change. Présent : clés fermées, profils connus, couches exposées
/// dans la surface seulement, trace interne refusée par défaut, tolérance > 0.
const CLES_BLOC_FONCTIONNEL: &[&str] = &[
    "surface", "profils", "profil_actif", "couches", "surface_exposee",
    "trace", "tolerance",
];
const CLES_BF_SURFACE: &[&str] = &["entree", "sortie"];
const CLES_BF_COUCHE: &[&str] = &["nom", "activation"];
const CLES_BF_TRACE: &[&str] = &["surface", "interne"];
const PROFILS_BF: &[&str] = &["matriciel", "natif"];
const SURFACES_BF: &[&str] = &["surface_entree", "surface_sortie"];
const CLES_EXECUTION: &[&str] = &["activation", "placement", "cache", "replay", "import"];
const CLES_THOUGHT: &[&str] = &["steps"];
const CLES_REGION: &[&str] = &["id", "blocks"];
const CLES_CONTRAT: &[&str] = &["version", "tolerance"];
const CLES_ROUTE: &[&str] = &["id", "bloc", "si", "alors", "sinon"];
const CLES_SI: &[&str] = &["kind", "seuil"];
const CLES_RSN: &[&str] = &["schema", "version", "ports", "blocs"];
const CLES_RSN_PORT: &[&str] = &["nom", "type", "bloc"];
const CLES_RSN_BLOC: &[&str] = &["id", "kind"];
pub const RSN_KINDS: &[&str] = &["identite", "flou", "preuve"];
pub const IMPLS_CONNUES: &[&str] = &["defaut", "bloque", "flou", "court"];

fn cles_fermees(ou: &str, obj: &Json, connues: &[&str]) -> Result<(), ErreurDrvm> {
    match obj {
        Json::Objet(v) => {
            let inconnues: Vec<&str> = v.iter().map(|(k, _)| k.as_str())
                .filter(|k| !connues.contains(k)).collect();
            if inconnues.is_empty() { Ok(()) } else {
                Err(ErreurDrvm(format!("clé inconnue dans {ou} : {}", inconnues.join(", "))))
            }
        }
        _ => Err(ErreurDrvm(format!("{ou} n'est pas un objet"))),
    }
}

fn verifie_rsn(rsn: &Json) -> Result<(), ErreurDrvm> {
    cles_fermees("rsn", rsn, CLES_RSN)?;
    for c in CLES_RSN {
        if rsn.get(c).is_none() {
            return Err(ErreurDrvm(format!("clé absente : rsn.{c}")));
        }
    }
    if rsn.get("schema").and_then(Json::as_str) != Some("RSN") {
        return Err(ErreurDrvm("rsn.schema incorrect".into()));
    }
    match rsn.get("version").and_then(Json::as_f64) {
        Some(v) if v == 0.0 => {}
        _ => return Err(ErreurDrvm("rsn.version non supportée".into())),
    }
    let ports = rsn.get("ports").and_then(Json::as_array)
        .ok_or_else(|| ErreurDrvm("rsn.ports doit être une liste".into()))?;
    for port in ports {
        cles_fermees("un port rsn", port, CLES_RSN_PORT)?;
        for c in CLES_RSN_PORT {
            let s = port.get(c).and_then(Json::as_str)
                .ok_or_else(|| ErreurDrvm(format!("port rsn.{c} invalide")))?;
            if s.is_empty() {
                return Err(ErreurDrvm(format!("port rsn.{c} invalide : vide")));
            }
        }
    }
    let blocs = rsn.get("blocs").and_then(Json::as_array)
        .ok_or_else(|| ErreurDrvm("rsn.blocs doit être une liste".into()))?;
    let mut ids = BTreeSet::new();
    for bloc in blocs {
        cles_fermees("un bloc rsn", bloc, CLES_RSN_BLOC)?;
        let id = bloc.get("id").and_then(Json::as_str)
            .filter(|s| !s.is_empty())
            .ok_or_else(|| ErreurDrvm("bloc rsn sans id valide".into()))?;
        let kind = bloc.get("kind").and_then(Json::as_str)
            .ok_or_else(|| ErreurDrvm("bloc rsn mal typé".into()))?;
        if !ids.insert(id.to_string()) {
            return Err(ErreurDrvm(format!("bloc rsn dupliqué : {id}")));
        }
        if !RSN_KINDS.contains(&kind) {
            return Err(ErreurDrvm(format!("kind de bloc rsn inconnu : {kind}")));
        }
    }
    Ok(())
}

/// Couche interne déclarée par un champ `bloc_fonctionnel` (jamais adressable
/// par le graphe : seules les couches de surface le sont).
#[derive(Debug, Clone, PartialEq)]
pub struct CoucheBlocFonctionnel {
    pub nom: String,
    pub activation: Option<String>,
}

/// Contrat structuré d'un bloc fonctionnel, lu et validé au chargement.
#[derive(Debug, Clone, PartialEq)]
pub struct BlocFonctionnel {
    pub surface_entree: String,
    pub surface_sortie: String,
    pub profils: Vec<String>,
    pub profil_actif: String,
    pub couches: Vec<CoucheBlocFonctionnel>,
    pub surface_exposee: Vec<String>,
    pub trace_surface: bool,
    pub trace_interne: bool,
    pub tolerance: f64,
}

impl BlocFonctionnel {
    /// Résumé lisible du contrat (une ligne).
    pub fn resume(&self) -> String {
        let couches: Vec<String> = self.couches.iter().map(|c| match &c.activation {
            Some(a) => format!("{}:{a}", c.nom),
            None => c.nom.clone(),
        }).collect();
        format!(
            "surface {}->{} · profils [{}] actif={} · couches [{}] · exposee [{}] · trace surface={} interne={} · tol={}",
            self.surface_entree, self.surface_sortie, self.profils.join(","), self.profil_actif,
            couches.join(","), self.surface_exposee.join(","),
            self.trace_surface, self.trace_interne, self.tolerance,
        )
    }

    /// Règle de surface du contrat : seules les couches de surface sont exposées,
    /// la trace interne est interdite par défaut et le profil actif est déclaré.
    /// Le parseur le garantit déjà ; le moteur le revérifie à l'exécution.
    pub fn surface_seule(&self) -> bool {
        self.surface_exposee.iter().all(|s| SURFACES_BF.contains(&s.as_str()))
            && self.trace_surface && !self.trace_interne
            && self.profils.iter().any(|p| p == &self.profil_actif)
    }
}

/// Lit ET valide le champ optionnel `bloc_fonctionnel` d'un bloc. Les clés sont
/// fermées, les profils connus, les couches exposées dans la surface seulement,
/// la trace interne refusée par défaut et la tolérance > 0 ; tout écart est
/// refusé en nommant la cause. Le résultat structuré est conservé dans `Bloc`.
fn lit_bloc_fonctionnel(bf: &Json, id: &str) -> Result<BlocFonctionnel, ErreurDrvm> {
    let ou = format!("bloc_fonctionnel du bloc {id}");
    cles_fermees(&ou, bf, CLES_BLOC_FONCTIONNEL)?;
    for c in CLES_BLOC_FONCTIONNEL {
        if bf.get(c).is_none() {
            return Err(ErreurDrvm(format!("clé absente : {ou}.{c}")));
        }
    }
    let surface = bf.get("surface").unwrap();
    cles_fermees(&format!("{ou}.surface"), surface, CLES_BF_SURFACE)?;
    for c in CLES_BF_SURFACE {
        if surface.get(c).and_then(Json::as_str).filter(|s| !s.is_empty()).is_none() {
            return Err(ErreurDrvm(format!("{ou}.surface.{c} invalide")));
        }
    }
    let surface_entree = surface.get("entree").and_then(Json::as_str).unwrap().to_string();
    let surface_sortie = surface.get("sortie").and_then(Json::as_str).unwrap().to_string();
    let profils = bf.get("profils").and_then(Json::as_array)
        .ok_or_else(|| ErreurDrvm(format!("{ou}.profils doit être une liste")))?;
    if profils.is_empty() {
        return Err(ErreurDrvm(format!("{ou}.profils doit être une liste non vide")));
    }
    let mut vus = BTreeSet::new();
    let mut profils_lus = Vec::new();
    for p in profils {
        let s = p.as_str().ok_or_else(|| ErreurDrvm(format!("{ou}.profils mal typé")))?;
        if !PROFILS_BF.contains(&s) {
            return Err(ErreurDrvm(format!("profil inconnu dans {ou} : {s}")));
        }
        if !vus.insert(s.to_string()) {
            return Err(ErreurDrvm(format!("profil dupliqué dans {ou} : {s}")));
        }
        profils_lus.push(s.to_string());
    }
    let actif = bf.get("profil_actif").and_then(Json::as_str)
        .ok_or_else(|| ErreurDrvm(format!("{ou}.profil_actif invalide")))?;
    if !vus.contains(actif) {
        return Err(ErreurDrvm(format!("{ou}.profil_actif hors profils : {actif}")));
    }
    let profil_actif = actif.to_string();
    let couches = bf.get("couches").and_then(Json::as_array)
        .ok_or_else(|| ErreurDrvm(format!("{ou}.couches doit être une liste")))?;
    if couches.is_empty() {
        return Err(ErreurDrvm(format!("{ou}.couches doit être une liste non vide")));
    }
    let mut couches_lues = Vec::new();
    for c in couches {
        cles_fermees(&format!("une couche de {ou}"), c, CLES_BF_COUCHE)?;
        let nom = c.get("nom").and_then(Json::as_str).filter(|s| !s.is_empty())
            .ok_or_else(|| ErreurDrvm(format!("{ou}.couches[].nom invalide")))?.to_string();
        let activation = match c.get("activation") {
            None => None,
            Some(a) => Some(a.as_str().filter(|s| !s.is_empty())
                .ok_or_else(|| ErreurDrvm(format!("{ou}.couches[].activation invalide")))?
                .to_string()),
        };
        couches_lues.push(CoucheBlocFonctionnel { nom, activation });
    }
    let exposee = bf.get("surface_exposee").and_then(Json::as_array)
        .ok_or_else(|| ErreurDrvm(format!("{ou}.surface_exposee doit être une liste")))?;
    let mut vus_s = BTreeSet::new();
    let mut exposee_lue = Vec::new();
    for x in exposee {
        let s = x.as_str().ok_or_else(|| ErreurDrvm(format!("{ou}.surface_exposee mal typée")))?;
        if !SURFACES_BF.contains(&s) {
            return Err(ErreurDrvm(format!("couche exposée hors surface dans {ou} : {s}")));
        }
        if !vus_s.insert(s.to_string()) {
            return Err(ErreurDrvm(format!("surface exposée dupliquée dans {ou} : {s}")));
        }
        exposee_lue.push(s.to_string());
    }
    let trace = bf.get("trace").ok_or_else(|| ErreurDrvm(format!("clé absente : {ou}.trace")))?;
    cles_fermees(&format!("{ou}.trace"), trace, CLES_BF_TRACE)?;
    for c in CLES_BF_TRACE {
        if trace.get(c).is_none() {
            return Err(ErreurDrvm(format!("clé absente : {ou}.trace.{c}")));
        }
    }
    if !matches!(trace.get("surface"), Some(Json::Bool(true))) {
        return Err(ErreurDrvm(format!("{ou}.trace.surface doit être true")));
    }
    if !matches!(trace.get("interne"), Some(Json::Bool(false))) {
        return Err(ErreurDrvm(format!(
            "{ou}.trace.interne doit être false (trace interne par défaut refusée)")));
    }
    let tol = bf.get("tolerance").and_then(Json::as_f64)
        .ok_or_else(|| ErreurDrvm(format!("tolerance de {ou} invalide")))?;
    if !tol.is_finite() || !(tol > 0.0) {
        return Err(ErreurDrvm(format!("tolerance de {ou} invalide : {tol}")));
    }
    Ok(BlocFonctionnel {
        surface_entree, surface_sortie, profils: profils_lus, profil_actif,
        couches: couches_lues, surface_exposee: exposee_lue,
        trace_surface: true, trace_interne: false, tolerance: tol,
    })
}

fn verifie_racine(m: &Json) -> Result<(), ErreurDrvm> {
    cles_fermees("le manifeste", m, CLES_RACINE)?;
    for s in SECTIONS_REQUISES {
        if m.get(s).is_none() {
            return Err(ErreurDrvm(format!("section absente : {s}")));
        }
    }
    if m.get("format").and_then(Json::as_str) != Some("DRVM") {
        return Err(ErreurDrvm("format != DRVM".into()));
    }
    if m.get("version").and_then(Json::as_u64) != Some(VERSION as u64) {
        return Err(ErreurDrvm("version du manifeste non supportée".into()));
    }
    if m.get("model").and_then(|x| x.get("name")).and_then(Json::as_str).is_none() {
        return Err(ErreurDrvm("model.name absent".into()));
    }
    if let Some(rsn) = m.get("rsn") {
        verifie_rsn(rsn)?;
    }
    Ok(())
}

/// Vérifie les sections descriptives du graphe : régions, têtes, pensée, pont et
/// routes. Elles sont **croisées** avec les blocs : une région, une tête ou un
/// pont qui nomme un bloc absent est refusé. Une route non vide est refusée
/// **parce que le moteur ne sait pas l'exécuter** — l'implémenter, pas l'ignorer,
/// est la prochaine étape.
fn verifie_graphe(g: &Json, ids: &BTreeSet<String>) -> Result<(), ErreurDrvm> {
    let regions = g.get("regions").and_then(Json::as_array)
        .ok_or_else(|| ErreurDrvm("graph.regions doit être une liste".into()))?;
    let mut vues = BTreeSet::new();
    for r in regions {
        cles_fermees("une région", r, CLES_REGION)?;
        let rid = r.get("id").and_then(Json::as_str)
            .ok_or_else(|| ErreurDrvm("région sans id".into()))?;
        if !vues.insert(rid.to_string()) {
            return Err(ErreurDrvm(format!("région dupliquée : {rid}")));
        }
        let bl = r.get("blocks").and_then(Json::as_array)
            .ok_or_else(|| ErreurDrvm(format!("région sans blocs : {rid}")))?;
        for x in bl {
            let s = x.as_str().ok_or_else(|| ErreurDrvm(format!("bloc non typé dans la région {rid}")))?;
            if !ids.contains(s) {
                return Err(ErreurDrvm(format!("région vers un bloc inconnu : {s}")));
            }
        }
    }
    let heads = g.get("heads").and_then(Json::as_array)
        .ok_or_else(|| ErreurDrvm("graph.heads doit être une liste".into()))?;
    for h in heads {
        let s = h.as_str().ok_or_else(|| ErreurDrvm("tête non typée".into()))?;
        if !ids.contains(s) {
            return Err(ErreurDrvm(format!("tête vers un bloc inconnu : {s}")));
        }
    }
    if let Some(th) = g.get("thought") {
        if !matches!(th, Json::Null) {
            cles_fermees("thought", th, CLES_THOUGHT)?;
            let pas = th.get("steps").and_then(Json::as_f64)
                .ok_or_else(|| ErreurDrvm("clé absente : thought.steps".into()))?;
            if pas < 0.0 || pas.fract() != 0.0 {
                return Err(ErreurDrvm(format!("thought.steps invalide : {pas}")));
            }
        }
    }
    if let Some(br) = g.get("bridge") {
        if !matches!(br, Json::Null) {
            let s = br.as_str().ok_or_else(|| ErreurDrvm("pont non typé".into()))?;
            if !ids.contains(s) {
                return Err(ErreurDrvm(format!("pont vers un bloc inconnu : {s}")));
            }
        }
    }
    Ok(())
}

/// Les routes conditionnelles du graphe. Une route est `{id, bloc, si, alors,
/// sinon?}` ; `si` est `{kind, seuil}` et le seul `kind` exécuté est `position`.
/// Tout le reste est refusé et nommé — une route qu'on ne sait pas évaluer ne
/// doit pas passer pour une route.
fn lit_routes(g: &Json, blocs: &[Bloc]) -> Result<Vec<Route>, ErreurDrvm> {
    let arr = g.get("routes").and_then(Json::as_array)
        .ok_or_else(|| ErreurDrvm("graph.routes doit être une liste".into()))?;
    let par_id: BTreeMap<&str, &Bloc> = blocs.iter().map(|b| (b.id.as_str(), b)).collect();
    let mut vus = BTreeSet::new();
    let mut cibles = BTreeSet::new();
    let mut routes = Vec::new();
    for r in arr {
        cles_fermees("une route", r, CLES_ROUTE)?;
        let id = r.get("id").and_then(Json::as_str)
            .ok_or_else(|| ErreurDrvm("route sans id".into()))?;
        if !vus.insert(id.to_string()) {
            return Err(ErreurDrvm(format!("route dupliquée : {id}")));
        }
        let bloc = r.get("bloc").and_then(Json::as_str)
            .ok_or_else(|| ErreurDrvm(format!("route sans bloc : {id}")))?;
        let b = par_id.get(bloc)
            .ok_or_else(|| ErreurDrvm(format!("route vers un bloc inconnu : {bloc}")))?;
        if b.kind != "local_mixer" {
            return Err(ErreurDrvm(format!("route vers un bloc non mixeur : {bloc} ({})", b.kind)));
        }
        if !cibles.insert(bloc.to_string()) {
            return Err(ErreurDrvm(format!("deux routes pour le bloc : {bloc}")));
        }
        let si = r.get("si").ok_or_else(|| ErreurDrvm(format!("route sans condition : {id}")))?;
        cles_fermees("si", si, CLES_SI)?;
        let kind = si.get("kind").and_then(Json::as_str)
            .ok_or_else(|| ErreurDrvm(format!("si.kind absent : {id}")))?;
        if kind != "position" {
            return Err(ErreurDrvm(format!("condition de route inconnue : {kind}")));
        }
        let seuil = si.get("seuil").and_then(Json::as_f64)
            .ok_or_else(|| ErreurDrvm(format!("si.seuil absent : {id}")))?;
        if seuil < 0.0 || seuil.fract() != 0.0 {
            return Err(ErreurDrvm(format!("si.seuil invalide : {seuil} (route {id})")));
        }
        let alors = r.get("alors").and_then(Json::as_str)
            .ok_or_else(|| ErreurDrvm(format!("route sans alors : {id}")))?;
        if !IMPLS_CONNUES.contains(&alors) {
            return Err(ErreurDrvm(format!("impl inconnue : {alors} (alors de {id})")));
        }
        let sinon = match r.get("sinon") {
            None => None,
            Some(v) => {
                let x = v.as_str().ok_or_else(|| ErreurDrvm(format!("sinon non typé : {id}")))?;
                if !IMPLS_CONNUES.contains(&x) {
                    return Err(ErreurDrvm(format!("impl inconnue : {x} (sinon de {id})")));
                }
                Some(x.to_string())
            }
        };
        routes.push(Route { id: id.to_string(), bloc: bloc.to_string(), seuil: seuil as u64,
                            alors: alors.to_string(), sinon });
    }
    Ok(routes)
}

fn verifie_execution(m: &Json) -> Result<(), ErreurDrvm> {
    let ex = m.get("execution").ok_or_else(|| ErreurDrvm("section execution absente".into()))?;
    cles_fermees("execution", ex, CLES_EXECUTION)?;
    for c in ["activation", "placement"] {
        if ex.get(c).and_then(Json::as_str).is_none() {
            return Err(ErreurDrvm(format!("execution.{c} absent")));
        }
    }
    for c in ["cache", "replay", "import"] {
        if let Some(v) = ex.get(c) {
            if !matches!(v, Json::Objet(_)) {
                return Err(ErreurDrvm(format!("execution.{c} doit être un objet")));
            }
        }
    }
    Ok(())
}

/// Une route conditionnelle : le profil du bloc `bloc` change à partir de la
/// position `seuil` (condition `position >= seuil`). Déterministe, déclarée, et
/// sans apprentissage : la POLITIQUE (quand router) reste une question mesurée.
#[derive(Debug, Clone)]
pub struct Route {
    pub id: String,
    pub bloc: String,
    pub seuil: u64,
    pub alors: String,
    pub sinon: Option<String>,
}

#[derive(Debug, Clone)]
pub struct Bloc {
    pub id: String,
    pub kind: String,
    /// Le nom PUBLIC du profil d'implémentation (`defaut`, `bloque`, `flou`).
    /// L'algorithme est privé ; le nom entre dans le hash, donc dans la trace.
    pub implementation: String,
    /// La tolérance du contrat : deux implémentations substituables diffèrent
    /// d'au plus cette valeur (max |Δ| sur les logits).
    pub tolerance: f64,
    /// Champ optionnel `bloc_fonctionnel` : `None` pour un bloc ordinaire,
    /// `Some(contrat)` pour un bloc fonctionnel (surface seule exposée).
    pub bloc_fonctionnel: Option<BlocFonctionnel>,
}

#[derive(Debug, Clone)]
pub struct Tenseur {
    pub name: String,
    pub bloc: String,
    pub offset: u64,
    pub nbytes: u64,
    pub dtype: String,
    pub shape: Vec<u64>,
    /// Format de payload déclaré par le manifeste (`liste-h`…). `None` = f32 brut.
    /// Un consommateur qui ne sait pas le DÉCODER doit refuser, pas lire les octets
    /// comme des f32 : c'est la règle du 17/11, appliquée au payload.
    pub quant: Option<String>,
}

#[derive(Debug, Clone)]
pub struct Drvm {
    pub manifeste: Json,
    pub blocs: Vec<Bloc>,
    pub routes: Vec<Route>,
    pub tenseurs: Vec<Tenseur>,
    payload_offset: usize,
    data: Vec<u8>,
}

#[derive(Debug)]
pub struct ErreurDrvm(pub String);

impl std::fmt::Display for ErreurDrvm {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "DRVM invalide : {}", self.0)
    }
}

fn u16le(b: &[u8], o: usize) -> u16 {
    u16::from_le_bytes(b[o..o + 2].try_into().unwrap())
}
fn u32le(b: &[u8], o: usize) -> u32 {
    u32::from_le_bytes(b[o..o + 4].try_into().unwrap())
}
fn u64le(b: &[u8], o: usize) -> u64 {
    u64::from_le_bytes(b[o..o + 8].try_into().unwrap())
}

struct P<'a> { b: &'a [u8], i: usize }

impl<'a> P<'a> {
    fn ws(&mut self) {
        while self.i < self.b.len() && matches!(self.b[self.i], b' ' | b'\n' | b'\r' | b'\t') {
            self.i += 1;
        }
    }
    fn attend(&mut self, c: u8) -> Result<(), ErreurDrvm> {
        self.ws();
        if self.i < self.b.len() && self.b[self.i] == c {
            self.i += 1; Ok(())
        } else {
            Err(ErreurDrvm(format!("attendu '{}' à {}", c as char, self.i)))
        }
    }
    fn valeur(&mut self) -> Result<Json, ErreurDrvm> {
        self.ws();
        if self.i >= self.b.len() { return Err(ErreurDrvm("JSON tronqué".into())); }
        match self.b[self.i] {
            b'{' => {
                self.i += 1; let mut v = Vec::new();
                self.ws();
                if self.i < self.b.len() && self.b[self.i] == b'}' { self.i += 1; return Ok(Json::Objet(v)); }
                loop {
                    let k = self.chaine()?;
                    self.attend(b':')?;
                    let val = self.valeur()?;
                    v.push((k, val));
                    self.ws();
                    if self.i < self.b.len() && self.b[self.i] == b',' { self.i += 1; continue; }
                    self.attend(b'}')?; break;
                }
                Ok(Json::Objet(v))
            }
            b'[' => {
                self.i += 1; let mut v = Vec::new();
                self.ws();
                if self.i < self.b.len() && self.b[self.i] == b']' { self.i += 1; return Ok(Json::Tableau(v)); }
                loop {
                    v.push(self.valeur()?);
                    self.ws();
                    if self.i < self.b.len() && self.b[self.i] == b',' { self.i += 1; continue; }
                    self.attend(b']')?; break;
                }
                Ok(Json::Tableau(v))
            }
            b'"' => Ok(Json::Chaine(self.chaine()?)),
            b't' => { self.mot("true")?; Ok(Json::Bool(true)) }
            b'f' => { self.mot("false")?; Ok(Json::Bool(false)) }
            b'n' => { self.mot("null")?; Ok(Json::Null) }
            _ => self.nombre(),
        }
    }
    fn mot(&mut self, m: &str) -> Result<(), ErreurDrvm> {
        if self.b[self.i..].starts_with(m.as_bytes()) { self.i += m.len(); Ok(()) }
        else { Err(ErreurDrvm(format!("attendu {m} à {}", self.i))) }
    }
    fn chaine(&mut self) -> Result<String, ErreurDrvm> {
        self.ws();
        if self.i >= self.b.len() || self.b[self.i] != b'"' { return Err(ErreurDrvm("chaîne attendue".into())); }
        self.i += 1; let mut out = String::new();
        while self.i < self.b.len() {
            let c = self.b[self.i]; self.i += 1;
            match c {
                b'"' => return Ok(out),
                b'\\' => {
                    if self.i >= self.b.len() { break; }
                    let e = self.b[self.i]; self.i += 1;
                    match e {
                        b'"' => out.push('"'), b'\\' => out.push('\\'),
                        b'/' => out.push('/'), b'b' => out.push('\u{8}'),
                        b'f' => out.push('\u{c}'), b'n' => out.push('\n'),
                        b'r' => out.push('\r'), b't' => out.push('\t'),
                        b'u' => {
                            if self.i + 4 > self.b.len() { return Err(ErreurDrvm("\\u tronqué".into())); }
                            let h = std::str::from_utf8(&self.b[self.i..self.i + 4])
                                .map_err(|_| ErreurDrvm("\\u invalide".into()))?;
                            let n = u32::from_str_radix(h, 16).map_err(|_| ErreurDrvm("\\u invalide".into()))?;
                            out.push(char::from_u32(n).unwrap_or('\u{fffd}'));
                            self.i += 4;
                        }
                        _ => return Err(ErreurDrvm("échappement JSON inconnu".into())),
                    }
                }
                _ => {
                    let start = self.i - 1;
                    let len = std::str::from_utf8(&self.b[start..]).map(|s| s.chars().next().map(|c| c.len_utf8()).unwrap_or(1)).unwrap_or(1);
                    let s = std::str::from_utf8(&self.b[start..start + len])
                        .map_err(|_| ErreurDrvm("UTF-8 invalide".into()))?;
                    out.push_str(s); self.i = start + len;
                }
            }
        }
        Err(ErreurDrvm("chaîne non terminée".into()))
    }
    fn nombre(&mut self) -> Result<Json, ErreurDrvm> {
        let start = self.i;
        if self.i < self.b.len() && (self.b[self.i] == b'-' || self.b[self.i] == b'+') { self.i += 1; }
        while self.i < self.b.len() && matches!(self.b[self.i], b'0'..=b'9' | b'.' | b'e' | b'E' | b'-' | b'+') { self.i += 1; }
        let s = std::str::from_utf8(&self.b[start..self.i]).map_err(|_| ErreurDrvm("nombre invalide".into()))?;
        let n = s.parse::<f64>().map_err(|_| ErreurDrvm(format!("nombre invalide : {s}")))?;
        Ok(Json::Nombre(n))
    }
}

fn parse_json(b: &[u8]) -> Result<Json, ErreurDrvm> {
    let mut p = P { b, i: 0 };
    let v = p.valeur()?;
    p.ws();
    if p.i != b.len() { return Err(ErreurDrvm("octets après le JSON".into())); }
    Ok(v)
}

impl Drvm {
    pub fn open<P: AsRef<Path>>(path: P) -> Result<Self, ErreurDrvm> {
        let b = fs::read(path).map_err(|e| ErreurDrvm(format!("lecture : {e}")))?;
        if b.len() < HEADER_SIZE { return Err(ErreurDrvm("fichier trop court".into())); }
        if &b[0..4] != MAGIC { return Err(ErreurDrvm("mauvaise magie".into())); }
        let version = u16le(&b, 4);
        if version != VERSION { return Err(ErreurDrvm(format!("version non supportée : {version}"))); }
        let hsize = u16le(&b, 6) as usize;
        let mlen = u32le(&b, 8) as usize;
        let poff = u64le(&b, 12) as usize;
        let total = u64le(&b, 20) as usize;
        if hsize != HEADER_SIZE || poff < hsize + mlen || total != b.len() {
            return Err(ErreurDrvm("en-tête incohérent".into()));
        }
        if poff > b.len() { return Err(ErreurDrvm("payload hors fichier".into())); }
        let manifeste = parse_json(&b[hsize..hsize + mlen])?;
        verifie_racine(&manifeste)?;
        let mut blocs = Vec::new();
        let graph = manifeste.get("graph").ok_or_else(|| ErreurDrvm("section graph absente".into()))?;
        cles_fermees("graph", graph, CLES_GRAPHE)?;
        for cle in CLES_GRAPHE {
            if graph.get(cle).is_none() {
                return Err(ErreurDrvm(format!("clé absente : graph.{cle}")));
            }
        }
        let arr = graph.get("blocks").and_then(Json::as_array)
            .ok_or_else(|| ErreurDrvm("graph.blocks absent".into()))?;
        let mut ids = BTreeSet::new();
        for x in arr {
            cles_fermees("un bloc", x, CLES_BLOC)?;
            let id = x.get("id").and_then(Json::as_str).ok_or_else(|| ErreurDrvm("bloc sans id".into()))?;
            let kind = x.get("kind").and_then(Json::as_str).ok_or_else(|| ErreurDrvm("bloc sans kind".into()))?;
            if !ids.insert(id.to_string()) { return Err(ErreurDrvm(format!("bloc dupliqué : {id}"))); }
            if !BLOCS_CONNUS.contains(&kind) {
                return Err(ErreurDrvm(format!("type de bloc inconnu : {kind}")));
            }
            let implementation = x.get("impl").and_then(Json::as_str).unwrap_or("defaut");
            if !IMPLS_CONNUES.contains(&implementation) {
                return Err(ErreurDrvm(format!("impl inconnue : {implementation} (bloc {id})")));
            }
            if implementation != "defaut" && kind != "local_mixer" {
                return Err(ErreurDrvm(format!(
                    "impl non applicable au bloc {id} ({kind}) : {implementation}")));
            }
            if implementation != "defaut" && x.get("contrat").is_none() {
                return Err(ErreurDrvm(format!(
                    "contrat absent pour l'impl {implementation} (bloc {id})")));
            }
            let mut tolerance = 0.0f64;
            if let Some(c) = x.get("contrat") {
                if !matches!(c, Json::Null) {
                    cles_fermees(&format!("contrat du bloc {id}"), c, CLES_CONTRAT)?;
                    let v = c.get("version").and_then(Json::as_u64)
                        .ok_or_else(|| ErreurDrvm(format!("contrat.version absente (bloc {id})")))?;
                    if v != 0 {
                        return Err(ErreurDrvm(format!("contrat.version non supportée : {v} (bloc {id})")));
                    }
                    tolerance = c.get("tolerance").and_then(Json::as_f64)
                        .ok_or_else(|| ErreurDrvm(format!("contrat.tolerance absente (bloc {id})")))?;
                    if !(tolerance >= 0.0) {
                        return Err(ErreurDrvm(format!("contrat.tolerance invalide : {tolerance} (bloc {id})")));
                    }
                }
            }
            let bloc_fonctionnel = match x.get("bloc_fonctionnel") {
                Some(bf) => Some(lit_bloc_fonctionnel(bf, id)?),
                None => None,
            };
            for port in ["inputs", "outputs"] {
                let p = x.get(port).and_then(Json::as_array)
                    .ok_or_else(|| ErreurDrvm(format!("clé absente : bloc.{port}")))?;
                if p.iter().any(|v| v.as_str().is_none()) {
                    return Err(ErreurDrvm(format!("{port} non typés : {id}")));
                }
            }
            blocs.push(Bloc { id: id.to_string(), kind: kind.to_string(),
                              implementation: implementation.to_string(), tolerance,
                              bloc_fonctionnel });
        }
        if blocs.is_empty() { return Err(ErreurDrvm("graphe sans bloc".into())); }
        verifie_graphe(graph, &ids)?;
        let routes = lit_routes(graph, &blocs)?;
        verifie_execution(&manifeste)?;
        let mut tenseurs = Vec::new();
        let arr = manifeste.get("tensors").and_then(Json::as_array)
            .ok_or_else(|| ErreurDrvm("section tensors absente".into()))?;
        for x in arr {
            let name = x.get("name").and_then(Json::as_str).ok_or_else(|| ErreurDrvm("tenseur sans nom".into()))?;
            let bloc = x.get("bloc").and_then(Json::as_str).ok_or_else(|| ErreurDrvm("tenseur sans bloc".into()))?;
            let offset = x.get("offset").and_then(Json::as_u64).ok_or_else(|| ErreurDrvm("tenseur sans offset".into()))?;
            let nbytes = x.get("nbytes").and_then(Json::as_u64).ok_or_else(|| ErreurDrvm("tenseur sans nbytes".into()))?;
            let dtype = x.get("dtype").and_then(Json::as_str).unwrap_or("f32");
            let quant = x.get("quant").and_then(Json::as_str)
                .filter(|q| !q.is_empty()).map(|q| q.to_string());
            let shape: Vec<u64> = x.get("shape").and_then(Json::as_array)
                .map(|a| a.iter().filter_map(Json::as_u64).collect()).unwrap_or_default();
            if !ids.contains(bloc) { return Err(ErreurDrvm(format!("bloc inconnu pour {name}"))); }
            if nbytes == 0 || offset % ALIGNEMENT as u64 != 0 {
                return Err(ErreurDrvm(format!("tenseur mal aligné : {name}")));
            }
            if poff + offset as usize + nbytes as usize > b.len() {
                return Err(ErreurDrvm(format!("tenseur hors payload : {name}")));
            }
            tenseurs.push(Tenseur { name: name.to_string(), bloc: bloc.to_string(),
                                    offset, nbytes, dtype: dtype.to_string(), shape, quant });
        }
        Ok(Drvm { manifeste, blocs, routes, tenseurs, payload_offset: poff, data: b })
    }

    pub fn bloc(&self, id: &str) -> Option<&Bloc> { self.blocs.iter().find(|b| b.id == id) }

    pub fn tenseur(&self, name: &str) -> Option<&[u8]> {
        let t = self.tenseurs.iter().find(|t| t.name == name)?;
        let a = self.payload_offset + t.offset as usize;
        Some(&self.data[a..a + t.nbytes as usize])
    }

    pub fn resume(&self) -> String {
        let mut s = format!("DRVM v{} · {} blocs · {} tenseurs · payload {} o",
                VERSION, self.blocs.len(), self.tenseurs.len(),
                self.data.len() - self.payload_offset);
        // Un manifeste sans `bloc_fonctionnel` garde exactement la ligne d'avant.
        let n = self.blocs.iter().filter(|b| b.bloc_fonctionnel.is_some()).count();
        if n > 0 {
            s.push_str(&format!(" · {n} bloc(s) fonctionnel(s)"));
            for b in &self.blocs {
                if let Some(bf) = &b.bloc_fonctionnel {
                    s.push_str(&format!("\n  bloc_fonctionnel {} : {}", b.id, bf.resume()));
                }
            }
        }
        s
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn graphe_valide(bloc: &str) -> String {
        format!(
            r#"{{"blocks":[{{"id":"b0","kind":"{bloc}","inputs":[],"outputs":[]}}],"regions":[{{"id":"r0","blocks":["b0"]}}],"routes":[],"heads":[],"thought":null,"bridge":null}}"#
        )
    }

    fn manifeste_graphe(graphe: &str) -> String {
        format!(
            r#"{{"format":"DRVM","version":0,"model":{{"name":"t"}},"graph":{graphe},"tensors":[{{"name":"b0.w","bloc":"b0","dtype":"f32","shape":[1],"offset":0,"nbytes":4,"quant":null,"sparsity":0.0}}],"execution":{{"activation":"DRVF","placement":"local"}}}}"#
        )
    }

    fn entete(version: u16, manifeste: &str) -> Vec<u8> {
        let mlen = manifeste.len();
        let mut m = manifeste.as_bytes().to_vec();
        while m.len() % ALIGNEMENT != 0 { m.push(0); }
        let poff = HEADER_SIZE + m.len();
        let mut b = vec![0u8; HEADER_SIZE];
        b[0..4].copy_from_slice(MAGIC);
        b[4..6].copy_from_slice(&version.to_le_bytes());
        b[6..8].copy_from_slice(&(HEADER_SIZE as u16).to_le_bytes());
        b[8..12].copy_from_slice(&(mlen as u32).to_le_bytes());
        b[12..20].copy_from_slice(&(poff as u64).to_le_bytes());
        b[20..28].copy_from_slice(&((poff + 4) as u64).to_le_bytes());
        b.extend(m); b.extend([1u8, 2, 3, 4]);
        b
    }

    fn fichier(version: u16, bloc: &str) -> Vec<u8> {
        entete(version, &manifeste_graphe(&graphe_valide(bloc)))
    }

    /// Refuse un manifeste et vérifie que l'erreur **nomme** la cause — un refus
    /// muet ne vaut pas mieux qu'un silence.
    fn refuse(nom: &str, manifeste: &str, attendu: &str) {
        let d = std::env::temp_dir().join(format!("drave_drvm_refus_{nom}.bin"));
        std::fs::write(&d, entete(VERSION, manifeste)).unwrap();
        let e = match Drvm::open(&d) {
            Err(e) => e.to_string(),
            Ok(_) => panic!("{nom} : le lecteur a accepté ce qu'il n'exécute pas"),
        };
        assert!(e.contains(attendu), "{nom} : « {e} » ne nomme pas « {attendu} »");
        let _ = std::fs::remove_file(&d);
    }

    #[test]
    fn lit_et_refuse() {
        let d = std::env::temp_dir().join("drave_drvm_test.bin");
        std::fs::write(&d, fichier(VERSION, "input")).unwrap();
        let m = Drvm::open(&d).unwrap();
        assert_eq!(m.tenseur("b0.w"), Some(&[1, 2, 3, 4][..]));
        assert!(m.bloc("b0").is_some());
        std::fs::write(&d, fichier(99, "input")).unwrap();
        assert!(Drvm::open(&d).is_err());
        std::fs::write(&d, fichier(VERSION, "quantum")).unwrap();
        assert!(Drvm::open(&d).is_err());
        std::fs::write(&d, &fichier(VERSION, "input")[..40]).unwrap();
        assert!(Drvm::open(&d).is_err());
        let _ = std::fs::remove_file(&d);
    }

    /// Le contrôle négatif du contrat : tout ce que le lecteur ne sait pas
    /// exécuter est refusé, et le refus nomme la clé, la route ou le bloc.
    #[test]
    fn refuse_ce_quil_ne_lit_pas() {
        let g = graphe_valide("input");
        let m = manifeste_graphe(&g);
        refuse("cle_graphe", &manifeste_graphe(&g.replace(
            r#""bridge":null"#,
            r#""bridge":null,"quota":1"#)), "clé inconnue dans graph : quota");
        refuse("cle_bloc", &manifeste_graphe(&g.replace(
            r#""inputs":[]"#,
            r#""inputs":[],"poids":1"#)), "clé inconnue dans un bloc : poids");
        refuse("region", &manifeste_graphe(&g.replace(
            r#""blocks":["b0"]}"#,
            r#""blocks":["b1"]}"#)), "région vers un bloc inconnu : b1");
        refuse("tete", &manifeste_graphe(&g.replace(
            r#""heads":[]"#,
            r#""heads":["b1"]"#)), "tête vers un bloc inconnu : b1");
        refuse("pont", &manifeste_graphe(&g.replace(
            r#""bridge":null"#,
            r#""bridge":"b1""#)), "pont vers un bloc inconnu : b1");
        refuse("pensee", &manifeste_graphe(&g.replace(
            r#""thought":null"#,
            r#""thought":{"steps":-1}"#)), "thought.steps invalide");
        refuse("pensee_absente", &manifeste_graphe(&g.replace(
            r#","thought":null"#, "")), "clé absente : graph.thought");
        refuse("execution", &m.replace(
            r#""placement":"local""#,
            r#""placement":"local","regime":"eager""#), "clé inconnue dans execution : regime");
        refuse("racine", &m.replace(
            r#""format":"DRVM""#,
            r#""format":"DRVM","extra":1"#), "clé inconnue dans le manifeste : extra");
    }

    fn graphe_route(route: &str) -> String {
        format!(
            r#"{{"blocks":[{{"id":"b0","kind":"local_mixer","inputs":[],"outputs":[]}}],"regions":[{{"id":"r0","blocks":["b0"]}}],"routes":[{route}],"heads":[],"thought":null,"bridge":null}}"#
        )
    }

    /// Une route est LUE (elle n'est plus refusée en bloc) et exécutable ; ce qui
    /// n'est pas évaluable est refusé : bloc inconnu ou non mixeur, condition
    /// inconnue, deux routes pour un bloc, `alors` absent, profil inconnu.
    #[test]
    fn les_routes_sont_lues_et_refusees() {
        let d = std::env::temp_dir().join("drave_drvm_route_ok.bin");
        std::fs::write(&d, entete(VERSION, &manifeste_graphe(&graphe_route(
            r#"{"id":"r0","bloc":"b0","si":{"kind":"position","seuil":512},"alors":"flou","sinon":"defaut"}"#)))).unwrap();
        let m = Drvm::open(&d).expect("route valide");
        assert_eq!(m.routes.len(), 1);
        assert_eq!(m.routes[0].seuil, 512);
        assert_eq!(m.routes[0].alors, "flou");
        assert_eq!(m.routes[0].sinon.as_deref(), Some("defaut"));
        let _ = std::fs::remove_file(&d);

        refuse("route_bloc", &manifeste_graphe(&graphe_route(
            r#"{"id":"r0","bloc":"b9","si":{"kind":"position","seuil":1},"alors":"flou"}"#)),
            "route vers un bloc inconnu : b9");
        refuse("route_mixeur", &manifeste_graphe(&graphe_route(
            r#"{"id":"r0","bloc":"b0","si":{"kind":"position","seuil":1},"alors":"flou"}"#)
            .replace(r#""kind":"local_mixer""#, r#""kind":"output""#)),
            "route vers un bloc non mixeur : b0 (output)");
        refuse("route_cond", &manifeste_graphe(&graphe_route(
            r#"{"id":"r0","bloc":"b0","si":{"kind":"confiance","seuil":1},"alors":"flou"}"#)),
            "condition de route inconnue : confiance");
        refuse("route_double", &manifeste_graphe(&graphe_route(
            r#"{"id":"r0","bloc":"b0","si":{"kind":"position","seuil":1},"alors":"flou"},{"id":"r1","bloc":"b0","si":{"kind":"position","seuil":2},"alors":"bloque"}"#)),
            "deux routes pour le bloc : b0");
        refuse("route_sans_alors", &manifeste_graphe(&graphe_route(
            r#"{"id":"r0","bloc":"b0","si":{"kind":"position","seuil":1}}"#)),
            "route sans alors : r0");
        refuse("route_impl", &manifeste_graphe(&graphe_route(
            r#"{"id":"r0","bloc":"b0","si":{"kind":"position","seuil":1},"alors":"magique"}"#)),
            "impl inconnue : magique (alors de r0)");
    }

    fn graphe_variante(impl_: &str) -> String {
        format!(
            r#"{{"blocks":[{{"id":"b0","kind":"local_mixer","inputs":[],"outputs":[],"impl":"{impl_}","contrat":{{"version":0,"tolerance":1e-4}}}}],"regions":[{{"id":"r0","blocks":["b0"]}}],"routes":[],"heads":[],"thought":null,"bridge":null}}"#
        )
    }

    /// Les variantes sont un CONTRAT, pas un commentaire : un profil déclaré et
    /// sa tolérance se lisent et se propagent ; un profil inconnu, mal appliqué,
    /// sans contrat ou avec un contrat incohérent est refusé et nommé.
    fn manifeste_avec_rsn(rsn: &str) -> String {
        let m = manifeste_graphe(&graphe_valide("input"));
        format!("{},\"rsn\":{}}}", &m[..m.len() - 1], rsn)
    }

    /// La section `rsn` est OPTIONNELLE : un manifeste sans `rsn` reste valide ;
    /// une section `rsn` présente est lue et validée par les mêmes listes fermées,
    /// et chaque refus nomme sa cause (clé, schéma, version, kind, doublon).
    #[test]
    fn la_section_rsn_est_optionnelle_et_validee() {
        let d = std::env::temp_dir().join("drave_drvm_rsn_ok.bin");
        let rsn_ok = r#"{"schema":"RSN","version":0,"ports":[{"nom":"sens","type":"rsn","bloc":"identite"}],"blocs":[{"id":"identite","kind":"identite"},{"id":"flou","kind":"flou"}]}"#;
        std::fs::write(&d, entete(VERSION, &manifeste_avec_rsn(rsn_ok))).unwrap();
        Drvm::open(&d).expect("section rsn valide");
        let _ = std::fs::remove_file(&d);

        // N6.6f : le kind `preuve` est déclarable par la section rsn
        let d_p = std::env::temp_dir().join("drave_drvm_rsn_preuve.bin");
        let rsn_preuve = r#"{"schema":"RSN","version":0,"ports":[],"blocs":[{"id":"identite","kind":"identite"},{"id":"flou","kind":"flou"},{"id":"preuve","kind":"preuve"}]}"#;
        std::fs::write(&d_p, entete(VERSION, &manifeste_avec_rsn(rsn_preuve))).unwrap();
        Drvm::open(&d_p).expect("bloc preuve déclarable");
        let _ = std::fs::remove_file(&d_p);

        // sans section rsn : manifeste toujours valide
        let d2 = std::env::temp_dir().join("drave_drvm_sans_rsn.bin");
        std::fs::write(&d2, entete(VERSION, &manifeste_graphe(&graphe_valide("input")))).unwrap();
        Drvm::open(&d2).expect("manifeste sans rsn");
        let _ = std::fs::remove_file(&d2);

        refuse("rsn_cle", &manifeste_avec_rsn(
            r#"{"schema":"RSN","version":0,"ports":[],"blocs":[],"extra":1}"#),
            "clé inconnue dans rsn : extra");
        refuse("rsn_schema", &manifeste_avec_rsn(
            r#"{"schema":"GGUF","version":0,"ports":[],"blocs":[]}"#),
            "rsn.schema incorrect");
        refuse("rsn_version", &manifeste_avec_rsn(
            r#"{"schema":"RSN","version":1,"ports":[],"blocs":[]}"#),
            "rsn.version non supportée");
        refuse("rsn_kind", &manifeste_avec_rsn(
            r#"{"schema":"RSN","version":0,"ports":[],"blocs":[{"id":"b","kind":"magique"}]}"#),
            "kind de bloc rsn inconnu : magique");
        refuse("rsn_doublon", &manifeste_avec_rsn(
            r#"{"schema":"RSN","version":0,"ports":[],"blocs":[{"id":"x","kind":"identite"},{"id":"x","kind":"flou"}]}"#),
            "bloc rsn dupliqué : x");
        refuse("rsn_port_cle", &manifeste_avec_rsn(
            r#"{"schema":"RSN","version":0,"ports":[{"nom":"s","type":"rsn","bloc":"identite","x":1}],"blocs":[]}"#),
            "clé inconnue dans un port rsn : x");
        refuse("rsn_absent_blocs", &manifeste_avec_rsn(
            r#"{"schema":"RSN","version":0,"ports":[]}"#),
            "clé absente : rsn.blocs");
    }

    #[test]
    fn les_variantes_sont_un_contrat() {
        let d = std::env::temp_dir().join("drave_drvm_variante_ok.bin");
        std::fs::write(&d, entete(VERSION, &manifeste_graphe(&graphe_variante("bloque")))).unwrap();
        let m = Drvm::open(&d).expect("impl bloque + contrat valide");
        assert_eq!(m.blocs[0].implementation, "bloque");
        assert!((m.blocs[0].tolerance - 1e-4).abs() < 1e-12, "tolérance non lue");
        let _ = std::fs::remove_file(&d);

        let g = graphe_variante("bloque");
        refuse("impl_inconnue", &manifeste_graphe(&graphe_variante("magique")),
               "impl inconnue : magique");
        refuse("impl_non_applicable", &manifeste_graphe(&graphe_valide("input").replace(
            r#""inputs":[]"#,
            r#""inputs":[],"impl":"bloque","contrat":{"version":0,"tolerance":1e-4}"#)),
               "impl non applicable");
        refuse("contrat_absent", &manifeste_graphe(&g.replace(
            r#","contrat":{"version":0,"tolerance":1e-4}"#, "")), "contrat absent");
        refuse("contrat_version", &manifeste_graphe(&g.replace(
            r#""version":0"#, r#""version":1"#)), "contrat.version non supportée");
        refuse("contrat_tolerance", &manifeste_graphe(&g.replace(
            r#""tolerance":1e-4"#, r#""tolerance":-1"#)), "contrat.tolerance invalide");
    }

    fn graphe_bf(bf: &str) -> String {
        format!(
            r#"{{"blocks":[{{"id":"b0","kind":"local_mixer","inputs":[],"outputs":[],"bloc_fonctionnel":{bf}}}],"regions":[{{"id":"r0","blocks":["b0"]}}],"routes":[],"heads":[],"thought":null,"bridge":null}}"#
        )
    }

    /// Le champ `bloc_fonctionnel` est OPTIONNEL : absent, les manifestes restent
    /// valides comme avant ; présent, il est validé strictement et tout écart est
    /// refusé en nommant la cause.
    #[test]
    fn le_champ_bloc_fonctionnel_est_optionnel_et_valide() {
        let d = std::env::temp_dir().join("drave_drvm_bf_ok.bin");
        let bf_ok = r#"{"surface":{"entree":"surface","sortie":"rsn"},"profils":["matriciel","natif"],"profil_actif":"matriciel","couches":[{"nom":"h0","activation":"relu"},{"nom":"h1"}],"surface_exposee":["surface_entree","surface_sortie"],"trace":{"surface":true,"interne":false},"tolerance":0.0001}"#;
        std::fs::write(&d, entete(VERSION, &manifeste_graphe(&graphe_bf(bf_ok)))).unwrap();
        let m_bf = Drvm::open(&d).expect("bloc_fonctionnel valide accepté");
        let bf = m_bf.bloc("b0").and_then(|b| b.bloc_fonctionnel.as_ref())
            .expect("le champ doit être conservé dans Bloc");
        assert_eq!(bf.surface_entree, "surface");
        assert_eq!(bf.surface_sortie, "rsn");
        assert_eq!(bf.profils, vec!["matriciel".to_string(), "natif".to_string()]);
        assert_eq!(bf.profil_actif, "matriciel");
        assert_eq!(bf.couches.len(), 2);
        assert_eq!(bf.couches[0].nom, "h0");
        assert_eq!(bf.couches[0].activation.as_deref(), Some("relu"));
        assert_eq!(bf.couches[1].nom, "h1");
        assert_eq!(bf.couches[1].activation, None);
        assert_eq!(bf.surface_exposee, vec!["surface_entree".to_string(), "surface_sortie".to_string()]);
        assert!(bf.trace_surface && !bf.trace_interne);
        assert!((bf.tolerance - 0.0001).abs() < 1e-15);
        assert!(bf.surface_seule());
        let r = m_bf.resume();
        assert!(r.contains("1 bloc(s) fonctionnel(s)"), "resume : {r}");
        assert!(r.contains("bloc_fonctionnel b0 : surface surface->rsn"), "resume : {r}");
        assert!(r.contains("profils [matriciel,natif] actif=matriciel"), "resume : {r}");
        assert!(r.contains("couches [h0:relu,h1]"), "resume : {r}");
        assert!(r.contains("exposee [surface_entree,surface_sortie]"), "resume : {r}");
        assert!(r.contains("trace surface=true interne=false"), "resume : {r}");
        let _ = std::fs::remove_file(&d);

        // ancien manifeste sans champ : inchangé et accepté
        let d2 = std::env::temp_dir().join("drave_drvm_bf_absent.bin");
        std::fs::write(&d2, entete(VERSION, &manifeste_graphe(&graphe_valide("input")))).unwrap();
        let m_absent = Drvm::open(&d2).expect("manifeste sans bloc_fonctionnel");
        assert!(m_absent.bloc("b0").unwrap().bloc_fonctionnel.is_none());
        assert_eq!(m_absent.resume(), "DRVM v0 · 1 blocs · 1 tenseurs · payload 4 o");
        let _ = std::fs::remove_file(&d2);

        let g = graphe_bf(bf_ok);
        refuse("bf_cle", &manifeste_graphe(&g.replace(
            r#""tolerance":0.0001"#, r#""tolerance":0.0001,"extra":1"#)),
            "clé inconnue dans bloc_fonctionnel du bloc b0 : extra");
        refuse("bf_profil_inconnu", &manifeste_graphe(&g.replace(
            r#""profils":["matriciel","natif"]"#, r#""profils":["matriciel","magique"]"#)),
            "profil inconnu dans bloc_fonctionnel du bloc b0 : magique");
        refuse("bf_profil_actif", &manifeste_graphe(&g.replace(
            r#""profil_actif":"matriciel""#, r#""profil_actif":"inconnu""#)),
            "profil_actif hors profils : inconnu");
        refuse("bf_exposee", &manifeste_graphe(&g.replace(
            r#""surface_exposee":["surface_entree","surface_sortie"]"#,
            r#""surface_exposee":["couche_interne"]"#)),
            "couche exposée hors surface");
        refuse("bf_trace_interne", &manifeste_graphe(&g.replace(
            r#""trace":{"surface":true,"interne":false}"#,
            r#""trace":{"surface":true,"interne":true}"#)),
            "trace.interne doit être false");
        refuse("bf_tolerance", &manifeste_graphe(&g.replace(
            r#""tolerance":0.0001"#, r#""tolerance":0"#)),
            "tolerance de bloc_fonctionnel du bloc b0 invalide");
        refuse("bf_profils_vides", &manifeste_graphe(&g.replace(
            r#""profils":["matriciel","natif"]"#, r#""profils":[]"#)),
            "profils doit être une liste non vide");
        refuse("bf_couches_vides", &manifeste_graphe(&g.replace(
            r#""couches":[{"nom":"h0","activation":"relu"},{"nom":"h1"}]"#,
            r#""couches":[]"#)),
            "couches doit être une liste non vide");
        refuse("bf_surface_cle", &manifeste_graphe(&g.replace(
            r#""surface":{"entree":"surface","sortie":"rsn"}"#,
            r#""surface":{"entree":"surface","sortie":"rsn","x":1}"#)),
            "clé inconnue dans bloc_fonctionnel du bloc b0.surface : x");
        refuse("bf_absent_cle", &manifeste_graphe(&g.replace(
            r#","trace":{"surface":true,"interne":false}"#, "")),
            "clé absente : bloc_fonctionnel du bloc b0.trace");
    }

    /// Première règle moteur/chargeur sur le contrat : un bloc fonctionnel dont
    /// seules les couches de surface sont exposées (trace interne interdite,
    /// profil actif connu) est refusé nommément par le moteur natif et par la
    /// conversion GGUF tant que le contrat n'est pas branché. Un bloc ordinaire
    /// reste accepté par le moteur natif (comportement inchangé).
    #[test]
    fn le_moteur_refuse_un_bloc_fonctionnel_non_branche() {
        let d = std::env::temp_dir().join("drave_drvm_bf_moteur.bin");
        let bf_ok = r#"{"surface":{"entree":"surface","sortie":"rsn"},"profils":["matriciel","natif"],"profil_actif":"matriciel","couches":[{"nom":"h0","activation":"relu"},{"nom":"h1"}],"surface_exposee":["surface_entree","surface_sortie"],"trace":{"surface":true,"interne":false},"tolerance":0.0001}"#;
        std::fs::write(&d, entete(VERSION, &manifeste_graphe(&graphe_bf(bf_ok)))).unwrap();
        let m = Drvm::open(&d).expect("DRVM valide");
        let e = match crate::native::Native::open(&m) {
            Err(e) => e.to_string(),
            Ok(_) => panic!("le moteur natif a accepté un bloc fonctionnel non branché"),
        };
        assert!(e.contains("bloc fonctionnel non exécuté par le moteur natif : b0"), "{e}");
        assert!(e.contains("profil actif matriciel connu"), "{e}");
        assert!(e.contains("trace interne interdite"), "{e}");
        let e2 = match m.en_gguf() {
            Err(e) => e.to_string(),
            Ok(_) => panic!("la conversion GGUF a accepté un bloc fonctionnel non branché"),
        };
        assert!(e2.contains("bloc fonctionnel non exécuté par la conversion GGUF : b0"), "{e2}");
        let _ = std::fs::remove_file(&d);

        // Contrôle négatif de contrôle : sans le champ, le manifeste n'est pas
        // refusé au titre de la règle (il échoue plus loin sur l'architecture,
        // ce qui prouve que la garde vise bien le seul champ fonctionnel).
        let d2 = std::env::temp_dir().join("drave_drvm_bf_moteur_absent.bin");
        std::fs::write(&d2, entete(VERSION, &manifeste_graphe(&graphe_valide("input")))).unwrap();
        let m2 = Drvm::open(&d2).expect("DRVM valide sans champ");
        let e3 = match crate::native::Native::open(&m2) {
            Err(e) => e.to_string(),
            Ok(_) => panic!("le moteur natif a accepté un manifeste sans architecture"),
        };
        assert!(!e3.contains("bloc fonctionnel"), "{e3}");
        let _ = std::fs::remove_file(&d2);
    }
}

impl Drvm {
    /// Reconstruit un GGUF complet **en mémoire** à partir du DRVM.
    /// Aucun fichier temporaire : `Gguf::depuis_octets` le lit directement.
    pub fn en_gguf(&self) -> Result<Vec<u8>, ErreurDrvm> {
        // Première règle du contrat au chargeur : la conversion GGUF ne sait pas
        // exécuter un bloc fonctionnel (surface seule, trace interne interdite,
        // profil actif du contrat). Refus nommé, jamais silence.
        if let Some(b) = self.blocs.iter().find(|b| b.bloc_fonctionnel.is_some()) {
            let bf = b.bloc_fonctionnel.as_ref().unwrap();
            return Err(ErreurDrvm(format!(
                "bloc fonctionnel non exécuté par la conversion GGUF : {} (surface {} -> {}, surface_exposee [{}], profil actif {} connu, trace interne interdite) : contrat de surface non branché",
                b.id, bf.surface_entree, bf.surface_sortie,
                bf.surface_exposee.join(","), bf.profil_actif)));
        }
        let kv = self.tenseur("__gguf_kv")
            .ok_or_else(|| ErreurDrvm("tenseur __gguf_kv absent".into()))?;
        let imp = self.manifeste.get("execution").and_then(|e| e.get("import"))
            .ok_or_else(|| ErreurDrvm("execution.import absent".into()))?;
        let version = imp.get("version").and_then(Json::as_u64).unwrap_or(3) as u32;
        let n_kv = imp.get("n_kv").and_then(Json::as_u64)
            .ok_or_else(|| ErreurDrvm("import.n_kv absent : régénérer le DRVM".into()))?;
        let align = imp.get("alignement").and_then(Json::as_u64).unwrap_or(32) as usize;
        let tensors: Vec<&Tenseur> = self.tenseurs.iter()
            .filter(|t| t.name != "__gguf_kv").collect();
        let mut out: Vec<u8> = Vec::new();
        out.extend_from_slice(b"GGUF");
        out.extend_from_slice(&version.to_le_bytes());
        out.extend_from_slice(&(tensors.len() as u64).to_le_bytes());
        out.extend_from_slice(&n_kv.to_le_bytes());
        out.extend_from_slice(kv);
        for t in &tensors {
            let nom = t.name.as_bytes();
            out.extend_from_slice(&(nom.len() as u64).to_le_bytes());
            out.extend_from_slice(nom);
            let shape = self.manifeste.get("tensors").and_then(Json::as_array)
                .and_then(|a| a.iter().find(|x| x.get("name").and_then(Json::as_str) == Some(t.name.as_str())))
                .and_then(|x| x.get("shape")).and_then(Json::as_array)
                .ok_or_else(|| ErreurDrvm(format!("shape absente : {}", t.name)))?;
            out.extend_from_slice(&(shape.len() as u32).to_le_bytes());
            for d in shape.iter().rev() {
                out.extend_from_slice(&d.as_u64().unwrap_or(0).to_le_bytes());
            }
            let ttype: u32 = t.dtype.trim_start_matches("gguf_").parse()
                .map_err(|_| ErreurDrvm(format!("type GGUF illisible : {}", t.dtype)))?;
            out.extend_from_slice(&ttype.to_le_bytes());
            out.extend_from_slice(&t.offset.to_le_bytes());
        }
        while out.len() % align != 0 { out.push(0); }
        let data_start = out.len();
        let total = self.tenseurs.iter().filter(|t| t.name != "__gguf_kv")
            .map(|t| t.offset as usize + t.nbytes as usize).max().unwrap_or(0);
        out.resize(data_start + total, 0);
        for t in &tensors {
            let src = self.tenseur(&t.name).ok_or_else(|| ErreurDrvm(format!("tenseur absent : {}", t.name)))?;
            let a = data_start + t.offset as usize;
            out[a..a + src.len()].copy_from_slice(src);
        }
        Ok(out)
    }
}
