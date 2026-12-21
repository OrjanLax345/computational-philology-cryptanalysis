// Hunt 23A — Strike 2: GPU-Flipped 20,000-Candidate Deep 5x5 Polybius SA!
//
// Each GPU thread owns ONE candidate transposition key ord[0..k-1], extracts its
// exact digraph stream (with 255 sentinels on msg boundary & '?' mask), initializes
// from German frequency rank order, and runs `restarts * steps` (e.g. 4 * 1250 = 5,000!)
// iterations of real i8 German trigram SA (17.6 KB L0/L1/L2 cached!) + final 2-opt!
//
// Total LDS = 14,336 B (14.0 KB, native RDNA 1 wave32!).

const WG_SIZE: u32 = 32u;
const MAX_CT_U32: u32 = 128u;
const P_STRIDE: u32 = 6u;
const H_STRIDE: u32 = 25u;
const DIG_STRIDE: u32 = 64u;
const MAP_STRIDE: u32 = 7u;

struct PolyParams {
    k: u32,
    num_msgs: u32,
    num_cands: u32,
    cand_offset: u32,
    restarts: u32,
    steps: u32,
    seed: u32,
    _pad0: u32,
    t_min: f32,
    t_max: f32,
    tg_scale: f32,
    tg_offset: f32,
    msg_off: array<vec4<u32>, 2>,
    msg_len: array<vec4<u32>, 2>,
};

@group(0) @binding(0) var<uniform> params: PolyParams;
@group(0) @binding(1) var<storage, read> ct_data: array<u32>;
@group(0) @binding(2) var<storage, read> tg_i8_packed: array<u32>;
@group(0) @binding(3) var<storage, read> cand_keys: array<u32>; // 6 u32 per candidate
@group(0) @binding(4) var<storage, read_write> cand_scores: array<f32>; // best German tg score

var<workgroup> wg_ct: array<u32, 128>;
var<workgroup> wg_ord: array<u32, 192>;
var<workgroup> wg_cs: array<u32, 192>;
var<workgroup> wg_hist: array<u32, 800>;
var<workgroup> wg_dig: array<u32, 2048>;
var<workgroup> wg_map: array<u32, 224>;

fn de_rank(r: u32) -> u32 {
    switch r {
        case 0u: { return 4u; } case 1u: { return 13u; } case 2u: { return 8u; } case 3u: { return 17u; } case 4u: { return 18u; }
        case 5u: { return 0u; } case 6u: { return 19u; } case 7u: { return 3u; } case 8u: { return 7u; } case 9u: { return 20u; }
        case 10u: { return 11u; } case 11u: { return 6u; } case 12u: { return 2u; } case 13u: { return 14u; } case 14u: { return 12u; }
        case 15u: { return 22u; } case 16u: { return 5u; } case 17u: { return 1u; } case 18u: { return 10u; } case 19u: { return 25u; }
        case 20u: { return 21u; } case 21u: { return 15u; } case 22u: { return 9u; } case 23u: { return 23u; } default: { return 16u; }
    }
}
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
fn get_ct(pos: u32) -> u32 { return (wg_ct[pos >> 2u] >> ((pos & 3u) * 8u)) & 0xffu; }
fn get_ord(pb: u32, i: u32) -> u32 { return (wg_ord[pb + (i >> 2u)] >> ((i & 3u) * 8u)) & 0xffu; }
fn get_cs(pb: u32, i: u32) -> u32 { return (wg_cs[pb + (i >> 2u)] >> ((i & 3u) * 8u)) & 0xffu; }
fn set_cs(pb: u32, i: u32, v: u32) { let wi = pb + (i >> 2u); let sh = (i & 3u) * 8u; wg_cs[wi] = (wg_cs[wi] & ~(0xffu << sh)) | (v << sh); }
fn get_dig(db: u32, i: u32) -> u32 { return (wg_dig[db + (i >> 2u)] >> ((i & 3u) * 8u)) & 0xffu; }
fn set_dig(db: u32, i: u32, v: u32) { let wi = db + (i >> 2u); let sh = (i & 3u) * 8u; wg_dig[wi] = (wg_dig[wi] & ~(0xffu << sh)) | (v << sh); }
fn get_map(mb: u32, i: u32) -> u32 { return (wg_map[mb + (i >> 2u)] >> ((i & 3u) * 8u)) & 0xffu; }
fn set_map(mb: u32, i: u32, v: u32) { let wi = mb + (i >> 2u); let sh = (i & 3u) * 8u; wg_map[wi] = (wg_map[wi] & ~(0xffu << sh)) | (v << sh); }
fn swap_map(mb: u32, a: u32, b: u32) { let va = get_map(mb, a); let vb = get_map(mb, b); set_map(mb, a, vb); set_map(mb, b, va); }
fn save_map(mb: u32) -> array<u32, 7> { var o: array<u32, 7>; for (var w = 0u; w < 7u; w = w + 1u) { o[w] = wg_map[mb + w]; } return o; }
fn load_map(mb: u32, s: array<u32, 7>) { for (var w = 0u; w < 7u; w = w + 1u) { wg_map[mb + w] = s[w]; } }
fn msg_off_i(i: u32) -> u32 { let v = params.msg_off[i >> 2u]; let l = i & 3u; if (l==0u){return v.x;} if (l==1u){return v.y;} if (l==2u){return v.z;} return v.w; }
fn msg_len_i(i: u32) -> u32 { let v = params.msg_len[i >> 2u]; let l = i & 3u; if (l==0u){return v.x;} if (l==1u){return v.y;} if (l==2u){return v.z;} return v.w; }

fn score_dig_i8(db: u32, dlen: u32, mb: u32) -> i32 {
    var sum = 0i; var run = 0u; var p2 = 0u; var p1 = 0u;
    for (var i = 0u; i < dlen; i = i + 1u) {
        let d = get_dig(db, i);
        if (d < 25u) {
            let ch = get_map(mb, d);
            if (run >= 2u) { sum = sum + tg_i8((p2 * 26u + p1) * 26u + ch); }
            p2 = p1; p1 = ch; run = run + 1u;
        } else { run = 0u; }
    }
    return sum;
}

@compute @workgroup_size(32)
fn main(@builtin(global_invocation_id) gid: vec3<u32>, @builtin(local_invocation_id) lid: vec3<u32>) {
    let ti = lid.x;
    for (var wi = ti; wi < MAX_CT_U32; wi = wi + WG_SIZE) {
        wg_ct[wi] = ct_data[wi*4u] | (ct_data[wi*4u+1u] << 8u) | (ct_data[wi*4u+2u] << 16u) | (ct_data[wi*4u+3u] << 24u);
    }
    workgroupBarrier();
    let local_idx = gid.x;
    if (local_idx >= params.num_cands) { return; }
    let cid = params.cand_offset + local_idx;
    let k = params.k;
    let pb = ti * P_STRIDE;
    let hb = ti * H_STRIDE;
    let db = ti * DIG_STRIDE;
    let mb = ti * MAP_STRIDE;

    let kb = cid * 6u;
    for (var w = 0u; w < 6u; w = w + 1u) { wg_ord[pb + w] = cand_keys[kb + w]; }
    for (var i = 0u; i < 25u; i = i + 1u) { wg_hist[hb + i] = 0u; }

    var dlen = 0u; var tg_cnt = 0u;
    for (var mi = 0u; mi < params.num_msgs; mi = mi + 1u) {
        let moff = msg_off_i(mi); let n = msg_len_i(mi);
        let rows = n / k; let rem = n - rows * k;
        var pos = 0u;
        for (var j = 0u; j < k; j = j + 1u) { let c = get_ord(pb, j); set_cs(pb, c, pos); pos = pos + rows + select(0u, 1u, c < rem); }
        var have = 0u; var prev = 0u; var run = 0u;
        for (var r = 0u; r < rows; r = r + 1u) {
            let ro = moff + r;
            for (var c = 0u; c < k; c = c + 1u) {
                let s = get_ct(ro + get_cs(pb, c));
                if (have == 0u) { prev = s; have = 1u; }
                else {
                    if (prev < 5u && s < 5u) {
                        let d = prev * 5u + s;
                        wg_hist[hb + d] = wg_hist[hb + d] + 1u;
                        set_dig(db, dlen, d); dlen = dlen + 1u;
                        if (run >= 2u) { tg_cnt = tg_cnt + 1u; }
                        run = run + 1u;
                    } else { set_dig(db, dlen, 255u); dlen = dlen + 1u; run = 0u; }
                    have = 0u;
                }
            }
        }
        for (var c = 0u; c < rem; c = c + 1u) {
            let s = get_ct(moff + rows + get_cs(pb, c));
            if (have == 0u) { prev = s; have = 1u; }
            else {
                if (prev < 5u && s < 5u) {
                    let d = prev * 5u + s;
                    wg_hist[hb + d] = wg_hist[hb + d] + 1u;
                    set_dig(db, dlen, d); dlen = dlen + 1u;
                    if (run >= 2u) { tg_cnt = tg_cnt + 1u; }
                    run = run + 1u;
                } else { set_dig(db, dlen, 255u); dlen = dlen + 1u; run = 0u; }
                have = 0u;
            }
        }
        if (mi + 1u < params.num_msgs) { set_dig(db, dlen, 255u); dlen = dlen + 1u; }
    }

    // Frequency-rank initial Polybius mapping
    var used = 0u;
    for (var r = 0u; r < 25u; r = r + 1u) {
        var bd = 0u; var bh = 0u; var first = true;
        for (var d = 0u; d < 25u; d = d + 1u) {
            if ((used & (1u << d)) == 0u) {
                let h = wg_hist[hb + d];
                if (first || h > bh) { bh = h; bd = d; first = false; }
            }
        }
        used = used | (1u << bd);
        set_map(mb, bd, de_rank(r));
    }
    let init_map = save_map(mb);

    let inv_cnt = select(1.0, 1.0 / f32(tg_cnt), tg_cnt > 0u);
    let t_mult = pow(params.t_min / max(params.t_max, 1e-7), 1.0 / max(f32(params.steps), 1.0));
    var global_best = -1000000i;
    var global_map = init_map;
    var rng = (cid + 1u) * 747796405u ^ params.seed * 2654435761u ^ 0x9e3779b9u;

    for (var rst = 0u; rst < params.restarts; rst = rst + 1u) {
        load_map(mb, init_map);
        if (rst > 0u) {
            for (var s = 0u; s < 10u; s = s + 1u) {
                let a = rng_next(&rng) % 25u; let b = rng_next(&rng) % 25u;
                swap_map(mb, a, b);
            }
        }
        var cur_i = score_dig_i8(db, dlen, mb);
        var best_i = cur_i;
        var bmap = save_map(mb);
        var temp = params.t_max;
        for (var it = 0u; it < params.steps; it = it + 1u) {
            let a = rng_next(&rng) % 25u;
            var b = rng_next(&rng) % 25u;
            if (a == b) { b = (a + 1u) % 25u; }
            swap_map(mb, a, b);
            let sc_i = score_dig_i8(db, dlen, mb);
            let diff_f = f32(sc_i - cur_i) * inv_cnt * params.tg_scale;
            if (sc_i >= cur_i || rng_f32(&rng) < exp(diff_f / max(temp, 1e-7))) {
                cur_i = sc_i;
                if (sc_i > best_i) { best_i = sc_i; bmap = save_map(mb); }
            } else {
                swap_map(mb, a, b);
            }
            temp = max(temp * t_mult, params.t_min);
        }
        if (best_i > global_best) { global_best = best_i; global_map = bmap; }
    }

    // Tight 1-pass 2-opt finish on winning mapping
    load_map(mb, global_map);
    var imp = true; var g = 0u;
    while (imp && g < 3u) {
        imp = false; g = g + 1u;
        for (var i = 0u; i < 25u; i = i + 1u) {
            for (var j = i + 1u; j < 25u; j = j + 1u) {
                swap_map(mb, i, j);
                let sc_i = score_dig_i8(db, dlen, mb);
                if (sc_i > global_best) { global_best = sc_i; imp = true; }
                else { swap_map(mb, i, j); }
            }
        }
    }

    let tg_f = select(-10.0, (f32(global_best) * inv_cnt) * params.tg_scale + params.tg_offset, tg_cnt > 0u);
    cand_scores[cid] = tg_f;
}
