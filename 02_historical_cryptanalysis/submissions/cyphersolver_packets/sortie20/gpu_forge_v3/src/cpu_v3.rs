use rayon::prelude::*;
use std::fs::File;
use std::io::Read;

pub const TG_SIZE: usize = 17_576;   // 26^3
pub const QG_SIZE: usize = 456_976;  // 26^4

#[derive(Clone, Copy)]
pub struct Rng(pub u32);

impl Rng {
    #[inline(always)]
    pub fn next_u32(&mut self) -> u32 {
        let old = self.0;
        self.0 = old.wrapping_mul(747_796_405).wrapping_add(2_891_336_453);
        let word = ((old >> ((old >> 28) + 4)) ^ old).wrapping_mul(277_803_737);
        (word >> 22) ^ word
    }

    #[inline(always)]
    pub fn next_f64(&mut self) -> f64 {
        (self.next_u32() >> 8) as f64 * (1.0 / 16_777_216.0)
    }

    pub fn shuffle_u8(&mut self, s: &mut [u8]) {
        let mut i = s.len();
        while i > 1 {
            i -= 1;
            let j = (self.next_u32() as usize) % (i + 1);
            s.swap(i, j);
        }
    }
}

pub fn load_f32_bin(path: &str, expected: usize) -> Vec<f32> {
    let mut f = File::open(path).unwrap_or_else(|e| panic!("Cannot open {}: {}", path, e));
    let mut buf = vec![0u8; expected * 4];
    f.read_exact(&mut buf).unwrap_or_else(|e| panic!("Short read {}: {}", path, e));
    buf.chunks_exact(4)
        .map(|c| f32::from_le_bytes([c[0], c[1], c[2], c[3]]))
        .collect()
}

pub fn load_i8_bin_packed(path: &str) -> (Vec<i8>, Vec<u32>) {
    let mut f = File::open(path).unwrap_or_else(|e| panic!("Cannot open {}: {}", path, e));
    let mut raw = vec![0u8; TG_SIZE];
    f.read_exact(&mut raw).unwrap_or_else(|e| panic!("Short read {}: {}", path, e));
    let vals: Vec<i8> = raw.iter().map(|&b| b as i8).collect();
    let mut packed = vec![0u32; TG_SIZE.div_ceil(4)];
    for (i, &b) in raw.iter().enumerate() {
        packed[i >> 2] |= (b as u32) << ((i & 3) * 8);
    }
    (vals, packed)
}

/// Quantize an f32 trigram table to signed int8 cleanly if prebuilt i8 isn't supplied.
pub fn quantize_tg_f32_to_i8(tg_f32: &[f32]) -> (Vec<i8>, Vec<u32>, f32, f32) {
    let mut vmin = f32::INFINITY;
    let mut vmax = f32::NEG_INFINITY;
    for &v in tg_f32 {
        if v < vmin { vmin = v; }
        if v > vmax { vmax = v; }
    }
    let offset = 0.5 * (vmin + vmax);
    let scale = ((vmax - vmin) / 254.0).max(1e-6);
    let mut vals = Vec::with_capacity(TG_SIZE);
    let mut packed = vec![0u32; TG_SIZE.div_ceil(4)];
    for (i, &v) in tg_f32.iter().enumerate() {
        let q = ((v - offset) / scale).round().clamp(-127.0, 127.0) as i8;
        vals.push(q);
        packed[i >> 2] |= (q as u8 as u32) << ((i & 3) * 8);
    }
    (vals, packed, scale, offset)
}

pub fn parse_letters(s: &str) -> Vec<u8> {
    s.bytes()
        .filter_map(|b| {
            if b.is_ascii_uppercase() { Some(b - b'A') }
            else if b.is_ascii_lowercase() { Some(b - b'a') }
            else { None }
        })
        .collect()
}

pub fn parse_adfgx_q(s: &str) -> Vec<u8> {
    s.bytes()
        .filter_map(|b| match b {
            b'A' | b'a' => Some(0),
            b'D' | b'd' => Some(1),
            b'F' | b'f' => Some(2),
            b'G' | b'g' => Some(3),
            b'X' | b'x' => Some(4),
            b'?' => Some(5), // sentinel masked cleanly
            _ => None,
        })
        .collect()
}

pub fn to_ascii(syms: &[u8]) -> String {
    syms.iter().map(|&x| (b'A' + x) as char).collect()
}

/// Convert a keyword string (A-Z) into alphabetical column-read order (ties left-to-right).
pub fn keyword_to_order(kw: &[u8]) -> [u32; 6] {
    let k = kw.len();
    let mut idxs: Vec<usize> = (0..k).collect();
    idxs.sort_by_key(|&i| (kw[i], i));
    let mut packed = [0u32; 6];
    for (j, &c) in idxs.iter().enumerate() {
        packed[j >> 2] |= (c as u32) << ((j & 3) * 8);
    }
    packed
}

#[inline(always)]
pub fn col_dec(ct: &[u8], order: &[u8], k: usize, out: &mut [u8]) -> usize {
    let n = ct.len();
    let rows = n / k;
    let rem = n - rows * k;
    let mut cs = [0usize; 32];
    let mut pos = 0usize;
    for j in 0..k {
        let c = order[j] as usize;
        cs[c] = pos;
        pos += rows + usize::from(c < rem);
    }
    let mut o = 0usize;
    for r in 0..rows {
        for c in 0..k { out[o] = ct[cs[c] + r]; o += 1; }
    }
    for c in 0..rem { out[o] = ct[cs[c] + rows]; o += 1; }
    o
}

#[inline(always)]
pub fn col_enc(pt: &[u8], order: &[u8], k: usize, out: &mut [u8]) -> usize {
    let n = pt.len();
    let rows = n / k;
    let rem = n - rows * k;
    let mut o = 0usize;
    for j in 0..k {
        let c = order[j] as usize;
        let l = rows + usize::from(c < rem);
        for r in 0..l { out[o] = pt[r * k + c]; o += 1; }
    }
    o
}

pub fn ubchi_enc_exact(pt: &[u8], nulls: &[u8], order: &[u8], k: usize) -> Vec<u8> {
    let mut mid = vec![0u8; pt.len()];
    col_enc(pt, order, k, &mut mid);
    mid.extend_from_slice(nulls);
    let mut out = vec![0u8; mid.len()];
    col_enc(&mid, order, k, &mut out);
    out
}

pub fn score_tg_i8_cpu(
    msgs: &[Vec<u8>],
    ord: &[u8],
    k: usize,
    mode: u32,
    n_nulls: usize,
    tg_i8: &[i8],
    scale: f32,
    offset: f32,
) -> f32 {
    let mut mid = [0u8; 320];
    let mut out = [0u8; 320];
    let mut total_i = 0i32;
    let mut total_w = 0usize;
    for m in msgs {
        let n = if mode == 0 {
            col_dec(m, ord, k, &mut out)
        } else {
            let l1 = col_dec(m, ord, k, &mut mid);
            if l1 <= n_nulls + 3 { return -10.0; }
            col_dec(&mid[..l1 - n_nulls], ord, k, &mut out)
        };
        if n < 3 { return -10.0; }
        for i in 2..n {
            let idx = ((out[i - 2] as usize) * 26 + out[i - 1] as usize) * 26 + out[i] as usize;
            total_i += tg_i8[idx] as i32;
        }
        total_w += n - 2;
    }
    (total_i as f32 / total_w as f32) * scale + offset
}

pub fn score_qg(msgs: &[Vec<u8>], ord: &[u8], k: usize, mode: u32, n_nulls: usize, qg: &[f32]) -> f64 {
    let mut mid = [0u8; 320];
    let mut out = [0u8; 320];
    let mut sum = 0.0f64;
    let mut w = 0usize;
    for m in msgs {
        let n = if mode == 0 {
            col_dec(m, ord, k, &mut out)
        } else {
            let l1 = col_dec(m, ord, k, &mut mid);
            if l1 <= n_nulls + 3 { return -10.0; }
            col_dec(&mid[..l1 - n_nulls], ord, k, &mut out)
        };
        if n < 4 { return -10.0; }
        let mut h = ((out[0] as usize) * 26 + out[1] as usize) * 26 + out[2] as usize;
        for i in 3..n {
            h = (h * 26 + out[i] as usize) % QG_SIZE;
            sum += qg[h] as f64;
        }
        w += n - 3;
    }
    sum / w as f64
}

pub fn polish_qg_deep(
    msgs: &[Vec<u8>],
    ord_in: &[u8],
    k: usize,
    mode: u32,
    n_nulls: usize,
    qg: &[f32],
) -> (f64, Vec<u8>) {
    let mut ord = ord_in.to_vec();
    let mut best = score_qg(msgs, &ord, k, mode, n_nulls, qg);
    let mut improved = true;
    let mut guard = 0;
    while improved && guard < 12 {
        improved = false;
        guard += 1;
        for i in 0..k {
            for j in i + 1..k {
                ord.swap(i, j);
                let sc = score_qg(msgs, &ord, k, mode, n_nulls, qg);
                if sc > best + 1e-8 { best = sc; improved = true; } else { ord.swap(i, j); }
            }
        }
        for i in 0..k {
            for j in 0..k {
                if i == j { continue; }
                let mut cand = ord.clone();
                let v = cand.remove(i);
                cand.insert(j, v);
                let sc = score_qg(msgs, &cand, k, mode, n_nulls, qg);
                if sc > best + 1e-8 { best = sc; ord = cand; improved = true; }
            }
        }
        for i in 0..k {
            for j in i + 2..k {
                ord[i..=j].reverse();
                let sc = score_qg(msgs, &ord, k, mode, n_nulls, qg);
                if sc > best + 1e-8 { best = sc; improved = true; } else { ord[i..=j].reverse(); }
            }
        }
    }
    (best, ord)
}

pub fn stage2_ubchi_polish(
    msgs: &[Vec<u8>],
    k: usize,
    mode: u32,
    n_nulls: usize,
    cands: &[(f32, Vec<u8>)],
    qg: &[f32],
) -> (f64, f32, Vec<u8>, Vec<String>, Vec<String>, usize, usize) {
    let best = cands
        .par_iter()
        .map(|(tg_sc, ord)| {
            let (qg_sc, p_ord) = polish_qg_deep(msgs, ord, k, mode, n_nulls, qg);
            (qg_sc, *tg_sc, p_ord)
        })
        .max_by(|a, b| a.0.partial_cmp(&b.0).unwrap_or(std::cmp::Ordering::Equal))
        .expect("No candidates");

    let (best_qg, src_tg, best_ord) = best;
    let mut mid = [0u8; 320];
    let mut out = [0u8; 320];
    let mut pts = Vec::with_capacity(msgs.len());
    let mut nulls = Vec::with_capacity(msgs.len());
    let mut rt_ok = 0usize;
    let mut rt_tot = 0usize;
    for m in msgs {
        let l1 = col_dec(m, &best_ord, k, &mut mid);
        let (pt_len, nl) = if mode == 0 {
            out[..l1].copy_from_slice(&mid[..l1]);
            (l1, &[][..])
        } else {
            let keep = l1.saturating_sub(n_nulls);
            let pl = col_dec(&mid[..keep], &best_ord, k, &mut out);
            (pl, &mid[keep..l1])
        };
        pts.push(to_ascii(&out[..pt_len]));
        nulls.push(to_ascii(nl));
        let re = if mode == 0 {
            let mut e = vec![0u8; pt_len];
            col_enc(&out[..pt_len], &best_ord, k, &mut e);
            e
        } else {
            ubchi_enc_exact(&out[..pt_len], nl, &best_ord, k)
        };
        rt_tot += m.len();
        for i in 0..m.len().min(re.len()) {
            if m[i] == re[i] { rt_ok += 1; }
        }
    }
    (best_qg, src_tg, best_ord, pts, nulls, rt_ok, rt_tot)
}

/// CPU reference ADFGX composite metric (exact parity check vs adfgx_v3.wgsl)
pub fn eval_adfgx_cpu(
    msgs: &[Vec<u8>],
    ord: &[u8],
    k: usize,
    w_ic: f32,
    w_ent: f32,
    w_bi: f32,
) -> (f32, f32, f32) {
    let mut hist = [0u32; 25];
    let mut bi = [0u32; 625];
    let mut buf = [0u8; 512];
    let mut ic_sum = 0u32;
    let mut bi_sum = 0u32;
    let mut tot_u = 0u32;
    let mut tot_b = 0u32;
    for m in msgs {
        let n = col_dec(m, ord, k, &mut buf);
        let mut have_dig = false;
        let mut prev_dig = 0usize;
        for i in 0..n / 2 {
            let s0 = buf[2 * i];
            let s1 = buf[2 * i + 1];
            if s0 < 5 && s1 < 5 {
                let d = (s0 * 5 + s1) as usize;
                ic_sum += hist[d];
                hist[d] += 1;
                tot_u += 1;
                if have_dig {
                    let b = prev_dig * 25 + d;
                    bi_sum += bi[b];
                    bi[b] += 1;
                    tot_b += 1;
                }
                prev_dig = d;
                have_dig = true;
            } else {
                have_dig = false;
            }
        }
    }
    let ic = if tot_u > 1 { (2.0 * ic_sum as f32) / (tot_u as f32 * (tot_u as f32 - 1.0)) } else { 0.0 };
    let bi_ic = if tot_b > 1 { (2.0 * bi_sum as f32) / (tot_b as f32 * (tot_b as f32 - 1.0)) } else { 0.0 };
    let mut ent = 0.0f32;
    if tot_u > 0 {
        for &h in &hist {
            if h > 0 {
                let p = h as f32 / tot_u as f32;
                ent -= p * p.ln();
            }
        }
    }
    let sc = w_ic * ic + w_ent * (-ent) + w_bi * bi_ic;
    (sc, ic, bi_ic)
}

/// 24-thread Polybius 5x5 German quadgram SA solver (handles masked '?' cleanly!)
pub fn stage2_adfgx_polybius(
    msgs: &[Vec<u8>],
    k: usize,
    cands: &[(f32, f32, f32, Vec<u8>)], // (score, ic, bi_ic, ord)
    qg: &[f32],
    seed: u32,
    restarts: usize,
    iters: usize,
) -> (f64, f32, f32, Vec<u8>, Vec<String>, [u8; 25]) {
    let mut alpha25 = [0u8; 25];
    let mut p = 0;
    for i in 0..26u8 {
        if i != 9 { alpha25[p] = i; p += 1; }
    }
    let res = cands
        .par_iter()
        .enumerate()
        .map(|(ci, (_sc, ic, bi_ic, ord))| {
            let mut buf = [0u8; 512];
            let sms: Vec<Vec<u8>> = msgs
                .iter()
                .map(|m| {
                    let n = col_dec(m, ord, k, &mut buf);
                    (0..n / 2)
                        .map(|i| {
                            if buf[2 * i] < 5 && buf[2 * i + 1] < 5 {
                                buf[2 * i] * 5 + buf[2 * i + 1]
                            } else {
                                25 // masked '?'
                            }
                        })
                        .collect()
                })
                .collect();

            let eval_mp = |mp: &[u8; 25]| -> f64 {
                let mut sum = 0.0f64;
                let mut w = 0usize;
                for sm in &sms {
                    let mut run = 0usize;
                    let mut h = 0usize;
                    for &d in sm {
                        if d < 25 {
                            let ch = mp[d as usize] as usize;
                            if run >= 3 {
                                h = (h * 26 + ch) % QG_SIZE;
                                sum += qg[h] as f64;
                                w += 1;
                            } else {
                                h = h * 26 + ch;
                            }
                            run += 1;
                        } else {
                            run = 0;
                            h = 0;
                        }
                    }
                }
                if w > 0 { sum / w as f64 } else { -10.0 }
            };

            let mut rng = Rng(seed.wrapping_add((ci as u32).wrapping_mul(31_337)));
            let mut gbest = f64::NEG_INFINITY;
            let mut gmap = alpha25;
            for _ in 0..restarts {
                let mut acc = alpha25;
                rng.shuffle_u8(&mut acc);
                let mut sc = eval_mp(&acc);
                let mut cb = sc;
                let mut br = acc;
                let t0 = 0.35f64;
                let t1 = 0.008f64;
                let ratio = t1 / t0;
                let inv = 1.0 / iters.max(1) as f64;
                for it in 0..iters {
                    let a = (rng.next_u32() as usize) % 25;
                    let mut b = (rng.next_u32() as usize) % 25;
                    if a == b { b = (a + 1) % 25; }
                    acc.swap(a, b);
                    let nsc = eval_mp(&acc);
                    let diff = nsc - sc;
                    if diff >= 0.0 || rng.next_f64() < (diff / (t0 * ratio.powf(it as f64 * inv))).exp() {
                        sc = nsc;
                        if sc > cb { cb = sc; br = acc; }
                    } else {
                        acc.swap(a, b);
                    }
                }
                if cb > gbest { gbest = cb; gmap = br; }
            }
            let pts: Vec<String> = sms
                .iter()
                .map(|sm| {
                    sm.iter()
                        .map(|&d| if d < 25 { (b'A' + gmap[d as usize]) as char } else { '?' })
                        .collect()
                })
                .collect();
            (gbest, *ic, *bi_ic, ord.clone(), pts, gmap)
        })
        .max_by(|a, b| a.0.partial_cmp(&b.0).unwrap_or(std::cmp::Ordering::Equal))
        .expect("No ADFGX candidates");
    res
}
