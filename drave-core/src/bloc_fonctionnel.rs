//! Blocs fonctionnels P0 — premier profil exécutable : **matriciel dense**, surface native.
//!
//! Le contrat DRVM `bloc_fonctionnel` (docs/theorie/blocs-fonctionnels.md) décrit la
//! surface et les couches internes ; ce module branche le premier profil exécutable :
//!   - `profil_actif == "matriciel"` uniquement (le profil `natif` est refusé nommément) ;
//!   - poids des couches dans le payload DRVM, convention `bf.<bloc>.<couche>.weight`
//!     (shape `[sortie, entree]`, f32) et `bf.<bloc>.<couche>.bias` (shape `[sortie]`, f32) ;
//!   - calcul dense en f64 (même sémantique que la référence Python `matriciel`) ;
//!   - trace/rejeu **DRVF v4 de surface** : seuls les ports `surface_entree` (0) et
//!     `surface_sortie` (1) sont écrits, en f64 exact ; aucune couche interne n'est
//!     adressable ni tracée.
//!
//! Les refus sont nommés : profil non exécuté, tenseur absent/mal formé, dimension
//! incohérente, activation inconnue, couche interne demandée, trace invalide ou rejeu
//! hors tolérance.

use crate::drvm::{Drvm, ErreurDrvm, Tenseur};
use crate::sha256;
use std::fs;
use std::path::Path;

pub const PREFIXE_TENSEUR: &str = "bf";
pub const VERSION_TRACE_SURFACE: u16 = 4;
pub const PORT_ENTREE: u16 = 0;
pub const PORT_SORTIE: u16 = 1;
pub const PORT_FIN: u16 = 0xFFFF;
const MAX_VALEURS: usize = 1_000_000;

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Activation {
    Identite,
    Relu,
}

impl Activation {
    fn depuis(nom: Option<&str>, ou: &str) -> Result<Self, ErreurDrvm> {
        match nom {
            None | Some("identite") | Some("identity") => Ok(Activation::Identite),
            Some("relu") => Ok(Activation::Relu),
            Some(x) => Err(ErreurDrvm(format!(
                "activation non exécutée pour {ou} : {x} (relu, identite"))),
        }
    }
    fn appliquer(self, x: f64) -> f64 {
        match self {
            Activation::Identite => x,
            Activation::Relu => if x > 0.0 { x } else { 0.0 },
        }
    }
    pub fn nom(self) -> &'static str {
        match self {
            Activation::Identite => "identite",
            Activation::Relu => "relu",
        }
    }
}

#[derive(Debug, Clone)]
pub struct CoucheMatricielle {
    pub nom: String,
    pub activation: Activation,
    pub entree: usize,
    pub sortie: usize,
    poids: Vec<f64>,
    biais: Vec<f64>,
}

#[derive(Debug, Clone)]
pub struct BlocFonctionnelMatriciel {
    pub bloc_id: String,
    pub surface_entree: String,
    pub surface_sortie: String,
    pub profil: String,
    pub profils: Vec<String>,
    pub tolerance: f64,
    pub entree: usize,
    pub sortie: usize,
    pub surface_exposee: Vec<String>,
    pub couches: Vec<CoucheMatricielle>,
}

fn u16le(b: &[u8], o: usize) -> Result<u16, ErreurDrvm> {
    if o + 2 > b.len() {
        return Err(ErreurDrvm("trace DRVF de surface tronquée".into()));
    }
    Ok(u16::from_le_bytes([b[o], b[o + 1]]))
}
fn u32le(b: &[u8], o: usize) -> Result<u32, ErreurDrvm> {
    if o + 4 > b.len() {
        return Err(ErreurDrvm("trace DRVF de surface tronquée".into()));
    }
    Ok(u32::from_le_bytes([b[o], b[o + 1], b[o + 2], b[o + 3]]))
}
fn f64le(b: &[u8]) -> f64 {
    f64::from_le_bytes(b[..8].try_into().unwrap())
}

fn lire_tenseur(d: &Drvm, nom: &str, bloc_id: &str) -> Result<(Vec<usize>, Vec<f64>), ErreurDrvm> {
    let t: &Tenseur = d.tenseurs.iter().find(|t| t.name == nom)
        .ok_or_else(|| ErreurDrvm(format!("tenseur absent pour le bloc fonctionnel {bloc_id} : {nom}")))?;
    if t.bloc != bloc_id {
        return Err(ErreurDrvm(format!(
            "tenseur {nom} du bloc {} alors que le bloc fonctionnel attend {bloc_id}", t.bloc)));
    }
    if t.dtype != "f32" {
        return Err(ErreurDrvm(format!(
            "tenseur {nom} : dtype {} non exécuté par le profil matriciel (f32 requis)", t.dtype)));
    }
    if let Some(q) = &t.quant {
        if !q.is_empty() {
            return Err(ErreurDrvm(format!(
                "tenseur {nom} : payload quantifié {q} non exécuté par le profil matriciel (f32 brut requis)")));
        }
    }
    if t.shape.is_empty() {
        return Err(ErreurDrvm(format!("tenseur {nom} : shape vide")));
    }
    let mut shape = Vec::with_capacity(t.shape.len());
    let mut attendu: u64 = 1;
    for &x in &t.shape {
        if x == 0 || x > (MAX_VALEURS as u64) {
            return Err(ErreurDrvm(format!("tenseur {nom} : dimension invalide {x}")));
        }
        shape.push(x as usize);
        attendu = attendu.checked_mul(x)
            .ok_or_else(|| ErreurDrvm(format!("tenseur {nom} : dimensions trop grandes")))?;
    }
    if attendu.checked_mul(4) != Some(t.nbytes) {
        return Err(ErreurDrvm(format!(
            "tenseur {nom} : shape {:?} × 4 o != nbytes {}", t.shape, t.nbytes)));
    }
    let data = d.tenseur(nom)
        .ok_or_else(|| ErreurDrvm(format!("tenseur {nom} : payload absent")))?;
    if data.len() as u64 != t.nbytes || data.len() % 4 != 0 {
        return Err(ErreurDrvm(format!("tenseur {nom} : payload de taille incohérente")));
    }
    let mut vals = Vec::with_capacity(attendu as usize);
    for c in data.chunks_exact(4) {
        let v = f32::from_le_bytes([c[0], c[1], c[2], c[3]]) as f64;
        if !v.is_finite() {
            return Err(ErreurDrvm(format!("tenseur {nom} : valeur non finie")));
        }
        vals.push(v);
    }
    Ok((shape, vals))
}

/// Charge et valide le premier profil exécutable d'un bloc fonctionnel.
pub fn charger(d: &Drvm, bloc_id: &str) -> Result<BlocFonctionnelMatriciel, ErreurDrvm> {
    let b = d.bloc(bloc_id)
        .ok_or_else(|| ErreurDrvm(format!("bloc inconnu : {bloc_id}")))?;
    let bf = b.bloc_fonctionnel.as_ref()
        .ok_or_else(|| ErreurDrvm(format!("bloc sans bloc_fonctionnel : {bloc_id}")))?;
    if !bf.surface_seule() || !bf.trace_surface || bf.trace_interne {
        return Err(ErreurDrvm(format!(
            "contrat de surface invalide pour le bloc fonctionnel {bloc_id} (surface seule, trace surface seulement)")));
    }
    if !matches!(bf.profil_actif.as_str(), "matriciel" | "natif") {
        return Err(ErreurDrvm(format!(
            "profil non exécuté pour le bloc fonctionnel {bloc_id} : {} (profils branchés : matriciel, natif)",
            bf.profil_actif)));
    }
    if !bf.tolerance.is_finite() || bf.tolerance <= 0.0 {
        return Err(ErreurDrvm(format!(
            "tolérance invalide pour le bloc fonctionnel {bloc_id} : {}", bf.tolerance)));
    }
    if bf.surface_exposee.is_empty() {
        return Err(ErreurDrvm(format!(
            "surface_exposee vide pour le bloc fonctionnel {bloc_id}")));
    }
    let mut couches = Vec::with_capacity(bf.couches.len());
    let mut noms_vus = std::collections::BTreeSet::new();
    let mut dim_attendue: Option<usize> = None;
    let mut dim_entree: Option<usize> = None;
    for c in &bf.couches {
        if !noms_vus.insert(c.nom.clone()) {
            return Err(ErreurDrvm(format!(
                "couche dupliquée dans le bloc fonctionnel {bloc_id} : {}", c.nom)));
        }
        if c.nom == "surface_entree" || c.nom == "surface_sortie" {
            return Err(ErreurDrvm(format!(
                "nom de couche réservé dans le bloc fonctionnel {bloc_id} : {}", c.nom)));
        }
        let activation = Activation::depuis(c.activation.as_deref(),
                                             &format!("{bloc_id}.{}", c.nom))?;
        let nom_w = format!("{PREFIXE_TENSEUR}.{bloc_id}.{}.weight", c.nom);
        let nom_b = format!("{PREFIXE_TENSEUR}.{bloc_id}.{}.bias", c.nom);
        let (sw, vw) = lire_tenseur(d, &nom_w, bloc_id)?;
        let (sb, vb) = lire_tenseur(d, &nom_b, bloc_id)?;
        if sw.len() != 2 {
            return Err(ErreurDrvm(format!(
                "tenseur {nom_w} : shape {:?} non matricielle (2 dimensions attendues)", sw)));
        }
        if sb.len() != 1 {
            return Err(ErreurDrvm(format!(
                "tenseur {nom_b} : shape {:?} non vectorielle (1 dimension attendue)", sb)));
        }
        let sortie = sw[0];
        let entree = sw[1];
        if let Some(prev) = dim_attendue {
            if entree != prev {
                return Err(ErreurDrvm(format!(
                    "dimension incohérente entre couches du bloc {bloc_id} : {} entrée {entree} != sortie précédente {prev}",
                    c.nom)));
            }
        } else {
            dim_entree = Some(entree);
        }
        if vb.len() != sortie {
            return Err(ErreurDrvm(format!(
                "biais {nom_b} : longueur {} != sortie {sortie}", vb.len())));
        }
        dim_attendue = Some(sortie);
        couches.push(CoucheMatricielle {
            nom: c.nom.clone(), activation, entree, sortie, poids: vw, biais: vb,
        });
    }
    let entree = dim_entree.ok_or_else(|| ErreurDrvm(format!(
        "bloc fonctionnel {bloc_id} sans couche exécutable")))?;
    let sortie = dim_attendue.unwrap();
    Ok(BlocFonctionnelMatriciel {
        bloc_id: bloc_id.to_string(),
        surface_entree: bf.surface_entree.clone(),
        surface_sortie: bf.surface_sortie.clone(),
        profil: bf.profil_actif.clone(),
        profils: bf.profils.clone(),
        tolerance: bf.tolerance,
        entree, sortie,
        surface_exposee: bf.surface_exposee.clone(),
        couches,
    })
}

impl BlocFonctionnelMatriciel {
    /// Profil effectif : celui demandé (ou le profil actif du manifeste), qui doit
    /// être déclaré dans `profils` et branché (`matriciel` ou `natif`).
    pub fn profil_effectif(&self, profil: Option<&str>) -> Result<String, ErreurDrvm> {
        let p = profil.unwrap_or(&self.profil);
        if !self.profils.iter().any(|x| x == p) {
            return Err(ErreurDrvm(format!(
                "profil inconnu pour le bloc fonctionnel {} : {p} (profils [{}])",
                self.bloc_id, self.profils.join(","))));
        }
        match p {
            "matriciel" | "natif" => Ok(p.to_string()),
            _ => Err(ErreurDrvm(format!(
                "profil non exécuté pour le bloc fonctionnel {} : {p} (profils branchés : matriciel, natif)",
                self.bloc_id))),
        }
    }

    fn valider_entree(&self, entree: &[f64]) -> Result<(), ErreurDrvm> {
        if !self.surface_exposee.iter().any(|s| s == "surface_sortie") {
            return Err(ErreurDrvm(format!(
                "surface_sortie non exposée par le bloc fonctionnel {}", self.bloc_id)));
        }
        if entree.len() != self.entree {
            return Err(ErreurDrvm(format!(
                "dimension d'entrée invalide pour le bloc fonctionnel {} : {} != {}",
                self.bloc_id, entree.len(), self.entree)));
        }
        if entree.iter().any(|v| !v.is_finite()) {
            return Err(ErreurDrvm(format!(
                "entrée non finie pour le bloc fonctionnel {}", self.bloc_id)));
        }
        Ok(())
    }

    fn executer_matriciel(&self, entree: &[f64]) -> Result<Vec<f64>, ErreurDrvm> {
        let mut x = entree.to_vec();
        for c in &self.couches {
            let mut y = vec![0.0f64; c.sortie];
            for o in 0..c.sortie {
                let mut acc = c.biais[o];
                let row = &c.poids[o * c.entree..(o + 1) * c.entree];
                for i in 0..c.entree {
                    acc += row[i] * x[i];
                }
                y[o] = c.activation.appliquer(acc);
            }
            x = y;
        }
        Ok(x)
    }

    /// Profil `natif` : listes valuées creuses (indice, valeur) sur les seules
    /// activations non nulles ; même fonction que le dense, sans les zéros.
    fn executer_natif(&self, entree: &[f64]) -> Result<Vec<f64>, ErreurDrvm> {
        let mut events: Vec<(usize, f64)> = entree.iter().enumerate()
            .filter(|(_, v)| **v != 0.0)
            .map(|(i, v)| (i, *v)).collect();
        for c in &self.couches {
            let mut suivants: Vec<(usize, f64)> = Vec::new();
            for o in 0..c.sortie {
                let mut acc = c.biais[o];
                let row = &c.poids[o * c.entree..(o + 1) * c.entree];
                for &(i, v) in &events {
                    acc += row[i] * v;
                }
                let y = c.activation.appliquer(acc);
                if y.to_bits() != 0 {
                    suivants.push((o, y));
                }
            }
            events = suivants;
        }
        let mut y = vec![0.0f64; self.sortie];
        for (i, v) in events { y[i] = v; }
        Ok(y)
    }

    /// Exécute la pile selon le profil demandé (`matriciel` dense ou `natif`
    /// événementiel) sur une entrée de surface (f64).
    pub fn executer_profil(&self, entree: &[f64], profil: &str) -> Result<Vec<f64>, ErreurDrvm> {
        let p = self.profil_effectif(Some(profil))?;
        self.valider_entree(entree)?;
        let y = match p.as_str() {
            "matriciel" => self.executer_matriciel(entree)?,
            "natif" => self.executer_natif(entree)?,
            _ => unreachable!(),
        };
        if y.iter().any(|v| !v.is_finite()) {
            return Err(ErreurDrvm(format!(
                "sortie non finie pour le bloc fonctionnel {}", self.bloc_id)));
        }
        Ok(y)
    }

    /// Exécute la pile sur le profil actif déclaré par le manifeste.
    pub fn executer(&self, entree: &[f64]) -> Result<Vec<f64>, ErreurDrvm> {
        let p = self.profil.clone();
        self.executer_profil(entree, &p)
    }

    /// Seules les couches de surface déclarées sont adressables ; une couche
    /// interne (ou un nom inconnu) est refusée en le nommant.
    pub fn verifier_couche(&self, couche: &str) -> Result<(), ErreurDrvm> {
        if self.surface_exposee.iter().any(|s| s == couche) {
            Ok(())
        } else {
            Err(ErreurDrvm(format!(
                "couche non exposée à la surface du bloc fonctionnel {} : {couche} (surface_exposee [{}]) ; les couches internes ne sont pas adressables",
                self.bloc_id, self.surface_exposee.join(","))))
        }
    }
}

/// Écrit une trace DRVF v4 de surface (ports entrée/sortie, f64 exacts) et retourne
/// le SHA-256 hexadécimal des octets écrits.
pub fn ecrire_trace_surface(chemin: &Path, entree: &[f64],
                            sortie: &[f64]) -> Result<String, ErreurDrvm> {
    if entree.len() > MAX_VALEURS || sortie.len() > MAX_VALEURS {
        return Err(ErreurDrvm("trace de surface trop grande".into()));
    }
    if entree.iter().chain(sortie.iter()).any(|v| !v.is_finite()) {
        return Err(ErreurDrvm("trace de surface : valeur non finie".into()));
    }
    let mut b = Vec::new();
    b.extend_from_slice(b"DRVF");
    b.extend_from_slice(&VERSION_TRACE_SURFACE.to_le_bytes());
    b.extend_from_slice(&2u32.to_le_bytes()); // n_ports
    b.extend_from_slice(&0u32.to_le_bytes()); // réservé
    for (port, vals) in [(PORT_ENTREE, entree), (PORT_SORTIE, sortie)] {
        b.extend_from_slice(&port.to_le_bytes());
        b.extend_from_slice(&0u32.to_le_bytes()); // position
        b.extend_from_slice(&(vals.len() as u32).to_le_bytes());
        for v in vals {
            b.extend_from_slice(&v.to_le_bytes());
        }
    }
    b.extend_from_slice(&PORT_FIN.to_le_bytes());
    fs::write(chemin, &b)
        .map_err(|e| ErreurDrvm(format!("écriture trace de surface {chemin:?} : {e}")))?;
    Ok(sha256::hex_digest(&b))
}

#[derive(Debug, Clone, PartialEq)]
pub struct TraceSurface {
    pub entree: Vec<f64>,
    pub sortie: Vec<f64>,
}

/// Lit une trace DRVF v4 de surface en refusant version, ports, tailles et
/// valeurs non finies ; aucune autre version n'est acceptée par ce lecteur.
pub fn lire_trace_surface(chemin: &Path) -> Result<TraceSurface, ErreurDrvm> {
    let b = fs::read(chemin)
        .map_err(|e| ErreurDrvm(format!("lecture trace de surface {chemin:?} : {e}")))?;
    if b.len() < 14 {
        return Err(ErreurDrvm("trace DRVF de surface trop courte".into()));
    }
    if &b[0..4] != b"DRVF" {
        return Err(ErreurDrvm("trace DRVF de surface : magie invalide".into()));
    }
    let version = u16le(&b, 4)?;
    if version != VERSION_TRACE_SURFACE {
        return Err(ErreurDrvm(format!(
            "trace DRVF de surface : version {version} non supportée (4 attendue)")));
    }
    let n_ports = u32le(&b, 6)?;
    let reserve = u32le(&b, 10)?;
    if n_ports != 2 || reserve != 0 {
        return Err(ErreurDrvm("trace DRVF de surface : en-tête invalide".into()));
    }
    let mut pos = 14usize;
    let mut entree: Option<Vec<f64>> = None;
    let mut sortie: Option<Vec<f64>> = None;
    let mut fin_vue = false;
    while pos < b.len() {
        let port = u16le(&b, pos)?;
        pos += 2;
        if port == PORT_FIN {
            if pos != b.len() {
                return Err(ErreurDrvm("trace DRVF de surface : octets après la sentinelle".into()));
            }
            fin_vue = true;
            break;
        }
        if pos + 12 > b.len() {
            return Err(ErreurDrvm("trace DRVF de surface tronquée".into()));
        }
        let position = u32le(&b, pos)?;
        let n = u32le(&b, pos + 4)? as usize;
        pos += 8;
        if port != PORT_ENTREE && port != PORT_SORTIE {
            return Err(ErreurDrvm(format!("trace DRVF de surface : port inconnu {port}")));
        }
        if position != 0 {
            return Err(ErreurDrvm(format!(
                "trace DRVF de surface : position {position} non supportée (0 attendu)")));
        }
        if n > MAX_VALEURS || pos.checked_add(n.checked_mul(8).ok_or_else(|| {
            ErreurDrvm("trace DRVF de surface : taille invalide".into())
        })?).map(|e| e > b.len()).unwrap_or(true) {
            return Err(ErreurDrvm("trace DRVF de surface tronquée ou taille invalide".into()));
        }
        let mut vals = Vec::with_capacity(n);
        for _ in 0..n {
            let v = f64le(&b[pos..pos + 8]);
            if !v.is_finite() {
                return Err(ErreurDrvm("trace DRVF de surface : valeur non finie".into()));
            }
            vals.push(v);
            pos += 8;
        }
        let cible = if port == PORT_ENTREE { &mut entree } else { &mut sortie };
        if cible.is_some() {
            return Err(ErreurDrvm(format!("trace DRVF de surface : port dupliqué {port}")));
        }
        *cible = Some(vals);
    }
    if !fin_vue {
        return Err(ErreurDrvm("trace DRVF de surface : sentinelle absente".into()));
    }
    let entree = entree.ok_or_else(|| ErreurDrvm("trace DRVF de surface : port entrée absent".into()))?;
    let sortie = sortie.ok_or_else(|| ErreurDrvm("trace DRVF de surface : port sortie absent".into()))?;
    Ok(TraceSurface { entree, sortie })
}

#[derive(Debug, Clone)]
pub struct RejeuSurface {
    pub profil: String,
    pub entree: Vec<f64>,
    pub sortie_rejeu: Vec<f64>,
    pub sortie_trace: Vec<f64>,
    pub ecart_max: f64,
    pub tolerance: f64,
}

/// Rejoue une trace de surface sur le même bloc avec le profil actif.
pub fn rejouer(d: &Drvm, bloc_id: &str, trace: &Path) -> Result<RejeuSurface, ErreurDrvm> {
    rejouer_profil(d, bloc_id, trace, None)
}

/// Rejoue une trace de surface sur le même bloc avec un profil choisi (défaut :
/// profil actif du manifeste) : mêmes entrées, même profil, sortie comparée à la
/// tolérance déclarée. Refus nommé hors tolérance.
pub fn rejouer_profil(d: &Drvm, bloc_id: &str, trace: &Path,
                      profil: Option<&str>) -> Result<RejeuSurface, ErreurDrvm> {
    let bloc = charger(d, bloc_id)?;
    let p = bloc.profil_effectif(profil)?;
    let t = lire_trace_surface(trace)?;
    let sortie = bloc.executer_profil(&t.entree, &p)?;
    if sortie.len() != t.sortie.len() {
        return Err(ErreurDrvm(format!(
            "rejeu : dimension sortie {} != trace {}", sortie.len(), t.sortie.len())));
    }
    let ecart_max = sortie.iter().zip(t.sortie.iter())
        .map(|(a, b)| (a - b).abs()).fold(0.0f64, f64::max);
    if !ecart_max.is_finite() || ecart_max > bloc.tolerance {
        return Err(ErreurDrvm(format!(
            "rejeu hors tolérance du bloc fonctionnel {bloc_id} : écart max {ecart_max:e} > {}",
            bloc.tolerance)));
    }
    Ok(RejeuSurface { profil: p, entree: t.entree, sortie_rejeu: sortie,
                      sortie_trace: t.sortie, ecart_max, tolerance: bloc.tolerance })
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::drvm::{ALIGNEMENT, HEADER_SIZE, MAGIC, VERSION};

    fn octets_f32(v: &[f32]) -> Vec<u8> {
        let mut o = Vec::with_capacity(v.len() * 4);
        for x in v { o.extend_from_slice(&x.to_le_bytes()); }
        o
    }

    fn drvm_test(chemin: &Path, bf: &str, tenseurs: &[(&str, &[usize], &[f32])]) {
        let mut payload = Vec::new();
        let mut specs = Vec::new();
        for (nom, shape, vals) in tenseurs {
            while payload.len() % ALIGNEMENT != 0 { payload.push(0); }
            let offset = payload.len();
            let data = octets_f32(vals);
            payload.extend_from_slice(&data);
            let sh: Vec<String> = shape.iter().map(|x| x.to_string()).collect();
            specs.push(format!(
                r#"{{"name":"{nom}","bloc":"b0","dtype":"f32","shape":[{}],"offset":{offset},"nbytes":{},"quant":null,"sparsity":0.0}}"#,
                sh.join(","), data.len()));
        }
        let manifeste = format!(
            r#"{{"format":"DRVM","version":0,"model":{{"name":"test-bf"}},"graph":{{"blocks":[{{"id":"b0","kind":"local_mixer","inputs":[],"outputs":[],"bloc_fonctionnel":{bf}}}],"regions":[{{"id":"r0","blocks":["b0"]}}],"routes":[],"heads":[],"thought":null,"bridge":null}},"tensors":[{}],"execution":{{"activation":"DRVF","placement":"local"}}}}"#,
            specs.join(","));
        let mlen = manifeste.len();
        let mut m = manifeste.into_bytes();
        while m.len() % ALIGNEMENT != 0 { m.push(0); }
        let poff = HEADER_SIZE + m.len();
        let total = poff + payload.len();
        let mut b = vec![0u8; HEADER_SIZE];
        b[0..4].copy_from_slice(MAGIC);
        b[4..6].copy_from_slice(&VERSION.to_le_bytes());
        b[6..8].copy_from_slice(&(HEADER_SIZE as u16).to_le_bytes());
        b[8..12].copy_from_slice(&(mlen as u32).to_le_bytes());
        b[12..20].copy_from_slice(&(poff as u64).to_le_bytes());
        b[20..28].copy_from_slice(&(total as u64).to_le_bytes());
        b.extend_from_slice(&m);
        b.extend_from_slice(&payload);
        std::fs::write(chemin, b).unwrap();
    }

    const BF_MATRICIEL: &str = r#"{"surface":{"entree":"surface","sortie":"rsn"},"profils":["matriciel","natif"],"profil_actif":"matriciel","couches":[{"nom":"h0","activation":"relu"},{"nom":"h1","activation":"identite"}],"surface_exposee":["surface_entree","surface_sortie"],"trace":{"surface":true,"interne":false},"tolerance":1e-4}"#;

    fn tenseurs_exemple() -> Vec<(&'static str, &'static [usize], Vec<f32>)> {
        vec![
            ("bf.b0.h0.weight", &[2usize, 2usize], vec![2.0, -1.0, 0.5, 1.0]),
            ("bf.b0.h0.bias", &[2usize], vec![0.0, 0.25]),
            ("bf.b0.h1.weight", &[2usize, 2usize], vec![1.5, 2.0, -1.0, 0.5]),
            ("bf.b0.h1.bias", &[2usize], vec![0.1, -0.2]),
        ]
    }

    fn ecrire_exemple(chemin: &Path) {
        let ts = tenseurs_exemple();
        let refs: Vec<(&str, &[usize], &[f32])> = ts.iter()
            .map(|(n, s, v)| (*n, *s, v.as_slice())).collect();
        drvm_test(chemin, BF_MATRICIEL, &refs);
    }

    #[test]
    fn execute_profil_matriciel_et_compare_reference() {
        let dpath = std::env::temp_dir().join("drave_bf_exec_test.drvm");
        ecrire_exemple(&dpath);
        let d = Drvm::open(&dpath).expect("drvm");
        let bloc = charger(&d, "b0").expect("chargement profil matriciel");
        assert_eq!(bloc.entree, 2);
        assert_eq!(bloc.sortie, 2);
        let y = bloc.executer(&[0.5, -1.0]).expect("exécution");
        assert!((y[0] - 3.1).abs() < 1e-6, "{y:?}");
        assert!((y[1] + 2.2).abs() < 1e-6, "{y:?}");
        let _ = std::fs::remove_file(&dpath);
    }

    #[test]
    fn refuse_couche_interne_et_profil_inconnu_mais_execute_natif() {
        let dpath = std::env::temp_dir().join("drave_bf_refus_test.drvm");
        ecrire_exemple(&dpath);
        let d = Drvm::open(&dpath).expect("drvm");
        let bloc = charger(&d, "b0").expect("bloc");
        let e = bloc.verifier_couche("h0").unwrap_err().to_string();
        assert!(e.contains("couche non exposée à la surface"), "{e}");
        bloc.verifier_couche("surface_sortie").expect("surface");
        let e_inconnu = bloc.profil_effectif(Some("inconnu")).unwrap_err().to_string();
        assert!(e_inconnu.contains("profil inconnu"), "{e_inconnu}");
        // P1 : même entrée, natif événementiel == matriciel dense (sans perte).
        let a = bloc.executer_profil(&[0.5, -1.0], "matriciel").expect("mat");
        let b = bloc.executer_profil(&[0.5, -1.0], "natif").expect("natif");
        assert_eq!(a, b, "matriciel {a:?} != natif {b:?}");
        let _ = std::fs::remove_file(&dpath);

        let bf_natif = BF_MATRICIEL.replace(r#""profil_actif":"matriciel""#,
                                           r#""profil_actif":"natif""#);
        let dpath2 = std::env::temp_dir().join("drave_bf_natif_test.drvm");
        let ts = tenseurs_exemple();
        let refs: Vec<(&str, &[usize], &[f32])> = ts.iter()
            .map(|(n, s, v)| (*n, *s, v.as_slice())).collect();
        drvm_test(&dpath2, &bf_natif, &refs);
        let d2 = Drvm::open(&dpath2).expect("drvm natif");
        let bloc_natif = charger(&d2, "b0").expect("profil natif chargé");
        assert_eq!(bloc_natif.profil, "natif");
        let y = bloc_natif.executer(&[0.5, -1.0]).expect("exécution natif");
        assert!((y[0] - 3.1).abs() < 1e-6, "{y:?}");
        assert!((y[1] + 2.2).abs() < 1e-6, "{y:?}");
        let _ = std::fs::remove_file(&dpath2);
    }

    #[test]
    fn refuse_tenseur_absent_activation_et_dimension() {
        let ts = tenseurs_exemple();
        let refs: Vec<(&str, &[usize], &[f32])> = ts.iter()
            .map(|(n, s, v)| (*n, *s, v.as_slice())).collect();
        let dpath = std::env::temp_dir().join("drave_bf_absent_test.drvm");
        drvm_test(&dpath, BF_MATRICIEL, &refs[..3]);
        let d = Drvm::open(&dpath).expect("drvm");
        let e = charger(&d, "b0").unwrap_err().to_string();
        assert!(e.contains("tenseur absent") && e.contains("h1.bias"), "{e}");
        let _ = std::fs::remove_file(&dpath);

        let bf_act = BF_MATRICIEL.replace(r#""activation":"relu""#,
                                          r#""activation":"tanh""#);
        let dpath2 = std::env::temp_dir().join("drave_bf_act_test.drvm");
        drvm_test(&dpath2, &bf_act, &refs);
        let d2 = Drvm::open(&dpath2).expect("drvm");
        let e2 = charger(&d2, "b0").unwrap_err().to_string();
        assert!(e2.contains("activation non exécutée"), "{e2}");
        let _ = std::fs::remove_file(&dpath2);

        let ts_dim: Vec<(&str, &[usize], Vec<f32>)> = vec![
            ("bf.b0.h0.weight", &[2usize, 3usize][..], vec![1.0; 6]),
            ("bf.b0.h0.bias", &[2usize][..], vec![0.0; 2]),
            ("bf.b0.h1.weight", &[2usize, 4usize][..], vec![1.0; 8]),
            ("bf.b0.h1.bias", &[2usize][..], vec![0.0; 2]),
        ];
        let refs_dim: Vec<(&str, &[usize], &[f32])> = ts_dim.iter()
            .map(|(n, s, v)| (*n, *s, v.as_slice())).collect();
        let dpath3 = std::env::temp_dir().join("drave_bf_dim_test.drvm");
        drvm_test(&dpath3, BF_MATRICIEL, &refs_dim);
        let d3 = Drvm::open(&dpath3).expect("drvm");
        let e3 = charger(&d3, "b0").unwrap_err().to_string();
        assert!(e3.contains("dimension incohérente"), "{e3}");
        let _ = std::fs::remove_file(&dpath3);
    }

    #[test]
    fn trace_surface_et_rejeu_identiques() {
        let dpath = std::env::temp_dir().join("drave_bf_trace_model.drvm");
        ecrire_exemple(&dpath);
        let d = Drvm::open(&dpath).expect("drvm");
        let bloc = charger(&d, "b0").expect("bloc");
        let entree = [0.5, -1.0];
        let sortie = bloc.executer(&entree).expect("sortie");
        let t1 = std::env::temp_dir().join("drave_bf_trace_1.drvf");
        let t2 = std::env::temp_dir().join("drave_bf_trace_2.drvf");
        let sha1 = ecrire_trace_surface(&t1, &entree, &sortie).expect("trace");
        let lu = lire_trace_surface(&t1).expect("lecture trace");
        assert_eq!(lu.entree, entree.to_vec());
        assert_eq!(lu.sortie, sortie);
        let r = rejouer(&d, "b0", &t1).expect("rejeu");
        assert!(r.ecart_max <= 1e-12, "{}", r.ecart_max);
        let sha2 = ecrire_trace_surface(&t2, &r.entree, &r.sortie_rejeu).expect("trace2");
        assert_eq!(sha1, sha2, "la trace de surface doit être identique au rejeu");
        let _ = std::fs::remove_file(&dpath);
        let _ = std::fs::remove_file(&t1);
        let _ = std::fs::remove_file(&t2);
    }

    #[test]
    fn refuse_trace_invalide_et_rejeu_hors_tolerance() {
        let dpath = std::env::temp_dir().join("drave_bf_trace_refus_model.drvm");
        ecrire_exemple(&dpath);
        let d = Drvm::open(&dpath).expect("drvm");
        let bloc = charger(&d, "b0").expect("bloc");
        let entree = [0.5, -1.0];
        let sortie = bloc.executer(&entree).expect("sortie");
        let t = std::env::temp_dir().join("drave_bf_trace_refus.drvf");
        ecrire_trace_surface(&t, &entree, &sortie).expect("trace");
        let mut brut = std::fs::read(&t).unwrap();
        // version inconnue
        let mut mauvais = brut.clone();
        mauvais[4..6].copy_from_slice(&99u16.to_le_bytes());
        let tv = std::env::temp_dir().join("drave_bf_trace_mauvaise_version.drvf");
        std::fs::write(&tv, &mauvais).unwrap();
        let e = lire_trace_surface(&tv).unwrap_err().to_string();
        assert!(e.contains("version 99 non supportée"), "{e}");
        let _ = std::fs::remove_file(&tv);
        // sortie altérée : hors tolérance au rejeu
        let mut altere = brut.clone();
        // dernière valeur f64 avant la sentinelle de 2 octets
        let p = altere.len() - 2 - 8;
        let v = f64le(&altere[p..p + 8]) + 0.01;
        altere[p..p + 8].copy_from_slice(&v.to_le_bytes());
        let ta = std::env::temp_dir().join("drave_bf_trace_alteree.drvf");
        std::fs::write(&ta, &altere).unwrap();
        let e2 = rejouer(&d, "b0", &ta).unwrap_err().to_string();
        assert!(e2.contains("rejeu hors tolérance"), "{e2}");
        // troncature : refus nommé
        let tc = std::env::temp_dir().join("drave_bf_trace_courte.drvf");
        std::fs::write(&tc, &brut[..20]).unwrap();
        let e3 = lire_trace_surface(&tc).unwrap_err().to_string();
        assert!(e3.contains("tronquée"), "{e3}");
        let _ = std::fs::remove_file(&dpath);
        let _ = std::fs::remove_file(&t);
        let _ = std::fs::remove_file(&ta);
        let _ = std::fs::remove_file(&tc);
        let _ = &mut brut;
    }
}
