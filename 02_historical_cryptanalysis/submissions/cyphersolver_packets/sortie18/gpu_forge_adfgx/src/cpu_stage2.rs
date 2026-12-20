use rayon::prelude::*;
use std::fs::File;
use std::io::Read;
use std::time::Instant;

pub const QSIZE: usize = 456_976; // 26^4

/// German expected 25-symbol letter frequencies (I=J merged), sorted descending.
pub const DE25_SORTED: [f64; 25] = [
    0.1640, 0.0978, 0.0727, 0.0700, 0.0682, 0.0652, 0.0615, 0.0508, 0.0458, 0.0417,
    0.0344, 0.0301, 0.0273, 0.0259, 0.0253, 0.0192, 0.0189, 0.0166, 0.0142, 0.0113,
    0.0085, 0.0067, 0.0004, 0.0003, 0.0002,
];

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

    #[inline(always)]
    pub fn next_f64(&mut self) -> f64 {
        (self.next_u32() >> 8) as f64 * (1.0 / 16_777_216.0)
    }

    #[allow(dead_code)]
    pub fn shuffle_usize(&mut self, s: &mut [usize]) {
        let mut i = s.len();
        while i > 1 {
            i -= 1;
            let j = (self.next_u32() as usize) % (i + 1);
            s.swap(i, j);
        }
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

pub fn load_quadgrams(path: &str) -> Vec<f32> {
    let mut f = File::open(path).unwrap_or_else(|e| panic!("Cannot open {}: {}", path, e));
    let mut buf = vec![0u8; QSIZE * 4];
    f.read_exact(&mut buf).expect("Short read on quadgram bin");
    let mut out = Vec::with_capacity(QSIZE);
    for chunk in buf.chunks_exact(4) {
        out.push(f32::from_le_bytes([chunk[0], chunk[1], chunk[2], chunk[3]]));
    }
    out
}

pub fn parse_adfgx(s: &str) -> Vec<u8> {
    s.bytes()
        .filter_map(|b| match b {
            b'A' | b'a' => Some(0),
            b'D' | b'd' => Some(1),
            b'F' | b'f' => Some(2),
            b'G' | b'g' => Some(3),
            b'X' | b'x' => Some(4),
            _ => None,
        })
        .collect()
}

#[allow(dead_code)]
pub fn syms_to_adfgx_str(syms: &[u8]) -> String {
    const MAP: [char; 5] = ['A', 'D', 'F', 'G', 'X'];
    syms.iter().map(|&x| MAP[x as usize]).collect()
}

#[inline]
pub fn col_dec_u8(ct: &[u8], order: &[u8], k: usize, out: &mut [u8]) -> usize {
    let n = ct.len();
    let rows = n / k;
    let rem = n % k;
    let mut cs = [0usize; 32];
    let mut cl = [0usize; 32];
    let mut pos = 0usize;
    for j in 0..k {
        let c = order[j] as usize;
        let l = rows + usize::from(c < rem);
        cs[c] = pos;
        cl[c] = l;
        pos += l;
    }
    let mut o = 0usize;
    let rmax = rows + usize::from(rem > 0);
    for r in 0..rmax {
        for c in 0..k {
            if r < cl[c] {
                out[o] = ct[cs[c] + r];
                o += 1;
            }
        }
    }
    o
}

#[inline]
pub fn col_enc_u8(pt: &[u8], order: &[u8], k: usize, out: &mut [u8]) -> usize {
    let n = pt.len();
    let rows = n / k;
    let rem = n % k;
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

/// Returns (25-symbol unigram IC, 625-symbol bigram IC, negative Shannon entropy, sorted DE25 LL).
pub fn eval_trans_all_metrics(msgs: &[Vec<u8>], order: &[u8], k: usize) -> (f64, f64, f64, f64) {
    let mut hist25 = [0u32; 25];
    let mut hist625 = [0u32; 625];
    let mut buf = [0u8; 512];
    let mut tot_u = 0u64;
    let mut tot_b = 0u64;
    for m in msgs {
        let n = col_dec_u8(m, order, k, &mut buf);
        let np = n / 2;
        let mut prev_sym = 0usize;
        for i in 0..np {
            let d = (buf[2 * i] as usize) * 5 + (buf[2 * i + 1] as usize);
            hist25[d] += 1;
            tot_u += 1;
            if i > 0 {
                hist625[prev_sym * 25 + d] += 1;
                tot_b += 1;
            }
            prev_sym = d;
        }
    }
    let ic_u = if tot_u > 1 {
        let num: u64 = hist25.iter().map(|&h| h as u64 * (h.saturating_sub(1) as u64)).sum();
        num as f64 / (tot_u as f64 * (tot_u as f64 - 1.0))
    } else {
        0.0
    };
    let ic_b = if tot_b > 1 {
        let num: u64 = hist625.iter().map(|&h| h as u64 * (h.saturating_sub(1) as u64)).sum();
        num as f64 / (tot_b as f64 * (tot_b as f64 - 1.0))
    } else {
        0.0
    };
    let mut ent = 0.0f64;
    for &h in &hist25 {
        if h > 0 {
            let p = h as f64 / tot_u as f64;
            ent -= p * p.ln();
        }
    }
    let mut s = hist25;
    s.sort_unstable_by(|a, b| b.cmp(a));
    let mut ll = 0.0f64;
    for i in 0..25 {
        if s[i] > 0 {
            ll += s[i] as f64 * DE25_SORTED[i].ln();
        }
    }
    (ic_u, ic_b, -ent, ll / tot_u as f64)
}

#[inline(always)]
pub fn eval_trans_ic_fast(msgs: &[&[u8]], order: &[u8], k: usize) -> f32 {
    let mut hist = [0u32; 25];
    let mut cs = [0usize; 24];
    let mut ic_sum = 0u32;
    let mut tot = 0u32;
    for m in msgs {
        let n = m.len();
        let rows = n / k;
        let rem = n % k;
        let mut pos = 0usize;
        for j in 0..k {
            let c = order[j] as usize;
            cs[c] = pos;
            pos += rows + usize::from(c < rem);
        }
        let mut have = false;
        let mut prev = 0u8;
        for r in 0..rows {
            for c in 0..k {
                let sym = m[cs[c] + r];
                if !have {
                    prev = sym;
                    have = true;
                } else {
                    let d = (prev * 5 + sym) as usize;
                    let v = hist[d];
                    ic_sum += v;
                    hist[d] = v + 1;
                    tot += 1;
                    have = false;
                }
            }
        }
        for c in 0..rem {
            let sym = m[cs[c] + rows];
            if !have {
                prev = sym;
                have = true;
            } else {
                let d = (prev * 5 + sym) as usize;
                let v = hist[d];
                ic_sum += v;
                hist[d] = v + 1;
                tot += 1;
                have = false;
            }
        }
    }
    (2.0 * ic_sum as f32) / (tot as f32 * (tot as f32 - 1.0))
}

/// 24-core Rust rayon CPU benchmark matching the GPU Stage-1 SA workload!
pub fn bench_cpu_sa(msgs: &[Vec<u8>], k: usize, chains: usize, iters: usize) -> (f64, u64, f32) {
    let msg_refs: Vec<&[u8]> = msgs.iter().map(|v| v.as_slice()).collect();
    let t0 = Instant::now();
    let best_ic: f32 = (0..chains)
        .into_par_iter()
        .map(|cid| {
            let mut rng = Rng((cid as u32 + 1).wrapping_mul(747_796_405) ^ 0x9e37_79b9);
            let mut ord = [0u8; 24];
            let mut cand = [0u8; 24];
            for i in 0..k {
                ord[i] = i as u8;
            }
            rng.shuffle_u8(&mut ord[..k]);
            let mut cur_sc = eval_trans_ic_fast(&msg_refs, &ord, k);
            let mut best_sc = cur_sc;
            let t0_sa = 0.004f32;
            let t1_sa = 0.0001f32;
            let ratio = t1_sa / t0_sa;
            let inv_tot = 1.0 / (iters.max(1) as f32);
            for it in 0..iters {
                cand[..k].copy_from_slice(&ord[..k]);
                let mv = rng.next_u32() % 10;
                let a = (rng.next_u32() as usize) % k;
                let mut b = (rng.next_u32() as usize) % k;
                if a == b {
                    b = (a + 1) % k;
                }
                if mv < 6 {
                    cand.swap(a, b);
                } else if mv < 8 {
                    let tmp = cand[a];
                    if a < b {
                        for idx in a..b {
                            cand[idx] = cand[idx + 1];
                        }
                    } else {
                        for idx in (b + 1..=a).rev() {
                            cand[idx] = cand[idx - 1];
                        }
                    }
                    cand[b] = tmp;
                } else {
                    let (lo, hi) = if a < b { (a, b) } else { (b, a) };
                    cand[lo..=hi].reverse();
                }
                let nsc = eval_trans_ic_fast(&msg_refs, &cand, k);
                let diff = nsc - cur_sc;
                let accept = if diff >= 0.0 {
                    true
                } else {
                    let temp = t0_sa * ratio.powf(it as f32 * inv_tot);
                    rng.next_f32() < (diff / temp).exp()
                };
                if accept {
                    cur_sc = nsc;
                    ord[..k].copy_from_slice(&cand[..k]);
                    if nsc > best_sc {
                        best_sc = nsc;
                    }
                }
            }
            best_sc
        })
        .reduce(|| 0.0f32, |a, b| a.max(b));
    let dt = t0.elapsed().as_secs_f64();
    let evals = (chains as u64) * (iters as u64);
    (dt, evals, best_ic)
}

pub fn decode_to_syms(msgs: &[Vec<u8>], order: &[u8], k: usize) -> Vec<Vec<u8>> {
    let mut buf = [0u8; 512];
    msgs.iter()
        .map(|m| {
            let n = col_dec_u8(m, order, k, &mut buf);
            (0..n / 2).map(|i| buf[2 * i] * 5 + buf[2 * i + 1]).collect()
        })
        .collect()
}

pub fn score_polybius_sa(
    sym_msgs: &[Vec<u8>],
    qg: &[f32],
    seed: u32,
    restarts: usize,
    iters: usize,
) -> (f64, [u8; 25]) {
    let mut alpha25 = [0u8; 25];
    let mut p = 0;
    for i in 0..26u8 {
        if i != 9 {
            // Merge J -> I
            alpha25[p] = i;
            p += 1;
        }
    }
    let mut rng = Rng(seed);
    let mut gbest = f64::NEG_INFINITY;
    let mut gmap = alpha25;

    let eval_map = |mp: &[u8; 25]| -> f64 {
        let mut sum = 0.0f64;
        let mut w = 0usize;
        let mut dec = [0usize; 256];
        for sm in sym_msgs {
            let n = sm.len();
            if n < 4 {
                continue;
            }
            for i in 0..n {
                dec[i] = mp[sm[i] as usize] as usize;
            }
            let mut h = (dec[0] * 26 + dec[1]) * 26 + dec[2];
            let mut sc = 0.0f64;
            for i in 3..n {
                h = (h * 26 + dec[i]) % QSIZE;
                sc += qg[h] as f64;
            }
            sum += sc;
            w += n - 3;
        }
        if w > 0 {
            sum / w as f64
        } else {
            -10.0
        }
    };

    for _ in 0..restarts {
        let mut acc = alpha25;
        rng.shuffle_u8(&mut acc);
        let mut sc = eval_map(&acc);
        let mut cb = sc;
        let mut br = acc;
        let t0 = 0.35f64;
        let t1 = 0.008f64;
        let ratio = t1 / t0;
        let inv_it = 1.0 / (iters.max(1) as f64);
        for it in 0..iters {
            let a = (rng.next_u32() as usize) % 25;
            let mut b = (rng.next_u32() as usize) % 25;
            if a == b {
                b = (a + 1) % 25;
            }
            acc.swap(a, b);
            let nsc = eval_map(&acc);
            let diff = nsc - sc;
            let accept = if diff >= 0.0 {
                true
            } else {
                let temp = t0 * ratio.powf(it as f64 * inv_it);
                rng.next_f64() < (diff / temp).exp()
            };
            if accept {
                sc = nsc;
                if sc > cb {
                    cb = sc;
                    br = acc;
                }
            } else {
                acc.swap(a, b);
            }
        }
        if cb > gbest {
            gbest = cb;
            gmap = br;
        }
    }
    (gbest, gmap)
}

pub fn map_to_str(sm: &[u8], mp: &[u8; 25]) -> String {
    sm.iter()
        .map(|&s| (b'A' + mp[s as usize]) as char)
        .collect()
}

pub fn stage2_decode_top(
    msgs: &[Vec<u8>],
    k: usize,
    cands: &[(f32, f32, Vec<u8>)], // (score, ic, order)
    qg: &[f32],
    base_seed: u32,
    sa_restarts: usize,
    sa_iters: usize,
) -> (f64, usize, f32, f64, f64, Vec<u8>, Vec<String>, [u8; 25]) {
    let results: Vec<(f64, usize, f32, f64, f64, [u8; 25], Vec<Vec<u8>>)> = cands
        .par_iter()
        .enumerate()
        .map(|(i, (_sc, ic, ord))| {
            let sms = decode_to_syms(msgs, ord, k);
            let (_ic_u, ic_b, _ne, ll) = eval_trans_all_metrics(msgs, ord, k);
            let (qg_sc, mp) = score_polybius_sa(
                &sms,
                qg,
                base_seed.wrapping_add((i as u32).wrapping_mul(31_337)).wrapping_add((k as u32) * 97),
                sa_restarts,
                sa_iters,
            );
            (qg_sc, i, *ic, ic_b, ll, mp, sms)
        })
        .collect();

    let best = results
        .into_iter()
        .max_by(|a, b| a.0.partial_cmp(&b.0).unwrap_or(std::cmp::Ordering::Equal))
        .expect("No candidates for Stage 2");
    let (qg_sc, idx, ic, ic_b, ll, mp, sms) = best;
    let pts: Vec<String> = sms.iter().map(|sm| map_to_str(sm, &mp)).collect();
    (qg_sc, idx, ic, ic_b, ll, cands[idx].2.clone(), pts, mp)
}

/// Forward ADFGX encryption check of plaintext messages with key order & Polybius map (25 symbols -> letter)
pub fn verify_roundtrip(
    target_msgs: &[Vec<u8>],
    pts: &[String],
    order: &[u8],
    k: usize,
    mp: &[u8; 25],
) -> (usize, usize) {
    let mut rmap = [0u8; 26];
    let mut cmap = [0u8; 26];
    for (s, &ch) in mp.iter().enumerate() {
        rmap[ch as usize] = (s / 5) as u8;
        cmap[ch as usize] = (s % 5) as u8;
    }
    rmap[9] = rmap[8];
    cmap[9] = cmap[8]; // J=I

    let mut exact = 0usize;
    let mut total = 0usize;
    let mut inter = [0u8; 512];
    let mut enc = [0u8; 512];
    for (m, pt) in target_msgs.iter().zip(pts.iter()) {
        let mut n = 0usize;
        for b in pt.bytes() {
            if b.is_ascii_uppercase() {
                let x = (b - b'A') as usize;
                inter[n] = rmap[x];
                inter[n + 1] = cmap[x];
                n += 2;
            }
        }
        col_enc_u8(&inter[..n], order, k, &mut enc[..n]);
        for i in 0..m.len().min(n) {
            total += 1;
            if enc[i] == m[i] {
                exact += 1;
            }
        }
    }
    (exact, total)
}
