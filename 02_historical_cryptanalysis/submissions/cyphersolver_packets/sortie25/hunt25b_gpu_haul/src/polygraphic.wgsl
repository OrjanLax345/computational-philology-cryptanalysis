// Hunt 24C — Kernel 2: polygraphic.wgsl (Playfair + Bifid 5x5 GPU Solver, RDNA 1 wave32!)
//
// Modes:
//   0 = Playfair (classic 5x5 I=J merged row/col/rect inverse digraph rules)
//   1 = Bifid    (fixed period P = 5..15 or full-length P = N; 5x5 I=J merged)
//
// Total LDS (WG_SIZE = 32):
//   wg_sq:  32 * 7 u32 =  896 B (25 packed u8 square letters per thread)
//   wg_inv: 32 * 7 u32 =  896 B (26 packed u8 letter -> pos 0..24)
//   TOTAL = 1,792 B (1.75 KB -> ultra-high RDNA 1 occupancy!)

const WG_SIZE: u32 = 32u;
const SQ_STRIDE: u32 = 7u;

struct PgParams {
    n_len: u32,
    mode: u32,        // 0=Playfair, 1=Bifid
    period: u32,      // Bifid period (0 or >= n_len => full length)
    iters: u32,
    step_offset: u32,
    total_iters: u32,
    num_chains: u32,
    seed: u32,
    num_replicas: u32,
    do_init: u32,
    do_polish: u32,
    _pad0: u32,
    t_min: f32,
    t_max: f32,
    tg_scale: f32,
    tg_offset: f32,
};

struct PgState {
    best_score: f32,
    cur_score: f32,
    rng: u32,
    _pad0: u32,
    best_sq: array<u32, 7>,
    cur_sq: array<u32, 7>,
};

@group(0) @binding(0) var<uniform> params: PgParams;
@group(0) @binding(1) var<storage, read> ct_data: array<u32>;      // 0..25 (J=9 folded to I=8!)
@group(0) @binding(2) var<storage, read> tg_i8_packed: array<u32>; // 17,576 B L1/L2 cached
@group(0) @binding(3) var<storage, read_write> chains: array<PgState>;

var<workgroup> wg_sq: array<u32, 224>;
var<workgroup> wg_inv: array<u32, 224>;

fn rng_next(s: ptr<function, u32>) -> u32 {
    let old = *s; *s = old * 747796405u + 2891336453u;
    let w = ((old >> ((old >> 28u) + 4u)) ^ old) * 277803737u;
    return (w >> 22u) ^ w;
}
fn rng_f32(s: ptr<function, u32>) -> f32 { return f32(rng_next(s) >> 8u) * (1.0 / 16777216.0); }
fn tg_i8(idx: u32) -> i32 {
    let w = tg_i8_packed[idx >> 2u];
    return bitcast<i32>(w << ((3u - (idx & 3u)) * 8u)) >> 24u;
}
fn get_sq(sb: u32, i: u32) -> u32 { return (wg_sq[sb + (i >> 2u)] >> ((i & 3u) * 8u)) & 0xffu; }
fn set_sq(sb: u32, i: u32, v: u32) { let wi = sb + (i >> 2u); let sh = (i & 3u) * 8u; wg_sq[wi] = (wg_sq[wi] & ~(0xffu << sh)) | (v << sh); }
fn get_inv(sb: u32, ch: u32) -> u32 { return (wg_inv[sb + (ch >> 2u)] >> ((ch & 3u) * 8u)) & 0xffu; }
fn set_inv(sb: u32, ch: u32, pos: u32) { let wi = sb + (ch >> 2u); let sh = (ch & 3u) * 8u; wg_inv[wi] = (wg_inv[wi] & ~(0xffu << sh)) | (pos << sh); }
fn rebuild_inv(sb: u32) {
    for (var i = 0u; i < 25u; i = i + 1u) { set_inv(sb, get_sq(sb, i), i); }
    set_inv(sb, 9u, get_inv(sb, 8u)); // J -> I
}
fn swap_pos(sb: u32, a: u32, b: u32) { let va = get_sq(sb, a); let vb = get_sq(sb, b); set_sq(sb, a, vb); set_sq(sb, b, va); }
fn save_sq(sb: u32) -> array<u32, 7> { var o: array<u32, 7>; for (var w = 0u; w < 7u; w = w + 1u) { o[w] = wg_sq[sb + w]; } return o; }
fn load_sq(sb: u32, s: array<u32, 7>) { for (var w = 0u; w < 7u; w = w + 1u) { wg_sq[sb + w] = s[w]; } }

fn eval_pg(sb: u32) -> f32 {
    rebuild_inv(sb);
    let n = params.n_len;
    var tg_sum = 0i;
    var tg_cnt = 0u;
    var p2 = 0u; var p1 = 0u; var out_i = 0u;

    if (params.mode == 0u) {
        // Playfair inverse digraph rules
        var i = 0u;
        while (i + 1u < n) {
            let pa = get_inv(sb, ct_data[i]);
            let pb = get_inv(sb, ct_data[i + 1u]);
            let ra = pa / 5u; let ca = pa - ra * 5u;
            let rb = pb / 5u; let cb = pb - rb * 5u;
            var oa = 0u; var ob = 0u;
            if (ra == rb) {
                oa = get_sq(sb, ra * 5u + ((ca + 4u) % 5u));
                ob = get_sq(sb, rb * 5u + ((cb + 4u) % 5u));
            } else if (ca == cb) {
                oa = get_sq(sb, ((ra + 4u) % 5u) * 5u + ca);
                ob = get_sq(sb, ((rb + 4u) % 5u) * 5u + cb);
            } else {
                oa = get_sq(sb, ra * 5u + cb);
                ob = get_sq(sb, rb * 5u + ca);
            }
            if (out_i >= 2u) { tg_sum = tg_sum + tg_i8((p2 * 26u + p1) * 26u + oa); tg_cnt = tg_cnt + 1u; }
            p2 = p1; p1 = oa; out_i = out_i + 1u;
            if (out_i >= 2u) { tg_sum = tg_sum + tg_i8((p2 * 26u + p1) * 26u + ob); tg_cnt = tg_cnt + 1u; }
            p2 = p1; p1 = ob; out_i = out_i + 1u;
            i = i + 2u;
        }
    } else {
        // Bifid inverse (period P, capped <= 32 per block for register safety; full length supported if N<=32 or split!)
        let per = select(params.period, n, params.period == 0u || params.period > n);
        var blk_off = 0u;
        var buf: array<u32, 64>; // holds 2 * L <= 64 coords -> supports period <= 32!
        while (blk_off < n) {
            let bl = min(per, n - blk_off);
            let bl_cap = min(bl, 32u);
            for (var j = 0u; j < bl_cap; j = j + 1u) {
                let p = get_inv(sb, ct_data[blk_off + j]);
                let r = p / 5u; let c = p - r * 5u;
                buf[j * 2u] = r;
                buf[j * 2u + 1u] = c;
            }
            for (var j = 0u; j < bl_cap; j = j + 1u) {
                let rr = buf[j];
                let cc = buf[bl_cap + j];
                let ch = get_sq(sb, rr * 5u + cc);
                if (out_i >= 2u) { tg_sum = tg_sum + tg_i8((p2 * 26u + p1) * 26u + ch); tg_cnt = tg_cnt + 1u; }
                p2 = p1; p1 = ch; out_i = out_i + 1u;
            }
            blk_off = blk_off + bl;
        }
    }
    return select(-10.0, (f32(tg_sum) / f32(tg_cnt)) * params.tg_scale + params.tg_offset, tg_cnt > 0u);
}

fn mutate_sq(sb: u32, rng: ptr<function, u32>) {
    let mv = rng_next(rng) % 50u;
    if (mv < 40u) {
        let a = rng_next(rng) % 25u; var b = rng_next(rng) % 25u; if (a == b) { b = (a + 1u) % 25u; }
        swap_pos(sb, a, b);
    } else if (mv < 43u) {
        let r1 = rng_next(rng) % 5u; let r2 = (r1 + 1u + (rng_next(rng) % 4u)) % 5u;
        for (var c = 0u; c < 5u; c = c + 1u) { swap_pos(sb, r1 * 5u + c, r2 * 5u + c); }
    } else if (mv < 46u) {
        let c1 = rng_next(rng) % 5u; let c2 = (c1 + 1u + (rng_next(rng) % 4u)) % 5u;
        for (var r = 0u; r < 5u; r = r + 1u) { swap_pos(sb, r * 5u + c1, r * 5u + c2); }
    } else if (mv < 48u) {
        for (var i = 0u; i < 12u; i = i + 1u) { swap_pos(sb, i, 24u - i); }
    } else {
        let r = rng_next(rng) % 5u;
        swap_pos(sb, r * 5u + 0u, r * 5u + 4u); swap_pos(sb, r * 5u + 1u, r * 5u + 3u);
    }
}

@compute @workgroup_size(32)
fn main(@builtin(global_invocation_id) gid: vec3<u32>, @builtin(local_invocation_id) lid: vec3<u32>) {
    let cid = gid.x; if (cid >= params.num_chains) { return; }
    let sb = lid.x * SQ_STRIDE;
    var st = chains[cid]; var rng = st.rng;

    if (params.do_init != 0u) {
        rng = (cid + 1u) * 747796405u ^ params.seed * 2654435761u ^ 0x9e3779b9u;
        let _w = rng_next(&rng);
        var idx = 0u;
        for (var ch = 0u; ch < 26u; ch = ch + 1u) { if (ch != 9u) { set_sq(sb, idx, ch); idx = idx + 1u; } }
        var i = 25u;
        while (i > 1u) { i = i - 1u; let j = rng_next(&rng) % (i + 1u); swap_pos(sb, i, j); }
        let sc = eval_pg(sb);
        st.cur_score = sc; st.best_score = sc; st.best_sq = save_sq(sb);
    } else { load_sq(sb, st.cur_sq); }

    var cur = st.cur_score; var best = st.best_score; var bsq = st.best_sq;
    let nr = max(params.num_replicas, 1u);
    let temp = params.t_min * pow(params.t_max / max(params.t_min, 1e-7), f32(cid % nr) / max(f32(nr - 1u), 1.0));
    for (var it = 0u; it < params.iters; it = it + 1u) {
        let old = save_sq(sb);
        mutate_sq(sb, &rng);
        let sc = eval_pg(sb);
        let diff = sc - cur;
        if (diff >= 0.0 || rng_f32(&rng) < exp(diff / max(temp, 1e-7))) {
            cur = sc;
            if (sc > best) { best = sc; bsq = save_sq(sb); }
        } else { load_sq(sb, old); }
    }
    if (params.do_polish != 0u) {
        load_sq(sb, bsq); var imp = true; var g = 0u;
        while (imp && g < 6u) {
            imp = false; g = g + 1u;
            for (var i = 0u; i < 25u; i = i + 1u) { for (var j = i + 1u; j < 25u; j = j + 1u) {
                swap_pos(sb, i, j); let sc = eval_pg(sb);
                if (sc > best + 1e-6) { best = sc; imp = true; } else { swap_pos(sb, i, j); }
            }}
        }
        bsq = save_sq(sb);
    }
    st.cur_score = cur; st.best_score = best; st.rng = rng; st.cur_sq = save_sq(sb); st.best_sq = bsq;
    chains[cid] = st;
}
