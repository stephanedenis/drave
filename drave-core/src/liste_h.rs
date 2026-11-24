//! liste_h.rs — le décodage du payload `liste-h` (v1) dans le moteur natif.
//!
//! Le format est spécifié dans `docs/implantation/format-liste-h.md` ; l'encodeur et le
//! décodeur de référence sont `tools/codec_listes.py`. Ce module est le **troisième**
//! décodeur (après numpy et la spec) et il doit rendre exactement les mêmes poids : sans
//! cela, un DRVM liste-h donnerait deux fonctions selon le moteur, ce que le dépôt interdit.
//!
//! Ce qu'il décode : préfixe partagé (hubs), queue en écarts triés (Huffman canonique,
//! table de préfixes), valeurs int8 / ternaire / int4, une échelle f32 par liste.
//! Ce qu'il ne fait PAS : refuser le reste. C'est `native.rs` qui refuse une `quant`
//! inconnue ; ici on ne traite que `liste-h` et on rend une erreur explicite sinon.

use crate::drvm::ErreurDrvm;

const MAGIE: &[u8; 4] = b"LH0\0";
const VERSION: u8 = 1;

struct Lecteur<'a> {
    b: &'a [u8],
    p: usize,
}

impl<'a> Lecteur<'a> {
    fn new(b: &'a [u8]) -> Self {
        Self { b, p: 0 }
    }
    fn u8(&mut self) -> Result<u8, ErreurDrvm> {
        let v = *self.b.get(self.p).ok_or_else(|| ErreurDrvm("liste-h : flux tronqué".into()))?;
        self.p += 1;
        Ok(v)
    }
    fn u32(&mut self) -> Result<u32, ErreurDrvm> {
        let s = self.b.get(self.p..self.p + 4)
            .ok_or_else(|| ErreurDrvm("liste-h : flux tronqué (u32)".into()))?;
        self.p += 4;
        Ok(u32::from_le_bytes([s[0], s[1], s[2], s[3]]))
    }
    fn f32(&mut self) -> Result<f32, ErreurDrvm> {
        let s = self.b.get(self.p..self.p + 4)
            .ok_or_else(|| ErreurDrvm("liste-h : flux tronqué (f32)".into()))?;
        self.p += 4;
        Ok(f32::from_le_bytes([s[0], s[1], s[2], s[3]]))
    }
    fn octets(&mut self, n: usize) -> Result<&'a [u8], ErreurDrvm> {
        let s = self.b.get(self.p..self.p + n)
            .ok_or_else(|| ErreurDrvm("liste-h : flux tronqué (octets)".into()))?;
        self.p += n;
        Ok(s)
    }
}

/// Les codes canoniques d'un jeu de longueurs — la MÊME règle que `codes_canoniques` en
/// Python : tri par (longueur, symbole), puis incrément et décalage. Si les deux règles
/// divergent d'un cran, tout le flux est faux : c'est le point fragile du format.
fn codes_canoniques(longueurs: &[u8]) -> Vec<u32> {
    let mut ordre: Vec<usize> = (0..longueurs.len()).collect();
    ordre.sort_by_key(|&i| (longueurs[i], i));
    let mut codes = vec![0u32; longueurs.len()];
    let mut code: u32 = 0;
    let mut prec: u32 = 0;
    for &i in &ordre {
        let l = longueurs[i] as u32;
        if l == 0 {
            continue;
        }
        code = if prec == 0 { 0 } else { (code + 1) << (l.saturating_sub(prec)) };
        codes[i] = code;
        prec = l;
    }
    codes
}

/// Décode un flux Huffman de `n` symboles (bits MSB d'abord) par une table de préfixes.
fn decoder_huffman(flux: &[u8], longueurs: &[u8], n: usize) -> Result<Vec<u32>, ErreurDrvm> {
    if n == 0 {
        return Ok(Vec::new());
    }
    let lmax = *longueurs.iter().max().unwrap_or(&0) as u32;
    if lmax == 0 {
        return Err(ErreurDrvm("liste-h : queue non vide sans codebook".into()));
    }
    if lmax > 16 {
        return Err(ErreurDrvm(format!("liste-h : longueur de code {lmax} > 16 (non supporté)")));
    }
    let codes = codes_canoniques(longueurs);
    let k = lmax;
    let taille = 1usize << k;
    let mut table = vec![u32::MAX; taille];
    for (sym, &l) in longueurs.iter().enumerate() {
        if l == 0 {
            continue;
        }
        let l = l as u32;
        let prefixe = codes[sym] << (k - l);
        let span = 1usize << (k - l);
        let entree = (l << 20) | sym as u32;
        for j in 0..span {
            table[(prefixe as usize) + j] = entree;
        }
    }
    let masque = (taille - 1) as u64;
    let mut out = Vec::with_capacity(n);
    let mut acc: u64 = 0;
    let mut nacc: u32 = 0;
    let mut octet = 0usize;
    for _ in 0..n {
        while nacc < k {
            if octet >= flux.len() {
                if nacc == 0 {
                    return Err(ErreurDrvm("liste-h : flux Huffman tronqué".into()));
                }
                acc <<= 8;
                nacc += 8;
                continue;
            }
            acc = (acc << 8) | flux[octet] as u64;
            nacc += 8;
            octet += 1;
        }
        let e = table[((acc >> (nacc - k)) & masque) as usize];
        if e == u32::MAX {
            return Err(ErreurDrvm("liste-h : préfixe Huffman inconnu".into()));
        }
        let l = e >> 20;
        out.push(e & 0x000F_FFFF);
        nacc -= l;
        acc &= if nacc == 0 { 0 } else { (1u64 << nacc) - 1 };
    }
    Ok(out)
}

/// Décode un tenseur `liste-h` et rend les poids en f32, dans l'ordre de `shape`.
pub fn decoder(bloc: &[u8], shape: &[u64]) -> Result<Vec<f32>, ErreurDrvm> {
    let mut r = Lecteur::new(bloc);
    let magie = r.octets(4)?;
    if magie != MAGIE {
        return Err(ErreurDrvm("liste-h : magie absente".into()));
    }
    let version = r.u8()?;
    if version != VERSION {
        return Err(ErreurDrvm(format!("liste-h : version {version} non supportée")));
    }
    let axe = r.u8()?;
    let mode = r.u8()?;
    if axe > 1 || mode > 2 {
        return Err(ErreurDrvm(format!("liste-h : axe {axe} / mode {mode} inconnus")));
    }
    let l_n = r.u32()? as usize;
    let largeur = r.u32()? as usize;
    let h = r.u32()? as usize;
    let mut hubs = Vec::with_capacity(h);
    for _ in 0..h {
        hubs.push(r.u32()? as usize);
    }
    let m = r.u32()? as usize;
    if m != l_n {
        return Err(ErreurDrvm(format!("liste-h : M {m} != L {l_n}")));
    }
    let mut counts = Vec::with_capacity(m);
    for _ in 0..m {
        counts.push(r.u32()? as usize);
    }
    let k = r.u32()? as usize;
    let longueurs = r.octets(k)?.to_vec();
    let _nbits = r.u32()?;
    let nflux = r.u32()? as usize;
    let flux = r.octets(nflux)?.to_vec();
    let nnz = r.u32()? as usize;
    let donnees = r.octets(match mode {
        0 => nnz,
        1 => (nnz + 7) / 8,
        _ => (nnz + 1) / 2,
    })?
    .to_vec();
    let mut echelles = Vec::with_capacity(m);
    for _ in 0..m {
        echelles.push(r.f32()?);
    }

    // La forme logique doit correspondre à (listes, largeur) selon l'axe.
    let attendue = if axe == 0 { (l_n, largeur) } else { (largeur, l_n) };
    if shape.len() != 2 || shape[0] as usize != attendue.0 || shape[1] as usize != attendue.1 {
        return Err(ErreurDrvm(format!(
            "liste-h : forme {:?} incompatible avec axe {axe} (attendu {attendue:?})", shape)));
    }

    let total = l_n * largeur;
    let mut out = vec![0.0f32; total];
    let mut est_hub = vec![false; largeur];
    for &x in &hubs {
        if x >= largeur {
            return Err(ErreurDrvm(format!("liste-h : hub {x} hors alphabet")));
        }
        est_hub[x] = true;
    }
    let reste: Vec<usize> = (0..largeur).filter(|&x| !est_hub[x]).collect();

    let gaps = decoder_huffman(&flux, &longueurs, counts.iter().sum::<usize>())?;
    let mut vals = Vec::with_capacity(nnz);
    match mode {
        0 => {
            for &q in &donnees {
                vals.push((q as i8) as f32);
            }
        }
        1 => {
            for &o in &donnees {
                for bit in (0..8).rev() {
                    if vals.len() >= nnz {
                        break;
                    }
                    vals.push(if (o >> bit) & 1 == 1 { 1.0 } else { -1.0 });
                }
            }
        }
        _ => {
            for &o in &donnees {
                for q in [(o >> 4) & 0x0F, o & 0x0F] {
                    if vals.len() >= nnz {
                        break;
                    }
                    vals.push(q as f32 - 7.0);
                }
            }
        }
    }
    if vals.len() != nnz {
        return Err(ErreurDrvm(format!("liste-h : {} valeurs pour nnz {nnz}", vals.len())));
    }

    // Les listes complètes : hubs ∪ queue, triées, ou toute la rangée si c'est dense.
    let mut pos_gap = 0usize;
    let mut pos_val = 0usize;
    for i in 0..l_n {
        let c = counts[i];
        let mut addrs: Vec<usize> = Vec::with_capacity(h + c);
        if h + c == largeur {
            addrs.extend(0..largeur);
        } else {
            addrs.extend_from_slice(&hubs);
            if c > 0 {
                let mut rang: i64 = -1;
                for &g in &gaps[pos_gap..pos_gap + c] {
                    rang += g as i64;
                    let rg = rang as usize;
                    if rg >= reste.len() {
                        return Err(ErreurDrvm("liste-h : écart hors alphabet de queue".into()));
                    }
                    addrs.push(reste[rg]);
                }
            }
            addrs.sort_unstable();
        }
        pos_gap += c;
        let e = echelles[i];
        for &a in &addrs {
            let v = vals[pos_val] * e;
            pos_val += 1;
            if axe == 0 {
                out[i * largeur + a] = v;
            } else {
                out[a * l_n + i] = v;
            }
        }
    }
    if pos_val != nnz || pos_gap != counts.iter().sum::<usize>() {
        return Err(ErreurDrvm("liste-h : valeurs ou écarts non consommés".into()));
    }
    Ok(out)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn magie_et_version_sont_refusees() {
        assert!(decoder(b"XXXX\x01\x00\x00", &[1, 1]).is_err());
        assert!(decoder(b"LH0\x00\x09\x00\x00", &[1, 1]).is_err());
    }

    #[test]
    fn un_tenseur_vide_est_refuse_proprement() {
        assert!(decoder(b"", &[1, 1]).is_err());
    }
}
