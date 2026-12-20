use rayon::prelude::*;
use std::fs::File;
use std::io::Read;
use std::time::Instant;

pub const BG_SIZE: usize = 676;      // 26^2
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
    pub fn next_f32(&mut self) -> f32 {
        (self.next_u32() >> 8) as f32 * (1.0 / 16_777_216.0)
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

pub fn parse_letters(s: &str) -> Vec<u8> {
    s.bytes()
        .filter_map(|b| {
            if b.is_ascii_uppercase() {
                Some(b - b'A')
            } else if b.is_ascii_lowercase() {
                Some(b - b'a')
            } else {
                None
            }
        })
        .collect()
}

pub fn to_ascii(syms: &[u8]) -> String {
    syms.iter().map(|&x| (b'A' + x) as char).collect()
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
        for c in 0..k {
            out[o] = ct[cs[c] + r];
            o += 1;
        }
    }
    for c in 0..rem {
        out[o] = ct[cs[c] + rows];
        o += 1;
    }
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
        for r in 0..l {
            out[o] = pt[r * k + c];
            o += 1;
        }
    }
    o
}

#[inline(always)]
pub fn apply_dec(
    ct: &[u8],
    order: &[u8],
    k: usize,
    mode: u32,
    n_nulls: usize,
    mid: &mut [u8],
    out: &mut [u8],
) -> usize {
    if mode == 0 {
        col_dec(ct, order, k, out)
    } else {
        let m = col_dec(ct, order, k, mid);
        if m <= n_nulls + 3 {
            return 0;
        }
        col_dec(&mid[..m - n_nulls], order, k, out)
    }
}

pub fn ubchi_enc_exact(pt: &[u8], nulls: &[u8], order: &[u8], k: usize) -> Vec<u8> {
    let mut mid = vec![0u8; pt.len()];
    col_enc(pt, order, k, &mut mid);
    mid.extend_from_slice(nulls);
    let mut out = vec![0u8; mid.len()];
    col_enc(&mid, order, k, &mut out);
    out
}

pub fn score_bg(msgs: &[Vec<u8>], order: &[u8], k: usize, mode: u32, n_nulls: usize, bg: &[f32]) -> f32 {
    let mut mid = [0u8; 320];
    let mut out = [0u8; 320];
    let mut sum = 0.0f32;
    let mut w = 0usize;
    for m in msgs {
        let n = apply_dec(m, order, k, mode, n_nulls, &mut mid, &mut out);
        if n < 2 {
            return -10.0;
        }
        for i in 0..n - 1 {
            sum += bg[(out[i] as usize) * 26 + out[i + 1] as usize];
        }
        w += n - 1;
    }
    sum / w as f32
}

pub fn score_tg(msgs: &[Vec<u8>], order: &[u8], k: usize, mode: u32, n_nulls: usize, tg: &[f32]) -> f32 {
    let mut mid = [0u8; 320];
    let mut out = [0u8; 320];
    let mut sum = 0.0f32;
    let mut w = 0usize;
    for m in msgs {
        let n = apply_dec(m, order, k, mode, n_nulls, &mut mid, &mut out);
        if n < 3 {
            return -10.0;
        }
        let mut h = (out[0] as usize) * 26 + out[1] as usize;
        for i in 2..n {
            let idx = h * 26 + out[i] as usize;
            sum += tg[idx];
            h = idx % BG_SIZE;
        }
        w += n - 2;
    }
    sum / w as f32
}

pub fn score_qg(msgs: &[Vec<u8>], order: &[u8], k: usize, mode: u32, n_nulls: usize, qg: &[f32]) -> f64 {
    let mut mid = [0u8; 320];
    let mut out = [0u8; 320];
    let mut sum = 0.0f64;
    let mut w = 0usize;
    for m in msgs {
        let n = apply_dec(m, order, k, mode, n_nulls, &mut mid, &mut out);
        if n < 4 {
            return -10.0;
        }
        let mut h = ((out[0] as usize) * 26 + out[1] as usize) * 26 + out[2] as usize;
        for i in 3..n {
            h = (h * 26 + out[i] as usize) % QG_SIZE;
            sum += qg[h] as f64;
        }
        w += n - 3;
    }
    sum / w as f64
}

pub fn mutate_lasry_cpu(ord: &mut [u8], k: usize, rng: &mut Rng) {
    let mv = rng.next_u32() % 12;
    let a = (rng.next_u32() as usize) % k;
    let mut b = (rng.next_u32() as usize) % k;
    if a == b {
        b = (a + 1) % k;
    }
    if mv < 5 {
        ord.swap(a, b);
    } else if mv < 8 {
        let tmp = ord[a];
        if a < b {
            for i in a..b {
                ord[i] = ord[i + 1];
            }
        } else {
            for i in (b + 1..=a).rev() {
                ord[i] = ord[i - 1];
            }
        }
        ord[b] = tmp;
    } else if mv < 10 {
        let (lo, hi) = if a < b { (a, b) } else { (b, a) };
        ord[lo..=hi].reverse();
    } else if mv == 10 {
        let blen = 1 + (rng.next_u32() as usize) % (k / 3).max(1);
        let span = k - blen + 1;
        let p1 = (rng.next_u32() as usize) % span;
        let p2 = (rng.next_u32() as usize) % span;
        if p1 != p2 {
            for i in 0..blen {
                ord.swap(p1 + i, p2 + i);
            }
        }
    } else {
        let sh = 1 + (rng.next_u32() as usize) % (k - 1);
        let mut tmp = [0u8; 24];
        for i in 0..k {
            tmp[i] = ord[(i + sh) % k];
        }
        ord[..k].copy_from_slice(&tmp[..k]);
    }
}

/// Exact 24-thread Ryzen 9 3900X CPU benchmark matching the GPU trigram/bigram Ubchi SA!
pub fn bench_cpu_n(
    msgs: &[Vec<u8>],
    k: usize,
    mode: u32,
    n_nulls: usize,
    bg: &[f32],
    tg: &[f32],
    use_bg: bool,
    chains: usize,
    iters: usize,
) -> (f64, u64, f32) {
    let t0 = Instant::now();
    let best: f32 = (0..chains)
        .into_par_iter()
        .map(|cid| {
            let mut rng = Rng((cid as u32 + 1).wrapping_mul(747_796_405) ^ 0x9e37_79b9);
            let mut ord = [0u8; 24];
            let mut old = [0u8; 24];
            for i in 0..k {
                ord[i] = i as u8;
            }
            rng.shuffle_u8(&mut ord[..k]);
            let mut cur = if use_bg {
                score_bg(msgs, &ord[..k], k, mode, n_nulls, bg)
            } else {
                score_tg(msgs, &ord[..k], k, mode, n_nulls, tg)
            };
            let mut cb = cur;
            let t0_sa = if use_bg { 0.12f32 } else { 0.25f32 };
            let t1_sa = if use_bg { 0.002f32 } else { 0.005f32 };
            let ratio = t1_sa / t0_sa;
            let t_mult = ratio.powf(1.0 / iters.max(1) as f32);
            let mut temp = t0_sa;
            for _ in 0..iters {
                old[..k].copy_from_slice(&ord[..k]);
                mutate_lasry_cpu(&mut ord[..k], k, &mut rng);
                let nsc = if use_bg {
                    score_bg(msgs, &ord[..k], k, mode, n_nulls, bg)
                } else {
                    score_tg(msgs, &ord[..k], k, mode, n_nulls, tg)
                };
                let diff = nsc - cur;
                let accept = diff >= 0.0 || rng.next_f32() < (diff / temp).exp();
                temp = (temp * t_mult).max(1e-6);
                if accept {
                    cur = nsc;
                    if nsc > cb {
                        cb = nsc;
                    }
                } else {
                    ord[..k].copy_from_slice(&old[..k]);
                }
            }
            cb
        })
        .reduce(|| -10.0f32, |a, b| a.max(b));
    let dt = t0.elapsed().as_secs_f64();
    (dt, (chains as u64) * (iters as u64), best)
}

/// Deep 24-thread quadgram polish (2-opt + single-element insert + reverse segment)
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
        // 2-opt swaps
        for i in 0..k {
            for j in i + 1..k {
                ord.swap(i, j);
                let sc = score_qg(msgs, &ord, k, mode, n_nulls, qg);
                if sc > best + 1e-8 {
                    best = sc;
                    improved = true;
                } else {
                    ord.swap(i, j);
                }
            }
        }
        // Single-column re-insertion moves
        for i in 0..k {
            for j in 0..k {
                if i == j {
                    continue;
                }
                let mut cand = ord.clone();
                let v = cand.remove(i);
                cand.insert(j, v);
                let sc = score_qg(msgs, &cand, k, mode, n_nulls, qg);
                if sc > best + 1e-8 {
                    best = sc;
                    ord = cand;
                    improved = true;
                }
            }
        }
        // Segment reversals
        for i in 0..k {
            for j in i + 2..k {
                ord[i..=j].reverse();
                let sc = score_qg(msgs, &ord, k, mode, n_nulls, qg);
                if sc > best + 1e-8 {
                    best = sc;
                    improved = true;
                } else {
                    ord[i..=j].reverse();
                }
            }
        }
    }
    (best, ord)
}

pub fn stage2_polish_top(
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
        .expect("No GPU candidates for Stage 2");

    let (best_qg, src_tg, best_ord) = best;
    let mut mid = [0u8; 320];
    let mut out = [0u8; 320];
    let mut pts = Vec::with_capacity(msgs.len());
    let mut nulls_out = Vec::with_capacity(msgs.len());
    let mut rt_ok = 0usize;
    let mut rt_tot = 0usize;

    for m in msgs {
        let len_m = col_dec(m, &best_ord, k, &mut mid);
        let (pt_len, nl_slice) = if mode == 0 {
            out[..len_m].copy_from_slice(&mid[..len_m]);
            (len_m, &[][..])
        } else {
            let keep = len_m.saturating_sub(n_nulls);
            let pl = col_dec(&mid[..keep], &best_ord, k, &mut out);
            (pl, &mid[keep..len_m])
        };
        let pt = &out[..pt_len];
        pts.push(to_ascii(pt));
        nulls_out.push(to_ascii(nl_slice));
        let re_enc = if mode == 0 {
            let mut e = vec![0u8; pt.len()];
            col_enc(pt, &best_ord, k, &mut e);
            e
        } else {
            ubchi_enc_exact(pt, nl_slice, &best_ord, k)
        };
        rt_tot += m.len();
        for i in 0..m.len().min(re_enc.len()) {
            if m[i] == re_enc[i] {
                rt_ok += 1;
            }
        }
    }
    (best_qg, src_tg, best_ord, pts, nulls_out, rt_ok, rt_tot)
}

/// 10,000-trial random-key Monte Carlo calibration on exact quadgram score
pub fn mc_10k_random_keys(
    msgs: &[Vec<u8>],
    k: usize,
    mode: u32,
    n_nulls: usize,
    qg: &[f32],
    observed_qg: f64,
    trials: usize,
    seed: u32,
) -> (f64, f64, f64, usize) {
    let scores: Vec<f64> = (0..trials)
        .into_par_iter()
        .map(|i| {
            let mut rng = Rng(seed.wrapping_add((i as u32 + 1).wrapping_mul(2_654_435_761)));
            let mut ord = [0u8; 24];
            for j in 0..k {
                ord[j] = j as u8;
            }
            rng.shuffle_u8(&mut ord[..k]);
            score_qg(msgs, &ord[..k], k, mode, n_nulls, qg)
        })
        .collect();
    let mean = scores.iter().sum::<f64>() / trials as f64;
    let var = scores.iter().map(|s| (s - mean) * (s - mean)).sum::<f64>() / (trials.max(2) - 1) as f64;
    let sd = var.sqrt();
    let z = if sd > 0.0 { (observed_qg - mean) / sd } else { 0.0 };
    let beat = scores.iter().filter(|&&s| s >= observed_qg).count();
    (mean, sd, z, beat)
}
