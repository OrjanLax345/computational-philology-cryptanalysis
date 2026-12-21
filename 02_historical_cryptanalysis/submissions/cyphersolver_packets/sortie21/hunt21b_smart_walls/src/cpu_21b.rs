// Hunt 21B — Exact CPU reference scorers, Stage-2 Polybius SA, keyword packer & 64-bit dedup
use rayon::prelude::*;
use std::fs;

pub const TG_SIZE: usize = 26 * 26 * 26;
pub const QG_SIZE: usize = 26 * 26 * 26 * 26;

pub const DE_RANK_ORDER: [u8; 25] = [
    4, 13, 8, 17, 18, 0, 19, 3, 7, 20, 11, 6, 2, 14, 12, 22, 5, 1, 10, 25, 21, 15, 9, 23, 16,
]; // E N I R S A T D H U L G C O M W F B K Z V P J X Q

pub fn parse_letters(s: &str) -> Vec<u8> {
    s.bytes()
        .filter_map(|b| {
            let u = b.to_ascii_uppercase();
            if u.is_ascii_uppercase() { Some(u - b'A') } else { None }
        })
        .collect()
}

pub fn parse_adfgx_q(s: &str) -> Vec<u8> {
    s.bytes()
        .filter_map(|b| match b.to_ascii_uppercase() {
            b'A' => Some(0),
            b'D' => Some(1),
            b'F' => Some(2),
            b'G' => Some(3),
            b'X' => Some(4),
            b'?' => Some(5),
            _ => None,
        })
        .collect()
}

pub fn to_ascii(v: &[u8]) -> String {
    v.iter().map(|&x| if x < 26 { (b'A' + x) as char } else { '?' }).collect()
}

pub fn load_f32_bin(path: &str, expected: usize) -> Vec<f32> {
    let bytes = fs::read(path).unwrap_or_else(|e| panic!("read {} failed: {}", path, e));
    assert_eq!(bytes.len(), expected * 4, "bad size for {}", path);
    bytemuck::cast_slice(&bytes).to_vec()
}

pub fn load_i8_bin_packed(path: &str) -> (Vec<i8>, Vec<u32>) {
    let bytes = fs::read(path).unwrap_or_else(|e| panic!("read {} failed: {}", path, e));
    assert_eq!(bytes.len(), TG_SIZE, "bad i8 size for {}", path);
    let vals: Vec<i8> = bytes.iter().map(|&b| b as i8).collect();
    let n_u32 = (TG_SIZE + 3) / 4;
    let mut packed = vec![0u32; n_u32];
    for (i, &b) in bytes.iter().enumerate() {
        packed[i >> 2] |= (b as u32) << ((i & 3) * 8);
    }
    (vals, packed)
}

pub fn quantize_tg_f32_to_i8(tg: &[f32]) -> (Vec<i8>, Vec<u32>, f32, f32) {
    let mut mn = f32::INFINITY;
    let mut mx = f32::NEG_INFINITY;
    for &v in tg {
        if v < mn { mn = v; }
        if v > mx { mx = v; }
    }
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
    for j in 0..k {
        let col = pairs[j].1 as u32;
        out[j >> 2] |= col << ((j & 3) * 8);
    }
    out
}

#[inline]
pub fn hash_packed_ord(ord: &[u32; 6]) -> u64 {
    // Fast splitmix64 avalanche for exact-enough dedup check (we still confirm collisions or store exact [u32;6])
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
    let n = pt.len();
    let rows = n / k;
    let rem = n - rows * k;
    let mut out = Vec::with_capacity(n);
    for &c_u8 in &ord[..k] {
        let c = c_u8 as usize;
        let len = rows + usize::from(c < rem);
        for r in 0..len { out.push(pt[r * k + c]); }
    }
    out
}

pub fn col_dec(ct: &[u8], ord: &[u8], k: usize) -> Vec<u8> {
    let n = ct.len();
    let rows = n / k;
    let rem = n - rows * k;
    let mut cs = [0usize; 24];
    let mut pos = 0usize;
    for &c_u8 in &ord[..k] {
        let c = c_u8 as usize;
        cs[c] = pos;
        pos += rows + usize::from(c < rem);
    }
    let mut out = Vec::with_capacity(n);
    for r in 0..rows {
        for c in 0..k { out.push(ct[cs[c] + r]); }
    }
    for c in 0..rem { out.push(ct[cs[c] + rows]); }
    out
}

pub fn ubchi_dec(ct: &[u8], ord: &[u8], k: usize, mode: u32, n_nulls: usize) -> (Vec<u8>, Vec<u8>) {
    let mid = col_dec(ct, ord, k);
    if mode == 0 { return (mid, Vec::new()); }
    let keep = mid.len().saturating_sub(n_nulls);
    let nulls = mid[keep..].to_vec();
    let pt = col_dec(&mid[..keep], ord, k);
    (pt, nulls)
}

pub fn ubchi_enc_verify(pt: &[u8], nulls: &[u8], ord: &[u8], k: usize, mode: u32) -> Vec<u8> {
    if mode == 0 { return col_enc(pt, ord, k); }
    let mut mid = Vec::with_capacity(pt.len() + nulls.len());
    mid.extend_from_slice(&col_enc(pt, ord, k));
    mid.extend_from_slice(nulls);
    col_enc(&mid, ord, k)
}

pub fn score_tg_i8_cpu(
    msgs: &[Vec<u8>], ord: &[u8], k: usize, mode: u32, n_nulls: usize,
    tg_i8: &[i8], tg_scale: f32, tg_offset: f32,
) -> f32 {
    let mut sum = 0i32;
    let mut cnt = 0u32;
    for m in msgs {
        let (pt, _) = ubchi_dec(m, ord, k, mode, n_nulls);
        if pt.len() >= 3 {
            let mut idx = (pt[0] as usize) * 26 + (pt[1] as usize);
            for &ch in &pt[2..] {
                idx = (idx % 676) * 26 + (ch as usize);
                sum += tg_i8[idx] as i32;
                cnt += 1;
            }
        }
    }
    if cnt == 0 { -10.0 } else { (sum as f32 / cnt as f32) * tg_scale + tg_offset }
}

pub fn max_crib_match(msgs: &[Vec<u8>], crib: &[u8]) -> (usize, usize, usize) {
    // Returns (best_hits, msg_idx, pos)
    let cl = crib.len();
    if cl == 0 { return (0, 0, 0); }
    let mut best = 0usize;
    let mut bm = 0usize;
    let mut bp = 0usize;
    for (mi, pt) in msgs.iter().enumerate() {
        if pt.len() < cl { continue; }
        for p in 0..=(pt.len() - cl) {
            let mut h = 0usize;
            for j in 0..cl {
                if pt[p + j] == crib[j] { h += 1; }
            }
            if h > best { best = h; bm = mi; bp = p; }
        }
    }
    (best, bm, bp)
}

pub fn score_ubchi_crib_cpu(
    msgs: &[Vec<u8>], ord: &[u8], k: usize, mode: u32, n_nulls: usize,
    tg_i8: &[i8], tg_scale: f32, tg_offset: f32,
    crib: &[u8], crib_w: f32, crib_exact_bonus: f32,
) -> (f32, f32, usize) {
    let mut sum = 0i32;
    let mut cnt = 0u32;
    let mut best_hits = 0usize;
    let cl = crib.len();
    for m in msgs {
        let (pt, _) = ubchi_dec(m, ord, k, mode, n_nulls);
        if pt.len() >= 3 {
            let mut idx = (pt[0] as usize) * 26 + (pt[1] as usize);
            for &ch in &pt[2..] {
                idx = (idx % 676) * 26 + (ch as usize);
                sum += tg_i8[idx] as i32;
                cnt += 1;
            }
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
    let bonus = if cl > 0 {
        crib_w * (best_hits as f32 / cl as f32) + if best_hits == cl { crib_exact_bonus } else { 0.0 }
    } else { 0.0 };
    (lm + bonus, lm, best_hits)
}

pub fn score_qg_ubchi(msgs: &[Vec<u8>], ord: &[u8], k: usize, mode: u32, n_nulls: usize, qg: &[f32]) -> f32 {
    let mut sum = 0.0f64;
    let mut cnt = 0usize;
    for m in msgs {
        let (pt, _) = ubchi_dec(m, ord, k, mode, n_nulls);
        if pt.len() >= 4 {
            let mut idx = ((pt[0] as usize) * 26 + pt[1] as usize) * 26 + pt[2] as usize;
            for &ch in &pt[3..] {
                idx = (idx % 17576) * 26 + ch as usize;
                sum += qg[idx] as f64;
                cnt += 1;
            }
        }
    }
    if cnt == 0 { -10.0 } else { (sum / cnt as f64) as f32 }
}

pub fn stage2_ubchi_polish(
    msgs: &[Vec<u8>], k: usize, mode: u32, n_nulls: usize,
    cands: &[(f32, Vec<u8>)], qg: &[f32], crib: &[u8],
) -> (f32, Vec<u8>, Vec<String>, usize, usize, usize) {
    let results: Vec<(f32, Vec<u8>, usize)> = cands
        .par_iter()
        .map(|(_, init_ord)| {
            let mut ord = init_ord.clone();
            let mut best = score_qg_ubchi(msgs, &ord, k, mode, n_nulls, qg);
            let mut improved = true;
            let mut guard = 0;
            while improved && guard < 16 {
                improved = false;
                guard += 1;
                for i in 0..k {
                    for j in (i + 1)..k {
                        ord.swap(i, j);
                        let sc = score_qg_ubchi(msgs, &ord, k, mode, n_nulls, qg);
                        if sc > best + 1e-6 { best = sc; improved = true; } else { ord.swap(i, j); }
                    }
                }
            }
            let pts: Vec<Vec<u8>> = msgs.iter().map(|m| ubchi_dec(m, &ord, k, mode, n_nulls).0).collect();
            let ch = max_crib_match(&pts, crib).0;
            (best, ord, ch)
        })
        .collect();

    // Rank by (exact crib match if crib non-empty, then QG) — also report top pure-QG!
    let best = results
        .into_iter()
        .max_by(|a, b| {
            let ea = (!crib.is_empty() && a.2 == crib.len()) as u8;
            let eb = (!crib.is_empty() && b.2 == crib.len()) as u8;
            ea.cmp(&eb).then_with(|| a.0.partial_cmp(&b.0).unwrap_or(std::cmp::Ordering::Equal))
        })
        .unwrap();

    let mut pts = Vec::new();
    let mut rt_ok = 0usize;
    let mut rt_tot = 0usize;
    for m in msgs {
        let (pt, nl) = ubchi_dec(m, &best.1, k, mode, n_nulls);
        let re = ubchi_enc_verify(&pt, &nl, &best.1, k, mode);
        if re == *m { rt_ok += 1; }
        rt_tot += 1;
        pts.push(to_ascii(&pt));
    }
    (best.0, best.1, pts, best.2, rt_ok, rt_tot)
}

// ---------------------------------------------------------------------------
// ADFGX CPU Reference + Fixed-Square + Polybius SA
// ---------------------------------------------------------------------------

pub fn adfgx_digraphs(msgs: &[Vec<u8>], ord: &[u8], k: usize) -> Vec<Vec<u8>> {
    let mut out = Vec::with_capacity(msgs.len());
    for m in msgs {
        let mid = col_dec(m, ord, k);
        let mut digs = Vec::with_capacity(mid.len() / 2);
        let mut i = 0usize;
        while i + 1 < mid.len() {
            let a = mid[i];
            let b = mid[i + 1];
            if a < 5 && b < 5 { digs.push(a * 5 + b); } else { digs.push(255); }
            i += 2;
        }
        out.push(digs);
    }
    out
}

pub fn score_adfgx_fixed_sq_tg_i8_cpu(
    msgs: &[Vec<u8>], ord: &[u8], k: usize, sq: &[u8; 25],
    tg_i8: &[i8], tg_scale: f32, tg_offset: f32,
) -> f32 {
    let mut sum = 0i32;
    let mut cnt = 0u32;
    for m in msgs {
        let mid = col_dec(m, ord, k);
        let mut run = 0u32;
        let mut p2 = 0usize;
        let mut p1 = 0usize;
        let mut i = 0usize;
        while i + 1 < mid.len() {
            let a = mid[i];
            let b = mid[i + 1];
            if a < 5 && b < 5 {
                let ch = sq[(a * 5 + b) as usize] as usize;
                if run >= 2 {
                    sum += tg_i8[(p2 * 26 + p1) * 26 + ch] as i32;
                    cnt += 1;
                }
                p2 = p1;
                p1 = ch;
                run += 1;
            } else {
                run = 0;
            }
            i += 2;
        }
    }
    if cnt == 0 { -10.0 } else { (sum as f32 / cnt as f32) * tg_scale + tg_offset }
}

pub fn score_adfgx_fixed_sq_qg(msgs: &[Vec<u8>], ord: &[u8], k: usize, sq: &[u8; 25], qg: &[f32]) -> (f32, Vec<String>) {
    let mut sum = 0.0f64;
    let mut cnt = 0usize;
    let mut pts = Vec::with_capacity(msgs.len());
    for m in msgs {
        let mid = col_dec(m, ord, k);
        let mut pt = Vec::with_capacity(mid.len() / 2);
        let mut run = 0usize;
        let mut idx = 0usize;
        let mut i = 0usize;
        while i + 1 < mid.len() {
            let a = mid[i];
            let b = mid[i + 1];
            if a < 5 && b < 5 {
                let ch = sq[(a * 5 + b) as usize];
                pt.push(ch);
                if run < 3 {
                    idx = idx * 26 + ch as usize;
                } else {
                    idx = (idx % 17576) * 26 + ch as usize;
                    sum += qg[idx] as f64;
                    cnt += 1;
                }
                run += 1;
            } else {
                pt.push(255);
                run = 0;
                idx = 0;
            }
            i += 2;
        }
        pts.push(to_ascii(&pt));
    }
    let sc = if cnt == 0 { -10.0 } else { (sum / cnt as f64) as f32 };
    (sc, pts)
}

pub fn stage2_fixed_sq_polish(msgs: &[Vec<u8>], k: usize, sq: &[u8; 25], cands: &[(f32, Vec<u8>)], qg: &[f32]) -> (f32, Vec<u8>, Vec<String>) {
    cands
        .par_iter()
        .map(|(_, init_ord)| {
            let mut ord = init_ord.clone();
            let (mut best, _) = score_adfgx_fixed_sq_qg(msgs, &ord, k, sq, qg);
            let mut improved = true;
            let mut guard = 0;
            while improved && guard < 16 {
                improved = false;
                guard += 1;
                for i in 0..k {
                    for j in (i + 1)..k {
                        ord.swap(i, j);
                        let (sc, _) = score_adfgx_fixed_sq_qg(msgs, &ord, k, sq, qg);
                        if sc > best + 1e-6 { best = sc; improved = true; } else { ord.swap(i, j); }
                    }
                }
            }
            let (fsc, pts) = score_adfgx_fixed_sq_qg(msgs, &ord, k, sq, qg);
            (fsc, ord, pts)
        })
        .max_by(|a, b| a.0.partial_cmp(&b.0).unwrap_or(std::cmp::Ordering::Equal))
        .unwrap()
}

pub fn eval_adfgx_ic_ent(msgs: &[Vec<u8>], ord: &[u8], k: usize, w_ic: f32, w_ent: f32) -> (f32, f32) {
    let mut hist = [0u32; 25];
    let mut tot = 0u32;
    for m in msgs {
        let mid = col_dec(m, ord, k);
        let mut i = 0usize;
        while i + 1 < mid.len() {
            let a = mid[i];
            let b = mid[i + 1];
            if a < 5 && b < 5 { hist[(a * 5 + b) as usize] += 1; tot += 1; }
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
    (w_ic * ic + w_ent * neg_ent, ic)
}

#[inline]
fn xorshift64(s: &mut u64) -> u64 {
    let mut x = *s;
    x ^= x << 13;
    x ^= x >> 7;
    x ^= x << 17;
    *s = x;
    x
}

fn score_dig_qg(digs: &[Vec<u8>], map: &[u8; 25], qg: &[f32]) -> f32 {
    let mut sum = 0.0f32;
    let mut cnt = 0u32;
    for dvec in digs {
        let mut run = 0u32;
        let mut idx = 0usize;
        for &d in dvec {
            if d < 25 {
                let ch = map[d as usize] as usize;
                if run < 3 {
                    idx = idx * 26 + ch;
                } else {
                    idx = (idx % 17576) * 26 + ch;
                    sum += qg[idx];
                    cnt += 1;
                }
                run += 1;
            } else {
                run = 0;
                idx = 0;
            }
        }
    }
    if cnt == 0 { -10.0 } else { sum / cnt as f32 }
}

pub fn solve_polybius_sa_single(digs: &[Vec<u8>], qg: &[f32], seed: u64, restarts: usize, steps: usize) -> (f32, [u8; 25]) {
    let mut hist = [0u32; 25];
    for dv in digs { for &d in dv { if d < 25 { hist[d as usize] += 1; } } }
    let mut by_freq: Vec<(u32, usize)> = (0..25).map(|d| (hist[d], d)).collect();
    by_freq.sort_by(|a, b| b.0.cmp(&a.0));
    let mut freq_map = [0u8; 25];
    for (r, &(_, d)) in by_freq.iter().enumerate() { freq_map[d] = DE_RANK_ORDER[r]; }

    let mut global_best = -1e9f32;
    let mut global_map = freq_map;
    for r in 0..restarts {
        let mut rng = seed ^ ((r as u64 + 1).wrapping_mul(0x9e3779b97f4a7c15u64));
        let mut map = freq_map;
        if r > 0 {
            for _ in 0..10 {
                let a = (xorshift64(&mut rng) % 25) as usize;
                let b = (xorshift64(&mut rng) % 25) as usize;
                map.swap(a, b);
            }
        }
        let mut cur = score_dig_qg(digs, &map, qg);
        let mut best = cur;
        let mut bmap = map;
        let t_max = 0.28f32;
        let t_min = 0.008f32;
        let mult = (t_min / t_max).powf(1.0 / steps.max(1) as f32);
        let mut temp = t_max;
        for _ in 0..steps {
            let a = (xorshift64(&mut rng) % 25) as usize;
            let mut b = (xorshift64(&mut rng) % 25) as usize;
            if a == b { b = (a + 1) % 25; }
            map.swap(a, b);
            let sc = score_dig_qg(digs, &map, qg);
            let diff = sc - cur;
            let u = (xorshift64(&mut rng) >> 40) as f32 / 16777216.0;
            if diff >= 0.0 || u < (diff / temp).exp() {
                cur = sc;
                if sc > best { best = sc; bmap = map; }
            } else {
                map.swap(a, b);
            }
            temp *= mult;
        }
        // Greedy 2-opt finish
        let mut imp = true;
        while imp {
            imp = false;
            for i in 0..25 {
                for j in (i + 1)..25 {
                    bmap.swap(i, j);
                    let sc = score_dig_qg(digs, &bmap, qg);
                    if sc > best + 1e-6 { best = sc; imp = true; } else { bmap.swap(i, j); }
                }
            }
        }
        if best > global_best { global_best = best; global_map = bmap; }
    }
    (global_best, global_map)
}

pub fn decode_digs_ascii(digs: &[Vec<u8>], map: &[u8; 25]) -> Vec<String> {
    digs.iter()
        .map(|dv| {
            dv.iter()
                .map(|&d| if d < 25 { (b'A' + map[d as usize]) as char } else { '?' })
                .collect()
        })
        .collect()
}

pub fn stage2_adfgx_polybius(
    msgs: &[Vec<u8>], k: usize, cands: &[(f32, f32, Vec<u8>)], qg: &[f32],
    seed: u32, restarts: usize, steps: usize,
) -> (f32, f32, Vec<u8>, Vec<String>, [u8; 25]) {
    let best = cands
        .par_iter()
        .enumerate()
        .map(|(idx, &(_sc, ic, ref ord))| {
            let digs = adfgx_digraphs(msgs, ord, k);
            let (q, map) = solve_polybius_sa_single(&digs, qg, seed as u64 ^ (idx as u64 * 1315423911), restarts, steps);
            (q, ic, ord.clone(), digs, map)
        })
        .max_by(|a, b| a.0.partial_cmp(&b.0).unwrap_or(std::cmp::Ordering::Equal))
        .unwrap();
    let pts = decode_digs_ascii(&best.3, &best.4);
    (best.0, best.1, best.2, pts, best.4)
}

pub fn parse_grid_25(grid: &str) -> [u8; 25] {
    let v = parse_letters(grid);
    assert_eq!(v.len(), 25, "grid must have 25 letters: {}", grid);
    let mut sq = [0u8; 25];
    sq.copy_from_slice(&v);
    sq
}

pub fn square_to_str(sq: &[u8; 25]) -> String {
    let mut s = String::with_capacity(29);
    for r in 0..5 {
        if r > 0 { s.push('/'); }
        for c in 0..5 { s.push((b'A' + sq[r * 5 + c]) as char); }
    }
    s
}
