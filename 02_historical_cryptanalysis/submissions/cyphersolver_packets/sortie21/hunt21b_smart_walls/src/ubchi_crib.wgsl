// Hunt 21B — Strike 3 (Crib-Constrained Ubchi GPU Kernel) & Strike 2 (Book-Window Batch Sweeper)
//
// RDNA 1 wave32 optimal LDS = 12,176 B (tg_i8 lives in L0/L1/L2 cache -> zero LDS occupancy cliff!):
//   wg_ct:    100 u32 =    400 B  (packed u8, <= 400 chars)
//   wg_k1:    192 u32 =    768 B  (32 * 6, k <= 24)
//   wg_k2:    192 u32 =    768 B  (32 * 6, k <= 24)
//   wg_cs:    384 u32 =  1,536 B  (32 * 12, packed u16)
//   wg_mid: 2,176 u32 =  8,704 B  (32 * 68, max single msg <= 272)
//   TOTAL = 12,176 B (~5 workgroups/CU!)

const WG_SIZE: u32 = 32u;
const MAX_CT_U32: u32 = 100u;
const P_STRIDE: u32 = 6u;
const CS_STRIDE: u32 = 12u;
const MID_STRIDE: u32 = 68u;

struct CribParams {
    k: u32,
    iters: u32,
    step_offset: u32,
    total_iters: u32,
    mode: u32,          // 0 = single col_dec, 1 = double col_dec (n_nulls dropped after pass 1)
    n_nulls: u32,
    num_msgs: u32,
    num_chains: u32,
    seed: u32,
    do_init: u32,
    do_polish: u32,
    num_replicas: u32,
    crib_len: u32,      // 0 = pure LM; 1..24 = sliding-window continuous crib bonus
    _pad0: u32,
    t_min: f32,
    t_max: f32,
    tg_scale: f32,
    tg_offset: f32,
    crib_w: f32,
    crib_exact_bonus: f32,
    msg_off: array<vec4<u32>, 2>,
    msg_len: array<vec4<u32>, 2>,
    crib: array<vec4<u32>, 6>, // up to 24 letters (0..25)
};

struct UbchiState {
    best_score: f32,
    cur_score: f32,
    best_lm: f32,
    best_crib_hits: u32,
    rng: u32,
    _pad0: u32,
    cur_ord: array<u32, 6>,
    best_ord: array<u32, 6>,
};

@group(0) @binding(0)
var<uniform> params: CribParams;

@group(0) @binding(1)
var<storage, read> ct_data: array<u32>;

@group(0) @binding(2)
var<storage, read> tg_i8_packed: array<u32>;

@group(0) @binding(3)
var<storage, read_write> chains: array<UbchiState>;

@group(0) @binding(4)
var<storage, read> kw_keys: array<u32>;

@group(0) @binding(5)
var<storage, read_write> kw_scores: array<f32>;

var<workgroup> wg_ct: array<u32, 100>;
var<workgroup> wg_ord: array<u32, 192>;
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

fn tg_i8(idx: u32) -> i32 {
    let w = tg_i8_packed[idx >> 2u];
    let sh = (3u - (idx & 3u)) * 8u;
    return bitcast<i32>(w << sh) >> 24u;
}

fn get_ct(pos: u32) -> u32 { return (wg_ct[pos >> 2u] >> ((pos & 3u) * 8u)) & 0xffu; }
fn get_mid(mbase: u32, pos: u32) -> u32 { return (wg_mid[mbase + (pos >> 2u)] >> ((pos & 3u) * 8u)) & 0xffu; }
fn set_mid(mbase: u32, pos: u32, val: u32) {
    let wi = mbase + (pos >> 2u);
    let sh = (pos & 3u) * 8u;
    wg_mid[wi] = (wg_mid[wi] & ~(0xffu << sh)) | (val << sh);
}
fn get_ord(pbase: u32, idx: u32) -> u32 { return (wg_ord[pbase + (idx >> 2u)] >> ((idx & 3u) * 8u)) & 0xffu; }
fn set_ord(pbase: u32, idx: u32, val: u32) {
    let wi = pbase + (idx >> 2u);
    let sh = (idx & 3u) * 8u;
    wg_ord[wi] = (wg_ord[wi] & ~(0xffu << sh)) | (val << sh);
}
fn swap_ord(pbase: u32, a: u32, b: u32) {
    let va = get_ord(pbase, a);
    let vb = get_ord(pbase, b);
    set_ord(pbase, a, vb);
    set_ord(pbase, b, va);
}
fn get_cs(csbase: u32, idx: u32) -> u32 { return (wg_cs[csbase + (idx >> 1u)] >> ((idx & 1u) * 16u)) & 0xffffu; }
fn set_cs(csbase: u32, idx: u32, val: u32) {
    let wi = csbase + (idx >> 1u);
    let sh = (idx & 1u) * 16u;
    wg_cs[wi] = (wg_cs[wi] & ~(0xffffu << sh)) | (val << sh);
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
fn crib_ch(i: u32) -> u32 {
    let v = params.crib[i >> 2u];
    let lane = i & 3u;
    if (lane == 0u) { return v.x; }
    if (lane == 1u) { return v.y; }
    if (lane == 2u) { return v.z; }
    return v.w;
}

// Returns vec3<f32>(total_score, raw_lm, f32(max_crib_hits))
fn eval_ubchi(pbase: u32, csbase: u32, mbase: u32, k: u32) -> vec3<f32> {
    var tg_sum = 0i;
    var tg_cnt = 0u;
    var best_hits = 0u;
    let cl = params.crib_len;
    let nm = params.num_msgs;

    for (var mi = 0u; mi < nm; mi = mi + 1u) {
        let moff = msg_off_i(mi);
        let n = msg_len_i(mi);
        let rows = n / k;
        let rem = n - rows * k;

        // Pass 1 column starts (stored in wg_cs)
        var pos = moff;
        for (var j = 0u; j < k; j = j + 1u) {
            let c = get_ord(pbase, j);
            set_cs(csbase, c, pos);
            pos = pos + rows + select(0u, 1u, c < rem);
        }

        if (params.mode == 0u) {
            // Single columnar dec directly into score (+ optional crib)
            var p2 = 0u;
            var p1 = 0u;
            var out_i = 0u;
            for (var r = 0u; r < rows; r = r + 1u) {
                for (var c = 0u; c < k; c = c + 1u) {
                    let ch = get_ct(get_cs(csbase, c) + r);
                    if (cl > 0u) { set_mid(mbase, out_i, ch); }
                    if (out_i >= 2u) { tg_sum = tg_sum + tg_i8((p2 * 26u + p1) * 26u + ch); tg_cnt = tg_cnt + 1u; }
                    p2 = p1; p1 = ch; out_i = out_i + 1u;
                }
            }
            for (var c = 0u; c < rem; c = c + 1u) {
                let ch = get_ct(get_cs(csbase, c) + rows);
                if (cl > 0u) { set_mid(mbase, out_i, ch); }
                if (out_i >= 2u) { tg_sum = tg_sum + tg_i8((p2 * 26u + p1) * 26u + ch); tg_cnt = tg_cnt + 1u; }
                p2 = p1; p1 = ch; out_i = out_i + 1u;
            }
            if (cl > 0u && out_i >= cl) {
                let last_p = out_i - cl;
                for (var p = 0u; p <= last_p; p = p + 1u) {
                    var h = 0u;
                    for (var j = 0u; j < cl; j = j + 1u) {
                        if (get_mid(mbase, p + j) == crib_ch(j)) { h = h + 1u; }
                    }
                    if (h > best_hits) { best_hits = h; }
                }
            }
        } else {
            // Double transposition (Ubchi): pass 1 -> wg_mid, drop n_nulls, pass 2 -> score (+ crib)
            var out_i = 0u;
            for (var r = 0u; r < rows; r = r + 1u) {
                for (var c = 0u; c < k; c = c + 1u) {
                    set_mid(mbase, out_i, get_ct(get_cs(csbase, c) + r));
                    out_i = out_i + 1u;
                }
            }
            for (var c = 0u; c < rem; c = c + 1u) {
                set_mid(mbase, out_i, get_ct(get_cs(csbase, c) + rows));
                out_i = out_i + 1u;
            }
            let keep = select(0u, out_i - params.n_nulls, out_i > params.n_nulls);
            let rows2 = keep / k;
            let rem2 = keep - rows2 * k;
            var pos2 = 0u;
            for (var j = 0u; j < k; j = j + 1u) {
                let c = get_ord(pbase, j);
                set_cs(csbase, c, pos2);
                pos2 = pos2 + rows2 + select(0u, 1u, c < rem2);
            }
            // Also materialize PT into wg_mid tail? Wait: wg_mid holds pass-1 output, so if crib_len > 0
            // we match in pass-2 via a small local rolling buffer (array<u32, 24>) -> ZERO extra LDS!
            var win: array<u32, 24>;
            var p2 = 0u;
            var p1 = 0u;
            var pt_i = 0u;
            for (var r = 0u; r < rows2; r = r + 1u) {
                for (var c = 0u; c < k; c = c + 1u) {
                    let ch = get_mid(mbase, get_cs(csbase, c) + r);
                    if (pt_i >= 2u) {
                        tg_sum = tg_sum + tg_i8((p2 * 26u + p1) * 26u + ch);
                        tg_cnt = tg_cnt + 1u;
                    }
                    p2 = p1; p1 = ch;
                    if (cl > 0u) {
                        if (pt_i < cl) {
                            win[pt_i] = ch;
                        } else {
                            for (var s = 0u; s < cl - 1u; s = s + 1u) { win[s] = win[s + 1u]; }
                            win[cl - 1u] = ch;
                        }
                        if (pt_i + 1u >= cl) {
                            var h = 0u;
                            for (var j = 0u; j < cl; j = j + 1u) {
                                if (win[j] == crib_ch(j)) { h = h + 1u; }
                            }
                            if (h > best_hits) { best_hits = h; }
                        }
                    }
                    pt_i = pt_i + 1u;
                }
            }
            for (var c = 0u; c < rem2; c = c + 1u) {
                let ch = get_mid(mbase, get_cs(csbase, c) + rows2);
                if (pt_i >= 2u) {
                    tg_sum = tg_sum + tg_i8((p2 * 26u + p1) * 26u + ch);
                    tg_cnt = tg_cnt + 1u;
                }
                p2 = p1; p1 = ch;
                if (cl > 0u) {
                    if (pt_i < cl) {
                        win[pt_i] = ch;
                    } else {
                        for (var s = 0u; s < cl - 1u; s = s + 1u) { win[s] = win[s + 1u]; }
                        win[cl - 1u] = ch;
                    }
                    if (pt_i + 1u >= cl) {
                        var h = 0u;
                        for (var j = 0u; j < cl; j = j + 1u) {
                            if (win[j] == crib_ch(j)) { h = h + 1u; }
                        }
                        if (h > best_hits) { best_hits = h; }
                    }
                }
                pt_i = pt_i + 1u;
            }
        }
    }

    let lm = select(-10.0, (f32(tg_sum) / f32(tg_cnt)) * params.tg_scale + params.tg_offset, tg_cnt > 0u);
    var bonus = 0.0;
    if (cl > 0u) {
        bonus = params.crib_w * (f32(best_hits) / f32(cl)) + select(0.0, params.crib_exact_bonus, best_hits == cl);
    }
    return vec3<f32>(lm + bonus, lm, f32(best_hits));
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
fn main_crib(
    @builtin(global_invocation_id) gid: vec3<u32>,
    @builtin(local_invocation_id) lid: vec3<u32>,
) {
    let ti = lid.x;
    load_ct_shared(ti);
    let cid = gid.x;
    if (cid >= params.num_chains) { return; }

    let k = params.k;
    let pbase = ti * P_STRIDE;
    let csbase = ti * CS_STRIDE;
    let mbase = ti * MID_STRIDE;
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
        let r = eval_ubchi(pbase, csbase, mbase, k);
        st.cur_score = r.x;
        st.best_score = r.x;
        st.best_lm = r.y;
        st.best_crib_hits = u32(r.z);
        packed_best = save_ord(pbase);
    } else {
        load_ord(pbase, st.cur_ord);
    }

    var cur_score = st.cur_score;
    var best_score = st.best_score;
    var best_lm = st.best_lm;
    var best_hits = st.best_crib_hits;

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
        let r = eval_ubchi(pbase, csbase, mbase, k);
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
                best_lm = r.y;
                best_hits = u32(r.z);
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
        while (improved && guard < 10u) {
            improved = false;
            guard = guard + 1u;
            for (var i = 0u; i < k; i = i + 1u) {
                for (var j = i + 1u; j < k; j = j + 1u) {
                    swap_ord(pbase, i, j);
                    let r = eval_ubchi(pbase, csbase, mbase, k);
                    if (r.x > best_score + 1e-6) {
                        best_score = r.x;
                        best_lm = r.y;
                        best_hits = u32(r.z);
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
    st.best_lm = best_lm;
    st.best_crib_hits = best_hits;
    st.rng = rng;
    st.cur_ord = save_ord(pbase);
    st.best_ord = packed_best;
    chains[cid] = st;
}

// High-throughput batch keyword / book-window sweeper (Strike 2)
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
    let csbase = ti * CS_STRIDE;
    let mbase = ti * MID_STRIDE;
    let kb = kid * 6u;
    for (var wi = 0u; wi < 6u; wi = wi + 1u) { wg_ord[pbase + wi] = kw_keys[kb + wi]; }
    kw_scores[kid] = eval_ubchi(pbase, csbase, mbase, params.k).y; // pure LM score
}
