// Hunt 18A v2 — High-Occupancy RX 5700 XT WGSL Compute Kernel for ADFGX Transposition SA
//
// Optimizations vs v1 (61.4M evals/s -> target 150-400M+ evals/s):
//   1. LDS cut from 27.1 KB -> 9.86 KB (2.75x lower!) -> ~6 workgroups/CU (384 threads/CU)
//      - wg_ct:   packed 4x u8/u32  (  384 B)
//      - wg_ord:  packed 4x u8/u32  (1,536 B, stride 6)
//      - wg_cs:   packed 4x u8/u32  (1,536 B, stride 6; stores col_start - moff <= 183)
//      - wg_hist: unpacked u32      (6,400 B, stride 25 -> coprime to 32 banks, 0 conflicts!)
//   2. Eliminated wg_cand & wg_best entirely: mutate wg_ord in-place, undo on reject!
//   3. Eliminated per-symbol pair_have branch in full rows (unrolled pair loop for even & odd k)!
//   4. Multiplicative geometric cooling (temp *= t_mult) replaces per-step pow()!

const WG_SIZE: u32 = 64u;
const H_STRIDE: u32 = 25u;
const P_STRIDE: u32 = 6u;   // 6 u32s = 24 bytes (max k = 24)
const MAX_CT_U32: u32 = 96u; // 96 * 4 = 384 bytes

struct Params {
    k: u32,
    iters: u32,
    step_offset: u32,
    total_iters: u32,
    metric: u32,        // 0 = pure 25-sym IC, 1 = IC + bi_weight * neg_ent, 2 = pure neg_ent
    num_msgs: u32,
    num_chains: u32,
    seed: u32,
    t0: f32,
    t1: f32,
    total_pairs: f32,
    bi_weight: f32,
    msg_off: vec4<u32>,
    msg_len: vec4<u32>,
    msg_rows: vec4<u32>,
    msg_rem: vec4<u32>,
    do_init: u32,
    do_polish: u32,
    _pad0: u32,
    _pad1: u32,
};

struct ChainState {
    best_score: f32,
    best_ic: f32,
    best_aux: f32,
    cur_score: f32,
    rng: u32,
    _pad0: u32,
    cur_ord: array<u32, 6>,
    best_ord: array<u32, 6>,
};

@group(0) @binding(0)
var<uniform> params: Params;

@group(0) @binding(1)
var<storage, read> ct_data: array<u32>; // unpacked 0..4, packed into wg_ct at shader start

@group(0) @binding(2)
var<storage, read_write> chains: array<ChainState>;

// Total LDS = 384 + 1536 + 1536 + 6400 = 9,856 bytes (~9.6 KB per WG!)
var<workgroup> wg_ct: array<u32, 96>;
var<workgroup> wg_ord: array<u32, 384>;   // 64 * 6
var<workgroup> wg_cs: array<u32, 384>;    // 64 * 6
var<workgroup> wg_hist: array<u32, 1600>; // 64 * 25

fn rng_next(state: ptr<function, u32>) -> u32 {
    let old = *state;
    *state = old * 747796405u + 2891336453u;
    let word = ((old >> ((old >> 28u) + 4u)) ^ old) * 277803737u;
    return (word >> 22u) ^ word;
}

fn rng_f32(state: ptr<function, u32>) -> f32 {
    return f32(rng_next(state) >> 8u) * (1.0 / 16777216.0);
}

fn get_ct(pos: u32) -> u32 {
    return (wg_ct[pos >> 2u] >> ((pos & 3u) * 8u)) & 0xffu;
}

fn get_ord(pbase: u32, idx: u32) -> u32 {
    return (wg_ord[pbase + (idx >> 2u)] >> ((idx & 3u) * 8u)) & 0xffu;
}

fn set_ord(pbase: u32, idx: u32, val: u32) {
    let wi = pbase + (idx >> 2u);
    let sh = (idx & 3u) * 8u;
    wg_ord[wi] = (wg_ord[wi] & ~(0xffu << sh)) | (val << sh);
}

fn get_cs(pbase: u32, idx: u32) -> u32 {
    return (wg_cs[pbase + (idx >> 2u)] >> ((idx & 3u) * 8u)) & 0xffu;
}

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

fn shift_ord_fwd(pbase: u32, a: u32, b: u32) {
    let tmp = get_ord(pbase, a);
    if (a < b) {
        for (var i = a; i < b; i = i + 1u) {
            set_ord(pbase, i, get_ord(pbase, i + 1u));
        }
    } else {
        var i = a;
        while (i > b) {
            set_ord(pbase, i, get_ord(pbase, i - 1u));
            i = i - 1u;
        }
    }
    set_ord(pbase, b, tmp);
}

fn rev_ord(pbase: u32, a: u32, b: u32) {
    var lo = min(a, b);
    var hi = max(a, b);
    while (lo < hi) {
        swap_ord(pbase, lo, hi);
        lo = lo + 1u;
        hi = hi - 1u;
    }
}

fn msg_off_i(i: u32) -> u32 {
    if (i == 0u) { return params.msg_off.x; }
    if (i == 1u) { return params.msg_off.y; }
    if (i == 2u) { return params.msg_off.z; }
    return params.msg_off.w;
}

fn msg_rows_i(i: u32) -> u32 {
    if (i == 0u) { return params.msg_rows.x; }
    if (i == 1u) { return params.msg_rows.y; }
    if (i == 2u) { return params.msg_rows.z; }
    return params.msg_rows.w;
}

fn msg_rem_i(i: u32) -> u32 {
    if (i == 0u) { return params.msg_rem.x; }
    if (i == 1u) { return params.msg_rem.y; }
    if (i == 2u) { return params.msg_rem.z; }
    return params.msg_rem.w;
}

fn eval_ord(hbase: u32, pbase: u32, k: u32) -> vec2<f32> {
    for (var i = 0u; i < 25u; i = i + 1u) {
        wg_hist[hbase + i] = 0u;
    }

    var ic_sum = 0u;
    let is_even = (k & 1u) == 0u;
    let nm = params.num_msgs;

    for (var mi = 0u; mi < nm; mi = mi + 1u) {
        let moff = msg_off_i(mi);
        let rows = msg_rows_i(mi);
        let rem = msg_rem_i(mi);

        // Compute relative column start offsets (fits in u8: max 183)
        var pos = 0u;
        for (var j = 0u; j < k; j = j + 1u) {
            let c = get_ord(pbase, j);
            set_cs(pbase, c, pos);
            pos = pos + rows + select(0u, 1u, c < rem);
        }

        if (is_even) {
            // Even k: every pair sits inside one row, zero pair_have branch!
            for (var r = 0u; r < rows; r = r + 1u) {
                let r_off = moff + r;
                var c = 0u;
                while (c < k) {
                    let s0 = get_ct(r_off + get_cs(pbase, c));
                    let s1 = get_ct(r_off + get_cs(pbase, c + 1u));
                    let idx = hbase + s0 * 5u + s1;
                    let v = wg_hist[idx];
                    ic_sum = ic_sum + v;
                    wg_hist[idx] = v + 1u;
                    c = c + 2u;
                }
            }
            if (rem > 0u) {
                let r_off = moff + rows;
                var c = 0u;
                while (c + 1u < rem) {
                    let s0 = get_ct(r_off + get_cs(pbase, c));
                    let s1 = get_ct(r_off + get_cs(pbase, c + 1u));
                    let idx = hbase + s0 * 5u + s1;
                    let v = wg_hist[idx];
                    ic_sum = ic_sum + v;
                    wg_hist[idx] = v + 1u;
                    c = c + 2u;
                }
            }
        } else {
            // Odd k: alternating row parity, unrolled with zero inner branch!
            var carry = 0u;
            var have_carry = false;
            let k_m1 = k - 1u;
            for (var r = 0u; r < rows; r = r + 1u) {
                let r_off = moff + r;
                if (!have_carry) {
                    var c = 0u;
                    while (c < k_m1) {
                        let s0 = get_ct(r_off + get_cs(pbase, c));
                        let s1 = get_ct(r_off + get_cs(pbase, c + 1u));
                        let idx = hbase + s0 * 5u + s1;
                        let v = wg_hist[idx];
                        ic_sum = ic_sum + v;
                        wg_hist[idx] = v + 1u;
                        c = c + 2u;
                    }
                    carry = get_ct(r_off + get_cs(pbase, k_m1));
                    have_carry = true;
                } else {
                    let s1_0 = get_ct(r_off + get_cs(pbase, 0u));
                    let idx0 = hbase + carry * 5u + s1_0;
                    let v0 = wg_hist[idx0];
                    ic_sum = ic_sum + v0;
                    wg_hist[idx0] = v0 + 1u;
                    var c = 1u;
                    while (c < k) {
                        let s0 = get_ct(r_off + get_cs(pbase, c));
                        let s1 = get_ct(r_off + get_cs(pbase, c + 1u));
                        let idx = hbase + s0 * 5u + s1;
                        let v = wg_hist[idx];
                        ic_sum = ic_sum + v;
                        wg_hist[idx] = v + 1u;
                        c = c + 2u;
                    }
                    have_carry = false;
                }
            }
            if (rem > 0u) {
                let r_off = moff + rows;
                var c = 0u;
                if (have_carry) {
                    let s1_0 = get_ct(r_off + get_cs(pbase, 0u));
                    let idx0 = hbase + carry * 5u + s1_0;
                    let v0 = wg_hist[idx0];
                    ic_sum = ic_sum + v0;
                    wg_hist[idx0] = v0 + 1u;
                    c = 1u;
                }
                while (c + 1u < rem) {
                    let s0 = get_ct(r_off + get_cs(pbase, c));
                    let s1 = get_ct(r_off + get_cs(pbase, c + 1u));
                    let idx = hbase + s0 * 5u + s1;
                    let v = wg_hist[idx];
                    ic_sum = ic_sum + v;
                    wg_hist[idx] = v + 1u;
                    c = c + 2u;
                }
            }
        }
    }

    let tot = params.total_pairs;
    let ic = (2.0 * f32(ic_sum)) / (tot * (tot - 1.0));
    if (params.metric == 0u) {
        return vec2<f32>(ic, ic);
    }

    var ent = 0.0;
    let inv_tot = 1.0 / tot;
    for (var i = 0u; i < 25u; i = i + 1u) {
        let h = wg_hist[hbase + i];
        if (h > 0u) {
            let p = f32(h) * inv_tot;
            ent = ent - p * log(p);
        }
    }
    let neg_ent = -ent;
    if (params.metric == 2u) {
        return vec2<f32>(neg_ent, ic);
    }
    return vec2<f32>(ic + params.bi_weight * neg_ent, ic);
}

fn save_ord(pbase: u32) -> array<u32, 6> {
    var out: array<u32, 6>;
    for (var wi = 0u; wi < 6u; wi = wi + 1u) {
        out[wi] = wg_ord[pbase + wi];
    }
    return out;
}

fn load_ord(pbase: u32, src: array<u32, 6>) {
    for (var wi = 0u; wi < 6u; wi = wi + 1u) {
        wg_ord[pbase + wi] = src[wi];
    }
}

@compute @workgroup_size(64)
fn main(
    @builtin(global_invocation_id) gid: vec3<u32>,
    @builtin(local_invocation_id) lid: vec3<u32>,
) {
    // Cooperative pack of ct_data[0..384] -> wg_ct[0..96] (4 bytes/u32)
    let ti = lid.x;
    for (var wi = ti; wi < MAX_CT_U32; wi = wi + WG_SIZE) {
        let b0 = ct_data[wi * 4u + 0u];
        let b1 = ct_data[wi * 4u + 1u];
        let b2 = ct_data[wi * 4u + 2u];
        let b3 = ct_data[wi * 4u + 3u];
        wg_ct[wi] = b0 | (b1 << 8u) | (b2 << 16u) | (b3 << 24u);
    }
    workgroupBarrier();

    let cid = gid.x;
    if (cid >= params.num_chains) {
        return;
    }

    let k = params.k;
    let hbase = ti * H_STRIDE;
    let pbase = ti * P_STRIDE;
    var st = chains[cid];
    var rng = st.rng;
    var packed_best = st.best_ord;

    if (params.do_init != 0u) {
        rng = (cid + 1u) * 747796405u ^ params.seed * 2654435761u ^ 0x9e3779b9u;
        let _w = rng_next(&rng);
        for (var wi = 0u; wi < 6u; wi = wi + 1u) {
            wg_ord[pbase + wi] = 0u;
        }
        for (var i = 0u; i < k; i = i + 1u) {
            set_ord(pbase, i, i);
        }
        var i = k;
        while (i > 1u) {
            i = i - 1u;
            let j = rng_next(&rng) % (i + 1u);
            swap_ord(pbase, i, j);
        }
        let sc_ic = eval_ord(hbase, pbase, k);
        st.cur_score = sc_ic.x;
        st.best_score = sc_ic.x;
        st.best_ic = sc_ic.y;
        st.best_aux = 0.0;
        packed_best = save_ord(pbase);
    } else {
        load_ord(pbase, st.cur_ord);
    }

    var cur_score = st.cur_score;
    var best_score = st.best_score;
    var best_ic = st.best_ic;

    let t0 = params.t0;
    let ratio = params.t1 / max(params.t0, 1e-8);
    let inv_total = 1.0 / max(f32(params.total_iters), 1.0);
    let t_mult = pow(ratio, inv_total);
    var temp = max(t0 * pow(ratio, f32(params.step_offset) * inv_total), 1e-7);
    let iters = params.iters;

    for (var it = 0u; it < iters; it = it + 1u) {
        let mv = rng_next(&rng) % 10u;
        let a = rng_next(&rng) % k;
        var b = rng_next(&rng) % k;
        if (a == b) {
            b = (a + 1u) % k;
        }
        // Mutate in-place!
        if (mv < 6u) {
            swap_ord(pbase, a, b);
        } else if (mv < 8u) {
            shift_ord_fwd(pbase, a, b);
        } else {
            rev_ord(pbase, a, b);
        }

        let res = eval_ord(hbase, pbase, k);
        let nsc = res.x;
        let diff = nsc - cur_score;
        var accept = false;
        if (diff >= 0.0) {
            accept = true;
        } else if (rng_f32(&rng) < exp(diff / temp)) {
            accept = true;
        }
        temp = max(temp * t_mult, 1e-7);

        if (accept) {
            cur_score = nsc;
            if (nsc > best_score) {
                best_score = nsc;
                best_ic = res.y;
                packed_best = save_ord(pbase);
            }
        } else {
            // Undo mutation cleanly!
            if (mv < 6u) {
                swap_ord(pbase, a, b);
            } else if (mv < 8u) {
                shift_ord_fwd(pbase, b, a);
            } else {
                rev_ord(pbase, a, b);
            }
        }
    }

    if (params.do_polish != 0u) {
        load_ord(pbase, packed_best);
        var improved = true;
        var guard = 0u;
        while (improved && guard < 20u) {
            improved = false;
            guard = guard + 1u;
            for (var i = 0u; i < k; i = i + 1u) {
                for (var j = i + 1u; j < k; j = j + 1u) {
                    swap_ord(pbase, i, j);
                    let res = eval_ord(hbase, pbase, k);
                    if (res.x > best_score + 1e-7) {
                        best_score = res.x;
                        best_ic = res.y;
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
    st.rng = rng;
    st.cur_ord = save_ord(pbase);
    st.best_ord = packed_best;
    chains[cid] = st;
}
