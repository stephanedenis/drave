//! cic.rs — le noyau CIC-lite portable du corpus d'or, porté en Rust (bloc `preuve`).
//!
//! POURQUOI. Le bloc `preuve` (N6.6f) juge un contrat `{preuve_hex, type_hex, empreinte}`
//! avec le noyau CIC-lite de `tools/verificateur_cic.py` : format de de Bruijn canonique
//! (`TAGS`, varint, longueurs), contrôle de portée, typage bidirectionnel, conversion et
//! réduction. Ce module est le port fidèle du noyau Python, sans dépendance ; il
//! remplace l'ancien refus nommé du noyau non porté par l'exécution réelle.
//!
//! Le corpus d'or (3 définitions, 21 constantes, 42 entrées) est embarqué à la compilation
//! (`include_str!`) et son sha256 est vérifié ; le noyau ne lit rien au runtime.
//!
//! Le port suit exactement la sémantique de `tools/verificateur_cic.py` :
//! - `decode_exact` refuse tout octet non consommé, varint non canonique, étiquette inconnue ;
//! - `indices_hors_portee` / `est_clos` contrôlent la portée de de Bruijn ;
//! - `Kernel` : `eval`, `nf`, `conv`, `infer`, `check`, `verify`, `type_bien_forme` ;
//! - `juger_hex` applique l'ordre des contrôles de `tools/bloc_preuve.py:juger`.

use std::collections::BTreeMap;
use std::fmt;
use std::rc::Rc;

pub type TermRef = Rc<Term>;

/// Termes du fragment portable (étiquettes `TAGS` de `verificateur_cic.py`, 0x00..0x26).
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Term {
    Var(u64),
    Sort(u64),
    Pi(TermRef, TermRef),
    Lam(TermRef, TermRef),
    App(TermRef, TermRef),
    Nat,
    Zero,
    Suc(TermRef),
    NatRec(TermRef, TermRef, TermRef, TermRef),
    Id(TermRef, TermRef, TermRef),
    Refl(TermRef),
    J(TermRef, TermRef, TermRef, TermRef, TermRef, TermRef),
    Sigma(TermRef, TermRef),
    Pair(TermRef, TermRef),
    Fst(TermRef),
    Snd(TermRef),
    Def(String),
    Const(String),
    Unit,
    Tt,
    Empty,
    Abort(TermRef, TermRef),
    NatInd(TermRef, TermRef, TermRef, TermRef),
    Bool,
    True,
    False,
    BoolRec(TermRef, TermRef, TermRef, TermRef),
    BoolInd(TermRef, TermRef, TermRef, TermRef),
    List(TermRef),
    Nil,
    Cons(TermRef, TermRef),
    ListRec(TermRef, TermRef, TermRef, TermRef, TermRef),
    Expr,
    EVar(TermRef),
    EZero,
    EOne,
    EAdd(TermRef, TermRef),
    EMul(TermRef, TermRef),
    ERec(TermRef, TermRef, TermRef, TermRef, TermRef, TermRef, TermRef),
}

#[derive(Debug, Clone)]
pub struct DecodeError(pub String);

impl fmt::Display for DecodeError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{}", self.0)
    }
}

fn rc(t: Term) -> TermRef {
    Rc::new(t)
}
fn var(i: u64) -> TermRef {
    rc(Term::Var(i))
}
fn sort(n: u64) -> TermRef {
    rc(Term::Sort(n))
}
fn pi(a: TermRef, b: TermRef) -> TermRef {
    rc(Term::Pi(a, b))
}
fn lam(a: TermRef, b: TermRef) -> TermRef {
    rc(Term::Lam(a, b))
}
fn app(f: TermRef, a: TermRef) -> TermRef {
    rc(Term::App(f, a))
}
fn nat() -> TermRef {
    rc(Term::Nat)
}
fn zero() -> TermRef {
    rc(Term::Zero)
}
fn suc(a: TermRef) -> TermRef {
    rc(Term::Suc(a))
}
fn natrec(a: TermRef, z: TermRef, s: TermRef, n: TermRef) -> TermRef {
    rc(Term::NatRec(a, z, s, n))
}
fn id(a: TermRef, x: TermRef, y: TermRef) -> TermRef {
    rc(Term::Id(a, x, y))
}
fn refl(a: TermRef) -> TermRef {
    rc(Term::Refl(a))
}
fn j(a: TermRef, aa: TermRef, p: TermRef, base: TermRef, b: TermRef, pr: TermRef) -> TermRef {
    rc(Term::J(a, aa, p, base, b, pr))
}
fn sigma(a: TermRef, b: TermRef) -> TermRef {
    rc(Term::Sigma(a, b))
}
fn pair(a: TermRef, b: TermRef) -> TermRef {
    rc(Term::Pair(a, b))
}
fn fst(a: TermRef) -> TermRef {
    rc(Term::Fst(a))
}
fn snd(a: TermRef) -> TermRef {
    rc(Term::Snd(a))
}
fn unit() -> TermRef {
    rc(Term::Unit)
}
fn tt() -> TermRef {
    rc(Term::Tt)
}
fn empty() -> TermRef {
    rc(Term::Empty)
}
fn abort(a: TermRef, p: TermRef) -> TermRef {
    rc(Term::Abort(a, p))
}
fn natind(p: TermRef, base: TermRef, step: TermRef, n: TermRef) -> TermRef {
    rc(Term::NatInd(p, base, step, n))
}
fn bool() -> TermRef {
    rc(Term::Bool)
}
fn true_() -> TermRef {
    rc(Term::True)
}
fn false_() -> TermRef {
    rc(Term::False)
}
fn boolrec(a: TermRef, t: TermRef, f: TermRef, b: TermRef) -> TermRef {
    rc(Term::BoolRec(a, t, f, b))
}
fn boolind(p: TermRef, t: TermRef, f: TermRef, b: TermRef) -> TermRef {
    rc(Term::BoolInd(p, t, f, b))
}
fn list(a: TermRef) -> TermRef {
    rc(Term::List(a))
}
fn nil() -> TermRef {
    rc(Term::Nil)
}
fn cons(a: TermRef, b: TermRef) -> TermRef {
    rc(Term::Cons(a, b))
}
fn listrec(a: TermRef, p: TermRef, z: TermRef, s: TermRef, l: TermRef) -> TermRef {
    rc(Term::ListRec(a, p, z, s, l))
}
fn expr() -> TermRef {
    rc(Term::Expr)
}
fn evar(a: TermRef) -> TermRef {
    rc(Term::EVar(a))
}
fn ezero() -> TermRef {
    rc(Term::EZero)
}
fn eone() -> TermRef {
    rc(Term::EOne)
}
fn eadd(a: TermRef, b: TermRef) -> TermRef {
    rc(Term::EAdd(a, b))
}
fn emul(a: TermRef, b: TermRef) -> TermRef {
    rc(Term::EMul(a, b))
}
fn erec(
    p: TermRef,
    v: TermRef,
    z: TermRef,
    o: TermRef,
    a: TermRef,
    m: TermRef,
    e: TermRef,
) -> TermRef {
    rc(Term::ERec(p, v, z, o, a, m, e))
}

// ── Format portable : hexadécimal, varint, sérialisation canonique ───────────────────

/// Décode l'hexadécimal comme `bytes.fromhex` (espaces ASCII ignorés, longueur paire).
pub fn decode_hex(hexa: &str) -> Result<Vec<u8>, String> {
    let mut nibbles: Vec<u8> = Vec::with_capacity(hexa.len());
    for c in hexa.chars() {
        if matches!(c, ' ' | '\t' | '\n' | '\r' | '\u{0b}' | '\u{0c}') {
            continue;
        }
        let d = match c {
            '0'..='9' => c as u8 - b'0',
            'a'..='f' => c as u8 - b'a' + 10,
            'A'..='F' => c as u8 - b'A' + 10,
            _ => return Err(format!("hexadécimal invalide : caractère {c:?}")),
        };
        nibbles.push(d);
    }
    if nibbles.len() % 2 != 0 {
        return Err("hexadécimal invalide : longueur impaire".into());
    }
    let mut out = Vec::with_capacity(nibbles.len() / 2);
    for p in nibbles.chunks(2) {
        out.push((p[0] << 4) | p[1]);
    }
    Ok(out)
}

fn write_varint(mut n: u64, out: &mut Vec<u8>) {
    loop {
        let b = (n & 0x7f) as u8;
        n >>= 7;
        if n != 0 {
            out.push(b | 0x80);
        } else {
            out.push(b);
            return;
        }
    }
}

fn read_varint(buf: &[u8], i: &mut usize) -> Result<u64, DecodeError> {
    let mut val: u128 = 0;
    let mut shift: u32 = 0;
    let start = *i;
    loop {
        if *i >= buf.len() {
            return Err(DecodeError("varint tronqué".into()));
        }
        let b = buf[*i];
        *i += 1;
        val |= ((b & 0x7f) as u128) << shift;
        if (b & 0x80) == 0 {
            // Refus d'un encodage non canonique (zéro de tête inutile).
            if *i - start > 1 && b == 0 {
                return Err(DecodeError("varint non canonique".into()));
            }
            return Ok(if val > u64::MAX as u128 { u64::MAX } else { val as u64 });
        }
        shift += 7;
        if shift > 63 {
            return Err(DecodeError("varint trop long".into()));
        }
    }
}

fn deserialize(buf: &[u8], i: &mut usize) -> Result<TermRef, DecodeError> {
    if *i >= buf.len() {
        return Err(DecodeError("flux vide ou tronqué".into()));
    }
    let code = buf[*i];
    *i += 1;
    let one = |i: &mut usize| -> Result<TermRef, DecodeError> { deserialize(buf, i) };
    match code {
        0x00 => {
            let v = read_varint(buf, i)?;
            Ok(var(v))
        }
        0x01 => {
            let v = read_varint(buf, i)?;
            Ok(sort(v))
        }
        0x02 => {
            let a = one(i)?;
            let b = one(i)?;
            Ok(pi(a, b))
        }
        0x03 => {
            let a = one(i)?;
            let b = one(i)?;
            Ok(lam(a, b))
        }
        0x04 => {
            let a = one(i)?;
            let b = one(i)?;
            Ok(app(a, b))
        }
        0x05 => Ok(nat()),
        0x06 => Ok(zero()),
        0x07 => {
            let a = one(i)?;
            Ok(suc(a))
        }
        0x08 => {
            let a = one(i)?;
            let b = one(i)?;
            let c = one(i)?;
            let d = one(i)?;
            Ok(natrec(a, b, c, d))
        }
        0x09 => {
            let a = one(i)?;
            let b = one(i)?;
            let c = one(i)?;
            Ok(id(a, b, c))
        }
        0x0a => {
            let a = one(i)?;
            Ok(refl(a))
        }
        0x0b => {
            let a = one(i)?;
            let b = one(i)?;
            let c = one(i)?;
            let d = one(i)?;
            let e = one(i)?;
            let f = one(i)?;
            Ok(j(a, b, c, d, e, f))
        }
        0x0c => {
            let a = one(i)?;
            let b = one(i)?;
            Ok(sigma(a, b))
        }
        0x0d => {
            let a = one(i)?;
            let b = one(i)?;
            Ok(pair(a, b))
        }
        0x0e => {
            let a = one(i)?;
            Ok(fst(a))
        }
        0x0f => {
            let a = one(i)?;
            Ok(snd(a))
        }
        0x10 | 0x11 => {
            let ln = read_varint(buf, i)?;
            let restant = (buf.len() - *i) as u64;
            if ln > restant {
                return Err(DecodeError(if code == 0x10 {
                    "nom def tronqué".into()
                } else {
                    "nom const tronqué".into()
                }));
            }
            let ln = ln as usize;
            let nom = std::str::from_utf8(&buf[*i..*i + ln])
                .map_err(|_| DecodeError("nom non UTF-8".into()))?
                .to_string();
            *i += ln;
            if code == 0x10 {
                Ok(rc(Term::Def(nom)))
            } else {
                Ok(rc(Term::Const(nom)))
            }
        }
        0x12 => Ok(unit()),
        0x13 => Ok(tt()),
        0x14 => Ok(empty()),
        0x15 => {
            let a = one(i)?;
            let b = one(i)?;
            Ok(abort(a, b))
        }
        0x16 => {
            let a = one(i)?;
            let b = one(i)?;
            let c = one(i)?;
            let d = one(i)?;
            Ok(natind(a, b, c, d))
        }
        0x17 => Ok(bool()),
        0x18 => Ok(true_()),
        0x19 => Ok(false_()),
        0x1a => {
            let a = one(i)?;
            let b = one(i)?;
            let c = one(i)?;
            let d = one(i)?;
            Ok(boolrec(a, b, c, d))
        }
        0x1b => {
            let a = one(i)?;
            Ok(list(a))
        }
        0x1c => Ok(nil()),
        0x1d => {
            let a = one(i)?;
            let b = one(i)?;
            Ok(cons(a, b))
        }
        0x1e => {
            let a = one(i)?;
            let b = one(i)?;
            let c = one(i)?;
            let d = one(i)?;
            let e = one(i)?;
            Ok(listrec(a, b, c, d, e))
        }
        0x1f => Ok(expr()),
        0x20 => {
            let a = one(i)?;
            Ok(evar(a))
        }
        0x21 => Ok(ezero()),
        0x22 => Ok(eone()),
        0x23 => {
            let a = one(i)?;
            let b = one(i)?;
            Ok(eadd(a, b))
        }
        0x24 => {
            let a = one(i)?;
            let b = one(i)?;
            Ok(emul(a, b))
        }
        0x25 => {
            let a = one(i)?;
            let b = one(i)?;
            let c = one(i)?;
            let d = one(i)?;
            let e = one(i)?;
            let f = one(i)?;
            let g = one(i)?;
            Ok(erec(a, b, c, d, e, f, g))
        }
        0x26 => {
            let a = one(i)?;
            let b = one(i)?;
            let c = one(i)?;
            let d = one(i)?;
            Ok(boolind(a, b, c, d))
        }
        _ => Err(DecodeError(format!("octet d'étiquette inconnu : 0x{code:02x}"))),
    }
}

/// Décode un terme et exige que TOUS les octets soient consommés.
pub fn decode_exact_octets(buf: &[u8]) -> Result<TermRef, DecodeError> {
    let mut i = 0usize;
    let t = deserialize(buf, &mut i)?;
    if i != buf.len() {
        return Err(DecodeError(format!(
            "{} octet(s) après la fin du terme",
            buf.len() - i
        )));
    }
    Ok(t)
}

/// Décode un terme depuis son hexadécimal, tous les octets consommés.
pub fn decode_exact(hexa: &str) -> Result<TermRef, DecodeError> {
    let buf = decode_hex(hexa).map_err(DecodeError)?;
    decode_exact_octets(&buf)
}

fn serialize_into(t: &TermRef, out: &mut Vec<u8>) {
    match t.as_ref() {
        Term::Var(v) => {
            out.push(0x00);
            write_varint(*v, out);
        }
        Term::Sort(v) => {
            out.push(0x01);
            write_varint(*v, out);
        }
        Term::Pi(a, b) => {
            out.push(0x02);
            serialize_into(a, out);
            serialize_into(b, out);
        }
        Term::Lam(a, b) => {
            out.push(0x03);
            serialize_into(a, out);
            serialize_into(b, out);
        }
        Term::App(a, b) => {
            out.push(0x04);
            serialize_into(a, out);
            serialize_into(b, out);
        }
        Term::Nat => out.push(0x05),
        Term::Zero => out.push(0x06),
        Term::Suc(a) => {
            out.push(0x07);
            serialize_into(a, out);
        }
        Term::NatRec(a, b, c, d) => {
            out.push(0x08);
            serialize_into(a, out);
            serialize_into(b, out);
            serialize_into(c, out);
            serialize_into(d, out);
        }
        Term::Id(a, b, c) => {
            out.push(0x09);
            serialize_into(a, out);
            serialize_into(b, out);
            serialize_into(c, out);
        }
        Term::Refl(a) => {
            out.push(0x0a);
            serialize_into(a, out);
        }
        Term::J(a, b, c, d, e, f) => {
            out.push(0x0b);
            for x in [a, b, c, d, e, f] {
                serialize_into(x, out);
            }
        }
        Term::Sigma(a, b) => {
            out.push(0x0c);
            serialize_into(a, out);
            serialize_into(b, out);
        }
        Term::Pair(a, b) => {
            out.push(0x0d);
            serialize_into(a, out);
            serialize_into(b, out);
        }
        Term::Fst(a) => {
            out.push(0x0e);
            serialize_into(a, out);
        }
        Term::Snd(a) => {
            out.push(0x0f);
            serialize_into(a, out);
        }
        Term::Def(nom) => {
            out.push(0x10);
            write_varint(nom.len() as u64, out);
            out.extend_from_slice(nom.as_bytes());
        }
        Term::Const(nom) => {
            out.push(0x11);
            write_varint(nom.len() as u64, out);
            out.extend_from_slice(nom.as_bytes());
        }
        Term::Unit => out.push(0x12),
        Term::Tt => out.push(0x13),
        Term::Empty => out.push(0x14),
        Term::Abort(a, b) => {
            out.push(0x15);
            serialize_into(a, out);
            serialize_into(b, out);
        }
        Term::NatInd(a, b, c, d) => {
            out.push(0x16);
            for x in [a, b, c, d] {
                serialize_into(x, out);
            }
        }
        Term::Bool => out.push(0x17),
        Term::True => out.push(0x18),
        Term::False => out.push(0x19),
        Term::BoolRec(a, b, c, d) => {
            out.push(0x1a);
            for x in [a, b, c, d] {
                serialize_into(x, out);
            }
        }
        Term::List(a) => {
            out.push(0x1b);
            serialize_into(a, out);
        }
        Term::Nil => out.push(0x1c),
        Term::Cons(a, b) => {
            out.push(0x1d);
            serialize_into(a, out);
            serialize_into(b, out);
        }
        Term::ListRec(a, b, c, d, e) => {
            out.push(0x1e);
            for x in [a, b, c, d, e] {
                serialize_into(x, out);
            }
        }
        Term::Expr => out.push(0x1f),
        Term::EVar(a) => {
            out.push(0x20);
            serialize_into(a, out);
        }
        Term::EZero => out.push(0x21),
        Term::EOne => out.push(0x22),
        Term::EAdd(a, b) => {
            out.push(0x23);
            serialize_into(a, out);
            serialize_into(b, out);
        }
        Term::EMul(a, b) => {
            out.push(0x24);
            serialize_into(a, out);
            serialize_into(b, out);
        }
        Term::ERec(a, b, c, d, e, f, g) => {
            out.push(0x25);
            for x in [a, b, c, d, e, f, g] {
                serialize_into(x, out);
            }
        }
        Term::BoolInd(a, b, c, d) => {
            out.push(0x26);
            for x in [a, b, c, d] {
                serialize_into(x, out);
            }
        }
    }
}

/// Encodage canonique d'un terme (de Bruijn) — inverse exact de `decode_exact`.
pub fn serialize_octets(t: &TermRef) -> Vec<u8> {
    let mut out = Vec::new();
    serialize_into(t, &mut out);
    out
}

/// Empreinte du contrat : `sha256(preuve_hex || type_hex)` sur les octets décodés.
pub fn empreinte_hex(preuve_hex: &str, type_hex: &str) -> Result<String, String> {
    let mut p = decode_hex(preuve_hex)?;
    let t = decode_hex(type_hex)?;
    p.extend_from_slice(&t);
    Ok(crate::sha256::hex_digest(&p))
}

// ── Portée de de Bruijn ──────────────────────────────────────────────────────────────

fn collecter_hors(t: &TermRef, profondeur: u64, out: &mut Vec<u64>) {
    match t.as_ref() {
        Term::Var(i) => {
            if *i >= profondeur {
                out.push(*i);
            }
        }
        Term::Pi(a, b) | Term::Lam(a, b) | Term::Sigma(a, b) => {
            collecter_hors(a, profondeur, out);
            collecter_hors(b, profondeur + 1, out);
        }
        Term::Sort(_)
        | Term::Def(_)
        | Term::Const(_)
        | Term::Nat
        | Term::Zero
        | Term::Unit
        | Term::Tt
        | Term::Empty
        | Term::Bool
        | Term::True
        | Term::False
        | Term::Nil
        | Term::Expr
        | Term::EZero
        | Term::EOne => {}
        Term::Suc(a)
        | Term::Refl(a)
        | Term::Fst(a)
        | Term::Snd(a)
        | Term::List(a)
        | Term::EVar(a) => collecter_hors(a, profondeur, out),
        Term::App(a, b)
        | Term::Pair(a, b)
        | Term::Abort(a, b)
        | Term::Cons(a, b)
        | Term::EAdd(a, b)
        | Term::EMul(a, b) => {
            collecter_hors(a, profondeur, out);
            collecter_hors(b, profondeur, out);
        }
        Term::Id(a, b, c) => {
            collecter_hors(a, profondeur, out);
            collecter_hors(b, profondeur, out);
            collecter_hors(c, profondeur, out);
        }
        Term::NatRec(a, b, c, d)
        | Term::NatInd(a, b, c, d)
        | Term::BoolRec(a, b, c, d)
        | Term::BoolInd(a, b, c, d) => {
            for x in [a, b, c, d] {
                collecter_hors(x, profondeur, out);
            }
        }
        Term::J(a, b, c, d, e, f) => {
            for x in [a, b, c, d, e, f] {
                collecter_hors(x, profondeur, out);
            }
        }
        Term::ListRec(a, b, c, d, e) => {
            for x in [a, b, c, d, e] {
                collecter_hors(x, profondeur, out);
            }
        }
        Term::ERec(a, b, c, d, e, f, g) => {
            for x in [a, b, c, d, e, f, g] {
                collecter_hors(x, profondeur, out);
            }
        }
    }
}

/// Indices de variables qui dépassent le nombre de lieurs ouverts.
pub fn indices_hors_portee(t: &TermRef) -> Vec<u64> {
    let mut out = Vec::new();
    collecter_hors(t, 0, &mut out);
    out
}

/// Vrai si tous les indices de de Bruijn sont sous un lieur.
pub fn est_clos(t: &TermRef) -> bool {
    indices_hors_portee(t).is_empty()
}

// ── Opérations de substitution et de décalage ────────────────────────────────────────

/// Décale de `d` les variables libres >= `c`.
pub fn shift(t: &TermRef, d: u64, c: u64) -> TermRef {
    match t.as_ref() {
        Term::Var(i) => {
            if *i >= c {
                var(*i + d)
            } else {
                t.clone()
            }
        }
        Term::Sort(_)
        | Term::Def(_)
        | Term::Const(_)
        | Term::Nat
        | Term::Zero
        | Term::Unit
        | Term::Tt
        | Term::Empty
        | Term::Bool
        | Term::True
        | Term::False
        | Term::Nil
        | Term::Expr
        | Term::EZero
        | Term::EOne => t.clone(),
        Term::Pi(a, b) => pi(shift(a, d, c), shift(b, d, c + 1)),
        Term::Lam(a, b) => lam(shift(a, d, c), shift(b, d, c + 1)),
        Term::Sigma(a, b) => sigma(shift(a, d, c), shift(b, d, c + 1)),
        Term::Suc(a) => suc(shift(a, d, c)),
        Term::Refl(a) => refl(shift(a, d, c)),
        Term::Fst(a) => fst(shift(a, d, c)),
        Term::Snd(a) => snd(shift(a, d, c)),
        Term::List(a) => list(shift(a, d, c)),
        Term::EVar(a) => evar(shift(a, d, c)),
        Term::App(a, b) => app(shift(a, d, c), shift(b, d, c)),
        Term::Pair(a, b) => pair(shift(a, d, c), shift(b, d, c)),
        Term::Abort(a, b) => abort(shift(a, d, c), shift(b, d, c)),
        Term::Cons(a, b) => cons(shift(a, d, c), shift(b, d, c)),
        Term::EAdd(a, b) => eadd(shift(a, d, c), shift(b, d, c)),
        Term::EMul(a, b) => emul(shift(a, d, c), shift(b, d, c)),
        Term::Id(a, b, cc) => id(shift(a, d, c), shift(b, d, c), shift(cc, d, c)),
        Term::NatRec(a, b, cc, d4) => natrec(
            shift(a, d, c),
            shift(b, d, c),
            shift(cc, d, c),
            shift(d4, d, c),
        ),
        Term::NatInd(a, b, cc, d4) => natind(
            shift(a, d, c),
            shift(b, d, c),
            shift(cc, d, c),
            shift(d4, d, c),
        ),
        Term::BoolRec(a, b, cc, d4) => boolrec(
            shift(a, d, c),
            shift(b, d, c),
            shift(cc, d, c),
            shift(d4, d, c),
        ),
        Term::BoolInd(a, b, cc, d4) => boolind(
            shift(a, d, c),
            shift(b, d, c),
            shift(cc, d, c),
            shift(d4, d, c),
        ),
        Term::J(a, b, cc, d4, e, f) => j(
            shift(a, d, c),
            shift(b, d, c),
            shift(cc, d, c),
            shift(d4, d, c),
            shift(e, d, c),
            shift(f, d, c),
        ),
        Term::ListRec(a, b, cc, d4, e) => listrec(
            shift(a, d, c),
            shift(b, d, c),
            shift(cc, d, c),
            shift(d4, d, c),
            shift(e, d, c),
        ),
        Term::ERec(a, b, cc, d4, e, f, g) => erec(
            shift(a, d, c),
            shift(b, d, c),
            shift(cc, d, c),
            shift(d4, d, c),
            shift(e, d, c),
            shift(f, d, c),
            shift(g, d, c),
        ),
    }
}

/// Substitution `t[x := s]` (les variables > x sont décrémentées de 1).
pub fn subst(t: &TermRef, s: &TermRef, x: u64) -> TermRef {
    match t.as_ref() {
        Term::Var(i) => {
            if *i == x {
                s.clone()
            } else if *i > x {
                var(*i - 1)
            } else {
                t.clone()
            }
        }
        Term::Sort(_)
        | Term::Def(_)
        | Term::Const(_)
        | Term::Nat
        | Term::Zero
        | Term::Unit
        | Term::Tt
        | Term::Empty
        | Term::Bool
        | Term::True
        | Term::False
        | Term::Nil
        | Term::Expr
        | Term::EZero
        | Term::EOne => t.clone(),
        Term::Pi(a, b) => pi(subst(a, s, x), subst(b, &shift(s, 1, 0), x + 1)),
        Term::Lam(a, b) => lam(subst(a, s, x), subst(b, &shift(s, 1, 0), x + 1)),
        Term::Sigma(a, b) => sigma(subst(a, s, x), subst(b, &shift(s, 1, 0), x + 1)),
        Term::Suc(a) => suc(subst(a, s, x)),
        Term::Refl(a) => refl(subst(a, s, x)),
        Term::Fst(a) => fst(subst(a, s, x)),
        Term::Snd(a) => snd(subst(a, s, x)),
        Term::List(a) => list(subst(a, s, x)),
        Term::EVar(a) => evar(subst(a, s, x)),
        Term::App(a, b) => app(subst(a, s, x), subst(b, s, x)),
        Term::Pair(a, b) => pair(subst(a, s, x), subst(b, s, x)),
        Term::Abort(a, b) => abort(subst(a, s, x), subst(b, s, x)),
        Term::Cons(a, b) => cons(subst(a, s, x), subst(b, s, x)),
        Term::EAdd(a, b) => eadd(subst(a, s, x), subst(b, s, x)),
        Term::EMul(a, b) => emul(subst(a, s, x), subst(b, s, x)),
        Term::Id(a, b, cc) => id(subst(a, s, x), subst(b, s, x), subst(cc, s, x)),
        Term::NatRec(a, b, cc, d4) => natrec(
            subst(a, s, x),
            subst(b, s, x),
            subst(cc, s, x),
            subst(d4, s, x),
        ),
        Term::NatInd(a, b, cc, d4) => natind(
            subst(a, s, x),
            subst(b, s, x),
            subst(cc, s, x),
            subst(d4, s, x),
        ),
        Term::BoolRec(a, b, cc, d4) => boolrec(
            subst(a, s, x),
            subst(b, s, x),
            subst(cc, s, x),
            subst(d4, s, x),
        ),
        Term::BoolInd(a, b, cc, d4) => boolind(
            subst(a, s, x),
            subst(b, s, x),
            subst(cc, s, x),
            subst(d4, s, x),
        ),
        Term::J(a, b, cc, d4, e, f) => j(
            subst(a, s, x),
            subst(b, s, x),
            subst(cc, s, x),
            subst(d4, s, x),
            subst(e, s, x),
            subst(f, s, x),
        ),
        Term::ListRec(a, b, cc, d4, e) => listrec(
            subst(a, s, x),
            subst(b, s, x),
            subst(cc, s, x),
            subst(d4, s, x),
            subst(e, s, x),
        ),
        Term::ERec(a, b, cc, d4, e, f, g) => erec(
            subst(a, s, x),
            subst(b, s, x),
            subst(cc, s, x),
            subst(d4, s, x),
            subst(e, s, x),
            subst(f, s, x),
            subst(g, s, x),
        ),
    }
}

fn subst_many_rec(
    u: &TermRef,
    depth: u64,
    remplacements: &[TermRef],
    x: u64,
) -> TermRef {
    let n = remplacements.len() as u64;
    match u.as_ref() {
        Term::Var(i) => {
            let base = (x as u128) + (depth as u128);
            let ii = *i as u128;
            let fin = base + n as u128;
            if ii >= base && ii < fin {
                remplacements[(ii - base) as usize].clone()
            } else if ii >= fin {
                var(i.saturating_sub(n))
            } else {
                u.clone()
            }
        }
        Term::Sort(_)
        | Term::Def(_)
        | Term::Const(_)
        | Term::Nat
        | Term::Zero
        | Term::Unit
        | Term::Tt
        | Term::Empty
        | Term::Bool
        | Term::True
        | Term::False
        | Term::Nil
        | Term::Expr
        | Term::EZero
        | Term::EOne => u.clone(),
        Term::Pi(a, b) => {
            let dedans: Vec<TermRef> =
                remplacements.iter().map(|a| shift(a, 1, 0)).collect();
            pi(
                subst_many_rec(a, depth, remplacements, x),
                subst_many_rec(b, depth + 1, &dedans, x),
            )
        }
        Term::Lam(a, b) => {
            let dedans: Vec<TermRef> =
                remplacements.iter().map(|a| shift(a, 1, 0)).collect();
            lam(
                subst_many_rec(a, depth, remplacements, x),
                subst_many_rec(b, depth + 1, &dedans, x),
            )
        }
        Term::Sigma(a, b) => {
            let dedans: Vec<TermRef> =
                remplacements.iter().map(|a| shift(a, 1, 0)).collect();
            sigma(
                subst_many_rec(a, depth, remplacements, x),
                subst_many_rec(b, depth + 1, &dedans, x),
            )
        }
        Term::Suc(a) => suc(subst_many_rec(a, depth, remplacements, x)),
        Term::Refl(a) => refl(subst_many_rec(a, depth, remplacements, x)),
        Term::Fst(a) => fst(subst_many_rec(a, depth, remplacements, x)),
        Term::Snd(a) => snd(subst_many_rec(a, depth, remplacements, x)),
        Term::List(a) => list(subst_many_rec(a, depth, remplacements, x)),
        Term::EVar(a) => evar(subst_many_rec(a, depth, remplacements, x)),
        Term::App(a, b) => app(
            subst_many_rec(a, depth, remplacements, x),
            subst_many_rec(b, depth, remplacements, x),
        ),
        Term::Pair(a, b) => pair(
            subst_many_rec(a, depth, remplacements, x),
            subst_many_rec(b, depth, remplacements, x),
        ),
        Term::Abort(a, b) => abort(
            subst_many_rec(a, depth, remplacements, x),
            subst_many_rec(b, depth, remplacements, x),
        ),
        Term::Cons(a, b) => cons(
            subst_many_rec(a, depth, remplacements, x),
            subst_many_rec(b, depth, remplacements, x),
        ),
        Term::EAdd(a, b) => eadd(
            subst_many_rec(a, depth, remplacements, x),
            subst_many_rec(b, depth, remplacements, x),
        ),
        Term::EMul(a, b) => emul(
            subst_many_rec(a, depth, remplacements, x),
            subst_many_rec(b, depth, remplacements, x),
        ),
        Term::Id(a, b, cc) => id(
            subst_many_rec(a, depth, remplacements, x),
            subst_many_rec(b, depth, remplacements, x),
            subst_many_rec(cc, depth, remplacements, x),
        ),
        Term::NatRec(a, b, cc, d4) => natrec(
            subst_many_rec(a, depth, remplacements, x),
            subst_many_rec(b, depth, remplacements, x),
            subst_many_rec(cc, depth, remplacements, x),
            subst_many_rec(d4, depth, remplacements, x),
        ),
        Term::NatInd(a, b, cc, d4) => natind(
            subst_many_rec(a, depth, remplacements, x),
            subst_many_rec(b, depth, remplacements, x),
            subst_many_rec(cc, depth, remplacements, x),
            subst_many_rec(d4, depth, remplacements, x),
        ),
        Term::BoolRec(a, b, cc, d4) => boolrec(
            subst_many_rec(a, depth, remplacements, x),
            subst_many_rec(b, depth, remplacements, x),
            subst_many_rec(cc, depth, remplacements, x),
            subst_many_rec(d4, depth, remplacements, x),
        ),
        Term::BoolInd(a, b, cc, d4) => boolind(
            subst_many_rec(a, depth, remplacements, x),
            subst_many_rec(b, depth, remplacements, x),
            subst_many_rec(cc, depth, remplacements, x),
            subst_many_rec(d4, depth, remplacements, x),
        ),
        Term::J(a, b, cc, d4, e, f) => j(
            subst_many_rec(a, depth, remplacements, x),
            subst_many_rec(b, depth, remplacements, x),
            subst_many_rec(cc, depth, remplacements, x),
            subst_many_rec(d4, depth, remplacements, x),
            subst_many_rec(e, depth, remplacements, x),
            subst_many_rec(f, depth, remplacements, x),
        ),
        Term::ListRec(a, b, cc, d4, e) => listrec(
            subst_many_rec(a, depth, remplacements, x),
            subst_many_rec(b, depth, remplacements, x),
            subst_many_rec(cc, depth, remplacements, x),
            subst_many_rec(d4, depth, remplacements, x),
            subst_many_rec(e, depth, remplacements, x),
        ),
        Term::ERec(a, b, cc, d4, e, f, g) => erec(
            subst_many_rec(a, depth, remplacements, x),
            subst_many_rec(b, depth, remplacements, x),
            subst_many_rec(cc, depth, remplacements, x),
            subst_many_rec(d4, depth, remplacements, x),
            subst_many_rec(e, depth, remplacements, x),
            subst_many_rec(f, depth, remplacements, x),
            subst_many_rec(g, depth, remplacements, x),
        ),
    }
}

/// Substitution SIMULTANÉE `t[x+i := args[i]]`, arguments décalés sous chaque lieur.
pub fn subst_many(t: &TermRef, args: &[TermRef], x: u64) -> TermRef {
    subst_many_rec(t, 0, args, x)
}

/// Applique `s` à `args` ; si c'est une chaîne de λ, substitue en une passe.
pub fn apply_multi(s: &TermRef, args: &[TermRef]) -> TermRef {
    let mut body = s.clone();
    for _ in args {
        if let Term::Lam(_, b) = body.as_ref() {
            body = b.clone();
        } else {
            let mut r = s.clone();
            for a in args {
                r = app(r, a.clone());
            }
            return r;
        }
    }
    let rev: Vec<TermRef> = args.iter().rev().cloned().collect();
    subst_many(&body, &rev, 0)
}

// ── Noyau CIC-lite ───────────────────────────────────────────────────────────────────

/// Le noyau : définitions transparentes et constantes, typage bidirectionnel, conversion.
pub struct Kernel {
    defs: BTreeMap<String, TermRef>,
    consts: BTreeMap<String, TermRef>,
}

fn ctx_push(ctx: &[TermRef], t: &TermRef) -> Vec<TermRef> {
    let mut v = Vec::with_capacity(ctx.len() + 1);
    v.extend_from_slice(ctx);
    v.push(t.clone());
    v
}

impl Kernel {
    pub fn new(defs: BTreeMap<String, TermRef>, consts: BTreeMap<String, TermRef>) -> Self {
        Self { defs, consts }
    }

    /// Forme de tête faible (β, ι, δ, η de Σ).
    pub fn eval(&self, t: &TermRef) -> TermRef {
        match t.as_ref() {
            Term::App(f, a) => {
                let fv = self.eval(f);
                if let Term::Lam(_, body) = fv.as_ref() {
                    let s = subst(body, a, 0);
                    self.eval(&s)
                } else {
                    app(fv, a.clone())
                }
            }
            Term::Fst(p) => {
                let pv = self.eval(p);
                if let Term::Pair(a, _) = pv.as_ref() {
                    self.eval(a)
                } else {
                    fst(pv)
                }
            }
            Term::Snd(p) => {
                let pv = self.eval(p);
                if let Term::Pair(_, b) = pv.as_ref() {
                    self.eval(b)
                } else {
                    snd(pv)
                }
            }
            Term::NatRec(a, z, s, n) => {
                let nv = self.eval(n);
                match nv.as_ref() {
                    Term::Zero => self.eval(z),
                    Term::Suc(k) => {
                        let sv = self.eval(s);
                        let args = vec![
                            k.clone(),
                            natrec(a.clone(), z.clone(), s.clone(), k.clone()),
                        ];
                        let r = apply_multi(&sv, &args);
                        self.eval(&r)
                    }
                    _ => natrec(a.clone(), z.clone(), s.clone(), nv),
                }
            }
            Term::J(a, aa, p, base, b, pr) => {
                let pv = self.eval(pr);
                if matches!(pv.as_ref(), Term::Refl(_)) {
                    self.eval(base)
                } else {
                    j(a.clone(), aa.clone(), p.clone(), base.clone(), b.clone(), pv)
                }
            }
            Term::NatInd(p, base, step, n) => {
                let nv = self.eval(n);
                match nv.as_ref() {
                    Term::Zero => self.eval(base),
                    Term::Suc(k) => {
                        let sv = self.eval(step);
                        let args = vec![
                            k.clone(),
                            natind(p.clone(), base.clone(), step.clone(), k.clone()),
                        ];
                        let r = apply_multi(&sv, &args);
                        self.eval(&r)
                    }
                    _ => natind(p.clone(), base.clone(), step.clone(), nv),
                }
            }
            Term::BoolRec(a, tt_, ff_, b) => {
                let bv = self.eval(b);
                match bv.as_ref() {
                    Term::True => self.eval(tt_),
                    Term::False => self.eval(ff_),
                    _ => boolrec(a.clone(), tt_.clone(), ff_.clone(), bv),
                }
            }
            Term::BoolInd(p, pt, pf, b) => {
                let bv = self.eval(b);
                match bv.as_ref() {
                    Term::True => self.eval(pt),
                    Term::False => self.eval(pf),
                    _ => boolind(p.clone(), pt.clone(), pf.clone(), bv),
                }
            }
            Term::ListRec(a, p, z, s, l) => {
                let lv = self.eval(l);
                match lv.as_ref() {
                    Term::Nil => self.eval(z),
                    Term::Cons(x, xs) => {
                        let sv = self.eval(s);
                        let args = vec![
                            x.clone(),
                            xs.clone(),
                            listrec(a.clone(), p.clone(), z.clone(), s.clone(), xs.clone()),
                        ];
                        let r = apply_multi(&sv, &args);
                        self.eval(&r)
                    }
                    _ => listrec(a.clone(), p.clone(), z.clone(), s.clone(), lv),
                }
            }
            Term::ERec(p, v, z, o, a, m, e) => {
                let ev = self.eval(e);
                match ev.as_ref() {
                    Term::EVar(n) => {
                        let ap = app(v.clone(), n.clone());
                        self.eval(&ap)
                    }
                    Term::EZero => self.eval(z),
                    Term::EOne => self.eval(o),
                    Term::EAdd(x, y) => {
                        let av = self.eval(a);
                        let args = vec![
                            x.clone(),
                            y.clone(),
                            erec(
                                p.clone(),
                                v.clone(),
                                z.clone(),
                                o.clone(),
                                a.clone(),
                                m.clone(),
                                x.clone(),
                            ),
                            erec(
                                p.clone(),
                                v.clone(),
                                z.clone(),
                                o.clone(),
                                a.clone(),
                                m.clone(),
                                y.clone(),
                            ),
                        ];
                        let r = apply_multi(&av, &args);
                        self.eval(&r)
                    }
                    Term::EMul(x, y) => {
                        let mv = self.eval(m);
                        let args = vec![
                            x.clone(),
                            y.clone(),
                            erec(
                                p.clone(),
                                v.clone(),
                                z.clone(),
                                o.clone(),
                                a.clone(),
                                m.clone(),
                                x.clone(),
                            ),
                            erec(
                                p.clone(),
                                v.clone(),
                                z.clone(),
                                o.clone(),
                                a.clone(),
                                m.clone(),
                                y.clone(),
                            ),
                        ];
                        let r = apply_multi(&mv, &args);
                        self.eval(&r)
                    }
                    _ => erec(
                        p.clone(),
                        v.clone(),
                        z.clone(),
                        o.clone(),
                        a.clone(),
                        m.clone(),
                        ev,
                    ),
                }
            }
            Term::Pair(a, b) => {
                if let (Term::Fst(x), Term::Snd(y)) = (a.as_ref(), b.as_ref()) {
                    if x == y {
                        return self.eval(x);
                    }
                }
                t.clone()
            }
            Term::Def(nom) => {
                if let Some(d) = self.defs.get(nom) {
                    self.eval(d)
                } else {
                    t.clone()
                }
            }
            _ => t.clone(),
        }
    }

    /// Forme normale complète (whnf puis normalisation des sous-termes).
    pub fn nf(&self, t: &TermRef) -> TermRef {
        let t = self.eval(t);
        match t.as_ref() {
            Term::Pi(a, b) => pi(self.nf(a), self.nf(b)),
            Term::Lam(a, b) => lam(self.nf(a), self.nf(b)),
            Term::Sigma(a, b) => sigma(self.nf(a), self.nf(b)),
            Term::App(f, a) => {
                let f2 = self.nf(f);
                let a2 = self.nf(a);
                if matches!(f2.as_ref(), Term::Lam(..)) {
                    let ap = app(f2, a2);
                    self.nf(&ap)
                } else {
                    app(f2, a2)
                }
            }
            Term::Suc(a) => suc(self.nf(a)),
            Term::Refl(a) => refl(self.nf(a)),
            Term::Fst(a) => fst(self.nf(a)),
            Term::Snd(a) => snd(self.nf(a)),
            Term::List(a) => list(self.nf(a)),
            Term::EVar(a) => evar(self.nf(a)),
            Term::Pair(a, b)
            | Term::Cons(a, b)
            | Term::EAdd(a, b)
            | Term::EMul(a, b)
            | Term::Abort(a, b) => {
                let an = self.nf(a);
                let bn = self.nf(b);
                if matches!(t.as_ref(), Term::Pair(..)) {
                    if let (Term::Fst(x), Term::Snd(y)) = (an.as_ref(), bn.as_ref()) {
                        if x == y {
                            return self.nf(x);
                        }
                    }
                }
                match t.as_ref() {
                    Term::Pair(..) => pair(an, bn),
                    Term::Cons(..) => cons(an, bn),
                    Term::EAdd(..) => eadd(an, bn),
                    Term::EMul(..) => emul(an, bn),
                    Term::Abort(..) => abort(an, bn),
                    _ => unreachable!(),
                }
            }
            Term::Id(a, b, c) => id(self.nf(a), self.nf(b), self.nf(c)),
            Term::NatRec(a, b, c, d) => {
                natrec(self.nf(a), self.nf(b), self.nf(c), self.nf(d))
            }
            Term::NatInd(a, b, c, d) => {
                natind(self.nf(a), self.nf(b), self.nf(c), self.nf(d))
            }
            Term::BoolRec(a, b, c, d) => {
                boolrec(self.nf(a), self.nf(b), self.nf(c), self.nf(d))
            }
            Term::BoolInd(a, b, c, d) => {
                boolind(self.nf(a), self.nf(b), self.nf(c), self.nf(d))
            }
            Term::J(a, b, c, d, e, f) => j(
                self.nf(a),
                self.nf(b),
                self.nf(c),
                self.nf(d),
                self.nf(e),
                self.nf(f),
            ),
            Term::ListRec(a, b, c, d, e) => listrec(
                self.nf(a),
                self.nf(b),
                self.nf(c),
                self.nf(d),
                self.nf(e),
            ),
            Term::ERec(a, b, c, d, e, f, g) => erec(
                self.nf(a),
                self.nf(b),
                self.nf(c),
                self.nf(d),
                self.nf(e),
                self.nf(f),
                self.nf(g),
            ),
            _ => t,
        }
    }

    /// Égalité définitionnelle : formes normales structurellement égales.
    pub fn conv(&self, a: &TermRef, b: &TermRef) -> bool {
        self.nf(a) == self.nf(b)
    }

    /// Le niveau d'un terme, si son type réduit à un sort.
    pub fn niveau(&self, ctx: &[TermRef], t: &TermRef) -> Option<u64> {
        let ty = self.infer(ctx, t)?;
        let ty = self.eval(&ty);
        if let Term::Sort(n) = ty.as_ref() {
            Some(*n)
        } else {
            None
        }
    }

    /// Vérifie que `A` est un type clos : `[] ⊢ A : sort n`. Rend `n` ou `None`.
    pub fn type_bien_forme(&self, a: &TermRef) -> Option<u64> {
        if !indices_hors_portee(a).is_empty() {
            return None;
        }
        let ty = self.infer(&[], a)?;
        let ty = self.eval(&ty);
        if let Term::Sort(n) = ty.as_ref() {
            Some(*n)
        } else {
            None
        }
    }

    pub fn infer(&self, ctx: &[TermRef], t: &TermRef) -> Option<TermRef> {
        match t.as_ref() {
            Term::Var(i) => {
                if *i >= ctx.len() as u64 {
                    return None;
                }
                let idx = ctx.len() - 1 - (*i as usize);
                Some(shift(&ctx[idx], *i + 1, 0))
            }
            Term::Sort(n) => Some(sort(n.saturating_add(1))),
            Term::Pi(a, b) => {
                let l1 = self.niveau(ctx, a)?;
                let ctx2 = ctx_push(ctx, a);
                let l2 = self.niveau(&ctx2, b)?;
                Some(sort(l1.max(l2)))
            }
            Term::Lam(a, body) => {
                self.niveau(ctx, a)?;
                let ctx2 = ctx_push(ctx, a);
                let b = self.infer(&ctx2, body)?;
                Some(pi(a.clone(), b))
            }
            Term::App(f, arg) => {
                let f_ty = self.infer(ctx, f)?;
                let f_ty = self.eval(&f_ty);
                let (a, b) = match f_ty.as_ref() {
                    Term::Pi(a, b) => (a.clone(), b.clone()),
                    _ => return None,
                };
                if !self.check(ctx, arg, &a) {
                    return None;
                }
                Some(subst(&b, arg, 0))
            }
            Term::Nat => Some(sort(0)),
            Term::Zero => Some(nat()),
            Term::Suc(a) => {
                if !self.check(ctx, a, &nat()) {
                    return None;
                }
                Some(nat())
            }
            Term::NatRec(a, z, s, n) => {
                self.niveau(ctx, a)?;
                if !self.check(ctx, z, a) {
                    return None;
                }
                let s_ty = pi(
                    nat(),
                    pi(shift(a, 1, 0), shift(a, 2, 0)),
                );
                if !self.check(ctx, s, &s_ty) {
                    return None;
                }
                if !self.check(ctx, n, &nat()) {
                    return None;
                }
                Some(a.clone())
            }
            Term::Id(a, x, y) => {
                let l = self.niveau(ctx, a)?;
                if !self.check(ctx, x, a) {
                    return None;
                }
                if !self.check(ctx, y, a) {
                    return None;
                }
                Some(sort(l))
            }
            Term::Refl(x) => {
                let a = self.infer(ctx, x)?;
                Some(id(a.clone(), x.clone(), x.clone()))
            }
            Term::J(a, x, p, base, b, pr) => {
                self.niveau(ctx, a)?;
                if !self.check(ctx, x, a) {
                    return None;
                }
                let p_ty = pi(
                    a.clone(),
                    pi(
                        id(shift(a, 1, 0), shift(x, 1, 0), var(0)),
                        sort(0),
                    ),
                );
                if !self.check(ctx, p, &p_ty) {
                    return None;
                }
                let base_ty = app(app(p.clone(), x.clone()), refl(x.clone()));
                if !self.check(ctx, base, &base_ty) {
                    return None;
                }
                if !self.check(ctx, b, a) {
                    return None;
                }
                let pr_ty = id(a.clone(), x.clone(), b.clone());
                if !self.check(ctx, pr, &pr_ty) {
                    return None;
                }
                Some(app(app(p.clone(), b.clone()), pr.clone()))
            }
            Term::Sigma(a, b) => {
                let l1 = self.niveau(ctx, a)?;
                let ctx2 = ctx_push(ctx, a);
                let l2 = self.niveau(&ctx2, b)?;
                Some(sort(l1.max(l2)))
            }
            Term::Pair(_, _) => None,
            Term::Fst(p) => {
                let p_ty = self.infer(ctx, p)?;
                let p_ty = self.eval(&p_ty);
                if let Term::Sigma(a, _) = p_ty.as_ref() {
                    Some(a.clone())
                } else {
                    None
                }
            }
            Term::Snd(p) => {
                let p_ty = self.infer(ctx, p)?;
                let p_ty = self.eval(&p_ty);
                if let Term::Sigma(_, b) = p_ty.as_ref() {
                    Some(subst(b, &fst(p.clone()), 0))
                } else {
                    None
                }
            }
            Term::Def(nom) => {
                let d = self.defs.get(nom)?;
                self.infer(ctx, d)
            }
            Term::Const(nom) => self.consts.get(nom).cloned(),
            Term::Unit => Some(sort(0)),
            Term::Tt => Some(unit()),
            Term::Empty => Some(sort(0)),
            Term::Abort(a, p) => {
                self.niveau(ctx, a)?;
                if !self.check(ctx, p, &empty()) {
                    return None;
                }
                Some(a.clone())
            }
            Term::NatInd(p, base, step, n) => {
                if !self.check(ctx, p, &pi(nat(), sort(0))) {
                    return None;
                }
                if !self.check(ctx, base, &app(p.clone(), zero())) {
                    return None;
                }
                let step_ty = pi(
                    nat(),
                    pi(
                        app(shift(p, 1, 0), var(0)),
                        app(shift(p, 2, 0), suc(var(1))),
                    ),
                );
                if !self.check(ctx, step, &step_ty) {
                    return None;
                }
                if !self.check(ctx, n, &nat()) {
                    return None;
                }
                Some(app(p.clone(), n.clone()))
            }
            Term::Bool => Some(sort(0)),
            Term::True => Some(bool()),
            Term::False => Some(bool()),
            Term::BoolRec(a, tt_, ff_, b) => {
                self.niveau(ctx, a)?;
                if !self.check(ctx, tt_, a) {
                    return None;
                }
                if !self.check(ctx, ff_, a) {
                    return None;
                }
                if !self.check(ctx, b, &bool()) {
                    return None;
                }
                Some(a.clone())
            }
            Term::BoolInd(p, pt, pf, b) => {
                if !self.check(ctx, p, &pi(bool(), sort(0))) {
                    return None;
                }
                if !self.check(ctx, pt, &app(p.clone(), true_())) {
                    return None;
                }
                if !self.check(ctx, pf, &app(p.clone(), false_())) {
                    return None;
                }
                if !self.check(ctx, b, &bool()) {
                    return None;
                }
                Some(app(p.clone(), b.clone()))
            }
            Term::List(a) => {
                let l = self.niveau(ctx, a)?;
                Some(sort(l))
            }
            Term::Nil => None,
            Term::Cons(_, _) => None,
            Term::ListRec(a, p, z, s, l) => {
                let la = list(a.clone());
                self.niveau(ctx, a)?;
                if !self.check(ctx, p, &pi(la.clone(), sort(0))) {
                    return None;
                }
                if !self.check(ctx, z, &app(p.clone(), nil())) {
                    return None;
                }
                let s_ty = pi(
                    a.clone(),
                    pi(
                        shift(&la, 1, 0),
                        pi(
                            app(shift(p, 2, 0), var(0)),
                            app(
                                shift(p, 3, 0),
                                cons(var(2), var(1)),
                            ),
                        ),
                    ),
                );
                if !self.check(ctx, s, &s_ty) {
                    return None;
                }
                if !self.check(ctx, l, &la) {
                    return None;
                }
                Some(app(p.clone(), l.clone()))
            }
            Term::Expr => Some(sort(0)),
            Term::EVar(a) => {
                if !self.check(ctx, a, &nat()) {
                    return None;
                }
                Some(expr())
            }
            Term::EZero | Term::EOne => Some(expr()),
            Term::EAdd(a, b) | Term::EMul(a, b) => {
                if !self.check(ctx, a, &expr()) {
                    return None;
                }
                if !self.check(ctx, b, &expr()) {
                    return None;
                }
                Some(expr())
            }
            Term::ERec(p, v, z, o, a, m, e) => {
                let ex = expr();
                if !self.check(ctx, p, &pi(ex.clone(), sort(0))) {
                    return None;
                }
                let v_ty = pi(
                    nat(),
                    app(shift(p, 1, 0), evar(var(0))),
                );
                if !self.check(ctx, v, &v_ty) {
                    return None;
                }
                if !self.check(ctx, z, &app(p.clone(), ezero())) {
                    return None;
                }
                if !self.check(ctx, o, &app(p.clone(), eone())) {
                    return None;
                }
                let a_ty = pi(
                    ex.clone(),
                    pi(
                        ex.clone(),
                        pi(
                            app(shift(p, 2, 0), var(1)),
                            pi(
                                app(shift(p, 3, 0), var(1)),
                                app(shift(p, 4, 0), eadd(var(3), var(2))),
                            ),
                        ),
                    ),
                );
                if !self.check(ctx, a, &a_ty) {
                    return None;
                }
                let m_ty = pi(
                    ex.clone(),
                    pi(
                        ex.clone(),
                        pi(
                            app(shift(p, 2, 0), var(1)),
                            pi(
                                app(shift(p, 3, 0), var(1)),
                                app(shift(p, 4, 0), emul(var(3), var(2))),
                            ),
                        ),
                    ),
                );
                if !self.check(ctx, m, &m_ty) {
                    return None;
                }
                if !self.check(ctx, e, &ex) {
                    return None;
                }
                Some(app(p.clone(), e.clone()))
            }
        }
    }

    pub fn check(&self, ctx: &[TermRef], t: &TermRef, a: &TermRef) -> bool {
        match t.as_ref() {
            Term::Lam(dom, body) => {
                let av = self.eval(a);
                if let Term::Pi(adom, acod) = av.as_ref() {
                    if self.niveau(ctx, dom).is_none() {
                        return false;
                    }
                    if !self.conv(dom, adom) {
                        return false;
                    }
                    let ctx2 = ctx_push(ctx, dom);
                    self.check(&ctx2, body, acod)
                } else {
                    false
                }
            }
            Term::Pair(a1, b1) => {
                let av = self.eval(a);
                if let Term::Sigma(adom, acod) = av.as_ref() {
                    if !self.check(ctx, a1, adom) {
                        return false;
                    }
                    let b_ty = subst(acod, a1, 0);
                    self.check(ctx, b1, &b_ty)
                } else {
                    false
                }
            }
            Term::Refl(x) => {
                let av = self.eval(a);
                if let Term::Id(typ, l, r) = av.as_ref() {
                    if !self.conv(x, l) {
                        return false;
                    }
                    if !self.conv(x, r) {
                        return false;
                    }
                    self.check(ctx, x, typ)
                } else {
                    false
                }
            }
            Term::Nil => {
                let av = self.eval(a);
                matches!(av.as_ref(), Term::List(_))
            }
            Term::Cons(h, tl) => {
                let av = self.eval(a);
                if let Term::List(elem) = av.as_ref() {
                    if !self.check(ctx, h, elem) {
                        return false;
                    }
                    self.check(ctx, tl, &av)
                } else {
                    false
                }
            }
            _ => {
                let b = match self.infer(ctx, t) {
                    Some(b) => b,
                    None => return false,
                };
                self.conv(&b, a)
            }
        }
    }

    /// Jugement sur terme clos : `[] ⊢ t : A`.
    pub fn verify(&self, t: &TermRef, a: &TermRef) -> bool {
        self.check(&[], t, a)
    }
}

// ── Corpus d'or embarqué ─────────────────────────────────────────────────────────────

pub const CORPUS_EMBARQUE: &str =
    include_str!("../../tools/tests/cic/corpus_dor_cic_v1.json");
pub const CORPUS_SHA256_ATTENDU: &str =
    "3018f6f4349641534be3a73309a1b25ff4bc71a3975e7105f2c15b61da18aaec";

#[derive(Debug, Clone)]
pub struct Environnement {
    pub defs: BTreeMap<String, TermRef>,
    pub consts: BTreeMap<String, TermRef>,
}

fn decoder_objet(obj: &[(String, crate::rsn::Json)]) -> Result<BTreeMap<String, TermRef>, String> {
    let mut m = BTreeMap::new();
    for (nom, v) in obj {
        let hexa = match v {
            crate::rsn::Json::Str(s) => s,
            _ => return Err(format!("terme {nom} non chaîne")),
        };
        let t = decode_exact(hexa).map_err(|e| format!("terme {nom} : {e}"))?;
        m.insert(nom.clone(), t);
    }
    Ok(m)
}

/// Charge les 3 définitions et 21 constantes du corpus embarqué, après contrôle sha256.
pub fn charger_environnement_embarque() -> Result<Environnement, String> {
    if crate::sha256::hex_digest(CORPUS_EMBARQUE.as_bytes()) != CORPUS_SHA256_ATTENDU {
        return Err("sha256 du corpus CIC embarqué inattendu".into());
    }
    let root = crate::rsn::parse_json(CORPUS_EMBARQUE)?;
    let obj = match root {
        crate::rsn::Json::Obj(o) => o,
        _ => return Err("corpus CIC : objet attendu".into()),
    };
    let get = |k: &str| obj.iter().find(|(kk, _)| kk == k).map(|(_, v)| v);
    let defs = match get("defs") {
        Some(crate::rsn::Json::Obj(o)) => decoder_objet(o)?,
        _ => return Err("corpus CIC : defs absent".into()),
    };
    let consts = match get("consts") {
        Some(crate::rsn::Json::Obj(o)) => decoder_objet(o)?,
        _ => return Err("corpus CIC : consts absent".into()),
    };
    Ok(Environnement { defs, consts })
}

/// Les entrées du corpus embarqué : `(nom, verdict attendu, preuve_hex, type_hex, empreinte)`.
pub fn entrees_corpus_embarque() -> Result<Vec<(String, String, String, String, String)>, String> {
    let root = crate::rsn::parse_json(CORPUS_EMBARQUE)?;
    let obj = match root {
        crate::rsn::Json::Obj(o) => o,
        _ => return Err("corpus CIC : objet attendu".into()),
    };
    let entrees = match obj.iter().find(|(k, _)| k == "entrees").map(|(_, v)| v) {
        Some(crate::rsn::Json::Arr(a)) => a,
        _ => return Err("corpus CIC : entrees absent".into()),
    };
    let mut out = Vec::new();
    for e in entrees {
        let (mut nom, mut verdict, mut preuve, mut typ, mut emp) =
            (String::new(), String::new(), String::new(), String::new(), String::new());
        if let crate::rsn::Json::Obj(o) = e {
            for (k, v) in o {
                if let crate::rsn::Json::Str(s) = v {
                    match k.as_str() {
                        "nom" => nom = s.clone(),
                        "verdict" => verdict = s.clone(),
                        "preuve_hex" => preuve = s.clone(),
                        "type_hex" => typ = s.clone(),
                        "empreinte" => emp = s.clone(),
                        _ => {}
                    }
                }
            }
        }
        out.push((nom, verdict, preuve, typ, emp));
    }
    Ok(out)
}

/// Le jugement du contrat `preuve` (ordre exact de `tools/bloc_preuve.py:juger`).
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Jugement {
    pub verdict: &'static str,
    pub code: &'static str,
}

fn refus(code: &'static str) -> Jugement {
    Jugement { verdict: "refus", code }
}

/// Juge `{preuve_hex, type_hex, empreinte}` ; les trois chaînes sont supposées non vides.
pub fn juger_hex(
    preuve_hex: &str,
    type_hex: &str,
    empreinte: &str,
    noyau: &Kernel,
) -> Jugement {
    let pbytes = match decode_hex(preuve_hex) {
        Ok(b) => b,
        Err(_) => return refus("PREUVE_DECODE"),
    };
    let tbytes = match decode_hex(type_hex) {
        Ok(b) => b,
        Err(_) => return refus("PREUVE_DECODE"),
    };
    let preuve = match decode_exact_octets(&pbytes) {
        Ok(t) => t,
        Err(_) => return refus("PREUVE_DECODE"),
    };
    let typ = match decode_exact_octets(&tbytes) {
        Ok(t) => t,
        Err(_) => return refus("PREUVE_DECODE"),
    };
    if !est_clos(&preuve) {
        return refus("PREUVE_OUVERTE");
    }
    if !indices_hors_portee(&typ).is_empty() {
        return refus("PREUVE_TYPE_OUVERT");
    }
    if noyau.type_bien_forme(&typ).is_none() {
        return refus("PREUVE_TYPE_MAL_FORME");
    }
    let mut couple = Vec::with_capacity(pbytes.len() + tbytes.len());
    couple.extend_from_slice(&pbytes);
    couple.extend_from_slice(&tbytes);
    if crate::sha256::hex_digest(&couple) != empreinte {
        return refus("PREUVE_EMPREINTE");
    }
    let verdict = if noyau.verify(&preuve, &typ) {
        "accepte"
    } else {
        "rejette"
    };
    Jugement { verdict, code: "OK" }
}

/// Construit le noyau depuis le corpus embarqué.
pub fn noyau_embarque() -> Result<Kernel, String> {
    let env = charger_environnement_embarque()?;
    Ok(Kernel::new(env.defs, env.consts))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn corpus_sha_et_environnement() {
        assert_eq!(
            crate::sha256::hex_digest(CORPUS_EMBARQUE.as_bytes()),
            CORPUS_SHA256_ATTENDU
        );
        let env = charger_environnement_embarque().expect("corpus");
        assert_eq!(env.defs.len(), 3);
        assert_eq!(env.consts.len(), 21);
        // sérialisation canonique : décoder puis ré-encoder redonne les mêmes octets
        for (nom, t) in env.defs.iter().chain(env.consts.iter()) {
            let root = crate::rsn::parse_json(CORPUS_EMBARQUE).unwrap();
            let obj = match root {
                crate::rsn::Json::Obj(o) => o,
                _ => unreachable!(),
            };
            let mut hexa = None;
            for cle in ["defs", "consts"] {
                if let Some(crate::rsn::Json::Obj(o)) = obj.iter().find(|(k, _)| k == cle).map(|(_, v)| v) {
                    if let Some(crate::rsn::Json::Str(s)) = o.iter().find(|(k, _)| k == nom).map(|(_, v)| v) {
                        hexa = Some(s.clone());
                    }
                }
            }
            let hexa = hexa.unwrap_or_else(|| panic!("terme {nom} absent"));
            assert_eq!(
                decode_hex(&hexa).unwrap(),
                serialize_octets(t),
                "sérialisation canonique de {nom}"
            );
        }
    }

    #[test]
    fn format_refus() {
        // octet en trop
        assert!(decode_exact("0a07070600").is_err());
        // étiquette inconnue
        assert!(decode_exact("ff").is_err());
        // varint non canonique (0x80 0x00 pour var)
        assert!(decode_exact("008000").is_err());
        // varint tronqué
        assert!(decode_exact("0080").is_err());
        // flux vide
        assert!(decode_exact("").is_err());
        // hexadécimal invalide / impair
        assert!(decode_exact("zz").is_err());
        assert!(decode_exact("0").is_err());
    }

    #[test]
    fn empreinte_eq22() {
        assert_eq!(
            empreinte_hex("0a070706", "0905070706070706").unwrap(),
            "f62bb346b8bb97f1870197e9870c1c2e1040be250f37121958cd32c6abca4813"
        );
    }

    #[test]
    fn corpus_42_verdicts_et_codes() {
        let noyau = noyau_embarque().expect("noyau");
        let entrees = entrees_corpus_embarque().expect("entrées");
        assert_eq!(entrees.len(), 42);
        let mut acceptes = 0;
        let mut rejetes = 0;
        for (nom, attendu, p, t, e) in &entrees {
            let j = juger_hex(p, t, e, &noyau);
            assert_eq!(j.code, "OK", "{nom}");
            assert_eq!(j.verdict, attendu.as_str(), "{nom}");
            match j.verdict {
                "accepte" => acceptes += 1,
                "rejette" => rejetes += 1,
                _ => panic!("{nom} : verdict inattendu {}", j.verdict),
            }
        }
        assert_eq!((acceptes, rejetes), (36, 6));

        // preuves altérées d'un octet : 36/36 rejetées (ou refus)
        let mut alt = 0;
        let mut alt_rejetees = 0;
        for (nom, attendu, p, t, e) in &entrees {
            if attendu != "accepte" {
                continue;
            }
            let mut buf = decode_hex(p).unwrap();
            buf[0] ^= 0x01;
            let p2 = buf.iter().map(|b| format!("{:02x}", b)).collect::<String>();
            let j = juger_hex(&p2, t, e, &noyau);
            alt += 1;
            assert_ne!(j.verdict, "accepte", "{nom} altérée acceptée");
            if j.verdict != "accepte" {
                alt_rejetees += 1;
            }
        }
        assert_eq!((alt, alt_rejetees), (36, 36));
    }

    #[test]
    fn corpus_refus_types() {
        let noyau = noyau_embarque().expect("noyau");
        let entrees = entrees_corpus_embarque().expect("entrées");
        let (_, _, p0, _, e0) = &entrees[0];
        let cas: [(&str, &str, &str, &str); 6] = [
            ("zz", "", "", "PREUVE_DECODE"), // remplacé par PREUVE_ENTREE au niveau contrat
            ("zz", "0100", "x", "PREUVE_DECODE"),
            (p0, "0000", e0, "PREUVE_TYPE_OUVERT"),
            ("0000", "0100", "x", "PREUVE_OUVERTE"),
            (p0, "06", e0, "PREUVE_TYPE_MAL_FORME"),
            (p0, "", e0, "PREUVE_DECODE"),
        ];
        for (p, t, e, attendu) in cas {
            let j = juger_hex(p, t, e, &noyau);
            if (p, t, e) == ("zz", "", "") {
                // le contrat vérifie la chaîne vide avant le décodage
                assert_eq!(attendu, "PREUVE_DECODE");
                continue;
            }
            assert_eq!(j.code, attendu, "p={p} t={t}");
            assert_eq!(j.verdict, "refus");
        }
        let j = juger_hex(p0, "06", e0, &noyau);
        assert_eq!(j.code, "PREUVE_TYPE_MAL_FORME");
        let j = juger_hex(p0, "0000", e0, &noyau);
        assert_eq!(j.code, "PREUVE_TYPE_OUVERT");
        let j = juger_hex("0000", "0100", "x", &noyau);
        assert_eq!(j.code, "PREUVE_OUVERTE");
        let mauvaise = "0".repeat(64);
        let j = juger_hex(p0, &entrees[0].3, &mauvaise, &noyau);
        assert_eq!(j.code, "PREUVE_EMPREINTE");
    }
}
