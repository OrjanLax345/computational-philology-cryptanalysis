// Hunt 20B — GPU Forge v3: ADFGX Digraph-Pair Bigram IC (biIC) + Parallel Tempering
//
// Major v3 upgrades over Hunt 18A:
//   1. EXACT zero-collision 625-bucket digraph-pair Bigram IC (`biIC`) packed u8 in on-chip LDS!
//      100% Polybius-invariant! Directly crushes the unigram-IC overfitting wall at odd k=19..22!
//   2. Sentinel masking: any symbol >= 5 ('?') is skipped cleanly (supports MAR29 key-2 no74/no1!).
//   3. Composite scorer: w_ic * IC + w_ent * NegEnt + w_bi * biIC.
//   4. Parallel Tempering (Replica Exchange) temperature ladder (cid % num_replicas).
//
// Total LDS (WG_SIZE = 32, native RDNA 1 wave32):
//   wg_ct:    128 u32 =    512 B  (packed u8, up to 512 chars!)
//   wg_ord:   192 u32 =    768 B  (32 * 6, k <= 24)
//   wg_cs:    192 u32 =    768 B  (32 * 6, relative col_start <= 255)
//   wg_hist:  800 u32 =  3,200 B  (32 * 25, exact 25-symbol unigram counts)
//   wg_bi:  5,024 u32 = 20,096 B  (32 * 157, exact 625-bucket u8-packed bigram counts!)
//   TOTAL = 25,344 B (<= 32,768 B Vulkan limit!)

const WG_SIZE: u32 = 32u;
const MAX_CT_U32: u32 = 128u; // 512 bytes
const P_STRIDE: u32 = 6u;
const H_STRIDE: u32 = 25u;
const BI_STRIDE: u32 = 157u;  // 157 * 4 = 628 >= 625 buckets

struct AdfgxParams {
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
    t_min: f32,
    t_max: f32,
    w_ic: f32,
    w_ent: f32,
    w_bi: f32,
    _pad0: f32,
    msg_off: array<vec4<u32>, 2>,
    msg_len: array<vec4<u32>, 2>,
};

struct AdfgxState {
    best_score: f32,
    cur_score: f32,
    best_ic: f32,
    best_bi_ic: f32,
    rng: u32,
    _pad0: u32,
    cur_ord: array<u32, 6>,
    best_ord: array<u32, 6>,
};

@group(0) @binding(0)
var<uniform> params: AdfgxParams;

@group(0) @binding(1)
var<storage, read> ct_data: array<u32>; // unpacked 0..4, 5='?' sentinel, len <= 512

@group(0) @binding(2)
var<storage, read_write> chains: array<AdfgxState>;

@group(0) @binding(3)
var<storage, read> kw_keys: array<u32>;

@group(0) @binding(4)
var<storage, read_write> kw_scores: array<f32>;

var<workgroup> wg_ct: array<u32, 128>;
var<workgroup> wg_ord: array<u32, 192>;
var<workgroup> wg_cs: array<u32, 192>;
var<workgroup> wg_hist: array<u32, 800>;
var<workgroup> wg_bi: array<u32, 5024>;

fn rng_next(state: ptr<function, u32>) -> u32 {
    let old = *state;
    *state = old * 747796405u + 2891336453u;
    let word = ((old >> ((old >> 28u) + 4u)) ^ old) * 277803737u;
    return (word >> 22u) ^ word;
}

fn rng_f32(state: ptr<function, u32>) -> f32 {
    return f32(rng_next(state) >> 8u) * (1.0 / 16777216.0);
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

// Returns vec3<f32>(composite_score, ic, bi_ic)
fn eval_adfgx(hbase: u32, pbase: u32, bbase: u32, k: u32) -> vec3<f32> {
    for (var i = 0u; i < 25u; i = i + 1u) { wg_hist[hbase + i] = 0u; }
    let use_bi = params.w_bi > 0.0;
    if (use_bi) {
        for (var i = 0u; i < BI_STRIDE; i = i + 1u) { wg_bi[bbase + i] = 0u; }
    }

    var ic_sum = 0u;
    var bi_sum = 0u;
    var tot_u = 0u;
    var tot_b = 0u;
    let nm = params.num_msgs;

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
        var have_dig = 0u;
        var prev_dig = 0u;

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
                        let hv = wg_hist[hbase + d];
                        ic_sum = ic_sum + hv;
                        wg_hist[hbase + d] = hv + 1u;
                        tot_u = tot_u + 1u;
                        if (use_bi) {
                            if (have_dig != 0u) {
                                let bi = prev_dig * 25u + d;
                                let wi = bbase + (bi >> 2u);
                                let sh = (bi & 3u) * 8u;
                                let w = wg_bi[wi];
                                let bv = (w >> sh) & 0xffu;
                                bi_sum = bi_sum + bv;
                                wg_bi[wi] = (w & ~(0xffu << sh)) | ((bv + 1u) << sh);
                                tot_b = tot_b + 1u;
                            }
                            prev_dig = d;
                            have_dig = 1u;
                        }
                    } else {
                        have_dig = 0u;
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
                    let hv = wg_hist[hbase + d];
                    ic_sum = ic_sum + hv;
                    wg_hist[hbase + d] = hv + 1u;
                    tot_u = tot_u + 1u;
                    if (use_bi) {
                        if (have_dig != 0u) {
                            let bi = prev_dig * 25u + d;
                            let wi = bbase + (bi >> 2u);
                            let sh = (bi & 3u) * 8u;
                            let w = wg_bi[wi];
                            let bv = (w >> sh) & 0xffu;
                            bi_sum = bi_sum + bv;
                            wg_bi[wi] = (w & ~(0xffu << sh)) | ((bv + 1u) << sh);
                            tot_b = tot_b + 1u;
                        }
                        prev_dig = d;
                        have_dig = 1u;
                    }
                } else {
                    have_dig = 0u;
                }
                pair_have = 0u;
            }
        }
    }

    let fu = f32(tot_u);
    let ic = select(0.0, (2.0 * f32(ic_sum)) / (fu * (fu - 1.0)), tot_u > 1u);
    let fb = f32(tot_b);
    let bi_ic = select(0.0, (2.0 * f32(bi_sum)) / (fb * (fb - 1.0)), tot_b > 1u);

    var neg_ent = 0.0;
    if (params.w_ent > 0.0 && tot_u > 0u) {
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

    let sc = params.w_ic * ic + params.w_ent * neg_ent + params.w_bi * bi_ic;
    return vec3<f32>(sc, ic, bi_ic);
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
    let bbase = ti * BI_STRIDE;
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
        let r = eval_adfgx(hbase, pbase, bbase, k);
        st.cur_score = r.x;
        st.best_score = r.x;
        st.best_ic = r.y;
        st.best_bi_ic = r.z;
        packed_best = save_ord(pbase);
    } else {
        load_ord(pbase, st.cur_ord);
    }

    var cur_score = st.cur_score;
    var best_score = st.best_score;
    var best_ic = st.best_ic;
    var best_bi_ic = st.best_bi_ic;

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
        let r = eval_adfgx(hbase, pbase, bbase, k);
        let diff = r.x - cur_score;
        var accept = false;
        if (diff >= 0.0) {
            accept = true;
        } else if (rng_f32(&rng) < exp(diff / max(temp, 1e-7))) {
            accept = true;
        }
        if (n_rep == 1u) {
            temp = max(temp * t_mult, 1e-7);
        }
        if (accept) {
            cur_score = r.x;
            if (r.x > best_score) {
                best_score = r.x;
                best_ic = r.y;
                best_bi_ic = r.z;
                packed_best = save_ord(pbase);
            }
        } else {
            load_ord(pbase, old);
        }
    }

    if (params.do_polish != 0u) {
        load_ord(pbase, packed_best);
        var improved = true;
        var guard = 0u;
        while (improved && guard < 12u) {
            improved = false;
            guard = guard + 1u;
            for (var i = 0u; i < k; i = i + 1u) {
                for (var j = i + 1u; j < k; j = j + 1u) {
                    swap_ord(pbase, i, j);
                    let r = eval_adfgx(hbase, pbase, bbase, k);
                    if (r.x > best_score + 1e-7) {
                        best_score = r.x;
                        best_ic = r.y;
                        best_bi_ic = r.z;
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
    st.best_bi_ic = best_bi_ic;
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
    let bbase = ti * BI_STRIDE;
    let kb = kid * 6u;
    for (var wi = 0u; wi < 6u; wi = wi + 1u) { wg_ord[pbase + wi] = kw_keys[kb + wi]; }
    kw_scores[kid] = eval_adfgx(hbase, pbase, bbase, params.k).x;
}
