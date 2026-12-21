// Hunt 21B — Strike 1A (Fixed-Square ADFGX Single-Columnar) + Strike 1B (Coupled-German-in-Loop ADFGX!)
//
// Major v4 breakthrough:
//   Actual German i8 trigram fitness (17.6 KB L0/L1/L2 cached!) runs INSIDE the ADFGX
//   transposition SA loop! Each transposition candidate builds digraphs -> frequency-ranks
//   them to German E,N,I,R,S,A,T,D,H,U... -> runs fast in-shader 5x5 swap hill-climb ->
//   scores real German trigrams directly, bypassing the +25% fake-IC overfitting trap!
//
// Total LDS (WG_SIZE = 32, native RDNA 1 wave32):
//   wg_ct:    128 u32 =    512 B  (packed u8, <= 512 chars)
//   wg_ord:   192 u32 =    768 B  (32 * 6, k <= 24)
//   wg_cs:    192 u32 =    768 B  (32 * 6, relative col_start <= 255)
//   wg_hist:  800 u32 =  3,200 B  (32 * 25, exact 25-digraph histogram)
//   wg_dig: 2,048 u32 =  8,192 B  (32 * 64, packed u8, up to 256 digraphs/sentinels per thread!)
//   wg_map:   224 u32 =    896 B  (32 * 7, packed u8, 25 digraph -> letter map)
//   TOTAL = 14,336 B (14.0 KB -> super high RDNA 1 wave32 occupancy!)

const WG_SIZE: u32 = 32u;
const MAX_CT_U32: u32 = 128u;
const P_STRIDE: u32 = 6u;
const H_STRIDE: u32 = 25u;
const DIG_STRIDE: u32 = 64u;  // 256 bytes max (<= 512 CT chars / 2 + msg sentinels)
const MAP_STRIDE: u32 = 7u;   // 28 bytes (>= 25 digraph slots)

struct CoupledParams {
    k: u32,
    iters: u32,
    step_offset: u32,
    total_iters: u32,
    num_msgs: u32,
    num_chains: u32,
    seed: u32,
    num_replicas: u32,
    do_init: u32,
    do_polish: u32,
    mode: u32,          // 0 = fixed_sq_tg, 1 = coupled_german_tg, 2 = fast_rank_only (for KW sweep)
    poly_passes: u32,   // in-shader 5x5 swap hill-climb passes over top-N symbols
    top_n_sym: u32,     // top-N frequent symbols to swap (e.g. 12..18)
    _pad0: u32,
    t_min: f32,
    t_max: f32,
    tg_scale: f32,
    tg_offset: f32,
    alpha_ic: f32,      // hybrid weight on (IC + 0.05*NegEnt)*15.0 (0.0 = pure German trigrams!)
    _pad1: f32,
    msg_off: array<vec4<u32>, 2>,
    msg_len: array<vec4<u32>, 2>,
    fixed_sq: array<vec4<u32>, 7>, // 25 letters (0..25), packed 4 per vec4 lane
};

struct CoupledState {
    best_score: f32,
    cur_score: f32,
    best_ic: f32,
    best_tg: f32,
    rng: u32,
    _pad0: u32,
    cur_ord: array<u32, 6>,
    best_ord: array<u32, 6>,
};

@group(0) @binding(0)
var<uniform> params: CoupledParams;

@group(0) @binding(1)
var<storage, read> ct_data: array<u32>;

@group(0) @binding(2)
var<storage, read> tg_i8_packed: array<u32>;

@group(0) @binding(3)
var<storage, read_write> chains: array<CoupledState>;

@group(0) @binding(4)
var<storage, read> kw_keys: array<u32>;

@group(0) @binding(5)
var<storage, read_write> kw_scores: array<f32>;

var<workgroup> wg_ct: array<u32, 128>;
var<workgroup> wg_ord: array<u32, 192>;
var<workgroup> wg_cs: array<u32, 192>;
var<workgroup> wg_hist: array<u32, 800>;
var<workgroup> wg_dig: array<u32, 2048>;
var<workgroup> wg_map: array<u32, 224>;

fn de_rank(r: u32) -> u32 {
    // E N I R S A T D H U L G C O M W F B K Z V P J X Q
    switch r {
        case 0u: { return 4u; }
        case 1u: { return 13u; }
        case 2u: { return 8u; }
        case 3u: { return 17u; }
        case 4u: { return 18u; }
        case 5u: { return 0u; }
        case 6u: { return 19u; }
        case 7u: { return 3u; }
        case 8u: { return 7u; }
        case 9u: { return 20u; }
        case 10u: { return 11u; }
        case 11u: { return 6u; }
        case 12u: { return 2u; }
        case 13u: { return 14u; }
        case 14u: { return 12u; }
        case 15u: { return 22u; }
        case 16u: { return 5u; }
        case 17u: { return 1u; }
        case 18u: { return 10u; }
        case 19u: { return 25u; }
        case 20u: { return 21u; }
        case 21u: { return 15u; }
        case 22u: { return 9u; }
        case 23u: { return 23u; }
        default: { return 16u; }
    }
}

fn rng_next(state: ptr<function, u32>) -> u32 {
    let old = *state;
    *state = old * 747796405u + 2891336453u;
    let word = ((old >> ((old >> 28u) + 4u)) ^ old) * 277803737u;
    return (word >> 22u) ^ word;
}

fn rng_f32(state: ptr<function, u32>) -> f32 {
    return f32(rng_next(state) >> 8u) * (1.0 / 16777216.0);
}

fn tg_i8(idx: u32) -> i32 {
    let w = tg_i8_packed[idx >> 2u];
    let sh = (3u - (idx & 3u)) * 8u;
    return bitcast<i32>(w << sh) >> 24u;
}

fn get_ct(pos: u32) -> u32 { return (wg_ct[pos >> 2u] >> ((pos & 3u) * 8u)) & 0xffu; }
fn get_ord(pbase: u32, idx: u32) -> u32 { return (wg_ord[pbase + (idx >> 2u)] >> ((idx & 3u) * 8u)) & 0xffu; }
fn set_ord(pbase: u32, idx: u32, val: u32) {
    let wi = pbase + (idx >> 2u);
    let sh = (idx & 3u) * 8u;
    wg_ord[wi] = (wg_ord[wi] & ~(0xffu << sh)) | (val << sh);
}
fn get_cs(pbase: u32, idx: u32) -> u32 { return (wg_cs[pbase + (idx >> 2u)] >> ((idx & 3u) * 8u)) & 0xffu; }
fn set_cs(pbase: u32, idx: u32, val: u32) {
    let wi = pbase + (idx >> 2u);
    let sh = (idx & 3u) * 8u;
    wg_cs[wi] = (wg_cs[wi] & ~(0xffu << sh)) | (val << sh);
}
fn get_dig(dbase: u32, idx: u32) -> u32 { return (wg_dig[dbase + (idx >> 2u)] >> ((idx & 3u) * 8u)) & 0xffu; }
fn set_dig(dbase: u32, idx: u32, val: u32) {
    let wi = dbase + (idx >> 2u);
    let sh = (idx & 3u) * 8u;
    wg_dig[wi] = (wg_dig[wi] & ~(0xffu << sh)) | (val << sh);
}
fn get_map(mbase: u32, idx: u32) -> u32 { return (wg_map[mbase + (idx >> 2u)] >> ((idx & 3u) * 8u)) & 0xffu; }
fn set_map(mbase: u32, idx: u32, val: u32) {
    let wi = mbase + (idx >> 2u);
    let sh = (idx & 3u) * 8u;
    wg_map[wi] = (wg_map[wi] & ~(0xffu << sh)) | (val << sh);
}
fn swap_map(mbase: u32, a: u32, b: u32) {
    let va = get_map(mbase, a);
    let vb = get_map(mbase, b);
    set_map(mbase, a, vb);
    set_map(mbase, b, va);
}
fn swap_ord(pbase: u32, a: u32, b: u32) {
    let va = get_ord(pbase, a);
    let vb = get_ord(pbase, b);
    set_ord(pbase, a, vb);
    set_ord(pbase, b, va);
}
fn save_ord(pbase: u32) -> array<u32, 6> {
    var out: array<u32, 6>;
    for (var wi = 0u; wi < 6u; wi = wi + 1u) { out[wi] = wg_ord[pbase + wi]; }
    return out;
}
fn load_ord(pbase: u32, src: array<u32, 6>) {
    for (var wi = 0u; wi < 6u; wi = wi + 1u) { wg_ord[pbase + wi] = src[wi]; }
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
fn fixed_sq_i(i: u32) -> u32 {
    let v = params.fixed_sq[i >> 2u];
    let lane = i & 3u;
    if (lane == 0u) { return v.x; }
    if (lane == 1u) { return v.y; }
    if (lane == 2u) { return v.z; }
    return v.w;
}

fn score_dig_i8(dbase: u32, dlen: u32, mbase: u32) -> i32 {
    var sum = 0i;
    var run = 0u;
    var p2 = 0u;
    var p1 = 0u;
    for (var i = 0u; i < dlen; i = i + 1u) {
        let d = get_dig(dbase, i);
        if (d < 25u) {
            let ch = get_map(mbase, d);
            if (run >= 2u) {
                sum = sum + tg_i8((p2 * 26u + p1) * 26u + ch);
            }
            p2 = p1;
            p1 = ch;
            run = run + 1u;
        } else {
            run = 0u;
        }
    }
    return sum;
}

// Build digraph stream (with 255 sentinels on msg boundary or '?') + histogram + IC + NegEnt
// Returns vec4<f32>(composite_score, ic, tg_f32, 0.0)
fn eval_adfgx_coupled(pbase: u32, hbase: u32, dbase: u32, mbase: u32, k: u32, rng: ptr<function, u32>) -> vec3<f32> {
    let fixed_mode = params.mode == 0u;
    if (!fixed_mode) {
        for (var i = 0u; i < 25u; i = i + 1u) { wg_hist[hbase + i] = 0u; }
    }

    var dlen = 0u;
    var tot_u = 0u;
    var ic_sum = 0u;
    var tg_cnt = 0u;
    let nm = params.num_msgs;

    // For fixed_sq mode we can score directly in 1 pass without storing wg_dig!
    var f_sum = 0i;
    var f_cnt = 0u;

    for (var mi = 0u; mi < nm; mi = mi + 1u) {
        let moff = msg_off_i(mi);
        let n = msg_len_i(mi);
        let rows = n / k;
        let rem = n - rows * k;

        var pos = 0u;
        for (var j = 0u; j < k; j = j + 1u) {
            let c = get_ord(pbase, j);
            set_cs(pbase, c, pos);
            pos = pos + rows + select(0u, 1u, c < rem);
        }

        var pair_have = 0u;
        var prev_sym = 0u;
        var run = 0u;
        var p2 = 0u;
        var p1 = 0u;

        for (var r = 0u; r < rows; r = r + 1u) {
            let r_off = moff + r;
            for (var c = 0u; c < k; c = c + 1u) {
                let sym = get_ct(r_off + get_cs(pbase, c));
                if (pair_have == 0u) {
                    prev_sym = sym;
                    pair_have = 1u;
                } else {
                    if (prev_sym < 5u && sym < 5u) {
                        let d = prev_sym * 5u + sym;
                        if (fixed_mode) {
                            let ch = fixed_sq_i(d);
                            if (run >= 2u) { f_sum = f_sum + tg_i8((p2 * 26u + p1) * 26u + ch); f_cnt = f_cnt + 1u; }
                            p2 = p1; p1 = ch; run = run + 1u;
                        } else {
                            let hv = wg_hist[hbase + d];
                            ic_sum = ic_sum + hv;
                            wg_hist[hbase + d] = hv + 1u;
                            tot_u = tot_u + 1u;
                            set_dig(dbase, dlen, d);
                            dlen = dlen + 1u;
                            if (run >= 2u) { tg_cnt = tg_cnt + 1u; }
                            run = run + 1u;
                        }
                    } else {
                        if (!fixed_mode) { set_dig(dbase, dlen, 255u); dlen = dlen + 1u; }
                        run = 0u;
                    }
                    pair_have = 0u;
                }
            }
        }
        for (var c = 0u; c < rem; c = c + 1u) {
            let sym = get_ct(moff + rows + get_cs(pbase, c));
            if (pair_have == 0u) {
                prev_sym = sym;
                pair_have = 1u;
            } else {
                if (prev_sym < 5u && sym < 5u) {
                    let d = prev_sym * 5u + sym;
                    if (fixed_mode) {
                        let ch = fixed_sq_i(d);
                        if (run >= 2u) { f_sum = f_sum + tg_i8((p2 * 26u + p1) * 26u + ch); f_cnt = f_cnt + 1u; }
                        p2 = p1; p1 = ch; run = run + 1u;
                    } else {
                        let hv = wg_hist[hbase + d];
                        ic_sum = ic_sum + hv;
                        wg_hist[hbase + d] = hv + 1u;
                        tot_u = tot_u + 1u;
                        set_dig(dbase, dlen, d);
                        dlen = dlen + 1u;
                        if (run >= 2u) { tg_cnt = tg_cnt + 1u; }
                        run = run + 1u;
                    }
                } else {
                    if (!fixed_mode) { set_dig(dbase, dlen, 255u); dlen = dlen + 1u; }
                    run = 0u;
                }
                pair_have = 0u;
            }
        }
        if (!fixed_mode && mi + 1u < nm) {
            set_dig(dbase, dlen, 255u);
            dlen = dlen + 1u;
        }
    }

    if (fixed_mode) {
        let tg = select(-10.0, (f32(f_sum) / f32(f_cnt)) * params.tg_scale + params.tg_offset, f_cnt > 0u);
        return vec3<f32>(tg, 0.0, tg);
    }

    let fu = f32(tot_u);
    let ic = select(0.0, (2.0 * f32(ic_sum)) / (fu * (fu - 1.0)), tot_u > 1u);
    var neg_ent = 0.0;
    if (params.alpha_ic > 0.0 && tot_u > 0u) {
        var ent = 0.0;
        let inv_u = 1.0 / fu;
        for (var i = 0u; i < 25u; i = i + 1u) {
            let h = wg_hist[hbase + i];
            if (h > 0u) {
                let p = f32(h) * inv_u;
                ent = ent - p * log(p);
            }
        }
        neg_ent = -ent;
    }

    // Frequency-rank initialize wg_map[digraph] -> German letter rank order
    var used = 0u;
    var ranked: array<u32, 25>;
    for (var r = 0u; r < 25u; r = r + 1u) {
        var best_d = 0u;
        var best_h = 0u;
        var first = true;
        for (var d = 0u; d < 25u; d = d + 1u) {
            if ((used & (1u << d)) == 0u) {
                let h = wg_hist[hbase + d];
                if (first || h > best_h) {
                    best_h = h;
                    best_d = d;
                    first = false;
                }
            }
        }
        used = used | (1u << best_d);
        ranked[r] = best_d;
        set_map(mbase, best_d, de_rank(r));
    }

    var best_isum = score_dig_i8(dbase, dlen, mbase);

    // In-shader coupled 5x5 Polybius swap hill-climb on top_n_sym most frequent digraphs!
    if (params.mode == 1u && params.poly_passes > 0u) {
        let tn = min(params.top_n_sym, 25u);
        let passes = params.poly_passes;
        for (var pp = 0u; pp < passes; pp = pp + 1u) {
            let a = rng_next(rng) % tn;
            var b = rng_next(rng) % min(tn + 4u, 25u);
            if (a == b) { b = (a + 1u) % 25u; }
            let da = ranked[a];
            let db = ranked[b];
            swap_map(mbase, da, db);
            let s = score_dig_i8(dbase, dlen, mbase);
            if (s >= best_isum) {
                best_isum = s;
            } else {
                swap_map(mbase, da, db);
            }
        }
    }

    let tg = select(-10.0, (f32(best_isum) / f32(tg_cnt)) * params.tg_scale + params.tg_offset, tg_cnt > 0u);
    let sc = tg + params.alpha_ic * 15.0 * (ic + 0.05 * neg_ent);
    return vec3<f32>(sc, ic, tg);
}

fn mutate_ord(pbase: u32, k: u32, rng: ptr<function, u32>) {
    let mv = rng_next(rng) % 12u;
    let a = rng_next(rng) % k;
    var b = rng_next(rng) % k;
    if (a == b) { b = (a + 1u) % k; }
    if (mv < 6u) {
        swap_ord(pbase, a, b);
    } else if (mv < 8u) {
        let tmp = get_ord(pbase, a);
        if (a < b) {
            for (var i = a; i < b; i = i + 1u) { set_ord(pbase, i, get_ord(pbase, i + 1u)); }
        } else {
            var i = a;
            while (i > b) { set_ord(pbase, i, get_ord(pbase, i - 1u)); i = i - 1u; }
        }
        set_ord(pbase, b, tmp);
    } else if (mv < 10u) {
        var lo = min(a, b);
        var hi = max(a, b);
        while (lo < hi) { swap_ord(pbase, lo, hi); lo = lo + 1u; hi = hi - 1u; }
    } else {
        let blen = 1u + (rng_next(rng) % max(1u, k / 3u));
        let span = k - blen + 1u;
        let p1 = rng_next(rng) % span;
        let p2 = rng_next(rng) % span;
        if (p1 != p2) {
            for (var i = 0u; i < blen; i = i + 1u) { swap_ord(pbase, p1 + i, p2 + i); }
        }
    }
}

fn load_ct_shared(ti: u32) {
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
    load_ct_shared(ti);
    let cid = gid.x;
    if (cid >= params.num_chains) { return; }

    let k = params.k;
    let pbase = ti * P_STRIDE;
    let hbase = ti * H_STRIDE;
    let dbase = ti * DIG_STRIDE;
    let mbase = ti * MAP_STRIDE;
    var st = chains[cid];
    var rng = st.rng;
    var packed_best = st.best_ord;

    if (params.do_init != 0u) {
        rng = (cid + 1u) * 747796405u ^ params.seed * 2654435761u ^ 0x9e3779b9u;
        let _w = rng_next(&rng);
        for (var wi = 0u; wi < 6u; wi = wi + 1u) { wg_ord[pbase + wi] = 0u; }
        for (var i = 0u; i < k; i = i + 1u) { set_ord(pbase, i, i); }
        var i = k;
        while (i > 1u) {
            i = i - 1u;
            let j = rng_next(&rng) % (i + 1u);
            swap_ord(pbase, i, j);
        }
        let r = eval_adfgx_coupled(pbase, hbase, dbase, mbase, k, &rng);
        st.cur_score = r.x;
        st.best_score = r.x;
        st.best_ic = r.y;
        st.best_tg = r.z;
        packed_best = save_ord(pbase);
    } else {
        load_ord(pbase, st.cur_ord);
    }

    var cur_score = st.cur_score;
    var best_score = st.best_score;
    var best_ic = st.best_ic;
    var best_tg = st.best_tg;

    let inv_tot = 1.0 / max(f32(params.total_iters), 1.0);
    let n_rep = max(params.num_replicas, 1u);
    let r_idx = cid % n_rep;
    let ratio = params.t_max / max(params.t_min, 1e-7);

    var temp = params.t_max;
    var t_mult = 1.0;
    if (n_rep > 1u) {
        let rf = f32(r_idx) / max(f32(n_rep - 1u), 1.0);
        temp = params.t_min * pow(ratio, rf);
    } else {
        t_mult = pow(params.t_min / max(params.t_max, 1e-7), inv_tot);
        temp = max(params.t_max * pow(params.t_min / max(params.t_max, 1e-7), f32(params.step_offset) * inv_tot), 1e-7);
    }

    let iters = params.iters;
    for (var it = 0u; it < iters; it = it + 1u) {
        let old = save_ord(pbase);
        mutate_ord(pbase, k, &rng);
        let r = eval_adfgx_coupled(pbase, hbase, dbase, mbase, k, &rng);
        let diff = r.x - cur_score;
        var accept = false;
        if (diff >= 0.0) {
            accept = true;
        } else if (rng_f32(&rng) < exp(diff / max(temp, 1e-7))) {
            accept = true;
        }
        if (n_rep == 1u) { temp = max(temp * t_mult, 1e-7); }
        if (accept) {
            cur_score = r.x;
            if (r.x > best_score) {
                best_score = r.x;
                best_ic = r.y;
                best_tg = r.z;
                packed_best = save_ord(pbase);
            }
        } else {
            load_ord(pbase, old);
        }
    }

    if (params.do_polish != 0u && params.mode == 0u) {
        load_ord(pbase, packed_best);
        var improved = true;
        var guard = 0u;
        while (improved && guard < 10u) {
            improved = false;
            guard = guard + 1u;
            for (var i = 0u; i < k; i = i + 1u) {
                for (var j = i + 1u; j < k; j = j + 1u) {
                    swap_ord(pbase, i, j);
                    let r = eval_adfgx_coupled(pbase, hbase, dbase, mbase, k, &rng);
                    if (r.x > best_score + 1e-6) {
                        best_score = r.x;
                        best_ic = r.y;
                        best_tg = r.z;
                        improved = true;
                    } else {
                        swap_ord(pbase, i, j);
                    }
                }
            }
        }
        packed_best = save_ord(pbase);
    }

    st.cur_score = cur_score;
    st.best_score = best_score;
    st.best_ic = best_ic;
    st.best_tg = best_tg;
    st.rng = rng;
    st.cur_ord = save_ord(pbase);
    st.best_ord = packed_best;
    chains[cid] = st;
}

@compute @workgroup_size(32)
fn main_kw(
    @builtin(global_invocation_id) gid: vec3<u32>,
    @builtin(local_invocation_id) lid: vec3<u32>,
) {
    let ti = lid.x;
    load_ct_shared(ti);
    let kid = gid.x;
    if (kid >= params.num_chains) { return; }
    let pbase = ti * P_STRIDE;
    let hbase = ti * H_STRIDE;
    let dbase = ti * DIG_STRIDE;
    let mbase = ti * MAP_STRIDE;
    let kb = kid * 6u;
    for (var wi = 0u; wi < 6u; wi = wi + 1u) { wg_ord[pbase + wi] = kw_keys[kb + wi]; }
    var rng = kid * 747796405u + 12345u;
    kw_scores[kid] = eval_adfgx_coupled(pbase, hbase, dbase, mbase, params.k, &rng).x;
}
