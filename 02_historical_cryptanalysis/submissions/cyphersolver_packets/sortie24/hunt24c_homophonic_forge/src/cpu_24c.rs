// Hunt 24C — Exact CPU Reference Scorers, 24t Stage-2 Quadgram Polish & 10,000-Trial MC Verifier
use rayon::prelude::*;
use std::fs;

pub const TG_SIZE: usize = 26 * 26 * 26;
pub const QG_SIZE: usize = 26 * 26 * 26 * 26;
pub const CH_NULL: u8 = 26;
pub const CH_MASK: u8 = 27;

pub fn parse_letters_26(s: &str, is_24: bool) -> Vec<u8> {
    s.bytes().filter_map(|b| {
        let u = b.to_ascii_uppercase();
        if !u.is_ascii_uppercase() { return None; }
        let mut c = u - b'A';
        if is_24 { if c == 9 { c = 8; } else if c == 21 { c = 20; } }
        Some(c)
    }).collect()
}

pub fn to_ascii_opt(v: &[u8]) -> String {
    v.iter().map(|&c| if c < 26 { (b'A' + c) as char } else if c == CH_NULL { '.' } else { '?' }).collect()
}

pub fn load_f32_bin(path: &str, expected: usize) -> Vec<f32> {
    let b = fs::read(path).unwrap_or_else(|e| panic!("read {} failed: {}", path, e));
    assert_eq!(b.len(), expected * 4, "bad f32 size for {}", path);
    bytemuck::cast_slice(&b).to_vec()
}

pub fn load_i8_bin_packed(path: &str) -> (Vec<i8>, Vec<u32>) {
    let b = fs::read(path).unwrap_or_else(|e| panic!("read {} failed: {}", path, e));
    assert_eq!(b.len(), TG_SIZE, "bad i8 size for {}", path);
    let vals: Vec<i8> = b.iter().map(|&x| x as i8).collect();
    let mut pk = vec![0u32; (TG_SIZE + 3) / 4];
    for (i, &x) in b.iter().enumerate() { pk[i >> 2] |= (x as u32) << ((i & 3) * 8); }
    (vals, pk)
}

#[inline]
fn xorshift64(s: &mut u64) -> u64 { let mut x = *s; x ^= x << 13; x ^= x >> 7; x ^= x << 17; *s = x; x }

pub fn score_qg_stream(pt: &[u8], qg: &[f32]) -> f32 {
    let mut sum = 0.0f64; let mut cnt = 0usize; let mut run = 0usize; let mut idx = 0usize;
    for &c in pt {
        if c < 26 {
            if run < 3 { idx = idx * 26 + c as usize; }
            else { idx = (idx % 17576) * 26 + c as usize; sum += qg[idx] as f64; cnt += 1; }
            run += 1;
        } else if c == CH_NULL {
            // Skip nulls smoothly!
        } else {
            run = 0; idx = 0;
        }
    }
    if cnt == 0 { -10.0 } else { (sum / cnt as f64) as f32 }
}

pub fn score_hom_tg_i8_cpu(tokens: &[u32], map: &[u8], n_sym: usize, tg_i8: &[i8], sc: f32, off: f32) -> f32 {
    let mut sum = 0i32; let mut cnt = 0u32; let mut run = 0u32; let mut p2 = 0usize; let mut p1 = 0usize;
    for &t in tokens {
        if (t as usize) >= n_sym { run = 0; }
        else {
            let ch = map[t as usize];
            if ch < 26 {
                if run >= 2 { sum += tg_i8[(p2 * 26 + p1) * 26 + ch as usize] as i32; cnt += 1; }
                p2 = p1; p1 = ch as usize; run += 1;
            } else if ch == CH_NULL { } else { run = 0; }
        }
    }
    if cnt == 0 { -10.0 } else { (sum as f32 / cnt as f32) * sc + off }
}

pub fn decode_hom(tokens: &[u32], map: &[u8], n_sym: usize) -> Vec<u8> {
    tokens.iter().map(|&t| if (t as usize) >= n_sym { 255 } else { map[t as usize] }).collect()
}

pub fn uni_kl_log10(pt: &[u8], uni_p: &[f32; 26]) -> f32 {
    let mut cnt = [0u32; 26];
    let mut tot = 0u32;
    for &c in pt {
        if c < 26 { cnt[c as usize] += 1; tot += 1; }
    }
    if tot == 0 { return 0.0; }
    let inv = 1.0f64 / tot as f64;
    let inv_ln10 = 1.0f64 / std::f64::consts::LN_10;
    let mut kl = 0.0f64;
    for c in 0..26 {
        if cnt[c] > 0 {
            let q = cnt[c] as f64 * inv;
            let p = (uni_p[c] as f64).max(1e-4);
            kl += q * (q / p).ln() * inv_ln10;
        }
    }
    kl.max(0.0) as f32
}

pub fn stage2_hom_qg_polish(
    tokens: &[u32], n_sym: usize, sym_fixed: &[u32], is_24: bool, allow_null: bool,
    w_null_pen: f32, max_null_frac: f32, w_kl: f32, uni_p: &[f32; 26], cands: &[(f32, Vec<u8>)], qg: &[f32],
) -> (f32, Vec<u8>, Vec<u8>) {
    let alpha: Vec<u8> = (0u8..26).filter(|&c| !is_24 || (c != 9 && c != 21)).collect();
    let score_fn = |mp: &[u8]| -> f32 {
        let pt = decode_hom(tokens, mp, n_sym);
        let q = score_qg_stream(&pt, qg);
        let mut sc = if w_kl > 0.0 { q - w_kl * uni_kl_log10(&pt, uni_p) } else { q };
        if allow_null {
            let n_null = pt.iter().filter(|&&c| c == CH_NULL).count();
            let n_let = pt.iter().filter(|&&c| c < 26).count();
            let nf = n_null as f32 / (n_null + n_let).max(1) as f32;
            sc -= w_null_pen * (nf - max_null_frac).max(0.0);
        }
        sc
    };
    cands.par_iter().map(|(_, init_m)| {
        let mut mp = init_m.clone();
        let mut best = score_fn(&mp);
        let mut imp = true; let mut g = 0;
        while imp && g < 10 {
            imp = false; g += 1;
            for s in 0..n_sym {
                if sym_fixed[s] != 0 { continue; }
                let orig = mp[s]; let mut bv = orig;
                for &ch in &alpha {
                    if ch == orig { continue; }
                    mp[s] = ch; let sc = score_fn(&mp);
                    if sc > best + 1e-6 { best = sc; bv = ch; imp = true; }
                }
                if allow_null && orig != CH_NULL {
                    mp[s] = CH_NULL; let sc = score_fn(&mp);
                    if sc > best + 1e-6 { best = sc; bv = CH_NULL; imp = true; }
                }
                mp[s] = bv;
            }
        }
        let pt = decode_hom(tokens, &mp, n_sym);
        let raw_qg = score_qg_stream(&pt, qg);
        (best, raw_qg, mp, pt)
    }).max_by(|a, b| a.0.partial_cmp(&b.0).unwrap_or(std::cmp::Ordering::Equal)).map(|(_, r, m, p)| (r, m, p)).unwrap()
}

pub fn mc_verify_hom(tokens: &[u32], map: &[u8], sym_fixed: &[u32], n_sym: usize, qg: &[f32], n_trials: usize, seed: u64) -> (f32, f32, usize) {
    let real_qg = score_qg_stream(&decode_hom(tokens, map, n_sym), qg);
    let mut sum = 0.0f64; let mut sum2 = 0.0f64; let mut beats = 0usize;
    let mut rng = seed;
    let mut perm: Vec<u8> = map.to_vec();
    let free: Vec<usize> = (0..n_sym).filter(|&s| sym_fixed[s] == 0 && map[s] < 26).collect();
    if free.len() < 2 { return (real_qg, 0.0, n_trials); }
    for _ in 0..n_trials {
        for i in (1..free.len()).rev() {
            let j = (xorshift64(&mut rng) as usize) % (i + 1);
            perm.swap(free[i], free[j]);
        }
        let q = score_qg_stream(&decode_hom(tokens, &perm, n_sym), qg) as f64;
        if q >= real_qg as f64 { beats += 1; }
        sum += q; sum2 += q * q;
    }
    let mu = sum / n_trials as f64;
    let var = (sum2 / n_trials as f64 - mu * mu).max(1e-9);
    let z = ((real_qg as f64 - mu) / var.sqrt()) as f32;
    (real_qg, z, beats)
}

// --- Polygraphic (Playfair + Bifid) CPU reference ---
pub fn playfair_dec(ct: &[u8], sq: &[u8; 25]) -> Vec<u8> {
    let mut inv = [0usize; 26];
    for (i, &c) in sq.iter().enumerate() { inv[c as usize] = i; }
    inv[9] = inv[8];
    let mut out = Vec::with_capacity(ct.len());
    let mut i = 0;
    while i + 1 < ct.len() {
        let pa = inv[ct[i] as usize]; let pb = inv[ct[i + 1] as usize];
        let (ra, ca, rb, cb) = (pa / 5, pa % 5, pb / 5, pb % 5);
        if ra == rb { out.push(sq[ra * 5 + (ca + 4) % 5]); out.push(sq[rb * 5 + (cb + 4) % 5]); }
        else if ca == cb { out.push(sq[((ra + 4) % 5) * 5 + ca]); out.push(sq[((rb + 4) % 5) * 5 + cb]); }
        else { out.push(sq[ra * 5 + cb]); out.push(sq[rb * 5 + ca]); }
        i += 2;
    }
    out
}

pub fn playfair_enc(pt: &[u8], sq: &[u8; 25]) -> Vec<u8> {
    let mut inv = [0usize; 26];
    for (i, &c) in sq.iter().enumerate() { inv[c as usize] = i; }
    inv[9] = inv[8];
    let mut out = Vec::with_capacity(pt.len());
    let mut i = 0;
    while i + 1 < pt.len() {
        let pa = inv[pt[i] as usize]; let pb = inv[pt[i + 1] as usize];
        let (ra, ca, rb, cb) = (pa / 5, pa % 5, pb / 5, pb % 5);
        if ra == rb { out.push(sq[ra * 5 + (ca + 1) % 5]); out.push(sq[rb * 5 + (cb + 1) % 5]); }
        else if ca == cb { out.push(sq[((ra + 1) % 5) * 5 + ca]); out.push(sq[((rb + 1) % 5) * 5 + cb]); }
        else { out.push(sq[ra * 5 + cb]); out.push(sq[rb * 5 + ca]); }
        i += 2;
    }
    out
}

pub fn bifid_dec(ct: &[u8], sq: &[u8; 25], period: usize) -> Vec<u8> {
    let mut inv = [0usize; 26];
    for (i, &c) in sq.iter().enumerate() { inv[c as usize] = i; }
    inv[9] = inv[8];
    let per = if period == 0 || period > ct.len() { ct.len() } else { period };
    let mut out = Vec::with_capacity(ct.len());
    let mut off = 0;
    while off < ct.len() {
        let bl = (ct.len() - off).min(per);
        let mut coords = Vec::with_capacity(bl * 2);
        for j in 0..bl { let p = inv[ct[off + j] as usize]; coords.push(p / 5); coords.push(p % 5); }
        for j in 0..bl { out.push(sq[coords[j] * 5 + coords[bl + j]]); }
        off += bl;
    }
    out
}

pub fn bifid_enc(pt: &[u8], sq: &[u8; 25], period: usize) -> Vec<u8> {
    let mut inv = [0usize; 26];
    for (i, &c) in sq.iter().enumerate() { inv[c as usize] = i; }
    inv[9] = inv[8];
    let per = if period == 0 || period > pt.len() { pt.len() } else { period };
    let mut out = Vec::with_capacity(pt.len());
    let mut off = 0;
    while off < pt.len() {
        let bl = (pt.len() - off).min(per);
        let mut rows = Vec::with_capacity(bl); let mut cols = Vec::with_capacity(bl);
        for j in 0..bl { let p = inv[pt[off + j] as usize]; rows.push(p / 5); cols.push(p % 5); }
        let mut stream = rows; stream.extend(cols);
        for j in 0..bl { out.push(sq[stream[2 * j] * 5 + stream[2 * j + 1]]); }
        off += bl;
    }
    out
}

pub fn stage2_pg_qg(ct: &[u8], mode: u32, period: usize, cands: &[(f32, [u8; 25])], qg: &[f32]) -> (f32, [u8; 25], Vec<u8>) {
    let dec = |sq: &[u8; 25]| if mode == 0 { playfair_dec(ct, sq) } else { bifid_dec(ct, sq, period) };
    cands.par_iter().map(|(_, init_sq)| {
        let mut sq = *init_sq;
        let mut best = score_qg_stream(&dec(&sq), qg);
        let mut imp = true; let mut g = 0;
        while imp && g < 6 {
            imp = false; g += 1;
            for i in 0..25 { for j in (i + 1)..25 {
                sq.swap(i, j); let sc = score_qg_stream(&dec(&sq), qg);
                if sc > best + 1e-6 { best = sc; imp = true; } else { sq.swap(i, j); }
            }}
        }
        let pt = dec(&sq); (best, sq, pt)
    }).max_by(|a, b| a.0.partial_cmp(&b.0).unwrap_or(std::cmp::Ordering::Equal)).unwrap()
}

// --- Polyalphabetic (Vigenere / Beaufort / Autokey / Quagmire III) CPU reference ---
pub fn polyalpha_dec(ct: &[u8], mode: u32, key: &[u8], alpha: &[u8; 26]) -> Vec<u8> {
    let kl = key.len();
    let mut inv_a = [0usize; 26];
    for (i, &c) in alpha.iter().enumerate() { inv_a[c as usize] = i; }
    let mut out = Vec::with_capacity(ct.len());
    for (i, &c) in ct.iter().enumerate() {
        let ch = match mode {
            0 => (c + 26 - key[i % kl]) % 26,
            1 => (key[i % kl] + 26 - c) % 26,
            2 => { let kv = if i < kl { key[i] } else { out[i - kl] }; (c + 26 - kv) % 26 }
            _ => alpha[(inv_a[c as usize] + 26 - key[i % kl] as usize) % 26],
        };
        out.push(ch);
    }
    out
}

pub fn stage2_pa_qg(ct: &[u8], mode: u32, kl: usize, cands: &[(f32, Vec<u8>, [u8; 26])], qg: &[f32]) -> (f32, Vec<u8>, [u8; 26], Vec<u8>) {
    cands.par_iter().map(|(_, init_k, init_a)| {
        let mut key = init_k.clone(); let mut al = *init_a;
        let mut best = score_qg_stream(&polyalpha_dec(ct, mode, &key, &al), qg);
        for _ in 0..4 {
            for p in 0..kl {
                let mut bv = key[p];
                for v in 0..26u8 {
                    key[p] = v; let sc = score_qg_stream(&polyalpha_dec(ct, mode, &key, &al), qg);
                    if sc > best + 1e-6 { best = sc; bv = v; }
                }
                key[p] = bv;
            }
            if mode == 3 {
                for i in 0..26 { for j in (i + 1)..26 {
                    al.swap(i, j); let sc = score_qg_stream(&polyalpha_dec(ct, mode, &key, &al), qg);
                    if sc > best + 1e-6 { best = sc; } else { al.swap(i, j); }
                }}
            }
        }
        let pt = polyalpha_dec(ct, mode, &key, &al);
        (best, key, al, pt)
    }).max_by(|a, b| a.0.partial_cmp(&b.0).unwrap_or(std::cmp::Ordering::Equal)).unwrap()
}

pub fn mc_verify_letters(pt: &[u8], qg: &[f32], n_trials: usize, seed: u64) -> (f32, f32, usize) {
    let real_qg = score_qg_stream(pt, qg);
    let mut sum = 0.0f64; let mut sum2 = 0.0f64; let mut beats = 0usize;
    let mut rng = seed; let mut buf = pt.to_vec();
    for _ in 0..n_trials {
        for i in (1..buf.len()).rev() {
            let j = (xorshift64(&mut rng) as usize) % (i + 1); buf.swap(i, j);
        }
        let q = score_qg_stream(&buf, qg) as f64;
        if q >= real_qg as f64 { beats += 1; }
        sum += q; sum2 += q * q;
    }
    let mu = sum / n_trials as f64;
    let var = (sum2 / n_trials as f64 - mu * mu).max(1e-9);
    (real_qg, ((real_qg as f64 - mu) / var.sqrt()) as f32, beats)
}
