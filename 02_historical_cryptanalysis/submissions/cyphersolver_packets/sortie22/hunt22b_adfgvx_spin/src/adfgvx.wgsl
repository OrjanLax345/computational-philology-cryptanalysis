// Hunt 22B — ADFGVX 6x6 (36-symbol) GPU Forge (RDNA 1 wave32 optimal 8.75 KB LDS!)
//
// Modes:
//   - main_sa:       Mode C — Blind 36-bucket (IC + w_ent * NegEnt) Parallel Tempering SA
//   - main_kw:       Mode B — Massive batch phrase/keyword sweeper (36-bucket IC + NegEnt)
//   - main_fixed_sq: Mode A — Fixed 6x6 square -> single-columnar German i8 trigram SA!
//
// Alphabet encoding: A=0, D=1, F=2, G=3, V=4, X=5, '?'/unknown=6 (masked cleanly!)
// Total LDS (WG_SIZE = 32):
//   wg_ct:     512 u32 = 2,048 B  (packed u8, up to 2,048 chars/cluster!)
//   wg_ord:    192 u32 =   768 B  (32 * 6, k <= 24)
//   wg_cs:     384 u32 = 1,536 B  (32 * 12, packed u16 col_start)
//   wg_hist: 1,152 u32 = 4,608 B  (32 * 36, exact 36-symbol digraph counts)
//   TOTAL = 8,960 B (8.75 KB -> maximum RDNA 1 wave32 occupancy!)

const WG_SIZE: u32 = 32u;
const MAX_CT_U32: u32 = 512u; // 2,048 chars max!
const P_STRIDE: u32 = 6u;
const CS_STRIDE: u32 = 12u;
const H_STRIDE: u32 = 36u;

struct AdfgvxParams {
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
    _pad0: u32,
    _pad1: u32,
    t_min: f32,
    t_max: f32,
    w_ic: f32,
    w_ent: f32,
    tg_scale: f32,
    tg_offset: f32,
    _pad2: f32,
    _pad3: f32,
    msg_off: array<vec4<u32>, 4>, // up to 16 messages!
    msg_len: array<vec4<u32>, 4>,
    fixed_sq: array<vec4<u32>, 9>, // 36 slots: 0..25='A'..'Z', 26..35='0'..'9'
};

struct AdfgvxState {
    best_score: f32,
    cur_score: f32,
    best_ic: f32,
    best_ent: f32,
    rng: u32,
    _pad0: u32,
    cur_ord: array<u32, 6>,
    best_ord: array<u32, 6>,
};

@group(0) @binding(0)
var<uniform> params: AdfgvxParams;

@group(0) @binding(1)
var<storage, read> ct_data: array<u32>; // unpacked 0..5, 6='?' sentinel

@group(0) @binding(2)
var<storage, read> tg_i8_packed: array<u32>; // 17,576 B packed u32 (L0/L1/L2 cached!)

@group(0) @binding(3)
var<storage, read_write> chains: array<AdfgvxState>;

@group(0) @binding(4)
var<storage, read> kw_keys: array<u32>;

@group(0) @binding(5)
var<storage, read_write> kw_scores: array<f32>;

var<workgroup> wg_ct: array<u32, 512>;
var<workgroup> wg_ord: array<u32, 192>;
var<workgroup> wg_cs: array<u32, 384>;
var<workgroup> wg_hist: array<u32, 1152>;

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
fn get_cs(csbase: u32, idx: u32) -> u32 { return (wg_cs[csbase + (idx >> 1u)] >> ((idx & 1u) * 16u)) & 0xffffu; }
fn set_cs(csbase: u32, idx: u32, val: u32) {
    let wi = csbase + (idx >> 1u);
    let sh = (idx & 1u) * 16u;
    wg_cs[wi] = (wg_cs[wi] & ~(0xffffu << sh)) | (val << sh);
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

// Blind 36-bucket IC + w_ent * NegEnt
fn eval_ic_ent_36(pbase: u32, csbase: u32, hbase: u32, k: u32) -> vec3<f32> {
    for (var i = 0u; i < 36u; i = i + 1u) { wg_hist[hbase + i] = 0u; }
    var ic_sum = 0u;
    var tot = 0u;
    let nm = params.num_msgs;
    for (var mi = 0u; mi < nm; mi = mi + 1u) {
        let moff = msg_off_i(mi);
        let n = msg_len_i(mi);
        let rows = n / k;
        let rem = n - rows * k;
        var pos = moff;
        for (var j = 0u; j < k; j = j + 1u) {
            let c = get_ord(pbase, j);
            set_cs(csbase, c, pos);
            pos = pos + rows + select(0u, 1u, c < rem);
        }
        var have = 0u;
        var prev = 0u;
        for (var r = 0u; r < rows; r = r + 1u) {
            for (var c = 0u; c < k; c = c + 1u) {
                let sym = get_ct(get_cs(csbase, c) + r);
                if (have == 0u) { prev = sym; have = 1u; }
                else {
                    if (prev < 6u && sym < 6u) {
                        let d = prev * 6u + sym;
                        let hv = wg_hist[hbase + d];
                        ic_sum = ic_sum + hv;
                        wg_hist[hbase + d] = hv + 1u;
                        tot = tot + 1u;
                    }
                    have = 0u;
                }
            }
        }
        for (var c = 0u; c < rem; c = c + 1u) {
            let sym = get_ct(get_cs(csbase, c) + rows);
            if (have == 0u) { prev = sym; have = 1u; }
            else {
                if (prev < 6u && sym < 6u) {
                    let d = prev * 6u + sym;
                    let hv = wg_hist[hbase + d];
                    ic_sum = ic_sum + hv;
                    wg_hist[hbase + d] = hv + 1u;
                    tot = tot + 1u;
                }
                have = 0u;
            }
        }
    }
    let fu = f32(tot);
    let ic = select(0.0, (2.0 * f32(ic_sum)) / (fu * (fu - 1.0)), tot > 1u);
    var neg_ent = 0.0;
    if (params.w_ent > 0.0 && tot > 0u) {
        var ent = 0.0;
        let inv_u = 1.0 / fu;
        for (var i = 0u; i < 36u; i = i + 1u) {
            let h = wg_hist[hbase + i];
            if (h > 0u) { let p = f32(h) * inv_u; ent = ent - p * log(p); }
        }
        neg_ent = -ent;
    }
    return vec3<f32>(params.w_ic * ic + params.w_ent * neg_ent, ic, neg_ent);
}

// Mode A: Fixed 6x6 square -> German i8 trigram score with digit/unknown-break penalty
fn eval_fixed_sq_36(pbase: u32, csbase: u32, k: u32) -> f32 {
    var tg_sum = 0i;
    var tg_cnt = 0u;
    var n_bad = 0u;
    var n_tot = 0u;
    let nm = params.num_msgs;
    for (var mi = 0u; mi < nm; mi = mi + 1u) {
        let moff = msg_off_i(mi);
        let n = msg_len_i(mi);
        let rows = n / k;
        let rem = n - rows * k;
        var pos = moff;
        for (var j = 0u; j < k; j = j + 1u) {
            let c = get_ord(pbase, j);
            set_cs(csbase, c, pos);
            pos = pos + rows + select(0u, 1u, c < rem);
        }
        var have = 0u;
        var prev = 0u;
        var run = 0u;
        var p2 = 0u;
        var p1 = 0u;
        for (var r = 0u; r < rows; r = r + 1u) {
            for (var c = 0u; c < k; c = c + 1u) {
                let sym = get_ct(get_cs(csbase, c) + r);
                if (have == 0u) { prev = sym; have = 1u; }
                else {
                    if (prev < 6u && sym < 6u) {
                        let ch = fixed_sq_i(prev * 6u + sym);
                        n_tot = n_tot + 1u;
                        if (ch < 26u) {
                            if (run >= 2u) { tg_sum = tg_sum + tg_i8((p2 * 26u + p1) * 26u + ch); tg_cnt = tg_cnt + 1u; }
                            p2 = p1; p1 = ch; run = run + 1u;
                        } else { n_bad = n_bad + 1u; run = 0u; }
                    } else { run = 0u; }
                    have = 0u;
                }
            }
        }
        for (var c = 0u; c < rem; c = c + 1u) {
            let sym = get_ct(get_cs(csbase, c) + rows);
            if (have == 0u) { prev = sym; have = 1u; }
            else {
                if (prev < 6u && sym < 6u) {
                    let ch = fixed_sq_i(prev * 6u + sym);
                    n_tot = n_tot + 1u;
                    if (ch < 26u) {
                        if (run >= 2u) { tg_sum = tg_sum + tg_i8((p2 * 26u + p1) * 26u + ch); tg_cnt = tg_cnt + 1u; }
                        p2 = p1; p1 = ch; run = run + 1u;
                    } else { n_bad = n_bad + 1u; run = 0u; }
                } else { run = 0u; }
                have = 0u;
            }
        }
    }
    let tg = select(-10.0, (f32(tg_sum) / f32(tg_cnt)) * params.tg_scale + params.tg_offset, tg_cnt > 0u);
    let bf = select(0.0, f32(n_bad) / f32(n_tot), n_tot > 0u);
    return select(-10.0, tg - 3.5 * bf, tg_cnt > 0u);
}

fn mutate_ord(pbase: u32, k: u32, rng: ptr<function, u32>) {
    let mv = rng_next(rng) % 12u;
    let a = rng_next(rng) % k;
    var b = rng_next(rng) % k;
    if (a == b) { b = (a + 1u) % k; }
    if (mv < 6u) { swap_ord(pbase, a, b); }
    else if (mv < 8u) {
        let tmp = get_ord(pbase, a);
        if (a < b) { for (var i = a; i < b; i = i + 1u) { set_ord(pbase, i, get_ord(pbase, i + 1u)); } }
        else { var i = a; while (i > b) { set_ord(pbase, i, get_ord(pbase, i - 1u)); i = i - 1u; } }
        set_ord(pbase, b, tmp);
    } else if (mv < 10u) {
        var lo = min(a, b); var hi = max(a, b);
        while (lo < hi) { swap_ord(pbase, lo, hi); lo = lo + 1u; hi = hi - 1u; }
    } else {
        let blen = 1u + (rng_next(rng) % max(1u, k / 3u));
        let span = k - blen + 1u;
        let p1 = rng_next(rng) % span;
        let p2 = rng_next(rng) % span;
        if (p1 != p2) { for (var i = 0u; i < blen; i = i + 1u) { swap_ord(pbase, p1 + i, p2 + i); } }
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

fn run_sa_common(cid: u32, ti: u32, fixed_mode: bool) {
    let k = params.k;
    let pbase = ti * P_STRIDE;
    let csbase = ti * CS_STRIDE;
    let hbase = ti * H_STRIDE;
    var st = chains[cid];
    var rng = st.rng;
    var packed_best = st.best_ord;

    if (params.do_init != 0u) {
        rng = (cid + 1u) * 747796405u ^ params.seed * 2654435761u ^ 0x9e3779b9u;
        let _w = rng_next(&rng);
        for (var wi = 0u; wi < 6u; wi = wi + 1u) { wg_ord[pbase + wi] = 0u; }
        for (var i = 0u; i < k; i = i + 1u) { set_ord(pbase, i, i); }
        var i = k;
        while (i > 1u) { i = i - 1u; let j = rng_next(&rng) % (i + 1u); swap_ord(pbase, i, j); }
        let r = select(eval_ic_ent_36(pbase, csbase, hbase, k), vec3<f32>(eval_fixed_sq_36(pbase, csbase, k), 0.0, 0.0), fixed_mode);
        st.cur_score = r.x; st.best_score = r.x; st.best_ic = r.y; st.best_ent = r.z;
        packed_best = save_ord(pbase);
    } else {
        load_ord(pbase, st.cur_ord);
    }

    var cur_score = st.cur_score;
    var best_score = st.best_score;
    var best_ic = st.best_ic;
    var best_ent = st.best_ent;
    let inv_tot = 1.0 / max(f32(params.total_iters), 1.0);
    let n_rep = max(params.num_replicas, 1u);
    let r_idx = cid % n_rep;
    let ratio = params.t_max / max(params.t_min, 1e-7);
    var temp = params.t_max;
    var t_mult = 1.0;
    if (n_rep > 1u) {
        temp = params.t_min * pow(ratio, f32(r_idx) / max(f32(n_rep - 1u), 1.0));
    } else {
        t_mult = pow(params.t_min / max(params.t_max, 1e-7), inv_tot);
        temp = max(params.t_max * pow(params.t_min / max(params.t_max, 1e-7), f32(params.step_offset) * inv_tot), 1e-7);
    }

    let iters = params.iters;
    for (var it = 0u; it < iters; it = it + 1u) {
        let old = save_ord(pbase);
        mutate_ord(pbase, k, &rng);
        let r = select(eval_ic_ent_36(pbase, csbase, hbase, k), vec3<f32>(eval_fixed_sq_36(pbase, csbase, k), 0.0, 0.0), fixed_mode);
        let diff = r.x - cur_score;
        var accept = false;
        if (diff >= 0.0) { accept = true; }
        else if (rng_f32(&rng) < exp(diff / max(temp, 1e-7))) { accept = true; }
        if (n_rep == 1u) { temp = max(temp * t_mult, 1e-7); }
        if (accept) {
            cur_score = r.x;
            if (r.x > best_score) { best_score = r.x; best_ic = r.y; best_ent = r.z; packed_best = save_ord(pbase); }
        } else { load_ord(pbase, old); }
    }

    if (params.do_polish != 0u) {
        load_ord(pbase, packed_best);
        var improved = true;
        var guard = 0u;
        while (improved && guard < 12u) {
            improved = false; guard = guard + 1u;
            for (var i = 0u; i < k; i = i + 1u) {
                for (var j = i + 1u; j < k; j = j + 1u) {
                    swap_ord(pbase, i, j);
                    let r = select(eval_ic_ent_36(pbase, csbase, hbase, k), vec3<f32>(eval_fixed_sq_36(pbase, csbase, k), 0.0, 0.0), fixed_mode);
                    if (r.x > best_score + 1e-7) { best_score = r.x; best_ic = r.y; best_ent = r.z; improved = true; }
                    else { swap_ord(pbase, i, j); }
                }
            }
        }
        packed_best = save_ord(pbase);
    }

    st.cur_score = cur_score; st.best_score = best_score; st.best_ic = best_ic; st.best_ent = best_ent;
    st.rng = rng; st.cur_ord = save_ord(pbase); st.best_ord = packed_best;
    chains[cid] = st;
}

@compute @workgroup_size(32)
fn main_sa(@builtin(global_invocation_id) gid: vec3<u32>, @builtin(local_invocation_id) lid: vec3<u32>) {
    load_ct_shared(lid.x);
    if (gid.x >= params.num_chains) { return; }
    run_sa_common(gid.x, lid.x, false);
}

@compute @workgroup_size(32)
fn main_fixed_sq(@builtin(global_invocation_id) gid: vec3<u32>, @builtin(local_invocation_id) lid: vec3<u32>) {
    load_ct_shared(lid.x);
    if (gid.x >= params.num_chains) { return; }
    run_sa_common(gid.x, lid.x, true);
}

@compute @workgroup_size(32)
fn main_kw(@builtin(global_invocation_id) gid: vec3<u32>, @builtin(local_invocation_id) lid: vec3<u32>) {
    load_ct_shared(lid.x);
    let kid = gid.x;
    if (kid >= params.num_chains) { return; }
    let pbase = lid.x * P_STRIDE;
    let csbase = lid.x * CS_STRIDE;
    let hbase = lid.x * H_STRIDE;
    let kb = kid * 6u;
    for (var wi = 0u; wi < 6u; wi = wi + 1u) { wg_ord[pbase + wi] = kw_keys[kb + wi]; }
    kw_scores[kid] = eval_ic_ent_36(pbase, csbase, hbase, params.k).x;
}
