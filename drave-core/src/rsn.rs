//! rsn.rs — le JSON canonique du corps RSN, en pur `std` (deuxième brique de la parité).
//!
//! POURQUOI. Le codec RSN hache le **corps canonique** : `{"atomes":{…},"niveaux":[…],"ordre":"…"}`,
//! clés triées, séparateurs `,` et `:`, UTF-8, sans espace. Le moteur Rust doit produire **les mêmes
//! octets** pour que le SHA-256 (sha256.rs) donne le même hash que le codec Python. Ce module est ce
//! sérialiseur, plus le lecteur du format texte simple qui l'alimente.

/// Le JSON canonique du corps : clés triées, séparateurs fixes, échappement standard.
pub fn canonique(atomes: &[(String, u64)], ordre: &str, niveaux: &[String]) -> String {
    let mut a: Vec<(String, u64)> = atomes.to_vec();
    a.sort(); // l'ordre des octets UTF-8 = l'ordre des points de code (comme `sorted` en Python)
    let mut s = String::from("{\"atomes\":{");
    for (i, (k, v)) in a.iter().enumerate() {
        if i > 0 {
            s.push(',');
        }
        s.push('"');
        s.push_str(&echappe(k));
        s.push_str("\":");
        s.push_str(&v.to_string());
    }
    s.push_str("},\"niveaux\":[");
    for (i, n) in niveaux.iter().enumerate() {
        if i > 0 {
            s.push(',');
        }
        s.push('"');
        s.push_str(&echappe(n));
        s.push('"');
    }
    s.push_str("],\"ordre\":\"");
    s.push_str(&echappe(ordre));
    s.push_str("\"}");
    s
}

/// L'échappement JSON standard (les mêmes séquences que `json.dumps(ensure_ascii=False)`).
pub fn echappe(s: &str) -> String {
    let mut o = String::new();
    for c in s.chars() {
        match c {
            '"' => o.push_str("\\\""),
            '\\' => o.push_str("\\\\"),
            '\u{08}' => o.push_str("\\b"),
            '\u{0c}' => o.push_str("\\f"),
            '\n' => o.push_str("\\n"),
            '\r' => o.push_str("\\r"),
            '\t' => o.push_str("\\t"),
            c if (c as u32) < 0x20 => o.push_str(&format!("\\u{:04x}", c as u32)),
            c => o.push(c),
        }
    }
    o
}

/// Lit le format texte simple : `atomes SYM COMPTE`, `ordre SUITE`, `niveaux ROLE` (répété).
pub fn lire(texte: &str) -> Result<(Vec<(String, u64)>, String, Vec<String>), String> {
    let mut atomes: Vec<(String, u64)> = Vec::new();
    let mut ordre: Option<String> = None;
    let mut niveaux: Vec<String> = Vec::new();
    for l in texte.lines() {
        let l = l.trim_end_matches('\r');
        if l.is_empty() {
            continue;
        }
        let mut it = l.splitn(3, ' ');
        match it.next() {
            Some("atomes") => {
                let k = it.next().ok_or_else(|| format!("atomes : symbole absent ({l})"))?;
                let v = it.next().ok_or_else(|| format!("atomes : compte absent ({l})"))?;
                let n: u64 = v.parse().map_err(|_| format!("compte invalide : {v:?}"))?;
                atomes.push((k.to_string(), n));
            }
            Some("ordre") => ordre = Some(l["ordre ".len()..].to_string()),
            Some("niveaux") => niveaux.push(l["niveaux ".len()..].to_string()),
            _ => return Err(format!("ligne inconnue : {l}")),
        }
    }
    Ok((atomes, ordre.ok_or("ordre absent")?, niveaux))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn corps_simple() {
        let a = vec![("∃".to_string(), 1u64), ("∆".to_string(), 2u64)];
        let ordre = "·∃·∼".to_string();
        let n = vec!["modifier".to_string(), "subject".to_string()];
        assert_eq!(
            canonique(&a, &ordre, &n),
            "{\"atomes\":{\"∃\":1,\"∆\":2},\"niveaux\":[\"modifier\",\"subject\"],\"ordre\":\"·∃·∼\"}"
        );
    }

    #[test]
    fn echappement() {
        let a = vec![("∃".to_string(), 0u64)];
        let ordre = "a\"b\\c\nd".to_string();
        let s = canonique(&a, &ordre, &[]);
        assert!(s.contains("\"ordre\":\"a\\\"b\\\\c\\nd\""), "{s}");
    }
}

// ── le grand entier : le produit de premiers (base 10^9, pur std) ───────────────────────

const PREMIERS: [(&str, u64); 14] = [
    ("∃", 2), ("∆", 3), ("∼", 5), ("↗", 7), ("⊙", 11), ("⧖", 13), ("◇", 17), ("№", 19),
    ("⊕", 23), ("⊗", 29), ("λ", 31), ("⊞", 37), ("≍", 41), ("≡", 43),
];

fn premier(sym: &str) -> Option<u64> {
    PREMIERS.iter().find(|(s, _)| *s == sym).map(|(_, p)| *p)
}

/// Vrai si `sym` est l'un des 14 symboles V14 du corps RSN.
pub fn symbole_connu(sym: &str) -> bool {
    premier(sym).is_some()
}

fn mul(a: &[u32], b: &[u32]) -> Vec<u32> {
    let mut r = vec![0u32; a.len() + b.len() + 1];
    for i in 0..a.len() {
        let mut carry: u64 = 0;
        for j in 0..b.len() {
            let t = (a[i] as u64) * (b[j] as u64) + (r[i + j] as u64) + carry;
            r[i + j] = (t % 1_000_000_000) as u32;
            carry = t / 1_000_000_000;
        }
        let mut k = i + b.len();
        while carry > 0 {
            let t = (r[k] as u64) + carry;
            r[k] = (t % 1_000_000_000) as u32;
            carry = t / 1_000_000_000;
            k += 1;
        }
    }
    while r.len() > 1 && *r.last().unwrap() == 0 {
        r.pop();
    }
    r
}

fn format_decimal(r: &[u32]) -> String {
    let mut s = String::new();
    for (i, limb) in r.iter().enumerate().rev() {
        if i == r.len() - 1 {
            s.push_str(&limb.to_string());
        } else {
            s.push_str(&format!("{:09}", limb));
        }
    }
    s
}

/// Le produit de premiers du sac : `∏ p_symbole^{compte}`. Rend `None` si un symbole est inconnu.
pub fn produit(atomes: &[(String, u64)]) -> Option<String> {
    let mut res: Vec<u32> = vec![1];
    for (sym, n) in atomes {
        let p = premier(sym)?;
        // p^n par exponentiation binaire
        let mut f: Vec<u32> = vec![1];
        let mut base: Vec<u32> = vec![p as u32];
        let mut e = *n;
        while e > 0 {
            if e & 1 == 1 {
                f = mul(&f, &base);
            }
            base = mul(&base, &base);
            e >>= 1;
        }
        res = mul(&res, &f);
    }
    Some(format_decimal(&res))
}

#[cfg(test)]
mod tests_produit {
    use super::*;

    #[test]
    fn petits_produits() {
        assert_eq!(produit(&[("∃".to_string(), 1), ("∆".to_string(), 1)]).unwrap(), "6");
        assert_eq!(produit(&[("∼".to_string(), 2)]).unwrap(), "25");
        assert_eq!(produit(&[]).unwrap(), "1");
    }

    #[test]
    fn symbole_inconnu() {
        assert!(produit(&[("Ω".to_string(), 1)]).is_none());
    }
}

// ── la validation du corps : les refus nommés (le pendant de `verifier` côté Python) ─────

/// Valide un corps et, si les attendus sont fournis, son hash et son produit.
/// Rend la liste triée des codes de refus ; vide = valide.
pub fn valider(
    atomes: &[(String, u64)],
    ordre: &str,
    niveaux: &[String],
    attendu_hash: Option<&str>,
    attendu_produit: Option<&str>,
) -> Vec<String> {
    let mut e: Vec<String> = Vec::new();
    for (s, _) in atomes {
        if premier(s).is_none() {
            e.push("RSN_ATOME".to_string());
        }
    }
    let symboles: Vec<char> = PREMIERS.iter().map(|(s, _)| s.chars().next().unwrap()).collect();
    let mauvais = ordre.chars().any(|c| c != '·' && !symboles.contains(&c));
    if mauvais {
        e.push("RSN_ORDRE".to_string());
    }
    if niveaux.len() != ordre.chars().count() {
        e.push("RSN_NIVEAUX".to_string());
    }
    if e.is_empty() {
        let c = canonique(atomes, ordre, niveaux);
        let h = crate::sha256::hex_digest(c.as_bytes());
        if let Some(a) = attendu_hash {
            if a != h {
                e.push("RSN_HASH".to_string());
            }
        }
        if let Some(p) = attendu_produit {
            match produit(atomes) {
                Some(v) if v == p => {}
                _ => e.push("RSN_PRODUIT".to_string()),
            }
        }
    }
    e.sort();
    e.dedup();
    e
}

#[cfg(test)]
mod tests_refus {
    use super::*;

    fn corps() -> (Vec<(String, u64)>, String, Vec<String>) {
        (vec![("∃".to_string(), 1), ("∆".to_string(), 1)], "·∃·∆".to_string(),
         vec!["a".to_string(), "b".to_string(), "c".to_string(), "d".to_string()])
    }

    #[test]
    fn valide() {
        let (a, o, n) = corps();
        assert!(valider(&a, &o, &n, None, None).is_empty());
    }

    #[test]
    fn atome_ordre_niveaux() {
        let (a, o, n) = corps();
        assert_eq!(valider(&[("Ω".to_string(), 1)], &o, &n, None, None), vec!["RSN_ATOME"]);
        assert_eq!(valider(&a, "·∃·Z", &n, None, None), vec!["RSN_ORDRE"]);
        assert_eq!(valider(&a, &o, &n[..3], None, None), vec!["RSN_NIVEAUX"]);
    }

    #[test]
    fn hash_et_produit() {
        let (a, o, n) = corps();
        let faux = "0".repeat(64);
        assert_eq!(valider(&a, &o, &n, Some(&faux), None), vec!["RSN_HASH"]);
        assert_eq!(valider(&a, &o, &n, None, Some("1")), vec!["RSN_PRODUIT"]);
        let c = canonique(&a, &o, &n);
        let h = crate::sha256::hex_digest(c.as_bytes());
        let p = produit(&a).unwrap();
        assert!(valider(&a, &o, &n, Some(&h), Some(&p)).is_empty());
    }
}

// ── le parseur JSON minimal (pur std) et la validation du document ─────────────────────

#[derive(Debug, Clone)]
pub enum Json {
    Null,
    Bool(bool),
    Num(f64),
    Str(String),
    Arr(Vec<Json>),
    Obj(Vec<(String, Json)>),
}

pub struct Parseur<'a> {
    b: &'a [u8],
    i: usize,
}

impl<'a> Parseur<'a> {
    pub fn new(s: &'a str) -> Self {
        Self { b: s.as_bytes(), i: 0 }
    }
    fn espaces(&mut self) {
        while self.i < self.b.len() && matches!(self.b[self.i], b' ' | b'\n' | b'\r' | b'\t') {
            self.i += 1;
        }
    }
    fn valeur(&mut self) -> Result<Json, String> {
        self.espaces();
        if self.i >= self.b.len() {
            return Err("fin inattendue".into());
        }
        match self.b[self.i] {
            b'{' => self.objet(),
            b'[' => self.tableau(),
            b'"' => Ok(Json::Str(self.chaine()?)),
            b't' | b'f' | b'n' => self.litteral(),
            _ => self.nombre(),
        }
    }
    fn objet(&mut self) -> Result<Json, String> {
        self.i += 1; // {
        let mut o = Vec::new();
        self.espaces();
        if self.b.get(self.i) == Some(&b'}') {
            self.i += 1;
            return Ok(Json::Obj(o));
        }
        loop {
            self.espaces();
            let k = self.chaine()?;
            self.espaces();
            if self.b.get(self.i) != Some(&b':') {
                return Err(format!("':' attendu après {k:?}"));
            }
            self.i += 1;
            let v = self.valeur()?;
            o.push((k, v));
            self.espaces();
            match self.b.get(self.i) {
                Some(b',') => {
                    self.i += 1;
                }
                Some(b'}') => {
                    self.i += 1;
                    return Ok(Json::Obj(o));
                }
                _ => return Err("',' ou '}' attendu".into()),
            }
        }
    }
    fn tableau(&mut self) -> Result<Json, String> {
        self.i += 1; // [
        let mut a = Vec::new();
        self.espaces();
        if self.b.get(self.i) == Some(&b']') {
            self.i += 1;
            return Ok(Json::Arr(a));
        }
        loop {
            a.push(self.valeur()?);
            self.espaces();
            match self.b.get(self.i) {
                Some(b',') => {
                    self.i += 1;
                }
                Some(b']') => {
                    self.i += 1;
                    return Ok(Json::Arr(a));
                }
                _ => return Err("',' ou ']' attendu".into()),
            }
        }
    }
    fn chaine(&mut self) -> Result<String, String> {
        self.espaces();
        if self.b.get(self.i) != Some(&b'"') {
            return Err("chaîne attendue".into());
        }
        self.i += 1;
        let mut s = String::new();
        while self.i < self.b.len() {
            let c = self.b[self.i];
            match c {
                b'"' => {
                    self.i += 1;
                    return Ok(s);
                }
                b'\\' => {
                    self.i += 1;
                    let e = *self.b.get(self.i).ok_or("échappement tronqué")?;
                    self.i += 1;
                    match e {
                        b'"' => s.push('"'),
                        b'\\' => s.push('\\'),
                        b'/' => s.push('/'),
                        b'b' => s.push('\u{08}'),
                        b'f' => s.push('\u{0c}'),
                        b'n' => s.push('\n'),
                        b'r' => s.push('\r'),
                        b't' => s.push('\t'),
                        b'u' => {
                            let h = std::str::from_utf8(self.b.get(self.i..self.i + 4).ok_or("\\u tronqué")?)
                                .map_err(|_| "\\u invalide")?;
                            let cp = u32::from_str_radix(h, 16).map_err(|_| "\\u invalide")?;
                            self.i += 4;
                            s.push(char::from_u32(cp).ok_or("\\u hors BMP")?);
                        }
                        _ => return Err("échappement inconnu".into()),
                    }
                }
                _ => {
                    let b0 = self.b[self.i];
                    let len = if b0 < 0x80 {
                        1
                    } else if b0 & 0xE0 == 0xC0 {
                        2
                    } else if b0 & 0xF0 == 0xE0 {
                        3
                    } else {
                        4
                    };
                    if self.i + len > self.b.len() {
                        return Err("UTF-8 invalide".into());
                    }
                    let ch = std::str::from_utf8(&self.b[self.i..self.i + len])
                        .map_err(|_| "UTF-8 invalide")?
                        .chars()
                        .next()
                        .ok_or("fin")?;
                    s.push(ch);
                    self.i += len;
                }
            }
        }
        Err("chaîne non fermée".into())
    }
    fn litteral(&mut self) -> Result<Json, String> {
        for (mot, v) in [("true", Json::Bool(true)), ("false", Json::Bool(false)), ("null", Json::Null)] {
            if self.b[self.i..].starts_with(mot.as_bytes()) {
                self.i += mot.len();
                return Ok(v);
            }
        }
        Err("littéral inconnu".into())
    }
    fn nombre(&mut self) -> Result<Json, String> {
        let debut = self.i;
        while self.i < self.b.len() && matches!(self.b[self.i], b'-' | b'+' | b'.' | b'e' | b'E' | b'0'..=b'9') {
            self.i += 1;
        }
        let t = std::str::from_utf8(&self.b[debut..self.i]).map_err(|_| "nombre invalide")?;
        t.parse::<f64>().map(Json::Num).map_err(|_| format!("nombre invalide : {t:?}"))
    }
}

pub fn parse_json(s: &str) -> Result<Json, String> {
    let mut p = Parseur::new(s);
    let v = p.valeur()?;
    p.espaces();
    if p.i != p.b.len() {
        return Err("trailing".into());
    }
    Ok(v)
}

fn champ<'j>(o: &'j [(String, Json)], nom: &str) -> Option<&'j Json> {
    o.iter().find(|(k, _)| k == nom).map(|(_, v)| v)
}

/// Valide un **document** RSN (les six clés) et rend (corps, annotation) ou les codes de refus.
pub fn valider_document(texte: &str) -> Result<(Vec<(String, u64)>, String, Vec<String>), Vec<String>> {
    let doc = match parse_json(texte) {
        Ok(Json::Obj(o)) => o,
        _ => return Err(vec!["RSN_FORMAT".into()]),
    };
    let mut e: Vec<String> = Vec::new();
    let cles: Vec<&str> = doc.iter().map(|(k, _)| k.as_str()).collect();
    let attendues = ["format", "version", "corps", "annotation", "identites", "sha256"];
    if cles.iter().any(|k| !attendues.contains(k)) || attendues.iter().any(|k| !cles.contains(k)) {
        e.push("RSN_CLE".into());
    }
    match champ(&doc, "format") {
        Some(Json::Str(s)) if s == "RSN" => {}
        _ => e.push("RSN_FORMAT".into()),
    }
    match champ(&doc, "version") {
        Some(Json::Num(v)) if *v == 0.0 => {}
        _ => e.push("RSN_VERSION".into()),
    }
    let corps = match champ(&doc, "corps") {
        Some(Json::Obj(o)) => o,
        _ => {
            e.push("RSN_CLE".into());
            return Err(e);
        }
    };
    let cles_corps: Vec<&str> = corps.iter().map(|(k, _)| k.as_str()).collect();
    if cles_corps.iter().any(|k| !["atomes", "ordre", "niveaux"].contains(k)) {
        e.push("RSN_CLE".into());
    }
    if cles_corps.iter().any(|k| ["annotation", "degres", "langue", "confiance", "statut_l3"].contains(k)) {
        e.push("RSN_FUITE".into());
    }
    let mut atomes: Vec<(String, u64)> = Vec::new();
    if let Some(Json::Obj(a)) = champ(corps, "atomes") {
        for (k, v) in a {
            match v {
                Json::Num(x) if x.fract() != 0.0 => e.push("RSN_FLOTTANT".into()),
                Json::Num(x) if *x < 0.0 => e.push("RSN_COMPTE".into()),
                Json::Num(x) => atomes.push((k.clone(), *x as u64)),
                _ => e.push("RSN_COMPTE".into()),
            }
        }
    } else {
        e.push("RSN_COMPTE".into());
    }
    let ordre = match champ(corps, "ordre") {
        Some(Json::Str(s)) => s.clone(),
        _ => {
            e.push("RSN_ORDRE".into());
            String::new()
        }
    };
    let niveaux: Vec<String> = match champ(corps, "niveaux") {
        Some(Json::Arr(a)) => a
            .iter()
            .map(|v| match v {
                Json::Str(s) => s.clone(),
                _ => String::new(),
            })
            .collect(),
        _ => {
            e.push("RSN_NIVEAUX".into());
            Vec::new()
        }
    };
    if e.is_empty() {
        e.extend(valider(&atomes, &ordre, &niveaux, None, None));
    }
    // le document porte ses identités : le hash (sha256 et identites.hash) et le produit.
    if e.is_empty() {
        let c = canonique(&atomes, &ordre, &niveaux);
        let h = crate::sha256::hex_digest(c.as_bytes());
        let sha_doc = match champ(&doc, "sha256") { Some(Json::Str(s)) => Some(s.clone()), _ => None };
        if sha_doc.as_deref() != Some(h.as_str()) { e.push("RSN_HASH".into()); }
        if let Some(Json::Obj(id)) = champ(&doc, "identites") {
            if let Some(Json::Str(hh)) = champ(id, "hash") { if hh != &h { e.push("RSN_HASH".into()); } }
            else { e.push("RSN_HASH".into()); }
            match (champ(id, "produit"), produit(&atomes)) {
                (Some(Json::Str(pp)), Some(rp)) if pp == &rp => {}
                _ => e.push("RSN_PRODUIT".into()),
            }
        } else {
            e.push("RSN_PRODUIT".into());
        }
    }
    if e.is_empty() {
        Ok((atomes, ordre, niveaux))
    } else {
        e.sort();
        e.dedup();
        Err(e)
    }
}

// ── Vérification fidèle de `tools/rsn_codec.py:verifier` (bloc `preuve`) ────────────

fn canonique_json(v: &Json) -> String {
    match v {
        Json::Null => "null".into(),
        Json::Bool(b) => if *b { "true".into() } else { "false".into() },
        Json::Num(x) => {
            if x.is_finite() && x.fract() == 0.0 && x.abs() < 1e16 {
                format!("{}", *x as i64)
            } else {
                format!("{}", x)
            }
        }
        Json::Str(s) => format!("\"{}\"", echappe(s)),
        Json::Arr(a) => {
            let xs: Vec<String> = a.iter().map(canonique_json).collect();
            format!("[{}]", xs.join(","))
        }
        Json::Obj(o) => {
            let mut v = o.clone();
            v.sort_by(|a, b| a.0.cmp(&b.0));
            let xs: Vec<String> = v
                .iter()
                .map(|(k, val)| format!("\"{}\":{}", echappe(k), canonique_json(val)))
                .collect();
            format!("{{{}}}", xs.join(","))
        }
    }
}

fn est_symbole_rsn(s: &str) -> bool {
    PREMIERS.iter().any(|(sym, _)| *sym == s)
}

/// Les refus du codec, dans l'ordre et avec les codes de `rsn_codec.verifier(doc)`.
/// Une liste vide = le document est valide.
pub fn verifier_json(doc: &Json) -> Vec<String> {
    let obj = match doc {
        Json::Obj(o) => o,
        _ => return vec!["RSN_FORMAT".into()],
    };
    let mut e: Vec<String> = Vec::new();
    match champ(obj, "format") {
        Some(Json::Str(s)) if s == "RSN" => {}
        _ => e.push("RSN_FORMAT".into()),
    }
    match champ(obj, "version") {
        Some(Json::Num(v)) if *v == 0.0 => {}
        _ => e.push("RSN_VERSION".into()),
    }
    let cles: Vec<&str> = obj.iter().map(|(k, _)| k.as_str()).collect();
    let attendues = ["format", "version", "corps", "annotation", "identites", "sha256"];
    if cles.iter().any(|k| !attendues.contains(k)) {
        e.push("RSN_CLE".into());
    }
    if attendues.iter().any(|k| !cles.contains(k)) {
        e.push("RSN_CLE".into());
    }
    let corps = match champ(obj, "corps") {
        Some(Json::Obj(o)) => o,
        _ => {
            e.push("RSN_CLE".into());
            return e;
        }
    };
    if corps.iter().any(|(k, _)| {
        ["annotation", "degres", "langue", "confiance", "statut_l3"].contains(&k.as_str())
    }) {
        e.push("RSN_FUITE".into());
    }
    if corps
        .iter()
        .any(|(k, _)| !["atomes", "ordre", "niveaux"].contains(&k.as_str()))
    {
        e.push("RSN_CLE".into());
    }
    let vide: Vec<(String, Json)> = Vec::new();
    let atomes_obj: &[(String, Json)] = match champ(corps, "atomes") {
        None => &vide,
        Some(Json::Obj(o)) => o,
        Some(_) => {
            e.push("RSN_COMPTE".into());
            &vide
        }
    };
    let mut atomes: Vec<(String, u64)> = Vec::new();
    for (s, n) in atomes_obj {
        if !est_symbole_rsn(s) {
            e.push("RSN_ATOME".into());
        }
        match n {
            Json::Num(x) if !x.is_finite() => e.push("RSN_COMPTE".into()),
            Json::Num(x) if x.fract() != 0.0 => e.push("RSN_FLOTTANT".into()),
            Json::Num(x) if *x < 0.0 => e.push("RSN_COMPTE".into()),
            Json::Num(x) => atomes.push((s.clone(), *x as u64)),
            _ => e.push("RSN_COMPTE".into()),
        }
    }
    let ordre = match champ(corps, "ordre") {
        Some(Json::Str(s)) => Some(s.as_str()),
        _ => None,
    };
    let ordre_valide = match ordre {
        Some(s) => s
            .chars()
            .all(|c| c == '·' || est_symbole_rsn(&c.to_string())),
        None => false,
    };
    if !ordre_valide {
        e.push("RSN_ORDRE".into());
    }
    let niveaux: Option<Vec<&str>> = match champ(corps, "niveaux") {
        Some(Json::Arr(a)) => {
            let mut v = Vec::new();
            let mut ok = true;
            for x in a {
                if let Json::Str(s) = x {
                    v.push(s.as_str());
                } else {
                    ok = false;
                    break;
                }
            }
            if ok {
                Some(v)
            } else {
                None
            }
        }
        _ => None,
    };
    match (niveaux, ordre) {
        (None, _) => e.push("RSN_NIVEAUX".into()),
        (Some(v), Some(o)) if v.len() != o.chars().count() => e.push("RSN_NIVEAUX".into()),
        _ => {}
    }
    if e.is_empty() {
        let h = crate::sha256::hex_digest(canonique_json(&Json::Obj(corps.clone())).as_bytes());
        let id_ = match champ(obj, "identites") {
            Some(Json::Obj(o)) => Some(o.as_slice()),
            _ => None,
        };
        let id_hash = id_.and_then(|o| match champ(o, "hash") {
            Some(Json::Str(s)) => Some(s.as_str()),
            _ => None,
        });
        let sha_doc = match champ(obj, "sha256") {
            Some(Json::Str(s)) => Some(s.as_str()),
            _ => None,
        };
        if id_hash != Some(h.as_str()) || sha_doc != Some(h.as_str()) {
            e.push("RSN_HASH".into());
        }
        let id_prod = id_.and_then(|o| match champ(o, "produit") {
            Some(Json::Str(s)) => Some(s.as_str()),
            _ => None,
        });
        match (id_prod, produit(&atomes)) {
            (Some(p), Some(rp)) if p == rp => {}
            _ => e.push("RSN_PRODUIT".into()),
        }
    }
    e.sort();
    e.dedup();
    e
}

#[cfg(test)]
mod tests_document {
    use super::*;

    fn doc() -> String {
        let corps = canonique(&[("∃".to_string(), 1), ("∆".to_string(), 1)],
                              "·∃·∆", &["a".to_string(), "b".to_string(), "c".to_string(), "d".to_string()]);
        let h = crate::sha256::hex_digest(corps.as_bytes());
        format!("{{\"format\":\"RSN\",\"version\":0,\"corps\":{corps},\"annotation\":{{}},\"identites\":{{\"produit\":\"6\",\"hash\":\"{h}\"}},\"sha256\":\"{h}\"}}")
    }

    #[test]
    fn valide() {
        assert!(valider_document(&doc()).is_ok());
    }

    #[test]
    fn document_refuse() {
        let d = doc();
        let h_faux = "0".repeat(64);
        let cas = [
            (d.replace("\"RSN\"", "\"GGUF\""), "RSN_FORMAT"),
            (d.replace("\"version\":0", "\"version\":1"), "RSN_VERSION"),
            (format!("{},\"extra\":1}}", &d[..d.len() - 1]), "RSN_CLE"),
            (d.replace("\"niveaux\"", "\"langue\":\"fra\",\"niveaux\""), "RSN_FUITE"),
            (d.replace(&rsn_hash(&d), &h_faux), "RSN_HASH"),
        ];
        for (texte, code) in cas {
            let e = valider_document(&texte).unwrap_err();
            assert!(e.contains(&code.to_string()), "{code} attendu, obtenu {e:?}");
        }
    }

    /// Le hash porté par le document de test (pour le corrompre sans le recalculer).
    fn rsn_hash(doc: &str) -> String {
        let h = doc.split("\"sha256\":\"").nth(1).unwrap();
        h[..64].to_string()
    }
}
