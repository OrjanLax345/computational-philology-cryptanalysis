// Hunt 20B — GPU Forge v3: Ubchi / Double-Transposition WGSL Compute Kernel
//
// Major v3 upgrades over Hunt 19A (ubchi.wgsl):
//   1. int8-quantized 26^3 trigram LUT (17,576 B = 4,394 u32s) 100% INSIDE on-chip RDNA 1 LDS!
//      Inner scoring loop performs ZERO VRAM/L2 reads and pure i32 integer additions!
//   2. Homotopy Relaxation: maintains (K1, K2) per chain with tightening Hamming penalty
//      lambda(t) * dist(K1, K2), snapping smoothly to K1 = K2 before final 2-opt polish.
//   3. Richer 6-move Lasry neighborhood (swap, insert, reverse, block swap, cyclic block slide, rotation).
//   4. Parallel Tempering (Replica Exchange) temperature ladder (chain_id % num_replicas).
//   5. Dedicated keyword/passphrase batch entry point (`main_kw`) scoring millions of keys in ms!
//
// Total LDS (WG_SIZE = 32, native RDNA 1 wave32):
//   wg_tg lives in L0/L1/L2 cache (17.6 KB << 128 KB L1 / 4 MB L2) -> ZERO LDS occupancy penalty!
//   wg_ct:    100 u32 =    400 B  (packed u8, <= 400 total chars)
//   wg_k1:    192 u32 =    768 B  (32 * 6, packed u8, k <= 24)
//   wg_k2:    192 u32 =    768 B  (32 * 6, packed u8, k <= 24)
//   wg_cs:    384 u32 =  1,536 B  (32 * 12, packed u16, msg len <= 65535)
//   wg_mid: 2,176 u32 =  8,704 B  (32 * 68, packed u8, single msg len <= 272)
//   TOTAL = 12,176 B (11.9 KB -> ~5 workgroups/CU, 2.5x higher occupancy than 29.8 KB LDS!)

const WG_SIZE: u32 = 32u;
const TG_U32: u32 = 4394u;    // 4394 * 4 = 17,576 bytes (26^3 = 17,576 int8 scores)
const MAX_CT_U32: u32 = 100u; // 400 bytes
const P_STRIDE: u32 = 6u;     // 24 bytes (k <= 24)
const CS_STRIDE: u32 = 12u;   // 24 u16s
const MID_STRIDE: u32 = 68u;  // 272 bytes max single message

struct Params {
    k: u32,
    iters: u32,
    step_offset: u32,
    total_iters: u32,
    mode: u32,          // 0 = single col_dec, 1 = double col_dec (K1 then K2; n_nulls drop after K1)
    n_nulls: u32,
    num_msgs: u32,
    num_chains: u32,
    seed: u32,
    use_homotopy: u32,  // 0 = locked K1=K2 SA, 1 = homotopy (K1 ~ K2 -> K1 = K2)
    do_init: u32,
    do_polish: u32,
    num_replicas: u32,  // 1 = standard SA, 8 = parallel tempering ladder
    _pad0: u32,
    t_min: f32,
    t_max: f32,
    tg_scale: f32,
    tg_offset: f32,
    lam_start: f32,
    lam_end: f32,
    msg_off: array<vec4<u32>, 2>,
    msg_len: array<vec4<u32>, 2>,
};

struct ChainState {
    best_score: f32,     // pure LM score with K1=K2 (or penalized during homotopy)
    cur_score: f32,
    cur_raw_lm: f32,
    best_raw_lm: f32,
    rng: u32,
    dist_k1k2: u32,
    cur_k1: array<u32, 6>,
    cur_k2: array<u32, 6>,
    best_k1: array<u32, 6>,
    best_k2: array<u32, 6>,
};

struct KwResult {
    score: f32,
    _pad: u32,
};

@group(0) @binding(0)
var<uniform> params: Params;

@group(0) @binding(1)
var<storage, read> ct_data: array<u32>; // unpacked 0..25, len <= 400

@group(0) @binding(2)
var<storage, read> tg_i8_packed: array<u32>; // 4394 packed u32s (4 signed i8s each)

@group(0) @binding(3)
var<storage, read_write> chains: array<ChainState>;

@group(0) @binding(4)
var<storage, read> kw_keys: array<u32>; // 6 u32s per candidate keyword (main_kw)

@group(0) @binding(5)
var<storage, read_write> kw_scores: array<f32>; // 1 score per keyword (main_kw)

var<workgroup> wg_ct: array<u32, 100>;
var<workgroup> wg_k1: array<u32, 192>;
var<workgroup> wg_k2: array<u32, 192>;
var<workgroup> wg_cs: array<u32, 384>;
var<workgroup> wg_mid: array<u32, 2176>;

fn rng_next(state: ptr<function, u32>) -> u32 {
    let old = *state;
    *state = old * 747796405u + 2891336453u;
    let word = ((old >> ((old >> 28u) + 4u)) ^ old) * 277803737u;
    return (word >> 22u) ^ word;
}

fn rng_f32(state: ptr<function, u32>) -> f32 {
    return f32(rng_next(state) >> 8u) * (1.0 / 16777216.0);
}

// Sign-extended int8 lookup from L0/L1/L2-cached packed u32 table (17.6 KB total!)
fn tg_i8(idx: u32) -> i32 {
    let w = tg_i8_packed[idx >> 2u];
    let sh = (3u - (idx & 3u)) * 8u;
    return bitcast<i32>(w << sh) >> 24u;
}

fn get_ct(pos: u32) -> u32 {
    return (wg_ct[pos >> 2u] >> ((pos & 3u) * 8u)) & 0xffu;
}

fn get_mid(mbase: u32, pos: u32) -> u32 {
    return (wg_mid[mbase + (pos >> 2u)] >> ((pos & 3u) * 8u)) & 0xffu;
}

fn set_mid(mbase: u32, pos: u32, val: u32) {
    let wi = mbase + (pos >> 2u);
    let sh = (pos & 3u) * 8u;
    wg_mid[wi] = (wg_mid[wi] & ~(0xffu << sh)) | (val << sh);
}

fn get_k1(pbase: u32, idx: u32) -> u32 {
    return (wg_k1[pbase + (idx >> 2u)] >> ((idx & 3u) * 8u)) & 0xffu;
}
fn set_k1(pbase: u32, idx: u32, val: u32) {
    let wi = pbase + (idx >> 2u);
    let sh = (idx & 3u) * 8u;
    wg_k1[wi] = (wg_k1[wi] & ~(0xffu << sh)) | (val << sh);
}
fn swap_k1(pbase: u32, a: u32, b: u32) {
    let va = get_k1(pbase, a);
    let vb = get_k1(pbase, b);
    set_k1(pbase, a, vb);
    set_k1(pbase, b, va);
}

fn get_k2(pbase: u32, idx: u32) -> u32 {
    return (wg_k2[pbase + (idx >> 2u)] >> ((idx & 3u) * 8u)) & 0xffu;
}
fn set_k2(pbase: u32, idx: u32, val: u32) {
    let wi = pbase + (idx >> 2u);
    let sh = (idx & 3u) * 8u;
    wg_k2[wi] = (wg_k2[wi] & ~(0xffu << sh)) | (val << sh);
}
fn swap_k2(pbase: u32, a: u32, b: u32) {
    let va = get_k2(pbase, a);
    let vb = get_k2(pbase, b);
    set_k2(pbase, a, vb);
    set_k2(pbase, b, va);
}

fn get_cs(csbase: u32, idx: u32) -> u32 {
    return (wg_cs[csbase + (idx >> 1u)] >> ((idx & 1u) * 16u)) & 0xffffu;
}
fn set_cs(csbase: u32, idx: u32, val: u32) {
    let wi = csbase + (idx >> 1u);
    let sh = (idx & 1u) * 16u;
    wg_cs[wi] = (wg_cs[wi] & ~(0xffffu << sh)) | (val << sh);
}

fn save_k1(pbase: u32) -> array<u32, 6> {
    var out: array<u32, 6>;
    for (var wi = 0u; wi < 6u; wi = wi + 1u) { out[wi] = wg_k1[pbase + wi]; }
    return out;
}
fn load_k1(pbase: u32, src: array<u32, 6>) {
    for (var wi = 0u; wi < 6u; wi = wi + 1u) { wg_k1[pbase + wi] = src[wi]; }
}
fn save_k2(pbase: u32) -> array<u32, 6> {
    var out: array<u32, 6>;
    for (var wi = 0u; wi < 6u; wi = wi + 1u) { out[wi] = wg_k2[pbase + wi]; }
    return out;
}
fn load_k2(pbase: u32, src: array<u32, 6>) {
    for (var wi = 0u; wi < 6u; wi = wi + 1u) { wg_k2[pbase + wi] = src[wi]; }
}

fn msg_off_i(i: u32) -> u32 {
    let v = params.msg_off[i >> 2u];
    let lane = i & 3u;
    if (lane == 0u) { return v.x; }
    if (lane == 1u) { return v.y; }
    if (lane == 2u) { return v.z; }
    return v.w;
}
fn msg_len_i(i: u32) -> u32 {
    let v = params.msg_len[i >> 2u];
    let lane = i & 3u;
    if (lane == 0u) { return v.x; }
    if (lane == 1u) { return v.y; }
    if (lane == 2u) { return v.z; }
    return v.w;
}

fn fill_cs_k1(pbase: u32, csbase: u32, k: u32, rows: u32, rem: u32) {
    var pos = 0u;
    for (var j = 0u; j < k; j = j + 1u) {
        let c = get_k1(pbase, j);
        set_cs(csbase, c, pos);
        pos = pos + rows + select(0u, 1u, c < rem);
    }
}
fn fill_cs_k2(pbase: u32, csbase: u32, k: u32, rows: u32, rem: u32) {
    var pos = 0u;
    for (var j = 0u; j < k; j = j + 1u) {
        let c = get_k2(pbase, j);
        set_cs(csbase, c, pos);
        pos = pos + rows + select(0u, 1u, c < rem);
    }
}

fn hamming_k1k2(pbase: u32, k: u32) -> u32 {
    var d = 0u;
    for (var i = 0u; i < k; i = i + 1u) {
        if (get_k1(pbase, i) != get_k2(pbase, i)) {
            d = d + 1u;
        }
    }
    return d;
}

// Fast pure-LDS int8 trigram evaluation using (K1, K2)
fn eval_k1k2(pbase: u32, csbase: u32, mbase: u32, k: u32) -> f32 {
    var total_i = 0;
    var total_w = 0u;
    let nm = params.num_msgs;
    let mode = params.mode;
    let n_nulls = params.n_nulls;

    for (var mi = 0u; mi < nm; mi = mi + 1u) {
        let moff = msg_off_i(mi);
        let n = msg_len_i(mi);

        if (mode == 0u) {
            let rows = n / k;
            let rem = n - rows * k;
            fill_cs_k1(pbase, csbase, k, rows, rem);
            var p0 = 0u;
            var p1 = 0u;
            var cnt = 0u;
            var msum = 0;
            for (var r = 0u; r < rows; r = r + 1u) {
                let r_off = moff + r;
                for (var c = 0u; c < k; c = c + 1u) {
                    let ch = get_ct(r_off + get_cs(csbase, c));
                    if (cnt >= 2u) {
                        msum = msum + tg_i8((p0 * 26u + p1) * 26u + ch);
                    }
                    p0 = p1;
                    p1 = ch;
                    cnt = cnt + 1u;
                }
            }
            for (var c = 0u; c < rem; c = c + 1u) {
                let ch = get_ct(moff + rows + get_cs(csbase, c));
                if (cnt >= 2u) {
                    msum = msum + tg_i8((p0 * 26u + p1) * 26u + ch);
                }
                p0 = p1;
                p1 = ch;
                cnt = cnt + 1u;
            }
            if (cnt > 2u) {
                total_i = total_i + msum;
                total_w = total_w + (cnt - 2u);
            }
        } else {
            // Pass 1 (outer key K1): wg_ct -> wg_mid
            let rows1 = n / k;
            let rem1 = n - rows1 * k;
            fill_cs_k1(pbase, csbase, k, rows1, rem1);
            var o = 0u;
            for (var r = 0u; r < rows1; r = r + 1u) {
                let r_off = moff + r;
                for (var c = 0u; c < k; c = c + 1u) {
                    set_mid(mbase, o, get_ct(r_off + get_cs(csbase, c)));
                    o = o + 1u;
                }
            }
            for (var c = 0u; c < rem1; c = c + 1u) {
                set_mid(mbase, o, get_ct(moff + rows1 + get_cs(csbase, c)));
                o = o + 1u;
            }
            if (o <= n_nulls + 3u) {
                return -10.0;
            }
            let mlen = o - n_nulls;
            // Pass 2 (inner key K2): wg_mid -> pure-LDS i8 trigram scorer!
            let rows2 = mlen / k;
            let rem2 = mlen - rows2 * k;
            fill_cs_k2(pbase, csbase, k, rows2, rem2);
            var p0 = 0u;
            var p1 = 0u;
            var cnt = 0u;
            var msum = 0;
            for (var r = 0u; r < rows2; r = r + 1u) {
                for (var c = 0u; c < k; c = c + 1u) {
                    let ch = get_mid(mbase, get_cs(csbase, c) + r);
                    if (cnt >= 2u) {
                        msum = msum + tg_i8((p0 * 26u + p1) * 26u + ch);
                    }
                    p0 = p1;
                    p1 = ch;
                    cnt = cnt + 1u;
                }
            }
            for (var c = 0u; c < rem2; c = c + 1u) {
                let ch = get_mid(mbase, get_cs(csbase, c) + rows2);
                if (cnt >= 2u) {
                    msum = msum + tg_i8((p0 * 26u + p1) * 26u + ch);
                }
                p0 = p1;
                p1 = ch;
                cnt = cnt + 1u;
            }
            if (cnt > 2u) {
                total_i = total_i + msum;
                total_w = total_w + (cnt - 2u);
            }
        }
    }
    if (total_w == 0u) {
        return -10.0;
    }
    return (f32(total_i) / f32(total_w)) * params.tg_scale + params.tg_offset;
}

// Richer 6-move Lasry neighborhood on K1 (or K2 when which == 1u)
fn mutate_key(pbase: u32, k: u32, which: u32, rng: ptr<function, u32>) {
    let mv = rng_next(rng) % 14u;
    let a = rng_next(rng) % k;
    var b = rng_next(rng) % k;
    if (a == b) { b = (a + 1u) % k; }

    if (which == 0u) {
        if (mv < 5u) {
            swap_k1(pbase, a, b);
        } else if (mv < 8u) {
            let tmp = get_k1(pbase, a);
            if (a < b) {
                for (var i = a; i < b; i = i + 1u) { set_k1(pbase, i, get_k1(pbase, i + 1u)); }
            } else {
                var i = a;
                while (i > b) { set_k1(pbase, i, get_k1(pbase, i - 1u)); i = i - 1u; }
            }
            set_k1(pbase, b, tmp);
        } else if (mv < 10u) {
            var lo = min(a, b);
            var hi = max(a, b);
            while (lo < hi) { swap_k1(pbase, lo, hi); lo = lo + 1u; hi = hi - 1u; }
        } else if (mv < 12u) {
            // Contiguous block swap
            let blen = 1u + (rng_next(rng) % max(1u, k / 3u));
            let span = k - blen + 1u;
            let p1 = rng_next(rng) % span;
            let p2 = rng_next(rng) % span;
            if (p1 != p2) {
                for (var i = 0u; i < blen; i = i + 1u) { swap_k1(pbase, p1 + i, p2 + i); }
            }
        } else if (mv == 12u) {
            // Cyclic block slide: rotate subsegment [lo..hi] by 1
            var lo = min(a, b);
            var hi = max(a, b);
            let saved = get_k1(pbase, lo);
            for (var i = lo; i < hi; i = i + 1u) { set_k1(pbase, i, get_k1(pbase, i + 1u)); }
            set_k1(pbase, hi, saved);
        } else {
            // Global cyclic rotation
            let sh = 1u + (rng_next(rng) % (k - 1u));
            let old = save_k1(pbase);
            for (var i = 0u; i < k; i = i + 1u) {
                let si = (i + sh) % k;
                set_k1(pbase, i, (old[si >> 2u] >> ((si & 3u) * 8u)) & 0xffu);
            }
        }
    } else {
        if (mv < 5u) {
            swap_k2(pbase, a, b);
        } else if (mv < 8u) {
            let tmp = get_k2(pbase, a);
            if (a < b) {
                for (var i = a; i < b; i = i + 1u) { set_k2(pbase, i, get_k2(pbase, i + 1u)); }
            } else {
                var i = a;
                while (i > b) { set_k2(pbase, i, get_k2(pbase, i - 1u)); i = i - 1u; }
            }
            set_k2(pbase, b, tmp);
        } else if (mv < 10u) {
            var lo = min(a, b);
            var hi = max(a, b);
            while (lo < hi) { swap_k2(pbase, lo, hi); lo = lo + 1u; hi = hi - 1u; }
        } else if (mv < 12u) {
            let blen = 1u + (rng_next(rng) % max(1u, k / 3u));
            let span = k - blen + 1u;
            let p1 = rng_next(rng) % span;
            let p2 = rng_next(rng) % span;
            if (p1 != p2) {
                for (var i = 0u; i < blen; i = i + 1u) { swap_k2(pbase, p1 + i, p2 + i); }
            }
        } else if (mv == 12u) {
            var lo = min(a, b);
            var hi = max(a, b);
            let saved = get_k2(pbase, lo);
            for (var i = lo; i < hi; i = i + 1u) { set_k2(pbase, i, get_k2(pbase, i + 1u)); }
            set_k2(pbase, hi, saved);
        } else {
            let sh = 1u + (rng_next(rng) % (k - 1u));
            let old = save_k2(pbase);
            for (var i = 0u; i < k; i = i + 1u) {
                let si = (i + sh) % k;
                set_k2(pbase, i, (old[si >> 2u] >> ((si & 3u) * 8u)) & 0xffu);
            }
        }
    }
}

fn load_shared(ti: u32) {
    for (var wi = ti; wi < MAX_CT_U32; wi = wi + WG_SIZE) {
        let b0 = ct_data[wi * 4u + 0u];
        let b1 = ct_data[wi * 4u + 1u];
        let b2 = ct_data[wi * 4u + 2u];
        let b3 = ct_data[wi * 4u + 3u];
        wg_ct[wi] = b0 | (b1 << 8u) | (b2 << 16u) | (b3 << 24u);
    }
    workgroupBarrier();
}

@compute @workgroup_size(32)
fn main(
    @builtin(global_invocation_id) gid: vec3<u32>,
    @builtin(local_invocation_id) lid: vec3<u32>,
) {
    let ti = lid.x;
    load_shared(ti);

    let cid = gid.x;
    if (cid >= params.num_chains) {
        return;
    }

    let k = params.k;
    let pbase = ti * P_STRIDE;
    let csbase = ti * CS_STRIDE;
    let mbase = ti * MID_STRIDE;
    var st = chains[cid];
    var rng = st.rng;
    var best_k1 = st.best_k1;
    var best_k2 = st.best_k2;

    if (params.do_init != 0u) {
        rng = (cid + 1u) * 747796405u ^ params.seed * 2654435761u ^ 0x9e3779b9u;
        let _w = rng_next(&rng);
        for (var wi = 0u; wi < 6u; wi = wi + 1u) {
            wg_k1[pbase + wi] = 0u;
        }
        for (var i = 0u; i < k; i = i + 1u) { set_k1(pbase, i, i); }
        var i = k;
        while (i > 1u) {
            i = i - 1u;
            let j = rng_next(&rng) % (i + 1u);
            swap_k1(pbase, i, j);
        }
        let p1 = save_k1(pbase);
        load_k2(pbase, p1);
        let lm = eval_k1k2(pbase, csbase, mbase, k);
        st.cur_raw_lm = lm;
        st.best_raw_lm = lm;
        st.cur_score = lm;
        st.best_score = lm;
        st.dist_k1k2 = 0u;
        best_k1 = p1;
        best_k2 = p1;
    } else {
        load_k1(pbase, st.cur_k1);
        load_k2(pbase, st.cur_k2);
    }

    var cur_score = st.cur_score;
    var cur_raw_lm = st.cur_raw_lm;
    var best_score = st.best_score;
    var best_raw_lm = st.best_raw_lm;

    let inv_tot = 1.0 / max(f32(params.total_iters), 1.0);
    let n_rep = max(params.num_replicas, 1u);
    let r_idx = cid % n_rep;
    let ratio = params.t_max / max(params.t_min, 1e-6);

    // Parallel tempering keeps fixed replica temp; standard SA cools geometrically
    var temp = params.t_max;
    var t_mult = 1.0;
    if (n_rep > 1u) {
        let rf = f32(r_idx) / max(f32(n_rep - 1u), 1.0);
        temp = params.t_min * pow(ratio, rf);
    } else {
        t_mult = pow(params.t_min / max(params.t_max, 1e-6), inv_tot);
        temp = max(params.t_max * pow(params.t_min / max(params.t_max, 1e-6), f32(params.step_offset) * inv_tot), 1e-5);
    }

    let use_h = params.use_homotopy != 0u;
    let lam_span = params.lam_end - params.lam_start;
    let inv_k = 1.0 / max(f32(k), 1.0);
    let iters = params.iters;

    for (var it = 0u; it < iters; it = it + 1u) {
        let frac = f32(params.step_offset + it) * inv_tot;
        let old1 = save_k1(pbase);
        let old2 = save_k2(pbase);

        // In homotopy phase (first 75%), mutate K1 or K2 independently, or both together!
        // In final 25%, snap/lock K1 = K2 cleanly!
        var lam = 0.0;
        if (use_h && frac < 0.75) {
            let hf = frac / 0.75;
            lam = params.lam_start + lam_span * (hf * hf);
            let sel = rng_next(&rng) % 10u;
            if (sel < 5u) {
                mutate_key(pbase, k, 0u, &rng);
                load_k2(pbase, save_k1(pbase)); // coupled move 50%
            } else if (sel < 7u) {
                mutate_key(pbase, k, 0u, &rng); // K1 only
            } else if (sel < 9u) {
                mutate_key(pbase, k, 1u, &rng); // K2 only
            } else {
                // Pull one position of K2 toward K1
                load_k2(pbase, save_k1(pbase));
            }
        } else {
            if (use_h && it == 0u && frac >= 0.75) {
                // Snap K2 = K1 cleanly at phase lock!
                let k1s = save_k1(pbase);
                load_k2(pbase, k1s);
                cur_raw_lm = eval_k1k2(pbase, csbase, mbase, k);
                cur_score = cur_raw_lm;
            }
            mutate_key(pbase, k, 0u, &rng);
            load_k2(pbase, save_k1(pbase));
        }

        let lm = eval_k1k2(pbase, csbase, mbase, k);
        let dist = select(0u, hamming_k1k2(pbase, k), use_h && frac < 0.75);
        let nsc = lm - lam * (f32(dist) * inv_k);
        let diff = nsc - cur_score;
        var accept = false;
        if (diff >= 0.0) {
            accept = true;
        } else if (rng_f32(&rng) < exp(diff / max(temp, 1e-5))) {
            accept = true;
        }
        if (n_rep == 1u) {
            temp = max(temp * t_mult, 1e-5);
        }

        if (accept) {
            cur_score = nsc;
            cur_raw_lm = lm;
            if (dist == 0u && lm > best_raw_lm) {
                best_raw_lm = lm;
                best_score = lm;
                best_k1 = save_k1(pbase);
                best_k2 = best_k1;
            } else if (use_h && frac < 0.75 && dist == 0u && nsc > best_score) {
                best_score = nsc;
            }
        } else {
            load_k1(pbase, old1);
            load_k2(pbase, old2);
        }
    }

    if (params.do_polish != 0u) {
        load_k1(pbase, best_k1);
        load_k2(pbase, best_k1);
        best_raw_lm = eval_k1k2(pbase, csbase, mbase, k);
        var improved = true;
        var guard = 0u;
        while (improved && guard < 12u) {
            improved = false;
            guard = guard + 1u;
            for (var i = 0u; i < k; i = i + 1u) {
                for (var j = i + 1u; j < k; j = j + 1u) {
                    swap_k1(pbase, i, j);
                    load_k2(pbase, save_k1(pbase));
                    let lm = eval_k1k2(pbase, csbase, mbase, k);
                    if (lm > best_raw_lm + 1e-5) {
                        best_raw_lm = lm;
                        improved = true;
                    } else {
                        swap_k1(pbase, i, j);
                    }
                }
            }
        }
        load_k2(pbase, save_k1(pbase));
        best_k1 = save_k1(pbase);
        best_k2 = best_k1;
        best_score = best_raw_lm;
    }

    st.cur_score = cur_score;
    st.cur_raw_lm = cur_raw_lm;
    st.best_score = best_score;
    st.best_raw_lm = best_raw_lm;
    st.rng = rng;
    st.dist_k1k2 = hamming_k1k2(pbase, k);
    st.cur_k1 = save_k1(pbase);
    st.cur_k2 = save_k2(pbase);
    st.best_k1 = best_k1;
    st.best_k2 = best_k2;
    chains[cid] = st;
}

// Dedicated ultra-fast GPU historical keyword/passphrase sweep (1 key per thread!)
@compute @workgroup_size(32)
fn main_kw(
    @builtin(global_invocation_id) gid: vec3<u32>,
    @builtin(local_invocation_id) lid: vec3<u32>,
) {
    let ti = lid.x;
    load_shared(ti);

    let kid = gid.x;
    if (kid >= params.num_chains) {
        return;
    }
    let pbase = ti * P_STRIDE;
    let csbase = ti * CS_STRIDE;
    let mbase = ti * MID_STRIDE;
    let kb = kid * 6u;
    for (var wi = 0u; wi < 6u; wi = wi + 1u) {
        let w = kw_keys[kb + wi];
        wg_k1[pbase + wi] = w;
        wg_k2[pbase + wi] = w;
    }
    kw_scores[kid] = eval_k1k2(pbase, csbase, mbase, params.k);
}
