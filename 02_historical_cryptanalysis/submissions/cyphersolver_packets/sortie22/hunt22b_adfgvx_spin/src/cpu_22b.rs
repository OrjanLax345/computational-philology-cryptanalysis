// Hunt 22B — ADFGVX 6x6 (36-symbol) + Open Ubchi/abc CPU Reference & 24t Polybius SA
use rayon::prelude::*;
use std::fs;

pub const TG_SIZE: usize = 26 * 26 * 26;
pub const QG_SIZE: usize = 26 * 26 * 26 * 26;

// Top-26 German letter order followed by digits 0..9 (encoded as 26..35)
pub const DE_RANK_36: [u8; 36] = [
    4, 13, 8, 17, 18, 0, 19, 3, 7, 20, 11, 6, 2, 14, 12, 22, 5, 1, 10, 25, 21, 15, 9, 23, 16, 24,
    26, 27, 28, 29, 30, 31, 32, 33, 34, 35,
];

pub fn parse_letters(s: &str) -> Vec<u8> {
    s.bytes()
        .filter_map(|b| {
            let u = b.to_ascii_uppercase();
            if u.is_ascii_uppercase() { Some(u - b'A') } else { None }
        })
        .collect()
}

pub fn parse_adfgvx_q(s: &str) -> Vec<u8> {
    s.bytes()
        .filter_map(|b| match b.to_ascii_uppercase() {
            b'A' => Some(0),
            b'D' => Some(1),
            b'F' => Some(2),
            b'G' => Some(3),
            b'V' => Some(4),
            b'X' => Some(5),
            b'?' => Some(6),
            _ => None,
        })
        .collect()
}

pub fn parse_sq_36(s: &str) -> [u8; 36] {
    let mut out = [36u8; 36]; // 36 = unknown '?' sentinel
    let mut idx = 0usize;
    for b in s.bytes() {
        let u = b.to_ascii_uppercase();
        let v = if u.is_ascii_uppercase() {
            Some(u - b'A')
        } else if u.is_ascii_digit() {
            Some(26 + (u - b'0'))
        } else if u == b'?' {
            Some(36)
        } else {
            None
        };
        if let Some(code) = v {
            if idx < 36 { out[idx] = code; idx += 1; }
        }
    }
    assert_eq!(idx, 36, "square_36 must have 36 alnum/'?' chars: {}", s);
    out
}

pub fn sym36_char(c: u8) -> char {
    if c < 26 { (b'A' + c) as char }
    else if c < 36 { (b'0' + (c - 26)) as char }
    else { '?' }
}

pub fn to_ascii_letters(v: &[u8]) -> String {
    v.iter().map(|&x| if x < 26 { (b'A' + x) as char } else { '?' }).collect()
}

pub fn load_f32_bin(path: &str, expected: usize) -> Vec<f32> {
    let bytes = fs::read(path).unwrap_or_else(|e| panic!("read {} failed: {}", path, e));
    assert_eq!(bytes.len(), expected * 4);
    bytemuck::cast_slice(&bytes).to_vec()
}

pub fn load_i8_bin_packed(path: &str) -> (Vec<i8>, Vec<u32>) {
    let bytes = fs::read(path).unwrap_or_else(|e| panic!("read {} failed: {}", path, e));
    assert_eq!(bytes.len(), TG_SIZE);
    let vals: Vec<i8> = bytes.iter().map(|&b| b as i8).collect();
    let mut packed = vec![0u32; (TG_SIZE + 3) / 4];
    for (i, &b) in bytes.iter().enumerate() { packed[i >> 2] |= (b as u32) << ((i & 3) * 8); }
    (vals, packed)
}

pub fn quantize_tg_f32_to_i8(tg: &[f32]) -> (Vec<i8>, Vec<u32>, f32, f32) {
    let (mut mn, mut mx) = (f32::INFINITY, f32::NEG_INFINITY);
    for &v in tg { if v < mn { mn = v; } if v > mx { mx = v; } }
    let scale = (mx - mn) / 254.0;
    let offset = 0.5 * (mn + mx);
    let inv = 1.0 / scale.max(1e-9);
    let mut vals = Vec::with_capacity(tg.len());
    let mut packed = vec![0u32; (tg.len() + 3) / 4];
    for (i, &v) in tg.iter().enumerate() {
        let q = ((v - offset) * inv).round().clamp(-127.0, 127.0) as i8;
        vals.push(q);
        packed[i >> 2] |= ((q as u8) as u32) << ((i & 3) * 8);
    }
    (vals, packed, scale, offset)
}

#[inline]
pub fn keyword_to_order(word: &[u8]) -> [u32; 6] {
    let k = word.len().min(24);
    let mut pairs: [(u8, u8); 24] = [(0, 0); 24];
    for i in 0..k { pairs[i] = (word[i], i as u8); }
    pairs[..k].sort_by_key(|&(ch, idx)| (ch, idx));
    let mut out = [0u32; 6];
    for j in 0..k { out[j >> 2] |= (pairs[j].1 as u32) << ((j & 3) * 8); }
    out
}

#[inline]
pub fn hash_packed_ord(ord: &[u32; 6]) -> u64 {
    let mut h = 0x9e3779b97f4a7c15u64;
    for &w in ord {
        h ^= w as u64;
        h = h.wrapping_mul(0xbf58476d1ce4e5b9u64);
        h ^= h >> 27;
        h = h.wrapping_mul(0x94d049bb133111ebu64);
        h ^= h >> 31;
    }
    h
}

pub fn col_enc(pt: &[u8], ord: &[u8], k: usize) -> Vec<u8> {
    let n = pt.len(); let rows = n / k; let rem = n - rows * k;
    let mut out = Vec::with_capacity(n);
    for &c_u8 in &ord[..k] {
        let c = c_u8 as usize; let len = rows + usize::from(c < rem);
        for r in 0..len { out.push(pt[r * k + c]); }
    }
    out
}

pub fn col_dec(ct: &[u8], ord: &[u8], k: usize) -> Vec<u8> {
    let n = ct.len(); let rows = n / k; let rem = n - rows * k;
    let mut cs = [0usize; 24]; let mut pos = 0usize;
    for &c_u8 in &ord[..k] { let c = c_u8 as usize; cs[c] = pos; pos += rows + usize::from(c < rem); }
    let mut out = Vec::with_capacity(n);
    for r in 0..rows { for c in 0..k { out.push(ct[cs[c] + r]); } }
    for c in 0..rem { out.push(ct[cs[c] + rows]); }
    out
}

pub fn adfgvx_digraphs(msgs: &[Vec<u8>], ord: &[u8], k: usize) -> Vec<Vec<u8>> {
    msgs.iter()
        .map(|m| {
            let mid = col_dec(m, ord, k);
            let mut d = Vec::with_capacity(mid.len() / 2);
            let mut i = 0usize;
            while i + 1 < mid.len() {
                if mid[i] < 6 && mid[i + 1] < 6 { d.push(mid[i] * 6 + mid[i + 1]); } else { d.push(255); }
                i += 2;
            }
            d
        })
        .collect()
}

pub fn eval_adfgvx_ic_ent_cpu(msgs: &[Vec<u8>], ord: &[u8], k: usize, w_ic: f32, w_ent: f32) -> (f32, f32, f32) {
    let mut hist = [0u32; 36];
    let mut tot = 0u32;
    for m in msgs {
        let mid = col_dec(m, ord, k);
        let mut i = 0usize;
        while i + 1 < mid.len() {
            if mid[i] < 6 && mid[i + 1] < 6 { hist[(mid[i] * 6 + mid[i + 1]) as usize] += 1; tot += 1; }
            i += 2;
        }
    }
    let ic = if tot > 1 {
        let s: u32 = hist.iter().map(|&h| h * h.saturating_sub(1)).sum();
        s as f32 / (tot as f32 * (tot as f32 - 1.0))
    } else { 0.0 };
    let mut neg_ent = 0.0f32;
    if w_ent > 0.0 && tot > 0 {
        let inv = 1.0 / tot as f32;
        let mut ent = 0.0f32;
        for &h in &hist { if h > 0 { let p = h as f32 * inv; ent -= p * p.ln(); } }
        neg_ent = -ent;
    }
    (w_ic * ic + w_ent * neg_ent, ic, neg_ent)
}

pub fn eval_adfgvx_fixed_sq_tg_i8_cpu(
    msgs: &[Vec<u8>], ord: &[u8], k: usize, sq: &[u8; 36],
    tg_i8: &[i8], tg_scale: f32, tg_offset: f32,
) -> f32 {
    let mut sum = 0i32; let mut cnt = 0u32; let mut n_bad = 0u32; let mut n_tot = 0u32;
    for m in msgs {
        let mid = col_dec(m, ord, k);
        let mut run = 0u32; let mut p2 = 0usize; let mut p1 = 0usize; let mut i = 0usize;
        while i + 1 < mid.len() {
            if mid[i] < 6 && mid[i + 1] < 6 {
                let ch = sq[(mid[i] * 6 + mid[i + 1]) as usize] as usize;
                n_tot += 1;
                if ch < 26 {
                    if run >= 2 { sum += tg_i8[(p2 * 26 + p1) * 26 + ch] as i32; cnt += 1; }
                    p2 = p1; p1 = ch; run += 1;
                } else { n_bad += 1; run = 0; }
            } else { run = 0; }
            i += 2;
        }
    }
    if cnt == 0 { -10.0 }
    else {
        let tg = (sum as f32 / cnt as f32) * tg_scale + tg_offset;
        let bf = n_bad as f32 / n_tot.max(1) as f32;
        tg - 3.5 * bf
    }
}

pub fn score_adfgvx_fixed_sq_qg(msgs: &[Vec<u8>], ord: &[u8], k: usize, sq: &[u8; 36], qg: &[f32]) -> (f32, Vec<String>) {
    let mut sum = 0.0f64; let mut cnt = 0usize; let mut n_bad = 0usize; let mut n_tot = 0usize;
    let mut pts = Vec::with_capacity(msgs.len());
    for m in msgs {
        let mid = col_dec(m, ord, k);
        let mut pt = String::with_capacity(mid.len() / 2);
        let mut run = 0usize; let mut idx = 0usize; let mut i = 0usize;
        while i + 1 < mid.len() {
            if mid[i] < 6 && mid[i + 1] < 6 {
                let ch = sq[(mid[i] * 6 + mid[i + 1]) as usize];
                pt.push(sym36_char(ch));
                n_tot += 1;
                if ch < 26 {
                    if run < 3 { idx = idx * 26 + ch as usize; }
                    else { idx = (idx % 17576) * 26 + ch as usize; sum += qg[idx] as f64; cnt += 1; }
                    run += 1;
                } else { n_bad += 1; run = 0; idx = 0; }
            } else { pt.push('?'); run = 0; idx = 0; }
            i += 2;
        }
        pts.push(pt);
    }
    if cnt == 0 { (-10.0, pts) }
    else {
        let q = (sum / cnt as f64) as f32;
        let bf = n_bad as f32 / n_tot.max(1) as f32;
        (q - 3.5 * bf, pts)
    }
}

pub fn stage2_fixed_sq_36_polish(msgs: &[Vec<u8>], k: usize, sq: &[u8; 36], cands: &[(f32, Vec<u8>)], qg: &[f32]) -> (f32, Vec<u8>, Vec<String>) {
    cands
        .par_iter()
        .map(|(_, init_ord)| {
            let mut ord = init_ord.clone();
            let (mut best, _) = score_adfgvx_fixed_sq_qg(msgs, &ord, k, sq, qg);
            let mut imp = true; let mut g = 0;
            while imp && g < 16 {
                imp = false; g += 1;
                for i in 0..k { for j in (i + 1)..k {
                    ord.swap(i, j);
                    let (sc, _) = score_adfgvx_fixed_sq_qg(msgs, &ord, k, sq, qg);
                    if sc > best + 1e-6 { best = sc; imp = true; } else { ord.swap(i, j); }
                }}
            }
            let (fsc, pts) = score_adfgvx_fixed_sq_qg(msgs, &ord, k, sq, qg);
            (fsc, ord, pts)
        })
        .max_by(|a, b| a.0.partial_cmp(&b.0).unwrap_or(std::cmp::Ordering::Equal))
        .unwrap()
}

#[inline]
fn xorshift64(s: &mut u64) -> u64 {
    let mut x = *s; x ^= x << 13; x ^= x >> 7; x ^= x << 17; *s = x; x
}

// Score 36-symbol Polybius mapping: real German quadgrams ONLY counted in denominator
// (zero free warmup 0.0 cheating!), plus strong digit-break penalty so frequent letters
// never hide inside digit slots!
fn score_dig36_qg(digs: &[Vec<u8>], map: &[u8; 36], qg: &[f32]) -> f32 {
    let mut sum = 0.0f32;
    let mut cnt = 0u32;
    let mut digits = 0u32;
    let mut tot = 0u32;
    for dv in digs {
        let mut run = 0u32;
        let mut idx = 0usize;
        for &d in dv {
            if d < 36 {
                tot += 1;
                let ch = map[d as usize];
                if ch < 26 {
                    if run < 3 { idx = idx * 26 + ch as usize; }
                    else { idx = (idx % 17576) * 26 + ch as usize; sum += qg[idx]; cnt += 1; }
                    run += 1;
                } else {
                    digits += 1;
                    run = 0; idx = 0;
                }
            } else { run = 0; idx = 0; }
        }
    }
    if cnt < 4 { -10.0 }
    else {
        let q = sum / cnt as f32;
        let df = digits as f32 / tot.max(1) as f32;
        // Mild natural digit allowance ~0.08; strong penalty beyond!
        q - 2.5 * df - 4.0 * (df - 0.12).max(0.0)
    }
}

pub fn solve_polybius36_sa(digs: &[Vec<u8>], qg: &[f32], seed: u64, restarts: usize, steps: usize) -> (f32, [u8; 36]) {
    let mut hist = [0u32; 36];
    for dv in digs { for &d in dv { if d < 36 { hist[d as usize] += 1; } } }
    let mut by_freq: Vec<(u32, usize)> = (0..36).map(|d| (hist[d], d)).collect();
    by_freq.sort_by(|a, b| b.0.cmp(&a.0));
    let mut freq_map = [0u8; 36];
    for (r, &(_, d)) in by_freq.iter().enumerate() { freq_map[d] = DE_RANK_36[r]; }

    let mut global_best = -1e9f32;
    let mut global_map = freq_map;
    for r in 0..restarts {
        let mut rng = seed ^ ((r as u64 + 1).wrapping_mul(0x9e3779b97f4a7c15u64));
        let mut map = freq_map;
        if r > 0 {
            for _ in 0..12 {
                let a = (xorshift64(&mut rng) % 36) as usize;
                let b = (xorshift64(&mut rng) % 36) as usize;
                map.swap(a, b);
            }
        }
        let mut cur = score_dig36_qg(digs, &map, qg);
        let mut best = cur;
        let mut bmap = map;
        let (t_max, t_min) = (0.30f32, 0.008f32);
        let mult = (t_min / t_max).powf(1.0 / steps.max(1) as f32);
        let mut temp = t_max;
        for _ in 0..steps {
            let a = (xorshift64(&mut rng) % 36) as usize;
            let mut b = (xorshift64(&mut rng) % 36) as usize;
            if a == b { b = (a + 1) % 36; }
            map.swap(a, b);
            let sc = score_dig36_qg(digs, &map, qg);
            let diff = sc - cur;
            let u = (xorshift64(&mut rng) >> 40) as f32 / 16777216.0;
            if diff >= 0.0 || u < (diff / temp).exp() {
                cur = sc;
                if sc > best { best = sc; bmap = map; }
            } else { map.swap(a, b); }
            temp *= mult;
        }
        let mut imp = true;
        while imp {
            imp = false;
            for i in 0..36 { for j in (i + 1)..36 {
                bmap.swap(i, j);
                let sc = score_dig36_qg(digs, &bmap, qg);
                if sc > best + 1e-6 { best = sc; imp = true; } else { bmap.swap(i, j); }
            }}
        }
        if best > global_best { global_best = best; global_map = bmap; }
    }
    (global_best, global_map)
}

pub fn decode_digs36_ascii(digs: &[Vec<u8>], map: &[u8; 36]) -> Vec<String> {
    digs.iter()
        .map(|dv| dv.iter().map(|&d| if d < 36 { sym36_char(map[d as usize]) } else { '?' }).collect())
        .collect()
}

pub fn stage2_adfgvx_polybius(
    msgs: &[Vec<u8>], k: usize, cands: &[(f32, f32, Vec<u8>)], qg: &[f32],
    seed: u32, restarts: usize, steps: usize,
) -> (f32, f32, Vec<u8>, Vec<String>, [u8; 36]) {
    let best = cands
        .par_iter()
        .enumerate()
        .map(|(idx, &(_sc, ic, ref ord))| {
            let digs = adfgvx_digraphs(msgs, ord, k);
            let (q, map) = solve_polybius36_sa(&digs, qg, seed as u64 ^ (idx as u64 * 1315423911), restarts, steps);
            (q, ic, ord.clone(), digs, map)
        })
        .max_by(|a, b| a.0.partial_cmp(&b.0).unwrap_or(std::cmp::Ordering::Equal))
        .unwrap();
    let pts = decode_digs36_ascii(&best.3, &best.4);
    (best.0, best.1, best.2, pts, best.4)
}

// ---------------------------------------------------------------------------
// Open Ubchi / abc / Transposition CPU Reference
// ---------------------------------------------------------------------------

pub fn ubchi_dec(ct: &[u8], ord: &[u8], k: usize, mode: u32, n_nulls: usize) -> (Vec<u8>, Vec<u8>) {
    let mid = col_dec(ct, ord, k);
    if mode == 0 { return (mid, Vec::new()); }
    let keep = mid.len().saturating_sub(n_nulls);
    (col_dec(&mid[..keep], ord, k), mid[keep..].to_vec())
}

pub fn ubchi_enc_verify(pt: &[u8], nulls: &[u8], ord: &[u8], k: usize, mode: u32) -> Vec<u8> {
    if mode == 0 { return col_enc(pt, ord, k); }
    let mut mid = Vec::with_capacity(pt.len() + nulls.len());
    mid.extend_from_slice(&col_enc(pt, ord, k));
    mid.extend_from_slice(nulls);
    col_enc(&mid, ord, k)
}

pub fn score_ubchi_crib_cpu(
    msgs: &[Vec<u8>], ord: &[u8], k: usize, mode: u32, n_nulls: usize,
    tg_i8: &[i8], tg_scale: f32, tg_offset: f32, crib: &[u8], crib_w: f32, crib_exact_bonus: f32,
) -> (f32, f32, usize) {
    let mut sum = 0i32; let mut cnt = 0u32; let mut best_hits = 0usize; let cl = crib.len();
    for m in msgs {
        let (pt, _) = ubchi_dec(m, ord, k, mode, n_nulls);
        if pt.len() >= 3 {
            let mut idx = pt[0] as usize * 26 + pt[1] as usize;
            for &ch in &pt[2..] { idx = (idx % 676) * 26 + ch as usize; sum += tg_i8[idx] as i32; cnt += 1; }
        }
        if cl > 0 && pt.len() >= cl {
            for p in 0..=(pt.len() - cl) {
                let mut h = 0usize;
                for j in 0..cl { if pt[p + j] == crib[j] { h += 1; } }
                if h > best_hits { best_hits = h; }
            }
        }
    }
    let lm = if cnt == 0 { -10.0 } else { (sum as f32 / cnt as f32) * tg_scale + tg_offset };
    let bonus = if cl > 0 { crib_w * (best_hits as f32 / cl as f32) + if best_hits == cl { crib_exact_bonus } else { 0.0 } } else { 0.0 };
    (lm + bonus, lm, best_hits)
}

pub fn score_qg_ubchi(msgs: &[Vec<u8>], ord: &[u8], k: usize, mode: u32, n_nulls: usize, qg: &[f32]) -> f32 {
    let mut sum = 0.0f64; let mut cnt = 0usize;
    for m in msgs {
        let (pt, _) = ubchi_dec(m, ord, k, mode, n_nulls);
        if pt.len() >= 4 {
            let mut idx = ((pt[0] as usize) * 26 + pt[1] as usize) * 26 + pt[2] as usize;
            for &ch in &pt[3..] { idx = (idx % 17576) * 26 + ch as usize; sum += qg[idx] as f64; cnt += 1; }
        }
    }
    if cnt == 0 { -10.0 } else { (sum / cnt as f64) as f32 }
}

pub fn stage2_ubchi_polish(
    msgs: &[Vec<u8>], k: usize, mode: u32, n_nulls: usize, cands: &[(f32, Vec<u8>)], qg: &[f32],
) -> (f32, Vec<u8>, Vec<String>, usize, usize) {
    let best = cands
        .par_iter()
        .map(|(_, init_ord)| {
            let mut ord = init_ord.clone();
            let mut b = score_qg_ubchi(msgs, &ord, k, mode, n_nulls, qg);
            let mut imp = true; let mut g = 0;
            while imp && g < 16 {
                imp = false; g += 1;
                for i in 0..k { for j in (i + 1)..k {
                    ord.swap(i, j);
                    let sc = score_qg_ubchi(msgs, &ord, k, mode, n_nulls, qg);
                    if sc > b + 1e-6 { b = sc; imp = true; } else { ord.swap(i, j); }
                }}
            }
            (b, ord)
        })
        .max_by(|a, b| a.0.partial_cmp(&b.0).unwrap_or(std::cmp::Ordering::Equal))
        .unwrap();
    let mut pts = Vec::new(); let mut rt_ok = 0usize; let mut rt_tot = 0usize;
    for m in msgs {
        let (pt, nl) = ubchi_dec(m, &best.1, k, mode, n_nulls);
        if ubchi_enc_verify(&pt, &nl, &best.1, k, mode) == *m { rt_ok += 1; }
        rt_tot += 1;
        pts.push(to_ascii_letters(&pt));
    }
    (best.0, best.1, pts, rt_ok, rt_tot)
}
