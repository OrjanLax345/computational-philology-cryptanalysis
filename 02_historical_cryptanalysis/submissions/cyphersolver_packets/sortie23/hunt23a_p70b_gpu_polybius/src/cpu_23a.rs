// Hunt 23A — CPU Reference, Quadgram Stage-3 Polish, Permutation Distance
use rayon::prelude::*;
use std::fs;

pub const TG_SIZE: usize = 26 * 26 * 26;
pub const QG_SIZE: usize = 26 * 26 * 26 * 26;
pub const DE_RANK_ORDER: [u8; 25] = [
    4, 13, 8, 17, 18, 0, 19, 3, 7, 20, 11, 6, 2, 14, 12, 22, 5, 1, 10, 25, 21, 15, 9, 23, 16,
];

pub fn parse_adfgx_q(s: &str) -> Vec<u8> {
    s.bytes().filter_map(|b| match b.to_ascii_uppercase() {
        b'A' => Some(0), b'D' => Some(1), b'F' => Some(2), b'G' => Some(3), b'X' => Some(4), b'?' => Some(5), _ => None,
    }).collect()
}

pub fn load_f32_bin(path: &str, expected: usize) -> Vec<f32> {
    let b = fs::read(path).unwrap_or_else(|e| panic!("read {} failed: {}", path, e));
    assert_eq!(b.len(), expected * 4);
    bytemuck::cast_slice(&b).to_vec()
}

pub fn load_i8_bin_packed(path: &str) -> (Vec<i8>, Vec<u32>) {
    let b = fs::read(path).unwrap_or_else(|e| panic!("read {} failed: {}", path, e));
    assert_eq!(b.len(), TG_SIZE);
    let vals: Vec<i8> = b.iter().map(|&x| x as i8).collect();
    let mut pk = vec![0u32; (TG_SIZE + 3) / 4];
    for (i, &x) in b.iter().enumerate() { pk[i >> 2] |= (x as u32) << ((i & 3) * 8); }
    (vals, pk)
}

#[inline]
pub fn pack_ord(ord: &[u8]) -> [u32; 6] {
    let mut out = [0u32; 6];
    for (i, &v) in ord.iter().take(24).enumerate() { out[i >> 2] |= (v as u32) << ((i & 3) * 8); }
    out
}

#[inline]
pub fn unpack_ord(p: &[u32; 6], k: usize) -> Vec<u8> {
    (0..k).map(|i| ((p[i >> 2] >> ((i & 3) * 8)) & 0xff) as u8).collect()
}

#[inline]
pub fn hash_ord(p: &[u32; 6]) -> u64 {
    let mut h = 0x9e3779b97f4a7c15u64;
    for &w in p {
        h ^= w as u64; h = h.wrapping_mul(0xbf58476d1ce4e5b9); h ^= h >> 27;
        h = h.wrapping_mul(0x94d049bb133111eb); h ^= h >> 31;
    }
    h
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

pub fn adfgx_digraphs(msgs: &[Vec<u8>], ord: &[u8], k: usize) -> Vec<Vec<u8>> {
    msgs.iter().map(|m| {
        let mid = col_dec(m, ord, k);
        let mut d = Vec::with_capacity(mid.len() / 2);
        let mut i = 0;
        while i + 1 < mid.len() {
            if mid[i] < 5 && mid[i + 1] < 5 { d.push(mid[i] * 5 + mid[i + 1]); } else { d.push(255); }
            i += 2;
        }
        d
    }).collect()
}

pub fn min_hamming_to_true(cands: &[[u32; 6]], k: usize, true_ord: &[u8]) -> (usize, Option<usize>) {
    let mut best = k;
    let mut exact_idx = None;
    for (idx, p) in cands.iter().enumerate() {
        let o = unpack_ord(p, k);
        let d = o.iter().zip(true_ord.iter()).filter(|&(a, b)| a != b).count();
        if d < best { best = d; }
        if d == 0 && exact_idx.is_none() { exact_idx = Some(idx); }
    }
    (best, exact_idx)
}

#[inline]
fn xorshift64(s: &mut u64) -> u64 { let mut x = *s; x ^= x << 13; x ^= x >> 7; x ^= x << 17; *s = x; x }

fn score_dig_qg(digs: &[Vec<u8>], map: &[u8; 25], qg: &[f32]) -> f32 {
    let mut sum = 0.0f32; let mut cnt = 0u32;
    for dv in digs {
        let mut run = 0u32; let mut idx = 0usize;
        for &d in dv {
            if d < 25 {
                let ch = map[d as usize] as usize;
                if run < 3 { idx = idx * 26 + ch; }
                else { idx = (idx % 17576) * 26 + ch; sum += qg[idx]; cnt += 1; }
                run += 1;
            } else { run = 0; idx = 0; }
        }
    }
    if cnt == 0 { -10.0 } else { sum / cnt as f32 }
}

pub fn solve_polybius_qg(digs: &[Vec<u8>], qg: &[f32], seed: u64, restarts: usize, steps: usize) -> (f32, [u8; 25]) {
    let mut hist = [0u32; 25];
    for dv in digs { for &d in dv { if d < 25 { hist[d as usize] += 1; } } }
    let mut bf: Vec<(u32, usize)> = (0..25).map(|d| (hist[d], d)).collect();
    bf.sort_by(|a, b| b.0.cmp(&a.0));
    let mut fm = [0u8; 25];
    for (r, &(_, d)) in bf.iter().enumerate() { fm[d] = DE_RANK_ORDER[r]; }
    let mut gb = -1e9f32; let mut gm = fm;
    for r in 0..restarts {
        let mut rng = seed ^ ((r as u64 + 1).wrapping_mul(0x9e3779b97f4a7c15));
        let mut map = fm;
        if r > 0 { for _ in 0..10 { let a = (xorshift64(&mut rng) % 25) as usize; let b = (xorshift64(&mut rng) % 25) as usize; map.swap(a, b); } }
        let mut cur = score_dig_qg(digs, &map, qg); let mut best = cur; let mut bm = map;
        let (tm, tn) = (0.28f32, 0.008f32); let mult = (tn / tm).powf(1.0 / steps.max(1) as f32); let mut temp = tm;
        for _ in 0..steps {
            let a = (xorshift64(&mut rng) % 25) as usize; let mut b = (xorshift64(&mut rng) % 25) as usize; if a == b { b = (a + 1) % 25; }
            map.swap(a, b);
            let sc = score_dig_qg(digs, &map, qg); let diff = sc - cur;
            let u = (xorshift64(&mut rng) >> 40) as f32 / 16777216.0;
            if diff >= 0.0 || u < (diff / temp).exp() { cur = sc; if sc > best { best = sc; bm = map; } } else { map.swap(a, b); }
            temp *= mult;
        }
        let mut imp = true;
        while imp { imp = false; for i in 0..25 { for j in (i + 1)..25 {
            bm.swap(i, j); let sc = score_dig_qg(digs, &bm, qg);
            if sc > best + 1e-6 { best = sc; imp = true; } else { bm.swap(i, j); }
        }}}
        if best > gb { gb = best; gm = bm; }
    }
    (gb, gm)
}

pub fn stage3_qg_polish(msgs: &[Vec<u8>], k: usize, cands: &[(f32, [u32; 6])], qg: &[f32], seed: u64) -> (f32, f32, Vec<u8>, Vec<String>) {
    let best = cands.par_iter().enumerate().map(|(idx, &(gpu_tg, p))| {
        let ord = unpack_ord(&p, k);
        let digs = adfgx_digraphs(msgs, &ord, k);
        let (q, mp) = solve_polybius_qg(&digs, qg, seed ^ (idx as u64 * 1315423911), 16, 18_000);
        (q, gpu_tg, ord, digs, mp)
    }).max_by(|a, b| a.0.partial_cmp(&b.0).unwrap_or(std::cmp::Ordering::Equal)).unwrap();
    let pts = best.3.iter().map(|dv| dv.iter().map(|&d| if d < 25 { (b'A' + best.4[d as usize]) as char } else { '?' }).collect()).collect();
    (best.0, best.1, best.2, pts)
}
