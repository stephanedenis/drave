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
